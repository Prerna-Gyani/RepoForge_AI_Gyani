from pathlib import Path
import json, shutil, subprocess, tempfile

def _run(cmd, cwd, timeout=30):
    try:
        p = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True, timeout=timeout)
        return {"returncode": p.returncode, "stdout": p.stdout[-10000:], "stderr": p.stderr[-10000:]}
    except subprocess.TimeoutExpired:
        return {"returncode": 124, "stdout": "", "stderr": "TIMEOUT"}

def validate_package(repo_path: str, package_path: str) -> dict:
    repo, package = Path(repo_path).resolve(), Path(package_path).resolve()
    with tempfile.TemporaryDirectory(prefix="repoforge-") as td:
        work = Path(td) / "repo"
        shutil.copytree(repo, work, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", ".pytest_cache"))
        patch = package / "reference.patch"
        applied = _run(["patch", "-p1", "-i", str(patch)], work)
        if applied["returncode"] != 0:
            return {"status": "REJECTED", "stage": "patch", "patch": applied}
        shutil.copytree(package / "tests", work / "generated_tests", dirs_exist_ok=True)
        result = _run(["python", "-m", "pytest", "-q", "generated_tests"], work)
        # Mutation probe: deliberately disable the minimum-spend threshold.
        source = work / "cart.py"
        original = source.read_text(encoding="utf-8")
        mutated = original.replace("total < rule['minimum']", "total < 0")
        mutation_detected = False
        mutation_result = {"returncode": None, "stdout": "Mutation target not found", "stderr": ""}
        if mutated != original:
            source.write_text(mutated, encoding="utf-8")
            mutation_result = _run(["python", "-m", "pytest", "-q", "generated_tests"], work)
            mutation_detected = mutation_result["returncode"] != 0
            source.write_text(original, encoding="utf-8")
        passed = result["returncode"] == 0
        return {"status": "PASS" if passed and mutation_detected else "FAIL", "stage": "tests_and_mutation",
          "patch_apply": applied, "tests": result, "mutation_probe": mutation_result,
          "checks": {"reference_implementation_passes": passed, "mutation_detected": mutation_detected,
                     "test_exit_code": result["returncode"]}}

def save_report(report, path):
    Path(path).write_text(json.dumps(report, indent=2), encoding="utf-8")
