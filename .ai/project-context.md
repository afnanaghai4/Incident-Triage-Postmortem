# Project Context - Incident Triage & Postmortem Agent

## 1. Project Purpose

**Incident Triage & Postmortem Agent** is a full-stack AI agent application for analyzing production incidents from uploaded operational evidence.

The app lets a user create an incident, provide logs, alerts, timeline notes, customer impact notes, and optional runbooks, then run an agentic analysis workflow. The agent reconstructs the incident timeline, identifies likely root-cause candidates, recommends next actions, and drafts an evidence-backed postmortem.

Primary goal:
- Demonstrate production-style agentic AI skills with LangGraph, LangChain, FastAPI, structured outputs, PostgreSQL persistence, observability, tests, Dockerized local development, and a practical dashboard.

Key functionality planned for MVP:
- Incident creation and saved incident history
- Upload or paste incident inputs
- LangGraph workflow for multi-step incident analysis
- Timeline reconstruction from mixed evidence
- Root-cause hypothesis generation and ranking
- Mitigation/action recommendations
- Evidence-backed postmortem draft
- Run trace visibility for workflow nodes
- OpenAI-backed incident analysis with evidence-grounded outputs

## 2. Current Tech Stack

### Frontend
- **Framework**: React with Vite
- **Language**: TypeScript
- **Styling**: CSS or a lightweight component style layer to be chosen during implementation
- **Dashboard Views**: Incident list, incident detail, timeline, triage results, postmortem, run trace
- **API Client**: Fetch-based client targeting FastAPI endpoints

### Backend
- **Framework**: FastAPI
- **Language**: Python
- **Agent Orchestration**: LangGraph
- **LLM Utilities**: LangChain where useful for model wrappers, prompts, and structured output helpers
- **Database**: PostgreSQL for MVP and production-like local development
- **ORM**: SQLAlchemy
- **Migrations**: Alembic
- **Background Work**: FastAPI background tasks for v1
- **Parsing**: Python built-ins, regex, timestamp parsing, and optional `dateparser`
- **LLM Mode**: OpenAI required for analysis through `.env`

### Infrastructure
- **Local Orchestration**: Docker Compose
- **Deployment Target**: Local/demo deployment first
- **External Integrations**: None in v1
- **CI/CD**: GitHub Actions should be added in v1 for linting, tests, and build checks

## 3. Repository Structure

Current repository state is early scaffold stage. Existing files:

```text
Incident-Triage-Postmortem/
+-- .ai/
|   +-- project-context.md
+-- customer-feedback-agent-context.md
+-- LICENSE
+-- README.md
```

Planned MVP structure:

```text
Incident-Triage-Postmortem/
+-- .github/
|   +-- workflows/
|       +-- ci.yml
+-- .ai/
|   +-- project-context.md
+-- backend/
|   +-- app/
|   |   +-- main.py
|   |   +-- api/
|   |   +-- core/
|   |   +-- db/
|   |   +-- models/
|   |   +-- schemas/
|   |   +-- services/
|   |   +-- graph/
|   |   +-- tools/
|   |   +-- prompts/
|   |   +-- telemetry/
|   +-- alembic/
|   +-- tests/
|   +-- pyproject.toml
|   +-- Dockerfile
+-- frontend/
|   +-- src/
|   |   +-- components/
|   |   +-- pages/
|   |   +-- lib/
|   |   +-- types/
|   |   +-- test/
|   +-- package.json
|   +-- Dockerfile
+-- sample_data/
|   +-- demo_incident/
+-- docker-compose.yml
+-- .env.example
+-- README.md
```

## 4. Backend Architecture

The backend should be a modular FastAPI application with clear separation between API routes, persistence, parsing/evidence tools, LLM helpers, and LangGraph orchestration.

Core backend areas:

1. **Incident API**
   - Create incidents
   - List incidents
   - Retrieve incident details
   - Attach text/file inputs
   - Trigger analysis
   - Retrieve run traces

2. **Persistence**
   - PostgreSQL database for MVP
   - SQLAlchemy models for incidents, inputs, extracted events, analysis results, and graph traces
   - Alembic migrations for all schema changes
   - Database constraints and indexes for important query paths
   - Local file/text storage only; no cloud storage in v1

3. **Incident Tools**
   - Log parser
   - Timestamp extraction
   - Alert classifier
   - Timeline builder
   - Signal correlation
   - Root-cause hypothesis generator
   - Root-cause ranking/scoring
   - Mitigation recommendation
   - Evidence checker
   - Postmortem writer

4. **LangGraph Workflow**
   - Controlled workflow with explicit nodes and traceable state
   - Deterministic parsing and evidence extraction used before LLM reasoning
   - OpenAI calls used for analysis, hypothesis generation, recommendations, and postmortem drafting
   - Analysis endpoints should return a clean configuration error if `OPENAI_API_KEY` is missing

5. **Cross-Cutting Production Practices**
   - Pydantic request/response schemas for every public API contract
   - Centralized settings loaded from environment variables
   - Structured application logs
   - Request IDs or correlation IDs in logs and run traces
   - Clean error responses with no raw stack traces
   - Dependency injection for database sessions and service boundaries
   - External API clients wrapped behind interfaces so tests can mock them

Planned workflow:

```text
START
ingest_incident_inputs
route_by_input_type
extract_events
normalize_timestamps
build_timeline
correlate_signals
generate_root_cause_hypotheses
rank_hypotheses
recommend_actions
draft_postmortem
evidence_check
END
```

## 5. Frontend Architecture

The frontend should be a practical dashboard, not a marketing site. The first screen should support real incident workflow use.

Recommended views:

1. **Incident List**
   - Shows saved incidents with status, severity, affected service, and created date
   - Provides create incident action

2. **Incident Detail**
   - Shows incident metadata
   - Lets user upload or paste logs, alerts, timeline notes, impact notes, and runbook content
   - Provides Analyze action

3. **Timeline View**
   - Shows ordered incident events
   - Includes timestamp, source, service/component, severity, and evidence snippet

4. **Triage View**
   - Shows executive summary
   - Shows affected components
   - Shows root-cause hypotheses ranked by confidence
   - Shows evidence for each hypothesis
   - Shows recommended actions

5. **Postmortem View**
   - Shows draft sections:
     - What happened
     - Impact
     - Root cause
     - Detection
     - Resolution
     - Action items

6. **Run Trace View**
   - Shows LangGraph node status
   - Shows timing, errors, retries if any, and output previews

## 6. Backend API Surface

Planned API:

| Method | Path | Purpose |
|--------|------|---------|
| POST | `/incidents` | Create a new incident |
| GET | `/incidents` | List saved incidents |
| GET | `/incidents/{id}` | Get incident details and latest analysis |
| POST | `/incidents/{id}/inputs` | Add text or file input to an incident |
| POST | `/incidents/{id}/analyze` | Run the LangGraph analysis workflow |
| GET | `/incidents/{id}/trace` | Get node-level workflow trace |
| GET | `/health` | Health check |

Input types:
- `logs`
- `alerts`
- `timeline`
- `impact`
- `runbook`

Core response model should include:
- Incident summary
- Severity
- Affected services/components
- Ordered timeline
- Root-cause candidates with confidence and evidence
- Recommended mitigation actions with evidence
- Postmortem draft
- Evidence check warnings for unsupported or weak claims

## 7. Data Model

Planned entities:

**Incident**
- `id`
- `title`
- `status`
- `severity`
- `affected_service`
- `created_at`
- `updated_at`
- indexes on `status`, `severity`, and `created_at`

**IncidentInput**
- `id`
- `incident_id`
- `input_type`
- `filename`
- `source_label`
- `raw_text`
- `created_at`
- foreign key to `Incident` with cascade delete

**Event**
- `id`
- `incident_id`
- `input_id`
- `timestamp`
- `source_type`
- `service`
- `component`
- `severity`
- `message`
- `evidence_text`
- indexes on `incident_id`, `timestamp`, `source_type`, and `severity`

**AnalysisResult**
- `id`
- `analysis_run_id`
- `incident_id`
- `summary`
- `severity`
- `affected_components`
- `timeline`
- `root_cause_hypotheses`
- `recommended_actions`
- `postmortem`
- `evidence_check`
- `created_at`

**RunTrace**
- `id`
- `analysis_run_id`
- `node_name`
- `status`
- `started_at`
- `finished_at`
- `duration_ms`
- `error_summary`
- `input_preview`
- `output_preview`

Database standards:
- Use PostgreSQL in Docker Compose for local development and tests.
- Use Alembic migration files; do not rely on automatic schema synchronization.
- Store structured analysis fields as JSONB where appropriate.
- Keep raw uploaded/pasted content local and clearly scoped to incident records.
- Add created/updated timestamps where records are user-visible or operationally important.

## 8. LLM and Agent Behavior

The MVP uses OpenAI for analysis. `OPENAI_API_KEY` is required to run the incident analysis workflow.

Pre-LLM behavior:
- Parse uploaded or pasted evidence with Python tools
- Extract timestamps and candidate events
- Build timeline context with source metadata
- Preserve evidence snippets for traceability

OpenAI behavior:
- Used for summaries, root-cause hypotheses, action recommendations, and postmortem prose
- Must produce structured outputs
- Must not invent evidence
- Must cite or reference available evidence snippets where possible
- Must be wrapped behind a mockable service boundary in tests

No real OpenAI API calls should happen in automated tests.

## 9. Testing Structure

Backend tests:
- Parser tests for logs, alerts, timeline notes, impact notes, and runbooks
- Timestamp extraction and normalization tests
- Timeline ordering tests
- Root-cause hypothesis tests requiring evidence references
- Postmortem draft tests requiring expected sections
- Evidence checker tests for unsupported claims
- API tests for create/list/detail/input/analyze/trace flows
- Error handling tests for malformed or empty inputs
- Database integration tests against PostgreSQL, not SQLite
- Migration smoke test to confirm Alembic migrations apply cleanly

Frontend tests:
- Incident list renders saved incidents
- Incident creation form submits valid data
- Input upload/paste controls call the API correctly
- Analysis results render timeline, triage, postmortem, and trace sections
- Loading and error states are visible and readable

CI quality gates:
- Backend lint check
- Backend type/static check where configured
- Backend unit and API tests
- Alembic migration check
- Frontend lint
- Frontend type check
- Frontend tests
- Frontend production build
- Docker Compose smoke test when practical

Manual MVP smoke test:

```text
Create an incident
Upload sample logs, alerts, timeline notes, impact notes, and runbook
Run analysis
Confirm timeline is ordered
Confirm every root-cause candidate has evidence
Confirm recommendations cite evidence
Confirm postmortem draft has all required sections
Refresh the page
Confirm persisted incident and analysis still render
Submit malformed input
Confirm clean validation error with no stack trace
```

## 10. Current Project Stage

The project is in **planning/scaffold stage**.

Completed:
- GitHub repository created: `afnanaghai4/Incident-Triage-Postmortem`
- Repository cloned locally at `E:\Incident-Triage-Agent`
- Initial README and LICENSE exist
- `customer-feedback-agent-context.md` contains prior project-idea discussion
- Final selected idea is Incident Triage & Postmortem Agent
- MVP plan has been agreed:
  - Full web MVP
  - React Vite frontend
  - FastAPI backend
- LangGraph workflow
- PostgreSQL persistence
- OpenAI-backed analysis mode

Not yet implemented:
- Backend scaffold
- Frontend scaffold
- Database models
- LangGraph workflow
- Sample incident data
- Tests
- Docker Compose
- README setup instructions

## 11. Current Priorities for AI Agents

Immediate priorities:
1. Scaffold backend FastAPI project with test setup.
2. Scaffold frontend React Vite project.
3. Add `.env.example` and Docker Compose.
4. Implement incident persistence and API routes.
5. Implement parsing/evidence tools and workflow state.
6. Implement LangGraph workflow with trace capture.
7. Add sample incident fixture.
8. Build dashboard views against the API.
9. Add backend and frontend tests.
10. Update README with setup, run, and demo instructions.

Recommended implementation order:
1. Backend project structure and health endpoint
2. PostgreSQL Docker Compose service, SQLAlchemy models, and Alembic setup
3. Incident CRUD and input endpoints
4. Parser tools and sample data
5. LangGraph workflow
6. Analysis result persistence and trace persistence
7. React Vite dashboard
8. Docker Compose
9. Tests and README

## 12. Safety Rules for AI Agents

- Do not commit secrets or real environment values.
- Do not call real OpenAI API in tests.
- Require `OPENAI_API_KEY` only for running analysis, not for importing the app or running non-LLM tests.
- Do not add Datadog, PagerDuty, Sentry, Jira, AWS, or other external integrations in v1.
- Keep the first version local/demo friendly while still using production-style patterns.
- Keep PRs and implementation steps focused.
- Preserve evidence-grounding: every hypothesis, action, and postmortem claim should tie back to source evidence where possible.
- Do not redesign the project away from FastAPI, LangGraph, PostgreSQL, and React Vite unless explicitly requested.
- Do not introduce Kubernetes, microservices, auth, billing, multi-tenancy, or cloud deployment unless explicitly requested.
- Before committing, inspect changed files for secrets, local credentials, tokens, private keys, and real infrastructure identifiers.
- Do not bypass migrations for database changes.
- Do not weaken tests to make implementation pass.
- Do not swallow exceptions silently; log them with enough context and return user-safe errors.
- Do not store API keys, tokens, stack traces, or secrets in run traces.
- Do not invent evidence in LLM or parser outputs.

## 13. Industry Engineering Standards

Use these standards throughout implementation:

- **API design**: stable REST endpoints, typed Pydantic schemas, consistent response shapes, pagination for list endpoints, and explicit validation errors.
- **Database**: PostgreSQL, SQLAlchemy, Alembic migrations, foreign keys, useful indexes, and JSONB only for flexible analysis payloads rather than core relational fields.
- **Configuration**: environment-based settings, `.env.example` only, no committed secrets, and clear local/dev/test config separation.
- **Observability**: structured logs, request/run correlation IDs, LangGraph node trace records, execution timings, and error summaries.
- **Testing**: unit tests for parsing/evidence tools, API/integration tests for backend behavior, frontend component tests, mocked LLM calls, and PostgreSQL-backed test coverage for persistence.
- **Security**: input validation, upload size/type limits, safe error messages, no secret leakage, no real external integrations in v1, and no raw stack traces in API responses.
- **Maintainability**: modular backend services, thin route handlers, typed frontend API clients, small reusable UI components, and clear README setup instructions.
- **Delivery**: Docker Compose should run the full local stack, and GitHub Actions should validate lint/test/build before changes are considered complete.

## 14. Open Questions / Needs Verification

1. Exact package manager for frontend: npm is the default unless changed.
2. Exact Python packaging tool: `pyproject.toml` with standard virtualenv/pip is the default unless changed.
3. Styling system: plain CSS or a small component layer should be chosen during frontend scaffold.
4. Whether to rename the default branch from `master` to `main`.
5. CI should be added in v1; exact coverage thresholds still need to be decided.
6. Whether sample incident data should be synthetic e-commerce/SaaS outage data or another domain.
