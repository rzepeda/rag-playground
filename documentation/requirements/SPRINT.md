# Sprint 1 · MVP

An authorized user can register a text corpus, build an index and compare two compatible retrieval modes on the same corpus revision without reindexing. The user can inspect the sources, timing and outcome of each run after a container replacement.

## Work order

Start with deployment isolation, sign-in, corpus registration and timing. Resolve the engine contract in parallel before committing to the demo modes. The order below respects requirement dependencies. Ready describes specification quality only.

| Step | Requirement | Outcome | Status | Depends on |
|---|---|---|---|---|
| 1 | [REQ-022](backlog/REQ-022.json) | Package and deploy separate environments using existing infrastructure. | ready | ADR-006, ADR-007, ADR-008, ADR-015, ADR-018 |
| 2 | [REQ-001](backlog/REQ-001.json) | Access the application using Google through Cloudflare Access. | ready | ADR-008, ADR-009 |
| 3 | [REQ-002](backlog/REQ-002.json) | Allow only authorized identities to reach protected resources. | ready | REQ-001, ADR-009, [ADR-024](../architecture/accepted/ADR-024.json) |
| 4 | [REQ-004](backlog/REQ-004.json) | Register and select datasets without corpus exploration. | ready | ADR-015, ADR-016 |
| 5 | [REQ-017](backlog/REQ-017.json) | Persist job and experiment provenance beyond container replacement. | ready | ADR-014, ADR-016, [ADR-026](../architecture/accepted/ADR-026.json) |
| 6 | [REQ-016](backlog/REQ-016.json) | Record measurable operation durations and actual provider telemetry. | ready | ADR-016 |
| 7 | [REQ-003](backlog/REQ-003.json) | Match Playground’s strategy dependency mapping to available services and storage. | ready | [ADR-019](../architecture/accepted/ADR-019.json) |
| 8 | [REQ-005](backlog/REQ-005.json) | Choose independent named indexing modes. | ready | REQ-003, REQ-004, ADR-013 |
| 9 | [REQ-021](backlog/REQ-021.json) | Mark interrupted jobs and let users restart from scratch. | ready | ADR-014, [ADR-025](../architecture/accepted/ADR-025.json) |
| 10 | [REQ-006](backlog/REQ-006.json) | Submit source documents directly to RAG Factory for each selected indexing mode. | ready | REQ-005, REQ-021, ADR-013, [ADR-020](../architecture/accepted/ADR-020.json) |
| 11 | [REQ-007](backlog/REQ-007.json) | Inspect durable indexing progress without fabricated percentages. | ready | REQ-006, ADR-014 |
| 12 | [REQ-009](backlog/REQ-009.json) | Choose ready retrieval modes independently of indexing. | ready | REQ-003, ADR-013 |
| 13 | [REQ-013](backlog/REQ-013.json) | Accept bounded parameters supported by the selected strategy. | ready | [ADR-019](../architecture/accepted/ADR-019.json) |
| 14 | [REQ-010](backlog/REQ-010.json) | Execute named retrieval modes without forced indexing or answer generation. | ready | REQ-009, REQ-013, ADR-013, [ADR-019](../architecture/accepted/ADR-019.json) |
| 15 | [REQ-011](backlog/REQ-011.json) | Expose actual returned hits and source references without inventing scores. | ready | REQ-010, ADR-002 |
| 16 | [REQ-012](backlog/REQ-012.json) | Compare independent strategy runs with controlled inputs. | ready | REQ-010, REQ-011, REQ-016 |
| 17 | [REQ-023](backlog/REQ-023.json) | Provide a Genaiflow-style operator command for real services and RAG strategies. | ready | ADR-023, [ADR-022](../architecture/accepted/ADR-022.json), REQ-022 |

## Implementation checks

- **REQ-003 / ADR-019** — Resolve services through Service Controller and databases and other storage from deployment configuration. Check Playground’s dependency mapping against the imported RAG Factory revision. Verify provider readiness, compatible artifacts and parameter bounds separately. Identify a text indexing path and two retrieval modes that can use the resulting artifacts. Treat missing evidence as unknown. If no such combination exists, report the gap before promising comparison.
- **REQ-021 / ADR-025** — Users restart interrupted jobs from scratch. Verify that either process failing triggers a container restart. The worker must acquire the advisory lock before recovery and keep partial artifacts unavailable.
- **REQ-006 / ADR-020** — Pass source documents directly to RAG Factory. Publish a distinct artifact per successful execution and mode. Preserve earlier indexes. Keep service-compatible modes visible but disabled until the engine can index text. Release can proceed with a subset of indexing modes. REQ-026 covers enabling additional modes independently as engine support becomes available.
- **Deployment and persistence** — Verify tunnel enforcement and rejection of direct origin requests (ADR-024) before exposing routes. Verify that PostgreSQL records and files on persistent volumes remain linked after container replacement (ADR-026). Server infrastructure handles backups and restoration. Apply ADR-022 isolation and single-run rules before live verification.

## MVP demonstration

1. Deny unauthorized page and API requests. Sign in with an authorized Google identity and register a versioned text fixture. Reject an invalid upload.
2. Start indexing, reconnect and inspect the same job. Verify that failed or interrupted output cannot be selected as a completed index.
3. Run a standalone query against a compatible index. Compare two modes with the same query, corpus revision and result limit. Show returned hits, source references and measured durations. Make any input mismatch or individual failure visible.
4. Replace the application container and reopen the recorded runs. Check their identities, revisions, modes, outcomes and available artifact references.
5. Collect MATMA evidence throughout development. Have the operator run REQ-023 on the homeserver with isolated regression resources. Review logs and coverage gaps separately from retrieval quality. Keep private services out of ordinary CI.

## Deferred

Incremental indexing (008), benchmark sets and quality metrics (014–015), export (018), standalone health reporting (019), cancellation (020), release automation (024), service configuration (025) and specialized indexing from text (026) stay in the [backlog](BACKLOG.md). This sprint targets a working development deployment. Automated tests must pass before Docker image build and GHCR publication on both branches. Live checks are advisory. CI runs on every push to `dev` or `main`. Operators read live JSON reports and logs directly on the homeserver filesystem.
