# Exact $\mathrm{W}[1]$-Completeness of $\mathcal{SP}_=(\mathcal{H})$

**Source:** Zbigniew Lonc and Mirosław Truszczyński, *"Fixed-parameter complexity of semantics for logic programs"*, `arXiv:cs/0107027v2` (July 2001; *ICLP 2001*, `doi:10.1007/3-540-45635-x_21`; *ACM Trans. Comput. Logic* **4**(1):91–119, Jan. 2003, `doi:10.1145/601775.601779`), Table 2, Theorem `\ref{tw14}`, and Introduction (`L379–380, L404–407, L483–486, L1523–1532`).

---

## 1. Definitions and Statement

Following `cs/0107027v2` (`L506–622`):

- A finite propositional **Horn logic program** $P$ is a finite set (or collection) of rules $r$ of the form
  $$p \leftarrow q_1, \dots, q_m \qquad (m \ge 0),$$
  with head $h(r) := p$ and body $b(r) := \{q_1, \dots, q_m\}$ (a finite set of atoms; duplicate atoms in a rule body are ignored). Let $\mathrm{At}(P)$ be the finite set of all atoms appearing in $P$. (A rule with $b(r) = \emptyset$ is a *fact*.)
- A set $M \subseteq \mathrm{At}(P)$ is a **model** of $P$ iff for every $r \in P$, $b(r) \subseteq M \implies h(r) \in M$.
- A set $M \subseteq \mathrm{At}(P)$ is a **supported model** of $P$ iff it is a model of the Clark completion
  $$\mathrm{comp}(P) = \left\{ p \Leftrightarrow \bigvee \{ \textstyle\bigwedge_{q \in b(r)} q : r \in P,\ h(r) = p \} : p \in \mathrm{At}(P) \right\}$$
  (where an empty disjunction is $\bot$ and an empty conjunction is $\top$). Equivalently, $M \subseteq \mathrm{At}(P)$ is a supported model of $P$ iff:
  1. (**Model**) for every $r \in P$, if $b(r) \subseteq M$ then $h(r) \in M$; and
  2. (**Support**) for every $p \in M$, there exists $r \in P$ with $h(r) = p$ and $b(r) \subseteq M$.
- A **2-normalized formula** ($\mathcal{2N}$) is a finite CNF formula (conjunction of disjunctions of literals). The subclass $\mathcal{2N}_3$ consists of all $\mathcal{2N}$ formulas in which every clause has at most $3$ literals. The subclass $\mathcal{2N}^-$ consists of all antimonotone $\mathcal{2N}$ formulas (every literal is negated). As in `cs/0107027v2` (`L605–608`), models of a propositional formula $\Phi$ are subsets $M \subseteq \mathrm{At}(\Phi)$ of the atoms occurring in $\Phi$.
- For any class $\mathcal{C}$ of formulas (or programs), $\mathcal{M}_=(\mathcal{C})$ (resp. $\mathcal{SP}_=(\mathcal{C})$) is the parameterized decision problem (parameter $k \in \mathbb{Z}$): given $(\Phi, k)$ (resp. $(P, k)$), decide whether there is a model (resp. supported model) of size exactly $k$.

We use the standard $\mathrm{W}[1]$-completeness of $\mathcal{M}_=(\mathcal{2N}_3)$ and $\mathcal{M}_=(\mathcal{2N}^-)$ (Downey & Fellows 1997; cited verbatim as `cs/0107027v2` Theorem `\ref{t-l}`). A parameterized many-one reduction (FPT reduction) maps an instance $(P, k)$ to an instance $(\Phi_P, k')$ such that $k' = g(k)$ depends only on $k$, the construction runs in time $f(k) \cdot \|(P, k)\|^c$ for a computable function $f$ and constant $c$ independent of $k$, and $(P, k)$ is a YES-instance iff $(\Phi_P, k')$ is a YES-instance.

> **Theorem 1.** *The parameterized problem $\mathcal{SP}_=(\mathcal{H})$ is $\mathrm{W}[1]$-complete.*

*(We note that `cs/0107027v2` uses exact-size parameters $k \ge 0$; for completeness we also handle $k < 0$ cleanly by outputting a trivial NO-instance.)*

---

## 2. Proof of $\mathrm{W}[1]$-Hardness

Lonc & Truszczyński proved $\mathrm{W}[1]$-hardness in `cs/0107027v2` Theorem `\ref{tw14}` (`L1523–1532`). For self-containment, we reproduce the exact reduction from $\mathcal{M}_=(\mathcal{2N}^-)$:

Given $(\Phi, k)$ with $\Phi \in \mathcal{2N}^-$:
- If $k < 0$ or $k > |\mathrm{At}(\Phi)|$, output a fixed NO-instance (e.g., $P = \{a \leftarrow \emptyset\}$, $k' = 0$).
- Otherwise ($0 \le k \le |\mathrm{At}(\Phi)|$), introduce $k + 1$ fresh atoms $a_0, \dots, a_k \notin \mathrm{At}(\Phi)$. For each clause $C = \neg x_1 \vee \cdots \vee \neg x_p$ of $\Phi$ ($p \ge 0$), let $r_C := (a_0 \leftarrow x_1, \dots, x_p)$. Define
  $$P_\Phi := \{r_C : C \in \Phi\} \;\cup\; \{a_i \leftarrow a_j : 0 \le i, j \le k,\ i \neq j\} \;\cup\; \{x \leftarrow x : x \in \mathrm{At}(\Phi)\},$$
  with parameter $k' := k$.

This is a Horn program constructed in $O(|\Phi| + k^2)$ time.
- ($\Rightarrow$) If $M \subseteq \mathrm{At}(\Phi)$ is a model of $\Phi$ with $|M| = k$, then $M \subseteq \mathrm{At}(P_\Phi)$ contains no $a_i$, so every rule $a_i \leftarrow a_j$ is satisfied; for each $C = \neg x_1 \vee \cdots \vee \neg x_p \in \Phi$, $M \models C$ gives $\{x_1, \dots, x_p\} \not\subseteq M$, so $r_C$ is satisfied (note if $p = 0$, no model $M$ exists); and every $x \in M$ is supported by $x \leftarrow x \in P_\Phi$. Thus $M$ is a supported model of $P_\Phi$ of size $k$.
- ($\Leftarrow$) If $M \subseteq \mathrm{At}(P_\Phi)$ is a supported model of $P_\Phi$ with $|M| = k$, then $M \cap \{a_0, \dots, a_k\} = \emptyset$: otherwise, if $a_i \in M$, the rules $a_j \leftarrow a_i$ ($j \neq i$) force $\{a_0, \dots, a_k\} \subseteq M$, contradicting $|M| = k$. Hence $M \subseteq \mathrm{At}(\Phi)$. For every $C = \neg x_1 \vee \cdots \vee \neg x_p \in \Phi$, since $a_0 \notin M$ and $M$ satisfies $r_C$, we have $\{x_1, \dots, x_p\} \not\subseteq M$, so $M \models C$. Thus $M$ is a model of $\Phi$ of size $k$.

*(For $k = 0$, $a_0$ is present and has no clique rules; if $\Phi$ contains an empty clause $C$, $r_C = (a_0 \leftarrow \emptyset)$ forces $a_0 \in M$, contradiction; otherwise $M = \emptyset$ satisfies both $\Phi$ and $\mathrm{comp}(P_\Phi)$.)* $\square$

---

## 3. Proof of $\mathrm{W}[1]$-Membership

We give an explicit FPT many-one reduction from $\mathcal{SP}_=(\mathcal{H})$ to $\mathcal{M}_=(\mathcal{2N}_3)$.

### 3.1. Preprocessing and Easy Boundary Cases

Let $(P, k)$ be an instance of $\mathcal{SP}_=(\mathcal{H})$, and let $V := \mathrm{At}(P)$ with $n := |V|$.
First convert every rule body to a set $b(r) \subseteq V$ (eliminating duplicate literals in bodies) and eliminate duplicate rules. For each $S \subseteq V$ with $|S| \le \max(0, k)$, define its **head set**
$$H(S) := \{ h \in V : (h \leftarrow S) \in P \}.$$
Notice that $H(\emptyset)$ is the set of all facts in $P$, and every model $M$ of $P$ satisfies $H(\emptyset) \subseteq M$.

Fix two trivial gadgets of $\mathcal{M}_=(\mathcal{2N}_3)$:
- $\Phi_{\mathrm{NO}} := (c) \wedge (\neg c)$ with $k' = 1$ (unsatisfiable, hence no model of size $1$).
- $\Phi_{\mathrm{YES}} := (c)$ with $k' = 1$ (unique model $\{c\}$ of size $1$).

Handle boundary cases directly in polynomial time:
1. If $k < 0$ or $k > n$: output $(\Phi_{\mathrm{NO}}, 1)$. (Every supported model satisfies $0 \le |M| \le n$.)
2. If $k = 0$: output $(\Phi_{\mathrm{YES}}, 1)$ if $H(\emptyset) = \emptyset$, else $(\Phi_{\mathrm{NO}}, 1)$. (The empty set $\emptyset$ is vacuously supported and satisfies all rules with nonempty bodies; it satisfies all facts iff $H(\emptyset) = \emptyset$.)
3. If $k = n$: output $(\Phi_{\mathrm{YES}}, 1)$ if every $x \in V$ appears as the head of at least one rule in $P$, else $(\Phi_{\mathrm{NO}}, 1)$. (The full set $V$ is always a model of $P$, and is supported iff every atom has at least one rule with it as head.)
4. If $k = 1$: check each singleton $\{a\}$ ($a \in V$) in $O(|P|)$ time for whether $H(\emptyset) \subseteq \{a\}$, $H(\{a\}) \subseteq \{a\}$, and $a \in H(\emptyset) \cup H(\{a\})$ (any rule with $|b(r)| \ge 2$ satisfies $b(r) \not\subseteq \{a\}$). Output $(\Phi_{\mathrm{YES}}, 1)$ if some $a$ succeeds, else $(\Phi_{\mathrm{NO}}, 1)$.
5. If $|H(\emptyset)| > k$: output $(\Phi_{\mathrm{NO}}, 1)$. (Every model contains $H(\emptyset)$.)

### 3.2. Main Construction ($2 \le k < n$ and $|H(\emptyset)| \le k$)

Let $P' := \{ r \in P : |b(r)| \le k \}$ (after body deduplication).

> **Lemma 1.** *For every $M \subseteq V$ with $|M| = k$, $M$ is a supported model of $P$ iff $M$ is a supported model of $P'$.*
>
> *Proof.* Every rule $r \in P \setminus P'$ has $|b(r)| > k = |M|$, so $b(r) \not\subseteq M$. Thus $r$ is neither violated by $M$ nor able to support any atom of $M$. *(Note: the atom set $V = \mathrm{At}(P)$ is retained unchanged in both the model and support checks.)* $\square$

Let $[k] := \{1, \dots, k\}$ and $\mathcal{K} := \{ I \subseteq [k] : I \neq \emptyset \}$, so $|\mathcal{K}| = 2^k - 1$.
Define the family of active rule bodies and its downward closure:
$$\mathcal{B} := \{ b(r) : r \in P' \}, \qquad \mathcal{B}^{\downarrow} := \{ S \subseteq V : \exists B \in \mathcal{B},\ S \subseteq B \}.$$
Notice that $S \in \mathcal{B} \iff (|S| \le k \text{ and } H(S) \neq \emptyset)$, and $\mathcal{B} \subseteq \mathcal{B}^{\downarrow}$. Moreover, since each $B \in \mathcal{B}$ has $|B| \le k$, we have $|\mathcal{B}| \le |P'|$ and $|\mathcal{B}^{\downarrow}| \le |P'| \cdot 2^k$.

For each $I \in \mathcal{K}$, define the set of injective maps from $I$ onto sets in $\mathcal{B}^{\downarrow}$:
$$T_I := \{ \vec{t} : I \to V \mid \vec{t} \text{ is injective and } \mathrm{img}(\vec{t}) \in \mathcal{B}^{\downarrow} \},$$
where $\mathrm{img}(\vec{t}) := \{ \vec{t}(i) : i \in I \}$. For each $B \in \mathcal{B}^{\downarrow}$ with $|B| = |I|$, there are exactly $|I|! \le k!$ injective maps $I \to B$, so
$$|T_I| \le |\mathcal{B}^{\downarrow}| \cdot k! \le |P'| \cdot 2^k \cdot k!.$$

Define the set of **valid support-and-closure patterns** $\mathcal{A}$ to consist of all pairs $\alpha = \big((I_j)_{j \in [k]}, (J_I)_{I \subseteq [k]}\big)$ such that:
- $I_j \subseteq [k]$ for every $j \in [k]$;
- $J_I \subseteq [k]$ for every $I \subseteq [k]$ (including $I = \emptyset$);
- $j \in J_{I_j}$ for every $j \in [k]$ *(support requirement)*; and
- $|J_\emptyset| = |H(\emptyset)|$ *(fact-set cardinality match)*.

Notice that $|\mathcal{A}| \le 2^{k^2} \cdot 2^{k \cdot 2^k}$ (a function of $k$ alone). Furthermore, $|\mathcal{A}| \ge 2$ since $2 \le k < n$ and $|H(\emptyset)| \le k$: choose any $J_\emptyset \subseteq [k]$ of size $|H(\emptyset)|$, set $I_j := \{j\}$ for all $j \in [k]$, set $J_I := \{j : I_j = I\}$ for all $I \in \mathcal{K} \setminus \{\{1\}\}$, and let $J_{\{1\}}$ be either $\{1\}$ or $\{1, 2\}$.

We build a $\mathcal{2N}_3$ formula $\Phi_P$ with parameter
$$k' := k + 2^k = 1 + k + (2^k - 1).$$

#### Variables of $\Phi_P$ (partitioned into $k'$ disjoint groups)

1. **Pattern selector group** $G_{\mathrm{pat}} := \{ s_\alpha : \alpha \in \mathcal{A} \}$ ($1$ group).
2. **Atom selector groups** $G_i := \{ v_{i, x} : x \in V \}$ for each $i \in [k]$ ($k$ groups).
3. **Subset tracker groups** $G_I := \{ u_{I, \vec{t}} : \vec{t} \in T_I \} \cup \{ z_I \}$ for each $I \in \mathcal{K}$ ($2^k - 1$ groups).

All variables are distinct, and the $1 + k + (2^k - 1) = k'$ groups partition the variable set.
*(To ensure $\mathrm{At}(\Phi_P)$ equals the full union of these groups under `cs/0107027v2`'s convention, note that $|\mathcal{A}| \ge 2$, $|V| = n \ge 3$, and for any $I \in \mathcal{K}$ with $T_I = \emptyset$ we add the tautological length-2 clause $(z_I \vee \neg z_I)$.)*

#### Clauses of $\Phi_P$ (every clause has length $1$, $2$, or $3$)

- **(C1) Group mutual exclusion (length $2$):** For every group $G \in \{G_{\mathrm{pat}}\} \cup \{G_i : i \in [k]\} \cup \{G_I : I \in \mathcal{K}\}$ and every pair of distinct variables $w, w' \in G$, add $(\neg w \vee \neg w')$.
- **(C2) Distinctness of selected atoms (length $2$):** For all distinct $i, j \in [k]$ and every $x \in V$, add $(\neg v_{i, x} \vee \neg v_{j, x})$.
- **(C3) Synchronization of $u_{I, \vec{t}}$ with $(v_{i, x})$ (lengths $2$ and $3$):**
  - *(C3a, soundness, length $2$):* For every $I \in \mathcal{K}$, $\vec{t} \in T_I$, and $i \in I$, add $(\neg u_{I, \vec{t}} \vee v_{i, \vec{t}(i)})$.
  - *(C3b, completeness base, length $2$):* For every $i \in [k]$ and every $\vec{t} = \{i \mapsto x\} \in T_{\{i\}}$, add $(\neg v_{i, x} \vee u_{\{i\}, \vec{t}})$.
  - *(C3c, completeness step, length $3$):* For every $I \in \mathcal{K}$ with $|I| \ge 2$ and every $\vec{t} \in T_I$, let $i_0 := \min(I)$, $I' := I \setminus \{i_0\}$, and $\vec{t}' := \vec{t}|_{I'}$. Since $\vec{t}$ is injective and $\mathrm{img}(\vec{t}') \subset \mathrm{img}(\vec{t}) \in \mathcal{B}^{\downarrow}$, downward closure guarantees $\vec{t}' \in T_{I'}$. Add $(\neg u_{I', \vec{t}'} \vee \neg v_{i_0, \vec{t}(i_0)} \vee u_{I, \vec{t}})$.
- **(C4) Fact-set match, per pattern $\alpha = ((I_j), (J_I)) \in \mathcal{A}$ (length $2$):** For every $j \in J_\emptyset$ and every $x \in V \setminus H(\emptyset)$, add $(\neg s_\alpha \vee \neg v_{j, x})$.
- **(C5) Head-set match, per pattern $\alpha = ((I_j), (J_I)) \in \mathcal{A}$ and $I \in \mathcal{K}$ (lengths $2$ and $3$):**
  - *(C5a, if $J_I = \emptyset$):* For every $\vec{t} \in T_I$ with $\mathrm{img}(\vec{t}) \in \mathcal{B}$, add $(\neg s_\alpha \vee \neg u_{I, \vec{t}})$.
  - *(C5b, if $J_I \neq \emptyset$):*
    - Add $(\neg s_\alpha \vee \neg z_I)$.
    - For every $\vec{t} \in T_I$:
      - if $\mathrm{img}(\vec{t}) \notin \mathcal{B}$ or $|H(\mathrm{img}(\vec{t}))| \neq |J_I|$, add $(\neg s_\alpha \vee \neg u_{I, \vec{t}})$;
      - else (so $\mathrm{img}(\vec{t}) \in \mathcal{B}$ and $|H(\mathrm{img}(\vec{t}))| = |J_I|$), for every $j \in J_I$ and every $y \in V \setminus H(\mathrm{img}(\vec{t}))$, add $(\neg s_\alpha \vee \neg u_{I, \vec{t}} \vee \neg v_{j, y})$.
- **(C6) Domain coverage (length $2$):** For every $I \in \mathcal{K}$ with $T_I = \emptyset$, add $(z_I \vee \neg z_I)$.

Every clause has at most $3$ literals, so $\Phi_P \in \mathcal{2N}_3$, and every variable of every group appears in $\Phi_P$ (since $|\mathcal{A}| \ge 2$, $n \ge 3$, and for $I \in \mathcal{K}$ either $T_I \neq \emptyset$ so every variable of $G_I$ appears in (C1), or $T_I = \emptyset$ so $z_I$ appears in (C6)).

### 3.3. Correctness

**($\Rightarrow$) Forward direction.** Suppose $P$ has a supported model $M \subseteq V$ with $|M| = k$. By Lemma 1, $M$ is a supported model of $P'$. Fix any enumeration $M = \{a_1, \dots, a_k\}$ with $a_1, \dots, a_k$ pairwise distinct.
- For each $j \in [k]$, since $M$ is supported in $P'$, choose a rule $r_j \in P'$ with $h(r_j) = a_j$ and $b(r_j) \subseteq M$, and define $I_j := \{ i \in [k] : a_i \in b(r_j) \} \subseteq [k]$.
- For each $I \subseteq [k]$, write $S_I := \{a_i : i \in I\}$. Since $M$ is a model of $P'$, we have $H(S_I) \subseteq M$. Define $J_I := \{ j \in [k] : a_j \in H(S_I) \}$.

Then for every $I \subseteq [k]$, $\{a_j : j \in J_I\} = H(S_I)$, and since $a_1, \dots, a_k$ are distinct, $|J_I| = |H(S_I)|$. In particular, $|J_\emptyset| = |H(\emptyset)|$. Moreover, for each $j \in [k]$, $S_{I_j} = b(r_j)$, so $a_j = h(r_j) \in H(S_{I_j})$ and hence $j \in J_{I_j}$. Thus $\alpha := ((I_j)_{j \in [k]}, (J_I)_{I \subseteq [k]}) \in \mathcal{A}$.

Define the assignment $M' \subseteq \mathrm{At}(\Phi_P)$ by selecting:
- $s_\alpha$ from $G_{\mathrm{pat}}$;
- $v_{i, a_i}$ from $G_i$ for each $i \in [k]$;
- from $G_I$ for each $I \in \mathcal{K}$: letting $\vec{t}_I : I \to S_I$ be $i \mapsto a_i$ (injective since $a_1, \dots, a_k$ are distinct), select $u_{I, \vec{t}_I}$ if $S_I \in \mathcal{B}^{\downarrow}$ (so $\vec{t}_I \in T_I$), and select $z_I$ if $S_I \notin \mathcal{B}^{\downarrow}$.

Since the $k'$ groups are disjoint and $M'$ contains exactly one element of each group, $|M'| = k' = k + 2^k$. We verify every clause family:
- **(C1):** Exactly one variable is chosen from each group. Satisfied.
- **(C2):** $a_1, \dots, a_k$ are pairwise distinct. Satisfied.
- **(C3a):** If $u_{I, \vec{t}} \in M'$, then $\vec{t} = \vec{t}_I$, so $v_{i, \vec{t}(i)} = v_{i, a_i} \in M'$ for all $i \in I$. Satisfied.
- **(C3b):** If $v_{i, x} \in M'$ and $\vec{t} = \{i \mapsto x\} \in T_{\{i\}}$, then $x = a_i$ and $S_{\{i\}} = \{a_i\} = \mathrm{img}(\vec{t}) \in \mathcal{B}^{\downarrow}$, so $u_{\{i\}, \vec{t}} = u_{\{i\}, \vec{t}_{\{i\}}} \in M'$. Satisfied.
- **(C3c):** If $u_{I', \vec{t}'} \in M'$ and $v_{i_0, \vec{t}(i_0)} \in M'$ for some $\vec{t} \in T_I$, then $\vec{t}'(i) = a_i$ for all $i \in I'$ and $\vec{t}(i_0) = a_{i_0}$, hence $\vec{t} = \vec{t}_I$. Since $\vec{t} \in T_I$, we have $S_I = \mathrm{img}(\vec{t}) \in \mathcal{B}^{\downarrow}$, so $u_{I, \vec{t}} = u_{I, \vec{t}_I} \in M'$. Satisfied.
- **(C4):** Only $s_\alpha$ is true in $G_{\mathrm{pat}}$. For any $j \in J_\emptyset$, $a_j \in H(S_\emptyset) = H(\emptyset)$, so no $v_{j, x}$ with $x \notin H(\emptyset)$ is in $M'$. Satisfied.
- **(C5a):** Only $s_\alpha$ is true in $G_{\mathrm{pat}}$. If $J_I = \emptyset$, then $H(S_I) = \emptyset$, so $S_I \notin \mathcal{B}$. If $u_{I, \vec{t}} \in M'$, then $\mathrm{img}(\vec{t}) = S_I \notin \mathcal{B}$, so no clause $(\neg s_\alpha \vee \neg u_{I, \vec{t}})$ applies. Satisfied.
- **(C5b):** Only $s_\alpha$ is true in $G_{\mathrm{pat}}$. If $J_I \neq \emptyset$, then $H(S_I) \neq \emptyset$, so $S_I \in \mathcal{B} \subseteq \mathcal{B}^{\downarrow}$, giving $z_I \notin M'$ (first clause satisfied). The unique true variable in $G_I$ is $u_{I, \vec{t}_I}$, which satisfies $\mathrm{img}(\vec{t}_I) = S_I \in \mathcal{B}$ and $|H(S_I)| = |J_I|$ (second clause satisfied). For every $j \in J_I$, the unique true variable in $G_j$ is $v_{j, a_j}$ with $a_j \in H(S_I)$ (third clause satisfied).
- **(C6):** Tautological. Satisfied.

Hence $M'$ is a model of $\Phi_P$ of size $k'$.

**($\Leftarrow$) Backward direction.** Suppose $M' \subseteq \mathrm{At}(\Phi_P)$ is a model of $\Phi_P$ with $|M'| = k'$.
By (C1), $|M' \cap G| \le 1$ for each of the $k'$ disjoint groups $G$ partitioning $\mathrm{At}(\Phi_P)$. Since $\sum_G |M' \cap G| = |M'| = k'$, we must have $|M' \cap G| = 1$ for **every** group $G$.

- Let $s_{\alpha^*}$ be the unique element of $M' \cap G_{\mathrm{pat}}$, where $\alpha^* = ((I_j)_{j \in [k]}, (J_I)_{I \subseteq [k]}) \in \mathcal{A}$.
- For each $i \in [k]$, let $v_{i, a_i}$ be the unique element of $M' \cap G_i$. By (C2), $a_1, \dots, a_k \in V$ are pairwise distinct. Set $M := \{a_1, \dots, a_k\} \subseteq V$, so $|M| = k$.
- For each $I \subseteq [k]$, write $S_I := \{a_i : i \in I\}$, and for $I \in \mathcal{K}$ define $\vec{t}_I : I \to S_I$ by $\vec{t}_I(i) := a_i$.

> **Claim 1 (Tracking completeness).** *For every $I \in \mathcal{K}$, if $S_I \in \mathcal{B}^{\downarrow}$, then $\vec{t}_I \in T_I$ and $u_{I, \vec{t}_I} \in M'$.*
>
> *Proof.* By induction on $|I| \ge 1$. Since $a_1, \dots, a_k$ are distinct, $\vec{t}_I$ is injective, so $S_I \in \mathcal{B}^{\downarrow}$ implies $\vec{t}_I \in T_I$.
> - *Base $|I| = 1$, $I = \{i\}$:* We have $v_{i, a_i} \in M'$, so clause (C3b) $(\neg v_{i, a_i} \vee u_{\{i\}, \vec{t}_{\{i\}}})$ forces $u_{\{i\}, \vec{t}_{\{i\}}} \in M'$.
> - *Step $|I| \ge 2$:* Let $i_0 := \min(I)$ and $I' := I \setminus \{i_0\} \in \mathcal{K}$. Since $S_{I'} \subset S_I \in \mathcal{B}^{\downarrow}$ and $\mathcal{B}^{\downarrow}$ is downward-closed, $S_{I'} \in \mathcal{B}^{\downarrow}$. By the inductive hypothesis, $u_{I', \vec{t}_{I'}} \in M'$. Since $v_{i_0, a_{i_0}} \in M'$ and $\vec{t}_I|_{I'} = \vec{t}_{I'}$, clause (C3c) $(\neg u_{I', \vec{t}_{I'}} \vee \neg v_{i_0, a_{i_0}} \vee u_{I, \vec{t}_I})$ forces $u_{I, \vec{t}_I} \in M'$. $\square$

> **Claim 2 (Exact head-set matching).** *For every $I \subseteq [k]$:*
> 1. *If $J_I = \emptyset$, then $H(S_I) = \emptyset$.*
> 2. *If $J_I \neq \emptyset$, then $H(S_I) = \{a_j : j \in J_I\}$.*
>
> *Proof.*
> - **Case $I = \emptyset$:** Since $\alpha^* \in \mathcal{A}$, $|J_\emptyset| = |H(\emptyset)|$. If $J_\emptyset = \emptyset$, then $|H(\emptyset)| = 0$, so $H(\emptyset) = \emptyset$. If $J_\emptyset \neq \emptyset$, then for every $j \in J_\emptyset$, since $s_{\alpha^*}, v_{j, a_j} \in M'$, clause (C4) forces $a_j \in H(\emptyset)$. Thus $\{a_j : j \in J_\emptyset\} \subseteq H(\emptyset)$. Because $a_1, \dots, a_k$ are distinct, $|\{a_j : j \in J_\emptyset\}| = |J_\emptyset| = |H(\emptyset)|$, and finiteness yields $H(\emptyset) = \{a_j : j \in J_\emptyset\}$.
> - **Case $I \in \mathcal{K}$ and $J_I = \emptyset$:** Suppose for contradiction that $H(S_I) \neq \emptyset$. Since $|S_I| = |I| \le k$, we have $S_I \in \mathcal{B} \subseteq \mathcal{B}^{\downarrow}$. By Claim 1, $u_{I, \vec{t}_I} \in M'$. Since $\mathrm{img}(\vec{t}_I) = S_I \in \mathcal{B}$ and $s_{\alpha^*} \in M'$, clause (C5a) $(\neg s_{\alpha^*} \vee \neg u_{I, \vec{t}_I})$ is falsified, a contradiction. Hence $H(S_I) = \emptyset$.
> - **Case $I \in \mathcal{K}$ and $J_I \neq \emptyset$:** Since $s_{\alpha^*} \in M'$, clause (C5b) $(\neg s_{\alpha^*} \vee \neg z_I)$ ensures $z_I \notin M'$. Because $|M' \cap G_I| = 1$, there exists $\vec{t} \in T_I$ with $u_{I, \vec{t}} \in M'$. For each $i \in I$, clause (C3a) $(\neg u_{I, \vec{t}} \vee v_{i, \vec{t}(i)})$ forces $v_{i, \vec{t}(i)} \in M'$; since $M' \cap G_i = \{v_{i, a_i}\}$, we get $\vec{t}(i) = a_i$ for all $i \in I$, so $\mathrm{img}(\vec{t}) = S_I$. Now clause (C5b) ensures $S_I \in \mathcal{B}$ and $|H(S_I)| = |J_I|$ (else $(\neg s_{\alpha^*} \vee \neg u_{I, \vec{t}})$ is falsified), and for every $j \in J_I$, since $s_{\alpha^*}, u_{I, \vec{t}}, v_{j, a_j} \in M'$, the third clause of (C5b) forces $a_j \in H(S_I)$. Thus $\{a_j : j \in J_I\} \subseteq H(S_I)$, and since $|\{a_j : j \in J_I\}| = |J_I| = |H(S_I)|$ (distinctness of $a_1, \dots, a_k$), finiteness yields $H(S_I) = \{a_j : j \in J_I\}$. $\square$

We now verify that $M$ is a supported model of $P'$:
1. **Model:** Let $r \in P'$ satisfy $b(r) \subseteq M$. Since $M = \{a_1, \dots, a_k\}$, there is $I \subseteq [k]$ with $b(r) = S_I$. Then $h(r) \in H(S_I)$, so $H(S_I) \neq \emptyset$. By Claim 2(1), $J_I \neq \emptyset$; by Claim 2(2), $H(S_I) = \{a_j : j \in J_I\} \subseteq M$. Hence $h(r) \in M$.
2. **Support:** Let $p \in M$, so $p = a_j$ for some $j \in [k]$. Since $\alpha^* \in \mathcal{A}$, we have $j \in J_{I_j}$, so $J_{I_j} \neq \emptyset$. By Claim 2(2), $a_j \in \{a_\ell : \ell \in J_{I_j}\} = H(S_{I_j})$. Thus the rule $(a_j \leftarrow S_{I_j})$ belongs to $P'$ and has body $S_{I_j} \subseteq M$.

By Lemma 1, $M$ is a supported model of $P$ with $|M| = k$.

### 3.4. Parameter and FPT Running Time

Let $m := |P|$ (number of rules) and $n := |\mathrm{At}(P)|$. Note $n$ and $m$ are both bounded by the input length $\|(P, k)\|$.
- **Parameter bound:** $k' = k + 2^k$ (or $k' = 1$ in boundary cases), depending only on $k$.
- **Object counts:**
  - $|\mathcal{A}| \le 2^{k^2 + k 2^k}$;
  - $|\mathcal{B}| \le m$, $|\mathcal{B}^{\downarrow}| \le m \cdot 2^k$;
  - $|T_I| \le m \cdot 2^k \cdot k!$ for each $I \in \mathcal{K}$.
- **Number of variables:** $|\mathrm{At}(\Phi_P)| \le |\mathcal{A}| + k n + 2^k (m \cdot 2^k \cdot k! + 1) = f_1(k) \cdot (n + m + 1)$.
- **Number of clauses:**
  - (C1): at most $|\mathcal{A}|^2 + k n^2 + 2^k (m \cdot 2^k \cdot k! + 1)^2$;
  - (C2): at most $k^2 n$;
  - (C3): at most $2^k (m \cdot 2^k \cdot k!) (k + 1) + k n$;
  - (C4): at most $|\mathcal{A}| \cdot k n$;
  - (C5): at most $|\mathcal{A}| \cdot 2^k \cdot \big(1 + (m \cdot 2^k \cdot k!)(1 + k n)\big)$;
  - (C6): at most $2^k$.
  In total, $|\Phi_P| \le f_2(k) \cdot (n + m + 1)^2$, and each object ($\mathcal{B}$, $\mathcal{B}^{\downarrow}$, $H(S)$ lookups via hash table/sorting, $T_I$, $\mathcal{A}$, and every clause) is computed in time $f_3(k) \cdot (n + m + 1)^{O(1)}$ with a fixed constant exponent independent of $k$.

*(Note: computing $\mathcal{B}^{\downarrow}$ takes $O(m \cdot 2^k \cdot k \log m)$ time using sorted tuples for $H(S)$ lookup, or $O(m^2 \cdot 2^k \cdot k)$ trivially without hashing/sorting, both strictly FPT with exponent $2$.)*

Thus $\mathcal{SP}_=(\mathcal{H}) \le_{\mathrm{fpt}} \mathcal{M}_=(\mathcal{2N}_3) \in \mathrm{W}[1]$, so $\mathcal{SP}_=(\mathcal{H}) \in \mathrm{W}[1]$. Combined with Section 2, $\mathcal{SP}_=(\mathcal{H})$ is $\mathrm{W}[1]$-complete. $\square$

---

## 4. Remark on $\mathcal{M}_=(\mathcal{H}) \in \mathrm{W}[1]$ (`cs/0107027v2` Theorem `\ref{t4.3}`)

In passing, we observe a minor counting slip in `cs/0107027v2`'s proof of Theorem `\ref{t4.3}` (`L1218, L1243`): that proof defines $u[B]$ only for $B \in \mathcal{B} = \{B : \exists r \in P',\ B \subseteq b(r)\}$, yet claims $|M'| = k + k \cdot 2^k + 2^k = (k+1)2^k + k$. When a size-$k$ model $M$ has some subset $B \subseteq M$ not belonging to $\mathcal{B}$ (for instance, $P = \{a \leftarrow b,\ c \leftarrow c\}$, $k = 2$, $M = \{a, c\}$, where $\mathcal{B} = \{\emptyset, \{b\}, \{c\}\}$ so $|M' \cap u[\mathcal{B}]| = 2 < 2^2$), $|M'| = 12 \neq 14$. Simply omitting the support requirement $j \in J_{I_j}$ from the definition of $\mathcal{A}$ in Section 3.2 yields a completely rigorous, loophole-free proof of $\mathcal{M}_=(\mathcal{H}) \in \mathrm{W}[1]$ as well.
