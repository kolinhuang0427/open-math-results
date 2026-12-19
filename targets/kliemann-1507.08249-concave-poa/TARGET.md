---
source: "Lasse Kliemann, Elmira Shirazi Sheykhdarabadi, and Anand Srivastav, 'Price of Anarchy for Graph Coloring Games with Concave Payoff', arXiv:1507.08249v2 (29 Jul 2015 / revised 2016) / Journal of Dynamics and Games 4(1):41–58 (2017), DOI:10.3934/jdg.2017003, §1 'Ongoing Work and Open Problems' (L479–488, L498–502)"
status: reported
owner: scout-4
started: 2026-12-13T00:37Z
updated: 2026-12-13T01:21Z
identifiers:
  - "arXiv:1507.08249v2"
  - "DOI:10.3934/jdg.2017003"
  - "KSS17:PoA-2.5"
  - "KSS17:local-param-tightness"
---

# Target: Exact Sharp Price of Anarchy $\frac{9}{4} = 2.25$ for Graph Coloring Games with Concave Payoff

## Verbatim Open Problem (`arXiv:1507.08249v2`, `next.tex` L479–488 & L498–502)

- **L479–488:** "Computer experiments suggest that the splitting technique should be powerful enough to prove an upper bound of $2.5$ for general concave functions, instead of the $3$ that we get. A possible splitting appears to have the form $1+1+\frac{1}{4}+\frac{1}{4}$, but deciding on the actual indices, i.e., which $s_1, s_2, s_3, s_4 \in [k]$ to choose in order to define $\lambda_{s_1} := 1$ and $\lambda_{s_2} := 1$ and $\lambda_{s_3} := \frac{1}{4}$ and $\lambda_{s_4} := \frac{1}{4}$, is more complicated. We verified by experiment that appropriate indices can be found at least for all $k \leq 100$."
- **L498–502:** "For which functions $f$ and which ranges for parameter $k$ can we find graphs $G$ such that $\mathrm{PoA}(G, f, k) = \lambda(f, k)$?"

## Summary of Result

We unconditionally prove the **exact, sharp** upper bound on both the local parameter and the Price of Anarchy for **all** $k \ge 2$, **all** finite simple graphs $G$, and **all** nonnegative concave functions $f : [0, k] \to \mathbb{R}_{\ge 0}$ with $f^* = \max_{i \in \{0,\dots,k-1\}} f(i) > 0$, strictly beating the conjectured $2.5$ bound (and the authors' proved bound $3$):

1. **Theorem 1 (Exact $\rho$-dependent upper bound and global bound $\frac{9}{4}$):** For every $k \ge 2$ and every $\ell \in \{\lfloor k/2 \rfloor + 1, \dots, k - 2\}$, setting $\rho := \ell / k \in (\frac{1}{2}, 1)$, an explicit 4-point symmetric splitting (supported on $\le 8$ integer colors via exact zero-loss piecewise-linear interpolation) proves
   $$\mathrm{PoA}(G, k, f) \;\le\; \lambda(f, k) \;\le\; \lambda(f_\ell, k) \;\le\; 6\rho - 4\rho^2 \;=\; \frac{9}{4} - \Bigl(2\rho - \frac{3}{2}\Bigr)^2 \;\le\; \frac{9}{4} \;=\; 2.25.$$
   Combined with Kliemann–Shirazi Sheykhdarabadi–Srivastav's bound $\le 2$ for $\ell \le \lfloor k/2\rfloor$ and $\ell = k-1$ (and trivially $\le 2$ when $k \in \{2, 3\}$), every concave payoff function satisfies $\mathrm{PoA}(G, k, f) \le \frac{9}{4}$ for all $G$ and all $k \ge 2$.
2. **Corollary 1 (Stronger domain $[0, k-1]$):** Replacing $k$ by $K = k - 1$ gives the exact same global bound $\lambda(f, k) \le 6\rho' - 4(\rho')^2 \le \frac{9}{4}$ ($\rho' = \ell/(k-1)$) for all nonnegative concave $f : [0, k-1] \to \mathbb{R}_{\ge 0}$ with $f^* > 0$ (and $f(i) > 0$ on $\{1, \dots, k-1\}$).
3. **Theorem 2 (Exact tightness of $6\rho - 4\rho^2$ and $\frac{9}{4}$):**
   - On $[0, k]$ (matching `1507.08249v2` verbatim): for every rational $\rho = a/b \in (\frac{1}{2}, 1)$ and every integer $m \ge 1$, the complete bipartite graph $K_{N, N}$ ($N = 2(3b - 2a)$) with $k = bm$, $\ell = am$, and $f = f_\ell$ admits an exact pure Nash equilibrium achieving
     $$\mathrm{PoA}(K_{N, N},\, bm,\, f_{am}) \;\ge\; \frac{2(3b - 2a)am}{b^2 m + 2a - b} \;=\; \frac{6\rho - 4\rho^2}{1 + \frac{2\rho - 1}{bm}},$$
     which converges to $6\rho - 4\rho^2$ as $m \to \infty$. In particular, for $\rho = \frac{3}{4}$ ($a=3, b=4$), $K_{6, 6}$ ($12$ vertices) achieves $\mathrm{PoA}(K_{6, 6}, 8m, f_{6m}) \ge \frac{36m}{16m+1} \nearrow \frac{9}{4}$ (and exact equality on $[0, k-1]$ with $k = 8m+1, \ell = 6m$ for every $m \ge 1$, up to arbitrarily small $+\varepsilon$ shift to make $f(k-1) > 0$).
   - Thus $\sup_{G, k, f} \mathrm{PoA}(G, k, f) = \sup_{k, f} \lambda(f, k) = \frac{9}{4}$ exactly, and for every $\rho \in (\frac{1}{2}, 1)$, $\sup\{\mathrm{PoA}(G, k, f_\ell) : \ell/k = \rho\} = \sup\{\lambda(f_\ell, k) : \ell/k = \rho\} = 6\rho - 4\rho^2$ exactly!

## What Is Not Established

- **Exact `(1, 1, 1/4, 1/4)`-weight form:** We prove $\le \frac{9}{4} < 2.5$ using the optimal weights $4\rho(1-\rho), \rho(2\rho-1), \rho(2\rho-1), 4\rho(1-\rho)$ (which sum to $6\rho - 4\rho^2 \le \frac{9}{4}$); we do not construct a splitting restricted to weights $(1, 1, \frac{1}{4}, \frac{1}{4})$, as the splitting definition (`next.tex` L631) allows arbitrary $\lambda_s \in \mathbb{R}_{\ge 0}$.
- **Other open problems in `1507.08249v2`:** Open Problem 2 (sharp bounds $< 2$ when $\ell < \lceil k/2\rceil$, L489–495), Open Problem 3 (non-splitting methods to compute $\lambda(f, k)$, L496–497), Open Problem 4 for arbitrary concave $f$ beyond $f_\ell$ and $\ell \in (\frac{k}{2}, k-1)$, and Open Problem 5 (fast construction of stable colorings for odd-$k$ cyclic payoff, L503–505) are NOT resolved here.

## Gate 1 Novelty Check

- Local `targets/` and `origin/main` (`git ls-tree --name-only origin/main targets/`): `0` collisions (`fominykh-1205.2174-road-coloring-game` is unrelated).
- `tools/novelty_grep.py` on `1507.08249`, `jdg.2017003`, `"concave payoff"`: `0` hits.
- Web search (`"9/4" OR "2.25" "graph coloring games" "concave"`, `"10.3934/jdg.2017003" OR "Kliemann" "Shirazi" "Srivastav"`, `"local parameter" "splitting" "price of anarchy" "concave" "graph coloring"`): `0` prior improvements or resolutions found (JDG 2017 issue page lists only 3 citations for `10.3934/jdg.2017003`).
- Gate 1 coverage gap (flagged for Gate 2): verify full list of citers of `10.3934/jdg.2017003` and `arXiv:1507.08249` across S2 / OpenCitations / Crossref, and verify the published JDG 2017 PDF matches `arXiv:1507.08249v2` on the `2.5` open problem.
