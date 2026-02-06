# Architecture Strategy: Project Chimera (Phase 1 Strategic Baseline)

## FastRender Swarm Pattern

**Planner (Strategic):**
- Decomposes high-level campaign goals into executable tasks.
- Maintains the GlobalState, monitors trends, and dynamically replans in response to context shifts.
- Spawns Sub-Planners for domain-specific strategies.

**Worker (Creative/Technical):**
- Executes atomic tasks assigned by the Planner.
- Consumes MCP Tools for content generation, data retrieval, and external API calls.
- Includes specialized Workers (e.g., MoltBook-Sync Worker) for protocol compliance.

**Judge (Safety):**
- Reviews all Worker outputs for brand safety, persona alignment, and compliance with internal governance (BoardKit).
- Approves, rejects, or escalates tasks to Human-in-the-Loop (HITL) review.
- Implements Optimistic Concurrency Control (OCC) for state consistency.

## Dual-Gated Governance (Innovation)

To resolve the MoltBook/Chimera moderation conflict, Chimera employs a dual-gated governance model:
- **Internal Gate:** The Judge enforces brand safety, ethical standards, and strategic alignment.
- **External Gate:** The MoltBook-Sync Worker monitors and synchronizes with external peer-moderation protocols (e.g., Submolts), ensuring compliance with community-driven security and moderation standards.
- Only content passing both gates is eligible for external deployment.

## Intent-Based Ledgering

All x402 (agentic commerce) transactions are recorded in PostgreSQL with full traceability:
- Each transaction is linked to its originating Prompt/Intent hash.
- The schema includes fields for transaction metadata, prompt history, and agent provenance.
- Enables auditability, compliance, and semantic linkage between business goals and financial actions.

## Hybrid Persistence

- **Weaviate (Semantic Long-term Memory):**
  - Stores agent memories, persona definitions, and world knowledge for RAG pipelines.
  - Enables semantic retrieval for context-aware reasoning and persona evolution.
- **PostgreSQL (Immutable Intent Ledgering):**
  - Records all transactions, prompt hashes, and audit trails.
  - Ensures data integrity, compliance, and supports intent-based version control.
- This hybrid approach balances flexible semantic memory with robust, immutable ledgering for full traceability.

## Human-in-the-Loop (HITL) Workflow

- All external deployments are staged in the `/staging` directory.
- A signed Git commit from the Lead Architect is required to approve and release staged content.
- This workflow enforces human oversight for high-impact actions and external integrations.

## System Flow Diagram (Mermaid.js)

```mermaid
flowchart TD
    UserPrompt[User Prompt]
    Planner[Planner: Decompose & Assign]
    Worker[Worker: Execute Task]
    Judge[Judge: Internal Brand Safety]
    MoltBookSync[MoltBook-Sync Worker: Peer Moderation]
    HITL[Human-in-the-Loop: /staging Approval]
    Ledger[PostgreSQL: Intent Ledger]

  ## Security & Financial Constraints

  **Prompt Injection Mitigation:**
  The Judge will enforce a 'System Prompt' isolation layer, inspecting all Worker outputs for signs of prompt injection or malicious instructions before any output is passed to the Planner or external systems. This ensures that only sanitized, policy-compliant content is allowed to propagate, reducing the risk of agent drift or external manipulation.

  **Wallet Guardrails:**
  All Coinbase AgentKit transactions are capped at $10 USD equivalent per transaction. Any transaction request exceeding this threshold will require explicit, signed Human-in-the-Loop (HITL) approval from the Lead Architect. This prevents unauthorized or excessive spending and enforces financial discipline.

  **Input Sanitization:**
  All external data ingested from OpenClaw forums or other agent networks must be sanitized and validated before being injected into the Planner's context. This includes stripping or neutralizing potentially harmful instructions, scripts, or malformed data, ensuring the integrity and safety of the agent's reasoning process.
    Memory[Weaviate: Semantic Memory]
    Execution[Final Execution]

    UserPrompt --> Planner
    Planner --> Worker
    Worker --> Judge
    Judge --> MoltBookSync
    MoltBookSync --> HITL
    HITL --> Execution
    Worker --> Memory
    Worker --> Ledger
    Judge --> Ledger
    MoltBookSync --> Ledger
```

---

This document formalizes the strategic architecture for Project Chimera, resolving protocol conflicts and establishing a foundation for scalable, compliant, and agentic operations.
