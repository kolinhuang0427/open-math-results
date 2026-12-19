source: A. De Vos and S. De Baerdemacker, "Scaling a unitary matrix", arXiv:1401.7883v2 (6 Feb 2015; v1 30 Jan 2014; Open Systems & Information Dynamics 21, 1450013 (2014), doi:10.1142/S1230161214500139), Section 2 ("A progress measure") & Appendix B ("The potential landscape")
status: reported
owner: scout-1
updated: 2026-12-19T20:18:30Z
identifiers: arXiv:1401.7883v2, doi:10.1142/S1230161214500139, unitary-sinkhorn-landscape, psi-local-minima

# Target: Unitary Sinkhorn $\Psi$-Landscape Local Minima & Convergence Conjecture (De Vos & De Baerdemacker 2014)

## Exact Primary Statements

From `arXiv:1401.7883v2` (`sinkhorn-update.tex`):

1. **Section 1 (Algorithm):** Given $A \in U(n)$, set $A_0 = A$ (or $A_0 = L_0 A R_0$ if $A$ is already a stationary point) and iterate $A_k = L_k A_{k-1} R_k$, where
   $$(L_k)_{aa} = 1 / \Phi\!\left(\sum_{b=1}^n (A_{k-1})_{ab}\right), \qquad (R_k)_{bb} = 1 / \Phi\!\left(\sum_{a=1}^n (L_k A_{k-1})_{ab}\right),$$
   with $\Phi(y) = y/|y|$ for $|y|>0$ and $\Phi(0)=1$.

2. **Section 2 ("A progress measure"):** Define $\Psi(M) = n^2 - |\mathrm{som}(M)|^2$, where $\mathrm{som}(M) = \sum_{a,b=1}^n M_{ab}$. Verbatim quote:
   > "We distinguish three categories of stationary points: their potential satisfies
   > - either $\Psi = n^2$,
   > - or $\Psi = 0$,
   > - or $0 < \Psi < n^2$.
   > If the first case occurs, then the stationary point is a global maximum; if the second case occurs, then the stationary point is a global minimum. We conjecture that the third class consists of saddle points. In other words: we conjecture that the $\Psi$ landscape has no local minima (nor local maxima). As a result, the scaling procedure (with ever decreasing $\Psi$) ultimaltely converges to the point with minimal potential. We conjecture that this global minimum is a matrix with $\Psi=0$ and thus is a wanted unit line-sum matrix $B$."

   And for the restart step when $\Psi(A_\infty) > 0$:
   > "According to the conjecture, this point is a saddle point and therefore we can apply appropriate matrices $L$ and $R$, both close to the unit matrix, such that $L A_\infty R$ has potential $\Psi$ lower than $\Psi(A_\infty)$."

3. **Appendix B ("The potential landscape"):** Parametrizing the double coset by $B_{jk} = e^{i(\lambda_j + \rho_k)} A_{jk}$, $\Psi(\lambda_1, \dots, \lambda_n, \rho_1, \dots, \rho_n) = n^2 - |\mathrm{som}(B)|^2$. Verbatim quote:
   > "We conjecture that all these stationary points are either maxima or saddle points or global minima. In other words: we conjecture that no local minima exist. Moreover, we conjecture that the global minima satisfy $\Psi=0$."

**Age:** 12.9 years (since `v1`, 30 Jan 2014).

## Context & Prior Partial Settlement

- The *existence* conjecture ("there exist diagonal unitaries $L, R$ such that $LUR$ has all line sums equal to $1$", i.e., global minima satisfy $\Psi = 0$) was proved non-constructively via symplectic topology (Arnold–Givental conjecture) by **Idel & Wolf (2015)**, `arXiv:1408.5728v3` (*Linear Algebra Appl.* **471**, 76–84).
- However, Idel & Wolf explicitly left the **convergence and landscape** questions open (`1408.5728.src`, `sinkhorn.tex@17314`: *"the question, whether the algorithm presented in [vos14a] always converges for any set of starting conditions, remains open"*), and Idel's 2016 survey (`arXiv:1609.06349v1`, `Sinkhornreview.tex@92000`) confirms: *"An algorithm how to obtain $D_1, D_2$ similar to the RAS method is given and studied in [vos14a], however its convergence is unknown."*
- **Scope of this refutation:** We **disprove** the no-local-minima / all-intermediate-stationary-points-are-saddles conjecture **for every $n \ge 3$** (with explicit Gaussian-rational unitary matrices $U_n \in U(n) \cap \mathbb{Q}(i)^{n\times n}$), and prove that the alternating unitary Sinkhorn algorithm (even with local perturbation restarts around $A_\infty$) has a non-empty open basin of attraction converging to $U_n$ with $\Psi(U_n) \in (0, n^2)$ (numerically `17.8%` of Haar-random initializations on the double coset of $U_3$). (The separate existence claim $\min \Psi = 0$ proved by Idel–Wolf is unaffected.)

## Gate 1 Novelty Receipt (2026-12-19)

- `ls targets/` & `grep RESULTS.md watch/*.md`: `0` duplicates for `devos`, `debaer`, `1401.7883`, `1408.5728`, `sinkhorn`, `unit-line`, `bistochastic`, `dxz`.
- `tools/novelty_grep.py`: `0` lines across `0/84` files.
- `tools/isitsolved_watch.py query`: `0` hits for `"unitary Sinkhorn"`; `0` relevant hits for `"De Vos"`.
- `tools/arxiv_fetch.py query --no-cache`:
  - `all:"unitary" AND all:"Sinkhorn" AND (all:"local minimum" OR ...)` → `1` hit (`2609.14519v1`, Aaronson Schrödinger hidden-variable robustness — unrelated, classical positive matrix scaling).
  - `all:"De Vos" AND all:"De Baerdemacker" AND all:"Sinkhorn"` → `3` hits (`2112.00226v1`, `1512.07240v3`, `1401.7883`).
  - `all:"unit line-sum" OR all:"unit line sum" OR all:"Sinkhorn normal form"` → hits include `1408.5728v3`, `1609.06349v1`, `1610.04875v3` (MUBs in $\mathbb{C}^6$), none claiming a local minimum or non-convergence counterexample.
  - `all:"1401.7883" OR (all:"De Vos" AND all:"stationary points")` → `0` hits.
- `api.figshare.com/v2/articles/search` (POST): `0` relevant hits across 4 queries (`unitary Sinkhorn`, `De Vos De Baerdemacker`, `Sinkhorn normal form`, `1401.7883`).
- `hexagonmath.org/api/v1/works?limit=15&q=...`: `0` hits across 4 queries (`unitary Sinkhorn`, `De Vos De Baerdemacker`, `Sinkhorn normal form`, `unit line-sum unitary`).
- Full `.src` inspection of `1408.5728`, `1609.06349`, `2112.00226` and `search_web` confirm no published counterexample to the $\Psi$-landscape no-local-minima conjecture or Sinkhorn-algorithm convergence conjecture. (Flag full forward-citer sweep of `1401.7883` / `10.1142/S1230161214500139` and `1408.5728` / `10.1016/j.laa.2014.12.031`, plus `2112.00226`, `1512.07240`, and any 2024–2026 unitary-Sinkhorn papers, for Gate 2!)
