# Church in Conversation — engine/api as a deployable service.
#
# Build context MUST be the repository root, not engine/ — the image needs
# engine/, records/, and records/worlds.yaml together, the same layout
# every COPY below and .github/workflows/ci.yml's own recipe already
# assume. On Render (or any host that lets you set a Dockerfile path
# separately from the build context), point dockerfilePath at
# engine/Dockerfile and leave dockerContext as the repo root.
#
# Stages: the frontend stage builds cic-poc/frontend's static bundle, which
# engine/api/app.py serves same-origin (no CORS_ORIGINS needed) when
# cic-poc/frontend/dist exists. The build stage holds the whole Library and
# recompiles the world packages. The final stage copies only the compiled
# output and the editions the engine reads, so the image does not carry the
# Library.
#
# Required at runtime (engine/api/config.py):
#   CIC_API_REGION      - required, no default; refuses to guess a
#                         Bedrock region
#   AWS credentials     - via boto3's standard chain (env vars,
#                         ~/.aws/credentials, or an attached IAM role).
#                         Never baked into this image. Production wants
#                         its own IAM identity scoped to Bedrock invoke
#                         on the models actually used — cic-bedrock-dev
#                         is a dev-only identity.
# Optional, all default sensibly (engine/api/config.py):
#   CIC_API_VOICE_MODEL_PATTERN, CIC_API_SAFETY_MODEL_PATTERN,
#   CIC_API_EVENTS_DB, CIC_API_USAGE_DB, CIC_API_WORLDS_YAML,
#   CIC_API_DEFAULT_WORLD_KEY
#   CIC_ENFORCE_ADMISSION - the doors-open switch ("1" = only
#   admitted/open worlds are listed or seated; "0" = serve built worlds
#   that are not yet admitted, see render.yaml).

FROM node:20-slim AS frontend-build
WORKDIR /frontend
COPY cic-poc/frontend/package.json cic-poc/frontend/package-lock.json ./
RUN npm ci
COPY cic-poc/frontend/ ./
# Go Deeper's two build-time switches. A Render service's environment variables
# are expected to reach a Docker build only as ARGs the Dockerfile declares; the
# line below prints the value into the build log, so a build shows whether the
# switch arrived. Unset, both are empty and the app is built with the module off.
# Declare no ARG named after a secret: both switches end up in the built JavaScript.
ARG VITE_DEEPER_ENABLED=""
ARG VITE_DEEPER_SITE_ORIGIN=""
ENV VITE_DEEPER_ENABLED=$VITE_DEEPER_ENABLED VITE_DEEPER_SITE_ORIGIN=$VITE_DEEPER_SITE_ORIGIN
RUN echo "Go Deeper app build: VITE_DEEPER_ENABLED='${VITE_DEEPER_ENABLED}'"
# Accounts' build-time switch, the same way: unset, the app is built with no sign-in control.
ARG VITE_ACCOUNTS_ENABLED=""
ENV VITE_ACCOUNTS_ENABLED=$VITE_ACCOUNTS_ENABLED
RUN echo "Accounts app build: VITE_ACCOUNTS_ENABLED='${VITE_ACCOUNTS_ENABLED}'"
RUN npm run build

FROM python:3.11-slim AS python-deps
WORKDIR /app
# engine/api/requirements.txt and engine/m1/requirements.txt are the pair
# .github/workflows/ci.yml's api-tests job installs: the API's own packages plus
# m1's (jsonschema, pyyaml), which the compiler restore needs.
COPY engine/api/requirements.txt engine/api/requirements.txt
COPY engine/m1/requirements.txt engine/m1/requirements.txt
RUN pip install --no-cache-dir -r engine/api/requirements.txt -r engine/m1/requirements.txt

# Build stage: has the whole Library. It recompiles the world packages and picks
# out the editions the engine reads at run time. Nothing in this stage ships.
FROM python-deps AS build
COPY engine/ engine/
COPY records/ records/
# A world's search records, site and Facilitator records and Review-Artifacts
# folder; .dockerignore admits only those homes from Build/worlds/. The
# rendering-review gate reads Review-Artifacts, and its result is part of each
# package's gates-report.json, so restore reproduces that report only with them.
COPY Build/worlds/ Build/worlds/
COPY packages/ packages/
# The M1 gates read cic/texts/<file> to confirm a record's cited edition and
# address resolve, and the compile reads each source's corpus-map row for the
# edition's translator and year. Only the top-level corpus-map buckets are read.
COPY cic/texts/ cic/texts/
COPY cic/corpus-map/*.yaml cic/corpus-map/
COPY cic/engine/ cic/engine/
# Compiled packages are derived, not source: a checkout carries each package's
# manifest.json and nothing under compiled/. restore recompiles every package the
# registry pins (with each manifest's own package_id, records_commit and
# compiler_version) and verifies every file hash against the manifest before
# writing, so a build that does not reproduce them fails here.
RUN python -m engine.m2.cli restore
# Exactly the editions that records name, plus cic/texts/REGISTRY.yaml.
RUN python -m engine.m2.runtime_texts /runtime

# Final stage: the code, the registry, the compiled packages, the corpus map, the
# editions the engine reads, and the frontend. It does not carry the Library.
FROM python-deps
COPY --from=build /app/engine engine/
COPY --from=build /app/records records/
COPY --from=build /app/packages packages/
COPY --from=build /app/cic/corpus-map cic/corpus-map/
COPY --from=build /app/cic/engine cic/engine/
COPY --from=build /runtime/cic/texts cic/texts/

# Lands at /app/cic-poc/frontend/dist, the path engine/api/app.py resolves through
# REPO_ROOT in this image and in a dev checkout alike.
COPY --from=frontend-build /frontend/dist cic-poc/frontend/dist

# Most hosts (Render, Railway, Fly.io) inject $PORT; default to 8000 for
# anything that doesn't.
ENV PORT=8000
EXPOSE 8000

# --proxy-headers + --forwarded-allow-ips: behind Render's proxy every
# request's socket peer is the proxy itself; without these the per-IP
# rate limiter (engine/api/ratelimit.py) would see ONE client and throttle
# everyone together. X-Forwarded-For is set by Render's edge, and the
# proxy is the only thing that can reach this container, so trusting it
# is trusting the platform we already run on.
#
# --no-access-log: uvicorn's access log writes each request's client IP
# beside its path, and the path carries the session id, so it would join
# an IP to a conversation. The app logs
# each handled message itself, with the session id and never an IP.
CMD ["sh", "-c", "uvicorn engine.api.app:app --host 0.0.0.0 --port ${PORT} --proxy-headers --forwarded-allow-ips='*' --no-access-log"]
