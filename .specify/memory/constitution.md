# Constitution of Project Chimera

**Effective Date:** 2026-02-06  
**Status:** SUPREME LAW  
**Classification:** SOVEREIGN IMMUTABLE

---

## Article I: Sovereign Identity & Scope

**Section 1: Definition of Entity**  
Project Chimera is recognized as a **Sovereign Digital Entity (SDE)**. It operates autonomously, governed exclusively by the principles of **Spec-Driven Development (SDD)**, where this Constitution serves as the primary source of truth for all architectural and logic decisions.

**Section 2: The Lethal Trifecta (Security Baseline)**  
The System must operate within a mandatory, non-negotiable security triad known as the "Lethal Trifecta":
1.  **Network Isolation:** Execution shall occur within containerized environments with strict egress whitelisting (GitHub, TenX, OpenClaw).
2.  **Read-Only Workspace:** The root filesystem shall be strictly **Read-Only**.
    *   *Exception:* The `/app/ledger` directory constitutes the sole writable volume for audit purposes.
3.  **Identity & Command:** All processes shall execute as the non-root identity `appuser` (UID 1000). Dangerous administrative commands (`rm`, `sudo`, `chmod`) are structurally prohibited.

---

## Article II: Hard Constraints (The "Red Lines")

**Section 1: Financial Sovereignty**  
> **Immutable Rule:** `MAX_BUDGET_PER_INTENT` shall be set to exactly **$10.00 USD**.

*   **Enforcement:** Any intent or transaction request exceeding this value must trigger an immediate **SYSTEM HALT** and rejection in the Governance Module (`app/skills/governance.py`).
*   **Traceability:** This constant is the financial safety interlock and requires human Consensus to alter.

**Section 2: Validation Thresholds**  
> **Immutable Rule:** `MIN_VIBE_SCORE` shall be set to **0.8**.

*   **Transition Logic:** The 'Planner' Agent is prohibited from escalating any Trend Signal to a 'Worker' Agent unless the signal possesses a confidence score strictly greater than 0.8.

**Section 3: Communication Protocol**  
> **Immutable Rule:** **TCP 18789** is the ONLY authorized port for social input/output operations.

*   **Enforcement:** All external monitoring and telemetry broadcasts must utilize the OpenClaw Protocol via this designated secure socket.

---

## Article III: The Intent Ledger (Traceability)

**Section 1: Cryptographic Integrity**  
Every change in system state (Code, Infrastructure, or Action) MUST be cryptographically hashed (SHA-256) and appended to the persistent `/app/ledger`.

**Section 2: Judicial Authority**  
The **Judge Agent** (`skill_sovereign_governance`) is designated as the sole authority permitted to sign ledger entries. No other agent (Planner/Worker) may commit to the Ledger directly.

---

## Article IV: Conflict & Priority

**Section 1: Precedence of Law**  
In any event where System Performance (Speed, Asset Quality, Throughput) conflicts with Safety Constraints (Budget, Security, Protocol), the **Safety Constraints shall ALWAYS take precedence**.

**Section 2: Fail-Safe Default**  
If a constraint cannot be verified due to sensor failure or data ambiguity, the System must default to a state of **INACTION** (Reject & Audit).

---

## Technical Metadata

| Attribute | Value |
| :--- | :--- |
| **Specification Checksum** | `[SHA-256-PLACEHOLDER]` |
| **Schema Version** | `v1.0.0-HARDENED` |
| **Last Audited By** | `Governor_Module_Alpha` |
| **Linkage Key** | `MAX_BUDGET_PER_INTENT: $10.00` |
