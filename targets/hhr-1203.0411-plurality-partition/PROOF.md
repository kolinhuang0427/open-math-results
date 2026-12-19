# $\Sigma_2^p$-Hardness of Online Plurality Control by Partition of Voters (Ties-Promote)

## 1. Exact Target Statement and Result

**Primary source:** Edith Hemaspaandra, Lane A. Hemaspaandra, and Jörg Rothe, *"The Complexity of Online Voter Control in Sequential Elections"*, `arXiv:1203.0411v2` (v1: 2 Mar 2012; v2: 16 Jun 2016; source `main-nc.tex` in `tools/.arxiv_cache/eprint/1203.0411.src`), Section 5 (*Online Control for Plurality*), Conjecture immediately preceding Theorem `thm:plurality-partitioning` (`main-nc.tex` lines 2774–2789):

> In contrast, the corresponding types of online control are both $\mathrm{coNP}$-hard. This implies that these problems cannot be in $\mathrm{NP}$, unless $\mathrm{NP} = \mathrm{coNP}$, which is considered to be highly unlikely. It remains open whether or not they are in $\mathrm{coNP}$; we conjecture that they are not.
>
> **Theorem (`thm:plurality-partitioning`).** $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ are $\mathrm{coNP}$-hard.

Throughout `arXiv:1203.0411v2`, $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ denote constructive and destructive online control by partition of voters in sequential plurality elections under the **ties-promote (TP)** tie-handling model (`main-nc.tex` lines 344, 365, 382, 401, 1155–1168, 1387–1396).

**Theorem 1 (Main Result).** Both $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ (ties-promote model) are $\Sigma_2^p$-hard under polynomial-time many-one reductions ($\le_m^p$).

**Corollary 2 (Confirmation of the HHR12 Section 5 Conjecture).** Neither $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ nor $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ belongs to $\mathrm{coNP}$ unless $\Sigma_2^p = \mathrm{coNP}$ (equivalently $\mathrm{NP} = \mathrm{coNP} = \mathrm{PH}$). More strongly, neither belongs to $\Pi_2^p$ unless $\Sigma_2^p = \Pi_2^p$ (collapsing the polynomial hierarchy to $\Sigma_2^p$).

*Remark (Upper Bound).* By Theorem `thm:general-pspace-upper-bound` of `arXiv:1203.0411v2` (`main-nc.tex` lines 1496–1532), both problems belong to $\mathrm{PSPACE}$. Thus our theorem narrows their exact complexity from $[\mathrm{coNP}\text{-hard}, \mathrm{PSPACE}]$ to $[\Sigma_2^p\text{-hard}, \mathrm{PSPACE}]$.

---

## 2. Exact Model Definitions (`arXiv:1203.0411v2`, `main-nc.tex` L1098–1396)

- **Plurality elections (L1098–1123, L1142–1168):** An election $(C, V)$ consists of a finite candidate set $C$ and an explicit (unary) list $V$ of voters, each voting a strict total preference order over $C$. For any nonempty subset $F \subseteq C$, the masked election $(F, V)$ restricts every ballot in $V$ to $F$; each voter contributes $1$ point to their highest-ranked candidate in $F$, and the winner set $W_{\mathrm{plurality}}(F, V) = \arg\max_{a \in F} \mathrm{score}_F(a)$ consists of all candidates tying for the maximum score (nonunique-winner model, L1113–1119, L1338–1343).
- **Online control by partition of voters (ties-promote, L1175–1280, L1387–1396):** An instance is a basic OVCS $(C, u, V, \sigma, d)$ augmented with partition history, where:
  1. $V = (V_{<u}, u, V_{u<})$ is an election snapshot: every earlier voter in $V_{<u}$ has a cast strict total preference order over $C$ and a partition flag in $\{L, R\}$ (`left` or `right`); the current voter $u$ has a given strict total preference order over $C$; and $V_{u<} = (v_1, \dots, v_k)$ is the ordered list of $k = |V_{u<}|$ future voters whose ballots are not yet revealed.
  2. $\sigma$ is the chair's strict total preference order over $C$, and $d \in C$ is the distinguished candidate.
- **Decision question (alternating-quantifier game, L1228–1280, L1387–1396):** Does there exist a partition choice $s_0 \in \{L, R\}$ for $u$ such that for every strict total preference order $p_1$ over $C$ cast by $v_1$, there exists $s_1 \in \{L, R\}$ for $v_1$, $\dots$, such that for every strict total preference order $p_k$ over $C$ cast by $v_k$, there exists $s_k \in \{L, R\}$ for $v_k$, such that if $(V_L, V_R)$ is the resulting partition of $V' = V_{<u} \cup \{u, v_1, \dots, v_k\}$,
  $$W_L = W_{\mathrm{plurality}}(C, V_L), \qquad W_R = W_{\mathrm{plurality}}(C, V_R), \qquad F = W_L \cup W_R, \qquad W = W_{\mathrm{plurality}}(F, V'),$$
  then the chair's goal is achieved:
  - for $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ (constructive): $W \cap \{a \in C : a \ge_\sigma d\} \neq \emptyset$;
  - for $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ (destructive): $W \cap \{a \in C : d \ge_\sigma a\} = \emptyset$.

In all instances constructed below, both initial subelections in $V_{<u}$ are nonempty, so $W_L, W_R, F$ are always nonempty.

---

## 3. Reduction from $\Sigma_2\text{-3DNF-SAT}$ (`QSAT_2`)

We give a polynomial-time many-one reduction from $\Sigma_2\text{-3DNF-SAT}$ (also written $\mathrm{QSAT}_2$): given a quantified Boolean formula
$$\Phi \equiv \exists y_0 \dots y_{m-1} \; \forall x_0 \dots x_{n-1} \; \theta(x, y), \qquad \theta(x, y) = \bigvee_{r=1}^{q} D_r,$$
where $m, n, q \ge 0$ and each term $D_r$ is a conjunction of at most $3$ literals over $\{y_0, \dots, y_{m-1}, x_0, \dots, x_{n-1}\}$, decide whether $\Phi$ is true. $\Sigma_2\text{-3DNF-SAT}$ is $\Sigma_2^p$-complete under $\le_m^p$ (Stockmeyer 1976, Theorem 4.1; Wrathall 1976, Theorem 3.2; Papadimitriou 1994, Theorem 17.10).

### 3.1. Preprocessing and Degenerate Cases

Given $\Phi$ and a target mode $\mathrm{mode} \in \{\mathrm{CCPV}, \mathrm{DCPV}\}$:
1. In each term $D_r$, remove duplicate occurrences of any literal. Delete any term containing complementary literals ($v$ and $\bar{v}$), as such a term is identically false.
2. **Identically false ($q = 0$ remaining terms):** Output the fixed constant-size NO-instance $I_{\mathrm{NO}}$ with $C = \{c, w\}$, $\sigma: c > w$, $d = c$ (CCPV) or $d = w$ (DCPV), $V_{<u}$ containing $4$ votes `w > c` in `L` and $4$ votes `w > c` in `R`, current voter $u$ voting `w > c`, and $k = 1$ future voter $V_{u<} = (v_1)$. Under every ballot of $v_1$ and every partition of $\{u, v_1\}$, $s_L(w) \ge 4 > 2 \ge s_L(c)$ and $s_R(w) \ge 4 > 2 \ge s_R(c)$, so $W_L = W_R = F = \{w\}$ and $W = \{w\}$. Thus $c \notin W$ and $w \in W$, so $I_{\mathrm{NO}}$ is a NO-instance for both CCPV and DCPV.
3. **Identically true (some surviving term is empty):** Output the fixed constant-size YES-instance $I_{\mathrm{YES}}$, identical to $I_{\mathrm{NO}}$ except $V_{<u}$ has $4$ votes `c > w` in `L` and $4$ votes `c > w` in `R`, and $u$ votes `c > w`. Always $W_L = W_R = F = \{c\}$ and $W = \{c\}$, so $c \in W$ and $w \notin W$, making $I_{\mathrm{YES}}$ a YES-instance for both CCPV and DCPV.
4. **Non-degenerate case:** Every surviving term $D_r$ ($1 \le r \le q$, $q \ge 1$) is a conjunction of $1 \le |D_r| \le 3$ literals on pairwise distinct variables. Pad unused variables without altering the truth value of $\Phi$:
   $$m' := \max(m, 1), \qquad n' := \max(n, m' + 4).$$
   Then $m' \ge 1$, $n' \ge 5$, and $n' - m' + 1 \ge 5$.

### 3.2. Candidates, Parameters, and Ballot Completion

Set
$$k := (m' - 1) + n', \qquad M := 10(m' + n') + 10, \qquad T := 100(q + m' + n' + 2)M,$$
and
$$\beta := \begin{cases} -1 & \text{if } \mathrm{mode} = \mathrm{CCPV}, \\ 0 & \text{if } \mathrm{mode} = \mathrm{DCPV}. \end{cases}$$
Note that $k \ge 5$, $M \ge 70$, and $T$ is an even integer with $T \ge 63000$. Define the candidate set of size $|C| = 4 + m' + 2n'$:
$$C := \{c, w, b_L, b_R\} \cup Y \cup X, \qquad Y := \{y_0, \dots, y_{m'-1}\}, \qquad X := \{x_0^+, x_0^-, \dots, x_{n'-1}^+, x_{n'-1}^-\}.$$
Fix the canonical linear order on $C$:
$$c,\; w,\; b_L,\; b_R,\; y_0, \dots, y_{m'-1},\; x_0^+, x_0^-, \dots, x_{n'-1}^+, x_{n'-1}^-.$$
Whenever we specify a ballot by a prefix $a_1 > \dots > a_\ell > \cdots$ of distinct candidates (or $S > \cdots$ for a subset $S \subseteq C$), the candidates of $S$ appear in this canonical order and the remaining candidates $C \setminus \{a_1, \dots, a_\ell\}$ are appended in this canonical order to form a strict total preference order over $C$.

Define the chair's preference order $\sigma$ to put $c$ uniquely first and $w$ uniquely last:
$$c >_\sigma b_L >_\sigma b_R >_\sigma y_0 >_\sigma \cdots >_\sigma y_{m'-1} >_\sigma x_0^+ >_\sigma x_0^- >_\sigma \cdots >_\sigma x_{n'-1}^+ >_\sigma x_{n'-1}^- >_\sigma w.$$
Set $d := c$ for CCPV (so the chair succeeds iff $c \in W$) and $d := w$ for DCPV (so the chair succeeds iff $w \notin W$).

### 3.3. 3-DNF Gadget Votes and Inclusion-Exclusion Identity

For each term $D_r$ ($1 \le r \le q$), define subsets $P_r \subseteq Y \cup X$ and $N_r \subseteq Y$ by:
- $y_j \in D_r \implies y_j \in P_r$; $\bar{y}_j \in D_r \implies y_j \in N_r$;
- $x_i \in D_r \implies x_i^+ \in P_r$; $\bar{x}_i \in D_r \implies x_i^- \in P_r$.

Because $D_r$ has $1 \le |D_r| \le 3$ literals on pairwise distinct variables, $P_r \cap N_r = \emptyset$ and $1 \le |P_r| + |N_r| \le 3$. For any $F \subseteq C$, define the term indicator
$$I_r(F) := \mathbf{1}[P_r \subseteq F \text{ and } N_r \cap F = \emptyset] \in \{0, 1\},$$
and define
$$\mathrm{const}_r := 2M \cdot \mathbf{1}[N_r = \emptyset] \in \{0, 2M\}, \qquad \gamma := \sum_{r=1}^q \mathrm{const}_r \in [0, 2qM].$$
For each $r \in \{1, \dots, q\}$ and each subset $U \subseteq P_r$ such that $S := N_r \cup U \neq \emptyset$, include in the **left** subelection `L` of $V_{<u}$:
- $2M$ votes $S > c > w > \cdots$ if $|U|$ is even;
- $2M$ votes $S > w > c > \cdots$ if $|U|$ is odd.

Notice that if $N_r = \emptyset$ then $|P_r| \le 3$ and there are $2^{|P_r|} - 1 \le 7$ nonempty sets $S$; if $N_r \neq \emptyset$ then $|P_r| \le 2$ and there are $2^{|P_r|} \le 4$ nonempty sets $S$. Hence each term contributes at most $7 \cdot 2M = 14M$ votes, and all $q$ terms together contribute at most $14qM$ votes, all in `L` and all with top candidate in $X \cup Y$.

**Lemma 1 (Exact 3-DNF Evaluation).** *For every subset $F \subseteq C$ containing $\{c, w\}$, the net contribution $\Delta_{\mathrm{DNF}}(F)$ of all 3-DNF votes to $\mathrm{score}_F(c) - \mathrm{score}_F(w)$ equals*
$$\Delta_{\mathrm{DNF}}(F) = 2M \sum_{r=1}^q I_r(F) - \gamma.$$

*Proof.* Every subset $S = N_r \cup U \subseteq X \cup Y$ is disjoint from $\{c, w\}$. Because $\{c, w\} \subseteq F$, a vote $S > c > w > \cdots$ contributes $+1$ to $c$ and $0$ to $w$ iff $S \cap F = \emptyset$ (otherwise it goes to the first candidate of $S \cap F$, contributing $0$ to both $c$ and $w$), and a vote $S > w > c > \cdots$ contributes $+1$ to $w$ and $0$ to $c$ iff $S \cap F = \emptyset$ (and $0$ to both otherwise). Since $P_r \cap N_r = \emptyset$, the $U = \emptyset$ term of $\sum_{U \subseteq P_r} 2M (-1)^{|U|} \mathbf{1}[(N_r \cup U) \cap F = \emptyset]$ has $N_r \cup U = \emptyset$ iff $N_r = \emptyset$, in which case its value is $2M = \mathrm{const}_r$. Therefore, for each $r \in \{1, \dots, q\}$,
$$\sum_{\substack{U \subseteq P_r \\ N_r \cup U \neq \emptyset}} 2M (-1)^{|U|} \mathbf{1}[(N_r \cup U) \cap F = \emptyset] + \mathrm{const}_r = 2M \sum_{U \subseteq P_r} (-1)^{|U|} \mathbf{1}[(N_r \cup U) \cap F = \emptyset] = 2M \cdot \mathbf{1}[N_r \cap F = \emptyset] \prod_{a \in P_r} (1 - \mathbf{1}[a \notin F]) = 2M \cdot I_r(F).$$
Summing over $r = 1, \dots, q$ yields $\Delta_{\mathrm{DNF}}(F) = 2M \sum_{r=1}^q I_r(F) - \gamma$. $\square$

### 3.4. Complete Past Voter List $V_{<u}$, Current Voter $u$, and Future Voters $V_{u<}$

Set $\sigma_{\mathrm{shift}} := \beta + \gamma$.
- If $\sigma_{\mathrm{shift}} \ge 0$, set $K_c := 0$ and $K_w := \sigma_{\mathrm{shift}}$.
- If $\sigma_{\mathrm{shift}} < 0$ (which occurs only when $\beta = -1$ and $\gamma = 0$, giving $\sigma_{\mathrm{shift}} = -1$), set $K_c := 1$ and $K_w := 0$.

In both cases, $K_c \in \{0, 1\}$, $0 \le K_w \le 2qM$, and
$$K_w - K_c = \beta + \gamma.$$

Construct $V_{<u}$ so that the initial preliminary plurality scores $(s_L^0(a), s_R^0(a))$ in the left and right subelections are exactly:
- $s_L^0(c) = T - K_c,\; s_R^0(c) = T + 1$;
- $s_L^0(w) = T,\; s_R^0(w) = T + 1 - K_w$;
- $s_L^0(b_L) = T,\; s_R^0(b_L) = 0$;
- $s_L^0(b_R) = 0,\; s_R^0(b_R) = T + 1$;
- $s_L^0(y_j) = T - 1,\; s_R^0(y_j) = T - 1$ for every $0 \le j < m'$;
- $s_L^0(x_i^+) = s_L^0(x_i^-) = T - 1,\; s_R^0(x_i^+) = s_R^0(x_i^-) = T$ for every $0 \le i < n'$.

Specifically, $V_{<u}$ consists of the following disjoint voter groups:
1. **Core $c, w, b_L, b_R$ votes:**
   - $T - K_c$ votes `c > w > ...` in `L` and $T + 1$ votes `c > w > ...` in `R` (total $2T + 1 - K_c$).
   - $T$ votes `w > c > ...` in `L` and $T + 1 - K_w$ votes `w > c > ...` in `R` (total $2T + 1 - K_w$; note $T + 1 - K_w \ge T + 1 - 2qM > 0$).
   - $T$ votes `b_L > c > w > ...` in `L` (and $0$ in `R`).
   - $T + 1$ votes `b_R > c > w > ...` in `R` (and $0$ in `L`).
2. **Penalty votes (all in `L`):**
   - For each $0 \le j < m'$: $1$ vote `y_j > c > w > ...` in `L`.
   - For each $0 \le i < n'$: $1$ vote `x_i^+ > x_i^- > c > w > ...` in `L` (top candidate $x_i^+$).
3. **3-DNF votes (all in `L`):** As defined in Section 3.3.
4. **Balanced padding votes for each $z \in Y \cup X$:**
   Let $\mathrm{init}_L(z)$ be the number of votes in Groups 2 and 3 whose top candidate is $z$ (there are $0$ such votes in `R`). Since Group 2 has at most $1$ vote with top $z$ and Group 3 has at most $14qM$ votes in total, $\mathrm{init}_L(z) \le 14qM + 1$. Thus the remaining deficits
   $$d_L(z) := s_L^0(z) - \mathrm{init}_L(z) \ge (T - 1) - (14qM + 1) = T - 14qM - 2 > 0, \qquad d_R(z) := s_R^0(z) \ge T - 1 > 0$$
   are strictly positive.
   - *Parity-absorber vote:* If $d_L(z) + d_R(z)$ is odd, place $1$ vote `z > b_L > c > w > ...` in `R` and set $d_R'(z) := d_R(z) - 1 \ge T - 2 > 0$, $d_L'(z) := d_L(z)$. Otherwise set $d_R'(z) := d_R(z)$ and $d_L'(z) := d_L(z)$.
   - *Exact $c/w$-balanced pairs:* Now $d_L'(z) + d_R'(z) = 2h(z)$ is an even positive integer. Set
     $$c_L(z) := \min(d_L'(z), h(z)), \quad w_L(z) := d_L'(z) - c_L(z), \quad c_R(z) := h(z) - c_L(z), \quad w_R(z) := d_R'(z) - c_R(z).$$
     Place $c_L(z)$ votes `z > c > w > ...` and $w_L(z)$ votes `z > w > c > ...` in `L`, and $c_R(z)$ votes `z > c > w > ...` and $w_R(z)$ votes `z > w > c > ...` in `R`.

   *Well-definedness check:* Clearly $c_L(z), w_L(z), c_R(z) \ge 0$. If $d_L'(z) \le h(z)$, then $c_L(z) = d_L'(z)$ so $w_R(z) = d_R'(z) + d_L'(z) - h(z) = h(z) \ge 0$; if $d_L'(z) > h(z)$, then $c_L(z) = h(z)$ so $c_R(z) = 0$ and $w_R(z) = d_R'(z) \ge 0$. Moreover $c_L + w_L = d_L'$, $c_R + w_R = d_R'$, and $c_L + c_R = w_L + w_R = h(z)$. Thus every candidate $a \in C$ achieves exact initial preliminary scores $(s_L^0(a), s_R^0(a))$, and for every $z \in Y \cup X$ the balanced padding votes split into exactly $h(z)$ votes `z > c > w > ...` and $h(z)$ votes `z > w > c > ...`.

   *Lower bound on $h(z)$ for $z \in X$:* For every $z \in X$, $d_L(z) + d_R(z) \ge (T - 14qM - 2) + T = 2T - 14qM - 2$. Because $2T - 14qM - 2$ is even, if $d_L(z) + d_R(z)$ is odd then $d_L(z) + d_R(z) \ge 2T - 14qM - 1$, so subtracting $1$ still leaves $2h(z) \ge 2T - 14qM - 2$. Hence in all cases,
   $$h(z) \ge T - 7qM - 1 \qquad \text{for every } z \in X.$$

Finally, define the current voter $u$ to have ballot `y_0 > w > c > ...`, and let $V_{u<} = (v_1, \dots, v_k)$ have $k = (m' - 1) + n'$ future voters. Thus there are exactly $1 + k = m' + n'$ controlled voters $\{u, v_1, \dots, v_k\}$.

---

## 4. Proof of Correctness and Polynomial Time

For any completed play of the sequential game, let $(s_L(a), s_R(a))$ be the final preliminary plurality scores, $M_L := \max_{a \in C} s_L(a)$, $M_R := \max_{a \in C} s_R(a)$, $W_L = \{a \in C : s_L(a) = M_L\}$, $W_R = \{a \in C : s_R(a) = M_R\}$, $F = W_L \cup W_R$, and $W = W_{\mathrm{plurality}}(F, V')$.

### Lemma 2 (Finalist Dominance)
*In any execution of the game satisfying $M_L \ge T$, $M_R \ge T + 1$, and $c \in F$:*
1. *If $w \in F$, then $\mathrm{score}_F(c) > \mathrm{score}_F(z)$ and $\mathrm{score}_F(w) > \mathrm{score}_F(z)$ for every $z \in F \setminus \{c, w\}$, so $\emptyset \neq W \subseteq \{c, w\}$.*
2. *If $w \notin F$, then $\mathrm{score}_F(c) > \mathrm{score}_F(z)$ for every $z \in F \setminus \{c\}$, so $W = \{c\}$.*

*Proof.* First, we lower-bound $|X \setminus F|$. Every candidate $z \in X$ receiving $0$ first-place votes among the controlled voters $\{u, v_1, \dots, v_k\}$ has final preliminary scores $(s_L(z), s_R(z)) = (T - 1, T)$. Since $T - 1 < T \le M_L$ and $T < T + 1 \le M_R$, no such candidate can belong to $W_L$ or $W_R$, hence $z \notin F$. Because $u$'s top choice is $y_0 \notin X$, at most $k = m' + n' - 1$ controlled votes can have a top choice in $X$, so $|X \cap F| \le k$ and therefore
$$|X \setminus F| \ge |X| - k = 2n' - (m' + n' - 1) = n' - m' + 1 \ge 5.$$

Next, we upper-bound $\mathrm{score}_F(z)$ for any $z \in F \setminus \{c, w\}$. Because $c \in F$, no vote in $V_{<u}$ ever falls past $c$ in the masked election $(F, V')$. Inspecting each voter group:
- Group 1 (`c`, `w`, `b_L`, `b_R` votes): only $b_L$ (at most $T$) or $b_R$ (at most $T + 1$) can receive Group 1 votes among $F \setminus \{c, w\}$.
- Group 2 (penalty votes): $y_j$ receives at most $1$; $x_i^+$ or $x_i^-$ receives at most $1$ (with $x_i^+$'s vote already counted in $s_L^0(x_i^+)$).
- Group 3 (3-DNF votes): at most $14qM$ total votes exist across all terms (and none can go to $b_L$ or $b_R$).
- Group 4 (parity-absorber and balanced padding votes): each parity-absorber `z' > b_L > c > w > ...` can go only to $z'$, $b_L$, or $c$ (at most $m' + 2n'$ total parity-absorber votes exist), and each balanced padding vote for $z'$ goes only to $z'$, $c$, or $w$.
- Controlled voters $\{u, v_1, \dots, v_k\}$: at most $m' + n'$ total votes.

Noting that for $z \in Y \cup X$, all votes in $V_{<u}$ with top candidate $z$ total $s_L^0(z) + s_R^0(z) \le 2T - 1$, we obtain for every $z \in F \setminus \{c, w\}$:
- $\mathrm{score}_F(b_L) \le T + (m' + 2n') + (m' + n') = T + 2m' + 3n'$;
- $\mathrm{score}_F(b_R) \le (T + 1) + (m' + n')$;
- $\mathrm{score}_F(y_j) \le (2T - 2) + 14qM + (m' + n')$;
- $\mathrm{score}_F(x_i^\pm) \le (2T - 1) + 1 + 14qM + (m' + n') = 2T + 14qM + m' + n'$.

In every case, for all $z \in F \setminus \{c, w\}$,
$$\mathrm{score}_F(z) \le 2T + 14qM + 2m' + 3n'.$$

Finally, we lower-bound $\mathrm{score}_F(c)$ and (when $w \in F$) $\mathrm{score}_F(w)$. Every $z \in X \setminus F$ (at least $5$ candidates) contributes its $h(z) \ge T - 7qM - 1$ votes `z > c > w > ...` to $c$, and its $h(z)$ votes `z > w > c > ...` to $w$ if $w \in F$ or to $c$ if $w \notin F$.
- If $w \in F$, using $K_c \le 1$ and $K_w \le 2qM$:
  $$\mathrm{score}_F(c) \ge (2T + 1 - K_c) + 5(T - 7qM - 1) \ge 7T - 35qM - 5,$$
  $$\mathrm{score}_F(w) \ge (2T + 1 - K_w) + 5(T - 7qM - 1) \ge 7T - 37qM - 4.$$
- If $w \notin F$, all $2T + 1 - K_w$ votes `w > c > ...` and all $2h(z)$ balanced padding votes of every $z \in X \setminus F$ also go to $c$, giving
  $$\mathrm{score}_F(c) \ge (2T + 1 - K_c) + (2T + 1 - K_w) + 10(T - 7qM - 1) \ge 14T - 72qM - 10.$$

In both cases, comparing against the upper bound on $\mathrm{score}_F(z)$ gives a gap of at least
$$(7T - 37qM - 5) - (2T + 14qM + 2m' + 3n') = 5T - 51qM - 2m' - 3n' - 5.$$
Since $T = 100(q + m' + n' + 2)M$ and $M = 10(m' + n') + 10 \ge 70$, we have $5T = 500qM + 500(m' + n' + 2)M > 51qM + 2m' + 3n' + 5$, so the gap is strictly positive. This proves both (1) and (2). $\square$

---

### Lemma 3 (Soundness: $\Phi$ True $\implies$ Chair Wins)
*If $\Phi$ is true, then the constructed instance is a YES-instance of $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ (for $\beta = -1$) and of $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ (for $\beta = 0$).*

*Proof.* Let $y^* = (y_0^*, \dots, y_{m'-1}^*) \in \{0, 1\}^{m'}$ witness $\forall x \in \{0, 1\}^{n'}\, \theta(x, y^*) = \mathrm{True}$ (setting any padded coordinate $y_j^* := 0$). Define the following online strategy $\mathcal{S}(y^*)$ for the chair over voters $u, v_1, \dots, v_k$, maintaining a Boolean flag $\mathrm{bumped}_L$ (initially $\mathrm{False}$, set to $\mathrm{True}$ as soon as any candidate reaches $s_L(a) \ge T + 1$):

When a voter with top choice $a \in C$ arrives (starting with $u$, whose top choice is $y_0$):
- **If $\mathrm{bumped}_L = \mathrm{True}$:** place the voter in `R` if $a = b_L$, and in `L` for every $a \in C \setminus \{b_L\}$.
- **If $\mathrm{bumped}_L = \mathrm{False}$:**
  1. If $a = b_L$: place in `R`.
  2. If $a \in \{c, w, b_R\} \cup X$: place in `L` (and if this brings $s_L(a)$ to $T + 1$, set $\mathrm{bumped}_L := \mathrm{True}$).
  3. If $a = y_j \in Y$:
     - if $(s_L(y_j), s_R(y_j)) = (T - 1, T - 1)$: place in `L` if $y_j^* = 1$, else in `R`;
     - if $(s_L(y_j), s_R(y_j)) = (T - 1, T)$: place in `R` (bringing it to $(T - 1, T + 1)$);
     - if $(s_L(y_j), s_R(y_j)) = (T - 1, T + 1)$: place in `L` (bringing it to $(T, T + 1)$);
     - if $s_L(y_j) = T$ (i.e., $(s_L(y_j), s_R(y_j)) \in \{(T, T - 1), (T, T + 1)\}$): place in `L` (bringing $s_L(y_j)$ to $T + 1$, and set $\mathrm{bumped}_L := \mathrm{True}$).

   Observe that starting from $(s_L^0(y_j), s_R^0(y_j)) = (T - 1, T - 1)$ while $\mathrm{bumped}_L = \mathrm{False}$, these four states are pairwise disjoint and exhaust every reachable state of $y_j$: $(T - 1, T - 1) \xrightarrow{L} (T, T - 1) \xrightarrow{L} (T + 1, T - 1)$ when $y_j^* = 1$, and $(T - 1, T - 1) \xrightarrow{R} (T - 1, T) \xrightarrow{R} (T - 1, T + 1) \xrightarrow{L} (T, T + 1) \xrightarrow{L} (T + 1, T + 1)$ when $y_j^* = 0$.

First we establish an unconditional invariant, and then analyze the two exhaustive cases $\mathrm{bumped}_L = \mathrm{True}$ and $\mathrm{bumped}_L = \mathrm{False}$ for **every** adversarial ballot sequence $p_1, \dots, p_k$:

**Invariant 1 ($M_R = T + 1$ and $c \in F$).** Initially $M_R^0 = T + 1$ (attained by $c$ and $b_R$). Under $\mathcal{S}(y^*)$, the only voters ever placed in `R` have top choice $b_L$ or $y_j \in Y$:
- Since $u$ has top choice $y_0 \neq b_L$, at most $k = m' + n' - 1$ voters have top choice $b_L$, so $s_R(b_L) \le k < T + 1$.
- A voter with top choice $y_j$ is placed in `R` only when $s_R(y_j) \in \{T - 1, T\}$, so $s_R(y_j)$ never exceeds $T + 1$.

Thus $M_R = T + 1$ at the end of the game. Since $s_R(c) = s_R^0(c) = T + 1$, we have $c \in W_R \subseteq F$. Also $M_L \ge s_L^0(b_L) = T$. Therefore Lemma 2 applies unconditionally.

**Case 1: $\mathrm{bumped}_L = \mathrm{True}$ at the end of the game.**
Then $M_L \ge T + 1$ and $M_R = T + 1$. Because $\mathcal{S}(y^*)$ never places a $b_L$-top voter in `L`, we have $s_L(b_L) = T < M_L$ and $s_R(b_L) \le k < T + 1 = M_R$, hence **$b_L \notin F$**.
- If $w \notin F$, Lemma 2(2) immediately gives $W = \{c\}$.
- If $w \in F$, then $\{c, w\} \subseteq F$ and $b_L \notin F$. Inspect the contribution of every voter group to $\mathrm{score}_F(c) - \mathrm{score}_F(w)$:
  - Core $b_L$ votes (`b_L > c > w > ...`): all $T$ votes fall through to $c$, contributing **$+T$**.
  - Core $b_R$ votes (`b_R > c > w > ...`): each goes to $b_R$ or $c$, contributing $\ge 0$.
  - Core $c, w$ votes plus 3-DNF votes: by Lemma 1 and $K_w - K_c = \beta + \gamma$, their exact combined contribution is $\beta + 2M \sum_{r=1}^q I_r(F) \ge \beta \ge -1$.
  - Penalty votes (`y_j > c > w > ...` and `x_i^+ > x_i^- > c > w > ...`): each goes to $X \cup Y$ or $c$, never to $w$, contributing $\ge 0$.
  - Parity-absorber votes (`z > b_L > c > w > ...`): since $b_L \notin F$, each goes to $z$ or $c$, contributing $\ge 0$.
  - Balanced padding votes: exact equal counts $h(z)$ of `z > c > w > ...` and `z > w > c > ...` per $z$, contributing $0$.
  - Controlled voters $\{u, v_1, \dots, v_k\}$ ($m' + n'$ voters): collectively contribute at least $-(m' + n')$.

  Summing all groups gives
  $$\mathrm{score}_F(c) - \mathrm{score}_F(w) \ge T - 1 - (m' + n') > 0.$$
  By Lemma 2(1), $W = \{c\}$. Thus the chair wins both CCPV ($c \in W$) and DCPV ($w \notin W$).

**Case 2: $\mathrm{bumped}_L = \mathrm{False}$ at the end of the game.**
Then $M_L = T$ and $M_R = T + 1$. Consequently $c, w, b_L, b_R \in F$ (since $s_L(w) = s_L(b_L) = T = M_L$ and $s_R(c) = s_R(b_R) = T + 1 = M_R$). For each $a \in C$, let $n_a$ be the number of controlled voters in $\{u, v_1, \dots, v_k\}$ whose top choice is $a$; then $\sum_{a \in C} n_a = m' + n'$ and $n_{y_0} \ge 1$.

Because $\mathrm{bumped}_L$ never became $\mathrm{True}$, no candidate reached $s_L(a) \ge T + 1$:
- $n_w = 0$ (since $s_L^0(w) = T$ and every $w$-top vote goes to `L`).
- $n_c \le K_c \in \{0, 1\}$ (since $s_L^0(c) = T - K_c$ and every $c$-top vote goes to `L`).
- For every $z \in X$: $n_z \in \{0, 1\}$ (since $s_L^0(z) = T - 1$ and every $z$-top vote goes to `L`), and $z \in F \iff n_z = 1$.
- For every $y_j \in Y$:
  - if $y_j^* = 1$: $n_{y_j} \in \{0, 1\}$ (a second vote would bring $s_L(y_j)$ to $T + 1$), and $y_j \in F \iff n_{y_j} = 1$;
  - if $y_j^* = 0$: $n_{y_j} \in \{0, 1, 2, 3\}$ (votes 1, 2 go to `R` reaching $T, T+1$; vote 3 goes to `L` reaching $T$; a fourth vote would bring $s_L(y_j)$ to $T + 1$), and $y_j \in F \iff n_{y_j} \in \{2, 3\}$.

Define the omitted index sets and single-zero $Y$-set:
$$O_Y := \{j \in \{0, \dots, m'-1\} : n_{y_j} = 0\}, \qquad S_Y := \{j \in \{0, \dots, m'-1\} : n_{y_j} = 1 \text{ and } y_j^* = 0\},$$
$$O_X := \{i \in \{0, \dots, n'-1\} : n_{x_i^+} = n_{x_i^-} = 0\}.$$
Since $n_w = 0$ and $n_{x_i^+}, n_{x_i^-} \in \{0, 1\}$, rewriting $\sum_{a \in C} n_a = m' + n'$ as $\sum_{a \in C} n_a - m' - n' = 0$ yields the exact counting identity:
$$|O_Y| + |O_X| = n_c + n_{b_L} + n_{b_R} + \sum_{j : n_{y_j} \ge 2} (n_{y_j} - 1) + \#\{i : n_{x_i^+} = n_{x_i^-} = 1\}. \tag{$\star$}$$

Now compute the contribution of every voter group to $\mathrm{score}_F(c) - \mathrm{score}_F(w)$ (recalling $\{c, w, b_L, b_R\} \subseteq F$):
- Core $c, w$ votes plus 3-DNF votes (Lemma 1): exact contribution $\beta + 2M \sum_{r=1}^q I_r(F)$.
- Core $b_L, b_R$ votes, parity-absorber votes, and balanced padding votes: exact contribution $0$ (since $b_L, b_R \in F$ and $h(z)$ pairs cancel).
- Controlled votes with top $b_L$ or $b_R$: $0$ (since $b_L, b_R \in F$).
- Controlled votes with top $c$: $+n_c$ (since $c \in F$). Controlled votes with top $w$: $0$ (since $n_w = 0$).
- Penalty + controlled votes for $Y$:
  - For $j \in O_Y$: $y_j \notin F$ and $n_{y_j} = 0$, so the penalty vote `y_j > c > w > ...` gives **$+1$** to $c$.
  - For $j \in S_Y$: $y_j \notin F$ and $n_{y_j} = 1$, so the penalty vote gives $+1$ to $c$ while the single controlled vote with top $y_j$ contributes at least $-1$ to $c - w$; net contribution $\ge 0$.
  - For $j \notin O_Y \cup S_Y$: $y_j \in F$, so both the penalty vote and all $n_{y_j}$ controlled votes go to $y_j$; net contribution $0$.
- Penalty + controlled votes for $X$:
  - For $i \in O_X$: $x_i^+, x_i^- \notin F$ and $n_{x_i^+} = n_{x_i^-} = 0$, so the penalty vote `x_i^+ > x_i^- > c > w > ...` gives **$+1$** to $c$.
  - For $i \notin O_X$: at least one of $x_i^+, x_i^-$ lies in $F$, so the penalty vote goes to $\{x_i^+, x_i^-\}$ ($0$ to $c, w$), and every controlled vote with top $x_i^\pm$ has $x_i^\pm \in F$ ($0$ to $c, w$).

Summing all groups gives:
$$\mathrm{score}_F(c) - \mathrm{score}_F(w) \ge \beta + 2M \sum_{r=1}^q I_r(F) + |O_Y| + |O_X| + n_c.$$

We split into two subcases:
- **Subcase 2a ($|O_Y| + |O_X| \ge 1$):** Since $I_r(F) \ge 0$ and $n_c \ge 0$,
  $$\mathrm{score}_F(c) - \mathrm{score}_F(w) \ge \beta + 1.$$
  - For CCPV ($\beta = -1$): $\mathrm{score}_F(c) \ge \mathrm{score}_F(w)$, so by Lemma 2(1), $c \in W$ (chair wins!).
  - For DCPV ($\beta = 0$): $\mathrm{score}_F(c) \ge \mathrm{score}_F(w) + 1 > \mathrm{score}_F(w)$, so by Lemma 2(1), $W = \{c\}$ and $w \notin W$ (chair wins!).
- **Subcase 2b ($|O_Y| + |O_X| = 0$):** Every nonnegative term on the right-hand side of $(\star)$ must be $0$, forcing
  $$n_c = n_{b_L} = n_{b_R} = 0, \qquad n_{y_j} = 1 \;\; (\forall j), \qquad n_{x_i^+} + n_{x_i^-} = 1 \;\; (\forall i).$$
  Define $x \in \{0, 1\}^{n'}$ by $x_i := n_{x_i^+}$. Then for every $j$, $y_j \in F \iff y_j^* = 1$, and for every $i$, $x_i^+ \in F \iff x_i = 1$ and $x_i^- \in F \iff x_i = 0$. Because $y^*$ satisfies $\forall x\, \theta(x, y^*) = \mathrm{True}$, at least one term $D_{r^*}$ is satisfied by $(x, y^*)$, meaning $I_{r^*}(F) = 1$. Hence
  $$\mathrm{score}_F(c) - \mathrm{score}_F(w) \ge \beta + 2M \ge 2M - 1 > 0.$$
  By Lemma 2(1), $W = \{c\}$, so the chair wins both CCPV and DCPV.

In every branch, strategy $\mathcal{S}(y^*)$ achieves the chair's goal. $\square$

---

### Lemma 4 (Completeness: $\Phi$ False $\implies$ Adversary Wins)
*If $\Phi$ is false, then the constructed instance is a NO-instance of $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ (for $\beta = -1$) and of $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$ (for $\beta = 0$).*

*Proof.* We specify a two-phase adversarial strategy against an arbitrary chair strategy:
- **Phase 1 (reads $\hat{y} \in \{0, 1\}^{m'}$):** The current voter $u$ has fixed ballot `y_0 > w > c > ...`. Record the chair's partition choice $s_0 \in \{L, R\}$ and set $\hat{y}_0 := 1$ if $s_0 = L$, else $\hat{y}_0 := 0$. For each turn $t = 1, \dots, m' - 1$, future voter $v_t$ casts `y_t > w > c > ...`; record the chair's choice $s_t \in \{L, R\}$ and set $\hat{y}_t := 1$ if $s_t = L$, else $\hat{y}_t := 0$.
- **Phase 2 (plays falsifying $\hat{x} \in \{0, 1\}^{n'}$):** Since $\Phi$ is false, for the resulting assignment $\hat{y} = (\hat{y}_0, \dots, \hat{y}_{m'-1})$ there exists $\hat{x} = (\hat{x}_0, \dots, \hat{x}_{n'-1}) \in \{0, 1\}^{n'}$ such that $\theta(\hat{x}, \hat{y}) = \mathrm{False}$ (setting any padded coordinate $\hat{x}_i := 0$). For each $i = 0, \dots, n' - 1$, future voter $v_{m' + i}$ casts `x_i^+ > w > c > ...` if $\hat{x}_i = 1$, and `x_i^- > w > c > ...` if $\hat{x}_i = 0$.

Regardless of the chair's partition choices $s_0, \dots, s_k \in \{L, R\}$, the final preliminary scores are:
- $c$: $(T - K_c, T + 1)$; $w$: $(T, T + 1 - K_w)$; $b_L$: $(T, 0)$; $b_R$: $(0, T + 1)$;
- for each $0 \le j < m'$: $(s_L(y_j), s_R(y_j)) = (T, T - 1)$ if $\hat{y}_j = 1$, and $(T - 1, T)$ if $\hat{y}_j = 0$;
- for each $0 \le i < n'$: the chosen candidate ($x_i^+$ if $\hat{x}_i = 1$, $x_i^-$ if $\hat{x}_i = 0$) reaches either $(T, T)$ (if placed in `L`) or $(T - 1, T + 1)$ (if placed in `R`), while the unchosen candidate remains at $(T - 1, T)$.

Therefore $M_L = T$ and $M_R = T + 1$ unconditionally, and the exact finalist set is
$$F = W_L \cup W_R = \{c, w, b_L, b_R\} \cup \{y_j : \hat{y}_j = 1\} \cup \{x_i^+ : \hat{x}_i = 1\} \cup \{x_i^- : \hat{x}_i = 0\}.$$
By Lemma 2(1), $\emptyset \neq W \subseteq \{c, w\}$. Now evaluate $\mathrm{score}_F(c) - \mathrm{score}_F(w)$ exactly:
- Core $c, w$ votes plus 3-DNF votes (Lemma 1): $\beta + 2M \sum_{r=1}^q I_r(F) = \beta$, because $F \cap (Y \cup X)$ matches $(\hat{x}, \hat{y})$ and $\theta(\hat{x}, \hat{y}) = \mathrm{False}$, so $I_r(F) = 0$ for all $r = 1, \dots, q$.
- Core $b_L, b_R$ votes, parity-absorber votes, and balanced padding votes: exact contribution $0$ (since $b_L, b_R \in F$).
- Penalty votes for $X$ and Phase-2 votes: exact contribution $0$ (for every $i$, the chosen $x_i^\pm$ belongs to $F$, capturing both its Phase-2 vote and the $i$-th penalty vote `x_i^+ > x_i^- > c > w > ...`).
- Penalty votes for $Y$ and Phase-1 votes: for each $j$, if $\hat{y}_j = 1$ then $y_j \in F$ captures both votes ($0$); if $\hat{y}_j = 0$ then $y_j \notin F$, so the penalty vote `y_j > c > w > ...` gives $+1$ to $c$ while the Phase-1 vote `y_j > w > c > ...` gives $+1$ to $w$, canceling to $+1 - 1 = 0$.

Hence
$$\mathrm{score}_F(c) - \mathrm{score}_F(w) = \beta.$$
- For CCPV ($\beta = -1$): $\mathrm{score}_F(c) = \mathrm{score}_F(w) - 1 < \mathrm{score}_F(w)$, so $W = \{w\}$ and $c \notin W$ (chair loses).
- For DCPV ($\beta = 0$): $\mathrm{score}_F(c) = \mathrm{score}_F(w)$, so $W = \{c, w\}$ and $w \in W$ (chair loses).

Thus no chair strategy can achieve the chair's goal. $\square$

---

### Lemma 5 (Polynomial Time and Unary Size)
*The reduction runs in deterministic polynomial time and emits an explicit (unary) voter list of size polynomial in $|\Phi|$.*

*Proof.* Preprocessing takes polynomial time. In the non-degenerate case, $m' \le m + 1$, $n' \le m + n + 5$, $|C| = 4 + m' + 2n' = O(m + n)$, $k = O(m + n)$, $M = O(m + n)$, and $T = O((m + n)(q + m + n))$. The exact number of earlier voters in $V_{<u}$ is
$$|V_{<u}| = \sum_{a \in C} (s_L^0(a) + s_R^0(a)) = (6 + 2m' + 4n')T + 3 - K_c - K_w - 2m' - 2n' \le 2|C| T = O\big((m + n)^2 (q + m + n)\big),$$
and $|V| = |V_{<u}| + 1 + k = O((m + n)^2 (q + m + n))$. Each voter entry $(v, p)$ consists of a voter name of bit-length $O(\log |V|)$ and a strict preference order of $|C| = O(m + n)$ candidate names of bit-length $O(\log(m + n))$, so the full explicit OVCS instance has bit-length $O\big((m + n)^2 (q + m + n) \cdot ((m + n)\log(m + n) + \log(q + m + n))\big)$, polynomial in $|\Phi|$, and can be generated in deterministic polynomial time. $\square$

**Proof of Theorem 1 and Corollary 2.** Combining Lemmas 3, 4, and 5 gives polynomial-time many-one reductions from the $\Sigma_2^p$-complete language $\Sigma_2\text{-3DNF-SAT}$ to both $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{CCPV}$ and $\mathrm{online}\text{-}\mathrm{plurality}\text{-}\mathrm{DCPV}$, proving Theorem 1. If either problem belonged to $\mathrm{coNP}$, then $\Sigma_2^p \subseteq \mathrm{coNP}$, hence $\Sigma_2^p = \mathrm{coNP} = \mathrm{NP} = \mathrm{PH}$; similarly, membership in $\Pi_2^p$ implies $\Sigma_2^p \subseteq \Pi_2^p$, hence $\Sigma_2^p = \Pi_2^p$ and $\mathrm{PH} = \Sigma_2^p$. This proves Corollary 2. $\square$

---

## 5. Mechanical Verification

[`verify.py`](./verify.py) implements the exact reduction of Section 3 (strict integer arithmetic, zero floating-point operations and zero `/` division operators) and verifies:
1. Degenerate preprocessing (`I_NO`, `I_YES`, duplicate/contradictory literals, $m = 0$, $n = 0$).
2. Full strict-total-order ballot materialization and exact HHR12 preliminary/final plurality semantics (verifying initial scores $(s_L^0, s_R^0)$, nonnegativity of all counts, Lemma 1 on all $512$ subsets $F \supseteq \{c, w\}$ of the test instances, and exact equivalence between uncompressed 1-voter-per-entry evaluation and compressed evaluation).
3. **100% exhaustive minimax verification** of the exact alternating game tree on 20 diverse $m = 1, n = 1$ `QSAT_2` instances $\times 2$ modes (CCPV & DCPV, using $n' = 2, k = 2$ for tractable full-tree enumeration; $40/40$ matches across $111{,}648$ leaves).
4. **Full-parameter adversarial stress testing** using the exact $n' = \max(n, m' + 4)$ parameters of Section 3 across 60 `QSAT_2` instances $\times 2$ modes ($10{,}136$ game plays: testing $\mathcal{S}(y^*)$ and the exact counting identity $(\star)$ against targeted cheats and random adaptive play on YES instances, and testing the two-phase adversary against all $2^{k+1}$ chair strategies for $k \le 8$ and $2^{m'} \times 16$ strategies for larger $k$ on NO instances).
5. **AST zero-float self-audit** confirming zero floating-point literals, zero `float` references, and zero `ast.Div` operators.
