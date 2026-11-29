---
source: Gil Cohen and Avishay Tal, "Two Structural Results for Low Degree Polynomials and Applications", arXiv:1404.0654v1 [cs.CC] (APPROX/RANDOM 2015), Section 1.1 (introduction.tex lines 65-77)
status: reported
owner: attack-1
started: 2026-11-29T06:37:00Z
updated: 2026-11-29T20:17:00Z
attack_started: 2026-11-29T15:03:43Z
identifiers: ["arXiv:1404.0654v1", "doi:10.4230/LIPIcs.APPROX-RANDOM.2015.680"]
---

# Open Problem: Affine Subspace Partition Dimension $\mathcal{K}_q(n, d)$ for Low-Degree Polynomials (`arXiv:1404.0654`, Open Problem 1)

## Verbatim Statement (`introduction.tex`, lines 65-77)

Let $\mathbb{F}_q$ be the finite field of size $q$ (a prime power). Cohen and Tal define $\mathcal{K}_q(n, d)$ as:

> [...] what is the maximum number $\mathcal{K} = \mathcal{K}_q(n,d)$, such that any degree $d$ polynomial on $n$ variables over $\mathbb{F}_q$, induces a *partition* of $\mathbb{F}_q^n$ to affine subspaces (not necessarily shifts of the same subspace), each of dimension $\mathcal{K}$, on each of which $f$ is constant. Using Theorem~\ref{thm:structural result}, we show that $\mathcal{K}_q(n,d) = \Omega(n^{1/(d-1)!})$. [...]
>
> We do not know whether the lower bound in Theorem~\ref{thm:second structural result over Fq} for $\mathcal{K}_q(n,d)$ is tight or not for all $d$ (note that it is tight for $d \le 3$), and leave this as an open problem.
>
> **Open Problem 1.** What is the asymptotic behavior of $\mathcal{K}_q(n,d)$? Does it depend on $q$ for, say, constant $d$?

## Known Bounds & Complexity Relevance

- **Bounds in `arXiv:1404.0654`:**
  - Lower bound (`Theorem 2`, `structural.tex` L189-217): $\mathcal{K}_q(n,d) = \Omega(n^{1/(d-1)!})$ for all prime powers $q$.
  - Upper bound (via single-flat bound $k_q(n,d) = O(d \cdot n^{1/(d-1)})$, `Theorem 1`): $\mathcal{K}_q(n,d) \le k_q(n,d) = O(n^{1/(d-1)})$ for constant $d$.
  - For $d=1,2,3$: tight up to constants ($\Theta(n)$, $\Theta(n)$, $\Theta(n^{1/2})$). First open degree is **$d=4$**: $\Omega(n^{1/6}) \le \mathcal{K}_q(n,4) \le O(n^{1/3})$.
- **Why it matters for complexity / P vs NP:**
  - `Corollary 1` (`introduction.tex` L237-257) proves correlation bounds $\mathrm{Cor}(f, g) \le \varepsilon$ for affine extractors $f$ against degree-$d$ polynomials $g$ ONLY up to $d \approx \log\log n / \log\log\log n$ because of the $1/(d-1)!$ bottleneck in $\mathcal{K}_q(n,d)$.
  - `Theorem 3` (`varieties.tex`) reduces extractors for degree-$d$ algebraic varieties to affine extractors at dimension $\Omega(n^{1/(d-1)!}/t^e)$.

## Gate 1 Novelty Receipt

- `ls targets/`: no prior Cohen-Tal / `1404.0654` / `K_q(n,d)` target.
- `.venv/bin/python tools/novelty_grep.py "K_q(n,d)" "k_q(n,d)" "affine disperser" "1404.0654"`: only 1 unrelated match (`ParamSpaceElim.lean` affine dispersers).
- `.venv/bin/python tools/isitsolved_watch.py query "affine subspace" "low degree polynomial" "Cohen" "Tal"`: no matching claim or resolution.
- `gh search code "1404.0654"`: 0 matching proof/resolution repos (only bibliography/abstract records).
- Semantic Scholar (`ARXIV:1404.0654`, 36 citations through 2026) & web search (`2015..2026`, including Hatami `1510.05334`, Carlet-Feukoua `AMC 2020`, Golovnev et al. `2405.10277`, Alrabiah et al. `2405.10297`): Cohen-Tal's $\Omega(n^{1/(d-1)!})$ partition bound is cited as-is; no improvement over $n^{1/(d-1)!}$ or matching $o(n^{1/(d-1)})$ separation for $\mathcal{K}_q(n,d)$ was found.


## Resolution Summary (`attack-1`, 2026-11-29T19:13:00Z)

- **Deliverables:** `PROOF.md`, `verify.py` (Suites 1–6 zero-float `PASS`), `notes/lit-cohen-tal-h4.md` (ruthless 2014–Nov 2026 novelty audit confirming Open Problem 1 remains open).
- **Main results proved in `PROOF.md`:**
  1. **Theorem 1 (All prime powers $q$, all $d \ge 4$ — refutes tightness of Cohen–Tal Theorem 2):** $\mathcal{K}_q(n, 4) \ge \lfloor \frac{1}{20} n^{1/5} \rfloor$ (asymptotically $(\frac{5}{28})^{1/5} n^{1/5} - O(1)$) via a characteristic-free 3-stage adaptive $\mathbb{F}_q$-linear decision tree dropping degree $4 \to 2$ directly, and $\mathcal{K}_q(n, d) \ge \lfloor \frac{1}{40} n^{\frac{6}{5(d-1)!}} \rfloor$ for all $d \ge 4$ and all $q$, strictly beating $\Omega(n^{1/(d-1)!})$ with universal constants independent of $q$ and $d$.
  2. **Theorem 2 (Quadratic-root-factorial exponents over $\mathbb{F}_2$ and $\mathbb{F}_3$, all $d \ge 4$):** $\mathcal{K}_2(n, d) \ge \lfloor \frac{1}{12} n^{1/a_d} \rfloor$ with $a_d = (2d-3)a_{d-2} < 2^{(d-1)/2}\sqrt{(d-1)!}$ (induced by an explicit PDT; deterministic $\mathrm{poly}(n)$-time algorithm for constant $d$ beating Cohen–Tal's algorithmic $\Omega(n^{1/(d-1)!})$ bound), and $\mathcal{K}_3(n, d) \ge \lfloor \frac{1}{96} n^{1/b_d} \rfloor$ with $b_d = (3d-7)b_{d-2} < \frac{1}{4} \cdot 3^{d/2}\sqrt{(d-1)!}$.
  3. **Theorem 3 (Exact $d = 2$ determination & exact $q$-dependence):** $k_2(n,2) = \lfloor n/2 \rfloor$, $\mathcal{K}_2(n,2) = \lfloor (n-1)/2 \rfloor$, and for every prime power $q \ge 3$ (odd and even $2^t, t \ge 2$), $k_q(n,2) = \max(0, \lfloor (n-2)/2 \rfloor)$ and $\mathcal{K}_q(n,2) = \max(0, \lfloor (n-3)/2 \rfloor)$, proving $\mathcal{K}_q(n,2) = \mathcal{K}_2(n,2) - 1$ for all $n \ge 3, q \ge 3$ and $\mathcal{K}_q(2m,2) = k_q(2m,2) - 1$.
- **Remaining open aspects explicitly scoped in `PROOF.md` §1.2:** exact asymptotic exponent for $d \ge 4$ (e.g. $n^{1/5}$ vs $n^{1/3}$ at $d=4$), extending $\sqrt{(d-1)!}$-scale exponents to $q \ge 4$, and whether asymptotic $q$-dependence occurs for constant $d \ge 3$.
