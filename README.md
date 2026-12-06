# RepoForge AI — Verified Coding Task Factory

A reproducible Track 1 prototype for the Innodata Frontier AI Hackathon.

RepoForge turns a repository into a candidate feature-development task package: repository fingerprint, deterministic feature task, reference patch, feature/regression tests, isolated validation and machine-readable evidence.

## Scope and honesty
This starter demonstrates the complete workflow on the included Python shopping-cart repository. It is not yet integrated with the organiser-provided repository/task interface because those materials were not provided. The current generator uses a deterministic recipe catalogue; LLM output is not treated as proof of correctness.

## Requirements
- Python 3.10+
- Git
- pytest (`pip install -r requirements.txt`)

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m repoforge.cli demo
pytest -q
```

Other commands:
```bash
python -m repoforge.cli scan examples/shopping_cart
python -m repoforge.cli generate --repo examples/shopping_cart --out artifacts
python -m repoforge.cli validate artifacts/discount-thresholds --repo examples/shopping_cart
```

## Package contents
`task.json`, `reference.patch`, `tests/test_feature.py`, `README.md`, and `validation.json`.

## Architecture
1. Scanner inventories files and records SHA-256/Git provenance.
2. Recipe engine emits a scoped, repository-compatible candidate task.
3. Packager emits requirements, patch, tests and provenance.
4. Validator applies the patch in a clean temporary copy and executes tests.
5. Evidence is stored as JSON.

## Security
Temporary directories are not a hardened sandbox. Use only trusted repositories. For untrusted code, use a locked-down container/VM with no network, resource limits and restricted filesystem access. Never commit API keys.

## Integration checklist
- [ ] Obtain organiser-provided repository and exact task-interface specification.
- [ ] Implement the exact interface contract.
- [ ] Add language-specific adapters for the supplied stack.
- [ ] Add multiple behavioural recipes and semantic deduplication.
- [ ] Add mutation testing and repeated-seed diversity measurements.
- [ ] Capture actual demo evidence and results.

Team lead: Prerna. Members: Prerna Gyanchandani .

Copyright ©️ Prerna Gyanchandani 
