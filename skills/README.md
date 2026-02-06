# 🧠 Project Chimera: Agent Skills Registry

## Overview
This directory contains the "Interface Contracts" for the specialized skills that power the Chimera Swarm. Each skill is a modular unit of capability, defined by strict input/output models using Pydantic.

## The Skill Trinity

| Skill Name | Role | File | Responsibility |
| :--- | :--- | :--- | :--- |
| **skill_trend_pulse** | The Sensor | `skill_trend_pulse.md` | Detects viral trends on MoltBook with high "Vibe Score". |
| **skill_asset_synthesis** | The Worker | `skill_asset_synthesis.md` | Orchestrates media generation and video processing. |
| **skill_sovereign_governance** | The Judge | `skill_sovereign_governance.md` | Enforces budget caps and security protocols before publishing. |

## 2. Agent Interaction Flow (Sequence Diagram)

This diagram illustrates the mandatory orchestration between the Planner (Sensor), Worker (Executor), and Judge (Governor) **BEFORE** any external MCPs (Filesystem/GitHub) are touched.

```mermaid
sequenceDiagram
    participant Planner
    participant Worker
    participant Judge
    participant Filesystem
    participant Ledger
    
    Note over Planner, Judge: Internal Swarm Operations (Pydantic-AI)
    
    Planner->>Planner: skill_trend_pulse.detect()
    Planner->>Worker: Escalate Trend (Vibe Score > 0.8)
    
    Worker->>Worker: skill_asset_synthesis.generate()
    Worker->>Filesystem: Write Temporary Asset (/staging)
    Worker->>Judge: Request Publication Proposal
    
    Note over Judge: Zero-Trust Verification
    
    Judge->>Judge: skill_sovereign_governance.audit()
    Judge->>Judge: Check Budget <= $10.00
    
    alt Approved
        Judge->>Ledger: Sign Intent (Get SHA-256)
        Ledger-->>Judge: Approval Hash
        Judge->>Worker: Broadcast Authorization (with Hash)
    else Rejected
        Judge->>Worker: REJECTED (Reason: Budget Exceeded)
    end
```

## Usage
Agents must load a skill's interface contract before invoking it. All inputs must validate against the provided Pydantic models.
