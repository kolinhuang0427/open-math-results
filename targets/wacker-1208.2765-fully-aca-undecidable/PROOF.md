# Proof: Undecidability and $\Sigma_1^0$-Completeness of Phase Space Invertibility for Higher-Dimensional Fully Asynchronous and Non-Empty Purely Asynchronous CAs

Target source: Simon Wacker and Thomas Worsch, *Phase Space Invertible Asynchronous Cellular Automata*, EPTCS 90 (2012), pp. 236–254 (`arXiv:1208.2765`, `doi:10.4204/EPTCS.90.19`; journal version *Fundamenta Informaticae* 126(2–3), 2013, `doi:10.3233/FI-2013-876`), Section 6 (`paper-23.tex:1562–1567`).

## 1. Definitions and Notation

We follow `paper-23.tex:118–259, 390–549` verbatim. Fix any dimension $d \in \mathbb{N}$ with $d \ge 2$, and set $R = \mathbb{Z}^d$. For a finite state set $Q$ and a finite neighborhood $N \subseteq \mathbb{Z}^d$, the set of global configurations is $Q^R$, and for $c \in Q^R$ and $i \in R$, the observed local configuration is $c_{i+N} : N \to Q$, $n \mapsto c(i+n)$. Given a local transition function $\delta : Q^N \to Q$ and any active set $A \subseteq R$, define $\Delta_A : Q^R \to Q^R$ by
$$
\Delta_A(c)(i) = \begin{cases}
\delta(c_{i+N}) & \text{if } i \in A, \\
c(i) & \text{if } i \notin A.
\end{cases}
$$
We consider the three global transition relations (viewed equivalently as functions $Q^R \to 2^{Q^R}$):
- **Purely asynchronous:** $\Delta = \bigcup_{A \subseteq R} \Delta_A$;
- **Non-empty purely asynchronous:** $\Delta_+ = \bigcup_{\emptyset \neq A \subseteq R} \Delta_A$;
- **Fully asynchronous:** $\Delta_1 = \bigcup_{a \in R} \Delta_{\{a\}}$.

For another CA $G = (R, M, Q, \gamma)$ with the same lattice $R$ and state set $Q$ (and any finite neighborhood $M \subseteq R$), we write $\Gamma_A, \Gamma, \Gamma_+, \Gamma_1$ for its corresponding maps/relations. For $* \in \{\text{blank}, +, 1\}$, $C = (R, N, Q, \delta)$ is *phase space invertible* under $\Delta_*$ if there exists $G = (R, M, Q, \gamma)$ such that for all $c, c' \in Q^R$,
$$
c' \in \Delta_*(c) \iff c \in \Gamma_*(c').
$$
Recall $D_{c,c'} = \{ i \in R \mid c(i) \neq c'(i) \}$. For $j \in R$, the translation $\tau_j : Q^R \to Q^R$ is defined by $\tau_j(c)(i) = c(i+j)$, and satisfies $\tau_j \circ \Delta_A = \Delta_{A - j} \circ \tau_j$ (`paper-23.tex:1008–1014`).

## 2. Reduction from the Domino Problem

A finite set of **Wang tiles** is a finite set $\mathcal{T}$ of $4$-tuples $\tau = (N(\tau), E(\tau), S(\tau), W(\tau)) \in \mathcal{K}^4$ over a finite color set $\mathcal{K}$. A *valid tiling* of $\mathbb{Z}^2$ by $\mathcal{T}$ is a function $t : \mathbb{Z}^2 \to \mathcal{T}$ such that for all $(x, y) \in \mathbb{Z}^2$,
$$
E(t(x, y)) = W(t(x+1, y)) \qquad \text{and} \qquad N(t(x, y)) = S(t(x, y+1)).
$$
By Berger (1966) and Robinson (1971), the Domino Problem — deciding whether a given finite nonempty set $\mathcal{T}$ of Wang tiles admits a valid tiling of $\mathbb{Z}^2$ — is $\Pi_1^0$-complete (hence undecidable). Equivalently, its complement **non-tiling** (whether $\mathcal{T}$ admits *no* valid tiling of $\mathbb{Z}^2$) is **$\Sigma_1^0$-complete**. (Restricting instances to nonempty $\mathcal{T}$ does not alter complexity, since $\mathcal{T} = \emptyset$ trivially admits no tiling.)

Fix $d \ge 2$, let $e_1 = (1, 0, \dots, 0)$ and $e_2 = (0, 1, 0, \dots, 0)$ in $\mathbb{Z}^d$, and set
$$
N = \{0, e_1, e_2\} \subseteq \mathbb{Z}^d.
$$
Given any finite nonempty Wang tile set $\mathcal{T}$, define the finite state set
$$
Q = \mathcal{T} \times \{0, 1\}
$$
(so $|Q| = 2|\mathcal{T}| \ge 2$). Write $\pi_1(\tau, b) = \tau$ and $\pi_2(\tau, b) = b$. For a local configuration $\ell \in Q^N$ with $\ell(0) = (\tau, b)$, $\ell(e_1) = (\tau_E, b_E)$, and $\ell(e_2) = (\tau_N, b_N)$, define the tiling-validity predicate
$$
\mathrm{valid}(\ell) \;:\!\iff\; E(\tau) = W(\tau_E) \;\land\; N(\tau) = S(\tau_N).
$$
Note that $\mathrm{valid}(\ell)$ depends only on the tile coordinates $\pi_1 \circ \ell$ and ignores all bit coordinates $b, b_E, b_N$.

Define two local transition functions $\delta, \gamma : Q^N \to Q$ by
$$
\delta(\ell) = \begin{cases}
(\tau, 1) & \text{if } \mathrm{valid}(\ell), \\
(\tau, b) & \text{if } \neg\mathrm{valid}(\ell),
\end{cases}
\qquad
\gamma(\ell) = \begin{cases}
(\tau, 0) & \text{if } \mathrm{valid}(\ell), \\
(\tau, b) & \text{if } \neg\mathrm{valid}(\ell),
\end{cases}
$$
and let $C_{\mathcal{T}} = (\mathbb{Z}^d, N, Q, \delta)$ and $G_{\mathcal{T}} = (\mathbb{Z}^d, N, Q, \gamma)$. The description size of $C_{\mathcal{T}}$ is $|Q^N| = 8|\mathcal{T}|^3$ entries, so the map $\mathcal{T} \mapsto C_{\mathcal{T}}$ is computable (in fact, polynomial-time).

> *Remark on symmetric neighborhoods.* Adding dummy neighbors (for instance, extending $N$ to the von Neumann neighborhood $\{0, \pm e_1, \dots, \pm e_d\}$ or Moore neighborhood $\{-1, 0, 1\}^d$) leaves every global map $\Delta_A$ and $\Gamma_A$ unchanged. Hence Theorems 1 and 2 hold equally if instances are restricted to von Neumann or Moore neighborhoods.

## 3. Core Equivalence Lemma

**Lemma 1 (Exact Pairing on Distinct Configurations).**
For every pair of global configurations $c, c' \in Q^{\mathbb{Z}^d}$ with $B := D_{c,c'} \neq \emptyset$ (finite or infinite),
$$
c' = \Delta_B(c) \iff c = \Gamma_B(c').
$$

*Proof.* Observe first that $\pi_1(\delta(\ell)) = \pi_1(\ell(0))$ and $\pi_1(\gamma(\ell)) = \pi_1(\ell(0))$ for every $\ell \in Q^N$.

($\Rightarrow$) Assume $c' = \Delta_B(c)$. For every $i \notin B$, $c'(i) = c(i)$, so $\pi_1(c'(i)) = \pi_1(c(i))$. For every $i \in B$, we have $c'(i) = \delta(c_{i+N}) \neq c(i)$. By definition of $\delta$, this occurs only when $\mathrm{valid}(c_{i+N})$ holds, $c(i) = (\tau_i, 0)$, and $c'(i) = (\tau_i, 1)$ for $\tau_i = \pi_1(c(i))$; in particular, $\pi_1(c'(i)) = \pi_1(c(i))$ holds for $i \in B$ as well. Thus $\pi_1 \circ c' = \pi_1 \circ c$ everywhere on $\mathbb{Z}^d$. Because $\mathrm{valid}$ depends only on $\pi_1$, every $i \in B$ satisfies $\mathrm{valid}(c'_{i+N})$ as well, so $\gamma(c'_{i+N}) = (\tau_i, 0) = c(i)$. For $i \notin B$, $\Gamma_B(c')(i) = c'(i) = c(i)$. Hence $c = \Gamma_B(c')$.

($\Leftarrow$) Symmetrically, assume $c = \Gamma_B(c')$. Then for every $i \in B$, $c(i) = \gamma(c'_{i+N}) \neq c'(i)$ forces $\mathrm{valid}(c'_{i+N})$, $c'(i) = (\tau_i, 1)$, and $c(i) = (\tau_i, 0)$ for $\tau_i = \pi_1(c'(i))$, while for every $i \notin B$, $c(i) = c'(i)$. Thus $\pi_1 \circ c = \pi_1 \circ c'$ everywhere, so every $i \in B$ satisfies $\mathrm{valid}(c_{i+N})$ and hence $\delta(c_{i+N}) = (\tau_i, 1) = c'(i)$, while $\Delta_B(c)(i) = c(i) = c'(i)$ for $i \notin B$. Therefore $c' = \Delta_B(c)$. $\square$

*(Why a toggle $b \mapsto 1 - b$ fails: replacing $(\tau, 1)$ and $(\tau, 0)$ by $(\tau, 1 - b)$ makes $C_{\mathcal{T}}$ self-inverse on every configuration, even when $\mathcal{T}$ tiles $\mathbb{Z}^2$. Setting $\delta$ to force $1$ and $\gamma$ to force $0$ breaks the self-loop on valid tilings and creates an empty $\Delta_+$-preimage, as shown next.)*

**Lemma 2 (Exact Equivalence with Non-Tiling).**
Let $d \ge 2$ and let $\mathcal{T}$ be a finite nonempty set of Wang tiles. The following are equivalent:
1. $\mathcal{T}$ does **not** admit a valid tiling of $\mathbb{Z}^2$.
2. $C_{\mathcal{T}}$ is phase space invertible as a **fully asynchronous** CA ($\Delta_1$), with inverse $G_{\mathcal{T}}$.
3. $C_{\mathcal{T}}$ is phase space invertible as a **non-empty purely asynchronous** CA ($\Delta_+$), with inverse $G_{\mathcal{T}}$.
4. $C_{\mathcal{T}}$ is phase space invertible under $\Delta_1$ (by any inverse).
5. $C_{\mathcal{T}}$ is phase space invertible under $\Delta_+$ (by any inverse).

*Proof.*
- **(1) $\Rightarrow$ (2) and (1) $\Rightarrow$ (3):** Assume $\mathcal{T}$ does not tile $\mathbb{Z}^2$. Let $c, c' \in Q^{\mathbb{Z}^d}$ be arbitrary configurations.
  - *Case $c' \neq c$:* Set $B = D_{c,c'} \neq \emptyset$. For any nonempty active set $A \subseteq \mathbb{Z}^d$, we have $c' = \Delta_A(c) \iff c' = \Delta_B(c)$ (because $c'(i) \neq c(i)$ forces $i \in A$, and for $i \in A \setminus B$ we have $\Delta_A(c)(i) = c'(i) = c(i)$), and symmetrically $c = \Gamma_A(c') \iff c = \Gamma_B(c')$.
    - For $\Delta_+$: by Lemma 1, $c' \in \Delta_+(c) \iff c' = \Delta_B(c) \iff c = \Gamma_B(c') \iff c \in \Gamma_+(c')$.
    - For $\Delta_1$: if $|B| \ge 2$, then $c' \notin \Delta_1(c)$ and $c \notin \Gamma_1(c')$; if $B = \{a\}$, then by Lemma 1, $c' \in \Delta_1(c) \iff c' = \Delta_{\{a\}}(c) \iff c = \Gamma_{\{a\}}(c') \iff c \in \Gamma_1(c')$.
  - *Case $c' = c$:* Define $t : \mathbb{Z}^2 \to \mathcal{T}$ by $t(x_1, x_2) = \pi_1(c(x_1, x_2, 0, \dots, 0))$. Because $\mathcal{T}$ does not tile $\mathbb{Z}^2$, there exists $(x_1, x_2) \in \mathbb{Z}^2$ such that either $E(t(x_1, x_2)) \neq W(t(x_1+1, x_2))$ or $N(t(x_1, x_2)) \neq S(t(x_1, x_2+1))$. Let $a = (x_1, x_2, 0, \dots, 0) \in \mathbb{Z}^d$. Then $a + e_1 = (x_1+1, x_2, 0, \dots, 0)$ and $a + e_2 = (x_1, x_2+1, 0, \dots, 0)$, so $\neg\mathrm{valid}(c_{a+N})$. By definition of $\delta$ and $\gamma$, $\delta(c_{a+N}) = c(a) = \gamma(c_{a+N})$, hence $c = \Delta_{\{a\}}(c) = \Gamma_{\{a\}}(c)$. Thus $c \in \Delta_1(c) \subseteq \Delta_+(c)$ and $c \in \Gamma_1(c) \subseteq \Gamma_+(c)$, so both equivalences hold for $c' = c$.

  Therefore $G_{\mathcal{T}}$ is an exact inverse of $C_{\mathcal{T}}$ under both $\Delta_1$ and $\Delta_+$.

- **(2) $\Rightarrow$ (4) and (3) $\Rightarrow$ (5):** Immediate.

- **(4) $\Rightarrow$ (1) and (5) $\Rightarrow$ (1) (contrapositive):** Suppose $\mathcal{T}$ admits a valid tiling $t : \mathbb{Z}^2 \to \mathcal{T}$. Define $c_0 \in Q^{\mathbb{Z}^d}$ by
  $$
  c_0(x_1, x_2, x_3, \dots, x_d) = (t(x_1, x_2), 0).
  $$
  Because $t$ is a valid tiling of $\mathbb{Z}^2$, every cell $i = (x_1, \dots, x_d) \in \mathbb{Z}^d$ satisfies $\mathrm{valid}((c_0)_{i+N})$, and hence
  $$
  \delta((c_0)_{i+N}) = (t(x_1, x_2), 1) \neq (t(x_1, x_2), 0) = c_0(i).
  $$
  We claim that there is **no** configuration $y \in Q^{\mathbb{Z}^d}$ with $c_0 \in \Delta_+(y)$ (and hence none with $c_0 \in \Delta_1(y)$, since $\Delta_1 \subseteq \Delta_+$). Suppose for contradiction that $\Delta_A(y) = c_0$ for some $y \in Q^{\mathbb{Z}^d}$ and some nonempty set $A \subseteq \mathbb{Z}^d$.
  - For every $i \notin A$: $y(i) = \Delta_A(y)(i) = c_0(i)$.
  - For every $i \in A$: $\delta(y_{i+N}) = \Delta_A(y)(i) = c_0(i) = (t(i_1, i_2), 0)$. By definition of $\delta$, the output $\delta(\ell)$ has bit coordinate $0$ only when $\neg\mathrm{valid}(\ell)$ and $\ell(0)$ already has bit coordinate $0$, in which case $\delta(\ell) = \ell(0)$. Hence $y(i) = \delta(y_{i+N}) = c_0(i)$.

  Thus $y = c_0$. Because $A \neq \emptyset$, choose any $a \in A$; then $\Delta_A(y)(a) = \delta((c_0)_{a+N}) = (t(a_1, a_2), 1) \neq c_0(a)$, contradicting $\Delta_A(y) = c_0$.

  Now let $G = (\mathbb{Z}^d, M, Q, \gamma')$ be **any** CA with any finite neighborhood $M \subseteq \mathbb{Z}^d$ (including $M = \emptyset$) and any local rule $\gamma' : Q^M \to Q$. Consider $y' := \Gamma'_{\{0\}}(c_0) \in Q^{\mathbb{Z}^d}$. Since $\{0\}$ is a singleton (hence nonempty), we have $y' \in \Gamma'_1(c_0) \subseteq \Gamma'_+(c_0)$. Yet $c_0 \notin \Delta_+(y')$ and $c_0 \notin \Delta_1(y')$ (even if $y' = c_0$). Thus $G$ cannot be an inverse of $C_{\mathcal{T}}$ under either $\Delta_1$ or $\Delta_+$. $\square$

## 4. $\Sigma_1^0$-Completeness

### Theorem 1 (Fully Asynchronous CAs, $\Delta_1$)
For every fixed dimension $d \ge 2$, phase space invertibility of $d$-dimensional fully asynchronous CAs is **$\Sigma_1^0$-complete** (in particular, undecidable).

*Proof.*
- **Hardness:** By Lemma 2, $\mathcal{T} \mapsto C_{\mathcal{T}}$ is a computable many-one reduction from non-tiling ($\Sigma_1^0$-complete by Berger 1966 / Robinson 1971) to $\Delta_1$-invertibility.
- **Membership in $\Sigma_1^0$:** Let $C = (\mathbb{Z}^d, N, Q, \delta)$ be any $d$-dimensional CA. By the inverse-neighborhood corollary (`paper-23.tex:990–994`), $C$ is $\Delta_1$-invertible if and only if there exists one of the finitely many local transition functions $\gamma : Q^N \to Q$ such that $G = (\mathbb{Z}^d, N, Q, \gamma)$ is a $\Delta_1$-inverse of $C$.

  By Lemma~\ref{lem:fully-inversion-characterized} (`paper-23.tex:494–506`) and translation invariance (`paper-23.tex:1008–1014`), $C$ and $G$ are $\Delta_1$-inverses if and only if both of the following hold:
  - **(C1 — finite/decidable):** For all $c, c' \in Q^{\mathbb{Z}^d}$ with $D_{c,c'} = \{0\}$, $c' = \Delta_{\{0\}}(c) \iff c = \Gamma_{\{0\}}(c')$. Since $c$ and $c'$ agree on $\mathbb{Z}^d \setminus \{0\}$, this depends only on the finite tuple $(\ell, q, q') \in Q^N \times Q \times Q$ with $q \neq q'$ (requiring $q = \ell(0)$ if $0 \in N$), where $\ell' \in Q^N$ agrees with $\ell$ on $N \setminus \{0\}$ and has $\ell'(0) = q'$ if $0 \in N$: check $q' = \delta(\ell) \iff q = \gamma(\ell')$. There are finitely many such tuples, so (C1) is decidable.
  - **(C2 — SFT emptiness):** For all $c \in Q^{\mathbb{Z}^d}$,
    $$
    (\exists a \in \mathbb{Z}^d,\, \delta(c_{a+N}) = c(a)) \iff (\exists a' \in \mathbb{Z}^d,\, \gamma(c_{a'+N}) = c(a')).
    $$
    Define the two closed shift-invariant-except-at-$0$ sets (intersections of SFTs with a cylinder at $0$):
    $$
    X_{\delta,\neg\gamma} = \{c \in Q^{\mathbb{Z}^d} \mid \gamma(c_{0+N}) = c(0) \;\land\; \forall j \in \mathbb{Z}^d,\, \delta(c_{j+N}) \neq c(j)\},
    $$
    $$
    X_{\gamma,\neg\delta} = \{c \in Q^{\mathbb{Z}^d} \mid \delta(c_{0+N}) = c(0) \;\land\; \forall j \in \mathbb{Z}^d,\, \gamma(c_{j+N}) \neq c(j)\}.
    $$
    We verify that (C2) holds if and only if $X_{\delta,\neg\gamma} = \emptyset$ and $X_{\gamma,\neg\delta} = \emptyset$: if $c$ violates ($\Leftarrow$) with witness $a' \in \mathbb{Z}^d$ ($\gamma(c_{a'+N}) = c(a')$ and $\forall a,\, \delta(c_{a+N}) \neq c(a)$), then $\tilde{c} := \tau_{a'}(c)$ satisfies $\gamma(\tilde{c}_{0+N}) = \gamma(c_{a'+N}) = c(a') = \tilde{c}(0)$ and $\delta(\tilde{c}_{j+N}) = \delta(c_{j+a'+N}) \neq c(j+a') = \tilde{c}(j)$ for all $j \in \mathbb{Z}^d$, so $\tilde{c} \in X_{\delta,\neg\gamma}$; conversely, any $\tilde{c} \in X_{\delta,\neg\gamma}$ violates ($\Leftarrow$) with $a' = 0$. The case of ($\Rightarrow$) and $X_{\gamma,\neg\delta}$ is symmetric.

  Let $m = \max(\{0\} \cup \{\|n\|_\infty : n \in N\})$ and $B_r = \{-r, \dots, r\}^d$ for $r \in \mathbb{Z}_{\ge 0}$. Call a finite pattern $p : B_{r+m} \to Q$ *$r$-admissible for $X_{\delta,\neg\gamma}$* if $\gamma(p_{0+N}) = p(0)$ and $\delta(p_{j+N}) \neq p(j)$ for every $j \in B_r$ (well-defined because $j + N \subseteq B_{r+m}$). Similarly define $r$-admissibility for $X_{\gamma,\neg\delta}$.

  By compactness of the product space $Q^{\mathbb{Z}^d}$ (finite discrete $Q$, countable index set $\mathbb{Z}^d$), $X_{\delta,\neg\gamma} = \emptyset$ if and only if there exists $r_1 \in \mathbb{Z}_{\ge 0}$ admitting no $r_1$-admissible pattern for $X_{\delta,\neg\gamma}$. Indeed, any $c \in X_{\delta,\neg\gamma}$ restricts to an $r$-admissible pattern for every $r \ge 0$; conversely, if an $r$-admissible pattern $p^{(r)}$ exists for every $r \ge 0$, extend each arbitrarily to $c^{(r)} \in Q^{\mathbb{Z}^d}$ and extract a pointwise-convergent subsequence with limit $c \in Q^{\mathbb{Z}^d}$, which satisfies $\gamma(c_{0+N}) = c(0)$ and $\delta(c_{j+N}) \neq c(j)$ for every $j \in \mathbb{Z}^d$ (taking $r \ge \|j\|_\infty$). The same characterization holds for $X_{\gamma,\neg\delta}$ with radius $r_2$.

  Therefore, $C$ is $\Delta_1$-invertible if and only if
  $$
  \exists \gamma \in Q^{Q^N}\; \exists r_1, r_2 \in \mathbb{Z}_{\ge 0}:\;
  \text{(C1) holds for } (C, G_\gamma)
  \;\land\; (\text{no } r_1\text{-adm. pattern for } X_{\delta,\neg\gamma})
  \;\land\; (\text{no } r_2\text{-adm. pattern for } X_{\gamma,\neg\delta}).
  $$
  The outer quantifier over $\gamma$ is finite and the inner predicate is decidable (testing finitely many patterns on $B_{r_1+m}$ and $B_{r_2+m}$), so $\Delta_1$-invertibility is in $\Sigma_1^0$. $\square$

### Theorem 2 (Non-Empty Purely Asynchronous CAs, $\Delta_+$)
For every fixed dimension $d \ge 2$, phase space invertibility of $d$-dimensional purely asynchronous CAs restricted to non-empty active sets ($\Delta_+$) is **$\Sigma_1^0$-complete** (in particular, undecidable).

*Proof.*
- **Hardness:** Immediate from Lemma 2 via the exact same reduction $\mathcal{T} \mapsto C_{\mathcal{T}}$.
- **Membership in $\Sigma_1^0$:** First we check that the inverse-neighborhood corollary (`paper-23.tex:990–994`) also holds for $\Delta_+$, without invoking the empty active set $\emptyset$. Suppose $C = (\mathbb{Z}^d, N, Q, \delta)$ and $G = (\mathbb{Z}^d, M, Q, \gamma)$ are $\Delta_+$-inverses with minimal neighborhoods, and suppose for contradiction that $N \neq M$, WLOG $\mathring{n} \in N \setminus M$. Construct $\hat{c}, \check{c}, \hat{d} = \Delta_{\{0\}}(\hat{c}), \check{d} = \Delta_{\{0\}}(\check{c})$ exactly as in `paper-23.tex:826–847`, so $\hat{d}_0 \neq \check{d}_0$, $\hat{d}_{\mathring{n}} \neq \check{d}_{\mathring{n}}$, $\hat{d}$ and $\check{d}$ agree outside $\{0, \mathring{n}\}$, and $D_{\hat{c},\hat{d}}, D_{\check{c},\check{d}} \subseteq \{0\}$. Notice that whenever $D_{x,y} = \{0\}$, we have $y \in \Delta_+(x) \iff y = \Delta_{\{0\}}(x)$ and $x \in \Gamma_+(y) \iff x = \Gamma_{\{0\}}(y)$ (any nonempty $A$ mapping $x \mapsto y$ must contain $0$ and leave every cell in $A \setminus \{0\}$ unchanged).
  - *Case 1 ($\mathring{n} \neq 0$):* Then $\hat{c}_0 = \check{c}_0$; WLOG $\hat{d}_0 \neq \hat{c}_0$. Thus $D_{\hat{c},\hat{d}} = \{0\}$, forcing $\hat{c} = \Gamma_{\{0\}}(\hat{d})$ and $\gamma(\hat{d}_{0+M}) = \hat{c}_0 = \check{c}_0$. Defining $\mathring{d}$ with $\mathring{d}_0 = \hat{d}_0$ and $\mathring{d}|_{R\setminus\{0\}} = \check{d}|_{R\setminus\{0\}}$, we have $\mathring{d}_{0+M} = \hat{d}_{0+M}$ (since $\mathring{n} \notin M$), so $\check{c} = \Gamma_{\{0\}}(\mathring{d}) \in \Gamma_+(\mathring{d})$. Since $D_{\check{c},\mathring{d}} = \{0\}$, $\Delta_+$-invertibility forces $\mathring{d} = \Delta_{\{0\}}(\check{c}) = \check{d}$, contradicting $\hat{d}_0 \neq \check{d}_0$.
  - *Case 2.1 ($\mathring{n} = 0$, and $\hat{c}_0 \neq \hat{d}_0$ or $\check{c}_0 \neq \check{d}_0$):* WLOG $\hat{c}_0 \neq \hat{d}_0$. Then $\hat{c} = \Gamma_{\{0\}}(\hat{d})$, and since $0 \notin M$, $\hat{d}_{0+M} = \check{d}_{0+M}$, so $\Gamma_{\{0\}}(\check{d}) = \hat{c}$. If $\check{c}_0 \neq \check{d}_0$, then $D_{\check{c},\check{d}} = \{0\}$ and $\check{d} \in \Delta_+(\check{c})$ would force $\check{c} = \Gamma_{\{0\}}(\check{d}) = \hat{c}$, contradicting $\check{c}_0 \neq \hat{c}_0$. Hence $\check{c}_0 = \check{d}_0$, so $\check{d} = \check{c}$ and $\hat{c} = \Gamma_{\{0\}}(\check{c}) \in \Gamma_+(\check{c})$. Since $D_{\hat{c},\check{c}} = \{0\}$, this forces $\check{c} = \Delta_{\{0\}}(\hat{c}) = \hat{d}$, contradicting $\hat{d}_0 \neq \check{d}_0$ (as $\check{d}_0 = \check{c}_0$).
  - *Case 2.2 ($\mathring{n} = 0$, $\hat{c}_0 = \hat{d}_0$ and $\check{c}_0 = \check{d}_0$):* Then $\hat{d} = \hat{c}$ and $\check{d} = \check{c}$. Since $0 \notin M$, $\hat{c}_{0+M} = \check{c}_{0+M}$, so $b := \Gamma_{\{0\}}(\hat{c}) = \Gamma_{\{0\}}(\check{c}) \in \Gamma_+(\hat{c}) \cap \Gamma_+(\check{c})$. Since $\hat{c}_0 \neq \check{c}_0$, WLOG $b_0 \neq \hat{c}_0$; then $D_{b,\hat{c}} = \{0\}$ forces $\hat{c} = \Delta_{\{0\}}(b)$. If $b_0 \neq \check{c}_0$, then $D_{b,\check{c}} = \{0\}$ and $b \in \Gamma_+(\check{c})$ would force $\check{c} = \Delta_{\{0\}}(b) = \hat{c}$, contradicting $\hat{c}_0 \neq \check{c}_0$. Hence $b_0 = \check{c}_0$, so $b = \check{c}$, yielding $\hat{c} = \Delta_{\{0\}}(\check{c}) = \check{d} = \check{c}$, contradicting $\hat{c}_0 \neq \check{c}_0$.

  Hence $N = M$, and adding/removing dummy neighbors yields a $\Delta_+$-inverse $G = (\mathbb{Z}^d, N, Q, \gamma)$ with the same neighborhood $N$ as $C$.

  Next, two CAs $C = (\mathbb{Z}^d, N, Q, \delta)$ and $G = (\mathbb{Z}^d, N, Q, \gamma)$ are $\Delta_+$-inverses if and only if:
  - **(C1+ — decidable):** $C$ and $G$ are purely asynchronous ($\Delta$-)inverses, i.e., for all $c, c' \in Q^{\mathbb{Z}^d}$ with $D_{c,c'} \neq \emptyset$, $c' = \Delta_{D_{c,c'}}(c) \iff c = \Gamma_{D_{c,c'}}(c')$. By `lem:restrict-active-cells` (`paper-23.tex:1028–1039`, and Theorem `paper-23.tex:1090–1109`), this is equivalent to the finite check over all pairs $c, c' \in Q^{\{0\} \cup N \cup (N+N)}$ with $0 \in D_{c,c'} \subseteq \{0\} \cup N$. (Note that the forward implication holds for arbitrary, possibly infinite, $D_{c,c'}$ because evaluating cell $0$ in $\Gamma_{D_{c,c'}-i}(\Delta_{D_{c,c'}-i}(\tau_i(c)))$ only depends on the finite set $(D_{c,c'}-i) \cap (\{0\} \cup N)$.)
  - **(C2 — SFT emptiness):** For every $c \in Q^{\mathbb{Z}^d}$, $\exists A \neq \emptyset,\, c = \Delta_A(c) \iff \exists A' \neq \emptyset,\, c = \Gamma_{A'}(c)$. Note that $\exists A \neq \emptyset,\, c = \Delta_A(c)$ is equivalent to $\exists a \in \mathbb{Z}^d,\, \delta(c_{a+N}) = c(a)$ (take $A = \{a\}$ for $\Leftarrow$; pick any $a \in A$ for $\Rightarrow$), and similarly for $\Gamma$. Thus this is the exact same condition (C2) as in Theorem 1, equivalent to $X_{\delta,\neg\gamma} = \emptyset \land X_{\gamma,\neg\delta} = \emptyset$, which is $\Sigma_1^0$ by compactness.

  Quantifying existentially over the finitely many $\gamma \in Q^{Q^N}$ and the compactness radii $r_1, r_2 \in \mathbb{Z}_{\ge 0}$ shows that $\Delta_+$-invertibility is in $\Sigma_1^0$. $\square$

## 5. Non-Claims and Scope

- This does **not** resolve whether invertible fully asynchronous CAs are computationally universal (`paper-23.tex:1562–1563`).
- In $d = 1$, phase space invertibility remains decidable for both $\Delta_1$ and $\Delta_+$ (`paper-23.tex:1123–1131, 1492–1521`); the reduction relies crucially on the $\Pi_1^0$-completeness of tiling $\mathbb{Z}^2$, hence requires $d \ge 2$.
- Unrestricted purely asynchronous CAs ($\Delta$, allowing $A = \emptyset$) remain decidable in all dimensions (`paper-23.tex:1090`).
