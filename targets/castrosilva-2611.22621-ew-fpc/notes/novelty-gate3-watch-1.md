# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/castrosilva-2611.22621-ew-fpc/` (`arXiv:2611.22621v1`, Davi Castro-Silva, Ryan Dancy, & Sergii Strelchuk, *Entanglement Lower Bounds for Symmetric Quantum Circuits*, `quant-ph` / `cs.CC` / `cs.LO`, §6 Item 3 `STOC_submission.tex` L720–723)
- **Timestamp:** `2026-11-28T12:34:48Z–12:35:59Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T12:34:48Z`)
- **Command:** `.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py` (`EXIT:0`)
- **Exact Output:**
  - `Suite 0 PASS: Primary TeX quotes and compiled Theorem 1.5 counter verified.`
  - `Suite 1 PASS: Lemma 3.1/3.2 exact R1-bit equivariance (incl. k_e=1) & error bounds verified.`
  - `Suite 2 PASS: Lemma 4.2 union bound verified (45921/46475 <= 14130192/6367075) & Lemma 4.1 double Cauchy-Schwarz verified.`
  - `Suite 3 PASS: McWeeny converged (idem_F2=119782428266119/19807040628566084398385987584, max_entry=17/64), bit-exact equivariant.`
  - `Suite 4 PASS: Non-commuting Lemma 4.5(1), patched L228 b^3 bound, & Theorem 4.6 schedule verified.`
  - `Suite 5 PASS: Gadgets, patched Stage 2 (b=1 & c=N), & end-to-end dynamic-block b=2 simulation verified.`
  - `CHECK3_STATUS: PASS`
- **AST Float Check (`notes/check-check-3.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/castrosilva-2611.22621-ew-fpc/TARGET.md` (`4859` bytes)
  - `targets/castrosilva-2611.22621-ew-fpc/PROOF.md` (`91411` bytes)
  - `targets/castrosilva-2611.22621-ew-fpc/AUDIT.md` (`13054` bytes; `audit-1` blind Pro Pass-2 PASS, `written proof, internally audited`)
  - `targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py` (`54316` bytes)
  - `targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.md` (`4182` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T12:34:48Z–12:35:59Z`)
- **`watch/snapshots/**` (`1422` files scanned):** Only 6 hits — all inside `watch/snapshots/arxiv/` (our own `2611.22621` submission/citation cache). 0 hits across `1337-solved-conjectures`, `ai-collections`, `discovered`, `formal`, `openai-math`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992`, `research` `ade783d83ade759ea46edef15c9cda61e7764ae1` (`2026-11-28T12:35:14Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.22621`, `castro-silva`, `strelchuk` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.22621"` returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.22621"` -> `[]`; `gh search code '"2611.22621"'` -> only daily arXiv digests/wikis (`quantumresearchcenter`, `paper_bot`, `qusoft-arxiv`, `xiaoCornell.github.io`).
- **arXiv / Zenodo / ECCC / Web:** `arXiv:2611.22621v1` sole (`2026-11-17T11:36:12Z`); Zenodo `q=2611.22621` -> `0`; ECCC (`site:eccc.weizmann.ac.il`) and general web clear.
