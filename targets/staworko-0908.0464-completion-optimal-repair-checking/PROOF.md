# $\mathsf{PTIME}$-Completeness of Completion-Optimal ($\mathcal{C}$-Preferred) Repair Checking

**Target:** Sławomir Staworko, Jan Chomicki, and Jerzy Marcinkowski, *"Prioritized repairing and consistent query answering in relational databases"*, `arXiv:0908.0464v3` (`paper.tex`; v1: 4 Aug 2009, v3: 7 Oct 2011; *Annals of Mathematics and Artificial Intelligence* **64**(2–3):209–246, 2012, `doi:10.1007/s10472-012-9288-8`), Introduction (`L468–471`) and Corollary after Theorem on Algorithm `prioritized-repairing` (`L2758–2775`).

---

## 1. Exact Definitions (from `arXiv:0908.0464`)

Fix a relational schema $\mathcal{R}$ and a finite set of denial constraints $F$ (data complexity: $\mathcal{R}$ and $F$ are fixed; the input consists of a finite database instance $I$, a priority $\succ$, and a candidate repair $I'$).

- **Repair (`L620–625`):** $I' \subseteq I$ is a *repair* of $I$ w.r.t. $F$ ($I' \in \mathrm{Rep}(I, F)$) iff $I'$ is a maximal subset of $I$ satisfying $F$.
- **Conflict and neighbors (`L628–668`):** A *conflict* in $I$ w.r.t. $F$ is a subset $C \subseteq I$ witnessing a violation of some denial constraint in $F$. For a functional dependency (FD) $R : X \to Y$, conflicts are precisely pairs $\{t_1, t_2\} \subseteq I$ of $R$-tuples with $t_1.X = t_2.X$ and $t_1.Y \neq t_2.Y$. Two distinct facts $t_1, t_2 \in I$ are *neighbors* if some conflict in $I$ contains both.
- **Priority and total extension (`L860–919`):** A *priority* $\succ$ of $I$ w.r.t. $F$ is an acyclic binary relation on $I$ such that $t_1 \succ t_2$ implies $t_1$ and $t_2$ are neighbors. A priority $\succ'$ *extends* $\succ$ ($\mathord{\succ} \subseteq \mathord{\succ}'$) if $t_1 \succ t_2 \implies t_1 \succ' t_2$. A priority $\succ'$ is *total* if for every pair of neighboring facts $t_1, t_2 \in I$, either $t_1 \succ' t_2$ or $t_2 \succ' t_1$ (equivalently, $\succ'$ has no proper extension that is a priority).
- **Globally-optimal repair (`L1066–1079`):** A repair $I' \in \mathrm{Rep}(I, F)$ is *globally optimal* w.r.t. $\succ$ ($I' \in \mathrm{GRep}(I, F, \succ)$) iff there do not exist a nonempty $X \subseteq I'$ and a subset $Y \subseteq I \setminus I'$ such that $(I' \setminus X) \cup Y \models F$ and
  $$\forall x \in X.\ \exists y \in Y.\ y \succ x.$$
- **Completion-optimal repair (`L2499–2508`; cf. Lemma `lemma:common-acyclic-extensions`, `L2580–2615`):** A repair $I' \in \mathrm{Rep}(I, F)$ is *completion-optimal* (or *$\mathcal{C}$-preferred*, $I' \in \mathrm{CRep}(I, F, \succ)$) iff there exists a total priority $\succ'$ extending $\succ$ such that $I' \in \mathrm{GRep}(I, F, \succ')$.
- **$\mathcal{C}$-preferred repair checking (`L1034–1047`, `L2758–2775`):** Given $(I, \succ, I')$ with $I' \in \mathrm{Rep}(I, F)$ and $\succ$ a priority of $I$ w.r.t. $F$, decide whether $I' \in \mathrm{CRep}(I, F, \succ)$.
- **Note on input promise:** Checking whether $I' \in \mathrm{Rep}(I, F)$ and whether $\succ$ is acyclic on neighboring pairs is part of the problem's input promise (in particular, checking acyclicity of an arbitrary input relation $\succ$ is $\mathsf{NL}$-complete, so the $\mathsf{LOGSPACE}$ upper bounds of Proposition 2 and Remark A rely on this standard input promise, matching `paper.tex:2415–2428` for $\mathcal{P}$-preferred repair checking; Remark A also assumes the built-in predicates of the fixed denial constraints $F$ are $\mathsf{LOGSPACE}$-checkable). In our hardness reduction below, $I' \in \mathrm{Rep}(I, F)$ always holds and $\succ$ is always a height-2 strict partial order (irreflexive, asymmetric, transitive, acyclic) restricted to neighboring pairs (and checking $I' \in \mathrm{Rep}(I, F)$ is in $\mathsf{LOGSPACE}$ for any fixed set of denial constraints $F$).

---

## 2. Main Result

> **Theorem 1 ($\mathsf{PTIME}$-completeness of $\mathcal{C}$-preferred repair checking).**
> Fix the single 4-ary relation schema $R(A, B, C, D)$ and the set of two functional dependencies
> $$F = \{\, R : A \to B,\;\; R : C \to D \,\}.$$
> In data complexity, deciding whether $I' \in \mathrm{CRep}(I, F, \succ)$ (given a finite instance $I$, a priority $\succ$ of $I$ w.r.t. $F$, and a repair $I' \in \mathrm{Rep}(I, F)$) is **$\mathsf{PTIME}$-complete** under $\mathsf{LOGSPACE}$ many-one reductions.
> Hardness holds even when every priority $\succ$ in the image of the reduction is a height-2 strict partial order (irreflexive, asymmetric, transitive, and acyclic) restricted to neighboring pairs.
>
> Consequently, $\mathcal{C}$-preferred repair checking is **not** in $\mathsf{LOGSPACE}$ unless $\mathsf{LOGSPACE} = \mathsf{PTIME}$, resolving the open question of Staworko–Chomicki–Marcinkowski (`arXiv:0908.0464`, `L468–471` & `L2773–2775`).

---

## 3. Lemma 1: Self-Contained Ordering Characterization of $\mathrm{CRep}$

To keep the proof completely self-contained (not relying on the unproved remark at `L2766–2768`), we prove an exact characterization valid for any finite set of denial constraints $F$.

> **Lemma 1.** Let $I$ be a finite instance, $F$ a set of denial constraints, $\succ$ a priority of $I$ w.r.t. $F$, and $I' \in \mathrm{Rep}(I, F)$. Then $I' \in \mathrm{CRep}(I, F, \succ)$ if and only if there exists a bijection (ordering) $e_1, \dots, e_N$ of $I$ ($N = |I|$) such that:
> 1. **(Priority respect)** Whenever $e_p \succ e_q$, we have $p < q$.
> 2. **(Conflict elimination)** For every $e_p \in I \setminus I'$, there exists a conflict $C \subseteq (I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$ with $e_p \in C$.

**Proof.**
*($\Rightarrow$)* Suppose $I' \in \mathrm{CRep}(I, F, \succ)$, so there exists a total priority $\succ'$ extending $\succ$ with $I' \in \mathrm{GRep}(I, F, \succ')$. Since $\succ'$ is acyclic on the finite set $I$, choose a topological ordering $e_1, \dots, e_N$ of $(I, \succ')$, so $e_p \succ' e_q \implies p < q$. Property (1) follows immediately from $\mathord{\succ} \subseteq \mathord{\succ}'$.

For (2), take any $e_p \in I \setminus I'$. Because $I'$ is a maximal consistent subset of $I$, the instance $I' \cup \{e_p\}$ is inconsistent and contains at least one conflict; moreover, every conflict $C \subseteq I' \cup \{e_p\}$ contains $e_p$ (since $I' \models F$). Let $C_1, \dots, C_m$ ($m \ge 1$) be all conflicts in $I' \cup \{e_p\}$. Suppose for contradiction that (2) fails for $e_p$. Then each $C_j$ contains some fact $x_j = e_{q_j} \in I'$ with $q_j > p$. Set $X = \{x_1, \dots, x_m\} \subseteq I'$ (nonempty) and $Y = \{e_p\} \subseteq I \setminus I'$.
- Every conflict contained in $(I' \setminus X) \cup Y \subseteq I' \cup \{e_p\}$ must be some $C_j$, which contains $x_j \in X$, impossible; hence $(I' \setminus X) \cup Y \models F$.
- For every $x_j = e_{q_j} \in X$, the facts $e_p$ and $e_{q_j}$ both lie in $C_j$, so they are neighbors. Because $\succ'$ is total, either $e_p \succ' e_{q_j}$ or $e_{q_j} \succ' e_p$. Since $p < q_j$ and $e_1, \dots, e_N$ respects $\succ'$, we cannot have $e_{q_j} \succ' e_p$; hence $e_p \succ' x_j$ for every $x_j \in X$.

This contradicts $I' \in \mathrm{GRep}(I, F, \succ')$. Thus (2) holds.

*($\Leftarrow$)* Suppose $e_1, \dots, e_N$ satisfies (1) and (2). Define $\succ'$ on $I$ by
$$e_p \succ' e_q \iff e_p, e_q \text{ are neighbors and } p < q.$$
Then $\succ'$ is defined only on neighboring pairs, is acyclic (as a subrelation of the strict linear order $1 < \dots < N$), is total (every pair of distinct neighbors has distinct indices, so one precedes the other), and extends $\succ$ by (1).

Suppose for contradiction that $I' \notin \mathrm{GRep}(I, F, \succ')$. Then there exist a nonempty $X \subseteq I'$ and a subset $Y \subseteq I \setminus I'$ such that $(I' \setminus X) \cup Y \models F$ and $\forall x \in X.\ \exists y \in Y.\ y \succ' x$. Since $X \neq \emptyset$, the set $X \cup Y$ is nonempty; let $e_p$ be the element of $X \cup Y$ with minimum index $p$.
- If $e_p \in X$, then there exists $e_q \in Y$ with $e_q \succ' e_p$, so $q < p$, contradicting the minimality of $p$.
- If $e_p \in Y \subseteq I \setminus I'$, then by (2) there exists a conflict $C \subseteq (I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$. By minimality of $p$, $X \cap \{e_1, \dots, e_{p-1}\} = \emptyset$, so $I' \cap \{e_1, \dots, e_{p-1}\} \subseteq I' \setminus X$. Hence $C \subseteq (I' \setminus X) \cup \{e_p\} \subseteq (I' \setminus X) \cup Y$, contradicting $(I' \setminus X) \cup Y \models F$.

Therefore $I' \in \mathrm{GRep}(I, F, \succ')$, so $I' \in \mathrm{CRep}(I, F, \succ)$. $\blacksquare$

**$\mathsf{PTIME}$ membership (immediate from Lemma 1):**
Given $(I, \succ, I')$ for fixed $F$, compute the monotone closure starting from $R_{\mathrm{rem}} = \emptyset$, $J = \emptyset$: repeatedly add to $R_{\mathrm{rem}}$ (and to $J$ if in $I'$) any $e \in I \setminus R_{\mathrm{rem}}$ such that (i) every $e' \in I$ with $e' \succ e$ is already in $R_{\mathrm{rem}}$, and (ii) if $e \in I \setminus I'$, then $J \cup \{e\} \not\models F$. Because condition (ii) is monotone in $J$, $I' \in \mathrm{CRep}(I, F, \succ)$ iff this greedy process terminates with $R_{\mathrm{rem}} = I$ (every ordering from Lemma 1 can be followed by it, and conversely the greedy order satisfies (1) and (2)). Since $F$ is fixed, testing $J \cup \{e\} \not\models F$ takes polynomial time in $|I|$, so the entire algorithm runs in time polynomial in $|I|$.

---

## 4. Lemma 2: $\mathsf{LOGSPACE}$ Reduction from `MCVP`

> **Lemma 2.** There is a deterministic $\mathsf{LOGSPACE}$ many-one reduction mapping every `MCVP` instance $(C, b, g^*)$ first to an equivalent acyclic bipartite alternating monotone circuit $(\widehat{C}, b, g_{\mathrm{out}})$ with $\mathrm{val}_{\widehat{C}}(g_{\mathrm{out}}) = \mathrm{val}_C(g^*)$ and $g_{\mathrm{out}} \in \mathcal{A}$, and then to a finite triple $(I, \succ, I')$ over $R(A, B, C, D)$ with $F = \{R : A \to B,\; R : C \to D\}$ of polynomial (in fact linear in $k + m$) size, with no duplicate tuples emitted.

Recall that the **Monotone Circuit Value Problem (`MCVP`)** is $\mathsf{PTIME}$-complete under $\mathsf{LOGSPACE}$ many-one reductions (Goldschlager 1977; Greenlaw–Hoover–Ruzzo 1995, Theorem 6.2.2). An instance of `MCVP` specifies:
- $k \ge 1$ Boolean inputs $b_1, \dots, b_k \in \{0, 1\}$ (indexed $I_{\mathrm{in}} = \{1, \dots, k\}$),
- $m \ge 1$ monotone gates indexed $G = \{1, \dots, m\}$, each labeled $\mathsf{AND}(p, q)$ or $\mathsf{OR}(p, q)$ where each input $p, q$ is either in $I_{\mathrm{in}}$ or in $G$ (with the circuit graph acyclic — for example, $p, q < g$ for gates $p, q$, though our reduction itself works for any acyclic input graph without assuming topological order),
- an output gate $g^* \in G$.

The question is whether $\mathrm{val}_C(g^*) = 1$.

### Step 1: Alternating form (`AMCVP`) in $\mathsf{LOGSPACE}$

Define an equivalent alternating monotone circuit $\widehat{C}$ with:
- Input set $I_{\mathrm{in}} = \{1, \dots, k\}$ with values $b_1, \dots, b_k$,
- $\mathsf{AND}$-gate set $\mathcal{A} = \{u_A : u \in I_{\mathrm{in}} \cup G\}$ (each with nonempty input set $\mathrm{in}(u_A) \subseteq I_{\mathrm{in}} \cup \mathcal{O}$),
- $\mathsf{OR}$-gate set $\mathcal{O} = \{u_O : u \in G\}$ (each with nonempty input set $\mathrm{in}(u_O) \subseteq \mathcal{A}$),
- Output gate $g_{\mathrm{out}} = (g^*)_A \in \mathcal{A}$,

by the following local rules:
- For each input $i \in I_{\mathrm{in}}$: $\mathrm{in}(i_A) = \{i\}$.
- For each original $\mathsf{AND}$ gate $u \in G$ with inputs $(p, q)$:
  - for $r \in \{p, q\}$, define $\widehat{r} = r$ (direct input) if $r \in I_{\mathrm{in}}$, and $\widehat{r} = r_O$ if $r \in G$;
  - set $\mathrm{in}(u_A) = \{\widehat{p}, \widehat{q}\} \subseteq I_{\mathrm{in}} \cup \mathcal{O}$, and $\mathrm{in}(u_O) = \{u_A\} \subseteq \mathcal{A}$.
- For each original $\mathsf{OR}$ gate $u \in G$ with inputs $(p, q)$:
  - Set $\mathrm{in}(u_O) = \{p_A, q_A\} \subseteq \mathcal{A}$, and $\mathrm{in}(u_A) = \{u_O\} \subseteq \mathcal{O}$.

*(Check: Every $i_A$ ($i \in I_{\mathrm{in}}$) is never needed for an $\mathsf{AND}$ gate $u_A$, only for an $\mathsf{OR}$ gate $u_O$, where $i_A \in \mathcal{A}$ holds!)*

**Properties of $\widehat{C}$:**
1. **Acyclicity:** Let $\tau : I_{\mathrm{in}} \cup G \to \mathbb{N}$ be any topological ordering of $C$ with $\tau(i) = 0$ for $i \in I_{\mathrm{in}}$ and $\tau(r) < \tau(u)$ whenever $r$ feeds $u$. Define $\hat{\tau}$ on $\widehat{C}$ by $\hat{\tau}(i) = 0$, $\hat{\tau}(i_A) = 1$, and for $u \in G$:
   - if $u$ is $\mathsf{AND}$: $\hat{\tau}(u_A) = 2\tau(u)$, $\hat{\tau}(u_O) = 2\tau(u) + 1$;
   - if $u$ is $\mathsf{OR}$: $\hat{\tau}(u_O) = 2\tau(u)$, $\hat{\tau}(u_A) = 2\tau(u) + 1$.
   Every wire of $\widehat{C}$ strictly increases $\hat{\tau}$:
   - $i \to i_A$: $0 < 1$.
   - $r \to u_A$ ($r \in I_{\mathrm{in}}$): $0 < 2\tau(u)$ (since $\tau(u) \ge 1$).
   - $r_O \to u_A$ ($r \in G$, $u$ is $\mathsf{AND}$): $\hat{\tau}(r_O) \le 2\tau(r) + 1 < 2\tau(u) = \hat{\tau}(u_A)$ since $\tau(r) \le \tau(u) - 1$.
   - $u_A \to u_O$ ($u$ is $\mathsf{AND}$): $2\tau(u) < 2\tau(u) + 1$.
   - $r_A \to u_O$ ($r \in G \cup I_{\mathrm{in}}$, $u$ is $\mathsf{OR}$): $\hat{\tau}(r_A) \le 2\tau(r) + 1 < 2\tau(u) = \hat{\tau}(u_O)$ since $\tau(r) \le \tau(u) - 1$ (and for $r \in I_{\mathrm{in}}$, $1 < 2\tau(u)$ since $\tau(u) \ge 1$).
   - $u_O \to u_A$ ($u$ is $\mathsf{OR}$): $2\tau(u) < 2\tau(u) + 1$.
   Hence $\widehat{C}$ is strictly acyclic.
2. **Value preservation:** By induction on $\hat{\tau}$, $\mathrm{val}_{\widehat{C}}(i_A) = b_i$ for all $i \in I_{\mathrm{in}}$, and $\mathrm{val}_{\widehat{C}}(u_A) = \mathrm{val}_{\widehat{C}}(u_O) = \mathrm{val}_C(u)$ for all $u \in G$. In particular, $\mathrm{val}_{\widehat{C}}(g_{\mathrm{out}}) = \mathrm{val}_C(g^*)$.
3. **Bipartite alternation:** Every $g \in \mathcal{A}$ satisfies $\emptyset \neq \mathrm{in}(g) \subseteq I_{\mathrm{in}} \cup \mathcal{O}$; every $v \in \mathcal{O}$ satisfies $\emptyset \neq \mathrm{in}(v) \subseteq \mathcal{A}$; and $g_{\mathrm{out}} \in \mathcal{A}$.
4. **$\mathsf{LOGSPACE}$ computability:** Every gate and wire of $\widehat{C}$ depends only on a single gate/input of $C$.

### Step 2: Encoding $\widehat{C}$ as $(I, \succ, I')$ over $R(A, B, C, D)$ with $F = \{A \to B,\; C \to D\}$

Use the following pairwise disjoint domain identifiers for attributes $A$ and $C$ (all representable in $O(\log(k+m))$ bits, e.g., as integers $6 \cdot \mathrm{idx} + \mathrm{tag}$ with $\mathrm{tag} \in \{0, 1, 2, 3\}$ and fixed constants $\mathrm{cln} = 4, \mathrm{fall} = 5$):
- For each $i \in I_{\mathrm{in}}$: $\alpha_{\mathrm{IN}}(i) = 6i$, $\alpha_{\mathrm{SRC}}(i) = 6i + 1$.
- For each $g \in \mathcal{A}$: $\alpha_{\mathrm{AND}}(g) = 6 \cdot \mathrm{id}(g) + 2$ (where $\mathrm{id}(i_A) = i$ for $i \in I_{\mathrm{in}}$ and $\mathrm{id}(u_A) = k + u$ for $u \in G$, so all $\mathrm{id}(g) \in \{1, \dots, k+m\}$ are distinct).
- For each $v \in \mathcal{O}$: $\alpha_{\mathrm{OR}}(v) = 6 \cdot \mathrm{id}(v) + 3$ (where $\mathrm{id}(u_O) = u \in \{1, \dots, m\}$).
- Two fresh constants: $\mathrm{cln} = 4$, $\mathrm{fall} = 5$.

All these integers are $\ge 4$ and pairwise distinct (since $\alpha_{\mathrm{IN}}(i), \alpha_{\mathrm{SRC}}(i), \alpha_{\mathrm{AND}}(g), \alpha_{\mathrm{OR}}(v) \ge 6$ have distinct residues $0, 1, 2, 3$ mod $6$). Attributes $B$ and $D$ take values only in $\{0, 1\}$.

For each $g \in \mathcal{A}$, let $\mathrm{out}(g) = \{v \in \mathcal{O} : g \in \mathrm{in}(v)\}$, and for convenience write $\mathrm{tag}(v) = \alpha_{\mathrm{OR}}(v)$ for $v \in \mathcal{O}$, and $\mathrm{tag}(\mathrm{CLN}) = \mathrm{cln}$. Define $\mathrm{out}^+(g) = \mathrm{out}(g) \cup \{\mathrm{CLN}\}$ if $g = g_{\mathrm{out}}$, and $\mathrm{out}^+(g) = \mathrm{out}(g)$ otherwise.

Define $I'$, $I \setminus I'$, $I = I' \cup (I \setminus I')$, and $\succ$ as follows:

1. **Kept tuples $I'$ (every tuple has $B = 0, D = 0$):**
   - For each true input $i \in I_{\mathrm{in}}$ ($b_i = 1$):
     $$t_i = R\bigl(\alpha_{\mathrm{SRC}}(i),\; 0,\; \alpha_{\mathrm{IN}}(i),\; 0\bigr).$$
   - For each $g \in \mathcal{A}$ and each $v \in \mathrm{out}^+(g)$:
     $$x_{g, v} = R\bigl(\alpha_{\mathrm{AND}}(g),\; 0,\; \mathrm{tag}(v),\; 0\bigr).$$
   - One cleanup kept tuple:
     $$w_{\mathrm{cln}} = R\bigl(\mathrm{cln},\; 0,\; \mathrm{fall},\; 0\bigr).$$

2. **Deleted tuples $I \setminus I'$ (every tuple has $B = 1, D = 1$):**
   - For each $g \in \mathcal{A}$ and each $v \in \mathrm{in}(g) \cap \mathcal{O}$:
     $$y_{v, g} = R\bigl(\alpha_{\mathrm{AND}}(g),\; 1,\; \alpha_{\mathrm{OR}}(v),\; 1\bigr).$$
   - For each $g \in \mathcal{A}$ and each true input $i \in \mathrm{in}(g) \cap I_{\mathrm{in}}$ ($b_i = 1$):
     $$y_{i, g} = R\bigl(\alpha_{\mathrm{AND}}(g),\; 1,\; \alpha_{\mathrm{IN}}(i),\; 1\bigr).$$
   - For each $g \in \mathcal{A}$ such that $\mathrm{in}(g)$ contains at least one false input $i \in I_{\mathrm{in}}$ ($b_i = 0$):
     $$y_{\mathrm{fall}, g} = R\bigl(\alpha_{\mathrm{AND}}(g),\; 1,\; \mathrm{fall},\; 1\bigr).$$
   - One cleanup deleted tuple:
     $$z_{\mathrm{cln}} = R\bigl(\mathrm{cln},\; 1,\; \mathrm{cln},\; 1\bigr).$$

3. **Priority relation $\succ$:**
   $$y \succ x \iff y \in I \setminus I',\;\; x \in I',\;\;\text{and}\;\; y.A = x.A.$$

Note that $I' \cap (I \setminus I') = \emptyset$ (they differ on $B$ and $D$). Each tuple and each priority pair is emitted by iterating over at most two gate/input indices in $\{1, \dots, k+m\}$ (avoiding duplicate emission of $y_{\mathrm{fall}, g}$ and duplicate wire references in $\mathrm{in}(g)$ by local index checks), so the entire reduction runs in deterministic **$\mathsf{LOGSPACE}$** (with output size $O((k+m)^2)$, in fact linear in the number of wires of $C$).

---

## 5. Lemma 3: Correctness of the Reduction

> **Lemma 3.** For every `MCVP` instance $(C, b, g^*)$:
> 1. $I' \in \mathrm{Rep}(I, F)$.
> 2. $\succ$ is a valid priority of $I$ w.r.t. $F$ (in fact, a height-2 strict partial order: irreflexive, asymmetric, transitive, and acyclic, with every pair neighboring via $A \to B$).
> 3. No pair $(y, x) \in (I \setminus I') \times I'$ satisfies both $y.A = x.A$ and $y.C = x.C$.
> 4. $I' \in \mathrm{CRep}(I, F, \succ) \iff \mathrm{val}_C(g^*) = 1$.

**Proof.**
**Conflict characterization.** Because every tuple in $I'$ has $(B, D) = (0, 0)$ and every tuple in $I \setminus I'$ has $(B, D) = (1, 1)$, two tuples in $I$ conflict w.r.t. $F = \{A \to B, C \to D\}$ if and only if one lies in $I'$, the other lies in $I \setminus I'$, and they agree on attribute $A$ or on attribute $C$.

**(1) $I' \in \mathrm{Rep}(I, F)$.** By the conflict characterization, $I' \models F$. To prove maximality, we verify that every tuple $y \in I \setminus I'$ shares its $C$-value with at least one tuple in $I'$:
- $y_{v, g}$ ($v \in \mathcal{O}$): since $\mathrm{in}(v)$ is nonempty, choose any $r \in \mathrm{in}(v) \subseteq \mathcal{A}$; then $v \in \mathrm{out}(r)$, so $x_{r, v} \in I'$ satisfies $x_{r, v}.C = \alpha_{\mathrm{OR}}(v) = y_{v, g}.C$.
- $y_{i, g}$ ($i \in I_{\mathrm{in}}, b_i = 1$): $t_i \in I'$ satisfies $t_i.C = \alpha_{\mathrm{IN}}(i) = y_{i, g}.C$.
- $y_{\mathrm{fall}, g}$: $w_{\mathrm{cln}} \in I'$ satisfies $w_{\mathrm{cln}}.C = \mathrm{fall} = y_{\mathrm{fall}, g}.C$.
- $z_{\mathrm{cln}}$: $x_{g_{\mathrm{out}}, \mathrm{CLN}} \in I'$ satisfies $x_{g_{\mathrm{out}}, \mathrm{CLN}}.C = \mathrm{cln} = z_{\mathrm{cln}}.C$.

Hence $I' \cup \{y\} \not\models F$ for every $y \in I \setminus I'$, so $I' \in \mathrm{Rep}(I, F)$.

**(2) $\succ$ is a valid priority.** Every pair $(y, x) \in \mathord{\succ}$ has $y \in I \setminus I'$, $x \in I'$, and $y.A = x.A$, so $y$ and $x$ conflict via $A \to B$ and are therefore neighbors. Since $I \setminus I'$ and $I'$ are disjoint, no pair $(a, b)$ and $(b, c)$ can both lie in $\succ$; thus $\succ$ is irreflexive, asymmetric, vacuously transitive, and acyclic.

**(3) Disjointness of $A$-matches and $C$-matches.** Suppose $y \in I \setminus I'$, $x \in I'$, and $y.A = x.A$.
- If $y.A = \mathrm{cln}$, then $y = z_{\mathrm{cln}}$ ($y.C = \mathrm{cln}$) and $x = w_{\mathrm{cln}}$ ($x.C = \mathrm{fall}$), so $y.C \neq x.C$.
- Otherwise $y.A = \alpha_{\mathrm{AND}}(g)$ for some $g \in \mathcal{A}$, so $x = x_{g, v'}$ for some $v' \in \mathrm{out}^+(g)$ and $x.C = \mathrm{tag}(v') \in \{\alpha_{\mathrm{OR}}(v) : v \in \mathrm{out}(g)\} \cup \{\mathrm{cln}\}$. Meanwhile $y.C$ is either $\alpha_{\mathrm{IN}}(i)$, $\mathrm{fall}$, or $\alpha_{\mathrm{OR}}(v)$ for some $v \in \mathrm{in}(g) \cap \mathcal{O}$. By disjointness of the tag classes, $y.C = x.C$ could only occur if $y.C = \alpha_{\mathrm{OR}}(v) = \alpha_{\mathrm{OR}}(v')$ with $v \in \mathrm{in}(g)$ and $v' \in \mathrm{out}(g)$, forcing $v = v'$ and creating a 2-cycle $v \to g \to v$ in $\widehat{C}$, contradicting acyclicity of $\widehat{C}$.

**(4) Equivalence with $\mathrm{val}_C(g^*) = 1$.** By Lemma 2, $\mathrm{val}_C(g^*) = \mathrm{val}_{\widehat{C}}(g_{\mathrm{out}})$. We apply Lemma 1. Note that because $\succ$ only goes from $I \setminus I'$ to $I'$, a deleted tuple $y \in I \setminus I'$ has no $\succ$-predecessor, so condition (1) of Lemma 1 simply states: every $x \in I'$ appears after all $y \in I \setminus I'$ with $y.A = x.A$.

*($\Leftarrow$) Suppose $\mathrm{val}_{\widehat{C}}(g_{\mathrm{out}}) = 1$.* Construct an ordering of $I$ in three stages (each tuple of $I$ belongs to a unique stage and is emitted strictly once without overlap):
1. **Stage 1 (true part of $\widehat{C}$):**
   - First place all $t_i$ ($i \in I_{\mathrm{in}}, b_i = 1$). None shares its $A$-value $\alpha_{\mathrm{SRC}}(i)$ with any $y \in I \setminus I'$, so (1) holds.
   - Next place all $y_{i, g}$ ($i \in I_{\mathrm{in}}, b_i = 1$, $g \in \mathrm{in}^{-1}(i)$, where $\mathrm{in}^{-1}(i) := \{g \in \mathcal{A} : i \in \mathrm{in}(g)\}$). Each conflicts with the already placed $t_i \in I'$ on $C = \alpha_{\mathrm{IN}}(i)$, so (2) holds.
   - Now iterate over all gates of $\widehat{C}$ in increasing order of the topological ranking $\hat{\tau}$:
     - For each $g \in \mathcal{A}$ with $\mathrm{val}_{\widehat{C}}(g) = 1$: every input $u \in \mathrm{in}(g)$ has $\mathrm{val}_{\widehat{C}}(u) = 1$. Thus $g$ has no false input (so $y_{\mathrm{fall}, g} \notin I$), every $i \in \mathrm{in}(g) \cap I_{\mathrm{in}}$ has $y_{i, g}$ already placed, and every $v \in \mathrm{in}(g) \cap \mathcal{O}$ has $\hat{\tau}(v) < \hat{\tau}(g)$ and $\mathrm{val}_{\widehat{C}}(v) = 1$, so $y_{v, g}$ was already placed. Hence every $y \in I \setminus I'$ with $y.A = \alpha_{\mathrm{AND}}(g)$ has already been placed, so we may legally place all $x_{g, v}$ ($v \in \mathrm{out}^+(g)$), satisfying (1).
     - For each $v \in \mathcal{O}$ with $\mathrm{val}_{\widehat{C}}(v) = 1$: some $r \in \mathrm{in}(v) \subseteq \mathcal{A}$ has $\mathrm{val}_{\widehat{C}}(r) = 1$ and $\hat{\tau}(r) < \hat{\tau}(v)$, so $x_{r, v} \in I'$ was already placed. Every $y_{v, g}$ ($g \in \mathcal{A}$ with $v \in \mathrm{in}(g)$) conflicts with $x_{r, v}$ on $C = \alpha_{\mathrm{OR}}(v)$, so we may legally place all such $y_{v, g}$, satisfying (2).
2. **Stage 2 (cleanup):** Because $\mathrm{val}_{\widehat{C}}(g_{\mathrm{out}}) = 1$ and $\mathrm{CLN} \in \mathrm{out}^+(g_{\mathrm{out}})$, the tuple $x_{g_{\mathrm{out}}, \mathrm{CLN}} \in I'$ was placed in Stage 1.
   - Place $z_{\mathrm{cln}}$: it conflicts with $x_{g_{\mathrm{out}}, \mathrm{CLN}} \in I'$ on $C = \mathrm{cln}$, satisfying (2).
   - Place $w_{\mathrm{cln}}$: the only tuple in $I \setminus I'$ with $A = \mathrm{cln}$ is $z_{\mathrm{cln}}$, already placed, satisfying (1).
   - Place all $y_{\mathrm{fall}, g} \in I \setminus I'$: each conflicts with $w_{\mathrm{cln}} \in I'$ on $C = \mathrm{fall}$, satisfying (2).
3. **Stage 3 (remaining false part of $\widehat{C}$):** Iterate over all remaining gates of $\widehat{C}$ in increasing order of $\hat{\tau}$:
   - For each $g \in \mathcal{A}$ with $\mathrm{val}_{\widehat{C}}(g) = 0$: every input $u \in \mathrm{in}(g)$ is either a true input ($y_{i, g}$ placed in Stage 1), a false input ($y_{\mathrm{fall}, g}$ placed in Stage 2), a true $\mathsf{OR}$ gate ($y_{v, g}$ placed in Stage 1), or a false $\mathsf{OR}$ gate with $\hat{\tau}(v) < \hat{\tau}(g)$ ($y_{v, g}$ placed earlier in Stage 3). Hence all $y \in I \setminus I'$ with $y.A = \alpha_{\mathrm{AND}}(g)$ have already been placed, so we may legally place all $x_{g, v}$ ($v \in \mathrm{out}^+(g)$), satisfying (1).
   - For each $v \in \mathcal{O}$ with $\mathrm{val}_{\widehat{C}}(v) = 0$: since $\mathrm{in}(v) \neq \emptyset$, pick any $r \in \mathrm{in}(v) \subseteq \mathcal{A}$. Necessarily $\mathrm{val}_{\widehat{C}}(r) = 0$ and $\hat{\tau}(r) < \hat{\tau}(v)$, so $x_{r, v} \in I'$ was placed earlier in Stage 3. Every $y_{v, g}$ conflicts with $x_{r, v}$ on $C = \alpha_{\mathrm{OR}}(v)$, so we may legally place all such $y_{v, g}$, satisfying (2).

Every tuple of $I$ is placed exactly once and satisfies (1) and (2). By Lemma 1, $I' \in \mathrm{CRep}(I, F, \succ)$.

*($\Rightarrow$) Suppose $\mathrm{val}_{\widehat{C}}(g_{\mathrm{out}}) = 0$.* Consider the subset $S \subseteq I$ defined as the union of:
- all $y_{\mathrm{fall}, g} \in I \setminus I'$,
- all $y_{v, g} \in I \setminus I'$ with $v \in \mathcal{O}$ and $\mathrm{val}_{\widehat{C}}(v) = 0$,
- all $x_{g, v} \in I'$ with $g \in \mathcal{A}$ and $\mathrm{val}_{\widehat{C}}(g) = 0$,
- $\{z_{\mathrm{cln}}, w_{\mathrm{cln}}\}$.

Notice $x_{g_{\mathrm{out}}, \mathrm{CLN}} \in S$, so $S \neq \emptyset$. Suppose for contradiction that $I' \in \mathrm{CRep}(I, F, \succ)$, and let $e_1, \dots, e_N$ be an ordering of $I$ satisfying (1) and (2) of Lemma 1. Let $e_p$ be the element of $S$ with **minimum** index $p$, so that $S \cap \{e_1, \dots, e_{p-1}\} = \emptyset$. Check each possibility for $e_p$:
- **$e_p = y_{\mathrm{fall}, g}$:** Since $y_{\mathrm{fall}, g} \in I$, $g$ has a false input, so $\mathrm{val}_{\widehat{C}}(g) = 0$. Every tuple $x \in I'$ conflicting with $y_{\mathrm{fall}, g}$ has either $x.A = \alpha_{\mathrm{AND}}(g)$ (so $x = x_{g, v} \in S$) or $x.C = \mathrm{fall}$ (so $x = w_{\mathrm{cln}} \in S$). Thus no conflict containing $e_p$ lies in $(I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$, contradicting (2).
- **$e_p = y_{v, g}$ ($v \in \mathcal{O}$, $\mathrm{val}_{\widehat{C}}(v) = 0$):** Since $v \in \mathrm{in}(g)$ and $g \in \mathcal{A}$, we have $\mathrm{val}_{\widehat{C}}(g) = 0$. Also, since $v \in \mathcal{O}$ has $\mathrm{val}_{\widehat{C}}(v) = 0$, every $r \in \mathrm{in}(v)$ has $\mathrm{val}_{\widehat{C}}(r) = 0$. Every tuple $x \in I'$ conflicting with $y_{v, g}$ has either $x.A = \alpha_{\mathrm{AND}}(g)$ (so $x = x_{g, v'} \in S$) or $x.C = \alpha_{\mathrm{OR}}(v)$ (so $x = x_{r, v}$ with $r \in \mathrm{in}(v)$, hence $\mathrm{val}_{\widehat{C}}(r) = 0$ and $x_{r, v} \in S$). Thus no conflict containing $e_p$ lies in $(I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$, contradicting (2).
- **$e_p = x_{g, v}$ ($g \in \mathcal{A}$, $\mathrm{val}_{\widehat{C}}(g) = 0$):** Since $\mathrm{val}_{\widehat{C}}(g) = 0$, some input $u \in \mathrm{in}(g)$ has $\mathrm{val}_{\widehat{C}}(u) = 0$. If $u \in I_{\mathrm{in}}$ ($b_u = 0$), then $y_{\mathrm{fall}, g} \in S$ satisfies $y_{\mathrm{fall}, g} \succ e_p$; if $u \in \mathcal{O}$, then $y_{u, g} \in S$ satisfies $y_{u, g} \succ e_p$. Either way, some element of $S$ precedes $e_p$ by (1), contradicting the minimality of $p$.
- **$e_p = z_{\mathrm{cln}}$:** Every tuple $x \in I'$ conflicting with $z_{\mathrm{cln}}$ has either $x.A = \mathrm{cln}$ (only $w_{\mathrm{cln}} \in S$) or $x.C = \mathrm{cln}$ (only $x_{g_{\mathrm{out}}, \mathrm{CLN}} \in S$). No conflict containing $e_p$ lies in $(I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$, contradicting (2).
- **$e_p = w_{\mathrm{cln}}$:** Since $z_{\mathrm{cln}} \in S$ satisfies $z_{\mathrm{cln}} \succ w_{\mathrm{cln}}$, property (1) forces $z_{\mathrm{cln}}$ to precede $e_p$, contradicting the minimality of $p$.

Every case produces a contradiction. Therefore $I' \notin \mathrm{CRep}(I, F, \succ)$. $\blacksquare$

**Proof of Theorem 1.** Immediate from Lemma 1 ($\mathsf{PTIME}$ membership), Lemma 2 ($\mathsf{LOGSPACE}$ many-one reduction from $\mathsf{PTIME}$-complete `MCVP`), and Lemma 3 (correctness). $\blacksquare$

---

## 6. Sharpness at 1 FD and Two Side Remarks

### Proposition 2 (Single FD is in $\mathsf{LOGSPACE}$)
If $F$ consists of a single functional dependency $R : X \to Y$ (hence in particular a single key dependency), then $\mathcal{C}$-preferred repair checking is in $\mathsf{LOGSPACE}$.

**Proof.** Let $I_R \subseteq I$ be the set of $R$-tuples in $I$, and partition $I_R$ into its nonempty $X$-clusters $I_a = \{t \in I_R : t.X = a\}$. Any tuples in $I \setminus I_R$ (from other relation symbols $R' \neq R$) participate in no conflicts, hence belong to every repair $I'$ and are incident to no pair in $\succ$. Within $I_R$, conflicts exist only between tuples in the same $X$-cluster having distinct $Y$-values, so for any repair $I' \in \mathrm{Rep}(I, F)$ and each nonempty $X$-cluster $I_a$, the intersection $D_a = I' \cap I_a$ is a nonempty maximal $(X, Y)$-group $\{t \in I_a : t.Y = b_a\}$ for some value $b_a$. We claim:
$$I' \in \mathrm{CRep}(I, F, \succ) \iff \forall a.\ \exists x \in D_a.\ \forall y \in I_a \setminus D_a.\ y \not\succ x,$$
where $a$ ranges over all nonempty $X$-clusters of $I_R$.
- *($\Rightarrow$)* Take an ordering from Lemma 1 and let $e_p$ be the first element of $I_a$ in the ordering. If $e_p \in I_a \setminus D_a$, then no element of $D_a = I' \cap I_a$ precedes $e_p$, so no conflict in $(I' \cap \{e_1, \dots, e_{p-1}\}) \cup \{e_p\}$ exists, contradicting (2). Hence $e_p \in D_a$, and by (1) no $y \in I_a \setminus D_a$ satisfies $y \succ e_p$.
- *($\Leftarrow$)* For each nonempty cluster $I_a$, pick $x_a \in D_a$ with no $y \in I_a \setminus D_a$ having $y \succ x_a$ (and no $x' \in D_a$ satisfies $x' \succ x_a$ since $D_a$ is conflict-free, nor does any tuple outside $I_a$ conflict with $x_a$; hence $x_a$ has no $\succ$-predecessor in $I$). Set $S_0 = \{x_a : I_a \neq \emptyset\} \cup (I \setminus I_R) \subseteq I'$. Place all tuples of $S_0$ first (in any order), and then place all remaining tuples of $I \setminus S_0$ in any topological order of $\succ$ restricted to $I \setminus S_0$ (which exists because $\succ$ is acyclic). Condition (1) holds because no tuple of $S_0$ has any $\succ$-predecessor in $I$ and the tuples of $I \setminus S_0$ respect $\succ$. Condition (2) holds because every $y \in I \setminus I'$ belongs to $I_a \setminus D_a$ for some nonempty cluster $I_a$, so $y \in I \setminus S_0$ appears after $x_a \in S_0 \subseteq I'$ and forms a conflict $\{x_a, y\}$ with $x_a$. By Lemma 1, $I' \in \mathrm{CRep}(I, F, \succ)$.

Under the input promise that $\succ$ is a valid (acyclic) priority on neighboring pairs, checking $\forall a.\ \exists x \in D_a.\ \forall y \in I_a \setminus D_a.\ y \not\succ x$ (including membership checks $x \in I'$, $y \notin I'$, and $(y, x) \notin \mathord{\succ}$, as well as $I' \in \mathrm{Rep}(I, \{X \to Y\})$ and $I \setminus I_R \subseteq I'$) requires only a constant number of input pointers, i.e., $O(\log(|I| + |\mathord{\succ}|))$ workspace, so it is in $\mathsf{LOGSPACE}$. $\blacksquare$

### Remark A (Total priorities are in $\mathsf{LOGSPACE}$)
If $\succ$ is restricted to *total* priorities (under the input promise that $\succ$ is a valid acyclic total priority on neighboring pairs, and that the built-in predicates of the fixed denial constraints $F$ are $\mathsf{LOGSPACE}$-checkable), then for any fixed $F$, deciding $I' \in \mathrm{CRep}(I, F, \succ)$ (for $I' \in \mathrm{Rep}(I, F)$) is in $\mathsf{LOGSPACE}$: since $\succ$ is the unique total extension of itself, $I' \in \mathrm{CRep}(I, F, \succ) \iff I' \in \mathrm{GRep}(I, F, \succ) \iff$ every $y \in I \setminus I'$ participates in some conflict $C \subseteq I' \cup \{y\}$ with $\forall x \in C \setminus \{y\}.\ x \succ y$. Indeed, by Lemma 1: in ($\Leftarrow$), take any topological ordering of $(I, \succ)$; in ($\Rightarrow$), if some $y \in I \setminus I'$ fails the condition, then in any Lemma 1 ordering, every conflict $C \subseteq I' \cup \{y\}$ contains some $x \in C \setminus \{y\}$ with $x \not\succ y$, hence $y \succ x$ by totality of $\succ$, so $x$ cannot precede $y$, contradicting Lemma 1(2). For fixed $F$, $|C|$ is bounded by a constant, so scanning all such $C$ with a constant number of pointers takes $O(\log(|I| + |\mathord{\succ}|))$ space. Thus $\mathsf{PTIME}$-completeness arises genuinely from incompleteness of $\succ$.

### Remark B (Minor discrepancy noted in `arXiv:0908.0464` Proposition `prop:collapse`(iii))
In `arXiv:0908.0464` (`L2796–2853`), Proposition `prop:collapse`(iii) claims that $\mathrm{GRep}$ and $\mathrm{CRep}$ coincide when $F$ consists of a single functional dependency $X \to Y$, asserting at `L2840–2845` that global optimality implies $\exists x \in D_a.\ \forall y \in I_a \setminus D_a.\ y \not\succ x$. That assertion is false (though Proposition 2 above does **not** rely on it): consider $R(A, B, C)$ with $F = \{A \to B\}$, $I = \{x_1, x_2, y_1, y_2\}$ where $x_1 = R(0,0,0)$, $x_2 = R(0,0,1)$, $y_1 = R(0,1,0)$, $y_2 = R(0,2,0)$, priority $\succ = \{(y_1, x_1), (y_2, x_2)\}$, and repair $I' = \{x_1, x_2\}$. Then $I' \in \mathrm{GRep}(I, F, \succ)$ (replacing $I'$ with $\{y_1\}$ fails to dominate $x_2$; replacing with $\{y_2\}$ fails to dominate $x_1$; $\{y_1, y_2\}$ is inconsistent), yet every total extension $\succ'$ must order $y_1$ and $y_2$, leaving no element of $I'$ $\succ'$-maximal, so $I' \notin \mathrm{CRep}(I, F, \succ)$.

---

## 7. Verification Receipt

- Script: [verify.py](verify.py) (`966` lines, SHA-256 `ea0b34d9830802ec4209142783495af0c346b2cb468e2439967d8f06009bd4ac`)
- Command: `.venv/bin/python -B -W error -u targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py` (exit `0`)
- Verbatim stdout:
  ```text
  AST_AUDIT_PASSED
  TEST1_LEMMA1_PASSED pairs=223 yes=149 no=74
  TEST2_REDUCTION_PASSED circuits=198 raw_ext_checked=14 true=99 false=99
  TEST3_PROP2_AND_REMARK_B_PASSED pairs=314 witnesses=198
  TEST4_REMARK_A_PASSED pairs=331
  ALL_CHECKS_PASSED
  ```
- Covers: AST audit (imports in `{'ast', 'itertools', 'sys'}`, no float/complex constants, no `/`, `//`, `%`, no bitwise operators, banned names `float`/`complex`/`eval`/`exec`/`__import__`/`pow`/`divmod`); Lemma 1 vs. raw total-extension definition (2-FD and 3-ary hypergraphs); `MCVP -> AMCVP -> 2-FD` reduction on 198 circuits (all 1-gate 2-input circuits, the 32 circuits `op2(op1(b1, b2), b3)`, 8 edge-case circuits incl. duplicate-input `AND`/`OR`, and 150 random 3–8-gate DAGs); Proposition 2 across 100 random 1-FD instances plus repaired Lemma 1 ordering witness verification (`witnesses=198`, incl. the 4-tuple regression $\succ = \{(y_2, x_2), (x_2, y_1)\}$) and Remark B; Remark A across 100 2-FD instances.

## 8. Scope & Non-Claims

- Theorem 1 establishes $\mathsf{PTIME}$-completeness in **data complexity** for fixed schema $R(A, B, C, D)$ and $F = \{A \to B, C \to D\}$ under the standard input promise that $I' \in \mathrm{Rep}(I, F)$ and $\succ$ is a valid (acyclic) priority on neighboring pairs.
- Proposition 2 and Remark A rely on the input promise that $\succ$ is acyclic (testing acyclicity of an arbitrary relation is $\mathsf{NL}$-complete), and Remark A assumes $\mathsf{LOGSPACE}$-checkable built-in predicates in $F$.
- All verbatim citations and Remark B are checked against `arXiv:0908.0464v3` (`paper.tex`, 7 Oct 2011); the paywalled *AMAI* **64**(2–3):209–246 (2012) VoR (`doi:10.1007/s10472-012-9288-8`) was not inspected here (including whether it amended `prop:collapse`(iii)).
- This proof is verified mathematically and via `verify.py`; it has **not** undergone external peer review and is **not** mechanized in Lean or another proof assistant.
