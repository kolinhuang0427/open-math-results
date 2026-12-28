# Proof: FPT-Delay Model Enumeration of General CNF Formulas Parameterized by Maximum Deficiency

This document resolves the open question in §8 (*Conclusion and Directions for Further Research*, p. 400 / PDF p. 22) of Petr Savický and Petr Kučera, *Generating Models of a Matched Formula With a Polynomial Delay*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 379–402 (`doi:10.1613/jair.4989`):

> *"An interesting question is whether our approach could be used with the parameterized satisfiability algorithm based on maximum deficiency (see Szeider, 2003) in order to get a parameterized algorithm for generating the models of a general formula."*

**Main Result (Theorem 2).** The answer is **YES**. Extending Savický and Kučera's class of *pure literal matched* formulas to **pure-literal-$k$-deficient** formulas $\mathcal{U}_k$ via a generalization of critical blocks (Lemmas B–C and Theorem 1), and pairing the resulting splitting-tree framework with Szeider's (2003/2004) $O(2^k n^3)$ satisfiability algorithm for formulas of maximum deficiency $\le k$, yields a deterministic polynomial-space algorithm that enumerates all models of any CNF formula $\phi_0$ on $n_0$ variables with length $\|\phi_0\|$ and maximum deficiency $k_0 = \delta^*(\phi_0)$ (in fact using $k := \delta^*(\mathrm{FindPLS}(\phi_0)) \le k_0$) **without duplicates** and with **FPT delay**
$$O\bigl(n_0^2 \|\phi_0\| + 2^k n_0^4\bigr) \le O\bigl(2^{k_0} n_0^4\bigr)$$
(and $O(n_0^2 \|\phi_0\|)$ when $k = 0$, recovering Corollary 6.4 of Savický and Kučera, 2016). In particular, model enumeration parameterized by maximum deficiency lies in $\mathsf{DelayFPT}$.

---

## 1. Preliminaries and Exact Definitions

Following Savický and Kučera (2016, §2, pp. 381–383):
- A **clause** $C$ is a finite set of literals over pairwise distinct variables; the empty clause is denoted $\square$.
- A **CNF formula** $\phi$ is a finite set of clauses; the empty formula is denoted $\emptyset$. Its **size** is $|\phi|$ and its **length** is $\|\phi\| := \sum_{C \in \phi} |C|$. Write $\mathrm{var}(C)$ for the variables occurring in $C$, and $\mathrm{var}(\phi) := \bigcup_{C \in \phi} \mathrm{var}(C)$.
- For a variable $x$ and $a \in \{0, 1\}$, $\phi[x = a]$ is obtained by removing every clause containing the literal satisfied by $x = a$ and deleting the literal falsified by $x = a$ from every remaining clause (treating $\phi[x = a]$ as a set of clauses, i.e., deduplicating any clauses that become identical). For a literal $l$, $\mathrm{assign}(l)$ sets $\mathrm{var}(l)$ to satisfy $l$, and $\phi[l] := \phi[\mathrm{assign}(l)]$; for a consistent sequence of literals $L = (l_1, \dots, l_t)$, $\phi[L] := \phi[l_1]\cdots[l_t]$.
- A literal $l$ is **pure** in $\phi$ if $l$ occurs in $\phi$ and $\neg l$ does not; $l$ is **irrelevant** if neither $l$ nor $\neg l$ occurs in $\phi$. A **pure literal sequence** $L = (l_1, \dots, l_t)$ is a consistent sequence such that each $l_i$ is pure or irrelevant in $\phi[l_1, \dots, l_{i-1}]$. A formula $\phi$ is **pure literal satisfiable** if it has a pure literal sequence $L$ with $\phi[L] = \emptyset$.
- By Savický and Kučera (2016, Corollary 4.4 and Lemma 6.1, pp. 387, 393), the greedy procedure `FindPLS(φ)` runs in $O(\|\phi\|)$ time, outputs a maximal strict pure literal sequence $L$, and produces a reduced formula $\phi[L]$ that is **uniquely determined by $\phi$** (independent of the order in which pure literals are eliminated). Since every pure literal is an autarky, $\phi$ is satisfiable iff $\phi[L]$ is satisfiable.
- The **incidence graph** $I(\phi) = (\phi, \mathrm{var}(\phi), E)$ is the bipartite graph with an edge $\{C, x\}$ iff $x \in \mathrm{var}(C)$. The **maximum deficiency** $\delta^*(\phi)$ is the number of clauses left unmatched in a maximum matching $M$ of $I(\phi)$: $\delta^*(\phi) := |\phi| - |M|$. For any $V \subseteq \mathrm{var}(\phi)$, let $C_\phi(V) := \{C \in \phi : \mathrm{var}(C) \subseteq V\}$ be the set of clauses limited to $V$, and define $\delta_\phi(V) := |C_\phi(V)| - |V|$.

*(Canonical representation for deterministic RAM: fixing an indexing $\mathrm{var}(\phi_0) = \{1, \dots, n_0\}$ and encoding positive/negative literals in $\{0, \dots, 2n_0 - 1\}$, sort each clause's literals once in $O(n_0 + \|\phi_0\|)$ time via counting sort. Stripping a variable preserves sorted order, and deduplicating sorted variable-length clauses of any restriction $\psi[v = a]$ runs in $O(n_0 + \|\psi\|)$ deterministic RAM time via Aho–Hopcroft–Ullman variable-length radix sort, clearing only touched buckets at each position, with no hashing.)*

---

## 2. Structural Theory of $k$-Critical Blocks

### Lemma A (Hall Characterization and Pure-Literal Monotonicity)

1. For every CNF formula $\phi$,
   $$\delta^*(\phi) = \max_{F \subseteq \phi} \bigl(|F| - |\mathrm{var}(F)|\bigr) = \max_{V \subseteq \mathrm{var}(\phi)} \delta_\phi(V).$$
   *(In particular, $\delta^*(\emptyset) = 0$, and if $\square \in \phi$ then $\delta^*(\phi) \ge \delta_\phi(\emptyset) = 1$.)*
2. If $L$ is a pure literal sequence for $\phi$, then $\delta^*(\phi[L]) \le \delta^*(\phi)$.
3. If $\phi$ contains a unit clause $\{l\}$ (with $x = \mathrm{var}(l)$), then $\delta^*(\phi[l]) \le \delta^*(\phi)$.

*Proof.*
1. For any integer $d \ge 0$, add a set $D$ of $d$ dummy variable vertices adjacent to every clause in $\phi$. A clause-saturating matching exists in $I(\phi) \cup D$ iff $|M_{\max}| + d \ge |\phi|$, i.e., iff $d \ge \delta^*(\phi)$. By Hall's theorem (Savický & Kučera, 2016, Theorem 2.1), this holds iff $|F| \le |\mathrm{var}(F)| + d$ for every $F \subseteq \phi$. Thus $\delta^*(\phi) = \max_{F \subseteq \phi} (|F| - |\mathrm{var}(F)|)$ (with $F = \emptyset$ giving $0$). For the second equality: every $F \subseteq \phi$ satisfies $F \subseteq C_\phi(\mathrm{var}(F))$, so $|F| - |\mathrm{var}(F)| \le \delta_\phi(\mathrm{var}(F))$; conversely, every $V \subseteq \mathrm{var}(\phi)$ satisfies $\mathrm{var}(C_\phi(V)) \subseteq V$, so $\delta_\phi(V) \le |C_\phi(V)| - |\mathrm{var}(C_\phi(V))|$.
2. By induction on $|L|$, it suffices to consider a single pure or irrelevant literal $l$. If $l$ is irrelevant, $\phi[l] = \phi$. If $l$ is pure, $\neg l$ does not occur in $\phi$, so every clause containing $\mathrm{var}(l)$ is deleted and every remaining clause is untouched. Hence $\phi[l] \subseteq \phi$ with identical variable sets on all subsets $F \subseteq \phi[l]$, giving $\delta^*(\phi[l]) \le \delta^*(\phi)$ by (1).
3. Take any $V \subseteq \mathrm{var}(\phi[l]) \subseteq \mathrm{var}(\phi) \setminus \{x\}$. Each clause $D \in C_{\phi[l]}(V)$ arises from a clause of $\phi$ in $\{D, D \cup \{\neg l\}\}$, which lies in $C_\phi(V \cup \{x\}) \setminus \{\{l\}\}$; choosing one preimage per $D$ is injective because removing $\neg l$ recovers $D$. Since $\{l\} \in C_\phi(V \cup \{x\})$ and $x \notin V$, we obtain
   $$\delta_{\phi[l]}(V) = |C_{\phi[l]}(V)| - |V| \le \bigl(|C_\phi(V \cup \{x\})| - 1\bigr) - |V| = \delta_\phi(V \cup \{x\}) \le \delta^*(\phi).$$
   Taking the maximum over $V$ yields $\delta^*(\phi[l]) \le \delta^*(\phi)$. $\square$

---

### Lemma B (Submodularity and Matching Lock-In for $k$-Critical Blocks)

Let $\psi$ be a CNF formula with $\delta^*(\psi) = k \ge 0$. Call $V \subseteq \mathrm{var}(\psi)$ a **$k$-critical block** of $\psi$ if $\delta_\psi(V) = k$.

1. *(Closure under $\cap$ and $\cup$.)* If $V_1, V_2 \subseteq \mathrm{var}(\psi)$ are $k$-critical blocks, then both $V_1 \cap V_2$ and $V_1 \cup V_2$ are $k$-critical blocks.
2. *(Matching lock-in.)* Let $M$ be any maximum matching of $I(\psi)$ (leaving exactly $k$ clauses unmatched), and let $B \subseteq \mathrm{var}(\psi)$ be any $k$-critical block. Then:
   - all $k$ unmatched clauses of $M$ lie in $C_\psi(B)$;
   - every variable $v \in B$ is matched in $M$ to a clause in $C_\psi(B)$;
   - every clause $C \in \psi \setminus C_\psi(B)$ is matched in $M$ to a variable in $\mathrm{var}(\psi) \setminus B$.

*Proof.*
1. A clause is limited to $V_1 \cap V_2$ iff it is limited to both $V_1$ and $V_2$, so $C_\psi(V_1 \cap V_2) = C_\psi(V_1) \cap C_\psi(V_2)$. Also $C_\psi(V_1) \cup C_\psi(V_2) \subseteq C_\psi(V_1 \cup V_2)$. Hence
   $$|C_\psi(V_1 \cap V_2)| + |C_\psi(V_1 \cup V_2)| \ge |C_\psi(V_1) \cap C_\psi(V_2)| + |C_\psi(V_1) \cup C_\psi(V_2)| = |C_\psi(V_1)| + |C_\psi(V_2)|.$$
   Subtracting $|V_1 \cap V_2| + |V_1 \cup V_2| = |V_1| + |V_2|$ yields $\delta_\psi(V_1 \cap V_2) + \delta_\psi(V_1 \cup V_2) \ge \delta_\psi(V_1) + \delta_\psi(V_2) = 2k$. Since $\delta_\psi(V) \le k$ for every $V \subseteq \mathrm{var}(\psi)$ by Lemma A(1), both $\delta_\psi(V_1 \cap V_2)$ and $\delta_\psi(V_1 \cup V_2)$ equal $k$.
2. Every edge of $M$ incident to a clause in $C_\psi(B)$ has its variable endpoint in $B$. Thus at most $|B|$ clauses of $C_\psi(B)$ are matched in $M$. Since $|C_\psi(B)| = |B| + k$, at least $k$ clauses of $C_\psi(B)$ are unmatched in $M$. Because $M$ leaves exactly $k$ clauses unmatched in total, equality must hold: all $k$ unmatched clauses lie in $C_\psi(B)$, exactly $|B|$ clauses of $C_\psi(B)$ are matched in $M$ (saturating all of $B$), and every clause outside $C_\psi(B)$ is matched in $M$ to a variable outside $B$. $\square$

*(Remark: for $k = 0$, Lemma B recovers Savický and Kučera's Lemmas 5.5–5.6.)*

---

### Lemma C (Deficiency Jump Bound Under Variable Assignment)

Let $\psi$ be a CNF formula with $\delta^*(\psi) = k \ge 0$, let $x \in \mathrm{var}(\psi)$, and let $a \in \{0, 1\}$. Let $p$ be the literal of $x$ satisfied by $x = a$ (so $p = x$ if $a = 1$, $p = \neg x$ if $a = 0$). Then:
1. $\delta^*(\psi[x = a]) \le k + 1$.
2. If $\delta^*(\psi[x = a]) = k + 1$, there exists a $k$-critical block $B$ of $\psi$ containing $x$ such that **no clause in $C_\psi(B)$ contains $p$**.

*Proof.* Under $x = a$, clauses containing $p$ are deleted and $\neg p$ is stripped from clauses containing $\neg p$. Choose $V \subseteq \mathrm{var}(\psi[x = a]) \subseteq \mathrm{var}(\psi) \setminus \{x\}$ achieving $\delta_{\psi[x=a]}(V) = \delta^*(\psi[x = a])$ (Lemma A(1)). Let $S := \{C \in C_\psi(V \cup \{x\}) : p \notin C\}$. Every clause $D \in C_{\psi[x=a]}(V)$ (including $D = \square$ if $\{ \neg p \} \in \psi$) arises from a clause of $\psi$ in $\{D, D \cup \{\neg p\}\} \cap S$; choosing one preimage per $D$ is injective since deleting $\neg p$ recovers $D$. Hence $|C_{\psi[x=a]}(V)| \le |S| \le |C_\psi(V \cup \{x\})|$. Because $x \notin V$, $|V \cup \{x\}| = |V| + 1$, so
$$\delta^*(\psi[x = a]) = |C_{\psi[x=a]}(V)| - |V| \le |S| - |V| \le |C_\psi(V \cup \{x\})| - |V| = \delta_\psi(V \cup \{x\}) + 1 \le k + 1.$$
This proves (1). If $\delta^*(\psi[x = a]) = k + 1$, every inequality is an equality: $\delta_\psi(V \cup \{x\}) = k$ (so $B := V \cup \{x\}$ is a $k$-critical block containing $x$) and $|S| = |C_\psi(B)|$ (so $S = C_\psi(B)$, meaning no clause of $C_\psi(B)$ contains $p$). $\square$

---

### Theorem 1 (Generalization of Savický–Kučera Theorem 5.9 to All $k \ge 0$)

Let $\psi$ be a CNF formula with $\delta^*(\psi) = k \ge 0$ and $\square \notin \psi$. If for every variable $x \in \mathrm{var}(\psi)$ there exists $a_x \in \{0, 1\}$ such that $\delta^*(\psi[x = a_x]) = k + 1$, then **$\psi$ is pure literal satisfiable**. (In particular, if $\psi \neq \emptyset$, then $\psi$ contains a pure literal.)

*Proof.* If $\psi = \emptyset$, it is trivially pure literal satisfiable. Otherwise, since $\square \notin \psi$, $\mathrm{var}(\psi) \neq \emptyset$. For each $x \in \mathrm{var}(\psi)$, let $p_x$ be the literal of $x$ satisfied by $x = a_x$. By Lemma C(2), there exists at least one $k$-critical block containing $x$ in whose limited clauses $p_x$ does not occur. By Lemma B(1), the intersection
$$B_x := \bigcap \{B \subseteq \mathrm{var}(\psi) : x \in B \text{ and } \delta_\psi(B) = k\}$$
is a well-defined $k$-critical block containing $x$, and **no clause of $C_\psi(B_x)$ contains $p_x$**.

First, $p_x$ is uniquely determined: if both $x$ and $\neg x$ satisfied $\delta^*(\psi[x = a]) = k + 1$, then neither $x$ nor $\neg x$ would occur in $C_\psi(B_x)$, so $C_\psi(B_x \setminus \{x\}) = C_\psi(B_x)$ and $\delta_\psi(B_x \setminus \{x\}) = \delta_\psi(B_x) + 1 = k + 1$, contradicting $\delta^*(\psi) = k$.

Fix a maximum matching $M$ of $I(\psi)$, and define the strict partial order $x \prec y \iff B_x \subsetneq B_y$ on $\mathrm{var}(\psi)$. Pick any linear extension $x_1, \dots, x_n$ of $\prec$ (so $x_i \prec x_j \implies i < j$). Set $l_i := \neg p_{x_i}$. We prove that $(l_n, l_{n-1}, \dots, l_1)$ is a satisfying pure literal sequence for $\psi$:

- Fix $i \in \{1, \dots, n\}$, and suppose a clause $C \in \psi$ contains $p_{x_i} = \neg l_i$. Since $p_{x_i}$ does not occur in $C_\psi(B_{x_i})$, we have $C \notin C_\psi(B_{x_i})$. By Lemma B(2) applied to $B_{x_i}$, $C$ is matched in $M$ to some variable $x_j \in \mathrm{var}(\psi) \setminus B_{x_i}$. By Lemma B(2) applied to $B_{x_j}$, since $x_j \in B_{x_j}$, we have $C \in C_\psi(B_{x_j})$. Thus $x_i \in \mathrm{var}(C) \subseteq B_{x_j}$, so $B_{x_i} \subseteq B_{x_j}$ by minimality of $B_{x_i}$. Since $C \in C_\psi(B_{x_j}) \setminus C_\psi(B_{x_i})$, we have $B_{x_i} \subsetneq B_{x_j}$, hence $x_i \prec x_j$ and $j > i$.
- By downward induction on $i = n, \dots, 1$, every clause $C$ containing $\neg l_i$ is matched to some $x_j$ with $j > i$. Since $C \in C_\psi(B_{x_j})$ and $p_{x_j}$ does not occur in $C_\psi(B_{x_j})$, the literal of $x_j$ in $C$ is $\neg p_{x_j} = l_j$, so $C$ is already satisfied (deleted) by $l_j$ in $\psi[l_n, \dots, l_{i+1}]$. Hence $l_i$ is pure or irrelevant in $\psi[l_n, \dots, l_{i+1}]$.
- Finally, every clause $C \in \psi$ is non-empty (since $\square \notin \psi$): if $C$ is matched in $M$ to some variable $x_r$, then Lemma B(2) applied to $B_{x_r}$ gives $C \in C_\psi(B_{x_r})$; if $C$ is unmatched in $M$, pick any $x_r \in \mathrm{var}(C)$ — by Lemma B(2) applied to $B_{x_r}$, all unmatched clauses of $M$ lie in $C_\psi(B_{x_r})$. Either way $C \in C_\psi(B_{x_r})$, so the literal of $x_r$ in $C$ cannot be $p_{x_r}$ and must therefore be $\neg p_{x_r} = l_r$. Hence $(l_n, \dots, l_1)$ satisfies **every** clause of $\psi$, so $\psi[l_n, \dots, l_1] = \emptyset$. $\square$

*(Equivalently, we obtain the clean contrapositive used by our algorithm: **if $\psi$ is non-empty, $\square \notin \psi$, $\delta^*(\psi) = k \ge 0$, and $\psi$ has no pure literal, then there exists $x \in \mathrm{var}(\psi)$ such that $\delta^*(\psi[x = 0]) \le k$ and $\delta^*(\psi[x = 1]) \le k$.**)*

---

## 3. The Class $\mathcal{U}_k$ and the FPT-Delay Algorithm

Fix an integer $k \ge 0$. Define $\mathcal{U}_k$ to be the class of all **satisfiable** CNF formulas $\phi$ whose unique reduced formula $\psi = \phi[L]$ returned by `FindPLS(φ)` satisfies $\delta^*(\psi) \le k$.
(Note: $\mathcal{U}_0$ consists of the pure literal matched formulas of Savický & Kučera, 2016, Definition 5.2.)

### Lemma D (Splitting Property and Splitting Complexity of $\mathcal{U}_k$)

For every integer $k \ge 0$:
1. $\mathcal{U}_k$ has the **splitting property** (Savický & Kučera, 2016, Definition 3.1): every $\phi \in \mathcal{U}_k$ with $\mathrm{var}(\phi) \neq \emptyset$ has a variable $x \in \mathrm{var}(\phi)$ such that for each $a \in \{0, 1\}$, if $\phi[x = a]$ is satisfiable then $\phi[x = a] \in \mathcal{U}_k$.
2. Given $\phi \in \mathcal{U}_k$ with $n = |\mathrm{var}(\phi)|$ variables and length $\|\phi\|$, the splitting problem relative to $\mathcal{U}_k$ (find such an $x$ and decide satisfiability of $\phi[x = 0]$ and $\phi[x = 1]$) can be solved in deterministic time:
   - $O(n \|\phi\|)$ when $k = 0$;
   - $O(n \|\phi\| + 2^k n^3)$ in general (using Szeider's algorithm for SAT parameterized by maximum deficiency; Szeider, 2003, *COCOON*, LNCS 2697, pp. 548–558; 2004, *JCSS* **69**(4):656–674).

*Proof.* Run `FindPLS(φ)` in $O(\|\phi\|)$ time (Savický & Kučera, Lemma 6.1) to obtain a maximal strict pure literal sequence $L$ and reduced formula $\psi = \phi[L]$. Since $\phi \in \mathcal{U}_k$, we have $\delta^*(\psi) \le k$, $\psi$ is satisfiable (so $\square \notin \psi$), and $\psi$ has no pure literal.

- **Case 1 ($\psi = \emptyset$).** Then $\phi$ is pure literal satisfiable. Extend $L$ arbitrarily to cover all variables of $\mathrm{var}(\phi)$ and pick the last variable $x$ of the extended sequence. By Savický and Kučera's Lemma 4.5, for each $a \in \{0, 1\}$, $\phi[x = a]$ is satisfiable iff $\square \notin \phi[x = a]$, and whenever satisfiable it is pure literal satisfiable (hence in $\mathcal{U}_k$, since its `FindPLS` reduction is $\emptyset$ with $\delta^*(\emptyset) = 0 \le k$). Total time: $O(\|\phi\|)$.
- **Case 2 ($\psi \neq \emptyset$ and $\psi$ contains a unit clause $\{l\}$).** Set $x := \mathrm{var}(l)$. Then $\square \in \phi[l = 0]$, so $\phi[l = 0]$ is unsatisfiable. Since $\phi$ is satisfiable, $\phi[l = 1]$ is satisfiable. Because $l$ still occurs in $\psi = \phi[L]$, $x$ does not appear in $L$; thus $L$ is a pure literal sequence for $\phi[l = 1]$ and $(\phi[l = 1])[L] = \psi[l = 1]$. By Lemma A(3), $\delta^*(\psi[l = 1]) \le \delta^*(\psi) \le k$. Continuing `FindPLS` on $\psi[l = 1]$ yields the unique reduced formula of $\phi[l = 1]$ (Corollary 4.4), whose maximum deficiency is $\le \delta^*(\psi[l = 1]) \le k$ by Lemma A(2). Hence $\phi[l = 1] \in \mathcal{U}_k$. Total time: $O(\|\phi\|)$.
- **Case 3 ($\psi \neq \emptyset$, no pure literals, no unit clauses, no empty clause).** Compute a maximum matching $M$ of $I(\psi)$ using Hopcroft–Karp in $O(\|\psi\| \sqrt{n})$ time, and set $k' := |\psi| - |M| = \delta^*(\psi) \le k$.
  - If $k' < k$, pick any $x \in \mathrm{var}(\psi)$; by Lemma C(1), $\delta^*(\psi[x = a]) \le k' + 1 \le k$ for both $a \in \{0, 1\}$.
  - If $k' = k$, since $\psi \neq \emptyset$, $\square \notin \psi$, and $\psi$ has no pure literal, Theorem 1 guarantees the existence of $x \in \mathrm{var}(\psi)$ with $\delta^*(\psi[x = 0]) \le k$ and $\delta^*(\psi[x = 1]) \le k$. To find $x$ in $O(n \|\psi\|)$ time, iterate over $v \in \mathrm{var}(\psi)$ and $a \in \{0, 1\}$: construct and deduplicate $\psi[v = a]$ in $O(n + \|\psi\|)$ time (using AHU variable-length radix sort on sorted clauses), and restrict $M$ to a matching $M'$ of $I(\psi[v = a])$ by deleting edges incident to $v$, to satisfied clauses, and to deduplicated clause copies. Deleting a satisfied or duplicate clause reduces $|\text{clauses}| - |\text{matching}|$ by at most $0$ (it drops $1$ clause and at most $1$ matched edge), and deleting $v$ removes at most $1$ matched edge, so $|\psi[v = a]| - |M'| \le k + 1$. If $|\psi[v = a]| - |M'| \le k$, then $\delta^*(\psi[v = a]) \le k$. Otherwise $|\psi[v = a]| - |M'| = k + 1$, and by Berge's theorem $\delta^*(\psi[v = a]) \le k$ iff there exists an $M'$-augmenting path in $I(\psi[v = a])$, testable by a single BFS in $O(n + \|\psi\|)$ time. Total time to find $x$: $O(n(n + \|\psi\|)) = O(n \|\phi\|)$ (since every $v \in \mathrm{var}(\psi)$ occurs in at least one clause, $n \le \|\psi\| \le \|\phi\|$).
  - Now $x \in \mathrm{var}(\psi)$ does not occur in $L$. Therefore, for each $a \in \{0, 1\}$, $L$ is a pure literal sequence for $\phi[x = a]$ with $(\phi[x = a])[L] = \psi[x = a]$. By Corollary 4.4 and Lemma A(2), the unique `FindPLS`-reduced formula of $\phi[x = a]$ has maximum deficiency $\le \delta^*(\psi[x = a]) \le k$. Moreover, $\phi[x = a]$ is satisfiable iff $\psi[x = a]$ is satisfiable.
  - When $k = 0$, $\delta^*(\psi[x = a]) = 0$, so both $\psi[x = 0]$ and $\psi[x = 1]$ are matched and trivially satisfiable (zero SAT-oracle calls; time $O(n \|\phi\|)$).
  - For general $k \ge 0$, test satisfiability of $\psi[x = 0]$ and $\psi[x = 1]$ (each having at most $n - 1$ variables, at most $n - 1 + k$ clauses, and maximum deficiency $\le k$) using Szeider's (2003/2004) algorithm in time $O(2^k n^3)$ per call. (Note that for a set-CNF with $|\psi| \le n + k$, $\|\psi\| \le n(n + k) = n^2 + nk \le 2 \cdot 2^k n^2$, so $O(2^k n^3)$ dominates $O(n \|\psi\|)$.) Whenever $\phi[x = a]$ is satisfiable, $\phi[x = a] \in \mathcal{U}_k$. Total time: $O(n \|\phi\| + 2^k n^3)$. $\square$

---

### Theorem 2 (FPT-Delay Model Enumeration Parameterized by Maximum Deficiency)

Given any CNF formula $\phi_0$ on $n_0$ variables (defined as $\mathrm{var}(\phi_0)$) with length $\|\phi_0\|$ and maximum deficiency $k_0 = \delta^*(\phi_0)$, there is a deterministic, polynomial-space ($O(n_0^2 + \|\phi_0\|)$) algorithm that enumerates all models $T(\phi_0)$ without duplicates with delay
$$O\bigl(n_0^2 \|\phi_0\| + 2^k n_0^4\bigr) \le O\bigl(n_0^2 \|\phi_0\| + 2^{k_0} n_0^4\bigr) = O\bigl(2^{k_0} n_0^4\bigr),$$
where $k := \delta^*(\mathrm{FindPLS}(\phi_0)) \le k_0$ (and delay $O(n_0^2 \|\phi_0\|)$ when $k = 0$).

*(If the input additionally declares irrelevant variables outside $\mathrm{var}(\phi_0)$, each 1-leaf expands over them in $O(1)$ amortized / $O(n_{\mathrm{decl}})$ worst-case time per model, yielding delay $O(n_0^2 \|\phi_0\| + 2^k n_0^4 + n_{\mathrm{decl}})$.)*

*Proof.*
1. **Preprocessing / Root check:** Run `FindPLS(φ_0)` in $O(\|\phi_0\|)$ time to get $\psi_0$, compute $k := \delta^*(\psi_0)$ via Hopcroft–Karp in $O(\|\psi_0\| \sqrt{n_0})$ time (by Lemma A(2), $k \le k_0$), and run Szeider's (2003/2004) algorithm once on $\psi_0$ in $O(2^k n_0^3)$ time. If $\psi_0$ is unsatisfiable (or contains $\square$), $\phi_0$ has no models; terminate immediately within time $O(\|\phi_0\| + 2^k n_0^3)$.
   *(If $\phi_0 = \emptyset$, output the unique empty assignment and terminate. If $k = 0$, no Szeider call is needed: $\psi_0$ is matched, hence satisfiable.)*
2. **DFS splitting tree over $\mathcal{U}_k$:** Otherwise $\phi_0 \in \mathcal{U}_k$. Maintain a stack of postponed partial assignments whose induced restricted formulas lie in $\mathcal{U}_k$, initialized with the empty assignment (representing $\phi_0$). In each step:
   - Pop a postponed partial assignment $\alpha$ (if the stack is empty, all models have been output; terminate in $O(1)$ time). Construct $\phi = \phi_0[\alpha]$ in $O(\|\phi_0\|)$ time.
   - Repeatedly apply Lemma D(2) to $\phi$ while $\phi \neq \emptyset$ (note: once Case 1 is entered, $\phi$ is pure literal satisfiable, so the algorithm may optionally stay in Savický–Kučera's $O(\|\phi_0\|)$-delay PLS mode for the entire subtree). At each node, if both $\phi[x = 0]$ and $\phi[x = 1]$ are satisfiable, push $(\alpha \cup \{x = 1\})$ onto the stack and descend to $\phi[x = 0]$; otherwise descend to the unique satisfiable child. Since every node is in $\mathcal{U}_k$, every step strictly decreases $|\mathrm{var}(\phi)|$, so a 1-leaf ($\phi = \emptyset$) is reached in at most $n_0$ steps, in total time $O\bigl(n_0^2 \|\phi_0\| + 2^k n_0^4\bigr)$ (at each of the at most $n_0$ steps, Lemma D(2) takes $O(n_0 \|\phi_0\| + 2^k n_0^3)$, matching Savický–Kučera's exact Corollary 6.4 bound $O(n_0^2 \|\phi_0\|)$ at $k = 0$; note also that for any set-CNF $\phi_0$ with $k_0 = \delta^*(\phi_0)$, $|\phi_0| \le n_0 + k_0$ implies $\|\phi_0\| \le n_0(n_0 + k_0) \le 2 \cdot 2^{k_0} n_0^2$, so $O(n_0^2 \|\phi_0\| + 2^{k_0} n_0^4) = O(2^{k_0} n_0^4)$).
   - At a 1-leaf at depth $d$ with $f = n_0 - d$ unassigned variables from $\mathrm{var}(\phi_0)$, output the first extension in $O(n_0)$ time and push the remaining $f$ branching choices (or iterate through all $2^f$ extensions in binary-counter/Gray-code order in $O(n_0)$ time per model before returning to the DFS stack).
3. **Correctness & no duplicates:** Different leaves of a binary decision tree represent pairwise disjoint sets of assignments partitioning $T(\phi_0)$, and 0-leaves represent unsatisfiable subformulas (no models). Hence every model of $\phi_0$ is output **exactly once**.
4. **Space:** The DFS stack stores at most $n_0$ partial assignments (each of size $\le n_0$), plus one working copy of $\phi_0$ and auxiliary matching/radix-sort arrays of size $O(\|\phi_0\|)$, for total space $O(n_0^2 + \|\phi_0\|)$ (well within polynomial space).
5. **Delay:** Between consecutive outputs (and before the first output, and after the last output before termination), the elapsed time is at most $O\bigl(n_0^2 \|\phi_0\| + 2^k n_0^4\bigr)$ (and $O(n_0^2 \|\phi_0\|)$ when $k = 0$). $\square$

*(Remark — Tighter modularity: Theorem 2 works verbatim with **any** SAT oracle for CNFs of maximum deficiency $\le k$ running in time $T_{\mathrm{SAT}}(k, n, L)$, giving delay $O\bigl(n_0^2 \|\phi_0\| + n_0 \cdot T_{\mathrm{SAT}}(k, n_0, \|\phi_0\|)\bigr)$. Plugging in Szeider (2003/2004)'s $T_{\mathrm{SAT}}(k, n, L) = O(2^k n^3)$ yields $O(n_0^2 \|\phi_0\| + 2^k n_0^4) = O(2^{k_0} n_0^4)$ for set-CNFs.)*

---

## 4. Exact Verification and AST Audit

[verify.py](verify.py) is a strictly deterministic, pure-integer, AST-audited Python script (only `ast` and `sys` imported; zero `random`, floats, complex numbers, division, floor-division, modulo, exponentiation, shifts, or bitwise operations). It checks:
1. Hall-characterization identity $\delta^*(\psi) = |\psi| - |M_{\max}| = \max_V \delta_\psi(V)$ (Lemma A(1)) and pure-literal / unit-clause deficiency monotonicity (Lemma A(2)–(3));
2. Closure of $k$-critical blocks under $\cap, \cup$ and matching lock-in (Lemma B(1)–(2)) across $k \in \{0, 1, 2, 3\}$;
3. Deficiency jump bound and equality block witness $p \notin C_\psi(B)$ (Lemma C(1)–(2));
4. Exact dichotomy of Theorem 1, including constructing the explicit satisfying pure literal sequence $(\neg p_{x_n}, \dots, \neg p_{x_1})$ whenever no $k$-preserving split variable exists;
5. Targeted edge-case gadgets (`empty`, `unit_unsat`, `mu1`, `mu2`, `k0_matched_no_pure`, `k1_sat_nested_blocks`, `k2_sat_dedup_collision`, `k1_unit_chain`, `irrelevant_var`, `k2_unsat_no_pure`) plus `400` deterministic LCG random CNF formulas ($n \in [1, 7], m \in [1, n + 4]$), running the full `EnumMaxDef` splitting algorithm (with single-BFS augmenting-path check starting from restricted matching $M'$) and asserting **exact set equality** with brute-force model sets and **zero duplicates**.

*(The finite checks in `verify.py` use a brute-force SAT oracle strictly for small-instance verification and do not re-implement Szeider's (2003/2004) $O(2^k n^3)$ algorithm or prove the general theorem by exhaustion.)*

---

## 5. Scope, Dependencies, and Non-Claims

- **External theorem cited:** Szeider (2003, *COCOON 2003*, LNCS 2697, pp. 548–558; 2004, *JCSS* **69**(4):656–674, `doi:10.1016/j.jcss.2004.04.009`), $O(2^k n^3)$ satisfiability algorithm for CNFs of maximum deficiency $\le k$, as also cited verbatim in Savický and Kučera (2016, p. 381). *(Note: Szeider's full journal/repository PDF was behind a publisher paywall / repository HTML interstitial and was not directly read; the $O(2^k n^3)$ bound is verified via Savický & Kučera 2016 p. 381 and scholarly secondary summaries.)*
- **Covers:** Unrestricted-order, duplicate-free, polynomial-space FPT-delay enumeration of all models of a general CNF formula parameterized by maximum deficiency $\delta^*(\phi_0)$ (answering §8, p. 400).
- **Does not claim:** Lexicographic/weight-ordered enumeration, optimality of the $2^k$ base or $n_0^4$ polynomial degree, `#SAT` tractability (already `#P`-complete at $k = 0$), or any result for linearly satisfiable formulas (already ruled out unless $\mathrm{P} = \mathrm{NP}$ in §7).
- **Disclaimer:** Not externally peer reviewed and not formalized in Lean 4.
