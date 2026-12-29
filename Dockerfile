# syntax=docker/dockerfile:1.7

ARG NODE_BASE=node:26.14.0-trixie-slim@sha256:0266f6c9d930c7e62881a56f737231ea23fc02b0e96703da0784a09032f71389
ARG NODE_VERSION=26.14.0
ARG FLAME_REPO=https://github.com/AlexStapleton/Flame-Revamped.git
ARG FLAME_VERSION=2.1.0
ARG FLAME_COMMIT=0d6221d8ff4c800a93d6e42557ac16658ebaa6d5

# ---- Stage 1: fetch pinned upstream source & apply audited patches ----
FROM ${NODE_BASE} AS source

ARG TARGETARCH
ARG FLAME_REPO
ARG FLAME_COMMIT
ARG DEBIAN_FRONTEND=noninteractive

WORKDIR /src

RUN expected_arch="${TARGETARCH:-}"; \
    case "${expected_arch}" in \
        386) expected_arch="i386" ;; \
        arm) expected_arch="armhf" ;; \
    esac; \
    actual_arch="$(dpkg --print-architecture)"; \
    if [ -n "${expected_arch}" ] && [ "${actual_arch}" != "${expected_arch}" ]; then \
        echo "ERROR: stage architecture ${actual_arch} does not match TARGETARCH=${TARGETARCH:-}" >&2; \
        exit 1; \
    fi \
    && apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates git \
    && rm -rf /var/lib/apt/lists/* \
    && git init \
    && git remote add origin "${FLAME_REPO}" \
    && git fetch --depth 1 origin "${FLAME_COMMIT}" \
    && git checkout --detach FETCH_HEAD \
    && test "$(git rev-parse HEAD)" = "${FLAME_COMMIT}"

COPY patches/ /tmp/patches/
COPY tests/compat.test.js /src/test/compat.test.js

RUN set -e; for p in /tmp/patches/*.patch; do \
      echo "Applying patch: $p"; \
      git apply --check "$p"; \
      git apply "$p"; \
    done \
    && rm -rf /tmp/patches /src/.git

# ---- Stage 2: update client dependencies, audit, typecheck & build frontend ----
FROM ${NODE_BASE} AS client-builder

WORKDIR /app/client
COPY --from=source /src/client/ ./

RUN npm update \
    && npm audit --audit-level=low \
    && npm run typecheck \
    && npm run build

# ---- Stage 3: update server deps, compile sqlite3 from source, test & audit ----
FROM ${NODE_BASE} AS server-builder

ARG DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
    && apt-get install -y --no-install-recommends g++ make python3 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY --from=source /src/ ./

# Update server dependencies to latest compatible releases, enforce patched
# transitive tar/ws releases, rebuild native sqlite3 against Debian 13 (trixie)
# glibc + current Node LTS ABI, run the full test suite, prune devDependencies,
# and fail the build on any npm audit finding.
RUN rm -rf /app/client \
    && node -e 'const fs=require("fs"); const p=JSON.parse(fs.readFileSync("package.json","utf8")); p.dependencies.ws="^8.23.1"; fs.writeFileSync("package.json", JSON.stringify(p,null,2)+"\n");' \
    && npm update \
    && npm rebuild sqlite3 --build-from-source \
    && node -e 'const fs=require("fs"); const p=JSON.parse(fs.readFileSync("package.json","utf8")); p.overrides={...(p.overrides||{}), tar:"^8.1.0"}; fs.writeFileSync("package.json", JSON.stringify(p,null,2)+"\n");' \
    && npm install --no-audit --no-fund --ignore-scripts \
    && npm test \
    && npm prune --omit=dev \
    && npm audit --omit=dev --audit-level=low

# ---- Stage 4: hardened Debian 13 (trixie) + Node LTS runtime ----
FROM ${NODE_BASE} AS runtime-root

ARG TARGETARCH
ARG NODE_VERSION
ARG FLAME_REPO
ARG FLAME_VERSION
ARG FLAME_COMMIT
ARG IMAGE_CREATED=""
ARG IMAGE_REVISION=""
ARG IMAGE_SOURCE="https://github.com/dgcosenza/flame-docker"
ARG DEBIAN_FRONTEND=noninteractive

# Fully upgrade Debian 13 (trixie) base packages, install tini for PID 1,
# remove build-only package managers not used at runtime, and create writable dirs.
RUN expected_arch="${TARGETARCH:-}"; \
    case "${expected_arch}" in \
        386) expected_arch="i386" ;; \
        arm) expected_arch="armhf" ;; \
    esac; \
    actual_arch="$(dpkg --print-architecture)"; \
    if [ -n "${expected_arch}" ] && [ "${actual_arch}" != "${expected_arch}" ]; then \
        echo "ERROR: stage architecture ${actual_arch} does not match TARGETARCH=${TARGETARCH:-}" >&2; \
        exit 1; \
    fi \
    && apt-get update \
    && apt-get -y --no-install-recommends upgrade \
    && apt-get install -y --no-install-recommends tini \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
       /usr/local/lib/node_modules/npm \
       /usr/local/lib/node_modules/corepack \
       /usr/local/bin/npm \
       /usr/local/bin/npx \
       /usr/local/bin/corepack \
       /usr/local/bin/yarn \
       /usr/local/bin/yarnpkg \
       /opt/yarn-* \
       /tmp/* /var/tmp/* \
    && mkdir -p /app/data /app/log /app/public \
    && touch /app/public/flame.css \
    && chown -R node:node /app/data /app/log /app/public/flame.css

WORKDIR /app

# Server code, lockfile (kept intact for transparent vulnerability scanning),
# and production node_modules (root-owned, read-only to the non-root user).
COPY --from=server-builder --chown=0:0 /app/node_modules ./node_modules
COPY --from=server-builder --chown=0:0 /app/package.json /app/package-lock.json ./
COPY --from=server-builder --chown=0:0 /app/CHANGELOG.md ./
COPY --from=server-builder --chown=0:0 /app/server.js /app/api.js /app/Socket.js /app/Sockets.js ./
COPY --from=server-builder --chown=0:0 /app/controllers ./controllers
COPY --from=server-builder --chown=0:0 /app/db ./db
COPY --from=server-builder --chown=0:0 /app/middleware ./middleware
COPY --from=server-builder --chown=0:0 /app/models ./models
COPY --from=server-builder --chown=0:0 /app/routes ./routes
COPY --from=server-builder --chown=0:0 /app/utils ./utils
COPY --chown=0:0 healthcheck.js ./healthcheck.js

# Rebuilt Vite frontend assets
COPY --from=client-builder --chown=0:0 /app/client/dist ./public

# ---- Final stage: flattened rootfs (zero base-upgrade waste in Dive) ----
FROM scratch AS runtime

ARG NODE_VERSION
ARG FLAME_REPO
ARG FLAME_VERSION
ARG FLAME_COMMIT
ARG IMAGE_CREATED=""
ARG IMAGE_REVISION=""
ARG IMAGE_SOURCE="https://github.com/dgcosenza/flame-docker"

# hadolint ignore=DL3067
COPY --from=runtime-root / /

ENV PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
WORKDIR /app

ENV NODE_ENV=production \
    PORT=5005

USER node

EXPOSE 5005

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
    CMD ["node", "/app/healthcheck.js"]

ENTRYPOINT ["/usr/bin/tini", "--"]
CMD ["node", "server.js"]

LABEL org.opencontainers.image.title="Flame (Debian 13 / Node LTS)" \
      org.opencontainers.image.description="Hardened, multi-arch Debian 13 (trixie) and Node LTS container image for Flame self-hosted startpage, maintained by Daniel G. Cosenza from FNX Labs." \
      org.opencontainers.image.url="https://hub.docker.com/r/dgcosenza/flame" \
      org.opencontainers.image.source="${IMAGE_SOURCE}" \
      org.opencontainers.image.documentation="${IMAGE_SOURCE}#readme" \
      org.opencontainers.image.version="${FLAME_VERSION}" \
      org.opencontainers.image.revision="${IMAGE_REVISION}" \
      org.opencontainers.image.created="${IMAGE_CREATED}" \
      org.opencontainers.image.licenses="MIT" \
      org.opencontainers.image.vendor="Daniel G. Cosenza from FNX Labs" \
      org.opencontainers.image.authors="Daniel G. Cosenza from FNX Labs" \
      org.opencontainers.image.base.name="node:${NODE_VERSION}-trixie-slim" \
      io.github.dgcosenza.flame.upstream_repo="${FLAME_REPO}" \
      io.github.dgcosenza.flame.upstream_version="${FLAME_VERSION}" \
      io.github.dgcosenza.flame.upstream_commit="${FLAME_COMMIT}" \
      io.github.dgcosenza.flame.node_version="${NODE_VERSION}"
