# Plan: the first release, v0.1.0

Status: **agreed scope. Steps 1 and 2 are done; step 3 is in review.**

## Decided

| Question | Answer |
|---|---|
| What the release is | v0.1.0 **preview**: a Git tag and GitHub release of the source, **plus a Docker image**. |
| Printing | Not verified. The release does not wait for the test print, and says so. |
| pillow CVE-2026-137940 | Ignored by ID until a fixed release exists. |
| The fresh-clone check | Linux only for now. |

## Out of scope

The test print and the `VERIFY` values in `saal.yaml`, a second lab (#18),
login for network use, clips beyond the probe, fuller-page work beyond B0,
PyPI packaging, a hosted service.

## How each step goes

One pull request per step: **plan** (what changes and how it will be judged),
**implement**, **verify** (the checks in `AGENTS.md`, plus the step's own
"done when"). A step is finished when it is merged with CI green.

## Steps

### 1. Merge what is waiting

Done: #46, #45, #40 and #34 are merged, #36 went in through #47, and #41 was
closed as superseded by #46.

*Done when:* no pull request from before this plan is open and CI is green on
`main`.

### 2. A Docker image that is safe to run

- A committed `Dockerfile` and `.dockerignore`, replacing the snippet in
  `RUNNING.md`. That snippet binds `0.0.0.0`, which skips the `Host` check and
  makes keys, folders and uploads read-only; it installs a hand-written list of
  browser libraries and runs as root.
- The server needs a way to listen inside a container while keeping the `Host`
  check and editable settings, for a port published to `127.0.0.1` only. This
  is a security change: its own tests in `test_e2e.py`, and the default without
  a container stays as it is.
- Album, photographs and `keys.json` live in volumes, never in the image.
- Licence notices in the image (AGPL, Apache for `labs/`, reverse-geocoder
  LGPL, GeoNames CC BY).

*Done when:* from a clean machine, the documented `docker run` opens the
editor, saves a key, takes an upload, renders a PDF, and refuses a request
with a foreign `Host`.

### 3. The same book on every machine

Vendor open-licence fonts (WOFF2) and load them with `@font-face`.
`style.css` asks for Charter and Carlito and falls back to whatever the machine
has, so a container reflows every caption. Comes before the image is published.

*Done when:* the calibration book embeds the same fonts on a bare container and
on a desktop.

### 4. One real album on a real model

Needs the owner: a key and 30–100 own photographs, run from a clean clone
following `RUNNING.md`. No test calls a real model, and `anthropic` moved from
2.8 to 2.18 (checked against a fake endpoint only). Problems that block a user
are fixed before the tag; the rest become issues.

*Done when:* a proof PDF and both export PDFs come out, and the findings are
written down.

### 5. Say what it is

- `README.md`: pictures of spreads from the demo album, the preview status, and
  a state table that is current.
- `CHANGELOG.md` with the 0.1.0 entry and known limits: never printed, Saal
  only, no login, Windows and macOS not checked by CI.
- `SECURITY.md`: the supported-versions table names 0.1.x.
- `PLAN.md`: replace the "Stack" and "Architecture" sections that describe
  things never built.

*Done when:* every command in `RUNNING.md` has been run again from a clean
clone.

### 6. Release

- A workflow on `v*` tags: run CI's checks, build the image, smoke-test it,
  push it (amd64 and arm64) to `ghcr.io/zioalex/impaginai`, create the GitHub release as a
  pre-release.
- Owner: branch protection on `main` requiring `ci-ok`, secret scanning with
  push protection, private vulnerability reporting, a repository description
  and topics, and making the package public after its first push.
- Tag `v0.1.0`.

*Done when:* someone who did not build it pulls the image and gets a proof PDF
from the demo photographs.

## Worth fixing, not blocking

- Dependabot raises the floors in `requirements.txt` with every upgrade (#45
  did, and left the "verified" comments behind). Floors are meant to be the
  oldest supported version: set `versioning-strategy: increase-if-necessary`
  and restore them.
- A test in `test_pages.py` or `test_loop.py` tries to reach `openrouter.ai`,
  although tests are meant to run with no network.
- Run macOS and Windows once by hand (`workflow_dispatch`, pause removed)
  before tagging.
- Close or narrow #20: the GeoNames list it proposed is built.
