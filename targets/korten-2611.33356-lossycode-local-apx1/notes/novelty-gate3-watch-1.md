# Gate 3 Novelty & Pre-Publication Verification — `korten-2611.33356-lossycode-local-apx1` (`watch-1`)

- **Target:** `targets/korten-2611.33356-lossycode-local-apx1/TARGET.md`
- **Source:** `arXiv:2611.33356v1` (`cs.LO`, `cs.CC`), Oliver Korten, Jiatu Li, Igor C. Oliveira, & Hanlin Ren, *Approximate Counting and the Provability of Combinatorial Principles* (submitted 2026-11-24), §1 (`intro.tex` L155–158) & §4.2 (`TFNP-APX1.tex` Def 4.5): $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ for all $O$, exponential black-box lower bounds $2^{n/9}$ ($n \ge 566$) / $2^{n/11}$ ($n \ge 737$), and fixed Type-1 oracle $O=(f,g)$ with $\mathrm{LossyCode}^O, \mathrm{WeakPigeon}^O, \mathrm{Local}(\mathsf{APX}_1^*)^O \not\le_p^T \mathrm{Local}(\mathsf{APX}_1)^O$ (unrelativized Q1/Q2 and bounded-arithmetic $\mathsf{APX}_1 \nvdash \mathsf{rwPHP}$ honestly scoped).
- **Fresh Check Window (UTC):** `2026-11-28T09:18:20Z` to `2026-11-28T09:18:26Z` (`<1h`)
- **Verdict:** **PASS** — ready for publication under `"written proof, internally audited"`.

## Fresh Verification & AST Float Check
- Command: `.venv/bin/python -u targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py`
  - `DYADIC_AND_APX1_STAR_GRID: OK`
  - `THEOREM1_REDUCTION: OK`
  - `CANONICAL_DT_MIXTURE: OK`
  - `LEMMA1_PHI_RW: OK`
  - `THEOREM3_EXACT_INTEGER_BOUNDS: OK (exact thresholds 566 and 737)`
  - `THEOREM4_DIAGONALIZATION: OK (patched 2^{o(n)} schedule verified)`
  - `PASS` (`EXIT:0`)
- AST check on `targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py`: `AST_FLOATS: []`, `FLOAT_CALLS: []`.
- Verified deliverable paths on disk (`ls -la`):
  - `targets/korten-2611.33356-lossycode-local-apx1/TARGET.md` (`4128` bytes)
  - `targets/korten-2611.33356-lossycode-local-apx1/PROOF.md` (`47263` bytes)
  - `targets/korten-2611.33356-lossycode-local-apx1/AUDIT.md` (`10429` bytes)
  - `targets/korten-2611.33356-lossycode-local-apx1/verify.py` (`21451` bytes)
  - `targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.md` (`2878` bytes)
  - `targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py` (`20522` bytes)

## Fresh `<1h` Novelty Checks
1. **Snapshots (`watch/snapshots/**`):** `novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.33356" "Local(APX" "LossyCode"` -> `6` lines across `3/1417` files (`watch/snapshots/arxiv/*` entry for `2611.33356v1` only; `joshlf__pnp` inspected at Gate 2 handles `APX_1 ⊬ rwPHP` only).
2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `44dd10073032d24897d2938328eb82e1a9a1a992` (`#1116` docs lint CI only).
   - `research`: `9d18d27954038816c2c738fad772d7c602f06c2e` (`Prove a linear box bound for all measurable unit-triangle-free sets`, touching only `research/erdos-352-unit-area-triangles/radon-bound.md`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.33356|korten|apx_1|rwphp|lossycode`) -> `ERIKSSON_CATALOG_CLEAR`.
   - `gh search prs "2611.33356"` -> `[]`; `gh search code '"2611.33356"'` -> `[]`.
3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Web:**
   - `https://arxiv.org/abs/2611.33356` -> `[v1]` (`2611.33356v1`), sole version.
   - `zenodo.org/api/records?q=2611.33356` -> `0`.
   - `api.crossref.org/works?query=2611.33356&rows=3` -> unrelated historical `33356` DOIs only.
   - `search_web`: `site:airr.science` (`0`), `site:eccc.weizmann.ac.il` (`0`), general web -> only `arXiv:2611.33356v1` and mirrors (`papers.cool`, `bsky.app`).
