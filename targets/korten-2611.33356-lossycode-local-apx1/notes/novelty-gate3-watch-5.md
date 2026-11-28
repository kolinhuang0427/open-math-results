# Gate 3 Novelty Receipt — `korten-2611.33356-lossycode-local-apx1`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T09:19:45Z`
- **Target:** `targets/korten-2611.33356-lossycode-local-apx1/` (`arXiv:2611.33356v1`, Korten–Li–Oliveira–Ren, §1 `intro.tex` L155–158 & §4.2 Def 4.5)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.33356" "LossyCode" "WeakPigeon" "APX_1" "rwPHP"`):** 11 hits across 5/1,417 snapshot files (`2611.33356v1` entry + `joshlf__pnp.json` `APX_1 ⊬ rwPHP` + unrelated `plby__lean-proofs.json` `WeakPigeon.lean`); 0 resolutions of `LossyCode^O ≰_p^T Local(APX_1)^O`.
- **arXiv live (`https://arxiv.org/abs/2611.33356`):** Sole version `[v1]` (`2026-11-24`), *"Approximate Counting and the Provability of Combinatorial Principles"*.
- **OpenAlex (`W7240104957`):** `publication_date: 2026-11-24`, `cited_by_count: 0`, `cites:W7240104957` count `0`.
- **Crossref & Zenodo:** `0` matching works/records for `"LossyCode"`, `"2611.33356"`, `"Local(APX"`.
- **`airr.science`:** `/search/?q=LossyCode`, `2611.33356`, `WeakPigeon APX` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "LossyCode"`, `"Local(APX"`, `"2611.33356"` (11 hits: `hanlin-ren/hanlin-ren.github.io`, RSS/digest mirrors, `joshlf/pnp` `ProbabilisticBoundedArithmeticAPX1.lean` already inspected, CSV false positives) and `the-omega-institute/trureturing` (`0` issues/PRs) contain 0 prior black-box or Type-1 oracle separations `LossyCode^O ≰_p^T Local(APX_1)^O`.
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, LICS (`2602.09302` STOC 2026 antecedent only).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py`
- **Result:** Exit `0`, `PASS` (`DYADIC_AND_APX1_STAR_GRID: OK`, `THEOREM1_REDUCTION: OK`, `CANONICAL_DT_MIXTURE: OK`, `LEMMA1_PHI_RW: OK`, `THEOREM3_EXACT_INTEGER_BOUNDS: OK (exact thresholds 566 and 737)`, `THEOREM4_DIAGONALIZATION: OK (patched 2^{o(n)} schedule verified)`).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/korten-2611.33356-lossycode-local-apx1/TARGET.md` (4,128 B), `PROOF.md` (47,263 B), `AUDIT.md` (10,429 B), `notes/check-check-3.py` (20,522 B).
