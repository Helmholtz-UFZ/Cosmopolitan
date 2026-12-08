# Knowledge Log

Chronological history of important updates to [`knowledge/`](index.md). Record new pages, major
restructures, substantial revisions, and ingestion of raw material that changes the knowledge
model. Newest entries go at the top.

## Entry format

```md
## YYYY-MM-DD

- Added `path/to/file.md` — short note on what was added and why.
- Updated `path/to/file.md` — short note on what changed.
```

## 2026-12-08

- Updated `knowledge/systems/timeio-integration.md` — `check_things()` logs unregistered Things
  and continues instead of raising `ValueError`; register them on `/sensor_management`.

## 2026-11-03

- Updated `knowledge/systems/timeio-integration.md` — the device registry is the `timeio_info`
  table; the hard-coded dictionaries and `timeio_info.py` are gone.

## 2026-11-02

- Updated `knowledge/systems/job-lifecycle.md` — lost job runs: submit queues through
  `job_run.mark_queued`, the claim drops redeliveries (no mails), the framework sweep ends runs
  with a stale heartbeat as FAILED (ADR 0004 in cosmo-ecosystem); the `heartbeat_at` column must be
  on `somweb_prod` before the deploy.

## 2026-10-30

- Updated `knowledge/systems/cosmo-ecosystem-boundary.md` — the two-engine section is
  replaced by the current state (`PostgresManager(DbManager)`, one engine; two Celery
  clients remain); `files_route.py` is gone and `error_handling.py` delegates to the
  framework; the import table and the navbar-callback section match the framework `job-pages`
  branch, to be released as v0.13.0.

## 2026-10-21

- Updated `knowledge/systems/cosmo-ecosystem-boundary.md` — job retention and deletion now
  come from `cosmo_ecosystem.job_retention`; "Delete"/"Clean" no longer keep the
  job-management page local.

## 2026-08-06

- Added `knowledge/systems/cosmo-suite-boundary.md` — the split between this app and the
  shared framework after Slice 1/1b: what is imported, what deliberately stays local, the
  two-engines-one-Postgres transitional state and why it is safe, and the framework
  callbacks that register on import.
- Updated `knowledge/systems/job-lifecycle.md` — the unconsumed `test` queue is fixed
  (worker now listens on it); noted that `test_background_job_manager.py` bypasses
  `submit_test_task()`, which is why the suite never caught it.

## 2026-06-17

- Created `knowledge/index.md` and `knowledge/log.md` — established the knowledge layer.
- Added `knowledge/systems/job-lifecycle.md` — the end-to-end prediction-job flow and Celery/Beat setup.
- Added `knowledge/systems/soil-moisture-prediction.md` — the external SMP library and the input assumptions guarded by `test_smp_assumptions.py`.
- Added `knowledge/systems/timeio-integration.md` — CRNS data acquisition from the TimeIO / STA API.
- Added `knowledge/concepts/dynamic-forms.md` — Pydantic-model-driven form generation via `dash-form-factory`.
