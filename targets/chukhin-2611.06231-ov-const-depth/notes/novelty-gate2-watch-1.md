# Gate 2 Novelty Check — `chukhin-2611.06231-ov-const-depth` (`watch-1`)

- **Target:** `targets/chukhin-2611.06231-ov-const-depth/TARGET.md`
- **Source:** `arXiv:2611.06231v1` (`cs.CC`), Nikolai Chukhin, *Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors*, §9 (`sections/open_problems.tex`, Question 9.2 `\label{ques:fixed-k-greater-depth}` — settled $h=3$ case for every fixed $k \ge 2, \varepsilon > 0$ via $\Omega_k(n^k/(\log n)^k)$ depth-3 De Morgan gate LB at $d = k\log\log n + O_k(1)$ plus matching $\Pi_3$/$\Sigma_4$ upper bounds; $h \ge 4$ explicitly left open).
- **Checked (UTC):** `2026-11-28T07:46:15Z` to `2026-11-28T07:48:57Z`
- **Verdict:** **PASS** (no prior $n^{k-\varepsilon}$ depth-3 gate lower bound for all fixed $k \ge 2$ at $d = O(\log\log n)$ / $d = c\log n$ found).

## Queries & Observed Results

1. **Local Snapshot Search (`watch/snapshots/**`):**
   - Command: `.venv/bin/python tools/novelty_grep.py --root watch/snapshots --max-per-file 0 --max-total 0 "2611.06231" "Chukhin" "ques:fixed-k-greater-depth" "OV_{n,d}"`
   - Result: `7` lines across `4/1349` files (`watch/snapshots/arxiv/citing_papers.{json,md}` & `last_sweep_report.json` flagging `arXiv:2608.08578` as a citer, plus `ssenge__LAIF.json` on Equal Subset Sum).
   - Inspected `https://arxiv.org/abs/2608.08578` (`v4`, Haoxing Lin, revised 2026-11-25, *Fine-Grained $\mathrm{AC}^0$ Lower Bounds for $k$-OV, $k$-XOR, and $k$-SUM via Colored Subgraph Isomorphism*) and verified against `notes/novelty-attack.md`: `2608.08578v4` only proves $n^{\Omega(k)}$ ($\beta < 1/256$ at fixed depth, $c < 1/4$ at depth $\le 3$) for *sufficiently large fixed $k \ge 600$*, leaving small $k \ge 2$ and the $n^{k-\varepsilon}$ exponent open.

2. **Live `1337isnot1337/solved-conjectures`, AIRR/Eriksson & GitHub (`gh`):**
   - `main`: `532181cebebf74ad0469e1bc9889fdcfffec61fd` (`erdos-23-vega` only).
   - `research`: `76b535ab8c4425ae98f53169d970c39366cfc87a` (`Index strict expansion and the density-regularized cut law`, touching only `research/erdos-triangle-free-bipartization/REVIEW-INDEX.md`).
   - `lluiseriksson/airr-formal-verification-catalog/contents/catalog.json` (`2611.06231|chukhin|orthogonal.vectors|hyperclique|ac0|constant.depth`) -> `0` matches.
   - `gh search prs "2611.06231"` -> `[]`; `gh search issues "2611.06231"` -> `[]`; `gh search code '"2611.06231"'` -> `[]`.

3. **arXiv, Zenodo, Crossref, ECCC, AIRR & Complexity Venues:**
   - `https://arxiv.org/abs/2611.06231` -> `[v1]` (`arXiv:2611.06231v1`), sole version submitted by Nikolai Chukhin.
   - `https://zenodo.org/api/records`: `q=2611.06231` (`0`), `q="Orthogonal Vectors" AND Chukhin` (`0`).
   - `https://api.crossref.org/works?query=2611.06231&rows=3` -> unrelated historical `06231` DOIs only.
   - `search_web`: general web surfaced Choudhury & Sreenivasaiah (STACS 2024 / ACM ToCT, *Depth-3 Circuit Lower Bounds for $k$-OV*), which applies only to $\Sigma_3$ with bottom-OR negative-literal fan-in $\le t$ (or $\Pi_3$ at $d = \Omega(n^2)$), not unrestricted depth-3 circuits at $d = O(\log \log n)$ / $c \log n$. `site:eccc.weizmann.ac.il` surfaced only older `TR26-248` (*Breaking the Parity Barrier for Constant-Depth Circuits*, Chukhin). (`site:airr.science` returned an empty summary; covered via live `lluiseriksson/airr-formal-verification-catalog` `0` matches.)
