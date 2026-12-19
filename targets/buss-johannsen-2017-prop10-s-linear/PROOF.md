# Affirmative Resolution of Buss & Johannsen (2016/2017) Proposition 10: s-Linear Resolution Strictly Effectively p-Simulates General Resolution on $\Gamma^{*y}$

- **Target:** `targets/buss-johannsen-2017-prop10-s-linear`
- **Primary Source:** Sam Buss and Jan Johannsen, *"On Linear Resolution"*, *Journal on Satisfiability, Boolean Modeling and Computation* **10**(1):23–35 (2016/2017), `DOI:10.3233/SAT190112`, Definition 2 (p. 3), Definition 4 (p. 4), Definition 9 and Proposition 10 (pp. 6–7), Definition 11 and Theorem 12 (p. 7).
- **Verdict:** **AFFIRMATIVE (`YES`) — COMPLETE RESOLUTION.** Every general resolution derivation of a clause $C$ from $\Gamma$ with $n$ inferences can be compiled in deterministic polynomial time into a **strict s-linear resolution** derivation of a subclause $C' \subseteq C$ from $\Gamma^{*y}$ with **$O(n^3)$ inferences** (explicitly $\le n^3 + 5n^2 + n + 1$ for refutations $C = \emptyset$, and $\le 2n^3 + 9n^2 + 4n + 1$ for arbitrary non-empty clauses $C$, independent of $|C|$ and $|\Gamma|$).
- **Verification:** Standalone zero-float verifier [`verify.py`](verify.py) (`.venv/bin/python -B -W error -u verify.py`).

---

## 1. Preliminaries & Exact Statements

Following Buss and Johannsen (2016/2017, §§1–2), a **clause** is a finite non-tautological set of literals (i.e., containing no complementary pair $\{x, \bar{x}\}$); a CNF formula $\Gamma$ is a finite set of clauses. For a set of literals $S$, write $\bar{S} := \{\bar{\ell} : \ell \in S\}$, $\mathrm{Var}(S)$ for its underlying variables, and $\mathrm{Lit}(\Gamma) := \bigcup_{D \in \Gamma} D$. If $p \in A$, $\bar{p} \in B$, and $R := (A \setminus \{p\}) \cup (B \setminus \{\bar{p}\})$ is non-tautological, we call $R = \mathrm{res}_p(A, B)$ the **resolvent** of $A$ and $B$ on pivot $p$.

A **general resolution derivation** $P$ of a clause $C$ from $\Gamma$ with $n$ inferences is a finite DAG whose sources (leaves) are clauses of $\Gamma$, whose $n$ internal nodes are each obtained as $\mathrm{res}_p(A, B)$ from two earlier nodes, and whose sink is $C$.

> **Definition (s-Linear Resolution, Buss–Johannsen Def. 2, p. 3).** An **s-linear resolution derivation** of $C'$ from $\Delta$ is a sequence of non-tautological clauses $Q = (Q_0, Q_1, \dots, Q_L)$ with $Q_0 \in \Delta$, $Q_L = C'$, and for every $0 \le i < L$, either:
> 1. (**Input step**) $Q_{i+1} = \mathrm{res}_p(Q_i, D)$ for some $D \in \Delta$; or
> 2. (**Subsumed backarc**) $Q_{i+1} = \mathrm{res}_p(Q_i, Q_j)$ for some $0 \le j < i$ such that $Q_{i+1} \subseteq Q_i$.
>
> The number of resolution inferences in $Q$ is $L$. When $C' = \emptyset$, $Q$ is an **s-linear resolution refutation** of $\Delta$.

> **Definition ($\Gamma^{*y}$, Buss–Johannsen Def. 9, p. 6).** Let $\Gamma$ be a set of clauses and $y \notin \mathrm{Var}(\Gamma)$ a fresh variable. Define
> $$\Gamma^{*y} \;:=\; \Gamma \;\cup\; \bigl\{\, a \vee y : a \in \mathrm{Lit}(\Gamma) \,\bigr\} \;\cup\; \bigl\{\, D \vee \bar{y} : D \in \Gamma \,\bigr\}.$$

### Main Theorem and Corollaries

**Theorem 1 (s-Linear Improvement of Buss–Johannsen Proposition 10).**
*Let $\Gamma$ be a finite set of non-tautological clauses, $y \notin \mathrm{Var}(\Gamma)$, and let $P$ be any general resolution derivation of a clause $C$ from $\Gamma$ with $n \ge 0$ resolution inferences.*
1. *(Refutations, $C = \emptyset$):* *There is a deterministic polynomial-time algorithm producing a strict **s-linear resolution refutation** $Q$ of $\Gamma^{*y}$ with at most $0$ inferences if $n = 0$, and at most*
   $$L \;\le\; n^3 + 5n^2 + n + 1 \;=\; O(n^3)$$
   *inferences if $n \ge 1$.*
2. *(General derivations, arbitrary $C$):* *There is a deterministic polynomial-time algorithm producing a strict **s-linear resolution derivation** $Q$ of a subclause $C' \subseteq C$ from $\Gamma^{*y}$ with at most $0$ inferences if $n = 0$, and at most*
   $$L \;\le\; 2n^3 + 9n^2 + 4n + 1 \;=\; O(n^3)$$
   *inferences if $n \ge 1$.*

*(Every backarc in $Q$ satisfies the strict deletion condition $Q_{i+1} = Q_i \setminus \{p\} \subsetneq Q_i$.)*

**Corollary 1 (Exact s-Linear Analogue of Buss–Johannsen Theorem 12).**
*s-linear resolution is closed under restrictions (Buss–Johannsen Def. 11, p. 7) if and only if s-linear resolution p-simulates general resolution.*

**Corollary 2 (Strict Effective p-Simulation & Consequences).**
*Because $\Gamma \mapsto \Gamma^{*y}$ is computable in linear time (with no size parameter $s$) and preserves satisfiability, **s-linear resolution strictly effectively p-simulates general resolution** in the sense of Pitassi–Santhanam (2010) and Buss–Yolcu (2024).*
- *In particular, for any family of unsatisfiable CNFs $\Gamma_m$ with polynomial-size general resolution refutations and super-polynomial tree-like or regular resolution refutations (such as $\mathrm{Ord}_m$, $\mathrm{GGT}_m$, or $\mathrm{Peb}_{G_m}[\lor_2]$), the formulas $(\Gamma_m)^{*y}$ admit polynomial-size strict s-linear refutations while remaining exponentially hard for tree-like/regular resolution (by restriction closure under $y = \mathrm{True}$).*
- *Combined with Atserias–Müller (JACM 2020) via Pitassi–Santhanam (2010, Prop. 2.7), s-linear resolution is not weakly automatable unless $\mathsf{P} = \mathsf{NP}$.*

---

## 2. Overview of the Construction

Why did Buss–Johannsen's proof of Proposition 10 (p. 6) produce a general linear proof rather than an s-linear proof? Because it simulated Rachinsky's linear-with-restarts proof directly, which resolves along a path in $P$ using *non-subsumed* backarcs $C_{i+1} = \mathrm{res}(C_i, C_k)$ that introduce new literals from $C_k$.

To make **every** backarc strictly subsumed ($Q_{i+1} \subseteq Q_i$), we process the derived clauses $C_1, \dots, C_m$ of $P$ in topological order. To derive $C_k$ from already-derived $\{C_1, \dots, C_{k-1}\}$, we do **not** replay an arbitrary DAG path forward (which fails on non-regular proofs when resolved literals reappear). Instead:
1. **Modulo-$Y$ Unit-Subsumption Cleanup (Lemma 1):** We prune $P$ and eliminate all "unit modulo pure literals" clauses from derived nodes so that every non-unit input clause remaining in any weakened target has at least **two** non-pure literals.
2. **Backward-Pruning Subsumed Chain (Lemma 2):** Starting from $M := C_k$ at node $u := k$, we walk backwards up the DAG $P'$ toward a leaf $C_{u_0} \in \Gamma_{P'}$. Whenever the pivot $q$ (or $\bar{q}$) of $C_u = \mathrm{res}_q(C_a, C_b)$ already lies in $M$, we **prune** the non-regular resolution entirely and step to $C_a$ (or $C_b$) without enlarging $M$. Otherwise we add one literal ($q$ or $\bar{q}$, avoiding unit-mod-$Y$ leaves) to $M$, recording a **strictly subsumed** backarc $(M \cup \{q\}, C_b, M)$. This handles **arbitrary non-regular** general resolution derivations in $\le n$ steps and terminates at a non-tautological clause $M_0 \supseteq C_{u_0}$ with $|C_{u_0} \setminus Y| \ge 2$.
3. **Self-Blocking-Free Peeling (Lemma 3):** By induction on $P'$, no nonempty subset $T \subseteq M_0$ can be "self-blocking" against $\Gamma_{P'}$. Peeling $M_0$ backwards produces an ordering $(b_1, D_1), \dots, (b_s, D_s)$ in which every $D_t \in \Gamma_{P'}$ contains $b_t$ and avoids $\overline{\{b_1, \dots, b_t\}}$.
4. **Pure-Input Dual-Literal Pivot Pump (Lemma 4):** Using only input steps from $\Gamma^{*y}$, we clear the previous clause to $Y_{\mathrm{cur}} \cup \{y\}$ and assemble $M_0 \cup Y_{\mathrm{cur}}$ along $(b_1, D_1), \dots, (b_s, D_s)$. Whenever $D_t$ introduces no extra literal outside the built set (so $+y$ is temporarily lost), the first such $D_t$ is guaranteed to have **two distinct** non-pure literals $a_{\mathrm{drop}}, c_{\mathrm{keep}} \in D_t \setminus Y$; holding $a_{\mathrm{drop}}$ out of the working clause lets us bounce through $(\bar{c}_{\mathrm{keep}} \vee y)$, $(D_t \vee \bar{y})$, and $(\bar{a}_{\mathrm{drop}} \vee y)$ to restore $+y$ in 3 input steps, and one final step with $(D_t \vee \bar{y})$ restores $a_{\mathrm{drop}}$ to yield exact $M_0 \cup Y_{\mathrm{cur}}$. Replaying the Lemma 2 backarc chain then yields $C_k \cup Y_{\mathrm{cur}}$.

---

## 3. Complete Proof of Theorem 1

### Lemma 1 (Pruning and Modulo-$Y$ Unit-Subsumption Cleanup)

*Let $P$ be a general resolution derivation of a clause $C$ from $\Gamma$ with $n \ge 1$ inferences. Either there is an s-linear derivation of a subclause $C' \subseteq C$ from $\Gamma$ (hence from $\Gamma^{*y}$) with $\le 1$ inference, or in polynomial time we obtain a general resolution derivation $P'$ of a subclause $C^* \subseteq C$ from $\Gamma_{P'} \subseteq \Gamma$ with $1 \le n' \le n$ inferences, resolved variable set $X'$ ($|X'| \le n'$), pure-literal set $Y := \{a \in C^* : \bar{a} \notin \mathrm{Lit}(\Gamma_{P'})\} \subseteq C$, and modulo-$Y$ unit literal set $U_{\mathrm{in}} := \{b \in \mathrm{Lit}(\Gamma_{P'}) \setminus Y : \exists D_b \in \Gamma_{P'} \text{ with } D_b \setminus Y = \{b\}\}$, satisfying:*
1. *(Complement availability)* *For every literal $\ell \in \mathrm{Lit}(\Gamma_{P'}) \setminus Y$, $\bar{\ell} \in \mathrm{Lit}(\Gamma_{P'}) \subseteq \mathrm{Lit}(\Gamma)$, hence $(\bar{\ell} \vee y) \in \Gamma^{*y}$. For every $a \in Y$, $\bar{a} \notin \mathrm{Lit}(\Gamma_{P'})$.*
2. *(Non-subsumption of target)* *No clause $D \in \Gamma_{P'}$ satisfies $D \subseteq C^*$, and $U_{\mathrm{in}} \cap \bar{U}_{\mathrm{in}} = \emptyset$, $U_{\mathrm{in}} \cap C^* = \emptyset$.*
3. *(Unit-free derived clauses)* *No derived (non-leaf) clause $C_k$ of $P'$ contains any literal of $U_{\mathrm{in}}$.*
4. *(Minimum width of non-unit leaves)* *Every leaf $D \in \Gamma_{P'}$ with $D \cap U_{\mathrm{in}} = \emptyset$ satisfies $|D \setminus Y| \ge 2$. Every leaf $D \in \Gamma_{P'}$ with $D \cap U_{\mathrm{in}} \neq \emptyset$ is one of the chosen witnesses $D_b$ ($D_b \setminus Y = \{b\}$ for a unique $b \in U_{\mathrm{in}}$).*
5. *(Size bounds)* *$|\Gamma_{P'}| \le n' + 1$, every clause $E$ in $P'$ satisfies $|E \setminus Y| \le |X'| \le n'$, and for refutations ($C = \emptyset$), $Y = \emptyset$ and $C^* = \emptyset$.*

**Proof.**
If any $D \in \Gamma$ satisfies $D \subseteq C$, then $(D)$ is a $0$-inference s-linear derivation of $C' = D \subseteq C$. Otherwise, we construct $P'$ by iterating the following pruning and modulo-$Y$ unit-subsumption cleanup starting from $(P_{\mathrm{cur}}, C_{\mathrm{cur}}) := (P, C)$:

1. **Prune** $P_{\mathrm{cur}}$ to the DAG $P_0$ of nodes reachable backward from $C_{\mathrm{cur}}$, with leaf set $\Gamma_0 \subseteq \Gamma$ and $n_0 \le n$ inferences. If $n_0 = 0$, return $(C_{\mathrm{cur}})$ ($0$ inferences). Define the pure-literal set
   $$Y_0 \;:=\; \bigl\{\, a \in C_{\mathrm{cur}} : \bar{a} \notin \mathrm{Lit}(\Gamma_0) \,\bigr\}.$$
   Observe that **every** literal $\ell \in \mathrm{Lit}(\Gamma_0) \setminus Y_0$ has $\bar{\ell} \in \mathrm{Lit}(\Gamma_0)$: if $\ell \in C_{\mathrm{cur}}$ this holds by definition of $Y_0$, while if $\ell \notin C_{\mathrm{cur}}$ then $\ell$ must be eliminated by a resolution inference along every path from a leaf containing $\ell$ to the sink $C_{\mathrm{cur}}$, whose other parent supplies $\bar{\ell} \in \mathrm{Lit}(\Gamma_0)$. Hence $(\bar{\ell} \vee y) \in \Gamma^{*y}$ for all $\ell \in \mathrm{Lit}(\Gamma_0) \setminus Y_0$, whereas $\bar{a} \notin \mathrm{Lit}(\Gamma_0)$ for all $a \in Y_0$.
2. **Trivial-subsumption & complementary-unit check:** If any $D \in \Gamma_0$ satisfies $D \subseteq C_{\mathrm{cur}}$, return $(D)$ ($0$ inferences, since $C_{\mathrm{cur}} \subseteq C$). Set
   $$U_0 \;:=\; \bigl\{\, b \in \mathrm{Lit}(\Gamma_0) \setminus Y_0 : \exists D_b \in \Gamma_0 \text{ with } D_b \setminus Y_0 = \{b\} \,\bigr\},$$
   fixing one witness leaf $D_b \in \Gamma_0$ for each $b \in U_0$.
   - If some $b \in U_0$ satisfies $b \in C_{\mathrm{cur}}$, then $D_b \subseteq Y_0 \cup \{b\} \subseteq C_{\mathrm{cur}} \subseteq C$, returning $(D_b)$ ($0$ inferences).
   - If some $b \in U_0$ satisfies $\bar{b} \in U_0$, then since $\bar{Y}_0 \cap \mathrm{Lit}(\Gamma_0) = \emptyset$ we have $D_b \cap \bar{D}_{\bar{b}} = \{b\}$, so $\mathrm{res}_b(D_b, D_{\bar{b}}) = (D_b \setminus \{b\}) \cup (D_{\bar{b}} \setminus \{\bar{b}\}) \subseteq Y_0 \subseteq C_{\mathrm{cur}} \subseteq C$, returning $(D_b, \mathrm{res}_b(D_b, D_{\bar{b}}))$ ($1$ inference).
3. **Modulo-$Y_0$ unit-subsumption cleanup:** Let $(E_0, \dots, E_r)$ be a topological ordering of $P_0$ with $E_r = C_{\mathrm{cur}}$. Inductively build cleaned clauses $(\widetilde{E}_0, \dots, \widetilde{E}_r)$ maintaining the invariants: (i) $\widetilde{E}_k \subseteq E_k \cup Y_0$, and (ii) $\widetilde{E}_k$ contains a literal of $U_0$ only if $\widetilde{E}_k = D_b$ (a leaf of $\Gamma_0$) for some $b \in U_0$:
   - If $E_k$ contains some $b \in U_0$, set $\widetilde{E}_k := D_b$ (leaf; clearly $D_b \subseteq \{b\} \cup Y_0 \subseteq E_k \cup Y_0$).
   - Else if $E_k \in \Gamma_0$ is a leaf, set $\widetilde{E}_k := E_k$.
   - Else $E_k = \mathrm{res}_p(E_i, E_j)$ ($i, j < k$, $p \in E_i$, $\bar{p} \in E_j$): if $p \notin \widetilde{E}_i$, reuse $\widetilde{E}_k := \widetilde{E}_i$ (since $\widetilde{E}_i \subseteq (E_i \setminus \{p\}) \cup Y_0 \subseteq E_k \cup Y_0$); else if $\bar{p} \notin \widetilde{E}_j$, reuse $\widetilde{E}_k := \widetilde{E}_j$; else form $R := (\widetilde{E}_i \setminus \{p\}) \cup (\widetilde{E}_j \setminus \{\bar{p}\})$. Because $R \subseteq E_k \cup Y_0$, $E_k$ is non-tautological, and $\bar{Y}_0 \cap \mathrm{Lit}(\Gamma_0) = \emptyset$, the resolvent $R$ is non-tautological. If $R$ contains some $b \in U_0$, set $\widetilde{E}_k := D_b$ (leaf); otherwise set $\widetilde{E}_k := R$ with resolution parents $(\widetilde{E}_i, \widetilde{E}_j, p)$.
4. **Termination check:** At the sink, $\widetilde{E}_r \subseteq E_r \cup Y_0 = C_{\mathrm{cur}} \cup Y_0 = C_{\mathrm{cur}} \subseteq C$. Replace $(P_{\mathrm{cur}}, C_{\mathrm{cur}})$ by the cleaned DAG ending at $\widetilde{E}_r$. If step 3 modified no node (every $\widetilde{E}_k = E_k$ with identical parents), **terminate** and output $P' := P_0$, $C^* := C_{\mathrm{cur}}$, $Y := Y_0$, $U_{\mathrm{in}} := U_0$; otherwise repeat from step 1.

**Termination & polynomial runtime.** Whenever step 3 modifies at least one node, either a derived node is deleted/replaced by a leaf (strictly decreasing the inference count $n_0 \le n$), or a non-witness leaf $D \in \Gamma_0$ containing $b \in U_0$ is replaced by $D_b$ (strictly decreasing $|\Gamma_0| \le n + 1$ once $D$ is pruned). Hence the loop terminates in at most $2n + 2$ passes.

At termination, no node was modified in step 3, so $P' = P_0$ satisfies (1)–(3) immediately. For (4), any leaf $D \in \Gamma_{P'}$ with $D \cap U_{\mathrm{in}} \neq \emptyset$ must equal its witness $D_b$ (otherwise step 3 would have replaced $D$ by $D_b$); any leaf $D \in \Gamma_{P'}$ with $D \cap U_{\mathrm{in}} = \emptyset$ cannot have $|D \setminus Y| = 0$ (else $D \subseteq Y \subseteq C^*$, excluded in step 2) nor $|D \setminus Y| = 1$ (else its unique literal in $D \setminus Y$ would lie in $U_{\mathrm{in}}$), so $|D \setminus Y| \ge 2$. For (5), a connected binary DAG with $n' \le n$ internal nodes has at most $n' + 1$ leaves, so $|\Gamma_{P'}| \le n' + 1$. Moreover, every literal $\ell \in \mathrm{Lit}(\Gamma_{P'}) \setminus Y$ has $\bar{\ell} \in \mathrm{Lit}(\Gamma_{P'})$, and since $C^*$ is non-tautological at least one of $\ell, \bar{\ell}$ is absent from $C^*$ and therefore must be resolved away in $P'$; hence $\mathrm{var}(\ell) \in X'$, giving $|E \setminus Y| \le |X'| \le n'$ for every clause $E$ in $P'$. When $C = \emptyset$, clearly $Y = \emptyset$ and $C^* = \emptyset$. $\square$

---

### Lemma 2 (Backward-Pruning Subsumed Chain)

*Let $P' = (C_0, C_1, \dots, C_{m-1})$ be the topological ordering of $P'$ from Lemma 1 (with $C_{m-1} = C^*$), and let $k \in \{0, \dots, m-1\}$ be any derived node ($C_k$ not a leaf). Construct a sequence of clauses and steps by initializing $M := C_k$, $u := k$, and repeating while $C_u$ is a derived node $C_u = \mathrm{res}_q(C_a, C_b)$ ($a, b < u$, $q \in C_a$, $\bar{q} \in C_b$):*
- *Case 1 ($q \in M$): set $u := a$ (leaving $M$ unchanged).*
- *Case 2 ($\bar{q} \in M$): set $u := b$ (leaving $M$ unchanged).*
- *Case 3 ($q \notin M$ and $\bar{q} \notin M$):*
  - *If $C_a$ is a leaf with $C_a \setminus Y = \{q\}$ (**Choice B**): record the step $(M \cup \{\bar{q}\},\; a,\; M)$, set $M := M \cup \{\bar{q}\}$, and set $u := b$.*
  - *Otherwise (**Choice A**): record the step $(M \cup \{q\},\; b,\; M)$, set $M := M \cup \{q\}$, and set $u := a$.*

*This procedure terminates in at most $n'$ iterations at a leaf $C_{u_0} \in \Gamma_{P'}$, a final set $M_0$, and a recorded list of $r \le |X'| \le n'$ steps $(M^{(1)}_{\mathrm{from}}, f_1, M^{(1)}_{\mathrm{to}}), \dots, (M^{(r)}_{\mathrm{from}}, f_r, M^{(r)}_{\mathrm{to}})$ such that:*
1. *$M_0$ is non-tautological, $C_{u_0} \subseteq M_0$, $M_0 \cap U_{\mathrm{in}} = \emptyset$, $|C_{u_0} \setminus Y| \ge 2$, and $|M_0 \setminus Y| \le |X'| \le n'$.*
2. *Every literal $\ell \in M_0$ belongs to some clause $C_v$ of $P'$ satisfying $C_v \subseteq M_0$.*
3. *Reversing the recorded steps gives a chain from $M^{(r)}_{\mathrm{from}} = M_0$ to $M^{(1)}_{\mathrm{to}} = C_k$ where each step $t \in \{r, \dots, 1\}$ has $f_t < k$, $M^{(t)}_{\mathrm{to}} = M^{(t)}_{\mathrm{from}} \setminus \{p_t\}$ for a literal $p_t \in M^{(t)}_{\mathrm{from}} \setminus Y$ with $\bar{p}_t \in C_{f_t}$, and $C_{f_t} \setminus \{\bar{p}_t\} \subseteq M^{(t)}_{\mathrm{to}}$.*

**Proof.**
Termination is immediate because $u$ strictly decreases at every iteration ($a, b < u$), and each Case-3 step adds a literal whose variable lies in $X'$ and did not previously appear in $M$, so $r \le |X'| \le n'$.

We verify the following four invariants by induction on the loop iterations:
- **(I1) $C_u \subseteq M$:** Initially $C_k = M$. In Case 1 ($q \in M$), $C_a \subseteq (C_a \setminus \{q\}) \cup \{q\} \subseteq C_u \cup \{q\} \subseteq M$. Case 2 ($\bar{q} \in M$) is symmetric: $C_b \subseteq C_u \cup \{\bar{q}\} \subseteq M$. In Case 3 Choice A, $C_a \subseteq C_u \cup \{q\} \subseteq M \cup \{q\}$; in Choice B, $C_b \subseteq C_u \cup \{\bar{q}\} \subseteq M \cup \{\bar{q}\}$.
- **(I2) $M$ is non-tautological:** Initially $C_k$ is non-tautological. Cases 1–2 preserve $M$. Case 3 adds $q$ (or $\bar{q}$) only when neither $q$ nor $\bar{q}$ lies in $M$.
- **(I3) $M \cap U_{\mathrm{in}} = \emptyset$:** Initially $C_k$ is a derived node, so $C_k \cap U_{\mathrm{in}} = \emptyset$ by Lemma 1(3). Cases 1–2 preserve $M$. In Case 3:
  - In Choice B, $C_a$ is a leaf with $C_a \setminus Y = \{q\}$, so $q \in U_{\mathrm{in}}$; by Lemma 1(2), $U_{\mathrm{in}} \cap \bar{U}_{\mathrm{in}} = \emptyset$, so $\bar{q} \notin U_{\mathrm{in}}$, hence $(M \cup \{\bar{q}\}) \cap U_{\mathrm{in}} = \emptyset$.
  - In Choice A, either $C_a$ is a derived node — in which case $C_a \cap U_{\mathrm{in}} = \emptyset$ by Lemma 1(3), so $q \notin U_{\mathrm{in}}$ — or $C_a$ is a leaf with $|C_a \setminus Y| \ge 2$ — in which case $C_a \cap U_{\mathrm{in}} = \emptyset$ by Lemma 1(4), so again $q \notin U_{\mathrm{in}}$. Thus $(M \cup \{q\}) \cap U_{\mathrm{in}} = \emptyset$.
- **(I4) Every $\ell \in M$ lies in some $C_v$ of $P'$ with $C_v \subseteq M$:** Initially holds with $v = k$. When $M$ grows in Case 3 Choice A, the new literal $q$ satisfies $q \in C_a \subseteq M \cup \{q\}$ (taking $v = a$), while all previously present literals retain their witnesses since $M \subseteq M \cup \{q\}$. Choice B is identical with $v = b$.

At termination, $C_{u_0} \in \Gamma_{P'}$ satisfies $C_{u_0} \subseteq M_0$ by (I1), whence $C_{u_0} \cap U_{\mathrm{in}} \subseteq M_0 \cap U_{\mathrm{in}} = \emptyset$ by (I3), so $|C_{u_0} \setminus Y| \ge 2$ by Lemma 1(4). Since $M_0$ is non-tautological and every literal of $M_0 \setminus Y$ lies in $\mathrm{Lit}(\Gamma_{P'}) \setminus Y \subseteq \mathrm{Lit}(X')$, we have $|M_0 \setminus Y| \le |X'| \le n'$. This proves (1) and (2).

For (3), at each Case-3 step we have $f_t \in \{a, b\}$ with $f_t < u \le k$. In Choice A ($f_t = b$, $p_t = q$), $\bar{q} \in C_b$ and $C_b \setminus \{\bar{q}\} \subseteq C_u \subseteq M = M^{(t)}_{\mathrm{to}}$; Choice B ($f_t = a$, $p_t = \bar{q}$) is symmetric since $C_a \setminus \{q\} \subseteq C_u \subseteq M$. Because $q$ is a pivot in $P'$, both $q$ and $\bar{q}$ lie in $\mathrm{Lit}(\Gamma_{P'})$, so $p_t \notin Y$. Clearly $M^{(t)}_{\mathrm{from}} = M^{(t)}_{\mathrm{to}} \cup \{p_t\}$ and $p_t \notin M^{(t)}_{\mathrm{to}}$, so $M^{(t)}_{\mathrm{to}} = M^{(t)}_{\mathrm{from}} \setminus \{p_t\}$. $\square$

---

### Lemma 3 (Self-Blocking-Free Peeling Lemma)

*Let $M_0$ be as in Lemma 2. For every nonempty subset $T \subseteq M_0$, there exist a literal $b \in T$ and a leaf $D \in \Gamma_{P'}$ such that $b \in D$ and $D \cap \bar{T} = \emptyset$.*

**Proof.**
Suppose for contradiction that for every $b \in T$ and every leaf $D \in \Gamma_{P'}$, $b \in D$ implies $D \cap \bar{T} \neq \emptyset$. We prove by induction on the topological index $v$ of $P'$ that every clause $C_v$ of $P'$ satisfies:
$$C_v \cap T \neq \emptyset \;\Longrightarrow\; C_v \cap \bar{T} \neq \emptyset.$$
- *Base case ($C_v \in \Gamma_{P'}$):* Holds immediately by our contradiction hypothesis.
- *Inductive step ($C_v = \mathrm{res}_q(C_a, C_b)$ with $q \in C_a$, $\bar{q} \in C_b$):* Suppose $C_v \cap T \neq \emptyset$. By symmetry, assume $(C_a \setminus \{q\}) \cap T \neq \emptyset$, so $C_a \cap T \neq \emptyset$. By the induction hypothesis on $C_a$, $C_a \cap \bar{T} \neq \emptyset$.
  - If $(C_a \setminus \{q\}) \cap \bar{T} \neq \emptyset$, then $C_v \cap \bar{T} \neq \emptyset$.
  - Otherwise $q \in \bar{T}$, so $\bar{q} \in T$, whence $C_b \cap T \neq \emptyset$. By the induction hypothesis on $C_b$, $C_b \cap \bar{T} \neq \emptyset$. Since $T \subseteq M_0$ and $M_0$ is non-tautological, $T \cap \bar{T} = \emptyset$, so $\bar{q} \in T$ implies $\bar{q} \notin \bar{T}$. Hence $(C_b \setminus \{\bar{q}\}) \cap \bar{T} \neq \emptyset$, giving $C_v \cap \bar{T} \neq \emptyset$.

Now pick any literal $b \in T \subseteq M_0$. By Lemma 2(2), there exists a clause $C_v$ of $P'$ with $b \in C_v \subseteq M_0$. Then $C_v \cap T \neq \emptyset$, so $C_v \cap \bar{T} \neq \emptyset$, whence $M_0 \cap \bar{T} \neq \emptyset$. Since $\bar{T} \subseteq \bar{M}_0$, this contradicts the non-tautology of $M_0$. $\square$

**Immediate Consequence (Peeling Order).** For any subset $Y_{\mathrm{cur}} \subseteq Y$ with $M_0 \setminus Y_{\mathrm{cur}} \neq \emptyset$, repeatedly applying Lemma 3 to $T$ (removing the chosen $b$ each time) and reversing the sequence produces an ordering $(b_1, D_1), \dots, (b_s, D_s)$ of $M_0 \setminus Y_{\mathrm{cur}}$ such that for every $1 \le t \le s$:
$$b_t \in D_t \in \Gamma_{P'} \qquad\text{and}\qquad D_t \cap \overline{\{b_1, \dots, b_t\} \cup Y} \;=\; \emptyset$$
(where $D_t \cap \bar{Y} = \emptyset$ holds automatically by Lemma 1(1)).

---

### Lemma 4 (Pure-Input Linear Construction of $M_0 \cup Y_{\mathrm{cur}}$ via the Dual-Literal Pivot Pump)

*Suppose $P'$, $Y$, $U_{\mathrm{in}}$, $M_0$, and $C_{u_0}$ are as in Lemmas 1–2, and let $Y_{\mathrm{cur}} \subseteq Y$. Suppose we are either starting a fresh s-linear sequence (with $Y_{\mathrm{cur}} = \emptyset$) or extending a current s-linear sequence ending at a non-tautological clause $Q_{\mathrm{last}}$ with $Q_{\mathrm{last}} \cap Y = Y_{\mathrm{cur}}$, $Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}} \subseteq \mathrm{Lit}(X')$, and $Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}} \neq \emptyset$. Then using **only input resolution steps** against $\Gamma^{*y}$, we can append a valid s-linear sequence ending at $M_0 \cup Y'_{\mathrm{cur}}$ (for some $Y_{\mathrm{cur}} \subseteq Y'_{\mathrm{cur}} \subseteq Y$) using at most:*
- *$n' + n'(n' + 3) + 1 = n'^2 + 4n' + 1$ inferences when $Y = \emptyset$ (refutations; plus $1$ inference on the very first call to create $\{y\}$);*
- *$n' + (2n' + 1)(n' + 3) + 1 = 2n'^2 + 8n' + 4$ inferences for arbitrary $Y$ (plus $1$ inference on the very first call).*

**Proof.**
Let $(b_1, D_1), \dots, (b_s, D_s)$ be the peeling order of $M_0 \setminus Y_{\mathrm{cur}}$ from Lemma 3. (Note that $C_{u_0} \setminus Y \subseteq M_0 \setminus Y_{\mathrm{cur}}$ has size $\ge 2$, so $M_0 \setminus Y_{\mathrm{cur}}$ contains at least two non-$Y$ literals.)

**Phase 1 (Initialize / Clear to $Y_{\mathrm{cur}} \cup \{y\}$).**
- If we are starting fresh ($Y_{\mathrm{cur}} = \emptyset$): pick any $b_{\mathrm{init}} \in M_0 \setminus Y$. By Lemma 1(1), both $(b_{\mathrm{init}} \vee y)$ and $(\bar{b}_{\mathrm{init}} \vee y)$ belong to $\Gamma^{*y}$. Start with $Q_0 := \{b_{\mathrm{init}}, y\} \in \Gamma^{*y}$ and resolve on $b_{\mathrm{init}}$ with $\{\bar{b}_{\mathrm{init}}, y\} \in \Gamma^{*y}$ to obtain $\{y\} = Y_{\mathrm{cur}} \cup \{y\}$ ($1$ inference).
- If extending from $Q_{\mathrm{last}}$: since $Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}}$ is nonempty and contained in $\mathrm{Lit}(X') \subseteq \mathrm{Lit}(\Gamma_{P'}) \setminus Y$, every $\ell \in Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}}$ has $(\bar{\ell} \vee y) \in \Gamma^{*y}$. Resolving $Q_{\mathrm{last}}$ successively with $(\bar{\ell} \vee y)$ on pivot $\ell$ for each $\ell \in Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}}$ eliminates all non-$Y$ literals and introduces $+y$ (with $y \cup y = y$ on steps $\ge 2$, never producing a tautology), reaching exact $Y_{\mathrm{cur}} \cup \{y\}$ in $|Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}}| \le |X'| \le n'$ input steps.

**Phase 2 (Dual-Literal Pivot Pump along $(b_1, D_1), \dots, (b_s, D_s)$).**
Maintain a monotonically growing set $Y_{\mathrm{act}} \subseteq Y$ (initially $Y_{\mathrm{act}} := Y_{\mathrm{cur}}$), the processed set $B_t := \{b_1, \dots, b_t\}$ (initially $B_0 := \emptyset$), and an optional "pivot base" triple $(C_{\mathrm{base}}, a_{\mathrm{drop}}, c_{\mathrm{keep}})$ (initially unset: $C_{\mathrm{base}} = \bot$). When $C_{\mathrm{base}} \neq \bot$, it satisfies $C_{\mathrm{base}} \in \Gamma_{P'}$, $C_{\mathrm{base}} \subseteq B_t \cup Y_{\mathrm{act}}$, and $a_{\mathrm{drop}}, c_{\mathrm{keep}} \in C_{\mathrm{base}} \setminus Y$ are two distinct literals.

**Loop Invariant after step $t \in \{0, 1, \dots, s\}$:**
$$Q_{\mathrm{cur}} \;=\; \bigl((B_t \cup Y_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}\bigr) \cup \{y\}$$
(interpreting $\{a_{\mathrm{drop}}\} := \emptyset$ when $C_{\mathrm{base}} = \bot$). For $t = 0$, $Q_{\mathrm{cur}} = Y_{\mathrm{cur}} \cup \{y\}$ holds by Phase 1.

At step $t \ge 1$ (processing $(b_t, D_t)$):
- **Skip rule:** If $b_t \in Y_{\mathrm{act}}$ (i.e., $b_t \in Y$ was already brought in by an earlier $D_{t'}$), then $B_t \cup Y_{\mathrm{act}} = B_{t-1} \cup Y_{\mathrm{act}}$, so we emit $0$ inferences and advance to $t + 1$.
- Otherwise ($b_t \notin B_{t-1} \cup Y_{\mathrm{act}}$): let $S_{\mathrm{prev}} := (B_{t-1} \cup Y_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}$, so $Q_{\mathrm{cur}} = S_{\mathrm{prev}} \cup \{y\}$.
  1. **Add $D_t$:** Resolve $S_{\mathrm{prev}} \cup \{y\}$ with $(D_t \vee \bar{y}) \in \Gamma^{*y}$ on pivot $y$ to obtain
     $$R \;:=\; S_{\mathrm{prev}} \cup D_t.$$
     *Non-tautology:* $S_{\mathrm{prev}} \subseteq B_{t-1} \cup Y$ and $D_t \cap \overline{B_t \cup Y} = \emptyset$ (Lemma 3), so $R$ is non-tautological (and $y, \bar{y} \notin R$).
  2. Update $Y'_{\mathrm{act}} := Y_{\mathrm{act}} \cup (D_t \cap Y)$ and set $S_{\mathrm{tgt}} := (B_t \cup Y'_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}$. Observe that $S_{\mathrm{tgt}} \subseteq R$ (since $b_t \in D_t$, $b_t \neq a_{\mathrm{drop}}$ because $a_{\mathrm{drop}} \in B_{t-1}$ when set, and $D_t \cap Y \subseteq R$). Define the extra literals $E_t := R \setminus S_{\mathrm{tgt}} \subseteq D_t \setminus Y$.
  3. **Subcase 2A ($E_t \neq \emptyset$):** Every $d \in E_t$ lies in $D_t \setminus Y$, so $(\bar{d} \vee y) \in \Gamma^{*y}$ by Lemma 1(1). Resolving $R$ successively with $(\bar{d} \vee y)$ on pivot $d$ for each $d \in E_t$ eliminates all of $E_t$ and restores $+y$, reaching exact $S_{\mathrm{tgt}} \cup \{y\}$ in $|E_t| \le |D_t \setminus Y| - 1 \le n' - 1$ additional input steps (at most $n'$ total steps for iteration $t$, since if $b_t \notin Y$ then $b_t \in D_t \setminus (Y \cup E_t)$, and if $b_t \in Y$ then $|E_t| \le |D_t \setminus Y| \le n'$, giving $\le n' + 1$ total steps).
  4. **Subcase 2B ($E_t = \emptyset$, so $R = S_{\mathrm{tgt}}$ with no $y$):**
     Here $D_t \subseteq R = S_{\mathrm{tgt}} \subseteq M_0 \cup Y$. Since $M_0 \cap U_{\mathrm{in}} = \emptyset$ (Lemma 2(1)) and $Y \cap U_{\mathrm{in}} = \emptyset$, we have $D_t \cap U_{\mathrm{in}} = \emptyset$, so **$|D_t \setminus Y| \ge 2$** by Lemma 1(4)!
     - *If $C_{\mathrm{base}} = \bot$ (first occurrence of Subcase 2B):* Set $C_{\mathrm{base}} := D_t$ and pick two distinct literals $a_{\mathrm{drop}}, c_{\mathrm{keep}} \in C_{\mathrm{base}} \setminus Y$. Since $C_{\mathrm{base}} = D_t \subseteq B_t \cup Y'_{\mathrm{act}}$, we have $a_{\mathrm{drop}} \in R$ and $(\bar{a}_{\mathrm{drop}} \vee y) \in \Gamma^{*y}$. Resolve $R = B_t \cup Y'_{\mathrm{act}}$ with $(\bar{a}_{\mathrm{drop}} \vee y)$ on pivot $a_{\mathrm{drop}}$ to obtain $((B_t \cup Y'_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}) \cup \{y\}$. (Total for iteration $t$: $2$ input steps.)
     - *If $C_{\mathrm{base}} \neq \bot$ (subsequent occurrence):* We have $R = (B_t \cup Y'_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}$, so $a_{\mathrm{drop}} \notin R$, $\bar{a}_{\mathrm{drop}} \notin R$ (as $R \cup \{a_{\mathrm{drop}}\} \subseteq M_0 \cup Y$ is non-tautological), and $c_{\mathrm{keep}} \in C_{\mathrm{base}} \setminus \{a_{\mathrm{drop}}\} \subseteq R$. Execute the **3-step Dual-Literal Pivot Pump**:
       1. Resolve $R$ with $(\bar{c}_{\mathrm{keep}} \vee y) \in \Gamma^{*y}$ on pivot $c_{\mathrm{keep}}$ $\implies$ $(R \setminus \{c_{\mathrm{keep}}\}) \cup \{y\}$.
       2. Resolve $(R \setminus \{c_{\mathrm{keep}}\}) \cup \{y\}$ with $(C_{\mathrm{base}} \vee \bar{y}) \in \Gamma^{*y}$ on pivot $y$ $\implies$ $(R \setminus \{c_{\mathrm{keep}}\}) \cup C_{\mathrm{base}} = B_t \cup Y'_{\mathrm{act}}$ (non-tautological since $\subseteq M_0 \cup Y$, and restoring both $c_{\mathrm{keep}}$ and $a_{\mathrm{drop}}$!).
       3. Resolve $B_t \cup Y'_{\mathrm{act}}$ with $(\bar{a}_{\mathrm{drop}} \vee y) \in \Gamma^{*y}$ on pivot $a_{\mathrm{drop}}$ $\implies$ $((B_t \cup Y'_{\mathrm{act}}) \setminus \{a_{\mathrm{drop}}\}) \cup \{y\}$.
       (Total for iteration $t$: $4$ input steps.)

**Phase 3 (Finalization to Exact $M_0 \cup Y'_{\mathrm{cur}}$).**
After step $t = s$, let $Y'_{\mathrm{cur}} := Y_{\mathrm{act}}$; we hold $((M_0 \cup Y'_{\mathrm{cur}}) \setminus \{a_{\mathrm{drop}}\}) \cup \{y\}$. Set $C_{\mathrm{final}} := C_{\mathrm{base}}$ if $C_{\mathrm{base}} \neq \bot$, else $C_{\mathrm{final}} := C_{u_0}$. In either case $C_{\mathrm{final}} \in \Gamma_{P'}$, $C_{\mathrm{final}} \subseteq M_0 \cup Y'_{\mathrm{cur}}$, and (when $C_{\mathrm{base}} \neq \bot$) $a_{\mathrm{drop}} \in C_{\mathrm{final}}$. Resolve $Q_{\mathrm{cur}}$ with $(C_{\mathrm{final}} \vee \bar{y}) \in \Gamma^{*y}$ on pivot $y$ to obtain exact $M_0 \cup Y'_{\mathrm{cur}}$ ($1$ input step).

**Exact Step Count.**
How many iterations $t \in \{1, \dots, s\}$ are **not** skipped?
- If $b_t \notin Y$, then $b_t \in M_0 \setminus Y \subseteq \mathrm{Lit}(X')$, which occurs at most $|X'| \le n'$ times (and each such iteration uses $\le \max(n', 4) \le n' + 3$ steps).
- If $b_t \in Y$ and is not skipped ($b_t \notin Y_{\mathrm{act}}$), then step $t$ adds all of $D_t \cap Y$ into $Y_{\mathrm{act}}$, so the leaf $D_t \in \Gamma_{P'}$ can never be chosen again in any subsequent non-skipped $b_{t'} \in Y$ iteration. Hence at most $|\Gamma_{P'}| \le n' + 1$ non-skipped iterations have $b_t \in Y$ (each using $\le \max(n' + 1, 4) \le n' + 3$ steps).
Summing Phase 1 ($\le n'$), Phase 2, and Phase 3 ($1$):
- When $Y = \emptyset$: $\le n' + n'(n' + 3) + 1 = n'^2 + 4n' + 1$ inferences (plus $1$ on the initial call).
- For arbitrary $Y$: $\le n' + (2n' + 1)(n' + 3) + 1 = 2n'^2 + 8n' + 4$ inferences (plus $1$ on the initial call). $\square$

---

### Proof of Theorem 1 (Putting Lemmas 1–4 Together)

If $n = 0$, then $C \in \Gamma \subseteq \Gamma^{*y}$ and $Q = (C)$ has $0$ inferences. Otherwise apply Lemma 1 to obtain either a $\le 1$-inference s-linear derivation of $C' \subseteq C$ (already $\le n^3 + 5n^2 + n + 1$), or the cleaned derivation $P' = (C_0, \dots, C_{m-1})$ of $C^* \subseteq C$ with $1 \le n' \le n$ derived nodes.

Iterate through the nodes $k = 0, 1, \dots, m - 1$ of $P'$ in topological order, maintaining:
- A valid strict s-linear derivation $Q$ from $\Gamma^{*y}$;
- A monotonically growing subset $Y_{\mathrm{cur}} \subseteq Y$ (initially $\emptyset$, equal to $Q_{\mathrm{last}} \cap Y$ once $Q$ is nonempty);
- A map $\phi(v)$ for every processed node $v < k$ such that if $v$ is a leaf then $\phi(v) = C_v \in \Gamma_{P'} \subseteq \Gamma^{*y}$, and if $v$ is a derived node then $\phi(v) = C_v \cup Y_v$ has already appeared in $Q$ for some $Y_v \subseteq Y_{\mathrm{cur}}$.

For each leaf $k$, simply set $\phi(k) := C_k$. For each derived node $k$:
1. Apply Lemma 2 to obtain $(M_0, C_{u_0})$ and the $r \le n'$ steps $(M^{(r)}_{\mathrm{from}}, f_r, M^{(r)}_{\mathrm{to}}), \dots, (M^{(1)}_{\mathrm{from}}, f_1, M^{(1)}_{\mathrm{to}})$ from $M_0$ to $C_k$.
2. Apply Lemma 4 to append a pure-input sequence reaching $M_0 \cup Y'_{\mathrm{cur}}$ (updating $Y_{\mathrm{cur}} := Y'_{\mathrm{cur}}$). *(Invariant check for Phase 1: if $Q$ is nonempty, we halted early at the previous step if $Q_{\mathrm{last}} \subseteq C$, so $Q_{\mathrm{last}} \not\subseteq C \supseteq Y$, ensuring $Q_{\mathrm{last}} \setminus Y_{\mathrm{cur}} \neq \emptyset$.)*
3. Replay the $r$ steps in reverse order ($t = r, r-1, \dots, 1$), resolving the current clause $M^{(t)}_{\mathrm{from}} \cup Y_{\mathrm{cur}}$ against $\phi(f_t)$ on pivot $p_t$:
   - If $f_t$ is a leaf, $\phi(f_t) = C_{f_t} \in \Gamma^{*y}$ is an **input step** (no subsumption required); since $C_{f_t} \setminus \{\bar{p}_t\} \subseteq M^{(t)}_{\mathrm{to}}$, the resolvent is $M^{(t)}_{\mathrm{to}} \cup (Y_{\mathrm{cur}} \cup (C_{f_t} \cap Y))$, and we update $Y_{\mathrm{cur}} := Y_{\mathrm{cur}} \cup (C_{f_t} \cap Y) \subseteq Y$ (noting in fact $C_{f_t} \cap Y \subseteq C_k \cap Y \subseteq M^{(t)}_{\mathrm{to}}$, so $Y_{\mathrm{cur}}$ stays valid).
   - If $f_t$ is a derived node ($f_t < k$), then $\phi(f_t) = C_{f_t} \cup Y_{f_t}$ already appeared earlier in $Q$ with $Y_{f_t} \subseteq Y_{\mathrm{cur}}$. Since $p_t \notin Y$, $\bar{p}_t \in C_{f_t} \subseteq \phi(f_t)$, and $\phi(f_t) \setminus \{\bar{p}_t\} = (C_{f_t} \setminus \{\bar{p}_t\}) \cup Y_{f_t} \subseteq M^{(t)}_{\mathrm{to}} \cup Y_{\mathrm{cur}}$. Therefore resolving $M^{(t)}_{\mathrm{from}} \cup Y_{\mathrm{cur}}$ with $\phi(f_t)$ on pivot $p_t$ yields
     $$\mathrm{res}_{p_t}\bigl(M^{(t)}_{\mathrm{from}} \cup Y_{\mathrm{cur}},\; \phi(f_t)\bigr) \;=\; M^{(t)}_{\mathrm{to}} \cup Y_{\mathrm{cur}} \;=\; (M^{(t)}_{\mathrm{from}} \cup Y_{\mathrm{cur}}) \setminus \{p_t\} \;\subsetneq\; M^{(t)}_{\mathrm{from}} \cup Y_{\mathrm{cur}},$$
     which is a **strictly subsumed s-linear backarc**!
4. After step $t = 1$, $Q$ ends at $C_k \cup Y_{\mathrm{cur}}$. Set $\phi(k) := C_k \cup Y_{\mathrm{cur}}$. If $C_k \cup Y_{\mathrm{cur}} \subseteq C$, halt and return $Q$.

Since at $k = m - 1$ we have $C_{m-1} \cup Y_{\mathrm{cur}} = C^* \cup Y_{\mathrm{cur}} \subseteq C \cup Y = C$, the procedure always halts with a valid strict s-linear derivation of $C' \subseteq C$ (and exact $\emptyset$ when $C = \emptyset$).

**Total Inference Bound & Runtime.** Across the $\le n'$ derived nodes of $P'$ (plus at most $1$ initial step to create $\{y\}$):
- For refutations ($C = \emptyset$, hence $Y = \emptyset$):
  $$L \;\le\; 1 + n' \cdot \bigl((n'^2 + 4n' + 1) + n'\bigr) \;=\; n'^3 + 5n'^2 + n' + 1 \;\le\; n^3 + 5n^2 + n + 1.$$
- For arbitrary non-empty $C$:
  $$L \;\le\; 1 + n' \cdot \bigl((2n'^2 + 8n' + 4) + n'\bigr) \;=\; 2n'^3 + 9n'^2 + 4n' + 1 \;\le\; 2n^3 + 9n^2 + 4n + 1.$$
Every step (pruning, cleanup, backward pruning, peeling search, and clause emission) runs in deterministic time $\mathrm{poly}(n, |\Gamma|)$. $\square$

---

## 4. Proofs of Corollaries 1 & 2

**Proof of Corollary 1.**
General resolution is closed under restrictions, so if s-linear resolution p-simulates general resolution then s-linear resolution is closed under restrictions. Conversely, suppose s-linear resolution is closed under restrictions, and let $P$ be any general resolution derivation of $C$ from $\Gamma$ with $n$ inferences. By Theorem 1, we construct in polynomial time an s-linear derivation $Q$ of $C' \subseteq C$ from $\Gamma^{*y}$ of size $O(n^3)$. Applying the restriction $\rho := \{y \mapsto \mathrm{True}\}$ satisfies every $(a \vee y)$ and reduces every $(D \vee \bar{y})$ to $D$, so $\Gamma^{*y}\!\upharpoonright_\rho = \Gamma$, while $C'\!\upharpoonright_\rho = C'$ since $y \notin \mathrm{Var}(C)$. By closure under restrictions, there is an s-linear derivation of $C'' \subseteq C' \subseteq C$ from $\Gamma$ of size $\mathrm{poly}(n)$. $\square$

**Proof of Corollary 2.**
For any truth assignment $\alpha$ to $\mathrm{Var}(\Gamma)$, if $\alpha \models \Gamma$ then $\alpha \cup \{y \mapsto \mathrm{True}\}$ satisfies every $D \in \Gamma$, every $(a \vee y)$ (via $y = \mathrm{True}$), and every $(D \vee \bar{y})$ (via $\alpha \models D$), so $\Gamma^{*y}$ is satisfiable; conversely any satisfying assignment of $\Gamma^{*y}$ satisfies $\Gamma \subseteq \Gamma^{*y}$. Thus $\Gamma \mapsto \Gamma^{*y}$ is a parameter-free linear-time equisatisfiable translation, and Theorem 1 gives an $O(n^3)$ strict s-linear p-simulation on $\Gamma^{*y}$. The separation and weak-automatability consequences follow immediately from restriction closure of tree-like/regular resolution and Pitassi–Santhanam (2010, Prop. 2.7) combined with Atserias–Müller (2020). $\square$

---

## 5. Worked Example of the Dual-Literal Pivot Pump

Consider the adversarial formula $\Gamma = \bigl\{\{1, 2\},\; \{\bar{1}, 3\},\; \{\bar{1}, 4\},\; \{\bar{2}, 3\},\; \{\bar{2}, 4\},\; \{\bar{3}, \bar{4}\}\bigr\}$ and target $M_0 = \{1, 2, 3, 4\} \supseteq \{1, 2\}$ (where every clause containing $3$ or $4$ clashes with $\bar{1}$ or $\bar{2}$!). Lemma 3 peels $M_0$ in the reverse order: first $1, 2$ via $\{1, 2\}$ (which avoids $\{\bar{1},\bar{2},\bar{3},\bar{4}\}$), leaving $\{3, 4\}$, then $4$ via $\{\bar{2}, 4\}$ and $3$ via $\{\bar{1}, 3\}$ (both avoiding $\{\bar{3}, \bar{4}\}$). Building in forward order $(3, \{\bar{1}, 3\}), (4, \{\bar{2}, 4\}), (1, \{1, 2\}), (2, \{1, 2\})$ from $\{y\}$ gives the pure-input linear sequence:
$$\{y\} \xrightarrow{\{\bar{1},3,\bar{y}\}} \{\bar{1}, 3\} \xrightarrow{\{1,y\}} \{3, y\} \xrightarrow{\{\bar{2},4,\bar{y}\}} \{\bar{2}, 3, 4\} \xrightarrow{\{2,y\}} \{3, 4, y\} \xrightarrow{\{1,2,\bar{y}\}} \{1, 2, 3, 4\} = M_0.$$
(And if a further literal $5$ with a unit-or-contained clause $D_5 \subseteq \{1,2,3,4,5\}$ were needed, Subcase 2B drops $a_{\mathrm{drop}} = 1 \in \{1,2\}$ to keep $\{2,3,4,y\}$, adds $D_5$, bounces off $c_{\mathrm{keep}} = 2$ via $\{\bar{2}, y\} \to \{1, 2, \bar{y}\} \to \{\bar{1}, y\}$, and closes with $\{1, 2, \bar{y}\}$.)

---

## 6. Scope Remarks & Open Neighbors

- This completely resolves Buss & Johannsen (2016/2017, §2, p. 7, immediately following Proposition 10) in the affirmative, matching Proposition 10's exact $O(n^3)$ inference exponent for strict s-linear resolution.
- Whether *plain* s-linear resolution (without the $\Gamma^{*y}$ translation) p-simulates linear resolution or general resolution — equivalently, by Corollary 1, whether s-linear resolution is closed under restrictions — remains open.
