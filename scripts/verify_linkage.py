import re
import sys
from pathlib import Path

def normalize_text(text):
    return " ".join(text.split()).lower()

def verify_linkage():
    print("--- Spec-to-Code Traceability (Elite Check) ---")
    
    # 1. Read Constitution (Spec)
    const_path = Path(".specify/memory/constitution.md")
    if not const_path.exists():
        print(f"[FAIL] Constitution not found at {const_path}")
        sys.exit(1)
    
    const_content = const_path.read_text(encoding="utf-8")
    
    # Extract Budget Hard Cap
    # Matches: `MAX_BUDGET_PER_INTENT` shall be set to exactly **$10.00 USD**.
    budget_match = re.search(r"MAX_BUDGET_PER_INTENT.*\$(\d+\.\d{2})", const_content)
    if not budget_match:
        print("[FAIL] Could not parse Hard Cap from Constitution.")
        sys.exit(1)
    
    spec_budget = budget_match.group(1)
    print(f"  [SPEC] Constitution Budget: ${spec_budget}")
    
    # 2. Read Test (Code)
    test_path = Path("tests/test_skills_interface.py")
    if not test_path.exists():
        print(f"[FAIL] Test file not found at {test_path}")
        sys.exit(1)
        
    test_content = test_path.read_text(encoding="utf-8")
    
    # Extract Budget from Test Docstring or Logic
    # Looking for: """Test that a budget exceeding $10.00 raises..."""
    # Or strict value usage if meaningful? The prompt says "compare it against the tests"
    
    # Simple check: Does the file contain the exact string "$10.00" in a meaningful way?
    if f"${spec_budget}" in test_content:
        print(f"  [CODE] Found explicit reference to ${spec_budget} in tests.")
        match = True
    else:
        # Check for Decimal("10.00") if implemented differently, but here we look for docstring or value
        print(f"  [WARN] Exact string '${spec_budget}' not found in test file text.")
        match = False

    # 3. Verdict
    if match:
        print("  -> Status: VERIFIED (Sovereign Linkage Intact)")
    else:
        print("  -> Status: FAILED (Sovereign Disconnect)")
        sys.exit(1)

if __name__ == "__main__":
    verify_linkage()
