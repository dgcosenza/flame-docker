#!/usr/bin/env python3
"""Sync Docker Hub short and full repository descriptions from local docs.

Docker Hub rejects PATCH payloads whose full_description exceeds 25,000 UTF-8
bytes (HTTP 400, field error "Exceeded max number of characters"). The short
description is limited to 100 characters. This script measures UTF-8 bytes,
keeps markdown intact when truncation is required, and logs Hub error bodies.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys
import time
import urllib.error
import urllib.request

FULL_DESCRIPTION_MAX_BYTES = 25000
FULL_DESCRIPTION_MAX_CHARS = 25000
SHORT_DESCRIPTION_MAX_CHARS = 100
SHORT_DESCRIPTION_MAX_BYTES = 100
USER_AGENT = "dgcosenza-dockerhub-sync/1.1"
RETRY_DELAYS = (10, 25, 60)
RETRYABLE_HTTP = {403, 429, 500, 502, 503, 504}
DEFAULT_README = pathlib.Path("README.md")
DEFAULT_SHORT_DESC = pathlib.Path("DOCKERHUB_SHORT_DESCRIPTION")
DEFAULT_REPO = "dgcosenza/flame"
GITHUB_README_URL = "https://github.com/dgcosenza/flame-docker#readme"


def utf8_len(text: str) -> int:
    return len(text.encode("utf-8"))


def fits_full_description(text: str) -> bool:
    return utf8_len(text) <= FULL_DESCRIPTION_MAX_BYTES and len(text) <= FULL_DESCRIPTION_MAX_CHARS


def load_short_description(path: pathlib.Path) -> str:
    text = path.read_text(encoding="utf-8").replace("\r", "").replace("\n", "").strip()
    if not text:
        raise SystemExit(f"ERROR: {path} is empty.")
    if len(text) > SHORT_DESCRIPTION_MAX_CHARS or utf8_len(text) > SHORT_DESCRIPTION_MAX_BYTES:
        raise SystemExit(
            "ERROR: Docker Hub short description exceeds 100 characters or 100 UTF-8 bytes "
            f"({len(text)} chars, {utf8_len(text)} bytes)."
        )
    return text


def _truncate_utf8_bytes(text: str, max_bytes: int) -> str:
    encoded = text.encode("utf-8")
    if len(encoded) <= max_bytes:
        return text
    cut = encoded[:max_bytes]
    while cut:
        try:
            return cut.decode("utf-8")
        except UnicodeDecodeError:
            cut = cut[:-1]
    return ""


def _unclosed_fence(text: str) -> bool:
    return text.count("```") % 2 == 1


def _drop_incomplete_markup_line(text: str) -> str:
    lines = text.splitlines()
    if not lines:
        return text
    last = lines[-1]
    if last.count("[") > last.count("]") or last.count("(") > last.count(")"):
        lines = lines[:-1]
    return "\n".join(lines)


def truncate_markdown(text: str, max_bytes: int, max_chars: int) -> str:
    """Return a markdown-safe prefix that fits both byte and character limits."""
    if utf8_len(text) <= max_bytes and len(text) <= max_chars:
        return text

    candidate = text
    if len(candidate) > max_chars:
        candidate = candidate[:max_chars]
    candidate = _truncate_utf8_bytes(candidate, max_bytes)

    newline = candidate.rfind("\n")
    if newline >= 0:
        candidate = candidate[:newline]

    candidate = _drop_incomplete_markup_line(candidate).rstrip()
    if _unclosed_fence(candidate):
        closer = "\n```"
        budget_bytes = max_bytes - utf8_len(closer)
        budget_chars = max_chars - len(closer)
        if utf8_len(candidate) > budget_bytes or len(candidate) > budget_chars:
            candidate = truncate_markdown(candidate, budget_bytes, budget_chars)
        candidate = candidate.rstrip() + closer

    if utf8_len(candidate) > max_bytes or len(candidate) > max_chars:
        return truncate_markdown(candidate, max_bytes, max_chars)
    return candidate


def prepare_full_description(readme: str, source_url: str = GITHUB_README_URL) -> tuple[str, bool]:
    """Return Hub-safe full_description text and whether truncation was applied."""
    if fits_full_description(readme):
        return readme, False

    footer = (
        "\n\n---\n\n"
        f"This overview was truncated to Docker Hub's 25,000-byte limit. "
        f"Full documentation: {source_url}\n"
    )
    if not fits_full_description(footer):
        raise SystemExit("ERROR: truncation footer exceeds Docker Hub full_description limits.")

    body_budget_bytes = FULL_DESCRIPTION_MAX_BYTES - utf8_len(footer)
    body_budget_chars = FULL_DESCRIPTION_MAX_CHARS - len(footer)
    body = truncate_markdown(readme, body_budget_bytes, body_budget_chars)
    prepared = body.rstrip() + footer
    if not fits_full_description(prepared):
        raise SystemExit("ERROR: truncated Docker Hub overview still exceeds Hub limits.")
    return prepared, True


def read_http_error_body(exc: urllib.error.HTTPError) -> str:
    try:
        raw = exc.read()
    except Exception:
        return ""
    if not raw:
        return ""
    return raw.decode("utf-8", errors="replace").strip()


def request_json(url: str, method: str, payload: dict, jwt: str = "") -> tuple[int, dict]:
    headers = {"Content-Type": "application/json", "User-Agent": USER_AGENT}
    if jwt:
        headers["Authorization"] = f"JWT {jwt}"
    data = json.dumps(payload).encode("utf-8")
    last_error: Exception | None = None
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, data=data, headers=headers, method=method)
            with urllib.request.urlopen(request, timeout=30) as response:
                body = response.read().decode("utf-8") or "{}"
                return response.status, json.loads(body)
        except urllib.error.HTTPError as exc:
            error_body = read_http_error_body(exc)
            last_error = exc
            if exc.code in RETRYABLE_HTTP and attempt < 3:
                print(
                    f"Docker Hub sync HTTP {exc.code}; retrying in {RETRY_DELAYS[attempt]}s",
                    file=sys.stderr,
                )
                if error_body:
                    print(error_body, file=sys.stderr)
                time.sleep(RETRY_DELAYS[attempt])
                continue
            detail = f"HTTP Error {exc.code}: {exc.reason}"
            if error_body:
                detail = f"{detail}; body={error_body}"
            raise RuntimeError(detail) from exc
        except (urllib.error.URLError, TimeoutError, OSError, json.JSONDecodeError) as exc:
            last_error = exc
            if attempt < 3:
                print(
                    f"Docker Hub sync network error ({exc}); retrying in {RETRY_DELAYS[attempt]}s",
                    file=sys.stderr,
                )
                time.sleep(RETRY_DELAYS[attempt])
                continue
            raise
    raise RuntimeError(f"Docker Hub sync failed after retries: {last_error}")


def sync_overview(
    username: str,
    token: str,
    repo: str,
    short_desc: str,
    full_desc: str,
) -> int:
    _, login_data = request_json(
        "https://hub.docker.com/v2/users/login/",
        "POST",
        {"username": username, "password": token},
    )
    jwt = login_data.get("token") or ""
    if not jwt:
        raise SystemExit("ERROR: Docker Hub login did not return JWT")
    status, _ = request_json(
        f"https://hub.docker.com/v2/repositories/{repo}/",
        "PATCH",
        {"description": short_desc, "full_description": full_desc},
        jwt=jwt,
    )
    return status


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=pathlib.Path, default=DEFAULT_README)
    parser.add_argument("--short-description-file", type=pathlib.Path, default=DEFAULT_SHORT_DESC)
    parser.add_argument("--repo", default=os.environ.get("DH_REPO", DEFAULT_REPO))
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate local overview inputs and print sizes without calling Docker Hub.",
    )
    parser.add_argument(
        "--source-url",
        default=GITHUB_README_URL,
        help="URL appended when the README must be truncated for Docker Hub.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    short_desc = load_short_description(args.short_description_file)
    readme = args.readme.read_text(encoding="utf-8")
    full_desc, truncated = prepare_full_description(readme, source_url=args.source_url)

    print(
        "Docker Hub overview inputs: "
        f"short={len(short_desc)} chars/{utf8_len(short_desc)} bytes; "
        f"readme={len(readme)} chars/{utf8_len(readme)} bytes; "
        f"payload={len(full_desc)} chars/{utf8_len(full_desc)} bytes; "
        f"truncated={str(truncated).lower()}"
    )
    if truncated:
        print(
            "WARNING: README.md exceeds Docker Hub full_description limits; "
            "syncing a markdown-safe truncated overview.",
            file=sys.stderr,
        )

    if args.check:
        return 0

    username = os.environ.get("DH_USER", "")
    token = os.environ.get("DH_TOKEN", "")
    if not username or not token:
        raise SystemExit("ERROR: DH_USER and DH_TOKEN must be set unless --check is used.")

    status = sync_overview(username, token, args.repo, short_desc, full_desc)
    print(f"Synced Docker Hub overview for {args.repo} (HTTP {status}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
