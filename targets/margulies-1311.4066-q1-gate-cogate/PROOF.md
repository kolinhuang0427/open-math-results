# Proof: Gate–Cogate Equivalence for Pfaffian Tensors Under Change of Basis (`arXiv:1311.4066v1` §6 Open Question 1)

**Result:** **Affirmative resolution (written proof, exact-arithmetic verified).** For every arity $n \ge 1$ (whether even or odd), an $n$-arity gate $G \in (\mathbb{C}^2)^{\otimes n}$ is Pfaffian after an invertible change of basis if and only if its corresponding $n$-arity cogate $C \in ((\mathbb{C}^2)^*)^{\otimes n}$ is Pfaffian after an invertible change of basis. Moreover, if $G$ is Pfaffian without a change of basis or under a homogeneous change of basis, then $C$ is Pfaffian under a homogeneous change of basis.

---

## 1. Exact Setup and Conventions (`arXiv:1311.4066v1`)

Let $\{|0\rangle, |1\rangle\}$ be the standard basis of $\mathbb{C}^2$ and $\{\langle 0|, \langle 1|\}$ its dual basis in $(\mathbb{C}^2)^*$, with $\langle i | j \rangle = \delta_{ij}$. For $I \subseteq [n] = \{1,\dots,n\}$, write $|I\rangle = \bigotimes_{k=1}^n |I_k\rangle$ and $\langle I| = \bigotimes_{k=1}^n \langle I_k|$, where $I_k = 1$ if $k \in I$ and $0$ otherwise, and let $I^c = [n] \setminus I$ (so $(I^c)_k = 1 - I_k$).

For an $n \times n$ skew-symmetric matrix $\Xi$ over $\mathbb{C}$, `Definition 2.1` (`def_sPf`, `tcn_jsc.tex` L310–316) defines:
$$\mathrm{sPf}(\Xi) = \sum_{I \subseteq [n]} \mathrm{Pf}(\Xi|_I)\, |I\rangle, \qquad \mathrm{sPf}^*(\Xi) = \sum_{J \subseteq [n]} \mathrm{Pf}(\Xi|_{J^c})\, \langle J|,$$
where $\mathrm{Pf}(\emptyset) = 1$ and $\mathrm{Pf}(\Xi|_S) = 0$ whenever $|S|$ is odd.

By `Section 2.2` (`tcn_jsc.tex` L362–381), `Definition 2.3` (`def_pfaff_gcg`, L409–420), and `Theorem 2.11` (`thm_pfaffian_gates_cob`, `eq_ainv`, L756, L804), a change-of-basis matrix $A = \begin{pmatrix} a_{00} & a_{01} \\ a_{10} & a_{11} \end{pmatrix} \in \mathrm{GL}(2,\mathbb{C})$ acts on $\mathbb{C}^2$ by
$$A|0\rangle = a_{00}|0\rangle + a_{10}|1\rangle, \qquad A|1\rangle = a_{01}|0\rangle + a_{11}|1\rangle,$$
and its contragradient inverse $A^{-1}$ acts on $(\mathbb{C}^2)^*$ by
$$A^{-1}\langle 0| = \det(A)^{-1}(a_{11}\langle 0| - a_{01}\langle 1|), \qquad A^{-1}\langle 1| = \det(A)^{-1}(-a_{10}\langle 0| + a_{00}\langle 1|).$$
Identifying $G = \sum_{I \subseteq [n]} G_I |I\rangle \in (\mathbb{C}^2)^{\otimes n}$ and $C = \sum_{I \subseteq [n]} C_I \langle I| \in ((\mathbb{C}^2)^*)^{\otimes n}$ with their coordinate vectors $(G_I)_{I \subseteq [n]}$ and $(C_I)_{I \subseteq [n]}$ in $\mathbb{C}^{2^n}$:
- $(A_1 \otimes \cdots \otimes A_n) G = \sum_{I' \subseteq [n]} G'_{I'} |I'\rangle$, where $G'_{I'} = \sum_{I \subseteq [n]} G_I \prod_{k=1}^n A_k[I'_k, I_k]$.
- $(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \sum_{J' \subseteq [n]} C'_{J'} \langle J'|$, where $C'_{J'} = \sum_{I \subseteq [n]} C_I \prod_{k=1}^n (B_k^{-1})^T[J'_k, I_k]$ (matching `tcn_jsc.tex` L374 and L867).

Given an $n$-arity gate $G = \sum_{I \subseteq [n]} G_I |I\rangle$ (for example, a Boolean predicate lifted to a ket as in `Section 2.1`, L238–244), its **corresponding $n$-arity cogate** is $C = \sum_{I \subseteq [n]} G_I \langle I|$.

- $G$ is **Pfaffian after an invertible change of basis** if there exist $A_1, \dots, A_n \in \mathrm{GL}(2,\mathbb{C})$, $\alpha \in \mathbb{C}$, and an $n \times n$ skew-symmetric matrix $\Xi$ such that $(A_1 \otimes \cdots \otimes A_n)G = \alpha\,\mathrm{sPf}(\Xi)$.
- $C$ is **Pfaffian after an invertible change of basis** if there exist $B_1, \dots, B_n \in \mathrm{GL}(2,\mathbb{C})$, $\beta \in \mathbb{C}$, and an $n \times n$ skew-symmetric matrix $\Theta$ such that $(B_1^{-1} \otimes \cdots \otimes B_n^{-1})C = \beta\,\mathrm{sPf}^*(\Theta)$.

---

## 2. All-Arity SubPfaffian Flip Lemma

Let
$$X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} \in \mathrm{GL}(2,\mathbb{C}), \qquad T = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \in \mathrm{SL}(2,\mathbb{C}).$$

**Lemma 1 (SubPfaffian Flip Identity for All $n \ge 1$).** *For every integer $n \ge 1$, every $n \times n$ skew-symmetric matrix $\Xi$, and every $J \subseteq [n]$,*
$$\big(X^{\otimes n} \mathrm{sPf}(\Xi)\big)_J = \big(T^{\otimes n} \mathrm{sPf}(\Xi)\big)_J = \mathrm{Pf}(\Xi|_{J^c}).$$

*Proof.* Since $X[r, c] = \delta_{r, 1-c}$, for each $I \subseteq [n]$ we have $X^{\otimes n}|I\rangle = |I^c\rangle$. Hence
$$X^{\otimes n}\mathrm{sPf}(\Xi) = \sum_{I \subseteq [n]} \mathrm{Pf}(\Xi|_I)\, |I^c\rangle = \sum_{J \subseteq [n]} \mathrm{Pf}(\Xi|_{J^c})\, |J\rangle.$$
Similarly, $T|0\rangle = |1\rangle$ and $T|1\rangle = -|0\rangle$, so $T^{\otimes n}|I\rangle = (-1)^{|I|} |I^c\rangle$ for every $I \subseteq [n]$. Because $\mathrm{Pf}(\Xi|_I) = 0$ whenever $|I|$ is odd, every nonzero summand in $\mathrm{sPf}(\Xi)$ has $|I|$ even, so $(-1)^{|I|} = 1$. Therefore $T^{\otimes n}\mathrm{sPf}(\Xi) = \sum_{J \subseteq [n]} \mathrm{Pf}(\Xi|_{J^c})\,|J\rangle$ as well, regardless of the parity of $n$. $\square$

---

## 3. Main Theorem (Affirmative Resolution of `arXiv:1311.4066v1` §6 Open Question 1)

**Theorem 1 (Gate–Cogate Equivalence for All $n \ge 1$).** *Let $n \ge 1$ be any integer (even or odd), let $G = \sum_{I \subseteq [n]} G_I |I\rangle \in (\mathbb{C}^2)^{\otimes n}$ be any $n$-arity gate, and let $C = \sum_{I \subseteq [n]} G_I \langle I| \in ((\mathbb{C}^2)^*)^{\otimes n}$ be its corresponding $n$-arity cogate. Then $G$ is Pfaffian after an invertible (heterogeneous) change of basis if and only if $C$ is Pfaffian after an invertible (heterogeneous) change of basis.*

*More precisely:*
1. *(Gate $\implies$ Cogate):* *If $(A_1 \otimes \cdots \otimes A_n) G = \alpha\,\mathrm{sPf}(\Xi)$ with $A_1,\dots,A_n \in \mathrm{GL}(2,\mathbb{C})$, then setting $B_k := X(A_k^{-1})^T \in \mathrm{GL}(2,\mathbb{C})$ (or $B_k := T(A_k^{-1})^T \in \mathrm{GL}(2,\mathbb{C})$, which preserves $\mathrm{SL}(2,\mathbb{C})$ whenever $A_k \in \mathrm{SL}(2,\mathbb{C})$) gives*
   $$(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \alpha\,\mathrm{sPf}^*(\Xi).$$
   *In particular, if $G$ is Pfaffian with no change of basis ($A_1=\cdots=A_n=I_2$) or under a homogeneous change of basis ($A_1=\cdots=A_n=A$), then $C$ is Pfaffian under a homogeneous change of basis ($B_1=\cdots=B_n=X$ or $X(A^{-1})^T$, respectively; and hence also under a heterogeneous change of basis).*
2. *(Cogate $\implies$ Gate):* *Conversely, if $(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \beta\,\mathrm{sPf}^*(\Theta)$ with $B_1,\dots,B_n \in \mathrm{GL}(2,\mathbb{C})$, then setting $A_k := X(B_k^{-1})^T \in \mathrm{GL}(2,\mathbb{C})$ (or $A_k := T^{-1}(B_k^{-1})^T$) gives*
   $$(A_1 \otimes \cdots \otimes A_n) G = \beta\,\mathrm{sPf}(\Theta).$$

*Proof.* For (1), choose $P \in \{X, T\}$. For each $k \in [n]$, since $P, A_k \in \mathrm{GL}(2,\mathbb{C})$, the matrix $B_k := P(A_k^{-1})^T$ lies in $\mathrm{GL}(2,\mathbb{C})$ (and $\det B_k = (\det P)/\det(A_k)$, so $B_k \in \mathrm{SL}(2,\mathbb{C})$ when $P = T$ and $A_k \in \mathrm{SL}(2,\mathbb{C})$). Using $P^T = P^{-1}$ for both $P = X$ and $P = T$, we compute
$$(B_k^{-1})^T = \big((A_k^T P^{-1})\big)^T = (P^{-1})^T A_k = P A_k.$$
Therefore, for every $J \subseteq [n]$, the $\langle J|$-coefficient of $(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C$ is
$$C'_J = \sum_{I \subseteq [n]} G_I \prod_{k=1}^n (P A_k)[J_k, I_k] = \Big(P^{\otimes n}(A_1 \otimes \cdots \otimes A_n) G\Big)_J = \alpha\,\big(P^{\otimes n}\mathrm{sPf}(\Xi)\big)_J = \alpha\,\mathrm{Pf}(\Xi|_{J^c}),$$
where the final equality is Lemma 1. Summing over $J \subseteq [n]$ yields $(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \alpha\,\mathrm{sPf}^*(\Xi)$.

For (2), if $(B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C = \beta\,\mathrm{sPf}^*(\Theta)$, define $A_k := X(B_k^{-1})^T$ (or $T^{-1}(B_k^{-1})^T$). Since $X^2 = I_2$ (resp. $T \cdot T^{-1} = I_2$), $(B_k^{-1})^T = X A_k$ (resp. $T A_k$), so for every $I \subseteq [n]$,
$$\big(P^{\otimes n} (A_1 \otimes \cdots \otimes A_n) G\big)_I = \big((B_1^{-1} \otimes \cdots \otimes B_n^{-1}) C\big)_I = \beta\,\mathrm{Pf}(\Theta|_{I^c}),$$
with $P = X$ (resp. $T$). Applying $(P^{-1})^{\otimes n}$ (note $P^{-1}|I^c\rangle = |I\rangle$ for $P=X$, and for $P=T$, $(T^{-1})^{\otimes n}|I^c\rangle = (-1)^{|I^c|} |I\rangle$; since $\mathrm{Pf}(\Theta|_{I^c}) \neq 0 \implies |I^c|$ is even, $(-1)^{|I^c|} = 1$) recovers $(A_1 \otimes \cdots \otimes A_n) G = \beta\,\mathrm{sPf}(\Theta)$. $\square$

---

## 4. Explanation of the Apparent Asymmetry in `arXiv:1311.4066v1` §3.2

Theorem 1 clarifies both phenomena observed computationally in Section 3.2 of `arXiv:1311.4066v1`:

1. **Why homogeneous Boolean-tree gates and cogates coincided (`Theorem 3.2`, `thm_bt_pair_hom`):** With $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & -1 \\ 1/2 & 1/2 \end{pmatrix}$, one has $(B^{-1})^T = \mathrm{diag}(1/2, 1)\, X A$, which differs from $X A$ only by an invertible diagonal rescaling of wire basis vectors; diagonal matrices preserve $\mathbb{C}^\times \cdot \mathrm{sPf}^*(\Theta)$ (scaling row/column $k$ of $\Theta$ or pulling out a diagonal factor), so $A^{\otimes n} G \in \mathbb{C}^\times \mathrm{sPf}(\Xi) \iff (B^{-1})^{\otimes n} C \in \mathbb{C}^\times \mathrm{sPf}^*(\Theta)$.
2. **Why `Theorem 3.3` (`thm_bt_pair_het`, L1563) saw an asymmetry:** For $G_{\mathrm{asym}} = |010\rangle + |001\rangle + |110\rangle + |101\rangle + |011\rangle + |111\rangle$, `thm_bt_pair_het` tested $(A \otimes B \otimes \widetilde{C}) G_{\mathrm{asym}}$ vs. $(A^{-1} \otimes B^{-1} \otimes \widetilde{C}^{-1}) C_{\mathrm{asym}}$ with wires $1$ and $2$ **pinned** to $(A, B)$ and $(A^{-1}, B^{-1})$ respectively. Because $X A \sim (B^{-1})^T$ and $X B \sim (A^{-1})^T$, keeping wire $1$ at $A^{-1}$ and wire $2$ at $B^{-1}$ swaps the dual roles of wires $1$ and $2$ (causing $\langle 111|$ to vanish identically in $(A^{-1} \otimes B^{-1} \otimes \widetilde{C}^{-1}) C_{\mathrm{asym}}$ for all invertible $\widetilde{C}$, verified by Gröbner basis in `verify.py`). Under the unrestricted heterogeneous change of basis $(B_1^{-1} \otimes B_2^{-1} \otimes B_3^{-1})$ given by Theorem 1 ($B_1 = T(A^{-1})^T$, $B_2 = T(B^{-1})^T$, $B_3 = T(C^{-1})^T$), the corresponding cogate $C_{\mathrm{asym}}$ is explicitly Pfaffian.
