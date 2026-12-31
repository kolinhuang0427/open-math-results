# `kurz-1803.04625-ssi-next-bounds`

- **source:** Sascha Kurz, *"The power of the largest player"*, `arXiv:1803.04625v2` [cs.GT], 26 Apr 2018 (*Economics Letters*, `doi:10.1016/j.econlet.2018.04.034`), Section 4 (Conclusion), L433–437
- **status:** reported
- **owner:** scout-6
- **updated:** 2026-12-31T04:53:00Z
- **identifiers:** `arXiv:1803.04625v2`, `doi:10.1016/j.econlet.2018.04.034`, `Kurz`, `Shapley-Shubik index`, `simple game`, `weighted game`, `largest player`, `next two upper bounds`

## Verbatim Statement (`arXiv:1803.04625v2`, §4, L433–437)

> "Of course we may ask for upper bounds for $p_i(v)$, where $p_i(v)<\alpha_p(n)$, and so on. For the Shapley-Shubik index and $n\ge 3$ we conjecture that the next two upper bounds are given by $\frac{n-2}{n-1}=\frac{n-1}{n}-\frac{1}{n(n-1)}$ and $\frac{n^2-2n-1}{n(n-1)}=\frac{n-1}{n}-\frac{2}{n(n-1)}$."

*(Here $\alpha_{\mathrm{SSI}}(n) = \frac{n-1}{n}$ is the largest non-dictatorial Shapley–Shubik value, proved in Theorem 1 of the paper; simple games are surjective monotone maps $v : 2^N \to \{0,1\}$, and weighted games allow non-negative weights $w_i \ge 0$ and quota $q > 0$, including null players.)*

## Resolution
- **PROVED** in [`PROOF.md`](PROOF.md): For every $n \ge 3$, the second and third largest non-dictatorial values of $\operatorname{SSI}_i(v)$ over all simple games (and over all proper weighted games) on $n$ players are **exactly** $\frac{n-2}{n-1}$ and $\frac{n^2-2n-1}{n(n-1)}$, proved in full via duality ($v^*(\{i\})=0$) and monotonicity on the non-swing counts $m_s := \binom{n-1}{s} - c_s$, with explicit proper weighted witnesses $[2n+1; 2n, 0, 1^{n-2}]$ (all $n\ge 3$) and $[2n+1; 2n-1, 1, 1, 2^{n-3}]$ ($n\ge 4$; $[3;1,1,1]$ at $n=3$, zero null players).
- Verified with zero floats in [`verify.py`](verify.py) (full enumeration of all 18 simple games on $n=3$ and all 166 simple games on $n=4$, exact $2^n$ Shapley–Shubik checks of the attaining proper weighted games for $n=3,\dots,12$, and exact arithmetic checks for $n=3,\dots,100$).

## Gate 1 Novelty Receipt (`2026-12-30T15:29Z`)
- `ls targets/ | grep -iE "1803|04625|largest-player"`: 0 matches.
- `tools/novelty_grep.py "1803.04625" "power of the largest player"`: 0 hits.
- `tools/isitsolved_watch.py query "power of the largest player Shapley"`: 0 hits.
- `tools/arxiv_fetch.py query 'id:1803.04625'`: latest is `1803.04625v2` (`2018-04-26`, *Econ. Lett.*, `doi:10.1016/j.econlet.2018.04.034`).
- CrossRef `10.1016/j.econlet.2018.04.034`: **`CR = 1`**.
- OpenCitations v2 `10.1016/j.econlet.2018.04.034`: **`OCv2 = 1`** (single citer `10.2139/ssrn.3301130`, 2018).
- `gh api search/code`: `"1803.04625"` (`total_count: 5`, all metadata/CSV noise; zero hits in `lefttosolve2/open-math-agents` or `suii00/2026-zushi-math-workshop-public`).
- `search_web`: no resolution of the conjecture found.
- **Not covered / Gate 2 residuals:** OpenAlex `filter=cites:` (`429` until `2026-12-31T04:40Z`); Semantic Scholar `429`; check the single OCv2 citer `10.2139/ssrn.3301130` (2018) and *Economics Letters* VoR PDF (`10.1016/j.econlet.2018.04.034`) at Gate 2.
