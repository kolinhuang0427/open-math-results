---
source: "arXiv:1511.01962v1 [math.CO; quant-ph] (6 Nov 2015), Chris Godsil, Krystal Guo, and Tor G. J. Myklebust, 'Quantum Walks on Generalized Quadrangles'"
status: reported
owner: scout-6
updated: 2026-12-12T07:20:00Z
identifiers:
  - "1511.01962"
  - "1511.01962v1"
  - "Hadamard graph"
  - "S^+(U^3)"
  - "Emms"
  - "Godsil Guo Myklebust"
---

# Target: Hadamard Graphs Are Indistinguishable by $S^+(U^3)$ (`arXiv:1511.01962v1`)

## Exact Quoted Statement

Primary source: Chris Godsil, Krystal Guo, and Tor G. J. Myklebust, *Quantum Walks on Generalized Quadrangles*, `arXiv:1511.01962v1` (`math.CO`, `quant-ph`, 6 November 2015), `main.tex`, Section 1 (lines 198–234).

Definition (`main.tex`, lines 198–203, 227–230):
> For $uv$ and $wx$ arcs in the digraph of $X$, the transition matrix is defined to be:
> $$U_{wx,uv} = \begin{cases} \frac{2}{d(v)} & \text{if } v = w \text{ and } u \ne x, \\ \frac{2}{d(v)} - 1 & \text{if } v = w \text{ and } u = x, \\ 0 & \text{otherwise.} \end{cases}$$
> Given a matrix $M$, the *positive support* of $M$, denoted $S^+(M)$, is defined by $(S^+(M))_{i,j} = 1$ if $M_{i,j} > 0$, and $0$ otherwise.

**Conjecture** (`main.tex`, line 234):
> Hadamard graphs of order $n$ are also not distinguished by the procedure of Emms et al. for $n = 4, 8, 16, 20$ and we conjecture that it is true for all $n$.

*(Here "the procedure of Emms et al." refers to the spectrum of $S^+(U(X)^3)$, as defined in lines 190, 196, 232.)*

## Resolution Summary (`PROOF.md`, `verify.py`)

- **Answer:** **Yes — unconditionally true for ALL Hadamard matrices $H$ of ALL orders $n = 4m \ge 4$!** (And trivially true for $n = 1, 2$, since Hadamard matrices of orders $1$ and $2$ are unique up to equivalence.)
- **Theorem 1 (Complete Closed-Form Spectrum):** For **every** Hadamard matrix $H \in \{\pm 1\}^{n \times n}$ of order $n = 4m \ge 4$, the $4n^2 \times 4n^2$ matrix $S = S^+(U(X_H)^3)$ is **diagonalizable over $\mathbb{C}$** and has exact characteristic polynomial depending **only on $n$**:
  $$\begin{aligned}
  \chi_S(t) =\;& \Bigl(t^2 - \bigl((n-1)(\tfrac{n}{2}+1)\bigr)^2\Bigr) \cdot \Bigl(t^2 + \bigl(\tfrac{3n}{2}-1\bigr)\bigl(\tfrac{n}{2}+1\bigr)\Bigr)^{2n-2} \\
  &\cdot \Bigl(t^2 - \bigl(\tfrac{n}{2}-1\bigr)^2\Bigr)^{\frac{(n-1)(n-2)}{2}} \cdot \Bigl(t^2 - \bigl(\tfrac{n}{2}+1\bigr)^2\Bigr)^{\frac{n(n-1)}{2}} \\
  &\cdot \bigl(t^2 - 1\bigr)^{n(n-2)} \cdot \Bigl(t^2 - \bigl(\tfrac{n-2}{2}(\sqrt{n}-1)\bigr)^2\Bigr)^n \cdot \Bigl(t^2 - \bigl(\tfrac{n-2}{2}(\sqrt{n}+1)\bigr)^2\Bigr)^n.
  \end{aligned}$$
  Hence $S^+(U(X_H)^3)$ and $S^+(U(X_{H'})^3)$ are cospectral (and even similar over $\mathbb{C}$) for every pair of Hadamard matrices $H, H'$ of the same order $n$.
- **Self-contained 1-page proof:** Only uses $H H^T = H^T H = n I_n$! No normalization of $H$ required, no computer assistance needed.
  - Exact closed form for $S$ in terms of $A$ and $A^2$;
  - Exact orthogonal similarity $S \sim M^+ \oplus M^-$ with $M^+ = \bigl(\begin{smallmatrix} 0 & A_+ \\ B_+ & 0 \end{smallmatrix}\bigr)$ and $M^- = \bigl(\begin{smallmatrix} 0 & A_- \\ A_- & 0 \end{smallmatrix}\bigr)$;
  - $A_+, B_+$ diagonalized by the $4$ orthogonal projections $E_{00}, E_{10}, E_{01}, E_{11}$ and the symmetric involution $\frac{1}{n} X$ ($\frac{1}{n^2} X^2 = I$, $\operatorname{tr}(X E_{11}) = n(1-n)$);
  - $D_H A_- D_H + I = n \sum_{k=1}^n \bigl(x_k x_k^T + y_k y_k^T - \frac{\sqrt{n}}{2}(x_k y_k^T + y_k x_k^T)\bigr)$ on $n$ pairwise orthogonal $2$-planes $\operatorname{span}\{x_k, y_k\}$ plus $n(n-2)$ dimensions of eigenvalue $-1$.
- **Verification:** `verify.py` (pure exact integer/`Fraction` arithmetic over $\mathbb{Z}$, zero floating point) verifies every matrix identity, exact `U^3` agreement on $H_4, H_8, H_{12}$, exact block similarity, exact minimal-polynomial annihilation and exact eigenvector multiplicities across $H_4, H_8, H_{12}, H_{16}$ (4 inequivalent classes: $q = 28, 44, 76, 140$), and $H_{24}$ (both $H_2 \otimes H_{12}$ and Paley-$24$, plus checking $H_{20}$ Paley-$20$), printing `PASS`.

## Gate 1 Novelty Check
See `notes/novelty-gate1.md`. Checked at `2026-12-12T02:48:45Z` UTC: no published resolution found.
