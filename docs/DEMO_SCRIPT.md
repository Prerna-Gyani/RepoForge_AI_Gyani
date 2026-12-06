# 90-second demo
0–10s: “Plausible task text is not a verified coding benchmark.”
10–25s: Run `python -m repoforge.cli scan examples/shopping_cart` and show repository fingerprint.
25–45s: Run `python -m repoforge.cli generate --repo examples/shopping_cart --out artifacts` and inspect task.json, reference.patch and feature tests.
45–70s: Run `python -m repoforge.cli validate artifacts/discount-thresholds --repo examples/shopping_cart`; show reference tests passing and mutation probe failing as intended.
70–90s: Explain that acceptance is evidence-based; disclose organiser-interface integration is pending receipt of the official supplied repo/interface.
