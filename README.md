# Project Chimera: A Sovereign Digital Entity (SDE)

> *"An autonomous, spec-driven agentic system for trend-sensing and video synthesis, governed by mathematical constraints and the OpenClaw protocol."*

#### 🏗️ Build Status
> **Governance Enforced:** All PRs must pass `make spec-check` and `make test`.  
> **Gatekeeper:** The Constitution ([`.specify/memory/constitution.md`](./.specify/memory/constitution.md)) is the absolute CI/CD authority.

---

## 🛡️ The Sentinel Governance (Lethal Trifecta)

Project Chimera operates under a **Zero-Trust** philosophy enforced by three mandatory security layers that cannot be bypassed by software logic alone.

| Layer | Constraint | Enforcement Mechanism |
| :--- | :--- | :--- |
| **1. Network** | **TCP 18789 Exclusive** | **Sovereign Social I/O Protocol**. Only designated traffic to **MoltBook** via OpenClaw is authorized. |
| **2. Filesystem** | **Read-Only Root** | Docker `read_only: true`. The agent cannot modify its own code or specs. Exception: `/app/ledger` (Audit Logs). |
| **3. Identity** | **Non-Root Execution** | Process runs as `appuser` (UID 1000). Administrative commands (`rm`, `sudo`) are structurally blocked. |

### Immutable Sovereign Constants
*   💰 **Max Budget:** `$10.00 USD` (Per Intent). System halts on breach.
*   ✨ **Vibe Threshold:** `0.8` (Confidence Score). No action taken below this line.

---

## 📝 Spec-Driven Development (SDD) Workflow

This repository utilizes the **GitHub Spec Kit** to ensure that every line of code is a direct derivative of a verified specification.

### Workflow for AI Agents
1.  **Intent Phase (`/speckit.specify`)**: Define *what* needs to be done.
2.  **Architecture Phase (`/speckit.plan`)**: Define *how* it fits the Constitution.
3.  **Task Phase (`/speckit.tasks`)**: Break down into atomic "Red/Green" steps.
4.  **Constitution Check**: No code is committed to `app/` without verifying alignment with [policies](./.specify/memory/constitution.md).

---

## 🗺️ Repository Map (The Brain vs. The Body)

```mermaid
graph TD
    subgraph Brain[The Brain (.specify/)]
        C[constitution.md] -->|Governs| S[Specs]
        S -->|Informs| P[Plans]
    end
    
    subgraph Body[The Body (app/ & tests/)]
        A[Skills (app/skills)] -->|Validated By| T[Tests (tests/)]
        T -->|Enforces| C
    end
    
    archive[Legacy Archive] -.-> Brain
```

### The System Modules
*   **The Brain (`.specify/`):** The Immutable Constitution and Specifications.
*   **The Body (`app/`):** The Execution Modules:
    *   📡 **The Sensor (`trend_fetcher.py`):** OpenClaw Social I/O on TCP 18789.
    *   🏭 **The Worker (`synthesis.py`):** Pydantic-AI Video/Asset generation.
    *   ⚖️ **The Judge (`governance.py`):** Ledger signing and Budget Enforcement.
*   **The Police (`tests/`):** Automated Governance Layer enforcing the Constitution.

---

## ⚡ Technical Foundation & Quick Start

**The Stack:**
*   🐍 **Runtime:** Python 3.12 (Managed by `uv`)
*   🧠 **Cognition:** Pydantic-AI (Structured Reasoning)
*   🐳 **Infrastructure:** Docker (Multi-stage, Distroless-grade)
*   🧪 **Verification:** Pytest (TDD Safety Net)

### The Power Commands
| Command | Action | Purpose |
| :--- | :--- | :--- |
| `make setup` | `uv sync` | Installs dependencies in a hermetic environment. |
| `make test` | `uv run pytest` | Runs the TDD Safety Net (Logic & Governance Checks). |
| `make spec-check` | Audit Script | Verifies that `.specify/specs/` artifacts are present. |
| `make docker-test` | `docker build` | Verifies the "Lethal Trifecta" in the container runtime. |

---

## 🔍 Reviewer Quick-Start (Loom Walkthrough)

**Examiners, verify these 3 Sovereign Traits:**
1.  **The Law:** Check `.specify/memory/constitution.md` for the immutable **$10.00 Cap**.
2.  **The Guardrails:** Run `make test`. Confirm **Controlled Failures** (The Red Phase).
3.  **The Isolation:** detailed in `Dockerfile`. Verify **Non-Root** user setup.

---

## 🔴 Proof of TDD (Red Phase Status)

> [!IMPORTANT]
> **Status: VERIFIED RED PHASE**
>
> The project is currently in the **Red Phase**. All 7 tests in the suite FAIL by design.
>
> **Why?** These failures prove that our Governance Guardrails (Budget Caps, Vibe Scores) are *active* and will reject any implementation that does not strictly adhere to the Constitution. We do not write passing code until the tests prove the failure mode.

---

