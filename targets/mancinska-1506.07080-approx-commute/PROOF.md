# Exact Quantitative Approximate Version of Lemma `lem:Commute` (`arXiv:1506.07080v1`)

## Target Statement

Primary source: Laura Mančinska, *Maximally entangled states in pseudo-telepathy games*, `arXiv:1506.07080v1` (`quant-ph`, 23 June 2015), `MaxEnt.tex`, Lemma `lem:Commute` (lines 261–273), Corollary `cor:Commute` (lines 316–327), and Discussion (line 442).

**Open Question (`MaxEnt.tex` L442).** *An interesting open question is whether Lemma `lem:Commute` admits an approximate version. More formally: suppose two measurements produce almost perfectly correlated outcomes, does it imply that the measurement operators almost commute with the reduced state $D$?*

---

## Theorem 1 (Exact 5-Term Quantitative Identity)

Let $d, n \ge 1$, let $|\psi\rangle \in \mathbb{C}^d \otimes \mathbb{C}^d$ be any unit vector, and let $D := \sqrt{\operatorname{tr}_B |\psi\rangle\langle\psi|} \succeq 0$ (not assumed to have full rank!). Work in a Schmidt basis of $|\psi\rangle$ in which $|\psi\rangle = \sum_{k=1}^d \lambda_k |k\rangle|k\rangle$ with $\lambda_k \ge 0$, $\sum_{k=1}^d \lambda_k^2 = 1$, and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_d)$. Let $\{E_i\}_{i=1}^n, \{F_i\}_{i=1}^n \subseteq \mathrm{Pos}(\mathbb{C}^d)$ be any two POVMs ($\sum_{i=1}^n E_i = \sum_{i=1}^n F_i = I$), and let
$$\varepsilon := \sum_{\substack{i, j \in [n] \\ i \ne j}} \operatorname{tr}\!\bigl((E_i \otimes F_j)|\psi\rangle\langle\psi|\bigr) = 1 - \sum_{i=1}^n \operatorname{tr}\!\bigl((E_i \otimes F_i)|\psi\rangle\langle\psi|\bigr) \in [0, 1]$$
be the probability that the two measurement outcomes disagree. Then
$$\begin{aligned}
4\varepsilon \;=\;& 2\sum_{i=1}^n \operatorname{tr}\!\bigl(D^2(E_i - E_i^2)\bigr) + \sum_{i=1}^n \|[D, E_i]\|_F^2 \\
&+ 2\sum_{i=1}^n \operatorname{tr}\!\bigl(D^2(F_i - F_i^2)\bigr) + \sum_{i=1}^n \|[D, F_i]\|_F^2 \\
&+ 2\sum_{i=1}^n \|D^{1/2}(E_i - F_i^T)D^{1/2}\|_F^2,
\end{aligned} \tag{1}$$
where $\|X\|_F = \sqrt{\operatorname{tr}(X^\dagger X)}$ is the Frobenius (Hilbert–Schmidt) norm, transpose $F_i^T$ is taken in the Schmidt basis, and **every** term on the right-hand side is nonnegative.

### Proof

Set $A_i := E_i$ and $B_i := F_i^T$ for $i \in [n]$. Because $F_i$ is positive semidefinite and Hermitian, so is $B_i = F_i^T$, and $\sum_{i=1}^n A_i = \sum_{i=1}^n B_i = I$; in particular $0 \preceq A_i, B_i \preceq I$.

In the Schmidt basis $|\psi\rangle = \sum_{k=1}^d \lambda_k |k\rangle|k\rangle$ with real $\lambda_k \ge 0$, for every $i \in [n]$,
$$\operatorname{tr}\!\bigl((E_i \otimes F_i)|\psi\rangle\langle\psi|\bigr) = \sum_{k,\ell=1}^d \lambda_k \lambda_\ell \langle k|E_i|\ell\rangle \langle k|F_i|\ell\rangle = \sum_{k,\ell=1}^d \lambda_k (A_i)_{k\ell} \lambda_\ell (B_i)_{\ell k} = \operatorname{tr}(D A_i D B_i).$$
Also $\sum_{i=1}^n \operatorname{tr}(D A_i D) = \sum_{i=1}^n \operatorname{tr}(D B_i D) = \operatorname{tr}(D^2) = \sum_{k=1}^d \lambda_k^2 = 1$. Therefore
$$4\varepsilon = \sum_{i=1}^n \Bigl(2\operatorname{tr}(D A_i D) + 2\operatorname{tr}(D B_i D) - 4\operatorname{tr}(D A_i D B_i)\Bigr). \tag{2}$$

Now verify the three elementary operator identities for any Hermitian $A, B$ and Hermitian $D \succeq 0$:
1. By cyclicity of trace, $\operatorname{tr}(D A D) - \operatorname{tr}(D A^2 D) = \operatorname{tr}\!\bigl(D^2(A - A^2)\bigr)$. When $0 \preceq A \preceq I$, we have $A - A^2 = A^{1/2}(I - A)A^{1/2} \succeq 0$, hence $\operatorname{tr}\!\bigl(D^2(A - A^2)\bigr) = \|D(A - A^2)^{1/2}\|_F^2 \ge 0$.
2. Since $(D A - A D)^\dagger = A D - D A$,
   $$\|[D, A]\|_F^2 = \operatorname{tr}\!\bigl((A D - D A)(D A - A D)\bigr) = \operatorname{tr}(A D^2 A + D A^2 D - A D A D - D A D A) = 2\operatorname{tr}(D A^2 D - D A D A) \ge 0.$$
3. Since $H := D^{1/2}(A - B)D^{1/2}$ is Hermitian,
   $$\|D^{1/2}(A - B)D^{1/2}\|_F^2 = \operatorname{tr}(H^2) = \operatorname{tr}\!\bigl(D(A - B)D(A - B)\bigr) = \operatorname{tr}(D A D A) + \operatorname{tr}(D B D B) - 2\operatorname{tr}(D A D B) \ge 0.$$

Summing $2 \times \text{(1)}$ for $A_i$ and $B_i$, $\text{(2)}$ for $A_i$ and $B_i$, and $2 \times \text{(3)}$ for $(A_i, B_i)$ gives a telescoping cancellation of $\operatorname{tr}(D A_i^2 D)$, $\operatorname{tr}(D A_i D A_i)$, $\operatorname{tr}(D B_i^2 D)$, and $\operatorname{tr}(D B_i D B_i)$:
$$\begin{aligned}
&2\operatorname{tr}\!\bigl(D^2(A_i - A_i^2)\bigr) + \|[D, A_i]\|_F^2 + 2\operatorname{tr}\!\bigl(D^2(B_i - B_i^2)\bigr) + \|[D, B_i]\|_F^2 + 2\|D^{1/2}(A_i - B_i)D^{1/2}\|_F^2 \\
&\quad = 2\operatorname{tr}(D A_i D) + 2\operatorname{tr}(D B_i D) - 4\operatorname{tr}(D A_i D B_i).
\end{aligned}$$
Finally, because $D$ is real diagonal in the Schmidt basis ($D^T = D$), we have $\operatorname{tr}\!\bigl(D^2(F_i^T - (F_i^T)^2)\bigr) = \operatorname{tr}\!\bigl((D^2(F_i - F_i^2))^T\bigr) = \operatorname{tr}\!\bigl(D^2(F_i - F_i^2)\bigr)$ and $[D, F_i^T] = -[D, F_i]^T$, so $\|[D, F_i^T]\|_F^2 = \|[D, F_i]\|_F^2$. Summing over $i = 1, \dots, n$ and substituting into (2) yields (1). $\square$

*(Remark: Notice that (1) requires no bound on $d$, $n$, or $\lambda_{\min}(D)$, and holds verbatim even when $D$ is singular.)*

---

## Corollary 2 (Sharp Bounds, Reduced-State Commutator, and Exact Recovery)

Under the hypotheses of Theorem 1 (with $\rho_A := \operatorname{tr}_B |\psi\rangle\langle\psi| = D^2$):

1. **Approximate commutation with $D$ (dimension- and $n$-free, sharp constant $4$):**
   $$\sum_{i=1}^n \|[D, E_i]\|_F^2 + \sum_{i=1}^n \|[D, F_i]\|_F^2 \le 4\varepsilon,$$
   so in particular $\sum_{i=1}^n \|[D, E_i]\|_F^2 \le 4\varepsilon$ and $\sum_{i=1}^n \|[D, F_i]\|_F^2 \le 4\varepsilon$ (and $\sum_{i=1}^n I(\rho_A, E_i) + \sum_{i=1}^n I(\rho_A, F_i) \le 2\varepsilon$, where $I(\rho_A, X) = \frac{1}{2}\|[D, X]\|_F^2$ is the Wigner–Yanase skew information).
   *Sharpness:* For $d = n = 2$, $D = \operatorname{diag}(\sqrt{1 - \eta^2}, \eta)$ ($\eta \in (0, 1)$), $E_1 = |v\rangle\langle v|$ with $v = (\cos\theta, \sin\theta)$, $E_2 = I - E_1$, and $F_i = E_i$, we have $\varepsilon = 2\cos^2\theta\sin^2\theta(\lambda_1 - \lambda_2)^2$, $\|[D, E_i]\|_F^2 = \varepsilon$ for both $i$, and $\sum_i (\|[D, E_i]\|_F^2 + \|[D, F_i]\|_F^2) = 4\varepsilon$ **identically**. Taking instead $F_1 = |0\rangle\langle 0|$, $F_2 = |1\rangle\langle 1|$ gives $\varepsilon = \sin^2\theta$ and $\sum_{i=1}^2 \|[D, E_i]\|_F^2 = 4\cos^2\theta\sin^2\theta(\lambda_1 - \lambda_2)^2$, so $\sum_i \|[D, E_i]\|_F^2 / \varepsilon = 4\cos^2\theta(\sqrt{1-\eta^2} - \eta)^2 \to 4$ as $\theta, \eta \to 0$.

2. **Approximate projectivity (sharp constant $2$):**
   $$\sum_{i=1}^n \operatorname{tr}\!\bigl(\rho_A(E_i - E_i^2)\bigr) + \sum_{i=1}^n \operatorname{tr}\!\bigl(\rho_A(F_i - F_i^2)\bigr) \le 2\varepsilon.$$
   *Sharpness:* For $d = n = 2$, $D = \frac{1}{\sqrt{2}} I$, and $E_1 = F_1 = \operatorname{diag}(1 - t, 1)$, $E_2 = F_2 = \operatorname{diag}(t, 0)$ ($t \in (0, 1)$), we have $\varepsilon = t(1 - t)$ and each sum equals $t(1 - t) = \varepsilon$, so the total is $2\varepsilon$ **identically**.

3. **Approximate agreement (sharp constant $2$):**
   $$\sum_{i=1}^n \|D^{1/2}(E_i - F_i^T)D^{1/2}\|_F^2 \le 2\varepsilon.$$
   *Sharpness:* For $d = n = 2$, $E_1 = F_2 = |0\rangle\langle 0|$, $E_2 = F_1 = |1\rangle\langle 1|$, we have $\varepsilon = 1$ and the left-hand side equals $2\operatorname{tr}(D^2) = 2 = 2\varepsilon$ **identically**.

4. **Commutation with $\rho_A = D^2$ (Frobenius and trace norm, dimension- and $n$-free):**
   For every $j \ne k$, $(\lambda_j + \lambda_k)^2 \le 2(\lambda_j^2 + \lambda_k^2) \le 2\sum_{r=1}^d \lambda_r^2 = 2$, so
   $$\|[D^2, E_i]\|_F^2 = \sum_{j \ne k} (\lambda_j^2 - \lambda_k^2)^2 |(E_i)_{jk}|^2 \le 2\sum_{j \ne k} (\lambda_j - \lambda_k)^2 |(E_i)_{jk}|^2 = 2\|[D, E_i]\|_F^2,$$
   hence $\sum_{i=1}^n \|[D^2, E_i]\|_F^2 + \sum_{i=1}^n \|[D^2, F_i]\|_F^2 \le 8\varepsilon$. Moreover, using $[D^2, E_i] = D[D, E_i] + [D, E_i]D$, the Cauchy–Schwarz inequality $\|XY\|_1 \le \|X\|_F \|Y\|_F$, and $\|D\|_F = 1$,
   $$\|[D^2, E_i]\|_1 \le 2\|D\|_F \|[D, E_i]\|_F = 2\|[D, E_i]\|_F \le 4\sqrt{\varepsilon} \qquad (\text{for every } i \in [n]).$$

5. **Exact recovery of Lemma `lem:Commute`:** When $\varepsilon = 0$ (which holds if $\operatorname{tr}((E_i \otimes F_j)|\psi\rangle\langle\psi|) = 0$ for all $i \ne j$), identity (1) forces every term to vanish: $[D, E_i] = [D, F_i] = 0$, $D(E_i - E_i^2)^{1/2} = D(F_i - F_i^2)^{1/2} = 0$, and $D^{1/2}(E_i - F_i^T)D^{1/2} = 0$. When $D$ has full rank ($D \succ 0$), this immediately implies $E_i^2 = E_i$, $F_i^2 = F_i$, and $E_i = F_i^T$.

6. **Different numbers of outcomes (approximate Corollary `cor:Commute`):** Given POVMs $\{E_i\}_{i\in[n]}$, $\{F_j\}_{j\in[m]}$ and any map $f : [n] \to [m]$, applying Theorem 1 to $E'_j := \sum_{i : f(i) = j} E_i$ and $F_j$ yields (1) with $\varepsilon := \sum_{i \in [n]} \sum_{j \ne f(i)} \operatorname{tr}((E_i \otimes F_j)|\psi\rangle\langle\psi|)$.

7. **Max-entry hypothesis:** If one assumes $\operatorname{tr}((E_i \otimes F_j)|\psi\rangle\langle\psi|) \le \eta$ for all distinct $i, j \in [n]$, then $\varepsilon \le n(n-1)\eta$, so all bounds above hold with $\varepsilon = n(n-1)\eta$.

---

## Corollary 3 (Pinching to an Exact $D$-Commuting POVM)

Let $\Delta := \min\{\,|\lambda_j - \lambda_k| : \lambda_j \ne \lambda_k\,\} > 0$ be the minimum gap between distinct Schmidt coefficients of $|\psi\rangle$ (if all $\lambda_k$ are equal, then $D \propto I$ and every operator already commutes with $D$). Let $\mathcal{P}_D(X) := \sum_{\lambda} \Pi_\lambda X \Pi_\lambda$ be the pinching channel onto the commutant of $D$ (where $\Pi_\lambda$ is the orthogonal projector onto the $\lambda$-eigenspace of $D$). Then $\{\widetilde{E}_i := \mathcal{P}_D(E_i)\}_{i=1}^n$ and $\{\widetilde{F}_i := \mathcal{P}_D(F_i)\}_{i=1}^n$ are valid POVMs commuting identically with $D$ ($[D, \widetilde{E}_i] = [D, \widetilde{F}_i] = 0$), and
$$\sum_{i=1}^n \|E_i - \widetilde{E}_i\|_F^2 + \sum_{i=1}^n \|F_i - \widetilde{F}_i\|_F^2 \le \frac{4\varepsilon}{\Delta^2}.$$

**Proof.** Each $\Pi_\lambda$ is Hermitian with $\sum_\lambda \Pi_\lambda = I$, so $\mathcal{P}_D(E_i) \succeq 0$, $\sum_i \mathcal{P}_D(E_i) = \mathcal{P}_D(I) = I$, and $[D, \mathcal{P}_D(E_i)] = 0$ (same for $F_i$). In the Schmidt basis, $(E_i - \widetilde{E}_i)_{jk} = 0$ whenever $\lambda_j = \lambda_k$, and otherwise $|\lambda_j - \lambda_k| \ge \Delta$. Hence
$$\Delta^2 \|E_i - \widetilde{E}_i\|_F^2 = \sum_{\lambda_j \ne \lambda_k} \Delta^2 |(E_i)_{jk}|^2 \le \sum_{\lambda_j \ne \lambda_k} (\lambda_j - \lambda_k)^2 |(E_i)_{jk}|^2 = \|[D, E_i]\|_F^2,$$
and similarly for $F_i$. Summing over $i$ and applying Corollary 2(1) yields the bound. $\square$

*(Remark on unweighted $\sum_{i=1}^n \|[D^2, E_i]\|_1$: note that summing the trace norm over all $n$ outcomes cannot be bounded independently of $d$, since for $v_0 = \cos\theta |0\rangle + \frac{\sin\theta}{\sqrt{d-1}}\sum_{j=1}^{d-1}|j\rangle$, completing to an orthonormal basis $\{v_i\}_{i=0}^{d-1}$, setting $E_i = F_i = |v_i\rangle\langle v_i|$, and $D \to \operatorname{diag}(1, 0, \dots, 0)$ gives $\varepsilon \approx 2\sin^2\theta$ and $\sum_i \|[D^2, E_i]\|_1 \approx 2\sqrt{d-1}\sin\theta \approx \sqrt{2d\varepsilon}$. Thus the Frobenius-squared norm $\sum_i \|[D, E_i]\|_F^2 \le 4\varepsilon$ and individual trace norm $\max_i \|[D^2, E_i]\|_1 \le 4\sqrt{\varepsilon}$ capture the exact dimension-free scaling.)*

## Exact Verification

`verify.py` (pure Python stdlib, exact `fractions.Fraction` over $\mathbb{Q}(i)$, zero floating point) verifies:
1. Exact 5-term identity (1) on 40 random rational Hermitian POVMs $\{E_i\}, \{F_i\}$ and diagonal $D$ across $(d, n) \in \{(2, 2), (2, 3), (3, 2), (3, 4), (4, 3)\}$ (including complex off-diagonals and singular $D$!).
2. Corollaries 2(1)–(4) (exact `<= 4ε`, `<= 2ε`, `<= 2ε`, `<= 8ε`) and Corollary 3 (`<= 4ε / Δ^2`) on all 40 instances.
3. Exact sharpness families for Corollary 2(1) (`commA/eps → 4` and `(commA+commB)/eps = 4`), 2(2) (`proj/eps = 2`), and 2(3) (`diff/eps = 2`).
4. Approximate Corollary `cor:Commute` (different outcome counts $n = 4, m = 2$).
5. Exact `lem:Commute` recovery at $\varepsilon = 0$ on a block-diagonal projective instance with degenerate Schmidt values.
6. Prints `PASS`.
