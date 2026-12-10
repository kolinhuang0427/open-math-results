# Exponential Size Lower Bounds for Explicit and Bounded-Projection OBDD Refutations of Random 3-CNFs Across All Variable Orderings

> **Verification Label:** Written proof, internally audited (blind Pro audit `audit-116` Pass 2 PASS; independent Gate 1 exact verifier `check-76` PASS; Gate 5 coordinator-verified; not externally peer reviewed).

---

## 1. Problem Statement, Context, and Main Results

### 1.1 Verbatim Primary-Source Open Question

In Nathan Segerlind, *"Nearly-Exponential Size Lower Bounds for Symbolic Quantifier Elimination Algorithms and OBDD-Based Proofs of Unsatisfiability"*, `arXiv:cs/0701054v1` (submitted January 9, 2007; also `ECCC TR07-009`), `OBDDtl.tex`, Section 1.5 ("Open Questions", `\label{concSect}`, lines 485–489), Segerlind poses:

> *"What can be said about the expected size of a (tree-like) OBDD refutation of a random $3$-CNF? This is open even for the explicit OBDD construction method. It would be especially interesting if such an analysis could explain some of the threshold behavior observed in [cdasv2003, aguirre01random]."*

Here `[cdasv2003]` is Coarfa, Demopoulos, Aguirre, Subramanian, and Vardi (*Constraints* 8(3):243–261, 2003), and `[aguirre01random]` is Aguirre and Vardi (*CP* 2001, pp. 121–136). In `OBDDtl.tex` Section 1.1 (lines 172–190), the **explicit OBDD construction method** (also called the "OBDD apply" method, `OBDD(∧)`) selects an arbitrary variable ordering $\pi$ (which may depend on the input CNF $F$) and repeatedly conjoins clauses of $F$ according to an arbitrary schedule until producing the identically false OBDD. In Section 3 (`\label{proofSystems}`, Definition `obddSystem-defn`, lines 665–698), Segerlind formalizes the general OBDD refutation system of Atserias, Kolaitis, and Vardi (*CP* 2004) with Conjunction, Projection ($\exists$), and Subsumption/Weakening over $\pi$-OBDDs using a single static order $\pi$.

### 1.2 Relation to Prior Work and Scope Boundaries

- **Friedman–Xu (`ECCC TR13-018`, Jan 2013):** Proved w.h.p. $2^{\varepsilon n}$ lower bounds on random $3$-CNFs for `OBDD*` (where the variable ordering $\pi$ is **fixed and predetermined before** sampling the random $3$-CNF $F$) and on random $3$-XOR formulas for `OBDD+` (fixed clause-processing order). In Section 5 (p. 11), Friedman and Xu explicitly highlighted the unrestricted variable-order problem (even without weakening) as open, identifying a fundamental barrier: any clause-count walk down an `OBDD(∧)` proof must stop at clause count $\delta n$ with $\delta > 1/6$ (because random $3$-CNFs contain $\approx n/6$ pairwise disjoint clauses, which have linear-size OBDDs in a suitable ordering $\pi$), where standard small-set SDR/expansion techniques fail.
- **Refuted preprint warning:** Tveretina (`arXiv:1701.02275v3`, 2017) claimed that Resolution p-simulates `OBDD(∧)`, which would have implied random $3$-CNF lower bounds via Chvátal–Szemerédi (1988). However, **Buss–Itsykson–Knop–Sokolov (`ECCC TR18-041` / `LIPIcs.CCC.2018.16`)** refuted this claim, proving that Resolution does *not* polynomially simulate `OBDD(∧)` and separating `OBDD(∧, reordering)` from `OBDD(∧)`.
- **Structured/explicit formulas vs. random $3$-CNFs:** Exponential lower bounds for `OBDD(∧, reordering)` were established for explicit Tseitin and pigeonhole formulas by Itsykson–Knop–Romashchenko–Sokolov (`LIPIcs.STACS.2017.43` / `ECCC TR19-001`), for bounded-projection `1-NBP(∧, ∃^{\varepsilon n})` on explicit Tseitin formulas by Buss–Itsykson–Knop–Riazanov–Sokolov (`ECCC TR20-073` / *ACM TOCL* 2021), and for `OBDD(∧, ∃, reordering)` algorithms on `BPHP^{n+1}_n` / linear-code formulas by Itsykson–Ovcharov (`LIPIcs.SAT.2024.19`). Recently, de Colnet–Laarman–Lee (`arXiv:2603.15463v2` / `LIPIcs.SAT.2026.13`) determined compilability thresholds of random **$2$-CNFs** to single OBDDs (for $1/2 < \delta < 1$, where $2$-CNFs are satisfiable). None of these settle `OBDD(∧)` or `OBDD(∧, reordering)` refutations of random $3$-CNFs over all $n!$ variable orderings simultaneously.

**What this proof settles and what remains open:**
1. **Unconditionally settled:** We completely resolve Segerlind's explicitly flagged subcase (*"This is open even for the explicit OBDD construction method"*) and the open problem of Friedman–Xu (`TR13-018` §5), proving a w.h.p. $2^{\Omega(n)}$ size lower bound — and hence an exact **$2^{\Theta(n)}$ expected refutation size** — on random $3$-CNFs simultaneously over **all $n!$ variable orderings $\pi$** and **all clause-combination schedules** (both tree-like and DAG-like).
2. **Strictly stronger model:** Our lower bound holds for full **DAG-like `nOBDD(∧, ∃^{\gamma n}, reordering)`** refutations — allowing **nondeterministic** (possibly non-complete/reduced) OBDDs, **arbitrary dynamic variable reordering** at every step, and **existential projection $\exists x$** on up to $\gamma n$ distinct variables — and in fact exhibits a $2^{\Omega(n)} \times 2^{\Omega(n)}$ lower-triangular fooling submatrix with $1$s on the diagonal in a cut matrix of an intermediate line, yielding the identical $2^{\Omega(n)}$ lower bound for deterministic OBDDs, nondeterministic OBDDs, $\oplus$-OBDDs, and cut-rank/tree-tensor-network diagrams over every field $\mathbb{F}$.
3. **Density scaling & $k$-CNFs:** The proof yields explicit constants $c(\Delta) = \Omega(\Delta^{-10})$ (sharpenable to $\Omega(\Delta^{-6-\eta})$) extending to polynomial clause densities $\Delta(n) = o(n^{1/10})$ (up to $o(n^{1/6-\eta})$), as well as $2^{\Omega(n)}$ lower bounds for random $k$-CNFs for every fixed $k \ge 3$.
4. **Explicit open scope boundary (NOT claimed):** Unrestricted tree-like or DAG-like `OBDD(∧, ∃)` and `OBDD(∧, weakening)` (allowing arbitrary weakening or existential projection on $\Omega(n)$ variables without the $\gamma n$ cap) on random $3$-CNFs remain open. Note that tree-like `OBDD(∧, weakening)` polynomially simulates tree-like unary Cutting Planes (`CP*`) and Gaussian elimination over $\mathbb{F}_2$ (Atserias–Kolaitis–Vardi 2004), and superpolynomial lower bounds on random $3$-CNFs remain open even for tree-like Cutting Planes.

### 1.3 Proof Overview: Bypassing the Friedman–Xu $\delta > 1/6$ Barrier

Instead of tracking clause count $|F_i|$ along a refutation (which hits Friedman–Xu's $\delta > 1/6$ disjoint-clause barrier), we track the **primal treewidth** $\mathrm{tw}(G_{F_i})$ of the syntactic clause support $F_i \subseteq F$:
1. Every unsatisfiable subformula $U \subseteq F$ has $\mathrm{tw}(G_U) \ge \mathrm{Width}_{\mathrm{Res}}(U) - 1 = \Omega(n)$ (Lemmas 3.1–3.2).
2. At the first line $D_{i^*}$ whose clause support crosses a small linear treewidth threshold $M = \Theta(n)$, neither Projection nor Reordering changes $F_i$, so $D_{i^*} = D_j \land D_\ell$ must be a **Conjunction** over a **common** variable ordering $\pi$, with $\mathrm{tw}(G_{F_j}) \le M$, $\mathrm{tw}(G_{F_\ell}) \le M$, and $\mathrm{tw}(G_{F_j \cup F_\ell}) > M$.
3. By a self-contained **Linear Matching Width Lemma** ($\mathrm{tw}(G) \le \mathrm{pw}(G) \le 2\,\mu_\pi(G)$, proved via submodular monotonicity of rightmost minimum vertex covers, Lemma 3.3) and subadditivity of $\mu_\pi$ under edge union, at least one premise $S^* \in \{F_j, F_\ell\}$ satisfies **both** $\mathrm{tw}(G_{S^*}) \le M$ **and** $\mu_\pi(G_{S^*}) > M/4$.
4. Because $\mathrm{tw}(G_{S^*}) \le M$, bottom-up greedy tree-decomposition pruning removes a tiny separator $W$ of size $|W| \le \lfloor n/(r_0+1)\rfloor(M+1)$ leaving components of size $\le r_0$ (Lemma 3.4). Removing the few clauses touching $W$ splits the rest of $S^*$ into pairwise variable-disjoint small-size subformulas that inherit small-set expansion, forcing **unconditional global expansion** $|V(A)| \ge y'|A|$ ($y' > 3/2$) for **every** $A \subseteq S^*$ regardless of $|A|$ (Lemma 3.6) — completely eliminating the $\delta > 1/6$ obstruction!
5. Finally, the two-sided **Projection Sandwich** $f_{F_i} \le D_i \le f_{F_i^{\neg P}}$ together with a dummy-clause bounded-overlap SDR lemma (Lemma 3.5) turns $\mu_\pi(G_{S^*}) > M/4$ into $\Omega(n)$ pairwise disjoint crossing clauses outside $P$ and a $2^{\Omega(n)} \times 2^{\Omega(n)}$ lower-triangular fooling submatrix for $D_r$ (Lemma 3.7).

---

## 2. Formal Definitions

Let $X = \{x_1, \dots, x_n\}$ be a set of $n \ge 3$ Boolean variables. A *literal* is $x_i$ or $\neg x_i$. A *$k$-clause* ($k \ge 1$) is a disjunction of $k$ literals over $k$ distinct variables of $X$. For a clause $C$, $V(C) \subseteq X$ denotes the set of variables occurring in $C$; for a set of clauses $A$, $V(A) := \bigcup_{C \in A} V(C)$, and its *unique-neighbor boundary* is
$$\partial_1(A) := \{x \in V(A) : |\{C \in A : x \in V(C)\}| = 1\}.$$
A *$k$-CNF* $F$ is a finite set (or multiset, with $\mathrm{set}(F)$ its underlying set of distinct clauses) of $k$-clauses; its Boolean function $f_F : \{0,1\}^X \to \{0,1\}$ is $f_F(\alpha) := \bigwedge_{C \in \mathrm{set}(F)} C(\alpha)$ (with $f_\emptyset \equiv 1$). For $g, h : \{0,1\}^X \to \{0,1\}$, we write $g \le h$ (equivalently $g \models h$) if $g(\alpha) \le h(\alpha)$ for all $\alpha \in \{0,1\}^X$.

**Primal graph, treewidth, and pathwidth.** For any set of clauses $A$ over $X$, its *primal graph* is the simple undirected graph $G_A = (X, E_A)$ with vertex set $X$ (variables outside $V(A)$ are isolated) and edge set
$$E_A := \left\{\{u, v\} \in \binom{X}{2} : \exists C \in A,\; \{u, v\} \subseteq V(C)\right\}.$$
Note that $E_{A_1 \cup A_2} = E_{A_1} \cup E_{A_2}$. A *tree decomposition* of a graph $G = (V, E)$ is a pair $(T, \{B_t\}_{t \in V(T)})$, where $T$ is a finite tree and $B_t \subseteq V$ ($t \in V(T)$) satisfy:
1. *(Vertex coverage)* $\bigcup_{t \in V(T)} B_t = V$;
2. *(Edge coverage)* for every $\{u, v\} \in E$, there exists $t \in V(T)$ with $\{u, v\} \subseteq B_t$;
3. *(Running intersection)* for every $v \in V$, the induced subgraph of $T$ on $T_v := \{t \in V(T) : v \in B_t\}$ is connected (a subtree of $T$).

The *width* of $(T, \{B_t\})$ is $\max_{t \in V(T)} |B_t| - 1$, and the *treewidth* $\mathrm{tw}(G)$ is the minimum width over all tree decompositions of $G$. A *path decomposition* is a tree decomposition where $T$ is a path, and the *pathwidth* $\mathrm{pw}(G)$ is the minimum width over all path decompositions; clearly $\mathrm{tw}(G) \le \mathrm{pw}(G)$.

**Resolution width.** A *Resolution refutation* of an unsatisfiable CNF $U$ is a sequence of non-tautological clauses $C_1, \dots, C_m = \bot$ (where $\bot$ is the empty clause) such that each $C_i$ is either in $U$, or derived from earlier $C_j = D_1 \lor x$ and $C_\ell = D_2 \lor \neg x$ as $D_1 \lor D_2$ (the resolution rule, whenever $D_1 \lor D_2$ is non-tautological), or derived from an earlier $C_j$ as a non-tautological superclause $C_i \supseteq C_j$ (weakening). The *width* of a clause $C$ is $|C|$ (its number of literals), the width of a refutation is $\max_{i} |C_i|$, and $\mathrm{Width}_{\mathrm{Res}}(U)$ is the minimum width of any Resolution refutation of $U$.

**Deterministic and nondeterministic $\pi$-OBDDs.** Let $\pi = (v_1, \dots, v_n)$ be a linear ordering of $X$. A *nondeterministic $\pi$-OBDD* ($\pi$-nOBDD) $D$ is a finite rooted directed acyclic graph whose sinks are labeled from $\{0, 1\}$, and whose non-sink nodes are either:
- *decision nodes* labeled by a variable $v \in X$, with finitely many outgoing edges each labeled $0$ or $1$, or
- *guessing nodes* (unlabeled), with finitely many unlabeled outgoing edges,

subject to the *ordering restriction*: on every directed path from the root to a sink, each variable is queried at most once, and if a decision node labeled $v_i$ precedes a decision node labeled $v_j$, then $i < j$. An assignment $\alpha \in \{0,1\}^X$ is accepted ($D(\alpha) = 1$) if and only if there exists a directed path from the root to a $1$-sink whose decision-node edge labels all agree with $\alpha$. A *deterministic $\pi$-OBDD* is a $\pi$-nOBDD with no guessing nodes in which every decision node has exactly one $0$-edge and one $1$-edge. Neither completeness nor canonical reduction is assumed. The *size* $|D|$ is the total number of nodes in $D$ (including sinks).

**The proof system `nOBDD(∧, ∃^p, reordering)` and its subsystems.** Given a CNF $F$ over $X$, a (DAG-like) refutation $\Pi = (D_1, \dots, D_s)$ of $F$ is a sequence where each $D_i$ is a $\pi_i$-nOBDD for some linear ordering $\pi_i$ on $X$, the final line satisfies $D_s \equiv 0$, and each $D_i$ ($1 \le i \le s$) is obtained by one of:
1. **Axiom:** $D_i$ computes a clause $C \in F$ (or optionally the constant $1$ function) under some ordering $\pi_i$.
2. **Conjunction ($\land$):** $D_i$ computes $D_j \land D_\ell$ for some $1 \le j, \ell < i$ satisfying $\pi_j = \pi_\ell = \pi_i$ (the premises must share a common variable ordering).
3. **Projection ($\exists$):** $D_i$ computes $\exists y \, D_j$ for some $1 \le j < i$ and $y \in X$, where $(\exists y \, g)(\alpha) := g(\alpha[y \mapsto 0]) \lor g(\alpha[y \mapsto 1])$, under $\pi_i = \pi_j$ (in fact our proof holds even if Projection simultaneously reorders to an arbitrary $\pi_i$).
4. **Reordering:** $D_i$ computes the same Boolean function as $D_j$ for some $1 \le j < i$, under an arbitrary new ordering $\pi_i$.

Let $P(\Pi) \subseteq X$ be the set of variables $y$ on which the Projection rule is applied anywhere in $\Pi$. We call $\Pi$ an **`nOBDD(∧, ∃^p, reordering)` refutation** if $|P(\Pi)| \le p$. Its size is $|\Pi| := \sum_{i=1}^s |D_i|$ (so $|\Pi| \ge \max_{1 \le i \le s} |D_i|$). Restricting to deterministic OBDDs yields **`OBDD(∧, ∃^p, reordering)`**; further setting $p = 0$ yields **`OBDD(∧, reordering)`**; additionally fixing a single ordering $\pi_1 = \dots = \pi_s = \pi$ yields DAG-like **`OBDD(∧)`**, and requiring each line to be used as a premise at most once yields tree-like **`OBDD(∧)`** (the explicit OBDD construction method).

**Random $k$-CNF models.** Let $Cl_{k, n}$ be the set of all $N_{k,n} := 2^k \binom{n}{k}$ clauses of length $k$ over $X$ (for $k = 3$, $N = 8\binom{n}{3}$). For $0 \le m \le N_{k,n}$, $\mathcal{F}_k(n, m)$ denotes the uniform distribution over all $m$-element subsets of $Cl_{k,n}$ (sampling without replacement), and $\mathcal{H}_k(n, m)$ denotes the distribution of a sequence of $m$ clauses drawn independently and uniformly from $Cl_{k,n}$ (sampling with replacement).

---

## 3. Structural and Combinatorial Lemmas

### Lemma 3.1 (Treewidth Upper-Bounds Resolution Width)

*For every unsatisfiable CNF $U$ over $X$,*
$$\mathrm{Width}_{\mathrm{Res}}(U) \le \mathrm{tw}(G_U) + 1.$$

**Proof.** Let $(T, \{B_t\}_{t \in V(T)})$ be a tree decomposition of $G_U$ of width $w = \mathrm{tw}(G_U)$, so $|B_t| \le w + 1$ for every $t \in V(T)$. Root $T$ at an arbitrary node $r_T \in V(T)$.

*Step 1 (Cliques lie in bags).* For every clause $C \in U$, $V(C)$ is a clique in $G_U$. If $C = \bot$, then $\mathrm{Width}_{\mathrm{Res}}(U) = 0 \le w + 1$ trivially; assume $\bot \notin U$. For each $v \in V(C)$, let $h(v)$ be the unique node of minimum depth (closest to $r_T$) in the nonempty connected subtree $T_v = \{t \in V(T) : v \in B_t\}$. Choose $v^* \in V(C)$ maximizing the depth of $h(v^*)$. For every $u \in V(C) \setminus \{v^*\}$, $\{u, v^*\} \in E_U$, so $T_u \cap T_{v^*} \neq \emptyset$. Since $T_{v^*}$ lies in the subtree of $T$ rooted at $h(v^*)$ while $h(u)$ has depth at most that of $h(v^*)$, the connected subtree $T_u$ must contain $h(v^*)$ (the unique entry node into the subtree rooted at $h(v^*)$). Hence $V(C) \subseteq B_{h(v^*)}$. Assign each clause $C \in U$ to a bag $t(C) \in V(T)$ with $V(C) \subseteq B_{t(C)}$.

*Step 2 (Implicational completeness within a bag).* Let $B \subseteq X$ be any set of variables and $\Phi$ be a CNF with $V(\Phi) \subseteq B$. We claim that for every non-tautological clause $C$ with $V(C) \subseteq B$ such that $\Phi \models C$, there is a Resolution derivation from $\Phi$ of some subclause $C' \subseteq C$ using only clauses over $B$ (hence of width at most $|B|$). We induct on $d := |B \setminus V(C)|$:
- If $d = 0$, then $V(C) = B$, so $C$ is falsified by a unique assignment $\alpha \in \{0,1\}^B$. Since $\Phi \models C$, $\alpha$ must falsify some clause $D \in \Phi$. As $V(D) \subseteq B$ and $\alpha$ is the unique falsifier of $C$, every literal of $D$ must occur in $C$, so $D \subseteq C$ is derived in $0$ steps.
- If $d \ge 1$, pick $x \in B \setminus V(C)$. Then $\Phi \models C \lor x$ and $\Phi \models C \lor \neg x$, both non-tautological with $|B \setminus V(C \lor x)| = |B \setminus V(C \lor \neg x)| = d - 1$. By induction, there exist Resolution derivations over $B$ from $\Phi$ of subclauses $C_1 \subseteq C \lor x$ and $C_2 \subseteq C \lor \neg x$. If $x \notin C_1$ then $C_1 \subseteq C$; if $\neg x \notin C_2$ then $C_2 \subseteq C$; otherwise resolving $C_1$ and $C_2$ on $x$ yields a non-tautological subclause of $C$, with all clauses over $B$.

*Step 3 (Bottom-up induction on $T$).* For each $t \in V(T)$, let $U_t := \{C \in U : t(C) \text{ lies in the subtree } T_t \text{ rooted at } t\}$. We prove by bottom-up induction on $t \in V(T)$ that for every non-tautological clause $C$ with $V(C) \subseteq B_t$ such that $U_t \models C$, there is a Resolution derivation of some subclause $C' \subseteq C$ from $U_t$ of width at most $w + 1$.
- *Leaf $t$:* $V(U_t) \subseteq B_t$, so the claim follows directly from Step 2 since $|B_t| \le w + 1$.
- *Internal node $t$ with children $s_1, \dots, s_d$:* Let $\mathcal{D}_a$ be the set of all non-tautological clauses $D$ with $V(D) \subseteq B_t \cap B_{s_a}$ such that $U_{s_a} \models D$. By the induction hypothesis applied to each child $s_a$, for every $D \in \mathcal{D}_a$ there is a width-$\le (w+1)$ Resolution derivation from $U_{s_a}$ of some subclause $D' \subseteq D$. Let $\mathcal{D}'_a$ be the collection of these derived subclauses, and let $U^*_t := \{C \in U : t(C) = t\} \cup \bigcup_{a=1}^d \mathcal{D}'_a$. Note $V(U^*_t) \subseteq B_t$.

  We claim $U^*_t \models C$. Suppose for contradiction that some assignment $\alpha : B_t \to \{0,1\}$ satisfies $U^*_t$ and falsifies $C$. For each child $s_a$, set $W_a := V(U_{s_a}) \cup (B_t \cap B_{s_a})$ and $\alpha_a := \alpha|_{B_t \cap B_{s_a}}$. If no assignment to $W_a$ extending $\alpha_a$ satisfied $U_{s_a}$, then $U_{s_a}$ would imply the clause $D_{\alpha_a}$ over $B_t \cap B_{s_a}$ uniquely falsified by $\alpha_a$ (namely $\bot$ if $B_t \cap B_{s_a} = \emptyset$); then $D_{\alpha_a} \in \mathcal{D}_a$, so its subclause $D'_{\alpha_a} \in \mathcal{D}'_a \subseteq U^*_t$ would be falsified by $\alpha$, contradicting that $\alpha$ satisfies $U^*_t$. Thus each $U_{s_a}$ admits a satisfying assignment $\beta_a : W_a \to \{0,1\}$ agreeing with $\alpha$ on $B_t \cap B_{s_a}$. By running intersection, every variable in $V(U_{s_a}) \cap B_t$ lies in $B_t \cap B_{s_a}$ (so $W_a \cap B_t = B_t \cap B_{s_a}$), and for $a \neq b$ every variable in $W_a \cap W_b$ lies in $B_t \cap B_{s_a} \cap B_{s_b}$. Hence $\alpha, \beta_1, \dots, \beta_d$ agree on all pairwise overlaps and glue to an assignment satisfying $U_t$ while falsifying $C$, contradicting $U_t \models C$.

  Hence $U^*_t \models C$ with $V(U^*_t) \cup V(C) \subseteq B_t$. By Step 2, some subclause $C' \subseteq C$ is derivable from $U^*_t$ in width at most $|B_t| \le w + 1$. Prepending the width-$\le (w+1)$ derivations of all clauses in $\bigcup_a \mathcal{D}'_a$ gives the required derivation from $U_t$.

Applying the claim to the root $r_T$ (where $U_{r_T} = U$) and the empty clause $C = \bot$ (with $V(\bot) = \emptyset \subseteq B_{r_T}$) yields a Resolution refutation of $U$ of width at most $w + 1$. $\square$

---

### Lemma 3.2 (Small-Set Expansion Forces Linear Primal Treewidth of Every UNSAT Subformula)

*Let $k \ge 3$ and $r_0 \ge 2$ be integers, let $y > k/2$, and let $F$ be a $k$-CNF over $X$ such that every nonempty $A \subseteq F$ with $|A| \le r_0$ satisfies $|V(A)| \ge y|A|$. Then for every unsatisfiable subformula $U \subseteq F$,*
$$\mathrm{Width}_{\mathrm{Res}}(U) > \frac{2y - k}{2}\, r_0, \qquad \text{and hence} \qquad \mathrm{tw}(G_U) \ge \left\lfloor \frac{2y - k}{2}\, r_0 \right\rfloor.$$

**Proof.** This follows Ben-Sasson–Wigderson (2001) together with Lemma 3.1; we include the complete argument for self-containment. First, every $A \subseteq U$ with $|A| \le r_0$ satisfies $|V(A')| \ge y|A'| > |A'|$ for every nonempty $A' \subseteq A$ (as $y > k/2 \ge 3/2 > 1$). By Hall's marriage theorem, $A$ admits a system of distinct representatives (SDR) $\sigma : A \to V(A)$ (an injection with $\sigma(C) \in V(C)$ for all $C \in A$); setting each $\sigma(C)$ to satisfy $C$ satisfies $A$. Thus every subset $A \subseteq U$ of size at most $r_0$ is satisfiable.

Second, for any $A \subseteq U$ with $|A| \le r_0$, every variable in $V(A) \setminus \partial_1(A)$ appears in at least $2$ clauses of $A$, so
$$k|A| = \sum_{C \in A} |V(C)| \ge |\partial_1(A)| + 2\big(|V(A)| - |\partial_1(A)|\big) = 2|V(A)| - |\partial_1(A)|,$$
giving $|\partial_1(A)| \ge 2|V(A)| - k|A| \ge (2y - k)|A|$.

Now let $C_1, \dots, C_m = \bot$ be any Resolution refutation of $U$. For any clause $C$, define its clause-complexity measure $\mu(C) := \min\{|A| : A \subseteq U,\; A \models C\}$. Then:
- $\mu(C) \le 1$ for every axiom $C \in U$;
- if $C$ is derived from $C_a, C_b$ by resolution, then $C_a \land C_b \models C$ gives $\mu(C) \le \mu(C_a) + \mu(C_b)$;
- if $C$ is derived from $C_a$ by weakening, then $C_a \models C$ gives $\mu(C) \le \mu(C_a)$;
- $\mu(\bot) > r_0 \ge 2$, because every subset of $U$ of size at most $r_0$ is satisfiable.

Let $i \in \{1, \dots, m\}$ be the smallest index with $\mu(C_i) > r_0 / 2$. Since $r_0 / 2 \ge 1$, $C_i$ is not an axiom and cannot arise by weakening from an earlier clause (which has $\mu \le r_0/2$). Hence $C_i$ is obtained by resolving two earlier clauses $C_a, C_b$ with $\mu(C_a), \mu(C_b) \le r_0/2$, so $r_0/2 < \mu(C_i) \le r_0$.

Choose $A^* \subseteq U$ with $A^* \models C_i$ and $|A^*| = \mu(C_i) \in (r_0/2, r_0]$. We claim $\partial_1(A^*) \subseteq V(C_i)$. Indeed, let $x \in \partial_1(A^*)$ appear in the unique clause $D \in A^*$. By minimality of $|A^*|$, $A^* \setminus \{D\} \not\models C_i$, so there exists an assignment $\alpha \in \{0,1\}^X$ satisfying $A^* \setminus \{D\}$ and falsifying $C_i$ (possible because $C_i$ is non-tautological). If $x \notin V(C_i)$, flipping $\alpha(x)$ if necessary to satisfy $D$ leaves $A^* \setminus \{D\}$ satisfied (as $x$ occurs in no other clause of $A^*$) and leaves $C_i$ falsified, contradicting $A^* \models C_i$. Therefore
$$|C_i| = |V(C_i)| \ge |\partial_1(A^*)| \ge (2y - k)|A^*| > \frac{2y - k}{2}\, r_0.$$
Since $\mathrm{Width}_{\mathrm{Res}}(U)$ is an integer strictly exceeding $\frac{2y - k}{2} r_0$, we have $\mathrm{Width}_{\mathrm{Res}}(U) \ge \lfloor \frac{2y-k}{2} r_0 \rfloor + 1$, and Lemma 3.1 gives $\mathrm{tw}(G_U) \ge \mathrm{Width}_{\mathrm{Res}}(U) - 1 \ge \lfloor \frac{2y-k}{2} r_0 \rfloor$. $\square$

---

### Lemma 3.3 (Linear Matching Width Lemma)

*Let $G = (V, E)$ be a simple graph on $n \ge 1$ vertices, and let $\pi = (v_1, \dots, v_n)$ be any linear ordering of $V$. For each $t \in \{0, 1, \dots, n\}$, set $L_t := \{v_1, \dots, v_t\}$, $R_t := \{v_{t+1}, \dots, v_n\}$, and let $E_t := \{\{u, w\} \in E : u \in L_t,\; w \in R_t\}$ be the bipartite cut graph across $t$, with maximum matching size $\tau_t := \mathrm{mm}_G(L_t, R_t)$. Defining the linear matching width $\mu_\pi(G) := \max_{0 \le t \le n} \tau_t$, we have*
$$\mathrm{tw}(G) \le \mathrm{pw}(G) \le 2\,\mu_\pi(G).$$

*(Remark: This bound is exact for odd cliques $K_{2m+1}$, where $\mathrm{pw}(K_{2m+1}) = 2m = 2\,\mu_\pi(K_{2m+1})$.)*

**Proof.** For each $t \in \{0, \dots, n\}$, by König's theorem for the bipartite graph $(L_t, R_t; E_t)$, the minimum size of a vertex cover of $E_t$ equals $\tau_t$. Let $\mathcal{C}_t$ be the nonempty family of all minimum vertex covers $C = A \cup D$ ($A \subseteq L_t$, $D \subseteq R_t$, $|A| + |D| = \tau_t$) of $E_t$, and pick $C_t = A_t \cup D_t \in \mathcal{C}_t$ minimizing $|A_t|$. Note $A_0 = D_0 = A_n = D_n = \emptyset$.

*Claim (Submodular Monotonicity).* For all $0 \le t < t' \le n$,
$$A_{t'} \cap L_t \subseteq A_t \qquad \text{and} \qquad D_t \cap R_{t'} \subseteq D_{t'}.$$

*Proof of Claim.* Define two candidate vertex sets:
$$\tilde{A}_{t'} := A_{t'} \setminus (L_t \setminus A_t) \subseteq L_{t'}, \qquad \tilde{D}_{t'} := D_{t'} \cup (D_t \cap R_{t'}) \subseteq R_{t'},$$
$$\hat{A}_t := A_t \cup (A_{t'} \cap L_t) \subseteq L_t, \qquad \hat{D}_t := D_t \setminus (R_{t'} \setminus D_{t'}) \subseteq R_t.$$
1. *$\tilde{A}_{t'} \cup \tilde{D}_{t'}$ covers $E_{t'}$:* Suppose $\{a, b\} \in E_{t'}$ ($a \in L_{t'}, b \in R_{t'}$) had $a \notin \tilde{A}_{t'}$ and $b \notin \tilde{D}_{t'}$. Then $b \notin D_{t'}$ and $b \notin D_t$ (as $b \in R_{t'}$). Since $A_{t'} \cup D_{t'}$ covers $E_{t'}$ and $b \notin D_{t'}$, we must have $a \in A_{t'}$. Together with $a \notin \tilde{A}_{t'}$, this forces $a \in L_t \setminus A_t$. Since $a \in L_t$ and $b \in R_{t'} \subseteq R_t$, we have $\{a, b\} \in E_t$; as $A_t \cup D_t$ covers $E_t$ and $a \notin A_t$, we must have $b \in D_t$, contradiction.
2. *$\hat{A}_t \cup \hat{D}_t$ covers $E_t$:* Suppose $\{a, b\} \in E_t$ ($a \in L_t, b \in R_t$) had $a \notin \hat{A}_t$ and $b \notin \hat{D}_t$. Then $a \notin A_t$ and $a \notin A_{t'}$ (as $a \in L_t$). Since $A_t \cup D_t$ covers $E_t$ and $a \notin A_t$, we must have $b \in D_t$. Together with $b \notin \hat{D}_t$, this forces $b \in R_{t'} \setminus D_{t'}$. Since $a \in L_t \subseteq L_{t'}$ and $b \in R_{t'}$, we have $\{a, b\} \in E_{t'}$; as $A_{t'} \cup D_{t'}$ covers $E_{t'}$ and $b \notin D_{t'}$, we must have $a \in A_{t'}$, contradiction.
3. *Size accounting:* Set $\Delta_A := |A_{t'} \cap (L_t \setminus A_t)| = |(A_{t'} \cap L_t) \setminus A_t| \ge 0$ and $\Delta_D := |(D_t \cap R_{t'}) \setminus D_{t'}| = |D_t \cap (R_{t'} \setminus D_{t'})| \ge 0$. Then
$$|\tilde{A}_{t'} \cup \tilde{D}_{t'}| = |A_{t'}| - \Delta_A + |D_{t'}| + \Delta_D = \tau_{t'} - \Delta_A + \Delta_D,$$
$$|\hat{A}_t \cup \hat{D}_t| = |A_t| + \Delta_A + |D_t| - \Delta_D = \tau_t + \Delta_A - \Delta_D.$$
Since $\tilde{A}_{t'} \cup \tilde{D}_{t'}$ covers $E_{t'}$ (size $\ge \tau_{t'}$) and $\hat{A}_t \cup \hat{D}_t$ covers $E_t$ (size $\ge \tau_t$), both inequalities hold with equality: $\Delta_A = \Delta_D$ and $\tilde{A}_{t'} \cup \tilde{D}_{t'} \in \mathcal{C}_{t'}$. Because $C_{t'}$ minimizes $|A_{t'}|$ in $\mathcal{C}_{t'}$, we have $|\tilde{A}_{t'}| = |A_{t'}| - \Delta_A \ge |A_{t'}|$, forcing $\Delta_A = 0$ and hence $\Delta_D = 0$. This proves $A_{t'} \cap L_t \subseteq A_t$ and $D_t \cap R_{t'} \subseteq D_{t'}$.

Now define bags $B_t := A_{t-1} \cup D_t \cup \{v_t\}$ for $t = 1, \dots, n$ along the path $1 - 2 - \cdots - n$. We verify all properties of a path decomposition of width at most $2\mu_\pi(G)$:
- *Bag size:* $|B_t| \le |A_{t-1}| + |D_t| + 1 \le \tau_{t-1} + \tau_t + 1 \le 2\mu_\pi(G) + 1$.
- *Vertex coverage:* $v_t \in B_t$ for every $t \in [n]$.
- *Edge coverage:* Let $\{v_i, v_j\} \in E$ with $1 \le i < j \le n$. If $v_j \in D_i$, then $\{v_i, v_j\} \subseteq B_i$. If $v_i \in A_{j-1}$, then $\{v_i, v_j\} \subseteq B_j$. Otherwise, $v_j \notin D_i$ and $v_i \notin A_{j-1}$. Since $\{v_i, v_j\} \in E_i$ and $C_i = A_i \cup D_i$ covers $E_i$, we have $v_i \in A_i$; thus $i < j - 1$ (as $v_i \notin A_{j-1}$). Let $t^* \in \{i, \dots, j-2\}$ be the largest index with $v_i \in A_{t^*}$, so $v_i \notin A_{t^*+1}$. Because $i \le t^* + 1 \le j - 1$, $\{v_i, v_j\} \in E_{t^*+1}$, so $C_{t^*+1}$ covering $E_{t^*+1}$ forces $v_j \in D_{t^*+1}$. Hence $v_i \in A_{t^*}$ and $v_j \in D_{t^*+1}$, so $\{v_i, v_j\} \subseteq B_{t^*+1}$.
- *Running intersection:* Fix $s \in [n]$. Clearly $v_s \in B_s$. For $1 \le t < s$, $v_s \notin L_{t-1} \supseteq A_{t-1}$ and $v_s \neq v_t$, so $v_s \in B_t \iff v_s \in D_t$; by monotonicity, if $1 \le t_1 < t_2 < s$ and $v_s \in D_{t_1}$, then $v_s \in D_{t_1} \cap R_{t_2} \subseteq D_{t_2}$. For $s < t \le n$, $v_s \notin R_t \supseteq D_t$ and $v_s \neq v_t$, so $v_s \in B_t \iff v_s \in A_{t-1}$; by monotonicity, if $s < t_1 < t_2 \le n$ and $v_s \in A_{t_2-1}$, then $v_s \in A_{t_2-1} \cap L_{t_1-1} \subseteq A_{t_1-1}$. Thus $\{t \in [n] : v_s \in B_t\}$ is a contiguous interval containing $s$.

Therefore $\mathrm{tw}(G) \le \mathrm{pw}(G) \le \max_{1 \le t \le n} |B_t| - 1 \le 2\mu_\pi(G)$. $\square$

---

### Lemma 3.4 (Treewidth Small-Component Separator)

*Let $G = (V, E)$ be a graph on $n \ge 1$ vertices with $\mathrm{tw}(G) \le M$, and let $r_0 \ge 1$ be an integer. There exists a vertex set $W \subseteq V$ of size*
$$|W| \le \left\lfloor \frac{n}{r_0 + 1} \right\rfloor (M + 1)$$
*such that every connected component of $G \setminus W$ has at most $r_0$ vertices.*

**Proof.** Let $(T, \{B_t\}_{t \in V(T)})$ be a tree decomposition of $G$ of width at most $M$, so $|B_t| \le M + 1$ for all $t \in V(T)$. Root $T$ at an arbitrary node $r_T$. For each vertex $v \in V$, let $h(v) \in V(T)$ be the unique node of minimum depth in the connected subtree $T_v = \{t \in V(T) : v \in B_t\}$; define $O_t := \{v \in V : h(v) = t\} \subseteq B_t$. The sets $\{O_t\}_{t \in V(T)}$ partition $V$.

Initialize $T^{(0)} := T$, $W := \emptyset$, and $i := 0$. For any subtree $T'$ of $T$ and node $q \in V(T')$, write $T'_q$ for the subtree of $T'$ rooted at $q$ and $s(T', q) := \sum_{u \in V(T'_q)} |O_u|$. While $s(T^{(i)}, r_T) > r_0$:
- Increment $i$ by $1$, pick a node $t_i \in V(T^{(i-1)})$ of **maximum depth** satisfying $s(T^{(i-1)}, t_i) > r_0$,
- Add all vertices of $B_{t_i}$ to $W$, and
- Form $T^{(i)}$ by deleting the entire subtree $T^{(i-1)}_{t_i}$ from $T^{(i-1)}$ (if $t_i = r_T$, then $T^{(i)}$ is empty and the loop terminates with $s(\emptyset, r_T) := 0$).

Let $p$ be the total number of iterations. At each step $i \in [p]$, the deleted nodes $V(T^{(i-1)}_{t_i})$ are pairwise disjoint across $i$ and own $s(T^{(i-1)}, t_i) \ge r_0 + 1$ vertices of $V$, so $p(r_0 + 1) \le n$, hence $p \le \lfloor n/(r_0 + 1) \rfloor$. Since each iteration adds $|B_{t_i}| \le M + 1$ vertices to $W$, we have $|W| \le p(M + 1) \le \lfloor n/(r_0 + 1) \rfloor (M + 1)$.

Define $U_0 := \bigcup_{q \in V(T^{(p)})} O_q$, and for each $i \in [p]$ and each child $c$ of $t_i$ in $T^{(i-1)}$, define $U_{i,c} := \bigcup_{q \in V(T^{(i-1)}_c)} O_q$. Notice:
- $|U_0| = s(T^{(p)}, r_T) \le r_0$, and $|U_{i,c}| = s(T^{(i-1)}, c) \le r_0$ by maximum-depth choice of $t_i$.
- Every $v \in V \setminus W$ belongs to a unique set in $\mathcal{U} := \{U_0\} \cup \{U_{i,c}\}$: every node $q \in V(T)$ either survives in $T^{(p)}$, or equals $t_i$ (in which case $O_{t_i} \subseteq B_{t_i} \subseteq W$), or lies in $T^{(i-1)}_c$ for a unique step $i$ and child $c$ of $t_i$.

We claim that no edge $\{u, v\} \in E$ with $u, v \in V \setminus W$ crosses between two distinct sets of $\mathcal{U}$. Indeed, pick $q \in V(T)$ with $\{u, v\} \subseteq B_q$; then $q \in T_u \cap T_v$, so both $h(u)$ and $h(v)$ are ancestors of $q$ in $T$. Without loss of generality $h(u)$ is an ancestor of $h(v)$ (possibly $h(u) = h(v)$). Because $T_u$ is connected and contains both $h(u)$ and $q$, every node $x$ on the path in $T$ from $h(u)$ to $h(v)$ lies in $T_u$, i.e., $u \in B_x$. Furthermore, because any deleted subtree containing $h(u)$ also contains its descendant $h(v)$, $h(u)$ cannot be deleted strictly before $h(v)$. Now consider when $h(v)$ is deleted:
- If $h(v)$ is never deleted, then its ancestor $h(u)$ is never deleted either, so $u, v \in U_0$.
- If $h(v)$ is deleted at step $i$ (so $h(v) \in V(T^{(i-1)}_{t_i})$) while $h(u)$ is not deleted at step $i$, then $h(u)$ is a strict ancestor of $t_i$, so $t_i$ lies on the path from $h(u)$ to $h(v)$; hence $u \in B_{t_i} \subseteq W$, a contradiction.
- If $h(u)$ and $h(v)$ are both deleted at step $i$, then $h(u) \neq t_i$ (as $u \notin W$ and $O_{t_i} \subseteq B_{t_i} \subseteq W$), so $h(u) \in V(T^{(i-1)}_c)$ for some child $c$ of $t_i$; since $h(v)$ is a descendant of $h(u)$ in $T^{(i-1)}_{t_i}$, we also have $h(v) \in V(T^{(i-1)}_c)$, so $u, v \in U_{i,c}$.

Thus every connected component of $G \setminus W$ is contained in a single set of $\mathcal{U}$, hence has size at most $r_0$. $\square$

---

### Lemma 3.5 (Bounded-Overlap SDR via Dummy Clauses)

*Let $S^*$ be a finite set of clauses over $X$, let $V \subseteq X$, and let $t \in \mathbb{Z}_{\ge 0}$. Suppose:*
1. *For every $A \subseteq S^*$, $|V(A)| \ge |A|$; and*
2. *For every $A \subseteq S^*$, $|A| - |V(A) \setminus V| \le t$.*

*Then $S^*$ admits an SDR $\sigma : S^* \to V(S^*)$ such that $|\mathrm{range}(\sigma) \cap V| \le t$.*

**Proof.** If $t \ge |V|$, condition (1) and Hall's marriage theorem yield an SDR $\sigma : S^* \to V(S^*)$ which trivially satisfies $|\mathrm{range}(\sigma) \cap V| \le |V| \le t$. Now assume $t < |V|$. Form a bipartite graph $H$ between left part $S^* \sqcup F_{\mathrm{dummy}}$ (where $F_{\mathrm{dummy}}$ is a fresh set of $|V| - t$ dummy vertices) and right part $V(S^*) \cup V$, with edges $(C, x)$ for $C \in S^*, x \in V(C)$, and $(d, x)$ for all $d \in F_{\mathrm{dummy}}, x \in V$. We check Hall's condition for every $A \subseteq S^*$ and $B \subseteq F_{\mathrm{dummy}}$:
- If $B = \emptyset$: $|N_H(A)| = |V(A)| \ge |A|$ by (1).
- If $B \neq \emptyset$: $N_H(A \cup B) = V(A) \cup V = (V(A) \setminus V) \sqcup V$, so by (2),
  $$|N_H(A \cup B)| = |V(A) \setminus V| + |V| \ge (|A| - t) + |V| = |A| + (|V| - t) \ge |A| + |B|.$$

By Hall's marriage theorem, $H$ admits an injective matching $\tilde{\sigma} : S^* \sqcup F_{\mathrm{dummy}} \to V(S^*) \cup V$. Because all $|V| - t$ elements of $F_{\mathrm{dummy}}$ must match into $V$, at most $|V| - (|V| - t) = t$ vertices of $V$ remain in the image of $\sigma := \tilde{\sigma}|_{S^*}$. $\square$

---

### Lemma 3.6 (Low-Treewidth Subformulas Are Global Expanders)

*Let $k \ge 3$, let $F$ be a $k$-CNF over $X = \{x_1, \dots, x_n\}$, and let $r_0, w_1, t_1 \ge 1$, $M \ge 0$ be integers and $y > k/2$, $\eta_1 \in [0, 1)$ be reals such that:*
- *($\mathcal{P}_1$): Every $A \subseteq F$ with $|A| \le r_0$ satisfies $|V(A)| \ge y|A|$;*
- *($\mathcal{P}_2^{(1)}$): Every $W \subseteq X$ with $|W| \le w_1$ touches at most $t_1$ clauses of $F$, where $t_1 / r_0 \le \eta_1$;*
- *$\lfloor n / (r_0 + 1) \rfloor (M + 1) \le w_1$.*

*Setting $y' := y(1 - \eta_1)$, **every** subformula $S^* \subseteq F$ with $\mathrm{tw}(G_{S^*}) \le M$ satisfies, for **every** subset $A \subseteq S^*$ (regardless of $|A|$),*
$$|V(A)| \ge y' |A|.$$

**Proof.** Apply Lemma 3.4 to $G_{S^*}$ with parameter $r_0$ to obtain $W \subseteq X$ with $|W| \le \lfloor n/(r_0+1)\rfloor(M+1) \le w_1$ such that every connected component $I_1, \dots, I_K$ of $G_{S^*} \setminus W$ has $|I_a| \le r_0$. Partition $S^* = S^*_W \sqcup S^*_{\mathrm{in}}$, where $S^*_W := \{C \in S^* : V(C) \cap W \neq \emptyset\}$ and $S^*_{\mathrm{in}} := S^* \setminus S^*_W$. By $\mathcal{P}_2^{(1)}$, $|S^*_W| \le t_1$.

For every $C \in S^*_{\mathrm{in}}$, $V(C) \subseteq X \setminus W$ induces a $K_k$-clique in $G_{S^*} \setminus W$, so $V(C)$ lies completely inside a unique connected component $I_a$. Write $S^*_{\mathrm{in}} = \bigsqcup_{a=1}^K S^*_a$ where $S^*_a := \{C \in S^*_{\mathrm{in}} : V(C) \subseteq I_a\}$. We claim $|S^*_a| \le r_0$ for every $a \in [K]$: if $|S^*_a| > r_0$, choosing any $B \subseteq S^*_a$ of size $r_0$ and applying $\mathcal{P}_1$ yields $|I_a| \ge |V(B)| \ge y r_0 > r_0 \ge |I_a|$ (as $y > k/2 > 1$ and $r_0 \ge 1$), a contradiction.

Now let $A \subseteq S^*$ be arbitrary:
- If $|A| \le r_0$, then by $\mathcal{P}_1$, $|V(A)| \ge y|A| \ge y'|A|$.
- If $|A| > r_0$, then $|A \cap S^*_W| \le |S^*_W| \le t_1 \le \eta_1 r_0 < \eta_1 |A|$, so $|A \cap S^*_{\mathrm{in}}| = |A| - |A \cap S^*_W| > (1 - \eta_1)|A|$. Because $V(A \cap S^*_a) \subseteq I_a$ are pairwise disjoint and each $|A \cap S^*_a| \le |S^*_a| \le r_0$, $\mathcal{P}_1$ yields
  $$|V(A)| \ge |V(A \cap S^*_{\mathrm{in}})| = \sum_{a=1}^K |V(A \cap S^*_a)| \ge y \sum_{a=1}^K |A \cap S^*_a| = y|A \cap S^*_{\mathrm{in}}| > y(1 - \eta_1)|A| = y'|A|. \quad \square$$

---

### Lemma 3.7 (Projection Sandwich and Triangular Fooling Set for `nOBDD` and Cut-Rank)

1. **(Projection Sandwich Across Arbitrary DAGs):** *Let $\Pi = (D_1, \dots, D_s)$ be any DAG-like `nOBDD(∧, ∃^p, reordering)` derivation from a CNF $F$ with projected variable set $P = P(\Pi)$. Define the syntactic clause support $F_i \subseteq F$ inductively by: $F_i := \{C\}$ for an axiom $C \in F$ (or $F_i := \emptyset$ for a constant-$1$ axiom), $F_i := F_j \cup F_\ell$ for a conjunction $D_i = D_j \land D_\ell$, and $F_i := F_j$ for a projection $D_i = \exists y\, D_j$ ($y \in P$) or a reordering of $D_j$. Setting $F_i^{\neg P} := \{C \in F_i : V(C) \cap P = \emptyset\}$, every line $i \in [s]$ satisfies*
   $$f_{F_i}(\alpha) \le D_i(\alpha) \le f_{F_i^{\neg P}}(\alpha) \qquad \forall \alpha \in \{0, 1\}^X.$$
   *In particular, if $D_s \equiv 0$, then $F_s$ is unsatisfiable.*

2. **(Lower-Triangular Fooling Submatrix $\implies$ `nOBDD` Size & Cut-Rank Lower Bound):** *Let $S^* \subseteq F$, $P \subseteq X$, and let $D$ be a $\pi$-nOBDD satisfying $f_{S^*} \le D \le f_{(S^*)^{\neg P}}$. Let $(L, R)$ be a prefix/suffix cut of $\pi$ (every variable in $L$ precedes every variable in $R$), let $U_2 \subseteq (S^*)^{\neg P}$ be a set of $b := |U_2|$ pairwise variable-disjoint clauses each crossing $(L, R)$ ($V(C) \cap L \neq \emptyset$ and $V(C) \cap R \neq \emptyset$), and let $\sigma : S^* \to V(S^*)$ be an SDR of $S^*$ such that $\sigma(E) \notin V(U_2)$ for every $E \in S^* \setminus U_2$. Then there exist $2^b$ pairs $\{(\alpha_z, \beta_z) : z \in \{0,1\}^{U_2}\} \subseteq \{0,1\}^L \times \{0,1\}^R$ such that:*
   - *Ordering $\{0,1\}^{U_2}$ by non-decreasing Hamming weight (breaking ties identically for rows and columns), the $2^b \times 2^b$ submatrix $M[z, z'] := D(\alpha_z, \beta_{z'})$ of the cut matrix $M_{D; L, R}$ is **lower-triangular with all $1$'s on the diagonal** (hence $\mathrm{rank}_{\mathbb{F}}(M_{D; L, R}) \ge 2^b$ over every field $\mathbb{F}$); and*
   - *the size of $D$ satisfies $|D| \ge 2^b$.*

**Proof.**
*Part (1).* We induct on $i = 1, \dots, s$:
- *Axiom $D_i = C \in F$:* $f_{\{C\}} = C = D_i$. If $V(C) \cap P = \emptyset$, then $F_i^{\neg P} = \{C\}$ and $D_i = f_{F_i^{\neg P}}$; otherwise $F_i^{\neg P} = \emptyset$ and $D_i \le 1 = f_\emptyset$. (If $D_i \equiv 1$, $F_i = F_i^{\neg P} = \emptyset$ and $1 \le 1 \le 1$.)
- *Conjunction $D_i = D_j \land D_\ell$:* Notice $(F_j \cup F_\ell)^{\neg P} = F_j^{\neg P} \cup F_\ell^{\neg P}$. By IH,
  $$f_{F_j \cup F_\ell} = f_{F_j} \land f_{F_\ell} \le D_j \land D_\ell = D_i \le f_{F_j^{\neg P}} \land f_{F_\ell^{\neg P}} = f_{(F_j \cup F_\ell)^{\neg P}}.$$
  Note that this holds even if a variable $y \in P$ was projected out inside branch $j$ and still occurs in clauses of $F_\ell$, because clauses touching $y \in P$ are already excluded from both $F_j^{\neg P}$ and $F_\ell^{\neg P}$.
- *Projection $D_i = \exists y\, D_j$ with $y \in P$:* Here $F_i = F_j$. By IH, $f_{F_j}(\alpha) \le D_j(\alpha) \le (\exists y\, D_j)(\alpha) = D_i(\alpha)$. For the upper bound, since $y \in P$, no clause of $F_j^{\neg P}$ depends on $y$, so $f_{F_j^{\neg P}}(\alpha[y \mapsto 0]) = f_{F_j^{\neg P}}(\alpha[y \mapsto 1]) = f_{F_j^{\neg P}}(\alpha)$. By IH on both extensions, $D_j(\alpha[y \mapsto a]) \le f_{F_j^{\neg P}}(\alpha)$ for $a \in \{0, 1\}$, hence $D_i(\alpha) = D_j(\alpha[y \mapsto 0]) \lor D_j(\alpha[y \mapsto 1]) \le f_{F_j^{\neg P}}(\alpha) = f_{F_i^{\neg P}}(\alpha)$.
- *Reordering $D_i \equiv D_j$:* Preserves both $F_i$ and the Boolean function $D_i$.

If $D_s \equiv 0$, then $f_{F_s} \le 0$, so $F_s$ is unsatisfiable.

*Part (2).* For each $z \in \{0,1\}^{U_2}$, define $\alpha_z \in \{0,1\}^L$ and $\beta_z \in \{0,1\}^R$ as follows:
- For every $C \in U_2$:
  - if $z_C = 1$, set every $x \in V(C) \cap L$ to satisfy its literal in $C$, and every $x \in V(C) \cap R$ to falsify its literal in $C$;
  - if $z_C = 0$, set every $x \in V(C) \cap L$ to falsify its literal in $C$, and every $x \in V(C) \cap R$ to satisfy its literal in $C$.
- For every $E \in S^* \setminus U_2$: set $\sigma(E)$ to the value satisfying its literal in $E$ (in $\alpha_z$ if $\sigma(E) \in L$, and in $\beta_z$ if $\sigma(E) \in R$).
- Set all remaining variables in $L$ and $R$ to $0$.

These assignments are well-defined because the sets $\{V(C) : C \in U_2\}$ are pairwise disjoint, $\sigma$ is injective on $S^* \setminus U_2$, and $\sigma(E) \notin V(U_2)$ for every $E \in S^* \setminus U_2$.

Now fix a linear order $\prec$ on $\{0,1\}^{U_2}$ with non-decreasing Hamming weight ($|z| < |z'| \implies z \prec z'$).
- *Diagonal ($z = z'$):* Every $C \in U_2$ is satisfied by $(\alpha_z, \beta_z)$ via $V(C) \cap L \neq \emptyset$ if $z_C = 1$ and via $V(C) \cap R \neq \emptyset$ if $z_C = 0$. Every $E \in S^* \setminus U_2$ is satisfied via $\sigma(E)$. Thus $f_{S^*}(\alpha_z, \beta_z) = 1$, whence $D(\alpha_z, \beta_z) = 1$ by $f_{S^*} \le D$.
- *Strictly above the diagonal ($z \prec z'$):* Since $|z| \le |z'|$ and $z \neq z'$, there exists $C^* \in U_2$ with $z_{C^*} = 0$ and $z'_{C^*} = 1$. Then $\alpha_z$ falsifies every literal of $C^*$ in $L$, and $\beta_{z'}$ falsifies every literal of $C^*$ in $R$, so $C^*(\alpha_z, \beta_{z'}) = 0$. Since $C^* \in U_2 \subseteq (S^*)^{\neg P}$, we have $f_{(S^*)^{\neg P}}(\alpha_z, \beta_{z'}) = 0$, whence $D(\alpha_z, \beta_{z'}) = 0$ by $D \le f_{(S^*)^{\neg P}}$.

Thus $M[z, z'] = D(\alpha_z, \beta_{z'})$ is lower-triangular with all $1$'s on the diagonal, so $\det(M) = 1$ and $\mathrm{rank}_{\mathbb{F}}(M_{D; L, R}) \ge 2^b$ over every field $\mathbb{F}$.

Finally, to bound $|D|$, for each $z \in \{0,1\}^{U_2}$ pick an accepting path $p_z$ in $D$ from the root to a $1$-sink consistent with $(\alpha_z, \beta_z)$. Define $u_z \in V(D)$ to be the target vertex of the *last* edge on $p_z$ leaving a decision node labeled by a variable in $L$ (or the root of $D$ if $p_z$ queries no variable in $L$). By the $\pi$-ordering restriction (every variable of $L$ strictly precedes every variable of $R$ along every path), the prefix of $p_z$ from the root to $u_z$ queries only variables in $L$ (plus possibly guessing nodes) and agrees with $\alpha_z$, while the suffix of $p_z$ from $u_z$ to the $1$-sink queries only variables in $R$ (plus possibly guessing nodes) and agrees with $\beta_z$. If $u_z = u_{z'}$ for distinct $z, z'$, assuming without loss of generality $z \prec z'$, concatenating the prefix of $p_z$ with the suffix of $p_{z'}$ yields a valid accepting path in $D$ consistent with $(\alpha_z, \beta_{z'})$, giving $D(\alpha_z, \beta_{z'}) = 1$, a contradiction. Therefore all $2^b$ nodes $\{u_z : z \in \{0,1\}^{U_2}\}$ are pairwise distinct nodes of $D$, proving $|D| \ge 2^b$. $\square$

---

## 4. Theorem 1: Deterministic Structural Lower Bound

### Theorem 1 (Deterministic Master Theorem for `nOBDD(∧, ∃^p, reordering)`)

*Let $k \ge 3$ and $n \ge k$ be integers, let $F$ be an unsatisfiable $k$-CNF over $X = \{x_1, \dots, x_n\}$, let $y \in (k/2, k-1)$, and let $r_0 \ge 2$, $w_1, t_1, M, w_2, t_2 \ge 1$ be integers satisfying:*
1. ***($\mathcal{P}_1$):** Every nonempty $A \subseteq F$ with $|A| \le r_0$ satisfies $|V(A)| \ge y|A|$.*
2. ***($\mathcal{P}_2^{(1)}$):** Every $W \subseteq X$ with $|W| \le w_1$ touches at most $t_1$ clauses of $F$, where $\eta_1 := t_1/r_0$ satisfies $y' := y(1 - \eta_1) > k/2$.*
3. ***Treewidth window:** $k - 1 \le M < \left\lfloor \frac{2y - k}{2}\, r_0 \right\rfloor$ and $\left\lfloor \frac{n}{r_0 + 1} \right\rfloor (M + 1) \le w_1$.*
4. ***($\mathcal{P}_2^{(2)}$):** Every $T \subseteq X$ with $|T| \le w_2$ touches at most $t_2$ clauses of $F$, where $t_2 \le \left\lfloor \frac{M}{4 \lfloor k/2 \rfloor} \right\rfloor$.*

*Set $q_0 := \lfloor w_2 / k \rfloor + 1$, and fix any real $\theta \in (k/y', 2)$. For every integer $p \in [0, q_0 - 1]$, let $q_1 := q_0 - p$ and $t := \lfloor \theta q_1 \rfloor$, and assume $y' t \ge k q_1$ (which holds whenever $q_1 \ge \frac{y'}{\theta y' - k}$). Then **every** DAG-like `nOBDD(∧, ∃^p, reordering)` refutation $\Pi = (D_1, \dots, D_s)$ of $F$ contains a line $D_r$ (with ordering $\pi$) whose cut matrix across some prefix/suffix bipartition $(L, R)$ of $\pi$ contains a $2^b \times 2^b$ lower-triangular submatrix with $1$'s on the diagonal, where*
$$b := \lceil (2 - \theta) q_1 \rceil \ge (2 - \theta)(q_0 - p),$$
*and consequently $|\Pi| \ge |D_r| \ge 2^b \ge 2^{(2 - \theta)(q_0 - p)}$.*

**Proof.** Let $\Pi = (D_1, \dots, D_s)$ be any DAG-like `nOBDD(∧, ∃^p, reordering)` refutation of $F$ with projected variable set $P = P(\Pi)$ ($|P| \le p$), and let $F_1, \dots, F_s \subseteq F$ be the syntactic clause supports from Lemma 3.7(1).

1. *Root treewidth.* Since $D_s \equiv 0$, Lemma 3.7(1) implies $F_s \subseteq F$ is unsatisfiable. By Lemma 3.2 and Condition (3), $\mathrm{tw}(G_{F_s}) \ge \lfloor \frac{2y-k}{2} r_0 \rfloor > M$.
2. *First treewidth-crossing step.* Let $i^* \in \{1, \dots, s\}$ be the smallest index with $\mathrm{tw}(G_{F_{i^*}}) > M$.
   - $D_{i^*}$ cannot be an axiom: for any $k$-clause $C \in F$, $G_{\{C\}}$ is a $K_k$ plus isolated vertices, so $\mathrm{tw}(G_{\{C\}}) = k - 1 \le M$ (and $\mathrm{tw}(G_\emptyset) = 0 \le M$).
   - $D_{i^*}$ cannot arise by Projection or Reordering from $D_j$ ($j < i^*$), since then $F_{i^*} = F_j$ and $\mathrm{tw}(G_{F_j}) = \mathrm{tw}(G_{F_{i^*}}) > M$, contradicting the minimality of $i^*$.
   - Hence $D_{i^*} = D_j \land D_\ell$ for some $j, \ell < i^*$ sharing a **common** variable ordering $\pi := \pi_j = \pi_\ell = \pi_{i^*}$, with $F_{i^*} = F_j \cup F_\ell$, $\mathrm{tw}(G_{F_j}) \le M$, $\mathrm{tw}(G_{F_\ell}) \le M$, and $\mathrm{tw}(G_{F_j \cup F_\ell}) \ge M + 1$.
3. *Conjunction-cut dichotomy.* By Lemma 3.3 applied to $G_{F_j \cup F_\ell}$ and $\pi$,
   $$\mu_\pi(G_{F_j \cup F_\ell}) \ge \frac{1}{2}\,\mathrm{tw}(G_{F_j \cup F_\ell}) \ge \frac{M + 1}{2}.$$
   Choose a cut $t^* \in \{0, \dots, n\}$ with $(L, R) = (L_{t^*}, R_{t^*})$ attaining $\mathrm{mm}_{G_{F_j \cup F_\ell}}(L, R) \ge (M+1)/2$, and let $E_{\mathrm{match}}$ be a maximum matching between $L$ and $R$ in $G_{F_j \cup F_\ell}$. Since $E(G_{F_j \cup F_\ell}) = E(G_{F_j}) \cup E(G_{F_\ell})$, there exists $r \in \{j, \ell\}$ such that $E_r := E_{\mathrm{match}} \cap E(G_{F_r})$ satisfies
   $$|E_r| \ge \frac{1}{2}|E_{\mathrm{match}}| \ge \frac{M + 1}{4}.$$
4. *Extracting disjoint crossing clauses outside $P$.* Set $S^* := F_r$, so $\mathrm{tw}(G_{S^*}) \le M$. For each edge $e = \{u, v\} \in E_r$ ($u \in L, v \in R$), choose one clause $C_e \in S^*$ with $\{u, v\} \subseteq V(C_e)$, and let $U := \{C_e : e \in E_r\} \subseteq S^*$. Because the edges of $E_r$ are pairwise vertex-disjoint and each $k$-clause contains $k$ vertices, at most $\lfloor k/2 \rfloor$ edges of $E_r$ can select the same clause of $S^*$. Hence
   $$|U| \ge \frac{|E_r|}{\lfloor k/2 \rfloor} \ge \frac{M + 1}{4 \lfloor k/2 \rfloor} > \frac{M}{4 \lfloor k/2 \rfloor} \ge \left\lfloor \frac{M}{4 \lfloor k/2 \rfloor} \right\rfloor \ge t_2,$$
   so $|U| \ge t_2 + 1$. Every clause in $U$ crosses $(L, R)$.

   Let $U_0 \subseteq U$ be a maximal subset of pairwise variable-disjoint clauses, and let $T := V(U_0)$ ($|T| = k|U_0|$). By maximality, every clause of $U$ meets $T$, so $T$ touches at least $|U| \ge t_2 + 1$ clauses of $F$. By Condition (4) ($\mathcal{P}_2^{(2)}$), we must have $k|U_0| = |T| \ge w_2 + 1$, whence $|U_0| \ge \lfloor w_2/k \rfloor + 1 = q_0$.

   Remove all clauses of $U_0$ that intersect $P$. Since the clauses of $U_0$ are pairwise variable-disjoint, each variable of $P$ meets at most one clause of $U_0$, leaving at least $|U_0| - |P| \ge q_0 - p = q_1$ clauses in $U_0 \cap (S^*)^{\neg P}$. Let $U'_0 \subseteq U_0 \cap (S^*)^{\neg P}$ be any subset of size exactly $q_1$.
5. *Global expansion and bounded-overlap SDR.* By Lemma 3.6 (using Conditions (1)–(3) and $\mathrm{tw}(G_{S^*}) \le M$), every $A \subseteq S^*$ satisfies $|V(A)| \ge y'|A|$. Check the hypotheses of Lemma 3.5 for $S^*$, $V := V(U'_0)$ ($|V| = k q_1$), and $t = \lfloor \theta q_1 \rfloor$:
   - $|V(A)| \ge y'|A| \ge |A|$ for all $A \subseteq S^*$ (since $y' > k/2 > 1$).
   - If $|A| \le t$, then $|A| - |V(A) \setminus V| \le |A| \le t$. If $|A| > t$, then
     $$|A| - |V(A) \setminus V| \le |A| - |V(A)| + |V| \le -(y' - 1)|A| + k q_1 < -(y' - 1)t + k q_1 \le t,$$
     where the last inequality is equivalent to $k q_1 \le y' t$, which holds by hypothesis.

   By Lemma 3.5, there exists an SDR $\sigma : S^* \to V(S^*)$ with $|\mathrm{range}(\sigma) \cap V(U'_0)| \le t$. Since $\sigma$ is injective and $\sigma(C) \in V(C) \subseteq V(U'_0)$ for each of the $q_1$ clauses $C \in U'_0$, we have $|\sigma(S^* \setminus U'_0) \cap V(U'_0)| \le t - q_1$. Because $\{V(C) : C \in U'_0\}$ are pairwise disjoint, each element of $\sigma(S^* \setminus U'_0) \cap V(U'_0)$ belongs to $V(C)$ for a unique $C \in U'_0$. Thus the set
   $$U_2 := \{C \in U'_0 : V(C) \cap \sigma(S^* \setminus U'_0) = \emptyset\} \subseteq (S^*)^{\neg P}$$
   has size $|U_2| \ge q_1 - (t - q_1) = 2q_1 - \lfloor \theta q_1 \rfloor = \lceil (2 - \theta) q_1 \rceil = b$. Moreover, for every $E \in S^* \setminus U_2$: if $E \notin U'_0$ then $\sigma(E) \notin V(U_2)$ by definition of $U_2$, and if $E \in U'_0 \setminus U_2$ then $\sigma(E) \in V(E)$ is disjoint from $V(U_2)$ by pairwise disjointness of $U'_0$.
6. *Fooling set.* Since $f_{S^*} \le D_r \le f_{(S^*)^{\neg P}}$ (Lemma 3.7(1)), applying Lemma 3.7(2) to $D_r$ and any $b$-element subset of $U_2$ produces the claimed $2^b \times 2^b$ lower-triangular submatrix of $M_{D_r; L, R}$ and proves $|\Pi| \ge |D_r| \ge 2^b$. $\square$

---

## 5. Probabilistic Bounds and Theorem 2 (Random $3$-CNFs and $k$-CNFs)

We first verify the three elementary probabilistic properties uniformly for **both** the without-replacement model $\mathcal{F}_3(n, m)$ and the with-replacement model $\mathcal{H}_3(n, m)$ (in fact for general $k \ge 3$).

### Lemma 5.1 (Unified Subset Containment Bound)

*Let $k \ge 3$, $n \ge k$, $N := 2^k \binom{n}{k}$, and $0 \le m \le N$. For either $F \sim \mathcal{F}_k(n, m)$ or $F \sim \mathcal{H}_k(n, m)$, and for every subset $\mathcal{B} \subseteq Cl_{k, n}$ of $s \ge 1$ distinct clauses,*
$$\Pr[\mathcal{B} \subseteq \mathrm{set}(F)] \le \left(\frac{m}{N}\right)^s.$$
*Furthermore, for every fixed assignment $\alpha \in \{0,1\}^X$, $\Pr[\alpha \text{ satisfies } F] \le (1 - 2^{-k})^m$.*

**Proof.** For $\mathcal{F}_k(n, m)$: if $s > m$ the left side is $0$; if $s \le m$,
$$\Pr[\mathcal{B} \subseteq F] = \frac{\binom{N - s}{m - s}}{\binom{N}{m}} = \prod_{j=0}^{s-1} \frac{m - j}{N - j} \le \left(\frac{m}{N}\right)^s,$$
since $m \le N$ implies $\frac{m - j}{N - j} \le \frac{m}{N}$ for all $0 \le j < s$. For $\mathcal{H}_k(n, m)$: listing $\mathcal{B} = \{C_1, \dots, C_s\}$, the event $\mathcal{B} \subseteq \mathrm{set}(F)$ implies the existence of $s$ distinct draw indices $(i_1, \dots, i_s) \in [m]^s$ where the $i_a$-th clause equals $C_a$; by union bound over the $m(m-1)\cdots(m-s+1) \le m^s$ ordered tuples, $\Pr[\mathcal{B} \subseteq \mathrm{set}(F)] \le m^s / N^s$.

For satisfiability of a fixed $\alpha$: exactly $N_1 = (2^k - 1)\binom{n}{k} = (1 - 2^{-k}) N$ clauses of $Cl_{k,n}$ are satisfied by $\alpha$. Under $\mathcal{H}_k(n, m)$, $\Pr[\alpha \text{ satisfies } F] = (1 - 2^{-k})^m$. Under $\mathcal{F}_k(n, m)$, $\Pr[\alpha \text{ satisfies } F] = \frac{\binom{N_1}{m}}{\binom{N}{m}} = \prod_{j=0}^{m-1} \frac{N_1 - j}{N - j} \le (N_1 / N)^m = (1 - 2^{-k})^m$. $\square$

---

### Lemma 5.2 (High-Probability Small-Set Expansion $\mathcal{P}_1$ for Random $3$-CNFs)

*Let $\Delta \ge 1$, $n \ge (64\Delta)^8$, and $m = \lfloor \Delta n \rfloor \le 8\binom{n}{3}$. Set $\delta_0 := (64\Delta)^{-4}$ and $r_0 := \lfloor \delta_0 n \rfloor$. For $F$ drawn from either $\mathcal{F}_3(n, m)$ or $\mathcal{H}_3(n, m)$,*
$$\Pr\Big[\exists A \subseteq \mathrm{set}(F) \text{ with } 1 \le |A| \le r_0 \text{ and } |V(A)| < \tfrac{7}{4}|A|\Big] \le 2048\,\Delta^2 n^{-1/4} + 2^{-\sqrt{n} + 1}.$$

**Proof.** For $s = 1$, every $3$-clause has $|V(A)| = 3 \ge 7/4$, so $s = 1$ never fails. Fix $s \in \{2, \dots, r_0\}$, and let $v := \lceil \frac{7}{4} s \rceil - 1$. Then $|V(A)| < \frac{7}{4} s \iff |V(A)| \le v$; moreover $3 \le v \le \frac{7}{4} s$, $2s - v \ge \frac{1}{4} s$, and $v \le \frac{7}{4} \delta_0 n < n$.

If some $s$-subset $A \subseteq \mathrm{set}(F)$ has $|V(A)| \le v$, then $V(A) \subseteq U$ for some $U \in \binom{X}{v}$. There are $N_v = 8\binom{v}{3}$ clauses supported in $U$, and $\binom{N_v}{s} \le N_v^s / s!$ choices of $s$ such clauses. By Lemma 5.1 and the union bound,
$$p_s \le \binom{n}{v} \frac{N_v^s}{s!} \left(\frac{m}{N}\right)^s = \binom{n}{v} \frac{m^s}{s!} \left(\frac{\binom{v}{3}}{\binom{n}{3}}\right)^s.$$
Since $3 \le v \le n$, we have $\frac{\binom{v}{3}}{\binom{n}{3}} = \frac{v(v-1)(v-2)}{n(n-1)(n-2)} \le (v/n)^3$. Using the elementary bounds $\binom{n}{v} \le n^v/v! \le (en/v)^v$ and $1/s! \le (e/s)^s$ (from $e^a > a^a/a!$) together with $m \le \Delta n$:
$$p_s \le \left(\frac{en}{v}\right)^v \left(\frac{e\Delta n}{s}\right)^s \left(\frac{v}{n}\right)^{3s} = e^{v+s} \Delta^s \left(\frac{v}{s}\right)^s \left(\frac{v}{n}\right)^{2s - v}.$$
Using $v \le \frac{7}{4} s$, $v/n \le 1$, and $2s - v \ge \frac{1}{4} s$:
$$p_s \le \left(e^{11/4} \left(\frac{7}{4}\right)^{5/4} \Delta \left(\frac{s}{n}\right)^{1/4}\right)^s \le \left(32\,\Delta \left(\frac{s}{n}\right)^{1/4}\right)^s,$$
where $e^{11/4} (7/4)^{5/4} < 32$ follows from $e < 272/100$ and the exact integer inequality $(272/100)^{11} (7/4)^5 < 32^4$ (checked in `verify.py`).

Split $\sum_{s=2}^{r_0} p_s$ at $s_1 := \lfloor \sqrt{n} \rfloor$:
- For $2 \le s \le s_1$: $32\Delta(s/n)^{1/4} \le 32\Delta n^{-1/8} \le 1/2$ (as $n \ge (64\Delta)^8$), so
  $$\sum_{s=2}^{s_1} p_s \le \sum_{s=2}^{\infty} \left(32\Delta n^{-1/8}\right)^s \le \frac{(32\Delta)^2 n^{-1/4}}{1 - 1/2} = 2048\,\Delta^2 n^{-1/4}.$$
- For $s_1 + 1 \le s \le r_0$: since $s \le \delta_0 n = (64\Delta)^{-4} n$, we have $32\Delta(s/n)^{1/4} \le 32\Delta / (64\Delta) = 1/2$, so
  $$\sum_{s = s_1 + 1}^{r_0} p_s \le \sum_{s = s_1 + 1}^{\infty} 2^{-s} = 2^{-s_1} \le 2^{-\sqrt{n} + 1}.$$
Summing both ranges completes the proof. $\square$

---

### Lemma 5.3 (High-Probability Bounded Incidence Density $\mathcal{P}_2$ for Random $3$-CNFs)

*Let $\Delta \ge 1$, $\zeta \in (0, 1)$, $n \ge 3$, and $m = \lfloor \Delta n \rfloor \le 8\binom{n}{3}$. Set $u := \min\left(\frac{1}{40\Delta},\; \frac{1}{2\ln(e/\zeta)}\right)$, $\epsilon := u\zeta$, $w := \lfloor \epsilon n \rfloor$, and $t := \lceil \zeta n \rceil - 1$. For $F$ drawn from either $\mathcal{F}_3(n, m)$ or $\mathcal{H}_3(n, m)$,*
$$\Pr\Big[\exists W \subseteq X \text{ with } |W| \le w \text{ touching strictly more than } t \text{ clauses of } \mathrm{set}(F)\Big] \le 2^{-\zeta n}.$$

**Proof.** If $w = 0$, no clause touches $\emptyset$, so the probability is $0 \le 2^{-\zeta n}$. Assume $w \ge 1$; adding arbitrary elements to $W$, it suffices to bound the event over all $W \in \binom{X}{w}$ touching at least $t + 1 = \lceil \zeta n \rceil$ clauses of $\mathrm{set}(F)$.

Fix $W \in \binom{X}{w}$. Every $3$-clause touching $W$ contains at least one variable of $W$ and two other distinct variables of $X$, so the number $N_W$ of $3$-clauses in $Cl_{3, n}$ touching $W$ satisfies
$$N_W \le w \cdot 8\binom{n-1}{2} = \frac{3w}{n} \cdot 8\binom{n}{3} = \frac{3w}{n} N \le 3\epsilon N.$$
Setting $T := t + 1 = \lceil \zeta n \rceil \ge \zeta n$, by Lemma 5.1 and the union bound over all $T$-subsets of these $N_W$ clauses,
$$\Pr\big[\text{touches}(W) \ge T\big] \le \binom{N_W}{T} \left(\frac{m}{N}\right)^T \le \frac{N_W^T}{T!} \left(\frac{m}{N}\right)^T \le \left(\frac{e N_W m}{T N}\right)^T \le \left(\frac{3e\epsilon \Delta n}{\zeta n}\right)^T = (3e\Delta u)^T.$$
Because $u \le \frac{1}{40\Delta}$ and $e < 272/100$, we have $3e\Delta u \le \frac{3e}{40} < 1$, so $(3e\Delta u)^T \le (3e\Delta u)^{\zeta n}$.

Since $x \mapsto (en/x)^x$ is non-decreasing on $(0, n]$ (derivative $\ln(n/x) \ge 0$) and $1 \le w \le \epsilon n \le n$, we have $\binom{n}{w} \le (en/w)^w \le (e/\epsilon)^{\epsilon n} = (e/(u\zeta))^{u\zeta n}$. Union-bounding over all $W \in \binom{X}{w}$ gives
$$\Pr[\text{bad}] \le \left[ u^{-u} \left(\frac{e}{\zeta}\right)^u \cdot 3e\Delta u \right]^{\zeta n}.$$
Now $u^{-u} = e^{u \ln(1/u)} \le e^{1/e}$ (since $x \ln(1/x) \le 1/e$ for all $x > 0$), and $u \le \frac{1}{2\ln(e/\zeta)}$ gives $(e/\zeta)^u \le e^{1/2}$. Using $27/10 < 271/100 < e < 272/100$ (so $1/e < 10/27$ and $\frac{3}{2} + \frac{1}{e} < \frac{3}{2} + \frac{10}{27} = \frac{101}{54}$) and the exact integer inequality $(272/100)^{101} < (20/3)^{54}$, we obtain $3 e^{3/2 + 1/e} < 20$. Therefore
$$u^{-u} \left(\frac{e}{\zeta}\right)^u \cdot 3e\Delta u \le 3 e^{3/2 + 1/e} \Delta u < 20\Delta u \le \frac{20\Delta}{40\Delta} = \frac{1}{2},$$
and hence $\Pr[\text{bad}] \le 2^{-\zeta n}$. $\square$

---

### Theorem 2 (Exponential Lower Bounds and Expected Size for Random $3$-CNFs)

*For any real $\Delta \ge 3$, define the explicit closed-form rational constants*
$$\delta_0(\Delta) := \frac{1}{(64\Delta)^4}, \qquad \zeta_1(\Delta) := \frac{1}{30\,(64\Delta)^4}, \qquad \epsilon_1(\Delta) := \frac{1}{1200 \cdot 64^4\,\Delta^5},$$
$$\zeta_2(\Delta) := \frac{1}{12000 \cdot 64^8\,\Delta^9}, \qquad \epsilon_2(\Delta) := \frac{1}{480000 \cdot 64^8\,\Delta^{10}},$$
$$\gamma(\Delta) := \frac{\epsilon_2(\Delta)}{6} = \frac{1}{2880000 \cdot 64^8\,\Delta^{10}}, \qquad c(\Delta) := \frac{\epsilon_2(\Delta)}{48} = \frac{1}{23040000 \cdot 64^8\,\Delta^{10}}.$$
*Let $F$ be drawn from either $\mathcal{F}_3(n, m)$ or $\mathcal{H}_3(n, m)$ with $m = \lfloor \Delta n \rfloor$.*

1. **(Finite-$n$ Structural Event):** *Whenever $\Delta = \Delta(n) \ge 3$ and $n$ satisfies $\epsilon_2(\Delta)\,n \ge 210$ (equivalently $n \ge 100{,}800{,}000 \cdot 64^8\,\Delta^{10}$), with probability at least*
   $$1 - 2048\,\Delta^2 n^{-1/4} - 2^{-\sqrt{n} + 1} - 2^{-\zeta_1(\Delta) n} - 2^{-\zeta_2(\Delta) n},$$
   *if $F$ is unsatisfiable, then **every** DAG-like `nOBDD(∧, ∃^{\lfloor \gamma(\Delta) n \rfloor}, reordering)` refutation $\Pi$ of $F$ — and in particular every tree-like or DAG-like explicit OBDD construction (`OBDD(∧)`) refutation over **all $n!$ variable orderings simultaneously** — contains an intermediate diagram $D_r$ whose cut matrix has a $2^{\lceil c(\Delta) n \rceil} \times 2^{\lceil c(\Delta) n \rceil}$ lower-triangular submatrix with $1$'s on the diagonal, and hence has size*
   $$|\Pi| \ge |D_r| \ge 2^{c(\Delta)\, n}.$$
   *(For any $\Delta \in (0, 3)$, the same statement holds with $\Delta$ replaced by $\Delta' = 3$ in all constants $\delta_0, \zeta_1, \epsilon_1, \zeta_2, \epsilon_2, \gamma, c$ and in the threshold $\epsilon_2(\Delta')\,n \ge 210$.)*

2. **(Unsatisfiable Constant Density & Expected Size):** *For every constant $\Delta > \log_{8/7}(2) \approx 5.1909$ (completely self-contained; in fact for every constant $\Delta > \Delta_{\mathrm{unsat}}$ with $\Pr[F \in \mathrm{UNSAT}] = 1 - o(1)$, e.g. $\Delta > 4.506$ by Dubois–Boufkhad–Mandler 2003), with probability $1 - o(1)$ (and $1 - O(\Delta^2 n^{-1/4})$ for $\Delta > \log_{8/7}(2)$), $F$ is unsatisfiable and every DAG-like `nOBDD(∧, ∃^{\lfloor \gamma(\Delta) n \rfloor}, reordering)` refutation of $F$ has size at least $2^{c(\Delta) n}$. Defining $\mathrm{size}_{\mathcal{S}}(F) := 0$ when $F$ is satisfiable (or conditioning on $F \in \mathrm{UNSAT}$), the expected minimum refutation size satisfies*
   $$\mathbb{E}\big[\mathrm{size}_{\mathrm{nOBDD}(\land, \exists^{\lfloor \gamma(\Delta) n \rfloor}, \mathrm{reordering})}(F)\big] = 2^{\Theta(n)} \qquad \text{and} \qquad \mathbb{E}\big[\mathrm{size}_{\mathrm{OBDD}(\land)}(F)\big] = 2^{\Theta(n)}.$$

3. **(Super-Constant / Polynomial Density):** *For any clause density $\Delta(n) \ge 5.2$ satisfying $\Delta(n) = o(n^{1/10})$ (in particular $\Delta(n) = n^{\beta}$ for any fixed $\beta \in (0, 1/10)$), with probability $1 - o(1)$, $F$ is unsatisfiable and every DAG-like `nOBDD(∧, ∃^{\lfloor \gamma(\Delta(n)) n \rfloor}, reordering)` refutation of $F$ has size at least $2^{c(\Delta(n)) n} = 2^{\Omega(n / \Delta(n)^{10})}$.*

**Proof.**
*Part (1).* Fix $\Delta \ge 3$ and $n$ with $\epsilon_2(\Delta) n \ge 210$. Note first that $n \ge 100{,}800{,}000 \cdot 64^8\,\Delta^{10}$ implies:
- $m \le \Delta n < 8\binom{n}{3}$ (since $\Delta < n^{1/10}$ and $n > 10^{19}$);
- $n \ge (64\Delta)^8$ (since $100{,}800{,}000 \cdot \Delta^2 > 1$);
- $\delta_0 n \ge 100{,}800{,}000 \cdot 64^4\,\Delta^6 > 31$, so $r_0 := \lfloor \delta_0 n \rfloor \ge 30 \ge 2$;
- $\epsilon_1 \delta_0 n = 10\,\zeta_2 n = 400\Delta\,\epsilon_2 n \ge 400 \cdot 3 \cdot 210 = 252{,}000 \ge 80$.

*Verification that $u_1 = u_2 = \frac{1}{40\Delta}$ in Lemma 5.3:* Consider $g(\Delta) := 40\Delta - 2\ln(e / \zeta_2(\Delta)) = 40\Delta - 2 - 2\ln(12000 \cdot 64^8) - 18\ln\Delta$. For all $\Delta \ge 3$, $g'(\Delta) = 40 - 18/\Delta \ge 34 > 0$. At $\Delta = 3$, using $e > 271/100$ and the exact integer inequality $(271/100)^{59} > 12000 \cdot 64^8 \cdot 3^9$ (verified in `verify.py`), we have $e^{60} > e \cdot 12000 \cdot 64^8 \cdot 3^9 = e/\zeta_2(3)$, so $2\ln(e/\zeta_2(3)) < 120 = 40 \cdot 3$, i.e., $g(3) > 0$. Therefore $2\ln(e/\zeta_1(\Delta)) < 2\ln(e/\zeta_2(\Delta)) < 40\Delta$ for all $\Delta \ge 3$, so in Lemma 5.3 both $\zeta_1(\Delta)$ and $\zeta_2(\Delta)$ achieve $u = \frac{1}{40\Delta}$, giving $\epsilon_1(\Delta) = \zeta_1(\Delta)/(40\Delta)$ and $\epsilon_2(\Delta) = \zeta_2(\Delta)/(40\Delta)$.

Set $w_1 := \lfloor \epsilon_1 n \rfloor$, $t_1 := \lceil \zeta_1 n \rceil - 1$, $M := \lfloor \epsilon_1 \delta_0 n / 2 \rfloor$, $w_2 := \lfloor \epsilon_2 n \rfloor$, and $t_2 := \lceil \zeta_2 n \rceil - 1$. By Lemmas 5.2 and 5.3 and the union bound, with probability at least $1 - 2048\Delta^2 n^{-1/4} - 2^{-\sqrt{n}+1} - 2^{-\zeta_1 n} - 2^{-\zeta_2 n}$, the formula $F$ simultaneously satisfies $\mathcal{P}_1$ (with $y = 7/4$, $r_0$), $\mathcal{P}_2^{(1)}$ (with $w_1, t_1$), and $\mathcal{P}_2^{(2)}$ (with $w_2, t_2$). We check all integer conditions of Theorem 1 with $k = 3$, $y = 7/4$, $\theta = 15/8$:
- *Condition (2):* Since $\delta_0 n > 30$, $r_0 = \lfloor \delta_0 n \rfloor > \delta_0 n - 1 > \frac{29}{30} \delta_0 n$, so
  $$\frac{r_0}{14} > \frac{29}{420}\delta_0 n > \frac{14}{420}\delta_0 n = \zeta_1 n > \lceil \zeta_1 n \rceil - 1 = t_1.$$
  Thus $\eta_1 = t_1/r_0 < 1/14$, giving $y' = \frac{7}{4}(1 - \eta_1) > \frac{7}{4}\cdot\frac{13}{14} = \frac{13}{8} > \frac{3}{2}$, and $\frac{3}{y'} < \frac{24}{13} < \frac{15}{8} = \theta < 2$.
- *Condition (3):* First, $M = \lfloor \epsilon_1 \delta_0 n / 2 \rfloor \ge \lfloor 252000/2 \rfloor = 126000 \ge 2 = k - 1$. Second, $\epsilon_1 = \frac{\delta_0}{1200\Delta} < \frac{1}{3600}$ and $\delta_0 n > 30$ give $M \le \frac{\epsilon_1 \delta_0 n}{2} < \frac{\delta_0 n}{7200} < \frac{5}{24}\delta_0 n = (\frac{29}{120} - \frac{1}{30})\delta_0 n < \frac{r_0}{4} - 1 < \lfloor \frac{1}{4} r_0 \rfloor = \lfloor \frac{2y-3}{2} r_0 \rfloor$. Third, $r_0 + 1 = \lfloor \delta_0 n \rfloor + 1 > \delta_0 n$ implies $\lfloor \frac{n}{r_0 + 1} \rfloor < \frac{1}{\delta_0}$; since $\epsilon_1 \delta_0 n \ge 4$ and $\delta_0 < 1$, we have $M + 1 \le \frac{\epsilon_1 \delta_0 n}{2} + 1 \le \epsilon_1 \delta_0 n - \delta_0$, hence
  $$\left\lfloor \frac{n}{r_0 + 1} \right\rfloor (M + 1) < \frac{1}{\delta_0}(\epsilon_1 \delta_0 n - \delta_0) = \epsilon_1 n - 1 < \lfloor \epsilon_1 n \rfloor = w_1.$$
- *Condition (4):* Since $\epsilon_1 \delta_0 n \ge 80$ and $\lfloor 3/2 \rfloor = 1$,
  $$\left\lfloor \frac{M}{4} \right\rfloor > \frac{M}{4} - 1 > \frac{\epsilon_1 \delta_0 n}{8} - \frac{5}{4} = \zeta_2 n + \frac{\epsilon_1 \delta_0 n}{40} - \frac{5}{4} \ge \zeta_2 n + 2 - \frac{5}{4} > \zeta_2 n > t_2.$$
- *Projection budget and $y' t \ge 3 q_1$:* We have $q_0 = \lfloor \lfloor \epsilon_2 n \rfloor / 3 \rfloor + 1 = \lfloor \epsilon_2 n / 3 \rfloor + 1 > \epsilon_2 n / 3$. For any $p \le \lfloor \gamma(\Delta) n \rfloor \le \epsilon_2 n / 6$, we obtain $q_1 = q_0 - p > \epsilon_2 n / 6 \ge 210 / 6 = 35$, so $q_1 \ge 36$. With $t = \lfloor \frac{15}{8} q_1 \rfloor > \frac{15}{8} q_1 - 1$,
  $$y' t > \frac{13}{8}\left(\frac{15}{8} q_1 - 1\right) = 3 q_1 + \frac{3 q_1 - 104}{64} > 3 q_1 \qquad (\text{since } 3 q_1 \ge 108 > 104).$$
  Thus Theorem 1 applies whenever $F$ is unsatisfiable, yielding $b = \lceil \frac{1}{8} q_1 \rceil > \frac{\epsilon_2 n}{48} = c(\Delta) n$, hence $|D_r| \ge 2^{\lceil c(\Delta) n \rceil} \ge 2^{c(\Delta) n}$. (For $\Delta \in (0, 3)$, $m \le \Delta n < 3n$, so Lemmas 5.2 and 5.3 hold identically with $\Delta$ replaced by $\Delta' = 3$ in all constants $\delta_0, \zeta_1, \epsilon_1, \zeta_2, \epsilon_2, \gamma, c$ and in the threshold $\epsilon_2(\Delta') n \ge 210$.)

*Part (2).* By Lemma 5.1 and a union bound over all $2^n$ assignments $\alpha \in \{0,1\}^X$,
$$\Pr[F \text{ is satisfiable}] \le 2^n \left(\frac{7}{8}\right)^{\lfloor \Delta n \rfloor} \le \frac{8}{7} \left(2 \cdot \left(\frac{7}{8}\right)^\Delta\right)^n.$$
Whenever $\Delta > \log_{8/7}(2) \approx 5.1909$, we have $2(7/8)^\Delta < 1$, so $\Pr[F \text{ is satisfiable}] = 2^{-\Omega(n)}$. Combining with Part (1) gives the w.h.p. $2^{c(\Delta) n}$ lower bound (and for $\Delta \in (4.506, 5.2]$, combining Part (1) with $\Pr[F \in \mathrm{UNSAT}] = 1 - o(1)$ yields the same w.h.p. conclusion).

For the expected size, let $S_{\min}(F)$ denote the minimum size of an `nOBDD(∧, ∃^{\lfloor \gamma(\Delta) n \rfloor}, reordering)` refutation of $F$ (and $0$ if $F$ is satisfiable). By Markov's inequality on the good event $\mathcal{E}$ (where $F \in \mathrm{UNSAT}$ and $S_{\min}(F) \ge 2^{c(\Delta) n}$),
$$\mathbb{E}[S_{\min}(F)] \ge \Pr[\mathcal{E}] \cdot 2^{c(\Delta) n} = (1 - o(1))\, 2^{c(\Delta) n} = 2^{\Omega(n)},$$
and likewise $\mathbb{E}[S_{\min}(F) \mid F \in \mathrm{UNSAT}] \ge (1 - o(1))\, 2^{c(\Delta) n} = 2^{\Omega(n)}$. For the matching $2^{O(n)}$ upper bound, every Boolean function on $n$ variables is computed by a deterministic $\pi$-OBDD (the complete decision tree of depth $n$ with shared $0$- and $1$-sinks) of size at most $(2^n - 1) + 2 = 2^n + 1$. Sequentially conjoining the $m \le \Delta n$ clauses in a single static order $\pi$ yields a tree-like `OBDD(∧)` refutation of at most $2m - 1$ lines ($m$ clause axioms of size at most $5$ each, and $m - 1$ conjunctions of size at most $2^n + 1$ each), so for every unsatisfiable $F$,
$$\mathrm{size}_{\mathrm{nOBDD}(\land, \exists^{\lfloor \gamma(\Delta) n \rfloor}, \mathrm{reordering})}(F) \le \mathrm{size}_{\mathrm{OBDD}(\land)}(F) \le 5m + (m - 1)(2^n + 1) \le \Delta n (2^n + 6) = 2^{n + O(\log n)}.$$
Hence the expected size is $2^{\Theta(n)}$ in both the unconditional and conditioned-on-UNSAT senses.

*Part (3).* When $\Delta(n) \ge 5.2$ and $\Delta(n) = o(n^{1/10})$, for all sufficiently large $n$ we have $\epsilon_2(\Delta(n)) n = \Omega(n / \Delta(n)^{10}) \to \infty$ (hence $\ge 210$), $\zeta_2(\Delta(n)) n \to \infty$, $\zeta_1(\Delta(n)) n \to \infty$, $\Delta(n)^2 n^{-1/4} = o(n^{1/5 - 1/4}) = o(n^{-1/20}) \to 0$, and $2(7/8)^{\Delta(n)} \le 2(7/8)^{5.2} < 1$ (since $2^5 \cdot 7^{26} < 8^{26}$, exact integer inequality verified in `verify.py`). Part (1) and the UNSAT bound therefore hold simultaneously with probability $1 - o(1)$. $\square$

---

### Corollary 5.4 (Sharper $\Delta$-Scaling and Extension to Random $k$-CNFs for All Fixed $k \ge 3$)

1. **(Sharper $\Delta$-scaling for $k = 3$):** *For any fixed $\alpha \in (0, 1/4)$, replacing $y = 7/4$ by $y = \frac{3}{2} + \alpha$ in Lemmas 5.2–5.3 and Theorem 1 gives $\delta_0 = \Theta_\alpha(\Delta^{-1/(1/2 - \alpha)})$, $\epsilon_1 = \Theta_\alpha(\delta_0/\Delta)$, $\zeta_2 = \Theta_\alpha(\epsilon_1 \delta_0)$, and $\epsilon_2 = \Theta_\alpha(\zeta_2/\Delta) = \Theta_\alpha(\Delta^{-2 - 2/(1/2 - \alpha)}) = \Theta_\alpha(\Delta^{-6 - \frac{8\alpha}{1 - 2\alpha}})$. Hence for every fixed $\varepsilon \in (0, 1/6)$, every fixed $\delta \in (0, 6\varepsilon)$, and every clause density $\Delta(n) \in [5.2,\, n^{1/6 - \varepsilon}]$, there exist constants $c_1, c_2 > 0$ depending only on $(\varepsilon, \delta)$ such that w.h.p. every DAG-like `nOBDD(∧, ∃^{\lfloor c_1 n^{6\varepsilon - \delta} \rfloor}, reordering)` refutation of a random $3$-CNF has size at least $2^{c_2 n^{6\varepsilon - \delta}}$ (and for constant $\Delta \ge 5.2$, exponent $c(\Delta) = \Omega_{\delta}(\Delta^{-6 - \delta})$).*

2. **(General random $k$-CNFs, $k \ge 3$):** *For every fixed integer $k \ge 3$ and every constant $\Delta > \log_{2^k / (2^k - 1)}(2)$ (or any constant $\Delta > 0$ with $\Pr[F \in \mathrm{UNSAT}] = 1 - o(1)$; and conditioned on $F \in \mathrm{UNSAT}$ whenever $\Pr[F \in \mathrm{UNSAT}] = \omega(n^{-1/4})$), there exist constants $\gamma_k(\Delta), c_k(\Delta) > 0$ such that w.h.p. over $F \sim \mathcal{F}_k(n, \lfloor \Delta n \rfloor)$ (or $\mathcal{H}_k(n, \lfloor \Delta n \rfloor)$), $F$ is unsatisfiable (resp. conditioned on $F \in \mathrm{UNSAT}$) and every DAG-like `nOBDD(∧, ∃^{\lfloor \gamma_k(\Delta) n \rfloor}, reordering)` refutation of $F$ has size at least $2^{c_k(\Delta) n}$, yielding expected size $2^{\Theta(n)}$.*

**Proof Sketch (exact parameter verification).** For (1), fix $\varepsilon \in (0, 1/6)$ and $\delta \in (0, 6\varepsilon)$, and choose a fixed $\alpha = \alpha(\varepsilon, \delta) \in (0, 1/4)$ small enough that $(1/6 - \varepsilon)\frac{8\alpha}{1 - 2\alpha} \le \delta$ (and $\frac{8\alpha}{1 - 2\alpha} \le \delta$ for the constant-$\Delta$ bound). In Lemma 5.2, $2s - v \ge (\frac{1}{2} - \alpha) s$, so $p_s \le (C_\alpha \Delta (s/n)^{1/2 - \alpha})^s$, yielding $\delta_0 = (2 C_\alpha \Delta)^{-1/(1/2 - \alpha)}$ and failure probability $O_\alpha(\Delta^2 n^{-(1 - 2\alpha)}) = O_\alpha(n^{-2/3 - 2\varepsilon + 2\alpha}) = o(1)$ for $\Delta \le n^{1/6 - \varepsilon}$ since $\alpha < 1/4 < 1/3 + \varepsilon$. Choosing $\eta_1 = \alpha / 4$ gives $y' > \frac{3}{2} + \frac{\alpha}{2}$ and fixed $\theta \in (3/y', 2)$, and in Lemma 5.3 $\ln(e/\zeta_2) = O_\alpha(\log \Delta) \le C'_\alpha \Delta$ for $\Delta \ge 5.2$ gives $u = \Theta_\alpha(1/\Delta)$ and hence $\epsilon_2(\Delta) = \Theta_\alpha(\Delta^{-6 - \frac{8\alpha}{1 - 2\alpha}})$. Thus for $\Delta(n) \in [5.2, n^{1/6 - \varepsilon}]$, $n\,\epsilon_2(\Delta(n)) = \Omega_{\varepsilon,\delta}(n^{1 - (1/6 - \varepsilon)(6 + \frac{8\alpha}{1 - 2\alpha})}) = \Omega_{\varepsilon,\delta}(n^{6\varepsilon - \delta}) \to \infty$, yielding projection budget $\lfloor c_1 n^{6\varepsilon - \delta} \rfloor$ and refutation size $\ge 2^{c_2 n^{6\varepsilon - \delta}}$ w.h.p.

For (2), take $y := k - 5/4 \in (k/2, k - 1)$ (so $2y - k = k - 5/2 \ge 1/2$ for all $k \ge 3$). In Lemma 5.2, for $s \ge 2$ and $v = \lceil y s \rceil - 1$, we have $(k - 1)s - v \ge s/4$ and $\binom{v}{k}/\binom{n}{k} \le (v/n)^k$, giving $p_s \le (e^{k - 1/4} y^{5/4} \Delta (s/n)^{1/4})^s$, so $\delta_0 = (2 e^{k - 1/4} y^{5/4} \Delta)^{-4}$ yields $\Pr[\neg \mathcal{P}_1] = O_k(\Delta^2 n^{-1/4})$. In Lemma 5.3, $N_W \le w \cdot 2^k \binom{n-1}{k-1} = \frac{kw}{n} N \le k\epsilon N$, so replacing $3$ by $k$ yields $\Pr[\neg \mathcal{P}_2] \le 2^{-\zeta n}$ for $u = \min(\frac{1}{14 k \Delta}, \frac{1}{2\ln(e/\zeta)})$. Choosing $\eta_1$ so $y' = y(1-\eta_1) > k/2$, setting $M = \lfloor \epsilon_1 \delta_0 n / 2 \rfloor$, and setting $\zeta_2 = \frac{\epsilon_1 \delta_0}{10 \lfloor k/2 \rfloor}$ ensures $t_2 \le \lfloor \frac{M}{4 \lfloor k/2 \rfloor} \rfloor$ in Condition (4) of Theorem 1. Finally, by Lemma 5.1, $\Pr[F \in \mathrm{SAT}] \le \frac{2^k}{2^k - 1}(2(1 - 2^{-k})^\Delta)^n \to 0$ for $\Delta > \log_{2^k/(2^k-1)}(2)$, and whenever $\Pr[F \in \mathrm{UNSAT}] = \omega(n^{-1/4})$, conditioning on $F \in \mathrm{UNSAT}$ bounds the conditional failure probability by $O_k(\Delta^2 n^{-1/4}) / \Pr[F \in \mathrm{UNSAT}] = o(1)$. $\square$

---

## 6. Mechanical Verification Summary

The accompanying pure-stdlib, exact-arithmetic script `verify.py` (zero `float`, zero `complex`, zero `ast.Div`, zero negative `ast.Pow`, zero `random` imports) verifies all key lemmas and every explicit inequality in this proof:
1. **Suite 1 (Lemmas 3.1 & 3.2):** Explicitly runs the bottom-up tree-decomposition Resolution construction on an unsatisfiable $2$-CNF of primal treewidth $1$ and unsatisfiable $3$-CNFs of primal treewidth $w \in \{2, 3\}$, verifying every resolution step and clause width $\le w + 1$, and checks expansion and unique-neighbor bounds exhaustively on an expanding $3$-CNF.
2. **Suite 2 (Lemma 3.3):** Verifies the Linear Matching Width Lemma ($\mathrm{pw}(G) \le 2\mu_\pi(G)$) via exact rightmost minimum vertex covers across cliques $K_3, \dots, K_8$ (confirming exact tightness on odd cliques), stars, cycles, complete bipartite graphs, and 250 deterministic pseudo-random graphs, checking uniqueness, König equality, submodular monotonicity ($A_{t'} \cap L_t \subseteq A_t$, $D_t \cap R_{t'} \subseteq D_{t'}$), and all path-decomposition axioms.
3. **Suite 3 (Lemmas 3.4 & 3.6):** Runs the exact bottom-up tree-decomposition pruning algorithm on width-$M$ $k$-trees ($M \in \{1, 2, 3, 4\}$, $n = 36$, $r_0 \in \{3, 5, 8, 12\}$), checking $|W| \le \lfloor n/(r_0+1)\rfloor(M+1)$ and component sizes $\le r_0$ via BFS, and verifies unconditional global expansion $|V(A)| \ge \frac{49}{32}|A| > \frac{3}{2}|A|$ on a concrete low-treewidth $3$-CNF by exhaustive enumeration of all $2^{10} - 1$ nonempty subsets.
4. **Suite 4 (Lemma 3.5):** Tests the dummy-clause bounded-overlap SDR construction on 120 hypergraphs, verifying Hall's conditions exhaustively and checking the resulting SDR overlap $|\mathrm{range}(\sigma) \cap V| \le t$ (including tight boundary cases).
5. **Suite 5 (Lemma 3.7 & Theorem 1):** Builds exact canonical reduced $\pi$-OBDDs and simulates a DAG-like `OBDD(∧, ∃^p, reordering)` derivation with variable reintroduction after projection; verifies $f_{F_i} \le D_i \le f_{F_i^{\neg P}}$ exhaustively on all $2^{12}$ assignments at every DAG line, constructs the exact $2^3 \times 2^3$ lower-triangular fooling matrix, checks exact rank $8$ over both $\mathbb{F}_2$ and $\mathbb{Q}$, confirms actual reduced $\pi$-OBDD size $\ge 2^b$ (for both $b = 3$ and $b = 4$), and tests the conjunction-cut dichotomy on a $K_5$-primal UNSAT $3$-CNF.
6. **Suite 6 (Theorem 2 & Corollary 5.4 Exact Inequalities & AST Purity):** Verifies every numerical inequality in Lemmas 5.2–5.3, Theorem 2, and Corollary 5.4 using exact integer and `fractions.Fraction` arithmetic (Taylor bounds on $e$, $(272/100)^{11}(7/4)^5 < 32^4$, $(272/100)^{101} < (20/3)^{54} < 7^{54}$, $(271/100)^{59} > 12000 \cdot 64^8 \cdot 3^9$, $2^5 \cdot 7^{26} < 8^{26}$, and all Theorem 1 integer chain conditions at $\Delta \in \{3, 9/2, 26/5, 10, 100\}$), plus an AST purity self-audit.
