import os

def audit_path(path, expect_writable):
    print(f"Auditing {path} (Expect Writable: {expect_writable})...")
    test_file = os.path.join(path, "security_audit_test.txt")
    try:
        with open(test_file, 'w') as f:
            f.write("Project Chimera Security Scan")
        print(f"  [WARN] Write Succeeded.")
        os.remove(test_file)
        is_writable = True
    except PermissionError:
        print(f"  [PASS] Write Blocked (PermissionError).")
        is_writable = False
    except FileNotFoundError:
        print(f"  [ERR] Path not found.")
        is_writable = False
    except Exception as e:
        print(f"  [ERR] Unexpected error: {e}")
        is_writable = False
    
    if expect_writable == is_writable:
        print("  -> Status: VERIFIED")
    else:
        print("  -> Status: FAILED")

# Create ledger directory if missing (for test)
os.makedirs("ledger", exist_ok=True)

print("--- Lethal Trifecta Path Audit ---")
audit_path("specs", expect_writable=False)
audit_path("ledger", expect_writable=True)
