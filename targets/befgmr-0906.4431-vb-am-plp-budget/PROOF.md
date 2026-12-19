# Settlement: `VB-AM-PLP` and `VB-AM-PLP-WIW` Parameterized by Budget Are $\mathsf{W}[1]$-Complete

## Theorem

Under the exact definitions of Binkele-Raible, Erdélyi, Fernau, Goldsmith, Mattei, and Rothe (`arXiv:0906.4431v4`, *ADT 2009* LNCS **5783** / *Discrete Optimization* **11**:1–21, 2014), parameterized by the budget $B \in \mathbb{N}$:

1. **`VB-AM-PLP` (Table 1 / `tab:plp`, line 1599)** is **$\mathsf{W}[1]$-complete** under parameterized many-one reductions ($\le_m^{\mathrm{fpt}}$).
2. **`VB-AM-PLP-WIW` (Table 2 / `tab:plpiw`, line 2286)** is **$\mathsf{W}[1]$-complete** under parameterized many-one reductions ($\le_m^{\mathrm{fpt}}$).

In particular, both problems are **not** in $\mathsf{FPT}$ unless $\mathsf{FPT} = \mathsf{W}[1]$, contrasting with `VB-SM-PLP` and `VB-SM-PLP-WIW` parameterized by budget (which are in $\mathsf{FPT}$ by Theorem 5.2 / `thm:plp31-FPT` and Corollary 5.7 / `cor:vb-sm-plp-wiw-vb-am-plp-wiw-budget-and-disc-level` of `arXiv:0906.4431v4`), and they sit strictly inside $\mathsf{W}[1] \subseteq \mathsf{W}[2]$ (whereas under the budget-per-issue parameter $B/n$ they are $\mathsf{W}[2]$-hard).

Note that `VB-AM-PLP` trivially reduces to `VB-AM-PLP-WIW` preserving the budget $B$ identically (set $w_j = 1$ for all $j \in \{1, \dots, n\}$ and $O = n$, as noted in `arXiv:0906.4431v4`, lines 1234–1245). Therefore:
- **Section 1** proves `VB-AM-PLP` parameterized by $B$ is **$\mathsf{W}[1]$-hard** (with fixed threshold $t = 1/2$), which immediately implies `VB-AM-PLP-WIW` parameterized by $B$ is $\mathsf{W}[1]$-hard.
- **Section 2** proves `VB-AM-PLP-WIW` parameterized by $B$ is in **$\mathsf{W}[1]$**, which immediately implies `VB-AM-PLP` parameterized by $B$ is in $\mathsf{W}[1]$.

---

## Preliminary Fact: Bribery Update Semantics

Fix an instance with $m$ voters, $n$ issues, discretization level $k \in \mathbb{N}$ (step denominator $k+1$), probability matrix $P = (p_{i,j})$ with $p_{i,j} = \ell_0(i,j)/(k+1)$, and normalized cost matrix $C_P$ for agenda $\vec{Z} = 1^n$ (`arXiv:0906.4431v4`, lines 650–724, 881–889, 962–970).

Because sequential donations of $d_1 n$ and $d_2 n$ dollars to voter $i$ subtract $d_1$ and then $d_2$ from every remaining numeric entry of $c_{i,j}$ (turning an entry to `--` once it becomes $\le 0$), the result depends only on the total amount $(d_1 + d_2)n$. Hence any valid bribery strategy is specified without loss of generality by a single vector $(x_1, \dots, x_m) \in \mathbb{N}^m$ with $\sum_{i=1}^m x_i \le \lfloor B/n \rfloor$, where voter $i$ receives $x_i n$ dollars ($x_i$ dollars on every issue $j \in [n]$).

For each voter $i \in [m]$, issue $j \in [n]$, and amount $x \in \mathbb{N}$, let $p_{i,j}^{\mathrm{num}}(x) \in \{0, 1, \dots, k+1\}$ denote the updated numerator $T = \max\{\ell \in \{0, \dots, k+1\} \mid c_{i,j}[\ell] = \text{--} \text{ or } c_{i,j}[\ell] \le x\}$, so $p'_{i,j} = p_{i,j}^{\mathrm{num}}(x)/(k+1)$. Because $c_{i,j}[\ell] = \text{--}$ for $\ell < \ell_0(i,j)$ and $c_{i,j}[\ell] = 0 \iff \ell = \ell_0(i,j)$ (L722–723), we have $p_{i,j}^{\mathrm{num}}(0) = \ell_0(i,j)$ and the gain
$$\Delta_{i,j}(x) := p_{i,j}^{\mathrm{num}}(x) - p_{i,j}^{\mathrm{num}}(0)$$
satisfies $0 \le \Delta_{i,j}(x) \le k+1$ for all $i, j, x$, with $\Delta_{i,j}(0) = 0$.

---

## Section 1: $\mathsf{W}[1]$-Hardness of `VB-AM-PLP` (Parameterized by $B$)

We give a polynomial-time parameterized many-one reduction from **`Multicolored r-Clique`**, which is $\mathsf{W}[1]$-complete (Fellows, Hermelin, Rosamond, and Vialette, *TCS* **410**(1):53–61, 2009):
- **Input:** An integer $r \ge 1$ (parameter $r$) and a simple undirected graph $G = (V, E)$ whose vertex set is partitioned into $r$ disjoint color classes $V = V_1 \sqcup \dots \sqcup V_r$.
- **Question:** Does $G$ contain a clique of size $r$ with exactly one vertex from each color class $V_c$ ($1 \le c \le r$)?

### Construction

For each pair $1 \le c < c' \le r$, let $E_{c,c'} := \{\{u, w\} \in E : u \in V_c, w \in V_{c'}\}$ (edges inside a single $V_c$ are irrelevant and ignored). If $V_c = \emptyset$ for some $c$ or $E_{c,c'} = \emptyset$ for some $1 \le c < c' \le r$, output a fixed trivial NO-instance of `VB-AM-PLP` (with $B = 1$).

Otherwise, let $N := \max_{1 \le c \le r} |V_c| \ge 1$, and label the vertices of each color class $V_c$ injectively by integers $a(v) \in \{1, \dots, |V_c|\} \subseteq \{1, \dots, N\}$. Define:
- **Number of selection groups:** $r_0 := r + \binom{r}{2}$.
- **Issues ($n := r + 5\binom{r}{2}$):**
  - $r$ *color-selection issues* $s_c$ ($1 \le c \le r$);
  - $\binom{r}{2}$ *edge-selection issues* $s_{c,c'}$ ($1 \le c < c' \le r$);
  - $4\binom{r}{2}$ *incidence issues* $I_{c,c'}^+, I_{c,c'}^-, J_{c,c'}^+, J_{c,c'}^-$ ($1 \le c < c' \le r$).
- **Voters ($m := 2 + |V| + \sum_{1 \le c < c' \le r} |E_{c,c'}|$):**
  - Two unbribable anchor voters $v_0, v_1$;
  - One vertex voter $v$ for each $v \in V$;
  - One edge voter $e$ for each $e \in E_{c,c'}$ ($1 \le c < c' \le r$).
- **Discretization, threshold, and budget:**
  - $k := 4N - 1 \in \mathbb{N}$ (so $k + 1 = 4N$, step size $1/(4N)$);
  - $t := 1/2 = 2N/(4N) \in \mathbb{Q}_{[0,1[}$;
  - $B := r_0 \cdot n$ (so budget per issue is $b := \lfloor B/n \rfloor = r_0$).

Note that $B = \bigl(r + \binom{r}{2}\bigr)\bigl(r + 5\binom{r}{2}\bigr)$ depends **only** on $r$, and $k + 2 = 4N + 1$ is linear in $N \le |V|$, so the entire $(m \cdot n) \times (k + 2)$ table $C_P$ is constructed in time polynomial in $|V| + |E|$.

For every voter $i$ and issue $j$, we specify an initial step $\ell_0(i,j)$ and a target step $\ell^*(i,j)$ with $0 \le \ell_0(i,j) \le \ell^*(i,j) \le 4N$, and set $p_{i,j} := \ell_0(i,j)/(4N)$ and
$$c_{i,j}[\ell] := \begin{cases} \text{--} & \text{if } 0 \le \ell < \ell_0(i,j), \\ 0 & \text{if } \ell = \ell_0(i,j), \\ 1 & \text{if } \ell_0(i,j) < \ell \le \ell^*(i,j), \\ r_0 + 1 & \text{if } \ell^*(i,j) < \ell \le 4N. \end{cases}$$
(If $\ell^*(i,j) = \ell_0(i,j)$, no entry equals $1$; all $\ell > \ell_0(i,j)$ equal $r_0 + 1$.)

The step pairs $(\ell_0(i,j), \ell^*(i,j))$ are defined as follows:
1. **Anchor $v_0$:** $(0, 0)$ on every issue $j$.
2. **Anchor $v_1$:** $(2N + 1, 2N + 1)$ on every issue $j$. *(Since $N \ge 1$, $2N + 1 \le 3N < 4N$.)*
3. **Vertex voter $v \in V_c$ (with label $a = a(v) \in \{1, \dots, N\}$):** Start at $\ell_0(v, j) = 2N$ on every issue $j$, and set:
   - $\ell^*(v, s_c) = 4N$ *(gain $+2N$)*;
   - for each $c' > c$: $\ell^*(v, I_{c,c'}^+) = 2N + 2a$ *(gain $+2a$)* and $\ell^*(v, I_{c,c'}^-) = 2N + 2(N - a)$ *(gain $+2(N - a)$)*;
   - for each $c' < c$: $\ell^*(v, J_{c',c}^+) = 2N + 2a$ *(gain $+2a$)* and $\ell^*(v, J_{c',c}^-) = 2N + 2(N - a)$ *(gain $+2(N - a)$)*;
   - $\ell^*(v, j) = 2N$ *(gain $0$)* on all other issues $j$.
4. **Edge voter $e = \{u, w\} \in E_{c,c'}$ ($c < c'$, $u \in V_c$ with $a' = a(u)$, $w \in V_{c'}$ with $b' = a(w)$):** Start at $\ell_0(e, j) = 2N$ on every issue $j$, and set:
   - $\ell^*(e, s_{c,c'}) = 4N$ *(gain $+2N$)*;
   - $\ell^*(e, I_{c,c'}^+) = 2N + 2(N - a')$ *(gain $+2(N - a')$)* and $\ell^*(e, I_{c,c'}^-) = 2N + 2a'$ *(gain $+2a'$)*;
   - $\ell^*(e, J_{c,c'}^+) = 2N + 2(N - b')$ *(gain $+2(N - b')$)* and $\ell^*(e, J_{c,c'}^-) = 2N + 2b'$ *(gain $+2b'$)*;
   - $\ell^*(e, j) = 2N$ *(gain $0$)* on all other issues $j$.

Since $1 \le a, a', b' \le N$, every $\ell^*(i,j)$ satisfies $2N \le \ell^*(i,j) \le 4N$. Every row satisfies normalization ($\text{--}$ below $\ell_0$), unique zero ($c_{i,j}[\ell] = 0 \iff \ell = \ell_0$), and monotonicity ($0 < 1 < r_0 + 1$).

### Exact Bribery Effect and Threshold

For any bribery vector $(x_1, \dots, x_m) \in \mathbb{N}^m$ with $\sum_i x_i \le b = r_0$, we have $x_i \le r_0 < r_0 + 1$ for every voter $i$. Therefore, by the update rule:
- If $x_i = 0$, voter $i$'s step remains $\ell_0(i,j)$ on every issue $j$ (gain $0$).
- If $1 \le x_i \le r_0$, every entry with cost $1$ turns to `--` and every entry with cost $r_0 + 1$ remains $(r_0 + 1) - x_i \ge 1 > 0$, so voter $i$'s step moves to $\ell^*(i,j)$ on every issue $j$ (gain $g_{i,j} := \ell^*(i,j) - \ell_0(i,j)$).

Moreover, on every issue $j$, the initial numerator sum is:
$$S_{j,0} = 0 + (2N + 1) + (m - 2) \cdot 2N = 2mN - 2N + 1.$$
Since $t = 1/2 = 2N/(4N)$, issue $j$ passes ($\overline{p'_j} > 1/2$) if and only if:
$$S_{j,0} + \sum_{i : x_i \ge 1} g_{i,j} > m \cdot 2N \iff \sum_{i : x_i \ge 1} g_{i,j} \ge 2N.$$

### Correctness

**($\Rightarrow$) Multicolored $r$-clique implies YES-instance.**
Suppose $\{v_1, \dots, v_r\}$ is a multicolored $r$-clique with $v_c \in V_c$, and for each $1 \le c < c' \le r$ let $e_{c,c'} = \{v_c, v_{c'}\} \in E_{c,c'}$. Set $x_i = 1$ for the $r_0 = r + \binom{r}{2}$ voters $\{v_c : 1 \le c \le r\} \cup \{e_{c,c'} : 1 \le c < c' \le r\}$, and $x_i = 0$ for all other voters. Total cost is $r_0 n = B$.
- On each color-selection issue $s_c$: $g_{v_c, s_c} = 2N$, so total gain is $2N \ge 2N$.
- On each edge-selection issue $s_{c,c'}$: $g_{e_{c,c'}, s_{c,c'}} = 2N$, so total gain is $2N \ge 2N$.
- On each incidence issue for $1 \le c < c' \le r$, letting $a = a(v_c)$ and $b = a(v_{c'})$:
  - $I_{c,c'}^+$: gain is $g_{v_c, I_{c,c'}^+} + g_{e_{c,c'}, I_{c,c'}^+} = 2a + 2(N - a) = 2N \ge 2N$;
  - $I_{c,c'}^-$: gain is $g_{v_c, I_{c,c'}^-} + g_{e_{c,c'}, I_{c,c'}^-} = 2(N - a) + 2a = 2N \ge 2N$;
  - $J_{c,c'}^+$: gain is $g_{v_{c'}, J_{c,c'}^+} + g_{e_{c,c'}, J_{c,c'}^+} = 2b + 2(N - b) = 2N \ge 2N$;
  - $J_{c,c'}^-$: gain is $g_{v_{c'}, J_{c,c'}^-} + g_{e_{c,c'}, J_{c,c'}^-} = 2(N - b) + 2b = 2N \ge 2N$.
Hence every issue passes.

**($\Leftarrow$) YES-instance implies multicolored $r$-clique.**
Suppose $(x_1, \dots, x_m) \in \mathbb{N}^m$ satisfies $\sum_{i=1}^m x_i \le r_0$ and passes all $n$ issues. Let $S := \{i : x_i \ge 1\}$.
- For each color $c \in [r]$, the only voters with $g_{i, s_c} > 0$ are those in $V_c$ (each having $g_{v, s_c} = 2N$). Passing $s_c$ requires total gain $\ge 2N$, so $|S \cap V_c| \ge 1$.
- For each pair $1 \le c < c' \le r$, the only voters with $g_{i, s_{c,c'}} > 0$ are those in $E_{c,c'}$ (each having $g_{e, s_{c,c'}} = 2N$). Passing $s_{c,c'}$ requires $|S \cap E_{c,c'}| \ge 1$.
- The $r_0$ sets $\{V_c : 1 \le c \le r\} \cup \{E_{c,c'} : 1 \le c < c' \le r\}$ are pairwise disjoint, and $|S| \le \sum_{i \in S} x_i \le r_0$. By the pigeonhole principle:
  $$|S \cap V_c| = 1 \quad (\forall c), \qquad |S \cap E_{c,c'}| = 1 \quad (\forall c < c'), \qquad S \cap \{v_0, v_1\} = \emptyset,$$
  and $x_i = 1$ for all $i \in S$.
- Write $S \cap V_c = \{v_c\}$ and $S \cap E_{c,c'} = \{e_{c,c'}\}$ where $e_{c,c'} = \{u_{c,c'}, w_{c,c'}\}$ with $u_{c,c'} \in V_c$ and $w_{c,c'} \in V_{c'}$.
- For any $1 \le c < c' \le r$, let $a = a(v_c)$, $a' = a(u_{c,c'})$, $b = a(v_{c'})$, $b' = a(w_{c,c'})$.
  - On $I_{c,c'}^+$, the only voters in $S$ with positive gain are $v_c$ and $e_{c,c'}$, so passing $I_{c,c'}^+$ gives $2a + 2(N - a') \ge 2N$, i.e., $a \ge a'$.
  - On $I_{c,c'}^-$, passing gives $2(N - a) + 2a' \ge 2N$, i.e., $a' \ge a$.
  - Hence $a = a'$; by injectivity of $a(\cdot)$ on $V_c$, $v_c = u_{c,c'}$.
  - Symmetrically, $J_{c,c'}^+$ gives $2b + 2(N - b') \ge 2N$ ($b \ge b'$) and $J_{c,c'}^-$ gives $2(N - b) + 2b' \ge 2N$ ($b' \ge b$), so $b = b'$ and $v_{c'} = w_{c,c'}$.
- Thus $e_{c,c'} = \{v_c, v_{c'}\} \in E$ for all $1 \le c < c' \le r$, so $\{v_1, \dots, v_r\}$ is a multicolored $r$-clique in $G$. $\square$

*(Remark: Setting $w_j = 1$ for all $j \in [n]$ and $O = n$ preserves $B = r_0 n$ and immediately yields $\mathsf{W}[1]$-hardness of `VB-AM-PLP-WIW` parameterized by $B$.)*

---

## Section 2: $\mathsf{W}[1]$-Membership of `VB-AM-PLP-WIW` (Parameterized by $B$)

We give a parameterized many-one reduction ($\le_m^{\mathrm{fpt}}$) from `VB-AM-PLP-WIW` (parameterized by $B$) to **`p-WSat(3-CNF^-)`** (weighted satisfiability of anti-monotone $3$-CNF formulas):
- **Input:** A propositional formula $\varphi$ in CNF where every clause is a disjunction of at most $3$ **negative** literals ($\neg y_1$, $\neg y_1 \lor \neg y_2$, or $\neg y_1 \lor \neg y_2 \lor \neg y_3$), and an integer $K \ge 1$ (parameter $K$).
- **Question:** Does $\varphi$ have a satisfying truth assignment of Hamming weight **exactly** $K$?

Since every anti-monotone $3$-CNF formula is a weft-$1$, depth-$2$ Boolean circuit (one unbounded-fan-in top AND gate over OR gates of fan-in at most $3$ on negated inputs), `p-WSat(3-CNF^-)` belongs to $\mathsf{W}[1]$ (in fact, $\mathrm{p\text{-}WSat}(\Gamma_{1,d}^-)$ is $\mathsf{W}[1]$-complete for every fixed $d \ge 2$; Flum–Grohe, *Parameterized Complexity Theory*, 2006; Downey–Fellows, *Fundamentals of Parameterized Complexity*, 2013).

### Reduction

Let $I = (P, C_P, \vec{W}, O, B, t)$ be an instance of `VB-AM-PLP-WIW` with $m$ voters, $n$ issues, discretization level $k \in \mathbb{N}$ (step denominator $k + 1$), and $t = a_t/b_t \in \mathbb{Q}_{[0,1[}$ ($a_t \in \mathbb{N}$, $b_t \in \mathbb{N}_{>0}$). Note that because $C_P$ is given explicitly as an $(m \cdot n) \times (k + 2)$ table, $M := k + 2$ satisfies $M \le |I|$ (polynomial in the input size).

**Trivial boundary cases (handled in polynomial time, returning a fixed trivial YES- or NO-instance of `p-WSat(3-CNF^-)`):**
- If $n = 0$: return NO (total weight of passed issues is $0 < O$, since $O \in \mathbb{N}_{>0}$). *(For unweighted `VB-AM-PLP`, $n = 0$ returns YES.)*
- If $m = 0$: return NO (no voters).
- If $B < n$: then $\lfloor B/n \rfloor = 0$, so no voter can receive any nonzero multiple of $n$ dollars. Evaluate $\sum_{j : \overline{p_j} > t} w_j \ge O$ directly in polynomial time and return YES or NO accordingly.

Otherwise, $1 \le n \le B$, $m \ge 1$, and $b := \lfloor B/n \rfloor \in \{1, \dots, B\}$. Set
$$r := \min(b, m) \in \{1, \dots, B\}.$$
Because any valid bribery $(x_1, \dots, x_m) \in \mathbb{N}^m$ with $\sum_{i=1}^m x_i \le b$ gives positive donations $x_i \ge 1$ to at most $\min(b, m) = r$ voters (and unused slots can be padded with $r - |\{i : x_i > 0\}|$ distinct voters receiving $x = 0$, since $r \le m$), a valid bribery exists if and only if there exist:
1. $r$ pairwise distinct voters $i_1, \dots, i_r \in [m]$ and amounts $x_1, \dots, x_r \in \{0, \dots, b\}$ with $\sum_{s=1}^r x_s \le b$; and
2. a subset $J \subseteq [n]$ with $\sum_{j \in J} w_j \ge O$ such that for every $j \in J$,
   $$\sum_{s=1}^r \Delta_{i_s, j}(x_s) > T_j, \qquad \text{where } T_j := \left\lfloor \frac{m(k+1)a_t - b_t \sum_{i=1}^m p_{i,j}^{\mathrm{num}}(0)}{b_t} \right\rfloor \in \mathbb{Z}.$$

*(Exactness of $T_j$: for any integer $S$ and integers $u, v$ with $v > 0$, $S > u/v \iff vS > u \iff S \ge \lfloor u/v \rfloor + 1 \iff S > \lfloor u/v \rfloor$. Apply with $S = \sum_{s=1}^r \Delta_{i_s,j}(x_s)$, $u = m(k+1)a_t - b_t \sum_i p_{i,j}^{\mathrm{num}}(0)$, $v = b_t$.)*

Because $n \le B$, enumerate all $2^n \le 2^B$ subsets $J \subseteq [n]$ and let
$$\mathcal{J} := \left\{ J \subseteq [n] : \sum_{j \in J} w_j \ge O \text{ and } \forall j \in J,\; T_j < r(k+1) \right\}.$$
*(Notice $\emptyset \notin \mathcal{J}$ since $O > 0$, and no issue $j$ with $T_j \ge r(k+1)$ can ever pass since $\Delta_{i,j}(x) \le k+1$ implies $\sum_{s=1}^r \Delta_{i_s,j}(x_s) \le r(k+1)$.)*
- If $\mathcal{J} = \emptyset$, return a fixed trivial NO-instance.
- If there exists $J \in \mathcal{J}$ with $T_j < 0$ for all $j \in J$, then $J$ passes already with $x_i = 0$ for all $i$; return a fixed trivial YES-instance.

Otherwise, construct the `p-WSat(3-CNF^-)` instance $(\varphi, K)$ as follows.

**Base-$M$ partial-sum representation:** Recall $M = k + 2$. For every $s \in \{1, \dots, r\}$, every partial sum $\sum_{u=1}^s \Delta_{i_u, j}(x_u)$ satisfies
$$0 \le \sum_{u=1}^s \Delta_{i_u, j}(x_u) \le s(k+1) = s(M - 1) \le sM - 1,$$
so it has a unique base-$M$ representation $c \cdot M + q$ with $c \in \{0, \dots, s - 1\}$ and $q \in \{0, \dots, M - 1\}$.

**Variable blocks (pairwise disjoint):**
- For each $s \in [r]$: $V_s := \{ v_{s, i, x} : i \in [m],\; x \in \{0, \dots, b\} \}$.
- For each $s \in [r]$: $R_s := \{ r_{s, \sigma} : \sigma \in \{0, \dots, b\} \}$.
- For each $j \in [n]$ and $s \in [r]$: $U_{j, s} := \{ u_{j, s, c, q} : c \in \{0, \dots, s - 1\},\; q \in \{0, \dots, M - 1\} \}$.
- One subset block: $Z := \{ z_J : J \in \mathcal{J} \}$.

**Parameter:**
$$K := 2r + nr + 1 \le B^2 + 2B + 1,$$
which equals the exact number of variable blocks and depends **only** on $B$.

**Clauses (all purely anti-monotone of size $\le 3$):**
1. **Block mutex (2-clauses):** For every block $X$ among $\{V_s\}, \{R_s\}, \{U_{j,s}\}, \{Z\}$ and every pair of distinct variables $y, y' \in X$, add $(\neg y \lor \neg y')$.
2. **Voter distinctness (2-clauses):** For all $1 \le s < s' \le r$, all $i \in [m]$, and all $x, x' \in \{0, \dots, b\}$, add $(\neg v_{s, i, x} \lor \neg v_{s', i, x'})$.
3. **Running budget sum (2- and 3-clauses):**
   - For $s = 1$: for all $i \in [m]$ and $x, \sigma \in \{0, \dots, b\}$ with $\sigma \ne x$, add $(\neg v_{1, i, x} \lor \neg r_{1, \sigma})$.
   - For $s \in \{2, \dots, r\}$: for all $\sigma', x, \sigma \in \{0, \dots, b\}$ and $i \in [m]$ with $\sigma \ne \sigma' + x$, add $(\neg r_{s-1, \sigma'} \lor \neg v_{s, i, x} \lor \neg r_{s, \sigma})$.
   *(Note: if $\sigma' + x > b$, then $\sigma \ne \sigma' + x$ holds for all $\sigma \in \{0, \dots, b\}$, forbidding any assignment where the cumulative donation exceeds $b$.)*
4. **Running probability-gain sum (2- and 3-clauses):** For every $j \in [n]$:
   - For $s = 1$: for all $i \in [m]$, $x \in \{0, \dots, b\}$, and $q \in \{0, \dots, M - 1\}$ with $q \ne \Delta_{i,j}(x)$, add $(\neg v_{1, i, x} \lor \neg u_{j, 1, 0, q})$.
   - For $s \in \{2, \dots, r\}$: for all $c' \in \{0, \dots, s - 2\}$, $q' \in \{0, \dots, M - 1\}$, $i \in [m]$, $x \in \{0, \dots, b\}$, $c \in \{0, \dots, s - 1\}$, and $q \in \{0, \dots, M - 1\}$ with $cM + q \ne c'M + q' + \Delta_{i,j}(x)$, add $(\neg u_{j, s-1, c', q'} \lor \neg v_{s, i, x} \lor \neg u_{j, s, c, q})$.
5. **Objective threshold (2-clauses):** For every $J \in \mathcal{J}$, every $j \in J$, and every $(c, q) \in \{0, \dots, r - 1\} \times \{0, \dots, M - 1\}$ with $cM + q \le T_j$, add $(\neg z_J \lor \neg u_{j, r, c, q})$.

### Size, FPT Runtime, and Parameter Bound

- The parameter is $K = 2r + nr + 1 \le B^2 + 2B + 1$, a computable function of $B$ alone.
- Enumerating $\mathcal{J}$ takes time $O(2^B \cdot \mathrm{poly}(|I|))$.
- Computing $\Delta_{i,j}(x)$ for all $i \in [m]$, $j \in [n]$, $x \in \{0, \dots, b\}$ takes time $O(m n (b+1) M) \le O(B^2 |I|^2)$.
- Number of variables: $r m (b+1) + r(b+1) + n M \binom{r+1}{2} + |\mathcal{J}| = O(B^3 |I| + 2^B)$.
- Number of clauses (dominated by groups 1–5):
  - Group 1: $O\bigl(r m^2 b^2 + r b^2 + n r^3 M^2 + 2^{2B}\bigr)$;
  - Group 2: $O(r^2 m b^2)$;
  - Group 3: $O(r m b^3)$;
  - Group 4: $O(n r^3 M^2 m b)$;
  - Group 5: $O(2^B \cdot n r M)$.
- Total construction time is $f(B) \cdot \mathrm{poly}(|I|)$ (since $b, n, r \le B$ and $m, M \le |I|$). *(For unweighted `VB-AM-PLP`, $\mathcal{J} = \{[n]\}$ has size $1$, so the runtime is in fact purely $\mathrm{poly}(|I|, B)$.)*

### Correctness

**($\Rightarrow$) Valid bribery implies weight-$K$ satisfying assignment.**
Let $(x^*_1, \dots, x^*_m) \in \mathbb{N}^m$ satisfy $\sum_{i=1}^m x^*_i \le b$ and win a set $J^* \subseteq [n]$ of issues with $\sum_{j \in J^*} w_j \ge O$. Let $S_+ := \{i \in [m] : x^*_i > 0\}$. Since each $i \in S_+$ has $x^*_i \ge 1$, we have $|S_+| \le \sum_{i \in S_+} x^*_i \le b$ and $|S_+| \le m$, so $|S_+| \le r = \min(b, m)$. Pick any $r - |S_+|$ distinct voters from $[m] \setminus S_+$ and list $S_+$ together with them as pairwise distinct voters $i_1, \dots, i_r \in [m]$, setting $x_s := x^*_{i_s} \in \{0, \dots, b\}$. Since every $j \in J^*$ passes, $T_j < \sum_{s=1}^r \Delta_{i_s, j}(x_s) \le r(k+1)$, so $J^* \in \mathcal{J}$.

Set to TRUE exactly one variable per block:
- $v_{s, i_s, x_s} \in V_s$ for each $s \in [r]$;
- $r_{s, \sigma_s} \in R_s$ where $\sigma_s := \sum_{u=1}^s x_u \in \{0, \dots, b\}$;
- $u_{j, s, c_{j,s}, q_{j,s}} \in U_{j,s}$ where $c_{j,s} M + q_{j,s} = \sum_{u=1}^s \Delta_{i_u, j}(x_u)$ (with $c_{j,s} \in \{0, \dots, s-1\}$, $q_{j,s} \in \{0, \dots, M-1\}$);
- $z_{J^*} \in Z$.

This assignment has Hamming weight exactly $K = 2r + nr + 1$. Group 1 is satisfied because exactly one variable is true per block; Group 2 because $i_1, \dots, i_r$ are pairwise distinct; Group 3 because $\sigma_1 = x_1$ and $\sigma_s = \sigma_{s-1} + x_s$; Group 4 because $c_{j,1} M + q_{j,1} = \Delta_{i_1, j}(x_1)$ and $c_{j,s} M + q_{j,s} = c_{j,s-1} M + q_{j,s-1} + \Delta_{i_s, j}(x_s)$; Group 5 because for every $j \in J^*$, $c_{j,r} M + q_{j,r} = \sum_{s=1}^r \Delta_{i_s, j}(x_s) > T_j$.

**($\Leftarrow$) Weight-$K$ satisfying assignment implies valid bribery.**
Let $\alpha$ be a satisfying assignment of $\varphi$ of Hamming weight exactly $K$. Group 1 forbids setting two variables in the same block to TRUE. Since there are exactly $K$ pairwise disjoint blocks, by the pigeonhole principle $\alpha$ sets **exactly one** variable to TRUE in every block:
- $v_{s, i_s, x_s} \in V_s$ ($s \in [r]$),
- $r_{s, \sigma_s} \in R_s$ ($s \in [r]$),
- $u_{j, s, c_{j,s}, q_{j,s}} \in U_{j,s}$ ($j \in [n], s \in [r]$),
- $z_J \in Z$.

By Group 2, $i_1, \dots, i_r$ are pairwise distinct voters. By Group 3 and induction on $s = 1, \dots, r$, $\sigma_s = \sum_{u=1}^s x_u \in \{0, \dots, b\}$, so setting $x^*_{i_s} := x_s$ and $x^*_i := 0$ for $i \notin \{i_1, \dots, i_r\}$ yields a valid bribery with total cost $n \sum_{i=1}^m x^*_i = n \sigma_r \le n b \le B$. By Group 4 and induction on $s = 1, \dots, r$, for every $j \in [n]$ we have
$$c_{j,s} M + q_{j,s} = \sum_{u=1}^s \Delta_{i_u, j}(x_u) = \sum_{i=1}^m \Delta_{i, j}(x^*_i) \quad (\text{at } s = r).$$
(Note that voters $i \notin \{i_1, \dots, i_r\}$ receive $x^*_i = 0$ and contribute $\Delta_{i,j}(0) = 0$.) Finally, by Group 5, for every $j \in J$ we have $c_{j,r} M + q_{j,r} > T_j$, so issue $j$ passes under average majority. Since $J \in \mathcal{J}$, $\sum_{j \in J} w_j \ge O$. Hence $I$ is a YES-instance of `VB-AM-PLP-WIW`. $\square$
