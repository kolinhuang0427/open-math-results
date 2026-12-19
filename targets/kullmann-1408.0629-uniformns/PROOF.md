# Affirmative Answer to Kullmann–Zhao Question `que:uniformns`

**Status label:** Written proof, internally verified on finite cases by exact integer-only computation (`verify.py`); not peer-reviewed.

**Primary source:** Oliver Kullmann and Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (2017-01-20; v1 2014-08-04), Subsection 1.3.1, Question `que:uniformns` (`main.tex`, lines 2091–2093; summarized in Section 12, line 4631):

> **Question (`que:uniformns`).** Is $n(F)$ bounded for fixed $k$ for $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$?

*(In the LaTeX source of `arXiv:1408.0629v5`, the macros `\Unimusat`, `\Musatnsi{\delta=k}`, `\Pcls{p}`, and `\ldeg` expand to $\overline{\mathcal{U}}\mathcal{MU}$ [L1108–1111], $\mathcal{MU}'_{\delta=k}$ [L2092], $p\text{--}\mathcal{CLS}$ [L1089], and $\mathrm{ld}$ [L1446], respectively. The common clause length $p$ of $F \in \overline{\mathcal{U}}\mathcal{MU}$ is **not** fixed in advance and may vary with $F$.)*

**Main Result.** The answer is **YES** (and hence, confirming `main.tex` L4631, for every fixed deficiency $k$ there are only finitely many isomorphism types of uniform nonsingular minimally unsatisfiable clause-sets of deficiency $k$). We first prove a stronger polynomial bound on $n(F)$ for all (not necessarily uniform) nonsingular MUs of deficiency $k$ and clause length at most $p$:

- **Theorem 1 (Bounded-width nonsingular MUs).** Define positive integers $C_k, d_k$ recursively by $C_1 := 1$, $d_1 := 1$, and for $k \ge 2$,
  $$e_k := \sum_{i=0}^{k} d_{k-1}^i, \qquad C_k := (C_{k-1} + k + 1)^{e_k}, \qquad d_k := 2 d_{k-1} e_k.$$
  Then for every integer $k \ge 1$, every integer $p \ge 1$, and every $F \in \mathcal{MU}'_{\delta = k} \cap (p\text{--}\mathcal{CLS})$,
  $$n(F) \le C_k \cdot p^{d_k}.$$
  *(For $p = 0$, the only element of $\mathcal{MU}'$ is $\{\bot\}$, which has $k = 1$ and $n(\{\bot\}) = 0$; for $k \le 0$, $\mathcal{MU}'_{\delta = k} = \emptyset$.)*

- **Theorem 2 (Uniform nonsingular MUs — `que:uniformns`).** Set $B(k) := 0$ for $k \le 1$, and for $k \ge 2$ set
  $$P_k := (C_k + k)^2 (2 d_k)^{2 d_k} - 1, \qquad B(k) := C_k \cdot P_k^{d_k}.$$
  Then for every integer $k$ and every $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$ (over all uniform clause lengths $p \in \mathbb{N}_0$ simultaneously), we have $p \le P_k$ (for $k \ge 2$) and
  $$n(F) \le B(k).$$

The proof is completely self-contained and elementary (using only Hall's marriage theorem). In particular, the classical characterizations $\mathcal{MU}'_{\delta = 1} = \{\{\bot\}\}$ (Davydov–Davydova–Kleine Büning 1998) and matching-leanness of $\mathcal{MU}$ (Aharoni–Linial 1986; Kullmann 2000) are included in full below, and no external result on $\mathcal{MU}'_{\delta = 2}$ or $\mu\mathrm{vd}(F)$ is needed.

---

## 1. Definitions (Matching `arXiv:1408.0629v5`)

1. **Clauses and clause-sets (`main.tex`, L2072, L5661, L5675).** Let $\mathcal{VA}$ be an infinite set of variables and $\mathcal{LIT} = \mathcal{VA} \sqcup \{\overline{v} : v \in \mathcal{VA}\}$ the set of literals, with fixed-point-free involution $\overline{\overline{x}} = x$ and underlying variable $\mathrm{var}(v) = \mathrm{var}(\overline{v}) = v$. Write $\overline{L} := \{\overline{x} : x \in L\}$ for $L \subseteq \mathcal{LIT}$, and $\mathrm{lit}(U) := U \cup \overline{U}$ for $U \subseteq \mathcal{VA}$.
   - A *clause* $C \in \mathcal{CL}$ is a finite complement-free subset $C \subset \mathcal{LIT}$ ($C \cap \overline{C} = \emptyset$). Set $\bot := \emptyset \in \mathcal{CL}$.
   - A *clause-set* $F \in \mathcal{CLS}$ is a finite subset of $\mathcal{CL}$ (no duplicate clauses, no tautologies). Set $\top := \emptyset \in \mathcal{CLS}$.
   - For $C \in \mathcal{CL}$ and $F \in \mathcal{CLS}$, define $\mathrm{var}(C) := \{\mathrm{var}(x) : x \in C\}$ (so $|\mathrm{var}(C)| = |C|$), $\mathrm{var}(F) := \bigcup_{C \in F} \mathrm{var}(C)$, $\mathrm{lit}(F) := \mathrm{lit}(\mathrm{var}(F))$, $n(F) := |\mathrm{var}(F)|$, $c(F) := |F|$, and the *deficiency* $\delta(F) := c(F) - n(F) \in \mathbb{Z}$.
   - For $x \in \mathcal{LIT}$ and $F \in \mathcal{CLS}$, define $F_x := \{C \in F : x \in C\}$ and the *literal degree* $\mathrm{ld}_F(x) := |F_x| \in \mathbb{N}_0$.

2. **Partial assignments and satisfiability.** A *partial assignment* $\varphi \in \mathcal{PASS}$ is a map $\varphi : U \to \{0, 1\}$ for a finite subset $U \subset \mathcal{VA}$, with $\mathrm{var}(\varphi) := U$, extended to $\mathrm{lit}(U)$ by $\varphi(\overline{v}) := 1 - \varphi(v)$. Put $\mathcal{TASS}(U) := \{\varphi \in \mathcal{PASS} : \mathrm{var}(\varphi) = U\}$. For $x \in \mathcal{LIT}$, write $\langle x \mapsto 1 \rangle \in \mathcal{TASS}(\{\mathrm{var}(x)\})$ for the unique assignment setting $x$ to $1$ (and $\overline{x}$ to $0$). Define the *falsified-literal clause*
   $$E_\varphi := \{x \in \mathrm{lit}(\mathrm{var}(\varphi)) : \varphi(x) = 0\} \in \mathcal{CL},$$
   so $\overline{E_\varphi} = \{x \in \mathrm{lit}(\mathrm{var}(\varphi)) : \varphi(x) = 1\}$. Apply $\varphi$ to $F$ by
   $$\varphi * F := \{C \setminus E_\varphi : C \in F,\; C \cap \overline{E_\varphi} = \emptyset\} \in \mathcal{CLS}.$$
   We say $\varphi$ *satisfies* $F$ if $\varphi * F = \top$ (equivalently, every $C \in F$ intersects $\overline{E_\varphi}$). Set $\mathcal{SAT} := \{F \in \mathcal{CLS} : \exists\, \varphi \in \mathcal{PASS},\; \varphi * F = \top\}$ and $\mathcal{USAT} := \mathcal{CLS} \setminus \mathcal{SAT}$. Note that $F \in \mathcal{SAT}$ iff $\exists\, \alpha \in \mathcal{TASS}(\mathrm{var}(F))$ with $\alpha * F = \top$.

3. **Minimal unsatisfiability, nonsingularity, and uniformity (L2072, L2083, L2618, L5661).**
   - $\mathcal{MU} := \{F \in \mathcal{USAT} : \forall\, C \in F,\; F \setminus \{C\} \in \mathcal{SAT}\}$ is the set of *minimally unsatisfiable* clause-sets.
   - A literal $x \in \mathrm{lit}(F)$ is *singular* in $F$ if $\mathrm{ld}_F(x) = 1$. Define
     $$\mathrm{Sing}(F) := \{x \in \mathrm{lit}(F) : \mathrm{ld}_F(x) = 1\}, \qquad s(F) := |\mathrm{Sing}(F)|, \qquad c_s(F) := |\{C \in F : C \cap \mathrm{Sing}(F) \neq \emptyset\}|.$$
     Notice that $c_s(F) \le s(F)$ for every $F \in \mathcal{CLS}$: selecting one literal $x_C \in C \cap \mathrm{Sing}(F)$ from each clause counted in $c_s(F)$ gives an injection into $\mathrm{Sing}(F)$, since each literal in $\mathrm{Sing}(F)$ belongs to a unique clause of $F$.
   - $\mathcal{MU}' := \{F \in \mathcal{MU} : \forall\, x \in \mathrm{lit}(F),\; \mathrm{ld}_F(x) \ge 2\}$ is the set of *nonsingular* MUs (equivalently, by Lemma 1(1) below, $\{F \in \mathcal{MU} : \mathrm{Sing}(F) = \emptyset\}$). For $k \in \mathbb{Z}$, set $\mathcal{MU}'_{\delta = k} := \{F \in \mathcal{MU}' : \delta(F) = k\}$ and $\mathcal{MU}_{\delta = k} := \{F \in \mathcal{MU} : \delta(F) = k\}$.
   - For $p \in \mathbb{N}_0$, $p\text{--}\mathcal{CLS} := \{F \in \mathcal{CLS} : \forall\, C \in F,\; |C| \le p\}$.
   - $\overline{\mathcal{U}}\mathcal{CLS} := \{F \in \mathcal{CLS} : \forall\, C, D \in F,\; |C| = |D|\}$ and $\overline{\mathcal{U}}\mathcal{MU} := \overline{\mathcal{U}}\mathcal{CLS} \cap \mathcal{MU}$ is the set of *uniform* MUs.

---

## 2. Four Elementary Lemmas

### Lemma 1 (No pure literals and strict deficiency monotonicity in $\mathcal{MU}$)

Let $F \in \mathcal{MU}$. Then:
1. For every $x \in \mathrm{lit}(F)$, $\mathrm{ld}_F(x) \ge 1$.
2. If $\varphi \in \mathcal{PASS}$ satisfies $\varphi * F \subseteq F$, then $\mathrm{var}(\varphi) \cap \mathrm{var}(F) = \emptyset$.
3. For every proper subset $F' \subsetneq F$, $\delta(F') < \delta(F)$. In particular, $\delta(F) \ge 1$.

*Proof.* Note $F \neq \top$ since $\top \in \mathcal{SAT}$ (via $\emptyset * \top = \top$).

1. Suppose $\mathrm{ld}_F(x) = 0$ for some $x \in \mathrm{lit}(F)$, and set $v := \mathrm{var}(x) \in \mathrm{var}(F)$. Then $\overline{x}$ occurs in at least one clause $C_0 \in F$, while $x$ occurs in no clause of $F$. For $\varphi := \langle \overline{x} \mapsto 1 \rangle$, we have $\varphi * F = \{C \in F : \overline{x} \notin C\} \subseteq F \setminus \{C_0\} \subsetneq F$. Since $F \in \mathcal{MU}$, some $\psi \in \mathcal{PASS}$ satisfies $\varphi * F$; then $\varphi \cup (\psi|_{\mathrm{var}(\psi) \setminus \{v\}})$ satisfies $F$, contradicting $F \in \mathcal{USAT}$.

2. Suppose $\varphi * F \subseteq F$ and there exists $v \in \mathrm{var}(\varphi) \cap \mathrm{var}(F)$. Choose $C_0 \in F$ with $v \in \mathrm{var}(C_0)$. If $C_0 \cap \overline{E_\varphi} = \emptyset$, then $C'_0 := C_0 \setminus E_\varphi$ is a proper subset of $C_0$ lying in $\varphi * F \subseteq F$; choosing $\psi$ satisfying $F \setminus \{C_0\}$ would make $\psi$ satisfy $C'_0 \subsetneq C_0$ and hence $C_0$, contradicting $F \in \mathcal{USAT}$. Thus $C_0 \cap \overline{E_\varphi} \neq \emptyset$, so every clause of $\varphi * F$ belongs to $F$, and since no clause of $\varphi * F$ contains $v$ while $v \in \mathrm{var}(C_0)$, we have $C_0 \notin \varphi * F$, hence $\varphi * F \subsetneq F$. Picking $\psi \in \mathcal{PASS}$ satisfying $\varphi * F$, the assignment $\varphi \cup (\psi|_{\mathrm{var}(\psi) \setminus \mathrm{var}(\varphi)})$ satisfies $F$, a contradiction.

3. Suppose for contradiction that $\delta(F_0) \ge \delta(F)$ for some $F_0 \subsetneq F$. Since $F$ is finite, choose $F' \subsetneq F$ maximizing $\delta(F')$ among all proper subsets of $F$. Then $\delta(F') \ge \delta(F)$, so $\delta(F'') \le \delta(F')$ for *every* subset $F'' \subseteq F$. Set $R := F \setminus F' \neq \emptyset$ and $U := \mathrm{var}(F) \setminus \mathrm{var}(F')$. For every subset $S \subseteq R$, since $F' \cap S = \emptyset$ and $\mathrm{var}(F' \cup S) = \mathrm{var}(F') \sqcup (\mathrm{var}(S) \cap U)$,
   $$\delta(F' \cup S) = \delta(F') + |S| - |\mathrm{var}(S) \cap U|.$$
   As $\delta(F' \cup S) \le \delta(F')$, we obtain $|\mathrm{var}(S) \cap U| \ge |S|$ for every $S \subseteq R$. By Hall's marriage theorem, there exists an injection $\mu : R \to U$ such that $\mu(C) \in \mathrm{var}(C)$ for all $C \in R$. For each $C \in R$, let $x_C$ be the unique literal in $C$ with $\mathrm{var}(x_C) = \mu(C)$, and define $\varphi \in \mathcal{TASS}(\mu(R))$ by $\varphi(x_C) := 1$ for all $C \in R$ (well-defined since $\mu$ is injective). Because $\mathrm{var}(\varphi) \subseteq U = \mathrm{var}(F) \setminus \mathrm{var}(F')$, $\varphi$ touches no clause of $F'$, and it satisfies every clause of $R$; hence $\varphi * F = F' \subseteq F$. Since $R \neq \emptyset$, $\emptyset \neq \mu(R) = \mathrm{var}(\varphi) \cap \mathrm{var}(F)$, contradicting (2). Finally, taking $F' = \emptyset \subsetneq F$ yields $\delta(F) > \delta(\emptyset) = 0$, so $\delta(F) \ge 1$. $\square$

---

### Lemma 2 (One-step singular DP-reduction in $\mathcal{MU}$)

Let $G \in \mathcal{MU}$ and $x \in \mathrm{Sing}(G)$. Put $u := \mathrm{var}(x)$ and $r := \mathrm{ld}_G(\overline{x})$. By Lemma 1(1), $r \ge 1$. Partition $G$ into pairwise disjoint parts
$$G = R \sqcup \{P\} \sqcup \{Q_1, \dots, Q_r\},$$
where $P = \{x\} \cup A$ is the unique clause in $G_x$, $Q_1 = \{\overline{x}\} \cup B_1, \dots, Q_r = \{\overline{x}\} \cup B_r$ are the $r$ distinct clauses in $G_{\overline{x}}$ (with $u \notin \mathrm{var}(A) \cup \bigcup_{i=1}^r \mathrm{var}(B_i)$), and $R := \{C \in G : u \notin \mathrm{var}(C)\}$. Set
$$G' := R \cup \{A \cup B_1, \dots, A \cup B_r\}.$$
Then:
1. Each $A \cup B_i$ ($1 \le i \le r$) is complement-free, so $G' \in \mathcal{CLS}$.
2. The clauses $A \cup B_1, \dots, A \cup B_r$ are pairwise distinct and none lies in $R$.
3. $c(G') = c(G) - 1$, $\mathrm{var}(G') = \mathrm{var}(G) \setminus \{u\}$ (so $n(G') = n(G) - 1$), and $\delta(G') = \delta(G)$.
4. $G' \in \mathcal{MU}$.
5. $c_s(G) \ge c_s(G') + 1$; furthermore, if $G' = \{\bot\}$, then $c_s(G) = 2$.

*Proof.*
1. Suppose for contradiction that $y \in A \cap \overline{B_i}$ for some $i$ (so $\overline{y} \in B_i$). Since $G \in \mathcal{MU}$, pick $\alpha \in \mathcal{TASS}(\mathrm{var}(G))$ satisfying $G \setminus \{Q_i\}$. Because $G \in \mathcal{USAT}$, $\alpha$ falsifies $Q_i$, so $\alpha(\overline{x}) = 0$ and $\alpha(\overline{y}) = 0$, i.e., $\alpha(x) = \alpha(y) = 1$. Let $\alpha' \in \mathcal{TASS}(\mathrm{var}(G))$ agree with $\alpha$ on $\mathrm{var}(G) \setminus \{u\}$ and satisfy $\alpha'(\overline{x}) = 1$. Since $\mathrm{var}(y) \neq u$, $\alpha'(y) = 1$ satisfies $P$; $\alpha'(\overline{x}) = 1$ satisfies $Q_1, \dots, Q_r$; and $\alpha'$ agrees with $\alpha$ on $R$. Thus $\alpha' * G = \top$, contradicting $G \in \mathcal{USAT}$.

2. Suppose for contradiction that either $A \cup B_{i'} \subseteq A \cup B_i$ for some $i' \neq i$, or $C \subseteq A \cup B_i$ for some $C \in R$. Pick $\alpha \in \mathcal{TASS}(\mathrm{var}(G))$ satisfying $G \setminus \{Q_i\}$; then $\alpha$ falsifies $Q_i$, so $\alpha(x) = 1$, $\alpha(\overline{x}) = 0$, and $\alpha(z) = 0$ for all $z \in B_i$. In the first case, $\alpha$ satisfies $Q_{i'} = \{\overline{x}\} \cup B_{i'}$, so some $y \in B_{i'} \subseteq A \cup B_i$ has $\alpha(y) = 1$; in the second case, $\alpha$ satisfies $C \subseteq A \cup B_i$, so some $y \in C \subseteq A \cup B_i$ has $\alpha(y) = 1$. In either case, since $\alpha$ falsifies every literal of $B_i$, we have $y \in A$. Flipping $\alpha$ at $u$ to $\alpha'$ with $\alpha'(\overline{x}) = 1$ preserves $\alpha'(y) = 1$ (satisfying $P$), satisfies $Q_1, \dots, Q_r$, and leaves $R$ satisfied, contradicting $G \in \mathcal{USAT}$. In particular, $A \cup B_1, \dots, A \cup B_r$ are pairwise distinct and disjoint from $R$.

3. By (2), $c(G') = |R| + r = (c(G) - 1 - r) + r = c(G) - 1$. Clearly $u \notin \mathrm{var}(G') \subseteq \mathrm{var}(G)$, and since $r \ge 1$, $\mathrm{var}(A) \subseteq \mathrm{var}(A \cup B_1)$ and every $\mathrm{var}(B_i) \subseteq \mathrm{var}(A \cup B_i)$, so $\mathrm{var}(G') = \mathrm{var}(G) \setminus \{u\}$ and $n(G') = n(G) - 1$. Hence $\delta(G') = \delta(G)$.

4. For unsatisfiability, suppose $\beta \in \mathcal{TASS}(\mathrm{var}(G'))$ satisfies $G'$. If $\beta$ satisfies some literal of $A$, then $\beta \cup \langle \overline{x} \mapsto 1 \rangle$ satisfies $G$. Otherwise $\beta$ falsifies all literals of $A$; since $\beta$ satisfies every $A \cup B_i$, it satisfies every $B_i$, so $\beta \cup \langle x \mapsto 1 \rangle$ satisfies $G$. Both contradict $G \in \mathcal{USAT}$.

   For minimality, take any $D \in G'$. If $D \in R$, choose $\alpha \in \mathcal{TASS}(\mathrm{var}(G))$ satisfying $G \setminus \{D\}$; if $D = A \cup B_i$, choose $\alpha \in \mathcal{TASS}(\mathrm{var}(G))$ satisfying $G \setminus \{Q_i\}$. Then $\alpha$ satisfies $R \setminus \{D\}$, $P = \{x\} \cup A$, and every $Q_l = \{\overline{x}\} \cup B_l$ with $A \cup B_l \neq D$. For each such $l$, either $\alpha(x) = 1$ (so $\alpha(\overline{x}) = 0$ and $\alpha$ satisfies $B_l$) or $\alpha(x) = 0$ (so $\alpha$ satisfies $A$); thus $\alpha$ satisfies $A \cup B_l$. Hence $\alpha|_{\mathrm{var}(G')}$ satisfies $G' \setminus \{D\}$.

5. First, if $y \in \mathrm{Sing}(G')$ belongs to some $C \in R$, then $y \in \mathrm{Sing}(G)$: we have $\mathrm{var}(y) \neq u$ (so $y \notin \{x, \overline{x}\}$), and since $C$ is the unique clause of $G'$ containing $y$ and $r \ge 1$, $y$ belongs to no $C' \in R \setminus \{C\}$ and to no $A \cup B_i$ (so $y \notin A$ and $y \notin B_i$ for all $i$), giving $\mathrm{ld}_G(y) = 1$. Let $R_s := \{C \in R : C \cap \mathrm{Sing}(G') \neq \emptyset\}$; every clause in $R_s$ intersects $\mathrm{Sing}(G)$.

   - *Case $r = 1$:* Since $G' = R \sqcup \{A \cup B_1\}$, we have $c_s(G') \le |R_s| + 1$. In $G$, the $|R_s| + 2$ pairwise distinct clauses in $R_s \sqcup \{P, Q_1\}$ all intersect $\mathrm{Sing}(G)$ (as $x \in P \cap \mathrm{Sing}(G)$ and $\overline{x} \in Q_1 \cap \mathrm{Sing}(G)$ since $\mathrm{ld}_G(\overline{x}) = r = 1$), so $c_s(G) \ge |R_s| + 2 \ge c_s(G') + 1$.
   - *Case $r \ge 2$:* Suppose $y \in (A \cup B_i) \cap \mathrm{Sing}(G')$ for some $i \in \{1, \dots, r\}$. Picking any $i' \in \{1, \dots, r\} \setminus \{i\}$, we have $y \notin A \cup B_{i'}$ (as $\mathrm{ld}_{G'}(y) = 1$), so $y \notin A$ and hence $y \in B_i \subseteq Q_i$. Moreover $y \notin \{x, \overline{x}\}$, $y$ lies in no clause of $R$, and $y \notin B_{i'}$ for all $i' \neq i$, so $y \in Q_i \cap \mathrm{Sing}(G)$. Putting $I_s := \{i \in \{1, \dots, r\} : (A \cup B_i) \cap \mathrm{Sing}(G') \neq \emptyset\}$, we have $c_s(G') = |R_s| + |I_s|$ by (2), while in $G$ the $|R_s| + |I_s| + 1$ pairwise distinct clauses in $R_s \sqcup \{Q_i : i \in I_s\} \sqcup \{P\}$ all intersect $\mathrm{Sing}(G)$, giving $c_s(G) \ge c_s(G') + 1$.

   Finally, if $G' = \{\bot\}$, then $|R| + r = c(G') = 1$ with $r \ge 1$ forces $R = \emptyset$, $r = 1$, and $A \cup B_1 = \emptyset$, so $G = \{\{x\}, \{\overline{x}\}\}$ and $c_s(G) = 2$. $\square$

---

### Lemma 3 (Iterated singular DP-reduction: singular-count and linear length bounds)

Let $p \in \mathbb{N}_0$ and $G \in \mathcal{MU} \cap (p\text{--}\mathcal{CLS})$. There exist an integer $t \ge 0$ and a clause-set $H \in \mathcal{MU}'$ such that:
1. $\delta(H) = \delta(G)$ and $n(G) = t + n(H)$;
2. $t \le c_s(G) \le s(G)$; moreover, if $H = \{\bot\}$ and $n(G) \ge 1$, then $s(G) \ge c_s(G) \ge n(G) + 1$;
3. $H \in \mathcal{MU}'_{\delta(G)} \cap ((t + 1)p\text{--}\mathcal{CLS})$ (i.e., $|C| \le (t + 1)p$ for every $C \in H$).

*Proof.* Set $G_0 := G$, and as long as $\mathrm{Sing}(G_{j-1}) \neq \emptyset$, apply Lemma 2 to some $x_j \in \mathrm{Sing}(G_{j-1})$ to obtain $G_j \in \mathcal{MU}$. Since $n(G_j) = n(G_{j-1}) - 1 \ge 0$ at each step, this terminates after some $t \ge 0$ steps at $H := G_t \in \mathcal{MU}$ with $\mathrm{Sing}(H) = \emptyset$. By Lemma 1(1), every literal in $\mathrm{lit}(H)$ has degree at least $2$, so $H \in \mathcal{MU}'$.

1. Immediate from iterating Lemma 2(3).
2. Iterating Lemma 2(5) gives $s(G) \ge c_s(G) \ge c_s(H) + t \ge t$. If $H = \{\bot\}$ and $n(G) \ge 1$, then $n(H) = 0$, so $t = n(G) \ge 1$; Lemma 2(5) gives $c_s(G_{t-1}) = 2$, and applying Lemma 2(5) $t - 1$ further times yields $s(G) \ge c_s(G) \ge 2 + (t - 1) = t + 1 = n(G) + 1$.
3. We construct by induction on $j \in \{0, 1, \dots, t\}$ a literal subset $U_j \subseteq \bigcup G_0$ with $|U_j| \le jp$ and a map $\mathrm{orig}_j : G_j \to G_0$ such that
   $$C \subseteq \mathrm{orig}_j(C) \cup U_j \qquad \text{for all } C \in G_j.$$
   - *Base case ($j = 0$):* Set $U_0 := \emptyset$ and $\mathrm{orig}_0(C) := C$ for all $C \in G_0$.
   - *Inductive step ($j - 1 \to j$, $1 \le j \le t$):* Write $G_{j-1} = R_j \sqcup \{P_j\} \sqcup \{Q_{j,1}, \dots, Q_{j,r_j}\}$ ($P_j = \{x_j\} \cup A_j$, $Q_{j,i} = \{\overline{x_j}\} \cup B_{j,i}$) and $G_j = R_j \sqcup \{A_j \cup B_{j,1}, \dots, A_j \cup B_{j,r_j}\}$ as in Lemma 2. Define
     $$U_j := U_{j-1} \cup \mathrm{orig}_{j-1}(P_j) \subseteq \bigcup G_0.$$
     Since $\mathrm{orig}_{j-1}(P_j) \in G_0$ has size at most $p$, we have $|U_j| \le |U_{j-1}| + p \le jp$. By the induction hypothesis on $P_j$, we have $A_j \subseteq P_j \subseteq \mathrm{orig}_{j-1}(P_j) \cup U_{j-1} = U_j$. Using Lemma 2(2), define $\mathrm{orig}_j : G_j \to G_0$ by $\mathrm{orig}_j(C) := \mathrm{orig}_{j-1}(C)$ for $C \in R_j$ and $\mathrm{orig}_j(A_j \cup B_{j,i}) := \mathrm{orig}_{j-1}(Q_{j,i})$ for $1 \le i \le r_j$. Then:
     - for every $C \in R_j$, $C \subseteq \mathrm{orig}_{j-1}(C) \cup U_{j-1} \subseteq \mathrm{orig}_j(C) \cup U_j$;
     - for every $1 \le i \le r_j$, $B_{j,i} \subseteq Q_{j,i} \subseteq \mathrm{orig}_{j-1}(Q_{j,i}) \cup U_{j-1} \subseteq \mathrm{orig}_j(A_j \cup B_{j,i}) \cup U_j$, and since $A_j \subseteq U_j$, we get $A_j \cup B_{j,i} \subseteq \mathrm{orig}_j(A_j \cup B_{j,i}) \cup U_j$.

   At $j = t$, every $C \in H$ satisfies $|C| \le |\mathrm{orig}_t(C)| + |U_t| \le p + tp = (t + 1)p$. $\square$

---

### Lemma 4 (Restriction-lift property and deficiency-$1$ characterization)

**(a) Restriction-lift.** Let $F \in \mathcal{MU}$, let $Q \subsetneq F$, and let $\alpha \in \mathcal{PASS}$ satisfy $\mathrm{var}(Q) \subseteq \mathrm{var}(\alpha)$ and $\alpha * Q = \top$. Put $S := F \setminus Q$. Then $\alpha * S \in \mathcal{USAT}$, so $\alpha * S$ contains an inclusion-minimal unsatisfiable subset $M \in \mathcal{MU}$. For each $C' \in M$, choose one clause $\iota(C') \in S$ with $\iota(C') \cap \overline{E_\alpha} = \emptyset$ and $\iota(C') \setminus E_\alpha = C'$, and set $\widetilde{M} := \{\iota(C') : C' \in M\} \subseteq S$. Then:
- (L1) $\iota : M \to \widetilde{M}$ is a bijection, so $|\widetilde{M}| = c(M) \ge 1$;
- (L2) $\mathrm{var}(M) = \mathrm{var}(\widetilde{M}) \setminus \mathrm{var}(\alpha)$ (so $\mathrm{var}(M) \cap \mathrm{var}(\alpha) = \emptyset$), and for every $x \in \mathrm{lit}(M)$, $\mathrm{ld}_M(x) = \mathrm{ld}_{\widetilde{M}}(x)$;
- (L3) if $F \in p\text{--}\mathcal{CLS}$, then $M \in \mathcal{MU} \cap (p\text{--}\mathcal{CLS})$;
- (L4) if $\mathrm{var}(\alpha) = \mathrm{var}(Q)$, then $Q \cap \widetilde{M} = \emptyset$, $\mathrm{var}(Q \cup \widetilde{M}) = \mathrm{var}(Q) \sqcup \mathrm{var}(M)$, $\delta(Q \cup \widetilde{M}) = \delta(Q) + \delta(M)$, and $\delta(Q) + 1 \le \delta(Q \cup \widetilde{M}) \le \delta(F)$, with $\delta(Q \cup \widetilde{M}) = \delta(F)$ iff $\widetilde{M} = S$.

**(b) Deficiency-$1$ clause-sets.** $\mathcal{MU}'_{\delta = 1} = \{\{\bot\}\}$, and every $G \in \mathcal{MU}_{\delta = 1}$ with $n(G) \ge 1$ satisfies $s(G) \ge c_s(G) \ge n(G) + 1$.

*Proof.*
**(a)** If $\beta \in \mathcal{PASS}$ satisfied $\alpha * S$, then $\alpha \cup (\beta|_{\mathrm{var}(\beta) \setminus \mathrm{var}(\alpha)})$ would satisfy both $Q$ and $S$, hence $F$, contradicting $F \in \mathcal{USAT}$. Thus $\alpha * S$ is finite and unsatisfiable, so it has an inclusion-minimal unsatisfiable subset $M \in \mathcal{MU}$. (L1) holds because $\iota(C'_1) = \iota(C'_2) = C$ implies $C'_1 = C \setminus E_\alpha = C'_2$, and $M \neq \top$. For (L2), since $\mathrm{var}(E_\alpha) = \mathrm{var}(\alpha)$, every $C' = C \setminus E_\alpha$ has $\mathrm{var}(C') = \mathrm{var}(C) \setminus \mathrm{var}(\alpha)$; taking unions gives $\mathrm{var}(M) = \mathrm{var}(\widetilde{M}) \setminus \mathrm{var}(\alpha)$, and for any $x \in \mathrm{lit}(M)$ we have $\mathrm{var}(x) \notin \mathrm{var}(\alpha)$, so $x \in C' \iff x \in \iota(C')$, yielding $\mathrm{ld}_M(x) = \mathrm{ld}_{\widetilde{M}}(x)$. (L3) holds since $|C'| \le |\iota(C')| \le p$. For (L4), $\widetilde{M} \subseteq S = F \setminus Q$ gives $Q \cap \widetilde{M} = \emptyset$ and $c(Q \cup \widetilde{M}) = c(Q) + c(M)$; (L2) gives $\mathrm{var}(Q \cup \widetilde{M}) = \mathrm{var}(Q) \sqcup \mathrm{var}(M)$ and $n(Q \cup \widetilde{M}) = n(Q) + n(M)$; hence $\delta(Q \cup \widetilde{M}) = \delta(Q) + \delta(M)$. By Lemma 1(3), $\delta(M) \ge 1$ and $\delta(Q \cup \widetilde{M}) \le \delta(F)$, with equality iff $Q \cup \widetilde{M} = F$, i.e., $\widetilde{M} = S$.

**(b)** We prove by strong induction on $n \in \mathbb{N}_0$ that for every $G \in \mathcal{MU}_{\delta = 1}$ with $n(G) = n$: if $n = 0$ then $G = \{\bot\} \in \mathcal{MU}'_{\delta = 1}$; if $n \ge 1$ then $G \notin \mathcal{MU}'_{\delta = 1}$ and $s(G) \ge c_s(G) \ge n + 1$.

For $n = 0$, the only unsatisfiable clause-set with empty variable set is $\{\bot\}$, which has $\delta(\{\bot\}) = 1$ and is vacuously nonsingular ($\mathrm{lit}(\{\bot\}) = \emptyset$).

Now let $n \ge 1$ and assume the claim holds for all smaller values. First observe that if $G \in \mathcal{MU}_{\delta = 1}$ with $n(G) = n$ is *not* nonsingular, then $\mathrm{Sing}(G) \neq \emptyset$ (by Lemma 1(1)), so Lemma 3 produces $H \in \mathcal{MU}'_{\delta = 1}$ with $n(H) < n$; by the induction hypothesis we must have $n(H) = 0$ and $H = \{\bot\}$, whence Lemma 3(2) yields $s(G) \ge c_s(G) \ge n + 1$.

It therefore suffices to show that no $F \in \mathcal{MU}'_{\delta = 1}$ has $n(F) = n \ge 1$. Suppose for contradiction that such an $F$ exists. Pick any $v \in \mathrm{var}(F)$ (note $\bot \notin F$, since otherwise minimality gives $F = \{\bot\}$ and $n = 0$). Apply part (a) to $Q := \emptyset$ and $\alpha := \langle v \mapsto 1 \rangle$ (so $E_\alpha = \{\overline{v}\}$ and $\overline{E_\alpha} = \{v\}$) to obtain $G_1 \in \mathcal{MU}$ and $Q_0 := \widetilde{G_1} \subseteq F \setminus F_v$. Because $F \in \mathcal{MU}'$, $|F_v| = \mathrm{ld}_F(v) \ge 2$, so $Q_0 \subsetneq F$. By minimality of $F$, $Q_0 \in \mathcal{SAT}$; thus $v \in \mathrm{var}(Q_0)$ (otherwise $Q_0 = G_1 \in \mathcal{USAT}$). By (L1)–(L2), $c(Q_0) = c(G_1)$ and $\mathrm{var}(G_1) = \mathrm{var}(Q_0) \setminus \{v\}$, so $n(G_1) = n(Q_0) - 1 < n$ and $\delta(Q_0) = \delta(G_1) - 1$. Since $\delta(G_1) \ge 1$ and $\delta(Q_0) < \delta(F) = 1$ (Lemma 1(3)), we have $\delta(Q_0) = 0$ and $\delta(G_1) = 1$.

Put $S_0 := F \setminus Q_0 \neq \emptyset$, choose $\alpha_1 \in \mathcal{TASS}(\mathrm{var}(Q_0))$ with $\alpha_1 * Q_0 = \top$, and apply part (a) to $(Q_0, \alpha_1)$ to obtain $M_1 \in \mathcal{MU}$ and $\widetilde{M_1} \subseteq S_0$. By (L4), $1 = \delta(Q_0) + 1 \le \delta(Q_0 \cup \widetilde{M_1}) \le \delta(F) = 1$, forcing $\widetilde{M_1} = S_0$. By definition of $\widetilde{M_1}$, every clause of $S_0$ is disjoint from $\overline{E_{\alpha_1}}$, so $\mathrm{ld}_{S_0}(y) = 0$ and hence $\mathrm{ld}_{Q_0}(y) = \mathrm{ld}_F(y) \ge 2$ for every $y \in \overline{E_{\alpha_1}}$.
- If $n(G_1) = 0$, then $G_1 = \{\bot\}$ and $c(Q_0) = 1$; since $\bot \notin F$ and $Q_0 \subseteq F \setminus F_v$, we have $Q_0 = \{\{\overline{v}\}\}$. Because $\alpha_1 * Q_0 = \top$, $\overline{v} \in \overline{E_{\alpha_1}}$, contradicting $\mathrm{ld}_{Q_0}(\overline{v}) = 1 < 2$.
- If $n(G_1) \ge 1$, then for each $u \in \mathrm{var}(G_1) = \mathrm{var}(Q_0) \setminus \{v\}$, the unique literal $y_u \in \{u, \overline{u}\} \cap \overline{E_{\alpha_1}}$ satisfies $\mathrm{ld}_{G_1}(y_u) = \mathrm{ld}_{Q_0}(y_u) \ge 2$ (by (L2)), so $y_u \notin \mathrm{Sing}(G_1)$. Thus $\mathrm{Sing}(G_1)$ contains at most one of $\{u, \overline{u}\}$ for each $u \in \mathrm{var}(G_1)$, giving $s(G_1) \le n(G_1)$, contradicting the induction hypothesis on $G_1$ ($s(G_1) \ge n(G_1) + 1$). $\square$

---

## 3. Proofs of Theorems 1 and 2

### Proof of Theorem 1

Recall the recursive sequences $C_1 := 1$, $d_1 := 1$, and for $k \ge 2$:
$$e_k := \sum_{i=0}^{k} d_{k-1}^i, \qquad C_k := (C_{k-1} + k + 1)^{e_k}, \qquad d_k := 2 d_{k-1} e_k.$$
Clearly $C_k, d_k$ are positive integers and $1 \le C_1 \le C_2 \le \dots$, $1 \le d_1 \le d_2 \le \dots$. (For $k \le 0$, $\mathcal{MU}'_{\delta = k} = \emptyset$ by Lemma 1(3); for $p = 0$, the only element of $\mathcal{MU} \cap (0\text{--}\mathcal{CLS})$ is $\{\bot\}$ with $k = 1$ and $n(\{\bot\}) = 0$.)

We prove by induction on $k \ge 1$ that for all integers $p \ge 1$ and all $F \in \mathcal{MU}'_{\delta = k} \cap (p\text{--}\mathcal{CLS})$,
$$n(F) \le C_k \cdot p^{d_k}.$$

**Base case ($k = 1$).** By Lemma 4(b), $F = \{\bot\}$, so $n(F) = 0 \le 1 \cdot p^1 = C_1 p^{d_1}$.

**Inductive step ($k \ge 2$).** Assume the claim holds for all $j \in \{1, \dots, k - 1\}$. Set $C := C_{k-1} \ge 1$, $d := d_{k-1} \ge 1$, and $K := C + k + 1$. By monotonicity of $(C_j)$ and $(d_j)$, every $H \in \mathcal{MU}'_{\delta = j} \cap (q\text{--}\mathcal{CLS})$ with $1 \le j \le k - 1$ and $q \ge 1$ satisfies $n(H) \le C q^d$.

Fix any integer $p \ge 1$ and any $F \in \mathcal{MU}'_{\delta = k} \cap (p\text{--}\mathcal{CLS})$.

*Helper estimate.* For any $G \in \mathcal{MU} \cap (p\text{--}\mathcal{CLS})$ with $1 \le \delta(G) \le k - 1$ and any integer $a \ge 0$ satisfying $s(G) \le pa$, we claim
$$n(G) \le pa + C p^{2d} (a + 1)^d, \qquad \text{and hence} \qquad (a + 1) + n(G) + (k - 1) \le K p^{2d} (a + 1)^d.$$
Indeed, Lemma 3 provides $t \ge 0$ and $H \in \mathcal{MU}'_{\delta(G)} \cap ((t + 1)p\text{--}\mathcal{CLS})$ with $n(G) = t + n(H)$ and $t \le s(G) \le pa$. Since $p \ge 1$, we have $1 \le (t + 1)p \le (pa + 1)p = p^2 a + p \le p^2(a + 1)$. Applying the induction hypothesis to $H$ yields $n(H) \le C ((t + 1)p)^d \le C p^{2d}(a + 1)^d$, giving $n(G) \le pa + C p^{2d}(a + 1)^d$. Since $p \ge 1$, $d \ge 1$, $a + 1 \ge 1$, and $k \ge 2$, we have $a + 1 \le p^{2d}(a + 1)^d$, $pa \le p(a + 1) \le p^{2d}(a + 1)^d$, and $k - 1 \le (k - 1) p^{2d}(a + 1)^d$; summing gives
$$(a + 1) + n(G) + (k - 1) \le (1 + 1 + C + k - 1) p^{2d} (a + 1)^d = K p^{2d} (a + 1)^d.$$
*(Also $(a + 1) + n(G) \le K p^{2d}(a + 1)^d$ since $k - 1 \ge 1 > 0$.)*

*Decomposition of $F$.* Because $\delta(F) = k \ge 2$, we have $\bot \notin F$ and $n(F) \ge 1$. Pick any $v \in \mathrm{var}(F)$. Apply Lemma 4(a) to $Q := \emptyset$ and $\alpha := \langle v \mapsto 1 \rangle$ to obtain $G_1 \in \mathcal{MU} \cap (p\text{--}\mathcal{CLS})$ and its lift $Q_0 := \widetilde{G_1} \subseteq F \setminus F_v$. Put $S_0 := F \setminus Q_0 \supseteq F_v$. Since $F \in \mathcal{MU}'$, $|S_0| \ge |F_v| = \mathrm{ld}_F(v) \ge 2$, so $Q_0 \subsetneq F$ is satisfiable. Hence $v \in \mathrm{var}(Q_0)$ (else $Q_0 = G_1 \in \mathcal{USAT}$), $\mathrm{var}(G_1) = \mathrm{var}(Q_0) \setminus \{v\}$, $n(Q_0) = n(G_1) + 1$, $c(Q_0) = c(G_1)$, and $\delta(Q_0) = \delta(G_1) - 1$.

We verify that $1 \le \delta(G_1) \le k - 1$ (equivalently, $0 \le \delta(Q_0) \le k - 2$). By Lemma 1(3), $\delta(G_1) \ge 1$ and $\delta(Q_0) \le k - 1$. Suppose for contradiction that $\delta(Q_0) = k - 1$. Pick $\alpha \in \mathcal{TASS}(\mathrm{var}(Q_0))$ with $\alpha * Q_0 = \top$, and apply Lemma 4(a) to $(Q_0, \alpha)$ to obtain $M \in \mathcal{MU}$ and $\widetilde{M} \subseteq S_0$. By (L4), $k = \delta(Q_0) + 1 \le \delta(Q_0 \cup \widetilde{M}) \le k$, so $\widetilde{M} = S_0$ and $\delta(M) = 1$. Then $c(M) = |\widetilde{M}| = |S_0| \ge 2$, so $n(M) = c(M) - 1 \ge 1$. By Lemma 4(b), there exists $x \in \mathrm{Sing}(M)$. Since $\mathrm{var}(M) \cap \mathrm{var}(Q_0) = \emptyset$ and $F = Q_0 \sqcup S_0 = Q_0 \sqcup \widetilde{M}$, (L2) gives $\mathrm{ld}_F(x) = \mathrm{ld}_{\widetilde{M}}(x) = \mathrm{ld}_M(x) = 1$, contradicting $F \in \mathcal{MU}'$. Thus $0 \le \delta(Q_0) \le k - 2$ and $1 \le \delta(G_1) \le k - 1$.

Next, inductively extend $Q_0$ to a strictly increasing chain $Q_0 \subsetneq Q_1 \subsetneq \dots \subsetneq Q_r = F$: as long as $Q_{q-1} \subsetneq F$ ($q \ge 1$), set $S_{q-1} := F \setminus Q_{q-1} \neq \emptyset$, choose $\alpha_q \in \mathcal{TASS}(\mathrm{var}(Q_{q-1}))$ with $\alpha_q * Q_{q-1} = \top$ (as $F \in \mathcal{MU}$), apply Lemma 4(a) to $(Q_{q-1}, \alpha_q)$ to obtain $M_q \in \mathcal{MU} \cap (p\text{--}\mathcal{CLS})$ and $\widetilde{M_q} \subseteq S_{q-1}$, and put $Q_q := Q_{q-1} \sqcup \widetilde{M_q}$. Set $S_r := F \setminus Q_r = \emptyset$.

Since $Q_0 \subsetneq F$, we have $r \ge 1$. By (L4), $\delta(Q_q) = \delta(Q_{q-1}) + \delta(M_q) \ge \delta(Q_{q-1}) + 1$ for every $1 \le q \le r$, and $\delta(Q_r) = \delta(F) = k$. Since $\delta(Q_0) \ge 0$, the chain terminates with $1 \le r \le k$.

We verify that $1 \le \delta(M_q) \le k - 1$ for every $q \in \{1, \dots, r\}$. We have $\delta(M_q) \ge 1$ by Lemma 1(3), and $\delta(M_q) = \delta(Q_q) - \delta(Q_{q-1}) \le k - \delta(Q_{q-1})$. Whenever $\delta(Q_{q-1}) \ge 1$ (which holds for all $q \ge 2$, and for $q = 1$ if $\delta(Q_0) \ge 1$), this yields $\delta(M_q) \le k - 1$. In the remaining case $q = 1$ and $\delta(Q_0) = 0$ (so $\delta(G_1) = 1$), suppose for contradiction that $\delta(M_1) = k$. Then $\delta(Q_0 \cup \widetilde{M_1}) = k = \delta(F)$, so $\widetilde{M_1} = S_0$ by (L4). Hence every clause of $S_0$ is disjoint from $\overline{E_{\alpha_1}}$, giving $\mathrm{ld}_{Q_0}(y) = \mathrm{ld}_F(y) \ge 2$ for every $y \in \overline{E_{\alpha_1}}$. Just as in Lemma 4(b): if $n(G_1) = 0$, then $G_1 = \{\bot\}$ and $Q_0 = \{\{\overline{v}\}\}$ (since $\bot \notin F$), so $\overline{v} \in \overline{E_{\alpha_1}}$ while $\mathrm{ld}_{Q_0}(\overline{v}) = 1 < 2$; if $n(G_1) \ge 1$, then for each $u \in \mathrm{var}(G_1) = \mathrm{var}(Q_0) \setminus \{v\}$ the literal $y_u \in \{u, \overline{u}\} \cap \overline{E_{\alpha_1}}$ satisfies $\mathrm{ld}_{G_1}(y_u) = \mathrm{ld}_{Q_0}(y_u) \ge 2$, forcing $s(G_1) \le n(G_1)$ and contradicting Lemma 4(b) ($s(G_1) \ge n(G_1) + 1$). Therefore $1 \le \delta(M_q) \le k - 1$ for all $1 \le q \le r$.

*Backward polynomial bound.* For $q \in \{0, 1, \dots, r\}$, put $a_q := |S_q| \in \mathbb{N}_0$, so $a_r = 0$, and for $1 \le q \le r$, since $S_{q-1} = \widetilde{M_q} \sqcup S_q$, we have
$$a_{q-1} = a_q + |\widetilde{M_q}| = a_q + c(M_q) = a_q + n(M_q) + \delta(M_q).$$
Fix any $q \in \{1, \dots, r\}$ and any $x \in \mathrm{Sing}(M_q)$. By (L2), $\mathrm{var}(x) \in \mathrm{var}(M_q)$ is disjoint from $\mathrm{var}(Q_{q-1})$ (so $\mathrm{ld}_{Q_{q-1}}(x) = 0$) and $\mathrm{ld}_{\widetilde{M_q}}(x) = \mathrm{ld}_{M_q}(x) = 1$. Since $F = Q_{q-1} \sqcup \widetilde{M_q} \sqcup S_q$ and $\mathrm{ld}_F(x) \ge 2$, we have $\mathrm{ld}_{S_q}(x) \ge 1$. Hence
$$s(M_q) \le \sum_{x \in \mathrm{Sing}(M_q)} \mathrm{ld}_{S_q}(x) = \sum_{D \in S_q} |D \cap \mathrm{Sing}(M_q)| \le \sum_{D \in S_q} |D| \le p \cdot |S_q| = p a_q.$$
Applying the helper estimate to $G = M_q$ with $a = a_q$ (since $1 \le \delta(M_q) \le k - 1$) gives
$$a_{q-1} + 1 = (a_q + 1) + n(M_q) + \delta(M_q) \le (a_q + 1) + n(M_q) + (k - 1) \le K p^{2d} (a_q + 1)^d.$$
By downward induction on $q = r, r - 1, \dots, 0$, we obtain
$$a_q + 1 \le (K p^{2d})^{\sum_{i=0}^{r - q - 1} d^i}$$
(at $q = r$, the empty sum is $0$ and $a_r + 1 = 1 = (K p^{2d})^0$; from $q$ to $q - 1$, $K p^{2d} ((K p^{2d})^{\sum_{i=0}^{r-q-1} d^i})^d = (K p^{2d})^{1 + \sum_{i=1}^{r-q} d^i} = (K p^{2d})^{\sum_{i=0}^{r-q} d^i}$). Setting $q = 0$ and using $r \le k$ and $K p^{2d} \ge 1$, $d \ge 1$,
$$a_0 + 1 \le (K p^{2d})^{\sum_{i=0}^{k-1} d^i}.$$

Similarly, every $x \in \mathrm{Sing}(G_1)$ has $\mathrm{var}(x) \in \mathrm{var}(G_1) = \mathrm{var}(Q_0) \setminus \{v\}$, so $\mathrm{ld}_{Q_0}(x) = \mathrm{ld}_{G_1}(x) = 1$ by (L2); since $F = Q_0 \sqcup S_0$ and $\mathrm{ld}_F(x) \ge 2$, we have $\mathrm{ld}_{S_0}(x) \ge 1$, giving $s(G_1) \le \sum_{D \in S_0} |D| \le p a_0$. Finally, by (L4), $\mathrm{var}(F) = \mathrm{var}(Q_r) = \mathrm{var}(Q_0) \sqcup \bigsqcup_{q=1}^r \mathrm{var}(M_q)$, and since $n(M_q) < c(M_q) = |\widetilde{M_q}|$ and $\sum_{q=1}^r |\widetilde{M_q}| = |S_0| = a_0$,
$$n(F) = n(Q_0) + \sum_{q=1}^r n(M_q) = 1 + n(G_1) + \sum_{q=1}^r n(M_q) \le (a_0 + 1) + n(G_1).$$
Applying the helper estimate to $G = G_1$ with $a = a_0$ (since $1 \le \delta(G_1) \le k - 1$) yields
$$n(F) \le K p^{2d} (a_0 + 1)^d \le K p^{2d} \cdot (K p^{2d})^{d \sum_{i=0}^{k-1} d^i} = (K p^{2d})^{\sum_{i=0}^{k} d^i} = C_k \cdot p^{d_k}.$$
This completes the induction and proves Theorem 1. $\square$

---

### Proof of Theorem 2

Let $k \in \mathbb{Z}$ and let $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$. By Lemma 1(3), $k \ge 1$, and $F \neq \top$, so all clauses of $F$ share a unique common length $p \in \mathbb{N}_0$ (in particular $F \in p\text{--}\mathcal{CLS}$).

- If $k = 1$, then $F = \{\bot\}$ by Lemma 4(b), so $n(F) = 0 = B(1)$.
- Assume $k \ge 2$. First, $p \ge 2$: if $p = 0$ then $F = \{\bot\}$ gives $\delta(F) = 1 \neq k$; if $p = 1$ then $F$ is an unsatisfiable set of unit clauses, so $F$ contains $\{\{v\}, \{\overline{v}\}\}$ for some $v \in \mathrm{var}(F)$, forcing $F = \{\{v\}, \{\overline{v}\}\}$ by minimality and contradicting $\mathrm{ld}_F(v) \ge 2$. Also, picking any $C \in F$ gives $p = |C| = |\mathrm{var}(C)| \le n(F)$.

  Write $n := n(F)$. Since $F \in \mathcal{USAT}$, every total assignment $\tau \in \mathcal{TASS}(\mathrm{var}(F))$ falsifies at least one clause $C \in F$. Each clause $C \in F$ has $|C| = p$ and is complement-free, so it is falsified by exactly $2^{n - p}$ total assignments in $\mathcal{TASS}(\mathrm{var}(F))$. By the union bound,
  $$2^n = |\mathcal{TASS}(\mathrm{var}(F))| \le \sum_{C \in F} 2^{n - p} = c(F) \cdot 2^{n - p},$$
  and dividing by $2^{n - p} > 0$ gives $2^p \le c(F) = n + k$. Combining with Theorem 1 ($n \le C_k p^{d_k}$, valid since $p \ge 1$) yields
  $$2^p \le C_k p^{d_k} + k \le (C_k + k) p^{d_k}.$$

  Now put $m := 2 d_k \ge 2$, and divide $p$ by $m$: $p = m q + b$ with $q, b \in \mathbb{N}_0$ and $0 \le b < m$. Then $p < m(q + 1)$, so $p^m < m^m (q + 1)^m$. By the elementary inequality $u + 1 \le 2^u$ for all $u \in \mathbb{N}_0$ (verified by induction: $1 \le 2^0$, and $u + 2 \le 2(u + 1) \le 2^{u+1}$), we have $(q + 1)^m \le (2^q)^m = 2^{mq} \le 2^{mq + b} = 2^p$, and hence
  $$p^{2 d_k} < (2 d_k)^{2 d_k} \cdot 2^p.$$
  Squaring $2^p \le (C_k + k) p^{d_k}$ and substituting this bound yields
  $$2^{2p} \le (C_k + k)^2 p^{2 d_k} < (C_k + k)^2 (2 d_k)^{2 d_k} \cdot 2^p.$$
  Dividing by $2^p > 0$ gives $2^p < (C_k + k)^2 (2 d_k)^{2 d_k}$. Since $p + 1 \le 2^p$, we obtain
  $$p \le (C_k + k)^2 (2 d_k)^{2 d_k} - 1 = P_k,$$
  and therefore (applying Theorem 1 again, since $P_k \ge p \ge 2 \ge 1$)
  $$n(F) \le C_k \cdot p^{d_k} \le C_k \cdot P_k^{d_k} = B(k).$$
  This answers Question `que:uniformns` in the affirmative for every fixed $k \in \mathbb{Z}$. $\square$

---

## 4. Concluding Remarks

1. **Finitely many isomorphism types (`main.tex`, L4631).** Up to renaming variables into $\{1, \dots, n(F)\}$, every $F \in \overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$ (for $k \ge 1$) is a subset of the at most $3^{B(k)}$ complement-free clauses over $\{1, \dots, B(k)\}$, so $\overline{\mathcal{U}}\mathcal{MU} \cap \mathcal{MU}'_{\delta = k}$ contains only finitely many isomorphism types (and similarly $\mathcal{MU}'_{\delta = k} \cap (p\text{--}\mathcal{CLS})$ contains only finitely many isomorphism types for each fixed $k, p$).
2. **Non-optimality of $C_k, d_k$ and $B(k)$.** The bounds $C_k, d_k, P_k, B(k)$ are chosen for simplicity rather than tightness (for instance, for $k = 2$, Kleine Büning's 2000 characterization $\mathcal{MU}'_{\delta = 2} = \{D_n : n \ge 2\}$ gives $n(F) \le p$ in Theorem 1 and $n(F) = p = 2$ in Theorem 2). Note also that $2^p < P_k + 1$ actually gives the sharper bound $p \le \lfloor \log_2 P_k \rfloor$.
3. **Scope note.** Both Theorem 1 and Theorem 2 strictly require *minimal* unsatisfiability (the broader class of nonsingular matching-lean clause-sets $\mathcal{MLEAN}'_{\delta = k}$ has unbounded $n(F)$ even at $p = 4$) and *nonsingularity* (the translation $t_p$ of `main.tex` L2090 yields singular $p$-uniform MUs of deficiency $k = 1$ with arbitrarily large $n(F)$ for $p \ge 3$).
