# Solution to Open Question 2 of Kahrs (*LMCS* 2010): Non-Modularity of $\omega$-Convergence Without Finite Linearity

This document resolves in the affirmative the second open problem in Section 11 (p. 26) of Stefan Kahrs, *Modularity of Convergence and Strong Convergence in Infinitary Rewriting*, *Logical Methods in Computer Science* **6**(3:18):1–27 (2010), `doi:10.2168/LMCS-6(3:18)2010`, `arXiv:1006.2944`:

> *"are there $\omega$-convergent iTRSs that are not finitely linear and whose disjoint union fails to be $\omega$-convergent?"*

**Answer: Yes.** Even under the standard term metric $d_\infty$, over **finite signatures**, and with **non-collapsing** rules, there exist two $\omega$-convergent iTRSs $R$ and $S$ whose disjoint union $R + S$ fails to be $\omega$-convergent:
- **Theorem 1:** $R$ has a single non-collapsing, non-finitely-linear rule over a 4-symbol signature and is $\omega$-convergent; $S$ is a ground, non-collapsing, **strongly convergent** (hence convergent and $\omega$-convergent) iTRS over a disjoint 4-symbol signature; yet $R + S$ admits an explicit divergent $\omega$-reduction sequence.
- **Corollary 2:** Adding a single disjoint strongly convergent non-finitely-linear rule $D(x) \to \mathrm{Inf}_K(x)$ to $S$ yields two non-collapsing $\omega$-convergent iTRSs $R$ and $S'$ over finite signatures, **neither** of which is finitely linear, whose disjoint union $R + S'$ fails to be $\omega$-convergent.

**Scope and Non-Claims:** This proof resolves **Open Question 2** (non-modularity of $\omega$-convergence without finite linearity) of Kahrs (*LMCS* **6**(3:18)2010, §11 p. 26). It does **not** resolve **Conjecture 1** (whether the disjoint union of a convergent iTRS with a strongly convergent iTRS is convergent when the convergent iTRS may contain collapsing rules). Note that by Kahrs's Corollary 9.10 (p. 23), $R$ cannot be convergent for all ordinals; indeed, Section 5 exhibits an explicit $\omega^2$-divergent reduction sequence in $R$ alone, showing that $R$ separates $\omega$-convergence from full convergence.

---

## 1. Preliminaries (Following Kahrs 2010, Sections 4–5 and 11)

We work exclusively with the standard term metric $d_\infty$ on infinite terms $\mathrm{Ter}^\infty(\Sigma)$ over a signature $\Sigma = (\mathcal{F}, \#)$ and a countably infinite variable set $\mathrm{Var}$ disjoint from $\mathcal{F}$ (Sections 4–5, pp. 8–12).

- For $t, u \in \mathrm{Ter}^\infty(\Sigma)$, $d_\infty(t, u) = 0$ if $t = u$, and $d_\infty(t, u) = 2^{-k}$ where $k \in \mathbb{N}$ is the length of a shortest position $p \in \mathrm{Pos}(t) \cup \mathrm{Pos}(u)$ at which $t$ and $u$ differ (either $p$ belongs to only one of $\mathrm{Pos}(t), \mathrm{Pos}(u)$, or $t/p$ and $u/p$ have different root symbols/variables). Equivalently, $d_\infty(t, u) < 2^{-d}$ if and only if $t$ and $u$ agree on all positions of length $\le d$ (meaning: for every $p \in \mathbb{N}^*$ with $|p| \le d$, we have $p \in \mathrm{Pos}(t) \iff p \in \mathrm{Pos}(u)$, and when $p \in \mathrm{Pos}(t)$, $t/p$ and $u/p$ have the same root symbol or variable). We write $t \equiv_d u$ for $d_\infty(t, u) < 2^{-d}$.
- The metric space $(\mathrm{Ter}^\infty(\Sigma), d_\infty)$ is complete: an $\omega$-sequence $(t_n)_{n \in \mathbb{N}}$ converges under $d_\infty$ if and only if it is Cauchy, i.e., for every depth $d \in \mathbb{N}$ there exists $N \in \mathbb{N}$ such that $t_n \equiv_d t_N$ for all $n \ge N$.
- An **iTRS** over $d_\infty$ is a triple $(\Sigma, d_\infty, R)$ where $R \subseteq \mathrm{Ter}^\infty(\Sigma) \times \mathrm{Ter}^\infty(\Sigma)$ satisfies $l \notin \mathrm{Var}$ and $\mathrm{Var}(r) \subseteq \mathrm{Var}(l)$ for every rule $l \to r \in R$. As explicitly permitted in Section 5 (p. 12) and Section 12 (p. 26), rules may have infinite left- and right-hand sides, repeated variables, and infinitely many rules may occur in $R$.
- A rule $l \to r$ is **non-collapsing** if $r \notin \mathrm{Var}$, and **finitely linear** (Section 11, p. 26) if every variable occurs only finitely many times in $l$ and finitely many times in $r$.
- The single-step rewrite relation $\to_R$ is the compatible and substitutive closure of $R$: $C[\overline{\theta}(l)] \to_R C[\overline{\theta}(r)]$ for any $(l \to r) \in R$, context $C[\,]$ (at a finite position $p \in \mathrm{Pos}(C[\,])$), and substitution $\theta : \mathrm{Var} \to \mathrm{Ter}^\infty(\Sigma)$. Write $\to_R^*$ for the reflexive-transitive closure (finitely many steps) and $\to_R^+$ for the transitive closure ($\ge 1$ finite steps).
- An iTRS $(\Sigma, d_\infty, R)$ is **$\omega$-convergent** (Section 11, p. 26) iff every open reduction sequence of length $\alpha \le \omega$ converges under $d_\infty$; since $\omega$ is the unique limit ordinal $\le \omega$, this means every $\omega$-reduction sequence $t_0 \to_R t_1 \to_R t_2 \to_R \cdots$ converges under $d_\infty$.
- An iTRS over $d_\infty$ is **strongly convergent** iff no open reduction sequence contracts a redex at any fixed position $p$ arbitrarily close to its limit ordinal (equivalently, no reduction sequence contracts a root redex infinitely often; Section 5, p. 12–13). Every strongly convergent iTRS is convergent, and hence $\omega$-convergent.

---

## 2. The Counterexample Systems $R$ and $S$

### 2.1. The 1-Rule Non-Finitely-Linear iTRS $R$

Let $\Sigma_R = \{ F/2,\; C/2,\; P/2,\; I/2 \}$ (four binary function symbols). For any term $t \in \mathrm{Ter}^\infty(\Sigma_R)$ (or over any signature extending $\Sigma_R$), let $\mathrm{Inf}(t)$ denote the unique infinite term satisfying
$$\mathrm{Inf}(t) = I\bigl(t,\; \mathrm{Inf}(t)\bigr) = I\bigl(t,\; I(t,\; I(t,\; \dots))\bigr).$$
Concretely, $\mathrm{Inf}(t)$ has symbol $I$ at every position $2^k$ ($k \ge 0$) and subterm $t$ at every position $2^k \cdot 1$ ($k \ge 0$).

Fix countably many distinct variables $x_0, x_1, x_2, \dots \in \mathrm{Var}$. Define the infinite terms $L, U \in \mathrm{Ter}^\infty(\Sigma_R)$ coinductively (as limits under $d_\infty$ of their finite depth-$k$ truncations) by:
$$T_2 := C\Bigl(P(x_2, \mathrm{Inf}(x_2)),\; C\bigl(P(x_3, \mathrm{Inf}(x_3)),\; C\bigl(P(x_4, \mathrm{Inf}(x_4)),\; \dots\bigr)\bigr)\Bigr),$$
$$L := F\Bigl(\mathrm{Inf}(x_0),\; C\bigl(P(x_0, \mathrm{Inf}(x_1)),\; T_2\bigr)\Bigr), \qquad U := F\bigl(\mathrm{Inf}(x_1),\; T_2\bigr).$$
Define $R := (\Sigma_R, d_\infty, \{\rho\})$ where $\rho$ is the single rule
$$\rho:\quad L \;\longrightarrow\; U.$$

Let us check syntactic validity:
- $L \notin \mathrm{Var}$ ($\mathrm{root}(L) = F$) and $U \notin \mathrm{Var}$ ($\mathrm{root}(U) = F$), so $R$ is **non-collapsing**.
- $\mathrm{Var}(U) = \{x_1, x_2, x_3, \dots\} \subset \{x_0, x_1, x_2, \dots\} = \mathrm{Var}(L)$, so $\rho$ is a valid iTRS rule.
- Every variable $x_m$ ($m \ge 0$) occurs infinitely many times in $L$ (and every $x_m$ for $m \ge 1$ occurs infinitely many times in $U$), so $R$ is **not finitely linear**.

For any sequence of terms $\mathbf{u} = (u_0, u_1, u_2, \dots)$ over a signature extending $\Sigma_R$, denote by $\overline{\sigma}_{\mathbf{u}}(L)$ and $\overline{\sigma}_{\mathbf{u}}(U)$ the instances obtained via $\sigma_{\mathbf{u}}(x_m) = u_m$:
$$\mathrm{LHS}(u_0, u_1; u_2, u_3, \dots) := F\Bigl(\mathrm{Inf}(u_0),\; C\bigl(P(u_0, \mathrm{Inf}(u_1)),\; C\bigl(P(u_2, \mathrm{Inf}(u_2)),\; C\bigl(P(u_3, \mathrm{Inf}(u_3)),\; \dots\bigr)\bigr)\bigr)\Bigr),$$
$$\mathrm{RHS}(u_1; u_2, u_3, \dots) := F\Bigl(\mathrm{Inf}(u_1),\; C\bigl(P(u_2, \mathrm{Inf}(u_2)),\; C\bigl(P(u_3, \mathrm{Inf}(u_3)),\; \dots\bigr)\bigr)\Bigr).$$

### 2.2. The Ground Strongly Convergent iTRS $S$

Let $\Sigma_S = \{ Z/0,\; S/1,\; Q_0/1,\; Q_1/1 \}$ be disjoint from $\Sigma_R$. Define the ground terms
$$A_{2k} := Q_0\bigl(S^{2k}(Z)\bigr), \qquad A_{2k+1} := Q_1\bigl(S^{2k+1}(Z)\bigr) \qquad (k \in \mathbb{N}),$$
and define $S := (\Sigma_S, d_\infty, R_S)$ with the ground rules
$$R_S := \bigl\{\; A_{n+1} \to A_n \;\big|\; n \in \mathbb{N} \;\bigr\}.$$

**Lemma 1.** *$S$ is a non-collapsing, finitely linear (indeed ground), strongly convergent (hence convergent and $\omega$-convergent) iTRS over $d_\infty$.*

*Proof.* Every rule $A_{n+1} \to A_n$ is ground, hence non-collapsing and vacuously finitely linear. Notice that no symbol $Q_0$ or $Q_1$ appears strictly below the root of any left-hand side $A_{n+1} = Q_b(S^{n+1}(Z))$, while every right-hand side $A_n = Q_{1-b}(S^n(Z))$ has root symbol $Q_{1-b}$. Consequently:
1. All redex positions in any term $t \in \mathrm{Ter}^\infty(\Sigma_S)$ are pairwise parallel (no redex lies strictly inside another redex).
2. Contracting a redex $A_{n+1} \to A_n$ at position $p$ never creates or alters a redex at any position $q \ne p$, and replaces the redex $A_{n+1}$ at $p$ by $A_n$ (which is a normal form if $n = 0$, or a redex with strictly smaller index $n < n+1$).

Therefore, in any transfinite reduction sequence $f : \alpha \to \mathrm{Ter}^\infty(\Sigma_S)$, each position $p \in \mathbb{N}^*$ is contracted at most $n + 1$ times (if $f(0)/p = A_{n+1}$ for some $n \in \mathbb{N}$) and $0$ times otherwise. In particular, no position $p$ is ever contracted infinitely often, so $S$ is strongly convergent (and hence convergent and $\omega$-convergent). $\square$

---

## 3. Proof That $R$ Is $\omega$-Convergent

We first isolate the single structural property of $\mathrm{Inf}$ that makes finite reductions rigid.

**Lemma 2 (Finite-steps rigidity of $\mathrm{Inf}$).** *Let $a, b \in \mathrm{Ter}^\infty(\Sigma_R)$. If $\mathrm{Inf}(a) \to_R^N \mathrm{Inf}(b)$ in $N \in \mathbb{N}$ steps, then $a = b$.*

*Proof.* The sole rule $\rho$ of $R$ has root symbol $F \ne I$. Thus, for any term of the form $I(t_0, I(t_1, I(t_2, \dots)))$, every $R$-redex lies strictly inside $t_j$ at position $2^j \cdot 1 \cdot w$ for a unique $j \in \mathbb{N}$, so a single $\to_R$-step preserves the outer $I$-spine and modifies at most one subterm $t_j$. By induction on $N$, after $N$ steps starting from $\mathrm{Inf}(a)$ (where $t_j = a$ for all $j \in \mathbb{N}$), at most $N$ indices $j \in \mathbb{N}$ have been modified. Choosing an unmodified index $j \in \{0, \dots, N\}$, the subterm at position $2^j \cdot 1$ of the resulting term $\mathrm{Inf}(b)$ is simultaneously $a$ and $b$, hence $a = b$. $\square$

Next, observe the exact skeleton shared by every $\mathrm{LHS}(\dots)$ and $\mathrm{RHS}(\dots)$ instance of $\rho$. Let $\mathcal{K} \subset \mathbb{N}^*$ be the set of **skeleton positions**:
$$\mathcal{K} := \{\lambda\} \cup \{1 \cdot 2^k \mid k \ge 0\} \cup \{2 \cdot 2^k \mid k \ge 0\} \cup \{2 \cdot 2^k \cdot 1 \mid k \ge 0\} \cup \{2 \cdot 2^k \cdot 1 \cdot 2 \cdot 2^r \mid k, r \ge 0\},$$
and let $\mathcal{V} \subset \mathbb{N}^*$ be the set of **variable-slot positions**:
$$\mathcal{V} := \{1 \cdot 2^k \cdot 1 \mid k \ge 0\} \cup \{2 \cdot 2^k \cdot 1 \cdot 1 \mid k \ge 0\} \cup \{2 \cdot 2^k \cdot 1 \cdot 2 \cdot 2^r \cdot 1 \mid k, r \ge 0\}.$$

**Observation 3 (Skeleton invariance and slot depth).**
1. In both $\mathrm{LHS}(\mathbf{u})$ and $\mathrm{RHS}(\mathbf{u}')$, every position $p \in \mathcal{K}$ carries the **same** fixed symbol ($F$ at $\lambda$; $I$ at $1 \cdot 2^k$ and $2 \cdot 2^k \cdot 1 \cdot 2 \cdot 2^r$; $C$ at $2 \cdot 2^k$; $P$ at $2 \cdot 2^k \cdot 1$).
2. Every position $p \in \mathbb{N}^*$ is either in $\mathcal{K}$, or of the form $v \cdot q$ for a unique $v \in \mathcal{V}$ and $q \in \mathbb{N}^*$, or has a prefix $w \cdot i$ with $w \in \mathcal{K}$ and $i \notin \{1, 2\}$ (in which case $p \notin \mathrm{Pos}(t)$ for every term $t$ matching $\mathcal{K}$).
3. Every $v \in \mathcal{V}$ has length $|v| \ge 2$ (specifically, $|1 \cdot 2^k \cdot 1| = k + 2 \ge 2$, $|2 \cdot 2^k \cdot 1 \cdot 1| = k + 3 \ge 3$, and $|2 \cdot 2^k \cdot 1 \cdot 2 \cdot 2^r \cdot 1| = k + r + 4 \ge 4$).
4. Because no rule of $R$ has root $I$, $C$, or $P$, if $t \to_R^* t'$ uses **no root contractions** and $t$ has skeleton $\mathcal{K}$, then every intermediate term along $t \to_R^* t'$ preserves the exact skeleton $\mathcal{K}$ and every rewrite step takes place strictly inside a single variable slot $v \in \mathcal{V}$, yielding $t/v \to_R^* t'/v$ for every $v \in \mathcal{V}$.

Now we prove a simultaneous depth-induction theorem that yields $\omega$-convergence of $R$ immediately.

**Proposition 4 (Simultaneous forward and backward stabilization in $R$).** *For every depth $d \in \mathbb{N}$, both of the following hold:*
- **$(P1_d)$ (Forward stabilization):** *For every infinite forward reduction sequence $s_0 \to_R s_1 \to_R s_2 \to_R \cdots$ in $\mathrm{Ter}^\infty(\Sigma_R)$, there exists $N \in \mathbb{N}$ such that $s_n \equiv_d s_N$ for all $n \ge N$.*
- **$(P2_d)$ (Backward stabilization):** *For every infinite backward reduction sequence $t_0 \leftarrow_R t_1 \leftarrow_R t_2 \leftarrow_R \cdots$ in $\mathrm{Ter}^\infty(\Sigma_R)$, there exists $N \in \mathbb{N}$ such that $t_n \equiv_d t_N$ for all $n \ge N$.*

*(Remark: $(P1_d)$ immediately extends to sequences with reflexive steps $s_0 \to_R^= s_1 \to_R^= \cdots$, because if only finitely many steps are non-reflexive then $(s_n)$ is eventually constant, and otherwise deleting reflexive steps yields a genuine $\omega$-sequence. Likewise, $(P2_d)$ immediately extends to multi-step backward chains $u_0 \leftarrow_R^* u_1 \leftarrow_R^* \cdots$: expanding each $u_{i+1} \to_R^* u_i$ into single steps yields either finitely many steps total — so $(u_i)$ is eventually constant — or an infinite single-step backward chain $(t_n)$ containing $(u_i)$ cofinally, so eventual $\equiv_d$-constancy of $(t_n)$ implies eventual $\equiv_d$-constancy of $(u_i)$. Furthermore, $(P1_k)$ implies the **No-Cycle Property at depth $k$**: if $a \to_R^* w \to_R^* a$, then $w \equiv_k a$; otherwise both $a \to_R^+ w$ and $w \to_R^+ a$ would be non-empty, and repeating $a \to_R^+ w \to_R^+ a \to_R^+ \cdots$ would violate $(P1_k)$.)*

*Proof of Proposition 4.* By strong induction on $d \in \mathbb{N}$.

**Base case $d = 0$.** Since $\mathrm{root}(L) = F = \mathrm{root}(U)$, no single-step rewrite $t \to_R t'$ ever changes the root symbol (or variable) of a term. Hence $t \equiv_0 t'$ whenever $t \to_R t'$, so both $(P1_0)$ and $(P2_0)$ hold with $N = 0$.

**Inductive step ($d \ge 1$).** Assume $(P1_k)$ and $(P2_k)$ hold for all $k < d$. Because all symbols in $\Sigma_R$ have arity $2$, there are only finitely many positions $p \in \mathbb{N}^*$ with $|p| \le d$ (at most $2^{d+1} - 1$ positions in $\mathrm{Pos}(t)$). Therefore, to prove that a sequence $(w_n)$ is eventually constant under $\equiv_d$, it suffices to show that for every fixed position $p \in \mathbb{N}^*$ with $|p| \le d$, both membership $p \in \mathrm{Pos}(w_n)$ and (when present) the root symbol/variable of $w_n/p$ are eventually constant as $n \to \infty$.

---

**Proof of $(P1_d)$.** Let $s_0 \to_R s_1 \to_R s_2 \to_R \cdots$ be an $\omega$-reduction sequence in $R$.

*Case 1A (Finitely many root contractions).* Choose $N_0$ so that no step $s_n \to_R s_{n+1}$ with $n \ge N_0$ is a root contraction. Then for $n \ge N_0$, the root symbol (or variable) of $s_n$ is fixed (say of arity $a \in \{0, 2\}$), and for each $i \in \{1, \dots, a\}$, the subterm sequence $(s_n/i)_{n \ge N_0}$ is a forward sequence of $\to_R^=$. By $(P1_{d-1})$ (extended to $\to_R^=$), each $(s_n/i)_{n \ge N_0}$ is eventually constant under $\equiv_{d-1}$, hence $(s_n)$ is eventually constant under $\equiv_d$.

*Case 1B (Infinitely many root contractions).* Let $k_0 < k_1 < k_2 < \cdots$ be all indices such that $s_{k_m} \to_R s_{k_m + 1}$ is a root contraction of $\rho$. For each $m \ge 0$, write
$$s_{k_m} = \mathrm{LHS}(a_m, b_m; c_{m, 2}, c_{m, 3}, \dots), \qquad s_{k_m + 1} = \mathrm{RHS}(b_m; c_{m, 2}, c_{m, 3}, \dots).$$
For every $m \ge 0$, the finite segment $s_{k_m + 1} \to_R^* s_{k_{m+1}}$ contains **no root contractions**. By Observation 3(4), each slot reduces independently in finitely many steps:
- At slot `1`: $\mathrm{Inf}(b_m) \to_R^* \mathrm{Inf}(a_{m+1})$, so by Lemma 2, $a_{m+1} = b_m$.
- At slot `2.1.2`: $\mathrm{Inf}(c_{m, 2}) \to_R^* \mathrm{Inf}(b_{m+1})$, so by Lemma 2, $b_{m+1} = c_{m, 2}$.
- At slot `2 · 2^j · 1 · 2` ($j \ge 1$): $\mathrm{Inf}(c_{m, j+2}) \to_R^* \mathrm{Inf}(c_{m+1, j+1})$, so by Lemma 2, $c_{m+1, j+1} = c_{m, j+2}$.
- At slot `2.1.1`: $c_{m, 2} \to_R^* a_{m+1}$ via the exact sub-reduction extracted from $s_{k_m + 1} \to_R^* s_{k_{m+1}}$:
  $$c_{m, 2} = z_{m, 0} \to_R z_{m, 1} \to_R \cdots \to_R z_{m, L_m} = a_{m+1}.$$

Define $u_0 := a_0$, $u_1 := b_0$, and $u_r := c_{0, r}$ for all $r \ge 2$. An immediate induction on $m \ge 0$ using the three equalities above gives:
$$a_m = u_m, \qquad b_m = u_{m+1}, \qquad c_{m, j} = u_{m+j} \quad (\forall m \ge 0,\; \forall j \ge 2).$$
Consequently, for every $m \ge 0$, $u_{m+2} = c_{m, 2} = z_{m, 0} \to_R \cdots \to_R z_{m, L_m} = a_{m+1} = u_{m+1}$. Concatenating the reversed finite segments yields a single multi-step backward chain in $R$:
$$u_1 = z_{0, L_0} \leftarrow_R \cdots \leftarrow_R z_{0, 0} = u_2 = z_{1, L_1} \leftarrow_R \cdots \leftarrow_R z_{1, 0} = u_3 \leftarrow_R \cdots.$$

Now fix any position $p \in \mathbb{N}^*$ with $|p| \le d$. Every index $n \ge k_0 + 1$ lies in $[k_m + 1, k_{m+1}]$ for a unique $m \ge 0$. By Observation 3:
- If $p \in \mathcal{K}$, the symbol at $s_n/p$ is constant for all $n \ge k_0 + 1$.
- If $p$ has a prefix $w \cdot i$ with $w \in \mathcal{K}$ and $i \notin \{1, 2\}$, then $p \notin \mathrm{Pos}(s_n)$ for all $n \ge k_0 + 1$.
- Otherwise $p = v \cdot q$ for a unique $v \in \mathcal{V}$ and $q \in \mathbb{N}^*$ with $|q| = |p| - |v| \le d - 2 < d$:
  - **If $v = 2 \cdot 1 \cdot 1$:** For $n \in [k_m + 1, k_{m+1}]$, $s_n/v$ equals some $z_{m, r}$ ($0 \le r \le L_m$), which lies in the $m$-th block of the backward chain $u_1 \leftarrow_R^* u_2 \leftarrow_R^* \cdots$. By $(P2_{|q|})$, this backward chain is eventually constant under $\equiv_{|q|}$, so $s_n/p = (s_n/v)/q$ stabilizes as $n \to \infty$.
  - **If $v \in \mathcal{V} \setminus \{2 \cdot 1 \cdot 1\}$:** At both endpoints $n = k_m + 1$ and $n = k_{m+1}$, $s_n/v$ equals the **same** term $u_{m + c_v}$ (where $c_v = 1$ if $v = 1 \cdot 2^j \cdot 1$, and $c_v = j + 2$ if $v = 2 \cdot 2^j \cdot 1 \cdot 1$ with $j \ge 1$ or $v = 2 \cdot 2^j \cdot 1 \cdot 2 \cdot 2^r \cdot 1$ with $j, r \ge 0$). Hence for all $n \in [k_m + 1, k_{m+1}]$ we have $u_{m + c_v} \to_R^* s_n/v \to_R^* u_{m + c_v}$. By the No-Cycle Property at depth $|q| < d$ (a corollary of $(P1_{|q|})$), $s_n/v \equiv_{|q|} u_{m + c_v}$. By $(P2_{|q|})$ applied to $u_1 \leftarrow_R^* u_2 \leftarrow_R^* \cdots$, $u_{m + c_v}$ is eventually constant under $\equiv_{|q|}$, so $s_n/p$ stabilizes as $n \to \infty$.

This establishes $(P1_d)$.

---

**Proof of $(P2_d)$.** Let $t_0 \leftarrow_R t_1 \leftarrow_R t_2 \leftarrow_R \cdots$ be an infinite single-step backward chain in $R$.

*Case 2A (Finitely many root contractions).* Choose $N_0$ so that for all $n \ge N_0$, the step $t_{n+1} \to_R t_n$ is not a root contraction. Then for $n \ge N_0$, the root symbol/variable of $t_n$ is fixed (arity $a \in \{0, 2\}$), and for each $i \in \{1, \dots, a\}$, $(t_n/i)_{n \ge N_0}$ is a backward chain under $\leftarrow_R^=$. By $(P2_{d-1})$ (extended to $\leftarrow_R^=$), each $(t_n/i)_{n \ge N_0}$ is eventually constant under $\equiv_{d-1}$, hence $(t_n)$ is eventually constant under $\equiv_d$.

*Case 2B (Infinitely many root contractions).* Let $r_0 < r_1 < r_2 < \cdots$ be all indices such that $t_{r_m + 1} \to_R t_{r_m}$ is a root contraction of $\rho$. For each $m \ge 0$, write
$$t_{r_m + 1} = \mathrm{LHS}(a_m, b_m; c_{m, 2}, c_{m, 3}, \dots), \qquad t_{r_m} = \mathrm{RHS}(b_m; c_{m, 2}, c_{m, 3}, \dots).$$
For every $m \ge 1$, the finite segment $t_{r_m} \to_R t_{r_m - 1} \to_R \cdots \to_R t_{r_{m-1} + 1}$ contains **no root contractions**. By Observation 3(4) and Lemma 2:
- At slot `1`: $\mathrm{Inf}(b_m) \to_R^* \mathrm{Inf}(a_{m-1}) \implies b_m = a_{m-1}$ ($\forall m \ge 1$).
- At slot `2.1.2`: $\mathrm{Inf}(c_{m, 2}) \to_R^* \mathrm{Inf}(b_{m-1}) \implies c_{m, 2} = b_{m-1}$ ($\forall m \ge 1$).
- At slot `2 · 2^j · 1 · 2` ($j \ge 1$): $\mathrm{Inf}(c_{m, j+2}) \to_R^* \mathrm{Inf}(c_{m-1, j+1}) \implies c_{m, j+2} = c_{m-1, j+1}$ ($\forall m \ge 1$).
- At slot `2.1.1`: $c_{m, 2} \to_R^* a_{m-1}$ via the extracted finite reduction $c_{m, 2} = y_{m, 0} \to_R \cdots \to_R y_{m, L_m} = a_{m-1}$ ($\forall m \ge 1$).

Combining the first three equalities by induction on $j \ge 2$ gives, for every $m \ge j$:
$$b_m = a_{m-1} \quad (m \ge 1), \qquad c_{m, j} = a_{m - j} \quad (m \ge j \ge 2).$$
In particular, for every $m \ge 2$, $c_{m, 2} = a_{m-2}$, so the `2.1.1` sub-reduction gives $a_{m-2} = y_{m, 0} \to_R \cdots \to_R y_{m, L_m} = a_{m-1}$. Concatenating these for $m = 2, 3, 4, \dots$ produces a single **forward** reduction sequence in $R$:
$$a_0 = y_{2, 0} \to_R \cdots \to_R y_{2, L_2} = a_1 = y_{3, 0} \to_R \cdots \to_R y_{3, L_3} = a_2 \to_R \cdots.$$

Now fix any position $p \in \mathbb{N}^*$ with $|p| \le d$. Every index $n \ge r_1 + 1$ lies in $[r_{m-1} + 1, r_m]$ for a unique $m \ge 2$. By Observation 3:
- If $p \in \mathcal{K}$, the symbol at $t_n/p$ is constant for all $n \ge r_1 + 1$.
- If $p$ has a prefix $w \cdot i$ with $w \in \mathcal{K}$ and $i \notin \{1, 2\}$, then $p \notin \mathrm{Pos}(t_n)$ for all $n \ge r_1 + 1$.
- Otherwise $p = v \cdot q$ for a unique $v \in \mathcal{V}$ and $q \in \mathbb{N}^*$ with $|q| = |p| - |v| \le d - 2 < d$:
  - **If $v = 2 \cdot 1 \cdot 1$:** For $n \in [r_{m-1} + 1, r_m]$ ($m \ge 2$), $t_n/v$ equals some $y_{m, r}$ ($0 \le r \le L_m$), which lies in the $m$-th segment of the forward reduction sequence $a_0 \to_R^* a_1 \to_R^* a_2 \to_R^* \cdots$. By $(P1_{|q|})$ (extended to finite/reflexive sequences), this forward sequence is eventually constant under $\equiv_{|q|}$, so $t_n/p$ stabilizes as $n \to \infty$.
  - **If $v \in \mathcal{V} \setminus \{2 \cdot 1 \cdot 1\}$:** Let $o_v := 1$ if $v = 1 \cdot 2^j \cdot 1$, and $o_v := j + 2$ if $v = 2 \cdot 2^j \cdot 1 \cdot 1$ ($j \ge 1$) or $v = 2 \cdot 2^j \cdot 1 \cdot 2 \cdot 2^r \cdot 1$ ($j, r \ge 0$). Then for all $m \ge o_v$, at **both** endpoints $n = r_m$ and $n = r_{m-1} + 1$, the subterm $t_n/v$ equals the exact same term $a_{m - o_v}$. Thus for all $n \in [r_{m-1} + 1, r_m]$, $a_{m - o_v} \to_R^* t_n/v \to_R^* a_{m - o_v}$. By the No-Cycle Property at depth $|q| < d$, $t_n/v \equiv_{|q|} a_{m - o_v}$. By $(P1_{|q|})$ on $a_0 \to_R^* a_1 \to_R^* \cdots$, $a_{m - o_v}$ is eventually constant under $\equiv_{|q|}$ as $m \to \infty$, so $t_n/p$ stabilizes as $n \to \infty$.

This establishes $(P2_d)$, completing the induction. $\square$

**Corollary 5.** *$R$ is $\omega$-convergent.*

*Proof.* By Proposition 4, $(P1_d)$ holds for every $d \in \mathbb{N}$. Hence every $\omega$-reduction sequence in $R$ is Cauchy under $d_\infty$, and therefore converges by completeness of $(\mathrm{Ter}^\infty(\Sigma_R), d_\infty)$. $\square$

---

## 4. Main Result: $R + S$ Fails to Be $\omega$-Convergent

**Theorem 1.** *Over metric $d_\infty$, the disjoint union $R + S$ of the non-collapsing $\omega$-convergent iTRSs $R$ and $S$ (over finite signatures $\Sigma_R$ and $\Sigma_S$) is **not** $\omega$-convergent.*

*Proof.* For every $n \in \mathbb{N}$, define the terms in $\mathrm{Ter}^\infty(\Sigma_R \uplus \Sigma_S)$:
$$t_n := \mathrm{RHS}(A_n;\; A_{n+1}, A_{n+2}, A_{n+3}, \dots) = F\Bigl(\mathrm{Inf}(A_n),\; C\bigl(P(A_{n+1}, \mathrm{Inf}(A_{n+1})),\; C\bigl(P(A_{n+2}, \mathrm{Inf}(A_{n+2})),\; \dots\bigr)\bigr)\Bigr),$$
$$t'_n := \mathrm{LHS}(A_n, A_{n+1};\; A_{n+2}, A_{n+3}, \dots) = F\Bigl(\mathrm{Inf}(A_n),\; C\bigl(P(A_n, \mathrm{Inf}(A_{n+1})),\; C\bigl(P(A_{n+2}, \mathrm{Inf}(A_{n+2})),\; \dots\bigr)\bigr)\Bigr).$$
For every $n \in \mathbb{N}$:
1. $t_n \to_S t'_n$ in **one step**, by applying the $S$-rule $A_{n+1} \to A_n$ at the single finite position $2 \cdot 1 \cdot 1$;
2. $t'_n \to_R t_{n+1}$ in **one step**, by applying the $R$-rule $\rho$ at the root $\lambda$ with substitution $\sigma(x_0) = A_n$, $\sigma(x_1) = A_{n+1}$, and $\sigma(x_j) = A_{n+j}$ for all $j \ge 2$.

Concatenating these steps yields the $\omega$-reduction sequence in $R + S$:
$$t_0 \to_S t'_0 \to_R t_1 \to_S t'_1 \to_R t_2 \to_S t'_2 \to_R \cdots.$$
At position $1 \cdot 1$ (of length $2$), we have $t_n / (1 \cdot 1) = A_n$, whose root symbol is $Q_0$ for even $n$ and $Q_1$ for odd $n$. Hence $d_\infty(t_n, t_{n+1}) = 2^{-2} = 1/4$ for all $n \in \mathbb{N}$ (since they agree on $\lambda$ and $1$, and differ at $1 \cdot 1$). Thus the $\omega$-reduction sequence is not Cauchy and diverges under $d_\infty$. $\square$

**Corollary 2 (Both constituent iTRSs non-finitely-linear).** *Extend $\Sigma_S$ by two fresh symbols $D/1, K/2$ (disjoint from $\Sigma_R \uplus \Sigma_S$) and let $S' := (\Sigma_S \uplus \{D/1, K/2\}, d_\infty, R_S \cup \{D(x) \to \mathrm{Inf}_K(x)\})$, where $\mathrm{Inf}_K(x) := K(x, K(x, \dots))$. Then both $R$ and $S'$ are non-collapsing, $\omega$-convergent iTRSs over finite signatures that are **not** finitely linear (with $S'$ even strongly convergent), and their disjoint union $R + S'$ fails to be $\omega$-convergent.*

*Proof.* Neither $R$ nor $S'$ is finitely linear ($x$ occurs infinitely many times in $\mathrm{Inf}_K(x)$). Since $R + S$ embeds isometrically into $R + S'$, the same divergent $\omega$-reduction sequence from Theorem 1 diverges in $R + S'$. It remains only to check that $S'$ is strongly convergent (hence $\omega$-convergent). Note that $S'$ is the disjoint union of $S$ and $S_D := (\{D/1, K/2\}, d_\infty, \{D(x) \to \mathrm{Inf}_K(x)\})$. Both $S$ and $S_D$ are non-collapsing, and $S$ is strongly convergent by Lemma 1. In $S_D$ alone, contracting a redex $D(u) \to \mathrm{Inf}_K(u)$ at the root replaces root symbol $D$ with $K$, and no rule has root $K$, so at most **one** root contraction can ever occur in any reduction sequence of $S_D$; hence $S_D$ is top-terminating, i.e., strongly convergent (Section 5, pp. 12–13). By Kahrs's Theorem 10.1 (p. 25, modularity of strong convergence over $d_\infty$), $S' = S + S_D$ is strongly convergent, hence $\omega$-convergent. $\square$

---

## 5. Sanity Check: Consistency with Kahrs's Corollary 9.10 ($\omega^2$-Divergence of $R$)

By Kahrs's Corollary 9.10 (p. 23), convergence (for all ordinals) is modular for non-collapsing iTRSs over $d_\infty$. Because $S$ is convergent and $R + S$ fails to converge, $R$ itself must fail to be convergent at some ordinal $> \omega$. Indeed, $R$ fails at $\omega^2$: pick any distinct terms $l, r \in \mathrm{Ter}^\infty(\Sigma_R)$ with $l \to_R r$ (for instance $l = \mathrm{LHS}(x, y; z, z, \dots)$ and $r = \mathrm{RHS}(y; z, z, \dots)$ for distinct variables $x, y, z$, so $l/1 \cdot 1 = x \ne y = r/1 \cdot 1$), and set
$$w := \mathrm{RHS}(r; l, l, l, \dots), \qquad w' := \mathrm{RHS}(l; l, l, l, \dots).$$
Then in $R$ alone:
1. $w \to_R \mathrm{LHS}(r, l; l, l, \dots)$ (1 step at `2.1.1`: $l \to_R r$),
2. $\mathrm{LHS}(r, l; l, l, \dots) \to_R w'$ (1 step at $\lambda$: $\rho$),
3. $w' \twoheadrightarrow_w w$ in $\omega$ steps by reducing each $l \to_R r$ at positions $1 \cdot 2^k \cdot 1$ for $k = 0, 1, 2, \dots$ in order (converging under $d_\infty$ to $w$ at step $\omega$ because $2^k \cdot 1$ moves arbitrarily deep!).

Repeating this closed $(\omega + 2)$-step cycle $w \to_R^2 w' \twoheadrightarrow_w w$ $\omega$ times yields a divergent reduction sequence in $R$ of length $\omega^2$ (mirroring Kahrs's Example 6.2, p. 14). Notice why this fails to produce an $\omega$-divergent sequence in $R$: step 3 necessarily requires $\omega$ steps to rewrite all infinitely many copies of $l$ inside $\mathrm{Inf}(l)$ to $r$, whereas in $R + S$ the single rule $\rho$ simultaneously generates $\mathrm{Inf}(A_{n+1})$ from the single $S$-step $A_{n+1} \to_S A_n$ at `2.1.1` in $O(1)$ steps per round.
