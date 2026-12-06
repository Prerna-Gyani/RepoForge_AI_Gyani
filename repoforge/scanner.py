from pathlib import Path
import hashlib, subprocess

IGNORE = {".git", ".venv", "__pycache__", "node_modules", ".pytest_cache"}

def _git(repo: Path, *args):
    try:
        return subprocess.check_output(["git", "-C", str(repo), *args], text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return None

def scan_repository(repo_path: str) -> dict:
    repo = Path(repo_path).resolve()
    if not repo.is_dir():
        raise FileNotFoundError(repo)
    digest, entries = hashlib.sha256(), []
    for p in sorted(repo.rglob("*")):
        if not p.is_file() or any(part in IGNORE for part in p.parts):
            continue
        rel = p.relative_to(repo).as_posix()
        try: data = p.read_bytes()
        except OSError: continue
        digest.update(rel.encode()); digest.update(data)
        entries.append({"path": rel, "bytes": len(data), "suffix": p.suffix.lower()})
    py = [x for x in entries if x["suffix"] == ".py"]
    return {"root": str(repo), "name": repo.name, "file_count": len(entries),
            "python_file_count": len(py), "files": entries[:500],
            "content_sha256": digest.hexdigest(), "git_commit": _git(repo, "rev-parse", "HEAD"),
            "git_branch": _git(repo, "branch", "--show-current"),
            "supported_profile": "python" if py else "inventory-only"}
