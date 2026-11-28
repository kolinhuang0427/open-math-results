# Gate 3 Novelty Receipt — `fleming-2611.05308-tfnp-rom-sep`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T11:29:00Z`
- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/` (`arXiv:2611.05308v1` / IACR `2026/2748` [`cs.CC`], Fleming et al., §1 `main.tex` L156)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.05308" "2026/2748" "Romantica" "ZeroEdge" "priv-ROM"`):** `9` hits across `6/1,421` snapshot files (`citing_papers.md` sole citer `arXiv:2611.27977` verified Tarski-via-`UEoPL` only, plus unrelated Lean `ZeroEdge` files); `0` prior settlements.
- **arXiv & IACR ePrint live:** `https://arxiv.org/abs/2611.05308` (`[v1]` sole) and `https://eprint.iacr.org/2026/2748` (*"TFNP in the Random Oracle Model"*).
- **Zenodo & `airr.science`:** Zenodo `"2611.05308"` `0`, `"2026/2748"` `0`; `airr.science` `/search/?q=` for `"2611.05308"`, `"Romantica"`, `"2026/2748"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.05308"` (`25` paper-digest/author-site hits), `"2026/2748" "TFNP"` (`5` paper-digest/bibliography hits), `the-omega-institute/trureturing` (`0` issues).
- **ECCC / IACR / TCS conferences (`search_web`):** Clear across ECCC, IACR, CRYPTO, EUROCRYPT, TCC, STOC, FOCS, CCC, ITCS (`arXiv:2611.05308` / `2026/2748` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py`
- **Result:** Exit `0`, `PASS` (Suites 0–4 PASS).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/fleming-2611.05308-tfnp-rom-sep/TARGET.md` (4,090 B), `PROOF.md` (67,895 B), `AUDIT.md` (11,594 B), `notes/check-check-2.py` (49,920 B).
