# Proof — Universal Upper Bound $\tilde{r}(S_n, H) \le n \cdot e(H)$ for On-Line Ramsey Numbers of Stars vs. Arbitrary Graphs (`grytczuk-dmtcs427-online-ramsey-stars`)

**Target:** J. A. Grytczuk, H. A. Kierstead, and P. Prałat, *On-line Ramsey Numbers for Paths and Stars*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* **10:3** (2008), pp. 63–74 (`doi:10.46298/dmtcs.427`, `hal:hal-00972333`), Section 4, p. 72 (VoR PDF SHA-256 `f994c29f844c83c63650ee4fe04d29547c96b3cdc1bcea24f0488fb6488f11e0`).

**Verbatim Open Question (Section 4, p. 72):**
> *"The above results suggest that perhaps $\tilde{r}(S_n, H) \le n \cdot e(H)$ for every graph $H$."*

*(Notation from Abstract p. 63, §1 pp. 63–64, §4 pp. 69–72: $S_n = K_{1, n}$ is the star with $n$ edges; $e(H)$ is the number of edges of a finite simple graph $H$. The on-line Ramsey game is played on a large set of initially isolated vertices — e.g., $K_{\mathbb{N}}$ — between Builder and Painter: in each round, Builder joins two nonadjacent distinct vertices by an edge, and Painter immediately colors that edge red or blue. Builder wins upon creating a red copy of $S_n$ or a blue copy of $H$; $\tilde{r}(S_n, H)$ is the minimum number of rounds in which Builder guarantees a win against every strategy of Painter.)*

**Answer:** **YES** — unconditionally, for **every** finite simple graph $H$ and **every** integer $n \ge 1$ (and trivially for $n = 0$ with $S_0 = K_1$, assuming at least one board vertex, e.g., on $K_{\mathbb{N}}$).

---

## Main Theorem

**Theorem 1.** *For every integer $n \ge 1$ and every finite simple graph $H = (V, E)$ with $h := |V|$ vertices and $e(H) := |E|$ edges,*
$$\tilde{r}(S_n, H) \le n \cdot e(H).$$
*Moreover, Builder's winning strategy uses at most $h + (h - 1)(n - 1)$ vertices (for $h \ge 1$) and, when it terminates with a blue copy of $H$, yields an **induced** blue copy of $H$ (no non-edges of $H$ are drawn among its vertices).*

*(Sharpness remark: the bound $n \cdot e(H)$ is exact for $n = 1$ and every graph $H$, since Painter may color the first $e(H) - 1$ edges blue; and it is exact for every $n \ge 1$ and $H = K_2$, since Painter may color the first $n - 1$ edges red.)*

---

## Proof

If $e(H) = 0$ (including $h = 0$), Builder presents $0$ edges and immediately holds $h$ isolated vertices forming a blue copy of $H$, so $\tilde{r}(S_n, H) = 0 = n \cdot e(H)$. Assume henceforth that $h \ge 1$, $e(H) \ge 1$, and $n \ge 1$.

### Step 1: Maximum Cardinality Search (MCS) Ordering

Construct an ordering $v_1, v_2, \dots, v_h$ of $V(H)$ greedily as follows:
- Choose $v_1 \in V(H)$ arbitrarily.
- For each $i = 1, 2, \dots, h - 1$, for every unplaced vertex $v \in V(H) \setminus \{v_1, \dots, v_i\}$, write
  $$d_i(v) := \bigl|N_H(v) \cap \{v_1, \dots, v_i\}\bigr|$$
  for the number of neighbors of $v$ among $\{v_1, \dots, v_i\}$, and choose $v_{i+1} \in V(H) \setminus \{v_1, \dots, v_i\}$ maximizing $d_i(v)$ (breaking ties arbitrarily).

Set $D_1 := 0$ and $D_j := d_{j-1}(v_j)$ for each $j \in \{2, \dots, h\}$. Every edge $v_a v_b \in E(H)$ with $1 \le a < b \le h$ belongs to the backward neighborhood $N_H(v_b) \cap \{v_1, \dots, v_{b-1}\}$ of its larger endpoint $v_b$ and to no other, so
$$\sum_{i=1}^{h-1} D_{i+1} = \sum_{j=2}^{h} D_j = e(H). \tag{1}$$

### Lemma 1 (MCS Prefix-Rank Bound)

*For any $i \in \{1, \dots, h - 1\}$ with $D_{i+1} \ge 1$, let $1 \le a_1 < a_2 < \dots < a_{D_{i+1}} \le i$ be the indices of $N_H(v_{i+1}) \cap \{v_1, \dots, v_i\}$ listed in increasing order. Then for every $r \in \{1, \dots, D_{i+1}\}$, setting $k := a_r$, we have*
$$r \le D_{k+1}.$$

**Proof.** Since $1 \le a_1 < \dots < a_r = k$, the $r$ distinct vertices $v_{a_1}, \dots, v_{a_r}$ all belong to $N_H(v_{i+1}) \cap \{v_1, \dots, v_k\}$, so $r \le d_k(v_{i+1})$. Moreover, $k = a_r \le i$ implies $k + 1 \le i + 1 \le h$ and $v_{i+1} \in V(H) \setminus \{v_1, \dots, v_k\}$. By the MCS choice of $v_{k+1}$ as a maximizer of $d_k(\cdot)$ over $V(H) \setminus \{v_1, \dots, v_k\}$, we have
$$r \le d_k(v_{i+1}) \le d_k(v_{k+1}) = D_{k+1}. \qquad \blacksquare$$

*(Note: in particular, for every $k \in \{1, \dots, h - 1\}$, writing $a_1^{(i)} < \dots < a_{D_{i+1}}^{(i)}$ for the sorted backward-neighbor indices of $v_{i+1}$ and letting $f_k := \max(\{0\} \cup \{r : \exists\, i \ge k \text{ with } a_r^{(i)} = k\})$, Lemma 1 gives $f_k \le D_{k+1}$, and hence $\sum_{k=1}^{h-1} f_k \le e(H)$ by $(1)$.)*

### Step 2: Builder's Strategy

Builder plays on any vertex set of size at least $h + (h - 1)(n - 1)$ (in particular, on $K_{\mathbb{N}}$), maintaining a red-degree counter $\mathrm{red}(x)$ for each chosen vertex $x$ (initially $0$).

- Pick an arbitrary isolated vertex $x_1$. (Phase $0$ is complete; $0$ edges have been presented.)
- For phases $i = 1, 2, \dots, h - 1$ in order:
  - If $D_{i+1} = 0$, pick a fresh isolated vertex $x_{i+1}$ (never previously touched) and advance to phase $i + 1$.
  - Otherwise, let $1 \le a_1 < a_2 < \dots < a_{D_{i+1}} \le i$ be the sorted indices of $N_H(v_{i+1}) \cap \{v_1, \dots, v_i\}$. Repeat the following **attempt**:
    1. Pick a fresh isolated vertex $w$ (not equal to any previously chosen or discarded vertex).
    2. For $r = 1, 2, \dots, D_{i+1}$ in order, present the edge $w x_{a_r}$ to Painter:
       - If Painter colors $w x_{a_r}$ **red**, increment $\mathrm{red}(x_{a_r})$ by $1$.
         - If $\mathrm{red}(x_{a_r}) = n$, **halt immediately** (Builder wins with a red copy of $S_n$ centered at $x_{a_r}$).
         - Otherwise, **abort this attempt** (discard $w$) and start a new attempt with a new fresh vertex $w$.
    3. If all $D_{i+1}$ edges $w x_{a_1}, \dots, w x_{a_{D_{i+1}}}$ are colored **blue**, set $x_{i+1} := w$ and advance to phase $i + 1$.

*(When $i = h - 1$ finishes without halting, Builder declares a win with a blue copy of $H$ on $\{x_1, \dots, x_h\}$.)*

### Step 3: Correctness, Termination, and Vertex Bound

1. **Legality of moves:** By construction, every $x_{j+1}$ is chosen as a fresh isolated vertex, so the already-chosen vertices $x_1, \dots, x_i$ are pairwise distinct. In every attempt of phase $i$, $w$ is a fresh isolated vertex disjoint from all previously touched vertices, and $a_1, \dots, a_{D_{i+1}} \in \{1, \dots, i\}$ are pairwise distinct. Hence every presented edge joins two distinct currently nonadjacent vertices (no loops, no repeated edges).
2. **Termination and vertex count:** Every failed attempt increments $\mathrm{red}(x_k)$ by $1$ for some $k \in \{1, \dots, h - 1\}$, and the game halts as soon as any counter hits $n$. Thus there are at most $(h - 1)(n - 1)$ non-halting failed attempts in total, plus at most $1$ halting attempt. In particular, the strategy always terminates:
   - If it finishes all phases without halting, the total number of vertices touched is at most $h + (h - 1)(n - 1)$ (the $h$ vertices $x_1, \dots, x_h$ and at most $(h - 1)(n - 1)$ discarded vertices).
   - If it halts during phase $i^* \in \{1, \dots, h - 1\}$, only $x_1, \dots, x_{i^*}$ have been chosen, at most $i^*(n - 1) \le (h - 1)(n - 1)$ vertices have been discarded, and $1$ vertex $w$ is used in the halting attempt, giving at most $i^* + (h - 1)(n - 1) + 1 \le h + (h - 1)(n - 1)$ vertices in total.
3. **Win guarantee:**
   - If the strategy halts when $\mathrm{red}(x_k)$ reaches $n$, the $n$ red edges incident to $x_k$ were presented in $n$ distinct attempts using $n$ pairwise distinct vertices $w$, so they form a red copy of $S_n = K_{1, n}$.
   - If the strategy completes all phases $i = 1, \dots, h - 1$, then $x_1, \dots, x_h$ are pairwise distinct, and for every edge $v_a v_b \in E(H)$ with $1 \le a < b \le h$, the edge $x_a x_b$ was presented during the successful attempt of phase $b - 1$ and colored blue. Moreover, no edge $x_a x_b$ with $v_a v_b \notin E(H)$ is ever presented. Thus $\{x_1, \dots, x_h\}$ induces a blue copy of $H$.

### Step 4: Round (Edge) Bound $\le n \cdot e(H)$

Partition all edges presented during the game into:
- the edges of **successful attempts** (each completed phase $i$ has one successful attempt presenting exactly $D_{i+1}$ edges);
- the edges of **non-halting failed attempts**, denoting the set of such attempts by $\mathcal{F}$; and
- the edges of the **halting failed attempt** $A^*$ (if the game halts with a red $S_n$; otherwise no such attempt exists).

Any failed attempt $A$ occurring in phase $i$ that stops at step $r \in \{1, \dots, D_{i+1}\}$ with a red edge $w x_k$ ($k = a_r$) presents exactly $r$ edges (namely $r - 1$ blue edges and $1$ red edge). By Lemma 1, $|A| = r \le D_{k+1}$ (in fact $|A| \le f_k \le D_{k+1}$).

For each $k \in \{1, \dots, h - 1\}$, at most $n - 1$ attempts in $\mathcal{F}$ end with a red edge at $x_k$ (otherwise $x_k$ would have reached red degree $n$ and halted the game earlier). Summing over $k$ and applying $(1)$ gives
$$\sum_{A \in \mathcal{F}} |A| \le \sum_{k=1}^{h-1} (n - 1) f_k \le \sum_{k=1}^{h-1} (n - 1) D_{k+1} = (n - 1) e(H). \tag{2}$$

Now consider the two termination outcomes:
- **Case 1 (Blue $H$ win):** No halting attempt occurs, and all phases $i = 1, \dots, h - 1$ complete. By $(1)$ and $(2)$, the total number of edges presented is
  $$\sum_{A \in \mathcal{F}} |A| + \sum_{i=1}^{h-1} D_{i+1} \le (n - 1) e(H) + e(H) = n \cdot e(H).$$
- **Case 2 (Red $S_n$ win during phase $i^* \in \{1, \dots, h - 1\}$):** The completed phases are precisely $i = 1, \dots, i^* - 1$, contributing $\sum_{i=1}^{i^* - 1} D_{i+1} \le e(H) - D_{i^* + 1}$ edges by $(1)$ (since $D_j \ge 0$ for all $j$). The halting attempt $A^*$ occurs in phase $i^*$ and stops at some $r^* \in \{1, \dots, D_{i^* + 1}\}$, so $|A^*| = r^* \le D_{i^* + 1}$. By $(2)$, the total number of edges presented is
  $$\sum_{A \in \mathcal{F}} |A| + \sum_{i=1}^{i^* - 1} D_{i+1} + |A^*| \le (n - 1) e(H) + \bigl(e(H) - D_{i^* + 1}\bigr) + D_{i^* + 1} = n \cdot e(H).$$

In both cases, Builder guarantees a win in at most $n \cdot e(H)$ rounds. Hence $\tilde{r}(S_n, H) \le n \cdot e(H)$. $\blacksquare$

*(Remarks: (i) For $n = 0$ with $S_0 = K_1$, $\tilde{r}(S_0, H) = 0 \le 0$ trivially (assuming at least one board vertex). (ii) Note that the sharper bound $(n - 1)\sum_{k=1}^{h-1} f_k + e(H) \le n \cdot e(H)$ follows directly from $(2)$ in both cases; for instance, on any tree $T$ with $e(T) \ge 2$ and $l$ leaves, starting MCS at an internal vertex yields $f_k = 1$ on the $h - l$ internal vertices and $f_k = 0$ on the $l - 1$ leaves in $\{v_1, \dots, v_{h-1}\}$ (with the final vertex $v_h$ also a leaf, not appearing in the sum), recovering Proposition 4.3's bound $e(T)n - (l - 1)(n - 1)$, while on $K_k$ it recovers Proposition 4.5's bound $\binom{k}{2}n$, and on the Petersen graph $P_{10}$ it gives $15n$ vs. Proposition 4.2's $18n - 3$.)*

---

## Scope, Exact Assumptions, and Verification

- **Scope:** Settles the primary open question of Grytczuk–Kierstead–Prałat (*DMTCS* **10:3**, 2008, §4, p. 72): proves $\tilde{r}(S_n, H) \le n \cdot e(H)$ unconditionally for every finite simple graph $H$ and every integer $n \ge 1$ (and trivially $n = 0$).
- **Non-claims:** The two secondary Section 5 questions (pp. 72–73, concerning $\lim_{n \to \infty} \hat{r}(n)/\tilde{r}(n) = \infty$ for bounded-degree graphs and for cliques) are outside the scope of this proof and are not claimed resolved. This is a written proof backed by bounded exact computation, not formalized in Lean 4 or externally peer reviewed.
- **Verification:** [verify.py](verify.py) (strict pure-integer, zero-float, zero-div/mod/pow/bitwise/shift AST-audited, `imports == {'ast'}`) verifies:
  1. **Lemma 1 & exact MCS identities** ($\sum_{j=2}^h D_j = e(H)$, $r \le D_{k+1}$ for every backward neighbor pair, $\sum_{k=1}^{h-1} f_k \le e(H)$) on **all $1{,}024$ labeled simple graphs on $5$ vertices** plus **$26$ named structured graphs** up to $16$ vertices (`empty0`, `empty4`, plus $24$ nonempty graphs: $K_2$, $P_3$, $P_4$, $C_3$, $C_4$, $C_5$, $K_4 - e$, $K_4$, $K_5$, $K_5 - e$, $K_6$, $K_6 - M$, $K_{2,3}$, $K_{3,3}$, $K_{4,4}$, bowtie, $K_4 + \text{pendant}$, disconnected $K_3 \sqcup K_2 \sqcup K_1$, prism $K_3 \square K_2$, wheel $W_5$, Petersen $P_{10}$, $Q_3$, $Q_4$, and $1$-subdivision of $K_4$);
  2. **Exact exhaustive adversarial game-tree DFS** (`exact_dfs_verify`): evaluates the abstract memoized `(i, r, rdeg) \mapsto (\text{max edges}, \text{max vertices})` recurrence over **every** possible Painter response to Builder's MCS strategy, verifying the exact edge bound $\le n \cdot e(H)$, sharper bound $\le (n-1)\sum f_k + e(H)$, and exact vertex bound $\le h + (h-1)(n-1)$ for $12$ named graphs ($n = 1, 2, 3$ for $K_2, P_3, P_4, C_3, C_4, C_5, K_4 - e, K_4, K_{2,3}, \text{bowtie}, K_4 + \text{pendant}, K_3 \sqcup K_2 \sqcup K_1$; $36$ runs); explicit edge-set legality and win-certificate checks are performed in item 3; and
  3. **Deterministic adversarial Painter simulations** (`simulate_painter`): runs $6$ modes (`always_red`, `always_blue`, `alternate`, `red_on_max_back`, `red_on_min_back`, `red_last_two`) on $14$ named graphs (`empty0`, `empty4`, `petersen`, `Q3`, `Q4`, `K5`, `K5-e`, `K6`, `K6-M`, `K33`, `K44`, `prism`, `W5`, `subdiv_K4`) for $n = 1..5$ ($420$ runs), explicitly checking move legality (zero repeated edges, zero self-loops), the exact red $S_n$ or induced blue $H$ win certificate, the vertex cap, and both edge bounds (for $e(H) \ge 1$; `empty0`/`empty4` return `(0, h)` immediately).
