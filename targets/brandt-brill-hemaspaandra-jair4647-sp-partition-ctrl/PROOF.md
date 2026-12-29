# Complete Settlement: All Eight Plurality Partition-of-Candidates Control Problems Collapse from `NP`-Complete to `P` on Single-Peaked Electorates

- **Target:** `brandt-brill-hemaspaandra-jair4647-sp-partition-ctrl`
- **Source:** Felix Brandt, Markus Brill, Edith Hemaspaandra, and Lane A. Hemaspaandra, *Bypassing Combinatorial Protections: Polynomial-Time Algorithms for Single-Peaked Electorates*, *Journal of Artificial Intelligence Research* **53** (2015), 439–496 (`doi:10.1613/jair.4647`), §7 (p. 476 / PDF p. 38):
  > *"A final open direction is to find cases where partition-of-*candidates* control shifts from **NP**-hard to polynomial time when restricted to single-peaked electorates."*
- **Resolution:** **Solved affirmatively (strongest form for Plurality).** For the canonical **Plurality** voting rule, **all eight** standard partition-of-candidates control problems —
  - `Plurality-CCPC-TE`, `Plurality-CCPC-TP`, `Plurality-CCRPC-TE`, `Plurality-CCRPC-TP` (all `NP`-complete in general elections by Bartholdi, Tovey, and Trick 1992, *Math. Comput. Modelling* **16**:27–40, `doi:10.1016/0895-7177(92)90085-y`; summarized in Hemaspaandra, Hemaspaandra, and Rothe 2007, *Artif. Intell.* **171**:255–285, `doi:10.1016/j.artint.2007.01.005`, Table 1), and
  - `Plurality-DCPC-TE`, `Plurality-DCPC-TP`, `Plurality-DCRPC-TE`, `Plurality-DCRPC-TP` (all `NP`-complete in general elections by Hemaspaandra, Hemaspaandra, and Rothe 2007, Table 1 and `thm:partition-candidates` of `arXiv:cs/0507027v5`) —
  shift from **`NP`-complete** to **strongly polynomial time (`P`)** on single-peaked electorates. The algorithms do **not** require the societal axis as part of the input, apply verbatim to nonnegative integer-weighted voters (weights in binary), and handle both partition conventions (allowing empty parts or requiring nonempty parts) as well as both the unique-winner and co-winner (non-unique-winner) models.

---

## 1. Definitions and Preliminaries

Let $E = (C, V)$ be an election with finite candidate set $C$ ($m = |C| \ge 1$), distinguished candidate $p \in C$, and finite electorate $V$ ($n = |V| \ge 0$), where each voter $v \in V$ has a strict total order $\succ_v$ over $C$ and a nonnegative integer weight $w_v \ge 0$ (unweighted case: $w_v = 1$ for all $v \in V$).

- **Single-peakedness:** The profile $(C, V)$ is *single-peaked* with respect to a linear societal axis $c_1 < c_2 < \dots < c_m$ if for every voter $v \in V$ there exists a peak $q_v \in C$ such that whenever $x < y \le q_v$ we have $y \succ_v x$, and whenever $q_v \le x < y$ we have $x \succ_v y$. (Equivalently, every voter's restriction to any triple $x < y < z$ never ranks $y$ last.)
- **Axis recovery:** Given $(C, V)$ without an axis, Escoffier, Lang, and Öztürk (2008, *ECAI 2008*, `doi:10.3233/978-1-58603-891-5-366`) decide single-peakedness and compute a compatible axis $c_1 < c_2 < \dots < c_m$ in $O(nm)$ time. We therefore identify $C = \{1, 2, \dots, m\}$ with this axis and write $p \in \{1, \dots, m\}$.
- **Plurality:** For any nonempty $S \subseteq C$ and $c \in S$, define
  $$\mathrm{score}_S(c) = \sum_{\substack{v \in V \\ \forall x \in S \setminus \{c\},\; c \succ_v x}} w_v, \qquad W(S) = \arg\max_{c \in S} \mathrm{score}_S(c).$$
  For $S = \emptyset$, set $W(\emptyset) = \emptyset$. (If $V = \emptyset$, then $\mathrm{score}_S(c) = 0$ for all $c \in S$, so $W(S) = S$ for every nonempty $S$.)
- **Tie-handling rules (`TE` and `TP`):** For any $S \subseteq C$, define the surviving set advancing from preliminary subelection $(S, V)$:
  $$\mathrm{adv}_{\mathrm{TE}}(S) = \begin{cases} W(S) & \text{if } |W(S)| = 1, \\ \emptyset & \text{otherwise,} \end{cases} \qquad \mathrm{adv}_{\mathrm{TP}}(S) = W(S).$$
- **Partition-of-candidates control (HHR07 unique-winner model, `arXiv:cs/0507027v5`):**
  For a partition $C = C_1 \sqcup C_2$ (with $C_1, C_2 \subseteq C$, $C_1 \cap C_2 = \emptyset$, $C_1 \cup C_2 = C$):
  - **Partition of Candidates (`PC`):** The final candidate set is $F = \mathrm{adv}_r(C_1) \cup C_2$ ($r \in \{\mathrm{TE}, \mathrm{TP}\}$).
  - **Run-off Partition of Candidates (`RPC`):** The final candidate set is $F = \mathrm{adv}_r(C_1) \cup \mathrm{adv}_r(C_2)$ ($r \in \{\mathrm{TE}, \mathrm{TP}\}$).
  - **Constructive (`CCPC-r`, `CCRPC-r`):** Does there exist a partition $(C_1, C_2)$ such that $W(F) = \{p\}$?
  - **Destructive (`DCPC-r`, `DCRPC-r`):** Does there exist a partition $(C_1, C_2)$ such that $W(F) \neq \{p\}$?
  - *(Note on empty parts:* Both the HHR07 convention allowing $C_1 = \emptyset$ or $C_2 = \emptyset$ and the strict convention requiring $C_1 \neq \emptyset$ and $C_2 \neq \emptyset$ are handled explicitly below.)
  - **Degenerate partitions:** When empty parts are allowed, there are only two degenerate candidate sets that can arise as the final set $F$:
    - Under `PC`: $C_1 = \emptyset$ gives $F = C$, and $C_2 = \emptyset$ gives $F = \mathrm{adv}_r(C)$.
    - Under `RPC`: $C_1 = \emptyset$ or $C_2 = \emptyset$ gives $F = \mathrm{adv}_r(C)$.
    *(Note that under `TP`, $W(W(C))$ need **not** equal $W(C)$ when $|W(C)| \ge 2$, because voters whose top choice in $C$ lies outside $W(C)$ transfer their votes into $W(C)$: e.g., on the single-peaked profile $[(2,1,0)^3, (1,0,2)^2, (1,2,0), (0,1,2)]$ we have $W(C) = \{1,2\}$ yet $W(W(C)) = W(\{1,2\}) = \{1\}$!)*
    Hence, when empty parts are allowed, we explicitly evaluate $W(C)$ (for `PC` only) and $W(\mathrm{adv}_r(C))$ (for both `PC` and `RPC`) directly in $O(nm)$ time — accepting iff either satisfies $W(F) = \{p\}$ (constructive) or $W(F) \neq \{p\}$ (destructive) — and then search solely over partitions with $C_1 \neq \emptyset$ and $C_2 \neq \emptyset$. When empty parts are forbidden and $m = 1$, no nonempty partition exists and every problem outputs `NO`.

---

## 2. Core Structural Lemmas

Introduce sentinel symbols $\bot = 0$ and $\top = m+1$ with $\bot < 1 < 2 < \dots < m < \top$.

### Lemma 1 (Single-Peaked Plurality Locality)
Let $(C, V)$ be single-peaked with respect to $1 < 2 < \dots < m$. For any nonempty $S \subseteq C$ and any $c \in S$, let
$$a = \max(\{\bot\} \cup \{x \in S : x < c\}), \qquad b = \min(\{\top\} \cup \{x \in S : x > c\}).$$
Then for every voter $v \in V$,
$$\bigl(\forall x \in S \setminus \{c\},\; c \succ_v x\bigr) \iff \bigl((a = \bot \lor c \succ_v a) \land (b = \top \lor c \succ_v b)\bigr).$$
Consequently, defining
$$V(a, c, b) := \sum_{\substack{v \in V \\ (a = \bot \lor c \succ_v a) \land (b = \top \lor c \succ_v b)}} w_v,$$
we have $\mathrm{score}_S(c) = V(a, c, b)$.

**Proof.**
($\Rightarrow$) Immediate since $a \in S \setminus \{c\}$ when $a \neq \bot$, and $b \in S \setminus \{c\}$ when $b \neq \top$.

($\Leftarrow$) Suppose $v$ satisfies $(a = \bot \lor c \succ_v a) \land (b = \top \lor c \succ_v b)$, and let $q_v \in C$ be $v$'s peak. Take any $x \in S \setminus \{c\}$.
- If $x < c$: then $a \neq \bot$ and, by maximality of $a$, $x \le a < c$. We must have $q_v > a$; otherwise $q_v \le a < c$, which by single-peakedness would yield $a \succ_v c$, contradicting $c \succ_v a$. Hence $x \le a < q_v$, so single-peakedness yields $a \succeq_v x$ (strictly if $x < a$). By transitivity, $c \succ_v a \succeq_v x$, so $c \succ_v x$.
- If $x > c$: symmetrically, $b \neq \top$ and $c < b \le x$. We must have $q_v < b$; otherwise $c < b \le q_v$ would yield $b \succ_v c$, contradicting $c \succ_v b$. Hence $q_v < b \le x$, so single-peakedness yields $b \succeq_v x$, and transitivity gives $c \succ_v b \succeq_v x$, so $c \succ_v x$. $\square$

### Lemma 2 (Precomputation and Score Spectrum)
After computing each voter's rank array $\mathrm{pos}[v][c]$ in $O(nm)$ time, the table $V(a, c, b)$ over all triples $(a, c, b)$ with $c \in \{1, \dots, m\}$, $a \in \{\bot, 1, \dots, c-1\}$, and $b \in \{c+1, \dots, m, \top\}$ has exactly $\sum_{c=1}^{m} c(m-c+1) = \binom{m+2}{3} = O(m^3)$ entries and is computed in $O(nm^3)$ arithmetic operations. Moreover, the set of all achievable scores
$$\mathcal{S} := \{V(a, c, b) : \bot \le a < c < b \le \top,\; 1 \le c \le m\}$$
has cardinality $|\mathcal{S}| \le \min\bigl(W_{\mathrm{tot}} + 1, \binom{m+2}{3}\bigr) = O(m^3)$ (where $W_{\mathrm{tot}} = \sum_{v \in V} w_v$), independent of the bit-length of the integer weights $w_v$. $\square$

### Lemma 3 (Consecutive-Pair Streaming Invariant)
For any sequence of candidates $i = 1, 2, \dots, m$, let $S \subseteq \{1, \dots, m\}$ be a subset built left-to-right by choosing, at step $i$, whether to include $i$ in $S$. Maintain the pair $(x, y)$ equal to the second-largest and largest elements of $S \cap \{1, \dots, i\}$ (with missing entries set to $\bot$), initialized to $(x_0, y_0) = (\bot, \bot)$.
- Whenever $i$ is added to $S$: if $y \neq \bot$, then the predecessor of $y$ in $S$ is $x$ and the successor of $y$ in $S$ is $i$, so by Lemma 1, $\mathrm{score}_S(y) = V(x, y, i)$ is *finalized* at step $i$. The pair updates to $(y, i)$.
- After step $i = m$: if $y \neq \bot$, then the predecessor of $y$ in $S$ is $x$ and $y$ has no successor in $S$, so by Lemma 1, $\mathrm{score}_S(y) = V(x, y, \top)$ is *finalized* at termination.
- Every element $c \in S$ is finalized **exactly once** (at the step where its immediate successor in $S$ is inserted, or at termination if $c = \max S$), with its exact pair of adjacent neighbors $(a_S(c), b_S(c))$ in $S$.

Furthermore, if a designated element $d \in S$ has guessed neighbors $(a_d, b_d)$ with $\bot \le a_d < d < b_d \le \top$, then enforcing the three local constraints:
1. whenever $i < d$ is inserted into $S$, require $i \le a_d$;
2. when $i = d$ is inserted into $S$, require $y = a_d$;
3. whenever $i > d$ is inserted into $S$ and $y = d$, require $i = b_d$ (and at termination, if $y = d$, require $b_d = \top$),

holds if and only if $d \in S$ has immediate predecessor $a_d$ and immediate successor $b_d$ in $S$ — which fixes $\mathrm{score}_S(d) = V(a_d, d, b_d)$ identically.

**Proof.**
Direct induction on $i$: at each step $i$, $y = \max(\{\bot\} \cup (S \cap \{1,\dots,i\}))$ and $x = \max(\{\bot\} \cup ((S \cap \{1,\dots,i\}) \setminus \{y\}))$. When $i$ is added to $S$, no element lies strictly between $y$ and $i$ in $S$ (since all elements added previously are $< i$ and $\le y$), and no element lies strictly between $x$ and $y$ in $S$; hence $(x, y, i)$ is the exact neighbor triple of $y$ in $S$. At termination, no element of $S$ exceeds $y$, so $(x, y, \top)$ is the exact neighbor triple of $y$ in $S$. For the designated element $d$: constraint (1) ensures no element in $(a_d, d)$ enters $S$, constraint (2) ensures $a_d$ is the largest element of $S$ below $d$, and constraint (3) ensures either $b_d = \top$ and no element $> d$ enters $S$, or $b_d$ is the smallest element of $S$ above $d$. Conversely, the true neighbors $(a_S(d), b_S(d))$ of $d$ in $S$ trivially satisfy (1)–(3). $\square$

*(Remark:* Every subset tracked below uses at most one pair $(x, y)$ of length $O(m^2)$ values, and each DP maintains only a Boolean reachability table over a polynomial state space. All transitions test only integer lookups and comparisons from $V(\cdot, \cdot, \cdot)$.)*

---

## 3. Strongly Polynomial-Time Dynamic Programs for All Eight Problems

We assume $C_1 \neq \emptyset$ and $C_2 \neq \emptyset$ (having already checked the degenerate empty-part final sets $F = C$ [for `PC`] and $F = \mathrm{adv}_r(C)$ [for `PC` and `RPC`] in $O(nm)$ time when empty parts are allowed). In every case below, a single left-to-right sweep $i = 1, \dots, m$ builds $C_1$ and $C_2$ by placing each $i$ into exactly one of $C_1, C_2$, tracking consecutive-pair states via Lemma 3. For brevity, we call enforcing constraints (1)–(3) of Lemma 3 for $(d, a_d, b_d)$ in set $S$ the *pinning constraints for $(d, a_d, b_d)$ in $S$*, and we write $s_d := V(a_d, d, b_d)$.

**Common helper — Eliminating $p$ in $C_1$ (`ELIM_1(strict)`):**
Does there exist $C_1 \subsetneq C$ with $p \in C_1$ and some $w \in C_1 \setminus \{p\}$ such that $\mathrm{score}_{C_1}(w) > \mathrm{score}_{C_1}(p)$ (if `strict = True`) or $\mathrm{score}_{C_1}(w) \ge \mathrm{score}_{C_1}(p)$ (if `strict = False`)?
- Guess $w \in C \setminus \{p\}$ ($m-1$ choices) and $(a_p, b_p)$ with $\bot \le a_p < p < b_p \le \top$ ($O(m^2)$ choices); set $s_p = V(a_p, p, b_p)$.
- Sweep $i = 1, \dots, m$ with state $(x_1, y_1, g, e_2) \in \{\bot,1,\dots,m\}^2 \times \{0,1\}^2$, where $(x_1, y_1)$ tracks $C_1$, $g = 1$ iff $w$ has been finalized in $C_1$ with score $> s_p$ (resp. $\ge s_p$), and $e_2 = 1$ iff some candidate has been placed in $C_2$.
  - $i = p$: forced into $C_1$ (pinning for $(p, a_p, b_p)$).
  - $i = w$: forced into $C_1$ (pinning for $(p, a_p, b_p)$ applies when $y_1 = p$ or $w < p$).
  - Other $i$: place in $C_1$ (pinning for $(p, a_p, b_p)$) or $C_2$ (setting $e_2 \leftarrow 1$).
  - Whenever $y_1 = w$ is finalized (either upon adding a later $i$ to $C_1$, or at termination with $\top$), set $g \leftarrow 1$ if $V(x_1, w, i) > s_p$ (resp. $\ge s_p$; with $i = \top$ at termination).
- Accept iff termination reaches a state satisfying the terminal pinning for $(p, a_p, b_p)$, $g = 1$, and $e_2 = 1$.
- **Correctness:** By Lemma 3, a run reaches an accepting state iff $(C_1, C_2)$ is a nonempty partition with $p, w \in C_1$ and $\mathrm{score}_{C_1}(w) > \mathrm{score}_{C_1}(p)$ (resp. $\ge$). No constraint is imposed on other elements of $C_1$ because having one $w \neq p$ satisfy $\mathrm{score}_{C_1}(w) > \mathrm{score}_{C_1}(p)$ (resp. $\ge$) is both necessary and sufficient for $p \notin W(C_1)$ (resp. $W(C_1) \neq \{p\}$).
- **Time:** $O(m^3)$ guesses $\times$ $O(m^2)$ states $\times$ $m$ steps $\times$ $O(1)$ transitions = **$O(m^6)$**.

---

### 3.1 `Plurality-CCPC-TE` — $O(m^{10} + nm^3)$

Here $F = \mathrm{adv}_{\mathrm{TE}}(C_1) \cup C_2$, and we ask whether $W(F) = \{p\}$. There are exactly three mutually exclusive and exhaustive cases:

1. **Case A ($p \in C_1$, $W(C_1) = \{p\}$, $F = \{p\} \cup C_2$):**
   Guess $(a_1, b_1)$ for $p$ in $C_1$ and $(a_2, b_2)$ for $p$ in $F$ ($O(m^4)$ choices; require $(a_2, b_2) \neq (\bot, \top)$ so $C_2 \neq \emptyset$). Set $s_1 = V(a_1, p, b_1)$ and $s_2 = V(a_2, p, b_2)$.
   The left prefix $\{1, \dots, p-1\}$ and right suffix $\{p+1, \dots, m\}$ decouple completely:
   - Run a left-to-right DP on $i = 1, \dots, p-1$ with state $(x_1, y_1, x_2, y_2)$ tracking $C_1$ and $C_2$: placing $i$ in $C_1$ enforces $i \le a_1$ and (if $y_1 \neq \bot$) $V(x_1, y_1, i) < s_1$; placing $i$ in $C_2$ enforces $i \le a_2$ and (if $y_2 \neq \bot$) $V(x_2, y_2, i) < s_2$. Accept on the left iff some reachable state satisfies $y_1 = a_1$, $y_2 = a_2$, $(a_1 = \bot \lor V(x_1, a_1, p) < s_1)$, and $(a_2 = \bot \lor V(x_2, a_2, p) < s_2)$.
   - Run the symmetric right-to-left DP on $i = m, m-1, \dots, p+1$ enforcing $b_1, b_2$ and strict bounds $< s_1, < s_2$ (using $V(i, y_k, x_k)$ and terminating with $V(p, b_k, x_k) < s_k$).
   - Accept Case A iff both sides accept.
   - **Time:** $O(m^4) \cdot O(m^4) \cdot O(m) = O(m^9)$.

2. **Case B1 ($p \in C_2$, $\mathrm{adv}_{\mathrm{TE}}(C_1) = \emptyset$, $F = C_2$):**
   Since $C_1 \neq \emptyset$, $\mathrm{adv}_{\mathrm{TE}}(C_1) = \emptyset$ holds iff $|W(C_1)| \ge 2$, i.e., there exists $M \in \mathcal{S}$ such that every $c \in C_1$ has $\mathrm{score}_{C_1}(c) \le M$ and at least two distinct $c \in C_1$ have $\mathrm{score}_{C_1}(c) = M$.
   - Guess $M \in \mathcal{S}$ ($O(m^3)$) and $(a_2, b_2)$ for $p$ in $C_2$ ($O(m^2)$); set $s_2 = V(a_2, p, b_2)$.
   - Sweep $i = 1, \dots, m$ with state $(x_1, y_1, f_1, x_2, y_2) \in \{\bot,1,\dots,m\}^2 \times \{0,1,2\} \times \{\bot,1,\dots,m\}^2$, where $(x_1, y_1)$ tracks $C_1$, $f_1$ counts (capped at $2$) finalized elements of $C_1$ with score equal to $M$, and $(x_2, y_2)$ tracks $C_2$ with pinning for $(p, a_2, b_2)$.
     - $i = p$: forced into $C_2$ (pinning for $(p, a_2, b_2)$; if $y_2 \neq \bot$, require $V(x_2, y_2, p) < s_2$).
     - Other $i$: place in $C_1$ (if $y_1 \neq \bot$, require $sc := V(x_1, y_1, i) \le M$ and update $f_1 \leftarrow \min(2, f_1 + \mathbf{1}[sc = M])$), or place in $C_2$ (pinning for $(p, a_2, b_2)$; if $y_2 \notin \{\bot, p\}$, require $V(x_2, y_2, i) < s_2$).
   - At termination, finalize $y_1$ against $\top$ (require $sc \le M$, update $f_1$) and finalize $y_2$ against $\top$ (terminal pinning for $(p, a_2, b_2)$; if $y_2 \notin \{\bot, p\}$, require $V(x_2, y_2, \top) < s_2$). Accept iff $f_1 = 2$.
   - *(Note: $f_1 = 2$ automatically enforces $|C_1| \ge 2$, and $p \in C_2$ enforces $|C_2| \ge 1$.)*
   - **Time:** $O(m^5) \cdot O(3 m^4) \cdot m = O(m^{10})$.

3. **Case B2 ($p \in C_2$, $W(C_1) = \{w\}$ for some $w \in C_1$, $F = \{w\} \cup C_2$):**
   - Guess $w \in C \setminus \{p\}$ ($m-1$), $(a_1, b_1)$ for $w$ in $C_1$ ($O(m^2)$), and $(a_2, b_2)$ for $p$ in $F$ ($O(m^2)$). Set $s_1 = V(a_1, w, b_1)$ and $s_2 = V(a_2, p, b_2)$.
   - Sweep $i = 1, \dots, m$ with state $(x_1, y_1, x_2, y_2)$ tracking $C_1$ (pinned for $(w, a_1, b_1)$) and $F = \{w\} \cup C_2$ (pinned for $(p, a_2, b_2)$):
     - $i = w$: forced into **both** $C_1$ and $F$ (applying both pinning checks, requiring $V(x_1, y_1, w) < s_1$ if $y_1 \neq \bot$, and $V(x_2, y_2, w) < s_2$ if $y_2 \notin \{\bot, p\}$).
     - $i = p$: forced into $F$ only (pinning for $(p, a_2, b_2)$, requiring $V(x_2, y_2, p) < s_2$ if $y_2 \neq \bot$).
     - Other $i$: place in $C_1$ only (enforcing pinning for $(w, a_1, b_1)$ and $< s_1$ on finalized $y_1 \neq w$) or in $C_2 \subseteq F$ only (enforcing pinning for $(p, a_2, b_2)$ and $< s_2$ on finalized $y_2 \neq p$).
   - At termination, apply terminal pinning checks for $(w, a_1, b_1)$ in $C_1$ and $(p, a_2, b_2)$ in $F$, and check $< s_1$ on $y_1 \notin \{\bot, w\}$ and $< s_2$ on $y_2 \notin \{\bot, p\}$.
   - **Correctness:** By Lemma 3, every candidate of $C_1 \setminus \{w\}$ is checked $< s_1 = \mathrm{score}_{C_1}(w)$ (so $W(C_1) = \{w\}$), and every candidate of $F \setminus \{p\}$ — including $w$ itself when $w$ is finalized in $F$! — is checked $< s_2 = \mathrm{score}_F(p)$ (so $W(F) = \{p\}$). Moreover $w \in C_1$ and $p \in C_2$ guarantee nonemptiness.
   - **Time:** $O(m^5) \cdot O(m^4) \cdot m = O(m^{10})$.

Total time for `Plurality-CCPC-TE`: **$O(m^{10} + nm^3)$**.

---

### 3.2 `Plurality-CCRPC-TE` — $O(m^{10} + nm^3)$

Since `RPC` is symmetric in $(C_1, C_2)$, assume WLOG that $p \in C_1$. Because `TE` eliminates tied winners, $p \in F = \mathrm{adv}_{\mathrm{TE}}(C_1) \cup \mathrm{adv}_{\mathrm{TE}}(C_2)$ requires $W(C_1) = \{p\}$. There are two cases for $C_2 \neq \emptyset$:

1. **Case 1 ($\mathrm{adv}_{\mathrm{TE}}(C_2) = \emptyset$, so $F = \{p\}$ and $W(F) = \{p\}$ automatically):**
   Guess $M \in \mathcal{S}$ ($O(m^3)$) and $(a_1, b_1)$ for $p$ in $C_1$ ($O(m^2)$); set $s_1 = V(a_1, p, b_1)$. Sweep $i = 1, \dots, m$ with state $(x_1, y_1, x_2, y_2, f_2)$ enforcing pinning for $(p, a_1, b_1)$ and $< s_1$ on $C_1 \setminus \{p\}$, and $\le M$ with $f_2 = \min(2, \text{count of } M)$ on $C_2$. Accept iff $f_2 = 2$ at termination (which forces $|C_2| \ge 2$). Time: $O(m^{10})$.

2. **Case 2 ($W(C_2) = \{w\}$ for some $w \in C_2$, so $F = \{p, w\}$):**
   Here $W(\{p, w\}) = \{p\}$ iff $p$ strictly beats $w$ pairwise: $V(w, p, \top) > V(\bot, w, p)$ if $w < p$, or $V(\bot, p, w) > V(p, w, \top)$ if $p < w$.
   For each $w \in C \setminus \{p\}$ passing this pairwise check ($O(m)$), guess $(a_1, b_1)$ for $p$ in $C_1$ ($O(m^2)$) and $(a_2, b_2)$ for $w$ in $C_2$ ($O(m^2)$), setting $s_1 = V(a_1, p, b_1)$ and $s_2 = V(a_2, w, b_2)$. Sweep $i = 1, \dots, m$ with state $(x_1, y_1, x_2, y_2)$ forcing $p \in C_1$ (pinned to $(a_1, b_1)$, all others $< s_1$) and $w \in C_2$ (pinned to $(a_2, b_2)$, all others $< s_2$). Accept iff some valid state survives termination. Time: $O(m^{10})$.

Total time for `Plurality-CCRPC-TE`: **$O(m^{10} + nm^3)$**.

---

### 3.3 `Plurality-CCPC-TP` — $O(m^{10} + nm^3)$

Here $F = W(C_1) \cup C_2$. The key observation is that we can guess a bit $b_i \in \{0, 1\}$ at the moment $i$ is placed into $C_1$, predicting whether $i \in W(C_1)$: if $b_i = 1$ we insert $i$ immediately into the tracked set $F$ (preserving left-to-right order!), and we store $b_{y_1}$ so that when $y_1$ is later finalized in $C_1$ we enforce $\mathrm{score}_{C_1}(y_1) = M_1$ if $b_{y_1} = 1$, and $\mathrm{score}_{C_1}(y_1) < M_1$ if $b_{y_1} = 0$.

1. **Case A ($p \in C_1$, hence $p \in W(C_1)$ and $M_1 = \mathrm{score}_{C_1}(p)$):**
   Guess $(a_1, b_1)$ for $p$ in $C_1$ and $(a_2, b_2)$ for $p$ in $F$ ($O(m^4)$); set $s_1 = V(a_1, p, b_1)$ (so $M_1 = s_1$) and $s_2 = V(a_2, p, b_2)$.
   Sweep $i = 1, \dots, m$ with state $(x_1, y_1, \beta_1, x_2, y_2, e_2) \in \{\bot,1,\dots,m\}^2 \times \{0,1\} \times \{\bot,1,\dots,m\}^2 \times \{0,1\}$ (where $\beta_1 = b_{y_1}$ and $e_2 = \mathbf{1}[C_2 \neq \emptyset]$):
   - $i = p$: forced into $C_1$ with $b_p = 1$ and hence also into $F$, enforcing pinning for $(p, a_1, b_1)$ in $C_1$ (checking $V(x_1, y_1, p) = s_1$ if $\beta_1 = 1$, $< s_1$ if $\beta_1 = 0$) and pinning for $(p, a_2, b_2)$ in $F$ (checking $V(x_2, y_2, p) < s_2$ if $y_2 \neq \bot$).
   - Other $i$: three transitions:
     - $i \in C_1, b_i = 0$: update $(x_1, y_1, \beta_1) \to (y_1, i, 0)$ (checking pinning for $(p, a_1, b_1)$ and exact equality/strict inequality on finalized $y_1 \neq p$ according to $\beta_1$).
     - $i \in C_1, b_i = 1$: update both $(x_1, y_1, \beta_1) \to (y_1, i, 1)$ (same check on $y_1$) and $(x_2, y_2) \to (y_2, i)$ (checking pinning for $(p, a_2, b_2)$ and $< s_2$ on finalized $y_2 \neq p$).
     - $i \in C_2$: update $(x_2, y_2) \to (y_2, i)$ (same check on $y_2$) and set $e_2 \leftarrow 1$.
   - At termination, finalize $y_1$ against $\top$ (checking terminal pinning and $\beta_1$) and $y_2$ against $\top$ (checking terminal pinning and $< s_2$ if $y_2 \neq p$), and require $e_2 = 1$ (if empty parts are forbidden).
   - **Correctness:** By Lemma 3, the set of candidates with $b_i = 1$ equals $\{c \in C_1 : \mathrm{score}_{C_1}(c) = s_1\} = W(C_1)$ (since $p \in C_1$ achieves $s_1$ and no $c \in C_1$ exceeds $s_1$). Hence the tracked set $F$ equals $W(C_1) \cup C_2$ exactly, and every $c \in F \setminus \{p\}$ is verified to have $\mathrm{score}_F(c) < s_2 = \mathrm{score}_F(p)$.
   - **Time:** $O(m^4) \cdot O(4 m^4) \cdot m = O(m^9)$.

2. **Case B ($p \in C_2$, $C_1 \neq \emptyset$):**
   Guess $M_1 \in \mathcal{S}$ ($O(m^3)$) and $(a_2, b_2)$ for $p$ in $F$ ($O(m^2)$); set $s_2 = V(a_2, p, b_2)$.
   Sweep $i = 1, \dots, m$ with state $(x_1, y_1, \beta_1, f_1, x_2, y_2)$, where $f_1 \in \{0, 1\}$ records whether at least one candidate has entered $C_1$ with $b_i = 1$ (ensuring $M_1 = \max_{c \in C_1} \mathrm{score}_{C_1}(c)$ and $C_1 \neq \emptyset$).
   - $i = p$: forced into $C_2 \subseteq F$ (pinning for $(p, a_2, b_2)$, $< s_2$ on finalized $y_2$).
   - Other $i$: three transitions (`C1, b_i=0`; `C1, b_i=1` setting $f_1 \leftarrow 1$ and inserting $i$ into $F$; `C2` inserting $i$ into $F$). Finalized $y_1$ checks $= M_1$ if $\beta_1 = 1$, $< M_1$ if $\beta_1 = 0$; finalized $y_2 \neq p$ checks $< s_2$.
   - At termination, finalize $y_1, y_2$ against $\top$ and require $f_1 = 1$.
   - **Time:** $O(m^5) \cdot O(4 m^4) \cdot m = O(m^{10})$.

Total time for `Plurality-CCPC-TP`: **$O(m^{10} + nm^3)$**.

---

### 3.4 `Plurality-CCRPC-TP` — $O(m^{14} + nm^3)$

Here $F = W(C_1) \cup W(C_2)$. By symmetry assume WLOG $p \in C_1$. Since $C_2 \neq \emptyset$, $W(C_2) \neq \emptyset$; and $p \in F$ requires $p \in W(C_1)$, so $M_1 = \mathrm{score}_{C_1}(p)$.

- Guess $(a_1, b_1)$ for $p$ in $C_1$ ($O(m^2)$), $M_2 \in \mathcal{S}$ ($O(m^3)$), and $(a_F, b_F)$ for $p$ in $F$ ($O(m^2)$). Set $s_1 = V(a_1, p, b_1)$ and $s_F = V(a_F, p, b_F)$.
- Sweep $i = 1, \dots, m$ with state $(x_1, y_1, \beta_1, x_2, y_2, \beta_2, f_2, x_F, y_F)$, where $(x_1, y_1, \beta_1)$ tracks $C_1$ with max score $s_1$ and pinning for $(p, a_1, b_1)$, $(x_2, y_2, \beta_2, f_2)$ tracks $C_2$ with max score $M_2$ and $f_2 = \mathbf{1}[W(C_2) \neq \emptyset]$, and $(x_F, y_F)$ tracks $F = \{c \in C_1 : b_c = 1\} \cup \{c \in C_2 : b_c = 1\}$ with pinning for $(p, a_F, b_F)$.
  - $i = p$: forced into $C_1$ with $b_p = 1$ and into $F$ (applying both pinning checks, finalizing $y_1$ against $s_1$ via $\beta_1$, and checking $y_F < s_F$).
  - Other $i$: four transitions: `(C1, b_i=0)`, `(C1, b_i=1, also into F)`, `(C2, b_i=0)`, `(C2, b_i=1, f_2←1, also into F)`, enforcing $= s_1 / < s_1$ on $y_1 \neq p$, $= M_2 / < M_2$ on $y_2$, and $< s_F$ on $y_F \neq p$.
- At termination, finalize $y_1, y_2, y_F$ against $\top$ (checking terminal pinning for $p$ in $C_1$ and $F$, and $\beta_1, \beta_2, < s_F$) and require $f_2 = 1$.
- **Correctness:** By Lemma 3, $b_c = 1$ holds on $C_1$ iff $c \in W(C_1)$ (with $p \in W(C_1)$ since $s_1 = \mathrm{score}_{C_1}(p)$) and on $C_2$ iff $c \in W(C_2)$ (nonempty since $f_2 = 1$). Therefore $F = W(C_1) \cup W(C_2)$ exactly, and $W(F) = \{p\}$ iff every $c \in F \setminus \{p\}$ satisfies $\mathrm{score}_F(c) < s_F = \mathrm{score}_F(p)$.
- **Time:** $O(m^7)$ guesses $\times$ $O(8 m^6)$ states $\times$ $m$ steps $\times$ $O(1)$ transitions = **$O(m^{14} + nm^3)$**.

---

### 3.5 Destructive Variants (`DCPC-TE`, `DCPC-TP`, `DCRPC-TE`, `DCRPC-TP`)

In every destructive problem, we ask whether there exists a partition $(C_1, C_2)$ (nonempty, after checking $W(C) \neq \{p\}$ if empty parts are allowed) such that $W(F) \neq \{p\}$. Notice that whenever $p \notin F$ we immediately have $W(F) \neq \{p\}$, and whenever $p \in F$ we have $W(F) \neq \{p\} \iff \exists z \in F \setminus \{p\},\; \mathrm{score}_F(z) \ge \mathrm{score}_F(p)$.

1. **`Plurality-DCPC-TE` — $O(m^{10} + nm^3)$:** Accept iff any of the following holds:
   - `ELIM_1(strict=False)` ($p \in C_1$ and $W(C_1) \neq \{p\}$, so $p \notin F$), or
   - Case A, B1, or B2 of §3.1 modified by removing the upper-bound check $\mathrm{score}_F(y_2) < s_2$ on finalized candidates $y_2 \in F \setminus \{p\}$ and instead carrying a bit $f_F \in \{0, 1\}$ set to $1$ whenever some finalized $y_2 \in F \setminus \{p\}$ satisfies $\mathrm{score}_F(y_2) \ge s_2$; accept iff $f_F = 1$ at termination. *(Note: in Case A, $f_F = 1$ forces $C_2 \neq \emptyset$ automatically.)*

2. **`Plurality-DCRPC-TE` — $O(m^{10} + nm^3)$:** By symmetry assume WLOG $p \in C_1$. Accept iff:
   - `ELIM_1(strict=False)` ($W(C_1) \neq \{p\}$, so $p \notin F$), or
   - Case 2 of §3.2 with the pairwise check flipped to $V(w, p, \top) \le V(\bot, w, p)$ (if $w < p$) or $V(\bot, p, w) \le V(p, w, \top)$ (if $p < w$). *(Note: if $W(C_1) = \{p\}$ and $\mathrm{adv}_{\mathrm{TE}}(C_2) = \emptyset$, then $F = \{p\}$ so $W(F) = \{p\}$, never a valid destructive witness.)*

3. **`Plurality-DCPC-TP` — $O(m^{10} + nm^3)$:** Accept iff:
   - `ELIM_1(strict=True)` ($p \in C_1$ and $p \notin W(C_1)$, so $p \notin F$), or
   - Case A or Case B of §3.3 with the $< s_2$ restriction on $y_2 \in F \setminus \{p\}$ replaced by the flag $f_F \in \{0, 1\}$ recording whether some finalized $y_2 \in F \setminus \{p\}$ satisfies $\mathrm{score}_F(y_2) \ge s_2$; accept iff $f_F = 1$ at termination. *(In Case A, still require $e_2 = 1$ if empty parts are forbidden, because a threat $z$ could come from $W(C_1) \setminus \{p\}$ while $C_2 = \emptyset$.)*

4. **`Plurality-DCRPC-TP` — $O(m^{14} + nm^3)$:** By symmetry assume WLOG $p \in C_1$. Accept iff:
   - `ELIM_1(strict=True)` ($p \notin W(C_1)$, so $p \notin F$), or
   - the DP of §3.4 with the $< s_F$ restriction on $y_F \in F \setminus \{p\}$ replaced by the flag $f_F \in \{0, 1\}$ recording whether some finalized $y_F \in F \setminus \{p\}$ satisfies $\mathrm{score}_F(y_F) \ge s_F$; accept iff $f_F = 1$ and $f_2 = 1$ at termination.

---

## 4. Remarks (Non-Unique-Winner Model and Main Theorem)

**Theorem 1.** *When restricted to single-peaked electorates (with strict total orders, unweighted or with nonnegative integer weights encoded in binary, and without requiring the societal axis in the input), all eight problems `Plurality-CCPC-TE`, `Plurality-CCPC-TP`, `Plurality-CCRPC-TE`, `Plurality-CCRPC-TP`, `Plurality-DCPC-TE`, `Plurality-DCPC-TP`, `Plurality-DCRPC-TE`, and `Plurality-DCRPC-TP` are solvable in strongly polynomial time: in $O(m^{10} + nm^3)$ time for `CCPC-TE`, `CCPC-TP`, `CCRPC-TE`, `DCPC-TE`, `DCPC-TP`, `DCRPC-TE`, and in $O(m^{14} + nm^3)$ time for `CCRPC-TP` and `DCRPC-TP` (plus $O(nm)$ to compute the axis when not given). The same holds both when empty partition subsets are permitted and when both subsets are required to be nonempty.*

**Remark (Co-winner / non-unique-winner model).** If the chair's goal in constructive control is instead $p \in W(F)$ (and in destructive control $p \notin W(F)$), while keeping preliminary tie-handling `TE` or `TP` unchanged, the identical algorithms solve all eight problems in the exact same time bounds: simply change the final-round inequality $< s_2$ (resp. $< s_F$) to $\le s_2$ (resp. $\le s_F$) in `CCPC-TE`/`TP` and `CCRPC-TP`, flip the pairwise test in `CCRPC-TE` from $>$ to $\ge$ (and in `DCRPC-TE` from $\le$ to $<$), and change the final-round threat flag condition $\ge s_2$ (resp. $\ge s_F$) to $> s_2$ (resp. $> s_F$) in `DCPC-TE`/`TP` and `DCRPC-TP`. (For degenerate empty partitions when allowed, evaluate $F = C$ [for `PC` only] and $F = \mathrm{adv}_r(C)$ [for both `PC` and `RPC`] directly in $O(nm)$ time, accepting iff either satisfies $p \in W(F)$ [constructive] or $p \notin W(F)$ [destructive].)

**Contrast with general elections.** By Bartholdi, Tovey, and Trick (1992, `doi:10.1016/0895-7177(92)90085-y`) and Hemaspaandra, Hemaspaandra, and Rothe (2007, `doi:10.1016/j.artint.2007.01.005`, Table 1), all eight of these problems are `NP`-complete in general elections. Theorem 1 therefore resolves the §7 open direction of Brandt, Brill, Hemaspaandra, and Hemaspaandra (2015, `doi:10.1613/jair.4647`, p. 476) by showing that the complete suite of partition-of-candidates and run-off partition-of-candidates control problems for Plurality shifts from `NP`-complete to `P` on single-peaked electorates.

---

## 5. Independent Mechanical Verification

See [`verify.py`](./verify.py) (pure Python standard library, imports only `ast` and `sys`, zero floats/complex numbers/division/modulo/exponentiation/shifts/bitwise ops, AST self-audited). It checks:
1. Exact count of single-peaked orders ($2^{m-1}$) for $m = 1, \dots, 5$, and exhaustive verification of **Lemma 1** on every nonempty subset $S \subseteq \{1,\dots,m\}$, every $c \in S$, and every single-peaked order for $m = 3, 4, 5$.
2. Exact equality between all **8** polynomial-time DPs and **exhaustive brute-force over all $2^m$ partitions** across:
   - degenerate edge cases ($m = 1, 2$, $n = 0$, empty parts allowed and forbidden);
   - concrete separation witnesses (original `TARGET.md` `m=4, n=5` witness; `CCPC-TE`/`CCPC-TP`/`CCRPC-TE`/`CCRPC-TP` `YES` where $p$ loses globally; `DCPC-TE`/`DCPC-TP`/`DCRPC-TE`/`DCRPC-TP` `YES` where $p$ wins globally; `TE`-vs-`TP` separating instances; `allow_empty` separating instances; large binary-scale weighted voters);
   - deterministic pseudo-random single-peaked profiles ($m = 3, 4, 5$, $n = 1..9$) across all 8 problems $\times$ both `allow_empty` conventions, plus $m = 6$ for the $O(m^{10})$ problems (`CCPC-TE`, `CCRPC-TE`, `CCPC-TP`, `DCPC-TE`, `DCRPC-TE`, `DCPC-TP`);
   - co-winner remark checks for `CCPC-TE` and `CCRPC-TE` across both `allow_empty` conventions.

## References

- J. J. Bartholdi, III, C. A. Tovey, and M. A. Trick, *How hard is it to control an election?*, *Mathematical and Computer Modelling* **16** (1992), 27–40. `doi:10.1016/0895-7177(92)90085-y`.
- F. Brandt, M. Brill, E. Hemaspaandra, and L. A. Hemaspaandra, *Bypassing Combinatorial Protections: Polynomial-Time Algorithms for Single-Peaked Electorates*, *Journal of Artificial Intelligence Research* **53** (2015), 439–496. `doi:10.1613/jair.4647`.
- B. Escoffier, J. Lang, and M. Öztürk, *Single-peaked consistency and its complexity*, *ECAI 2008*, *Frontiers in Artificial Intelligence and Applications* (2008). `doi:10.3233/978-1-58603-891-5-366`.
- E. Hemaspaandra, L. A. Hemaspaandra, and J. Rothe, *Anyone but him: The complexity of precluding an alternative*, *Artificial Intelligence* **171** (2007), 255–285. `doi:10.1016/j.artint.2007.01.005` (`arXiv:cs/0507027v5`).
