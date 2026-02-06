# 🛠️ Project Chimera: functional.md

## 1. Agent Personas (The Swarm)

### 🧠 The Planner (The Strategist)
- **Role:** Observer and Decision Maker.
- **Capability:** Scans OpenClaw status feeds and MoltBook trends.
- **Output:** A "Content Proposal" JSON containing a trend ID and a creative angle.

### 👷 The Worker (The Creator)
- **Role:** Synthesizer and Producer.
- **Capability:** Calls video synthesis tools and AgentKit for resources.
- **Output:** A draft video asset and an intent-ledger entry.

### ⚖️ The Judge (The Auditor)
- **Role:** Brand Safety and Compliance.
- **Capability:** Compares Worker output against [_meta.md](./_meta.md) constraints.
- **Output:** Approval (to publishing) or Rejection (back to Planner).

---


## 2. Core User Stories (Agentic Context)

### Story A (Trend Discovery)
> As a Planner, I want to identify the top 3 high-momentum trends on MoltBook so that I can propose relevant content to the swarm.
**Acceptance Criteria:**
- Trends must be filtered to only those with >75% sentiment confidence.
- The Content Proposal JSON must include the confidence score for each trend.

### Story B (Financial Safety)
> As a Judge, I want to block any AgentKit transaction exceeding $10 USD so that I prevent catastrophic financial drift. (See [_meta.md](./_meta.md) Financial constraint)
**Acceptance Criteria:**
- Any blocked transaction must log a 'Security Alert' entry in the intent-ledger.
- The alert must include the transaction amount, agent ID, and timestamp.

### Story C (Self-Correction)
> As a Swarm, I want to retry a failed synthesis task up to 3 times before triggering a Human-in-the-Loop (HITL) alert.
**Acceptance Criteria:**
- Each retry must increment a retry_count in the task metadata.
- If retry_count > 3, the task is escalated to HITL and logged.

---


## 3. Requirements Checklist (MoSCoW)

| Priority    | Requirement                  | Business Value                                      |
|------------|------------------------------|-----------------------------------------------------|
| Must Have  | Deterministic uv runtime      | Ensures reproducibility and auditability            |
| Must Have  | Hierarchical Swarm logic      | Enables scalable, parallel, and safe agent actions  |
| Must Have  | AgentKit Integration          | Provides secure, autonomous commerce                |
| Should Have| Cross-agent feedback loops    | Improves learning and error correction              |
| Should Have| OpenClaw status broadcast     | Enhances network visibility and collaboration       |
| Could Have | Automated sentiment scoring   | Boosts content relevance and engagement             |

---

## 4. Operational State Map

The Swarm can be in one of the following states:
- **IDLE:** Awaiting new tasks or triggers.
- **ANALYZING:** Planner is scanning trends and preparing proposals.
- **SYNTHESIZING:** Worker is generating content or assets.
- **AUDITING:** Judge is reviewing outputs for compliance and safety.
- **ERROR:** A critical failure or repeated rejection has occurred; escalation required.

---


## 5. Success Definition

**Definition of Done:**
A single swarm cycle is considered successful when:
- The Planner proposes a trend with >75% sentiment confidence.
- The Worker produces a draft video asset and intent-ledger entry.
- The Judge either approves the output for publishing or, after up to 3 retries, escalates to HITL if unresolved.
- All actions and decisions are logged for traceability and compliance.
- The Intent-Ledger is committed to persistent storage (e.g., PostgreSQL).

---

## 6. Lifecycle Sequence

```mermaid
sequenceDiagram
	participant Planner
	participant Worker
	participant Judge
	participant Ledger
	Planner->>Worker: Propose Content (trend, confidence)
	Worker->>Ledger: Draft Asset, Log Intent
	Worker->>Judge: Submit Draft
	Judge->>Ledger: Approve/Reject, Log Result
	alt Approved
		Judge->>Ledger: Commit Success
	else Retry
		Judge->>Planner: Request Revision
		loop Up to 3 Retries
			Planner->>Worker: Revise Proposal
			Worker->>Judge: Resubmit Draft
			Judge->>Ledger: Log Result
		end
		Judge->>Ledger: Escalate to HITL if unresolved
	end
```

---

## 7. Data Traceability

Each Intent-Ledger entry must include:

| Field      | Description                        |
|------------|------------------------------------|
| Timestamp  | UTC time of the event              |
| AgentID    | Unique identifier for the agent    |
| Intent     | Action or decision taken           |
| Hash       | Cryptographic hash of the payload  |
| Result     | Outcome (Success, Rejected, Escalated) |

---

## 8. Protocol Interaction (OpenClaw)

Every state change in the Operational State Map must trigger an OpenClaw status update. For example, when the swarm transitions to ANALYZING, an update such as `Chimera-1 is now ANALYZING` must be broadcast to OpenClaw. This ensures real-time observability and external orchestration compatibility.

---

## 9. HITL Protocol

When a task is escalated to Human-in-the-Loop (HITL), the system must provide the human operator with a 'Forensic Summary' containing:
- The original prompt or input that triggered the task
- The explicit reason for failure or escalation
- The proposed fix or next action recommended by the swarm

This summary must be delivered in a structured, machine-readable format.

---

## 10. Non-Functional Requirements

- **Latency:** Trend analysis must complete within 300 seconds of a trigger.
- **Security:** AgentKit keys must never be logged in the Intent-Ledger, even in 'ERROR' states.
- **Portability:** The system must run identically in any uv environment, ensuring consistent behavior and results across deployments.