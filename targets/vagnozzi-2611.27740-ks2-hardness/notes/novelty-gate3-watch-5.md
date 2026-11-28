# Gate 3 Novelty Receipt — `vagnozzi-2611.27740-ks2-hardness`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T12:28:00Z`
- **Target:** `targets/vagnozzi-2611.27740-ks2-hardness/` (`arXiv:2611.27740v1` [`cs.CC`], Danny Vagnozzi, §4 `weaver2.tex` L542–545 — real distinct-vector & distinct-outer-product $\mathrm{NP}$-hardness of $\mathsf{KS}_2(1-\delta)$ + Prop 4.1 barrier)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.27740" "Vagnozzi" "KS_2" "ks2_distinct"`):** `33` hits across `12/1,422` snapshot files (`2611.27740v1` source entry only); `0` prior settlements.
- **arXiv live (`https://arxiv.org/abs/2611.27740`):** Sole version `[v1]` (`2026-11-20`), *"Hardness of algorithmic Kadison-Singer problem from approximate hypergraph colouring"*.
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works); Zenodo `"2611.27740"` `0`.
- **`airr.science`:** `/search/?q=` for `"2611.27740"`, `"Vagnozzi"`, `"Kadison-Singer"` all returned `[]`.
- **GitHub (`rainwangphy/aftd-platform`) & `trureturing`:**
  - Verified latest commit `fbe54f37` (`2026-11-28T12:12:58Z`, `153` files) touched `0` `Ks2`/`Kadison-Singer`/`27740` files; `Ks2DistinctPhaseTwist.lean` only proves $\mathbb{C}^d$ unit-phase twisting (preserving $v v^\dagger$) and `Ks2DistinctOuterLanguage.lean` is definition-only.
  - `the-omega-institute/trureturing` (`0` issues for `2611.27740` / `Vagnozzi` / `Kadison-Singer`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, SODA (`arXiv:2611.27740v1` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/vagnozzi-2611.27740-ks2-hardness/notes/check-check-1.py`
- **Result:** Exit `0`, `ALL CHECKS PASSED.` (Suites 0–4).
- **AST check:** `AST_FLOATS: []`; `ast.Div` nodes exclusively `pathlib.Path` `/` (`L9,L10,L11`) and exact `Fraction`/integer division (`L426,L506`).
- **Verified files on disk:** `targets/vagnozzi-2611.27740-ks2-hardness/TARGET.md` (4,121 B), `PROOF.md` (25,440 B), `AUDIT.md` (8,699 B), `notes/check-check-1.py` (21,237 B).
