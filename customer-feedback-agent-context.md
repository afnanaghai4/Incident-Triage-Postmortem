# AI Agent Project Conversation Handoff

## Purpose

This document preserves the context of a conversation about AI/ML production skills, production agents, LangChain/LangGraph, and project ideas that can be built quickly with low cost.

Use this file later to recover the conversation context without needing the original chat.

## Initial Context

The discussion started from a job description in `jd.txt`.

The JD was for an AI/NLP role involving:

- AI services for a SaaS portfolio
- NLP and LLM applications
- Entity resolution
- Intelligent search
- Document understanding
- Performance and scalability
- Observability and product intelligence
- Python ML/data science packages
- Transformer-based NLP
- Entity recognition and classification
- Prompt engineering
- RAG
- Structured output generation
- Docker/containerization
- Optional multilingual NLP
- Optional ESG/compliance domain experience

The resume screening priorities from that JD were:

1. At least 3 years of professional AI/ML experience
2. Strong Python and ML/data science libraries
3. Production NLP experience
4. Transformers, NER, classification, semantic search, document understanding
5. LLM apps with prompt engineering, RAG, and structured outputs
6. Docker and production deployment experience
7. Observability, monitoring, and improvement loops
8. SaaS/product collaboration
9. Nice-to-haves: multilingual NLP, ESG, compliance, modern NLP

The strongest candidate evidence would be shipped AI/NLP features in production, not only notebooks or experiments.

## What "Putting ML In Production" Means

Putting an ML model in production means moving it from a notebook or research environment into a reliable system used by real users, products, or business workflows.

It usually means the model is:

- Packaged so it can run outside a notebook
- Exposed through an API, batch job, internal service, or app feature
- Deployed to cloud/server infrastructure
- Monitored for errors, latency, cost, drift, and prediction quality
- Versioned so the serving model is known
- Scalable enough for expected usage
- Tested so changes do not silently break behavior
- Maintained as data and requirements change

Example:

Training a text classifier in a notebook is not production. Wrapping it in a FastAPI service, containerizing it with Docker, deploying it, logging predictions, monitoring latency/errors, and versioning the model is production.

## Production ML Toolset

Common tools:

- Model development: Python, pandas, NumPy, scikit-learn, PyTorch, TensorFlow, Hugging Face Transformers
- Packaging: pickle, joblib, ONNX, TorchScript, SavedModel, MLflow format, Docker
- Serving: FastAPI, Flask, Django, NestJS/Node API wrapper, TorchServe, TensorFlow Serving, BentoML, Ray Serve, KServe
- LLM apps: LangChain, LlamaIndex, vLLM, TGI, Ollama, OpenAI/Anthropic APIs
- Deployment: Docker Compose, Kubernetes, AWS ECS/EKS/SageMaker/Lambda, GCP Vertex AI/Cloud Run/GKE, Azure ML/AKS/App Service
- CI/CD: GitHub Actions, GitLab CI, Jenkins
- Data pipelines: SQL/PostgreSQL, Spark, Airflow, Dagster, Prefect, dbt
- Feature stores: Feast, Tecton
- Experiment tracking/model registry: MLflow, Weights & Biases, Neptune, SageMaker Model Registry, Vertex AI Model Registry
- Monitoring: Prometheus/Grafana, Datadog, New Relic, OpenTelemetry, Evidently AI, Arize, WhyLabs, Fiddler
- Testing: unit tests, integration tests, data validation tests, regression tests, load tests
- Security/governance: auth, input validation, PII handling, audit logs, rate limiting, secrets management

## What "Deploying Agents In Production" Means

Deploying agents in production means running an AI system that can take multi-step actions reliably for real users or business workflows.

A normal model usually does:

```text
input -> model -> output
```

An agent usually does:

```text
user/task -> reason/plan -> call tools/APIs/search/DB -> observe results -> continue -> final answer/action
```

Production agents require more care because they can act, not just predict.

Production agent concerns:

- Tool permissions
- Guardrails
- Structured outputs
- Human approval for sensitive actions
- Logging and tracing
- Cost and token monitoring
- Error handling and retries
- Prompt injection defenses
- PII/secrets redaction
- Audit logs
- Rollback or kill switch

## Production Agent Toolset

Typical tools:

- LLMs: OpenAI, Anthropic, Gemini, Mistral, Cohere, or self-hosted models
- Self-hosting: vLLM, TGI, Ollama, llama.cpp
- Agent frameworks: LangGraph, LangChain, LlamaIndex, AutoGen, CrewAI, Semantic Kernel, OpenAI tool-calling/Agents-style APIs
- Tool calling: internal APIs, databases, search, CRM/ATS/helpdesk integrations, browser automation, code sandboxes
- Retrieval/memory: pgvector, Pinecone, Weaviate, Milvus, Qdrant, Elasticsearch, OpenSearch, Redis, PostgreSQL
- Document processing: Unstructured, Apache Tika, OCR tools, PDF parsers
- Backend: FastAPI, NestJS, queue workers such as Celery, BullMQ, Temporal
- Deployment: Docker, Kubernetes, ECS, Cloud Run, Azure Container Apps, CI/CD
- Observability: OpenTelemetry, LangSmith, Langfuse, Helicone, Datadog, New Relic
- Evaluation: golden test sets, regression tests, RAG evals, tool-call accuracy tests, human review

## How To Make A Simple Agent

At the simplest level, an agent has:

1. An LLM
2. A goal/task
3. A set of tools it is allowed to use
4. A loop or graph that lets it decide what to do next
5. Rules for when to stop
6. Logging/evaluation so behavior can be trusted

Minimal flow:

```text
User asks a task
LLM decides whether it needs a tool
Tool runs
Tool result goes back to LLM
LLM continues or produces final answer
```

For a tight timeline, the first version of an agent should be controlled and boring:

- Read inputs
- Call approved tools
- Return structured output
- Avoid autonomous external actions
- Do not send emails, modify records, or create tickets automatically in the first version

## LangChain And LangGraph Learning Path

The user asked whether they need to learn LangChain or LangGraph.

Recommendation:

- Do not learn both deeply under time pressure.
- Learn raw LLM calls first.
- Learn structured outputs/tool calling next.
- Learn LangChain basics for integrations.
- Learn LangGraph for production-style workflow orchestration.

Simple distinction:

- LangChain is a toolkit for LLM apps: prompts, model wrappers, retrievers, output parsers, tools, chains.
- LangGraph is for controllable agents/workflows: state, nodes, edges, loops, branching, retries, checkpoints, human-in-the-loop.

For production agents, prioritize LangGraph over old-style loose agent loops because LangGraph gives better control over states, retries, approvals, and failure paths.

LangChain topics to learn:

- Chat model calls
- Prompt templates
- Structured output
- Tools
- Document loaders
- Text splitters
- Embeddings
- Vector stores/retrievers
- Basic RAG chain

LangChain topics to skip initially:

- Complex agent executors
- Too many chain abstractions
- Memory systems
- Exotic integrations

LangGraph topics to learn:

- State object
- Nodes
- Edges
- Conditional edges
- Tool node
- Checkpoints
- Human-in-the-loop basics

LangGraph topics to skip initially:

- Complex multi-agent supervisors
- Long-term memory
- Advanced streaming
- Distributed deployment

Suggested learning project structure:

```text
Version 1: plain LLM API + structured outputs
Version 2: LangChain for prompt templates/model wrappers
Version 3: LangGraph for workflow orchestration
Version 4: optional multi-agent expansion
```

## Initial Agent Project Ideas

Several low-cost, production-friendly ideas were discussed.

### Resume-To-JD Matching Agent

Input:

- Job description
- Resume

Output:

- Match score
- Missing skills
- Evidence from resume
- Suggested projects

Why it is good:

- Directly relevant to hiring/job products
- Easy to demo
- Low risk
- Strong fit for resume/project recommendation platforms

### Project Recommendation Agent

Input:

- User profile
- Target job
- Missing skills

Output:

- 3-5 portfolio project ideas
- Tech stack
- Difficulty
- Timeline

Why it is good:

- Minimal external dependencies
- Highly personalized
- Easy to connect to a job/resume product

### Cover Letter / Outreach Agent

Input:

- Resume
- Job description
- Desired tone

Output:

- Tailored cover letter or recruiter message

Important guardrail:

- Avoid fake claims. Use only evidence from the resume.

### Job Description Analyzer

Input:

- JD text

Output:

- Required skills
- Nice-to-haves
- Seniority
- Domain
- Hidden requirements
- Interview prep topics

Why it is good:

- Very simple
- No database needed for MVP
- Good structured-output project

### Interview Prep Agent

Input:

- Target role
- Resume
- JD

Output:

- Likely interview questions
- Answer outlines
- Weak areas to practice

### Document Extraction Agent

Input:

- PDF/text document

Output:

- Extracted entities
- Summary
- Action items
- Risks

Good domains:

- Compliance
- ESG
- Contracts
- Policies
- Invoices

### Support Ticket Triage Agent

Input:

- Support ticket text

Output:

- Category
- Urgency
- Sentiment
- Suggested reply
- Escalation flag

### Internal Knowledge Base Q&A Agent

Input:

- User question

Tools:

- Search docs
- Retrieve chunks
- Answer with citations

Can be simple if using provided docs or uploaded files instead of full web search.

### Meeting Notes Agent

Input:

- Transcript or notes

Output:

- Summary
- Decisions
- Action items
- Owners
- Deadlines

### Codebase Onboarding Agent

Input:

- Repo files or selected docs

Output:

- Architecture summary
- Setup steps
- Important files
- Risks

## Separate Non-Project Idea: AI Research Briefing Agent

The user asked for an idea not related to the existing project.

One strong option was:

**AI Research Briefing Agent**

Input:

- A research topic such as "EU AI Act impact on SaaS companies"

Output:

- Executive summary
- Key facts
- Source-backed claims
- Risks/uncertainties
- Timeline of important events
- Recommended actions
- Links/sources used

LangGraph workflow:

```text
START
clarify_topic
search_sources
extract_claims
verify_claims
write_brief
quality_check
END
```

Later multi-agent version:

- Research Agent: searches and collects sources
- Extraction Agent: pulls claims, dates, entities, numbers
- Skeptic/Verification Agent: checks support and contradictions
- Writer Agent: writes the brief
- Editor Agent: checks structure, citations, tone, and missing evidence

This idea is broad, useful, and production-relevant, but it may require search APIs or source-upload constraints.

## Selected Final Idea: Customer Feedback Intelligence Agent

The selected idea to expand was:

**Customer Feedback Intelligence Agent**

It ingests messy customer feedback and turns it into structured product insights.

Possible input sources:

- App store reviews
- Support tickets
- Survey responses
- User interview notes
- NPS comments
- Discord/Slack community feedback
- Sales call notes
- Changelog comments

First version:

- Use CSV upload or pasted feedback.
- Avoid Zendesk/Intercom/Jira integrations initially.
- Avoid autonomous ticket creation initially.

## Customer Feedback Agent MVP

Input:

- CSV file or pasted text containing feedback

Example CSV:

```csv
date,source,user_segment,text
2026-07-20,support,free,"The dashboard is very slow after login"
2026-07-21,review,paid,"CSV export fails every time"
2026-07-22,survey,enterprise,"We need SSO before we can adopt this"
2026-07-23,support,paid,"Reports are useful but exporting data is broken"
2026-07-24,review,free,"The app is confusing on mobile"
```

Output:

- Executive summary
- Top complaint themes
- Feature requests
- Bugs
- Sentiment by theme
- Severity/urgency
- Recommended product priorities
- Evidence quotes

Example output shape:

```json
{
  "summary": "Users are mostly concerned about dashboard performance, export reliability, and enterprise readiness.",
  "themes": [
    {
      "theme": "Dashboard performance",
      "sentiment": "negative",
      "severity": "high",
      "frequency": 18,
      "evidence": ["The dashboard takes forever to load"],
      "recommended_action": "Investigate dashboard query latency and add performance monitoring."
    }
  ],
  "feature_requests": ["SSO", "CSV export improvements"],
  "bugs": ["CSV export fails"],
  "recommended_priorities": [
    "Fix CSV export failures",
    "Investigate dashboard performance",
    "Evaluate SSO demand for enterprise users"
  ]
}
```

## Customer Feedback Agent LangGraph Workflow

Recommended workflow:

```text
START
load_feedback
clean_and_normalize
classify_each_item
cluster_into_themes
score_severity_and_frequency
generate_product_recommendations
quality_check
END
```

Each node can be:

- Deterministic code
- LLM call
- Hybrid function using rules plus LLM

## Later Multi-Agent Version

Start with one LangGraph workflow. Later split into agents:

- Classifier Agent: labels feedback as bug, feature request, complaint, praise, churn risk, pricing issue, UX issue, etc.
- Clustering Agent: groups similar feedback into themes like "slow dashboard", "export problems", "missing integrations".
- Product Manager Agent: converts themes into product priorities using frequency, severity, user segment, and business impact.
- Support Agent: suggests support responses or help-doc updates.
- QA Agent: detects likely bugs and creates reproduction hypotheses.
- Executive Summary Agent: writes a short stakeholder-ready brief.

This multi-agent design is legitimate because every agent has a distinct role.

## Low-Cost Stack For Customer Feedback Agent

Recommended MVP stack:

- Python + FastAPI
- LangGraph for orchestration
- LangChain for model wrappers, prompts, structured output, and optional retrieval utilities
- SQLite or PostgreSQL for storing runs
- `sentence-transformers` locally for embeddings
- `scikit-learn` for clustering
- OpenAI/Anthropic or another LLM only for summarization, classification, and recommendation steps
- React/Next.js frontend if a UI is needed
- Docker for deployment

Cost-saving tactics:

- Batch feedback instead of one LLM call per item.
- Use rule-based cleanup and obvious keyword classification first.
- Use local embeddings for clustering.
- Use LLM mainly for structured interpretation and final summaries.
- Avoid paid integrations in the MVP.

## What Makes The Customer Feedback Agent Production-Style

Include:

- CSV validation
- Clean error messages
- Handling malformed rows and missing columns
- Structured JSON outputs
- Evidence quotes for themes and recommendations
- No invented evidence
- Stored run history
- Logs/traces for each graph node
- Retry/error handling around LLM calls
- Basic tests for parsing, classification, clustering, and API behavior
- Clear handling or deletion of uploaded feedback
- Dockerized deployment

## Testing Strategy While Building

Do not wait until the full app is done. Test each layer as progress is made.

Development and testing order:

1. CSV upload/parsing
2. Input validation
3. Simple rule-based classifier
4. LLM-based structured classification
5. Theme clustering
6. Severity scoring
7. Recommendation generation
8. LangGraph orchestration
9. UI dashboard
10. Persistence/run history
11. Observability/logging
12. Deployment smoke test

Manual progress checks:

- Did it process the sample file without crashing?
- Did it return valid JSON?
- Are the top 3 themes reasonable?
- Does every recommendation cite evidence?
- Did it avoid making up facts?
- Did it finish within acceptable time/cost?
- Are errors understandable when input is bad?

## Golden Test Fixtures

Create fixtures:

```text
fixtures/
  feedback_basic.csv
  feedback_missing_columns.csv
  feedback_mixed_sentiment.csv
  feedback_enterprise_issues.csv
```

For each file, define expected properties rather than exact wording.

Example expected checks:

```json
{
  "must_include_themes": ["Export reliability", "Dashboard performance"],
  "must_include_bugs": ["CSV export fails"],
  "must_include_feature_requests": ["SSO"],
  "top_priority_should_include": "CSV export"
}
```

Do not test exact LLM summaries word-for-word. Test meaning, structure, and evidence.

## Example Node-Level Test

```python
def test_classify_feedback_item():
    item = {"text": "CSV export fails every time", "segment": "paid"}

    result = classify_feedback_item(item)

    assert result["category"] == "bug"
    assert result["sentiment"] == "negative"
    assert result["severity"] in ["medium", "high"]
```

Mock LLM responses in automated tests. Use real LLM calls only for manual smoke tests or evaluation runs.

## Production Smoke Test

Before considering the MVP complete:

```text
Upload 20 feedback items
Generate report
Open saved report
Refresh page
Confirm run history exists
Confirm bad CSV gives clean error
Confirm no raw stack traces appear
Confirm every theme includes evidence
```

## Portfolio Positioning

Strong project description:

> Built a LangGraph-powered customer feedback intelligence agent that ingests unstructured feedback, classifies issues, clusters themes, scores urgency, and generates source-backed product recommendations with structured outputs and run-level observability.

This project demonstrates:

- Agent orchestration
- LangGraph workflow design
- LangChain integration
- Structured LLM outputs
- Practical NLP/LLM usage
- Product analytics thinking
- Testing and evaluation of agent workflows
- Production concerns such as validation, logging, persistence, and deployment
- A clean path toward a multi-agent architecture

## Suggested Build Scope Under Time Pressure

Recommended MVP:

1. CSV upload
2. Validate required columns
3. Parse and normalize rows
4. Run LangGraph pipeline
5. Classify feedback
6. Cluster into themes
7. Score priority
8. Generate final JSON report
9. Render dashboard/report page
10. Save run history

Avoid in the first version:

- Real-time Zendesk/Intercom integrations
- Automatic Jira ticket creation
- Complex multi-tenant permissions
- Live trend analytics
- Human approval workflows
- Full multi-agent supervisor architecture

These can be added later after the MVP works.

run codex resume 019f8f8c-ee0a-7b71-beac-4c3b1bed317e
## Additional Idea: CLI-First Personal Knowledge Base Maintenance Agent

A later idea discussed was a project where even the simplest MVP naturally uses LangGraph/LangChain and agentic workflow patterns.

Idea:

**Personal Knowledge Base Maintenance Agent**

It manages a messy folder of notes, PDFs, docs, links, meeting notes, and pasted text. The agent does not just answer questions. It organizes, cleans, tags, links, indexes, and updates a local knowledge base.

This idea is naturally agentic even in version 1 because it requires routing, tool use, state, validation, and quality checks.

Simple MVP:

```text
User provides a local folder of documents
Agent scans files
Agent routes by file type
Agent extracts text
Agent chunks documents
Agent extracts metadata
Agent detects duplicates
Agent builds a searchable local index
Agent answers questions with citations
Agent generates a knowledge base health report
```

Example commands:

```text
git clone repo
cd knowledge-agent
pip install -r requirements.txt
python kb_agent.py ingest ./sample_docs
python kb_agent.py ask "What are the main product risks?"
python kb_agent.py report
```

No FastAPI, frontend, hosting, or external app integration is required for the MVP. It can be a public CLI repo that anyone can clone and run locally.

Recommended repo shape:

```text
knowledge-agent/
  README.md
  requirements.txt
  .env.example
  src/
    main.py
    graph.py
    state.py
    loaders.py
    extractors.py
    index.py
    tools.py
    prompts.py
  data/
    sample_docs/
  output/
    .gitkeep
  tests/
    test_loaders.py
    test_graph.py
    test_index.py
```

LangGraph ingest workflow:

```text
START
scan_folder
route_by_file_type
extract_text
chunk_document
extract_metadata
detect_duplicates
build_vector_index
generate_report
END
```

LangGraph Q&A workflow:

```text
START
retrieve_relevant_chunks
answer_with_citations
citation_check
END
```

Why this is agentic:

- Reads and processes local files
- Chooses tools based on file type
- Extracts and transforms data
- Builds/searches an index
- Checks citations
- Saves structured outputs
- Handles failed parsing or missing evidence
- Can add retry and fallback paths

LangChain usage:

- Document loaders
- Text splitters
- Embeddings
- Vector store/retriever
- Prompt templates
- Structured outputs
- RAG Q&A

LangGraph usage:

- Multi-step orchestration
- Conditional routing by file type
- State across processing steps
- Retry/fallback paths
- Citation quality checks
- Later human approval before modifying files

Low/no-cost stack:

- Python CLI
- LangGraph
- LangChain
- FAISS or Chroma for local vector search
- `sentence-transformers` for local embeddings
- `pypdf` for PDFs
- `python-docx` for DOCX
- Optional OpenAI for higher-quality summaries/Q&A
- Optional Ollama for local LLM mode
- No hosted backend required
- No frontend required

Recommended provider modes:

```text
--llm openai
--llm ollama
```

or `.env` config:

```text
LLM_PROVIDER=ollama
OPENAI_API_KEY=
```

Portfolio positioning:

> Built a CLI-first LangGraph knowledge maintenance agent that ingests heterogeneous local documents, routes processing by file type, extracts structured metadata, detects duplicates, builds a local RAG index, and answers questions with citations.

This may have a stronger agentic feel than the customer feedback CSV MVP because file routing, indexing, duplicate detection, and citation checking are naturally tool-based multi-step workflows from day one.

## Updated Comparison: Customer Feedback Agent vs Knowledge Base Agent

The customer feedback intelligence agent is still a good production-style product analytics idea, especially if the goal is to show business impact and product decision support.

However, if the main goal is to show agentic AI skills with minimal/no cost and no hosted app, the CLI-first knowledge base maintenance agent may be stronger because:

- It requires LangGraph orchestration even in the MVP.
- It naturally uses LangChain document loaders, splitters, embeddings, and retrievers.
- It can run fully locally.
- It does not require external APIs like Google Play, Zendesk, Intercom, or search APIs.
- It can be published as a public repo that users clone and run.
- It demonstrates routing, tool use, state, retrieval, citation checking, and local persistence.

Best choice depends on positioning:

```text
Choose Customer Feedback Agent if the goal is product analytics / SaaS / PM intelligence.
Choose Knowledge Base Maintenance Agent if the goal is strongest low-cost agentic AI portfolio signal.
```

## Selected Idea For Agentic AI: Incident Triage And Postmortem Agent

The selected idea for a project that needs agentic tools in v1 and also benefits from a dashboard/frontend is:

**AI Incident Triage And Postmortem Agent**

This is a web app where a user uploads incident data such as logs, alerts, timeline notes, error messages, customer impact notes, and optional runbooks. The agent analyzes the incident, reconstructs a timeline, identifies likely root-cause candidates, suggests next actions, and drafts a postmortem.

This idea is stronger than a simple summarization app because agentic workflow is needed in v1.

## Why This Needs Agentic Tools In V1

A single OpenAI summary is not enough because the app needs to perform multiple structured steps:

```text
parse different inputs
classify signals
extract timestamps
build incident timeline
correlate alerts/logs
identify likely root-cause candidates
score confidence
suggest mitigations
generate postmortem
check whether conclusions are supported by evidence
```

This naturally fits LangGraph because the workflow has state, routing, tool calls, quality checks, and evidence validation.

## MVP User Flow

```text
User opens dashboard
User creates a new incident
User uploads logs, alerts, timeline notes, impact notes, and optional runbook
User clicks Analyze
Backend starts LangGraph workflow
Dashboard shows analysis results and graph run status
User reviews severity, timeline, root-cause candidates, evidence, actions, and postmortem draft
```

## LangGraph Workflow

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

## Agentic Tools Needed In V1

The v1 should include real tools/nodes, not only one LLM prompt:

- Log parser tool
- Timestamp extraction tool
- Alert classifier tool
- Timeline builder tool
- Root-cause hypothesis generator
- Root-cause ranking/scoring tool
- Mitigation recommendation tool
- Evidence checker
- Postmortem writer
- Optional retrieval tool for runbooks or previous incidents

Some tools can be deterministic Python functions, while others can call an LLM with structured output.

## Dashboard Views

A frontend/dashboard is useful immediately.

Recommended views:

- Incident list: status, severity, created date, affected service
- Incident detail: summary, severity, affected components, root-cause candidates, evidence snippets, recommended actions
- Timeline view: ordered events with timestamps and sources
- Postmortem view: what happened, impact, root cause, detection, resolution, action items
- Run trace view: LangGraph node status, input/output previews, errors/retries, token/cost info if available

## Recommended Stack

- Frontend: Next.js or React
- Backend: FastAPI
- Agent orchestration: LangGraph
- LLM utilities: LangChain
- Database: SQLite for MVP, PostgreSQL for stronger production signal
- Background work: FastAPI background tasks first, Celery/RQ later if needed
- File parsing: Python built-ins, regex, `dateparser`
- Local retrieval: SQLite/Postgres full-text search
- Optional vector search: Chroma or FAISS
- Deployment: Docker Compose

## Low/No-Cost MVP Approach

Avoid real third-party integrations in v1.

Do not integrate Datadog, PagerDuty, Sentry, AWS, or cloud log APIs initially.

Use uploaded sample files instead:

```text
logs.txt
alerts.txt
timeline.md
impact.md
runbook.md
```

This keeps the MVP low/no-cost while still showing production-style agent orchestration.

## Why This Is Strong For Agentic AI Roles

This project demonstrates:

- LangGraph multi-step workflow design
- LangChain integration
- Tool routing by input type
- Evidence-grounded reasoning
- Structured outputs
- FastAPI backend orchestration
- Frontend dashboard integration
- Run trace visibility
- Human decision support
- A clean path to multi-agent architecture

Portfolio description:

> Built an AI incident triage dashboard using FastAPI, LangGraph, and LangChain. The agent ingests logs, alerts, and incident notes, reconstructs timelines, ranks root-cause hypotheses, recommends mitigations, and drafts evidence-backed postmortems with step-level workflow tracing.

## Later Multi-Agent Version

The later version can split responsibilities into specialized agents:

- Log Analyst Agent: extracts errors, anomalies, timestamps, services, and stack traces
- Alert Analyst Agent: interprets alert text and monitoring signals
- Timeline Agent: reconstructs the incident sequence
- SRE Agent: proposes likely root causes and mitigations
- Customer Impact Agent: summarizes user/business impact
- Runbook Agent: retrieves relevant operational guidance
- Postmortem Writer Agent: drafts the final report
- Reviewer Agent: checks unsupported claims and missing evidence

## How Multi-Agent Execution Works

Multi-agent systems do not always mean all agents run simultaneously. There are three useful patterns.

### 1. Sequential Multi-Agent Flow

Agents run one after another:

```text
Log Analyst Agent
Timeline Agent
SRE Agent
Postmortem Writer Agent
Reviewer Agent
```

This is the easiest version to build and debug. It is recommended before adding parallelism.

### 2. Parallel Multi-Agent Flow

Agents work at the same time on independent parts:

```text
Incident data
  -> Log Analyst Agent
  -> Alert Analyst Agent
  -> Impact Agent
  -> Runbook Agent
merge findings
Reviewer Agent
```

This is useful when agents do not depend on each other's outputs. It can be faster but is more complex.

### 3. Supervisor / Router Pattern

A supervisor agent decides which agent should act next:

```text
Supervisor Agent
chooses Log Analyst
chooses Timeline Agent
chooses SRE Agent
chooses Reviewer
```

This is flexible but harder to control. It should be avoided early unless the project specifically needs advanced orchestration.

Recommended path:

```text
Sequential first
Parallel later where obvious
Supervisor last, if ever
```

A practical v2 graph could be:

```text
START
ingest_inputs
parallel_analysis:
  log_analyst
  alert_analyst
  impact_analyst
merge_findings
timeline_agent
sre_agent
postmortem_writer
reviewer_agent
END
```
