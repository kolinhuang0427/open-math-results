# Gate 3 Novelty Receipt — `bendaniel-2611.24913-selector-derand`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T10:01:00Z`
- **Target:** `targets/bendaniel-2611.24913-selector-derand/` (`arXiv:2611.24913v2` [`cs.CC`], Sebastian Ben Daniel, §1 `L349–352` & §5 `fc:efficient`)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.24913" "selector" "HSG" "Ben-Daniel" "Goldwasser-Sipser"`):** `100` truncated lines across `33/270` matched files (`2611.24913v2` entry + `citing_papers.json` + unrelated `1337`/`BenoitSchillings`/`Argus` hits); `0` prior resolutions of `L349–352` under `HSG_{lin-NSIZE}(delta)` or `HSG_{poly-NSIZE}(c)`.
- **arXiv live (`https://arxiv.org/abs/2611.24913`):** Latest version `[v2]` (*"Sharp Bounds for Selector Advice and Oblivious Equilibrium Search"*); no v3.
- **OpenAlex & Semantic Scholar (Sweep 10 at `2026-11-28T09:49:18Z`, `citing_papers.json` L4500–4510):** `W7236744402` (`openalex_cited_by_count: 0`, `s2_cited_by_count: 0`).
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works); Zenodo `"2611.24913"` `0`, `"HSG_lin-NSIZE"` `0`, `"selector" "derandomization" "Ben-Daniel"` (`1,792` unrelated hits).
- **`airr.science`:** `/search/?q=` for `"2611.24913"`, `"Ben-Daniel"`, `"selector derandomization"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.24913"` (`7` hits: `qiao-925/news-digest`, `oviedoca/assistant`, numeric CSV false positives), `"Ben-Daniel" "selector"` (`7` unrelated hits), and `the-omega-institute/trureturing` (`0` issues for `2611.24913` / `Ben-Daniel`).
- **ECCC / conferences (`search_web`):** Clear across ECCC/STOC/FOCS/CCC/ITCS/ICALP/STACS (`arXiv:2611.24913` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/bendaniel-2611.24913-selector-derand/notes/check-check-1.py`
- **Result:** Exit `0`, `PASS` (`SOURCE_CHECK`, `KING_WITNESS_EXHAUSTIVE`, `AFFINE_HSG_PADDING`, `GS_GAP_EXACT`, `PARAMS_POTENTIAL_EXACT` verified).
- **AST check:** `AST_FLOATS: []` (the `ast.Div` nodes are exclusively `pathlib.Path` `/` on `L187,L205,L206` and exact `Fraction` / integer-denominator division on `L86,L100,L104,L106,L114,L115,L170,L181,L182`).
- **Verified files on disk:** `targets/bendaniel-2611.24913-selector-derand/TARGET.md` (2,225 B), `PROOF.md` (18,363 B), `AUDIT.md` (5,073 B), `notes/check-check-1.py` (12,085 B).
