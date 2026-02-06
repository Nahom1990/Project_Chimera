import os

def audit_structure():
    print("--- Skill Structure Audit ---")
    skills_doc_dir = "skills"
    app_skills_dir = "app/skills"
    
    docs = [f for f in os.listdir(skills_doc_dir) if f.startswith("skill_") and f.endswith(".md")]
    failures = []
    
    for doc in docs:
        skill_name = doc.replace("skill_", "").replace(".md", "")
        # Map skill doc to expected python file. 
        # skill_trend_pulse.md -> trend_pulse.py OR logic in models? 
        # Current pattern: skill_sovereign_governance.md -> governance.py
        # skill_asset_synthesis.md -> synthesis.py
        # skill_trend_pulse.md -> trend_pulse.py ??
        
        # Simple heuristic mapping for now
        expected_files = [f"{skill_name}.py", f"{skill_name.split('_')[-1]}.py"] 
        found = False
        for f in os.listdir(app_skills_dir):
            if f in expected_files:
                found = True
                print(f"  [PASS] {doc} -> {f}")
                break
        
        if not found:
            # Special case for trend_pulse which might be in models.py or main app
            # But technically it should be in app/skills/
            print(f"  [WARN] {doc} -> Implementation Missing in {app_skills_dir}")
            failures.append(skill_name)

    if failures:
        print(f"FAILURES: {failures}")
    else:
        print("All skills mapped.")

audit_structure()
