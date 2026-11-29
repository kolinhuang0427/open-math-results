---
source: "Hwangrae Lee, 'Power Sum Decompositions of Elementary Symmetric Polynomials', arXiv:1508.05235v1 [math.AG] (2015), Linear Algebra Appl. 492 (2016), pp. 89–97 (Section 4, Eq. (psdec:odd), Corollary 4.2, and Proposition 4.3)"
status: reported
owner: scout-4
updated: 2026-11-29T21:05:00Z
identifiers:
  - arXiv:1508.05235
  - doi:10.1016/j.laa.2015.11.018
---

# Even-Degree Waring Rank of Elementary Symmetric Polynomials (`Lee 2015/2016`, §4)

## Verbatim Problem Statement & Context

From Hwangrae Lee, *"Power Sum Decompositions of Elementary Symmetric Polynomials"*, `arXiv:1508.05235v1` (`main.tex`, Section 4 *"Even degree"*, lines 272–309; published in *Linear Algebra and its Applications*, **492** (2016), pp. 89–97, `doi:10.1016/j.laa.2015.11.018`):

> **Theorem 4.1 (`\ref{decomp:odd}`, lines 272–281):** Let $d=2k$ be even, and $n > d$. Then the elementary symmetric polynomial $\sigma_{d,n}$ admits the power sum decomposition
> $$2^d(n-d)d! \cdot \sigma_{d,n} = \sum_{I \subset [n], |I| \leq k} (-1)^{|I|} \binom{n-k-|I|-1}{k-|I|} (n-2|I|) (\delta(I,1) x_1 + \delta(I,2) x_2 + \dots +\delta(I,n) x_n)^d$$
> where $\delta(I,i) = -1$ if $i \in I$, or $1$ otherwise.
>
> *(Line 297):* Since the number of summands are not equal to the lower bound given by Corollary `\ref{hilb}` unless $n=d$, we do not know whether the expression `\eqref{psdec:odd}` is minimal.
>
> **Corollary 4.2 (`\ref{bound2}`, lines 298–303):** For $d$ even, the rank of $\sigma_{d,n}$ is bounded by
> $$\left(\sum_{r=0}^{d/2}\binom{n}{r}\right) - \binom{n-1}{d/2} \leq \operatorname{rank}(\sigma_{d,n}) \leq \sum_{r=0}^{d/2} \binom{n}{r}.$$
>
> *(Lines 305–309):* If $d=4$ and $n=5$, for instance, then the bound is $10 \leq \operatorname{rank}(\sigma_{4,5}) \leq 16$. It is easy to see that $\operatorname{rank}(\sigma_{4,5}) \geq 11$ by observing $\operatorname{Hilb}(S/(\sigma_{4,5})^{\bot}, 2)=10$ and $x_1^2, \dots, x_5^2 \in (\sigma_{4,5})^{\bot}$. Both lower bounds given in `\cite{LT}` and `\cite{RS}` still give $11$. The following proposition suggests that it will be tough to find a decomposition with less than $15$ pure powers, even if there exists. It is checked by brute force using *Macaulay2*:
> **Proposition 4.3:** Let $I$ be the defining ideal of $15$ points among $16$ points of the form $(\pm 1, \pm 1, \pm 1, \pm 1, \pm 1) \in \mathbb{P}^4$. Then $I$ is not contained in $(\sigma_{4,5})^{\bot}$.
> It means that $\sigma_{4,5}$ can not be written as a linear combination of $15$ (or less) polynomials of the form $(\pm x_1 \pm x_2 \pm x_3 \pm x_4 \pm x_5)^4$.

## Gate 1 Novelty Receipt

- **Workspace check (`targets/`):** Zero prior targets on `1508.05235`, `Hwangrae Lee`, `elem-sym-waring`, or `sigma_{d,n}` (`targets/lee-1508.05235-even-elem-sym-waring/` claimed by `scout-4`).
- **`tools/novelty_grep.py`:** `0 lines across 0/1922 files` for `"1508.05235"`, `"Hwangrae Lee"`, `"psdec:odd"`, `"sigma_{4,5}"`.
- **`tools/isitsolved_watch.py query`:** `0` matches for `"1508.05235"`; `18` unrelated Cauchy-kernel/Euler/partition reports for `"elementary symmetric"`; only `"Waring rank of determinant"` (`IIS-O-5172`) and `"Exact Asymptotic Waring Function G(k)"` (`IIS-O-1181`) under `"Waring rank"`.
- **Literature / citing-paper check (through Nov 2026):** Web searches and primary source inspection of Kevin Pratt, *"Waring Rank, Parameterized and Exact Algorithms"* (`arXiv:1807.06194v2` / FOCS, `paper_v2.1.tex` L125–136, L272–275), show Pratt directly cites Lee 2016's bounds $\binom{n}{\le d/2} - \binom{n-1}{d/2} \le \mathbf{R}(e_{n,d}) \le \binom{n}{\le d/2}$ without improving the even-degree bounds or settling $\sigma_{4,5}$ or $\sigma_{4,6}$. No published or preprint improvement to Lee's even-degree `(psdec:odd)` upper bound, `Corollary 4.2` lower bound, or exact values $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5})$, $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6})$ was found.

## Resolution Summary (Disproof of Minimality + Asymptotic & Exact Theorems)

In [`PROOF.md`](./PROOF.md) (verified by zero-float exact symbolic computation in [`verify.py`](./verify.py)), we settle Lee's minimality question negatively for **every** even degree $d = 2k \ge 4$ and $n > d$, sharpen both sides of Corollary 4.2 unconditionally, squeeze $d = 4$ down to an off-by-$1$ window for all $n \ge 5$, and determine the exact Waring ranks of $\sigma_{4,5}$ and $\sigma_{4,6}$ over $\mathbb{C}$ (and $\mathbb{Q}$):

1. **Theorem 1 (Non-minimality of `(psdec:odd)` for all even $d=2k \ge 4$, $n \ge 2k+1$):** Breaking the coordinate symmetry $(2x_0 \pm L_I)^{2k}$ yields an explicit rational decomposition of $\sigma_{2k,n}$ using
   $$\sum_{r=0}^{k}\binom{n-1}{r} + \sum_{r=0}^{k-2}\binom{n-1}{r} = \sum_{r=0}^{k}\binom{n}{r} - \binom{n-1}{k-1}$$
   linear forms, strictly beating Lee's `(psdec:odd)` bound $\sum_{r=0}^k \binom{n}{r}$ by $\binom{n-1}{k-1} = \Omega(n^{k-1})$ summands for **every** $k \ge 2$ and $n > 2k$ (hence `(psdec:odd)` is never minimal for any even $d \ge 4$, $n > d$).
2. **Theorem 2 (Sharpened Lower Bound & $d = 4$ Window):** For all $k \ge 2$ and $n \ge 2k$, $\operatorname{rank}_{\mathbb{C}}(\sigma_{2k,n}) \ge \binom{n}{k} + 1$ (improving Lee's Corollary 4.2 lower bound whenever $\sum_{r=0}^{k-1} \binom{n}{r} \le \binom{n-1}{k}$, e.g. for all $k=2, n \ge 5$). Combining Theorems 1 and 2 pins $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,n})$ for **every $n \ge 5$** to
   $$\binom{n}{2} + 1 \le \operatorname{rank}_{\mathbb{C}}(\sigma_{4,n}) \le \binom{n}{2} + 2.$$
3. **Theorem 3 (Exact Ranks $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = 12$ and $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = 17$):**
   - For $(d,n)=(4,5)$, Theorem 1 gives a 12-term $\mathbb{Q}$-decomposition (improving Lee's `16` and bypassing Lee's Proposition 4.3 `>= 16` hypercube obstruction), while apolar quadric geometry ($I(Z)_2 \subseteq \langle x_0^2, \dots, x_4^2 \rangle$) plus exhaustive elimination of all $\binom{16}{11} = 4{,}368$ subsets proves $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,5}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,5}) = 12$.
   - For $(d,n)=(4,6)$, Theorem 1 gives a 17-term $\mathbb{Q}$-decomposition (improving Lee's `22`), while apolar quadric collapse to the rescaled $5$-cube, Walsh–Hadamard factorization into two parallel hyperplanes in $\{\pm 1\}^5$ with nonzero midpoint, complex-to-real linear projection, and a self-contained hyperplane bound $|\mathcal{H}_1| + |\mathcal{H}_2| \le 15$ prove $\operatorname{rank}_{\mathbb{C}}(\sigma_{4,6}) = \operatorname{rank}_{\mathbb{Q}}(\sigma_{4,6}) = 17$.
