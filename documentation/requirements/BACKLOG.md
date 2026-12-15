# Requirements backlog

Canonical JSON records; ready means sufficiently specified, not implemented or human-accepted. Drafts have open questions. Dependencies may still need implementation or verification. See the [MVP sprint](SPRINT.md) for selection, order and blockers.

| ID | Title | Description | Priority | Status |
|---|---|---|---|---|
| [REQ-001](backlog/REQ-001.json) | Authenticate with Google | Access the application using Google through Cloudflare Access. | Not set | ready |
| [REQ-002](backlog/REQ-002.json) | Restrict application access | Allow only authorized identities to reach protected resources. | Not set | ready |
| [REQ-003](backlog/REQ-003.json) | Discover available RAG capabilities | Match Playground’s strategy dependency mapping to available services and storage. | Not set | ready |
| [REQ-004](backlog/REQ-004.json) | Manage source corpora | Register and select datasets without corpus exploration. | Not set | ready |
| [REQ-005](backlog/REQ-005.json) | Select indexing modes | Choose independent named indexing modes. | Not set | ready |
| [REQ-006](backlog/REQ-006.json) | Execute indexing | Submit source documents directly to RAG Factory for each selected indexing mode. | Not set | ready |
| [REQ-007](backlog/REQ-007.json) | Monitor indexing progress | Inspect durable indexing progress without fabricated percentages. | Not set | ready |
| [REQ-008](backlog/REQ-008.json) | Incremental indexing | Default to incremental updates when supported and offer a clean rebuild for experiments. | Not set | ready |
| [REQ-009](backlog/REQ-009.json) | Select retrieval modes | Choose ready retrieval modes independently of indexing. | Not set | ready |
| [REQ-010](backlog/REQ-010.json) | Execute retrieval queries | Execute named retrieval modes without forced indexing or answer generation. | Not set | ready |
| [REQ-011](backlog/REQ-011.json) | Display retrieval results and provenance | Expose actual returned hits and source references without inventing scores. | Not set | ready |
| [REQ-012](backlog/REQ-012.json) | Compare retrieval modes | Compare independent strategy runs with controlled inputs. | Not set | ready |
| [REQ-013](backlog/REQ-013.json) | Configure retrieval parameters | Accept bounded parameters supported by the selected strategy. | Not set | ready |
| [REQ-014](backlog/REQ-014.json) | Execute benchmark query sets | Run repeatable evaluations on versioned queries and relevance judgments. | Not set | ready |
| [REQ-015](backlog/REQ-015.json) | Calculate evaluation metrics | Measure retrieval quality independently of generation and software tests. | Not set | ready |
| [REQ-016](backlog/REQ-016.json) | Record performance measurements | Record measurable operation durations and actual provider telemetry. | Not set | ready |
| [REQ-017](backlog/REQ-017.json) | Maintain execution history | Persist job and experiment provenance beyond container replacement. | Not set | ready |
| [REQ-018](backlog/REQ-018.json) | Export experiment results | Export recorded indexing outcomes and ordered retrieval results as JSON. | Not set | ready |
| [REQ-019](backlog/REQ-019.json) | Report service availability | Check services on configuration load and manual refresh, then update health from execution evidence. | Not set | ready |
| [REQ-020](backlog/REQ-020.json) | Cancel running operations | Allow safe cancellation without misrepresenting external side effects. | Not set | ready |
| [REQ-021](backlog/REQ-021.json) | Recover or report interrupted jobs | Mark interrupted jobs and let users restart from scratch. | Not set | ready |
| [REQ-022](backlog/REQ-022.json) | Deploy through Server Manager | Package and deploy separate environments using existing infrastructure. | Not set | ready |
| [REQ-023](backlog/REQ-023.json) | Run full live-service verification on the server | Provide a Genaiflow-style operator command for real services and RAG strategies. | Not set | ready |
| [REQ-024](backlog/REQ-024.json) | Automated verification and release evidence | Require passing automated tests for production deployment and recommend live verification. | Not set | ready |
| [REQ-025](backlog/REQ-025.json) | Configure services, models and storage | Use Service Controller defaults with per-experiment model overrides and deployment-configured storage. | Not set | ready |
| [REQ-026](backlog/REQ-026.json) | Index text with specialized RAG Factory strategies | Enable specialized indexing modes independently as RAG Factory supports raw text. | Not set | ready |
