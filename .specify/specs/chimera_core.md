# Project Chimera Core Specification

**Intent**: To build a Self-Governing Autonomous System capable of identifying high-value trends, synthesizing content assets, and executing sovereign governance commands without human intervention.

## 1. System Architecture
The system operates as a **Hierarchical Swarm**:
*   **The Sensor (Trend Pulse):** Ingests raw signal from OpenClaw/MoltBook.
*   **The Worker (Asset Synthesis):** Orchestrates asset creation (YouTube MP4) using Pydantic-AI.
*   **The Judge (Sovereign Governance):** fiscal and security gatekeeper.
*   **The Ledger:** Immutable audit trail of all intents (PostgreSQL).

## 2. Technical Stack (The Tooling)
*   **Language:** Python 3.12+ (uv managed)
*   **Container:** Docker (Multi-stage, distroless-like slim python)
*   **Orchestration:** Docker Compose
*   **Tests:** pytest (TDD Safety Net)
*   **CI/CD:** GitHub Actions (Automated Auditor)

## 3. Automation Flow
1.  **Input:** TCP Stream (Trend Data).
2.  **Process:**
    *   Planner filters for `vibe_score > 0.8`.
    *   Worker drafts content proposal.
    *   Judge verifies budget (< $10.00) and security.
3.  **Output:** 
    *   Signed Ledger Entry.
    *   Synthesized Asset.
    *   Telemetry Broadcast (OpenClaw).

## 4. MCP Integration (The Lethal Trinity)
*   **GitHub MCP:** Commits code/data ~ ONLY if signed by Judge hash.
*   **TenX MCP:** Validates academic rigor and compliance.
*   **Filesystem MCP:** Restricted local I/O handling.

*Derived from `specs/technical.md` and `research/tooling_strategy.md`.*
