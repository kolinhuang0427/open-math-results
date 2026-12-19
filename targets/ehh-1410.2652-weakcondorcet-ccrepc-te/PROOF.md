# Proof: `weakCondorcet-CCREPC-TE` Is $\mathsf{NP}$-Complete

## Target Statement

From Gábor Erdélyi, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"More Natural Models of Electoral Control by Partition"*, `arXiv:1410.2652v1` (Oct 9, 2014; *ADT 2015*, `doi:10.1007/978-3-319-23114-3_24`), Section 2 (lines 871–875) and *"Conclusions and Open Directions"* (lines 1272–1275):

> "We do not yet have a complexity classification for the problem `weakCondorcet-CCREPC-TE`, and consider that an interesting open problem."

---

## Theorem

**`weakCondorcet-CCREPC-TE` is $\mathsf{NP}$-complete** (under deterministic polynomial-time many-one reductions $\le_m^p$).

In particular, just as in Theorem `t:wc` for `TP`, restricting candidate-runoff partition control to equipartitions raises the complexity of `weakCondorcet-CCREPC-TE` from $\mathsf{P}$ (`weakCondorcet-CCRPC-TE`) to $\mathsf{NP}$-complete.

---

## Proof

### Part 1: Membership in $\mathsf{NP}$

Given an instance $(C, V, p)$ with tie-free linear orders $V$ over $C$, a nondeterministic polynomial-time algorithm guesses a partition $(C_1, C_2)$ of $C$ satisfying $||C_1| - |C_2|| \le 1$, computes for every pair $x, y \in C$ the exact majority count $\#\{v \in V : x >_v y\}$ in polynomial time, determines the winner set $W_i \subseteq C_i$ of $(C_i, V)$ under `weakCondorcet` for each $i \in \{1, 2\}$ (namely $W_i = \{c \in C_i : \forall d \in C_i \setminus \{c\},\; \#\{c > d\} \ge \#\{d > c\}\}$), applies `TE` ($R_i := W_i$ if $|W_i| = 1$, else $R_i := \emptyset$), and accepts if and only if $p$ is the **unique** weak Condorcet winner of $(R_1 \cup R_2, V)$ (note: when $R_1 \cup R_2 = \{p\}$, this condition holds vacuously). This runs in deterministic polynomial time, so `weakCondorcet-CCREPC-TE` $\in \mathsf{NP}$.

---

### Part 2: $\mathsf{NP}$-Hardness via `Set Cover` $\le_m^p$ `weakCondorcet-CCREPC-TE`

Recall the standard $\mathsf{NP}$-complete problem **Set Cover** (Karp 1972 / Garey–Johnson `[SP5]`): given a finite universe $U = \{u_1, \dots, u_m\}$, a collection $\mathcal{F} = \{F_1, \dots, F_n\}$ of subsets of $U$, and an integer $k \ge 0$, decide whether there exists a subfamily $\mathcal{F}' \subseteq \mathcal{F}$ with $|\mathcal{F}'| \le k$ such that $\bigcup_{F \in \mathcal{F}'} F = U$.

Handle degenerate instances in polynomial time:
- If $m = 0$ (empty universe): output a fixed YES-instance, e.g., $C = \{p, a\}$, $V = [p > a]$ ($p$ wins under $(\{p\}, \{a\})$).
- If $m \ge 1$ and ($k = 0$ or $n = 0$): output a fixed NO-instance, e.g., $C = \{p, a\}$, $V = [a > p]$ ($a$ beats $p$ under every partition).
- If $m \ge 1$ and $k \ge n$: check in polynomial time whether $\bigcup_{F \in \mathcal{F}} F = U$; output the fixed YES-instance if so, and the fixed NO-instance otherwise.

Now assume **$m \ge 1$, $n \ge 2$, and $1 \le k \le n - 1$** (note that if $n = 1$ and $k \ge 1$ it was handled above). Under this assumption, since $|\mathcal{F}| = n \ge k$, `Set Cover` has a solution of size $\le k$ if and only if it has a solution of **exact** size $k$ (by adding any $k - |\mathcal{F}'|$ arbitrary sets from $\mathcal{F} \setminus \mathcal{F}'$).

#### Candidate Set and Pairwise Majority Relations

Introduce two fresh dummy sets:
- $Z = \{z_1, \dots, z_n\}$ of size $n$, and
- $D = \{d_1, \dots, d_{m + 2k - 1}\}$ of size $m + 2k - 1 \ge 2$.

Define the candidate set
$$C := \{p, w_1, w_2\} \cup D \cup Z \cup U \cup \mathcal{F}$$
(all sets pairwise disjoint). Its cardinality is
$$|C| = 3 + (m + 2k - 1) + n + m + n = 2(m + n + k + 1),$$
which is **even**. Thus every equipartition $(C_1, C_2)$ of $C$ satisfies
$$|C_1| = |C_2| = m + n + k + 1.$$

Define an antisymmetric strict-defeat relation $\to$ on $C$ (with all remaining unordered pairs declared ties $\sim$):
1. **Against $p$:** $c \to p$ for all $c \in \{w_1, w_2\} \cup D$; $p \to c$ for all $c \in \mathcal{F} \cup Z$; and $p \sim u$ for all $u \in U$.
2. **Between $w_1$ and $w_2$:** $w_1 \sim w_2$.
3. **From $w_1$:** $w_1 \to c$ for all $c \in D \cup \mathcal{F} \cup U \cup Z$ (so $w_1$ strictly defeats every candidate in $C \setminus \{w_1, w_2\}$).
4. **From $w_2$:** $w_2 \to c$ for all $c \in D \cup \mathcal{F}$, and **$x \to w_2$ for all $x \in U \cup Z$**.
5. **Between $\mathcal{F}$ and $U$:** for every $F_j \in \mathcal{F}$ and $u \in U$, $F_j \to u$ iff $u \in F_j$; otherwise $F_j \sim u$.
6. **All other pairs:** $x \sim y$ (specifically: all pairs inside $D$, inside $Z$, inside $U$, inside $\mathcal{F}$, and all pairs in $(D \times Z) \cup (D \times U) \cup (D \times \mathcal{F}) \cup (Z \times U) \cup (Z \times \mathcal{F})$).

Note that rules 1–6 assign each unordered pair $\{x, y\} \subseteq C$ uniquely to exactly one of $\{x \to y,\; y \to x,\; x \sim y\}$:
- $\{p\} \times C$: rule 1.
- $\{w_1, w_2\}$: rule 2.
- $\{w_1\} \times (D \cup \mathcal{F} \cup U \cup Z)$: rule 3.
- $\{w_2\} \times (D \cup \mathcal{F} \cup U \cup Z)$: rule 4.
- $\mathcal{F} \times U$: rule 5.
- All remaining pairs within $D \cup Z \cup U \cup \mathcal{F}$: rule 6.

#### Explicit Self-Contained McGarvey Realization ($V$)

Start with $V = \emptyset$. For every ordered pair $(x, y) \in C^2$ with $x \to y$, let $r_1, r_2, \dots, r_t$ ($t = |C| - 2$) be an arbitrary listing of $C \setminus \{x, y\}$, and append the following **two** tie-free linear orders over $C$ to $V$:
$$v_{x \to y}^{(1)} : x > y > r_1 > r_2 > \cdots > r_t, \qquad v_{x \to y}^{(2)} : r_t > r_{t-1} > \cdots > r_1 > x > y.$$
Let $\mathrm{margin}_V(a, b) := \#\{v \in V : a >_v b\} - \#\{v \in V : b >_v a\}$. Each pair $(v_{x \to y}^{(1)}, v_{x \to y}^{(2)})$ contributes:
- $+2$ to $\mathrm{margin}_V(x, y)$ (and $-2$ to $\mathrm{margin}_V(y, x)$),
- $+1 + (-1) = 0$ to $\mathrm{margin}_V(x, r_i)$ and $\mathrm{margin}_V(y, r_i)$ for every $i \in [t]$,
- $+1 + (-1) = 0$ to $\mathrm{margin}_V(r_i, r_j)$ for all $1 \le i < j \le t$.

Summing over all strict edges $x \to y$ (let $E_\to$ be their set):
- $|V| = 2 |E_\to| \le |C|(|C| - 1)$, constructed in deterministic polynomial time;
- for every distinct $a, b \in C$:
  - if $a \to b$, then $\mathrm{margin}_V(a, b) = +2$ (strictly more than $|V|/2$ voters prefer $a$ to $b$);
  - if $b \to a$, then $\mathrm{margin}_V(a, b) = -2$ (strictly fewer than $|V|/2$ voters prefer $a$ to $b$);
  - if $a \sim b$, then $\mathrm{margin}_V(a, b) = 0$ (exactly $|V|/2$ voters prefer $a$ to $b$).

Thus in every subelection $(C', V)$ with $C' \subseteq C$, a candidate $c \in C'$ is a weak Condorcet winner of $(C', V)$ if and only if there is no $d \in C'$ with $d \to c$.

*(Note: if desired, even the voter count can be made strictly nonempty — here $|E_\to| \ge 1$ automatically because $w_1 \to d_1$.)*

---

#### Correctness

**($\implies$) Soundness of YES-instances.**
Suppose $\mathcal{F}' \subseteq \mathcal{F}$ is a set cover of $U$ of exact size $|\mathcal{F}'| = k$. Define:
$$C_1 := \{p\} \cup U \cup Z \cup \mathcal{F}', \qquad C_2 := \{w_1, w_2\} \cup D \cup (\mathcal{F} \setminus \mathcal{F}').$$
Clearly $(C_1, C_2)$ is a partition of $C$ with
$$|C_1| = 1 + m + n + k, \qquad |C_2| = 2 + (m + 2k - 1) + (n - k) = 1 + m + n + k,$$
so $|C_1| = |C_2|$ (an equipartition).

- **Subelection $(C_1, V)$:**
  - By rule 1, no candidate in $U \cup Z \cup \mathcal{F}'$ strictly defeats $p$, so $p$ is a weak Condorcet winner of $(C_1, V)$.
  - Every $c \in Z \cup \mathcal{F}'$ is strictly defeated by $p \in C_1$ (rule 1), so $c$ is not a weak Condorcet winner of $(C_1, V)$.
  - Every $u \in U$ belongs to some $F_j \in \mathcal{F}' \subseteq C_1$ (since $\mathcal{F}'$ covers $U$), so $F_j \to u$ (rule 5), and hence $u$ is not a weak Condorcet winner of $(C_1, V)$.
  - Therefore $p$ is the **unique** weak Condorcet winner of $(C_1, V)$, so $\{p\}$ advances under `TE`.

- **Subelection $(C_2, V)$:**
  - By rules 2, 3, and 4, neither $w_1$ nor $w_2$ is strictly defeated by any candidate in $C_2 = \{w_1, w_2\} \cup D \cup (\mathcal{F} \setminus \mathcal{F}')$ (note $C_2 \cap (U \cup Z) = \emptyset$).
  - Hence both $w_1$ and $w_2$ are weak Condorcet winners of $(C_2, V)$ (and every $c \in D \cup (\mathcal{F} \setminus \mathcal{F}')$ is strictly defeated by $w_1$).
  - Because there are $2 \ge 2$ weak Condorcet winners in $(C_2, V)$, **no** candidate advances from $(C_2, V)$ under `TE`.

- **Runoff:** The runoff consists solely of $\{p\}$, so $p$ is the **sole** winner. Thus $(C, V, p)$ is a YES-instance of `weakCondorcet-CCREPC-TE`.

**($\Longleftarrow$) Completeness / Converse.**
Suppose $(C_1, C_2)$ is an equipartition of $C$ making $p$ the sole winner of `weakCondorcet-CCREPC-TE`. By symmetry between $C_1$ and $C_2$, assume without loss of generality that $p \in C_1$.

1. **Forced containment $\{w_1, w_2\} \cup D \subseteq C_2$:** To be the sole overall winner, $p$ must advance from $(C_1, V)$, hence $p$ must be a weak Condorcet winner of $(C_1, V)$. By rule 1, every candidate in $\{w_1, w_2\} \cup D$ strictly defeats $p$, so none of them can lie in $C_1$. Therefore $\{w_1, w_2\} \cup D \subseteq C_2$.

2. **Forced containment $U \cup Z \subseteq C_1$:** Suppose for contradiction that there exists some $x \in (U \cup Z) \cap C_2$. Consider subelection $(C_2, V)$:
   - By rules 1, 2, and 3, no candidate in $C_2 \subseteq C \setminus \{p\}$ strictly defeats $w_1$, so $w_1$ is a weak Condorcet winner of $(C_2, V)$.
   - By rule 4, $x \in C_2$ strictly defeats $w_2$, so $w_2$ is **not** a weak Condorcet winner of $(C_2, V)$.
   - By rule 3, $w_1 \in C_2$ strictly defeats every candidate in $C_2 \setminus \{w_1, w_2\} \subseteq D \cup \mathcal{F} \cup U \cup Z$, so no candidate in $C_2 \setminus \{w_1, w_2\}$ is a weak Condorcet winner of $(C_2, V)$.
   - Therefore $w_1$ is the **unique** weak Condorcet winner of $(C_2, V)$, so $w_1$ advances to the runoff $\{p, w_1\}$ under `TE`.
   - Since $w_1 \to p$ (rule 1), $w_1$ is the sole winner of $(\{p, w_1\}, V)$, contradicting that $p$ is the sole winner!
   Hence $(U \cup Z) \cap C_2 = \emptyset$, i.e., $U \cup Z \subseteq C_1$.

3. **Size of $\mathcal{F}' := C_1 \cap \mathcal{F}$:** Because $C_1$ contains $\{p\} \cup U \cup Z$ and is disjoint from $\{w_1, w_2\} \cup D$, we have $C_1 = \{p\} \cup U \cup Z \cup \mathcal{F}'$, so
   $$|C_1| = 1 + m + n + |\mathcal{F}'|.$$
   Since $|C|$ is even, $|C_1| = |C|/2 = 1 + m + n + k$, forcing $|\mathcal{F}'| = k$.

4. **Cover property:** Since $p$ is the **unique** weak Condorcet winner of $(C_1, V)$ under `TE`, no other candidate in $C_1$ can be a weak Condorcet winner of $(C_1, V)$. In particular, for every $u \in U \subseteq C_1$, there must exist some $y \in C_1$ with $y \to u$. Examining rules 1–6, the only candidates in all of $C$ that strictly defeat $u$ are $w_1$ and sets $F_j \in \mathcal{F}$ containing $u$. Since $w_1 \in C_2$ ($w_1 \notin C_1$), there must exist $F_j \in C_1 \cap \mathcal{F} = \mathcal{F}'$ with $u \in F_j$.

Thus $\mathcal{F}'$ is a set cover of $U$ of size $k$, proving $(U, \mathcal{F}, k)$ is a YES-instance of `Set Cover`.

Combining Parts 1 and 2, `weakCondorcet-CCREPC-TE` is $\mathsf{NP}$-complete. $\square$

---

## Scope & Caveats

- Completely resolves the exact open problem in `arXiv:1410.2652v1` (lines 871–875 & 1272–1275).
- Matches the paper's exact definitions verbatim: tie-free linear orders, `weakCondorcet` ($\ge |V|/2$ pairwise), `TE` (unique winner advances, ties and empty sets eliminate all), and `||C_1| - |C_2|| \le 1` (in fact $|C_1| = |C_2|$ identically).
- Uses only Karp's (1972) classical $\mathsf{NP}$-completeness of `Set Cover` and our self-contained 2-vote-per-edge McGarvey realization.
- **Note:** As a side remark, when there are *no* candidates tied with $p$ (i.e., $G_= = \emptyset$), `weakCondorcet-CCREPC-TE` lies in $\mathsf{P}$ (showing that ties with $p$ are essential to the $\mathsf{NP}$-hardness). We do not rely on this remark in the proof.
