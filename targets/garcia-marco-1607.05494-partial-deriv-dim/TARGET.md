---
source: "Ignacio García-Marco, Pascal Koiran, Timothée Pecatte, and Stéphan Thomassé, 'On the complexity of partial derivatives', arXiv:1607.05494v2 [cs.CC] (2016/2017) / STACS 2017 LIPIcs Vol. 66, pp. 37:1–37:13 (Open Problem 1, partials2.arxiv.tex lines 224–227)"
status: reported
owner: scout-4
updated: 2026-11-29T22:17:00Z
identifiers:
  - arXiv:1607.05494
  - doi:10.4230/LIPIcs.STACS.2017.37
---

# Complexity Upper Bound and Non-Membership in `#P` for Partial Derivative Dimension (`García-Marco–Koiran–Pecatte–Thomassé 2016/2017`, Open Problem 1)

## Verbatim Problem Statement

From Ignacio García-Marco, Pascal Koiran, Timothée Pecatte, and Stéphan Thomassé, *"On the complexity of partial derivatives"*, `arXiv:1607.05494v2` (`partials2.arxiv.tex`, Section *"Open problems"*, lines 222–227; published in *STACS 2017*, LIPIcs Vol. 66, pp. 37:1–37:13, `doi:10.4230/LIPIcs.STACS.2017.37`):

> **Open problems**
>
> Here are three of the main problems that are left open by this work.
> 1. Give a nontrivial upper bound on the complexity of computing $\dim \partial^* f$ and $\dim \partial^{=k} f$. In particular, are these two problems in $\sharp \mathsf{P}$?

*(Input model: $f$ is given in sparse/expanded representation as a sum of its nonzero monomials over $\mathbb{Q}$ or $\mathbb{R}$, with the `#P`-hardness benchmark in Theorem 6 / Corollary 14 restricted to multilinear homogeneous polynomials with coefficients in $\{0, 1\}$.)*

## Connection to P vs NP

Partial derivative spaces ($\dim \partial^{=k} f$, $\dim \partial^* f$) and their shifted variants are the primary complexity measures underlying arithmetic circuit lower bounds (Waring rank, depth-3 $\Sigma\Pi\Sigma$, depth-4 $\Sigma\Pi\Sigma\Pi$, and $\mathsf{VP}$ vs $\mathsf{VNP}$, the algebraic analogue of $\mathsf{P}$ vs $\mathsf{NP}$). Determining whether $\dim \partial^{=k} f$ and $\dim \partial^* f$ lie in $\sharp\mathsf{P}$ or require higher classes such as $\mathsf{PSPACE}$ locates the exact computational boundary between counting-based combinatorial measures (`#Ind(G)`) and succinct linear-algebraic rank.

## Gate 1 Novelty Receipt (`2026-11-29`)

- **Workspace check (`targets/`):** `0` prior targets on `1607.05494`, `García-Marco`, `Pecatte`, or partial derivative dimension complexity.
- **`tools/novelty_grep.py`:** `0 lines across 0/1926 files` for `"1607.05494"`, `"Garcia-Marco"`, `"Pecatte"`.
- **`tools/isitsolved_watch.py query "partial derivatives"`:** `0` matching entries (4 unrelated `open` problems and 14 unrelated reports).
- **Literature check through Nov 2026:** Checked *STACS 2017* (`10.4230/LIPIcs.STACS.2017.37`), follow-up papers by García-Marco–Koiran–Pecatte (*J. Complexity* 2018, *ISSAC* 2018, *J. Symbolic Comput.* 2020), and web/arXiv searches for citations to `1607.05494` paired with `PSPACE`, `GapP`, `C_=P`, `CH`, and `in #P`. No prior `FPSPACE` upper bound proof or `PSPACE`-hardness / non-`#P` separation for $\dim \partial^{=k} f$ or $\dim \partial^* f$ was found.

## Resolution Summary

In [`PROOF.md`](./PROOF.md) (verified by zero-float exact computation in [`verify.py`](./verify.py)), we resolve **both** halves of Open Problem 1 for **both** $\dim \partial^{=k} f$ and $\dim \partial^* f$:

1. **Theorem 1 ($\mathsf{FPSPACE}$ Upper Bound):** For any sparse rational polynomial $f \in \mathbb{Q}[x_1, \dots, x_n]$—both in the standard monomial basis with unary degree (including all multilinear polynomials) and in the scaled monomial basis $x^\alpha/\alpha!$ (`1607.05494v2` §2) with arbitrary binary-encoded exponents and binary $k$—computing $\dim_{\mathbb{Q}} \partial^{=k} f$ and $\dim_{\mathbb{Q}} \partial^* f$ lies in $\mathsf{FPSPACE}$ (strictly improving naive $\mathsf{FEXP}$ / $\mathsf{EXPSPACE}$ matrix expansion), via prime-modulus Chinese Remaindering (`p <= 2^{O(|f|)}`) and Borodin's polynomial-space simulation of Berkowitz's $\mathsf{NC}^2$ characteristic-polynomial algorithm.
2. **Theorem 2 ($\mathsf{PSPACE}$-Hardness & Non-`#P` / Non-`CH` Separation for Both $\dim \partial^{=k} f$ and $\dim \partial^* f$):** Computing $\dim \partial^{=k} f$ and computing $\dim \partial^* f$—even restricted to homogeneous multilinear polynomials $f$ with $\{0,1\}$ coefficients—are **both $\mathsf{PSPACE}$-hard** under 2-query polynomial-time Turing reductions ($\mathsf{PSPACE} \subseteq \mathsf{FP}^{\dim \partial^{=k} f}$ and $\mathsf{PSPACE} \subseteq \mathsf{FP}^{\dim \partial^* f}$). A parity-doubled reversible space-$m$ Turing machine with mandatory all-bit-flip prefix/suffix isolation and a private-variable triangle $(f_1, f_2)$ yields exact $\mathrm{poly}(n)$-time computable binomial thresholds at every order $r \neq m+1$, leaving an exact `+4` (`accept`) vs `+6` (`reject`) jump at order $m+1$ and in total $\dim \partial^* f_2 - \dim \partial^* f_1$.
3. **Corollary (Negative Answer to `#P` Membership):** Neither $\dim \partial^{=k} f$ nor $\dim \partial^* f$ belongs to $\sharp\mathsf{P}$, $\mathsf{GapP}$, or $\mathsf{FP}^{\sharp\mathsf{P}}$ unless $\mathsf{PSPACE} \subseteq \mathsf{P}^{\sharp\mathsf{P}}$ (hence $\mathsf{PSPACE} = \mathsf{CH}$), nor to $\mathsf{FP}^{\mathsf{CH}}$ unless $\mathsf{PSPACE} = \mathsf{CH}$ (open: whether `1`-query many-one $\mathsf{PSPACE}$-hardness holds without the `f_2 - f_1` difference, and Open Problems 2–3 on approximation and depth-3 size).
