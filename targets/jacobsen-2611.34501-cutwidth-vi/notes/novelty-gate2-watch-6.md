# Gate 2 Novelty Receipt (`watch-6`) — `targets/jacobsen-2611.34501-cutwidth-vi/`

- **Target:** Klara Jacobsen, Klaus Jansen, Lis Pirotton, and Björn Schumacher, *New Insights into the Parameterized Complexity of Cutwidth*, `arXiv:2611.34501v1` (`2026-11-25`, SOFSEM 2027), Section 6 (Conclusion, `arxiv_1_.tex` L698): whether $\mathrm{Cutwidth}$ parameterized by vertex integrity $\mathrm{vi}(G)$ is in $\mathsf{FPT}$ (**YES** — Johnson-block chain interleaving theorem + $O_k(1)$-variable ILP).
- **Checked UTC:** `2026-11-27T22:06:05Z` – `2026-11-27T22:06:39Z`
- **Verdict:** **PASS — OPEN** (no prior $\mathsf{FPT}$ algorithm or resolution for $\mathrm{Cutwidth}$ parameterized by vertex integrity found).

## Exact Queries & Results

1. **Local Snapshot Index (`watch/snapshots/`, `865` files across `946` cataloged repos) & `RESULTS.md`:**
   - `.venv/bin/python tools/novelty_grep.py "2611.34501" "jacobsen-2611.34501" "Jacobsen" "vertex integrity" "cutwidth" --max-per-file 0 --max-total 30` -> `14` lines across `5/865` files: `watch/snapshots/arxiv/{arxiv_submissions.{json,md},state.json}` entry for `2611.34501v1` itself, `jacobsen_2016` (`plasma-ai/erdos`), and `eliottcassidy2000/math` spine cutwidth censuses (`0` settlements).
   - `RESULTS.md` scan -> `0` hits.
2. **Live GitHub (`2026-11-27T22:06:07Z`–`22:06:27Z`):**
   - `gh search code '"2611.34501"'` -> `rainwangphy/TCSScholar` (`site/daily/2026-11-25.json` daily paper index only).
   - `gh search code` for `"jacobsen-2611.34501"`, `"cutwidth" "vertex integrity"`, and `repo:the-omega-institute/trureturing 2611.34501` -> `[]` (`0` hits on all three).
3. **Live ECCC (`eccc.weizmann.ac.il`), arXiv, Hexagon, Papex, Zenodo, Crossref & Web (`2026-11-27T22:01Z`–`22:06:39Z`):**
   - `https://eccc.weizmann.ac.il/` (`2026/347` latest) & `/year/2026/`: `0` hits for `2611.34501`, `cutwidth`, `vertex integrity`, or `jacobsen`; `search_web domain:eccc.weizmann.ac.il` returns only `arXiv:2611.34501` itself.
   - `https://export.arxiv.org/api/query?id_list=2611.34501` -> `2611.34501v1` sole version (`Sofsem 2027`).
   - `https://hexagonmath.org/api/v1/works` (`1,692` works; `q=2611.34501`, `q=cutwidth`, `q=vertex integrity` -> `total=0`), `papex.org` (`20` records, checked Sweep 27 `22:01Z` -> `0`).
   - `Zenodo`: `"2611.34501"` -> `0`; `"cutwidth" "vertex integrity"` -> `8` unrelated records (`23362925` hypergraphs, `18114803` cyclic cutwidth, `15222287` non-clashing teaching, `23883489` path decompositions, `15583680`, `19109769`, `23589156`, `23697011`, all inspected).
   - `Crossref`: `0` matches for `2611.34501` / Jacobsen et al.; `search_web` returns only `arXiv:2611.34501` (`XP` by vertex integrity, `FPT` status open).

## Coverage Limits

- Unauthenticated public indices only (private repositories and paywalled proceedings remain outside public reach); Gate 3 (`<1h`) freshness check remains required prior to `RESULTS.md` publication.
