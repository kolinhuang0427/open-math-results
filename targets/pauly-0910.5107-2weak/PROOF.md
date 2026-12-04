# Proof that `2-Weak`, `BipDirSub`, and `DirSub` Are `NP`-Complete

## 1. Definitions and Setup

Let $(A, B)$ be an $n \times m$ normal-form game with payoffs $A_{ij}, B_{ij} \in \{0, 1\}$, so that $|\{A_{ij}\} \cup \{B_{ij}\}| \le 2$ and $\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$. A subgame $(I, J) \subseteq \{1,\dots,n\} \times \{1,\dots,m\}$ transitions by one step of **weak dominance** (`arXiv:0910.5107v2` `main.tex L53–62`; *Theory of Computing Systems* **59**(1), 2016, `cronfa36018` `Definition 3`, ms. p. 2 / PDF p. 3):
- $(I, J) \rightarrow_{\leq} (I \setminus \{i\}, J)$ iff there exists $i_0 \in I \setminus \{i\}$ such that $A_{i_0, j} \geq A_{i, j}$ for all $j \in J$;
- $(I, J) \rightarrow_{\leq} (I, J \setminus \{j\})$ iff there exists $j_0 \in J \setminus \{j\}$ such that $B_{i, j_0} \geq B_{i, j}$ for all $i \in I$.

Denote the reflexive-transitive closure by $\rightrightarrows_{\leq}$. The decision problem **`2-Weak`** asks, given $(A, B)$ with at most $2$ distinct payoff values and a row index $s \in \{1,\dots,n\}$, whether there exist $(I, J)$ such that $(\{1,\dots,n\}, \{1,\dots,m\}) \rightrightarrows_{\leq} (I, J)$ and $s \notin I$.

For **`DirSub`** (*ToCS* 2016, `cronfa36018` `Definition 18`, ms. p. 22 / PDF p. 23), given a directed graph $(G, E)$ and $s \in G$, a vertex $v \in V$ in current vertex set $V \subseteq G$ is eliminable by $u \in V \setminus \{v\}$ iff $O(v) \cap V \subseteq O(u) \cap V$, where $O(w) = \{w' \in G \mid (w, w') \in E\}$; **`BipDirSub`** restricts `DirSub` to bipartite directed graphs.

**Upper bound (`2-Weak`, `BipDirSub`, `DirSub` $\in \mathrm{NP}$).** Each elimination strictly decreases $|I| + |J|$ (respectively $|V|$), so any valid elimination sequence witnessing $s$'s removal has at most $n + m - 1$ steps and is verifiable in deterministic polynomial time.

---

## 2. Deterministic Logspace Normalization of `3SAT`

Given an arbitrary `3SAT` formula $\Psi = \bigwedge_{r=1}^M (\ell_{r,1} \lor \ell_{r,2} \lor \ell_{r,3})$ over variables $x_1, \dots, x_N$, we transform $\Psi$ in deterministic $O(\log |\Psi|)$ space into a `3SAT` formula $\Phi = \bigwedge_{c \in C} (c_1 \lor c_2 \lor c_3)$ over a variable set $V$ satisfying:
- **(P1)** $|C| \ge 1$;
- **(P2)** each clause $c \in C$ contains $3$ **distinct** variables $\mathrm{var}(c_1), \mathrm{var}(c_2), \mathrm{var}(c_3)$ (hence $3$ distinct literals $\{c_1, c_2, c_3\}$);
- **(P3)** distinct clauses $c \neq c'$ in $C$ have **distinct** $3$-element literal sets $\{c_1, c_2, c_3\} \neq \{c'_1, c'_2, c'_3\}$.

*Construction in $O(\log |\Psi|)$ space:*
1. Scan $r = 1, \dots, M$. Skip clause $r$ if it is tautological (contains both $x$ and $\neg x$ for some $x$). Otherwise let $S_r$ be its deduplicated list of $k_r \in \{1, 2, 3\}$ literals, canonically ordered by variable index.
2. If $k_r = 3$, emit $(S_r[0], S_r[1], S_r[2])$ iff no earlier $r' < r$ with $k_{r'} = 3$ has $S_{r'} = S_r$.
3. If $k_r = 2$ with $S_r = (a, b)$, emit the $2$ clauses $(a, b, u_r)$ and $(a, b, \neg u_r)$ using a clause-local fresh variable $u_r$.
4. If $k_r = 1$ with $S_r = (a)$, emit the $4$ clauses $(a, u_r, v_r)$, $(a, u_r, \neg v_r)$, $(a, \neg u_r, v_r)$, $(a, \neg u_r, \neg v_r)$ using two clause-local fresh variables $u_r, v_r$.
5. If no non-tautological clause was emitted (every clause of $\Psi$ was a tautology, so $\Psi$ is trivially satisfiable), emit the single satisfiable clause $(y_1 \lor y_2 \lor y_3)$ over three fresh variables $y_1, y_2, y_3$.

Every clause in $\Phi$ has $3$ distinct variables (`P2`), clause-local fresh variables prevent cross-clause literal-set collisions while earlier-$r'$ filtering prevents $k_r = 3$ collisions (`P3`), $|C| \ge 1$ (`P1`), $\Phi$ is satisfiable iff $\Psi$ is satisfiable, and only $O(1)$ counters of $O(\log |\Psi|)$ bits are kept in work space.

---

## 3. Binary (`{0, 1}`) Reduction from Normalized `3SAT` to `2-Weak`

Given $\Phi = \bigwedge_{c \in C} (c_1 \lor c_2 \lor c_3)$ over variables $V$ satisfying `(P1)–(P3)`, define a $\{0, 1\}$-payoff game $(A, B)$ with initial row set $I_0$ and column set $J_0$:
- **Row strategies $I_0$:**
  - target strategy $s$;
  - one strategy $s_d$ for each clause $d \in C$;
  - two literal strategies $s_{v+}, s_{v-}$ for each variable $v \in V$ (writing $s_\ell := s_{v+}$ if $\ell = v$, and $s_\ell := s_{v-}$ if $\ell = \neg v$).
- **Column strategies $J_0$:**
  - one clause strategy $t_c$ for each clause $c \in C$;
  - three literal-choice strategies $t_c^1, t_c^2, t_c^3$ for each clause $c \in C$;
  - one variable-gate strategy $t_v$ for each variable $v \in V$.

Define the binary payoff matrices $A, B \in \{0, 1\}^{I_0 \times J_0}$ by listing all $1$-entries (all unlisted entries are $0$):
- **Row player payoffs $A$:**
  - $A_{s, j} = 1 \iff j = t_c$ for some $c \in C$;
  - $A_{s_d, j} = 1 \iff j \in \{t_d^1, t_d^2, t_d^3\}$;
  - $A_{s_{v+}, j} = A_{s_{v-}, j} = 1 \iff j = t_v$.
- **Column player payoffs $B$:**
  - $B_{i, t_c} = 1 \iff i \in \{s_{c_1}, s_{c_2}, s_{c_3}\}$;
  - $B_{i, t_c^q} = 1 \iff i = s_c \text{ or } i \in \{s_{c_1}, s_{c_2}, s_{c_3}\} \setminus \{s_{c_q}\}$ ($q \in \{1, 2, 3\}$);
  - $B_{i, t_v} = 1 \iff i \in \{s, s_{v+}, s_{v-}\}$.

Since $|C| \ge 1$ and $|V| \ge 3$, both $A$ and $B$ contain both $0$ and $1$, so $|\{A_{ij}\}| = |\{B_{ij}\}| = |\{A_{ij}\} \cup \{B_{ij}\}| = 2$. Every entry depends only on $O(1)$ indices of $\Phi$, so $(A, B, s)$ is computable from $\Phi$ in deterministic logspace.

---

## 4. Correctness of the Reduction

**Theorem (`NP`-completeness of `2-Weak`, `BipDirSub`, and `DirSub`).**
$\Phi$ is satisfiable if and only if $(I_0, J_0) \rightrightarrows_{\leq} (I, J)$ for some $(I, J)$ with $s \notin I$. Consequently, `2-Weak`, `BipDirSub`, and `DirSub` are `NP`-complete.

### Proof

**($\Rightarrow$) Soundness of satisfiability.**
Suppose $\alpha \colon V \to \{\mathrm{T}, \mathrm{F}\}$ satisfies every clause $c \in C$.
1. **Variable elimination:** For each $v \in V$, rows $s_{v+}$ and $s_{v-}$ are identical in $A$ (each has $1$ iff $j = t_v$), so each weakly dominates the other. Eliminate $s_{v+}$ (witnessed by $s_{v-}$) if $\alpha(v) = \mathrm{T}$, and eliminate $s_{v-}$ (witnessed by $s_{v+}$) if $\alpha(v) = \mathrm{F}$. Let $(I_1, J_0)$ be the resulting subgame; for every literal $\ell$, $s_\ell \notin I_1 \iff \alpha(\ell) = \mathrm{T}$.
2. **Clause elimination:** For each $c \in C$, pick $q \in \{1, 2, 3\}$ such that $\alpha(c_q) = \mathrm{T}$, so $s_{c_q} \notin I_1$. Compare columns $t_c^q$ and $t_c$ on all surviving rows $i \in I_1$:
   - for $i = s$: $B_{s, t_c^q} = 0 = B_{s, t_c}$;
   - for $i = s_d$ ($d \in C$): $B_{s_d, t_c^q} \ge 0 = B_{s_d, t_c}$;
   - for $i = s_\ell \in I_1$ ($\ell \neq c_q$): if $\ell \in \{c_1, c_2, c_3\} \setminus \{c_q\}$ then $B_{s_\ell, t_c^q} = 1 = B_{s_\ell, t_c}$; otherwise $B_{s_\ell, t_c} = 0 \le B_{s_\ell, t_c^q}$.
   Hence $t_c^q \in J_{\mathrm{cur}} \setminus \{t_c\}$ weakly dominates $t_c$, so we eliminate all $t_c$ ($c \in C$) one by one, reaching $(I_1, J_2)$ where $J_2 = J_0 \setminus \{t_c \mid c \in C\}$.
3. **Elimination of $s$:** On $J_2$, $A_{s, j} = 0$ for every $j \in J_2$. By `(P1)`, $|C| \ge 1$, so picking any $d \in C$, row $s_d \in I_1 \setminus \{s\}$ satisfies $A_{s_d, j} \ge 0 = A_{s, j}$ for all $j \in J_2$. Eliminating $s$ yields $s \notin I$.

**($\Leftarrow$) Extraction of a satisfying assignment.**
Suppose $(I_0, J_0) \to_{\leq} (I_1, J_1) \to_{\leq} \dots \to_{\leq} (I_T, J_T)$ eliminates $s$, where without loss of generality $s$ is eliminated at the last step $T$ (so $s \in I_t$ for all $0 \le t \le T - 1$, and $I_T = I_{T-1} \setminus \{s\}$). We prove three invariants.

- **Claim A (Clause witnesses survive before $s$ is eliminated):** *For every $d \in C$ and every $0 \le t \le T - 1$, $s_d \in I_t$ and $J_t \cap \{t_d^1, t_d^2, t_d^3\} \neq \emptyset$.*
  *Proof:* By induction on $t$. At $t = 0$, $s_d \in I_0$ and $\{t_d^1, t_d^2, t_d^3\} \subseteq J_0$. Assume Claim A holds at $t < T - 1$.
  - $s_d$ cannot be eliminated at step $t \to t+1$: by the induction hypothesis, some $t_d^q \in J_t$. For this column, $A_{s_d, t_d^q} = 1$ whereas $A_{r, t_d^q} = 0$ for every $r \in I_0 \setminus \{s_d\}$, so no row in $I_t \setminus \{s_d\}$ weakly dominates $s_d$. Thus $s_d \in I_{t+1}$.
  - If $|J_t \cap \{t_d^1, t_d^2, t_d^3\}| \ge 2$, removing one column leaves at least one in $J_{t+1}$. If $J_t \cap \{t_d^1, t_d^2, t_d^3\} = \{t_d^q\}$, then by the induction hypothesis $s_d \in I_t$. On row $s_d$, $B_{s_d, t_d^q} = 1$ whereas $B_{s_d, c'} = 0$ for every $c' \in J_0 \setminus \{t_d^1, t_d^2, t_d^3\}$. Since no other $t_d^{q'}$ ($q' \neq q$) lies in $J_t$, no column in $J_t \setminus \{t_d^q\}$ weakly dominates $t_d^q$. Thus $J_{t+1} \cap \{t_d^1, t_d^2, t_d^3\} \neq \emptyset$. $\square$

- **Claim B (Variable gates and at least one literal row per variable survive before $s$ is eliminated):** *For every $v \in V$ and every $0 \le t \le T - 1$, $t_v \in J_t$ and $I_t \cap \{s_{v+}, s_{v-}\} \neq \emptyset$.*
  *Proof:* By induction on $t$. True at $t = 0$. Assume Claim B holds at $t < T - 1$.
  - If $|I_t \cap \{s_{v+}, s_{v-}\}| = 2$, removing one row leaves at least one in $I_{t+1}$. If $I_t \cap \{s_{v+}, s_{v-}\} = \{s_{v\sigma}\}$ ($\sigma \in \{+, -\}$), then by the induction hypothesis $t_v \in J_t$. On column $t_v$, $A_{s_{v\sigma}, t_v} = 1$ whereas $A_{r, t_v} = 0$ for all $r \in I_0 \setminus \{s_{v+}, s_{v-}\}$; since $s_{v(-\sigma)} \notin I_t$, no row in $I_t \setminus \{s_{v\sigma}\}$ weakly dominates $s_{v\sigma}$, so $I_{t+1} \cap \{s_{v+}, s_{v-}\} \neq \emptyset$.
  - Could $t_v$ be eliminated at step $t \to t+1$? Since $t < T - 1$, $s \in I_t$, and $B_{s, t_v} = 1$ whereas $B_{s, c'} = 0$ for every non-variable column $c' \in \{t_c, t_c^q\}$. Moreover, for any distinct variable $v' \neq v$, by the induction hypothesis there is a surviving row $r_v \in I_t \cap \{s_{v+}, s_{v-}\}$, on which $B_{r_v, t_v} = 1 > 0 = B_{r_v, t_{v'}}$. Hence no column in $J_t \setminus \{t_v\}$ weakly dominates $t_v$, so $t_v \in J_{t+1}$. $\square$

- **Claim C (Every clause column $t_c$ is eliminated via some absent literal row):** *For every $c \in C$, $t_c \notin J_{T-1}$, and at least one of $s_{c_1}, s_{c_2}, s_{c_3}$ is absent from $I_{T-1}$.*
  *Proof:* At step $T - 1 \to T$, $s$ is weakly dominated by some $r \in I_{T-1} \setminus \{s\}$. Since $A_{s, t_c} = 1 > 0 = A_{r, t_c}$ for every $r \in I_0 \setminus \{s\}$ and $c \in C$, we must have $t_c \notin J_{T-1}$ for all $c \in C$. Let $t < T - 1$ be the step at which $t_c$ is eliminated by some $c' \in J_t \setminus \{t_c\}$. Suppose toward a contradiction that $\{s_{c_1}, s_{c_2}, s_{c_3}\} \subseteq I_t$. For each $i \in \{1, 2, 3\}$, $B_{s_{c_i}, t_c} = 1$, so we must have $B_{s_{c_i}, c'} = 1$ as well:
  - if $c' = t_d$ for some $d \in C \setminus \{c\}$, then by `(P3)` $\{c_1, c_2, c_3\} \neq \{d_1, d_2, d_3\}$, and both have size $3$ by `(P2)`, so some $c_i \notin \{d_1, d_2, d_3\}$ has $B_{s_{c_i}, t_d} = 0$;
  - if $c' = t_d^q$ for some $d \in C, q \in \{1, 2, 3\}$, then $c'$ has payoff $1$ on only $2$ literal rows ($\{d_1, d_2, d_3\} \setminus \{d_q\}$), so $B_{s_{c_i}, t_d^q} = 0$ for at least one $i \in \{1, 2, 3\}$;
  - if $c' = t_v$ for some $v \in V$, then $c'$ has payoff $1$ only on rows of the single variable $v$, whereas by `(P2)` $c_1, c_2, c_3$ involve $3$ distinct variables, so $B_{s_{c_i}, t_v} = 0$ for at least two $i \in \{1, 2, 3\}$.
  Every case contradicts $B_{s_{c_i}, c'} = 1$ for all $i \in \{1, 2, 3\}$. Hence some $s_{c_i} \notin I_t$, and since $I_{T-1} \subseteq I_t$, $s_{c_i} \notin I_{T-1}$. $\square$

Now define $\alpha \colon V \to \{\mathrm{T}, \mathrm{F}\}$ by $\alpha(v) := \mathrm{T}$ if $s_{v+} \notin I_{T-1}$, and $\alpha(v) := \mathrm{F}$ otherwise. By Claim B ($t = T - 1$), at most one of $s_{v+}, s_{v-}$ is absent from $I_{T-1}$; thus if $s_{v-} \notin I_{T-1}$, then $s_{v+} \in I_{T-1}$, so $\alpha(v) = \mathrm{F}$ (i.e., $\alpha(\neg v) = \mathrm{T}$). In either case, for every literal $\ell$, $s_\ell \notin I_{T-1} \implies \alpha(\ell) = \mathrm{T}$. By Claim C, every clause $c \in C$ has some $s_{c_i} \notin I_{T-1}$, so $\alpha$ satisfies $c$. Hence $\Phi \in \mathrm{3SAT}$. $\blacksquare$

**Corollary (Self-Contained `NP`-Completeness of `BipDirSub` and `DirSub`).**
Mapping our reduced `{0, 1}` game $(A, B, s)$ from $\Phi$ in deterministic logspace to the bipartite directed graph $G = I_0 \sqcup J_0$ with $(r, c) \in E \iff A_{r,c} = 1$ and $(c, r) \in E \iff B_{r,c} = 1$ establishes $\mathrm{3SAT} \le_{\log} \mathrm{BipDirSub} \le_{\log} \mathrm{DirSub}$ directly, so **`BipDirSub` and `DirSub` are `NP`-complete** (and hence logspace-equivalent to `2-Weak` and `3SAT`).

*Proof.* Membership in `NP` was proved in §1, and `BipDirSub` is a subproblem of `DirSub`.
- ($\Rightarrow$) Every same-player weak-dominance step $(I_t, J_t) \to_{\leq} (I_{t+1}, J_{t+1})$ in our forward construction is verbatim a same-side out-neighborhood inclusion step $O(v) \cap V_t \subseteq O(u) \cap V_t$ in $G$, so $\Phi \in \mathrm{3SAT} \implies (G, s) \in \mathrm{BipDirSub}$.
- ($\Leftarrow$) Conversely, let $V_0 \to V_1 \to \dots \to V_T$ be any valid `BipDirSub` elimination sequence in $G$ removing $s$ at the last step $T - 1 \to T$, and write $I_t := V_t \cap I_0$, $J_t := V_t \cap J_0$. We prove by simultaneous induction on $t = 0, \dots, T - 1$ that **Claims A and B hold at $(I_t, J_t)$** and (for $t < T - 1$, as well as at $t = T - 1$) **every step $V_t \to V_{t+1}$ is also a valid `2-Weak` transition $(I_t, J_t) \to_{\leq} (I_{t+1}, J_{t+1})$**:
  1. At $t = 0$, Claims A and B hold directly on $(I_0, J_0)$.
  2. Assume Claims A and B hold at $(I_t, J_t)$ ($0 \le t \le T - 1$, with $s \in I_t$). Since $|C| \ge 1$ (`P1`) and $|V| \ge 3$ (`P2`), Claims A and B give $|I_t| \ge |C| + |V| + 1 \ge 5 \ge 2$ and $|J_t| \ge |C| + |V| \ge 4 \ge 2$. Let $V_t \to V_{t+1} = V_t \setminus \{v\}$ be witnessed by $u \in V_t \setminus \{v\}$ ($O(v) \cap V_t \subseteq O(u) \cap V_t$). If $u$ and $v$ lie in the same part ($I_t$ or $J_t$), this is identical to weak dominance in $(I_t, J_t)$. If $u$ and $v$ lie in opposite parts, bipartiteness gives $O(v) \cap V_t \subseteq O(u) \cap V_t \implies O(v) \cap V_t = \emptyset$; picking any distinct strategy $u' \neq v$ on $v$'s side (which exists because $|I_t| \ge 5 \ge 2$ and $|J_t| \ge 4 \ge 2$), we have $O(v) \cap V_t = \emptyset \subseteq O(u') \cap V_t$, so $V_t \to V_{t+1}$ is still a valid same-player `2-Weak` step $(I_t, J_t) \to_{\leq} (I_{t+1}, J_{t+1})$.
  3. Consequently, for $t < T - 1$, the inductive proofs of Claims A and B apply verbatim to $(I_t, J_t) \to_{\leq} (I_{t+1}, J_{t+1})$, carrying Claims A and B to $t + 1$.
  At $t = T - 1$, step $T - 1 \to T$ is also a valid `2-Weak` step removing $s$, yielding a valid `2-Weak` witness $(I_0, J_0) \to_{\leq} \dots \to_{\leq} (I_T, J_T)$ with $s \notin I_T$. By Claim C and the assignment extraction above, $\Phi \in \mathrm{3SAT}$. $\square$

*Remark (Erratum on Pauly *ToCS* 2016 `Proposition 2`).* Pauly (*ToCS* 2016 `Proposition 2`, `cronfa36018` ms. pp. 22–23 / PDF pp. 23–24) claimed that the unpadded bipartition map $G = I_0 \sqcup J_0$ reduces general `{0, 1}` `2-Weak` games to/from `BipDirSub`. That map fails on general `{0, 1}` games whenever $|I_t| = 1$ or $|J_t| = 1$ leaves a player with a single strategy having empty active out-neighborhood, enabling a cross-player `BipDirSub` elimination that has no same-player dominator in `2-Weak` (e.g., $2 \times 2$ $A = \bigl(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\bigr), B = \bigl(\begin{smallmatrix}0&0\\1&0\end{smallmatrix}\bigr)$ and $3 \times 2$ $A = \bigl(\begin{smallmatrix}1&0\\0&1\\0&0\end{smallmatrix}\bigr), B = \bigl(\begin{smallmatrix}0&0\\1&0\\0&0\end{smallmatrix}\bigr)$ with $s = r_0$, both `NO` for `2-Weak` and `YES` for `BipDirSub`). Our Corollary bypasses `Proposition 2` completely via the $|I_t| \ge 5, |J_t| \ge 4$ guard on our reduced game, and logspace equivalence of `2-Weak`, `BipDirSub`, and `DirSub` remains true as a consequence of all three problems being `NP`-complete. $\blacksquare$
