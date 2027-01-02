# Changelog

All notable changes to the `dgcosenza/flame` Debian 13 / Node LTS container packaging and patches are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Application version numbers track the pinned upstream `AlexStapleton/Flame-Revamped` release. Maintained by **Daniel G. Cosenza from FNX Labs**.

---

## [Unreleased]

### Documentation
- Reduced the README below Docker Hub's 25,000-byte overview limit so the overview is no longer truncated; long procedures moved to `docs/` (migration, backup and restore, building from source, update policy, troubleshooting).

### Fixed
- Docker Hub overview sync now measures UTF-8 bytes, keeps the README within Hub limits, and truncates oversized markdown on a safe boundary instead of failing the daily build with HTTP 400.

<!-- changelog:auto -->

## [2.1.0-0d6221d8] — 2027-01-02

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Upstream AlexStapleton/Flame-Revamped published v2.1.1 (pinned patches remain on v2.1.0 until compatibility is verified).
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (17 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:057c2a2518af73d5dff3fa8da701072a5f7a6a887cc61abc50d6f86585f52fd6` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2027-01-01

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Upstream AlexStapleton/Flame-Revamped published v2.1.1 (pinned patches remain on v2.1.0 until compatibility is verified).
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (17 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:f47e84e58a95d1e5d21c7d74a833306ae66061da5776e011de1d74490a98e339` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-31

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Upstream AlexStapleton/Flame-Revamped published v2.1.1 (pinned patches remain on v2.1.0 until compatibility is verified).
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (17 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:5d5d71f1634c090488b711a10d28bc4d85f411bbb42d4e9c882182875913925c` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-30

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:4bcc9879baf48fbb5cfe8e7ad61be2125d5417ceb7890f8d4f335cb1a09b7416` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-29

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:6e473aacfa81bd15288b7a4675f686afebe871140bfbc0fd3adcaac3cf82ecf4` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-28

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:f08284fb88c081a9f6f659c15d65c29e6db61145c1690dac68bebcc7629aad8e` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-27

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:92be801bcc3c9ed32d7ad6eea2998d74605e98ec93a847f90608d74b33cbc301` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-26

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:695a982fcd104b0791bdeb44fe94b7c03c5d42802d550130c92fd1b206134b67` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-25

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:25ae87541ba40ed048d7be013a7adabd4b6fa1865f9766a7c3a88f1206b00e94` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-24

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:6add726802241a09b22a1f7ea1d3aca6ea6c6be99fe48381c9f5c42fad7cb997` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-23

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:bc51b26a1f9e57e8f3b5491a5952f080f90ab80feec70dba219be1f0225f8f5a` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-22

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (16 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:78cf5e89623a6ececdbb6d66b08e41edbced445a24a7e797891edf226d5d8d9d` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-21

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (15 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:e0060a4b5f113c6b021db5a2b290eafa32e0b6efdcd925702dc03ebf8cb7c9fd` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-20

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (15 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:4d53b550cbd81c2bca85a89e82cbd53b88072f443a9dfbab6f0ed48e89fbee89` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-19

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Refreshed node:26.15.1-trixie-slim base image digest.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (15 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:8f0567d0bbe0b236fbdc526e92cba66ed6945bc3eef8b95994c91eaa6b9ac206` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-18

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Node.js LTS updated from 26.15.0 to 26.15.1.
  - Refreshed node:26.15.1-trixie-slim base image digest.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:5c067618dff120668a41a59a73192e420aab88f640a49f3680ec79af7becd158` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-17

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:d61bce243606e5efa6e7570ab2fd7343a46678cf59f59d69f53bb547d4a572c0` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-16

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (12 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:826f212dd758206c655b5a251c68019ecd8e2d5caa874827d2b1db58ff181f53` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-14

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:0f1f55526e8bdefa7f9ab25173dccfc8d99ce51a6a7abcee3f9cd69ad63a24fb` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-13

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:6c37144a9b5c3e01ff04c20166b76e8714058f438567e7a517cc8c8730991e96` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-12-12

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:568bd03ecafc7e09615398b343363bb5942655ed7c3387a016515b8875642447` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-11

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:2cf7b95082b4eafba5788dbfd970f3dcf1b170c010adaf38c006a4a6d1558e1e` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-10

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:49721a231d94aafaea2c30691ce5d8807a3748422d7630d023da51658033c1f0` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-09

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.15.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Node.js LTS updated from 26.14.0 to 26.15.0.
  - Refreshed node:26.15.0-trixie-slim base image digest.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:5fab3329fcb958258141c5d98d4572a2061f25b37a2b327e6fcb33a5de6ef477` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-08

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:09c47e9ee9aa22ab6d494dd1d296b6f008a9086cc024b1b13c3a06e9ab69eef2` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-07

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:ee5bdfb5d498613a2440dabb733dd809b801c09d30aef970086e0843a0bac7a5` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-06

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:b7351ce769e8adf804a88f0b0cfcb10e689a25d64c25c4fc4953bdb4796191c1` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-05

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (11 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:7056ed8c63184bfe96f717801524bfcb4d35081763a07359e4aea7c0317cdc2d` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-04

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- CVEs resolved since previous scan: `CVE-2026-107494`, `CVE-2026-124709`.
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:04e9ef9be19796c940aa5d65cdb9e1a2386a19e1d53622450335a02ad9f89670` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-03

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:0d719fc858d41992ed7eadd77b8628f680571e568747f280f7c70dc1e7b99db7` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-12-01

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.14.0`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream changes:
  - Node.js LTS updated from 26.13.1 to 26.14.0.
  - Refreshed node:26.14.0-trixie-slim base image digest.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR + GitLab): `dgcosenza/flame@sha256:0a4dc46a3ea07d9b012fe628441954f59a9fa478036d7bb3be6dd84762c9fd04` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-11-30

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:145fbe28c1209c90290f8849d26338765171a84b51b846b3ae7d6b131311cb69` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-11-29

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:8386a390b6b80830741aee7d92a7885da68d1d55b532bdc4fb8c00d4d40fdf78` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-11-28

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:7f6ff2e3b4621c7f258af0487bc28280d018b5d0a2a8382f4733285811004e5e` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).

---

## [2.1.0-0d6221d8] — 2026-11-27

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:3877563a5deff8a81a6e62eee69a95121bf9e0ac2fe156ec4150fe8ef13cf586` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-11-26

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable findings of any severity** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:ffe8e0ebf7dc0d1c0ae56100b7101fce21a46e32887bf70580257e04d21e993f` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-11-25

### Automated Daily Build
- Verified components: Flame-Revamped `2.1.0 (0d6221d8)`, Node.js LTS `26.13.1`, Base OS `Debian 13.8 (trixie-slim)`.
- Architectures verified: `linux/amd64, linux/arm64` (native smoke tests + Dive efficiency gate).
- Upstream status: no new upstream release since previous build; refreshed base OS and dependencies.
- Vulnerability gate: **0 fixable Critical/High** in Trivy and Grype (SBOM scan) (13 upstream-unfixed).
- Published multi-arch digest (Docker Hub + GHCR): `dgcosenza/flame@sha256:e87dc0a07b6a0ba0884fe5b34072174f6f2b23238637cfbbb0ab775c5169a0c6` (Cosign OIDC signed + SPDX/CycloneDX SBOM + SLSA L3 provenance).
---

## [2.1.0-0d6221d8] — 2026-11-24

### Added
- Full seven-step automated daily pipeline in `.github/workflows/daily.yml` (upstream check with `versions.json`, `--no-cache` rebuild, Trivy + Grype blocking gates with CVE diffing and 90-day report artifacts, Syft SPDX SBOM + provenance, smoke testing, automated `README.md`/`CHANGELOG.md` bot sync + Docker Hub description sync, and `ci-failure` GitHub issue alerting with auto-close on recovery).
- Standalone `tests/smoke.sh`, `SECURITY.md`, `THIRD-PARTY-NOTICES.md`, `.github/dependabot.yml`, and automated public-content verification (`.github/workflows/public-check.yml`).
- Additional immutable tags `<version>-<YYYYMMDD>` and `sha-<short>` published on release.

### Changed
- Updated base OS references to current Debian 13 point release (13.8 as of 2026-11-24) and standardized maintainer attribution (`Daniel G. Cosenza from FNX Labs`) and OCI label namespace (`io.github.dgcosenza.flame.*`).

---

## [2.1.0-0d6221d8] — 2026-11-20

### Added
- **Hardened Debian 13 (trixie) + Node.js LTS base image**: multi-stage build using official `node:26.13.1-trixie-slim` (Debian 13.7, Node.js v26.13.1 LTS *Lithium*) with `apt-get update && apt-get -y upgrade` applied at build time.
- **Native `sqlite3` compilation**: rebuilt from source against Debian 13 glibc and the Node.js 26 ABI during the build stage.
- **Full dependency refresh & zero-CVE build gate**: both server and Vite/React client dependencies are updated (`npm update`) and audited (`npm audit --audit-level=low` = 0 vulnerabilities), client is type-checked (`tsc --noEmit`) and freshly bundled (`vite build`), and the full test suite (`npm test`) runs during image build.
- **Built-in dependency-free healthcheck (`/app/healthcheck.js`)**: Node.js `http.get` probe against `http://127.0.0.1:${PORT}/health` (verifies HTTP 200, JSON `{"status":"healthy"}`, `data/config.json` readability, and SQLite `SELECT 1`), removing any need for `curl` or `wget` in the runtime image.
- **Audited packaging patches (`patches/`)**:
  - `01-secrets-and-startup.patch`: loads `/run/secrets/*` and `PASSWORD_FILE` / `SECRET_FILE` environment variables *before* `SECRET` initialization and `PASSWORD` validation so secret-only deployments start cleanly without plaintext `PASSWORD` env vars.
  - `02-dot-secret-compat.patch`: preserves seamless compatibility with upstream `pawelmalak/flame` (`data/.secret`) while keeping fallback support for `Flame-Revamped` (`data/secret.key`), and creates new secret files with strict `0600` permissions.
  - `03-mass-assignment-allowlists.patch`: enforces explicit field allowlists in app, bookmark, and category create/update controllers (mitigating CWE-915 mass assignment).
- **Compatibility test suite (`tests/compat.test.js`)**: automated `node:test` coverage for `PASSWORD_FILE`, `data/.secret` precedence, `data/secret.key` fallback, and `0600` secret permissions.
- **Runtime hardening**: runs as non-root `node` (UID/GID 1000); application code and `/app/public` assets are root-owned and read-only (only `/app/data`, `/app/log`, and `/app/public/flame.css` are writable by UID 1000); build-only package managers (`npm`, `npx`, `corepack`, `yarn`) are stripped from the runtime layer while `/app/package-lock.json` remains intact for transparent vulnerability scanning.
- **OCI metadata labels**: complete `org.opencontainers.image.*` labels plus `io.github.dgcosenza.flame.*` build provenance labels (upstream repo, version, commit, Node version).
- **Daily CI maintenance workflow (`.github/workflows/build-and-publish.yml`)**: scheduled daily rebuilds against the latest Debian 13 security packages, Node LTS point releases, and npm updates; hard-gated on `npm audit` = 0, full unit tests, container smoke tests, and Trivy scanning (0 fixable Critical/High); automatically syncs Docker Hub short and full descriptions on publish.

### Upstream Base
- Pinned to [`AlexStapleton/Flame-Revamped`](https://github.com/AlexStapleton/Flame-Revamped) **v2.1.0** (`0d6221d8ff4c800a93d6e42557ac16658ebaa6d5`, 2026-11-08), a maintained fork of [`pawelmalak/flame`](https://github.com/pawelmalak/flame) featuring Express 5, Sequelize 6, React 19, Vite 8, TypeScript 7, Content-Security-Policy, DOMPurify SVG sanitization, login rate limiting, timing-safe password comparison, password-bound HS256 JWTs with TTL allowlist, drag-and-drop reordering, backup/restore, app status checks, and optional Pi-hole/Calendar widgets.
