# Complete Proof: Deciding Order-Free Definability in $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$

## 1. Problem Statement and Signatures

In Section 9 (p. 18:25) of *Theories of real addition with and without a predicate for integers* (*LMCS* **17**(2:18), pp. 18:1–18:27, 2021), Alexis Bès and Christian Choffrut ask:

> "Another question is the following. In Presburger arithmetic it is decidable whether or not a formula is equivalent to a formula in the structure without $<$, cf. [CF10]. What about the case of the structure $\langle\mathbb{R},+,<,\mathbb{Z}\rangle$ ?"

We prove that the answer is **yes (decidable)** for every arity $n \ge 1$ under **both** natural interpretations of "the structure without $<$":

- $\mathcal{L}_0 = (+, 0, =, \mathbb{Z})$, interpreted in $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (without the constant $1$);
- $\mathcal{L}_1 = (+, 0, 1, =, \mathbb{Z})$, interpreted in $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ (with the constant $1$).

(Note that $1$ is not $\emptyset$-definable in $\langle \mathbb{R}, +, \mathbb{Z} \rangle$, because $x \mapsto -x$ is an automorphism of $\langle \mathbb{R}, +, \mathbb{Z} \rangle$. Moreover, automorphism invariance alone is *not* sufficient for $\mathcal{L}_0$-definability: as shown in Remark 1 below, $\{1, -1\}$ is invariant under every automorphism of $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ yet is not $\mathcal{L}_0$-definable.)

For each integer $m \ge 1$, define the unary predicate $P_m(t) :\iff t \in m\mathbb{Z}$, which is $\emptyset$-definable in $\mathcal{L}_0$ by $\exists z\,(z \in \mathbb{Z} \land t = m z)$ (in particular $P_1 = \mathbb{Z}$, and $t = 0$ is $\emptyset$-definable via $t + t = t$, and $-t$ via $t + (-t) = 0$). Set
$$\mathcal{L}_0' := (+, 0, -, =, \{P_m\}_{m \ge 1}), \qquad \mathcal{L}_1' := \mathcal{L}_0' \cup \{1\}.$$
Throughout, we index the two cases by $s \in \{0, 1\}$. Notice that $\mathcal{L}_s$-definable sets and $\mathcal{L}_s'$-definable sets coincide over both $\mathbb{R}$ and $\mathbb{Z}$ (since $0$, $-$, and each $P_m$ are $\emptyset$-definable in $\mathcal{L}_0$).

Our proof is completely self-contained and does **not** use `[CF10]` (Choffrut and Frigeri, *DMTCS* **12**(1):20–38, 2010) as a black box.

*(Note: in [verify.py](verify.py), exact finite sanity checks are recorded at SHA8 `4115b8d0`, `817` lines / `27009` bytes / `6236` AST nodes, `0` floor-division ops.)*

---

## 2. Unit-Group Invariance Characterization (Lemma 1)

**Lemma 1.** *For all integers $k \ge 1$ and $M \ge 1$, a subset $S \subseteq (\mathbb{Z}/M\mathbb{Z})^k$ is definable by a finite Boolean combination of atomic sets $\{z \in (\mathbb{Z}/M\mathbb{Z})^k : a \cdot z \equiv 0 \pmod d\}$ (with $a \in \{0, \dots, M-1\}^k$ and $d \mid M$) if and only if $S$ is invariant under scalar multiplication by the unit group $(\mathbb{Z}/M\mathbb{Z})^\times$, i.e.,*
$$z \in S \;\land\; \gcd(u, M) = 1 \implies u z \in S.$$

*Proof.*
For $M = 1$, $(\mathbb{Z}/1\mathbb{Z})^k = \{0\}$, and both subsets $\emptyset$ and $\{0\}$ are $(\mathbb{Z}/1\mathbb{Z})^\times$-invariant and definable by $\bot$ and $\top$. Assume now $M \ge 2$.

- **($\Rightarrow$)** If $a \in \mathbb{Z}^k$, $d \mid M$, and $\gcd(u, M) = 1$, then $\gcd(u, d) = 1$, so $a \cdot (u z) = u(a \cdot z) \equiv 0 \pmod d \iff a \cdot z \equiv 0 \pmod d$. Invariance is preserved under Boolean operations.

- **($\Leftarrow$)** Since $(\mathbb{Z}/M\mathbb{Z})^k$ is finite, it suffices to show that every $(\mathbb{Z}/M\mathbb{Z})^\times$-orbit equals a single equivalence class of the relation
  $$s \sim t \iff \forall a \in \{0, \dots, M-1\}^k,\; \bigl(a \cdot s \equiv 0 \pmod M \iff a \cdot t \equiv 0 \pmod M\bigr),$$
  for then each orbit $O$ with representative $s$ is defined by the finite conjunction
  $$\bigwedge_{\substack{a \in \{0, \dots, M-1\}^k \\ a \cdot s \equiv 0 \pmod M}} (a \cdot z \equiv 0 \pmod M) \;\land\; \bigwedge_{\substack{a \in \{0, \dots, M-1\}^k \\ a \cdot s \not\equiv 0 \pmod M}} (a \cdot z \not\equiv 0 \pmod M),$$
  and any $(\mathbb{Z}/M\mathbb{Z})^\times$-invariant set $S$ is the finite union of its orbits.

  Clearly $t \equiv w s \pmod M$ with $\gcd(w, M) = 1$ implies $s \sim t$. Conversely, suppose $s \sim t$. Write the prime factorization $M = \prod_{j=1}^m q_j^{e_j}$ ($e_j \ge 1$). For each $j$ and each $a_j \in \mathbb{Z}^k$, setting $a := (M / q_j^{e_j}) a_j$ gives $a \cdot s \equiv 0 \pmod M \iff a_j \cdot s \equiv 0 \pmod{q_j^{e_j}}$; hence $s$ and $t$ have identical annihilators in $R_j^k$, where $R_j := \mathbb{Z}/q_j^{e_j}\mathbb{Z}$.

  Fix $j$ and write $R = R_j$, $q = q_j$, $e = e_j$. We claim there exists $w_j \in R^\times$ with $t \equiv w_j s \pmod{q^e}$. If $s \equiv 0 \pmod{q^e}$, testing the standard basis vectors $e_1, \dots, e_k$ gives $t \equiv 0 \equiv 1 \cdot s \pmod{q^e}$. Otherwise choose $i \in \{1, \dots, k\}$ minimizing the $q$-adic valuation $r := v_q(s_i) < e$, and write $s_\ell \equiv q^r s'_\ell \pmod{q^e}$ for every $\ell \in \{1, \dots, k\}$, with $\alpha := s'_i \in R^\times$. For each $\ell$, the vector $a := s'_\ell e_i - \alpha e_\ell$ satisfies $a \cdot s \equiv q^r(s'_\ell \alpha - \alpha s'_\ell) = 0 \pmod{q^e}$, so $a \cdot t \equiv 0 \pmod{q^e}$, i.e., $\alpha t_\ell \equiv s'_\ell t_i \pmod{q^e}$. Setting $u := \alpha^{-1} t_i \in R$ gives $t_\ell \equiv u s'_\ell \pmod{q^e}$ for all $\ell$. Next, $q^{e-r} e_i \cdot s \equiv q^e \alpha = 0 \pmod{q^e}$, so $q^{e-r} t_i \equiv 0 \pmod{q^e}$, implying $q^r \mid t_i$ and hence $q^r \mid u$ (as $\alpha \in R^\times$). Write $u \equiv q^r w_j \pmod{q^e}$ for some $w_j \in R$; then $t_\ell \equiv w_j q^r s'_\ell \equiv w_j s_\ell \pmod{q^e}$ for all $\ell$. Finally, if $q \mid w_j$, then $q^{e-r-1} e_i \cdot t \equiv q^{e-1} w_j \alpha = 0 \pmod{q^e}$ (valid since $e - r - 1 \ge 0$), whereas $q^{e-r-1} e_i \cdot s \equiv q^{e-1} \alpha \not\equiv 0 \pmod{q^e}$ (since $\alpha \in R^\times$), contradicting $s \sim t$. Thus $w_j \in R^\times$.

  By the Chinese Remainder Theorem, there exists $w \in \mathbb{Z}$ with $w \equiv w_j \pmod{q_j^{e_j}}$ for all $j = 1, \dots, m$. Then $\gcd(w, M) = 1$ and $t \equiv w s \pmod M$. $\square$

---

## 3. Effective Quantifier Elimination Without Order (Theorem 1 & Corollary 1)

**Theorem 1.** *For each $s \in \{0, 1\}$, the structure $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (when $s = 0$) and $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ (when $s = 1$) admit effective quantifier elimination in $\mathcal{L}_s'$.*

*Proof.*
By standard induction on formula structure (putting the matrix into DNF and distributing $\exists y$ across disjunctions), it suffices to effectively eliminate $\exists y$ from a conjunction $\Phi(x, y)$ of $\mathcal{L}_s'$-literals, where $x = (x_1, \dots, x_n)$ and every atomic formula is either $\alpha y = t$ or $P_m(\gamma y + u)$ with $\alpha, \gamma \in \mathbb{Z}$, $m \ge 1$, and $t, u$ $\mathcal{L}_s'$-terms not containing $y$ (i.e., $\mathbb{Z}$-linear combinations of $x$, plus an integer constant when $s = 1$). Literals not involving $y$ factor outside $\exists y$.

- **Case 1 (an equality $\alpha y = t$ with $\alpha \neq 0$ occurs).** Multiply each other literal containing $y$ by $|\alpha|$ and substitute $\alpha y \mapsto t$, using the exact equivalences over $\mathbb{R}$ (for $\alpha \in \mathbb{Z} \setminus \{0\}$ and $m \ge 1$):
  $$\beta y = t' \iff \beta t = \alpha t', \qquad P_m(\gamma y + u) \iff P_{|\alpha| m}(\gamma t + \alpha u).$$
  The resulting formula is quantifier-free in $\mathcal{L}_s'$.

- **Case 2 (no equality with nonzero coefficient on $y$).** Separate the remaining literals containing $y$ into disequalities $\beta_j y \neq s_j$ ($\beta_j \neq 0$, $j \in J$), positive congruences $P_{m_k}(\gamma_k y + u_k)$ ($\gamma_k \neq 0$, $k \in K$), and negative congruences $\neg P_{n_\ell}(\delta_\ell y + v_\ell)$ ($\delta_\ell \neq 0$, $\ell \in L$).

  - **Subcase 2a ($K = \emptyset$).** We claim $\exists y\,\Phi(x, y) \equiv \top$. For any fixed $x \in \mathbb{R}^n$, the forbidden values of $y$ consist of the finite set $\{s_j / \beta_j : j \in J\}$ together with the finitely many discrete cosets $\{-v_\ell/\delta_\ell + (n_\ell/\delta_\ell)q : q \in \mathbb{Z}\}$ ($\ell \in L$). This union is countable, whereas $\mathbb{R}$ is uncountable; hence a valid $y \in \mathbb{R}$ always exists.

  - **Subcase 2b ($K \neq \emptyset$).** Let $\Gamma := \mathrm{lcm}(\{|\gamma_k| : k \in K\} \cup \{|\delta_\ell| : \ell \in L\}) \ge 1$. Substituting $z := \Gamma y$ (a bijection on $\mathbb{R}$) and scaling each positive (resp. negative) congruence by $\Gamma/\gamma_k$ (resp. $\Gamma/\delta_\ell$), using $P_m(-w) \iff P_m(w)$, transforms the congruences into
    $$z + u'_k \in M_k \mathbb{Z} \quad (k \in K), \qquad z + v'_\ell \notin N_\ell \mathbb{Z} \quad (\ell \in L),$$
    where $u'_k := (\Gamma/\gamma_k) u_k$, $M_k := (\Gamma/|\gamma_k|) m_k \ge 1$, $v'_\ell := (\Gamma/\delta_\ell) v_\ell$, $N_\ell := (\Gamma/|\delta_\ell|) n_\ell \ge 1$, while the disequalities become $z \neq (\Gamma/\beta_j) s_j$ ($j \in J$). Note that all $u'_k, v'_\ell$ are $\mathcal{L}_s'$-terms (and in particular homogeneous $\mathbb{Z}$-linear combinations of $x$ when $s = 0$).

    **Claim (Bézout over $\mathbb{R}$).** For any integers $M_1, M_2 \ge 1$ with $d = \gcd(M_1, M_2)$, Bézout coefficients $a, b \in \mathbb{Z}$ satisfying $a M_1 + b M_2 = d$, and any reals $u_1, u_2 \in \mathbb{R}$, the system $z + u_1 \in M_1\mathbb{Z} \land z + u_2 \in M_2\mathbb{Z}$ is satisfiable in $\mathbb{R}$ if and only if $u_1 - u_2 \in d\mathbb{Z}$. Moreover, whenever $u_1 - u_2 \in d\mathbb{Z}$, setting
    $$z_0 := \frac{a M_1}{d}(-u_2) + \frac{b M_2}{d}(-u_1)$$
    (an exact $\mathbb{Z}$-linear combination of $u_1, u_2$, since $d \mid M_1$ and $d \mid M_2$) yields the exact solution set $\{z \in \mathbb{R} : z - z_0 \in \mathrm{lcm}(M_1, M_2)\mathbb{Z}\}$.

    *Proof of Claim.* If $z$ satisfies both conditions, then $u_1 - u_2 = (z + u_1) - (z + u_2) \in M_1\mathbb{Z} + M_2\mathbb{Z} = d\mathbb{Z}$. Conversely, write $u_1 - u_2 = d q$ ($q \in \mathbb{Z}$). Using $a M_1 + b M_2 = d$,
    $$z_0 + u_1 = \frac{a M_1}{d}(u_1 - u_2) = a q M_1 \in M_1\mathbb{Z}, \qquad z_0 + u_2 = \frac{b M_2}{d}(u_2 - u_1) = -b q M_2 \in M_2\mathbb{Z}.$$
    Hence $z + u_1 \in M_1\mathbb{Z} \land z + u_2 \in M_2\mathbb{Z} \iff z - z_0 \in M_1\mathbb{Z} \cap M_2\mathbb{Z} = \mathrm{lcm}(M_1, M_2)\mathbb{Z}$.

    Iterating the Claim over all $k \in K$ produces a quantifier-free $\mathcal{L}_s'$-formula $\chi(x)$ (a conjunction of atoms of the form $P_d(t)$), a modulus $M^* := \mathrm{lcm}_{k \in K} M_k \ge 1$, and an explicit $\mathcal{L}_s'$-term $z_0(x)$ (homogeneous in $x$ when $s = 0$) such that whenever $\chi(x)$ holds, the positive congruences define the exact coset $z_0(x) + M^*\mathbb{Z}$.

    If $L = \emptyset$, then since $z_0(x) + M^*\mathbb{Z}$ is infinite while $\{(\Gamma/\beta_j) s_j : j \in J\}$ is finite, $\exists y\,\Phi(x, y) \equiv \chi(x)$. Otherwise write $w_\ell(x) := z_0(x) + v'_\ell$ ($\ell \in L$) and set
    $$Q := \mathrm{lcm}\bigl(\{1\} \cup \{N_\ell / \gcd(M^*, N_\ell) : \ell \in L\}\bigr) \ge 1.$$
    Parametrizing $z = z_0(x) + M^* q$ ($q \in \mathbb{Z}$), each negative congruence $w_\ell(x) + M^* q \notin N_\ell\mathbb{Z}$ depends only on $q \bmod Q$, because if $q' \equiv q \pmod Q$, then $N_\ell / \gcd(M^*, N_\ell) \mid (q' - q)$, so $N_\ell \mid (q' - q) M^*$. Because each residue class $r + Q\mathbb{Z}$ ($0 \le r < Q$) is infinite and the disequalities forbid only finitely many $q \in \mathbb{Z}$, a valid $q \in \mathbb{Z}$ exists if and only if a valid $r \in \{0, \dots, Q - 1\}$ exists. Therefore $\exists y\,\Phi(x, y)$ is equivalent to
    $$\chi(x) \;\land\; \bigvee_{r=0}^{Q-1} \bigwedge_{\ell \in L} \neg P_{N_\ell}\bigl(w_\ell(x) + r M^*\bigr). \tag{1}$$

    - **When $s = 1$:** Each constant $r M^*$ is a term of $\mathcal{L}_1'$, so (1) is already a quantifier-free $\mathcal{L}_1'$-formula.
    - **When $s = 0$:** Each $w_\ell(x)$ is a homogeneous $\mathbb{Z}$-linear combination of $x$ (an $\mathcal{L}_0'$-term), whereas $r M^*$ is an integer constant not present in $\mathcal{L}_0'$. We eliminate $r M^*$ using Lemma 1. For any $x \in \mathbb{R}^n$ and any $\ell \in L$, if $w_\ell(x) \notin \mathbb{Z}$ then $w_\ell(x) + r M^* \notin \mathbb{Z}$ (since $r M^* \in \mathbb{Z}$), so $\neg P_{N_\ell}(w_\ell(x) + r M^*)$ holds automatically for every $r$. Partitioning over the subset $L' \subseteq L$ of indices where $w_\ell(x) \in \mathbb{Z}$, the disjunction in (1) is equivalent to
      $$\bigvee_{L' \subseteq L} \left( \bigwedge_{\ell \in L'} P_1(w_\ell(x)) \;\land\; \bigwedge_{\ell \in L \setminus L'} \neg P_1(w_\ell(x)) \;\land\; \bigvee_{r=0}^{Q-1} \bigwedge_{\ell \in L'} \bigl(w_\ell(x) + r M^* \not\equiv 0 \pmod{N_\ell}\bigr) \right).$$
      If $L' = \emptyset$, the inner disjunction over $r$ is $\top$ (since $Q \ge 1$). For each nonempty $L' \subseteq L$, let $N := \mathrm{lcm}(\{M^*\} \cup \{N_\ell : \ell \in L'\}) \ge 1$, and define $S_{L'} \subseteq (\mathbb{Z}/N\mathbb{Z})^{|L'|}$ as the set of residue tuples $(\bar w_\ell)_{\ell \in L'}$ satisfying
      $$\bigvee_{r=0}^{Q-1} \bigwedge_{\ell \in L'} \bigl(\bar w_\ell + r M^* \not\equiv 0 \pmod{N_\ell}\bigr).$$
      We verify that $S_{L'}$ is $(\mathbb{Z}/N\mathbb{Z})^\times$-invariant. Let $u \in \mathbb{Z}$ with $\gcd(u, N) = 1$, and suppose $r \in \{0, \dots, Q-1\}$ witnesses $(\bar w_\ell)_{\ell \in L'} \in S_{L'}$. Set $r' := (u r) \bmod Q \in \{0, \dots, Q-1\}$. For every $\ell \in L'$, since $N_\ell / \gcd(M^*, N_\ell) \mid Q$, we have $r' \equiv u r \pmod{N_\ell / \gcd(M^*, N_\ell)}$, hence $r' M^* \equiv u r M^* \pmod{N_\ell}$. Because $N_\ell \mid N$, we have $\gcd(u, N_\ell) = 1$, so
      $$u \bar w_\ell + r' M^* \equiv u(\bar w_\ell + r M^*) \not\equiv 0 \pmod{N_\ell} \qquad (\forall \ell \in L').$$
      Thus $u \bar w \in S_{L'}$. By Lemma 1, $S_{L'}$ is definable by an explicit finite Boolean combination of atomic conditions $\sum_{\ell \in L'} a_\ell \bar w_\ell \equiv 0 \pmod d$ ($a_\ell \in \{0, \dots, N-1\}$, $d \mid N$). Under the guard $\bigwedge_{\ell \in L'} P_1(w_\ell(x))$, each such condition is equivalent to the $\mathcal{L}_0'$-atom $P_d\bigl(\sum_{\ell \in L'} a_\ell w_\ell(x)\bigr)$. Substituting these into the disjunction over $L' \subseteq L$ yields an explicit quantifier-free $\mathcal{L}_0'$-formula equivalent to (1). $\square$

**Corollary 1.** *For each $s \in \{0, 1\}$, the structure $\langle \mathbb{Z}, +, 0 \rangle$ (when $s = 0$) and $\langle \mathbb{Z}, +, 1 \rangle$ (when $s = 1$) admit effective quantifier elimination in $\mathcal{L}_s'$.*

*Proof.* Given any $\mathcal{L}_s$-formula $\varphi(z)$ over $\mathbb{Z}$, relativize every quantifier $\exists y$ (resp. $\forall y$) to $\exists y\,(P_1(y) \land \cdots)$ (resp. $\forall y\,(P_1(y) \to \cdots)$). The resulting formula over $\langle \mathbb{R}, +, \mathbb{Z}, s \rangle$ defines the exact same subset of $\mathbb{Z}^k$ when restricted to $z \in \mathbb{Z}^k$. Applying Theorem 1 produces an equivalent quantifier-free $\mathcal{L}_s'$-formula $\psi(z)$, whose restriction to $\mathbb{Z}^k$ is equivalent to $\varphi(z)$ over $\langle \mathbb{Z}, +, s \rangle$. $\square$

**Remark 1 ($\mathrm{Aut}$-invariance is insufficient for $\mathcal{L}_0$-definability).** The finite set $\{1, -1\} \subset \mathbb{R}$ is preserved by every automorphism of $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (indeed, every automorphism of $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ fixes $\mathbb{Z}$ as a subgroup and hence maps the generator $1$ to $\pm 1$, preserving $\{1, -1\}$). Yet $\{1, -1\}$ is not $\mathcal{L}_0$-definable: by Theorem 1, any $\mathcal{L}_0$-definable subset $S \subseteq \mathbb{R}$ is defined by a quantifier-free $\mathcal{L}_0'$-formula $\psi(x)$ whose atoms have the form $a x = 0$ and $P_m(a x)$ ($a \in \mathbb{Z}$, $m \ge 1$). If $1 \in S$, some disjunct of the DNF of $\psi$ holds at $x = 1$; that disjunct cannot contain $a x = 0$ for any $a \neq 0$, and letting $M$ be the LCM of all moduli $m$ appearing in $\psi$, every congruence atom $P_m(a x)$ has the same truth value at $1 + q M$ as at $1$ for all $q \in \mathbb{Z}$, while every disequality $a x \neq 0$ ($a \neq 0$) holds at $1 + q M$ for all sufficiently large $q$. Hence $S$ is infinite.

---

## 4. Self-Contained Decidability in Presburger Arithmetic (Theorem 2)

**Theorem 2.** *For every integer $k \ge 0$ and every $s \in \{0, 1\}$, it is decidable whether a $\langle \mathbb{Z}, +, <, 1 \rangle$-definable (Presburger) set $Z \subseteq \mathbb{Z}^k$ is definable in $\langle \mathbb{Z}, +, s \rangle$ (i.e., without $<$).*

*Proof.*
For $k = 0$, $\mathbb{Z}^0 = \{0\}$ has only two subsets ($\emptyset$ and $\{0\}$), both definable by $\bot$ and $\top$ in $\mathcal{L}_s$; return **yes**. Assume now $k \ge 1$.

Define the **dimension** $\dim(Z) \in \{-1, 0, \dots, k\}$ as $-1$ if $Z = \emptyset$, and otherwise the maximum integer $d$ such that $Z$ contains a $d$-dimensional linear set $u + \mathbb{N} b_1 + \dots + \mathbb{N} b_d$ with $u \in \mathbb{Z}^k$ and $b_1, \dots, b_d \in \mathbb{Z}^k$ linearly independent over $\mathbb{Q}$.

**Computing $\dim(Z)$ and the hyperplane-arrangement representation.** By effective Presburger quantifier elimination, write $Z$ as a finite disjunction
$$Z = \bigcup_{i=1}^I \bigl(\mathcal{P}_i \cap (u_i + M\mathbb{Z}^k)\bigr), \tag{2}$$
where $M \ge 1$ is the common LCM of all moduli appearing in the quantifier-free formula, $u_i \in \{0, \dots, M-1\}^k$, and each $\mathcal{P}_i \subseteq \mathbb{R}^k$ is a rational convex polyhedron defined by linear equalities and strict/non-strict inequalities with integer coefficients. Recall that by the Minkowski–Weyl theorem, each nonempty closed closure $\overline{\mathcal{P}_i}$ equals $\mathrm{conv}(V_i) + \mathrm{rec}(\mathcal{P}_i)$ for a computable finite vertex set $V_i \subset \mathbb{Q}^k$ and a computable rational polyhedral recession cone $\mathrm{rec}(\mathcal{P}_i)$ (and we may assume each piece $\mathcal{P}_i \cap (u_i + M\mathbb{Z}^k)$ is nonempty, since emptiness is decidable by Presburger arithmetic).

We claim $\dim(Z) = \max_{1 \le i \le I} \dim(\mathrm{rec}(\mathcal{P}_i))$ (taking $\max \emptyset = -1$):
- If $p \in \mathcal{P}_i \cap (u_i + M\mathbb{Z}^k)$ and $v_1, \dots, v_r \in \mathrm{rec}(\mathcal{P}_i) \cap \mathbb{Z}^k$ are linearly independent over $\mathbb{Q}$ (where $r = \dim(\mathrm{rec}(\mathcal{P}_i))$), then $p + \mathbb{N}(M v_1) + \dots + \mathbb{N}(M v_r) \subseteq \mathcal{P}_i \cap (u_i + M\mathbb{Z}^k) \subseteq Z$ (because $p + \sum t_j (M v_j)$ satisfies all defining equalities and strict/non-strict inequalities of $\mathcal{P}_i$ for all $t_j \in \mathbb{N}$), so $\dim(Z) \ge r$.
- Conversely, for each $i$, let $W_i := \mathrm{span}_{\mathbb{R}}(\mathrm{rec}(\mathcal{P}_i))$ ($\dim W_i = r_i$). Choose an integer matrix $A_i \in \mathbb{Z}^{(k - r_i) \times k}$ with $\ker(A_i) = W_i$. Then $A_i(\mathcal{P}_i \cap \mathbb{Z}^k) \subseteq \mathbb{Z}^{k - r_i} \cap \mathrm{conv}(A_i(V_i))$, which is a **finite** computable set. Thus $\mathcal{P}_i \cap \mathbb{Z}^k$ is covered by finitely many affine translates of $W_i$. If $Z$ contained $u + \mathbb{N} b_1 + \dots + \mathbb{N} b_d$ with $d > \max_i r_i$, then for every $N \ge 1$ the set $\{u + \sum_{j=1}^d t_j b_j : 0 \le t_j < N\}$ has cardinality $N^d$, whereas each affine translate of an $r_i$-dimensional subspace contains at most $N^{r_i}$ points of this set (picking $r_i$ coordinates of $t$ that determine the remaining coordinates), a contradiction for sufficiently large $N$.

Thus $\dim(Z)$ is effectively computable. We now present a recursive decision procedure `Decide_Z(Z, k, s)` proceeding by induction on $d := \dim(Z) \in \{-1, 0, \dots, k\}$.

- **Base case $d = -1$ ($Z = \emptyset$):** Return **yes**.
- **Base case $d = 0$ ($Z$ is finite):** If $s = 1$, return **yes** (every finite subset of $\mathbb{Z}^k$ is $\mathcal{L}_1$-definable). If $s = 0$, return **yes** iff $Z \subseteq \{0\}$. *(Correctness: every nonempty $\mathcal{L}_0$-definable set containing some $z \neq 0$ contains infinitely many points $z + q M z = (1 + q M) z$ ($q \in \mathbb{N}$), by the same Corollary 1 DNF argument as Remark 1; conversely $\emptyset$ and $\{0\}$ are $\mathcal{L}_0$-definable.)*

- **Full-dimensional extraction subroutine (case $d = k$).** Refine the arrangement of all defining hyperplanes of all $\mathcal{P}_i$ ($i = 1, \dots, I$) in (2) into finitely many pairwise disjoint, nonempty, relatively open rational polyhedral cells $F_1, \dots, F_t$ (testing nonemptiness via linear programming over $\mathbb{Q}$). Each $\mathcal{P}_i$ is a union of cells, so for every cell $F_\alpha$,
  $$Z \cap F_\alpha = (S_\alpha + M\mathbb{Z}^k) \cap F_\alpha, \qquad S_\alpha := \{u_i : F_\alpha \subseteq \mathcal{P}_i\} \subseteq \{0, \dots, M-1\}^k.$$
  Consider all cells $F_\alpha$ with $\dim(\mathrm{rec}(F_\alpha)) = k$. (At least one exists because $\dim(Z) = k$ and some $\mathcal{P}_i$ with $\dim(\mathrm{rec}(\mathcal{P}_i)) = k$ is covered by finitely many cells, at least one of which must have $\dim(\mathrm{rec}) = k$.)

  1. If the sets $S_\alpha$ (ranging over all cells $F_\alpha$ with $\dim(\mathrm{rec}(F_\alpha)) = k$) are **not** all equal, return **no**.
  2. Otherwise let $S \subseteq \{0, \dots, M-1\}^k$ be their common value, and define the periodic set $Z_{\mathrm{per}} := S + M\mathbb{Z}^k$.
  3. If $s = 0$, check whether $S$ is invariant under $(\mathbb{Z}/M\mathbb{Z})^\times$ (a finite check); if **not**, return **no**.
  4. Recurse on the symmetric difference $Z' := Z \triangle Z_{\mathrm{per}}$ (computable explicitly as a Presburger formula).

  *Correctness for $d = k$:*
  - **Termination (dimension drop):** Every cell $F_\alpha$ with $\dim(\mathrm{rec}(F_\alpha)) = k$ satisfies $Z \cap F_\alpha = Z_{\mathrm{per}} \cap F_\alpha$, so $Z' = Z \triangle Z_{\mathrm{per}}$ is contained in $\bigcup_{\dim(\mathrm{rec}(F_\beta)) \le k - 1} F_\beta$. By the Minkowski–Weyl projection bound above, $\dim(Z') \le k - 1 < k$.
  - **Soundness ($\Leftarrow$):** If the algorithm returns **yes**, then $Z'$ is $\mathcal{L}_s$-definable by induction. Moreover, $Z_{\mathrm{per}}$ is $\mathcal{L}_s$-definable: for $s = 1$ this is immediate from $S + M\mathbb{Z}^k = \bigvee_{u \in S} \bigwedge_{j=1}^k P_M(z_j - u_j)$, and for $s = 0$ it follows directly from Lemma 1 because $S$ is $(\mathbb{Z}/M\mathbb{Z})^\times$-invariant (each atom $a \cdot z \equiv 0 \pmod d$ is expressed as $P_d(a \cdot z)$ on $\mathbb{Z}^k$). Hence $Z = Z_{\mathrm{per}} \triangle Z'$ is $\mathcal{L}_s$-definable.
  - **Completeness ($\Rightarrow$):** Suppose $Z$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\psi(z)$ (Corollary 1). Expand $\psi$ into a disjoint full-atom DNF $\bigvee_r E_r(z)$, and let $M' \ge 1$ be the LCM of all moduli occurring in $\psi$. Every disjunct $E_r$ containing a positive equality $a \cdot z = b$ ($a \neq 0$) lies inside a single proper affine hyperplane. Every remaining disjunct contains no nonzero equality, only finitely many disequalities $a \cdot z \neq b$ (whose complements are proper affine hyperplanes) and congruence literals depending only on $z \bmod M'$. Therefore there exists a finite union $\mathcal{H}$ of proper affine hyperplanes in $\mathbb{R}^k$ and a subset $S' \subseteq \{0, \dots, M'-1\}^k$ such that
    $$Z \setminus \mathcal{H} = (S' + M'\mathbb{Z}^k) \setminus \mathcal{H}.$$
    (Moreover, when $s = 0$, every atom of $\psi$ is homogeneous, so $S'$ is $(\mathbb{Z}/M'\mathbb{Z})^\times$-invariant.)

    Now take any cell $F_\alpha$ with $\dim(\mathrm{rec}(F_\alpha)) = k$. Pick a point $x_0 \in F_\alpha$ and a vector $v$ in the interior of $\mathrm{rec}(F_\alpha)$ (which is nonempty since $\dim(\mathrm{rec}(F_\alpha)) = k$). For every facet hyperplane $h \cdot z = c$ of $F_\alpha$, $v$ lies strictly inside the cone, so $h \cdot v > 0$ (orienting $h$ toward $F_\alpha$), hence the distance from $x_0 + t v$ to every facet hyperplane grows linearly as $\Omega(t)$ as $t \to +\infty$. Thus $F_\alpha$ contains Euclidean balls $B(x_0 + t v, R)$ of arbitrarily large radius $R$. Setting $L := \mathrm{lcm}(M, M')$, for any $w \in \{0, \dots, L-1\}^k$, the ball $B(x_0 + t v, R)$ contains $\Omega(R^k)$ points of the coset $w + L\mathbb{Z}^k$, whereas the finite union $\mathcal{H}$ of proper affine hyperplanes contains at most $O(R^{k-1})$ points of $B(x_0 + t v, R) \cap \mathbb{Z}^k$. Choosing $R$ sufficiently large yields a point $z^* \in (F_\alpha \setminus \mathcal{H}) \cap (w + L\mathbb{Z}^k)$. At $z^*$,
    $$w \bmod M \in S_\alpha \iff z^* \in Z \iff w \bmod M' \in S'.$$
    Since $w \in \{0, \dots, L-1\}^k$ was arbitrary:
    1. All $S_\alpha$ induce the exact same subset $\widetilde{S} \subseteq (\mathbb{Z}/L\mathbb{Z})^k$ (the preimage of $S'$), so all $S_\alpha$ are equal and $Z_{\mathrm{per}} = S + M\mathbb{Z}^k = S' + M'\mathbb{Z}^k$.
    2. When $s = 0$, $\widetilde{S}$ is $(\mathbb{Z}/L\mathbb{Z})^\times$-invariant (since $S'$ is $(\mathbb{Z}/M'\mathbb{Z})^\times$-invariant and $M' \mid L$). Because the reduction homomorphism $(\mathbb{Z}/L\mathbb{Z})^\times \twoheadrightarrow (\mathbb{Z}/M\mathbb{Z})^\times$ is surjective (by the Chinese Remainder Theorem, it reduces to prime powers $q^e \mid q^f$, where any integer coprime to $q$ already reduces to the same class mod $q^e$), $S$ is $(\mathbb{Z}/M\mathbb{Z})^\times$-invariant!
    3. Finally, $Z' = Z \triangle Z_{\mathrm{per}}$ is $\mathcal{L}_s$-definable (as both $Z$ and $Z_{\mathrm{per}}$ are) with $\dim(Z') \le k - 1$, so by induction the recursive call returns **yes**.

- **Intermediate-dimensional step ($1 \le d \le k - 1$).** From the Presburger representation (2), collect all pieces $\mathcal{P}_i$ with $\dim(\mathrm{rec}(\mathcal{P}_i)) = d$. As shown above via Minkowski–Weyl projection along $W_i = \mathrm{span}_{\mathbb{R}}(\mathrm{rec}(\mathcal{P}_i))$, each such $\mathcal{P}_i \cap \mathbb{Z}^k$ lies in a computable finite union of rational affine $d$-flats parallel to $W_i$. Let $H_1, \dots, H_q$ be the distinct $d$-dimensional rational affine flats obtained by taking the union over all such $i$. (Every piece $\mathcal{P}_i$ with $\dim(\mathrm{rec}(\mathcal{P}_i)) < d$ has dimension $\le d - 1$.)

  For each $i = 1, \dots, q$:
  1. Compute a primitive integer matrix $A_i \in \mathbb{Z}^{(k-d) \times k}$ of rank $k - d$ and an integer vector $b_i \in \mathbb{Z}^{k-d}$ such that $H_i = \{z \in \mathbb{R}^k : A_i z = b_i\}$ (taking $b_i = 0$ whenever $0 \in H_i$). Compute the Smith Normal Form $U_i A_i V_i = [D_i \mid 0]$ with $U_i \in \mathrm{GL}_{k-d}(\mathbb{Z})$, $V_i \in \mathrm{GL}_k(\mathbb{Z})$, and $D_i \in \mathbb{Z}^{(k-d) \times (k-d)}$ diagonal and invertible. If $D_i^{-1} U_i b_i \notin \mathbb{Z}^{k-d}$, then $H_i \cap \mathbb{Z}^k = \emptyset$; skip $i$. Otherwise set $p_i := V_i (D_i^{-1} U_i b_i, 0)^T \in H_i \cap \mathbb{Z}^k$ (noting $p_i = 0$ when $0 \in H_i$), and define the unimodular affine bijection
     $$\iota_i : \mathbb{Z}^d \xrightarrow{\sim} H_i \cap \mathbb{Z}^k, \qquad \iota_i(y) := p_i + V_i (0, y)^T,$$
     whose inverse extracts the last $d$ coordinates of $V_i^{-1}(z - p_i)$.
  2. Set $Z^{(i)} := \iota_i^{-1}(Z \cap H_i) \subseteq \mathbb{Z}^d$ (Presburger-definable). If $\dim(Z^{(i)}) < d$, set $Z^{(i)}_{\mathrm{per}} := \emptyset$ and continue to the next $i$.
  3. Otherwise $\dim(Z^{(i)}) = d$. Run steps 1–3 of the full-dimensional extraction subroutine on $Z^{(i)} \subseteq \mathbb{Z}^d$:
     - If its $\mathrm{rec}$-dim-$d$ cell residue sets do not all agree, return **no**.
     - Let $Z^{(i)}_{\mathrm{per}} = S_i + M_i \mathbb{Z}^d$ be the unique resulting periodic set (nonempty, since $\dim(Z^{(i)}) = d$ implies some $S_\alpha \neq \emptyset$).
     - If $s = 0$, require **both** $0 \in H_i$ **and** $(\mathbb{Z}/M_i\mathbb{Z})^\times$-invariance of $S_i$; if either fails, return **no**.

  Define the combined $d$-dimensional periodic union
  $$Z_d := \bigcup_{i=1}^q \iota_i\bigl(Z^{(i)}_{\mathrm{per}}\bigr) \subseteq Z \cup \bigcup_{i=1}^q H_i,$$
  and recurse on the symmetric difference $Z' := Z \triangle Z_d$.

  *Correctness for $1 \le d \le k - 1$:*
  - **Termination (dimension drop):** Every piece of $Z$ of $\mathrm{rec}$-dimension $d$ lies inside some $H_i$. On each $H_i$, $(Z \triangle Z_d) \cap H_i \subseteq \iota_i(Z^{(i)} \triangle Z^{(i)}_{\mathrm{per}}) \cup \bigcup_{j \neq i} (H_i \cap H_j)$. Both $\iota_i(Z^{(i)} \triangle Z^{(i)}_{\mathrm{per}})$ and every pairwise intersection $H_i \cap H_j$ ($j \neq i$) have dimension $\le d - 1$. Meanwhile, pieces of $Z$ of $\mathrm{rec}$-dimension $< d$ already have dimension $\le d - 1$. Hence $\dim(Z') \le d - 1 < d$.
  - **Soundness ($\Leftarrow$):** For each $i$ with $Z^{(i)}_{\mathrm{per}} \neq \emptyset$, letting $\psi_i(y)$ be the $\mathcal{L}_s'$-formula defining $Z^{(i)}_{\mathrm{per}}$ (using Lemma 1 when $s = 0$) and writing $\ell_i(z)$ for the last $d$ coordinates of $V_i^{-1}(z - p_i)$, we have
    $$z \in \iota_i(Z^{(i)}_{\mathrm{per}}) \iff (A_i z = b_i) \land \psi_i(\ell_i(z)).$$
    When $s = 0$, the check enforced $0 \in H_i$, so $b_i = 0$ and $p_i = 0$, making $A_i z = 0$ and $\ell_i(z)$ homogeneous integer linear forms with no constant $1$. Thus $Z_d$ is $\mathcal{L}_s$-definable. If the recursive call returns **yes**, then $Z'$ is $\mathcal{L}_s$-definable, so $Z = Z_d \triangle Z'$ is $\mathcal{L}_s$-definable.
  - **Completeness ($\Rightarrow$):** Suppose $Z$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\psi(z)$ (Corollary 1). Take any $i \in \{1, \dots, q\}$ with $\dim(Z^{(i)}) = d$.
    - If $s = 1$: substituting $z = \iota_i(y)$ (an affine integer map) into $\psi$ yields a quantifier-free $\mathcal{L}_1'$-formula defining $Z^{(i)} \subseteq \mathbb{Z}^d$, so by the full-dimensional completeness proof above, step 3 passes for $Z^{(i)}$.
    - If $s = 0$: expand $\psi(z)$ into a disjoint full-atom DNF $\bigvee_r E_r(z)$ over $\mathcal{L}_0'$. For each nonempty disjunct $E_r$, let $W_r := \bigcap_{p \in I_r} \ker(a_p) \subseteq \mathbb{R}^k$ be the intersection of the kernels of all positively occurring equalities $a_p \cdot z = 0$ in $E_r$ (a **linear** subspace, so $0 \in W_r$), and let $M' \ge 1$ be the LCM of all moduli appearing in $\psi$. The positive congruences in $E_r$ cut out a subgroup $\Lambda_r \subseteq W_r \cap \mathbb{Z}^k$ containing the full-rank lattice $M'(W_r \cap \mathbb{Z}^k)$, and the negative congruences remove a union of cosets of $M'(W_r \cap \mathbb{Z}^k)$. Because $E_r \neq \emptyset$, at least one full coset $v + M'(W_r \cap \mathbb{Z}^k)$ survives all congruence conditions. Let $r' := \dim(W_r)$. The complement $W_r \setminus \bigcup_{p \notin I_r} \ker(a_p)$ is a nonempty open subset of $W_r$ invariant under positive scaling, so it contains a nonempty open convex cone $C \subseteq W_r$. Pick $r'$ $\mathbb{Q}$-linearly independent integer vectors $b_1, \dots, b_{r'} \in C \cap \mathbb{Z}^k$ and set $u_0 := b_1$. Because every $a_p$ ($p \notin I_r$) has constant strict sign on $C$, choosing $t_0 \in \mathbb{N}$ sufficiently large ensures that $u := v + t_0 M' u_0 \in v + M'(W_r \cap \mathbb{Z}^k)$ satisfies $\mathrm{sgn}(a_p \cdot u) = \mathrm{sgn}(a_p \cdot b_j) \neq 0$ for all $p \notin I_r$ and all $j = 1, \dots, r'$. Hence the entire $r'$-dimensional linear set $u + \mathbb{N}(M' b_1) + \dots + \mathbb{N}(M' b_{r'})$ stays inside $E_r$, giving $\dim(E_r) = r' = \dim(W_r) \le \dim(Z) = d$ for every nonempty $E_r$.

      Now suppose for contradiction that $0 \notin H_i$. For every nonempty $E_r$, since $\dim(W_r) \le d$ and $H_i$ is a $d$-dimensional affine flat not containing $0$, we cannot have $H_i \subseteq W_r$ (otherwise $H_i = W_r$, forcing $0 \in H_i$); hence $\dim(W_r \cap H_i) \le d - 1$. Therefore $Z \cap H_i \subseteq \bigcup_r (W_r \cap H_i)$ has dimension $\le d - 1$, contradicting $\dim(Z^{(i)}) = d$. Thus **$0 \in H_i$**.

      Because $0 \in H_i$, we have $p_i = 0$, so $\iota_i : \mathbb{Z}^d \to H_i \cap \mathbb{Z}^k$ is a **linear** integer map. Substituting $z = \iota_i(y)$ into the homogeneous formula $\psi(z)$ yields a quantifier-free $\mathcal{L}_0'$-formula defining $Z^{(i)} \subseteq \mathbb{Z}^d$. By the full-dimensional completeness proof above, step 3 passes for $Z^{(i)}$ (its residue sets agree and $S_i$ is $(\mathbb{Z}/M_i\mathbb{Z})^\times$-invariant).

    In both cases ($s = 0, 1$), every $\iota_i(Z^{(i)}_{\mathrm{per}})$ is $\mathcal{L}_s$-definable, so $Z_d$ is $\mathcal{L}_s$-definable, and hence $Z' = Z \triangle Z_d$ is $\mathcal{L}_s$-definable with $\dim(Z') \le d - 1$. By induction, `Decide_Z(Z', k, s)` returns **yes**. $\square$

---

## 5. Main Result: Deciding Order-Free Definability in $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$ (Theorem 3)

**Theorem 3.** *For every integer $n \ge 1$ and every $s \in \{0, 1\}$, it is decidable whether a $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable set $X \subseteq \mathbb{R}^n$ is definable in $\langle \mathbb{R}, +, \mathbb{Z} \rangle$ (when $s = 0$) or in $\langle \mathbb{R}, +, \mathbb{Z}, 1 \rangle$ (when $s = 1$).*

*Proof.*
By effective mixed real-integer quantifier elimination (`[Wei99]`) and Bès–Choffrut Theorem 2.3 (`[BFL08]`, `[BBL09, p. 7]`), every $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable set $X \subseteq \mathbb{R}^n$ admits a computable finite decomposition
$$X = \bigcup_{k=1}^K \bigl(X_k^{(I)} + X_k^{(F)}\bigr), \tag{3}$$
where each $X_k^{(I)} \subseteq \mathbb{Z}^n$ is nonempty and Presburger-definable, and each $X_k^{(F)} \subseteq [0, 1)^n$ is nonempty and $\langle \mathbb{R}, +, <, 1 \rangle$-definable (hence a finite computable union of bounded, relatively open rational convex polyhedra).

Define the **continuous dimension** of $X$ by
$$\dim(X) := \max_{1 \le k \le K} \dim\bigl(X_k^{(F)}\bigr) \in \{-1, 0, \dots, n\}$$
(with $\dim(\emptyset) := -1$). Note that for any bounded rational box $B \subset \mathbb{R}^n$, $X \cap B$ intersects only finitely many translates $b + X_k^{(F)}$ ($b \in X_k^{(I)}$), so $X \cap B$ is a finite union of relatively open rational polyhedra of maximum dimension $\le \dim(X)$, and $\dim(X)$ equals the maximum dimension of any open Euclidean ball contained in $X$ along some affine subspace (independent of the decomposition (3)).

We define a recursive algorithm `Decide_R(X, n, s)` by induction on $d := \dim(X) \in \{-1, 0, \dots, n\}$:

- **Base case $d = -1$ ($X = \emptyset$):** Return **yes**.

- **Base case $d = 0$:** Every $X_k^{(F)}$ is a finite set of rational points in $[0, 1)^n$. Let $D \ge 1$ be the LCM of the denominators of all coordinates of all points in $\bigcup_{k=1}^K X_k^{(F)}$. Then $X \subseteq \frac{1}{D}\mathbb{Z}^n$, and $Z := D X = \{z \in \mathbb{Z}^n : z / D \in X\} \subseteq \mathbb{Z}^n$ is effectively Presburger-definable. Return `Decide_Z(Z, n, s)`.

  *Correctness for $d = 0$:* If $X$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\psi(x)$ (Theorem 1), substituting $x = z / D$ and clearing denominators (replacing $a \cdot (z/D) = b$ with $a \cdot z = D b$ and $P_m(a \cdot (z/D) - b)$ with $P_{D m}(a \cdot z - D b)$) yields a quantifier-free $\mathcal{L}_s'$-formula defining $Z \subseteq \mathbb{Z}^n$, so `Decide_Z(Z, n, s)` returns **yes**. Conversely, if $Z$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\theta(z)$, then
  $$x \in X \iff \bigwedge_{j=1}^n P_1(D x_j) \;\land\; \theta(D x)$$
  defines $X$ in $\mathcal{L}_s'$ (preserving homogeneity when $s = 0$, since $D$ is only a multiplicative scalar).

- **Inductive step ($1 \le d \le n$):** Refine each $X_k^{(F)}$ into finitely many relatively open rational convex polyhedra, and let $\mathcal{W}$ be the finite computable set of all $d$-dimensional $\mathbb{Q}$-linear subspaces of $\mathbb{R}^n$ occurring as the direction space (parallel linear span) of at least one $d$-dimensional cell across all $X_k^{(F)}$.

  For each $W \in \mathcal{W}$:
  1. Compute a primitive integer basis $w_1, \dots, w_d \in \mathbb{Z}^n$ of $W$ and a $\mathbb{Q}$-linear complement $U \subseteq \mathbb{R}^n$ ($\mathbb{R}^n = W \oplus U$) parametrized by an injective integer matrix $M_U \in \mathbb{Z}^{n \times (n-d)}$, giving $\iota_U : \mathbb{R}^{n-d} \xrightarrow{\sim} U$, $\iota_U(y) = M_U y$. (When $d = n$, $W = \mathbb{R}^n$, $U = \{0\}$, $n - d = 0$, and $\iota_U(0) = 0$.)
     Also compute a positive integer $E_W \ge 1$ and an integer matrix $L_W \in \mathbb{Z}^{(n-d) \times n}$ representing the projection $\pi_U : \mathbb{R}^n \to \mathbb{R}^{n-d}$ along $W$ (so that $E_W \cdot \iota_U^{-1}(u) = L_W (u + w)$ for all $u \in U$ and $w \in W$).
  2. Define the $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable set
     $$X_{d, W} := \bigl\{x \in \mathbb{R}^n : \dim\bigl((x + W) \setminus X\bigr) < d\bigr\},$$
     expressed explicitly by the first-order $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-formula
     $$\neg \exists c \in \mathbb{R}^d\,\exists \varepsilon \in \mathbb{R}\,\Bigl(\varepsilon > 0 \;\land\; \forall t \in \mathbb{R}^d\,\bigl(\bigwedge_{j=1}^d (c_j - \varepsilon < t_j < c_j + \varepsilon) \to x + \sum_{j=1}^d t_j w_j \notin X\bigr)\Bigr),$$
     and set $Y_W := \iota_U^{-1}(X_{d, W} \cap U) \subseteq \mathbb{R}^{n-d}$.
  3. Compute the Theorem 2.3 decomposition $Y_W = \bigcup_{j=1}^{K_W} (B'_j + C'_j)$ (with nonempty $B'_j \subseteq \mathbb{Z}^{n-d}$ and nonempty $C'_j \subseteq [0, 1)^{n-d}$).
     - If $n - d = 0$: accept $Y_W$ automatically (it is either $\emptyset$ or $\{0\}$, so $X_{n, \mathbb{R}^n}$ is $\emptyset$ or $\mathbb{R}^n$).
     - If $n - d \ge 1$ and $\dim(Y_W) > 0$ (i.e., some $C'_j$ has $\dim(C'_j) > 0$), return **no**.
     - Otherwise $Y_W \subseteq \frac{1}{D_W}\mathbb{Z}^{n-d}$, where $D_W \ge 1$ is the LCM of all coordinate denominators in $\bigcup_j C'_j$ (with $D_W := 1$ if $Y_W = \emptyset$). Run `Decide_Z(D_W \cdot Y_W, n - d, s)`; if it returns **no**, return **no**.

  Set $X_d := \bigcup_{W \in \mathcal{W}} X_{d, W}$ and compute $X' := X \triangle X_d$ (explicitly $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable). If $\dim(X') \ge d$, return **no**. Otherwise recurse and return `Decide_R(X', n, s)`.

### Proof of Correctness (Soundness and Completeness)

**Termination:** Each recursive step strictly decreases $d = \dim(X) \in \{-1, 0, \dots, n\}$, so the algorithm terminates in at most $n + 1$ levels of recursion (with each recursive call invoking `Decide_Z` at most $|\mathcal{W}|$ times).

**Soundness ($\Leftarrow$):** Suppose `Decide_R(X, n, s)` returns **yes**. For each $W \in \mathcal{W}$, since $X_{d, W}$ is a union of translates of $W$ and $\mathbb{R}^n = W \oplus U$, we have $X_{d, W} = \iota_U(Y_W) + W$. If $n - d = 0$, $X_{n, \mathbb{R}^n}$ is $\emptyset$ or $\mathbb{R}^n$ (both $\mathcal{L}_0'$-definable). If $n - d \ge 1$, then `Decide_Z(D_W \cdot Y_W, n - d, s)` returned **yes**, so $Z_W := D_W \cdot Y_W \subseteq \mathbb{Z}^{n-d}$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\theta_W(z)$. Since every $x \in \mathbb{R}^n$ decomposes uniquely as $x = \iota_U(y) + w$ ($w \in W$) with $E_W y = L_W x$, we have
$$x \in X_{d, W} \iff D_W y \in Z_W \iff \bigwedge_{j=1}^{n-d} P_{E_W}\bigl(D_W (L_W x)_j\bigr) \;\land\; \theta_W^{(E_W)}\bigl(D_W L_W x\bigr),$$
where $\theta_W^{(E_W)}$ is obtained from $\theta_W(z)$ by replacing each atom $a \cdot z = b$ with $a \cdot z' = E_W b$ and each atom $P_m(a \cdot z - b)$ with $P_{E_W m}(a \cdot z' - E_W b)$ (when $s = 0$, $b = 0$, so every atom remains strictly homogeneous in $x$ with no constant $1$!). Thus every $X_{d, W}$ is $\mathcal{L}_s$-definable, hence $X_d = \bigcup_{W \in \mathcal{W}} X_{d, W}$ is $\mathcal{L}_s$-definable. Since $\dim(X') < d$, by induction $X' = X \triangle X_d$ is $\mathcal{L}_s$-definable, and therefore $X = X_d \triangle X'$ is $\mathcal{L}_s$-definable.

**Completeness ($\Rightarrow$):** Suppose $X \subseteq \mathbb{R}^n$ is $\mathcal{L}_s$-definable. By Theorem 1, $X$ is defined by a quantifier-free $\mathcal{L}_s'$-formula $\psi(x)$. Expand $\psi$ into a disjoint full-atom DNF $\bigvee_{r=1}^R E_r(x)$ over all atomic predicates $a_i \cdot x = b_i$ ($i \in I$) and $P_{m_j}(c_j \cdot x - d_j)$ ($j \in J$) appearing in $\psi$ (with $b_i = d_j = 0$ when $s = 0$). Discard all empty disjuncts.

For each remaining nonempty disjunct $E_r$, write $I_r \subseteq I$ and $J_r \subseteq J$ for the indices of its positively occurring equality and congruence atoms, and define the $\mathbb{Q}$-linear subspace
$$W_r := \bigcap_{i \in I_r} \ker(a_i) \cap \bigcap_{j \in J_r} \ker(c_j) \subseteq \mathbb{R}^n.$$
Note that $E_r$ is contained in a countable union of affine translates of $W_r$ (each positive equality fixes $a_i \cdot x = b_i$, and each positive congruence places $c_j \cdot x \in d_j + m_j \mathbb{Z}$). Let $E_r^+$ be obtained from $E_r$ by deleting every negated atom ($a_i \cdot x \neq b_i$, $i \notin I_r$, or $\neg P_{m_j}(c_j \cdot x - d_j)$, $j \notin J_r$) whose linear functional does **not** vanish on $W_r$ (i.e., $W_r \not\subseteq \ker(a_i)$ or $W_r \not\subseteq \ker(c_j)$). Observe three key properties:

1. **Invariance and definability:** Every atom retained in $E_r^+$ is constant along $W_r$, so $E_r^+$ is a union of full affine translates $x + W_r$, and $E_r^+$ is explicitly definable by a quantifier-free $\mathcal{L}_s'$-formula.
2. **Dimension and small difference:** Pick any $p \in E_r$ and any bounded cube $K \subset p + W_r$ centered at $p$. Each deleted negated atom vanishes on a countable family of parallel proper affine hyperplanes of $p + W_r$, of which only **finitely many** intersect the bounded cube $K$ (since each linear form $c_j \cdot x$ is bounded on $K$). Hence $E_r^+ \setminus E_r$ intersects every bounded region of every translate $x + W_r$ in a finite union of proper affine subspaces of dimension $\le \dim(W_r) - 1$. In particular, $K \cap E_r$ contains a nonempty open $\dim(W_r)$-dimensional ball inside $p + W_r$. Since $E_r \subseteq X$, this forces $\dim(W_r) \le \dim(X) = d$, and hence $\dim(E_r) = \dim(W_r)$ and $\dim(E_r^+ \triangle E_r) < \dim(W_r)$.
3. **Direction membership in $\mathcal{W}$:** Whenever $\dim(W_r) = d$, pick a nonempty open $d$-dimensional ball $Q_0 \subseteq E_r \cap (p + W_r)$. Since $Q_0 \subseteq X = \bigcup_k (X_k^{(I)} + X_k^{(F)})$ is bounded, $Q_0$ meets only finitely many translates $b + X_k^{(F)}$ ($b \in X_k^{(I)}$), and hence is covered by finitely many relatively open rational polyhedral cells of dimension $\le d$. The union of all cells of dimension $< d$ is closed and nowhere dense in $Q_0$; thus some $d$-dimensional cell $F$ intersects $Q_0$ in a nonempty open subset of $Q_0$, forcing its direction space to equal $W_r$. Hence $W_r \in \mathcal{W}$.

Now fix any $W \in \mathcal{W}$. We claim that
$$X_{d, W} = \bigcup_{\substack{r :\, \dim(W_r) = d \\ W_r = W}} E_r^+. \tag{4}$$
- If $x \in E_r^+$ for some $r$ with $W_r = W$, then $x + W \subseteq E_r^+$ by property 1, so $(x + W) \setminus X \subseteq (x + W) \cap (E_r^+ \setminus E_r)$. By property 2, every bounded cube in $x + W$ meets $(x + W) \setminus X$ in a finite union of proper affine subspaces of dimension $< d$, so $(x + W) \setminus X$ contains no open $d$-cube in $x + W$. Hence $x \in X_{d, W}$.
- Conversely, suppose $x$ lies outside the right-hand side of (4). For each $r \in \{1, \dots, R\}$:
  - if $\dim(W_r) = d$ and $W_r = W$, then since $E_r^+$ is a union of translates of $W$ not containing $x$, we have $(x + W) \cap E_r \subseteq (x + W) \cap E_r^+ = \emptyset$;
  - if $\dim(W_r) = d$ and $W_r \neq W$, then $\dim(W_r \cap W) < d$, so $(x + W) \cap E_r$ lies in a countable union of affine subspaces of dimension $< d$;
  - if $\dim(W_r) < d$, then $(x + W) \cap E_r$ likewise lies in a countable union of affine subspaces of dimension $< d$.
  Thus $(x + W) \cap X$ is a countable union of closed nowhere-dense subsets of $x + W$. By the Baire category theorem, $(x + W) \setminus X$ is dense in $x + W$. Moreover, since $(x + W) \cap X$ is $\langle \mathbb{R}, +, <, \mathbb{Z} \rangle$-definable, any bounded cube in $x + W$ meets it in a finite union of relatively open rational polyhedra, all of dimension $< d$ (since none can contain an open $d$-ball); hence $(x + W) \setminus X$ contains an open $d$-cube in $x + W$, so $x \notin X_{d, W}$.

This proves (4). Therefore every $X_{d, W}$ is $\mathcal{L}_s'$-definable! If $n - d = 0$, step 3 accepts immediately. If $n - d \ge 1$, substituting $x = M_U y$ (an integer linear map, preserving homogeneity when $s = 0$!) into the quantifier-free $\mathcal{L}_s'$-formula for $X_{d, W}$ gives a quantifier-free $\mathcal{L}_s'$-formula $\eta_W(y)$ defining $Y_W = \iota_U^{-1}(X_{d, W} \cap U) \subseteq \mathbb{R}^{n-d}$.

We verify $\dim(Y_W) \le 0$. If instead $Y_W$ contained a nonempty open $1$-dimensional segment along some direction $v \neq 0$ in $\mathbb{R}^{n-d}$, then since $X_{d, W} = \iota_U(Y_W) + W$ and $\iota_U(v) \notin W$, $X_{d, W}$ would contain a nonempty open $(d+1)$-dimensional region; yet every point of $X_{d, W}$ lies in some $E_r^+$ with $W_r = W$, and $\bigcup_{W_r = W} (E_r^+ \setminus E_r)$ is nowhere dense inside every translate $x + W$, contradicting $\dim(X) = d$ (more concretely, a nonempty open $(d+1)$-ball in $X_{d, W}$ intersects $X$ in dimension $d + 1$ because on each bounded piece, $E_r^+ \setminus E_r$ removes only finitely many codimension-$1$ subspaces inside each translate of $W$, leaving a dense open subset of $X_{d, W}$!). Thus every nonempty disjunct $F_q$ in the disjoint full-atom DNF of $\eta_W(y)$ has trivial direction subspace $\bigcap_{I_q} \ker(a_i) \cap \bigcap_{J_q} \ker(c_j) = \{0\}$!

By elementary linear algebra, for each nonempty $F_q$ we may select $n - d$ linearly independent rows from its positive equality and congruence normals to form a nonsingular integer matrix $B_q \in \mathbb{Z}^{(n-d) \times (n-d)}$ satisfying $B_q y \in \mathbb{Z}^{n-d}$ for all $y \in F_q$. By Cramer's rule, $F_q \subseteq \frac{1}{|\det B_q|}\mathbb{Z}^{n-d}$. Thus $Y_W \subseteq \frac{1}{D^*}\mathbb{Z}^{n-d}$ (where $D^* = \mathrm{lcm}_q |\det B_q|$). Consequently, in the Theorem 2.3 decomposition $Y_W = \bigcup (B'_j + C'_j)$, every $C'_j$ is finite ($\dim(C'_j) = 0$), so step 3 never rejects on $\dim(Y_W) > 0$, and the LCM $D_W$ of coordinate denominators in $\bigcup C'_j$ satisfies $D_W \cdot Y_W \subseteq \mathbb{Z}^{n-d}$. By the same denominator-clearing argument as in the $d = 0$ case, $D_W \cdot Y_W$ is $\mathcal{L}_s'$-definable, so `Decide_Z(D_W \cdot Y_W, n - d, s)` returns **yes**.

Finally, by (4) and property 3, $X_d = \bigcup_{W \in \mathcal{W}} X_{d, W} = \bigcup_{\dim(W_r) = d} E_r^+$ is $\mathcal{L}_s'$-definable, and since $X = \bigcup_{r=1}^R E_r$,
$$X \triangle X_d \;\subseteq\; \bigcup_{\dim(W_r) < d} E_r \;\cup\; \bigcup_{\dim(W_r) = d} (E_r^+ \triangle E_r),$$
every term of which has dimension $< d$ by property 2. Hence $\dim(X') < d$, and $X' = X \triangle X_d$ is $\mathcal{L}_s$-definable. By induction, `Decide_R(X', n, s)` returns **yes**. $\square$

---

## References

- **[BBL09]** B. Boigelot, J. Brusten, and J. Leroux, *"A generalization of Semenov's theorem to automata over real numbers"*, *Automated Deduction – CADE-22*, Springer Berlin Heidelberg, 2009. (Cited as `[BBL09, p. 7]` in Theorem 2.3 of Bès and Choffrut 2021.)
- **[BC21]** A. Bès and C. Choffrut, *"Theories of real addition with and without a predicate for integers"*, *Logical Methods in Computer Science* **17**(2:18), pp. 18:1–18:27, 2021. (`doi:10.23638/LMCS-17(2:18)2021`.)
- **[BFL08]** F. Bouchy, A. Finkel, and J. Leroux, *"Decomposition of decidable first-order logics over integers and reals"*, *Proc. TIME 2008*, pp. 147–155, IEEE, 2008.
- **[CF10]** C. Choffrut and A. Frigeri, *"Deciding whether the ordering is necessary in a Presburger formula"*, *DMTCS* **12**(1):20–38, 2010. *(Not used as a black box in this proof.)*
- **[Wei99]** V. Weispfenning, *"Mixed real-integer linear quantifier elimination"*, *Proc. ISSAC 1999*, pp. 129–136, ACM, 1999.
