# Infrastructure & Governance Plan

**Objective:** Enforce the Constitution through rigid infrastructure code (IaC).

## 1. Containerization Strategy
**Source:** `Dockerfile`
*   **Multi-Stage Build:**
    *   `builder` stage: Uses `uv` to resolve and install dependencies, compiling bytecode.
    *   `runtime` stage: Copies only artifacts to a clean `python:3.12-slim` image.
*   **Non-Root User:**
    *   Creates and switches to `appuser` (UID 1000). 
    *   Prevents privilege escalation attacks.

## 2. Volume & Persistence
**Source:** `docker-compose.yml`
*   **Read-Only Root:** `read_only: true` is set on the container.
*   **Writable Exception:** `/app/ledger` is mapped to local `./ledger_data` volume.
    *   *Purpose:* Allows the "Judge" to write immutable audit logs while locking down the rest of the system.

## 3. Development Automation
**Source:** `Makefile`
*   **`make setup`**: Syncs dependencies via `uv`.
*   **`make test`**: Runs the "Safety Net" (TDD Suite).
*   **`make spec-check`**: Verifies presence of core specs (`_meta.md`, `functional.md`, etc.).
*   **`make docker-test`**: Runs the suite inside the secure container (Verify "Lethal Trifecta").

## 4. Continuous Integration
**Source:** `.github/workflows/pipeline.yml`
*   **Trigger:** Push/PR to `main`.
*   **Action:**
    *   Installs Python 3.12 + uv.
    *   Executes `make test` & `make spec-check`.
    *   *Result:* "The Automated Auditor" blocks any code that fails governance.

*Derived from existing IaC artifacts.*
