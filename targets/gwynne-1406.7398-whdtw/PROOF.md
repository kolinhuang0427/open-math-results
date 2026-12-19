# Proof of Gwynne–Kullmann Conjecture `conj:whdtw` ($\mathrm{awid}(F) \le \mathrm{tw}^*(F)$)

**Status label:** Written proof, internally verified on finite cases by exact integer-only computation (`verify.py`); not peer-reviewed.

**Primary source:** Matthew Gwynne and Oliver Kullmann, *"A framework for good SAT translations, with applications to CNF representations of XOR constraints"*, `arXiv:1406.7398v2` (2014-08-29), Subsection 11.1, Conjecture `conj:whdtw` (`main.tex`, lines 3324–3326):

> **Conjecture (`conj:whdtw`).** For $F \in \mathcal{CLS}$ holds $\mathrm{awid}(F) \le \mathrm{tw}^*(F)$.

*(In the LaTeX source of `arXiv:1406.7398v2`, the macros `\whardness`, `\twidthin`, and `\res` expand to `\mathrm{awid}` (line 1198), `\mathrm{tw}^*` (line 1768), and `\diamond` (line 1169), respectively.)*

**Theorem.** Conjecture `conj:whdtw` is **true**: for every finite clause-set $F \in \mathcal{CLS}$,
$$\mathrm{awid}(F) \le \mathrm{tw}^*(F).$$
Moreover, the inequality is sharp for every $w \in \mathbb{N}_0$, and for every $F \in \mathcal{USAT}$ with $w := \mathrm{tw}^*(F)$ the empty clause is derived by a restricted $w$-resolution procedure that only stores clauses of length at most $w$ (resolving input clauses of $F$ sequentially against stored clauses of length at most $w$, without retaining resolvents of length exceeding $w$).

---

## 1. Definitions (Matching `arXiv:1406.7398v2`)

We recall the exact definitions from `arXiv:1406.7398v2` (`main.tex`, §§2.1–2.4, §3.2, and §11.1):

1. **Clauses and clause-sets (L1973–1981).** Let $\mathcal{VA}$ be an infinite set of variables and $\mathcal{LIT} = \mathcal{VA} \sqcup \{\overline{v} : v \in \mathcal{VA}\}$ the set of literals, equipped with the fixed-point-free involution $\overline{\overline{x}} = x$ and underlying-variable map $\mathrm{var}(v) = \mathrm{var}(\overline{v}) = v$. For $L \subseteq \mathcal{LIT}$, write $\overline{L} := \{\overline{x} : x \in L\}$, and for $U \subseteq \mathcal{VA}$, write $\mathrm{lit}(U) := U \cup \overline{U}$.
   - A *clause* $C \in \mathcal{CL}$ is a finite complement-free subset $C \subset \mathcal{LIT}$ (i.e., $C \cap \overline{C} = \emptyset$). Set $\bot := \emptyset \in \mathcal{CL}$. For $k \in \mathbb{N}_0$, let $\mathcal{CL}_{\le k} := \{C \in \mathcal{CL} : |C| \le k\}$.
   - A *clause-set* $F \in \mathcal{CLS}$ is a finite subset of $\mathcal{CL}$. Set $\top := \emptyset \in \mathcal{CLS}$, $\mathrm{var}(C) := \{\mathrm{var}(x) : x \in C\}$ (so $|\mathrm{var}(C)| = |C|$), and $\mathrm{var}(F) := \bigcup_{C \in F} \mathrm{var}(C)$.

2. **Partial assignments (L1998–2000).** A *partial assignment* $\varphi \in \mathcal{PASS}$ is a map $\varphi : U \to \{0, 1\}$ for a finite subset $U \subset \mathcal{VA}$; write $\mathrm{var}(\varphi) := U$ and extend $\varphi$ to $\mathrm{lit}(U)$ via $\varphi(\overline{v}) := 1 - \varphi(v)$. Define $\mathcal{TASS}(U) := \{\varphi \in \mathcal{PASS} : \mathrm{var}(\varphi) = U\}$. For a literal $x \in \mathcal{LIT}$ with $\mathrm{var}(x) \notin \mathrm{var}(\varphi)$, write $\varphi \cup \langle x \mapsto 1 \rangle \in \mathcal{PASS}$ for the extension of $\varphi$ mapping $\mathrm{var}(x)$ to $1$ if $x \in \mathcal{VA}$ and to $0$ if $x \in \overline{\mathcal{VA}}$ (so the extension evaluates $x$ to $1$ and $\overline{x}$ to $0$).
   - To each $\varphi \in \mathcal{PASS}$ associate its *falsified-literal clause*
     $$E_\varphi := \{x \in \mathrm{lit}(\mathrm{var}(\varphi)) : \varphi(x) = 0\} \in \mathcal{CL}.$$
     Clearly $E_\varphi$ is complement-free, $\mathrm{var}(E_\varphi) = \mathrm{var}(\varphi)$, and $|E_\varphi| = |\mathrm{var}(\varphi)|$. Moreover, $\overline{E_\varphi} = \{x \in \mathrm{lit}(\mathrm{var}(\varphi)) : \varphi(x) = 1\}$.
   - The application of $\varphi$ to $F \in \mathcal{CLS}$ is
     $$\varphi * F := \{C \setminus E_\varphi : C \in F,\; C \cap \overline{E_\varphi} = \emptyset\} \in \mathcal{CLS},$$
     removing every clause containing a literal evaluated to $1$ by $\varphi$ and deleting all literals evaluated to $0$ by $\varphi$ from the remaining clauses.
   - Set $\mathcal{SAT} := \{F \in \mathcal{CLS} : \exists\, \varphi \in \mathcal{PASS},\; \varphi * F = \top\}$ and $\mathcal{USAT} := \mathcal{CLS} \setminus \mathcal{SAT}$.

3. **Resolution and asymmetric width (L2048, L2111–2117).** Two clauses $C, D \in \mathcal{CL}$ are *resolvable* iff $|C \cap \overline{D}| = 1$; writing $C \cap \overline{D} = \{x\}$, their *resolvent* is $C \diamond D := (C \cup D) \setminus \{x, \overline{x}\} \in \mathcal{CL}$. Since $C$ and $D$ are complement-free with $x \in C$ and $\overline{x} \in D$, we have $\overline{x} \notin C$ and $x \notin D$, so $C \diamond D = (C \setminus \{x\}) \cup (D \setminus \{\overline{x}\})$, and $C \diamond D$ is complement-free.
   - A *resolution tree* $T : F \vdash C$ is a finite full binary tree whose leaves are labeled by clauses in $F$, whose internal nodes are labeled by $C_1 \diamond C_2$ where $C_1, C_2$ are the (resolvable) labels of its two children, and whose root is labeled by $C$.
   - For $k \in \mathbb{N}_0$, a *$k$-resolution tree* is a resolution tree in which every internal node $C_1 \diamond C_2$ satisfies $|C_1| \le k$ or $|C_2| \le k$ (the lengths of the other parent and of the resolvent are unrestricted).
   - For $F \in \mathcal{USAT}$, $\mathrm{awid}(F) \in \mathbb{N}_0$ is the minimum $k \in \mathbb{N}_0$ such that there exists a $k$-resolution tree $T : F \vdash \bot$.
   - For $F = \top$, $\mathrm{awid}(\top) := 0$.
   - For $F \in \mathcal{SAT} \setminus \{\top\}$, $\mathrm{awid}(F) := \max\{\mathrm{awid}(\varphi * F) : \varphi \in \mathcal{PASS},\; \varphi * F \in \mathcal{USAT}\}$.

4. **Incidence graph and incidence treewidth (L3119, L3300, L3319).** For $F \in \mathcal{CLS}$, the *incidence graph* $B(F)$ is the finite simple bipartite graph with vertex set $V(B(F)) := V_F \sqcup C_F$, where $V_F := \{0\} \times \mathrm{var}(F)$ and $C_F := \{1\} \times F$ are disjoint copies of $\mathrm{var}(F)$ and $F$ (so distinct clauses in $F$ with the same underlying variable set remain distinct vertices, matching Example `exp:tw` at L3316–3319 and Szeider, HBSAT §13.5), and edge set
   $$E(B(F)) := \big\{\{(0, v), (1, C)\} : v \in \mathrm{var}(F),\; C \in F,\; v \in \mathrm{var}(C)\big\}.$$
   To avoid clutter, we suppress the tags $0, 1$ and write $v \in V_F$ and $C \in C_F$, always keeping $V_F$ and $C_F$ disjoint.
   - A *tree decomposition* of a finite graph $G = (V, E)$ is a pair $(T, (B_t)_{t \in V(T)})$, where $T$ is a finite nonempty tree and $B_t \subseteq V$ for each $t \in V(T)$, satisfying:
     - **(T1)** $\bigcup_{t \in V(T)} B_t = V$;
     - **(T2)** for every edge $\{u, u'\} \in E$, there exists $t \in V(T)$ with $\{u, u'\} \subseteq B_t$;
     - **(T3)** for every vertex $u \in V$, the subgraph $T[X_u]$ induced by $X_u := \{t \in V(T) : u \in B_t\}$ is connected (and nonempty by (T1)).
   - The *width* of $(T, (B_t)_{t \in V(T)})$ is $\max_{t \in V(T)} |B_t| - 1$, and $\mathrm{tw}(G)$ is the minimum width over all tree decompositions of $G$ (for the empty graph $G = (\emptyset, \emptyset)$ corresponding to $F = \top$, `main.tex` L3119 specifies $\mathrm{tw}^*(F) \in \mathbb{N}_0$ with $\mathrm{tw}(K_{0,0}) = \min(0, 0) = 0$; for every $F \neq \top$, $V(B(F)) \neq \emptyset$ so every tree decomposition has width in $\mathbb{N}_0$).
   - Define $\mathrm{tw}^*(F) := \mathrm{tw}(B(F)) \in \mathbb{N}_0$.

---

## 2. Three Lemmas

### Lemma 1 (Short-clause closure properties of $w$-resolution)

Let $F \in \mathcal{CLS}$ and $w \in \mathbb{N}_0$. Let
$$\mathcal{R}_w(F) := \{C \in \mathcal{CL} : \text{there exists a } w\text{-resolution tree } T : F \vdash C\}, \qquad \mathcal{S}_w(F) := \mathcal{R}_w(F) \cap \mathcal{CL}_{\le w}.$$
Then $\mathcal{S} := \mathcal{S}_w(F) \subseteq \mathcal{CL}_{\le w}$ satisfies the following three closure properties:

- **(S1)** $F \cap \mathcal{CL}_{\le w} \subseteq \mathcal{S}$.
- **(S2)** If $D_0, D_1 \in \mathcal{S}$ are resolvable and $|D_0 \diamond D_1| \le w$, then $D_0 \diamond D_1 \in \mathcal{S}$.
- **(S3)** Let $C \in F$ and $E \in \mathcal{CL}_{\le w}$ satisfy $C \cap \overline{E} = \emptyset$. Suppose that for every $x \in C \setminus E$ there exists $D_x \in \mathcal{S}$ with $\overline{x} \in D_x$ and $D_x \setminus \{\overline{x}\} \subseteq E$. Then
  $$R := (C \cap E) \cup \bigcup_{x \in C \setminus E} (D_x \setminus \{\overline{x}\})$$
  belongs to $\mathcal{S}$.

*Proof.* Note first that $F \subseteq \mathcal{R}_w(F)$ via single-leaf resolution trees (which have no internal nodes, so the $w$-resolution condition holds vacuously), and that whenever $C_1, C_2 \in \mathcal{R}_w(F)$ are resolvable with $\min(|C_1|, |C_2|) \le w$, joining $w$-resolution trees $T_1 : F \vdash C_1$ and $T_2 : F \vdash C_2$ under a new root labeled $C_1 \diamond C_2$ gives a $w$-resolution tree $T : F \vdash C_1 \diamond C_2$, so $C_1 \diamond C_2 \in \mathcal{R}_w(F)$.

- **(S1)** follows immediately from $F \subseteq \mathcal{R}_w(F)$.
- **(S2):** If $D_0, D_1 \in \mathcal{S}$ are resolvable, then $D_0, D_1 \in \mathcal{R}_w(F)$ and $|D_0| \le w$, so $D_0 \diamond D_1 \in \mathcal{R}_w(F)$; since $|D_0 \diamond D_1| \le w$, we have $D_0 \diamond D_1 \in \mathcal{S}$.
- **(S3):** Put $C' := C \setminus E$. If $C' = \emptyset$, then $C \subseteq E$, so $|C| \le |E| \le w$ and $R = C \cap E = C \in \mathcal{S}$ by (S1).

  Assume now that $m := |C'| \ge 1$, and enumerate $C' = \{x_1, \dots, x_m\}$ (all pairwise distinct). For every $x \in C'$, we have $\mathrm{var}(x) \notin \mathrm{var}(E)$: indeed, $x \notin E$ by definition of $C'$, and $\overline{x} \notin E$ because $C \cap \overline{E} = \emptyset$.

  For each $i \in \{0, 1, \dots, m\}$, set
  $$U_i := (C \cap E) \cup \bigcup_{j=1}^{i} (D_{x_j} \setminus \{\overline{x_j}\}) \subseteq E, \qquad R_i := \{x_{i+1}, \dots, x_m\} \cup U_i$$
  (with $U_0 = C \cap E$ and $\{x_{m+1}, \dots, x_m\} = \emptyset$). We prove by induction on $i$ that $R_i \in \mathcal{R}_w(F)$.

  - *Base case ($i = 0$):* $R_0 = C' \cup (C \cap E) = C \in F \subseteq \mathcal{R}_w(F)$.
  - *Inductive step ($i - 1 \to i$, $1 \le i \le m$):* Assume $R_{i-1} \in \mathcal{R}_w(F)$ (hence $R_{i-1} \in \mathcal{CL}$). Write $W_i := D_{x_i} \setminus \{\overline{x_i}\} \subseteq E$, so $D_{x_i} = \{\overline{x_i}\} \cup W_i \in \mathcal{S}$ and $\overline{D_{x_i}} = \{x_i\} \cup \overline{W_i}$.

    We have $x_i \in R_{i-1}$ and $x_i \in \overline{D_{x_i}}$. Conversely, take any $y \in R_{i-1} \setminus \{x_i\}$. Since $R_{i-1} = \{x_i\} \cup \{x_{i+1}, \dots, x_m\} \cup U_{i-1}$, either:
    1. $y \in \{x_{i+1}, \dots, x_m\}$, in which case $y \neq x_i$ (as $x_1, \dots, x_m$ are distinct) and $\mathrm{var}(y) \notin \mathrm{var}(E) \supseteq \mathrm{var}(\overline{W_i})$, so $y \notin \overline{W_i}$; or
    2. $y \in U_{i-1} \subseteq E$, in which case $\mathrm{var}(y) \in \mathrm{var}(E)$ while $\mathrm{var}(x_i) \notin \mathrm{var}(E)$, so $y \neq x_i$, and $y \notin \overline{W_i}$ because $y \in E$, $\overline{W_i} \subseteq \overline{E}$, and $E \cap \overline{E} = \emptyset$.

    Thus $R_{i-1} \cap \overline{D_{x_i}} = \{x_i\}$, so $R_{i-1}$ and $D_{x_i}$ are resolvable. Since $x_i \notin \{x_{i+1}, \dots, x_m\}$ and $x_i \notin U_{i-1}$ (as $\mathrm{var}(x_i) \notin \mathrm{var}(E)$), we have $R_{i-1} \setminus \{x_i\} = \{x_{i+1}, \dots, x_m\} \cup U_{i-1}$, and therefore
    $$R_{i-1} \diamond D_{x_i} = (R_{i-1} \setminus \{x_i\}) \cup (D_{x_i} \setminus \{\overline{x_i}\}) = \{x_{i+1}, \dots, x_m\} \cup U_{i-1} \cup W_i = R_i.$$
    Because $D_{x_i} \in \mathcal{S}$, we have $|D_{x_i}| \le w$, so $\min(|R_{i-1}|, |D_{x_i}|) \le w$. As $R_{i-1}, D_{x_i} \in \mathcal{R}_w(F)$, it follows that $R_i \in \mathcal{R}_w(F)$.

  At $i = m$, we obtain $R = U_m = R_m \in \mathcal{R}_w(F)$. Since $R \subseteq E$, we have $|R| \le |E| \le w$, so $R \in \mathcal{S}$. $\square$

---

### Lemma 2 (Step-by-step rooted tree decomposition)

Let $G = (V, E)$ be a finite nonempty graph and let $w \in \mathbb{N}_0$ satisfy $\mathrm{tw}(G) \le w$. Then $G$ admits a tree decomposition $(T, (B_t)_{t \in V(T)})$ with $T$ rooted at a vertex $r \in V(T)$ such that:

1. $|B_t| \le w + 1$ for every $t \in V(T)$;
2. $B_r = \emptyset$;
3. for every parent-child pair $(t, t')$ in $T$, $|B_t \triangle B_{t'}| \le 1$, i.e., one of the following holds:
   - *(Copy)* $B_{t'} = B_t$;
   - *(Forget)* $B_{t'} = B_t \setminus \{u\}$ for some $u \in B_t$;
   - *(Introduce)* $B_{t'} = B_t \cup \{u\}$ for some $u \in V \setminus B_t$ (note that then $|B_t| = |B_{t'}| - 1 \le w$).

*Proof.* Start with a tree decomposition $(T_0, (A_q)_{q \in V(T_0)})$ of $G$ of width at most $w$, so $|A_q| \le w + 1$ for all $q \in V(T_0)$ and $V(T_0) \neq \emptyset$. Choose an arbitrary vertex $r_0 \in V(T_0)$, add a fresh vertex $r \notin V(T_0)$ joined to $r_0$ with bag $A_r := \emptyset$, and root the resulting finite tree $T_1$ at $r$ (orienting every edge from parent to child). Since $|A_r| = 0 \le w + 1$, no bags of $T_0$ were removed, and $r \notin \{q \in V(T_1) : u \in A_q\}$ for every $u \in V$, $(T_1, (A_q)_{q \in V(T_1)})$ is still a tree decomposition of $G$ with all bag sizes at most $w + 1$.

Now construct $(T, (B_t)_{t \in V(T)})$ from $(T_1, (A_q)_{q \in V(T_1)})$ by replacing each directed parent-child edge $e = (p, q)$ of $T_1$ with a directed path $\pi_e = (z_0, z_1, \dots, z_L)$ from $z_0 := p$ to $z_L := q$ (using fresh internal vertices $z_1, \dots, z_{L-1}$, pairwise disjoint across all edges $e$ and disjoint from $V(T_1)$) as follows. Enumerate $A_p \setminus A_q = \{a_1, \dots, a_s\}$ ($s \ge 0$) and $A_q \setminus A_p = \{b_1, \dots, b_d\}$ ($d \ge 0$).
- If $s = d = 0$ (so $A_p = A_q$), set $L := 1$ and keep the single edge $(p, q)$ with $B_p := A_p$, $B_q := A_q$.
- If $s + d \ge 1$, set $L := s + d$ and assign bags
  $$B_{z_i} := A_p \setminus \{a_1, \dots, a_i\} \quad (0 \le i \le s), \qquad B_{z_{s+j}} := (A_p \cap A_q) \cup \{b_1, \dots, b_j\} \quad (1 \le j \le d),$$
  noting that $B_{z_0} = A_p$, $B_{z_s} = A_p \cap A_q$, and $B_{z_L} = A_q$ (in particular, if $L = 1$, no internal vertex is added and the single edge $(p, q)$ is kept).

Because $T$ is obtained by subdividing edges of the rooted tree $T_1$, $T$ is a finite tree rooted at $r$ with $B_r = A_r = \emptyset$. Every bag along $\pi_e$ is a subset of $A_p$ or of $A_q$, so $|B_t| \le w + 1$ for all $t \in V(T)$ and $B_t \subseteq V$. Properties (T1) and (T2) hold because every original bag $A_q$ ($q \in V(T_1)$) occurs in $T$. For (T3), fix any $u \in V$ and put $X_u := \{t \in V(T) : u \in B_t\}$ and $X_u^{(1)} := \{q \in V(T_1) : u \in A_q\} \subseteq X_u$. On each path $\pi_e = (z_0, \dots, z_L)$ for $e = (p, q)$:
- if $u \in A_p \cap A_q$, then $u \in B_{z_k}$ for all $0 \le k \le L$;
- if $u = a_m \in A_p \setminus A_q$, then $\{k : u \in B_{z_k}\} = \{0, 1, \dots, m - 1\}$ (a prefix containing $p$);
- if $u = b_m \in A_q \setminus A_p$, then $\{k : u \in B_{z_k}\} = \{s + m, \dots, L\}$ (a suffix containing $q$);
- if $u \notin A_p \cup A_q$, then $\{k : u \in B_{z_k}\} = \emptyset$.

Hence every vertex of $X_u$ is joined by a path inside $X_u$ to a vertex of $X_u^{(1)}$, and every edge $(p, q)$ of $T_1[X_u^{(1)}]$ lifts to the entire path $\pi_{(p, q)}$ inside $X_u$. Since $T_1[X_u^{(1)}]$ is connected and nonempty, $T[X_u]$ is connected and nonempty. Finally, along each $\pi_e$, every consecutive pair $(z_{k-1}, z_k)$ satisfies Copy (when $s = d = 0$), Forget (when $1 \le k \le s$), or Introduce (when $s + 1 \le k \le s + d$, with $b_{k-s} \notin B_{z_{k-1}}$ because $b_{k-s} \in A_q \setminus A_p$ and $b_1, \dots, b_d$ are distinct). $\square$

---

### Lemma 3 (Consistent local witnesses yield satisfiability)

Let $F \in \mathcal{CLS} \setminus \{\top\}$ and $w \in \mathbb{N}_0$ satisfy $\mathrm{tw}^*(F) \le w$. Suppose $\mathcal{S} \subseteq \mathcal{CL}_{\le w}$ satisfies (S1)–(S3) of Lemma 1 and $\bot \notin \mathcal{S}$. Then $F \in \mathcal{SAT}$.

*Proof.* Since $F \neq \top$, the incidence graph $B(F)$ is nonempty. By Lemma 2, take a rooted step-by-step tree decomposition $(T, (B_t)_{t \in V(T)})$ of $B(F)$ rooted at $r$ with $B_r = \emptyset$, $|B_t| \le w + 1$ for all $t \in V(T)$, and every parent-child edge of type Copy, Forget, or Introduce. For each $t \in V(T)$, write $V_t := B_t \cap V_F \subseteq \mathrm{var}(F)$ and $\mathcal{C}_t := B_t \cap C_F \subseteq F$, so $|V_t| + |\mathcal{C}_t| = |B_t| \le w + 1$.

Traversing $T$ top-down from $r$ (in any order where every parent precedes all of its children), we construct at each node $t \in V(T)$ a witness map $\ell_t : \mathcal{C}_t \to \mathcal{LIT}$ and a partial assignment $\varphi_t \in \mathcal{PASS}$ satisfying:

- **(I1)** $\ell_t(C) \in C$ for every $C \in \mathcal{C}_t$;
- **(I2)** $\mathrm{var}(\varphi_t) = V_t \cup \{\mathrm{var}(\ell_t(C)) : C \in \mathcal{C}_t\}$;
- **(I3)** $\varphi_t(\ell_t(C)) = 1$ for every $C \in \mathcal{C}_t$;
- **(I4)** no clause $D \in \mathcal{S}$ satisfies $D \subseteq E_{\varphi_t}$;

together with the following agreement conditions on every parent-child edge $(t, t')$:

- **(A1)** $\ell_{t'}(C) = \ell_t(C)$ for every $C \in \mathcal{C}_t \cap \mathcal{C}_{t'}$;
- **(A2)** $\varphi_{t'}(v) = \varphi_t(v)$ for every $v \in \mathrm{var}(\varphi_t) \cap \mathrm{var}(\varphi_{t'})$.

**Base case ($t = r$).** Since $B_r = \emptyset$, we have $V_r = \mathcal{C}_r = \emptyset$. Take $\ell_r$ to be the empty function and $\varphi_r$ to be the empty partial assignment. Then (I1)–(I3) hold immediately, and $E_{\varphi_r} = \emptyset = \bot$, whose only subset is $\bot \notin \mathcal{S}$, giving (I4).

**Inductive step.** Let $(t, t')$ be a parent-child edge of $T$, and suppose $(\ell_t, \varphi_t)$ has been defined satisfying (I1)–(I4).

1. *Copy ($B_{t'} = B_t$):* Set $\ell_{t'} := \ell_t$ and $\varphi_{t'} := \varphi_t$. Properties (I1)–(I4), (A1), and (A2) hold immediately.

2. *Forget ($B_{t'} = B_t \setminus \{u\}$ for some $u \in B_t$):* Set $\ell_{t'} := \ell_t|_{\mathcal{C}_{t'}}$ and $U_{t'} := V_{t'} \cup \{\mathrm{var}(\ell_{t'}(C)) : C \in \mathcal{C}_{t'}\}$. Because $V_{t'} \subseteq V_t$, $\mathcal{C}_{t'} \subseteq \mathcal{C}_t$, and $\ell_{t'}$ restricts $\ell_t$, we have $U_{t'} \subseteq \mathrm{var}(\varphi_t)$ by (I2) at $t$. Set $\varphi_{t'} := \varphi_t|_{U_{t'}}$. Then (I1)–(I3), (A1), and (A2) follow directly, and $E_{\varphi_{t'}} \subseteq E_{\varphi_t}$ yields (I4) from (I4) at $t$.

3. *Introduce a variable ($B_{t'} = B_t \cup \{v\}$ for some $v \in V_F \setminus V_t$):* Here $V_{t'} = V_t \cup \{v\}$ and $\mathcal{C}_{t'} = \mathcal{C}_t$. Set $\ell_{t'} := \ell_t$, so (I1) and (A1) hold. Because $|B_{t'}| \le w + 1$ and $v \notin B_t$, we have $|B_t| \le w$, whence by (I2) at $t$,
   $$|E_{\varphi_t}| = |\mathrm{var}(\varphi_t)| \le |V_t| + |\mathcal{C}_t| = |B_t| \le w.$$
   - *Subcase 3a ($v \in \mathrm{var}(\varphi_t)$):* Set $\varphi_{t'} := \varphi_t$. Then $\mathrm{var}(\varphi_{t'}) = \mathrm{var}(\varphi_t) \cup \{v\} = V_{t'} \cup \{\mathrm{var}(\ell_{t'}(C)) : C \in \mathcal{C}_{t'}\}$, giving (I2), while (I3), (I4), and (A2) are immediate.
   - *Subcase 3b ($v \notin \mathrm{var}(\varphi_t)$):* For each $\varepsilon \in \{0, 1\}$, define $\varphi^{(\varepsilon)} := \varphi_t \cup \{v \mapsto \varepsilon\} \in \mathcal{PASS}$, so $E_{\varphi^{(0)}} = E_{\varphi_t} \cup \{v\}$ and $E_{\varphi^{(1)}} = E_{\varphi_t} \cup \{\overline{v}\}$.

     We claim that at least one $\varepsilon \in \{0, 1\}$ satisfies: no $D \in \mathcal{S}$ has $D \subseteq E_{\varphi^{(\varepsilon)}}$. Suppose for contradiction that there exist $D_0, D_1 \in \mathcal{S}$ with $D_0 \subseteq E_{\varphi_t} \cup \{v\}$ and $D_1 \subseteq E_{\varphi_t} \cup \{\overline{v}\}$. By (I4) at $t$, neither $D_0$ nor $D_1$ is contained in $E_{\varphi_t}$, so $v \in D_0$ with $D_0 \setminus \{v\} \subseteq E_{\varphi_t}$, and $\overline{v} \in D_1$ with $D_1 \setminus \{\overline{v}\} \subseteq E_{\varphi_t}$. Thus $v \in D_0 \cap \overline{D_1}$. Conversely, if $y \in D_0 \cap \overline{D_1}$ and $y \neq v$, then $y \in D_0 \setminus \{v\} \subseteq E_{\varphi_t}$; since $v \notin \mathrm{var}(\varphi_t) = \mathrm{var}(E_{\varphi_t})$, we have $\mathrm{var}(\overline{y}) = \mathrm{var}(y) \neq v$, so $\overline{y} \neq \overline{v}$ and hence $\overline{y} \in D_1 \setminus \{\overline{v}\} \subseteq E_{\varphi_t}$, contradicting $E_{\varphi_t} \cap \overline{E_{\varphi_t}} = \emptyset$. Therefore $D_0 \cap \overline{D_1} = \{v\}$, so $D_0$ and $D_1$ are resolvable with resolvent
     $$R := D_0 \diamond D_1 = (D_0 \setminus \{v\}) \cup (D_1 \setminus \{\overline{v}\}) \subseteq E_{\varphi_t}.$$
     Then $|R| \le |E_{\varphi_t}| \le w$, so $R \in \mathcal{S}$ by (S2), contradicting (I4) at $t$.

     Choose $\varepsilon \in \{0, 1\}$ avoiding all subsets in $\mathcal{S}$, and set $\varphi_{t'} := \varphi^{(\varepsilon)}$. Then (I2)–(I4) and (A2) hold.

4. *Introduce a clause ($B_{t'} = B_t \cup \{C\}$ for some $C \in C_F \setminus \mathcal{C}_t$):* Here $V_{t'} = V_t$ and $\mathcal{C}_{t'} = \mathcal{C}_t \cup \{C\}$. Again $|B_t| = |B_{t'}| - 1 \le w$, so by (I2) at $t$,
   $$|E_{\varphi_t}| = |\mathrm{var}(\varphi_t)| \le |V_t| + |\mathcal{C}_t| = |B_t| \le w.$$
   - *Subcase 4a ($C \cap \overline{E_{\varphi_t}} \neq \emptyset$):* Choose any $x \in C \cap \overline{E_{\varphi_t}}$ (so $\mathrm{var}(x) \in \mathrm{var}(\varphi_t)$ and $\varphi_t(x) = 1$), and set $\ell_{t'} := \ell_t \cup \{C \mapsto x\}$ and $\varphi_{t'} := \varphi_t$. Then (I1) holds ($x \in C$), (I2) holds ($\mathrm{var}(\varphi_{t'}) = \mathrm{var}(\varphi_t) \cup \{\mathrm{var}(x)\} = V_{t'} \cup \{\mathrm{var}(\ell_{t'}(C')) : C' \in \mathcal{C}_{t'}\}$), (I3) holds ($\varphi_{t'}(x) = 1$), and (I4), (A1), (A2) hold immediately.
   - *Subcase 4b ($C \cap \overline{E_{\varphi_t}} = \emptyset$):* Put $C' := C \setminus E_{\varphi_t}$. For every $x \in C'$, we have $\mathrm{var}(x) \notin \mathrm{var}(\varphi_t)$ (otherwise either $\varphi_t(x) = 0$, giving $x \in E_{\varphi_t}$, or $\varphi_t(x) = 1$, giving $x \in C \cap \overline{E_{\varphi_t}}$). Thus for each $x \in C'$, the partial assignment $\varphi^{(x)} := \varphi_t \cup \langle x \mapsto 1 \rangle \in \mathcal{PASS}$ is well-defined and satisfies $E_{\varphi^{(x)}} = E_{\varphi_t} \cup \{\overline{x}\}$.

     We claim that there exists $x \in C'$ such that no $D \in \mathcal{S}$ satisfies $D \subseteq E_{\varphi^{(x)}}$. Suppose for contradiction that no such $x$ exists. Then for every $x \in C'$, there exists $D_x \in \mathcal{S}$ with $D_x \subseteq E_{\varphi_t} \cup \{\overline{x}\}$; by (I4) at $t$, $D_x \not\subseteq E_{\varphi_t}$, so $\overline{x} \in D_x$ and $D_x \setminus \{\overline{x}\} \subseteq E_{\varphi_t}$. (If $C' = \emptyset$, this holds vacuously.) Since $E_{\varphi_t} \in \mathcal{CL}_{\le w}$ and $C \cap \overline{E_{\varphi_t}} = \emptyset$, property (S3) gives
     $$R := (C \cap E_{\varphi_t}) \cup \bigcup_{x \in C'} (D_x \setminus \{\overline{x}\}) \in \mathcal{S}.$$
     Because $R \subseteq E_{\varphi_t}$, this contradicts (I4) at $t$.

     Pick such an $x \in C'$, and set $\ell_{t'} := \ell_t \cup \{C \mapsto x\}$ and $\varphi_{t'} := \varphi^{(x)}$. Then (I1) holds ($x \in C' \subseteq C$), (I2) holds ($\mathrm{var}(\varphi_{t'}) = \mathrm{var}(\varphi_t) \cup \{\mathrm{var}(x)\}$), (I3) holds ($\varphi_{t'}(x) = 1$ and $\varphi_{t'}$ extends $\varphi_t$), (I4) holds by choice of $x$, and (A1), (A2) hold because $\ell_{t'}$ and $\varphi_{t'}$ extend $\ell_t$ and $\varphi_t$.

**Global consistency.** We now assemble a satisfying assignment of $F$ from the family $\{(\ell_t, \varphi_t)\}_{t \in V(T)}$.

First, for each clause $C \in F$, let $X_C := \{t \in V(T) : C \in \mathcal{C}_t\}$. By (T1) and (T3), $X_C$ is nonempty and $T[X_C]$ is connected. By (A1), $\ell_t(C) = \ell_{t'}(C)$ for every edge $\{t, t'\}$ of $T[X_C]$. Hence $\ell_t(C)$ is independent of $t \in X_C$; denote this common literal by $\ell(C)$, and note $\ell(C) \in C$ by (I1).

Second, for each variable $v \in \mathrm{var}(F)$, set
$$X_v := \{t \in V(T) : v \in V_t\}, \qquad \mathcal{C}(v) := \{C \in F : \mathrm{var}(\ell(C)) = v\}, \qquad T_v := \{t \in V(T) : v \in \mathrm{var}(\varphi_t)\}.$$
By (I2) and the constancy of $\ell_t(C) = \ell(C)$ on $X_C$, we have
$$T_v = X_v \cup \bigcup_{C \in \mathcal{C}(v)} X_C.$$
By (T1) and (T3), $X_v$ is nonempty and $T[X_v]$ is connected, so $T_v$ is nonempty. For every $C \in \mathcal{C}(v)$, since $\ell(C) \in C$ and $\mathrm{var}(\ell(C)) = v$, we have $v \in \mathrm{var}(C)$, so $\{v, C\} \in E(B(F))$. By (T2), $X_v \cap X_C \neq \emptyset$. Since $T[X_C]$ is connected by (T3) and intersects the connected induced subgraph $T[X_v]$, every vertex of $T_v$ is connected in $T[T_v]$ to a vertex of $X_v$, and $T[X_v]$ is connected; therefore $T[T_v]$ is connected. By (A2), $\varphi_t(v) = \varphi_{t'}(v)$ for every edge $\{t, t'\}$ of $T[T_v]$, so $\varphi_t(v)$ is constant over all $t \in T_v$.

Define $\Phi \in \mathcal{TASS}(\mathrm{var}(F)) \subseteq \mathcal{PASS}$ by setting $\Phi(v) := \varphi_t(v)$ for any (equivalently, every) $t \in T_v$. Finally, take any clause $C \in F$. Pick $t \in X_C$, and set $x := \ell(C) = \ell_t(C) \in C$ and $v := \mathrm{var}(x) \in \mathrm{var}(C) \subseteq \mathrm{var}(F)$. Because $C \in \mathcal{C}_t$, we have $v \in \mathrm{var}(\varphi_t)$ by (I2), so $t \in T_v$ and thus $\Phi(v) = \varphi_t(v)$. Consequently $\Phi(x) = \varphi_t(x) = 1$ by (I3), so $x \in C \cap \overline{E_\Phi}$. Since $C \in F$ was arbitrary, $\Phi * F = \top$, proving $F \in \mathcal{SAT}$. $\square$

---

## 3. Proof of the Main Theorem

Let $F \in \mathcal{CLS}$. We consider the three cases of the definition of $\mathrm{awid}(F)$ (`main.tex`, L2114–2116):

- **Case 1 ($F = \top$).** By definition $\mathrm{awid}(\top) = 0$, and $\mathrm{tw}^*(\top) = \mathrm{tw}(K_{0,0}) = 0 \in \mathbb{N}_0$ (`main.tex`, L3119), so $\mathrm{awid}(\top) \le \mathrm{tw}^*(\top)$.

- **Case 2 ($F \in \mathcal{USAT}$).** Note that $F \neq \top$ (as $\emptyset * \top = \top$). Set $w := \mathrm{tw}^*(F) \in \mathbb{N}_0$, and consider $\mathcal{S}_w(F) = \mathcal{R}_w(F) \cap \mathcal{CL}_{\le w}$. By Lemma 1, $\mathcal{S}_w(F)$ satisfies (S1)–(S3). If $\bot \notin \mathcal{S}_w(F)$, then Lemma 3 implies $F \in \mathcal{SAT}$, contradicting $F \in \mathcal{USAT}$. Hence $\bot \in \mathcal{S}_w(F) \subseteq \mathcal{R}_w(F)$, meaning there exists a $w$-resolution tree $T : F \vdash \bot$, and therefore $\mathrm{awid}(F) \le w = \mathrm{tw}^*(F)$.

- **Case 3 ($F \in \mathcal{SAT} \setminus \{\top\}$).** For any $C \in F$, the partial assignment $\varphi_C := \langle x \mapsto 0 : x \in C \rangle$ gives $\bot \in \varphi_C * F \in \mathcal{USAT}$, and since $\varphi * F = \varphi|_{\mathrm{var}(F)} * F$ and $\mathrm{var}(F)$ is finite, the set $\{\varphi * F : \varphi \in \mathcal{PASS},\; \varphi * F \in \mathcal{USAT}\}$ is finite and nonempty.

  Fix any $\varphi \in \mathcal{PASS}$ with $F' := \varphi * F \in \mathcal{USAT}$. We verify that $\mathrm{tw}^*(F') \le \mathrm{tw}^*(F)$. First, $\mathrm{var}(F') \subseteq \mathrm{var}(F) \setminus \mathrm{var}(\varphi)$. Second, by definition of $\varphi * F$, for each $C' \in F'$ we may choose a clause $\iota(C') \in F$ such that $\iota(C') \cap \overline{E_\varphi} = \emptyset$ and $C' = \iota(C') \setminus E_\varphi$. The map $\iota : F' \to F$ is injective: if $\iota(C'_1) = \iota(C'_2) = C$, then $C'_1 = C \setminus E_\varphi = C'_2$. Third, for any $v \in \mathrm{var}(F')$ and $C' \in F'$, since $v \notin \mathrm{var}(\varphi) = \mathrm{var}(E_\varphi)$, neither $v$ nor $\overline{v}$ lies in $E_\varphi$, so $v \in \mathrm{var}(C')$ iff $v \in \mathrm{var}(\iota(C'))$. Thus the injective map $f : V_{F'} \sqcup C_{F'} \to V_F \sqcup C_F$ given by $f(0, v) := (0, v)$ and $f(1, C') := (1, \iota(C'))$ embeds $B(F')$ isomorphically onto the induced subgraph $B(F)[W]$, where $W := f(V(B(F')))$.

  Let $(T, (B_t)_{t \in V(T)})$ be a tree decomposition of $B(F)$ of width $w := \mathrm{tw}^*(F)$. Defining $B'_t := f^{-1}(B_t \cap W)$ for each $t \in V(T)$ yields a tree decomposition $(T, (B'_t)_{t \in V(T)})$ of $B(F')$ (since $f$ is a graph isomorphism onto $B(F)[W]$ and $\{t : u \in B'_t\} = \{t : f(u) \in B_t\}$ for every $u \in V(B(F'))$) with $|B'_t| \le |B_t| \le w + 1$ for all $t \in V(T)$. Because $F' \in \mathcal{USAT}$, $V(B(F')) \neq \emptyset$, so $\mathrm{tw}^*(F') \le w = \mathrm{tw}^*(F)$.

  Applying Case 2 to $F'$ yields $\mathrm{awid}(\varphi * F) \le \mathrm{tw}^*(\varphi * F) \le \mathrm{tw}^*(F)$. Taking the maximum over all $\varphi \in \mathcal{PASS}$ with $\varphi * F \in \mathcal{USAT}$ gives $\mathrm{awid}(F) \le \mathrm{tw}^*(F)$. $\square$

---

## 4. Remarks (Sharpness and Corollaries)

1. **Sharpness for every $w \in \mathbb{N}_0$.** For $w = 0$, $F = \{\bot\}$ has $\mathrm{awid}(F) = \mathrm{tw}^*(F) = 0$. For $w \ge 1$, the full clause-set $A_w := \{C \in \mathcal{CL} : \mathrm{var}(C) = \{1, \dots, w\}\} \in \mathcal{USAT}$ has $\mathrm{tw}^*(A_w) \le n(A_w) = w$ (`main.tex`, L3308), while every clause of $A_w$ has length $w$, so $\mathrm{awid}(A_w) \ge w$ (`main.tex`, Example `exp:whard`, L2127); thus $\mathrm{awid}(A_w) = \mathrm{tw}^*(A_w) = w$.
2. **Minimum clause length.** For every $F \in \mathcal{USAT}$, $\min_{C \in F} |C| \le \mathrm{awid}(F) \le \mathrm{tw}^*(F)$. (Equivalently, every clause-set $F$ of incidence treewidth $\le w$ in which every clause has length $\ge w + 1$ is satisfiable.)
3. **Restricted closure.** Lemma 3 applies verbatim to the smallest subset $\mathcal{S}_0 \subseteq \mathcal{CL}_{\le w}$ closed under (S1)–(S3) alone (never retaining derived clauses of length $> w$, and applying (S3) only to input clauses $C \in F$), and by Lemma 1 we have $\mathcal{S}_0 \subseteq \mathcal{S}_w(F)$. This yields a terminating exact procedure `saturate_S0` verified in `verify.py`.
