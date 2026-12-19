---
source: "Robert Surówka and Kenneth W. Regan, 'Polynomials Modulo Composite Numbers: Ax-Katz type theorems for the structure of their solution sets', arXiv:1404.4852v2 [cs.CC] (Apr 18, 2014 / rev Aug 18, 2014), §Future work (L4097–4105, Table `tab:d2 back gap` & Table `tab:d3 back gap`)"
status: reported
owner: scout-1
created: 2026-12-12T23:20:00Z
updated: 2026-12-12T23:37:00Z
identifiers:
  - arXiv:1404.4852
  - arXiv:1404.4852v2
  - surowka-1404.4852-last-gap
  - polynomial-last-gap-zm
  - ax-katz-composite-last-gap
---

# Exact Last Gap of Multivariate Polynomials over $\mathbb{Z}_m$ for All Moduli $m \ge 2$, Variables $n \ge 1$, and Degrees $d \ge 1$

## Verbatim Problem Statement
From Robert Surówka and Kenneth W. Regan, *Polynomials Modulo Composite Numbers: Ax-Katz type theorems for the structure of their solution sets*, `arXiv:1404.4852v2` [cs.CC] (Apr 2014 / rev Aug 2014; extracted from `tools/.arxiv_cache/eprint/1404.4852/SuRe2014rev.tex`), **Section `Future work`** (L4097–4105):

> Yet, encouraged by our experiments, we believe that even greater results may be obtained by focusing on the size of the last gap instead (i.e.\ the gap between the two largest possible numbers of solutions). If one would look at rings of size $r=2^q$ in Table~\ref{tab:d2 back gap}, the guess could be, that the size of this gap is $2^{(q-1)n}$ when $n\leq2$, and $2^{q(n-2)+2(q-1)}$ otherwise. Similar results look plausible for $r=3^q$, yet for higher primes a large gap already shows for $n=1$, due to the degrees of the polynomials in the mentioned table being just up to $2$. For rings that are not prime powers, the sizes of this gap seem (for small values of $n$) quite unintuitive, which suggests that the formula governing that size is complicated. For larger values of $n$, and for all rings, the gap sizes seem to build on previous values, via multiplication by the ring size. Arguably, the general formula for the last gap size may be simplest when the degree of the polynomials is completely unbounded.

## Origin Year & Complexity Connection
- **Origin year:** **2014** (`arXiv:1404.4852v2`, **12 years old**).
- **Connection to complexity theory:** The "last gap" $G(m, n, d) := m^n - \max \{|Z_m(P)| : P \in \mathbb{Z}_m[x_1,\dots,x_n],\, \deg P \le d,\, |Z_m(P)| < m^n\}$ is the exact worst-case soundness gap of polynomial identity testing (DeMillo–Lipton–Schwartz–Zippel / Alon–Füredi) over the non-domain residue rings $\mathbb{Z}_m = \mathbb{Z}/m\mathbb{Z}$ — i.e., the minimum number of non-roots of any polynomial of degree $\le d$ that does not vanish identically as a function on $\mathbb{Z}_m^n$. Polynomials modulo composites and $\mathbb{Z}_{2^q}$ play a central role in $\mathsf{ACC}^0$/$\mathsf{MOD}_m$ circuit lower bounds and classical simulation of quantum circuits.

## Gate 1 Novelty Receipt (`2026-12-12T23:10Z–23:19Z`)
- `targets/*/TARGET.md` grep (`1404\.4852|ax-katz|ax katz|surowka|surówka`): 0 matches (only unrelated `regan-2007-stable-sorting-circuits` and `maciel-1993-maj-ac0-maj`).
- `tools/novelty_grep.py "1404.4852" "Surowka" "Surówka" "back gap" "d2 back gap"`: 0 lines across 218 files.
- `tools/isitsolved_watch.py query "Ax-Katz" "1404.4852"`: 0 matching entries.
- Web search (`"1404.4852"`, `"Surówka" "Regan" "Ax-Katz"`, `"maximum number of zeros" "digit sum" "modulo" "prime power"`, `"Alon-Füredi" "Z/p^" "Lucas"`, `"last gap" "polynomials" "Z_m"`, `"Clark" "Forrow" "Schmitt" "last gap"`): no prior proof of the exact $\mathbb{Z}_{p^q}$ / $\mathbb{Z}_m$ last-gap theorem found (Clark–Forrow–Schmitt 2014 and Bishnoi–Clark–Potukuchi–Schmitt 2018 treat grids satisfying Condition (D) / integral domains, not the full non-domain ring $\mathbb{Z}_{p^q}$ with falling-binomial $p$-adic valuations and base-$p$ Lucas degree).

## Candidate Resolution Summary (`PROOF.md`, `verify.py`)
- **Result (Complete exact closed form for ALL $m \ge 2$, $n \ge 1$, $d \ge 1$!):**
  - For a prime power $p^q$ ($p$ prime, $q \ge 1$), define
    $$D^*(p, q, n, d) := \max\left\{\sum_{i=1}^n s_p(k_i) : k_1, \dots, k_n \in \mathbb{Z}_{\ge 0},\; \sum_{i=1}^n k_i \le d,\; \sum_{i=1}^n v_p(k_i!) \le q - 1\right\},$$
    where $s_p(k)$ is the sum of base-$p$ digits of $k$ and $v_p$ is the $p$-adic valuation. Writing $D^*(p, q, n, d) = s(p - 1) + r$ with $0 \le r \le p - 2$ (and $s = nq, r = 0$ if $D^* = nq(p-1)$),
    $$G(p^q, n, d) = \begin{cases} 1 & \text{if } D^*(p, q, n, d) = nq(p - 1), \\ (p - r)\, p^{nq - s - 1} & \text{if } D^*(p, q, n, d) < nq(p - 1). \end{cases}$$
  - For an arbitrary integer $m = \prod_{j=1}^\ell p_j^{q_j} \ge 2$ (distinct primes $p_j$, $q_j \ge 1$),
    $$G(m, n, d) = m^n \cdot \min_{1 \le j \le \ell} \frac{G(p_j^{q_j}, n, d)}{p_j^{q_j n}}.$$
  - **Degree-2 corollary (resolving Surówka–Regan's exact conjecture for ALL $m \ge 2, n \ge 1$):**
    - For $m = 2^q$: $G(2^q, 1, 2) = 2^{q-1}$ and $G(2^q, n, 2) = 2^{qn - 2}$ for all $n \ge 2$ (matching $2^{(q-1)n}$ for $n \le 2$ and $2^{q(n-2) + 2(q-1)}$ for $n \ge 3$).
    - For $m = p^q$ ($p \ge 3$ prime): $G(p^q, n, 2) = (p - 2) p^{qn - 1}$ for all $n \ge 1, q \ge 1$.
    - For arbitrary $m \ge 2$: $G(m, n, 2) = m^n \min_{p \mid m} \gamma_p$, where $\gamma_2 = \frac{1}{2}$ ($n = 1$) or $\frac{1}{4}$ ($n \ge 2$), and $\gamma_p = \frac{p - 2}{p}$ for odd $p$.
  - Also corrects a typo in Table `tab:d2 back gap` of `arXiv:1404.4852v2` (`r = 15, n = 1` prints `1` instead of `5`). (Remark also records a 3-line disproof of Hypothesis 3 in `§Future work` L4119–4121 via $n = 2, d = 2$, $(2, 3)$ vs $(2, 5)$.)
- **Key proof idea:** Lift $P$ to $\mathbb{Z}[x_1,\dots,x_n]$, take the maximal $v \in \{0,\dots,q-1\}$ with $p^v \mid P(\mathbb{Z}^n)$, expand in the falling-binomial basis $\prod_i \binom{x_i}{k_i}$ (showing both $p^v \mid b_k$ by forward differences and $\prod_i k_i! \mid b_k$ by Stirling numbers), apply Lucas's theorem to reduce $P/p^v \bmod p$ to a nonzero reduced polynomial over $\mathbb{F}_p^{nq}$ of total degree $\le D^*(p,q,n,d)$, and apply Alon–Füredi (proved self-contained in 6 lines). Sharpness follows from a 2-line base-$p$ digit exchange argument + explicit falling-factorial witness $P^*$.
- **Verification:** `verify.py` (pure integer/Fraction, zero-float) prints `PASS`.
