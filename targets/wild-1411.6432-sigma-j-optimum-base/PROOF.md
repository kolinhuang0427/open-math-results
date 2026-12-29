# Complete Solution to Wild's Open Problem 3 & Counterexample to the Modular-Lattice Claim

**Source:** Marcel Wild, *"The joy of implications, aka pure Horn functions: mainly a survey"*, `arXiv:1411.6432v4` (2014/2016; *Theoretical Computer Science* **658**:264–292, 2017, `doi:10.1016/j.tcs.2016.03.018`), §2.2.1 (L185–186), §4.1.3 (L682), and Expansion 15 (L1049–1052).

Let $\mathcal{L}$ be a finite lattice with bottom $\bot$, let $J = J(\mathcal{L})$ be its poset of join-irreducible elements (elements with exactly one lower cover in $\mathcal{L}$), and let $\mathcal{F}_J = \{\mathcal{J}(x) : x \in \mathcal{L}\} \subseteq \mathcal{P}(J)$ where $\mathcal{J}(x) := \{q \in J : q \le x\}$. Its associated closure operator is $c_J(X) = \mathcal{J}(\bigvee X)$ (with $\bigvee \emptyset = \bot$, so $c_J(\emptyset) = \emptyset$). Write $J^*$ for the set of non-minimal elements of $(J, \le)$. For each $p \in J^*$, denote by $p_*$ the unique lower cover of $p$ in $\mathcal{L}$, so that $\mathcal{J}(p) \setminus \{p\} = \mathcal{J}(p_*)$ is a nonempty closed set in $\mathcal{F}_J$, and denote by $\ell\mathrm{cov}(p) = \max(\mathcal{J}(p_*))$ the set of lower covers of $p$ in $(J, \le)$. Define
$$\Sigma_J := \bigl\{\{p\} \to \ell\mathrm{cov}(p) : p \in J^*\bigr\}.$$

Following §2.2.1, an implicational base $\Sigma$ of $\mathcal{F}_J$ is **optimum** if $s(\Sigma) := \sum_{(A \to B) \in \Sigma} (|A| + |B|)$ attains $\min\{s(\Sigma') : \Sigma' \equiv \Sigma\}$. Define $\mathcal{K}$ to be the class of all finite lattices $\mathcal{L}$ such that $\Sigma_J \subseteq \Sigma$ for every optimum base $\Sigma$ of $\mathcal{F}_J$.

*(Normalization of implications:)* For any implication $A \to B$ in an optimum base $\Sigma$, replacing $B$ by $B \setminus A$ preserves equivalence and strictly reduces $s(\Sigma)$ unless $A \cap B = \emptyset$; likewise, removing any implication with $B = \emptyset$ preserves equivalence and strictly reduces $s(\Sigma)$ unless $A = \emptyset$. Thus, ignoring the vacuous zero-size rule $\emptyset \to \emptyset$, every implication $(A \to B) \in \Sigma$ satisfies $A \neq \emptyset$, $B \neq \emptyset$, and $A \cap B = \emptyset$ (indeed $A = \emptyset$ is impossible because $c_J(\emptyset) = \emptyset$ forces $B = \emptyset$).

---

## 1. Theorem 1: Exact Characterization of $\mathcal{K}$ (Solving Open Problem 3)

**Theorem 1.** *A finite lattice $\mathcal{L}$ belongs to $\mathcal{K}$ if and only if for every $p \in J^*(\mathcal{L})$, the set $\ell\mathrm{cov}(p) = \max(\mathcal{J}(p_*))$ is the **unique** minimum-cardinality subset $B \subseteq J(\mathcal{L})$ satisfying $\bigvee B = p_*$.*

*(Equivalently, $\mathcal{L} \in \mathcal{K}$ iff for every $p \in J^*(\mathcal{L})$, there is no subset $B \subseteq \mathcal{J}(p_*)$ with $B \neq \ell\mathrm{cov}(p)$, $|B| \le |\ell\mathrm{cov}(p)|$, and $c_J(B) = \mathcal{J}(p_*)$.)*

First observe that the two conditions are identical: any $B \subseteq J(\mathcal{L})$ with $\bigvee B = p_*$ necessarily satisfies $B \subseteq \mathcal{J}(p_*)$ (since $q \in B \implies q \le \bigvee B = p_*$), and for $B \subseteq \mathcal{J}(p_*)$, $\bigvee B = p_* \iff \mathcal{J}(\bigvee B) = \mathcal{J}(p_*) \iff c_J(B) = \mathcal{J}(p_*)$. Also $\ell\mathrm{cov}(p) = \max(\mathcal{J}(p_*))$ always satisfies $c_J(\ell\mathrm{cov}(p)) = \mathcal{J}(p_*)$, since $\mathcal{J}(p_*)$ is finite so every $q \in \mathcal{J}(p_*)$ lies below some element of $\ell\mathrm{cov}(p)$.

### Lemma 1 (Structure of every optimum base at $\{p\}$)
*Let $\Sigma$ be any optimum base of $\mathcal{F}_J$, and let $p \in J^*$. Then:*
1. *$\Sigma$ contains a **unique** implication with premise $\{p\}$, written $\{p\} \to B_p$, and it satisfies $\emptyset \neq B_p \subseteq \mathcal{J}(p_*)$.*
2. *$\Sigma$ contains **no** implication $A \to C$ with $p \in A \subseteq \mathcal{J}(p)$ and $|A| \ge 2$.*
3. *$c_J(B_p) = \mathcal{J}(p_*)$ (equivalently, $\bigvee B_p = p_*$).*
4. *For any subset $B' \subseteq \mathcal{J}(p_*)$ with $c_J(B') = \mathcal{J}(p_*)$, the family $\Sigma' := (\Sigma \setminus \{\{p\} \to B_p\}) \cup \{\{p\} \to B'\}$ is a base of $\mathcal{F}_J$ with $s(\Sigma') - s(\Sigma) = |B'| - |B_p|$.*

#### Proof of Lemma 1
1. Since $p \in J^*$, the singleton $\{p\}$ is not closed: $c_J(\{p\}) = \mathcal{J}(p) \supsetneq \{p\}$. Since $c(\Sigma, \{p\}) = \mathcal{J}(p)$, at least one rule $(A \to B) \in \Sigma$ must satisfy $A \subseteq \{p\}$ and $B \not\subseteq \{p\}$. Because $c_J(\emptyset) = \emptyset$, we cannot have $A = \emptyset$; hence $A = \{p\}$. Soundness forces $B \subseteq c_J(\{p\}) \setminus \{p\} = \mathcal{J}(p_*)$, and normalization gives $B \neq \emptyset$. If $\Sigma$ contained two distinct rules $\{p\} \to B_1$ and $\{p\} \to B_2$, replacing both with $\{p\} \to B_1 \cup B_2$ would yield an equivalent base with size strictly smaller by at least $|\{p\}| = 1$ (since $|B_1 \cup B_2| \le |B_1| + |B_2|$), contradicting optimality.

2. Suppose for contradiction that $(A \to C) \in \Sigma$ satisfies $p \in A \subseteq \mathcal{J}(p)$ and $|A| \ge 2$ (with $C \neq \emptyset$, $A \cap C = \emptyset$). Since $p \in A \subseteq \mathcal{J}(p)$, we have $c_J(A) = \mathcal{J}(p)$, so $C \subseteq \mathcal{J}(p) \setminus A \subseteq \mathcal{J}(p_*)$. Define
   $$\Sigma' := (\Sigma \setminus \{\{p\} \to B_p,\, A \to C\}) \cup \{\{p\} \to B_p \cup C\}.$$
   Since $B_p \cup C \subseteq \mathcal{J}(p) = c_J(\{p\})$, every rule of $\Sigma'$ is valid for $\mathcal{F}_J$, so $c(\Sigma', X) \subseteq c_J(X)$ for all $X \subseteq J$. Conversely, $\Sigma' \models \{p\} \to B_p$ trivially, and because $p \in A$, we have $C \subseteq B_p \cup C \subseteq c(\Sigma', \{p\}) \subseteq c(\Sigma', A)$, so $\Sigma' \models A \to C$. Hence $\Sigma' \equiv \Sigma$. Yet
   $$s(\Sigma') - s(\Sigma) = (1 + |B_p \cup C|) - (1 + |B_p|) - (|A| + |C|) \le -|A| \le -2 < 0,$$
   contradicting optimality of $\Sigma$.

3. Trace forward chaining from $S_0 := \{p\}$ under $\Sigma$, producing $S_0 \subseteq S_1 \subseteq \cdots \subseteq c(\Sigma, \{p\}) = \mathcal{J}(p)$. We prove by induction on $t$ that $S_t \subseteq \{p\} \cup c_J(B_p)$. The base case $t = 0$ is immediate. For the inductive step, suppose $S_t \subseteq \{p\} \cup c_J(B_p)$ and consider any rule $(A \to C) \in \Sigma$ with $A \subseteq S_t$. Since $B_p \subseteq \mathcal{J}(p_*)$ and $\mathcal{J}(p_*)$ is closed, $c_J(B_p) \subseteq \mathcal{J}(p_*)$, so $A \subseteq S_t \subseteq \mathcal{J}(p)$.
   - If $A = \{p\}$, then by (1), $C = B_p \subseteq c_J(B_p)$.
   - If $p \in A$ and $|A| \ge 2$, this is impossible by (2).
   - If $p \notin A$, then $A \subseteq S_t \setminus \{p\} \subseteq c_J(B_p)$, and since $c_J(B_p)$ is $c_J$-closed, $C \subseteq c_J(A) \subseteq c_J(B_p)$.

   Thus $S_{t+1} \subseteq \{p\} \cup c_J(B_p)$ for all $t$, giving $\mathcal{J}(p) = c(\Sigma, \{p\}) \subseteq \{p\} \cup c_J(B_p)$. Subtracting $p$ yields $\mathcal{J}(p_*) \subseteq c_J(B_p)$, and the reverse inclusion holds since $B_p \subseteq \mathcal{J}(p_*)$ and $\mathcal{J}(p_*)$ is closed. Hence $c_J(B_p) = \mathcal{J}(p_*)$.

4. Let $B' \subseteq \mathcal{J}(p_*)$ satisfy $c_J(B') = \mathcal{J}(p_*)$, and set $\Sigma' := (\Sigma \setminus \{\{p\} \to B_p\}) \cup \{\{p\} \to B'\}$. Since $B' \subseteq \mathcal{J}(p) = c_J(\{p\})$, every rule of $\Sigma'$ is valid for $\mathcal{F}_J$, so $c(\Sigma', X) \subseteq c_J(X)$ for all $X$. To prove $\Sigma' \equiv \Sigma$, it suffices to show $\Sigma' \models \{p\} \to B_p$, i.e., $B_p \subseteq c(\Sigma', \{p\})$. Clearly $B' \subseteq c(\Sigma', \{p\})$, so it suffices to show $\mathcal{J}(p_*) \subseteq c(\Sigma', B')$. Trace forward chaining from $B'$ under $\Sigma$: since $B' \subseteq \mathcal{J}(p_*)$ and $\mathcal{J}(p_*)$ is $c_J$-closed, every intermediate set $T_t$ satisfies $T_t \subseteq \mathcal{J}(p_*)$, so $p \notin T_t$. Therefore the rule $\{p\} \to B_p$ never fires during forward chaining from $B'$ under $\Sigma$, whence
   $$c(\Sigma', B') \supseteq c(\Sigma \setminus \{\{p\} \to B_p\},\, B') = c(\Sigma, B') = c_J(B') = \mathcal{J}(p_*) \supseteq B_p.$$
   Thus $\Sigma' \equiv \Sigma$. Finally, since $\{p\} \to B_p$ is the unique rule with premise $\{p\}$ and $B' \neq \emptyset$ (as $c_J(B') = \mathcal{J}(p_*) \neq \emptyset$), we have $\{p\} \to B' \notin \Sigma \setminus \{\{p\} \to B_p\}$, so $s(\Sigma') - s(\Sigma) = (1 + |B'|) - (1 + |B_p|) = |B'| - |B_p|$. $\square$

### Proof of Theorem 1
- **($\Leftarrow$)** Suppose that for every $p \in J^*$, $\ell\mathrm{cov}(p)$ is the unique minimum-cardinality subset $B \subseteq \mathcal{J}(p_*)$ with $c_J(B) = \mathcal{J}(p_*)$. Let $\Sigma$ be any optimum base of $\mathcal{F}_J$, and fix $p \in J^*$. By Lemma 1(1) and (3), $\Sigma$ contains $\{p\} \to B_p$ with $B_p \subseteq \mathcal{J}(p_*)$ and $c_J(B_p) = \mathcal{J}(p_*)$. By Lemma 1(4) applied to $B' = \ell\mathrm{cov}(p)$ (which satisfies $c_J(\ell\mathrm{cov}(p)) = \mathcal{J}(p_*)$) and optimality of $\Sigma$, we have $|\ell\mathrm{cov}(p)| - |B_p| \ge 0$, i.e., $|B_p| \le |\ell\mathrm{cov}(p)|$. By uniqueness of the minimum-cardinality generating set of $\mathcal{J}(p_*)$, we must have $B_p = \ell\mathrm{cov}(p)$. Since $p \in J^*$ was arbitrary, $\Sigma_J \subseteq \Sigma$. Hence $\mathcal{L} \in \mathcal{K}$.

- **($\Rightarrow$)** Contrapositively, suppose there exist $p \in J^*$ and $B' \subseteq \mathcal{J}(p_*)$ such that $B' \neq \ell\mathrm{cov}(p)$, $c_J(B') = \mathcal{J}(p_*)$, and $|B'| \le |\ell\mathrm{cov}(p)|$. Let $\Sigma$ be any optimum base of $\mathcal{F}_J$ (which exists since $\mathcal{F}_J$ is finite). If $\Sigma_J \not\subseteq \Sigma$, then $\mathcal{L} \notin \mathcal{K}$ already. Otherwise $\Sigma_J \subseteq \Sigma$, so by Lemma 1(1), $\{p\} \to \ell\mathrm{cov}(p)$ is the unique rule in $\Sigma$ with premise $\{p\}$. By Lemma 1(4), replacing it with $\{p\} \to B'$ yields a base $\Sigma'$ of $\mathcal{F}_J$ with $s(\Sigma') - s(\Sigma) = |B'| - |\ell\mathrm{cov}(p)| \le 0$, so $\Sigma'$ is also optimum. Moreover, $\{p\} \to \ell\mathrm{cov}(p) \notin \Sigma'$ (as $B' \neq \ell\mathrm{cov}(p)$ and no other rule in $\Sigma$ had premise $\{p\}$), so $\Sigma_J \not\subseteq \Sigma'$. Hence $\mathcal{L} \notin \mathcal{K}$. $\square$

---

## 2. Proposition 2: Counterexample to the Modular-Lattice Claim (`M_n ⊕ 1`)

In `arXiv:1411.6432v4`, §4.1.3 (L682), Expansion 15 (L1051), and Open Problem 3 (L1052) assert that every optimum base of a finite modular lattice contains $\Sigma_J$.

**Proposition 2.** *For every integer $n \ge 3$, let $\mathcal{L}_n := M_n \oplus \mathbf{1}$ be the $(n + 3)$-element lattice consisting of bottom $0$, $n$ pairwise incomparable atoms $a_1, \dots, a_n$, their common join $m$ (forming $M_n$), and a new top element $p$ covering $m$. Then:*
1. *$\mathcal{L}_n$ is modular.*
2. *$J(\mathcal{L}_n) = \{a_1, \dots, a_n, p\}$, $J^*(\mathcal{L}_n) = \{p\}$, $p_* = m$, $\ell\mathrm{cov}(p) = \{a_1, \dots, a_n\}$, and $\Sigma_J = \{\{p\} \to \{a_1, \dots, a_n\}\}$.*
3. *$\mathcal{L}_n \notin \mathcal{K}$: for every optimum base $\Sigma$ of $\mathcal{F}_J(\mathcal{L}_n)$, $\Sigma_J \not\subseteq \Sigma$. In fact,*
   $$\min\bigl\{s(\Sigma) : \Sigma \text{ base of } \mathcal{F}_J(\mathcal{L}_n),\, \Sigma_J \subseteq \Sigma\bigr\} - \min\bigl\{s(\Sigma) : \Sigma \text{ base of } \mathcal{F}_J(\mathcal{L}_n)\bigr\} = n - 2 \ge 1.$$
   *In particular, for the 6-element modular lattice $M_3 \oplus \mathbf{1}$, $\Sigma' = \{\{p\} \to \{a_1, a_2\},\, \{a_1, a_2\} \to \{a_3\},\, \{a_1, a_3\} \to \{a_2\},\, \{a_2, a_3\} \to \{a_1\}\}$ is an optimum base with $s(\Sigma') = 12$, whereas every base containing $\Sigma_J$ has $s(\Sigma) \ge 13$.*

### Proof
1. Any non-modular lattice contains a pentagon $N_5$ as a sublattice (Birkhoff's criterion). In $\mathcal{L}_n$, the only pairs of incomparable elements lie in $\{a_1, \dots, a_n\}$, and all distinct pairs share the same meet $0$ and the same join $m$. No $x < y$ in $\mathcal{L}_n$ can be incomparable to any third element $z$ (since $0$ and $m, p$ are comparable to all elements). Thus $\mathcal{L}_n$ contains no $N_5$ sublattice and is modular.

2. The elements $a_1, \dots, a_n$ each have unique lower cover $0$, and $p$ has unique lower cover $m$; meanwhile $0$ has no lower covers and $m$ has $n \ge 3$ lower covers. Thus $J(\mathcal{L}_n) = \{a_1, \dots, a_n, p\}$ with induced order $a_i < p$ for all $i$ (and $a_i$ pairwise incomparable). Hence $J^*(\mathcal{L}_n) = \{p\}$, $p_* = m$, $\ell\mathrm{cov}(p) = \{a_1, \dots, a_n\}$, and $\Sigma_J = \{\{p\} \to \{a_1, \dots, a_n\}\}$.

3. For $B' := \{a_1, a_2\} \subsetneq \mathcal{J}(p_*)$, we have $a_1 \vee a_2 = m = p_*$, so $c_J(B') = \mathcal{J}(p_*)$ and $|B'| = 2 < n = |\ell\mathrm{cov}(p)|$. By Lemma 1(4), for any base $\Sigma$ containing $\Sigma_J$ (with unique rule $\{p\} \to \{a_1, \dots, a_n\}$), replacing that rule by $\{p\} \to \{a_1, a_2\}$ produces an equivalent base of size strictly smaller by $n - 2$; conversely, for any optimum base $\Sigma$, by Lemma 1(1)–(4), $|B_p| = 2$ (as no singleton generates $m$), so replacing $\{p\} \to B_p$ by $\{p\} \to \{a_1, \dots, a_n\}$ gives a base containing $\Sigma_J$ of size $s(\Sigma) + (n - 2)$, and any base containing $\Sigma_J$ must also still generate $c_J(\{a_i, a_j\}) = \{a_1, \dots, a_n\}$ without using $\{p\} \to \{a_1, \dots, a_n\}$ (since $p \notin \{a_1, \dots, a_n\}$), hence costs at least $s(\Sigma) + (n - 2)$. For $n = 3$, any base of $M_3$ requires at least the 3 rules $\{a_1, a_2\} \to \{a_3\}$, $\{a_1, a_3\} \to \{a_2\}$, $\{a_2, a_3\} \to \{a_1\}$ (size $9$, since each doubleton is non-closed and all singletons are closed, so every doubleton needs a distinct rule with premise of size $2$ and conclusion of size $\ge 1$). Adding $\{p\} \to \{a_1, a_2\}$ (size $3$) achieves $s(\Sigma') = 12$, while adding $\Sigma_J = \{\{p\} \to \{a_1, a_2, a_3\}\}$ (size $4$) forces $s(\Sigma) \ge 13$. $\square$

*(Remark on Wild's Fig. 11 example $\mathcal{L}_0$:)* In $\mathcal{L}_0$ ($J = \{2, 3, 4, \top\}$, $4 < 2 < \top$, $3 < \top$, $c_J(\{3, 4\}) = \{2, 3, 4\}$), $\ell\mathrm{cov}(\top) = \{2, 3\}$ and $B' = \{3, 4\} \neq \{2, 3\}$ also satisfies $c_J(B') = \mathcal{J}(\top_*)$ and $|B'| = 2 = |\ell\mathrm{cov}(\top)|$, matching Theorem 1.

*(Remark on `cardinality-minimum` bases:)* In $M_3 \oplus \mathbf{1}$, both $\Sigma'$ and $\Sigma_J \cup \Sigma_{HW}$ have $|\Sigma| = 4$, so $\Sigma_J$ is not forced in every cardinality-minimum base either.
