# Proof: Exact Dichotomy for Equal Superposition Queries under Transitive Group Actions

This document resolves Footnote 4 of David A. Meyer and James Pommersheim, *"Single-Query Learning from Abelian and Non-Abelian Hamming Distance Oracles"*, *Chicago Journal of Theoretical Computer Science* **2010**, Article 13, pp. 1–15 (`arXiv:0912.0583v1`, `doi:10.4086/cjtcs.2010.013`, `cj10-13-1.tex:221–223`), establishing an exact dichotomy across all three natural formalizations:

- **Model A (Product queries only:** $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R$ vs. $|\eta^0\rangle \otimes |\psi\rangle$**):** **TRUE** for all $r \ge 1$ (Theorem 1(1)).
- **Model B (Entangled queries with ancilla:** $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R \otimes \mathcal{H}_A$ vs. $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$**):** **TRUE** for all $r \ge 1$, with $\dim \mathcal{H}_A \le r$ always sufficient (Theorem 1(2)).
- **Model C (Meyer–Pommersheim's literal ancilla-free space** $\mathbb{C}^X \otimes \mathbb{C}^R$**:** arbitrary query–response entangled unit states $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R$ vs. literal equal superposition queries $|\eta^0\rangle \otimes |\psi\rangle$ with $\psi \in \mathbb{C}^R$**):** **TRUE** for $r = 1$ (any unitary family) and $r = 2$ ($S_2$-oracles; Corollary), and **FALSE** for every $r \ge 3$ ($S_r$-oracles; Theorem 2(3), exact $P_{\mathrm{opt}} = 1$ vs. $\le \frac{356}{357}$ on $G = X = \mathbb{Z}_7 \times \mathbb{Z}_2$, $\mathcal{C} = \mathbb{Z}_7$).

## Setup and Definitions

Let $G$ be a finite group acting transitively on nonempty finite sets $X$ and $\mathcal{C} \subseteq Y^X$ such that
$$(g \cdot c)(g \cdot x) = c(x) \qquad \forall g \in G,\; c \in \mathcal{C},\; x \in X.$$
Let $R$ be a nonempty finite response set with $r := |R|$, let $\mathcal{H}_A$ be any finite-dimensional (or separable Hilbert) ancilla space, and let $\sigma : Y \to S_R$ define the permutation oracle on $\mathbb{C}^X \otimes \mathbb{C}^R \otimes \mathcal{H}_A$ by
$$\mathcal{O}(c)|x, b, a\rangle = |x, \sigma_{c(x)}(b), a\rangle.$$
Write $P(\pi)$ for the permutation matrix sending $|b\rangle \mapsto |\pi(b)\rangle$ (more generally, the proof holds verbatim for any family of unitary matrices $\{U_y \in U(\mathbb{C}^R)\}_{y \in Y}$ in place of $\{P(\sigma_y)\}_{y \in Y}$).

Let $|\eta^0\rangle := \frac{1}{\sqrt{|X|}} \sum_{x \in X} |x\rangle \in \mathbb{C}^X$ denote the equal superposition query state (for $X = \mathbb{Z}_2^n$, $|\eta^0\rangle = H^{\otimes n}|0\ldots 0\rangle$).

Given any indexed family of unit vectors $\{|v_c\rangle\}_{c \in \mathcal{C}}$ in a Hilbert space $\mathcal{H}$ with uniform prior $1/|\mathcal{C}|$, its optimal single-shot discrimination probability over all POVMs $\{M_c\}_{c \in \mathcal{C}}$ ($M_c \succeq 0$, $\sum_{c \in \mathcal{C}} M_c = I_{\mathcal{H}}$) is
$$P_{\mathrm{opt}}(\{|v_c\rangle\}) := \sup_{\substack{M_c \succeq 0 \\ \sum_c M_c = I_{\mathcal{H}}}} \frac{1}{|\mathcal{C}|} \sum_{c \in \mathcal{C}} \langle v_c | M_c | v_c \rangle.$$
Note: for finite $\mathcal{C}$, replacing $\mathcal{H}$ by the finite-dimensional span $\mathrm{span}\{|v_c\rangle\}$ preserves $P_{\mathrm{opt}}$, so the supremum is attained by compactness.

---

## Theorem 1 (Models A & B: Optimality of Equal Superposition Queries)

Under the hypotheses above, for every single-query problem with a transitive group action and uniform prior on $\mathcal{C}$:
1. **(Unentangled model)** For every unit product state $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R$,
   $$P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)(|\phi\rangle \otimes |\psi\rangle)\}\bigr) \le P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\psi\rangle)\}\bigr).$$
   In particular, an optimal unentangled query always exists of the form $|\eta^0\rangle \otimes |\psi\rangle$ (with $|\psi\rangle \in \mathbb{C}^R$).
2. **(General entangled model with ancilla)** For every unit state $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R \otimes \mathcal{H}_A$, there exists a unit state $|\Psi_{RA}\rangle \in \mathbb{C}^R \otimes \mathbb{C}^r$ (so $\dim \mathcal{H}_A \le r$) such that
   $$P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)|\Phi\rangle\}\bigr) \le P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\Psi_{RA}\rangle)\}\bigr).$$
   In particular, an optimal query over all entangled states with ancilla always exists of the form $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$ (and uses at most an $r$-dimensional ancilla).

*(No assumption that $G$ is abelian, that the action is regular, that $|X| = |\mathcal{C}|$, or that the output states are linearly independent is needed.)*

### Lemma 1 (Gram-Matrix Invariance)
If $\{|v_c\rangle\}_{c \in \mathcal{C}} \subset \mathcal{H}_1$ and $\{|w_c\rangle\}_{c \in \mathcal{C}} \subset \mathcal{H}_2$ satisfy $\langle v_c | v_{c'} \rangle = \langle w_c | w_{c'} \rangle$ for all $c, c' \in \mathcal{C}$, then $P_{\mathrm{opt}}(\{|v_c\rangle\}) = P_{\mathrm{opt}}(\{|w_c\rangle\})$. Thus we may write $P_{\mathrm{opt}}(K)$ for any positive semidefinite matrix $K \in \mathbb{C}^{\mathcal{C} \times \mathcal{C}}$ with unit diagonal.

*Proof.* Let $S_1 := \mathrm{span}\{|v_c\rangle\}$ and $S_2 := \mathrm{span}\{|w_c\rangle\}$. For any coefficients $\alpha_c \in \mathbb{C}$,
$$\Bigl\|\sum_c \alpha_c |v_c\rangle\Bigr\|^2 = \sum_{c,c'} \overline{\alpha_c}\alpha_{c'} \langle v_c | v_{c'} \rangle = \sum_{c,c'} \overline{\alpha_c}\alpha_{c'} \langle w_c | w_{c'} \rangle = \Bigl\|\sum_c \alpha_c |w_c\rangle\Bigr\|^2.$$
Hence $V\bigl(\sum_c \alpha_c |v_c\rangle\bigr) := \sum_c \alpha_c |w_c\rangle$ is a well-defined unitary isomorphism $V : S_1 \to S_2$. For any POVM $\{M_c\}$ on $\mathcal{H}_1$, let $\tilde{M}_c := \Pi_{S_1} M_c \Pi_{S_1}|_{S_1}$ (a POVM on $S_1$, since $\tilde{M}_c \succeq 0$ and $\sum_c \tilde{M}_c = I_{S_1}$). Define a POVM $\{N_c\}$ on $\mathcal{H}_2$ by $N_c := V \tilde{M}_c V^\dagger$ for $c \neq c_0$ and $N_{c_0} := V \tilde{M}_{c_0} V^\dagger + (I_{\mathcal{H}_2} - \Pi_{S_2})$ (for a fixed $c_0 \in \mathcal{C}$). Then $N_c \succeq 0$, $\sum_c N_c = I_{\mathcal{H}_2}$, and $\langle w_c | N_c | w_c \rangle = \langle v_c | \tilde{M}_c | v_c \rangle = \langle v_c | M_c | v_c \rangle$ for all $c$. Thus $P_{\mathrm{opt}}(\{|v_c\rangle\}) \le P_{\mathrm{opt}}(\{|w_c\rangle\})$, and symmetry gives equality. $\square$

### Lemma 2 (Concavity of $P_{\mathrm{opt}}(K)$)
Let $K_1, \dots, K_m \in \mathbb{C}^{\mathcal{C} \times \mathcal{C}}$ be positive semidefinite matrices with unit diagonal, and let $p_1, \dots, p_m \ge 0$ satisfy $\sum_{i=1}^m p_i = 1$. Then
$$P_{\mathrm{opt}}\!\left(\sum_{i=1}^m p_i K_i\right) \ge \sum_{i=1}^m p_i P_{\mathrm{opt}}(K_i).$$

*Proof.* For each $i \in \{1, \dots, m\}$, pick a realization $\{|v_c^{(i)}\rangle\}_{c \in \mathcal{C}} \subset \mathbb{C}^{|\mathcal{C}|}$ with Gram matrix $K_i$ (e.g., columns of $K_i^{1/2}$), and let $\{M_c^{(i)}\}_{c \in \mathcal{C}}$ be an optimal POVM on $\mathbb{C}^{|\mathcal{C}|}$ achieving $P_{\mathrm{opt}}(K_i)$. In $\mathbb{C}^m \otimes \mathbb{C}^{|\mathcal{C}|}$, define
$$|u_c\rangle := \sum_{i=1}^m \sqrt{p_i}\, |i\rangle \otimes |v_c^{(i)}\rangle, \qquad M_c := \sum_{i=1}^m |i\rangle\langle i| \otimes M_c^{(i)}.$$
Then $\langle u_c | u_{c'} \rangle = \sum_{i=1}^m p_i \langle v_c^{(i)} | v_{c'}^{(i)} \rangle = \bigl(\sum_{i=1}^m p_i K_i\bigr)_{c,c'}$ (so $\{|u_c\rangle\}$ realizes $\sum_i p_i K_i$). Moreover, each $M_c \succeq 0$ and $\sum_{c \in \mathcal{C}} M_c = \sum_{i=1}^m |i\rangle\langle i| \otimes I = I$, so $\{M_c\}$ is a valid POVM. Its success probability is
$$\frac{1}{|\mathcal{C}|} \sum_{c \in \mathcal{C}} \langle u_c | M_c | u_c \rangle = \sum_{i=1}^m p_i \left(\frac{1}{|\mathcal{C}|} \sum_{c \in \mathcal{C}} \langle v_c^{(i)} | M_c^{(i)} | v_c^{(i)} \rangle\right) = \sum_{i=1}^m p_i P_{\mathrm{opt}}(K_i).$$
By Lemma 1, $P_{\mathrm{opt}}(\sum_i p_i K_i) \ge \sum_i p_i P_{\mathrm{opt}}(K_i)$. $\square$

### Proof of Theorem 1
Let $|\Phi\rangle = \sum_{x \in X} |x\rangle \otimes |w_x\rangle \in \mathbb{C}^X \otimes \mathbb{C}^R \otimes \mathcal{H}_A$ be any unit state, where $|w_x\rangle \in \mathbb{C}^R \otimes \mathcal{H}_A$ and $\sum_{x \in X} \|w_x\|^2 = 1$. Define the reduced positive semidefinite operators $\rho_x := \operatorname{Tr}_A(|w_x\rangle\langle w_x|) \succeq 0$ on $\mathbb{C}^R$; then $\sum_{x \in X} \operatorname{Tr}(\rho_x) = \sum_{x \in X} \|w_x\|^2 = 1$. Since $\mathcal{O}(c)|\Phi\rangle = \sum_{x \in X} |x\rangle \otimes (P(\sigma_{c(x)}) \otimes I_A)|w_x\rangle$, the Gram matrix $K(\Phi)_{c, c'} := \langle \Phi | \mathcal{O}(c)^\dagger \mathcal{O}(c') | \Phi \rangle$ equals
$$K(\Phi)_{c, c'} = \sum_{x \in X} \operatorname{Tr}\!\bigl(\rho_x\, P(\sigma_{c(x)})^\dagger P(\sigma_{c'(x)})\bigr).$$

For each $g \in G$, define the permuted Gram matrix $(K_g)_{c, c'} := K(\Phi)_{g^{-1}\cdot c,\, g^{-1}\cdot c'}$. Clearly $K_g$ is realized by the relabeled family $\{|\tilde{v}_c\rangle := \mathcal{O}(g^{-1}\cdot c)|\Phi\rangle\}_{c \in \mathcal{C}}$; because $c \mapsto g^{-1}\cdot c$ is a bijection on $\mathcal{C}$ and the prior is uniform, relabeling any POVM by $N_c := M_{g^{-1}\cdot c}$ shows $P_{\mathrm{opt}}(K_g) = P_{\mathrm{opt}}(K(\Phi))$ for every $g \in G$.

Now substitute $y = g \cdot x$ (so $x = g^{-1}\cdot y$) and apply the equivariance identity $(g^{-1}\cdot c)(g^{-1}\cdot y) = c(y)$ (obtained by replacing $(c, x)$ with $(g^{-1}\cdot c, g^{-1}\cdot y)$ in $(g \cdot c)(g \cdot x) = c(x)$):
$$(K_g)_{c, c'} = \sum_{y \in X} \operatorname{Tr}\!\bigl(\rho_{g^{-1}\cdot y}\, P(\sigma_{c(y)})^\dagger P(\sigma_{c'(y)})\bigr).$$
Define the group-averaged Gram matrix $\overline{K} := \frac{1}{|G|} \sum_{g \in G} K_g$. For each fixed $y \in X$ and each $x \in X$, the set $\{g \in G : g^{-1}\cdot y = x\} = \{g \in G : g \cdot x = y\}$ is a left coset of $\operatorname{Stab}_G(x)$, which by transitivity of $G$ on $X$ and the Orbit–Stabilizer Theorem has size $|\operatorname{Stab}_G(x)| = |G|/|X|$ independent of $x$ and $y$. Therefore, letting $\overline{\rho} := \sum_{x \in X} \rho_x$, we have
$$\frac{1}{|G|} \sum_{g \in G} \rho_{g^{-1}\cdot y} = \frac{1}{|G|} \cdot \frac{|G|}{|X|} \sum_{x \in X} \rho_x = \frac{1}{|X|} \overline{\rho} \qquad \forall y \in X,$$
and consequently
$$\overline{K}_{c, c'} = \frac{1}{|X|} \sum_{y \in X} \operatorname{Tr}\!\bigl(\overline{\rho}\, P(\sigma_{c(y)})^\dagger P(\sigma_{c'(y)})\bigr).$$
By Lemma 2 and $P_{\mathrm{opt}}(K_g) = P_{\mathrm{opt}}(K(\Phi))$,
$$P_{\mathrm{opt}}(\overline{K}) \ge \frac{1}{|G|} \sum_{g \in G} P_{\mathrm{opt}}(K_g) = P_{\mathrm{opt}}(K(\Phi)).$$

Finally:
- **Proof of (1):** If $|\Phi\rangle = |\phi\rangle \otimes |\psi\rangle$ (with $\mathcal{H}_A = \mathbb{C}$), then $\rho_x = |\phi_x|^2 |\psi\rangle\langle\psi|$, so $\overline{\rho} = (\sum_{x \in X} |\phi_x|^2)|\psi\rangle\langle\psi| = |\psi\rangle\langle\psi|$. Thus $\overline{K} = K(|\eta^0\rangle \otimes |\psi\rangle)$, and Lemma 1 gives $P_{\mathrm{opt}}(\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\psi\rangle)\}) = P_{\mathrm{opt}}(\overline{K}) \ge P_{\mathrm{opt}}(\{\mathcal{O}(c)(|\phi\rangle \otimes |\psi\rangle)\})$.
- **Proof of (2):** For general $|\Phi\rangle$, $\overline{\rho}$ is a density matrix on $\mathbb{C}^R$ ($\overline{\rho} \succeq 0$, $\operatorname{Tr}(\overline{\rho}) = 1$). Write its spectral decomposition $\overline{\rho} = \sum_{j=1}^r \lambda_j |\psi_j\rangle\langle\psi_j|$ ($\lambda_j \ge 0$, $\sum_j \lambda_j = 1$, $\{|\psi_j\rangle\}$ orthonormal in $\mathbb{C}^R$), and set $|\Psi_{RA}\rangle := \sum_{j=1}^r \sqrt{\lambda_j}\, |\psi_j\rangle \otimes |j\rangle \in \mathbb{C}^R \otimes \mathbb{C}^r$. Then $\operatorname{Tr}_A(|\Psi_{RA}\rangle\langle\Psi_{RA}|) = \overline{\rho}$, so $K(|\eta^0\rangle \otimes |\Psi_{RA}\rangle) = \overline{K}$, and Lemma 1 yields $P_{\mathrm{opt}}(\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\Psi_{RA}\rangle)\}) \ge P_{\mathrm{opt}}(\{\mathcal{O}(c)|\Phi\rangle\})$.
- **Attainment of optimal equal superposition queries:** The map $K \mapsto P_{\mathrm{opt}}(K)$ is continuous on the set of positive semidefinite unit-diagonal matrices in $\mathbb{C}^{\mathcal{C} \times \mathcal{C}}$: taking $|v_c\rangle = K^{1/2}|c\rangle$ and $|w_c\rangle = (K')^{1/2}|c\rangle$ in $\mathbb{C}^{|\mathcal{C}|}$, for any POVM $\{M_c\}$ ($0 \preceq M_c \preceq I$) Cauchy–Schwarz gives $|\langle v_c | M_c | v_c \rangle - \langle w_c | M_c | w_c \rangle| \le 2\|v_c - w_c\|$, so $|P_{\mathrm{opt}}(K) - P_{\mathrm{opt}}(K')| \le \frac{2}{|\mathcal{C}|}\sum_c \|K^{1/2}|c\rangle - (K')^{1/2}|c\rangle\|$, and $K \mapsto K^{1/2}$ is continuous on the PSD cone. Since $|\psi\rangle \mapsto K(|\eta^0\rangle \otimes |\psi\rangle)$ and $|\Psi_{RA}\rangle \mapsto K(|\eta^0\rangle \otimes |\Psi_{RA}\rangle)$ are continuous on the compact unit spheres of $\mathbb{C}^R$ and $\mathbb{C}^R \otimes \mathbb{C}^r$, both suprema are attained by optimal equal superposition queries. $\square$

*(Remark on the projective-measurement case of eq. (2.1): When the output states $\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\psi\rangle)\}$ are linearly independent, standard state-discrimination theory — cited by Meyer & Pommersheim at `cj10-13-1.tex:243–246` — guarantees that a complete von Neumann measurement achieves $P_{\mathrm{opt}}$; in general, Naimark's dilation converts any POVM into a projective measurement on an extended space.)*

### Corollary (Model C for $r = 1$ and for $r = 2$, $S_2$-oracles)
For $r = 1$ (any unitary family $\{U_y \in U(\mathbb{C}^1)\}$), and for $r = 2$ with any $S_2$-oracle $\sigma : Y \to S_2$, no ancilla is ever needed: for every entangled query $|\Phi\rangle \in \mathbb{C}^X \otimes \mathbb{C}^r \otimes \mathcal{H}_A$, there exists a pure state $|\psi\rangle \in \mathbb{C}^r$ such that
$$P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)|\Phi\rangle\}\bigr) \le P_{\mathrm{opt}}\bigl(\{\mathcal{O}(c)(|\eta^0\rangle \otimes |\psi\rangle)\}\bigr).$$
In particular, Footnote 4 holds in Model C for $r = 1$ and for all $S_2$-oracles ($r = 2$).

*Proof.* For $r = 1$, $\overline{\rho} = (1) = |1\rangle\langle 1|$, so $|\psi\rangle = |1\rangle$ already satisfies $K(|\eta^0\rangle \otimes |\psi\rangle) = \overline{K}$. For $r = 2$, in the orthonormal basis $\{|+\rangle, |-\rangle\}$ of $\mathbb{C}^2$, both permutations in $S_2$ are diagonal: $P(e) = \operatorname{diag}(1, 1)$ and $P((12)) = \operatorname{diag}(1, -1)$. Hence every product $P(\sigma_{c(y)})^\dagger P(\sigma_{c'(y)})$ is diagonal in $\{|+\rangle, |-\rangle\}$, so $\overline{K}_{c,c'} = \frac{1}{|X|}\sum_{y \in X} \operatorname{Tr}(\overline{\rho}\, P(\sigma_{c(y)})^\dagger P(\sigma_{c'(y)}))$ depends only on $p := \langle +|\overline{\rho}|+\rangle \in [0, 1]$ (with $\langle -|\overline{\rho}|-\rangle = 1 - p$). Setting $|\psi\rangle := \sqrt{p}\,|+\rangle + \sqrt{1-p}\,|-\rangle \in \mathbb{C}^2$ gives $\langle +|\psi\rangle\langle\psi|+\rangle = p$ and $\langle -|\psi\rangle\langle\psi|-\rangle = 1 - p$, hence $K(|\eta^0\rangle \otimes |\psi\rangle) = \overline{K}$ identically. Theorem 1(2) and Lemma 1 finish the proof. *(Remark: $|\psi\rangle = |-\rangle$ is not always optimal even for $r = 2$; e.g. for $G = X = \mathcal{C} = \mathbb{Z}_3$ and $\sigma = (e, (12), (12))$, choosing $p = 1/4$ gives $K = I_3$ and $P = 1$, strictly beating $p = 0$ which has off-diagonal entries $-1/3$.)* $\square$

---

## Theorem 2 (Exact Separation for $r \ge 3$ and Refutation of Model C)

Let $G = X = \mathcal{C} = Y = \mathbb{Z}_7$ with the transitive regular action $(g \cdot x) = (x + g) \bmod 7$ and concepts $c_a(x) = (x - a) \bmod 7$ (so $(g \cdot c_a)(g \cdot x) = c_{a+g}(x+g) = (x - a) \bmod 7 = c_a(x)$). Let $R = \{1, 2, 3\}$ and define $\sigma : \mathbb{Z}_7 \to S_3$ by
$$\sigma = \bigl(e,\; (12),\; e,\; e,\; (132),\; (13),\; (23)\bigr).$$
(In 0-indexed list notation: $[0,1,2], [1,0,2], [0,1,2], [0,1,2], [2,0,1], [2,1,0], [0,2,1]$.)

Then:
1. With a 1-qubit ancilla, $|\eta^0\rangle \otimes |\Psi_{RA}\rangle$ where $|\Psi_{RA}\rangle := \frac{1}{\sqrt{2}}(e_1 \otimes |0\rangle + e_2 \otimes |1\rangle)$ and $e_1 = \frac{1}{\sqrt{2}}(1, -1, 0)^\top$, $e_2 = \frac{1}{\sqrt{6}}(1, 1, -2)^\top$, achieves exact Gram matrix $K = I_7$ and exact success probability $P = 1$.
2. Every unentangled query $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^7 \otimes \mathbb{C}^3$ (for every unit $\phi \in \mathbb{C}^7$ and every unit $\psi \in \mathbb{C}^3$) satisfies
   $$P_{\mathrm{opt}}\bigl(\{\mathcal{O}(a)(|\phi\rangle \otimes |\psi\rangle)\}\bigr) \le \frac{356}{357} < 1.$$
3. **(Refutation of Footnote 4 in Model C for every $r \ge 3$)** For every $r \ge 3$, take the transitive abelian group $G = X = \mathbb{Z}_7 \times \mathbb{Z}_2$ ($|X| = 14$), concept class $\mathcal{C} = \{c_a : a \in \mathbb{Z}_7\}$ ($|\mathcal{C}| = 7$) with distinct concepts $c_a(x, k) := (x - a) \bmod 7$, transitive actions $(g, b) \cdot (x, k) = ((x + g) \bmod 7, (k + b) \bmod 2)$ and $(g, b) \cdot c_a = c_{(a + g) \bmod 7}$, response set $R = \{1, \dots, r\}$, and $\sigma^{(r)} : \mathbb{Z}_7 \to S_r$ given by embedding the same $\sigma : \mathbb{Z}_7 \to S_3$ on $\{1, 2, 3\}$ and fixing $\{4, \dots, r\}$ pointwise. Then equivariance $((g, b) \cdot c_a)((g, b) \cdot (x, k)) = c_a(x, k)$ holds, and strictly inside the ancilla-free space $\mathbb{C}^{14} \otimes \mathbb{C}^r$:
   - The query–response entangled unit state
     $$|\Phi\rangle := \frac{1}{\sqrt{14}} \sum_{x \in \mathbb{Z}_7} \bigl(|x, 0\rangle \otimes e_1 + |x, 1\rangle \otimes e_2\bigr) \in \mathbb{C}^{14} \otimes \mathbb{C}^r$$
     (viewing $e_1, e_2 \in \mathbb{C}^3 \subseteq \mathbb{C}^r$) achieves exact Gram matrix $K = I_7$ and exact success probability **$P_{\mathrm{opt}} = 1$**.
   - Every ancilla-free equal superposition query $|\eta^0\rangle \otimes |\psi\rangle \in \mathbb{C}^{14} \otimes \mathbb{C}^r$ (indeed every unentangled query $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^{14} \otimes \mathbb{C}^r$) satisfies **$P_{\mathrm{opt}} \le \frac{356}{357} < 1$**.

*Proof.* Every permutation matrix $P(\pi) \in M_3(\mathbb{Z})$ preserves the trivial unit vector $u := \frac{1}{\sqrt{3}}(1, 1, 1)^\top$ and its orthogonal complement $V := u^\perp = \mathrm{span}_{\mathbb{C}}\{e_1, e_2\}$. For each $d \in \{0, \dots, 6\}$, set
$$S_d := \sum_{x=0}^{6} P(\sigma_x)^\top P(\sigma_{(x-d)\bmod 7}) \in M_3(\mathbb{Z}), \qquad M_d := Q^\top S_d Q,$$
where $Q = [e_1 \;\; e_2] \in M_{3 \times 2}(\mathbb{R})$. Direct exact calculation in $\mathbb{Q}(\sqrt{3})$ (independently verified in `verify.py`) yields:
$$M_0 = \begin{pmatrix} 7 & 0 \\ 0 & 7 \end{pmatrix}, \quad
M_1 = \begin{pmatrix} -1 & 0 \\ 2\sqrt{3} & 1 \end{pmatrix}, \quad
M_2 = \begin{pmatrix} -1 & -2\sqrt{3} \\ 0 & 1 \end{pmatrix}, \quad
M_3 = \begin{pmatrix} 2 & \sqrt{3} \\ -\sqrt{3} & -2 \end{pmatrix},$$
and $M_4 = M_3^\top$, $M_5 = M_2^\top$, $M_6 = M_1^\top$. Moreover $\langle u | S_d | u \rangle = 7$ and $\langle u | S_d | e_j \rangle = 0$ for all $d$ and $j \in \{1, 2\}$.

For any density matrix $\overline{\rho}$ on $\mathbb{C}^3$, substituting $x = (y - a) \bmod 7$ gives
$$K_{a, b}(\overline{\rho}) = \frac{1}{7} \sum_{y=0}^{6} \operatorname{Tr}\!\bigl(\overline{\rho}\, P(\sigma_{(y-a)\bmod 7})^\top P(\sigma_{(y-b)\bmod 7})\bigr) = \frac{1}{7} \operatorname{Tr}\!\bigl(\overline{\rho}\, S_{(b-a)\bmod 7}\bigr).$$

**Proof of (1):** For $|\Psi_{RA}\rangle = \frac{1}{\sqrt{2}}(e_1|0\rangle + e_2|1\rangle)$, we have $\overline{\rho} = \frac{1}{2} Q Q^\top$, so $K_{a,b} = \frac{1}{14} \operatorname{Tr}(M_{(b-a)\bmod 7})$. Reading off the traces above gives $\operatorname{Tr}(M_0) = 14$ and $\operatorname{Tr}(M_d) = 0$ for all $d \in \{1, \dots, 6\}$. Hence $K = I_7$: the 7 output states are pairwise orthonormal, and the projective measurement onto them achieves exact success probability $P = 1$.

**Proof of (2):** Let $|\phi\rangle \otimes |\psi\rangle \in \mathbb{C}^7 \otimes \mathbb{C}^3$ be any unit product state. By Theorem 1(1), $P_{\mathrm{opt}}(\{\mathcal{O}(a)(|\phi\rangle \otimes |\psi\rangle)\}) \le P_{\mathrm{opt}}(K(|\psi\rangle\langle\psi|))$. Write $|\psi\rangle = c_0 u + c_1 e_1 + c_2 e_2$ with $|c_0|^2 + |c_1|^2 + |c_2|^2 = 1$. Put $t := |c_0|^2 \in [0, 1]$ and $w := 1 - t = |c_1|^2 + |c_2|^2$. In the basis $\{e_1, e_2\}$, the rank-1 block $Q^\top |\psi\rangle\langle\psi| Q$ equals $\frac{1}{2}(w I_2 + s_x \sigma_x + s_y \sigma_y + s_z \sigma_z)$ where $s_x = 2\operatorname{Re}(\overline{c_1} c_2)$, $s_y = +2\operatorname{Im}(\overline{c_1} c_2)$, $s_z = |c_1|^2 - |c_2|^2 \in \mathbb{R}$, satisfying $s_x^2 + s_y^2 + s_z^2 = (|c_1|^2 + |c_2|^2)^2 = w^2 = (1 - t)^2$.

Since $\langle u | S_d | u \rangle = 7$ and $S_d$ is block-diagonal with respect to $\mathbb{C} u \oplus V$, setting $G_d := K_{0, d}(|\psi\rangle\langle\psi|) = \frac{1}{7}(7t + \operatorname{Tr}(\rho_V M_d))$ yields:
$$\begin{aligned}
7 G_1 &= 7t - s_z + \sqrt{3}\, s_x - i\sqrt{3}\, s_y, \\
7 G_2 &= 7t - s_z - \sqrt{3}\, s_x - i\sqrt{3}\, s_y, \\
7 G_3 &= 7t + 2 s_z + i\sqrt{3}\, s_y.
\end{aligned}$$
Taking squared moduli and summing:
$$\begin{aligned}
49(|G_1|^2 + |G_2|^2 + |G_3|^2)
&= \bigl((7t - s_z + \sqrt{3}\, s_x)^2 + 3 s_y^2\bigr)
 + \bigl((7t - s_z - \sqrt{3}\, s_x)^2 + 3 s_y^2\bigr)
 + \bigl((7t + 2 s_z)^2 + 3 s_y^2\bigr) \\
&= (98 t^2 - 28 t s_z + 2 s_z^2 + 6 s_x^2 + 6 s_y^2) + (49 t^2 + 28 t s_z + 4 s_z^2 + 3 s_y^2) \\
&= 147 t^2 + 6(s_x^2 + s_y^2 + s_z^2) + 3 s_y^2 \\
&\ge 147 t^2 + 6(1 - t)^2 = 153 t^2 - 12 t + 6 = 153\!\left(t - \frac{2}{51}\right)^2 + \frac{98}{17} \ge \frac{98}{17}.
\end{aligned}$$
Therefore there exists $d^* \in \{1, 2, 3\}$ with
$$|G_{d^*}|^2 \ge \frac{98}{3 \cdot 17 \cdot 49} = \frac{2}{51}.$$

Now let $\{M_a\}_{a=0}^6$ be any POVM for the 7 unit states $|v_a\rangle := \mathcal{O}(a)(|\eta^0\rangle \otimes |\psi\rangle)$. Since $\langle v_a | M_a | v_a \rangle \le 1$ for every $a$ and $M_{d^*} \le I - M_0$, the Helstrom bound for distinguishing the two pure unit states $|v_0\rangle, |v_{d^*}\rangle$ with overlap $|\langle v_0 | v_{d^*} \rangle| = |G_{d^*}|$ gives
$$\langle v_0 | M_0 | v_0 \rangle + \langle v_{d^*} | M_{d^*} | v_{d^*} \rangle \le \langle v_0 | M_0 | v_0 \rangle + \langle v_{d^*} | (I - M_0) | v_{d^*} \rangle \le 1 + \sqrt{1 - |G_{d^*}|^2}.$$
*(Self-contained 2-line proof of Helstrom's bound: write $T := |v_0\rangle\langle v_0| - |v_{d^*}\rangle\langle v_{d^*}|$; its trace is $0$ and its Frobenius norm squared is $2 - 2|G_{d^*}|^2$, so its eigenvalues are $\pm \sqrt{1 - |G_{d^*}|^2}$, hence $\operatorname{Tr}(M_0 T) \le \sqrt{1 - |G_{d^*}|^2}$ for every $0 \preceq M_0 \preceq I$.)*

Thus
$$\frac{1}{7} \sum_{a=0}^6 \langle v_a | M_a | v_a \rangle \le \frac{5}{7} + \frac{1 + \sqrt{1 - |G_{d^*}|^2}}{7} = 1 - \frac{1 - \sqrt{1 - |G_{d^*}|^2}}{7} \le 1 - \frac{1 - \sqrt{49/51}}{7}.$$
Since $49 \cdot 51 = 2499 < 2500 = 50^2$, we have $\sqrt{49/51} < 50/51$, and therefore
$$P_{\mathrm{opt}}\bigl(\{\mathcal{O}(a)(|\phi\rangle \otimes |\psi\rangle)\}\bigr) \le 1 - \frac{1 - 50/51}{7} = 1 - \frac{1}{357} = \frac{356}{357} < 1.$$

**Proof of (3):** First, the 7 concepts are distinct ($c_a(0, 0) = (-a) \bmod 7$), both actions of $G = \mathbb{Z}_7 \times \mathbb{Z}_2$ are transitive, and $((g, b)\cdot c_a)((g, b)\cdot (x, k)) = ((x+g)-(a+g))\bmod 7 = (x-a)\bmod 7 = c_a(x, k)$. The state $|\Phi\rangle \in \mathbb{C}^{14} \otimes \mathbb{C}^r$ uses zero ancilla and has norm squared $\frac{1}{14}\sum_{x=0}^6 (\|e_1\|^2 + \|e_2\|^2) = 1$. Writing $S_d^{(r)} := \sum_{x=0}^6 P(\sigma_x^{(r)})^\top P(\sigma_{(x-d)\bmod 7}^{(r)}) = S_d \oplus 7 I_{r-3}$ (on $\mathbb{C}^3 \oplus \mathrm{span}\{|4\rangle, \dots, |r\rangle\}$), the Gram matrix of $\{\mathcal{O}(c_a)|\Phi\rangle\}_{a=0}^6$ is
$$K_{a, b}(\Phi) = \frac{1}{14} \sum_{x=0}^6 \bigl(e_1^\top P(\sigma_{(x-a)\bmod 7})^\top P(\sigma_{(x-b)\bmod 7}) e_1 + e_2^\top P(\sigma_{(x-a)\bmod 7})^\top P(\sigma_{(x-b)\bmod 7}) e_2\bigr) = \frac{1}{14}\operatorname{Tr}(M_{(b-a)\bmod 7}) = \delta_{a,b},$$
so $K(\Phi) = I_7$ and the projective measurement onto the 7 orthonormal output states achieves $P_{\mathrm{opt}} = 1$.

Conversely, for any unit $|\psi\rangle = c_0 u + c_1 e_1 + c_2 e_2 + \sum_{j=4}^r c_j |j\rangle \in \mathbb{C}^r$ and any unit $|\phi\rangle \in \mathbb{C}^{14}$, Theorem 1(1) gives $P_{\mathrm{opt}}(\{\mathcal{O}(c_a)(|\phi\rangle \otimes |\psi\rangle)\}) \le P_{\mathrm{opt}}(K(|\eta^0\rangle \otimes |\psi\rangle))$, where
$$K_{a,b}(|\eta^0\rangle \otimes |\psi\rangle) = \frac{1}{14}\sum_{x=0}^6 \sum_{k=0}^1 \langle\psi| P(\sigma_{(x-a)\bmod 7}^{(r)})^\top P(\sigma_{(x-b)\bmod 7}^{(r)}) |\psi\rangle = \frac{1}{7}\langle\psi| S_{(b-a)\bmod 7}^{(r)} |\psi\rangle.$$
Setting $t := |c_0|^2 + \sum_{j=4}^r |c_j|^2 \in [0, 1]$ and $w := |c_1|^2 + |c_2|^2 = 1 - t$, the block decomposition $S_d^{(r)} = 7 I_{\mathrm{span}\{u, |4\rangle, \dots, |r\rangle\}} \oplus Q M_d Q^\top$ gives $G_d := K_{0,d}(|\eta^0\rangle \otimes |\psi\rangle) = \frac{1}{7}(7t + \operatorname{Tr}(\rho_V M_d))$ with $s_x^2 + s_y^2 + s_z^2 = w^2 = (1-t)^2$, identically to Part (2). The exact same inequality therefore gives $P_{\mathrm{opt}} \le \frac{356}{357} < 1$. Hence Model C fails for every $r \ge 3$. $\square$
