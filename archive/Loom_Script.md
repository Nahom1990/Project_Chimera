# Loom Demonstration Script: Project Chimera
**Duration:** 5 Minutes  
**Tone:** Authoritative, Senior Engineer, "Sovereign"  
**Goal:** Prove the system is a high-security, spec-driven machine.

---

## 🎬 Phase 1: The Law (0:00 - 1:00)
**Narrative:**  
"Welcome to the final audit of Project Chimera. This is not just a bot; it is a **Sovereign Digital Entity** governed by immutable law. We begin at the Source of Truth: The Constitution."

**Visual Cues:**
*   **File:** `.specify/memory/constitution.md`
*   **Highlight:**
    *   **Line 18:** `MAX_BUDGET_PER_INTENT` ($10.00). *Say: "This is the Red Line."*
    *   **Line 24:** `MIN_VIBE_SCORE` (0.8). *Say: "This is the Quality Gate."*
*   **Narrative:** "These aren't suggestions. They are mathematically enforced constraints."

---

## 🎬 Phase 2: The Protocol (1:00 - 2:00)
**Narrative:**  
"Chimera doesn't just 'connect' to the internet. It speaks strictly via the **OpenClaw Protocol** on the Sovereign Port."

**Visual Cues:**
*   **File:** `README.md`
*   **Highlight:**
    *   **Sentinel Governance Table:** Row 1 (Network / TCP 18789).
*   **File:** `.specify/memory/constitution.md`
*   **Highlight:**
    *   **Article II, Section 3:** "TCP 18789 is the ONLY authorized port."
*   **Narrative:** "We treat social I/O with the same rigor as a banking transaction. Zero leakage."

---

## 🎬 Phase 3: The Enforcement (2:00 - 3:00)
**Narrative:**  
"How do we prove the Law works? By watching it reject non-compliant code. We are currently in the **Verified Red Phase**."

**Visual Cues:**
*   **Terminal Command:** `make test` (or `uv run pytest -v`)
*   **Action:** execution and scroll to the **FAILURES**.
*   **Highlight:**
    *   One failure message mentioning: `Budget limit exceeded ($50.00 > $10.00)`.
    *   One failure message mentioning: `Vibe score 0.7 < 0.8`.
*   **Narrative:** "See this? The system refuses to function because the budget was $50.00. This failure is my proof of safety."

---

## 🎬 Phase 4: The Fortress (3:00 - 4:00)
**Narrative:**  
"Even if the code fails, the infrastructure cannot be compromised. We use the **Lethal Trifecta** architecture."

**Visual Cues:**
*   **File:** `Dockerfile`
*   **Highlight:**
    *   **Line 43-46:** `RUN useradd ... appuser`. *Say: "Identity Isolation."*
    *   **Line 48:** `USER appuser`.
*   **File:** `README.md`
*   **Highlight:**
    *   **Security Architecture Table:** "Filesystem: Read-Only Root".
*   **Narrative:** "If an intruder gets in, they can't write to disk. They can't run as root. They are trapped."

---

## 🎬 Phase 5: The Agent & Traceability (4:00 - 5:00)
**Narrative:**  
"Finally, total traceability. I'll run the 'Elite Check' to verify the Spec-to-Code linkage live."

**Visual Cues:**
*   **Terminal Command:** `uv run python scripts/verify_linkage.py`
*   **Action:** Show the output: `[SPEC] Constitution Budget: $10.00` -> `Status: VERIFIED`.
*   **Narrative:** "The script reads the Constitution and confirms the Tests obey it. The Spec Kit is the Brain. The Code is the Body. Chimera is ready."

---

## ✅ Pre-Recording Checklist
1.  **Close all tabs** except VS Code.
2.  **Open VS Code Terminals:**
    *   Terminal 1: Ready with `make test`.
    *   Terminal 2: Ready with `uv run python scripts/verify_linkage.py`.
3.  **Open Files in Tabs:**
    1.  `README.md` (Active)
    2.  `.specify/memory/constitution.md`
    3.  `Dockerfile`
4.  **Zoom Level:** Ensure text is readable (Ctrl +).
