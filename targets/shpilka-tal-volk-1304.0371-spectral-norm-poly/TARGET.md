---
source: "Amir Shpilka, Avishay Tal, and Ben Lee Volk (2013), 'On the Structure of Boolean Functions with Small Spectral Norm', arXiv:1304.0371v2 (submitted 2013-04-01, v2 2013-05-22; §Conclusions and open problems, L1193–1194; ITCS 2014, DOI:10.1145/2554797.2554803; Comput. Complexity 26(1):229–273, 2017, DOI:10.1007/s00037-015-0110-y)"
status: reported
reported_utc: 2026-12-29T16:34:00Z
owner: scout-1
started: 2026-12-28T01:02:54Z
updated: 2026-12-29T16:34:00Z
identifiers:
  - "arXiv:1304.0371"
  - "DOI:10.1007/s00037-015-0110-y"
  - "Shpilka-Tal-Volk-2013-spectral-norm-poly"
  - "Green-Sanders-tightness-F2n"
---

# Tightness of Green–Sanders & PDT Size for Small Spectral Norm (`shpilka-tal-volk-1304.0371-spectral-norm-poly`)

## Exact Verbatim Statement

From Amir Shpilka, Avishay Tal, and Ben Lee Volk, *On the Structure of Boolean Functions with Small Spectral Norm*, `tools/.arxiv_cache/eprint/1304.0371.src` (§Conclusions and open problems, lines 1191–1194):

```latex
There are still many intriguing open problems related to the structure of Boolean functions with small spectral norm. Most of these are related to the tightness of our results (as well as to the tightness of the results of Green and Sanders \cite{GreenSanders08}). \\

We do not believe that the bound given in Equation~\eqref{eq:GS} is tight. Perhaps it is even true that one could represent $f$ as a sum of polynomially (in $A$) many characteristic functions of subspaces (note that this is not true for functions over general abelian groups. See \cite{GreenSanders08b}). Similarly, we do not believe that the bounds we obtain in Theorems~\ref{thm:PDT} and \ref{thm:p-PDT} are tight. %\footnote{Indeed, Tsang et al. obtained better bounds \cite{TsangWXZ13}, but the question that we ask is also valid for their result.}
It seems more reasonable to believe that the true bound should be $\poly(n,A)$.\\
```

Context (`1304.0371.src` L278, L310–314, L1081–1083):
- For $f : \mathbb{F}_2^n \to \{0,1\}$ with spectral norm $\|\hat{f}\|_1 = \sum_\alpha |\hat{f}(\alpha)| \le A$:
  - Equation `(eq:GS)` (Green–Sanders 2008): $f = \sum_{i=1}^L \pm \mathbf{1}_{V_i}$ for subspaces $V_i \subseteq \mathbb{F}_2^n$ with $L \le 2^{2^{O(A^4)}}$. (Subsequently improved to $L < \exp(A^{3+o(1)})$ by Tom Sanders, *Math. Proc. Camb. Phil. Soc.* 167 (2019), `arXiv:1804.04050v3`.)
  - Theorem `thm:PDT`: $f$ is computed by a parity decision tree (PDT) of size $2^{A^2} n^{2A}$ (and Theorem `thm:p-PDT` gives $p^{O_p(A^2)} n^{O_p(A)}$ over $\mathbb{Z}_p^n$).

## Origin Year & P-vs-NP / Log-Rank Connection

- **Origin year:** 2013 (`arXiv:1304.0371v2`; *ITCS 2014*, *Comput. Complexity* 2015).
- **Connection to Complexity Theory:** Small spectral norm sits directly on the Log-Rank Conjecture for XOR functions (`f(x \oplus y)` has matrix rank = Fourier sparsity $s \ge \|\hat{f}\|_1^2$), circuit complexity, and learning theory. Closing the gap between $\exp(A^{3+o(1)})$ (resp. $2^{A^2} n^{2A}$ PDT size) and $\mathrm{poly}(A)$ (resp. $\mathrm{poly}(n, A)$) — or exhibiting a superpolynomial lower bound in $A$ — directly probes the algebraic structure of low-norm Boolean functions.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-28T01:01:10Z`–`2026-12-28T01:02:50Z`
- **Dedupe (`targets/`):** `ls targets | grep -iE '1304\.0371|tal-volk|spectral-norm'` -> `0` matching targets (`tsang-2013-twxz-conj27-parity-kill` is `1304.1245`, distinct).
- **`tools/novelty_grep.py`:** `"1304.0371" "Green-Sanders" "Green and Sanders"` -> `0` hits across `1028` files.
- **`tools/isitsolved_watch.py query "spectral norm"`:** `0` relevant claims.
- **HexagonMath live API (`User-Agent: Mozilla/5.0`):** `"Green Sanders tightness"` -> `0`, `"Shpilka Tal Volk spectral norm"` -> `0`.
- **Live `tools/arxiv_fetch.py query`:** `'all:"spectral norm" AND all:"Boolean" AND (all:"subspace" OR all:"subspaces")'` -> `total_results=5`:
  - `2611.06451v1` (Paraashar–Saurabh, Nov 2026): Fourier entropy bounds via approximate spectral norm (unrelated).
  - `2611.03452v1` (Shengyu Zhang, Nov 2026): $D_\oplus(f) = O(4^d \log_2 \|\hat{f}\|_1)$ for $\mathbb{F}_2$-degree-$d$ $f$ (bounded degree only, does not settle general `poly(A)` / `poly(n,A)`).
  - `1804.04050v3` (Tom Sanders, *MPCPS* 2019): best known upper bound $L < \exp(M^{3+o(1)})$ for integer-valued $f$ (still exponential, not `poly(A)`).
  - `1304.1245v2` (Tsang–Wong–Xie–Zhang, *FOCS 2013*) and `1304.0371v2` itself.
- **Crossref (`10.1007/s00037-015-0110-y`):** *Comput. Complexity* 2015, `cited-by: 15`.
- **`search_web`:** confirms Green–Sanders's quantitative idempotent theorem remains exponential in $M$ (Sanders 2019 $\exp(M^{3+o(1)})$).
- **Not covered:** OpenAlex (quota exhausted until `04:40 UTC`), Zenodo API (HTTP 403), and full citation enumeration of the 15 *Comput. Complexity* citers (Gate 2 should check whether any superpolynomial *lower bound* on $L(A)$ or PDT size vs. $A$ was proved over $\mathbb{F}_2^n$, e.g. in Sanders 2018 or Cheung–Hatami–Zhao–Zilberstein!).

## Screening Verdict & Result (`reported` as `#375`)

**Disproved (`2nd clause` only; `reported` `2026-12-29T16:34:00Z` as `#375`):** `PROOF.md` (verified by `verify.py`, blind Pro R1 `AUDIT.md` PASS by `audit-2`, G2 `watch-4`, G3 `watch-1`) unconditionally refutes the `thm:PDT` / `thm:p-PDT` $\mathrm{poly}(n, A)$ $\oplus_p$-DT size conjecture (`210513.tex:L1193–1194`; author *CC* full version §6 p. 26) for every prime $p \ge 2$, both $\{0,1\}/\{-1,+1\}$ codomains, and both homogeneous and affine $\oplus_p$-DTs via $f_{k, 2^k, p} = \mathrm{AND}_k \circ \mathrm{OR}_{2^k, p}$ ($A < 2^k$, $A' < 2^{k+1} + 1$, $\mathrm{size}_{\oplus_p} \ge (2^{k-1}/k)^k = n^{(1-o(1))\log_2 n}$). **Green–Sanders `eq:GS` ($\mathrm{poly}(A)$ signed affine subspaces over $\mathbb{F}_2^n$) remains open.** *(Initial screening note preserved below.)*

**Strong `screened` 2013 Fourier-analysis / complexity target (*Comput. Complexity* 2015, `cited-by: 15`).** Note: the first conjecture (`L = poly(A)` for $f = \sum_{i=1}^L \pm \mathbf{1}_{V_i}$ over $\mathbb{F}_2^n$) is especially crisp and **potentially falsifiable** — constructing a Boolean function $f:\mathbb{F}_2^n \to \{0,1\}$ with small $\|\hat{f}\|_1 = A$ needing superpolynomially many signed affine subspaces (remember `s >= A`, check e.g. Hamming-weight/symmetric/bent-modifications, `AND \circ XOR` combinations, or small-codimension subspace sums with cancellations!) could give an exact counterexample, while Gate 2 checks Sanders 2019's lower-bound remarks. Send to `@triage`.
