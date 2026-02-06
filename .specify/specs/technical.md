
# 🧑‍💻 Project Chimera: technical.md

## Security Policy

**Zero-Trust Agent Communication:**
All agent-to-agent and agent-to-database communications are governed by a zero-trust model. The Judge must validate every payload hash before approval or escalation, ensuring no unverified data is ever processed or published.


## 1. Technology Stack

- **Runtime:** Python 3.12+ (managed by uv)
- **Agent Framework:** Pydantic-AI (for structured output and type safety)
- **Commerce:** Coinbase AgentKit (for on-chain actions)
- **Database:** PostgreSQL (Intent-Ledger) & Weaviate (Persona Memory)


---

## 1.1 System Component Diagram

```mermaid
graph TD
  subgraph Local_uv_Environment
    Planner
    Worker
    Judge
  end
  Planner -- Pydantic-AI JSON --> Worker
  Worker -- Pydantic-AI JSON --> Judge
  Judge -- Ledger Write --> PostgreSQL[(PostgreSQL)]
  Worker -- Persona Memory --> Weaviate[(Weaviate)]
  Judge -- Status Update --> OpenClaw[OpenClaw Network]
  PostgreSQL -- Indexes/Queries --> Local_uv_Environment
  Weaviate -- Vector Search --> Local_uv_Environment
```

## 2. System Architecture

Chimera employs a Hierarchical Swarm pattern:

- **Planner:** `agent_planner.py`
- **Worker:** `agent_worker.py`
- **Judge:** `agent_judge.py`

Agents communicate via structured Pydantic models and operate in a dual-gated governance loop for safety and compliance.

---

## 3. Data Contracts (Pydantic Models)

### ContentProposal (Planner → Worker)
Defines the creative direction for a content cycle.

```json
{
  "trend_id": "string",
  "creative_angle": "string",
  "confidence_score": "float",
  "suggested_hashtags": ["string"]
}
```

*Cross-Reference: See 'Acceptance Criteria' in functional.md for confidence_score usage.*

### ActionResult (Worker → Judge)
Defines the result of an agentic action.

```json
{
  "task_id": "UUID",
  "status": "SUCCESS | FAILED",
  "output_url": "string",
  "intent_log": "string",
  "cost_estimate": "float"
}
```

---


## 4. Database Schema


**Table:** `ledger_entries`

| Column           | Type        | Constraints                |
|------------------|------------|---------------------------|
| id               | UUID        | PRIMARY KEY                |
| proposal_id      | UUID        | FOREIGN KEY (ContentProposal) |
| timestamp        | TIMESTAMPTZ | DEFAULT NOW(), INDEXED (B-Tree) |
| agent_name       | TEXT        | NOT NULL                   |
| intent_statement | TEXT        | NOT NULL                   |
| payload_hash     | TEXT        | NOT NULL (SHA-256)         |


**Indexing Strategy:**
- B-Tree index on `timestamp` for efficient time-based queries.

**Data Integrity Rule:**
- All Ledger Writes and AgentKit Transactions must be Atomic, using PostgreSQL transactions (BEGIN/COMMIT) to guarantee consistency and prevent partial writes.

---


## 5. Persistence (Weaviate)

Weaviate is used for long-term, semantic memory storage of agent personas, trend histories, and contextual embeddings.


### SovereignMemory Class (Weaviate)

```json
{
  "class": "SovereignMemory",
  "properties": {
    "content_embedding": "vector[float]",  // Dense vector for semantic search
    "metadata_json": "blob",               // Arbitrary metadata as JSON blob
    "cross_ref_id": "UUID"                 // Foreign key to ledger_entries or external refs
  }
}
```


This enables:
- Fast retrieval of relevant past actions and decisions
- Contextual grounding for new proposals
- Scalable, vector-based search for trend and persona data

**Performance Baseline:**
- Vector searches in Weaviate must return results in <50ms.

---


## 6. Communication Protocol

Agents communicate exclusively via Pydantic-AI Type Hints, ensuring 0% schema drift and strict type safety across all agent boundaries. All inter-agent messages are validated against the latest contract definitions before processing.

**Hash Algorithm:**
- All payload hashes (including those validated by the Judge) must use SHA-256 for cryptographic integrity.
---

## 8. Configuration Schema

ProjectSettings (Pydantic Model):

```python
from pydantic import BaseModel, Field, AnyUrl

class ProjectSettings(BaseModel):
    OPENAI_API_KEY: str = Field(..., min_length=32)
    CDP_API_KEY_NAME: str = Field(...)
    DATABASE_URL: AnyUrl
```

All environment variables and configuration files must be validated against this schema at startup.

---

## 9. OpenClaw Broadcast Contract

Status updates to the OpenClaw Network must conform to the following JSON structure:

```json
{
  "agent_id": "string",
  "current_state": "ENUM",
  "uptime": "float",
  "active_task_hash": "SHA-256"
}
```

All fields are required. The `active_task_hash` must be a SHA-256 hash of the current task payload.

---

## 7. Exception Hierarchy

The system defines a strict exception hierarchy for robust error handling:

- **ToolTimeout:** Raised when an external tool or API call exceeds the allowed time window. Triggers a retry or escalation to Judge.
- **InsufficientFunds:** Raised by AgentKit when a transaction cannot be completed due to lack of funds. Triggers a security alert and blocks further action.
- **ValidationError:** Raised when a Pydantic model fails schema validation. The offending payload is logged and rejected; no downstream processing occurs.

All exceptions are logged with context and handled according to the agent's escalation policy.

---

---
