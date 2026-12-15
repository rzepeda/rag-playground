# RAG Playground

Independent native web application for indexing and retrieval experiments using RAG Factory.

## Current implementation

Sprint 1 is underway. The first foundation slice supplies:

- FastAPI backend and vanilla HTML/CSS/ES-module UI.
- Protected UI/API endpoints, with Google sign-in delegated to Cloudflare Access.
- Versioned UTF-8 text corpus registration and selection backed by PostgreSQL and persistent volumes.
- Dedicated worker bootstrap, PostgreSQL advisory lock, interrupted-job recovery and supervised processes.
- Server Manager deployment manifests for dev and production.
- Versioned SQL migrations applied **manually**, no Alembic.
- Automated smoke tests and a verification-before-image-publication workflow on pushes to dev/main.

**Not yet operational:** RAG Factory adapters, indexing, retrieval, comparisons and live strategy verification. No homeserver acceptance evidence has been collected.

## Deployment safety

Both deployment contracts ship with `public.enabled: false`. **Do not expose the application** until Cloudflare Protect with Access, verified proxy header overwrite and direct-origin isolation are configured and verified. A default Server Manager Caddy route is insufficient. Provision the database, storage, worker lock and origin secret separately per environment.

See [Sprint 1 foundation setup and blockers](documentation/implementation/SPRINT1_FOUNDATION.md) before deploying.

## Engineering sources of truth

- [MVP sprint](documentation/requirements/SPRINT.md)
- [Requirements backlog](documentation/requirements/BACKLOG.md)
- [Accepted architectural decisions](documentation/architecture/INDEX.md)
- [Engineering workflow](AGENTS.md)
