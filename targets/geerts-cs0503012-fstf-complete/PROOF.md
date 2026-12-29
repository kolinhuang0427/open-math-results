# Proof: No Point-Based Language $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ Is Complete for $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-Generic Computable Queries

**Theorem.** Let $n \ge 1$ be any spatial dimension, let $\sigma$ be any spatio-temporal database schema containing at least one relation symbol $R$ of arity $r \ge 1$, let $k \ge 0$ be any output arity, and let $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ be **any** of the 12 piecewise-constant spatio-temporal transformation groups from `arXiv:cs/0503012v1` (`stqlGHK.tex`, `L774–808`, `L2080–2096`, `L2884–2894`):
$$\mathcal{F}_{st}^f \in \{\mathcal{A}_{st}^f, \mathcal{S}_{st}^f, \mathcal{I}_{st}^f, \mathcal{T}_{st}^f\}, \qquad \mathcal{F}_t \in \{\mathcal{A}_t, \mathcal{T}_t, \mathit{Id}_t\}.$$
Let $\Pi$ be **any** set (finite or infinite) of finitary point predicates over $\mathbb{R}^n \times \mathbb{R}$ such that every predicate $P \in \Pi$ is invariant under $(\mathcal{F}_{st}^f, \mathcal{F}_t)$. Then there exists a total Turing-computable $k$-ary $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic spatio-temporal query $Q$ over $\sigma$ that is **not** expressible by any program in $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ (nor, in fact, in any automorphism-invariant logic over $(\mathbb{R}^n \times \mathbb{R}, \Pi, \sigma)$, including $\mathrm{SO}(\Pi, \sigma)$ and $\mathcal{L}_{\infty,\omega}(\Pi, \sigma)$).

In particular, none of the point-based languages $\mathrm{FO}(\Pi(\mathcal{F}_{st}^f, \mathcal{F}_t), \sigma) + \mathrm{While}$ of `cs/0503012` (nor any extension thereof by additional finitary invariant point predicates) is complete for the $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic computable queries.

---

## 0. Remarks on Group Inclusion and Exact Semantics

1. **Nested spatial groups (`L774–808`).** For every spatial dimension $n \ge 1$,
   $$\mathcal{T}_{st}^f \subseteq \mathcal{I}_{st}^f \subseteq \mathcal{S}_{st}^f \subseteq \mathcal{A}_{st}^f, \qquad \mathit{Id}_t \subseteq \mathcal{T}_t \subseteq \mathcal{A}_t.$$
   In particular, $(\mathcal{T}_{st}^f, \mathit{Id}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t) \subseteq (\mathcal{A}_{st}^f, \mathcal{A}_t)$ for all 12 groups.
   *(Note on `L1098–1100`: the paper states $\le_i(p_1, p_2)$ without repeating the "co-temporal" qualifier required for invariance under $\mathcal{T}_{st}^f$ — since translating $t_1$ by $+c$ and $t_2$ by $-c$ reverses non-co-temporal comparisons. Our theorem requires only that every $P \in \Pi$ be invariant under $(\mathcal{F}_{st}^f, \mathcal{F}_t)$, which holds for the intended co-temporal $\le_i^{\mathrm{cotemp}}$ and for every genuinely invariant predicate.)*
2. **Two readings of "piecewise constant".** `L780–784` defines $\mathcal{A}_{st}^f$ as those time-dependent affinities whose entries $\alpha_{ij}(t), \beta_i(t)$ take only finitely many values (arbitrary finite partition of $\mathbb{R}$), whereas `L1503–1505` and `L2892` illustrate piecewise constancy on finitely many intervals. Our proof works identically under **both** definitions (every witness transformation we construct is piecewise constant on finitely many intervals and singletons, and every impossibility step uses only that $(A(t), \mathbf{b}(t))$ takes finitely many values).
3. **Composition convention.** Because any spatial translation $(\mathbf{x}, t) \mapsto (\mathbf{x} + \mathbf{b}(t), t)$ satisfies $f_t \circ f_{st} = \tilde{f}_{st} \circ f_t$ with $\tilde{\mathbf{b}}(t') = \mathbf{b}(f_t^{-1}(t'))$ (taking the exact same finite set of values), and every element of $(\mathcal{A}_{st}^f, \mathcal{A}_t)$ acts as $(\mathbf{x}, t) \mapsto (A(t)\mathbf{x} + \mathbf{b}(t), f_t(t))$ with $A(t) \in \mathrm{GL}_n(\mathbb{R})$, $\mathbf{b}(t) \in \mathbb{R}^n$ taking finitely many values and $f_t \in \mathcal{A}_t$ a strictly increasing affine bijection, our argument is independent of factor ordering.
4. **Standard basis vector.** Let $\mathbf{e}_1 := (1, 0, \dots, 0) \in \mathbb{R}^n$ and $\mathbf{0} := (0, \dots, 0) \in \mathbb{R}^n$.

---

## Step 1. Every $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-Invariant Finitary Point Predicate Is $\Phi$-Invariant

Define the bijection $\Phi : \mathbb{R}^n \times \mathbb{R} \to \mathbb{R}^n \times \mathbb{R}$ by
$$\Phi(\mathbf{x}, t) := (\mathbf{x} - t\mathbf{e}_1, t).$$
Clearly $\Phi$ is a bijection with inverse $\Phi^{-1}(\mathbf{x}, t) = (\mathbf{x} + t\mathbf{e}_1, t)$.

**Lemma 1.** Let $P \subseteq (\mathbb{R}^n \times \mathbb{R})^s$ be any finitary ($s \in \mathbb{Z}_{\ge 0}$) point predicate that is invariant under $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ — i.e., for all $f \in (\mathcal{F}_{st}^f, \mathcal{F}_t)$ and all $p_1, \dots, p_s \in \mathbb{R}^n \times \mathbb{R}$,
$$P(p_1, \dots, p_s) \iff P(f(p_1), \dots, f(p_s)).$$
Then $P$ is invariant under $\Phi$: for all $p_1, \dots, p_s \in \mathbb{R}^n \times \mathbb{R}$,
$$P(p_1, \dots, p_s) \iff P(\Phi(p_1), \dots, \Phi(p_s)).$$

*Proof.* Fix any $p_1, \dots, p_s \in \mathbb{R}^n \times \mathbb{R}$, with time coordinates $\tau_j := \pi_t(p_j)$ ($1 \le j \le s$). Let $T := \{\tau_1, \dots, \tau_s\} \subseteq \mathbb{R}$ (a finite set of size $|T| \le s$). Define $f : \mathbb{R}^n \times \mathbb{R} \to \mathbb{R}^n \times \mathbb{R}$ by
$$f(\mathbf{x}, t) := \begin{cases} (\mathbf{x} - t\mathbf{e}_1, t) & \text{if } t \in T, \\ (\mathbf{x}, t) & \text{if } t \notin T. \end{cases}$$
Check:
- $f_t(t) = t$, so $f_t = \mathrm{id} \in \mathit{Id}_t \subseteq \mathcal{F}_t$.
- For every $t \in \mathbb{R}$, the spatial map is $\mathbf{x} \mapsto I_n \mathbf{x} + \mathbf{b}(t)$, where $\mathbf{b}(t) = -t\mathbf{e}_1$ for $t \in T$ and $\mathbf{b}(t) = \mathbf{0}$ for $t \notin T$. Thus $\mathbf{b}(t)$ takes at most $|T| + 1 \le s + 1$ distinct values, and its domain partition consists of the finitely many singletons $\{\tau\}$ ($\tau \in T$) and the at most $|T| + 1$ complementary open intervals of $\mathbb{R} \setminus T$.
- Hence $f \in (\mathcal{T}_{st}^f, \mathit{Id}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ under both readings of piecewise constancy.
- For every $j \in \{1, \dots, s\}$, since $\tau_j \in T$, we have $f(p_j) = \Phi(p_j)$.

By $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-invariance of $P$,
$$P(p_1, \dots, p_s) \iff P(f(p_1), \dots, f(p_s)) \iff P(\Phi(p_1), \dots, \Phi(p_s)). \qquad \square$$

**Corollary 1.** For any pair of spatio-temporal databases $D_1, D_2$ over $\sigma$ with $D_2 = \Phi(D_1)$ (meaning $S^{D_2} = \Phi(S^{D_1})$ for every $S \in \sigma$), the map $\Phi$ is a **structure isomorphism**
$$\Phi : (\mathbb{R}^n \times \mathbb{R}, \Pi, D_1) \xrightarrow{\;\sim\;} (\mathbb{R}^n \times \mathbb{R}, \Pi, D_2).$$
Consequently, for **every** program $\mathcal{P}$ in $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ (whose semantics is defined over the structure $(\mathbb{R}^n \times \mathbb{R}, \Pi, \sigma')$ in `L2233–2244`), by induction on execution steps:
1. At every step, every relation variable $U$ satisfies $U^{(D_2)} = \Phi(U^{(D_1)})$ (for every $\mathrm{FO}(\Pi, \sigma')$-formula $\varphi(\vec{u})$, structure isomorphism gives $(\mathbb{R}^n \times \mathbb{R}, \Pi, \sigma'^{(D_1)}) \models \varphi(\vec{p}) \iff (\mathbb{R}^n \times \mathbb{R}, \Pi, \sigma'^{(D_2)}) \models \varphi(\Phi(\vec{p}))$, and for every sentence $\psi$, truth values coincide).
2. $\mathcal{P}$ takes the exact same branch/loop decisions on $D_1$ and $D_2$, so $\mathcal{P}$ halts on $D_1$ if and only if $\mathcal{P}$ halts on $D_2$.
3. Upon halting, the output relation satisfies $R_{\mathrm{out}}^{(D_2)} = \Phi(R_{\mathrm{out}}^{(D_1)})$. In particular, $\mathcal{P}(D_2) = \emptyset \iff \mathcal{P}(D_1) = \emptyset$ (and $\mathcal{P}(D_2) = (\mathbb{R}^n \times \mathbb{R})^k \iff \mathcal{P}(D_1) = (\mathbb{R}^n \times \mathbb{R})^k$).

*(The same isomorphism property holds for every formula of $\mathrm{SO}(\Pi, \sigma)$ or $\mathcal{L}_{\infty,\omega}(\Pi, \sigma)$.)*

---

## Step 2. Separating Databases $D_1$ and $D_2$

Fix a relation symbol $R \in \sigma$ of arity $r \ge 1$. Define two spatio-temporal databases $D_1, D_2$ over $\sigma$ by setting $S^{D_1} = S^{D_2} := \emptyset$ for every $S \in \sigma \setminus \{R\}$, and
$$R^{D_1} := \Bigl\{\bigl((t\mathbf{e}_1, t), \dots, (t\mathbf{e}_1, t)\bigr) \in (\mathbb{R}^n \times \mathbb{R})^r : t \in [0, 1]\Bigr\},$$
$$R^{D_2} := \Bigl\{\bigl((\mathbf{0}, t), \dots, (\mathbf{0}, t)\bigr) \in (\mathbb{R}^n \times \mathbb{R})^r : t \in [0, 1]\Bigr\}.$$
Both are semi-algebraic, defined by quantifier-free polynomial formulas with integer coefficients:
- $R^{D_1}$: $\bigl(\bigwedge_{j=1}^r (x_{j,1} - t_j = 0 \land \bigwedge_{i=2}^n x_{j,i} = 0 \land t_j = t_1)\bigr) \land 0 \le t_1 \land t_1 \le 1$;
- $R^{D_2}$: $\bigl(\bigwedge_{j=1}^r (\bigwedge_{i=1}^n x_{j,i} = 0 \land t_j = t_1)\bigr) \land 0 \le t_1 \land t_1 \le 1$.

Moreover, $\Phi(t\mathbf{e}_1, t) = (\mathbf{0}, t)$ for all $t \in [0, 1]$, so $\Phi(D_1) = D_2$.

**Lemma 2.** $D_1$ and $D_2$ are **not** $(\mathcal{A}_{st}^f, \mathcal{A}_t)$-isomorphic, and hence not $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-isomorphic for any of the 12 groups.

*Proof.* Suppose for contradiction that there exists $f = (f_{st}, f_t) \in (\mathcal{A}_{st}^f, \mathcal{A}_t)$ with $f(D_1) = D_2$, writing $f(\mathbf{x}, t) = (A(t)\mathbf{x} + \mathbf{b}(t), f_t(t))$. Then for every $t \in [0, 1]$, since $((t\mathbf{e}_1, t), \dots, (t\mathbf{e}_1, t)) \in R^{D_1}$, its image has spatial part $\mathbf{0}$ in the first point coordinate:
$$A(t)(t\mathbf{e}_1) + \mathbf{b}(t) = \mathbf{0} \qquad \text{for all } t \in [0, 1].$$
Because $f \in (\mathcal{A}_{st}^f, \mathcal{A}_t)$, the pair $(A(t), \mathbf{b}(t))$ takes only finitely many values as $t$ ranges over the infinite set $[0, 1]$. By the pigeonhole principle, there exist two distinct times $t_1, t_2 \in [0, 1]$ ($t_1 \neq t_2$) sharing the same pair $(A_0, \mathbf{b}_0) = (A(t_1), \mathbf{b}(t_1)) = (A(t_2), \mathbf{b}(t_2))$. Subtracting the two equations gives
$$(t_1 - t_2)\, A_0 \mathbf{e}_1 = \mathbf{0}.$$
Since $t_1 - t_2 \neq 0$, we get $A_0 \mathbf{e}_1 = \mathbf{0}$, contradicting invertibility of $A_0 \in \mathrm{GL}_n(\mathbb{R})$. $\square$

---

## Step 3. The Computable $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-Generic Query $Q$

For any fixed group $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ among the 12 groups and any output arity $k \ge 0$, define the total query $Q$ on spatio-temporal databases $D$ over $\sigma$ by:
$$Q(D) := \begin{cases} (\mathbb{R}^n \times \mathbb{R})^k & \text{if } D \text{ is } (\mathcal{F}_{st}^f, \mathcal{F}_t)\text{-isomorphic to } D_2, \\ \emptyset & \text{otherwise.} \end{cases}$$
*(For $k = 0$, interpret $(\mathbb{R}^n \times \mathbb{R})^0 = \{()\}$ as boolean true and $\emptyset$ as boolean false.)*

**Lemma 3 (Genericity & separation).** $Q$ is $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-generic, with $Q(D_2) = (\mathbb{R}^n \times \mathbb{R})^k$ and $Q(D_1) = \emptyset$.

*Proof.* Let $h \in (\mathcal{F}_{st}^f, \mathcal{F}_t)$ and let $D$ be any database over $\sigma$. Because $(\mathcal{F}_{st}^f, \mathcal{F}_t)$ is a group (closed under composition and inverses), $h(D)$ is $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-isomorphic to $D_2$ if and only if $D$ is. Thus $Q(h(D)) = Q(D)$. Since $h$ is a bijection of $\mathbb{R}^n \times \mathbb{R}$, both $(\mathbb{R}^n \times \mathbb{R})^k$ and $\emptyset$ are fixed setwise by $h$, so $h(Q(D)) = Q(D) = Q(h(D))$. Finally, $Q(D_2) = (\mathbb{R}^n \times \mathbb{R})^k$ (witnessed by $\mathrm{id}$) and $Q(D_1) = \emptyset$ by Lemma 2. $\square$

**Lemma 4 (Turing computability).** $Q$ is total Turing computable (in the sense of `Remark~\ref{remark-datastructure}`, `L390–395`).

*Proof.* Let $D$ be given by quantifier-free formulas $(\varphi_S)_{S \in \sigma}$ in $\mathrm{FO}(+, \times, <, 0, 1)$. Define the first-point projection formula
$$\psi(\mathbf{x}, t) := \exists \mathbf{x}_2, t_2, \dots, \mathbf{x}_r, t_r : \varphi_R(\mathbf{x}, t, \mathbf{x}_2, t_2, \dots, \mathbf{x}_r, t_r).$$
(If $r = 1$, simply $\psi(\mathbf{x}, t) := \varphi_R(\mathbf{x}, t)$.) Let $\theta_{\mathcal{A}_t}(t_0, t_1) := \top$, $\theta_{\mathcal{T}_t}(t_0, t_1) := (t_1 - t_0 = 1)$, and $\theta_{\mathit{Id}_t}(t_0, t_1) := (t_0 = 0 \land t_1 = 1)$.

Consider the conjunction $\Psi_D$ of the following four closed first-order sentences over $(\mathbb{R}, +, \times, <, 0, 1)$:
- **(i) Empty non-$R$ relations & diagonal $R$:**
  $$\Bigl(\bigwedge_{S \in \sigma \setminus \{R\}} \neg \exists \vec{z} : \varphi_S(\vec{z})\Bigr) \;\land\; \Bigl(\forall \mathbf{x}_1, t_1, \dots, \mathbf{x}_r, t_r : \varphi_R(\mathbf{x}_1, t_1, \dots, \mathbf{x}_r, t_r) \implies \bigwedge_{j=2}^r (\mathbf{x}_j = \mathbf{x}_1 \land t_j = t_1)\Bigr).$$
- **(ii) Time domain matches $f_t^{-1}([0, 1])$:**
  $$\exists t_0, t_1 : \Bigl(t_0 < t_1 \;\land\; \theta_{\mathcal{F}_t}(t_0, t_1) \;\land\; \forall t : \bigl((\exists \mathbf{x} : \psi(\mathbf{x}, t)) \iff (t_0 \le t \land t \le t_1)\bigr)\Bigr).$$
- **(iii) Singleton snapshots:**
  $$\forall t, \mathbf{x}, \mathbf{x}' : \bigl((\psi(\mathbf{x}, t) \land \psi(\mathbf{x}', t)) \implies \mathbf{x} = \mathbf{x}'\bigr).$$
- **(iv) Finite spatial image:**
  $$\bigwedge_{i=1}^n \neg \exists a, b : \Bigl(a < b \;\land\; \forall u : \bigl((a < u \land u < b) \implies \exists \mathbf{x}, t : (\psi(\mathbf{x}, t) \land x_i = u)\bigr)\Bigr).$$

We claim that $D \cong_{(\mathcal{F}_{st}^f, \mathcal{F}_t)} D_2$ if and only if $(\mathbb{R}, +, \times, <, 0, 1) \models \Psi_D$.
- **($\implies$)** Suppose $f = (f_{st}, f_t) \in (\mathcal{F}_{st}^f, \mathcal{F}_t)$ satisfies $f(D) = D_2$, with $f(\mathbf{x}, t) = (A(t)\mathbf{x} + \mathbf{b}(t), f_t(t))$. Since $f$ is a bijection acting componentwise on tuples, $f(D) = D_2$ immediately implies (i). Because $f_t \in \mathcal{F}_t$ is a strictly increasing affine bijection mapping $\pi_t(\psi)$ onto $\pi_t(D_2) = [0, 1]$, setting $t_0 := f_t^{-1}(0)$ and $t_1 := f_t^{-1}(1)$ gives $t_0 < t_1$, $\pi_t(\psi) = [t_0, t_1]$, and $\theta_{\mathcal{F}_t}(t_0, t_1)$ (if $f_t(t) = t + c$ then $t_1 - t_0 = 1$; if $f_t = \mathrm{id}$ then $t_0 = 0, t_1 = 1$), giving (ii). Because each spatial map $\mathbf{x} \mapsto A(t)\mathbf{x} + \mathbf{b}(t)$ is a bijection and each snapshot of $D_2$ on $[0, 1]$ is a singleton, (iii) holds; write $\mathbf{g}(t)$ for the unique $\mathbf{x} \in \mathbb{R}^n$ with $\psi(\mathbf{x}, t)$ ($t \in [t_0, t_1]$). For every $t \in [t_0, t_1]$, $A(t)\mathbf{g}(t) + \mathbf{b}(t) = \mathbf{0}$, so $\mathbf{g}(t) = -A(t)^{-1}\mathbf{b}(t)$. Since $(A(t), \mathbf{b}(t))$ takes only finitely many values, the image $\mathbf{g}([t_0, t_1])$ is finite, hence each coordinate projection $\{g_i(t) : t \in [t_0, t_1]\}$ is finite and cannot contain any open interval $(a, b)$ with $a < b$, giving (iv).
- **($\impliedby$)** Assume $(\mathbb{R}, +, \times, <, 0, 1) \models \Psi_D$. Let $t_0 < t_1$ witness (ii). Define $f_t \in \mathcal{F}_t$ by:
  - $f_t(t) := (t - t_0)/(t_1 - t_0)$ if $\mathcal{F}_t = \mathcal{A}_t$ (strictly increasing affine bijection since $t_1 - t_0 > 0$, mapping $[t_0, t_1] \to [0, 1]$);
  - $f_t(t) := t - t_0$ if $\mathcal{F}_t = \mathcal{T}_t$ (since $t_1 - t_0 = 1$, mapping $[t_0, t_1] \to [0, 1]$);
  - $f_t(t) := t$ if $\mathcal{F}_t = \mathit{Id}_t$ (since $t_0 = 0, t_1 = 1$).

  By (ii)–(iii), $\psi$ is the graph of a function $\mathbf{g} : [t_0, t_1] \to \mathbb{R}^n$. For each $i \in \{1, \dots, n\}$, the $i$-th coordinate projection $S_i := \{u \in \mathbb{R} : \exists \mathbf{x}, t \, (\psi(\mathbf{x}, t) \land x_i = u)\}$ is definable in $\mathrm{FO}(\mathbb{R}, +, \times, <, 0, 1)$. By Tarski–Seidenberg quantifier elimination, $S_i$ is defined by a quantifier-free polynomial formula in one variable $u$, and since every nonzero polynomial in $\mathbb{R}[u]$ has finitely many roots, $S_i$ is a **finite union of singletons and open intervals**. By (iv), $S_i$ contains no nonempty open interval $(a, b)$, so $S_i$ is **finite**. Therefore $\mathbf{g}([t_0, t_1]) \subseteq S_1 \times \dots \times S_n$ is **finite**; write $\mathbf{g}([t_0, t_1]) = \{\mathbf{p}_1, \dots, \mathbf{p}_K\}$ with distinct $\mathbf{p}_1, \dots, \mathbf{p}_K$ ($K \ge 1$).

  Define $f(\mathbf{x}, t) := (\mathbf{x} + \mathbf{b}(t), f_t(t))$, where $\mathbf{b}(t) := -\mathbf{p}_j$ if $t \in [t_0, t_1]$ and $\mathbf{g}(t) = \mathbf{p}_j$, and $\mathbf{b}(t) := \mathbf{0}$ if $t \notin [t_0, t_1]$. Note that:
  - Each spatial map is a pure translation ($A(t) = I_n$), and $\mathbf{b}(t)$ takes at most $K + 1$ values.
  - Moreover, for each $j \in \{1, \dots, K\}$, the piece $E_j := \{t \in \mathbb{R} : \psi(\mathbf{p}_j, t)\}$ is definable by a one-variable formula over $(\mathbb{R}, +, \times, <, 0, 1)$ (with real parameters $\mathbf{p}_j$), so by Tarski–Seidenberg QE (o-minimality) each $E_j$ — and likewise $\mathbb{R} \setminus [t_0, t_1]$ — is a **finite union of singletons and open intervals**.
  - Hence $f \in (\mathcal{T}_{st}^f, \mathcal{F}_t) \subseteq (\mathcal{F}_{st}^f, \mathcal{F}_t)$ under both readings of piecewise constancy!
  - By (i) and $f_t([t_0, t_1]) = [0, 1]$, we have $f(R^D) = \{((\mathbf{0}, f_t(t)), \dots, (\mathbf{0}, f_t(t))) : t \in [t_0, t_1]\} = R^{D_2}$ and $f(S^D) = \emptyset = S^{D_2}$ for all $S \in \sigma \setminus \{R\}$. Thus $D \cong_{(\mathcal{F}_{st}^f, \mathcal{F}_t)} D_2$.

Finally, $\Psi_D$ is effectively constructed from $(\varphi_S)_{S \in \sigma}$, and its truth over $(\mathbb{R}, +, \times, <, 0, 1)$ is Turing decidable by Tarski's quantifier-elimination algorithm (Tarski 1951). Outputting the formula `0 = 0` when $\Psi_D$ holds and `1 = 0` otherwise computes $Q(D)$ on every input database. $\square$

---

## Proof of the Theorem

Suppose for contradiction that some program $\mathcal{P}$ in $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ computes $Q$. By Lemma 3, $\mathcal{P}$ halts on both $D_1$ and $D_2$, with $\mathcal{P}(D_2) = (\mathbb{R}^n \times \mathbb{R})^k$ and $\mathcal{P}(D_1) = \emptyset$. By Corollary 1 (since $\Phi(D_1) = D_2$), we must have $\mathcal{P}(D_2) = \Phi(\mathcal{P}(D_1)) = \Phi(\emptyset) = \emptyset$, a contradiction since $(\mathbb{R}^n \times \mathbb{R})^k \neq \emptyset$. $\square$

---

## Scope Remark (Point-Based vs. Non-Point-Based Languages)

1. This result completely resolves the open question of `cs/0503012` for **every** point-based language $\mathrm{FO}(\Pi, \sigma) + \mathrm{While}$ — the sole language family defined in Section 5 (`L2211–2232`) — confirming and strictly strengthening the suspicion in `L2890–2894` (no finite *or* infinite set $\Pi$ of invariant finitary point predicates suffices, nor does adding full second-order or infinitary quantifiers $\mathcal{L}_{\infty,\omega}$).
2. We do **not** claim impossibility for *non-point-based* languages (e.g., languages with built-in higher-order/relation-level primitives that inspect an entire semi-algebraic relation at once, or syntactic fragments of $\mathrm{FO}(+, \times, <, 0, 1) + \mathrm{While}$). Indeed, `L2843–2849` cites the non-first-order-definability of the graph of $\mathcal{F}_{st}^f$ as the barrier to applying `L2431–2434`'s canonization method; note further that even semi-decidability of $(\mathcal{F}_{st}^f, \mathcal{F}_t)$-isomorphism for relations of arity $r \ge 2$ with arbitrary finite partitions of $\mathbb{R}$ is non-trivial, whereas for $r = 1$ or finite-interval partitions each fixed piece count is first-order decidable via Tarski QE.
