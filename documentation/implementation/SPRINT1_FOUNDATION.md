# Sprint 1 — foundation implementation slice

Scope: initial implementation of REQ-022, REQ-001/002 origin integration,
and REQ-004 corpus registration, plus persistent metadata and worker scaffolding.
This is **not** the completed sprint and does not establish acceptance evidence.

## Operator provisioning — fail closed until verified

1. Install dev and production contracts in separate Server Manager app folders
   as `deploy.yml`: use repository `deploy.dev.yml` for dev and `deploy.yml`
   for production. Keep `public.enabled: false` until boundary verification.
2. Create `rag_playground_dev` and `rag_playground_prod` with different
   database users and least-privilege credentials. Manually apply
   `sql/001_initial.sql` in each database; do NOT automate migrations.
   For regression, provision separate schema/role inside dev.
3. Mount distinct persistent writable storage paths as `/data`; set ownership
   for UID 10001. Use independent secrets files under
   `/server/secrets/rag-playground-dev.env` and
   `/server/secrets/rag-playground-prod.env`.
4. Configure `DATABASE_URL`, `PLAYGROUND_DATA_DIR=/data`,
   `PLAYGROUND_PUBLIC_ORIGIN=https://<exact-host>`, a random
   32+-character `PLAYGROUND_ORIGIN_KEY` and a distinct numeric
   `PLAYGROUND_WORKER_LOCK_KEY` per environment.
5. Configure Google authentication and identity authorization in Cloudflare
   Access. Configure **Protect with Access** in cloudflared for the exact
   application audience and team, on all application and API paths.
6. A trusted Caddy boundary MUST remove client-supplied
   `X-Playground-Origin-Key` and `X-Playground-Verified-Email` and
   overwrite them with the operator-provisioned secret and **verified**
   Cloudflare identity. Do not trust forwarded identity from arbitrary requests.
   The current Server Manager generates simple public routes without this
   identity rewrite or private-route enforcement. This host integration remains
   a blocker; DO NOT set `public.enabled: true` merely to see the UI.
7. Ensure Caddy and the application are not accessible through host-published
   ports, alternate hostnames, direct LAN or unauthenticated Docker peers.
   Check direct-origin attempts with spoofed headers, absent/malformed tokens
   and forged Host/Origin before exposure; verify both page and API denial.
   Reject tunnel bypasses and verify CSRF same-origin writes.
8. Verify image startup and database migrations, corpus upload/select, volume
   survival and the existing Server Manager contract behavior on the homeserver.
   An authenticated `/health` route exists, but has no public bypass.

## Current limitations

- Google sign-in UI is delegated to Cloudflare; no application OAuth flow.
- The worker currently obtains the session advisory lock, marks stale running
  jobs interrupted and holds the connection. It **does not dispatch pending
  jobs** until RAG Factory integration is implemented.
- `execution_job` is a persistence foundation only. No execution API,
  retrieval, comparison, timing or real engine capability claims yet.
- CI installs pinned MATMA Python and JavaScript revisions, generates indexes,
  validates and queries their impact metadata, and runs authored mirrored tests,
  a business test and an isolated PostgreSQL regression before publishing.
  Coverage is initial, not exhaustive: worker/supervisor mirrors and browser
  workflow tests remain outstanding. CI results must be checked separately.
- No live tests have been executed on the homeserver. All acceptance criteria
  remain pending operator evidence.
- Source files are immutable, UUID-addressed and stored on mounted volumes;
  metadata records live in PostgreSQL. Backups are external infrastructure's
  responsibility, not the application.
