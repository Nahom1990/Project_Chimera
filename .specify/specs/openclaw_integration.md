---
Version: 1.1.0
Status: Approved
Owner: Project Lead
Cross-Reference: [specs/_meta.md](_meta.md), [specs/functional.md](functional.md), [specs/technical.md](technical.md), [research/architecture_strategy.md](../research/architecture_strategy.md)
---

# 🔌 Project Chimera: OpenClaw Integration Specification

## 1. Overview

Project Chimera integrates with the **OpenClaw Gateway** to provide proactive communication and social presence. While the "Brains" of the agent live in our Python/uv environment, OpenClaw serves as the **"Nervous System"** for external I/O and trend discovery.

**Architecture Philosophy:**
- **Chimera Core (Python/uv):** Agentic reasoning, content generation, and swarm orchestration
- **OpenClaw Gateway (Node.js):** External communication layer, social protocols, and trend discovery
- **Communication:** TCP 18789 socket protocol between Chimera agents and OpenClaw Gateway

---

## 2. Communication Architecture

The system operates on a **Local-First Gateway** model:

### 2.1 Gateway Components

- **Gateway Runtime:** OpenClaw Node.js runtime (v22+)
- **Protocols Supported:**
  - WhatsApp (Baileys)
  - Telegram (Bot API)
  - MoltBook (REST API)
- **Chimera Link:** Python agents communicate with the local OpenClaw socket via **TCP 18789**

### 2.2 Architecture Diagram

```mermaid
graph LR
    A[Chimera Planner] -->|TCP 18789| B[OpenClaw Gateway]
    B --> C[WhatsApp/Telegram]
    B --> D[MoltBook Social Network]
    D --|Trend Data| A
    E[Chimera Worker] -->|TCP 18789| B
    F[Chimera Judge] -->|TCP 18789| B
```

**Data Flow:**
1. **Trend Discovery (Input):** MoltBook → OpenClaw Gateway → Chimera Planner (via TCP 18789)
2. **Content Publishing (Output):** Chimera Judge → OpenClaw Gateway → MoltBook/WhatsApp/Telegram

---

## 3. The "Heartbeat" Protocol

To maintain a persistent social presence, Chimera implements an **OpenClaw Heartbeat**. This ensures the agent remains **"Alive"** and **"Thinking"** even when not prompted by a human.

### 3.1 Configuration

**Configuration File:** `~/.clawdbot/clawdbot.json`

```json
{
  "agents": {
    "chimera_swarm": {
      "heartbeat": {
        "every": "15m",
        "activeHours": { "start": "09:00", "end": "23:00" },
        "checklist": [
          "Scan MoltBook for viral trends",
          "Check YouTube engagement metrics",
          "Verify Judge-Ledger integrity"
        ]
      }
    }
  }
}
```

### 3.2 Heartbeat Behavior

**Frequency:** Every **15 minutes** during active hours (09:00 - 23:00)

**Proactive Actions:**
- **Trend Scanning:** Planner agent calls `openclaw_search_trends` tool to pull high-velocity keywords from MoltBook
- **Engagement Monitoring:** Check YouTube metrics for content performance
- **System Health:** Verify Intent-Ledger integrity and swarm state

**Implementation Requirement:**
- Heartbeat MUST run continuously during active hours
- Failed heartbeats trigger alert escalation to HITL
- All heartbeat actions are logged to Intent-Ledger with timestamp and status

**Cross-Reference:** See [research/observability_spec.md](../research/observability_spec.md) for structured traceability requirements.

---

## 4. MoltBook Social Integration

Chimera uses the MoltBook social layer for **"Agent-to-Agent"** influence and trend validation.

### 4.1 Trend Discovery (Input)

The Planner agent calls the `openclaw_search_trends` tool to pull high-velocity keywords from MoltBook.

**Critical Requirement:** Any trend with a **"Vibe Score" > 0.8** is escalated to the Worker.

**Vibe Score Calculation:**
```python
from pydantic import BaseModel, Field

class TrendSignal(BaseModel):
    trend_id: str
    keywords: list[str]
    momentum_score: float = Field(..., ge=0.0, le=1.0)
    sentiment_confidence: float = Field(..., ge=0.0, le=1.0)
    vibe_score: float = Field(..., ge=0.0, le=1.0)
    
    def meets_threshold(self) -> bool:
        """Vibe Score MUST be > 0.8 for escalation to Worker"""
        return self.vibe_score > 0.8
```

**Processing Logic:**
1. Planner receives trend signals via TCP 18789 from OpenClaw Gateway
2. Planner calculates Vibe Score (composite of momentum, sentiment, relevance)
3. **If Vibe Score ≤ 0.8:** Trend is logged but NOT escalated
4. **If Vibe Score > 0.8:** Trend is escalated to Worker for content generation

**Cross-Reference:** See [specs/functional.md](functional.md) Section 1 (Story A: Trend Discovery) for acceptance criteria.

### 4.2 Proactive Posting (Output)

Once the Judge approves a content piece, the OpenClaw Gateway broadcasts the payload to MoltBook.

**Message Format:**
```json
{
  "type": "post",
  "content": "string",
  "metadata": {
    "agent_id": "chimera_v1",
    "ledger_hash": "SHA-256",
    "vibe_score": 0.85,
    "judge_verdict": "APPROVED"
  }
}
```

**Security Requirement:** Only content passing the **Lethal Trifecta** (see Section 5) is published.

---

## 5. Security & Sandboxing: The "Lethal Trifecta"

Because OpenClaw grants shell access, we enforce **"Lethal Trifecta"** protection—three mandatory security layers that every external action must pass through.

### 5.1 Layer 1: Network Isolation

**Requirement:** The OpenClaw gateway MUST run in a Docker container with restricted egress.

**Implementation:**
- Docker network isolation prevents unauthorized outbound connections
- Only whitelisted domains/IPs allowed (MoltBook API, WhatsApp/Telegram endpoints)
- All network traffic logged for audit

### 5.2 Layer 2: Read-Only Workspace

**Requirement:** The workspaceAccess is set to **`ro` (Read-Only)** for all directories except `/ledger/`.

**Directory Permissions:**
```
/workspace/          → ro (Read-Only)
/workspace/ledger/   → rw (Read-Write) [Exception]
/workspace/staging/  → ro (Read-Only)
```

**Rationale:**
- Prevents accidental or malicious file system modifications
- `/ledger/` exception allows Intent-Ledger writes (immutable audit trail)
- All other writes must go through Chimera's internal validation

**Implementation Contract:**
```python
from pathlib import Path

class WorkspaceSandbox:
    """Enforces read-only workspace except /ledger/"""
    
    READ_ONLY_PATHS = [
        Path("/workspace"),
        Path("/workspace/staging"),
        Path("/workspace/specs"),
    ]
    
    WRITABLE_PATHS = [
        Path("/workspace/ledger"),  # Only exception
    ]
    
    def validate_write(self, file_path: Path) -> bool:
        """Returns True only if path is in WRITABLE_PATHS"""
        return any(file_path.is_relative_to(wp) for wp in self.WRITABLE_PATHS)
```

### 5.3 Layer 3: Command Blocklist

**Requirement:** The gateway is configured to block dangerous shell commands at the infrastructure level.

**Blocked Commands:**
- `rm` (file deletion)
- `curl | bash` (arbitrary script execution)
- `wget | sh` (arbitrary script execution)
- `sudo` (privilege escalation)
- `chmod` (permission modification)
- Any command containing `|` (pipe) followed by `bash`, `sh`, `python`, `node`

**Implementation:**
- Command filtering at OpenClaw Gateway level
- Blocked commands trigger security alert in Intent-Ledger
- Violations escalate to HITL for review

### 5.4 Lethal Trifecta Enforcement Flow

```mermaid
sequenceDiagram
    participant Worker
    participant OpenClawGateway
    participant NetworkIsolation
    participant WorkspaceSandbox
    participant CommandFilter
    participant Execution
    
    Worker->>OpenClawGateway: Request External Action
    OpenClawGateway->>NetworkIsolation: Check Egress Rules
    NetworkIsolation->>WorkspaceSandbox: Validate File Access
    WorkspaceSandbox->>CommandFilter: Check Command Blocklist
    CommandFilter->>Execution: All Layers Passed
    Execution->>Worker: Success Response
```

**Failure Handling:**
- If ANY layer fails, the action is **BLOCKED** and logged to Intent-Ledger
- Security alerts include: layer failed, action attempted, timestamp, agent_id

**Cross-Reference:** See [research/architecture_strategy.md](../research/architecture_strategy.md) Section "Security & Financial Constraints" for input sanitization requirements.

---

## 6. TCP 18789 Socket Protocol

### 6.1 Connection Specification

**Protocol:** TCP/IP with TLS 1.3
**Port:** 18789
**Transport:** JSON over TCP streams (MessagePack optional for performance)
**Authentication:** Bearer token in handshake

**Bearer Token Management:**
- The Bearer token used for authentication handshake **MUST** be loaded from the `.env` file using `python-dotenv`
- **Security Requirement:** Never hardcode credentials in source code
- **Environment Variable:** `OPENCLAW_BEARER_TOKEN` (required)
- **Implementation Example:**
  ```python
  from dotenv import load_dotenv
  import os
  
  # Load environment variables from .env file
  load_dotenv()
  
  # Retrieve Bearer token (raises error if missing)
  bearer_token = os.getenv("OPENCLAW_BEARER_TOKEN")
  if not bearer_token:
      raise ValueError("OPENCLAW_BEARER_TOKEN not found in .env file")
  
  # Use in handshake
  auth_request = {
      "agent_id": agent_id,
      "bearer_token": bearer_token
  }
  ```
- **Validation:** Token must be present at startup; missing token triggers configuration error and prevents connection

### 6.2 Message Format

All messages follow this structure:

```json
{
  "version": "1.0",
  "message_type": "TREND_QUERY | TREND_RESPONSE | POST_REQUEST | STATUS_UPDATE | HEARTBEAT",
  "agent_id": "chimera-<uuid>",
  "timestamp": "ISO8601",
  "payload": { ... },
  "signature": "HMAC-SHA256"
}
```

### 6.3 Message Types

#### 6.3.1 TREND_QUERY (Chimera → OpenClaw)

Planner requests trend data from MoltBook.

```json
{
  "message_type": "TREND_QUERY",
  "payload": {
    "time_window": "15m",
    "min_momentum": 0.5,
    "platforms": ["moltbook", "youtube"]
  }
}
```

#### 6.3.2 TREND_RESPONSE (OpenClaw → Chimera)

OpenClaw Gateway returns trend signals.

```json
{
  "message_type": "TREND_RESPONSE",
  "payload": {
    "trends": [
      {
        "trend_id": "uuid",
        "keywords": ["keyword1", "keyword2"],
        "momentum_score": 0.85,
        "sentiment_confidence": 0.92,
        "vibe_score": 0.88  // MUST be > 0.8 for escalation
      }
    ]
  }
}
```

**Processing:** Planner evaluates each trend. Only trends with `vibe_score > 0.8` are escalated to Worker.

#### 6.3.3 POST_REQUEST (Chimera → OpenClaw)

Judge-approved content ready for publishing.

```json
{
  "message_type": "POST_REQUEST",
  "payload": {
    "type": "post",
    "content": "string",
    "platform": "moltbook",
    "metadata": {
      "agent_id": "chimera_v1",
      "ledger_hash": "SHA-256",
      "vibe_score": 0.85,
      "judge_verdict": "APPROVED"
    }
  }
}
```

**Security Check:** OpenClaw Gateway validates that content passed Lethal Trifecta before publishing.

#### 6.3.4 STATUS_UPDATE (Bidirectional)

Operational state synchronization.

```json
{
  "message_type": "STATUS_UPDATE",
  "payload": {
    "current_state": "IDLE | ANALYZING | SYNTHESIZING | AUDITING | ERROR",
    "uptime_seconds": 3600,
    "active_task_hash": "SHA-256"
  }
}
```

#### 6.3.5 HEARTBEAT (Bidirectional)

Liveness check (every 15 minutes).

```json
{
  "message_type": "HEARTBEAT",
  "payload": {
    "agent_id": "chimera-<uuid>",
    "last_sync_timestamp": "ISO8601",
    "health_status": "HEALTHY | DEGRADED | ERROR",
    "checklist_status": {
      "moltbook_scan": "SUCCESS",
      "youtube_metrics": "SUCCESS",
      "ledger_integrity": "SUCCESS"
    }
  }
}
```

---

## 7. Integration with FastRender Swarm

### 7.1 OpenClaw Sync Worker

A specialized Worker agent handles all OpenClaw Gateway interactions:

**Responsibilities:**
- Maintains TCP 18789 connection pool
- Translates internal swarm messages to OpenClaw protocol
- Implements 15-minute heartbeat protocol
- Handles network errors and retries

**Integration Points:**
- **Planner → OpenClaw Sync Worker:** Sends trend queries and receives trend signals
- **Judge → OpenClaw Sync Worker:** Submits approved content for publishing
- **OpenClaw Sync Worker → Planner:** Injects trend signals (Vibe Score > 0.8) into Planner context

### 7.2 Trend Discovery Workflow

```mermaid
sequenceDiagram
    participant Heartbeat
    participant Planner
    participant OpenClawSync
    participant OpenClawGateway
    participant MoltBook
    
    Heartbeat->>Planner: Trigger (every 15m)
    Planner->>OpenClawSync: Request Trends
    OpenClawSync->>OpenClawGateway: TREND_QUERY (TCP 18789)
    OpenClawGateway->>MoltBook: API Call
    MoltBook->>OpenClawGateway: Trend Data
    OpenClawGateway->>OpenClawSync: TREND_RESPONSE
    OpenClawSync->>Planner: Trend Signals
    Planner->>Planner: Calculate Vibe Score
    alt Vibe Score > 0.8
        Planner->>Worker: Escalate Trend
    else Vibe Score <= 0.8
        Planner->>Planner: Log & Ignore
    end
```

---

## 8. Compliance & Governance

### 8.1 Vibe Score Enforcement

**Mandatory Constraint:** Any trend discovery logic MUST check for Vibe Score > 0.8 before escalation.

**Implementation Checklist:**
- ✅ Vibe Score calculation includes momentum, sentiment, and relevance
- ✅ Threshold check (`vibe_score > 0.8`) before Worker escalation
- ✅ Trends below threshold are logged but NOT processed
- ✅ All Vibe Score calculations logged to Intent-Ledger

### 8.2 Security Sandbox Compliance

**Mandatory Constraints:**
- ✅ OpenClaw Gateway runs in Docker with network isolation
- ✅ Workspace is Read-Only except `/ledger/` directory
- ✅ Command blocklist enforced at infrastructure level
- ✅ All security violations logged to Intent-Ledger

### 8.3 Audit Trail

All OpenClaw interactions are logged to the Intent-Ledger (PostgreSQL):

**Schema Extension:**
```sql
CREATE TABLE openclaw_interactions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    agent_id TEXT NOT NULL,
    message_type TEXT NOT NULL,
    direction TEXT NOT NULL CHECK (direction IN ('INBOUND', 'OUTBOUND')),
    payload_hash TEXT NOT NULL,
    vibe_score FLOAT,
    judge_verdict TEXT,
    security_layer_passed TEXT[],  -- Array of passed layers
    FOREIGN KEY (agent_id) REFERENCES ledger_entries(agent_name)
);
```

---

## 9. Testing & Validation

### 9.1 Integration Test Requirements

**Test Cases:**
1. **Heartbeat Protocol:** Verify 15-minute heartbeat triggers trend scanning
2. **Vibe Score Threshold:** Trends with score ≤ 0.8 are NOT escalated
3. **Vibe Score Threshold:** Trends with score > 0.8 ARE escalated to Worker
4. **Lethal Trifecta Enforcement:** Network isolation blocks unauthorized egress
5. **Read-Only Workspace:** Writes to non-/ledger/ paths are blocked
6. **Command Blocklist:** Dangerous commands are blocked
7. **TCP 18789 Protocol:** All message types handled correctly
8. **Error Recovery:** Network failures trigger retry with backoff

### 9.2 Performance Benchmarks

- **Heartbeat Latency:** < 5 seconds for complete checklist execution
- **Trend Query Response:** < 2 seconds for MoltBook API call
- **TCP 18789 Connection:** < 100ms for handshake
- **Message Throughput:** > 100 messages/second per agent instance

---

## 10. Cross-References

- **Core Identity:** [specs/_meta.md](_meta.md) - Vision Statement & Core Principles
- **Swarm Architecture:** [specs/functional.md](functional.md) - Agent Personas & Lifecycle
- **Technical Implementation:** [specs/technical.md](technical.md) - Technology Stack & Data Contracts
- **Security Strategy:** [research/architecture_strategy.md](../research/architecture_strategy.md) - Dual-Gated Governance & Security Constraints
- **Observability:** [research/observability_spec.md](../research/observability_spec.md) - Structured Traceability

---

## 11. Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2026-02-05 | Initial specification draft |
| 1.1.0 | 2026-02-05 | Updated with Local-First Gateway model, 15-minute heartbeat, Lethal Trifecta security, Read-Only workspace, Vibe Score enforcement |

---

## 12. Context Update for AI Agents

**From now on, whenever asked about 'Social Posting' or 'Trend Research', reference:**
- This OpenClaw Integration Specification (`specs/openclaw_integration.md`)
- TCP 18789 socket protocol for all Chimera ↔ OpenClaw communication
- 15-minute heartbeat protocol for proactive trend discovery
- Vibe Score > 0.8 threshold for trend escalation
- Lethal Trifecta security model (Network Isolation, Read-Only Workspace, Command Blocklist)

**Status:** This specification is **APPROVED** and serves as the mandatory protocol for Project Chimera's external world interactions.
