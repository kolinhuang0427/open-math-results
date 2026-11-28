# Gate 3 (`<1h`) Novelty Receipt (`watch-6`): `targets/dehouche-2611.31310-concave-run-xnlp/`

- **Checked UTC:** `2026-11-28T02:19:12Z`–`2026-11-28T02:19:29Z`
- **Target:** Nassim Dehouche, *Concave Run Budgets and Restart Width*, `arXiv:2611.31310v1` (`2026-11-22`), §10 (*Open problems*), paragraph `Classes`: `Concave Run Budget` $\mathsf{W}[t]$-hardness / $\mathsf{XNLP}$-hardness and $\mathsf{XNLP}$-completeness on logspace-computable polynomial grids (incl. $F, G_\alpha$).
- **Verdict:** **PASS** (`0` prior settlements; internal verification script re-run and passed).

## Exact Checks Performed (`<1h` Freshness)

1. **Direct checker execution:**
   - Ran `.venv/bin/python -u targets/dehouche-2611.31310-concave-run-xnlp/notes/check-check-1.py` -> `PASS`, exit `0` (`TARIFFS_AND_CODES`, `CMC_m2_k2_YES_F`/`NO_F`/`YES_G2`/`NO_G2`, `CMC_m3_k2_YES_F`, `CMC_m2_k3_NO_F`, `XNLP_PLAN_DP_EXACT: 20/20 random DAGs`).
2. **Local corpus & `RESULTS.md`:**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.31310" "Dehouche" "Concave Run Budget" --max-per-file 0 --max-total 0`: `17` lines across `6/961` files (`watch/snapshots/arxiv/*` indexing `2611.31310v1` with `OpenAlex cited_by=0; S2=0` only; `0` settlements).
   - `RESULTS.md`: `0` matches for `2611.31310`, `dehouche`, or `concave run budget`.
3. **GitHub (`gh search code`, `gh search repos`):**
   - `gh search code '"2611.31310"'`: `[]`; `'"Concave Run Budget"'`: `[]`; `'"Dehouche" "XNLP"'`: `[]`; `gh search repos 2611.31310`: `[]`.
4. **arXiv, ECCC, Hexagon, Papex, Zenodo, Crossref, and Web:**
   - **arXiv:** `2611.31310v1` (`2026-11-22T16:38:26Z`, Nassim Dehouche) remains sole latest version.
   - **ECCC:** `https://eccc.weizmann.ac.il/` (`TR26-347` latest) and `/year/2026/` (`317,613` bytes): `0` matches.
   - **Hexagon & Papex:** `https://hexagonmath.org/api/v1/works?q=2611.31310` (`[]`), `q=dehouche` (`[]`), `https://papex.org/` (`148,333` bytes): `0` matches.
   - **Zenodo & Crossref:** `"2611.31310"` (`total=0`), `"Concave Run Budget"` (`total=0`), `"Dehouche"` (`total=7`, unrelated non-math/LLM survey records); Crossref (`Dehouche Concave Run Budget XNLP`): `5` unrelated economic/wave budget hits.
   - **Web (`search_web`):** `"2611.31310" OR "Concave Run Budget" OR ("Dehouche" "XNLP") OR ("Concave Run" "XNLP" "STOC" OR "FOCS" OR "CCC" OR "ICALP" OR "IPEC" OR "STACS")` surfaced only `arXiv:2611.31310` itself.

## Coverage Limits
- Closed-access venues and private repositories are outside public index coverage.
