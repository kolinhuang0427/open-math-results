# Proof: No Polynomial Kernel for BMVA Parameterized by $k$ Alone

## Theorem

**Theorem 1.** Unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$, **Multidimensional Binary Vector Assignment (BMVA)** parameterized by the standard parameter $k$ alone admits no polynomial compression, and in particular no polynomial kernel.

The lower bound holds even when restricted to instances $\mathcal{I}[M, n, p, k]$ in which:
1. every set $V^i$ ($i \in [M]$) consists of $n$ **pairwise distinct** binary vectors in $\{0, 1\}^p$ (strict-set convention, hence also under the multiset convention of Bougeret et al., 2017), and
2. $n \le k$, $p \le k$, and every coordinate $r \in [p]$ is $0$ in at least one vector of the instance (so the preprocessing rules of Lemmas 1 and 2 of Bougeret et al., 2017 do not reduce the instance).

Furthermore, because $n = 2N$ and $p = 2N + 1$ are also bounded by $O(\sqrt{k})$ in our construction, no polynomial kernel exists even when parameterized by $k + n + p$ unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ (showing that the dependence on $m$ in the $O(k^2 m)$ kernel of Theorem 1 in Bougeret et al., 2017 cannot be removed).

---

## 1. Preliminaries and Zero-Set Formulation

Let $\mathcal{I}[M, n, p, k]$ be an instance of **BMVA** (Problem 1 of Bougeret et al., 2017, pp. 1–2) with sets $V^1, \dots, V^M$, each containing $n$ binary vectors in $\{0, 1\}^p$, where the coordinates are indexed by a finite set $U$ of size $p$.

For any binary vector $v \in \{0, 1\}^U$, define its **zero-set**
$$Z(v) := \{r \in U : v[r] = 0\} \subseteq U.$$
The map $v \mapsto Z(v)$ is a bijection between $\{0, 1\}^U$ and $2^U$ with the following exact properties:
- For any two vectors $u, v \in \{0, 1\}^U$, the bitwise AND satisfies $Z(u \land v) = Z(u) \cup Z(v)$.
- For any stack $s = (v^s_1, \dots, v^s_M)$ with $v^s_i \in V^i$, its stack vector $v_s = \bigwedge_{i=1}^M v^s_i$ has zero-set
  $$Z(v_s) = \bigcup_{i=1}^M Z(v^s_i)$$
  and cost $c(v_s) = |Z(v_s)|$.
- **Characterization of feasible solutions via target zero-sets.**
  - *Forward:* Given any $n$ subsets $S_1, \dots, S_n \subseteq U$ such that for every $i \in [M]$ there exists a bijection $\pi_i : [n] \to [n]$ satisfying $Z(v^i_\ell) \subseteq S_{\pi_i(\ell)}$ for all $\ell \in [n]$, the stacks
    $$s_j := \bigl(v^1_{\pi_1^{-1}(j)}, \dots, v^M_{\pi_M^{-1}(j)}\bigr) \quad (j \in [n])$$
    are $n$ disjoint stacks satisfying $Z(v_{s_j}) = \bigcup_{i=1}^M Z(v^i_{\pi_i^{-1}(j)}) \subseteq S_j$ for every $j \in [n]$, hence $c(S) = \sum_{j=1}^n |Z(v_{s_j})| \le \sum_{j=1}^n |S_j|$.
  - *Backward:* Conversely, any set $S = \{s_1, \dots, s_n\}$ of $n$ disjoint stacks defines $n$ subsets $S_j := Z(v_{s_j}) \subseteq U$ with total cost $c(S) = \sum_{j=1}^n |S_j|$ such that for every $i \in [M]$, the assignment of vectors of $V^i$ to stacks gives a bijection $\pi_i : [n] \to [n]$ with $Z(v^i_\ell) \subseteq S_{\pi_i(\ell)}$ for all $\ell \in [n]$.

We also need the following elementary, completely constructive matching lemma (used solely to ensure that all $n$ vectors in every set $V^i$ are pairwise distinct).

**Lemma 1 (Explicit Derangement Matching).** Let $L$ be a finite set and let $A, B \subseteq L$ satisfy $|A| = |B| = q \ge 2$. Then there exists a bijection $\pi : A \to B$ such that $\pi(a) \neq a$ for every $a \in A$.

*Proof.* Set $I := A \cap B$, $A' := A \setminus B$, and $B' := B \setminus A$. Since $|A| = |B| = q$, we have $|A'| = |B'| = q - |I|$.
- **Case 1 ($|I| = 0$):** $A$ and $B$ are disjoint, so any bijection $\pi : A \to B$ satisfies $\pi(a) \neq a$ for all $a \in A$.
- **Case 2 ($|I| \ge 2$):** List $I = (z_1, \dots, z_r)$ with $r = |I| \ge 2$. Map $z_t \mapsto z_{t+1}$ for $1 \le t < r$, map $z_r \mapsto z_1$, and map $A'$ bijectively onto $B'$. Every $z_t \in I$ maps to a distinct element of $I$, and every $a \in A'$ maps into $B' = B \setminus A$, so $\pi(a) \neq a$ everywhere.
- **Case 3 ($|I| = 1$):** Write $I = \{z\}$. Since $q \ge 2$, we have $|A'| = |B'| = q - 1 \ge 1$. Pick any $a_0 \in A'$ and $b_0 \in B'$. Define $\pi(z) := b_0$, $\pi(a_0) := z$, and map $A' \setminus \{a_0\}$ bijectively onto $B' \setminus \{b_0\}$. Since $b_0 \notin A$ and $a_0 \notin B$, we have $z \neq b_0$ and $a_0 \neq z$, and elements of $A' \setminus \{a_0\}$ map into $B' \setminus \{b_0\} \subseteq B \setminus A$. Thus $\pi : A \to B$ is a bijection with $\pi(a) \neq a$ for all $a \in A$. $\square$

---

## 2. Polynomial-Time Reduction from CNF-SAT to BMVA

Let $\Phi = C_1 \land \dots \land C_m$ be an arbitrary **CNF-SAT** formula on $N \ge 2$ Boolean variables $x_1, \dots, x_N$ and $m \ge 0$ clauses, where each clause $C_i$ is viewed as a subset of the $2N$-element literal set
$$L := \{x_1, \bar{x}_1, \dots, x_N, \bar{x}_N\}.$$
(Duplicate literals within a clause may be removed in linear time without changing satisfiability; empty clauses $C_i = \emptyset$, unit clauses, and tautological clauses $\{x_a, \bar{x}_a\} \subseteq C_i$ are all permitted without special casing.)

### Construction of $\mathcal{I}(\Phi) = \mathcal{I}[M, n, p, k]$

Fix a fresh symbol $\star \notin L$ and set the coordinate index set to
$$U := L \cup \{\star\}, \qquad p := |U| = 2N + 1.$$
Set the number of vectors per set, the number of sets, and the cost budget to
$$n := 2N, \qquad M := m + 2, \qquad k := 4N^2 - N.$$
Specify the $M = m + 2$ sets of $2N$ binary vectors via their zero-sets in $U$:

1. **Literal-locking set $V_{\mathrm{lit}}$ ($2N$ vectors):**
   $$V_{\mathrm{lit}} := \bigl\{\, L \setminus \{\ell\} \;:\; \ell \in L \,\bigr\}.$$
2. **Variable-selection set $V_{\mathrm{var}}$ ($2N$ vectors):**
   - For each variable index $a \in [N]$, one **pair vector**
     $$B_a := (L \setminus \{x_a, \bar{x}_a\}) \cup \{\star\}.$$
   - For each variable index $a \in [N]$, one **dummy singleton vector**
     $$D_a := \{x_a\}.$$
3. **Clause sets $V^{C_i}$ for each $i \in [m]$ ($2N$ vectors each):**
   - One **clause vector**
     $$W_i := (L \setminus C_i) \cup \{\star\}.$$
   - $2N - 1$ **dummy singleton vectors**
     $$E_\ell := \{\ell\} \qquad \text{for every } \ell \in L \setminus \{x_1\}.$$

*(Remark: Under the multiset convention of Bougeret et al., 2017, all dummy vectors $D_a$ and $E_\ell$ can alternatively be replaced by copies of the all-$1$ vector $\emptyset$; the proof below works verbatim for both, and using distinct singletons guarantees pairwise distinctness inside every set $V^i$.)*

### Well-Formedness and Structural Properties

**Lemma 2.** For every $N \ge 2$ and $m \ge 0$, the constructed instance $\mathcal{I}(\Phi)$ can be built in time $O((m + 2) N^2)$ and satisfies:
1. Every set $V_{\mathrm{lit}}, V_{\mathrm{var}}, V^{C_1}, \dots, V^{C_m}$ consists of exactly $2N$ **pairwise distinct** binary vectors in $\{0, 1\}^U$.
2. $n = 2N \le 4N^2 - N = k$ and $p = 2N + 1 \le 4N^2 - N = k$.
3. Every coordinate $r \in U$ takes value $0$ in at least one vector of $\mathcal{I}(\Phi)$.

*Proof.*
1. In $V_{\mathrm{lit}}$, the sets $L \setminus \{\ell\}$ ($\ell \in L$) are pairwise distinct because $\ell$ is the unique element of $L$ omitted. In $V_{\mathrm{var}}$, the $N$ sets $B_a$ all contain $\star$ and are pairwise distinct because $\{x_a, \bar{x}_a\}$ are pairwise disjoint across $a \in [N]$, while the $N$ sets $D_a = \{x_a\}$ do not contain $\star$ and are pairwise distinct. In each $V^{C_i}$, $W_i$ contains $\star$ whereas the $2N - 1$ pairwise distinct sets $E_\ell = \{\ell\}$ ($\ell \in L \setminus \{x_1\}$) do not contain $\star$.
2. For $N \ge 2$, $4N^2 - N - (2N + 1) = 4N^2 - 3N - 1 = (N - 1)(4N + 1) \ge 9 > 0$, so $n < p < k$.
3. Every $\ell \in L$ belongs to $L \setminus \{\ell'\}$ for all $2N - 1 \ge 3$ literals $\ell' \neq \ell$ in $V_{\mathrm{lit}}$, and $\star$ belongs to $B_a$ for all $N \ge 2$ indices $a \in [N]$ in $V_{\mathrm{var}}$.
Finally, writing $m + 2$ sets of $2N$ vectors of length $2N + 1$ takes $O((m + 2) N^2)$ time. $\square$

### Correctness of the Reduction

**Lemma 3.** For every CNF formula $\Phi = C_1 \land \dots \land C_m$ over $N \ge 2$ variables, $\Phi$ is satisfiable if and only if $\mathcal{I}(\Phi)$ admits a set of $2N$ disjoint stacks of total cost at most $k = 4N^2 - N$. Moreover, when $\Phi$ is satisfiable, the minimum possible cost is exactly $4N^2 - N$.

*Proof.*

**($\Rightarrow$) Satisfiable implies BMVA cost $\le 4N^2 - N$.**
Suppose $\tau : \{x_1, \dots, x_N\} \to \{\text{True}, \text{False}\}$ satisfies $\Phi$. For each $a \in [N]$, let $\ell_a \in \{x_a, \bar{x}_a\}$ be the literal evaluating to True under $\tau$, and let $\bar{\ell}_a$ be its complementary literal (evaluating to False). Define $2N$ target zero-sets indexed by $\ell \in L$:
$$S_{\ell_a} := (L \setminus \{\ell_a\}) \cup \{\star\}, \qquad S_{\bar{\ell}_a} := L \setminus \{\bar{\ell}_a\} \qquad (a \in [N]).$$
Observe that $|S_{\ell_a}| = 2N$ and $|S_{\bar{\ell}_a}| = 2N - 1$, so
$$\sum_{\ell \in L} |S_\ell| = N(2N) + N(2N - 1) = 4N^2 - N = k.$$
We exhibit a valid containment-respecting bijection from each set of $\mathcal{I}(\Phi)$ into $\{S_\ell : \ell \in L\}$:
- **$V_{\mathrm{lit}}$:** Assign $L \setminus \{\ell\} \mapsto S_\ell$ for every $\ell \in L$. Clearly $L \setminus \{\ell\} \subseteq S_\ell$.
- **$V_{\mathrm{var}}$:** For each $a \in [N]$, assign $B_a = (L \setminus \{x_a, \bar{x}_a\}) \cup \{\star\} \mapsto S_{\ell_a}$; since $\ell_a \in \{x_a, \bar{x}_a\}$, we have $L \setminus \{x_a, \bar{x}_a\} \subseteq L \setminus \{\ell_a\}$ and $\star \in S_{\ell_a}$, so $B_a \subseteq S_{\ell_a}$. The remaining $N$ unoccupied target sets are $\{S_\ell : \ell \in B\}$ where $B := \{\bar{\ell}_1, \dots, \bar{\ell}_N\}$, and the remaining $N$ vectors are $\{D_a = \{x_a\} : x_a \in A\}$ where $A := \{x_1, \dots, x_N\}$. Since $|A| = |B| = N \ge 2$, Lemma 1 yields a bijection $\pi_{\mathrm{var}} : A \to B$ with $\pi_{\mathrm{var}}(x_a) \neq x_a$ for all $a \in [N]$. Assign $D_a = \{x_a\} \mapsto S_{\pi_{\mathrm{var}}(x_a)}$; since $x_a \neq \pi_{\mathrm{var}}(x_a)$, we have $\{x_a\} \subseteq L \setminus \{\pi_{\mathrm{var}}(x_a)\} = S_{\pi_{\mathrm{var}}(x_a)}$.
- **Each $V^{C_i}$ ($i \in [m]$):** Since $\tau$ satisfies $C_i$, there exists some index $a \in [N]$ such that $\ell^* := \ell_a \in C_i$. Assign $W_i = (L \setminus C_i) \cup \{\star\} \mapsto S_{\ell^*}$; since $\ell^* \in C_i$, we have $L \setminus C_i \subseteq L \setminus \{\ell^*\}$ and $\star \in S_{\ell^*}$, hence $W_i \subseteq S_{\ell^*}$. The remaining $2N - 1$ unoccupied target sets are $\{S_\ell : \ell \in L \setminus \{\ell^*\}\}$, and the remaining $2N - 1$ vectors are $\{E_\ell = \{\ell\} : \ell \in L \setminus \{x_1\}\}$. Since $|L \setminus \{x_1\}| = |L \setminus \{\ell^*\}| = 2N - 1 \ge 3 \ge 2$, Lemma 1 gives a bijection $\pi_i : L \setminus \{x_1\} \to L \setminus \{\ell^*\}$ with $\pi_i(\ell) \neq \ell$ for all $\ell \in L \setminus \{x_1\}$. Assign $E_\ell = \{\ell\} \mapsto S_{\pi_i(\ell)}$; since $\ell \neq \pi_i(\ell)$, we have $\{\ell\} \subseteq L \setminus \{\pi_i(\ell)\} \subseteq S_{\pi_i(\ell)}$.

By the zero-set characterization in Section 1, these bijections define $2N$ disjoint stacks of total cost at most $\sum_{\ell \in L} |S_\ell| = 4N^2 - N$.

**($\Leftarrow$) BMVA cost $\le 4N^2 - N$ implies satisfiable (and cost $= 4N^2 - N$).**
Suppose $S = \{s_1, \dots, s_{2N}\}$ is a set of $2N$ disjoint stacks for $\mathcal{I}(\Phi)$ of total cost $c(S) = \sum_{j=1}^{2N} |Z(v_{s_j})| \le 4N^2 - N$.

1. **Matching $V_{\mathrm{lit}}$:** Since the $2N$ vectors of $V_{\mathrm{lit}}$ belong to $2N$ distinct stacks, we may relabel the stacks as $\{s_\ell : \ell \in L\}$ (with final zero-sets $S_\ell := Z(v_{s_\ell}) \subseteq L \cup \{\star\}$) so that $L \setminus \{\ell\} \subseteq S_\ell$ for every $\ell \in L$. Consequently, $|S_\ell \cap L| \ge 2N - 1$ for every $\ell \in L$, and hence
   $$\sum_{\ell \in L} |S_\ell \cap L| \ge 2N(2N - 1) = 4N^2 - 2N.$$
2. **Matching $V_{\mathrm{var}}$:** The $N$ pair vectors $B_1, \dots, B_N \in V_{\mathrm{var}}$ must belong to $N$ distinct stacks, and each $B_a$ contains $\star$. Writing $T := \{\ell \in L : \star \in S_\ell\}$, it follows that $|T| \ge N$.
3. **Tightness of the cost bound:** Because $L$ and $\{\star\}$ are disjoint,
   $$4N^2 - N \ge c(S) = \sum_{\ell \in L} |S_\ell| = \sum_{\ell \in L} |S_\ell \cap L| + |T| \ge (4N^2 - 2N) + N = 4N^2 - N.$$
   Therefore equality holds everywhere:
   - $c(S) = 4N^2 - N$;
   - for every $\ell \in L$, $|S_\ell \cap L| = 2N - 1$, which together with $L \setminus \{\ell\} \subseteq S_\ell \cap L$ forces **$S_\ell \cap L = L \setminus \{\ell\}$**;
   - **$|T| = N$** (exact number of stacks containing $\star$).
4. **Consistency of the truth assignment:** For each variable $a \in [N]$, let $s_{\ell_a}$ ($\ell_a \in L$) be the stack containing $B_a \in V_{\mathrm{var}}$. Since $B_a = (L \setminus \{x_a, \bar{x}_a\}) \cup \{\star\} \subseteq S_{\ell_a}$, we obtain:
   - $\star \in S_{\ell_a}$, so $\ell_a \in T$;
   - $L \setminus \{x_a, \bar{x}_a\} \subseteq S_{\ell_a} \cap L = L \setminus \{\ell_a\}$, which implies $\ell_a \in \{x_a, \bar{x}_a\}$.
   Since the $N$ sets $\{x_a, \bar{x}_a\}$ ($a \in [N]$) are pairwise disjoint, the literals $\ell_1, \dots, \ell_N$ are $N$ pairwise distinct elements of $T$. Because $|T| = N$, we conclude $T = \{\ell_1, \dots, \ell_N\}$, so $T$ contains **exactly one** literal from each complementary pair $\{x_a, \bar{x}_a\}$.
5. **Satisfaction of every clause:** Define $\tau : \{x_1, \dots, x_N\} \to \{\text{True}, \text{False}\}$ by $\tau(x_a) := \text{True}$ iff $x_a \in T$; then a literal $\ell \in L$ evaluates to True under $\tau$ iff $\ell \in T$. Now consider any clause $C_i$ ($i \in [m]$), and let $s_{\ell^*}$ ($\ell^* \in L$) be the stack containing the clause vector $W_i = (L \setminus C_i) \cup \{\star\} \in V^{C_i}$. From $W_i \subseteq S_{\ell^*}$ we get:
   - $\star \in S_{\ell^*}$, hence $\ell^* \in T$ (so $\ell^*$ is True under $\tau$);
   - $L \setminus C_i \subseteq S_{\ell^*} \cap L = L \setminus \{\ell^*\}$, hence $\ell^* \in C_i$.
   (In particular, if $C_i = \emptyset$, no such $\ell^* \in C_i$ can exist, yielding a contradiction.) Thus $\tau$ satisfies every clause $C_1, \dots, C_m$, so $\Phi$ is satisfiable. $\square$

---

## 3. OR-Cross-Composition from 3-SAT into BMVA Parameterized by $k$

We recall the cross-composition framework of Bodlaender, Jansen, and Kratsch (2014) (*SIAM J. Discrete Math.* 28(1):277–305, Definition 3.1, Definition 3.3, and Theorem 3.8; building on Bodlaender–Downey–Fellows–Hermelin 2009 and Fortnow–Santhanam 2011).

- A **polynomial equivalence relation** $\mathcal{R}$ on $\Sigma^*$ is an equivalence relation such that (i) equivalence of $x, y \in \Sigma^*$ is decidable in $(|x| + |y|)^{O(1)}$ time, and (ii) any finite set $S \subseteq \Sigma^*$ is partitioned into at most $(\max_{x \in S} |x|)^{O(1)}$ equivalence classes.
- A language $L \subseteq \Sigma^*$ **OR-cross-composes** into a parameterized problem $Q \subseteq \Sigma^* \times \mathbb{N}$ if there exist a polynomial equivalence relation $\mathcal{R}$ and an algorithm that, given $t$ strings $x_0, \dots, x_{t-1} \in \Sigma^*$ belonging to the same $\mathcal{R}$-equivalence class, outputs in time polynomial in $\sum_{i=0}^{t-1} |x_i|$ an instance $(x^*, k^*) \in \Sigma^* \times \mathbb{N}$ such that:
  1. $(x^*, k^*) \in Q \iff \exists i \in \{0, \dots, t-1\} : x_i \in L$;
  2. $k^*$ is bounded by a polynomial in $\max_{0 \le i < t} |x_i| + \log t$.
- **Theorem (Bodlaender, Jansen, and Kratsch, 2014, Theorem 3.8).** If an $\mathrm{NP}$-hard language $L$ OR-cross-composes into a parameterized problem $Q$, then $Q$ does not admit a polynomial compression (and in particular no polynomial kernel) unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$.

### Proof of Theorem 1

Take $L$ to be **3-SAT** (encoded over a finite alphabet $\Sigma$, with variables $x_1, \dots, x_{N_0}$ and clauses of at most $3$ literals), which is $\mathrm{NP}$-hard. Define the equivalence relation $\mathcal{R}$ on $\Sigma^*$ by placing:
- all strings that are not valid encodings of 3-CNF formulas in a single class $\mathcal{C}_{\mathrm{bad}}$;
- two valid 3-CNF formulas $\Phi, \Phi'$ in the same class iff they have the same number of variables $N_0 \ge 1$ and the same number of clauses $m_0 \ge 0$.

Clearly $\mathcal{R}$ is decidable in polynomial time, and for any finite set $S \subseteq \Sigma^*$ with $s_{\max} := \max_{x \in S} |x|$, every valid formula in $S$ has $N_0 \le s_{\max}$ and $m_0 \le s_{\max}$, so $S$ intersects at most $s_{\max}(s_{\max} + 1) + 1 = O(s_{\max}^2)$ equivalence classes. Thus $\mathcal{R}$ is a polynomial equivalence relation.

Now let $\Phi_0, \dots, \Phi_{t-1} \in \Sigma^*$ ($t \ge 1$) be $t$ strings in the same $\mathcal{R}$-equivalence class.
- If they lie in $\mathcal{C}_{\mathrm{bad}}$, output the fixed constant-size NO-instance $\mathcal{I}_{\mathrm{no}} := \mathcal{I}(x_1 \land \bar{x}_1)$ obtained from Section 2 with $N = 2$ variables and $m = 2$ unit clauses ($M = 4, n = 4, p = 5, k^* = 14$; unsatisfiable by Lemma 3, and strict-set and Lemma 1–2–reduced by Lemma 2).
- If they are valid formulas with $m_0 = 0$ (all trivially satisfiable), output the fixed constant-size YES-instance $\mathcal{I}_{\mathrm{yes}} := \mathcal{I}(\emptyset)$ obtained from Section 2 with $N = 2$ variables and $m = 0$ clauses ($M = 2, n = 4, p = 5, k^* = 14$; satisfiable by Lemma 3, and strict-set and Lemma 1–2–reduced by Lemma 2).
- Otherwise, each $\Phi_i$ ($0 \le i < t$) is a valid 3-CNF formula over $N_0 \ge 1$ variables $x_1, \dots, x_{N_0}$ with $m_0 \ge 1$ clauses. Let $q \ge 1$ be the smallest positive integer such that $t' := 2^q \ge t$; then $t' \le 2t$ (for $t \ge 2$) and $t' = 2$ (for $t = 1$), so $q \le \lceil \log_2 t \rceil + 1$. Pad the sequence to length $t'$ by setting $\Phi_i := \Phi_0$ for $t \le i < t'$; clearly $\bigvee_{i=0}^{t'-1} (\Phi_i \in \text{3-SAT}) \iff \bigvee_{i=0}^{t-1} (\Phi_i \in \text{3-SAT})$.

Introduce $q$ fresh **selector variables** $s_1, \dots, s_q$, obtaining $N := N_0 + q \ge 2$ variables in total. For each index $i \in \{0, \dots, t'-1\}$, let $(b(i)_1, \dots, b(i)_q) \in \{0, 1\}^q$ be the $q$-bit binary representation of $i$, and define the selector-mismatch literal set
$$Q_i := \{\ell_{i, r} : r \in [q]\}, \qquad \ell_{i, r} := \begin{cases} \bar{s}_r & \text{if } b(i)_r = 1, \\ s_r & \text{if } b(i)_r = 0. \end{cases}$$
Form the CNF formula $\Psi$ on the $N = N_0 + q$ variables $\{x_1, \dots, x_{N_0}, s_1, \dots, s_q\}$ consisting of all $m := t' m_0$ clauses
$$C^{(i)} := C \cup Q_i \qquad \text{for every } i \in \{0, \dots, t'-1\} \text{ and every clause } C \text{ of } \Phi_i.$$

**Claim.** $\Psi$ is satisfiable if and only if at least one $\Phi_i$ ($0 \le i < t$) is satisfiable.

*Proof of Claim.*
- ($\Leftarrow$) Suppose $\tau_X$ satisfies $\Phi_{i^*}$ for some $i^* \in \{0, \dots, t-1\}$. Extend $\tau_X$ to $\tau$ by setting $\tau(s_r) := \text{True}$ iff $b(i^*)_r = 1$ (for $r \in [q]$). For $i = i^*$, every clause $C \in \Phi_{i^*}$ is satisfied by $\tau_X$, hence $C \cup Q_{i^*}$ is satisfied by $\tau$. For any $i \neq i^*$, the binary vectors $b(i)$ and $b(i^*)$ differ in at least one coordinate $r \in [q]$: if $b(i)_r = 1$ and $b(i^*)_r = 0$, then $\ell_{i, r} = \bar{s}_r$ is True under $\tau$; if $b(i)_r = 0$ and $b(i^*)_r = 1$, then $\ell_{i, r} = s_r$ is True under $\tau$. Hence every clause $C \cup Q_i$ ($i \neq i^*$) is satisfied by $\tau$.
- ($\Rightarrow$) Suppose $\tau$ satisfies $\Psi$. Let $i^* \in \{0, \dots, t'-1\}$ be the unique index whose binary representation satisfies $b(i^*)_r = 1 \iff \tau(s_r) = \text{True}$ for all $r \in [q]$. Then every literal in $Q_{i^*}$ evaluates to False under $\tau$. Consequently, for every clause $C$ of $\Phi_{i^*}$, since $\tau$ satisfies $C \cup Q_{i^*}$, $\tau$ must satisfy $C$. Thus $\Phi_{i^*}$ is satisfiable; if $i^* \ge t$ then $\Phi_0 = \Phi_{i^*}$ is satisfiable. $\square$

Finally, apply the reduction of Section 2 to $\Psi$ to output the BMVA instance $\mathcal{I}^* := \mathcal{I}(\Psi)$ with parameter
$$k^* := 4N^2 - N = 4(N_0 + q)^2 - (N_0 + q).$$
Let us verify all conditions of an OR-cross-composition:
1. **Equivalence:** By Lemma 3 and the Claim above, $\mathcal{I}^*$ is a YES-instance of BMVA if and only if $\Psi$ is satisfiable, if and only if $\Phi_i \in \text{3-SAT}$ for some $i \in \{0, \dots, t-1\}$.
2. **Parameter bound:** Since $N_0 \le \max_{0 \le i < t} |\Phi_i|$ and $q \le \lceil \log_2 t \rceil + 1$, we have
   $$k^* = 4(N_0 + q)^2 - (N_0 + q) = O\!\left(\bigl(\max_{0 \le i < t} |\Phi_i| + \log t\bigr)^2\right),$$
   which is polynomial in $\max_{0 \le i < t} |\Phi_i| + \log t$. Moreover, $n^* = 2(N_0 + q)$ and $p^* = 2(N_0 + q) + 1$ satisfy the same polynomial bound (even $k^* + n^* + p^* = O((N_0 + \log t)^2)$).
3. **Running time:** Building $\Psi$ takes $O(t' m_0 (3 + q))$ time, and by Lemma 2 building $\mathcal{I}(\Psi)$ takes $O((t' m_0 + 2)(N_0 + q)^2)$ time, which is polynomial in $\sum_{i=0}^{t-1} |\Phi_i|$.
4. **Structural properties:** By Lemma 2, every set in $\mathcal{I}^*$ consists of $n^*$ pairwise distinct binary vectors in $\{0, 1\}^{p^*}$, $n^* < p^* < k^*$, and every coordinate has at least one $0$.

Therefore **3-SAT** OR-cross-composes into **BMVA** parameterized by $k$ (and even by $k + n + p$), restricted to strict-set, Lemma 1–2–reduced instances. By Theorem 3.8 of Bodlaender, Jansen, and Kratsch (2014), BMVA parameterized by $k$ admits no polynomial compression — and hence no polynomial kernel — unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$. $\blacksquare$

*(Alternative perspective: Section 2 alone is a polynomial parameter transformation from **CNF-SAT** parameterized by the number of variables $N$ — which admits no polynomial compression unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$ by Fortnow and Santhanam (2011) and Dell and van Melkebeek (2014) — to **BMVA** parameterized by $k$ with $k = 4N^2 - N$.)*

---

## 4. Independent Computational Verification

The standalone pure-integer script [verify.py](verify.py) (run via `python3 -B -W error -u verify.py`) independently verifies the construction and proof directly in the native `{0, 1}^p` bitwise-AND BMVA model (without assuming the zero-set duality or the backward proof's structural deductions):

1. **Suite 1 (Explicit Derangement Matching Lemma):** Exhaustively verifies the constructive 3-case bijection of Lemma 1 on every pair $(A, B)$ of $q$-element subsets of $[2q]$ for $q \in \{2, 3\}$ and every pair of $(2N - 1)$-element subsets of $[2N]$ for $N \in \{2, 3, 4\}$.
2. **Suite 2 (Exact Exhaustive BMVA Optimality for $N = 2$, $k = 14$):** Tests 16 diverse 2-variable CNF formulas (including empty formula $m = 0$, empty clause $C = \emptyset$, unit contradictions, tautological clauses, full 4-clause UNSAT 2-CNF, Horn formulas, and uniquely satisfiable formulas) under **both** the strict-set construction and the multiset (all-$1$ dummy) variant. Computes the true minimum BMVA stack cost via exact exhaustive search over all disjoint stack assignments using native bitwise AND on `{0, 1}^5` tuples, confirming exact cost $= 14$ for every SAT formula and exact cost $> 14$ for every UNSAT formula, together with strict pairwise distinctness and Lemma 1–2 irreducibility.
3. **Suite 3 (Exact BMVA Verification for $N = 3$, $k = 33$):** Tests 8 structured 3-variable CNF formulas (SAT and UNSAT, including full 8-clause UNSAT 3-CNF, empty clause, unit contradiction, Horn UNSAT, and uniquely satisfiable 3-SAT). Verifies both the explicit forward stack construction (achieving exact native bitwise-AND cost $33$ on every SAT formula) and exact sound branch-and-bound optimality (confirming no set of $6$ disjoint stacks has cost $\le 33$ on any UNSAT formula).
4. **Suite 4 (End-to-End OR-Cross-Composition from 3-SAT to BMVA):** Tests the full OR-cross-composition across $t \in \{1, 2, 3, 4\}$ equivalent 3-SAT instances (all UNSAT, single SAT at every index $i$, multiple SAT, and non-power-of-two padding $t = 3 \to t' = 4$), verifying exact equivalence between $\bigvee_i (\Phi_i \in \text{3-SAT})$, satisfiability of $\Psi$, and exact BMVA optimal cost $\le k^*$ (plus larger forward-stack scaling checks up to $N = 8$, $t = 16$).

---

## 5. Scope and Non-Claims

- This proof settles the exact open question in Bougeret et al. (2017), Section 2 (p. 5) and Section 5 (p. 15): BMVA parameterized by $k$ alone admits no polynomial kernel (or polynomial compression) unless $\mathrm{NP} \subseteq \mathrm{coNP}/\mathrm{poly}$.
- It relies on the standard complexity-theoretic assumption $\mathrm{NP} \not\subseteq \mathrm{coNP}/\mathrm{poly}$ (the same assumption used in Theorem 3 of Bougeret et al., 2017) and does not establish an unconditional lower bound.
- It does not address the separate Section 5 open question asking whether BMVA is solvable in $O^*(2^k)$ time when $n$ is part of the input, nor does it contradict Theorem 1's $O(k^2 m)$ kernel when $m$ is fixed.

---

## References

- Bodlaender, H. L., Downey, R. G., Fellows, M. R., and Hermelin, D. (2009). On problems without polynomial kernels. *Journal of Computer and System Sciences*, 75(8):423–434.
- Bodlaender, H. L., Jansen, B. M., and Kratsch, S. (2014). Kernelization lower bounds by cross-composition. *SIAM Journal on Discrete Mathematics*, 28(1):277–305.
- Bougeret, M., Duvillié, G., Giroudeau, R., and Watrigant, R. (2017). Multidimensional Binary Vector Assignment problem: standard, structural and above guarantee parameterizations. *Discrete Mathematics and Theoretical Computer Science*, 19:4, `#3`, pp. 1–16. `doi:10.23638/DMTCS-19-4-3`.
- Dell, H., and van Melkebeek, D. (2014). Satisfiability allows no nontrivial sparsification unless the polynomial-time hierarchy collapses. *Journal of the ACM*, 61(4), Article 23.
- Fortnow, L., and Santhanam, R. (2011). Infeasibility of instance compression and succinct PCPs for NP. *Journal of Computer and System Sciences*, 77(1):91–106.
