#!/usr/bin/env python3
"""Unit tests for Docker Hub overview preparation and size limits."""
from __future__ import annotations

import importlib.util
import io
import pathlib
import unittest
import urllib.error
from unittest import mock

ROOT = pathlib.Path(__file__).resolve().parents[1]
SCRIPT = ROOT / ".github" / "scripts" / "sync-dockerhub-overview.py"
README = ROOT / "README.md"
SHORT_DESC = ROOT / "DOCKERHUB_SHORT_DESCRIPTION"


def load_sync_module():
    spec = importlib.util.spec_from_file_location("sync_dockerhub_overview", SCRIPT)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Unable to load {SCRIPT}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = load_sync_module()


class DockerHubOverviewTests(unittest.TestCase):
    def test_repository_readme_fits_hub_limits_without_truncation(self) -> None:
        readme = README.read_text(encoding="utf-8")
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertFalse(truncated)
        self.assertEqual(prepared, readme)
        self.assertLessEqual(sync.utf8_len(readme), sync.FULL_DESCRIPTION_MAX_BYTES)
        self.assertLessEqual(len(readme), sync.FULL_DESCRIPTION_MAX_CHARS)
        # Leave headroom for daily versions-block and upstream-change growth.
        self.assertLessEqual(sync.utf8_len(readme), 24000)

    def test_short_description_fits_hub_limits(self) -> None:
        short = sync.load_short_description(SHORT_DESC)
        self.assertLessEqual(len(short), sync.SHORT_DESCRIPTION_MAX_CHARS)
        self.assertLessEqual(sync.utf8_len(short), sync.SHORT_DESCRIPTION_MAX_BYTES)

    def test_previous_failing_readme_size_is_truncated_under_hub_limit(self) -> None:
        # The 2026-12-26 daily sync failed because README.md was 25437 UTF-8 bytes.
        readme = ("overview line with Docker Hub documentation text\n" * 600)
        self.assertGreaterEqual(sync.utf8_len(readme), 25437)
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertTrue(truncated)
        self.assertTrue(sync.fits_full_description(prepared))
        self.assertLessEqual(sync.utf8_len(prepared), 25000)

    def test_oversized_ascii_readme_is_truncated_on_line_boundary(self) -> None:
        readme = "\n".join(f"Section line {i:04d} with padding text." for i in range(1200))
        self.assertGreater(sync.utf8_len(readme), sync.FULL_DESCRIPTION_MAX_BYTES)
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertTrue(truncated)
        self.assertTrue(sync.fits_full_description(prepared))
        self.assertIn("Full documentation:", prepared)
        self.assertNotIn("Section line 1199", prepared)
        body = prepared.split("\n\n---\n\n", 1)[0]
        self.assertTrue(body.endswith("padding text."))

    def test_multibyte_truncation_never_splits_utf8_codepoints(self) -> None:
        # Each snowman is 3 UTF-8 bytes, so a naive byte cut can land mid-character.
        readme = ("\u2603" * 9000) + "\nend\n"
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertTrue(truncated)
        prepared.encode("utf-8").decode("utf-8")
        self.assertTrue(sync.fits_full_description(prepared))

    def test_unclosed_fence_is_closed_after_truncation(self) -> None:
        lines = ["# Title", "", "```bash"]
        lines.extend(f"echo line-{i}" for i in range(2000))
        lines.append("```")
        readme = "\n".join(lines) + "\n"
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertTrue(truncated)
        body = prepared.split("\n\n---\n\n", 1)[0]
        self.assertEqual(body.count("```") % 2, 0)
        self.assertTrue(sync.fits_full_description(prepared))

    def test_incomplete_markdown_link_line_is_dropped(self) -> None:
        prefix = "\n".join(f"Keep line {i}" for i in range(900))
        readme = prefix + "\nSee [broken link](https://example.invalid/very-long-path-" + ("x" * 20000)
        prepared, truncated = sync.prepare_full_description(readme)
        self.assertTrue(truncated)
        body = prepared.split("\n\n---\n\n", 1)[0]
        self.assertNotIn("[broken link]", body)
        self.assertTrue(sync.fits_full_description(prepared))

    def test_http_400_error_includes_response_body(self) -> None:
        error = urllib.error.HTTPError(
            url="https://hub.docker.com/v2/repositories/dgcosenza/flame/",
            code=400,
            msg="Bad Request",
            hdrs=None,
            fp=io.BytesIO(
                b'{"message":"httperror 400: request had 1 validation error",'
                b'"errinfo":{"fielderrors":{"full_description":"Exceeded max number of characters"}}}'
            ),
        )
        with mock.patch("urllib.request.urlopen", side_effect=error):
            with self.assertRaises(RuntimeError) as raised:
                sync.request_json(
                    "https://hub.docker.com/v2/repositories/dgcosenza/flame/",
                    "PATCH",
                    {"full_description": "x"},
                    jwt="token",
                )
        message = str(raised.exception)
        self.assertIn("HTTP Error 400", message)
        self.assertIn("Exceeded max number of characters", message)

    def test_check_mode_succeeds_for_repository_files(self) -> None:
        rc = sync.main(["--check", "--readme", str(README), "--short-description-file", str(SHORT_DESC)])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
