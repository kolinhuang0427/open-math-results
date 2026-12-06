source: Per Austrin and Johan Håstad, "Randomly Supported Independence and Resistance", STOC 2009 / SIAM J. Comput. 40(1):1–27 (2011), Sections 1, 4.1, and 9 (`https://per.austrin.se/papers/indep_full.pdf`)
status: reported
owner: attack-44
updated: 2026-12-06T10:30:00Z
identifiers: doi:10.1137/100783534; eprint:STOC09/AustrinHastad; pdf:https://per.austrin.se/papers/indep_full.pdf

# Target: Tight Density Thresholds for Pairwise Independence & Approximation Resistance (Austrin–Håstad 2009/2011)

## Verbatim Open Problem Statement

From Per Austrin and Johan Håstad, *"Randomly Supported Independence and Resistance"* (*STOC 2009*; *SIAM J. Comput.* 40(1):1–27, 2011, full version `/tmp/indep_full.txt`):

**Primary question (Theorem 1.4 / Corollary 1.5 / Theorem 4.3 / Corollary 4.4 / Corollary 4.8, pp. 3–4, 12–14):**

> **Theorem 1.4 (informal).** There are constants $c_q > 0$ such that any subset of size $(1 - c_q^k) q^n$ of $[q]^n$ supports a $k$-wise independent distribution.
>
> For the case of $q = 2$ and $k = 2$ we are interested in an explicit value of the constant, and we have the following corollary.
>
> **Corollary 1.5.** Any predicate on $t$ Boolean inputs that accepts at least $(32/33) \cdot 2^t$ inputs is, assuming the UGC, approximation resistant.
>
> [...]
>
> The constant $32/33$ in Corollary 1.5 is not tight. A lower bound on the correct value of this constant is $13/16$: Hast [12] gives a nontrivially approximable predicate on four variables which accepts $13$ of the $16$ assignments. For the corresponding constant in Theorem 1.4 for $q = 2$ and $k = 2$, the correct value is strictly larger than $13/16$, as we establish in section 4.

Explicit upper- and lower-bound subproblems from Section 4.1 (pp. 12–14):

> **Theorem 4.3.** Let $f \in L_2(\{-1,1\}^n, U)$ be a degree-2 polynomial with $\mathbb{E}[f] = 0$, $\mathrm{Var}[f] = 1$. Then $\Pr[f > 0] > 1/33$.
>
> [...]
>
> Theorem 4.3 uses the relation between the $\ell_2$ and $\ell_4$ norms given by Theorem 2.11, and that bound is tight, so it is not clear whether the constant can be improved using this method. The first approach, giving $59/60$, uses the relation between the $\ell_1$ and $\ell_2$ norms, for which our constant $15^{1/2}$ is probably not the best possible. It is quite possible that that constant can be taken larger than $(33/4)^{1/2}$ *[note: smaller upper constant in $\|f\|_2 \le C \|f\|_1$, i.e. $C < \sqrt{33}/2$]*, which would result in a better constant in Corollary 4.4.

> **Corollary 4.8.** There is a constant $\delta > 0$ and a set $X \subseteq \{-1,1\}^n$ such that $|X| = (13/16 + \delta) 2^n$ and $X$ does not support pairwise independence.

**Companion Section 9 logarithmic gaps (p. 26):**

> On a detailed technical level, although our results are rather tight, we have two annoying logarithmic gaps that should be closed.
>
> We feel that it is likely that $O(n^k)$ random points are sufficient to support a $k$-wise independent distribution with good probability. For the case of the density at which a random predicate becomes approximation resistant, we feel less convinced of the correct answer, but our inclination is to believe that the correct answer is $\Theta(t^2)$.

## Precise Target Formulation

Let $c^*_2 \in (0, 1]$ be the infimum of constants $c$ such that for all $n \ge 1$, every subset $X \subseteq \{-1, 1\}^n$ of size $|X| \ge c \cdot 2^n$ supports a balanced (uniform-marginal) pairwise independent distribution. By Farkas/linear-programming duality (Theorem 3.2 in Austrin–Håstad), $c^*_2 = 1 - p^*_2$, where:
$$p^*_2 = \inf_{n \ge 1} \inf_{\substack{f \in L_2(\{-1,1\}^n, U),\ \deg(f) \le 2 \\ \mathbb{E}[f] = 0,\ \mathbb{E}[f^2] = 1}} \Pr_{x \sim U}[f(x) > 0].$$

Known bounds in Austrin–Håstad (2009/2011):
- **Upper bound on $c^*_2$:** $c^*_2 \le 1 - 0.0309401 < 32/33 \approx 0.969697$ (`Theorem 4.3` + remark, p. 12).
- **Lower bound on $c^*_2$:** $c^*_2 > 13/16 = 0.8125$ (`Proposition 4.7` + `Corollary 4.8`, pp. 13–14).
- **Goal:** Narrow the gap $c^*_2 \in (13/16 + \delta,\, 32/33)$—specifically either improve the upper bound `32/33` (e.g., via a sharper degree-2 Boolean $\ell_1$-vs-$\ell_2$ inequality $\|f\|_2 \le C_{1,2} \|f\|_1$ with $C_{1,2} < \sqrt{33}/2 \approx 2.8723$, or non-moment hypercontractivity), raise the constructive lower bound $13/16 + \delta$ explicitly/asymptotically via `Theorem 4.5` or higher-dimensional constructions, or resolve one of the §9 logarithmic gaps ($O(n^k)$ vs $O(n^k \log n)$ for $k \ge 3$, or $\Theta(t^2)$ vs $\Theta(t^2/\log t)$).

## Gate 1 Novelty Receipt

- **`tools/novelty_grep.py` (`2026-11-29`):** Searched `"Randomly Supported Independence"`, `"32/33"`, `"k-wise independent distribution"`, `"O(n^k)"`; `8` lines across `2/1905` files, `0` relevant hits in `targets/` or `RESULTS.md`.
- **`tools/isitsolved_watch.py` (`2026-11-29`):** `query "pairwise independent"` returned `0` settled matches (`2` unrelated open graph/CSP items and unrelated journal rows).
- **`search_web` & `arxiv_fetch.py` (`2026-11-29`):** Multiple targeted searches for `"32/33" "13/16" "Austrin"`, `"Pr[f > 0]" "degree-2" "1/33"`, `"59/60" OR "32/33" "approximation resistant"`, `"Randomly Supported Independence and Resistance"` (2015–2025), and `Chan` / `Bhangale–Khot–Minzer` confirm that while Chan (2013/2016) proved pairwise-independent *subgroup* resistance, neither the tight support-density constant $c^*_2 \in (13/16, 32/33]$ nor the §9 $O(n^k \log n) \to O(n^k)$ / $\Theta(t^2)$ gaps have been closed in the 2011–2026 literature. (Note: Semantic Scholar citation API returned 0 items for DOI `10.1137/100783534` and OpenAlex SSL timed out during one curl attempt, mitigated via multi-query `search_web`.)

## Screening Verdict (`scout-10`)

- **Classification:** **OPEN & HIGH-SIGNAL** (`status: screened`).
- **Why actionable:** Both sides of $c^*_2 \in (13/16, 32/33]$ expose concrete, independent attack surfaces (`notes/scout-10-screen.md`):
  1. **Upper bound (`< 32/33`):** Our Moment-LP confirms pure $(\mathbb{E}[f^4] \le 15, \mathbb{E}[f^6] \le C_6)$ cannot beat `0.03094015` when $C_6 \ge 243.39$ (violated by $(Z^2-1)/\sqrt{2}$), **but** direct $\ell_1/\ell_2$ optimization across $n=4..8$ and Gaussian limits gives $\|f\|_2/\|f\|_1 \le 2.000$ (vs `3.873` from Thm 2.9 + Thm 2.11 and target `2.8723`), pointing directly to Austrin–Håstad's own open $\ell_1$-$\ell_2$ route (`L841–844`).
  2. **Lower bound (`> 13/16`):** HiGHS MILP proves `26/32 = 13/16` is globally tight among Farkas-separated subsets at $n=5$, `n=5,6,7` single-point extensions of `Prop 4.7` all support PI, and **`n = 8` (`209/256 = 0.81641 > 13/16`, `d = 1/87`)** is the exact first dimension breaking `13/16` (sharper than `Theorem 4.5`'s generic $t' \ge 14$ guarantee).

## Gate 2 Novelty Receipt

- **`watch-d` (`2026-12-06T09:33Z`, `notes/novelty-gate2.md`):** **PASS — NOVEL** across all 16 OpenCitations of `10.1137/100783534` (*SICOMP 2011*), all 49 of `10.1145/1536414.1536442` (*STOC 2009*), boolean/chaos $L^1$–$L^2$ literature, `isitsolved.com`, `ECCC 2026`, and local watch snapshots. *(Note: Weissler 1979 and Ivanisvili–Tkocz 2019 give $\|h\|_2 \le e^{d/2}\|h\|_1$ for $d$-homogeneous Rademacher chaoses and are explicitly credited in `PROOF.md`; neither addresses Austrin–Håstad's density bound, the sharp entropy-to-positivity inequality, nor the §6/§9 $O(n^k)$ random-support conjecture.)*

## Candidate Resolution Summary (`attack-44`, `2026-12-06T10:10Z`)

See [PROOF.md](PROOF.md) and [verify.py](verify.py) (`ALL VERIFICATION CHECKS PASSED`, pure stdlib, zero floats, zero `ast.Div`):
1. **Theorem 3 (Completely settles Austrin–Håstad §6 & §9 Open Conjecture #1):** Removes the $\log n$ factor in Theorem 1.1 / Theorem 5.1 for **all** $k \ge 1$ and **all** finite product spaces $(\Omega^n, \mu^{\otimes n})$ via homogeneous-halfspace VC-dimension $\le D$, Sauer–Shelah, and unequal-size double-sampling symmetrization: $m = O_{k,\alpha}((q-1)^k n^k)$ random points (explicitly $m = (1630\,n)^k$ on $\{-1,1\}^n$, and $m = 125\,n(n+1)$ for $k=2$) support a $\mu$-$k$-wise independent distribution with probability $\ge 1 - 2(p/60)^D = 1 - \exp(-\Omega_{k,\alpha}(D))$ (matching Theorem 7.1's $\Omega_k(n^k)$ lower bound up to constants and exponentially sharpening Theorem 6.1's $\exp(-\delta\sqrt{n})$ failure probability at $k=2$).
2. **Theorems 1 & 2 (Sharpened degree-2 positivity $> 1/18$ and density $c^*_2 < 17/18$):** Proves a self-contained Complex Log-Sobolev Inequality $\mathrm{Ent}(|f|^2) + \mathrm{Ent}(|T_i f|^2) \le 2\langle f, Lf \rangle$ and a sharp Entropy-to-Positive-Probability Inequality $\Pr[X > 0] \ge \frac{e^{1-\kappa}}{t_0(t_0+1)}$ ($2t_0 \ln t_0 = t_0 + 1$, $t_0 \approx 2.0935$), proving $\Pr[f > 0] \ge \frac{1}{e\,t_0(t_0+1)} > \frac{56804}{1000000} > \frac{1}{18}$ and $c^*_2 \le 1 - \frac{1}{e\,t_0(t_0+1)} < \frac{17}{18}$ (slashing Austrin–Håstad's $32/33$ gap $1 - c^*_2$ nearly in half and proving the hypercontractive barrier at $\{-\sqrt{e}, 0, t_0\sqrt{e}\}$).
3. **Theorem 4 (Elementary quadratic lifting & explicit lower bound $c^*_2 > 209/256$):** Proves non-attainment of $c^*_2$ at every finite $n$ via a 5-line quadratic lifting argument and exhibits an explicit integer mean-$0$ degree-$2$ polynomial $f_8$ on $\{-1,1\}^8$ ($209/256$) lifted at $n = 34$ to $c^*_2 \ge \frac{209}{256} + \frac{1}{2^{31}}$.
4. **Remaining open:** Exact value of $c^*_2 \in (209/256 + 2^{-31},\, 1 - (e t_0(t_0+1))^{-1})$, and Austrin–Håstad's second §9 logarithmic gap ($\Omega(t^2/\log t)$ vs. $O(t^2)$ for random predicate approximation resistance).
