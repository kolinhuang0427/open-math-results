# PSPACE-Completeness of Games with 2-Buttons and 2-Doors When All Doors Start Closed

**Target:** `targets/vanderzanden-1411.5951-2btn-2door-closed/` (`arXiv:1411.5951v1`, `Bloxorz-arXiv-versie.tex` L399 & L425; *CIAC 2015*, LNCS, pp. 403–415, `doi:10.1007/978-3-319-18173-8_30` [1]).

## Main Theorem

**Theorem 1.** *The reachability problem for puzzle games featuring only **2-buttons** (each optionally pressed, idempotently opening/closing up to 2 doors) and **2-doors** (each controlled by up to 2 buttons) is **`PSPACE`-complete**, even when **all doors are initially closed**. Moreover, the hardness reduction produces instances in which every logical door corresponds to a **single** physical doorway edge (no shared multi-tile doors) and the underlying room-and-corridor graph is **planar** (2D-grid-embeddable with zero crossings).*

---

## 1. Formal Model

Following van der Zanden–Bodlaender [1, §§1.2 & 4.1] and Viglietta [2]:

An instance of **All-Closed 2-Button 2-Door Reachability** (`2B2D-CLOSED`) is a tuple $\mathcal{I} = (R, E_{\mathrm{free}}, D, E_{\mathrm{door}}, B, \mathrm{eff}, r_{\mathrm{start}}, r_{\mathrm{goal}})$ where:
- $R$ is a finite set of rooms (locations), with $r_{\mathrm{start}}, r_{\mathrm{goal}} \in R$;
- $E_{\mathrm{free}} \subseteq \binom{R}{2}$ is a set of always-passable undirected corridors;
- $D$ is a finite set of doors, **all initially closed** (state $0$);
- $E_{\mathrm{door}}$ assigns to each door $d \in D$ a distinct undirected doorway edge $e_d = \{a_d, b_d\}$ (with $a_d \neq b_d$; parallel corridors between the same pair of rooms may be subdivided by a relay room and an edge in $E_{\mathrm{free}}$ if a simple graph is preferred);
- $B$ is a finite set of buttons, each placed at a room $\mathrm{loc}(b) \in R$;
- each button $b \in B$ has an effect list $\mathrm{eff}(b) \subseteq D \times \{0, 1\}$ with $1 \le |\mathrm{eff}(b)| \le 2$ (**2-button**) mentioning distinct doors;
- each door $d \in D$ appears in $\mathrm{eff}(b)$ for at most $2$ buttons $b \in B$ (**2-door**): $|\{b \in B : (d, 0) \in \mathrm{eff}(b) \text{ or } (d, 1) \in \mathrm{eff}(b)\}| \le 2$.

A **configuration** is a pair $(r, \alpha)$ with $r \in R$ and $\alpha : D \to \{0, 1\}$ (initial configuration $(r_{\mathrm{start}}, \mathbf{0})$, where $\mathbf{0}(d) = 0$ for all $d \in D$). Legal moves are:
1. **Walk:** from $(r, \alpha)$ to $(r', \alpha)$ if $\{r, r'\} \in E_{\mathrm{free}}$, or if $\{r, r'\} = e_d$ for some $d \in D$ with $\alpha(d) = 1$ (open).
2. **Press:** from $(r, \alpha)$ to $(r, \alpha')$ for some button $b \in B$ with $\mathrm{loc}(b) = r$, where $\alpha'(d) = c$ for $(d, c) \in \mathrm{eff}(b)$ and $\alpha'(d) = \alpha(d)$ otherwise. *(Buttons are optional, non-toggling, and idempotent.)*

The problem asks whether there exists a finite sequence of legal moves from $(r_{\mathrm{start}}, \mathbf{0})$ to $(r_{\mathrm{goal}}, \alpha)$ for some $\alpha$.

*(Remark: This matches the exact "up to $k$" definitions in [1, L151 & L399]: a 2-button controls at most $2$ doors and a 2-door is controlled by at most $2$ buttons.)*

---

## 2. Membership in $\mathrm{PSPACE}$

A configuration $(r, \alpha)$ uses $\lceil \log_2 |R| \rceil + |D|$ bits (polynomial in $|\mathcal{I}|$), and checking whether $(r_2, \alpha_2)$ is reachable from $(r_1, \alpha_1)$ in one step takes polynomial time. Thus `2B2D-CLOSED` lies in $\mathrm{NPSPACE} = \mathrm{PSPACE}$ by Savitch's theorem [4]. (This is also noted in [1, §4.1].)

---

## 3. $\mathrm{PSPACE}$-Hardness

We reduce in polynomial time from **`RESTRICTED NCL`** (Hearn–Demaine [3]), which asks: given a simple undirected constraint graph $G = (V, E)$ in which every vertex is either an **AND** vertex (degree $3$, minimum inflow $2$, incident edge weights $1, 1, 2$) or an **OR** vertex (degree $3$, minimum inflow $2$, incident edge weights $2, 2, 2$), a legal initial edge orientation $\sigma_0$ (every vertex has total incoming edge weight $\ge 2$), and a target edge $e^* \in E$, is there a sequence of legal single-edge reversals (keeping every vertex's incoming weight $\ge 2$ at every step) that reverses $e^*$?

*(Note: By the handshaking lemma, $3|V| = 2|E|$; since $G$ is simple and contains $e^*$, $|V| \ge 4$ and $m := |E| \ge 6$. The construction works equally well for loopless multigraphs by indexing incident slots rather than neighbors.)*

### 3.1. Notation & Indexing

Order the edges as $E = \{e_1, \dots, e_m\}$ with $e_m = e^*$. For each $j \in \{1, \dots, m\}$, let the initial orientation under $\sigma_0$ be $\sigma_0(e_j) = (u_j \to v_j)$ (directed out of $u_j$ and into $v_j$).

Define the $2m = 3|V|$ **endpoint slots**:
$$\mathcal{S} := \{(j, \mathrm{t}), (j, \mathrm{h}) : 1 \le j \le m\},$$
where $\mathrm{vert}(j, \mathrm{t}) := u_j$ (tail under $\sigma_0$) and $\mathrm{vert}(j, \mathrm{h}) := v_j$ (head under $\sigma_0$). For each vertex $w \in V$, let $\mathrm{inc}(w) := \{i \in \mathcal{S} : \mathrm{vert}(i) = w\}$; note $|\mathrm{inc}(w)| = 3$. Write $i^* := (m, \mathrm{h})$ (the head slot of the target edge $e^* = e_m$, at vertex $v_m$).

### 3.2. Construction of the Game Instance $\mathcal{I}(G, \sigma_0, e^*)$

All doors listed below are **distinct**, **single-edge**, and **initially closed (`0`)**.

#### (a) Edge gadget $E_j$ (for each $j = 1, \dots, m$)
Each edge $e_j$ has:
- A central room $C_j$, a tail lobby $W_{j,\mathrm{t}}$, and a head lobby $W_{j,\mathrm{h}}$.
- For each $i \in \mathrm{inc}(u_j)$ (3 slots): a pair of fresh doors $B_{j, i}$ and $u_{j, i}$.
- For each $i \in \mathrm{inc}(v_j)$ (3 slots): a pair of fresh doors $A_{j, i}$ and $v_{j, i}$.
- **Series doorway chains (no buttons inside):**
  - Connect $C_j$ to $W_{j,\mathrm{t}}$ by a path of the $3$ doors $\{B_{j, i} : i \in \mathrm{inc}(u_j)\}$ in series (separated by 2 empty relay rooms).
  - Connect $C_j$ to $W_{j,\mathrm{h}}$ by a path of the $3$ doors $\{A_{j, i} : i \in \mathrm{inc}(v_j)\}$ in series (separated by 2 empty relay rooms).
- **12 buttons in room $C_j$ (all 2-buttons):**
  - For each $i \in \mathrm{inc}(u_j)$: $p^B_{j,i} := \{(B_{j,i}, 1), (u_{j,i}, 0)\}$ and $q^B_{j,i} := \{(B_{j,i}, 0), (u_{j,i}, 1)\}$.
  - For each $i \in \mathrm{inc}(v_j)$: $p^A_{j,i} := \{(A_{j,i}, 1), (v_{j,i}, 0)\}$ and $q^A_{j,i} := \{(A_{j,i}, 0), (v_{j,i}, 1)\}$.

The doors $u_{j, i}$ and $v_{j, i}$ are placed inside the vertex gadget copies $V_i$ defined next.

*(Key cross-coupling property: For every $j$ and every $i \in \mathrm{inc}(u_j)$, the pair $(B_{j,i}, u_{j,i})$ is touched **only** by $p^B_{j,i}$ and $q^B_{j,i}$. Since it starts at $(0, 0)$ and each button sets one coordinate to $1$ and the other to $0$, at every reachable configuration we have $\alpha(B_{j,i}) = 1 \implies \alpha(u_{j,i}) = 0$ (equivalently, $\neg(\alpha(B_{j,i}) = \alpha(u_{j,i}) = 1)$). Symmetrically, for every $i \in \mathrm{inc}(v_j)$, $\alpha(A_{j,i}) = 1 \implies \alpha(v_{j,i}) = 0$.)*

#### (b) Vertex gadget copies $V_i$ (for each slot $i \in \mathcal{S}$)
Let $w = \mathrm{vert}(i)$, and for any slot $i' \in \mathrm{inc}(w)$, let $d(i', i)$ denote the unique door $u_{j', i}$ (if $i' = (j', \mathrm{t})$) or $v_{j', i}$ (if $i' = (j', \mathrm{h})$). Note that as $(i', i)$ ranges over all pairs sharing a vertex, the doors $d(i', i)$ are pairwise distinct!

Each vertex gadget copy $V_i$ connects lobby $W_i$ to a fresh exit lobby $O_i$ (with **no buttons** inside $V_i$ or $O_i$):
- If $w$ is an **OR** vertex with $\mathrm{inc}(w) = \{i_1, i_2, i_3\}$: connect $W_i$ to $O_i$ by **3 parallel single-door paths** through $d(i_1, i)$, $d(i_2, i)$, and $d(i_3, i)$.
- If $w$ is an **AND** vertex with weight-2 slot $i_1$ and weight-1 slots $i_2, i_3$: connect $W_i$ to $O_i$ by **2 parallel paths** — one single-door path through $d(i_1, i)$, and one 2-door series path $W_i \xrightarrow{d(i_2, i)} \text{relay} \xrightarrow{d(i_3, i)} O_i$.

Clearly, under any door assignment $\alpha$, $O_i$ is connected to $W_i$ inside $V_i$ if and only if:
- ($\mathrm{OR}$) $\alpha(d(i_1, i)) + \alpha(d(i_2, i)) + \alpha(d(i_3, i)) \ge 1$;
- ($\mathrm{AND}$) $\alpha(d(i_1, i)) = 1$, or $\alpha(d(i_2, i)) = \alpha(d(i_3, i)) = 1$.

#### (c) Hub, Goal, and One-Time Initialization Chain (The Key New Gadget)
Add rooms $S_0$ (start, $r_{\mathrm{start}} := S_0$), $M_0$ (airlock), $L_1, \dots, L_m$ (lock rooms), $\mathrm{MainHub}$, and $\mathrm{Goal}$ ($r_{\mathrm{goal}} := \mathrm{Goal}$).

Add fresh doors (all initially `0`):
- Airlock doors $w_0, k_0$: $w_0$ connects $S_0$ to $M_0$; $k_0$ connects $M_0$ to $C_1$.
- Chain doors $x_1, \dots, x_m$, $y_1, \dots, y_{m-1}$, and $z$:
  - for each $j = 1, \dots, m$, door $x_j$ connects $W_{j,\mathrm{t}}$ to $L_j$;
  - for each $j = 1, \dots, m - 1$, door $y_j$ connects $L_j$ to $C_{j+1}$;
  - door $z$ connects $L_m$ to $\mathrm{MainHub}$.
- Gate doors $\{g_i : i \in \mathcal{S} \setminus \{i^*\}\}$ and $g_{\mathrm{goal}}$ (total $2m$ doors):
  - for each $i \in \mathcal{S} \setminus \{i^*\}$, door $g_i$ connects $O_i$ to $\mathrm{MainHub}$;
  - door $g_{\mathrm{goal}}$ connects $O_{i^*}$ to $\mathrm{Goal}$.

Add buttons (all **2-buttons**, controlling $\le 2$ doors):
- **In $S_0$:**
  - $b_{\mathrm{air}}^+ := \{(w_0, 1), (k_0, 0)\}$;
  - partition $\{x_1, \dots, x_m\}$ into $\lceil m/2 \rceil$ disjoint groups of size $\le 2$, and add one opener button $\{(x_a, 1), (x_b, 1)\}$ per pair (and $\{(x_m, 1)\}$ if $m$ is odd).
- **In $M_0$:** $b_{\mathrm{air}}^- := \{(w_0, 0), (k_0, 1)\}$.
- **In $L_j$ ($1 \le j \le m - 1$):** $b_j^{\mathrm{lock}} := \{(x_j, 0), (y_j, 1)\}$.
- **In $L_m$:** $b_m^{\mathrm{lock}} := \{(x_m, 0), (z, 1)\}$.
- **In $\mathrm{MainHub}$:** partition the $2m$ gate doors $\{g_i : i \in \mathcal{S} \setminus \{i^*\}\} \cup \{g_{\mathrm{goal}}\}$ into $m$ disjoint pairs, and add one opener button $\{(g_a, 1), (g_b, 1)\}$ per pair.

*(In an OR gadget, the three parallel doorway corridors between $W_i$ and $O_i$ represent three distinct physical doors; subdividing any two of them with a relay room and an always-open edge in $E_{\mathrm{free}}$ makes the underlying graph strictly simple without affecting any argument below.)*

### 3.3. Degree, Size, and Planarity Check

- **All doors initially closed:** yes ($\alpha_0 \equiv \mathbf{0}$).
- **Every button is a 2-button:**
  - $p^B_{j,i}, q^B_{j,i}, p^A_{j,i}, q^A_{j,i}$: 2 doors each;
  - $b_{\mathrm{air}}^+, b_{\mathrm{air}}^-, b_j^{\mathrm{lock}}$: 2 doors each;
  - openers in $S_0$: 2 doors each (1 door for the last button if $m$ is odd);
  - openers in $\mathrm{MainHub}$: 2 doors each.
- **Every door is a 2-door (and single-edge):**
  - $B_{j,i}, u_{j,i}$: 2 buttons ($p^B_{j,i}, q^B_{j,i}$);
  - $A_{j,i}, v_{j,i}$: 2 buttons ($p^A_{j,i}, q^A_{j,i}$);
  - $w_0, k_0$: 2 buttons ($b_{\mathrm{air}}^+, b_{\mathrm{air}}^-$);
  - $x_j$ ($1 \le j \le m$): 2 buttons (its opener in $S_0$, and $b_j^{\mathrm{lock}}$ in $L_j$);
  - $y_j$ ($1 \le j \le m - 1$), $z$, $g_i$, $g_{\mathrm{goal}}$: 1 button each.
  Every door labels a unique single edge in $E_{\mathrm{door}}$.
- **Size & construction time:** $|D| = 12m + 2 + m + (m - 1) + 1 + 2m = 16m + 2$, $|B| = 12m + 2 + \lceil m/2 \rceil + m + m = 14m + \lceil m/2 \rceil + 2$, and $|R| = O(m)$. Clearly computable in polynomial time (even logarithmic space).
- **Planarity (2D-grid embeddability with zero crossings):** Lay out $E_1, \dots, E_m$ left-to-right along a horizontal band, with $W_{j,\mathrm{h}}, V_{j,\mathrm{h}}, O_{j,\mathrm{h}}, g_{j,\mathrm{h}}$ hanging downward on the left of $C_j$ and $W_{j,\mathrm{t}}, V_{j,\mathrm{t}}, O_{j,\mathrm{t}}, g_{j,\mathrm{t}}$ hanging downward on the right of $C_j$ into the horizontal strip $\mathrm{MainHub}$ at the bottom. Place $S_0 \xrightarrow{w_0} M_0 \xrightarrow{k_0} C_1$ directly above $C_1$. For each $j = 1, \dots, m - 1$, run $W_{j,\mathrm{t}} \xrightarrow{x_j} L_j \xrightarrow{y_j} C_{j+1}$ straight up on the right side of $E_j$ and horizontally into the top of $C_{j+1}$. For $j = m$, tuck $\mathrm{Goal}$ directly below $O_{m,\mathrm{h}}$ (separated from $\mathrm{MainHub}$, with the $\mathrm{MainHub}$ horizontal strip running below $\mathrm{Goal}$), and run $W_{m,\mathrm{t}} \xrightarrow{x_m} L_m \xrightarrow{z} \mathrm{MainHub}$ up on the right side of $E_m$ and down along the far right into $\mathrm{MainHub}$. Each $V_i$ is series-parallel (hence planar). Zero crossings occur anywhere!

---

## 4. Proof of Correctness

### 4.1. Completeness (NCL YES $\implies$ Game YES)

Suppose $\sigma_0, \sigma_1, \dots, \sigma_T$ is a legal reversal sequence in $(G, \sigma_0)$ such that $\sigma_T(e^*) = (v_m \to u_m)$. Truncating at the first reversal of $e^*$, we may assume $\sigma_t(e^*) = (u_m \to v_m)$ for all $0 \le t < T$, and $\sigma_T$ is obtained from $\sigma_{T-1}$ by reversing $e^* = e_m$ from $u_m \to v_m$ to $v_m \to u_m$.

For any edge orientation $\sigma$ of $G$, define the **canonical door assignment** $\alpha_\sigma$ on the edge doors by setting, for each $j \in \{1, \dots, m\}$:
- if $\sigma(e_j) = (u_j \to v_j)$: $B_{j,i} = 1, u_{j,i} = 0$ (for $i \in \mathrm{inc}(u_j)$) and $A_{j,i} = 0, v_{j,i} = 1$ (for $i \in \mathrm{inc}(v_j)$);
- if $\sigma(e_j) = (v_j \to u_j)$: $B_{j,i} = 0, u_{j,i} = 1$ (for $i \in \mathrm{inc}(u_j)$) and $A_{j,i} = 1, v_{j,i} = 0$ (for $i \in \mathrm{inc}(v_j)$).

Execute the following sequence of moves from $(S_0, \mathbf{0})$:
1. **Open init chain & cross airlock:** In $S_0$, press all openers of $x_1, \dots, x_m$ and press $b_{\mathrm{air}}^+ = \{(w_0, 1), (k_0, 0)\}$. Walk through $w_0$ to $M_0$. Press $b_{\mathrm{air}}^- = \{(w_0, 0), (k_0, 1)\}$ (now $w_0 = 0, k_0 = 1$). Walk through $k_0$ to $C_1$.
2. **Initialize every edge $e_j$ ($j = 1, \dots, m$):** Upon entering $C_j$, press $p^B_{j,i}$ for all $i \in \mathrm{inc}(u_j)$ and $q^A_{j,i}$ for all $i \in \mathrm{inc}(v_j)$ (putting edge $e_j$'s doors in the canonical state for $\sigma_0(e_j) = (u_j \to v_j)$, so all $B_{j,i} = 1$). Walk through $B_{j,1}, B_{j,2}, B_{j,3}$ to $W_{j,\mathrm{t}}$, through $x_j$ (still `1`) to $L_j$, and press $b_j^{\mathrm{lock}}$ (closing $x_j$ and opening $y_j$, or $z$ if $j = m$). Walk through $y_j$ into $C_{j+1}$ (or through $z$ into $\mathrm{MainHub}$ if $j = m$).
3. **Open all gate doors:** In $\mathrm{MainHub}$, press all $m$ openers of $\{g_i : i \in \mathcal{S} \setminus \{i^*\}\} \cup \{g_{\mathrm{goal}}\}$. Now all gate doors are `1`, and the edge doors match $\alpha_{\sigma_0}$ exactly.
4. **Simulate each reversal $\sigma_t \to \sigma_{t+1}$ ($t = 0, \dots, T - 1$):** Suppose the avatar stands in $\mathrm{MainHub}$ with edge doors matching $\alpha_{\sigma_t}$, and $\sigma_{t+1}$ reverses edge $e_j$ from vertex $a$ to vertex $b$ (so $\{a, b\} = \{u_j, v_j\}$). Let $s_a, s_b \in \{\mathrm{t}, \mathrm{h}\}$ be the slots of $a, b$ on $e_j$.
   - Since $\sigma_t$ is legal, vertex $a$ has incoming weight $\ge 2$ under $\sigma_t$. Under $\alpha_{\sigma_t}$, a door $d(i', (j, s_a))$ in $V_{(j, s_a)}$ equals $1$ iff $\sigma_t$ directs the edge of $i'$ into $a$. Thus $V_{(j, s_a)}$ is passable! Walk from $\mathrm{MainHub}$ through $g_{(j, s_a)}$, $O_{(j, s_a)}$, $V_{(j, s_a)}$, $W_{(j, s_a)}$, and the 3 open entry doors ($B_{j,*}$ if $s_a = \mathrm{t}$, or $A_{j,*}$ if $s_a = \mathrm{h}$) into $C_j$.
   - In $C_j$, flip all 6 pairs to match $\sigma_{t+1}(e_j)$ (press $q^B_{j,*}, p^A_{j,*}$ if flipping $u_j \to v_j$ to $v_j \to u_j$; press $p^B_{j,*}, q^A_{j,*}$ if flipping $v_j \to u_j$ to $u_j \to v_j$). The edge doors now match $\alpha_{\sigma_{t+1}}$ exactly.
   - Walk out through the 3 now-open exit doors ($A_{j,*}$ if $s_b = \mathrm{h}$, or $B_{j,*}$ if $s_b = \mathrm{t}$) into $W_{j, s_b}$. Since $\sigma_{t+1}$ is legal, $b$ has incoming weight $\ge 2$ under $\sigma_{t+1}$, so $V_{(j, s_b)}$ is passable! Walk through $V_{(j, s_b)}$ into $O_{(j, s_b)}$.
   - If $t < T - 1$, then $(j, s_b) \neq i^*$ (since $e^*$ is not reversed to $v_m \to u_m$ until step $T - 1$), so walk through $g_{(j, s_b)}$ back to $\mathrm{MainHub}$.
   - If $t = T - 1$, then $(j, s_b) = (m, \mathrm{h}) = i^*$, so walk through $g_{\mathrm{goal}}$ into $\mathrm{Goal}$!

### 4.2. Soundness (Game YES $\implies$ NCL YES)

Consider any valid sequence of moves from $(S_0, \mathbf{0})$ to $\mathrm{Goal}$, indexed by discrete steps $t = 0, 1, \dots, N$ with room $r(t)$ and door assignment $\alpha_t$.

**Phase 1 (Airlock seal-off).** Let $t_0$ be the first step with $r(t_0) = C_1$. (Since $r(0) = S_0$ and $S_0$ is separated from the rest of the graph by $S_0 \xrightarrow{w_0} M_0 \xrightarrow{k_0} C_1$, $t_0$ exists.) Just before step $t_0$, the avatar must walk across $k_0$ from $M_0$ to $C_1$, so $\alpha_{t_0 - 1}(k_0) = 1$. The **only** button setting $k_0$ to $1$ is $b_{\mathrm{air}}^- = \{(w_0, 0), (k_0, 1)\}$ in $M_0$. Consider the last time $t' < t_0$ at which $b_{\mathrm{air}}^-$ was pressed: at $t'$, $\alpha_{t'}(w_0) = 0$. Since the avatar never visits $S_0$ during $[t', t_0]$ (as $t_0$ is the first visit to $C_1$, and leaving $M_0$ to $S_0$ requires $w_0 = 1$, which can only be set by $b_{\mathrm{air}}^+$ in $S_0$), we have $\alpha_{t_0}(w_0) = 0$. By immediate induction for all $t \ge t_0$:
- $r(t) \neq S_0$ (entering $S_0$ requires crossing $w_0 = 1$, impossible while $\alpha_t(w_0) = 0$);
- $\alpha_t(w_0) = 0$ (its only opener $b_{\mathrm{air}}^+$ lies in $S_0$);
- **for every $j \in \{1, \dots, m\}$, the opener of $x_j$ (which lies in $S_0$) is never pressed at any step $t \ge t_0$.**

**Phase 2 (Forced sequential initialization).** Let $t_{\mathrm{hub}}$ be the first step with $r(t_{\mathrm{hub}}) = \mathrm{MainHub}$. (Since $g_{\mathrm{goal}}$ starts at $0$ and its only opener lies in $\mathrm{MainHub}$, $t_{\mathrm{hub}} < N$ exists.) For every $t \le t_{\mathrm{hub}}$, no button in $\mathrm{MainHub}$ has been pressed, so
$$\alpha_t(g_i) = 0 \quad (\forall i \in \mathcal{S} \setminus \{i^*\}) \qquad \text{and} \qquad \alpha_t(g_{\mathrm{goal}}) = 0.$$
For each $j \in \{1, \dots, m\}$, let $K_j$ denote the union of $C_j$, the edge relays, $W_{j,\mathrm{t}}, V_{j,\mathrm{t}}, O_{j,\mathrm{t}}, W_{j,\mathrm{h}}, V_{j,\mathrm{h}}, O_{j,\mathrm{h}}$ (and $M_0$ inside $K_1$). At every step $t \in [t_0, t_{\mathrm{hub}})$, since $r(t) \neq S_0$ and all $g_i = g_{\mathrm{goal}} = 0$, the reachable part of the graph outside $\mathrm{MainHub}$ is chained along the single cut-bridge path:
$$K_1 \xrightarrow{\;x_1\;} L_1 \xrightarrow{\;y_1\;} K_2 \xrightarrow{\;x_2\;} L_2 \xrightarrow{\;y_2\;} \cdots \xrightarrow{\;y_{m-1}\;} K_m \xrightarrow{\;x_m\;} L_m \xrightarrow{\;z\;} \mathrm{MainHub}.$$
For each $j \in \{1, \dots, m\}$, let $t_j$ be the first step at which $b_j^{\mathrm{lock}}$ (in $L_j$) is pressed. Because $y_j$ (resp. $z$ for $j = m$) starts at $0$ and has $b_j^{\mathrm{lock}}$ as its unique opener, the avatar cannot cross $y_j$ (resp. $z$) before $t_j$. Therefore:
1. $t_0 < t_1 < t_2 < \dots < t_m < t_{\mathrm{hub}}$.
2. At step $t_j$, button $b_j^{\mathrm{lock}}$ sets $\alpha_{t_j}(x_j) = 0$. Since the only opener of $x_j$ lies in $S_0$ (unreachable for all $t \ge t_0$), **$\alpha_t(x_j) = 0$ permanently for all $t \ge t_j$!**
3. Let $s_j < t_j$ be the last step before $t_j$ at which the avatar enters the region $R_j := W_{j,\mathrm{t}} \cup V_{j,\mathrm{t}} \cup O_{j,\mathrm{t}} \cup L_j$ (including the relay rooms on the $\{B_{j, i}\}$ chain). Because $g_{j,\mathrm{t}} = 0$ and $y_j = 0$ (resp. $z = 0$) before $t_j$, the avatar must enter $R_j$ at step $s_j$ from $C_j$ across the 3-door series chain $\{B_{j, i} : i \in \mathrm{inc}(u_j)\}$, so $\alpha_{s_j}(B_{j,i}) = 1$ for all $i \in \mathrm{inc}(u_j)$ (more precisely, $\alpha_{s'_i}(B_{j,i}) = 1$ as it crosses each $B_{j,i}$). Since $r(t) \in R_j$ for all $t \in [s_j, t_j)$, and $t_j$ is the first press of $b_j^{\mathrm{lock}}$ (the only button in $R_j$), no button is pressed between crossing $\{B_{j,i}\}$ and step $t_j$. Hence $\alpha_{t_j - 1}(B_{j,i}) = 1$ for all $i \in \mathrm{inc}(u_j)$. By the cross-coupling invariant (and since $b_j^{\mathrm{lock}}$ does not touch $u_{j,i}$), **$\alpha_{t_j}(u_{j,i}) = \alpha_{t_j - 1}(u_{j,i}) = 0$ for all $i \in \mathrm{inc}(u_j)$.**
4. For all $t \in [t_j, t_{\mathrm{hub}})$, since $\alpha_t(x_j) = 0$ and all $g_i = g_{\mathrm{goal}} = 0$, the avatar lies in $L_j \cup K_{j+1} \cup \dots \cup L_m$ and **cannot revisit $K_j$** (nor press any button in $C_j$). Therefore $\alpha_{t_{\mathrm{hub}}}(u_{j,i}) = 0$ for all $i \in \mathrm{inc}(u_j)$!

Summarizing at step $t_{\mathrm{hub}}$:
- $\alpha_t(w_0) = 0$ and $\alpha_t(x_1) = \dots = \alpha_t(x_m) = 0$ for **all** $t \ge t_{\mathrm{hub}}$;
- setting $\sigma^{(0)} := \sigma_0$ (so $\sigma^{(0)}(e_j) = (u_j \to v_j)$ for all $j$), we have $\alpha_{t_{\mathrm{hub}}}(u_{j,i}) = 0$ for all $j$ and all $i \in \mathrm{inc}(u_j)$.

**Phase 3 (Exact NCL simulation invariant).** For every $t \ge t_{\mathrm{hub}}$, since $w_0 = x_1 = \dots = x_m = 0$, removing $S_0$ and these permanently closed doors decomposes the graph into $\mathrm{MainHub}$, $\mathrm{Goal}$, and $m$ pairwise disjoint edge components
$$\widehat{K}_j := C_j \cup \bigl(M_0 \text{ if } j = 1 \text{ else } L_{j-1}\bigr) \cup (\text{relays}) \cup W_{j,\mathrm{t}} \cup V_{j,\mathrm{t}} \cup O_{j,\mathrm{t}} \cup W_{j,\mathrm{h}} \cup V_{j,\mathrm{h}} \cup O_{j,\mathrm{h}},$$
each meeting $\mathrm{MainHub} \cup \{\mathrm{Goal}\}$ exclusively through $O_{j,\mathrm{t}}$ and $O_{j,\mathrm{h}}$ (via $g_{j,\mathrm{t}}$, $g_{j,\mathrm{h}}$, or $g_{\mathrm{goal}}$ for $(m, \mathrm{h})$). Note that the only button in $\widehat{K}_j$ outside $C_j$ is $b_{\mathrm{air}}^-$ (if $j=1$) or $b_{j-1}^{\mathrm{lock}}$ (if $j \ge 2$), neither of which modifies any edge door $u_{j',*}, v_{j',*}, A_{j',*}, B_{j',*}$ or any gate door.

Define the **safety invariant** $\mathrm{Inv}(\sigma, \alpha)$ between an orientation $\sigma$ of $G$ and a door assignment $\alpha$:
1. $\sigma$ is a **legal** NCL configuration;
2. for every $j \in \{1, \dots, m\}$:
   - if $\sigma(e_j) = (u_j \to v_j)$, then $\alpha(u_{j,i}) = 0$ for all $i \in \mathrm{inc}(u_j)$;
   - if $\sigma(e_j) = (v_j \to u_j)$, then $\alpha(v_{j,i}) = 0$ for all $i \in \mathrm{inc}(v_j)$.

*(Notice that $\mathrm{Inv}(\sigma, \alpha)$ says the open vertex-gadget doors under $\alpha$ form a **subset** of those granted by $\sigma$!)*

We already proved $\mathrm{Inv}(\sigma^{(0)}, \alpha_{t_{\mathrm{hub}}})$. Partition the trajectory from $t_{\mathrm{hub}}$ to $N$ into maximal excursions $[\tau_{\mathrm{in}}, \tau_{\mathrm{out}}]$ such that $r(\tau_{\mathrm{in}}) = \mathrm{MainHub}$, $r(t) \in \widehat{K}_j$ for all $\tau_{\mathrm{in}} < t < \tau_{\mathrm{out}}$ (for a single $j \in \{1, \dots, m\}$), and $r(\tau_{\mathrm{out}}) \in \{\mathrm{MainHub}, \mathrm{Goal}\}$. (Steps staying inside $\mathrm{MainHub}$ only touch gate doors $g_i, g_{\mathrm{goal}}$, leaving $\mathrm{Inv}(\sigma, \alpha)$ invariant!)

Suppose $\mathrm{Inv}(\sigma, \alpha_{\tau_{\mathrm{in}}})$ holds at the start of an excursion in $\widehat{K}_j$. Because no button of any edge $e_{j'}$ ($j' \neq j$) lies in $\widehat{K}_j$, all doors of $e_{j'}$ ($j' \neq j$) remain constant throughout $[\tau_{\mathrm{in}}, \tau_{\mathrm{out}}]$. Let $O_{j, s_{\mathrm{out}}}$ ($s_{\mathrm{out}} \in \{\mathrm{t}, \mathrm{h}\}$) be the room from which the avatar exits $\widehat{K}_j$ at step $\tau_{\mathrm{out}}$.

- **Case 1: The avatar never visits $C_j$ during $(\tau_{\mathrm{in}}, \tau_{\mathrm{out}})$.** Then no button in $C_j$ is pressed, so all edge doors are identical at $\tau_{\mathrm{out}}$, and $\mathrm{Inv}(\sigma, \alpha_{\tau_{\mathrm{out}}})$ holds with $\sigma$ unchanged. (Note that in this case the avatar cannot reach $\mathrm{Goal}$, since $r(\tau_{\mathrm{in}}) = \mathrm{MainHub}$ and $O_{m,\mathrm{h}}$ is separated from $\mathrm{MainHub}$ inside $\widehat{K}_m$ by $C_m$.)
- **Case 2: The avatar visits $C_j$ during $(\tau_{\mathrm{in}}, \tau_{\mathrm{out}})$, and $s_{\mathrm{out}} = \mathrm{t}$ (exiting via $O_{j,\mathrm{t}}$ to $\mathrm{MainHub}$).** After its last exit from $C_j$ before $\tau_{\mathrm{out}}$, the avatar walks through the button-free chain $\{B_{j, i} : i \in \mathrm{inc}(u_j)\}$, through $W_{j,\mathrm{t}}$, across the button-free gadget $V_{j,\mathrm{t}}$, into $O_{j,\mathrm{t}}$, and through $g_{j,\mathrm{t}}$ to $\mathrm{MainHub}$. Since no buttons are pressed between leaving $C_j$ and $\tau_{\mathrm{out}}$, at step $\tau_{\mathrm{out}}$:
  - $\alpha_{\tau_{\mathrm{out}}}(B_{j, i}) = 1$ for all $i \in \mathrm{inc}(u_j)$, hence by cross-coupling $\alpha_{\tau_{\mathrm{out}}}(u_{j, i}) = 0$ for all $i \in \mathrm{inc}(u_j)$;
  - $V_{j,\mathrm{t}}$ is passable under $\alpha_{\tau_{\mathrm{out}}}$.
  If $\sigma(e_j) = (u_j \to v_j)$ already, keep $\sigma$ unchanged: $\mathrm{Inv}(\sigma, \alpha_{\tau_{\mathrm{out}}})$ holds.
  If $\sigma(e_j) = (v_j \to u_j)$, define $\sigma'$ by reversing $e_j$ to $(u_j \to v_j)$. To verify that $\sigma'$ is legal, note that only $u_j$ loses incoming weight ($v_j$ gains incoming weight). In $V_{j,\mathrm{t}}$, the door of $e_j$ is $u_{j, (j,\mathrm{t})} = 0$, while for every other slot $i' \in \mathrm{inc}(u_j) \setminus \{(j, \mathrm{t})\}$, its door $d(i', (j,\mathrm{t}))$ equals $1$ under $\alpha_{\tau_{\mathrm{out}}}$ only if $\sigma$ (equivalently $\sigma'$) directs the edge of $i'$ into $u_j$ (by $\mathrm{Inv}(\sigma, \alpha_{\tau_{\mathrm{in}}})$ and constancy of $e_{j'} \neq e_j$). Because $V_{j,\mathrm{t}}$ is passable under $\alpha_{\tau_{\mathrm{out}}}$, the remaining edges directed into $u_j$ have total weight $\ge 2$ (at least one edge if $u_j$ is OR; either the weight-2 edge or both weight-1 edges if $u_j$ is AND). Thus $\sigma \to \sigma'$ is a **legal NCL reversal**, and $\mathrm{Inv}(\sigma', \alpha_{\tau_{\mathrm{out}}})$ holds!
- **Case 3: The avatar visits $C_j$ during $(\tau_{\mathrm{in}}, \tau_{\mathrm{out}})$, and $s_{\mathrm{out}} = \mathrm{h}$ (exiting via $O_{j,\mathrm{h}}$ to $\mathrm{MainHub}$, or to $\mathrm{Goal}$ if $j = m$).** Completely symmetric to Case 2: the exit chain $\{A_{j,i} : i \in \mathrm{inc}(v_j)\}$ forces $\alpha_{\tau_{\mathrm{out}}}(v_{j,i}) = 0$ for all $i \in \mathrm{inc}(v_j)$, and passability of $V_{j,\mathrm{h}}$ certifies that reversing $e_j$ from $(u_j \to v_j)$ to $(v_j \to u_j)$ (if not already oriented $(v_j \to u_j)$) is a **legal NCL reversal**, preserving $\mathrm{Inv}$.

Finally, at the last excursion ending at $r(\tau_{\mathrm{out}}) = r(N) = \mathrm{Goal}$, we must have $j = m$ and $s_{\mathrm{out}} = \mathrm{h}$, so Case 3 applies (Case 1 cannot reach $\mathrm{Goal}$). Hence the resulting orientation $\sigma_{\mathrm{end}}$ satisfies $\sigma_{\mathrm{end}}(e^*) = (v_m \to u_m)$, obtained from $\sigma_0$ by a finite sequence of legal NCL reversals! Thus $(G, \sigma_0, e^*)$ is a YES instance of `RESTRICTED NCL`.

Combining §2, §4.1, and §4.2 completes the proof of Theorem 1. $\blacksquare$

---

## References

1. T. C. van der Zanden and H. L. Bodlaender, *PSPACE-completeness of Bloxorz and of Games with 2-Buttons*, CIAC 2015, LNCS **9079**, pp. 403–415, `doi:10.1007/978-3-319-18173-8_30`, `arXiv:1411.5951v1`.
2. G. Viglietta, *Gaming Is a Hard Job, but Someone Has to Do It!*, Theory Comput. Syst. **54**(4), pp. 595–621, 2014.
3. R. A. Hearn and E. D. Demaine, *PSPACE-completeness of sliding-block puzzles and other problems through the nondeterministic constraint logic model of computation*, Theor. Comput. Sci. **343**(1–2), pp. 72–96, 2005.
4. W. J. Savitch, *Relationships between nondeterministic and deterministic tape complexities*, J. Comput. Syst. Sci. **4**, pp. 177–192, 1970.
