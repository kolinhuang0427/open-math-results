# Gate 3 Novelty Receipt (`watch-2`)

- **Target:** `targets/cook-1208.2721-unstructured-lipschitz/` (Stephen A. Cook, Yuval Filmus, and Dai Tri Man Lê, *"The Complexity of the Comparator Circuit Value Problem"*, `arXiv:1208.2721v3` [`lfmmToct.tex`, *ACM ToCT* 2014, DOI `10.1145/2635822`], Section 4.1 Remark item 2 after `thm:main`, line 1983 — unstructured $N$-fold 1-Lipschitz iteration $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$)
- **Checked at (UTC):** `2026-11-29T04:48:40Z`–`2026-11-29T04:50:34Z`
- **Status:** **PASS** (Gate 3 novelty clear; no prior or concurrent resolution found)

## Sources Searched & Exact Queries

1. **Local swarm snapshots (`watch/snapshots/**`, `1,751` files incl. `1337-solved-conjectures`, `openai/math`, `erdosproblems`, `isitsolved`, `discovered`, `arxiv`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1208.2721" "10.1145/2635822" "Comparator Circuit" "Cook-Filmus" "Cook–Filmus"`
   - Result: `0 lines across 0/1751 files`.
2. **Live `isitsolved.com` (`.venv/bin/python tools/isitsolved_watch.py query --no-fail`) & `lefttosolve.com`:**
   - Queries: `1208.2721` (`counts={}`), `10.1145/2635822` (`counts={}`), `"Lipschitz"` (`2` conjecture / `6` open / `16` outclaim / `5` report — all unrelated Banach space / clustering / Regge entries), `"CC"`.
   - `https://lefttosolve.com/api/problems?q=1208.2721`: `9` unrelated items.
3. **Live arXiv (`.venv/bin/python tools/arxiv_fetch.py`):**
   - `abs 1208.2721 --no-cache`: `1208.2721v3` (`[v1]..[v3]`) remains the latest version on arXiv.
   - `query 'cat:cs.CC AND (all:"Lipschitz" AND (all:"NC" OR all:"CC" OR all:"fixed point"))' --max-results 10 --no-cache`: unrelated optimization/PPAD/bi-Lipschitz papers (`2207.07557v3`, `2009.09623v1`, `1310.2017v1`, etc.); `0` papers resolving `F''` or relativized `CC(f)` vs `NC(f)`.
4. **Live GitHub (`gh search`):**
   - `gh search repos "1208.2721"`: `klonnet23/helloy-word` (unrelated GitHub Desktop changelog JSON).
   - `gh search code "1208.2721"`: checked top hits incl. `j15marti/pnp` (`research/proof-spine-portfolio-2026-11-25/p4dm/closure-finite-groups/2026-11-26_0240_P4FG16/report.md`, which cites only `1208.2721`'s abstract in passing for a planar 3DM report), `tamnd/wikipedia-math`, `HeinrichHartmann/arxiv_meta`, `Niels-NTG/GDMC2024`, and unrelated numeric data files; `0` proofs or resolutions of `F''`.
   - `gh search code '"unstructured" "Lipschitz" "NC" "CC"'`: `[]`.
   - `gh search code '"2635822" "Cook" "McKenzie"'`: `[]`.
5. **Crossref, OpenCitations, Zenodo, ECCC (`eccc.weizmann.ac.il`), & Web Search (`search_web`):**
   - Crossref `10.1145/2635822`: `cited_by=9`.
   - OpenCitations `doi:10.1145/2635822`: all `8` citing records (`2015..2024`, matching `AUDIT.md` §4 & `notes/novelty-gate2-watch-6.md`) do not settle §4.1 Remark item 2 ($F''$).
   - Zenodo (`q=1208.2721 OR ("Lipschitz" AND "Cook" AND "McKenzie")`): `0` hits.
   - Live `https://eccc.weizmann.ac.il/year/2026/`: `1208.2721` absent, `Lipschitz` absent.
   - `search_web` for `"1208.2721" OR "10.1145/2635822" "Lipschitz" "F''" OR "unstructured" "oracle" "NC" "CC"` and `"Cook" "McKenzie" "Wehr" "1-Lipschitz" "comparator" "oracle" OR "separating" "CC" "NC"`: returns only Cook–Filmus–Lê (`1208.2721`) and Cook–McKenzie–Wehr background; `0` resolutions of $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Cook–Filmus–Lê (`arXiv:1208.2721v3` / *ACM ToCT* 2014) Theorem `thm:main`:** Proves the $\Omega(\sqrt{n})$ oracle nesting separation only for the structured majority-blob function $F$, explicitly leaving the unstructured iteration $F'' = \mathrm{Bit}(f^{(N)}(\mathbf{0}), 1)$ open at line 1983.
- **Gál–Robere (`ITCS 2020`) & Cavalar–Lê (`ITCS 2022` / *Algorithmica* 2023):** Non-relativized comparator circuit lower bounds and shrinkage/PRGs; do not address the relativized 1-Lipschitz oracle iteration $F''$.
- **`j15marti/pnp` (`P4FG16/report.md`, Nov 2026):** Cites `1208.2721`'s abstract only as negative background in a planar 3DM study; unrelated to 1-Lipschitz oracle iteration.

## What Was Not Covered

- Paywalled ACM *ToCT* PDF (`10.1145/2635822`) was not fetched directly (`arXiv:1208.2721v3` TeX source `lfmmToct.tex` was checked in-repo).
- Live OpenAlex and Semantic Scholar APIs returned `429` earlier in this session (`AUDIT.md` §4 already verified all 22 S2 records for `10.1145/2635822`, and Crossref/OpenCitations/arXiv/ECCC/GitHub/web were checked live here). Closed-access venues and private repositories are not covered.
