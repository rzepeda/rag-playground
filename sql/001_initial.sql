-- Apply manually, once per environment, to its dedicated PostgreSQL database.
-- No application startup migrations; use a dedicated deployment role.
BEGIN;
CREATE TABLE corpus (
    id uuid PRIMARY KEY,
    name text NOT NULL CHECK (length(name) BETWEEN 1 AND 120),
    created_by text NOT NULL,
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE TABLE corpus_revision (
    id uuid PRIMARY KEY,
    corpus_id uuid NOT NULL REFERENCES corpus(id),
    revision_number integer NOT NULL CHECK (revision_number > 0),
    created_at timestamptz NOT NULL DEFAULT now(),
    UNIQUE(corpus_id, revision_number)
);
CREATE TABLE source_document (
    id uuid PRIMARY KEY,
    revision_id uuid NOT NULL REFERENCES corpus_revision(id),
    filename text NOT NULL,
    sha256 char(64) NOT NULL,
    size_bytes bigint NOT NULL CHECK (size_bytes > 0),
    storage_path text NOT NULL UNIQUE,
    UNIQUE(revision_id, filename)
);
CREATE TABLE execution_job (
    id uuid PRIMARY KEY,
    submitted_by text NOT NULL,
    operation text NOT NULL CHECK(operation IN ('index', 'retrieve', 'compare', 'evaluate')),
    status text NOT NULL DEFAULT 'pending'
        CHECK(status IN ('pending', 'running', 'completed', 'failed', 'interrupted')),
    corpus_revision_id uuid NOT NULL REFERENCES corpus_revision(id),
    mode text NOT NULL,
    configuration jsonb NOT NULL DEFAULT '{}'::jsonb,
    engine_revision text,
    result jsonb,
    artifact_id text,
    error_message text,
    created_at timestamptz NOT NULL DEFAULT now(),
    started_at timestamptz,
    finished_at timestamptz,
    duration_ms double precision CHECK(duration_ms IS NULL OR duration_ms >= 0)
);
CREATE INDEX execution_job_queue ON execution_job(status, created_at);
COMMIT;
