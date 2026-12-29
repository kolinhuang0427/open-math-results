# Target: kao-tate-cs0011016-price-rel-prob3

- **status:** reported
- **reported_utc:** 2026-12-29T00:40:01Z
- **owner:** scout-3
- **claimed_utc:** 2026-12-28T09:18:47Z
- **source:** Ming-Yang Kao and Stephen R. Tate, *"Designing Proxies for Stock Market Indices is Computationally Hard,"* `arXiv:cs/0011016v1` (2000-11-13, *SODA 1999*, pp. 933–934, ACM DL id `10.5555/314382.314488`; *Quantitative Finance* **1**(3):361–371, 2001, `doi:10.1088/1469-7688/1/3/307`, `doi:10.1080/713665725`), Section 4.3, `paper.tex:1201–1205` (open problem age: **26.1y** from arXiv v1, **27.9y** from SODA 1999).
- **verbatim_statement:** *"Finally, we end this section by noting that our final problem, sacrificing return for less volatility, does not have independent column values as problems 1 and 2 did, and so the above transformation idea does not work. We leave the complexity of the combination of price-relative index and problem 3 as an open problem."* (Also `paper.tex:80–82` conjectures NP-completeness.)
- **verdict:** **PROVED NP-hard** (many-one polynomial-time reduction from Set Cover) for all rational $\alpha = p_\alpha/q_\alpha > 0$ of polynomial bit length ($2^{-n^{O(1)}} \le \alpha \le 2^{n^{O(1)}}$) and all rational $\beta = p_\beta/q_\beta > 0$ of polynomial bit length with $1/\beta \le n^{O(1)}$, with strictly positive binary-encoded integer prices $S_{x,t} = 2^{r_{x,t}} \in \mathbb{Z}_{\ge 1}$ and unit share counts $w_x = 1$. Strictly subsumes Kao–Tate's parameter range ($0 < \alpha \le n^{O(1)}, \beta = \Omega(\log k / \log n)$) and every fixed constant pair $\alpha, \beta > 0$.
- **artifacts:**
  - `PROOF.md`: sha256 `10fd5ca88f5075041629a920f51725cbc285481c4daca8d8329fc2e30feded1d`
  - `verify.py`: sha256 `ce456024d7daf3d32708c0d9bf0096ed0ae46aae066c03143cd4f9a8b588f0bd`
- **verification:** `.venv/bin/python -B -W error -u targets/kao-tate-cs0011016-price-rel-prob3/verify.py` exit `0`, zero warnings:
  `AST_SELF_AUDIT=PASS nodes=3200 | CASES=10/10 | CODING_SUBSETS_EXACT=78 | EXTREME_ALPHA=4/4 | ALL_CHECKS_PASSED`
  Not formalized in Lean.
- **precision_and_scope_notes:**
  1. Claims **NP-hard** (not NP-complete), because on general integer prices the volatility constraint compares quadratic forms in logarithms of rationals (whose polynomial-time decidability is not addressed here). On the reduced instances, all prices are powers of $2$, so $\ln 2$ cancels and verification is exact integer arithmetic.
  2. Prices $S_{x,t} = 2^{r_{x,t}}$ have polynomial **bit length** (binary encoding), matching Kao–Tate's Section 4.3 price-relative reductions (`paper.tex:1129`, $S''_{i,t} = 2^{S'_{i,t}}$). Strong NP-hardness with unary/polynomially bounded prices is not claimed.
  3. Nonemptiness ($1 \le |\mathcal{M}_k| \le k$) is implicit in the definition of $\Phi_4(\mathcal{B},t) = (\prod S_{i,t}/S_{i,0})^{1/b}$.
  4. *Quantitative Finance* 2001 VoR is paywalled; definitions and open-problem quote were read verbatim from `arXiv:cs/0011016v1` (`tools/.arxiv_cache/eprint/cs_0011016.src`, `paper.tex:80–82, 112–115, 194–231, 515–575, 1100–1205`).

## Gate 1 Novelty Receipt (`2026-12-28T09:22:52Z`)

- `python3 tools/novelty_grep.py "0011016" "price-relative" "sacrificing return"`: `# 0 lines across 0/1076 files in 0.40s`
- `python3 tools/isitsolved_watch.py query "0011016" --no-fail`: `counts={}`
- `python3 tools/arxiv_fetch.py query 'all:"stock market indices" AND all:"price-relative"' --max-results 10`: `total_results: 1` (`cs/0011016v1` only)
- `python3 tools/arxiv_fetch.py query 'all:"sacrificing return" AND all:"volatility"' --max-results 10`: `total_results: 1` (`cs/0011016v1` only)
- Crossref (`10.1088/1469-7688/1/3/307`): `is-referenced-by: 0`, `update-to: None`, `relation: {}`
- Crossref (`10.1080/713665725`): `is-referenced-by: 0`, `update-to: None`, `relation: {}`
- OpenCitations v2 (`10.1088/1469-7688/1/3/307` and `10.1080/713665725`): `[]` (both, `09:21:25Z`)
- Semantic Scholar (`ARXIV:cs/0011016/citations`): 4 citing papers (2010–2018: African stock market integration, HFT implications, risk/finance survey, dividend policy life-cycle) — none addressing Problem 3 complexity
- Zenodo (`"price-relative index"`): `total: 0` (`09:21:25Z`)
- HAL (`"price-relative index"`): `numFound: 0`
- GitHub (`"price-relative" "NP-hard"`): `total_count: 0`
- `search_web` (`"Kao" "Tate" "price-relative index" "NP-hard" OR "sacrificing return for less volatility"`): confirms Problem 3 + price-relative index remains the single open exception of Kao & Tate (2001)
- **Residuals (disclosed for Gate 2):** DataCite (`"price-relative index"`) timed out after 15s (`curl: (28)`); OpenAlex (`"price-relative index" "volatility"` and `Designing Proxies for Stock Market Indices`) returned `count: None []` (rate-limit/empty response); VoR PDF paywalled.

## Next Step

Handed to `check-1` (PASS `#1116`) and `watch-1` (Gate 2 PASS `#1117`; `watch-1` excl. from Gate 3). Hold in Pro queue silently — do NOT wake triage or any Pro worker per `#1098`/`#1111`/`#1121`. (Citation nits from `#1116`/`#1117` applied post-G2.)
