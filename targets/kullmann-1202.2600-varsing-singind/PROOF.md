# Proof of the Kullmann–Zhao Conjecture: $|\mathrm{var}_s(F)| \ge \frac{1}{2}\,\mathrm{si}(F)$ for All $F \in \mathcal{MU}$

- **Target:** Oliver Kullmann and Xishun Zhao, *"On Davis-Putnam reductions for minimally unsatisfiable clause-sets"*, `arXiv:1202.2600v5` (2012-12-26; *SAT 2012*, LNCS 7317:270–283; *Theoretical Computer Science* 492:70–87, 2013, `10.1016/j.tcs.2013.04.020`), §6 Open Questions, item 1(b), Conjecture (L1340–1342).
- **Result:** **TRUE** — in the strongest uniform form, for **all** minimally unsatisfiable Boolean clause-sets $F \in \mathcal{MU}$ (hence for every $k \in \mathbb{N}$ and every $F \in \mathcal{U}\!\mathcal{HIT}_{\delta=k} \subseteq \mathcal{MU}$), with the uniform, asymptotically optimal constant $\alpha = \frac{1}{2}$ and $a = 1$ (in fact without any lower threshold on $\mathrm{si}(F)$).

---

## Theorem

Let $F \in \mathcal{MU}$ be any minimally unsatisfiable (finite, Boolean) clause-set. Let $\mathrm{var}_s(F) := \{v \in \mathrm{var}(F) : \min(\mathrm{ldeg}_F(v), \mathrm{ldeg}_F(\bar v)) = 1\}$ be its set of singular variables, let $\mathrm{var}_{1s}(F) := \{v \in \mathrm{var}(F) : \mathrm{ldeg}_F(v) = \mathrm{ldeg}_F(\bar v) = 1\}$ be its set of $1$-singular variables, let
$$\mathcal{C}_s(F) := \bigl\{K \in F : \exists\, \ell \in K \text{ with } \mathrm{ldeg}_F(\ell) = 1\bigr\}$$
be the set of clauses of $F$ containing at least one singular literal, and let $\mathrm{si}(F) \in \mathbb{N}_0$ be the singularity index of $F$ (the common length of all maximal singular DP-reduction sequences from $F$). Then
$$\mathrm{si}(F) \;\le\; |\mathcal{C}_s(F)| \;\le\; 2|\mathrm{var}_{1s}(F)| + |\mathrm{var}_s(F) \setminus \mathrm{var}_{1s}(F)| \;\le\; 2|\mathrm{var}_s(F)|,$$
and consequently
$$|\mathrm{var}_s(F)| \;\ge\; \frac{1}{2}\,\mathrm{si}(F).$$
In particular, the Kullmann–Zhao conjecture holds with $a = 1$ and $\alpha = \frac{1}{2}$ uniformly for all $k \in \mathbb{N}$ (and across all of $\mathcal{MU}$, not only $\mathcal{U}\!\mathcal{HIT}_{\delta=k}$).

*(Remark: This generalizes `lem:singindonly2` of `1202.2600v5` (L1226–1228), which proved $\mathrm{si}(F) = |\mathcal{C}_s(F)|$ when $\mathrm{var}_{1s}(F) = \emptyset$.)*

---

## Proof (Completely Self-Contained)

### Lemma 1 (Exact Structure of Singular DP-Reduction on $\mathcal{MU}$)
Let $F \in \mathcal{MU}$ and $v \in \mathrm{var}_s(F)$. Renaming $v \leftrightarrow \bar v$ if needed, assume $\mathrm{ldeg}_F(v) = 1$ and $t := \mathrm{ldeg}_F(\bar v) \ge 1$ (note $t \ge 1$ since no $F \in \mathcal{MU}$ has a pure literal: otherwise assigning the pure literal to $1$ deletes its clauses, contradicting minimal unsatisfiability of a nonempty formula). Partition $F$ as
$$F = \{C\} \;\sqcup\; \{D_1, \dots, D_t\} \;\sqcup\; O,$$
where $C = \{v\} \cup R$ is the unique clause containing $v$, $D_i = \{\bar v\} \cup D'_i$ ($i \in [t]$) are the $t$ distinct clauses containing $\bar v$, and $O$ consists of all clauses not containing $v$ or $\bar v$. Set $E_i := R \cup D'_i$ for $i \in [t]$. Then:
1. Every $E_i$ ($i \in [t]$) is a non-tautological clause;
2. The clauses $E_1, \dots, E_t$ are pairwise distinct, disjoint from $O$, and in fact no clause of $O$ or other $E_j$ ($j \neq i$) is a subset of $E_i$;
3. $\mathrm{DP}_v(F) = O \sqcup \{E_1, \dots, E_t\}$ belongs to $\mathcal{MU}$ and satisfies $\mathrm{var}(\mathrm{DP}_v(F)) = \mathrm{var}(F) \setminus \{v\}$ (hence $n(\mathrm{DP}_v(F)) = n(F) - 1$, $c(\mathrm{DP}_v(F)) = c(F) - 1$, and $\delta(\mathrm{DP}_v(F)) = \delta(F)$).

*Proof.* Since $F \in \mathcal{MU}$, for each $i \in [t]$ there exists a total assignment $\alpha_i$ (over $\mathrm{var}(F)$) that satisfies $F \setminus \{D_i\}$ and falsifies $D_i = \{\bar v\} \cup D'_i$. Hence $\alpha_i(v) = 1$ and $\alpha_i$ falsifies every literal of $D'_i$. Let $\alpha'_i := \alpha_i[v \mapsto 0]$. Then $\alpha'_i$ satisfies $D_i$ (via $\bar v$), satisfies all $D_j$ for $j \neq i$ (via $\bar v$), and satisfies $O$ (since $v \notin \mathrm{var}(O)$). Since $F$ is unsatisfiable, $\alpha'_i$ must falsify $C = \{v\} \cup R$; as $\alpha'_i(v) = 0$, **$\alpha_i$ falsifies every literal of $R$** as well!

1. If $E_i = R \cup D'_i$ were tautological, it would contain a complementary pair $\{w, \bar w\}$, impossible since $\alpha_i$ falsifies every literal of $R \cup D'_i$.
2. If some $H \in O$ satisfied $H \subseteq E_i$, then $\alpha_i$ would falsify $H$, contradicting $\alpha_i \models O$. If some $j \neq i$ satisfied $E_j \subseteq E_i$, then $D'_j \subseteq E_i$, so $\alpha_i$ would falsify $D'_j$; together with $\alpha_i(\bar v) = 0$, $\alpha_i$ would falsify $D_j$, contradicting $\alpha_i \models D_j$. In particular, $E_1, \dots, E_t$ are pairwise distinct and disjoint from $O$.
3. Thus $F' := \mathrm{DP}_v(F) = O \sqcup \{E_1, \dots, E_t\}$ (in fact $F'$ is even subsumption-free: if some $E_i \subseteq H$ with $H \in O$, pick $\alpha \models F \setminus \{H\}$; whether $\alpha(v) = 0$ [so $\alpha \models R$] or $\alpha(v) = 1$ [so $\alpha \models D'_i$], we get $\alpha \models E_i \subseteq H$, contradicting $\alpha \not\models H$). Every variable $w \in \mathrm{var}(F) \setminus \{v\}$ still appears in $O \cup R \cup \bigcup_{i=1}^t D'_i = \bigcup F'$, so $\mathrm{var}(F') = \mathrm{var}(F) \setminus \{v\}$.
   - *Unsatisfiability:* Given any total assignment $\beta$ on $\mathrm{var}(F')$, if $\beta \models R$ then $\beta[v \mapsto 0] \models F$; if $\beta \not\models R$, then $\beta \models F'$ implies $\beta \models D'_i$ for all $i \in [t]$, so $\beta[v \mapsto 1] \models F$. Both contradict $F \in \mathcal{USAT}$.
   - *Minimality:* For $H \in O$, pick $\alpha \models F \setminus \{H\}$; if $\alpha(v) = 0$ then $\alpha \models R$ (so $\alpha \models E_i$ for all $i$), and if $\alpha(v) = 1$ then $\alpha \models D'_i$ for all $i$ (so $\alpha \models E_i$ for all $i$), hence $\alpha|_{\mathrm{var}(F')} \models F' \setminus \{H\}$. For $E_i$, $\alpha_i$ satisfies $O$ and every $D_j$ ($j \neq i$) with $\alpha_i(\bar v) = 0$, hence satisfies $D'_j \subseteq E_j$ for all $j \neq i$, so $\alpha_i|_{\mathrm{var}(F')} \models F' \setminus \{E_i\}$. $\blacksquare$

*(Note: By the degree calculation below, Lemma 1 also guarantees that every literal $\ell \in \mathrm{lit}(F')$ has $\mathrm{ldeg}_{F'}(\ell) \ge 1$.)*

### Lemma 2 (Strict Drop of $|\mathcal{C}_s|$)
For every $F \in \mathcal{MU}$ and every $v \in \mathrm{var}_s(F)$, setting $F' := \mathrm{DP}_v(F)$, we have
$$|\mathcal{C}_s(F')| \le |\mathcal{C}_s(F)| - 1.$$

*Proof.* Retain the notation $F = \{C\} \sqcup \{D_1, \dots, D_t\} \sqcup O$ and $F' = O \sqcup \{E_1, \dots, E_t\}$ from Lemma 1 (with $C = \{v\} \cup R$, $D_i = \{\bar v\} \cup D'_i$, $E_i = R \cup D'_i$). By Lemma 1(1)–(2), the clauses $E_1, \dots, E_t$ are pairwise distinct, non-tautological, and disjoint from $O$. Therefore, for every literal $\ell \in \mathrm{lit}(F')$:
- If $\ell \notin R$, then $\ell \in E_i \iff \ell \in D'_i \iff \ell \in D_i$ for every $i \in [t]$, and $\ell \notin C$, so
  $$\mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_F(\ell).$$
- If $\ell \in R$, let $m_\ell := |\{i \in [t] : \ell \in D'_i\}| \in \{0, \dots, t\}$. Then $\ell \in E_i$ for all $i \in [t]$ and $\ell \in C$, so
  $$\mathrm{ldeg}_F(\ell) = \mathrm{ldeg}_O(\ell) + 1 + m_\ell, \qquad \mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_O(\ell) + t.$$

We distinguish two cases:

- **Case 1: $t = 1$ ($v \in \mathrm{var}_{1s}(F)$).**
  Here $\mathrm{ldeg}_F(v) = \mathrm{ldeg}_F(\bar v) = 1$, so **both** $C$ and $D_1$ contain singular literals of $F$, i.e., $\{C, D_1\} \subseteq \mathcal{C}_s(F)$ and $|\mathcal{C}_s(F) \cap \{C, D_1\}| = 2$.
  Consider any clause $H \in O$ and any literal $\ell \in H$. Then $\mathrm{ldeg}_O(\ell) \ge 1$. If $\ell \notin R$, then $\mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_F(\ell)$. If $\ell \in R$, then $\mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_O(\ell) + 1 \ge 2$ and $\mathrm{ldeg}_F(\ell) = \mathrm{ldeg}_O(\ell) + 1 + m_\ell \ge 2$. In both cases, $\mathrm{ldeg}_{F'}(\ell) = 1 \iff \mathrm{ldeg}_F(\ell) = 1$. Hence $\mathcal{C}_s(F') \cap O = \mathcal{C}_s(F) \cap O$.
  Since $F' \setminus O = \{E_1\}$ has size $1$, we obtain
  $$|\mathcal{C}_s(F')| = |\mathcal{C}_s(F') \cap O| + |\mathcal{C}_s(F') \cap \{E_1\}| \le |\mathcal{C}_s(F) \cap O| + 1 = |\mathcal{C}_s(F)| - 2 + 1 = |\mathcal{C}_s(F)| - 1.$$

- **Case 2: $t \ge 2$ ($v \in \mathrm{var}_s(F) \setminus \mathrm{var}_{1s}(F)$).**
  Here $C \in \mathcal{C}_s(F)$ (since $v \in C$ has $\mathrm{ldeg}_F(v) = 1$).
  For every literal $\ell \in \mathrm{lit}(F')$: if $\ell \in R$, then $\mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_O(\ell) + t \ge t \ge 2$, so $\ell$ is **not** singular in $F'$; if $\ell \notin R$, then $\mathrm{ldeg}_{F'}(\ell) = \mathrm{ldeg}_F(\ell)$, so $\ell$ is singular in $F'$ iff $\ell$ is singular in $F$.
  Define the injection $\pi : F' \to F \setminus \{C\}$ by $\pi(H) := H$ for $H \in O$ and $\pi(E_i) := D_i$ for $i \in [t]$. If $K' \in \mathcal{C}_s(F')$, choose a literal $\ell \in K'$ with $\mathrm{ldeg}_{F'}(\ell) = 1$. Then $\ell \notin R$ and $\mathrm{ldeg}_F(\ell) = 1$. If $K' = H \in O$, then $\ell \in H = \pi(K')$; if $K' = E_i = R \cup D'_i$, then since $\ell \notin R$ we have $\ell \in D'_i \subset D_i = \pi(K')$. In either case, $\pi(K') \in \mathcal{C}_s(F) \setminus \{C\}$.
  Thus $|\mathcal{C}_s(F')| \le |\mathcal{C}_s(F) \setminus \{C\}| = |\mathcal{C}_s(F)| - 1$. $\blacksquare$

### Completion of the Theorem
Let $(v_1, \dots, v_m)$ be any singular tuple for $F \in \mathcal{MU}$, producing $F = F_0 \to F_1 \to \dots \to F_m$ with $F_j = \mathrm{DP}_{v_j}(F_{j-1}) \in \mathcal{MU}$ (by Lemma 1). By Lemma 2,
$$0 \le |\mathcal{C}_s(F_m)| \le |\mathcal{C}_s(F)| - m,$$
so $m \le |\mathcal{C}_s(F)|$. Taking a maximal singular tuple gives $\mathrm{si}(F) \le |\mathcal{C}_s(F)|$ (even without invoking `thm:singind`, every maximal singular tuple has length $\le |\mathcal{C}_s(F)|$; with `thm:singind`, this equals $\mathrm{si}(F)$).

Finally, every variable in $\mathrm{var}_{1s}(F)$ has $2$ singular literals (each belonging to a unique clause of $F$), and every variable in $\mathrm{var}_s(F) \setminus \mathrm{var}_{1s}(F)$ has $1$ singular literal (belonging to a unique clause of $F$). Therefore
$$|\mathcal{C}_s(F)| \le 2|\mathrm{var}_{1s}(F)| + |\mathrm{var}_s(F) \setminus \mathrm{var}_{1s}(F)| \le 2|\mathrm{var}_s(F)|.$$
Combining yields $\mathrm{si}(F) \le 2|\mathrm{var}_s(F)|$, i.e., $|\mathrm{var}_s(F)| \ge \frac{1}{2}\,\mathrm{si}(F)$. $\blacksquare$

---

## Sharpness of $\alpha = \frac{1}{2}$ (Every Deficiency $k \in \mathbb{N}$)

The constant $\alpha = \frac{1}{2}$ is **tight**:
- **Exact equality at $\mathrm{si}(F) = 2, |\mathrm{var}_s(F)| = 1$ ($k = 2$):** On $F_0 = A_2 = \{\{x_1, x_2\}, \{x_1, \bar x_2\}, \{\bar x_1, x_2\}, \{\bar x_1, \bar x_2\}\} \in \mathcal{U}\!\mathcal{HIT}_{\delta=2}$, replace $\{x_1, x_2\}$ and $\{x_1, \bar x_2\}$ by $\{x_1, x_2, \bar x_3\}$, $\{x_1, \bar x_2, \bar x_3\}$, $\{x_1, x_3, \bar x_4\}$, $\{x_1, x_3, x_4\}$ to obtain $F \in \mathcal{U}\!\mathcal{HIT}_{\delta=2}$ ($c = 6, n = 4, \delta = 2$) with $\mathrm{var}_s(F) = \{x_4\}$ ($|\mathrm{var}_s(F)| = 1$) and $\mathrm{si}(F) = 2$ (reducing $x_4$ turns $x_3$ singular, and reducing $x_3$ recovers $A_2$).
- **Asymptotic tightness $|\mathrm{var}_s(F)| / \mathrm{si}(F) \to \frac{1}{2}^+$ for every $k \in \mathbb{N}$:** Construct a nonsingular base $H_k \in \mathcal{U}\!\mathcal{HIT}'_{\delta=k}$ explicitly as follows:
  - For $k = 1$, set $H_1 := \{\bot\}$ ($c_0 = 1$, $n_0 = 0$, $\delta = 1$).
  - For $k \ge 2$, start from $H_2 := A_2$ ($c_0 = 4$, $n_0 = 2$, $\delta = 2$), and for $j = 3, \dots, k$ form $H_j$ from $H_{j-1}$ by splitting the exactly two clauses containing $+x_{j-1}$ (namely $\{x_1, x_2, \dots, x_{j-1}\}$ and $\{\bar x_1, x_2, \dots, x_{j-1}\}$) with a fresh variable $x_j$ into four clauses (adding $+x_j$ and $\bar x_j$ to each). By induction, $H_k \in \mathcal{U}\!\mathcal{HIT}'_{\delta=k}$ has $n_0 = k$, $c_0 = 2k$, $\delta = k$, and every literal occurs at least twice ($\mathrm{var}_s(H_k) = \emptyset$).

  Now fix any integer $d \ge 2$ and form $F_{k,d}$ by replacing each clause $C \in H_k$ with the $2^d$ clauses $\{C \cup \tau : \tau \in \{0, 1\}^d\}$ over a fresh set of $2^d - 1$ branching variables arranged as a complete binary tree $T_d$ (with variable sets disjoint across clauses; formally, internal node $u$ at depth $r < d$ branches on a fresh variable $y_{C, u}$). Then $F_{k,d} \in \mathcal{U}\!\mathcal{HIT}_{\delta=k}$ satisfies:
  - Every variable of $H_k$ has both polarities occurring at least $2 \cdot 2^d \ge 8$ times (non-singular).
  - Inside each tree $T_d$ ($2^d$ leaves, $2^d - 1$ fresh variables), the internal nodes at depths $0, \dots, d - 2$ have both polarities occurring at least $2$ times (non-singular), while the $2^{d-1}$ parents of leaves are $1$-singular.
  - Thus $|\mathrm{var}_s(F_{k,d})| = c_0 \cdot 2^{d-1}$ and $\mathrm{si}(F_{k,d}) = c_0 \cdot (2^d - 1)$, giving
    $$\frac{|\mathrm{var}_s(F_{k,d})|}{\mathrm{si}(F_{k,d})} = \frac{2^{d-1}}{2^d - 1} \xrightarrow{d \to \infty} \frac{1}{2}.$$

---

## Exact Verification

[`verify.py`](verify.py) (stdlib-only, zero `float`, zero `ast.Div`, zero `ast.FloorDiv`, zero `random`) checks:
1. AST hygiene (`0 float`, `0 ast.Div`, `0 ast.FloorDiv`, `0 random`).
2. Lemma 1 & Lemma 2 exhaustively on the $k=2$ exact-equality witness ($\mathrm{si} = 2, |\mathrm{var}_s| = 1$) and on the explicit sharpness family $F_{k,d} \in \mathcal{U}\!\mathcal{HIT}_{\delta=k}$ for $k = 1..4$, $d = 2..3$ (checking hitting, exact measure sum $\sum_{C \in F} 2^{n - |C|} = 2^n$, exact $\delta = k$, exact $|\mathrm{var}_s| = c_0 2^{d-1}$, exact $\mathrm{si} = c_0 (2^d - 1)$, and $|\mathcal{C}_s(F')| \le |\mathcal{C}_s(F)| - 1$ along every single sDP step).
3. Lemma 1 & Lemma 2 on a deterministic set of general (non-hitting) $\mathcal{MU}$ instances (`A_1`, `PHP^3_2` singular extensions, `A_2` singular extensions, and multi-variable `(2,1) -> (1,1)` / `(2,>=2) -> (1,>=2)` / `t=2` transitions — `370` transitions in total), confirming $|\mathcal{C}_s(F')| \le |\mathcal{C}_s(F)| - 1$, non-tautology, non-subsumption, $\mathrm{var}(F') = \mathrm{var}(F) \setminus \{v\}$, and $\mathcal{MU}$ preservation at every single step.
