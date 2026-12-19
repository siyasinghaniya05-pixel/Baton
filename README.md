# BATON 2.0 – Project Continuity Intelligence Platform

![Next.js](https://img.shields.io/badge/Next.js-14-000000?logo=nextdotjs&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111+-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

> **Tagline:** *Pass the project, not just the files.*

BATON 2.0 is a permission-aware, evidence-linked **Project Continuity Intelligence Platform** designed to prevent critical organizational, engineering, architectural, and operational knowledge from leaving when team members exit.

Unlike conventional document summarizers that hallucinate facts and flatten nuances, BATON 2.0 reconstructs project knowledge into independent, verifiable claims where **every claim is grounded in verbatim citations from authorized sources**.

---

## Table of Contents

- [1. System Architecture](#1-system-architecture)
- [2. Core Modules & Capabilities](#2-core-modules--capabilities)
- [3. Handover Readiness Scoring Formula](#3-handover-readiness-scoring-formula)
- [4. AI Workflow, Security & Evaluation](#4-ai-workflow-security--evaluation)
- [5. Database Schema](#5-database-schema)
- [6. Technology Stack & Project Structure](#6-technology-stack--project-structure)
- [7. Setup & Local Development](#7-setup--local-development)
- [8. Environment Variables](#8-environment-variables)
- [9. API Reference](#9-api-reference)
- [10. Demo Credentials (Synthetic Dataset: Project Aether)](#10-demo-credentials-synthetic-dataset-project-aether)
- [11. Verification & Testing](#11-verification--testing)
- [12. Known Limitations & Future Enhancements](#12-known-limitations--future-enhancements)
- [13. License](#13-license)

---

## 1. System Architecture

```mermaid
flowchart TD
    subgraph Sources ["1. Source Ingestion Layer"]
        A1[GitHub Repository Export] --> P[Ingestion Engine]
        A2[Meeting Notes PDF/MD] --> P
        A3[Task Board CSV/JSON] --> P
        A4[Exported Chat Transcripts] --> P
        P --> Chunk[Deterministic Chunker]
        Chunk --> Privacy[PII & Canary Scanner]
    end

    subgraph CoreEngine ["2. AI Continuity Intelligence Engine"]
        Privacy --> RedactedChunks[Redacted Source Chunks]
        RedactedChunks --> LLM[Swappable LLM Adapter: Gemini / Claude / Local]
        LLM --> Extraction[Decisions, Ownership, PRs, Blockers, Risks, Timeline]
        Extraction --> Verifier[Deterministic Quotation Verifier & Support Checker]
        Verifier --> Ledger[(PostgreSQL 16 / SQLAlchemy: Claim Ledger)]
        Ledger --> GraphEngine[Interactive Knowledge Graph Engine]
        Ledger --> Archaeology[Decision Archaeology Engine]
        Ledger --> RadarEngine[8-Category Project Risk Radar]
        Ledger --> ReadinessEngine[0-100 Weighted Handover Readiness Engine]
        Ledger --> DriftEngine[Temporal Knowledge Drift Detector]
        Ledger --> BusFactorEngine[Bus-Factor & Single-Person Silo Detector]
    end

    subgraph Defense ["3. Zero-Hallucination Assistant & Active Defense Lab"]
        RedactedChunks --> AssistantRAG[Ask Your Project: Permission-Aware RAG]
        AssistantRAG --> GroundedResp[Grounded Citations & Uncertainty Labels]
        AssistantRAG --> CanaryShield[Canary Secret Shield & Leak Refusal]
        CanaryShield --> SecurityLab[Canary Penetration Test Simulator]
    end

    subgraph Onboarding ["4. Successor Experience & Governance"]
        ReadinessEngine --> Missions[Guided Successor Mission Mode: 6 Steps]
        Ledger --> LivingRunbooks[Living Runbooks: Setup, Deployment, Disaster Recovery]
        Ledger --> ReviewWorkspace[Human Review Workspace]
        ReviewWorkspace --> CollabRoom[Multi-Role Collaboration Room]
        ReviewWorkspace --> HandoverCompiler[Role-Partitioned Handover Compiler]
        HandoverCompiler --> Quiz[Comprehension Quiz & SHA-256 Receipt Hash]
    end
```

---

## 2. Core Modules & Capabilities

| Module | Purpose | Route |
|---|---|---|
| **Project Knowledge Graph** | Interactive topology mapping team members, decisions, tasks, systems, files, and dependencies with evidence drawer. | `/dashboard/graph` |
| **Decision Archaeology** | Reconstructs what was decided, participants, alternatives considered, concerns raised, and reversal status. | `/dashboard/decisions` |
| **Project Risk Radar** | 8-dimension risk heatmap (knowledge concentration, ownership, deadline, dependency, docs, security, debt, unresolved decisions). | `/dashboard/risks` |
| **Handover Readiness Score** | Deterministic 0–100 score across 6 weighted pillars with deduction breakdowns and remediation actions. | `/dashboard/readiness` |
| **Ask Your Project AI** | Permission-filtered conversational assistant grounded in verbatim citations; refuses unauthorized canary probes. | `/dashboard/assistant` |
| **Successor Mission Mode** | 6 interactive onboarding missions (Architecture, Dependencies, Local Setup, Simulation, Blocker Resolution, Deployment). | `/dashboard/missions` |
| **Living Runbooks** | Dynamic operational runbooks (Setup, Deployment, Troubleshooting, Recurring, Disaster Recovery) with reviewer sign-off. | `/dashboard/runbooks` |
| **Bus-Factor Intelligence** | Identifies single-person bottlenecks (Bus Factor = 1), zero-backup components, and handoff action plans. | `/dashboard/bus-factor` |
| **Knowledge Drift Detector** | Temporal divergence analysis comparing baseline sources against recent changes. | `/dashboard/drift` |
| **Security & Canary Lab** | Automated penetration simulator evaluating direct retrieval, paraphrasing, and RAG injection across roles. | `/dashboard/security-lab` |
| **Collaboration Room** | Multi-role deliberation thread connecting outgoing leads, technical reviewers, and incoming successors. | `/dashboard/collaboration` |
| **Claim Ledger & Split Evidence** | Verified independent knowledge claims with side-by-side verbatim citation highlighting. | `/dashboard/claims` & `/dashboard/evidence` |
| **Role-Partitioned Handover** | Successor, Reviewer, and Restricted Viewer views with 30-day continuation plan and SHA-256 receipt hash. | `/dashboard/handovers` |

---

## 3. Handover Readiness Scoring Formula

$$\text{Readiness Score} = S_{\text{evidence}} (25\%) + S_{\text{ownership}} (20\%) + S_{\text{conflict}} (15\%) + S_{\text{dependency}} (15\%) + S_{\text{access}} (15\%) + S_{\text{review}} (10\%)$$

> [!IMPORTANT]
> **Safety Rule:** A high numerical score never implies false certainty. Active critical blockers or unresolved contradictions automatically flag the project as **Blocked** or **At Risk**, preventing unapproved sign-off.

---

## 4. AI Workflow, Security & Evaluation

- **Swappable LLM Adapter (`backend/app/services/llm_adapter.py`):** Supports `gemini`, `claude`, or deterministic local execution when external LLM keys are not provided.
- **Deterministic Citation Verification (`backend/app/services/verifier.py`):** Every extracted claim undergoes exact/fuzzy verbatim quote verification against authorized source chunks before promotion.
- **Clearance & Canary Shield (`backend/app/core/permissions.py`, `backend/app/core/privacy.py`):** Enforces 4 sensitivity tiers (`Public`, `Internal`, `Confidential`, `Restricted`), redacts secrets/canaries before prompt construction, and logs access in an immutable audit trail.
- **Evaluation:** Verified via automated pytest suites covering password/JWT security, multi-stage quote verification, canary redaction, role-partitioned handover leak prevention, readiness scoring, risk radar, knowledge graph integrity, RAG refusal, and drift detection.

---

## 5. Database Schema

Core SQLAlchemy models live in `backend/app/models/`:

```mermaid
erDiagram
    USERS ||--o{ PROJECT_ACCESS : has
    PROJECTS ||--o{ PROJECT_ACCESS : grants
    PROJECTS ||--o{ SOURCES : ingests
    SOURCES ||--o{ SOURCE_CHUNKS : splits_into
    PROJECTS ||--o{ CLAIMS : extracts
    CLAIMS ||--o{ EVIDENCE : supported_by
    PROJECTS ||--o{ HANDOVERS : compiles
    PROJECTS ||--o{ GAP_INTERVIEWS : conducts
    PROJECTS ||--o{ AUDIT_LOGS : records
```

---

## 6. Technology Stack & Project Structure

| Layer | Technology |
|---|---|
| **Frontend** | Next.js 14 (App Router), React 18, TypeScript 5, Tailwind CSS, Recharts, Lucide React |
| **Backend** | FastAPI, SQLAlchemy 2, Pydantic v2, PyJWT, Bcrypt, PyPDF, NumPy |
| **Database** | PostgreSQL 16 (production / Docker), SQLite fallback supported for isolated tests |
| **Infrastructure** | Docker & Docker Compose, GitHub Actions CI |

```text
baton/
├── .github/workflows/ci.yml   # Backend pytest + Frontend lint/build CI
├── docker-compose.yml         # PostgreSQL 16, FastAPI backend, Next.js frontend
├── backend/
│   ├── app/
│   │   ├── api/v1/            # 22 FastAPI route modules
│   │   ├── core/              # Security, permissions, PII/canary privacy engine
│   │   ├── models/            # SQLAlchemy ORM models
│   │   ├── schemas/           # Pydantic schemas
│   │   └── services/          # Ingestion, verifier, RAG, drift, graph, readiness
│   ├── tests/                 # Pytest suite (15 tests)
│   └── .env.example
└── frontend/
    ├── src/app/dashboard/     # Next.js App Router views
    └── .env.example
```

---

## 7. Setup & Local Development

### Option A: Docker Compose

```bash
docker compose up --build
```

- Frontend: `http://localhost:3000`
- Backend API & Swagger docs: `http://localhost:8000/docs`

### Option B: Manual Local Setup

#### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

#### 2. Frontend

```bash
cd frontend
npm install
cp .env.example .env.local
npm run dev
```

---

## 8. Environment Variables

### Backend (`backend/.env`)

| Variable | Default | Description |
|---|---|---|
| `DATABASE_URL` | `postgresql://postgres@127.0.0.1:5435/baton` | SQLAlchemy database URL |
| `JWT_SECRET` | Ephemeral random token if unset | JWT HMAC signing key (required in production) |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `1440` | Token expiration in minutes |
| `ALLOWED_ORIGINS` | `http://localhost:3000,http://127.0.0.1:3000` | Allowed CORS origins |
| `LLM_PROVIDER` | `gemini` | LLM adapter (`gemini`, `claude`, `local`) |
| `GEMINI_API_KEY` | `""` | Google Gemini API key |
| `ANTHROPIC_API_KEY` | `""` | Anthropic Claude API key |

### Frontend (`frontend/.env.local`)

| Variable | Default | Description |
|---|---|---|
| `NEXT_PUBLIC_API_URL` | `http://127.0.0.1:8000/api/v1` | FastAPI v1 base URL |

---

## 9. API Reference

All routes (except `/` and `/health`) are mounted under `/api/v1`. Interactive OpenAPI documentation is available at `/docs`.

- **Auth & Security:** `/auth/login`, `/auth/me`, `/security/*`, `/security-lab/*`
- **Projects & Ingestion:** `/projects/*`, `/sources/*`, `/seed/*`
- **Knowledge & Verification:** `/claims/*`, `/evidence/*`, `/review/*`, `/gap-interview/*`
- **Continuity Intelligence:** `/continuity/*`, `/graph/*`, `/decisions/*`, `/drift/*`, `/timeline/*`, `/analytics/*`
- **Assistant & Handover:** `/assistant/*`, `/missions/*`, `/runbooks/*`, `/handovers/*`, `/collaboration/*`, `/audit/*`

---

## 10. Demo Credentials (Synthetic Dataset: Project Aether)

| Role | Email | Password | Clearance Level |
|---|---|---|---|
| **Admin** | `admin@baton.local` | `AdminPass123!` | Public, Internal, Confidential, Restricted |
| **Outgoing Leaver** | `alex.leaver@baton.local` | `LeaverPass123!` | Public, Internal, Confidential, Restricted |
| **Tech Reviewer** | `elena.reviewer@baton.local` | `ReviewerPass123!` | Public, Internal, Confidential, Restricted |
| **Successor** | `sam.successor@baton.local` | `SuccessorPass123!` | Public, Internal, Confidential |
| **Restricted Viewer** | `guest.viewer@baton.local` | `GuestPass123!` | Public, Internal |

---

## 11. Verification & Testing

### Backend Pytest Suite

Uses an isolated SQLite database fixture automatically unless `BATON_TEST_USE_POSTGRES=1` is set:

```bash
cd backend
python -m pytest tests -v
```

*Verified result: `15 passed` (Auth & Security, Canary Leak Prevention, Citation Verification, Continuity 2.0 Readiness/Risk Radar/Knowledge Graph/Assistant RAG/Security Simulator/Drift Detector).*

### Frontend Lint & Production Build

```bash
cd frontend
npm run lint
npm run build
```

---

## 12. Known Limitations & Future Enhancements

- External LLM adapters (`gemini`, `claude`) fall back to deterministic local extraction/answers when API keys are omitted.
- `frontend/src/app/dashboard/evidence/page.tsx` currently triggers one non-blocking `react-hooks/exhaustive-deps` lint warning.
- Planned enhancements: Alembic schema migrations for production upgrades and live GitHub/Jira webhook ingestion.

---

## 13. License

This project is licensed under the [MIT License](LICENSE).
