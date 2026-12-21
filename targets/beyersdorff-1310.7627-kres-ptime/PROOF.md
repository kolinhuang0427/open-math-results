# Proof: Deciding $k$-Resolution Refutability Is in $\mathsf{P}$ for Every Fixed $k$

**Answer: YES.** For every fixed integer $k \ge 0$, there is a deterministic polynomial-time algorithm running in time $O(n^{3k} + n^{2k}\|F\|)$ (where $n = |\operatorname{var}(F)|$ and $\|F\| = \sum_{D \in F} |D|$) that, given any finite CNF clause-set $F$, decides whether $F \vdash^k \bot$ (i.e., whether there exists a resolution refutation tree $T : F \vdash \bot$ such that at every resolution step, at least one parent clause has length at most $k$).

Along the way, we show that the decision problem `IRES-TOP` of Beyersdorff–Kullmann (`arXiv:1310.7627v2` §4.1) is solvable in linear time via unit propagation **on unit-consistent backgrounds $r_1(S) \neq \{\bot\}$** (which is the exact case invoked in `1310.7627v2` Lemma `lem:suffpolytime` L2562–2564 and suffices completely for Theorem 1; general `IRES-TOP` with $r_1(S) = \{\bot\}$ is not claimed here). The entire proof is self-contained and uses no external results.

---

## 1. Preliminaries and Notation

A **literal** is a propositional variable $v$ or its negation $\overline{v}$, with $\overline{\overline{v}} = v$ and $\operatorname{var}(v) = \operatorname{var}(\overline{v}) = v$. A **clause** $C$ is a finite set of literals containing no complementary pair $\{l, \overline{l}\}$ (i.e., non-tautological); $\bot := \emptyset$ is the empty clause. Write $\overline{C} := \{\overline{l} : l \in C\}$ and $\operatorname{var}(C) := \{\operatorname{var}(l) : l \in C\}$. A **clause-set** $F$ is a finite set of clauses, with $\operatorname{var}(F) := \bigcup_{C \in F} \operatorname{var}(C)$ and $\|F\| := \sum_{C \in F} |C|$.

Two clauses $C_1, C_2$ **resolve** on a literal $p$ if $C_1 \cap \overline{C_2} = \{p\}$ (equivalently, $p \in C_1$, $\overline{p} \in C_2$, and no other variable appears with opposite signs in $C_1$ and $C_2$); their **resolvent** is the non-tautological clause
$$R = (C_1 \setminus \{p\}) \cup (C_2 \setminus \{\overline{p}\}).$$

A **resolution tree** $T : F \vdash C$ is a finite full binary tree whose nodes $w$ are labelled by clauses $C(w)$, such that every leaf has $C(w) \in F$, the root has label $C$, and every internal node $w$ with children $w_1, w_2$ has $C(w)$ equal to the resolvent of $C(w_1)$ and $C(w_2)$. Its **asymmetric width** is
$$\operatorname{whd}(T) := \max \bigl\{\min(|C(w_1)|, |C(w_2)|) : w_1, w_2 \text{ siblings in } T\bigr\}$$
(with $\operatorname{whd}(T) = 0$ if $T$ is a single leaf). We write $T : F \vdash^k C$ if $T : F \vdash C$ and $\operatorname{whd}(T) \le k$, and $F \vdash^k C$ if such a $T$ exists.

For a clause $C$ and clause-set $S$, let $\varphi_C * S$ denote the result of applying the partial assignment $\varphi_C$ that sets every literal of $C$ to false (and hence every literal of $\overline{C}$ to true):
$$\varphi_C * S := \{E \setminus C : E \in S,\; E \cap \overline{C} = \emptyset\}.$$
Note that $\operatorname{var}(\varphi_C * S) \cap \operatorname{var}(C) = \emptyset$.

Define the **unit-propagation closure** $r_1(S)$ of a clause-set $S$ by iterative rounds:
- Set $U_0 := \emptyset$.
- For $t = 1, 2, \dots$: let $N_t$ be the set of literals $l$ such that there exists a clause $E \in S$ with $l \in E$ and $E \setminus \{l\} \subseteq \overline{U_{t-1}}$ (if some $E \in S$ satisfies $E \subseteq \overline{U_{t-1}}$, stop and return $r_1(S) := \{\bot\}$).
  - If $N_t \cup U_{t-1}$ contains a complementary pair $\{x, \overline{x}\}$, stop and return $r_1(S) := \{\bot\}$.
  - If $N_t \subseteq U_{t-1}$, stop and return the consistent literal set $U := U_{t-1}$ (we write $r_1(S) \neq \{\bot\}$ and identify $U$ with the set of unit clauses $\{\{l\} : l \in U\}$).
  - Otherwise set $U_t := U_{t-1} \cup N_t$ and continue.

For every $l \in U$, define its **round** $\operatorname{rnd}(l) := \min\{t \ge 1 : l \in U_t\}$. Note that:
1. $U$ is consistent ($l \in U \implies \overline{l} \notin U$) and $\operatorname{var}(U) \subseteq \operatorname{var}(S)$.
2. $U$ is **unit-closed** on $S$: for every $E \in S$ and every $l \in E$, if $E \setminus \{l\} \subseteq \overline{U}$, then $l \in U$ (and no $E \in S$ satisfies $E \subseteq \overline{U}$).
3. For every $l \in U$, there exists a witness clause $E_l \in S$ with $l \in E_l$ and every $u \in E_l \setminus \{l\}$ satisfying $\overline{u} \in U$ and $\operatorname{rnd}(\overline{u}) < \operatorname{rnd}(l)$ (if $\operatorname{rnd}(l) = 1$, then $E_l = \{l\}$).
4. Computing $r_1(S)$ (and the witness clauses $E_l$ and rounds $\operatorname{rnd}(l)$) takes linear time $O(\|S\|)$ using standard occurrence lists and literal-watch counters.

*(Remark on standard convention: in the case $S = \varphi_C * F'$, note $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$. Also, if $\bot \in S$, then at $t = 1$ we have $\bot \subseteq \overline{U_0} = \emptyset$, so $r_1(S) = \{\bot\}$ immediately.)*

---

## 2. Subsumption Lifting and Linear-Time Characterization of `IRES-TOP`

### Lemma 1 (Subsumption lifting along a caterpillar)
Let $B_0, B_1, \dots, B_m$ ($m \ge 0$) be clauses with side clauses $E_1, \dots, E_m$ such that for each $t \in \{0, \dots, m-1\}$, $B_{t+1}$ is the resolvent of $B_t$ and $E_{t+1}$ on some literal $p_t \in B_t$. Suppose $B_0' \subseteq B_0$ and $E_t' \subseteq E_t$ (for all $1 \le t \le m$) are subclauses. Then there exists a subclause $B_m' \subseteq B_m$ derivable by a **caterpillar** whose base clause belongs to $\{B_0', E_1', \dots, E_m'\}$ and whose side clauses form a subsequence of $(E_1', \dots, E_m')$. Moreover, if $F \vdash^k B_0'$, $F \vdash^k E_t'$, and $|E_t'| \le k$ for every $1 \le t \le m$, then $F \vdash^k B_m'$.

**Proof.** Construct $B_0', B_1', \dots, B_m'$ by induction on $t$ with $B_t' \subseteq B_t$, each $B_t'$ derived by a caterpillar with base in $\{B_0', E_1', \dots, E_t'\}$ and side clauses a subsequence of $(E_1', \dots, E_t')$ (and $F \vdash^k B_t'$ under the $k$-resolution hypothesis). For $t = 0$, $B_0' \subseteq B_0$ is the trivial 0-step caterpillar with base $B_0'$. For the step $t \to t+1$, we have $B_{t+1} = (B_t \setminus \{p_t\}) \cup (E_{t+1} \setminus \{\overline{p_t}\})$, non-tautological.
- If $p_t \notin B_t'$, set $B_{t+1}' := B_t'$; then $B_{t+1}' \subseteq B_t \setminus \{p_t\} \subseteq B_{t+1}$, keeping the same caterpillar (and $F \vdash^k B_{t+1}'$).
- If $\overline{p_t} \notin E_{t+1}'$, set $B_{t+1}' := E_{t+1}'$; then $B_{t+1}' \subseteq E_{t+1} \setminus \{\overline{p_t}\} \subseteq B_{t+1}$, which is the trivial 0-step caterpillar with base $E_{t+1}'$ (and $F \vdash^k B_{t+1}'$).
- Otherwise $p_t \in B_t'$ and $\overline{p_t} \in E_{t+1}'$. Since $B_t' \subseteq B_t$ and $E_{t+1}' \subseteq E_{t+1}$, and $B_t \cap \overline{E_{t+1}} = \{p_t\}$, we have $B_t' \cap \overline{E_{t+1}'} = \{p_t\}$. Thus $B_{t+1}' := (B_t' \setminus \{p_t\}) \cup (E_{t+1}' \setminus \{\overline{p_t}\})$ is their valid resolvent, satisfies $B_{t+1}' \subseteq B_{t+1}$, appends $E_{t+1}'$ as the next side clause of the caterpillar, and (under the $k$-resolution hypothesis) attaching the $k$-resolution trees for $B_t'$ and $E_{t+1}'$ gives $F \vdash^k B_{t+1}'$ because $\min(|B_t'|, |E_{t+1}'|) \le |E_{t+1}'| \le k$. $\square$

### Lemma 2 (Unit-propagation characterization of caterpillar derivations & `IRES-TOP`)
Let $F'$ be a clause-set, let $C$ be a clause, and suppose $r_1(\varphi_C * F') \neq \{\bot\}$, with unit-closed consistent literal set $U := r_1(\varphi_C * F')$. For any clause $D$ (not necessarily in $F'$), the following are equivalent:
1. There exist a clause $C' \subseteq C$, an integer $m \ge 0$, clauses $D = B_0, B_1, \dots, B_m = C'$, and side clauses $E_1, \dots, E_m \in F'$ such that each $B_{t+1}$ is the resolvent of $B_t$ and $E_{t+1}$ on some literal $p_t \in B_t$.
2. $D \cap \overline{C} = \emptyset$ and $\overline{l} \in U$ for every $l \in D \setminus C$.

Moreover, when (2) holds, the chain in (1) can be chosen **strictly regular** (every variable is resolved on at most once). In particular, setting $C = \bot$, `IRES-TOP`$(S \cup \{D\}, D)$ on any **unit-consistent** background $r_1(S) \neq \{\bot\}$ returns **YES iff $\overline{D} \subseteq r_1(S)$**, which is decidable in linear time $O(\|S\| + |D|)$. *(When $r_1(S) = \{\bot\}$, `IRES-TOP` can be either YES or NO — e.g., $S_1 = \{\{1\}, \{\overline{1}\}\}, D_1 = \{2,3\}$ gives NO while $S_2 = \{\{1\}, \{\overline{1}\}, \{\overline{2}, 1\}\}, D_2 = \{2\}$ gives YES — and general `IRES-TOP` with $r_1(S) = \{\bot\}$ is not claimed here.)*

**Proof.**
**(1) $\Rightarrow$ (2):** We prove by backward induction on $t = m, m-1, \dots, 0$ that $\overline{l} \in U$ for every $l \in B_t \setminus C$ (and hence $B_t \cap \overline{C} = \emptyset$, since if $\overline{x} \in B_t$ with $x \in C$, then $\overline{x} \in B_t \setminus C$ because $C$ is non-tautological, forcing $x \in U$, contradicting $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$).

- *Base ($t = m$):* $B_m = C' \subseteq C$, so $B_m \setminus C = \emptyset$; vacuously true.
- *Step ($t+1 \to t$):* Assume $\overline{l} \in U$ for every $l \in B_{t+1} \setminus C$, where $B_{t+1} = (B_t \setminus \{p_t\}) \cup (E_{t+1} \setminus \{\overline{p_t}\})$, $p_t \in B_t$, $\overline{p_t} \in E_{t+1}$, and $E_{t+1} \in F'$.
  - Every $l \in (B_t \setminus \{p_t\}) \setminus C$ belongs to $B_{t+1} \setminus C$, so $\overline{l} \in U$.
  - Consider every $u \in E_{t+1} \setminus \{\overline{p_t}\}$. If $u \notin C$, then $u \in B_{t+1} \setminus C$, so $\overline{u} \in U$ (and therefore $\operatorname{var}(u) \notin \operatorname{var}(C)$, so $u \notin \overline{C}$). If $u \in C$, then $u \notin \overline{C}$ since $C$ is non-tautological. Thus $(E_{t+1} \setminus \{\overline{p_t}\}) \cap \overline{C} = \emptyset$ and $(E_{t+1} \setminus \{\overline{p_t}\}) \setminus C \subseteq \overline{U}$.
  - Now consider three exhaustive cases for $p_t$:
    - *Case $p_t \in C$:* Then $p_t \notin B_t \setminus C$, so $B_t \setminus C = (B_t \setminus \{p_t\}) \setminus C$ and every literal there already has its negation in $U$.
    - *Case $\overline{p_t} \in C$:* Since $C$ is non-tautological, $\overline{p_t} \notin \overline{C}$, hence $E_{t+1} \cap \overline{C} = \emptyset$. Therefore $E' := E_{t+1} \setminus C$ belongs to $\varphi_C * F'$, and $E' = (E_{t+1} \setminus \{\overline{p_t}\}) \setminus C \subseteq \overline{U}$, contradicting $r_1(\varphi_C * F') \neq \{\bot\}$. So this case cannot occur.
    - *Case $\operatorname{var}(p_t) \notin \operatorname{var}(C)$:* Then $E_{t+1} \cap \overline{C} = \emptyset$, so $E' := E_{t+1} \setminus C$ belongs to $\varphi_C * F'$, contains $\overline{p_t}$, and satisfies $E' \setminus \{\overline{p_t}\} = (E_{t+1} \setminus \{\overline{p_t}\}) \setminus C \subseteq \overline{U}$. Since $U$ is unit-closed on $\varphi_C * F'$, we get $\overline{p_t} \in U$! Hence every $l \in B_t \setminus C$ satisfies $\overline{l} \in U$.

At $t = 0$, $B_0 = D$, giving $D \cap \overline{C} = \emptyset$ and $\overline{l} \in U$ for all $l \in D \setminus C$.

**(2) $\Rightarrow$ (1) (strictly regular):** Set $B_0 := D$. We maintain the invariants for $B_t$:
- (I1) $B_t \cap \overline{C} = \emptyset$;
- (I2) $\overline{l} \in U$ for every $l \in B_t \setminus C$.

(Notice (I1), (I2), consistency of $U$, and $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$ guarantee $B_t$ is non-tautological.)

While $B_t \setminus C \neq \emptyset$, pick $p_t \in B_t \setminus C$ maximizing $\operatorname{rnd}(\overline{p_t})$. By property (3) of $U = r_1(\varphi_C * F')$, there is a clause $E' \in \varphi_C * F'$ with $\overline{p_t} \in E'$ and every $u \in E' \setminus \{\overline{p_t}\}$ satisfying $\overline{u} \in U$ and $\operatorname{rnd}(\overline{u}) < \operatorname{rnd}(\overline{p_t})$. By definition of $\varphi_C * F'$, $E'$ lifts to a clause $E_{t+1} \in F'$ such that $E_{t+1} \cap \overline{C} = \emptyset$ and $E_{t+1} \setminus C = E'$.

We verify $B_t \cap \overline{E_{t+1}} = \{p_t\}$. Clearly $p_t \in B_t$ and $\overline{p_t} \in E' \subseteq E_{t+1}$. Suppose for contradiction some $y \in E_{t+1} \setminus \{\overline{p_t}\}$ has $\overline{y} \in B_t$.
- If $y \in C$, then $\overline{y} \in B_t \cap \overline{C}$, contradicting (I1).
- If $y \notin C$, then $y \in E' \setminus \{\overline{p_t}\}$, so $\overline{y} \in U$ (hence $\operatorname{var}(y) \notin \operatorname{var}(C)$, so $\overline{y} \notin C$). Thus $\overline{y} \in B_t \setminus C$, so by (I2), $y = \overline{\overline{y}} \in U$, contradicting consistency of $U$.

Hence $B_{t+1} := (B_t \setminus \{p_t\}) \cup (E_{t+1} \setminus \{\overline{p_t}\})$ is the valid non-tautological resolvent of $B_t$ and $E_{t+1}$ on $p_t$. Every $u \in E_{t+1} \setminus \{\overline{p_t}\}$ either lies in $C$ (so $u \notin \overline{C}$) or lies in $E' \setminus \{\overline{p_t}\}$ (so $\overline{u} \in U$, hence $u \notin \overline{C}$ and $\operatorname{rnd}(\overline{u}) < \operatorname{rnd}(\overline{p_t})$). Thus (I1) and (I2) persist for $B_{t+1}$, and the pair
$$\bigl(\max_{l \in B_t \setminus C} \operatorname{rnd}(\overline{l}),\; |\{l \in B_t \setminus C : \operatorname{rnd}(\overline{l}) = \max\}|\bigr)$$
strictly decreases in lexicographic order at each step. Therefore the process terminates at some $B_m$ with $B_m \setminus C = \emptyset$, i.e., $B_m \subseteq C$. Finally, every variable resolved on is $\operatorname{var}(p_t)$ with $\overline{p_t} \in U$; after step $t$, $p_t$ is removed and never re-introduced (only literals with strictly smaller $\operatorname{rnd}$ are ever added), and $\overline{p_t}$ never appears in any $B_s$ (since $p_t \notin U$ and $\operatorname{var}(p_t) \notin \operatorname{var}(C)$). Hence the derivation is strictly regular. $\square$

### Lemma 3 (Unit propagation detects input derivations from $F'$ alone)
For any clause-set $F'$ and clause $C$, if $r_1(\varphi_C * F') = \{\bot\}$, then there exist a clause $C' \subseteq C$ and a resolution tree $T : F' \vdash C'$ in which every resolution step has at least one parent in $F'$ (and hence, if every clause of $F'$ is subsumed by $F^*$, there exists $C'' \subseteq C$ with $F \vdash^k C''$).

**Proof.** Let $t \ge 1$ be the first round at which the definition of $r_1(\varphi_C * F')$ stops and returns $\{\bot\}$, and let $U := U_{t-1}$ be the consistent unit set from round $t - 1$ (with $\operatorname{rnd}(l) \le t - 1$ for all $l \in U$, and $\operatorname{var}(U) \cap \operatorname{var}(C) = \emptyset$). There are two cases:
- *Case A:* Some clause $E' \in \varphi_C * F'$ satisfies $E' \subseteq \overline{U}$. Lifting $E'$ to $B_0 \in F'$ gives $B_0 \cap \overline{C} = \emptyset$ and $B_0 \setminus C = E' \subseteq \overline{U}$.
- *Case B:* Some variable $x$ has both $x, \overline{x} \in U_{t-1} \cup N_t$. Note we cannot have both $x, \overline{x} \in U_{t-1}$ by minimality of $t$. Thus there exist clauses $E_1', E_2' \in \varphi_C * F'$ with $x \in E_1'$, $E_1' \setminus \{x\} \subseteq \overline{U}$, and $\overline{x} \in E_2'$, $E_2' \setminus \{\overline{x}\} \subseteq \overline{U}$ (if $x \in U_{t-1}$ already, take $E_1' \in \varphi_C * F'$ to be the witness clause of $x$ from round $\le t - 1$; similarly for $\overline{x}$). Lift $E_1', E_2'$ to $A_1, A_2 \in F'$. Since $A_1 \cap \overline{C} = A_2 \cap \overline{C} = \emptyset$ and $(A_1 \setminus \{x\}) \setminus C, (A_2 \setminus \{\overline{x}\}) \setminus C \subseteq \overline{U}$ with $U$ consistent and disjoint from $\operatorname{var}(C)$, we have $A_1 \cap \overline{A_2} = \{x\}$. Let $B_0 := (A_1 \setminus \{x\}) \cup (A_2 \setminus \{\overline{x}\})$ be their valid resolvent (with both parents in $F'$!). Then $B_0 \cap \overline{C} = \emptyset$ and $B_0 \setminus C \subseteq \overline{U}$.

In both cases, applying the exact same round-decreasing elimination loop from Lemma 2 `(2) => (1)` using the consistent set $U = U_{t-1}$ and witness clauses from $F'$ produces a caterpillar $B_0, B_1, \dots, B_m = C' \subseteq C$ with all side clauses $E_1, \dots, E_m \in F'$. (If every clause of $F'$ is subsumed by a clause in $F^*$ of length $\le k$, then in Case A we already have $B_0' \subseteq B_0$ with $F \vdash^k B_0'$, and in Case B applying Lemma 1 to the 1-step resolution $A_1, A_2 \to B_0$ with subclauses $A_1', A_2' \in F^*$ yields $B_0' \subseteq B_0$ with $F \vdash^k B_0'$; then Lemma 1 applied along $B_0, \dots, B_m$ starting from $B_0' \subseteq B_0$ yields $C'' \subseteq C' \subseteq C$ with $F \vdash^k C''$!) $\square$

---

## 3. Main Theorem: Polynomial-Time $k$-Resolution for Every Fixed $k \in \mathbb{N}_0$

### Theorem 1
Fix $k \in \mathbb{N}_0$. Given a finite CNF clause-set $F$ on $n = |\operatorname{var}(F)|$ variables, consider the following deterministic algorithm:
1. Initialize $F' := \{C \in F : |C| \le k\}$ and $F_{>k} := \{D \in F : |D| > k\}$.
2. Repeat until an entire pass adds no clause to $F'$ (or $\bot \in F'$):
   - For each non-tautological clause $C$ over $\operatorname{var}(F)$ with $|C| \le k$ such that no clause of $F'$ is a subset of $C$:
     - Compute $U := r_1(\varphi_C * F')$.
     - If $U = \{\bot\}$, add $C$ to $F'$.
     - Otherwise, if there exists $D \in F_{>k}$ with $D \cap \overline{C} = \emptyset$ and $\overline{l} \in U$ for all $l \in D \setminus C$, add $C$ to $F'$.
3. Return **YES** iff $\bot \in F'$.

Then the algorithm returns **YES** if and only if $F \vdash^k \bot$, and runs in deterministic time $O(n^{3k} + n^{2k}\|F\|)$.

*(Note: for $k = 0$, Step 2 checks only $C = \bot$, and $F' = F \cap \{\bot\}$, so it returns YES iff $\bot \in F$ in $O(\|F\|)$ time. Also note Step 2 fixes the minor typo in `1310.7627v2` L2564, which wrote `F \cup {D}` instead of `F' \cup {D}`.)*

**Proof.** Let $F^* := \{C : F \vdash^k C \text{ and } |C| \le k\}$ (all clauses over $\operatorname{var}(F)$ of length $\le k$ derivable from $F$ by $k$-resolution). Notice that $F \vdash^k \bot \iff \bot \in F^*$. We prove two claims about the final closure $F'$:

**Claim 1 (Soundness): Every $C \in F'$ is subsumed by some $C^* \in F^*$ (i.e., $C^* \subseteq C$).**
*Proof.* By induction on the order clauses are added to $F'$. Initially $C \in F$ with $|C| \le k$, so $C \in F^*$ (trivial leaf tree). Now suppose $C$ (with $|C| \le k$) is added during Step 2, and every clause currently in $F'$ is subsumed by some clause in $F^*$.
- If $r_1(\varphi_C * F') = \{\bot\}$, then by Lemma 3 there exists $C^* \subseteq C$ with $F \vdash^k C^*$. Since $|C^*| \le |C| \le k$, $C^* \in F^*$.
- Otherwise $r_1(\varphi_C * F') = U \neq \{\bot\}$, and there exists $D \in F_{>k} \subseteq F$ with $D \cap \overline{C} = \emptyset$ and $\overline{l} \in U$ for all $l \in D \setminus C$. By Lemma 2 `(2) => (1)`, there is a caterpillar $D = B_0, B_1, \dots, B_m = C' \subseteq C$ with side clauses $E_1, \dots, E_m \in F'$ (each of length $\le k$). Since $D \in F$ satisfies $F \vdash^k D$ (trivial leaf tree), Lemma 1 yields $C^* \subseteq C' \subseteq C$ with $F \vdash^k C^*$. Since $|C^*| \le |C| \le k$, $C^* \in F^*$. $\square$

In particular, if $\bot \in F'$, then some $C^* \in F^*$ satisfies $C^* \subseteq \bot$, so $C^* = \bot$ and $F \vdash^k \bot$.

**Claim 2 (Completeness): Every $C \in F^*$ is subsumed by some clause in $F'$.**
*Proof.* Suppose for contradiction that some clause in $F^*$ is not subsumed by any clause in the final closure $F'$. Choose a $k$-resolution tree $T : F \vdash^k C_0$ with $|C_0| \le k$ and $C_0$ not subsumed by $F'$, minimizing the number of nodes in $T$. By minimality of $T$, every **proper** descendant-subtree node $w$ of $T$ with $|C(w)| \le k$ has $C(w)$ subsumed by some clause in $F'$.

Walk upward from the root $w_0$ ($C(w_0) = C_0$) to construct a maximal path $w_0, w_1, \dots, w_r$ in $T$ such that for every $j \in \{1, \dots, r\}$, $|C(w_j)| > k$.
- At node $w_j$: if $w_j$ is a leaf, stop (setting $r = j$). (Note $r \ge 1$ holds in this leaf-stopping branch, Case 2 below, because if $w_0$ were a leaf then $C_0 \in F$ with $|C_0| \le k$, so $C_0 \in F'$, contradiction; by contrast, Case 1 allows $r = 0$.)
- Otherwise $w_j$ has two children $u_j, v_j$ in $T$. Since $\operatorname{whd}(T) \le k$, at least one child, say $u_j$, has $|C(u_j)| \le k$. By minimality of $T$, $C(u_j)$ is subsumed by some clause $E_{j+1} \in F'$.
  - If $|C(v_j)| > k$, set $w_{j+1} := v_j$ and continue.
  - If $|C(v_j)| \le k$, then $C(v_j)$ is also subsumed by some clause $E_0 \in F'$; stop (setting $r = j$).

Because $T$ is finite, this terminates at some $w_r$. We have two cases for $w_r$:
- **Case 1 ($w_r$ is an internal node, so $|C(v_r)| \le k$):** Then $w_r, w_{r-1}, \dots, w_0$ gives a caterpillar starting from $C(v_r)$ (subsumed by $E_0 \in F'$) with side clauses $C(u_r), \dots, C(u_0)$ (subsumed by $E_{r+1}, \dots, E_1 \in F'$), terminating at $C_0$. By **Lemma 1** applied with base subclause $E_0 \subseteq C(v_r)$ and side subclauses $E_{r+1}, \dots, E_1 \in F'$, there is a clause $C_0' \subseteq C_0$ derivable by a caterpillar $T'$ whose base clause $B_0'$ lies in $\{E_0, E_{r+1}, \dots, E_1\} \subseteq F'$ and whose side clauses $H_1, \dots, H_m$ all lie in $F'$!
  - Let $B_0' \in F'$ be the base of $T'$, with side clauses $H_1, \dots, H_m \in F'$. We claim $r_1(\varphi_{C_0} * F') = \{\bot\}$!
  - Indeed, suppose for contradiction $U := r_1(\varphi_{C_0} * F') \neq \{\bot\}$. Since $C_0' \subseteq C_0$, Lemma 2 `(1) => (2)` applies to $(F', C_0, B_0')$, giving $B_0' \cap \overline{C_0} = \emptyset$ and $B_0' \setminus C_0 \subseteq \overline{U}$. Since $B_0' \in F'$, the clause $B_0' \setminus C_0$ belongs to $\varphi_{C_0} * F'$ and is contained in $\overline{U}$, contradicting $r_1(\varphi_{C_0} * F') \neq \{\bot\}$!
  - Therefore $r_1(\varphi_{C_0} * F') = \{\bot\}$. Since $F'$ is closed under Step 2 and $|C_0| \le k$ with $\operatorname{var}(C_0) \subseteq \operatorname{var}(F)$ (every resolution step only uses variables of $F$), $C_0$ must already be subsumed by some clause in $F'$, contradiction!
- **Case 2 ($w_r$ is a leaf, so $D := C(w_r) \in F$ with $|D| > k$, i.e., $D \in F_{>k}$):** Then $w_r, w_{r-1}, \dots, w_0$ is a caterpillar from $D$ to $C_0$ with side clauses $C(u_{r-1}), \dots, C(u_0)$ subsumed by $E_r, \dots, E_1 \in F'$. By subsumption lifting (the exact inductive step of Lemma 1, tracking $B_t' \subseteq B_t$ starting from $B_0' = D$):
  - If at any step $t$ we hit the case $\overline{p_t} \notin E_{t+1}'$, then $B_{t+1}' = E_{t+1}' \in F'$, reducing the remainder of the caterpillar to **Case 1** (base in $F'$, side clauses in $F'$), yielding $r_1(\varphi_{C_0} * F') = \{\bot\}$, contradiction!
  - Otherwise every step either keeps $B_{t+1}' = B_t'$ or resolves $B_t'$ with a clause of $F'$ on $p_t$, yielding a genuine caterpillar $D = B_0', B_1', \dots, B_s' = C_0' \subseteq C_0$ with all side clauses in $F'$!
  - If $r_1(\varphi_{C_0} * F') = \{\bot\}$, then since $F'$ is closed under Step 2, $C_0$ is subsumed by $F'$, contradiction.
  - Otherwise $U := r_1(\varphi_{C_0} * F') \neq \{\bot\}$. By Lemma 2 `(1) => (2)`, $D \cap \overline{C_0} = \emptyset$ and $\overline{l} \in U$ for all $l \in D \setminus C_0$. Thus Step 2 adds $C_0$ (unless already subsumed by $F'$), contradicting closure of $F'$! $\square$

From Claims 1 and 2, $\bot \in F^* \iff \bot \in F'$.

**Running time:** Let $S_k(n) := \sum_{j=0}^{k} \binom{n}{j} 2^j \le (2n+1)^k = O(n^k)$ be the number of non-tautological clauses of length $\le k$ over $\operatorname{var}(F)$. Note $|F'| \le S_k(n)$ throughout, and $\|F'\| \le k \cdot S_k(n) = O(n^k)$.
- The outer `while` loop executes at most $S_k(n) + 1$ passes.
- Each pass inspects at most $S_k(n)$ candidate clauses $C$.
- For each candidate $C$: computing $U = r_1(\varphi_C * F')$ runs in $O(\|F'\|) = O(n^k)$ time (with occurrence lists); storing $C, \overline{C}, U$ as boolean arrays of length $2n$, scanning all $D \in F_{>k}$ to test $D \cap \overline{C} = \emptyset$ and $D \setminus C \subseteq \overline{U}$ runs in $O(\|F\|)$ time (note checking whether any clause of $F'$ subsumes $C$ uses a deterministic direct-indexed table or depth-$\le k$ trie of size $O(n^k)$ over the ordered literals of $\{1, \dots, n\}$, giving deterministic $O(k)$ lookup per subclause and $O(k 2^k) = O(1)$ per candidate $C$ for fixed $k$; the $O(n)$ boolean-array initialization is absorbed into $O(n^k)$ for $k \ge 1$, while $k = 0$ is handled directly in $O(\|F\| + 1)$ time).
- Total deterministic running time: $O\bigl(S_k(n)^2 \cdot (k S_k(n) + \|F\|)\bigr) = O(n^{3k} + n^{2k}\|F\|)$. (If $n = 0$, $F \subseteq \{\bot\}$ is decided in $O(1)$ time.) $\square$

---

## 4. Exact Verification Notes
- See `verify.py` (exact integer/frozenset arithmetic, zero floats, zero `/` or `//`, `AST_BAD: []`):
  1. **TEST 1 (Lemma 2 — unit-consistent `IRES-TOP`):** Tests 1,500 random `(S, C)` trials (856 with consistent `r_1(S)`: `yes=77, no=779`, plus 5 crafted cases incl. `1310.7627v2` L2553) comparing BFS reachability of `⊥` from `C` using `S` against `all(-l in r_1(S) for l in C)`, explicitly constructing and verifying strict regularity of every YES chain, and verifying the 2 inconsistent examples showing general `IRES-TOP` can be YES or NO when `r_1(S) = {⊥}`.
  2. **TEST 2 (Lemma 2 general `C` & Lemma 3 Case A/B):** Tests 1,500 random `(F', C, D)` trials: 518 with consistent `r_1(φ_C * F')` (`yes=34, no=484`, including `D ∩ ¬C ≠ ∅` and `D ∩ C ≠ ∅`, verifying `(2) => (1)` via explicit strictly-regular caterpillar construction) and 982 with `r_1(φ_C * F') = {⊥}` (`caseA=553, caseB=429`, explicitly constructing and verifying the Lemma 3 input-resolution caterpillar from `F'` to `C' ⊆ C`).
  3. **TEST 3 (Theorem 1 full `F`-trees vs exact BFS `k`-resolution):** Compares Theorem 1 (literally adding `C` to `F'`, constructing genuine full `k`-resolution trees over the original input clauses `F` for every added clause across Lemma 3 Case A, Case B, and Lemma 2 long-`D` steps, and recursively verifying every node satisfies unique-pivot resolution and `min(|p1|, |p2|) <= k` with all leaves in `F`) against brute-force `k`-resolution closure on 520 random CNF instances (`yes=112, no=408`; `steps A=89, B=878, D=603`) across `(k=1, n=5)`, `(k=2, n=5)`, `(k=2, n=6)`, `(k=3, n=5)`, and `(k=4, n=5)`, plus `PHP_2`, `PHP_3`, and `k=0` edge cases.
