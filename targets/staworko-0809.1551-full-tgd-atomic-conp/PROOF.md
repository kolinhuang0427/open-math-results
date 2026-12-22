# Consistent Query Answering for Atomic Ground Queries under Full TGDs Only is $\mathrm{coNP}$-Complete

**Target:** `targets/staworko-0809.1551-full-tgd-atomic-conp`
**Primary source:** S. Staworko and J. Chomicki, *Consistent Query Answers in the Presence of Universal Constraints*, `arXiv:0809.1551v2` (2009-02-19; v1 2008-09-09), Section 5.3 (`\subsection{Negative results}`, `paper.tex` L1190); published in *Information Systems* **35**(1):1–22 (2010), `doi:10.1016/j.is.2009.03.004`.

---

## 1. Main Theorem

**Theorem 1.** *There exist a fixed relational schema $\mathcal{S}$ (eight relations, maximum arity $4$, all attributes over the uninterpreted constant domain $D$), a fixed finite set $F$ of five safe, single-head, positive, constant-free, built-in-free full tuple-generating dependencies (full TGDs), and a fixed positive atomic ground query $Q = \mathit{Ans}(0)$ such that the data complexity of consistent query answering for $Q$ with respect to $F$ (under symmetric-difference repairs, Definition 4, Section 2.3 of `[1]`) is $\mathrm{coNP}$-complete.*

Specifically, deciding on input a finite database instance $I$ over $\mathcal{S}$ whether $I \models_F Q$ (i.e., whether $I' \models Q$ for every $\leq_I$-minimal consistent instance $I'$, where $I_1 \leq_I I_2 \iff \Delta(I, I_1) \subseteq \Delta(I, I_2)$ and $\Delta(I, I') = (I \setminus I') \cup (I' \setminus I)$) is $\mathrm{coNP}$-complete.

*Remark (comparison with `0809.1551v2` L1187–1190 and prior literature).*
- In `0809.1551v2` L1190, Staworko and Chomicki prove $\mathrm{coNP}$-completeness for a quantifier-free ground query $Q = r \lor d$ and two full cyclic TGDs (with built-in $\neq$ and constant $0$), and leave open: *"The complexity of computing consistent answers to **atomic** ground queries in the presence of full TGDs only remains an open question."* Theorem 1 resolves this question completely: the problem is $\mathrm{coNP}$-complete for a fixed positive atomic ground query (a single fact, no quantifiers and no Boolean connectives, per `0809.1551v2` L286–288, L400) and a fixed set of full TGDs only (no denial constraints, no functional dependencies).
- Every rule in $F$ satisfies the strictest syntactic definition of full TGDs: single atom in the head ($m=1$, `0809.1551v2` L318), positive conjunction of relational atoms in the body ($n \ge 1$), no existential quantifiers, no negation, no built-in predicates ($\varphi \equiv \mathbf{true}$), no constants, and strict safety (every head variable occurs in the body).
- If the built-in inequality predicate $\neq$ and the constant $0$ are permitted in $F$ (as in `0809.1551v2` L258, L280, L304, L1180), the construction simplifies immediately to five relations and four single-head full TGDs (Section 6).
- *Scope note on `CFK12`/`CFK15` Theorem 5.5:* ten Cate, Fontaine, and Kolaitis `[3]` (*ICDT 2012*, `doi:10.1145/2274576.2274580`, OA PDF `CateFK12.pdf` p. 29; *Theory Comput. Syst.* **57**(4):843–891, 2015, `doi:10.1007/s00224-014-9586-0`) prove in Theorem 5.5 that there is a single **acyclic** GAV tgd $\tau : \forall x,u,u'\,(P(x,u) \land P(x,u') \to E(u,u'))$ and a **5-atom existentially quantified BCQ**
  $$q = \exists x_1,x_2,x_3,u_1,u_2,u_3\,\bigl(R(x_1,x_2,x_3) \land P(x_1,u_1) \land P(x_2,u_2) \land P(x_3,u_3) \land S(u_1,u_2,u_3)\bigr)$$
  whose subset- and $\oplus$-consistent query answering problems are $\mathrm{coNP}$-complete (reduction from the complement of `POSITIVE 1-IN-3-SAT`). This does not subsume `[1]` L1190: $q$ is not an atomic ground query, and by `[1]` Theorem 3 (*Inf. Syst.* 2010) CQA for every atomic ground query w.r.t. any set of acyclic full TGDs (in particular $\{\tau\}$) lies in $\mathrm{PTIME}$. Thus existential quantification in $q$ is necessary in `[3]` Theorem 5.5, while cyclicity in $F$ is necessary for atomic ground queries. Theorem 1 below establishes $\mathrm{coNP}$-completeness specifically for a positive *atomic ground* query under constant-free, built-in-free full TGDs (with a self-contained proof directly from `[1]` Definition 4, Section 2.3).

---

## 2. Preliminaries and Repair Characterization

Let $F$ be a finite set of safe, positive, constant-free, built-in-free, single-head full TGDs (equivalently, positive Datalog rules without extensional/intensional distinction). For any finite instance $J$, let $T_F^*(J)$ denote the least fixpoint of the immediate consequence operator $T_F$ containing $J$, i.e., the unique $\subseteq$-minimal superset of $J$ satisfying $F$. Because every rule is safe and constant-free, $T_F^*(J)$ uses only constants occurring in $J$, is finite, and for fixed $F$ is computable in time polynomial in $|J|$.

We state and prove the specialization of Lemma 1 (Section 4.1 of `[1]`, `0809.1551v2` L624–633) to full TGDs only, keeping this proof fully self-contained.

**Lemma 1 (Repair characterization for full TGDs).** *Let $F$ be a finite set of safe, positive, constant-free, built-in-free, single-head full TGDs, and let $I, I'$ be finite instances over $\mathcal{S}$. Then $I' \in \mathrm{Repairs}(I, F)$ if and only if:*
1. $T_F^*(I' \cap I) = I'$, *and*
2. *for every fact $p \in I \setminus I'$, $T_F^*(I' \cup \{p\}) \setminus (I \cup I') \neq \emptyset$.*

*Proof.*
First note that for any finite instance $J$, $J \models F$ iff $T_F^*(J) = J$, and $T_F^*$ is monotone and idempotent.

($\Rightarrow$) Assume $I' \in \mathrm{Repairs}(I, F)$. Then $I' \models F$. Let $K = T_F^*(I' \cap I)$. Since $I' \cap I \subseteq I'$ and $I' \models F$, monotonicity gives $K \subseteq I'$. Hence $K \setminus I \subseteq I' \setminus I$ and $I \setminus K = I \setminus (I' \cap I) = I \setminus I'$, so $\Delta(I, K) \subseteq \Delta(I, I')$, i.e., $K \leq_I I'$. Since $K \models F$ and $I'$ is $\leq_I$-minimal, $K = I'$, proving (1).

For (2), take any $p \in I \setminus I'$ and set $J' = T_F^*(I' \cup \{p\})$. Clearly $J' \models F$ and $I' \cup \{p\} \subseteq J'$, so $I \setminus J' \subseteq (I \setminus I') \setminus \{p\} \subsetneq I \setminus I'$. If $J' \setminus (I \cup I') = \emptyset$, then $J' \setminus I \subseteq I' \setminus I$, giving $\Delta(I, J') \subsetneq \Delta(I, I')$ and contradicting $\leq_I$-minimality of $I'$. Thus $J' \setminus (I \cup I') \neq \emptyset$.

($\Leftarrow$) Assume (1) and (2). By (1) and idempotence of $T_F^*$, $I' \models F$. Suppose for contradiction that there exists a finite instance $J \models F$ with $J <_I I'$, i.e., $\Delta(I, J) \subsetneq \Delta(I, I')$. Then $J \setminus I \subseteq I' \setminus I$ and $I \setminus J \subseteq I \setminus I'$. The second inclusion implies $I' \cap I \subseteq J$. Since $J \models F$, monotonicity and (1) give $I' = T_F^*(I' \cap I) \subseteq J$. In particular, $I' \setminus I \subseteq J \setminus I$, so $J \setminus I = I' \setminus I$. Therefore strictness of $\Delta(I, J) \subsetneq \Delta(I, I')$ forces $I \setminus J \subsetneq I \setminus I'$, so there exists $p \in (I \setminus I') \cap J$. Then $I' \cup \{p\} \subseteq J$ and $J \models F$, so $T_F^*(I' \cup \{p\}) \subseteq J$. Hence $T_F^*(I' \cup \{p\}) \setminus I \subseteq J \setminus I = I' \setminus I$, which means $T_F^*(I' \cup \{p\}) \setminus (I \cup I') = \emptyset$, contradicting (2). $\square$

---

## 3. Schema, Full TGDs, and Query

Fix the schema
$$\mathcal{S} = \{ R(A,B,C,D),\; \mathit{Check}(C,D,A,B),\; \mathit{Neq}(A,B),\; T(C,D),\; P(C),\; K(A),\; D(A),\; \mathit{Ans}(A) \},$$
with all attributes typed over the uninterpreted constant domain $D$ (so $0, 1, 2, \dots \in D$ are distinct uninterpreted constants).

Fix the set $F = \{\tau_1, \tau_2, \tau_3, \tau_4, \tau_5\}$ of five safe, positive, constant-free, built-in-free, single-head full TGDs (all variables implicitly universally quantified):
$$\begin{aligned}
\tau_1:\quad & R(x, y_1, z_1, z_2) \land R(x, y_2, z'_1, z'_2) \land \mathit{Neq}(y_1, y_2) \land K(w) \;\longrightarrow\; D(w), \\
\tau_2:\quad & R(x_1, y_1, z_1, z_2) \land R(x_2, y_2, z_1, z_2) \land P(z_1) \land \mathit{Neq}(y_1, y_2) \;\longrightarrow\; P(z_2), \\
\tau_3:\quad & D(w) \;\longrightarrow\; \mathit{Ans}(w), \\
\tau_4:\quad & \mathit{Ans}(w) \land K(w) \land T(z_1, z_2) \land P(z_1) \;\longrightarrow\; P(z_2), \\
\tau_5:\quad & \mathit{Check}(z_1, z_2, y_1, y_2) \land \mathit{Neq}(y_1, y_2) \land P(z_1) \;\longrightarrow\; P(z_2).
\end{aligned}$$

*Safety and syntactic check:* Each rule has exactly one positive atom in its head, a nonempty conjunction of positive atoms in its body, no built-in predicates, no constants, no existential quantifiers, and every head variable appears in its body ($w$ in $\tau_1, \tau_3$; $z_2$ in $\tau_2, \tau_4, \tau_5$).

Fix the positive atomic ground query
$$Q = \mathit{Ans}(0).$$

*(Here $0 \in D$ is a fixed constant; no constant from the input graph appears in $\mathcal{S}$, $F$, or $Q$.)*

---

## 4. $\mathrm{coNP}$-Membership

For any fixed finite set $F$ of full TGDs and fixed closed query $Q$, membership of CQA in $\mathrm{coNP}$ follows immediately from Theorem 1 (Section 4.1 of `[1]`; *Inf. Syst.* 2010 Theorem 2: repair checking is in $\mathrm{PTIME}$). Directly from Lemma 1: $I \not\models_F Q$ iff there exists a subset $S \subseteq I$ such that $I' := T_F^*(S)$ satisfies $I' \not\models Q$, $I' \cap I = S$, and for every $p \in I \setminus I'$ we have $T_F^*(I' \cup \{p\}) \setminus (I \cup I') \neq \emptyset$. Since $T_F^*$ runs in time polynomial in $|I|$ for fixed $F$, verifying a guessed $S \subseteq I$ takes polynomial time. Thus the complement problem is in $\mathrm{NP}$, so CQA is in $\mathrm{coNP}$. $\square$

---

## 5. $\mathrm{coNP}$-Hardness (Reduction from $\overline{\mathrm{3COL}}$)

We reduce the complement of `3COL` restricted to simple undirected graphs $G = (V, E)$ with $V = \{v_1, \dots, v_n\}$, $E = \{e_1, \dots, e_m\}$, $m \ge 1$, and no isolated vertices (every vertex is incident to at least one edge; this restricted problem remains $\mathrm{NP}$-complete, as in `0809.1551v2` L1117, since deleting isolated vertices does not change 3-colorability and graphs with $m=0$ are trivially 3-colorable).

Let $\Pi = ((a_1, b_1), \dots, (a_6, b_6)) = ((1,2),(2,1),(1,3),(3,1),(2,3),(3,2))$ be the six ordered pairs of distinct colors in $\{1,2,3\}$. Using distinct constants $0, 1, \dots, \max(n, m+7) \in D$, define the database instance $I_G$ consisting of the following facts:
- *Color-assignment facts* ($6m$ facts): for each edge $e_j = \{v_{i_1}, v_{i_2}\}$ ($1 \le j \le m$), each endpoint $i \in \{i_1, i_2\}$, and each color $k \in \{1, 2, 3\}$,
  $$p_{i,j}^k := R(i, k, 6+j-1, 6+j).$$
- *Inequality table* ($6$ facts): $\mathit{Neq}(a_s, b_s)$ for $s \in \{1, \dots, 6\}$.
- *Inequality-check chain* ($6$ facts): $\mathit{Check}(s-1, s, a_s, b_s)$ for $s \in \{1, \dots, 6\}$.
- *Seed, key, trigger, and query facts* ($4$ facts):
  $$P(0),\qquad K(0),\qquad t := T(m+6, m+7),\qquad a := \mathit{Ans}(0).$$

Clearly $|I_G| = 6m + 16$, so $I_G$ is constructed in polynomial (indeed linear) time and logspace from $G$.

Write $M \subseteq I_G$ for the $15$ non-$R$, non-$a$ facts:
$$M := \{\mathit{Neq}(a_s, b_s) \mid 1 \le s \le 6\} \cup \{\mathit{Check}(s-1, s, a_s, b_s) \mid 1 \le s \le 6\} \cup \{P(0), K(0), t\},$$
and write $q_\ell := P(\ell)$ for $\ell \in \{0, \dots, m+7\}$, and $d := D(0)$. Note that:
- $I_G = M \cup \{p_{i,j}^k \mid v_i \in e_j,\; 1 \le k \le 3\} \cup \{a\}$.
- Neither $d$, nor $q_1, \dots, q_{m+7}$ belongs to $I_G$.
- The only $K$-fact in $I_G$ is $K(0)$, and no rule in $F$ has $K$ in its head; hence in any $J \subseteq T_F^*(I_G)$, $K^J \subseteq \{0\}$. Similarly, $R^J \subseteq R^{I_G}$, $\mathit{Neq}^J \subseteq \mathit{Neq}^{I_G}$, $\mathit{Check}^J \subseteq \mathit{Check}^{I_G}$, $T^J \subseteq \{(m+6, m+7)\}$, $D^J \subseteq \{0\}$, and $\mathit{Ans}^J \subseteq \{0\}$. *(Notation note: the symbol $D$ is used in three standard, context-distinguished roles — the uninterpreted constant domain $D$, the attribute name $D$ in $R(A,B,C,D)$ / $\mathit{Check}(C,D,A,B)$ / $T(C,D)$, and the unary relation symbol $D(A)$.)*
- The only facts that can derive $P$-atoms are:
  - $\tau_5$, which derives only $q_s$ ($1 \le s \le 6$) from $q_{s-1}$, $\mathit{Check}(s-1, s, a_s, b_s)$, and $\mathit{Neq}(a_s, b_s)$;
  - $\tau_2$, which derives only $q_{6+j}$ ($1 \le j \le m$) from $q_{6+j-1}$, two facts $p_{i_1, j}^{k_1}, p_{i_2, j}^{k_2}$, and $\mathit{Neq}(k_1, k_2)$;
  - $\tau_4$, which derives only $q_{m+7}$ from $a$, $K(0)$, $t$, and $q_{m+6}$.

**Claim.** $G \in \mathrm{3COL} \iff I_G \not\models_F Q$ (i.e., there exists $I' \in \mathrm{Repairs}(I_G, F)$ with $a \notin I'$).

*Proof of Claim.*

**($\Rightarrow$) Completeness.** Suppose $f : \{1, \dots, n\} \to \{1, 2, 3\}$ is a legal 3-coloring of $G$ (so $f(i_1) \neq f(i_2)$ for every edge $e_j = \{v_{i_1}, v_{i_2}\}$). Define
$$S := M \cup \{p_{i,j}^{f(i)} \mid v_i \in e_j,\; 1 \le j \le m\} \subseteq I_G,$$
and let
$$I' := S \cup \{q_1, \dots, q_{m+6}\}.$$
We verify conditions (1) and (2) of Lemma 1 and $a \notin I'$.

- *Check $T_F^*(S) = I'$:*
  - First, $I' \subseteq T_F^*(S)$: starting from $q_0 = P(0) \in S$, applying $\tau_5$ successively for $s = 1, \dots, 6$ derives $q_1, \dots, q_6$ (since $\mathit{Check}(s-1,s,a_s,b_s), \mathit{Neq}(a_s,b_s) \in M \subseteq S$). Then, for each $j = 1, \dots, m$, writing $e_j = \{v_{i_1}, v_{i_2}\}$, we have $p_{i_1,j}^{f(i_1)}, p_{i_2,j}^{f(i_2)} \in S$ and $\mathit{Neq}(f(i_1), f(i_2)) \in M \subseteq S$ (because $f$ is legal, so $(f(i_1), f(i_2)) \in \Pi$); thus applying $\tau_2$ successively derives $q_7, \dots, q_{m+6}$.
  - Second, $I' \models F$ (so $T_F^*(S) \subseteq I'$):
    - $\tau_1$: for any $p_{i, j_1}^{k_1}, p_{i, j_2}^{k_2} \in I'$ sharing the first coordinate $i$, we have $k_1 = f(i) = k_2$, and $\mathit{Neq}(f(i), f(i)) \notin I'$. So $\tau_1$ does not fire.
    - $\tau_2$: any firing matches $(z_1, z_2) = (6+j-1, 6+j)$ for some $1 \le j \le m$, whose head $q_{6+j}$ is already in $I'$.
    - $\tau_3$: $D^{I'} = \emptyset$, so $\tau_3$ does not fire.
    - $\tau_4$: $\mathit{Ans}^{I'} = \emptyset$, so $\tau_4$ does not fire.
    - $\tau_5$: any firing matches $(z_1, z_2) = (s-1, s)$ for some $1 \le s \le 6$, whose head $q_s$ is already in $I'$.
  - Therefore $T_F^*(S) = I'$. Since $S \subseteq I_G$ and $I' \setminus S = \{q_1, \dots, q_{m+6}\}$ is disjoint from $I_G$, we have $I' \cap I_G = S$, so $T_F^*(I' \cap I_G) = I'$. Also $a \notin I'$.

- *Check condition (2) of Lemma 1:* Notice $I_G \setminus I' = \{a\} \cup \{p_{i,j}^{k'} \mid v_i \in e_j,\; k' \in \{1,2,3\} \setminus \{f(i)\}\}$.
  - For $p = a$: $I' \cup \{a\}$ contains $a = \mathit{Ans}(0)$, $K(0)$, $t = T(m+6, m+7)$, and $q_{m+6} = P(m+6)$, so $\tau_4$ derives $q_{m+7} = P(m+7) \in T_F^*(I' \cup \{a\})$. Since $q_{m+7} \notin I_G \cup I'$, condition (2) holds for $p = a$.
  - For $p = p_{i,j}^{k'}$ with $k' \neq f(i)$: $I' \cup \{p\}$ contains $p_{i,j}^{k'}$, $p_{i,j}^{f(i)}$, $\mathit{Neq}(k', f(i)) \in M$ (as $k' \neq f(i)$), and $K(0) \in M$, so $\tau_1$ derives $d = D(0) \in T_F^*(I' \cup \{p\})$. Since $d \notin I_G \cup I'$, condition (2) holds for $p = p_{i,j}^{k'}$.

By Lemma 1, $I' \in \mathrm{Repairs}(I_G, F)$ and $I' \not\models Q$, hence $I_G \not\models_F Q$.

**($\Leftarrow$) Soundness.** Suppose $I' \in \mathrm{Repairs}(I_G, F)$ satisfies $I' \not\models Q$, i.e., $a \notin I'$. By Lemma 1, $I' = T_F^*(I' \cap I_G) \subseteq T_F^*(I_G)$ and $T_F^*(I' \cup \{a\}) \setminus (I_G \cup I') \neq \emptyset$.

1. *Absence of $d$:* Since $a = \mathit{Ans}(0) \notin I'$ and $I'$ is closed under $\tau_3$ ($D(w) \to \mathit{Ans}(w)$), we must have $d = D(0) \notin I'$.
2. *Triggering $\tau_4$ forces $K(0), t, q_{m+6} \in I'$:* Consider the closure $J' = T_F^*(I' \cup \{a\})$. Note that $\mathit{Ans}$ appears in the body of *only* $\tau_4$ among all rules in $F$, and $I'$ is already closed under $\tau_1, \tau_2, \tau_3, \tau_5$. Moreover, since $I' \subseteq T_F^*(I_G)$, the only possible $K$-fact in $I'$ is $K(0)$ and the only possible $T$-fact in $I'$ is $t = T(m+6, m+7)$, so the only possible head produced by a first application of $\tau_4$ to $I' \cup \{a\}$ is $q_{m+7} = P(m+7)$. If $\tau_4$ produces no new fact outside $I'$ (in particular, if any of $K(0)$, $t$, or $q_{m+6}$ is absent from $I'$, or if $q_{m+7} \in I'$), then $I' \cup \{a\}$ is already closed under all five rules, giving $J' = I' \cup \{a\} \subseteq I_G \cup I'$ and contradicting Lemma 1(2). Hence
   $$K(0) \in I',\qquad t \in I',\qquad q_{m+6} \in I',\qquad q_{m+7} \notin I'.$$
3. *Backwards induction along the $P$-chain:* Because $I' = T_F^*(I' \cap I_G)$, every fact in $I'$ either lies in $I_G$ or is derived by one of $\tau_1, \dots, \tau_5$ from previously derived facts in $I'$. Since $a \notin I'$, $\tau_4$ never fires in this derivation. Among $q_0, \dots, q_{m+6}$, only $q_0$ belongs to $I_G$; every $q_\ell$ with $1 \le \ell \le 6$ can be derived only by $\tau_5$ (requiring $q_{\ell-1}$, $\mathit{Check}(\ell-1, \ell, a_\ell, b_\ell)$, and $\mathit{Neq}(a_\ell, b_\ell)$ in $I'$); and every $q_{6+j}$ with $1 \le j \le m$ can be derived only by $\tau_2$ (requiring $q_{6+j-1}$, two facts $p_{i_1, j}^{k_1}, p_{i_2, j}^{k_2}$, and $\mathit{Neq}(k_1, k_2)$ in $I'$). By descending induction from $\ell = m+6$ down to $\ell = 0$:
   - $q_0, q_1, \dots, q_{m+6} \in I'$;
   - for every $s \in \{1, \dots, 6\}$, $\mathit{Neq}(a_s, b_s) \in I'$ (so $\mathit{Neq}^{I'} = \Pi$ contains all six ordered pairs of distinct colors in $\{1,2,3\}$);
   - for every edge $e_j$ ($1 \le j \le m$), there exist $p_{i_1, j}^{k_1}, p_{i_2, j}^{k_2} \in I'$ with $\mathit{Neq}(k_1, k_2) \in I'$, hence $k_1 \neq k_2$.
4. *Extracting a legal 3-coloring:* Suppose some vertex $v_i \in V$ had two distinct colors $k_1 \neq k_2$ in $I'$, i.e., $p_{i, j_1}^{k_1}, p_{i, j_2}^{k_2} \in I'$ for some (possibly equal) $j_1, j_2$. Since $(k_1, k_2) \in \Pi = \mathit{Neq}^{I'}$ and $K(0) \in I'$, rule $\tau_1$ would derive $d = D(0) \in I'$, contradicting step 1.
   - Hence each vertex $v_i \in V$ has at most one color $k \in \{1,2,3\}$ appearing in any fact $p_{i,j}^k \in I'$.
   - For each edge $e_j$ ($1 \le j \le m$), the two facts $p_{i_1,j}^{k_1}, p_{i_2,j}^{k_2} \in I'$ from step 3 have $k_1 \neq k_2$, which by uniqueness of vertex color forces $i_1 \neq i_2$; thus $\{v_{i_1}, v_{i_2}\} = e_j$, both endpoints receive colors in $I'$, and those colors are distinct ($k_1 \neq k_2$).
   - Since $G$ has no isolated vertices, every vertex $v_i \in V$ appears in at least one edge $e_j$, so $v_i$ receives exactly one color $f(i) \in \{1,2,3\}$ such that $p_{i,j}^{f(i)} \in I'$ for some $j$.
   Therefore $f$ is a well-defined legal 3-coloring of $G$, so $G \in \mathrm{3COL}$. $\square$

Combining Sections 4 and 5, consistent query answering for $Q = \mathit{Ans}(0)$ with respect to $F$ is $\mathrm{coNP}$-complete in data complexity. $\square$

---

## 6. Simplified 4-Rule Variant (with $\neq$ and Constant $0$)

When built-in $\neq$ and constant $0$ are allowed in full TGDs (matching the exact convention of `0809.1551v2` L258, L280, L304, L1180), the predicates $\mathit{Neq}$, $\mathit{Check}$, and $K$ can be dropped, giving five relations $\mathcal{S}' = \{R(A,B,C,D), T(C,D), P(C), D(A), \mathit{Ans}(A)\}$ and four single-head full TGDs:
$$\begin{aligned}
\tau'_1:\quad & R(x, y_1, z_1, z_2) \land R(x, y_2, z'_1, z'_2) \land y_1 \neq y_2 \;\longrightarrow\; D(0), \\
\tau'_2:\quad & R(x_1, y_1, z_1, z_2) \land R(x_2, y_2, z_1, z_2) \land P(z_1) \land y_1 \neq y_2 \;\longrightarrow\; P(z_2), \\
\tau'_3:\quad & D(0) \;\longrightarrow\; \mathit{Ans}(0), \\
\tau'_4:\quad & \mathit{Ans}(0) \land T(z_1, z_2) \land P(z_1) \;\longrightarrow\; P(z_2),
\end{aligned}$$
with $I'_G = \{R(i, k, j-1, j) \mid v_i \in e_j,\; k \in \{1,2,3\}\} \cup \{P(0), T(m, m+1), \mathit{Ans}(0)\}$ (size $6m+3$) and $Q = \mathit{Ans}(0)$. The proof is identical (steps 1–4 with $\mathit{Neq}^{I'} = \Pi$ replaced by built-in $y_1 \neq y_2$, and $K(0)$ omitted). The main Theorem 1 uses the strictly stronger 5-rule constant-free, built-in-free formulation so that it holds under every standard definition of full TGDs.

---

## 7. Exact Verification (`verify.py`)

`targets/staworko-0809.1551-full-tgd-atomic-conp/verify.py` (pure Python stdlib, zero floating point, self-AST-audited) checks:
1. `suite_0_ast_audit`: confirms zero forbidden constructs (`float`, `complex`, `/`, `//`, `**`, `%`, `Decimal`, `Fraction`, `eval`, `exec`, `math`, etc.).
2. `suite_1_rule_syntax_and_safety`: symbolically verifies that $F$ has 5 safe, positive, single-head, constant-free, built-in-free full TGDs over 8 fixed relations (max arity 4), $Q = \mathit{Ans}(0)$ is positive atomic ground, and $|I_G| = 6m + 16$.
3. `suite_2_full_poset_and_repair_checks`:
   - Cross-checks the optimized closure `close_tf_5` against a generic symbolic evaluator `close_tf_symbolic` interpreting `RULES_5` directly across 200 deterministic subsets of $K_2, P_3, K_3, K_4$ (including subsets firing all five rules $\tau_1$–$\tau_5$).
   - On the 4-rule variant: **unpruned exhaustive enumeration of all $2^{|I'_G|}$ subsets** for $K_2$ ($2^9 = 512$) and $P_3$ ($2^{15} = 32{,}768$), checking `[1]` Definition 4 directly against all consistent instances, cross-checking Lemma 1 on every subset, and confirming exact correspondence with `3COL`.
   - On the main 5-rule variant: direct poset minimality check of the canonical witness repair over all $2^{|\Delta(I_G, I')|}$ instances $J \leq_{I_G} I'$ for $K_2$ ($2^{12} = 4{,}096$) and $P_3$ ($2^{17} = 131{,}072$); exact programmatic ablation proof that removing any single fact in $M$ prevents $\tau_4$ from deriving $q_{m+7}$; direct `close_tf_5` enumeration over all $2^{10} = 1{,}024$ subsets of $R \cup \{P(0), K(0), T, \mathit{Ans}(0)\}$ on $K_2$ (with $\mathit{Neq}, \mathit{Check}$ fixed by the must-in check), confirming the exact $6$ repairs omitting $\mathit{Ans}(0)$; direct `close_tf_5` check over all $3^4 = 81$ total colorings of $K_4$ (confirming none derive $P(12)$ or $D(0)$, which by monotonicity of $T_F^*$ rules out all $22^4 = 234{,}256$ conflict-free $R$-subsets); and exact full repair search confirming `has_repair_wo_Ans == (G in 3COL)` for $K_2, P_3, K_3, C_4, C_5, K_4 - e, K_4$, and $W_6$ (odd wheel, 4-chromatic, 6 vertices, 10 edges).
4. `suite_3_ablations_and_necessity`: verifies canonical witness sizes $|I' \setminus I_G| = m + 6$ and $|I_G \setminus I'| = 4m + 1$ (on $K_3$, $C_5$, and the Petersen graph), confirms that deleting rule $\tau_3$ ($D(w) \to \mathit{Ans}(w)$) breaks soundness (yielding an explicit repair of $I_{K_4}$ omitting $\mathit{Ans}(0)$), and confirms that deleting $\mathit{Check}$ with a proper symmetric subset of $\mathit{Neq}$ still excludes $K_4$ ($\mathit{Check}$ is a proof-simplification gadget ensuring $\mathit{Neq}^{I'} = \Pi$ directly).
5. `suite_4_certificate_and_edge_cases`: tests the $\mathrm{coNP}$ certificate verifier (accepting valid witnesses, rejecting non-closed, over-inserted, non-minimal, and $\mathit{Ans}(0)$-containing subsets) plus the $m=1$ boundary and $m=0$ trivial empty-instance mapping.

---

## 8. References

- `[1]` S. Staworko and J. Chomicki, *Consistent query answers in the presence of universal constraints*, `arXiv:0809.1551v2` (2009); *Information Systems* **35**(1):1–22, 2010 (`doi:10.1016/j.is.2009.03.004`).
- `[2]` M. Arenas, L. Bertossi, and J. Chomicki, *Consistent query answers in inconsistent databases*, *Proc. PODS '99*, pp. 68–79, 1999 (`doi:10.1145/303976.303983`).
- `[3]` B. ten Cate, G. Fontaine, and P. G. Kolaitis, *On the data complexity of consistent query answering*, *Proc. 15th ICDT*, pp. 22–33, 2012 (`doi:10.1145/2274576.2274580`); *Theory of Computing Systems* **57**(4):843–891, 2015 (online Nov. 2014; `doi:10.1007/s00224-014-9586-0`).
- `[4]` S. Arming, R. Pichler, and E. Sallinger, *Complexity of Repair Checking and Consistent Query Answering*, *Proc. ICDT 2016*, *LIPIcs* **48**:21:1–21:18, 2016 (`doi:10.4230/LIPIcs.ICDT.2016.21`).
- `[5]` J. Chomicki and J. Marcinkowski, *Minimal-change integrity maintenance using tuple deletions*, *Information and Computation* **197**(1–2):90–121, 2005 (`doi:10.1016/j.ic.2004.04.007`).
