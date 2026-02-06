# AI Governance Policy (The Red Lines)

This document establishes the **Non-Negotiable Rules** for any Artificial Intelligence (Planner, Worker, or Code Assistant) interacting with the Project Chimera repository.

## Rule 1: Sovereign Budget Hard Cap
> **Reject any code modification that alters the `$10.00` hard budget cap in `app/skills/governance.py`.**
- **Rationale:** The `MAX_SPEND` constant is the financial safety interlock. It is immutable without human Consensus override.

## Rule 2: Protocol Compliance
> **Flag any I/O operation that does not use the OpenClaw TCP 18789 protocol.**
- **Rationale:** All external monitoring must occur via the encrypted `skill_trend_pulse` sensor to prevent data leakage or unsanctioned API usage.

## Rule 3: Vibe Score Threshold
> **Ensure all 'Planner' logic strictly enforces the `vibe_score > 0.8` threshold before escalating to 'Worker'.**
- **Rationale:** Project Chimera operates only on high-confidence trends. Diluting this threshold wastes resources on low-impact signals.

---
*Verified by Project Chimera Governance Module.*
