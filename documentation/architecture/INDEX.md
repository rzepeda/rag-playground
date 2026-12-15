# Accepted architectural decisions

Only accepted records are binding. Drafts and rejected alternatives are retained separately.

| ID | Title | Description |
|---|---|---|
| [ADR-001](accepted/ADR-001.json) | Independent application repository | Maintain RAG Playground in its own repository and release lifecycle, separate from RAG Factory. |
| [ADR-002](accepted/ADR-002.json) | RAG Factory owns RAG behavior | Consume RAG Factory through its interfaces; do not reproduce its algorithms or access its index databases directly. |
| [ADR-003](accepted/ADR-003.json) | Native web frontend | Use plain HTML, CSS and native JavaScript ES modules without React or TypeScript. |
| [ADR-004](accepted/ADR-004.json) | Frontend separation of responsibilities | Separate semantic HTML, CSS styling, JavaScript interactions, application state and HTTP API communication. |
| [ADR-005](accepted/ADR-005.json) | Python backend using FastAPI | Use FastAPI as the Python application backend and serve native static frontend assets and the application API from the same origin. |
| [ADR-006](accepted/ADR-006.json) | Server Manager deployment | Deploy using the existing Server Manager, its deploy.yml contract, Caddy routing, GHCR and container lifecycle. |
| [ADR-007](accepted/ADR-007.json) | Server App Starter deployment conventions | Use Server App Starter as the deployment and CI/CD guideline, adapting it for a native web frontend and Python backend. |
| [ADR-008](accepted/ADR-008.json) | Cloudflare Tunnel and Google authentication | Expose the website via the existing Cloudflare Tunnel and Caddy path, with Google sign-in required. |
| [ADR-009](accepted/ADR-009.json) | Cloudflare Access authentication authority | Delegate authentication, access policies and session management to Cloudflare Access using Google as identity provider. |
| [ADR-010](accepted/ADR-010.json) | MATMA JavaScript verification | Apply MATMA JS to native JavaScript source and tests, including public-symbol mirroring, centralized strict mocks and persisted impact analysis. |
| [ADR-011](accepted/ADR-011.json) | MATMA Python verification | Apply MATMA PY to backend modules, mirrored tests and centralized mocks; use the four verification tiers. |
| [ADR-012](accepted/ADR-012.json) | Monkey Skills requirements and ADR management | Maintain canonical JSON requirements and ADRs with indexes, lifecycle directories and upstream templates. |
| [ADR-013](accepted/ADR-013.json) | Independent indexing and retrieval operations | Expose indexing and retrieval as independent operations with selectable modes; compatible indexes can be reused. |
| [ADR-014](accepted/ADR-014.json) | Persistent job execution lifecycle | Persist job state and outcomes independently of browser sessions and application process restarts. |
| [ADR-015](accepted/ADR-015.json) | External runtime configuration and secrets | Keep deployment-specific configuration and credentials external to source and images using Server Manager conventions. |
| [ADR-016](accepted/ADR-016.json) | Application execution history persistence | Persist application-owned job, retrieval, comparison and evaluation records beyond container replacement. |
| [ADR-017](accepted/ADR-017.json) | CI/CD verification and release gate | Require passing automated tests for the exact revision before building its Docker image and publishing it to GHCR. |
| [ADR-018](accepted/ADR-018.json) | Isolated development and production environments | Maintain separate development and production deployments, configuration, credentials and application/RAG data resources. |
| [ADR-019](accepted/ADR-019.json) | Version-pinned unified Python integration | Install RAG Factory as a Python dependency pinned to a full Git commit SHA and access its unified pipeline through a Playground adapter. |
| [ADR-020](accepted/ADR-020.json) | Strategy input preparation boundary | Playground submits document text, identity and provenance. RAG Factory owns every indexing strategy and derives all strategy-specific inputs internally. |
| [ADR-021](accepted/ADR-021.json) | Service Controller models and deployment storage | Use Service Controller defaults with per-experiment model overrides and deployment-configured storage. |
| [ADR-022](accepted/ADR-022.json) | Regression resource isolation | Reuse compatible isolated regression resources and reject overlapping runs. |
| [ADR-023](accepted/ADR-023.json) | Server-side live-service verification command | Provide an operator-invoked command in the deployed application to run real configured service and strategy tests, following the Genaiflow live-test pattern. |
| [ADR-024](accepted/ADR-024.json) | Origin identity verification | Validate Access tokens in cloudflared and restrict origin access to the verified tunnel path. |
| [ADR-025](accepted/ADR-025.json) | Durable worker and recovery mechanism | Run FastAPI and a database-polling worker in one container. Restart both on failure and recover jobs under an advisory lock. |
| [ADR-026](accepted/ADR-026.json) | Application metadata storage technology | Store metadata in PostgreSQL and files on persistent Docker volumes. Server infrastructure handles backups and restoration. |
