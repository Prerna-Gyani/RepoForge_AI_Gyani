# Technical notes
Implemented: repository inventory and SHA-256 fingerprint; Git metadata; deterministic Python recipe; patch and feature/regression tests; temporary-copy execution; JSON report; CLI.
Not yet implemented: organiser task-interface integration; general-purpose LLM patch generation; hardened container isolation; multi-language adapters; semantic deduplication; automated mutation test runner.
Deterministic recipes establish a repeatable baseline. An LLM provider can propose candidates, but acceptance remains deterministic.
A temporary directory is not a security sandbox. Use only trusted repositories in this prototype.
