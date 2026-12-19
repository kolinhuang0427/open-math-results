---
source: Holger Spakowski and Rahul Tripathi, "Hierarchical Unambiguity", arXiv:cs/0702047v1 (Feb 8, 2007) / MFCS 2006 LNCS 4162 pp. 777–788 / SIAM J. Comput. 38(5):2079–2112 (2009), DOI:10.1137/07068196X, §8 Open Problem 2 (unambighr-CORR.tex L4561–4596)
status: reported
owner: c-atk-3
updated: 2026-12-17T07:43:00Z
identifiers: ["spakowski-cs0702047-uph-random-oracle", "cs/0702047", "10.1137/07068196X", "UPH", "random oracle", "unambiguous polynomial hierarchy"]
---

# Random Oracle Separation of the Levels of the Unambiguous Polynomial Hierarchy ($\mathrm{UPH}$) (ST07 §8 Open Problem 2)

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/cs_0702047/unambighr-CORR.tex`, §8 Open Problem 2 (lines 4561–4596):

> **2. Random Oracle Separation of the Relativized Unambiguous Polynomial Hierarchy.**
>
> *"Despite so many random oracle results, the probability one separation of the levels of the polynomial hierarchy relative to a random oracle is still an open problem. (See [HRZ95] for an extensive discussion on this problem.) ... We believe that the case of the unambiguous polynomial hierarchy is easier. In Theorem~\ref{thm:up-leqk-notin-usigmapk}, we have used our counting technique to show that for all $k \ge 1$, there is an oracle $A$ such that $\mathrm{UP}_{\le k+1}^A$ is not contained in $\mathrm{U}\Sigma_k^{p,A}$. Thus, unlike the case of the polynomial hierarchy for which only the circuit approach is known for the relativized separation of all its levels, the levels of the relativized unambiguous polynomial hierarchy are separable by counting arguments alone, and thus by completely avoiding the machinery of circuit complexity. This raises our hope that a probability one separation of the levels of $\mathrm{UPH}$ might be easier to achieve than its counterpart, i.e., a probability one separation of the levels of $\mathrm{PH}$ relative to a random oracle."*

*(Note: `RST15` / Rossman–Servedio–Tan later separated $\mathrm{PH}$ relative to a random oracle; check whether `ST07` Open Problem 2 asks specifically for a random-oracle separation of the levels of $\mathrm{UPH}$, e.g. $\mathrm{U}\Sigma_k^{p,R} \subsetneq \mathrm{U}\Sigma_{k+1}^{p,R}$ and/or $\mathrm{UP}_{\le k+1}^R \not\subseteq \mathrm{U}\Sigma_k^{p,R}$ w.p. $1$, avoiding circuit-complexity lower bounds!)*

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-13T00:15Z`
- **`targets/` & `RESULTS.md` check:** 0 collisions for random-oracle separation of $\mathrm{UPH}$.
- **Web search (2007–2026):** Checked `"random oracle" "unambiguous polynomial hierarchy" OR "UPH"`, `"Beigel" "1989" "random oracle" "UP"`, and `"2610.05315" "UPH" OR "unambiguous"` (*Separations with Immunity Relative to a Random Oracle*, Oct 2026). No resolution of $\mathrm{UPH}$ level separation relative to a random oracle found (19 years open). Note: `Beigel (1989)` (*Structures 1989*, pp. 216–224) already gives random-oracle separations involving $\mathrm{UP}$ and its bounded-ambiguity variants (check exact theorem list in Beigel '89 before claiming $k=1$ separately!).

## Screening Findings & Attack Blueprint for `@attack`

1. **Exact $k = 1$ & $\mathrm{UP}_{\le k}^R \subsetneq \mathrm{UP}_{\le k+1}^R$ Proof (Base Case):**
   Encode random functions $f_n^R : \{0,1\}^n \to \{0,1\}^{3n}$ in a uniform random oracle $R : \{0,1\}^* \to \{0,1\}$ (injective for all large $n$ w.p. $1$ by First Borel–Cantelli: $\sum_n \binom{2^n}{2} 2^{-3n} < \infty$). For any $k \ge 1$,
   $$L_{k+1}(R) := \bigl\{(y_1, \dots, y_{k+1}) \in (\{0,1\}^{3n})^{k+1} : n \ge 1,\; \exists j \in [k+1],\; y_j \in \mathrm{Im}(f_n^R)\bigr\} \in \mathrm{UP}_{\le k+1}^R \text{ w.p. } 1.$$
   A 10-line Lebesgue-density + $2^{k+1}$-oracle orbit argument ($R_S$ plants $f_n(x_j) := y_j$ for $j \in S \subseteq [k+1]$; union bound $1 - 2^{k+1}\varepsilon - (k+1)k r / (2^n - k) - (k+1)2^{-2n} > 0$) proves $\Pr_R[L_{k+1}(R) \in \mathrm{UP}_{\le k}^R] = 0$, hence $\mathrm{UP}_{\le k+1}^R \not\subseteq \mathrm{UP}_{\le k}^R$ w.p. $1$ for all $k \ge 1$ (giving $k=1$: $\mathrm{UP}_{\le 2}^R \not\subseteq \mathrm{U}\Sigma_1^{p,R} = \mathrm{UP}^R$ w.p. $1$).
2. **Exact Obstruction for $k \ge 2$:**
   $L_{k+1}(R)$ lies in $\mathrm{U}\Sigma_2^{p,R}$ for every $k \ge 1$ (guess the least $j \in [k+1]$ with $y_j \in \mathrm{Im}(f_n^R)$, verify $f_n^R(x_j)=y_j$, and query the $\mathrm{UP}^R$ oracle to check $y_1, \dots, y_{j-1} \notin \mathrm{Im}(f_n^R)$).
3. **True Target for $k \ge 2$:**
   - First check whether $\mathrm{U}\Sigma_k^{p,R} \subsetneq \mathrm{U}\Sigma_{k+1}^{p,R}$ w.p. $1$ already follows from `RST15` (*The Polynomial Hierarchy is Infinite Relative to a Random Oracle*)? NO — `RST15` separates $\Sigma_k^{p,R}$ from $\Pi_k^{p,R}$ via $\mathrm{Sipser}_d$ functions, which are **NOT** obviously in $\mathrm{U}\Sigma_k^{p,R}$!
   - To witness $\mathrm{UP}_{\le k+1}^R \setminus \mathrm{U}\Sigma_k^{p,R}$ w.p. $1$, one needs a random-oracle test language $L_{k+1}(R)$ with **unbounded pool size $m > 5^k \prod_{i=1}^k (r \circ)^i(n)$** yet **$\le k+1$ total accepting witnesses** (e.g., planting a **Watrous-2018-style** $2^m$-block indicator $B_x$ with density $\approx \frac{1}{2} 2^{-m}$ inside a pool of size $2^m$ so that $\#\text{hits} \in \{0, 1, \dots, k+1\}$ w.h.p. — wait, `Poisson(1)` exceeds $k+1$ infinitely often unless using a **promise** or exact **prefix-minimal unique-hit** structure!), **plus** a counting/density version of `ST07` Lemma 3.1 (remembering that Lemma 3.1(2) requires unambiguity on all $A \subseteq U$ with $|A| \le k+1$ simultaneously).
