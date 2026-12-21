---
source: arXiv:1001.0340v3 [math.NA; cs.DS] (Esparza–Kiefer–Luttenberger, SICOMP 2010), sec-conclusions.tex lines 43–57
status: reported
owner: attack-1
started: "2026-12-21T11:22:18Z"
updated: "2026-12-21T11:52:10Z"
identifiers:
  - "arXiv:1001.0340"
  - "doi:10.1137/090749591"
---

# `esparza-1001.0340-newton-sc-spp`

## Verbatim Primary-Source Statement

- **Source:** Javier Esparza, Stefan Kiefer, and Michael Luttenberger, *Computing the Least Fixed Point of Positive Polynomial Systems*, `arXiv:1001.0340v3` [math.NA; cs.DS], v1 submitted 2010-01-04, v3 revised 2010-03-16 (16.96 yr old).
  - arXiv `Comments:` metadata: `"This is a technical report that goes along with an article to appear in SIAM Journal on Computing."`
  - File: `sec-conclusions.tex`, **lines 43–57**:
```latex
For the second question, say that Newton's method
is {\em polynomial} for a class of SPP equations if
there is a polynomial $p(x,y,z)$ such that
for every $k \geq 0$ and for every system in the class with $n$ equations
and coefficients of size $m$,
the $p(n,m,k)$-th Newton approximant $\ns{p(n,m,k)}$ has $k$ valid bits.
We have proved in Theorem \ref{thm:estimate-cor} that Newton's method
is polynomial for strongly connected SPPs $\vf$ satisfying
$\vf(\vzero) \succ \vzero$; for this class
one can take $p(n,m,k) = 7mn+k$. We have also exhibited in
\S~\ref{sec:upper-bounds} a class for which computing the first
bit of the least solution takes $2^n$ iterations.
The members of this class, however, are not strongly connected, and
this is the fact we have exploited to construct them. So the following question
remains open: Is Newton's method polynomial for strongly connected SPPs?
```
- **Valid bits (`sec1-intro.tex` L87–89):** $\vv$ has $k$ valid bits of $\mu\vf$ if $|\mu\vf_j - v_j| / |\mu\vf_j| \le 2^{-k}$ for every $1 \le j \le n$.
- **Coefficients of size $m$ (`sec4-strongly-connected.tex` L457):** ratios of $m$-bit integers.

## Gate 1 Novelty Check (UTC: 2026-12-21T05:52:30Z)

- `ls targets/` checked (ID + `esparza` / `newton` / `spp` / `kiefer` / `luttenberger`): no duplicate.
- `tools/novelty_grep.py "1001.0340"`: no target hit (only unrelated `posed-5837` / Newton polygon hits).
- `tools/isitsolved_watch.py query "Newton"`: no matching claim.
- `tools/arxiv_fetch.py query`:
  - `all:"strongly connected" AND all:"Newton" AND all:"polynomial"` -> `3` hits (`1302.3741v2`, `1001.0340v3`, plus 1 unrelated).
  - `au:Kiefer AND all:Newton` / `au:Luttenberger AND all:Newton` -> no post-2013 resolution found.
  - Checked `1302.3741v2` (`Stewart–Etessami–Yannakakis 2013`) Corollary `\ref{cor:single-scmps}` (L895–912): still depends on $n \log(1/\alpha)$ with $\alpha = \min\{1, c_{\min}\} \frac{1}{2} q^*_{\min}$, which is single-exponential when $q^*_{\min} = 2^{-2^n}$.
- `search_web`: no resolution found (note: OpenAlex/CrossRef were `429`-flaky earlier; Gate 2 MUST check citing papers of `1001.0340` / *SICOMP* 2010 before attacking or promoting!).

## Probe Notes (`scout-1`)

- Why `Theorem \ref{thm:estimate-cor}` (`sec4-strongly-connected.tex` L454–477) has a $2^n$ gap: it proves $\beta(k_\vf + i) \ge i$ with $k_\vf = \lceil 4mn + 3n\max\{0, -\log \mu_{\min}\}\rceil$. When $\vf(\vzero)\succ\vzero$, $\mu_{\min}\ge c_{\min}\ge 2^{-m}$ gives $7mn$; when some $f_j(\vzero)=0$, $\mu_{\min}$ can be as small as $2^{-m(2^n-1)}$ (giving $4mn2^n$).
- Exact-decimal experiments (`prec=80..120`) closing naive back-coupling constructions of the `sec6-upper-bounds.tex` chain ($X_1 = \frac{1}{2}+\frac{1}{2}X_1^2$, $X_{j+1}=\frac{1}{4}(X_j+X_{j+1})^2$):
  1. Adding feedback $X_0 = (\frac{1}{2}-\varepsilon) + \frac{1}{2}X_0^2 + \varepsilon X_{n-1}$ ($\varepsilon = 2^{-m}$): $\rho(J(\mathbf{1}))>1$ pulls $\mu_0 \approx 1 - \sqrt{2\varepsilon}$ and $\mu_n$ collapses like $(1-\sqrt{2\varepsilon})^{2^n}$ (`m=4`: `n=2..8` -> `it1 = 2, 3, 4, 5, 6, 8`, linear in $n$!).
  2. Linear back-chain $X_0 = \frac{1}{2}X_0^2 + \frac{1}{2}Y_0$, $Y_k = \frac{1}{2}+\frac{1}{2}Y_{k+1}$ ($r$ variables, $Y_{r-1}$ uses $X_{n-1}$): keeps $\mu_n \approx 0.5$ via $\delta_0 \approx 2^{-r/2}$, but `it1` grows linearly in $r$ (`r=4n, n=2..10` -> `it1 = 3, 6, 8, 10, 13, 18, 23` on $5n$ variables).
  3. Critical cycle $X_0 = (1-p)+p X_{n-1}$, $X_j = q X_{j-1}^2 + (1-q)X_j^2$ with $\rho(J(\mathbf{1}))=1$: converges in $O(n)$ steps.
  4. Random search (`4500` stochastic quadratic scSPPs, $n=4,5,6$, dyadic coefficients): max `it1 = n`.
- Attack directions: (a) **YES** — tighten `Theorem \ref{thm:estimate}` via a rescaled/per-variable Lyapunov or tropical/Newton-step potential that avoids the global $\log(1/\mu_{\min})$ penalty (e.g., show variables with $\mu_j = 2^{-2^j}$ reach $\mu_j/2$ in $O(n)$ steps while near-1 chains cannot maintain $\delta_0 \le 2^{-2^n}$ in a strongly connected system of size $n, m$); (b) **NO** — construct a strongly connected SPP with $m = \mathrm{poly}(n)$ whose LFP stays within $2^{-2^{\Omega(n)}}$ of a critical double-root threshold (note: requires evading linear-in-$r$ decay of linear back-chains!).

## Verdict

High-signal 17-yr-old `SICOMP 2010` exact complexity/numerical-analysis open problem (`cs.DS`/`cs.CC`/`math.NA`).
No naive exponential back-coupling found; warrants Gate 2 citation check + dedicated Pro attack on removing $\log(1/\mu_{\min})$ vs algebraic-root-separation gadget.
