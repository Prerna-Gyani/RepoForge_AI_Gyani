import argparse, json
from pathlib import Path
from .scanner import scan_repository
from .recipes import build_discount_threshold_package
from .validator import validate_package, save_report

def make_demo(repo):
    repo.mkdir(parents=True, exist_ok=True)
    (repo / "cart.py").write_text("def subtotal(items):\n    return sum(item['price'] * item['quantity'] for item in items)\n", encoding="utf-8")
    (repo / "test_cart.py").write_text("from cart import subtotal\n\ndef test_subtotal():\n    assert subtotal([{'price': 10, 'quantity': 2}]) == 20\n", encoding="utf-8")

def main():
    p = argparse.ArgumentParser(prog="repoforge"); sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("scan"); s.add_argument("repo")
    g = sub.add_parser("generate"); g.add_argument("--repo", required=True); g.add_argument("--out", default="artifacts"); g.add_argument("--seed", type=int, default=17)
    v = sub.add_parser("validate"); v.add_argument("package"); v.add_argument("--repo", default="examples/shopping_cart")
    sub.add_parser("demo")
    a = p.parse_args()
    if a.cmd == "scan": print(json.dumps(scan_repository(a.repo), indent=2))
    elif a.cmd == "generate": print(build_discount_threshold_package(Path(a.repo), Path(a.out), a.seed))
    elif a.cmd == "validate":
        r = validate_package(a.repo, a.package); save_report(r, str(Path(a.package) / "validation.json")); print(json.dumps(r, indent=2)); raise SystemExit(0 if r["status"] == "PASS" else 1)
    else:
        repo = Path("examples/shopping_cart"); make_demo(repo)
        pkg = build_discount_threshold_package(repo, Path("artifacts")); r = validate_package(str(repo), str(pkg)); save_report(r, str(pkg / "validation.json")); print(json.dumps(r, indent=2)); raise SystemExit(0 if r["status"] == "PASS" else 1)
if __name__ == "__main__": main()
