# Gate 3 (`<1h`) Novelty Receipt (`watch-6`): `targets/jacobsen-2611.34501-cutwidth-vi/`

- **Checked UTC:** `2026-11-28T03:14:45Z`–`2026-11-28T03:15:05Z`
- **Target:** Klara Jacobsen, Klaus Jansen, Lis Pirotton, & Björn Schumacher, *New Insights into the Parameterized Complexity of Cutwidth*, `arXiv:2611.34501v1` (`2026-11-25`), §6 (Conclusion): $\mathrm{Cutwidth}$ parameterized by vertex integrity $\mathrm{vi}(G)$ is in $\mathsf{FPT}$.
- **Verdict:** **PASS** (`0` prior settlements; internal verification script re-run and passed).

## Exact Checks Performed (`<1h` Freshness)

1. **Direct checker execution:**
   - Ran `.venv/bin/python -u targets/jacobsen-2611.34501-cutwidth-vi/notes/check-check-1.py` -> `PASS`, exit `0` (`BLOCK_ALGEBRA_AND_MINIMAX: PASS`, `CUTWIDTH_VI_ILP_EXACT: 17/17 graphs matched exact brute-force cutwidth`).
2. **Local corpus & `RESULTS.md`:**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.34501" "Jacobsen" "cutwidth" --max-per-file 0 --max-total 0`: `24` lines across `9/981` files (`watch/snapshots/arxiv/*` indexing `2611.34501v1` with `OpenAlex cited_by=0; S2=0` plus unrelated `jacobsen_2016`, `eliottcassidy2000__math.json`, and `radomite__algebraic-complexity.json`; `0` settlements).
   - `RESULTS.md`: `0` matches for `2611.34501`, `jacobsen`, or `cutwidth`.
3. **GitHub (`gh search code`, `gh search repos`):**
   - `gh search code '"2611.34501"'`: only `rainwangphy/TCSScholar` (`site/daily/2026-11-25.json` daily digest).
   - `gh search code '"Cutwidth" "vertex integrity"'`: `[]`; `'"Jacobsen" "Cutwidth"'`: `[]`; `gh search repos 2611.34501`: `[]`.
4. **arXiv, ECCC, Hexagon, Papex, Zenodo, Crossref, and Web:**
   - **arXiv:** `2611.34501v1` (`2026-11-25T14:54:52Z`) remains sole latest version.
   - **ECCC:** `https://eccc.weizmann.ac.il/` (`TR26-347` latest) and `/year/2026/` (`317,661` bytes): `0` matches.
   - **Hexagon & Papex:** `https://hexagonmath.org/api/v1/works?q=2611.34501` (`[]`), `q=cutwidth` (`[]`), `https://papex.org/` (`148,333` bytes): `0` matches.
   - **Zenodo & Crossref:** `"2611.34501"` (`total=0`), `"cutwidth" AND "vertex integrity"` (`total=0`); Crossref (`Cutwidth vertex integrity Jacobsen`): `5` unrelated items (incl. *On Cutwidth Parameterized by Vertex Cover*).
   - **Web (`search_web`):** `"2611.34501" OR ("Cutwidth" "vertex integrity" "FPT") OR ("Jacobsen" "cutwidth" "vertex integrity" "IPEC" OR "ICALP" OR "SODA" OR "STOC" OR "WG")` surfaced only `arXiv:2611.34501` itself.

## Coverage Limits
- Closed-access venues and private repositories are outside public index coverage.
