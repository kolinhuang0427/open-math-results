# Proof: `QUEENS` Is Fixed-Parameter Tractable (with a Quadratic Generalized Kernel into `Linear 4-Set Packing`)

**Target:** Open question of Barnaby Martin, *"On the Complexity of a Derivative Chess Problem,"* `arXiv:cs/0701049v2` (`v1`: 2007-01-08, age **20.0y** [`19.97y`]; `v2`: 2007-03-26 [`19.76y`]), `QueensProblem2.tex:L181`:

> *"That the problem `QUEENS` becomes polynomial-time tractable for a prior fixed tariff $m$ is straightforward; whether the problem is fixed-parameter tractable in the tariff $m$ is an interesting open question."*

---

## Problem Definition (from `cs/0701049v2`, `QueensProblem2.tex:L37`)

An instance of `QUEENS` consists of a $k \times k'$ board $\mathscr{G}$ whose squares are colored black or white, and an integer tariff $m$. Black squares act as walls through which a queen cannot move or attack; a queen may only occupy or threaten white squares. A placement of $m$ queens is *legitimate* if all $m$ queens sit on distinct white squares and no queen can attack any other (horizontally, vertically, or diagonally along an unobstructed sequence of white squares). The instance is a YES-instance iff a legitimate placement of $m$ queens exists.

Let $W$ denote the set of white squares of $\mathscr{G}$, with $|W| \le kk'$.

---

## Theorem

`QUEENS` parameterized by the tariff $m \in \mathbb{Z}_{\ge 0}$ (on a $k \times k'$ board with $k, k' \ge 1$; negative tariffs $m < 0$, empty boards $k = 0$ or $k' = 0$ with $m \ge 1$, and instances with $m > |W|$ are immediately rejected, while $m = 0$ is trivially accepted with $\emptyset$) admits:
1. A **linear-time quadratic generalized kernel (bikernel / polynomial compression)** into `Linear 4-Set Packing` (equivalently, into `QUEENS` with unusable transparent squares encoded as its segment hypergraph) of at most $(m - 1)(16m - 15) < 16m^2$ sets (usable white squares) and at most $4(m - 1)(16m - 15) < 64m^2$ active universe elements—encoding size $O(m^2 \log m)$ bits—for $2 \le m \le |W|$, computed in deterministic time $O(kk')$ (or returns a valid placement of $m$ queens directly). *(This is **not** a quadratic self-kernel back into a plain $k_1 \times k'_1$ black/white `QUEENS` board: pruned white squares are marked unusable without becoming black walls.)*
2. A **100% self-contained deterministic FPT algorithm** running in time
   $$O(kk') + O\!\left(m^2 \prod_{j=1}^{m}(16j - 15)\right) = O(kk') + 2^{O(m \log m)}$$
   (or $O(kk' + \log(|m| + 2)) + 2^{O(m \log m)}$ if $m$ is encoded in binary and $|m| > kk'$), which also produces a legitimate placement of $m$ queens whenever one exists.

In particular, **`QUEENS` is fixed-parameter tractable (`FPT`) in the tariff $m$** (answering Martin's open question affirmatively).

*(Remarks: (a) By applying standard deterministic color-coding for 4-Set Packing—Alon, Yuster, and Zwick, J. ACM 42(4):844–856, 1995; Naor, Schulman, and Srinivasan, FOCS 1995—to the compressed $O(m^2)$-size linear 4-uniform hypergraph, the total running time further drops to $O(kk') + 2^{O(m)}$; the proof below requires no external machinery. (b) Martin's bounded-range variants at `QueensProblem2.tex:L173`—`KINGS` (range $1$, max degree $\le 8$) and $2$-range queens (max degree $\le 16$)—are also trivially FPT in $O(9^m \cdot kk')$ and $O(17^m \cdot kk')$ time via standard bounded-degree independent-set branching: for $k, k' \ge 1$ and $m \le |W|$, pick any remaining vertex $v$ and branch on placing one vertex from $N[v]$.)*

---

## Proof

### Step 1: Exact Equivalence to Linear 4-Set Packing

Partition $W$ into maximal contiguous runs of white squares (terminated by black walls or the boundary of $\mathscr{G}$) along each of the four queen-attack line families:
- $\mathcal{U}_0$: horizontal segments (constant row $r$),
- $\mathcal{U}_1$: vertical segments (constant column $c$),
- $\mathcal{U}_2$: slope-$-1$ diagonal segments (constant $r - c$),
- $\mathcal{U}_3$: slope-$+1$ diagonal segments (constant $r + c$).

Let $\mathcal{U} = \mathcal{U}_0 \sqcup \mathcal{U}_1 \sqcup \mathcal{U}_2 \sqcup \mathcal{U}_3$ (disjoint union; clearly $|\mathcal{U}| \le 4|W| \le 4kk'$). For each white square $w \in W$, define the $4$-element set
$$S(w) = \{s_0(w), s_1(w), s_2(w), s_3(w)\} \subseteq \mathcal{U},$$
where $s_d(w) \in \mathcal{U}_d$ is the unique maximal white segment of family $d$ containing $w$. Let $\mathcal{F} = \{S(w) : w \in W\}$. All segment IDs and sets $S(w)$ are constructed in deterministic time $O(kk')$ by scanning $W$ once in each of the four directions.

**Lemma 1 (Exact equivalence and linearity).**
1. Two distinct white squares $w_1, w_2 \in W$ can mutually attack each other on $\mathscr{G}$ if and only if $S(w_1) \cap S(w_2) \neq \emptyset$.
2. For all distinct $w_1, w_2 \in W$, $|S(w_1) \cap S(w_2)| \le 1$ (so $\mathcal{F}$ is a *linear* $4$-uniform hypergraph, and in particular $S(w_1) \neq S(w_2)$).

*Proof.* (1) A queen at $w_1$ attacks $w_2$ iff $w_1$ and $w_2$ lie on a common line of one of the four families $d \in \{0,1,2,3\}$ with every strictly intermediate lattice square belonging to $W$. That holds iff $w_1$ and $w_2$ belong to the same maximal contiguous white run in family $d$, i.e., $s_d(w_1) = s_d(w_2)$, which is equivalent to $S(w_1) \cap S(w_2) \neq \emptyset$ (since $\mathcal{U}_0,\dots,\mathcal{U}_3$ are pairwise disjoint).

(2) Any two distinct lines from the four families (constant $r$, constant $c$, constant $r-c$, constant $r+c$) intersect in at most one point of $\mathbb{Z}^2$. Therefore $w_1 \neq w_2$ can share at most one segment ID. $\square$

Consequently, a legitimate placement of $m$ queens on $\mathscr{G}$ corresponds bijectively to a collection of $m$ pairwise disjoint sets in $\mathcal{F}$ (an $m$-*packing*).

---

### Step 2: Linear-Time Quadratic Generalized Kernel / Compression (Degree Pruning)

Handle trivial cases first: if $m < 0$, reject; if $m = 0$, accept ($\emptyset$); if $m > |W|$, reject; if $m = 1$, accept iff $W \neq \emptyset$ (all in $O(kk')$ time for $k, k' \ge 1$, plus $O(\log(|m| + 2))$ if $m$ is in binary with $|m| > kk'$). Assume henceforth that $2 \le m \le |W| \le kk'$ (so $4m - 4$ fits in a standard word-RAM word).

We perform a single-pass pruning rule on $\mathcal{F}$ (marking pruned white squares as *unusable* for placement, **without** turning them into black walls—so the universe $\mathcal{U}$ and all sets $S(w')$ of surviving squares remain unchanged):

- Maintain $\deg(x)$ for each $x \in \mathcal{U}$ (initially $0$) and a pruned family $\mathcal{F}'$ (initially $\emptyset$).
- Scan each $S \in \mathcal{F}$ once: if $\deg(x) \le 4m - 4$ for all $x \in S$, insert $S$ into $\mathcal{F}'$ and increment $\deg(x)$ for each $x \in S$; otherwise discard $S$.

**Lemma 2 (Soundness of degree pruning).** *$\mathcal{F}$ contains an $m$-packing if and only if $\mathcal{F}'$ contains an $m$-packing.*

*Proof.* Every set $A \in \mathcal{F} \setminus \mathcal{F}'$ was discarded because some element $x \in A$ already belonged to $4m - 3$ previously kept sets, all of which remain permanently in $\mathcal{F}'$. Thus, deleting the discarded sets from $\mathcal{F}$ one by one in **any** order, the current family $\mathcal{H}$ always satisfies $\mathcal{F}' \subseteq \mathcal{H} \setminus \{A\}$, so $\deg_{\mathcal{H} \setminus \{A\}}(x) \ge \deg_{\mathcal{F}'}(x) = 4m - 3$. It therefore suffices to show that deleting a single set $A$ from $\mathcal{H}$ when some $x \in A$ lies in at least $4m - 3$ sets of $\mathcal{H} \setminus \{A\}$ preserves the existence of an $m$-packing.

Let $\mathcal{M} \subseteq \mathcal{H}$ be an $m$-packing. If $A \notin \mathcal{M}$, then $\mathcal{M} \subseteq \mathcal{H} \setminus \{A\}$. If $A \in \mathcal{M}$, let $\mathcal{M}' = \mathcal{M} \setminus \{A\}$. Since $|\mathcal{M}'| = m - 1$ and every set in $\mathcal{M}'$ has size $4$, we have $|\bigcup \mathcal{M}'| \le 4(m - 1)$; moreover, $x \notin \bigcup \mathcal{M}'$ because $x \in A$ and $\mathcal{M}$ is pairwise disjoint. Let $\mathcal{B} = \{B \in \mathcal{H} \setminus \{A\} : x \in B\}$, so $|\mathcal{B}| \ge 4m - 3 = 4(m - 1) + 1$. By Lemma 1(2) (linearity), the sets $\{B \setminus \{x\} : B \in \mathcal{B}\}$ are **pairwise disjoint**! By the pigeonhole principle, since $|\mathcal{B}| > |\bigcup \mathcal{M}'|$, there exists $B^* \in \mathcal{B}$ with $(B^* \setminus \{x\}) \cap \bigcup \mathcal{M}' = \emptyset$. Combined with $x \notin \bigcup \mathcal{M}'$, we get $B^* \cap \bigcup \mathcal{M}' = \emptyset$, so $\mathcal{M}' \cup \{B^*\}$ is an $m$-packing in $\mathcal{H} \setminus \{A\}$.

(Note: if the scan discards $A$ because $\deg(x) = 4m - 3$ among previously *kept* sets, then at the moment $A$ is discarded those $4m - 3$ kept sets are ALL permanently retained in $\mathcal{F}'$, so $\deg_{\mathcal{H} \setminus \{A\}}(x) \ge 4m - 3$ holds throughout!)

The converse ($\mathcal{F}' \subseteq \mathcal{F}$) is immediate. $\square$

Next, construct a maximal pairwise-disjoint subfamily $\mathcal{P} \subseteq \mathcal{F}'$ greedily in one pass over $\mathcal{F}'$ (maintaining a boolean array `used[x]` for $x \in \mathcal{U}$):
- If $|\mathcal{P}| \ge m$: **accept** and return the first $m$ sets of $\mathcal{P}$ (a valid placement of $m$ queens).
- If $|\mathcal{P}| \le m - 1$: every set $S \in \mathcal{F}'$ must intersect $\bigcup \mathcal{P}$ (by maximality of $\mathcal{P}$). Since each element $x \in \bigcup \mathcal{P}$ belongs to at most $4m - 3$ sets in $\mathcal{F}'$, and each $P \in \mathcal{P}$ itself accounts for all $4$ of its own incidences (leaving at most $4m - 4$ *other* sets per element of $P$), we obtain:
  $$|\mathcal{F}'| \le |\mathcal{P}| + \sum_{x \in \bigcup \mathcal{P}} \bigl(\deg_{\mathcal{F}'}(x) - 1\bigr) \le (m - 1) + 4(m - 1)(4m - 4) = (m - 1)(16m - 15) < 16m^2.$$
  Dropping the grid and restricting $\mathcal{U}$ to the active universe $\mathcal{U}' := \bigcup \mathcal{F}'$ gives an equivalent instance $(\mathcal{U}', \mathcal{F}', m)$ of `Linear 4-Set Packing` with $|\mathcal{F}'| < 16m^2$ sets and $|\mathcal{U}'| \le 4|\mathcal{F}'| < 64m^2$ elements (encoding size $O(m^2 \log m)$ bits)—a quadratic generalized kernel (bikernel / polynomial compression), not a self-kernel back into a plain black/white `QUEENS` board.

*(Every $S \in \mathcal{F}' \setminus \mathcal{P}$ contributes at least $1$ to $\sum_{x \in \bigcup \mathcal{P}} (\deg_{\mathcal{F}'}(x) - 1)$ because $S$ hits $\bigcup \mathcal{P}$, and the sets in $\mathcal{P}$ are pairwise disjoint, so for each $x \in \bigcup \mathcal{P}$ the sets containing $x$ are the unique $P \in \mathcal{P}$ containing $x$ plus exactly $\deg_{\mathcal{F}'}(x) - 1$ sets from $\mathcal{F}' \setminus \mathcal{P}$.)*

Using flat arrays indexed by segment IDs (with a touched-index list for deterministic resets rather than hash tables), both the degree pruning and the greedy packing run in deterministic worst-case time $O(|\mathcal{F}| + |\mathcal{U}|) = O(kk')$.

---

### Step 3: Exact Bounded Search Tree on the Compressed Instance

Define a recursive procedure $\mathrm{Search}(\mathcal{H}, r)$ taking a subfamily $\mathcal{H} \subseteq \mathcal{F}$ (linear $4$-uniform hypergraph) and target size $r \ge 0$:
1. If $r = 0$, return $\emptyset$. If $|\mathcal{H}| < r$, return $\bot$.
2. Apply Step 2 (degree pruning to cap $4r - 3$ and greedy maximal packing) to $(\mathcal{H}, r)$:
   - If greedy packing finds $r$ pairwise disjoint sets, return them.
   - Otherwise, let $\mathcal{H}'$ be the pruned family (so $|\mathcal{H}'| \le (r - 1)(16r - 15)$ and $\deg_{\mathcal{H}'}(x) \le 4r - 3$ for all $x \in \mathcal{U}$). If $\mathcal{H}' = \emptyset$, return $\bot$.
3. Pick any set $A \in \mathcal{H}'$, and form its closed neighborhood
   $$N_{\mathcal{H}'}[A] = \{B \in \mathcal{H}' : B \cap A \neq \emptyset\}.$$
   Since $|A| = 4$ and each $x \in A$ belongs to at most $4r - 4$ sets in $\mathcal{H}' \setminus \{A\}$,
   $$|N_{\mathcal{H}'}[A]| \le 1 + 4(4r - 4) = 16r - 15.$$
4. For each $B \in N_{\mathcal{H}'}[A]$, let $\mathcal{H}'_B = \{C \in \mathcal{H}' : C \cap B = \emptyset\}$ and call $\mathrm{Search}(\mathcal{H}'_B, r - 1)$. If any call returns a packing $\mathcal{M}$, return $\mathcal{M} \cup \{B\}$. Otherwise return $\bot$.

**Lemma 3 (Correctness and running time).** *$\mathrm{Search}(\mathcal{F}', m)$ returns an $m$-packing of $\mathcal{F}'$ if and only if one exists, and runs in time $O\!\left(m^2 \prod_{j=1}^{m}(16j - 15)\right) = 2^{O(m \log m)}$.*

*Proof.* Correctness follows by induction on $r$. For $r = 0$ (and $r = 1$, caught by Step 2's greedy packing), it is trivial. For $r \ge 2$, Lemma 2 preserves existence of an $r$-packing when passing from $\mathcal{H}$ to $\mathcal{H}'$. If $\mathcal{H}'$ contains an $r$-packing $\mathcal{M}$, then there exists an $r$-packing $\mathcal{M}^*$ in $\mathcal{H}'$ meeting $N_{\mathcal{H}'}[A]$ (take $\mathcal{M}^* = \mathcal{M}$ if $\mathcal{M} \cap N_{\mathcal{H}'}[A] \neq \emptyset$; otherwise $\mathcal{M} \cup \{A\}$ is an $(r+1)$-packing, and dropping any set of $\mathcal{M}$ gives an $r$-packing $\mathcal{M}^*$ containing $A \in N_{\mathcal{H}'}[A]$). Taking $B \in \mathcal{M}^* \cap N_{\mathcal{H}'}[A]$, $\mathcal{M}^* \setminus \{B\}$ is an $(r-1)$-packing in $\mathcal{H}'_B$, so the recursive call for $B$ succeeds. Conversely, any returned $\mathcal{M} \cup \{B\}$ is pairwise disjoint because all sets in $\mathcal{H}'_B$ are disjoint from $B$.

For running time: Step 2 at the root takes $O(kk')$ and produces $|\mathcal{F}'| < 16m^2$ with only $|\mathcal{U}'| \le 4|\mathcal{F}'| < 64m^2$ active segment IDs, relabeled into $\{0, \dots, |\mathcal{U}'|-1\}$ so all recursive calls reuse flat $O(m^2)$ arrays via touched-index resets (zero hash tables). At any call with parameter $r \ge 2$, forming $\mathcal{H}'_B$ for a single branch $B \in N_{\mathcal{H}'}[A]$ takes $O(|\mathcal{H}'|) = O(r^2)$ time; rather than accumulating $O(r^3)$ raw work in the parent, charge each $\mathcal{H}'_B$ construction to its child call at parameter $r - 1$. Then every search-tree node (including the root and every $r = 1$ leaf) incurs $O(m^2)$ charged work (its parent-side construction, its own Step 2, and its neighborhood extraction). Calls at $r = 1$ terminate immediately in Step 2, and each call at $r \ge 2$ spawns at most $16r - 15$ children, so the number of nodes at parameter $r \in \{1, \dots, m\}$ is at most $P_r := \prod_{j=r+1}^{m}(16j - 15)$ (empty product $P_m = 1$). Since $16j - 15 \ge 17 \ge 2$ for all $j \ge 2$ and $P_1 = \prod_{j=1}^{m}(16j - 15)$, we have $P_r \le 2^{-(r-1)} P_1$, so the total number of nodes is $\sum_{r=1}^{m} P_r < 2 \prod_{j=1}^{m}(16j - 15)$. Hence total work of $\mathrm{Search}(\mathcal{F}', m)$ is
$$O\!\left(m^2 \prod_{j=1}^{m}(16j - 15)\right) \le O(m^2 \cdot 16^m \cdot m!) = 2^{O(m \log m)}.$$
(More tightly, $\prod_{j=1}^m (16j - 15) \le 16^m m!$.)

Combining Steps 1–3 gives deterministic total time $O(kk') + 2^{O(m \log m)}$, which is fixed-parameter tractable in $m$. $\blacksquare$

---

## Verification Scope

Not formalized in Lean. Mechanically verified by the pure-stdlib, zero-float, zero-div, zero-bitop, AST-audited script [`verify.py`](verify.py) across:
- **25 diverse boards** (10 hand-crafted: empty, $1\times 1$ to $4\times 4$ full, walled cross, $1\times 7$ corridor, $5\times 5$ rooms, $4\times 4$ checkerboard, $3\times 6$ rectangle; plus 15 deterministic LCG random walled boards; `2500` ordered distinct white pairs): exact equivalence between direct ray-cast mutual attack (blocked by black walls) and $S(w_1) \cap S(w_2) \neq \emptyset$, plus strict linearity $|S(w_1) \cap S(w_2)| \le 1$.
- **Exact FPT algorithm vs. brute-force subset enumeration:**
  - `boards[:20]` for $m \in \{0, \dots, \max_m\}$ ($\max_m = 5$ if $|W| \le 16$ else $4$; 120 checks),
  - **12 dedicated adversarial boards** containing white segments of length $\ge 6$ (up to $12$) for $m \in \{2, 3, 4\}$ across **3 deterministic scan orders** (forward, reverse, LCG-shuffled; 108 checks, of which `45` trigger genuine $2 \le m \le |W|$ degree-cap pruning: `27` YES and `18` NO), plus ray-cast/linearity equivalence on all 12 boards,
  - explicit edge cases ($1\times 12$ cap checks $12 \to 5$ at $m=2$ and $12 \to 9$ at $m=3$, $m = -1$, $m = 100 > |W|$, and $0\times 0$ board).
- **Compression & branching bounds and heavy-pruning stress tests:** $|\mathcal{F}'| \le (m-1)(16m-15)$, $|\mathcal{U}'| \le 4|\mathcal{F}'|$, and $|N[A]| \le 16m - 15$ on every pruned instance, plus open-board stress tests on $10\times 10$ ($m=2,3$), $12\times 12$ ($m=2,3$), $14\times 14$ ($m=4$), a non-greedy pruning-then-search NO instance ($5\times 15$ with 3 white rows, $m=4$, pruning $45 \to 39$), and classic $2\times 2, 3\times 3, 4\times 4$ boards (`51` total genuine $2 \le m \le |W|$ degree-cap pruning events; trivial $m \le 1$ and $m > |W|$ exits are excluded).
- **Bounded-degree branching vs. brute force** for Martin's `KINGS` ($\Delta \le 8$, $|N[v]| \le 9$) and $2$-range queens ($\Delta \le 16$, $|N[v]| \le 17$) across all boards in `boards[:20]` with $|W| \le 14$ and $m \in \{0, 1, 2, 3\}$ (`136` checks).

---

## Non-Claims

- **No strict quadratic `QUEENS` self-kernel claimed:** Step 2 yields a quadratic-size generalized kernel (bikernel / polynomial compression) into `Linear 4-Set Packing` ($< 16m^2$ sets, $< 64m^2$ elements, $O(m^2 \log m)$ bits), not a direct $O(m^2)$-square plain black/white `QUEENS` board.
- **No other parameterizations claimed:** Only parameterization by the tariff $m$ is addressed (not treewidth, number of walls, or below/above-guarantee parameterizations).
- **Formalization & review:** Written proof with exact finite-instance Python verification; not formalized in Lean and not externally peer-reviewed.
