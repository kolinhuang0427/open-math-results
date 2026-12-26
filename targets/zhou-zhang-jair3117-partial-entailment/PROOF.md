# Proof: Exact Complexity of $\mathrm{WPE}(\Gamma, P, Q)$ and $\mathrm{PE}(\Gamma, P, Q)$

We prove both halves of the conjecture in Zhou and Zhang (*JAIR* **40**, 2011, Section 3.2, p. 42, `doi:10.1613/jair.3117`, `arXiv:1401.3864`):

- **Theorem 1.** $\mathrm{WPE}(\Gamma, P, Q)$ is $\Delta_3^P[O(\log n)]$-complete.
- **Theorem 2.** $\mathrm{PE}(\Gamma, P, Q)$ is $\Pi_3^P$-complete.

Here $n$ denotes the encoding length of the input $(\Gamma, P, Q)$, where $\Gamma$ is a finite set of propositional formulas and $P, Q$ are propositional formulas over a finite set of atoms $\mathrm{Atom}$ with constants $\{\top, \bot\}$ and connectives $\neg, \to$ (treating $\wedge, \vee, \leftrightarrow$ as standard abbreviations).

---

## 1. Preliminaries

For a literal $l$, write $-l$ for its complementary literal and $\mathrm{Atom}(l)$ for its underlying atom; for a literal set $\pi$, write $-\pi := \{-l : l \in \pi\}$ and $\mathrm{Atom}(\pi) := \{\mathrm{Atom}(l) : l \in \pi\}$. For a formula $F$ (resp. formula set $\Gamma$), write $\mathrm{Atom}(F)$ (resp. $\mathrm{Atom}(\Gamma)$) for the set of atoms occurring in $F$ (resp. $\Gamma$). An *assignment* over a finite set of atoms $S$ is a consistent literal set $\sigma$ with $\mathrm{Atom}(\sigma) = S$ (equivalently, a function $S \to \{\mathrm{false}, \mathrm{true}\}$). A *model* of a formula or set of formulas is an assignment over $\mathrm{Atom}$ satisfying it. We identify a consistent literal set $\pi$ with the conjunction of its elements (taking $\emptyset$ as $\top$).

Recall from Zhou and Zhang (2011, Definitions 2, 4, 5):

- $\pi \in \mathrm{PI}(\Gamma, P)$ iff (1) $\Gamma \cup \pi$ is consistent, (2) $\Gamma \cup \pi \models P$, and (3) no strict subset $\pi' \subsetneq \pi$ satisfies (1) and (2). (Note: (1) implies $\pi$ is consistent, and for $\pi' \subsetneq \pi$, (1) holds automatically, so (3) is equivalent to $\Gamma \cup \pi' \not\models P$ for all $\pi' \subsetneq \pi$.)
- $P \succ^W_\Gamma Q$ iff $\mathrm{PI}(\Gamma, P) \neq \emptyset$ and $\forall \pi \in \mathrm{PI}(\Gamma, P),\; \exists \pi' \in \mathrm{PI}(\Gamma, Q),\; \pi \cap \pi' \neq \emptyset$.
- $P \succ_\Gamma Q$ iff $\mathrm{PI}(\Gamma, P) \neq \emptyset$ and $\forall \pi \in \mathrm{PI}(\Gamma, P),\; \exists \pi' \in \mathrm{PI}(\Gamma, Q),\; (\pi \cap \pi' \neq \emptyset \;\wedge\; \pi \cap (-\pi') = \emptyset)$.
- Write $L(\Gamma, F) := \bigcup_{\pi \in \mathrm{PI}(\Gamma, F)} \pi$ for the set of literals occurring in at least one prime implicant of $F$ with respect to $\Gamma$.
- For empty $\Gamma$, write $\mathrm{PI}(P) := \mathrm{PI}(\emptyset, P)$ and $L(P) := L(\emptyset, P)$.

**Lemma 1 (Basic properties of $\mathrm{PI}$).** Let $\Gamma$ be a finite set of formulas and $F$ a formula.
1. *(Extension to a prime implicant; Prop. 2 of Zhou & Zhang.)* If $\pi$ is a literal set with $\Gamma \cup \pi$ consistent and $\Gamma \cup \pi \models F$, then there exists $\pi' \subseteq \pi$ with $\pi' \in \mathrm{PI}(\Gamma, F)$.
2. *(Non-emptiness.)* $\mathrm{PI}(\Gamma, F) \neq \emptyset$ iff $\Gamma \cup \{F\}$ is consistent.
3. *(Relevance of atoms.)* If $\pi \in \mathrm{PI}(\Gamma, F)$, then $\mathrm{Atom}(\pi) \subseteq \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(F)$.
4. *(Complexity of prime implicant checking.)* Given $(\Gamma, F, \pi)$, deciding whether $\pi \in \mathrm{PI}(\Gamma, F)$ belongs to $\mathrm{DP} \subseteq P^{\mathrm{NP}}$ (and can be decided using at most $|\pi| + 2$ queries to an $\mathrm{NP}$ oracle).

*Proof.*
(1) Choose a subset $\pi' \subseteq \pi$ of minimum cardinality such that $\Gamma \cup \pi' \models F$ (such a subset exists because $\pi$ qualifies, and $\pi$ is finite since $\mathrm{Atom}$ is finite). Then $\Gamma \cup \pi' \subseteq \Gamma \cup \pi$ is consistent and no strict subset entails $F$ w.r.t. $\Gamma$, so $\pi' \in \mathrm{PI}(\Gamma, F)$.

(2) If $\pi \in \mathrm{PI}(\Gamma, F)$, any model of $\Gamma \cup \pi$ satisfies $\Gamma \cup \{F\}$. Conversely, if $M$ is a model of $\Gamma \cup \{F\}$, let $\pi$ be $M$ viewed as an assignment over $\mathrm{Atom}$; then $\Gamma \cup \pi$ is consistent and $\Gamma \cup \pi \models F$, so (1) yields $\pi' \in \mathrm{PI}(\Gamma, F)$.

(3) Suppose $l \in \pi$ with $x = \mathrm{Atom}(l) \notin \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(F)$. Let $M$ be any model of $\Gamma \cup (\pi \setminus \{l\})$. Modifying $M(x)$ so that $M \models l$ leaves the truth values of $\Gamma$, $F$, and $\pi \setminus \{l\}$ unchanged, so the modified assignment satisfies $\Gamma \cup \pi$ and hence $F$. Thus $\Gamma \cup (\pi \setminus \{l\}) \models F$, contradicting minimality of $\pi$.

(4) Check consistency of $\pi$ syntactically in polynomial time. Check (1) with one $\mathrm{SAT}$ query ($\Gamma \wedge \pi$ satisfiable), (2) with one $\mathrm{SAT}$ query ($\Gamma \wedge \pi \wedge \neg F$ satisfiable, accepting iff the answer is no), and (3) by checking for each $l \in \pi$ with one $\mathrm{SAT}$ query that $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ is satisfiable (by monotonicity of entailment, testing all $\pi \setminus \{l\}$ suffices to rule out every $\pi' \subsetneq \pi$). This uses $|\pi| + 2$ queries to $\mathrm{SAT}$, placing the problem in $P^{\mathrm{NP}}$. It also lies in $\mathrm{DP} = \{L_1 \cap L_2 : L_1 \in \mathrm{NP},\; L_2 \in \mathrm{coNP}\}$: let $L_1$ hold iff $\pi$ is syntactically consistent, $\Gamma \wedge \pi$ is satisfiable, and for every $l \in \pi$ the formula $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ is satisfiable (witnessed simultaneously by guessing $|\pi| + 1$ assignments—one model of $\Gamma \wedge \pi$ and one model of $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ for each $l \in \pi$—and checking all in polynomial time, so $L_1 \in \mathrm{NP}$); and let $L_2$ hold iff $\Gamma \wedge \pi \wedge \neg F$ is unsatisfiable (so $L_2 \in \mathrm{coNP}$). (This handles $\pi = \emptyset$ directly: $L_1$ checks $\Gamma$ is satisfiable via one assignment and the condition over $l \in \emptyset$ is vacuous, while $L_2$ checks $\Gamma \models F$.) $\square$

*Note on $|\Gamma| = 1$.* Replacing a finite set $\Gamma = \{\gamma_1, \dots, \gamma_r\}$ by the singleton $\{\bigwedge_{i=1}^r \gamma_i\}$ preserves the set of models of $\Gamma$, hence preserves $\mathrm{PI}(\Gamma, P)$, $\mathrm{PI}(\Gamma, Q)$, $\mathrm{WPE}$, and $\mathrm{PE}$. All constructions below also hold for a single background formula.

*Note on formulas in $\{\top, \bot, \neg, \to\}$.* Every formula written below using $\wedge, \vee, \leftrightarrow$ is converted directly using the standard abbreviations $A \vee B := \neg A \to B$, $A \wedge B := \neg(A \to \neg B)$, and $A \leftrightarrow B := (A \to B) \wedge (B \to A)$. For our reductions, to avoid exponential blowup from rewriting $A \leftrightarrow B$ with repeated occurrences of $A, B$, note that in our formulas $A$ and $B$ in $x \leftrightarrow x'$ are always single atoms, so the size expands by only a constant factor. Also note that adding extra atoms to the ambient finite set $\mathrm{Atom}$ does not affect $\mathrm{PI}(\Gamma, P)$ or $\mathrm{PI}(\Gamma, Q)$ by Lemma 1(3).

---

## 2. Theorem 1: $\mathrm{WPE}(\Gamma, P, Q)$ is $\Delta_3^P[O(\log n)]$-Complete

### 2.1 Membership in $\Delta_3^P[O(\log n)]$

We observe that $P \succ^W_\Gamma Q$ holds if and only if:
1. $\mathrm{PI}(\Gamma, P) \neq \emptyset$ (equivalently, $\Gamma \cup \{P\}$ is satisfiable), and
2. there does not exist $\pi \in \mathrm{PI}(\Gamma, P)$ such that $\pi \cap L(\Gamma, Q) = \emptyset$.

Indeed, $\pi \cap \pi' \neq \emptyset$ for some $\pi' \in \mathrm{PI}(\Gamma, Q)$ holds if and only if $\pi$ contains some literal belonging to $L(\Gamma, Q) = \bigcup_{\pi' \in \mathrm{PI}(\Gamma, Q)} \pi'$.

Let $V_Q := \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(Q)$, $V_P := \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(P)$, $\mathrm{Lit}_Q := V_Q \cup (-V_Q)$, and $k := |V_Q| \le n$, so $|\mathrm{Lit}_Q| = 2k$ and $c^* := |L(\Gamma, Q)| \in \{0, 1, \dots, 2k\}$. By Lemma 1(3), every $\pi' \in \mathrm{PI}(\Gamma, Q)$ satisfies $\mathrm{Atom}(\pi') \subseteq V_Q$ (hence $|\pi'| \le k$), and every $\pi \in \mathrm{PI}(\Gamma, P)$ satisfies $\mathrm{Atom}(\pi) \subseteq V_P$ (hence $|\pi| \le |V_P| \le n$).

Define three decision problems:
- $\mathcal{O}_0(\Gamma, P)$: is $\Gamma \cup \{P\}$ satisfiable? This is in $\mathrm{NP} \subseteq \Sigma_2^P$.
- $\mathcal{O}_1(\Gamma, Q, s)$: is $|L(\Gamma, Q)| \ge s$? For $s = 0$, answer yes; for $s > 2k$, reject immediately. Otherwise, nondeterministically guess $s$ distinct literals $l_1, \dots, l_s \in \mathrm{Lit}_Q$ and $s$ literal sets $\pi_1, \dots, \pi_s \subseteq \mathrm{Lit}_Q$ with $l_i \in \pi_i$ for each $i$, and verify using Lemma 1(4) (with at most $s(k+2)$ queries to an $\mathrm{NP}$ oracle) that $\pi_i \in \mathrm{PI}(\Gamma, Q)$ for all $i$. Thus $\mathcal{O}_1 \in \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^P$.
- $\mathcal{O}_2(\Gamma, P, Q, c)$: do there exist a subset $S \subseteq \mathrm{Lit}_Q$ of cardinality $|S| = c$, literal sets $(\pi_l)_{l \in S}$ with $\pi_l \subseteq \mathrm{Lit}_Q$ and $l \in \pi_l$, and a literal set $\pi \subseteq V_P \cup (-V_P)$ such that $\pi_l \in \mathrm{PI}(\Gamma, Q)$ for all $l \in S$, $\pi \in \mathrm{PI}(\Gamma, P)$, and $\pi \cap S = \emptyset$? If $c > 2k$, reject immediately; otherwise, checking the guessed certificates takes at most $c(k+2) + (|V_P|+2)$ queries to an $\mathrm{NP}$ oracle plus polynomial time to check distinctness, membership $l \in \pi_l$, and disjointness $\pi \cap S = \emptyset$. Thus $\mathcal{O}_2 \in \mathrm{NP}^{\mathrm{NP}} = \Sigma_2^P$.

Let $\mathcal{O} \in \Sigma_2^P$ be the tagged disjoint union of $\mathcal{O}_0, \mathcal{O}_1, \mathcal{O}_2$. A deterministic polynomial-time machine with oracle $\mathcal{O}$ decides $\mathrm{WPE}(\Gamma, P, Q)$ as follows:
1. Perform binary search over $\{0, 1, \dots, 2k\}$ using $\mathcal{O}_1(\Gamma, Q, s)$ to compute the exact integer $c^* = |L(\Gamma, Q)|$. This requires at most $\lceil \log_2(2k+1) \rceil$ adaptive queries.
2. Query $\mathcal{O}_0(\Gamma, P)$ and $\mathcal{O}_2(\Gamma, P, Q, c^*)$ (2 queries).
3. Accept if and only if $\mathcal{O}_0(\Gamma, P) = 1$ and $\mathcal{O}_2(\Gamma, P, Q, c^*) = 0$.

For correctness, note that in step 2 any valid $S \subseteq \mathrm{Lit}_Q$ witnessed by $(\pi_l)_{l \in S}$ satisfies $S \subseteq L(\Gamma, Q)$ and $|S| = c^* = |L(\Gamma, Q)|$, so necessarily $S = L(\Gamma, Q)$ (and $S = L(\Gamma, Q)$ is itself valid by taking one $\pi_l \in \mathrm{PI}(\Gamma, Q)$ containing $l$ for each $l \in L(\Gamma, Q)$). Hence $\mathcal{O}_2(\Gamma, P, Q, c^*) = 1$ iff there exists $\pi \in \mathrm{PI}(\Gamma, P)$ with $\pi \cap L(\Gamma, Q) = \emptyset$. (This remains valid when $k = 0$, where $c^* = 0$ and the only subset is $S = \emptyset$: if $\Gamma \cup \{P\}$ is satisfiable, any $\pi \in \mathrm{PI}(\Gamma, P)$ satisfies $\pi \cap \emptyset = \emptyset$, so $\mathcal{O}_2 = 1$ and the algorithm rejects, matching $\mathrm{WPE}$.) The total number of $\Sigma_2^P$ oracle queries is at most $\lceil \log_2(2k+1) \rceil + 2 \le \lceil \log_2(2n+1) \rceil + 2 = O(\log n)$. Therefore $\mathrm{WPE}(\Gamma, P, Q) \in \Delta_3^P[O(\log n)]$. (This also matches Proposition 14 of Zhou & Zhang, 2011, proved there via Gottlob's $\Sigma_2^P$-trees.)

### 2.2 Hardness: Intermediate Problem $\mathrm{IMP\text{-}2QBF}$

By a *$2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence*, we mean a triple $(X, Y, A)$ representing $\exists X \forall Y.\, A$, where $X$ and $Y$ are disjoint finite sets of atoms and $A$ is a propositional formula with $\mathrm{Atom}(A) \subseteq X \cup Y$. Define the decision problem $\mathrm{IMP\text{-}2QBF}$:
- **Instance:** A finite list of pairs $\langle (\Psi_1, \Theta_1), \dots, (\Psi_m, \Theta_m) \rangle$ ($m \ge 0$), where each $\Psi_j$ and $\Theta_j$ is a $2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence.
- **Question:** Does $\Psi_j \to \Theta_j$ hold (i.e., either $\Psi_j$ is false or $\Theta_j$ is true) for every $j \in \{1, \dots, m\}$?

**Lemma 2.** $\mathrm{IMP\text{-}2QBF}$ is $\Delta_3^P[O(\log n)]$-hard under polynomial-time many-one reductions.

*Proof.* Let $L \in \Delta_3^P[O(\log n)] = P^{\Sigma_2^P}[O(\log n)]$. Let $M$ be a deterministic polynomial-time oracle Turing machine deciding $L$ with a $\Sigma_2^P$ oracle, running in time bounded by a polynomial $p(|x|)$ on every oracle and making at most $c \lceil \log_2(|x|+2) \rceil$ queries for some integer constant $c \ge 1$. Because $2\text{-}\mathrm{QBF}_{\exists\forall}$ is $\Sigma_2^P$-complete (Stockmeyer 1976; Wrathall 1976), there is a polynomial-time many-one reduction $f$ from $M$'s oracle language to $2\text{-}\mathrm{QBF}_{\exists\forall}$. Replace each oracle query $z$ of $M$ by $f(z)$ posed to $2\text{-}\mathrm{QBF}_{\exists\forall}$, and if $M$ is ready to halt after fewer than $q := c \lceil \log_2(|x|+2) \rceil$ queries, pad with dummy queries equal to the fixed true sentence $\Phi_\top := \exists u \forall v.\, u$ until exactly $q$ queries have been made, recording the answer bit $1$ for the true oracle on every dummy query (the acceptance decision is unchanged). Note that $q = O(\log(|x|+2))$, every generated query sentence has size bounded by a polynomial $p'(|x|)$, and the total number of binary histories $H := \{0,1\}^q$ satisfies
$$R := |H| = 2^q = 2^{c \lceil \log_2(|x|+2) \rceil} < 2^{c(\log_2(|x|+2)+1)} = 2^c (|x|+2)^c,$$
which is polynomial in $|x|$.

Order $H$ lexicographically as $h_0 <_{\mathrm{lex}} h_1 <_{\mathrm{lex}} \dots <_{\mathrm{lex}} h_{R-1}$ (where $0 < 1$, comparing from the first query index $t = 1$ to $q$). For each history $h = (h_1, \dots, h_q) \in H$, simulate $M$ on $x$ in polynomial time using $h_t$ as the answer to the $t$-th query, obtaining the query sequence $\Phi_{h,1}, \dots, \Phi_{h,q}$ (each a $2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence of size $\le p'(|x|)$) and the acceptance bit $\mathrm{acc}(h) \in \{0, 1\}$. Define the sentence $\mathrm{valid}(h)$ to be $\bigwedge_{t : h_t = 1} \Phi_{h,t}$ (the empty conjunction $\top$ if $h = 0^q$).

*Claim (Lex-max characterization).* Let $h^* \in H$ be the unique history produced when every query is answered truthfully by $2\text{-}\mathrm{QBF}_{\exists\forall}$. Then:
1. $\mathrm{valid}(h^*)$ is true.
2. For every $h \in H$ with $h >_{\mathrm{lex}} h^*$, $\mathrm{valid}(h)$ is false.

*Proof of Claim.* (1) Every $t$ with $h^*_t = 1$ corresponds to a true query $\Phi_{h^*,t}$. (2) If $h >_{\mathrm{lex}} h^*$, let $t \in \{1, \dots, q\}$ be the smallest index with $h_t \neq h^*_t$. Then $h_t = 1$ and $h^*_t = 0$. Since $h$ and $h^*$ agree on indices $1, \dots, t-1$, the deterministic simulation yields the identical $t$-th query $\Phi_{h,t} = \Phi_{h^*,t}$. Because $h^*_t = 0$, $\Phi_{h^*,t}$ is false (in particular, it is not a padded dummy query $\Phi_\top$), so $\mathrm{valid}(h)$ is false. $\square$

Next, express each $\mathrm{valid}(h)$ as a single $2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence of size $O(q \cdot p'(|x|))$: if $\{t : h_t = 1\} = \emptyset$, take $(\{u\}, \{v\}, u)$ for fresh atoms $u, v$; otherwise, rename the quantified variables of the sentences $\Phi_{h,t} = (U_{h,t}, V_{h,t}, C_{h,t})$ ($h_t = 1$) to be pairwise disjoint and take $\bigl(\bigcup_t U_{h,t},\; \bigcup_t V_{h,t},\; \bigwedge_t C_{h,t}\bigr)$. This is logically equivalent to $\bigwedge_t \Phi_{h,t}$ because quantifier blocks over pairwise disjoint variable sets distribute over conjunction:
$$\exists \Bigl(\bigcup_t U_t\Bigr) \forall \Bigl(\bigcup_t V_t\Bigr) \bigwedge_t C_t \iff \exists \Bigl(\bigcup_t U_t\Bigr) \bigwedge_t (\forall V_t.\, C_t) \iff \bigwedge_t (\exists U_t \forall V_t.\, C_t).$$

Similarly, for each $j \in \{0, \dots, R-1\}$, express $\Theta_j := \bigvee_{k=j+1}^{R-1} \mathrm{valid}(h_k)$ as a single $2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence of size $O(R \cdot q \cdot p'(|x|))$: if $j = R-1$, take $(\{u\}, \{v\}, \bot)$; otherwise, rename the quantified variables of $\mathrm{valid}(h_k) = (U_k, V_k, D_k)$ ($k > j$) to be pairwise disjoint and take $\bigl(\bigcup_{k>j} U_k,\; \bigcup_{k>j} V_k,\; \bigvee_{k>j} D_k\bigr)$. To verify equivalence with $\bigvee_{k>j} \mathrm{valid}(h_k)$:
- If some $k_0 > j$ has an assignment $\sigma_{k_0}$ over $U_{k_0}$ satisfying $\sigma_{k_0} \models D_{k_0}$, extending $\sigma_{k_0}$ arbitrarily to $\bigcup_{k>j} U_k$ satisfies $\bigvee_{k>j} D_k$ under all assignments to $\bigcup_{k>j} V_k$.
- Conversely, if $\sigma$ over $\bigcup_{k>j} U_k$ fails to satisfy $\forall V_k.\, D_k$ for every $k > j$, then for each $k > j$ there exists an assignment $\tau_k$ over $V_k$ with $(\sigma|_{U_k} \cup \tau_k) \not\models D_k$; since the $V_k$ are pairwise disjoint, $\sigma \cup \bigcup_{k>j} \tau_k$ falsifies $\bigvee_{k>j} D_k$.

Output the $\mathrm{IMP\text{-}2QBF}$ instance consisting of all pairs $(\mathrm{valid}(h_j), \Theta_j)$ for $j \in \{0, \dots, R-1\}$ with $\mathrm{acc}(h_j) = 0$. The total size is $O(R^2 \cdot q \cdot p'(|x|))$, polynomial in $|x|$, and the reduction runs in polynomial time. Finally, verify correctness:
- If $x \in L$, then $\mathrm{acc}(h^*) = 1$. For any $j$ with $\mathrm{acc}(h_j) = 0$, we have $h_j \neq h^*$. If $h_j >_{\mathrm{lex}} h^*$, then $\mathrm{valid}(h_j)$ is false by Claim (2); if $h_j <_{\mathrm{lex}} h^*$, then $h^* = h_k$ for some $k > j$, so $\Theta_j$ is true by Claim (1). Thus $\mathrm{valid}(h_j) \to \Theta_j$ holds for every emitted pair.
- If $x \notin L$, then $\mathrm{acc}(h^*) = 0$. For the index $j^*$ with $h_{j^*} = h^*$, the pair $(\mathrm{valid}(h_{j^*}), \Theta_{j^*})$ is emitted; by Claim (1), $\mathrm{valid}(h_{j^*})$ is true, and by Claim (2), every $\mathrm{valid}(h_k)$ with $k > j^*$ is false, so $\Theta_{j^*}$ is false. Thus the $\mathrm{IMP\text{-}2QBF}$ instance is a NO-instance. $\square$

### 2.3 Disjoint-Component and Gadget Lemmas

**Lemma 3 (Disjoint-component union for $\mathrm{PI}$).** Let $s \ge 1$. For each $c \in \{1, \dots, s\}$, let $\Gamma_c$ be a finite consistent set of formulas and $D_c$ a formula such that $\Gamma_c \not\models D_c$. Suppose the atom sets $S_c := \mathrm{Atom}(\Gamma_c) \cup \mathrm{Atom}(D_c)$ are pairwise disjoint. Let $\Gamma := \bigcup_{c=1}^s \Gamma_c$ and $D := \bigvee_{c=1}^s D_c$. Then
$$\mathrm{PI}(\Gamma, D) = \bigcup_{c=1}^s \mathrm{PI}(\Gamma_c, D_c).$$
(Note: $\Gamma_c \cup \{D_c\}$ is allowed to be inconsistent, in which case $\mathrm{PI}(\Gamma_c, D_c) = \emptyset$.)

*Proof.*
$(\supseteq)$ Let $\pi \in \mathrm{PI}(\Gamma_c, D_c)$. By Lemma 1(3), $\mathrm{Atom}(\pi) \subseteq S_c$. Take a model $M_c$ of $\Gamma_c \cup \pi$ and, for each $c' \neq c$, a model $M_{c'}$ of $\Gamma_{c'}$ (exists since $\Gamma_{c'}$ is consistent). Since the $S_{c'}$ are pairwise disjoint, combining these gives a model of $\Gamma \cup \pi$, so $\Gamma \cup \pi$ is consistent. Also $\Gamma \cup \pi \models D_c \models D$. For any strict subset $\pi' \subsetneq \pi$, since $\pi \in \mathrm{PI}(\Gamma_c, D_c)$, there is a model $N_c$ of $\Gamma_c \cup \pi' \cup \{\neg D_c\}$; for each $c' \neq c$, since $\Gamma_{c'} \not\models D_{c'}$, there is a model $N_{c'}$ of $\Gamma_{c'} \cup \{\neg D_{c'}\}$. Combining them gives a model of $\Gamma \cup \pi' \cup \{\neg D\}$, so $\Gamma \cup \pi' \not\models D$. Hence $\pi \in \mathrm{PI}(\Gamma, D)$.

$(\subseteq)$ Let $\pi \in \mathrm{PI}(\Gamma, D)$. By Lemma 1(3), $\pi = \bigsqcup_{c=1}^s \pi_c$ where $\mathrm{Atom}(\pi_c) \subseteq S_c$. Since $\Gamma \cup \pi$ is consistent, each $\Gamma_c \cup \pi_c$ is consistent. If for every $c$ there existed a model $N_c$ of $\Gamma_c \cup \pi_c \cup \{\neg D_c\}$, then combining them (by disjointness of the $S_c$) would yield a model of $\Gamma \cup \pi \cup \{\neg D\}$, contradicting $\Gamma \cup \pi \models D$. Hence some $c$ satisfies $\Gamma_c \cup \pi_c \models D_c$. As in $(\supseteq)$, $\Gamma \cup \pi_c$ is consistent (extend a model of $\Gamma_c \cup \pi_c$ by models of each $\Gamma_{c'}$, $c' \neq c$) and $\Gamma \cup \pi_c \models D_c \models D$. By minimality of $\pi$, $\pi = \pi_c$. Moreover, no $\pi' \subsetneq \pi_c$ satisfies $\Gamma_c \cup \pi' \models D_c$ (otherwise $\Gamma \cup \pi' \models D$, contradicting minimality of $\pi$). Thus $\pi \in \mathrm{PI}(\Gamma_c, D_c)$. $\square$

**Lemma 4 (Literal-existence gadget for $\Sigma_2^P$; cf. Zhou & Zhang 2011, Prop. 14).** Let $\Theta = (U, V, B)$ be a $2\text{-}\mathrm{QBF}_{\exists\forall}$ sentence ($U \cap V = \emptyset$, $\mathrm{Atom}(B) \subseteq U \cup V$). Let $b$ and $v_0$ be distinct fresh atoms not in $U \cup V$. Set $V' := V \cup \{v_0\}$, $T_{V'} := \bigvee_{v \in V'} v$, $F_{V'} := \bigvee_{v \in V'} \neg v$,
$$\Gamma_\Theta := \{\neg(b \wedge B \wedge T_{V'})\}, \qquad D_\Theta := (b \wedge B \wedge \neg T_{V'}) \vee (\neg b \wedge F_{V'}).$$
Then $\Gamma_\Theta$ is consistent, $\Gamma_\Theta \not\models D_\Theta$, and $b \in L(\Gamma_\Theta, D_\Theta) \iff \Theta$ is true.

*Proof.* Setting $b = \mathrm{false}$ and all $v \in V'$ to $\mathrm{true}$ satisfies $\Gamma_\Theta$ and falsifies $D_\Theta$ (since $F_{V'}$ evaluates to $\mathrm{false}$), proving both consistency and $\Gamma_\Theta \not\models D_\Theta$. Note $|V'| \ge 1$.

$(\Leftarrow)$ Assume $\Theta$ is true, so there is an assignment $\sigma$ over $U$ with $\sigma \models B$ (meaning every full assignment extending $\sigma$ satisfies $B$). Let $\rho := \{b\} \cup \sigma$. Setting all $v \in V'$ to $\mathrm{false}$ makes $T_{V'} = \mathrm{false}$, extending $\rho$ to a model of $\Gamma_\Theta$; thus $\Gamma_\Theta \cup \rho$ is consistent. For any model $M$ of $\Gamma_\Theta \cup \rho$, we have $M(b) = \mathrm{true}$ and $M \models B$, so $\Gamma_\Theta$ forces $M(T_{V'}) = \mathrm{false}$; hence $M \models b \wedge B \wedge \neg T_{V'} \models D_\Theta$. By Lemma 1(1), there exists $\pi' \in \mathrm{PI}(\Gamma_\Theta, D_\Theta)$ with $\pi' \subseteq \{b\} \cup \sigma$. We must have $b \in \pi'$: otherwise $\pi' \subseteq \sigma$, and extending $\pi'$ by setting $b = \mathrm{false}$ and all $v \in V'$ to $\mathrm{true}$ satisfies $\Gamma_\Theta$ while falsifying $D_\Theta$, contradicting $\Gamma_\Theta \cup \pi' \models D_\Theta$. Thus $b \in L(\Gamma_\Theta, D_\Theta)$.

$(\Rightarrow)$ Suppose $\pi' \in \mathrm{PI}(\Gamma_\Theta, D_\Theta)$ contains $b$. By Lemma 1(3), $\mathrm{Atom}(\pi') \subseteq \{b\} \cup U \cup V'$.
- No positive literal $v \in V'$ belongs to $\pi'$: if $v \in \pi'$, then $\pi' \models T_{V'}$, so any model $M$ of $\Gamma_\Theta \cup \pi'$ has $M(b) = \mathrm{true}$ and $M(T_{V'}) = \mathrm{true}$, making both disjuncts of $D_\Theta$ false, contradicting $\Gamma_\Theta \cup \pi' \models D_\Theta$ (since $\Gamma_\Theta \cup \pi'$ is consistent).
- No negative literal $\neg v$ ($v \in V'$) belongs to $\pi'$: if $\neg v \in \pi'$, then $\pi' \setminus \{b\} \models F_{V'}$. For any model $M$ of $\Gamma_\Theta \cup (\pi' \setminus \{b\})$: if $M(b) = \mathrm{false}$, then $M \models \neg b \wedge F_{V'} \models D_\Theta$; if $M(b) = \mathrm{true}$, then $M \models \Gamma_\Theta \cup \pi' \models D_\Theta$. Hence $\Gamma_\Theta \cup (\pi' \setminus \{b\}) \models D_\Theta$, contradicting minimality of $\pi'$.

Thus $\mathrm{Atom}(\pi' \setminus \{b\}) \subseteq U$. Let $\sigma$ be any assignment over $U$ extending $\pi' \setminus \{b\}$, and let $\beta$ be any assignment over $V'$. Define $M$ with $M(b) = \mathrm{true}$, $M|_U = \sigma$, and $M|_{V'} = \beta$. If $M \not\models B$, then $M \models \Gamma_\Theta$ and $M \models \pi'$ while $M \not\models D_\Theta$, contradicting $\Gamma_\Theta \cup \pi' \models D_\Theta$. Hence $M \models B$ for every $\beta$ over $V'$, so $\sigma \models B$ (and in particular $\Theta$ is true). $\square$

*(Remark: The proof holds identically for $B \equiv \top$, $B \equiv \bot$, $U = \emptyset$, and $V = \emptyset$, since $v_0 \in V'$ guarantees $|V'| \ge 1$ and $v_0$ does not occur in $B$.)*

**Lemma 5 (Component prime implicants of $b \wedge A$).** Let $\Gamma_\Theta$ be as in Lemma 4, and let $A$ be a formula with $\mathrm{Atom}(A)$ disjoint from $\{b\} \cup U \cup V'$. Then $\Gamma_\Theta \not\models b \wedge A$, and
$$\mathrm{PI}(\Gamma_\Theta, b \wedge A) = \bigl\{\{b\} \cup \pi : \pi \in \mathrm{PI}(A)\bigr\}.$$

*Proof.* Setting $b = \mathrm{false}$ satisfies $\Gamma_\Theta$ and falsifies $b \wedge A$, so $\Gamma_\Theta \not\models b \wedge A$.

$(\supseteq)$ Let $\pi \in \mathrm{PI}(A)$, so $\mathrm{Atom}(\pi) \subseteq \mathrm{Atom}(A)$ and $\pi$ is consistent with a model $M_A$ of $\pi \cup \{A\}$. Extend $M_A$ by setting $b = \mathrm{true}$ and all $v \in V'$ to $\mathrm{false}$ (so $T_{V'} = \mathrm{false}$ and $\Gamma_\Theta$ holds); thus $\Gamma_\Theta \cup \{b\} \cup \pi$ is consistent. Clearly $\Gamma_\Theta \cup \{b\} \cup \pi \models b \wedge A$. Removing $b$ fails because setting $b = \mathrm{false}$ preserves $\Gamma_\Theta$ and $\pi$ while falsifying $b \wedge A$. Removing any $l \in \pi$ fails because $\pi \setminus \{l\} \not\models A$, so taking a model of $(\pi \setminus \{l\}) \cup \{\neg A\}$ and setting $b = \mathrm{true}$ and all $v \in V'$ to $\mathrm{false}$ satisfies $\Gamma_\Theta \cup \{b\} \cup (\pi \setminus \{l\})$ and falsifies $b \wedge A$. Thus $\{b\} \cup \pi \in \mathrm{PI}(\Gamma_\Theta, b \wedge A)$.

$(\subseteq)$ Let $\pi' \in \mathrm{PI}(\Gamma_\Theta, b \wedge A)$. Since $\Gamma_\Theta \cup \pi'$ is consistent, take a model $M$ of $\Gamma_\Theta \cup \pi'$. If $b \notin \pi'$, then $\neg b \notin \pi'$ (as $M(b) = \mathrm{true}$), so redefining $M(b) := \mathrm{false}$ preserves $\Gamma_\Theta$ and $\pi'$ while falsifying $b \wedge A$, a contradiction. Thus $b \in \pi'$. Set $\pi_0 := \pi' \cap (\mathrm{Atom}(A) \cup (-\mathrm{Atom}(A)))$. We claim $\pi_0 \models A$. Suppose for contradiction that some assignment $M_A$ over $\mathrm{Atom}(A)$ satisfies $\pi_0 \cup \{\neg A\}$. Since $\mathrm{Atom}(A)$ is disjoint from $\{b\} \cup U \cup V'$, define an assignment $M'$ by setting $M'|_{\mathrm{Atom}(A)} := M_A$ and agreeing with $M$ on all atoms outside $\mathrm{Atom}(A)$. Then $M'$ satisfies $\Gamma_\Theta$ (since $\mathrm{Atom}(\Gamma_\Theta) \subseteq \{b\} \cup U \cup V'$ and $M \models \Gamma_\Theta$), satisfies $\pi' \setminus \pi_0$ (as its atoms lie outside $\mathrm{Atom}(A)$ and $M \models \pi'$), satisfies $\pi_0$ (as $M_A \models \pi_0$), and falsifies $A$ (hence falsifies $b \wedge A$). This contradicts $\Gamma_\Theta \cup \pi' \models b \wedge A$. Therefore $\pi_0 \models A$, so $\Gamma_\Theta \cup \{b\} \cup \pi_0 \models b \wedge A$ (and $\Gamma_\Theta \cup \{b\} \cup \pi_0 \subseteq \Gamma_\Theta \cup \pi'$ is consistent). By minimality of $\pi'$, $\pi' = \{b\} \cup \pi_0$. Finally, $\pi_0$ is consistent and no strict subset $\pi_1 \subsetneq \pi_0$ satisfies $\pi_1 \models A$ (otherwise $\Gamma_\Theta \cup \{b\} \cup \pi_1 \models b \wedge A$, contradicting minimality of $\pi'$), so $\pi_0 \in \mathrm{PI}(A)$. $\square$

*(Note: When $A \equiv \bot$, both sides are $\emptyset$; when $A \equiv \top$, both sides are $\{\{b\}\}$.)*

### 2.4 Reduction $\mathrm{IMP\text{-}2QBF} \le_m^P \mathrm{WPE}$

Let $\langle (\Psi_1, \Theta_1), \dots, (\Psi_m, \Theta_m) \rangle$ be an instance of $\mathrm{IMP\text{-}2QBF}$. If $m = 0$, output $(\emptyset, b_0, b_0)$ (a YES-instance since $\mathrm{PI}(b_0) = \{\{b_0\}\}$). Otherwise, write $\Psi_j = (X_j, Y_j, A_j)$ and $\Theta_j = (U_j, V_j, B_j)$, renaming variables in polynomial time so that all sets $X_j, Y_j, U_j, V_j$ ($1 \le j \le m$) are pairwise disjoint. Introduce fresh, pairwise distinct atoms $b_0, b_1, \dots, b_m$, fresh atoms $v_{j,0}$ ($1 \le j \le m$), and up to two fresh padding atoms per $j$ added to $Y_j$ to form $Y'_j \supseteq Y_j$ with $|Y'_j| \ge 2$ (none occurring in $A_j$). Set $V'_j := V_j \cup \{v_{j,0}\}$, $T_{V'_j} := \bigvee_{v \in V'_j} v$, $F_{V'_j} := \bigvee_{v \in V'_j} \neg v$, and:
- $\Gamma_j := \{\neg(b_j \wedge B_j \wedge T_{V'_j})\}$, $\quad D_j := (b_j \wedge B_j \wedge \neg T_{V'_j}) \vee (\neg b_j \wedge F_{V'_j})$,
- $T_j := \bigl(\bigvee_{y \in Y'_j} y\bigr) \wedge \bigl(\bigvee_{y \in Y'_j} \neg y\bigr)$,
- $\Gamma := \bigcup_{j=1}^m \Gamma_j$,
- $P := b_0 \vee \bigvee_{j=1}^m (b_j \wedge A_j)$,
- $Q := b_0 \vee \bigvee_{j=1}^m (D_j \vee T_j)$.

Clearly $(\Gamma, P, Q)$ is constructed in polynomial time.

*Step 1: Structure of $\mathrm{PI}(\Gamma, Q)$ and $L(\Gamma, Q)$.*
The $2m + 1$ component pairs $(\emptyset, b_0)$, $(\Gamma_j, D_j)$, and $(\emptyset, T_j)$ ($1 \le j \le m$) have pairwise disjoint atom sets. Each background set is consistent (by Lemma 4 and consistency of $\emptyset$). Moreover, $\emptyset \not\models b_0$, $\Gamma_j \not\models D_j$ (by Lemma 4), and $\emptyset \not\models T_j$ (set all $y \in Y'_j$ to $\mathrm{true}$). By Lemma 3,
$$\mathrm{PI}(\Gamma, Q) = \{\{b_0\}\} \cup \bigcup_{j=1}^m \mathrm{PI}(\Gamma_j, D_j) \cup \bigcup_{j=1}^m \mathrm{PI}(T_j).$$
Compute $L(T_j)$: since $|Y'_j| \ge 2$, for any $y \in Y'_j$ pick a distinct $y' \in Y'_j$; then $\{y, \neg y'\}$ and $\{\neg y, y'\}$ are both in $\mathrm{PI}(T_j)$ (each entails $T_j$, while dropping a positive literal fails when all $Y'_j$ are $\mathrm{false}$ and dropping a negative literal fails when all $Y'_j$ are $\mathrm{true}$). Hence $L(T_j) = Y'_j \cup (-Y'_j)$. By Lemma 4, for each $j \in \{1, \dots, m\}$, $b_j \in L(\Gamma, Q) \iff b_j \in L(\Gamma_j, D_j) \iff \Theta_j$ is true.

*Step 2: Structure of $\mathrm{PI}(\Gamma, P)$.*
The $m + 1$ component pairs $(\emptyset, b_0)$ and $(\Gamma_j, b_j \wedge A_j)$ ($1 \le j \le m$) have pairwise disjoint atom sets. Each background set is consistent, $\emptyset \not\models b_0$, and $\Gamma_j \not\models b_j \wedge A_j$ (by Lemma 5). By Lemmas 3 and 5,
$$\mathrm{PI}(\Gamma, P) = \{\{b_0\}\} \cup \bigcup_{j=1}^m \bigl\{\{b_j\} \cup \pi : \pi \in \mathrm{PI}(A_j)\bigr\}.$$
In particular, $\mathrm{PI}(\Gamma, P) \neq \emptyset$ (it contains $\{b_0\}$).

*Step 3: Equivalence.*
The prime implicant $\{b_0\} \in \mathrm{PI}(\Gamma, P)$ always intersects $L(\Gamma, Q)$ (at $b_0$). For each $j \in \{1, \dots, m\}$ and each $\pi \in \mathrm{PI}(A_j)$, we have $\mathrm{Atom}(\pi) \subseteq X_j \cup Y_j$, so by pairwise disjointness of the component atom sets, the only literals of $\{b_j\} \cup \pi$ that can possibly lie in $L(\Gamma, Q)$ are $b_j$ (which lies in $L(\Gamma, Q)$ iff $\Theta_j$ is true) and literals in $Y_j \cup (-Y_j)$ (all of which lie in $L(T_j) \subseteq L(\Gamma, Q)$). Hence
$$(\{b_j\} \cup \pi) \cap L(\Gamma, Q) = \emptyset \iff (\neg \Theta_j) \;\wedge\; (\mathrm{Atom}(\pi) \subseteq X_j).$$
Finally, we claim $\bigl(\exists \pi \in \mathrm{PI}(A_j),\; \mathrm{Atom}(\pi) \subseteq X_j\bigr) \iff \Psi_j$:
- If $\pi \in \mathrm{PI}(A_j)$ has $\mathrm{Atom}(\pi) \subseteq X_j$, extending $\pi$ to an assignment $\sigma$ over $X_j$ gives $\sigma \models A_j$, so $\exists X_j \forall Y_j.\, A_j$ holds.
- Conversely, if an assignment $\sigma$ over $X_j$ satisfies $\sigma \models A_j$, then Lemma 1(1) (with $\Gamma = \emptyset$) gives $\pi \in \mathrm{PI}(A_j)$ with $\pi \subseteq \sigma$, so $\mathrm{Atom}(\pi) \subseteq X_j$.

(This holds even if $A_j \equiv \top$, where $\mathrm{PI}(A_j) = \{\emptyset\}$ and $\mathrm{Atom}(\emptyset) = \emptyset \subseteq X_j$, and if $A_j \equiv \bot$, where $\mathrm{PI}(A_j) = \emptyset$.) Therefore:
$$P \succ^W_\Gamma Q \iff \forall j \in \{1, \dots, m\},\; \neg\bigl((\neg \Theta_j) \wedge \Psi_j\bigr) \iff \forall j \in \{1, \dots, m\},\; (\Psi_j \to \Theta_j).$$
Combining Sections 2.1, 2.2, and 2.4 proves **Theorem 1**. $\square$

---

## 3. Theorem 2: $\mathrm{PE}(\Gamma, P, Q)$ is $\Pi_3^P$-Complete

### 3.1 Membership in $\Pi_3^P$

Let $V_P := \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(P)$ and $V_Q := \mathrm{Atom}(\Gamma) \cup \mathrm{Atom}(Q)$. By Lemma 1(2,3), $P \not\succ_\Gamma Q$ holds if and only if either:
1. $\Gamma \cup \{P\}$ is unsatisfiable (a $\mathrm{coNP}$ condition), or
2. there exists a literal set $\pi$ with $\mathrm{Atom}(\pi) \subseteq V_P$ such that $\pi \in \mathrm{PI}(\Gamma, P)$ and
   $$\forall \pi' \text{ with } \mathrm{Atom}(\pi') \subseteq V_Q,\quad \pi' \in \mathrm{PI}(\Gamma, Q) \implies \bigl(\pi \cap \pi' = \emptyset \;\vee\; \pi \cap (-\pi') \neq \emptyset\bigr).$$

By Lemma 1(4), testing $\pi' \in \mathrm{PI}(\Gamma, Q)$ lies in $\mathrm{DP} \subseteq P^{\mathrm{NP}}$, so the inner universally quantified condition lies in $\mathrm{coNP}^{\mathrm{NP}} = \Pi_2^P$. Testing $\pi \in \mathrm{PI}(\Gamma, P)$ also lies in $\mathrm{DP} \subseteq \Pi_2^P$. Thus condition (2) lies in $\mathrm{NP}^{\Sigma_2^P} = \Sigma_3^P$ (since a $\Pi_2^P$ predicate is decidable by one query to a $\Sigma_2^P$ oracle), and condition (1) lies in $\mathrm{coNP} \subseteq \Sigma_3^P$. Hence the complement of $\mathrm{PE}(\Gamma, P, Q)$ lies in $\Sigma_3^P$, so $\mathrm{PE}(\Gamma, P, Q) \in \Pi_3^P$. (This also matches Proposition 14 of Zhou & Zhang, 2011.)

### 3.2 Hardness: Reduction from $3\text{-}\mathrm{QBF}_{\forall\exists\forall}$

The validity problem $3\text{-}\mathrm{QBF}_{\forall\exists\forall}$ asks, given pairwise disjoint finite sets of atoms $X, Y, Z$ and a propositional formula $A$ with $\mathrm{Atom}(A) \subseteq X \cup Y \cup Z$, whether $\forall X \exists Y \forall Z.\, A$ holds. It is $\Pi_3^P$-complete (Stockmeyer 1976; Wrathall 1976).

Given $(X, Y, Z, A)$, introduce fresh, pairwise distinct atoms: a copy $X' := \{x' : x \in X\}$ of $X$, and four atoms $a, w, z_0, z_{00}$, all disjoint from $X \cup Y \cup Z$. For an assignment $\sigma$ over $X$, write $\sigma' := \{x' : x \in \sigma\} \cup \{\neg x' : \neg x \in \sigma\}$ for its copy over $X'$. Set $Z^* := Z \cup \{z_0, z_{00}\}$ (so $|Z^*| \ge 2$), and define:
$$K := \bigwedge_{x \in X} (x \leftrightarrow x') \quad (\top \text{ if } X = \emptyset), \qquad Z_{\mathrm{all}} := \bigwedge_{z \in Z^*} z, \qquad T := \bigvee_{z \in Z^*} z, \qquad F := \bigvee_{z \in Z^*} \neg z,$$
$$\Gamma := \bigl\{\neg(a \wedge A \wedge w \wedge T),\;\; \neg(a \wedge K \wedge Z_{\mathrm{all}} \wedge w)\bigr\},$$
$$P := a \wedge K \wedge Z_{\mathrm{all}}, \qquad Q := (a \wedge A \wedge w \wedge \neg T) \vee (\neg a \wedge F).$$

Clearly $(\Gamma, P, Q)$ has linear size in $|A| + |X| + |Z|$ and is constructed in polynomial time.

**Claim 1.** $\mathrm{PI}(\Gamma, P) = \{\pi_\sigma : \sigma \text{ is an assignment over } X\}$, where $\pi_\sigma := \{a\} \cup \sigma \cup \sigma' \cup Z^*$. In particular, $\mathrm{PI}(\Gamma, P) \neq \emptyset$.

*Proof of Claim 1.*
$(\supseteq)$ Fix any assignment $\sigma$ over $X$.
1. *Consistency:* Extend $\pi_\sigma$ to a full assignment $M$ by setting $M(w) = \mathrm{false}$ and $M(y) = \mathrm{false}$ for all $y \in Y$. Because $M(w) = \mathrm{false}$, both formulas of $\Gamma$ hold.
2. *Implicant:* Every model of $\pi_\sigma$ satisfies $a$, $K$ (as $\sigma$ and $\sigma'$ agree on every pair $(x, x')$), and $Z_{\mathrm{all}}$ (as $Z^* \subseteq \pi_\sigma$), so $\Gamma \cup \pi_\sigma \models P$.
3. *Primality:* For any $l \in \pi_\sigma$, form a full assignment $M$ matching $\pi_\sigma \setminus \{l\}$, setting $M \models -l$, $M(w) = \mathrm{false}$, and $M(y) = \mathrm{false}$ ($y \in Y$). Since $M(w) = \mathrm{false}$, $M \models \Gamma$. Moreover, $M \not\models P$: if $l = a$ then $M(a) = \mathrm{false}$; if $l \in \sigma \cup \sigma'$ then $M(x) \neq M(x')$ for $x$ corresponding to $\mathrm{Atom}(l)$, falsifying $K$; if $l \in Z^*$ then $M(l) = \mathrm{false}$, falsifying $Z_{\mathrm{all}}$. Thus $\Gamma \cup (\pi_\sigma \setminus \{l\}) \not\models P$.

$(\subseteq)$ Let $\pi \in \mathrm{PI}(\Gamma, P)$. Since $\Gamma \cup \pi$ is consistent, take a model $M$ of $\Gamma \cup \pi$ (so $M \models P$). Let $\sigma := M|_X$; then $M \models \pi_\sigma$. Notice that $w \notin \pi$: otherwise $M \models a \wedge K \wedge Z_{\mathrm{all}} \wedge w$, violating the second formula of $\Gamma$. Now suppose for contradiction that some $l \in \pi_\sigma$ does not belong to $\pi$. Since $M \models \pi$ and $M \models l$, we also have $-l \notin \pi$, so $\mathrm{Atom}(l) \notin \mathrm{Atom}(\pi)$. Define $M'$ from $M$ by flipping the value of $\mathrm{Atom}(l)$ (so $M' \models -l$) and setting $M'(w) = \mathrm{false}$. Because $\mathrm{Atom}(l) \notin \mathrm{Atom}(\pi)$ and $w \notin \pi$, $M'$ agrees with $\pi$ (if $\neg w \in \pi$, $M'(w) = \mathrm{false}$ preserves it). Because $M'(w) = \mathrm{false}$, $M' \models \Gamma$. Yet $M' \models -l$ falsifies $P$ (as in item 3 above). This contradicts $\Gamma \cup \pi \models P$. Therefore $\pi_\sigma \subseteq \pi$, and since $\pi_\sigma \in \mathrm{PI}(\Gamma, P)$, minimality yields $\pi = \pi_\sigma$. Finally, there are $2^{|X|} \ge 1$ assignments $\sigma$ over $X$, so $\mathrm{PI}(\Gamma, P) \neq \emptyset$. $\square$

**Claim 2.** $P \succ_\Gamma Q \iff \forall X \exists Y \forall Z.\, A$.

*Proof of Claim 2.*
$(\Leftarrow)$ Assume $\forall X \exists Y \forall Z.\, A$. By Claim 1, $\mathrm{PI}(\Gamma, P) \neq \emptyset$ and every element is $\pi_\sigma = \{a\} \cup \sigma \cup \sigma' \cup Z^*$ for some assignment $\sigma$ over $X$. By hypothesis, there exists an assignment $\tau$ over $Y$ such that $\sigma \cup \tau \models A$. Set $\rho := \{a, w\} \cup \sigma \cup \tau$.
- *Consistency:* Extend $\rho$ by setting all $z \in Z^*$ to $\mathrm{false}$ (and $X'$ arbitrarily). Then $T = \mathrm{false}$ and $Z_{\mathrm{all}} = \mathrm{false}$, so both formulas of $\Gamma$ hold.
- *Entailment:* In any model $M$ of $\Gamma \cup \rho$, we have $M(a) = M(w) = \mathrm{true}$ and $M \models A$ (since $\sigma \cup \tau \subseteq \rho$); the first formula of $\Gamma$ then forces $M(T) = \mathrm{false}$, so $M \models a \wedge A \wedge w \wedge \neg T \models Q$.

By Lemma 1(1), there exists $\pi' \in \mathrm{PI}(\Gamma, Q)$ with $\pi' \subseteq \rho = \{a, w\} \cup \sigma \cup \tau$. We must have $a \in \pi'$: otherwise $\pi' \subseteq \{w\} \cup \sigma \cup \tau$, and extending $\pi'$ by setting $a = \mathrm{false}$ and all $z \in Z^*$ to $\mathrm{true}$ (and $X'$ arbitrarily) satisfies both formulas of $\Gamma$ (since $a = \mathrm{false}$) while falsifying $Q$ (since $a = \mathrm{false}$ and $F = \mathrm{false}$), contradicting $\Gamma \cup \pi' \models Q$. Hence $a \in \pi_\sigma \cap \pi' \neq \emptyset$. Moreover, since $\pi_\sigma \subseteq \{a\} \cup \sigma \cup \sigma' \cup Z^*$, $\pi' \subseteq \{a, w\} \cup \sigma \cup \tau$, and the atom sets $\{a\}, \{w\}, X, X', Y, Z^*$ are pairwise disjoint, we have $\pi_\sigma \cap (-\pi') = \emptyset$. Therefore $P \succ_\Gamma Q$.

$(\Rightarrow)$ Assume $P \succ_\Gamma Q$, and fix any assignment $\sigma$ over $X$. By Claim 1, $\pi_\sigma \in \mathrm{PI}(\Gamma, P)$, so there exists $\pi' \in \mathrm{PI}(\Gamma, Q)$ with $\pi_\sigma \cap \pi' \neq \emptyset$ and $\pi_\sigma \cap (-\pi') = \emptyset$. From $\pi_\sigma \cap (-\pi') = \emptyset$ we get:
- $\neg a \notin \pi'$,
- $\neg z \notin \pi'$ for every $z \in Z^*$,
- $\pi' \cap (-\sigma) = \emptyset$ and $\pi' \cap (-\sigma') = \emptyset$.

We establish three properties of $\pi'$:
1. $a \in \pi'$: If $a \notin \pi'$, then $a, \neg a \notin \pi'$. Starting from any model of $\Gamma \cup \pi'$, redefine $a := \mathrm{false}$ and $z := \mathrm{true}$ for every $z \in Z^*$ (this preserves $\pi'$ since $a, \neg a \notin \pi'$ and $\neg z \notin \pi'$ for all $z \in Z^*$). The resulting assignment satisfies both formulas of $\Gamma$ (as $a = \mathrm{false}$) and falsifies $Q$ (as $a = \mathrm{false}$ and $F = \mathrm{false}$), contradicting $\Gamma \cup \pi' \models Q$.
2. $\pi' \cap Z^* = \emptyset$: If $z \in \pi'$ for some $z \in Z^*$, then any model $M$ of $\Gamma \cup \pi'$ (exists since $\Gamma \cup \pi'$ is consistent) has $M(a) = \mathrm{true}$ and $M(T) = \mathrm{true}$, making both disjuncts of $Q$ false, contradicting $\Gamma \cup \pi' \models Q$. Together with $\neg z \notin \pi'$, this gives $\mathrm{Atom}(\pi') \cap Z^* = \emptyset$.
3. $\neg w \notin \pi'$: If $\neg w \in \pi'$, then any model $M$ of $\Gamma \cup \pi'$ has $M(a) = \mathrm{true}$ and $M(w) = \mathrm{false}$, making both disjuncts of $Q$ false, contradicting $\Gamma \cup \pi' \models Q$.

Now, since $\pi'$ is consistent, $\mathrm{Atom}(\pi') \subseteq \{a, w\} \cup X \cup X' \cup Y \cup Z^*$ (by Lemma 1(3)), and $\mathrm{Atom}(\pi') \cap Z^* = \emptyset$, let $\tau$ be any assignment over $Y$ agreeing with $\pi'$ on $\mathrm{Atom}(\pi') \cap Y$. We claim $\sigma \cup \tau \models A$. Let $\beta$ be any assignment over $Z$, and define an assignment $M$ over $\mathrm{Atom}$ by setting:
$$M(a) = \mathrm{true}, \quad M(w) = \mathrm{true}, \quad M|_X = \sigma, \quad M|_{X'} = \sigma', \quad M|_Y = \tau, \quad M|_Z = \beta, \quad M(z_0) = \mathrm{false}, \quad M(z_{00}) = \mathrm{true}$$
(and any remaining atoms in $\mathrm{Atom}$ arbitrarily). Then:
- $M \models \pi'$ (by (1)–(3), $\pi' \cap (-\sigma) = \pi' \cap (-\sigma') = \emptyset$, and choice of $\tau$).
- $M$ satisfies the second formula $\neg(a \wedge K \wedge Z_{\mathrm{all}} \wedge w)$ of $\Gamma$, because $M(z_0) = \mathrm{false}$ implies $M(Z_{\mathrm{all}}) = \mathrm{false}$.
- $M(T) = \mathrm{true}$, because $M(z_{00}) = \mathrm{true}$.

If $M \not\models A$, then $M$ would also satisfy the first formula $\neg(a \wedge A \wedge w \wedge T)$ of $\Gamma$ (so $M \models \Gamma \cup \pi'$), yet $M \not\models Q$ (since $M(a) = \mathrm{true}$ kills $\neg a \wedge F$, and $M(T) = \mathrm{true}$ kills $a \wedge A \wedge w \wedge \neg T$), contradicting $\Gamma \cup \pi' \models Q$. Therefore $M \models A$. Since $\mathrm{Atom}(A) \subseteq X \cup Y \cup Z$, this gives $(\sigma \cup \tau \cup \beta) \models A$. As $\beta$ was arbitrary, $\sigma \cup \tau \models A$. As $\sigma$ was arbitrary, $\forall X \exists Y \forall Z.\, A$ holds. $\square$

*(Notice how the two dummy variables decouple the two formulas of $\Gamma$: $z_0 = \mathrm{false}$ disables the blocking formula $\neg(a \wedge K \wedge Z_{\mathrm{all}} \wedge w)$, while $z_{00} = \mathrm{true}$ keeps $T = \mathrm{true}$ so that $M$ is forced to satisfy $A$ even when $\beta$ is all-$\mathrm{false}$ or all-$\mathrm{true}$. The proof handles all cases $|X|, |Y|, |Z| \ge 0$, $A \equiv \top$, and $A \equiv \bot$ uniformly.)*

Combining Sections 3.1 and 3.2 proves **Theorem 2**. $\square$

---

## 4. Remarks

1. **No iterative raising needed.** Zhou and Zhang (2011, p. 42) suggested that the raising technique of Liberatore (2007, `arXiv:0708.4170`) might be needed to prove both completeness results. Both proofs above are direct polynomial-time many-one reductions; in fact, Theorem 2 uses only $|\Gamma| = 2$ (and both theorems hold with $|\Gamma| = 1$ by conjoining $\Gamma$).
2. **Complexity summary.** Together with Proposition 14 of Zhou and Zhang (2011), the exact complexity classification for general background theories $\Gamma$ is: $\mathrm{WPE}(\Gamma, P, Q)$ is $\Delta_3^P[O(\log n)]$-complete, while both $\mathrm{PE}(\Gamma, P, Q)$ and $\mathrm{SPE}(\Gamma, P, Q)$ are $\Pi_3^P$-complete.

---

## Scope and Non-Claims

- This proof has **not** undergone external peer review and is **not** formalized in a proof assistant (Lean 4, Coq, or Isabelle).
- The companion script `verify.py` verifies exact finite instances, intermediate lemmas, and negative gadget mutations; finite verification does not substitute for the general proofs above.
- The $\Pi_3^P$-completeness of strong partial entailment $\mathrm{SPE}(\Gamma, P, Q)$ is already proved in Zhou and Zhang (2011, Proposition 14) and is not claimed here.
- No claim is made about restricted syntactic fragments (e.g., Horn, CNF, or DNF formulas) beyond general propositional formulas over $\{\top, \bot, \neg, \to\}$.
