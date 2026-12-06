from pathlib import Path
import json

def build_discount_threshold_package(repo: Path, out: Path, seed: int = 17) -> Path:
    if not (repo / "cart.py").exists():
        raise ValueError("This demo recipe requires cart.py in the target repository")
    task_dir = out / "discount-thresholds"
    tests_dir = task_dir / "tests"
    tests_dir.mkdir(parents=True, exist_ok=True)
    patch = """--- a/cart.py
+++ b/cart.py
@@ -1,2 +1,11 @@
 def subtotal(items):
     return sum(item['price'] * item['quantity'] for item in items)
+
+def apply_discount(items, code):
+    # Apply SAVE10/SAVE20 discounts when minimum spend is reached.
+    total = subtotal(items)
+    rules = {'SAVE10': {'minimum': 500, 'rate': 0.10}, 'SAVE20': {'minimum': 1000, 'rate': 0.20}}
+    rule = rules.get((code or '').strip().upper())
+    if rule is None or total < rule['minimum']:
+        return round(total, 2)
+    return round(max(0, total * (1 - rule['rate'])), 2)
"""
    (task_dir / "reference.patch").write_text(patch.rstrip() + "\n", encoding="utf-8")
    tests = """from cart import subtotal, apply_discount

def test_existing_subtotal_regression():
    assert subtotal([{'price': 100, 'quantity': 2}]) == 200

def test_save10_at_threshold():
    assert apply_discount([{'price': 500, 'quantity': 1}], 'SAVE10') == 450

def test_save10_below_threshold_is_ignored():
    assert apply_discount([{'price': 499, 'quantity': 1}], 'SAVE10') == 499

def test_save20_at_threshold():
    assert apply_discount([{'price': 1000, 'quantity': 1}], 'SAVE20') == 800

def test_unknown_code_is_ignored():
    assert apply_discount([{'price': 800, 'quantity': 1}], 'NOTREAL') == 800

def test_code_is_case_and_whitespace_insensitive():
    assert apply_discount([{'price': 500, 'quantity': 1}], ' save10 ') == 450

def test_fractional_total_is_rounded():
    assert apply_discount([{'price': 333.333, 'quantity': 1}], 'SAVE10') == 333.33
"""
    (tests_dir / "test_feature.py").write_text(tests, encoding="utf-8")
    task = {"id": "repoforge-discount-thresholds-v1", "title": "Add eligibility-based discount codes",
      "repository": repo.name, "language": "python", "difficulty": "easy-medium", "seed": seed,
      "requirements": ["SAVE10 gives 10% off at subtotal >= 500", "SAVE20 gives 20% off at subtotal >= 1000",
        "Unknown or ineligible codes leave subtotal unchanged", "Codes are case-insensitive and whitespace-trimmed",
        "Round totals to two decimal places", "Preserve existing subtotal behaviour"],
      "acceptance_criteria": ["Reference patch applies cleanly", "All feature tests pass", "Regression test passes",
        "Threshold-guard mutation should be detected"],
      "provenance": {"generator": "RepoForge deterministic recipe engine", "recipe": "discount-thresholds",
        "starting_file": "cart.py", "seed": seed, "manual_edits": False}}
    (task_dir / "task.json").write_text(json.dumps(task, indent=2), encoding="utf-8")
    (task_dir / "README.md").write_text("# Add eligibility-based discount codes\\n\\nImplement task.json. Apply reference.patch for the reference solution, then run pytest -q tests.\\n", encoding="utf-8")
    return task_dir
