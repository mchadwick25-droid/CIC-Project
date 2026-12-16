# engine/api — the production API

A FastAPI wrapper around `engine/m4`'s turn loop. This is the service Render
runs as `cic-engine` (`render.yaml`, `engine/Dockerfile`): world load, gate
routing, voice generation, the event log and the usage log, behind a
session-code header, with per-IP rate limiting (`ratelimit.py`), optional SSE
streaming (see Streaming below), a deletion workflow, daily database backups
and the Go Deeper and accounts modules. It also serves the built front end
(`cic-poc/frontend`) from the same origin.

## Running it

Requires `CIC_API_REGION` — no default, this code refuses to guess an AWS
region. AWS credentials are read the standard way (`AWS_ACCESS_KEY_ID`/
`AWS_SECRET_ACCESS_KEY` in the environment, or any other entry in boto3's
normal credential chain) — this code never reads them itself.

```bash
pip install -r engine/api/requirements.txt
CIC_API_REGION=us-west-2 uvicorn engine.api.app:app --reload --port 8000
```

Optional env vars (all have defaults): `CIC_API_VOICE_MODEL_PATTERN` (default
`us.anthropic.claude-sonnet-4-5`), `CIC_API_SAFETY_MODEL_PATTERN` (default
`us.anthropic.claude-haiku-4-5`), `CIC_API_EVENTS_DB` (default
`./cic_api_events.db`), `CIC_API_USAGE_DB` (default `./cic_api_usage.db`),
`CIC_API_WORLDS_YAML` (default `records/worlds`, a directory - one file per
world since the Library Access Gate registry split), `CIC_API_DEFAULT_WORLD_KEY`
(default `fix`; note that a session must NAME its world —
`POST /api/session` with no `world_key` is refused, so the default is not
reachable through the API), and `CIC_ENFORCE_ADMISSION` — the
doors-open switch (`"1"` = only admitted/open worlds are listed or seated;
`"0"` = today's declared deferral, see render.yaml's own comment). This is
the config surface for the running service; it lives here so it stays
documented.

To run the app locally with no model calls and no spend, use the no-spend dev server instead:
`uvicorn engine.api.dev_server:build_dev_app --factory --port 8000` (`engine/api/dev_server.py`). It stands a
fixed fake in for both model roles and serves a real compiled world package.

The real app's model client is built unguarded only on Render (where
`RENDER` is set). Started anywhere else, `engine.api.app` needs
`--live-test` and `--cap-usd`, like every other command that calls a model.

`CIC_API_ANON_CAP_ENABLED` (`engine/api/anon_cap.py`'s own module
docstring has the full rationale):
`"1"` issues the signed visitor cookie. The free allowance and the usage
dashboard's unique-visitor count are keyed on it. It sets no daily limit on
conversations or messages; burst rate stays with `ratelimit.py`'s per-IP
limiter. On in both `render.yaml` services. Turning it on **requires**
`CIC_API_ANON_VISITOR_SECRET` (any random string — signs the visitor cookie)
to already be set — without it, `create_app` raises at construction time and
the process never comes up at all (not a graceful "feature disabled"
fallback). Set both together, never the flag alone.

## Pinning `CIC_API_SAFETY_MODEL_PATTERN` (Stage 0d, Build-Plan.md)

Left at its code default, `CIC_API_SAFETY_MODEL_PATTERN` is a loose
substring pattern (`us.anthropic.claude-haiku-4-5`) that
`engine.provider.bedrock.resolve_model_id` matches against whatever
inference profiles actually exist in the account at deploy time. That is
right for a pattern nothing has ever validated against a specific dated
profile — but the safety classifier *has*: `engine/m5/safety_script_run.py`
runs a real, credentialed, by-hand battery (`--all` runs every committed
batch and prints one combined tally against the eventual ~19/20 floor;
never run in CI, never automated) and scores it against a reasoned expected
classification per scenario. A loose pattern could silently start
resolving to a newer dated profile between one tally and the next, meaning
production would run a model version the battery never actually scored.

`render.yaml`'s two services (`cic-engine`, `cic-engine-staging`) both pin
`CIC_API_SAFETY_MODEL_PATTERN` to the exact resolved profile id the last
tally ran against instead — `resolve_model_id` still requires exactly one
live match, so an exact id is refused loudly the day it stops existing in
the account, rather than drifting quietly. **Repin only alongside a fresh
`--all` tally**, never on its own: run

```bash
python -m engine.m5.safety_script_run --region us-east-1 --all
```

by hand with a real credential, confirm the printed tally, then update
both `render.yaml` env-var blocks to the run's own `model_id` and log the
tally's report path with the feature notes in
`Build/Ministry/Features/Conversation-Transparency-Engine/`. If the currently-pinned id and the last tally's
own `model_id` ever disagree, escalate to the project lead; do not repin
quietly.

## Endpoints

```bash
# Create a session (world_key optional, defaults to "fix")
curl -s -X POST localhost:8000/api/session -H "Content-Type: application/json" \
  -d '{"world_key": "fix"}'
# -> {"session_id": "...", "session_code": "XXXX-XXXX-XXXX-XXXX-XXXX-XXXX-XX"}

# Send a message (session_code from above, as the Authorization header)
curl -s -X POST localhost:8000/api/session/<session_id>/message \
  -H "Authorization: Session <session_code>" -H "Content-Type: application/json" \
  -d '{"text": "Who was Jesus to your people?"}'

# The same message as an event stream (needs CIC_API_STREAMING on)
curl -sN -X POST localhost:8000/api/session/<session_id>/message \
  -H "Authorization: Session <session_code>" -H "Content-Type: application/json" \
  -H "Accept: text/event-stream" -d '{"text": "Who was Jesus to your people?"}'
# -> event: sentence / data: {"index", "speaker", "lead", "text", "text_start", "text_end", "elements", "cards"}
#    event: done     / data: {...}           (the finished turn)

# Read the transcript so far
curl -s localhost:8000/api/session/<session_id>/transcript \
  -H "Authorization: Session <session_code>"

# Diagnostic only, table sessions: every round_closed event's own payload
# (reason, turns, governance, and selector_reason when the close was a
# genuine model decision rather than the cap or floor_unmet_exhausted)
curl -s localhost:8000/api/session/<session_id>/round-close-reasons \
  -H "Authorization: Session <session_code>"

# Liveness check (no downstream calls); Render's health check uses this one
curl -s localhost:8000/health

# Deeper read-only check: both databases answer and every pinned world package
# loads. No model call. 503 if anything fails. tools/live_watch.py reads it.
curl -s localhost:8000/health/deep
```

## Feedback

`CIC_API_FEEDBACK_DB` (default `./cic_api_feedback.db`) is the feedback store, backed up daily with the other
databases. `POST /api/session/<id>/feedback` takes a like or a flag on one Representative reply (`kind`,
`turn_index` as the reply's position in the transcript, `sentence_index`, `reason`, `text`, `email`) with the
session's own code; the server reads the record ids and confidence tags from the stored reply and keeps no reply
text. `POST /api/feedback` takes a comment (`page`, `text`, `quote_consent`, `first_name`, `email`) from the app or
from the public sites, whose origins are listed, comma-separated, in `CIC_API_SITE_ORIGIN` (falling back to `CIC_DEEPER_SITE_ORIGIN`). The same
route takes a page like (`kind: like`, `page`) or a page report (`kind: report`, `page`, `reason` of `accuracy` or
`craft`, `text` up to 600 characters, optional `email`); a page id is up to 120 characters from `A-Za-z0-9/_.:-`. A
report waits in the queue; a page like never does and is deleted after 90 days.
`GET /api/admin/feedback?status=open|closed` and `POST /api/admin/feedback/<id>/close` (`outcome`, `note`) are
the operator's queue, on the dashboard; closing clears the email, and closed items are deleted after 90 days.

## Streaming

By default a message returns one JSON response. With `CIC_API_STREAMING` on,
a client that sends `Accept: text/event-stream` gets a `sentence` event for
each sentence as the voice finishes it (`engine/m4/sentence_stream.py`), then a
`done` event carrying the same body the JSON response would have. A sentence
event carries the display text before it (`lead`), its own text and offsets in
the finished reply, and the quote and story marks the finished plan gives it,
with their source cards. Term and figure marks, the mark cap, and citations
added by attachment arrive in `done`, whose plan is authoritative. A failure
after the stream began is an `error` event: `{code, status, detail}`, where
`detail` is the string the JSON response would carry and `code` is stable
(`invalid_session`, `session_closed`, `message_too_long`, `round_open`,
`advance_in_flight`, `no_open_round`, `duplicate_message`, `world_unavailable`,
`provider_failed`, `internal`).

Interview turns and Table seats stream, on `/message` and on `/continue`. On
a Table seat the seat-identity guard reads each sentence before release: a
catch in the first sentence shows nothing and regenerates the seat's turn as
before; a catch after sentences were shown ends the turn at its last shown
sentence, and the Facilitator's seat-correction line follows it. A
Facilitator turn, a bridge turn, a first other-tradition ask with
self-revision on, and any turn with an enforcement flag on return whole.

## What to know when testing

- **The Facilitator's own turns are placeholder text.** All seven routing
  actions have content, but `engine/m4/facilitator_turns.py` carries a craft
  note saying so plainly: the strings are honest and minimal, and they are
  not finished participant-facing text.
- **Track B does not act on its accumulator.** `safety_state` events are
  written and the accumulator folds and survives resume, but
  no threshold reads it — Track B still fires on a single
  `HARMFUL_DYNAMIC_SIGNAL`, and the sealed safety call is still given an
  empty window and an empty accumulator.
- **This tool bypasses the registry's `built` vs `admitted`/`open`
  distinction** for testing purposes. It must never be treated as, or reused
  as, a participant-facing gate.
