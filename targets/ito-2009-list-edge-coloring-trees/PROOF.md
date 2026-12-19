# PSPACE-Completeness of List Edge-Coloring Reconfiguration on Trees

**Status:** Written proof, independently checked (`c-chk-1`), blind adversarial audited (`c-aud-2`, PASS), Gate 3 novelty-cleared (`c-wch-1`, PASS), and Gate 5 exact-arithmetic verified (not externally peer-reviewed or Lean-formalized).  
**Target:** `targets/ito-2009-list-edge-coloring-trees`  
**Primary source:** T. Ito, M. Kamiński, and E. D. Demaine, *"Reconfiguration of list edge-colorings in a graph"*, *Proc. WADS 2009*, LNCS 5664, pp. 375–386 / *Discrete Applied Mathematics* **160**(15):2199–2207 (2012) (`IKD12`); restated explicitly open in H. Osawa, A. Suzuki, T. Ito, and X. Zhou, *"The Complexity of (List) Edge-Coloring Reconfiguration Problem"*, `arXiv:1609.00109v1` §1.2 (L93–96) / *IEICE Trans. Fundamentals* **E101-A**(1):232–238 (2018) (`OSIZ16`).

---

## 1. Problem Statement and Main Theorem

### Problem (`LIST EDGE-COLORING RECONFIGURATION` on trees; `OSIZ16` §1.1, L66–86)

- **Input:** A finite simple tree $T = (V, E)$, a finite color set $C = \{1, \dots, k\}$ (with $k$ part of the input), a list assignment $L : E \to 2^C$, and two proper $L$-edge-colorings $f_0, f_t : E \to C$ (meaning $f(e) \in L(e)$ for every $e \in E$, and $f(e) \neq f(e')$ whenever $e$ and $e'$ share an endpoint).
- **Adjacency:** Two proper $L$-edge-colorings $f, f'$ are *adjacent* if $|\{e \in E : f(e) \neq f'(e)\}| = 1$ (single-edge recoloring). A *reconfiguration sequence* from $f_0$ to $f_t$ is a sequence $f_0, f_1, \dots, f_r = f_t$ of proper $L$-edge-colorings in which $f_{i-1}$ and $f_i$ are adjacent for every $1 \le i \le r$.
- **Question:** Does there exist a reconfiguration sequence from $f_0$ to $f_t$?

*(Note on $k$ in the primary source: in both `IKD12` and `OSIZ16`, $k$ is part of the input in `LIST EDGE-COLORING RECONFIGURATION`, with fixed-$k$ restrictions stated explicitly as "even when restricted to $k = 6$" or "for every integer $k \ge 4$." For arbitrary trees, any proper edge-coloring requires $k \ge \Delta(T)$, so unrestricted trees necessarily allow unbounded $k$.)*

### Main Theorem

> **Theorem 1.** `LIST EDGE-COLORING RECONFIGURATION` is $\mathsf{PSPACE}$-complete even when restricted to finite simple trees $T$ of radius $2$ (diameter $4$, rooted at a vertex $r$ such that every $v \in V(T) \setminus \{r\}$ has degree at most $3$), with list sizes $1 \le |L(e)| \le 4$ for every $e \in E(T)$ and $|C| < |V(T)|$ (linear in the tree size).

**Corollary (line-graph / vertex-coloring formulation).** *List vertex-coloring reconfiguration is $\mathsf{PSPACE}$-complete on claw-free block graphs consisting of a single central clique $K_d$ with at most two degree-$1$ or triangle-forming vertices attached to each clique vertex, with list sizes at most $4$.*

### Proof Overview

Membership in $\mathsf{PSPACE}$ follows immediately from Savitch's theorem (1970): a nondeterministic machine stores only the current coloring in $O(|E(T)| \log(|C| + 1))$ bits, repeatedly guesses a single edge and a new color from its list, checks properness at both endpoints, and accepts upon reaching $f_t$.

For $\mathsf{PSPACE}$-hardness, we give a linear-time many-one reduction in three stages from `CONFIGURATION-TO-EDGE` on `AND/OR` Nondeterministic Constraint Logic (`NCL`) graphs (Hearn and Demaine, *Theor. Comput. Sci.* **343**(1–2):72–96, 2005, Theorem 5):

1. **Stage 1 (`NCL` $\to$ loop-free locally protected `NCL`):** Eliminate self-loops via degree-$1$ `FREE` (min-inflow $0$) and `LOCKED` (min-inflow $2$) blue terminators, and replace every `OR` vertex by the $13$-vertex, $16$-internal-edge gadget of Hearn–Demaine (Figs. 9 and 3, with `FREE` terminators in place of self-loops), obtaining a loop-free constraint graph $G_2$ in which every `OR` vertex is *locally protected* even when arbitrary edges are allowed to be neutral.
2. **Stage 2 (loop-free locally protected `NCL` $\to$ single-bubble $2$-color oriented Subway Shuffle):** Adapt the `AND`, protected-`OR`, and `EDGE` gadgets of Brunner–Chung–Demaine–Hendrickson–Hesterberg–Suhl–Zeff (*FUN 2021*, LIPIcs / `arXiv:2003.09914v2`, §3) — omitting planarity throughways and correcting the single color typo on arc `R9 -> R7` (`P`, matching their Fig. `ss_edge_rotation_2`) — and attach a **$3$-vertex flag cycle** directly to vertex `L9` of the target edge gadget `ss_edge(e*)`. Connect all gadget entrances by a single binary tree $T_{\mathrm{ent}}$ rooted at the unique initial empty vertex $v_0$. Because every gadget satisfies a *Hermetic Leak-Closure* property (verified exhaustively), all cross-gadget excursions are finite dead-end trees, and the flag cycle can be flipped cleanly with $v_0$ empty if and only if $e^*$ can be reversed in $G_2$.
3. **Stage 3 (single-bubble $2$-color oriented Subway Shuffle $\to$ radius-$2$ tree `LECR`):** Encode each vertex $v \in V(D)$ as a color $c_v$ and each edge $e = (u \to v) \in E(D)$ as two port colors $a_e, b_e$. Every oriented edge has a $2$-color *gate* root edge $\{a_e, b_e\}$, and every token / head-side buffer has a *star-track* root edge $\{c_v\} \cup P(v, \kappa)$ with $\max(0, |P(v, \kappa)| - 1)$ leaf edges of list $P(v, \kappa)$ enforcing movement strictly along the star $K_{1, |P(v, \kappa)|}$ centered at $c_v$. Because the number of root edges is $|C| - 1$, there is always a unique unused color (the bubble), and the `LECR` reconfiguration graph of $T$ executes a faithful $3$-step subdivision of the oriented Subway Shuffle dynamics of $D$. Setting $f_t$ to agree with $f_0$ on every edge of $T$ except $15$ fixed edges of the flag cycle (whose $11$ root edges merely permute the same $11$ colors!) yields $f_0 \rightsquigarrow f_t$ if and only if $e^*$ is reversible in $G_0$, using exact step-reversal of $\sigma$ to cancel arbitrary history-dependent swaps elsewhere in $T$.

---

## 2. Stage 1: Reduction to Loop-Free Locally Protected NCL

Recall (`NCL`; Hearn–Demaine 2005, §2–§3, Theorem 5): an *`AND/OR` constraint graph* $G_0 = (V_0, E_0)$ is a finite undirected multigraph (possibly with self-loops and parallel edges) whose vertices all have degree $3$ and minimum inflow $2$, partitioned into:
- *`AND` vertices*, incident to two *red* (weight-$1$) edges and one *blue* (weight-$2$) edge; and
- *`OR` vertices*, incident to three *blue* (weight-$2$) edges.

An orientation $O$ of $E_0$ is *valid* if every vertex receives total incoming edge weight at least $2$ (a self-loop on $v$ has one head and one tail at $v$, contributing its weight to $v$ in both orientations). A legal move reverses the orientation of a single edge while preserving validity. Given $(G_0, O_0, e^*)$ with $O_0$ valid and $e^* \in E_0$, `CONFIGURATION-TO-EDGE` asks whether some valid orientation $O$ reachable from $O_0$ assigns $e^*$ the opposite orientation from $O_0$. This problem is $\mathsf{PSPACE}$-complete (Hearn–Demaine 2005, Theorem 5; see also Theorem 12 for simple planar $3$-connected `AND/OR` graphs).

**Trivial self-loop target:** If $e^*$ is a self-loop in $G_0$, reversing $e^*$ leaves every vertex's in-weight unchanged, so the instance is trivially YES. Output the $5$-vertex radius-$2$ tree with root $r$, paths $r - w_1 - z_1$ and $r - w_2 - z_2$, lists $L(rw_1) = L(w_2z_2) = \{1\}$ and $L(w_1z_1) = L(rw_2) = \{2\}$, and $f_0 = f_t$.

Otherwise $e^*$ has two distinct endpoints. Perform two linear-time transformations:

### Step 1a: Eliminating self-loops

For each self-loop $\ell \in E_0$ at a vertex $v$ (necessarily $\ell \neq e^*$), let $b \in E_0$ be the unique other edge incident to $v$; since $\deg(v) = 3$, $b$ connects $v$ to some $w \neq v$ and has weight $2$ (blue).
- If $v$ is an `OR` vertex ($\ell$ is blue, weight $2$): $\ell$ contributes $2$ to $v$ in every orientation, so $v$'s constraint holds unconditionally. Delete $\ell$ and make $v$ a degree-$1$ *`FREE`* vertex with minimum inflow $0$.
- If $v$ is an `AND` vertex ($\ell$ is red, weight $1$): $\ell$ contributes $1$ to $v$ in every orientation, so $v$'s constraint holds if and only if $b$ is oriented into $v$ ($w \to v$). Delete $\ell$ and make $v$ a degree-$1$ *`LOCKED`* vertex with minimum inflow $2$ (so $b$ must point into $v$ in every valid orientation).

Call the resulting loop-free constraint multigraph $G_1$ (with restricted valid initial orientation $O_1'$). Because self-loops can be reversed freely without affecting any vertex's validity, $e^*$ is reversible from $O_0$ in $G_0$ if and only if $e^*$ is reversible from $O_1'$ in $G_1$.

### Step 1b: Replacing every `OR` vertex by the simple protected-`OR` gadget

Define the $13$-vertex constraint gadget $\mathcal{P}_{\mathrm{OR}}$ (combining Hearn–Demaine 2005, Figs. 9 and 3, with `FREE` degree-$1$ terminators $u_L, u_R$ replacing the two blue self-loops):
- **Vertices ($13$):** nine `AND` vertices `aT, aL1, aR1, aL2, aR2, cL1, cL2, cR1, cR2` (min-inflow $2$); two `OR` vertices `o1, o2` (min-inflow $2$); two `FREE` vertices `uL, uR` (min-inflow $0$).
- **$3$ external blue (weight-$2$) edges** (replacing the three incident edges of an `OR` vertex, attaching to `cL1`, `cR1`, `aT` respectively):
  `A = (xA, cL1, 2)`, `B = (xB, cR1, 2)`, `C = (xC, aT, 2)`.
- **$16$ internal edges** `(name, u, v, weight)` (default bit `0` denotes $u \to v$; bit `1` denotes $v \to u$):
  - Red (weight $1$): `rTL=(aL1,aT)`, `rTR=(aR1,aT)`, `rL=(aL2,aL1)`, `rR=(aR2,aR1)`, `rLA=(cL1,aL2)`, `rRB=(cR1,aR2)`, `eEL=(cL2,cL1)`, `eER=(cR2,cR1)`, `eFL=(cL2,cR2)`.
  - Blue (weight $2$): `eI=(aL1,o1)`, `eD=(aL2,o1)`, `eG=(aR1,o2)`, `eF=(aR2,o2)`, `eE=(o1,o2)`, `dL=(uL,cL2)`, `dR=(uR,cR2)`.
- **Designated protected edge pairs:** `(eI, eD)` at `o1` (with middle unprotected edge `eE`), and `(eG, eF)` at `o2` (with middle unprotected edge `eE`).

**Lemma 1 (Protected-`OR` replacement).**
1. $\mathcal{P}_{\mathrm{OR}}$ is simple (no self-loops or parallel edges), and every vertex has valid type/degree/weights.
2. Among all $2^{19} = 524{,}288$ orientations of the $19$ edges of $\mathcal{P}_{\mathrm{OR}}$, exactly $1{,}632$ satisfy the minimum-inflow constraints at all $13$ vertices.
3. Writing $(b_A, b_B, b_C) \in \{0, 1\}^3$ with $0 =$ inward (into $\mathcal{P}_{\mathrm{OR}}$) and $1 =$ outward, the valid orientations project onto precisely the $7$ triples $\{0, 1\}^3 \setminus \{(1, 1, 1)\}$ (with fiber sizes $1152, 120, 160, 10, 160, 10, 20$ respectively).
4. Each of the $7$ fibers is *internally connected* under single-edge flips of the $16$ internal edges (keeping $A, B, C$ fixed), and every pair of Hamming-adjacent triples in $\{0, 1\}^3 \setminus \{(1, 1, 1)\}$ admits at least one valid single-edge flip bridging their fibers. One explicit canonical valid orientation per triple (listing only internal edges oriented $v \to u$, bit $1$; all others $u \to v$, bit $0$) is:

| $(b_A, b_B, b_C)$ | Reversed internal edges (bit $1$, i.e. $v \to u$) |
|---|---|
| `(0, 0, 0)` | `rL, rR, eI, eG` |
| `(0, 0, 1)` | `rL, rR, eI, eG` |
| `(0, 1, 0)` | `rTR, rL, eI, eF, rRB` |
| `(0, 1, 1)` | `rL, eI, eG, eF, rRB` |
| `(1, 0, 0)` | `rTL, rR, eD, eG, rLA` |
| `(1, 0, 1)` | `rR, eI, eD, eG, eE, rLA` |
| `(1, 1, 0)` | `rTL, rTR, eD, eF, rLA, rRB` |

5. *(Local neutral-safe protection.)* Suppose each edge is allowed three states: $u \to v$ (contributing $w$ to $v$, $0$ to $u$), $v \to u$ (contributing $w$ to $u$, $0$ to $v$), or *neutral* (contributing $0$ to both). In *every* ternary assignment satisfying `in(aL1) >= 2` and `in(aL2) >= 2`, edges `eI` and `eD` are **not** both directed into `o1`. Symmetrically, if `in(aR1) >= 2` and `in(aR2) >= 2`, then `eG` and `eF` are **not** both directed into `o2`.

*Proof.* Parts (1)–(4) are finite checks verified exhaustively by `verify.py` (`[1/4]`). For part (5), if `eI` points into `o1` (away from `aL1`), then `aL1` receives $0$ from `eI`, so `in(aL1) >= 2` forces `rL` (weight $1$) to point into `aL1` (and `rTL` into `aL1`). If `eD` also points into `o1` (away from `aL2`), then `in(aL2) >= 2` forces `rL` to point into `aL2`. A single edge `rL` (even if neutral) cannot simultaneously point into `aL1` and into `aL2`, contradiction. The proof for `o2` uses `rR` identically. (Also cross-checked over all $3^5 = 243$ ternary assignments of each $5$-edge neighborhood in `verify.py`.) $\square$

Replace every `OR` vertex of $G_1$ by a fresh copy of $\mathcal{P}_{\mathrm{OR}}$ initialized to the canonical orientation matching its three incident edges in $O_1'$, yielding a loop-free constraint multigraph $G_2$ with valid initial orientation $O_1$ (keeping $e^*$ intact; $|V(G_2)| \le 13|V_0|$, $|E(G_2)| \le |E_0| + 16|V_0|$). Note that parallel edges between distinct `AND` vertices (if any existed in $G_0$) remain harmlessly distinct edges between distinct vertices; no self-loops exist because every edge of $G_1$ had distinct endpoints and the three attachments `cL1, cR1, aT` of $\mathcal{P}_{\mathrm{OR}}$ are distinct. Every vertex of $G_2$ has one of four types: `AND`, `POR` (protected `OR`, with ordered incident blue edges `(e_L, e_T, e_R)` where `(e_L, e_R)` is the locally protected pair), `FREE`, or `LOCKED`.

By Lemma 1(3)–(4), $e^*$ is reversible from $O_1'$ in $G_1$ if and only if $e^*$ is reversible from $O_1$ in $G_2$: any flip of an external edge $e$ in $G_1$ is simulated in $G_2$ by first independently reconfiguring the disjoint internal edges of the gadget(s) at the endpoint(s) of $e$ along their connected fibers to reach a bridging state, then flipping $e$; conversely, restricting any valid sequence in $G_2$ to $E(G_1)$ and omitting internal flips stays valid in $G_1$ because fiber `(1, 1, 1)` is empty.

---

## 3. Stage 2: Single-Bubble 2-Color Oriented Subway Shuffle

### 3.1 Model

An instance of *single-bubble $2$-color oriented Subway Shuffle* (`OSS`) consists of a finite simple undirected graph $D = (V_D, E_D)$, a fixed edge-color assignment $\gamma : E_D \to \{\mathrm{O}, \mathrm{P}\}$ (orange and purple), and configurations $(\chi, \vec{d}, b)$ where:
- $b \in V_D$ is the unique empty vertex (the *bubble*),
- $\chi : V_D \setminus \{b\} \to \{\mathrm{O}, \mathrm{P}\}$ assigns one colored token to each occupied vertex, and
- $\vec{d}$ assigns an orientation to every edge $e \in E_D$.

A *legal move* (*pull* $(x \to b)$) selects an edge $e = \{x, b\} \in E_D$ that is currently oriented $x \to b$ with $\chi(x) = \gamma(e)$, moves the token from $x$ to $b$ (so the new bubble is $x$ and $\chi'(b) = \gamma(e)$), and flips $e$'s orientation to $b \to x$. Every legal move is immediately reversible via pull $(b \to x)$, so the configuration space forms a simple undirected graph $\mathcal{R}(D)$.

### 3.2 Connector-Box Convention

An *oriented connector box* is an ordered pair of distinct vertices $(l, r)$ joined by a shared $\mathrm{O}$-colored edge $e_{lr} = \{l, r\}$. At rest, every connector box occupies one of three states $(\chi(l), \chi(r), \text{dir}(e_{lr}))$:
$$S_{\mathrm{IN}} := (\mathrm{P}, \mathrm{O},\, r \to l), \qquad S_{\mathrm{OUT}} := (\mathrm{O}, \mathrm{P},\, l \to r), \qquad S_{\mathrm{LOCK}} := (\mathrm{O}, \mathrm{O},\, l \to r).$$
Intuitively, $S_{\mathrm{IN}}$ means the edge points into the adjacent vertex gadget and is *unlocked*; $S_{\mathrm{OUT}}$ means either the edge does not point into the vertex gadget (points away or is neutral) or is *locked in mode A*; $S_{\mathrm{LOCK}}$ means the edge points into the vertex gadget and is *locked in mode B*.

Every gadget below is a simple graph with pairwise vertex-disjoint connector boxes and a designated set of degree-$1$ *entrance* vertices (disjoint from all boxes). Whenever a gadget is at rest, every entrance vertex holds token $\mathrm{O}$ and its unique incident arc is oriented *into* the entrance (even for the two entrances `ET` in `ss_or` and `FEB` in `ss_edge_win` whose unique incident arc is colored $\mathrm{P}$).

### 3.3 The Four Explicit Gadgets

1. **`ss_edge`** ($25$ vertices incl. $5$ entrances `E1..E5`; $30$ arcs; adapted from `arXiv:2003.09914v2` Fig. 2 with the `exit` throughway omitted and arc `R9 -> R7` colored `P`):
   - *Vertices:* `L0, R0, L1, E1, L2, R2, L3, E2, L4, R4, L5, R5, L6, E3, R6, L7, R7, L8, E4, L9, R9, L10, E5, L11, R11`.
   - *Oriented connector boxes:* box $0$ (top) $= (\mathrm{L0}, \mathrm{R0})$; box $1$ (bottom) $= (\mathrm{R11}, \mathrm{L11})$.
   - *Initial state $P_0$ (`DOWN`, box $0 = S_{\mathrm{OUT}}$, box $1 = S_{\mathrm{IN}}$) — arcs `(tail -> head, color)`:*
     `(L0->R0,O)`, `(L1->L0,P)`, `(R0->R2,P)`, `(L1->E1,O)`, `(L2->L1,P)`, `(L2->R2,O)`, `(L3->L2,P)`, `(R2->R4,P)`, `(L3->E2,O)`, `(L4->L3,P)`, `(R4->L4,P)`, `(L4->L5,O)`, `(R5->R4,O)`, `(R5->L5,P)`, `(L5->L6,P)`, `(R6->R5,P)`, `(L6->E3,O)`, `(L6->L7,P)`, `(R7->R6,P)`, `(R7->L7,O)`, `(L7->L8,P)`, `(R9->R7,P)`, `(L8->E4,O)`, `(L8->L9,P)`, `(R9->L9,O)`, `(L9->L10,P)`, `(R11->R9,P)`, `(L10->E5,O)`, `(L10->L11,P)`, `(L11->R11,O)`.
   - *Initial tokens at $P_0$:* `P` on `R0, R2, R4, L5, R6, L7, L9, R11`; `O` on all other $17$ vertices (incl. `E1..E5`).
   - *States $P_0, P_1, P_2, P_3, P_4, P_5$:* obtained sequentially from $P_0$ by applying the five entrance trips:
     - $P_0 \xrightarrow{\mathrm{E5}} P_1$: `L10->E5, L9->L10, R9->L9, R11->R9, L11->R11, L10->L11, E5->L10`
     - $P_1 \xrightarrow{\mathrm{E4}} P_2$: `L8->E4, L7->L8, R7->L7, R9->R7, L9->R9, L8->L9, E4->L8`
     - $P_2 \xrightarrow{\mathrm{E3}} P_3$: `L6->E3, L5->L6, L4->L5, R4->L4, R5->R4, R6->R5, R7->R6, L7->R7, L6->L7, E3->L6`
     - $P_3 \xrightarrow{\mathrm{E2}} P_4$: `L3->E2, L4->L3, L5->L4, R5->L5, R4->R5, R2->R4, L2->R2, L3->L2, E2->L3`
     - $P_4 \xrightarrow{\mathrm{E1}} P_5$: `L1->E1, L2->L1, R2->L2, R0->R2, L0->R0, L1->L0, E1->L1`
     Here $P_0$ represents `DOWN` (box $0 \to$ box $1$), $P_1, \dots, P_4$ represent *neutral* (both boxes $S_{\mathrm{OUT}}$), and $P_5$ represents `UP` (box $1 \to$ box $0$, box $0 = S_{\mathrm{IN}}$, box $1 = S_{\mathrm{OUT}}$). Note `L9` holds `O` solely in $P_1$ and `P` in $P_0, P_2, P_3, P_4, P_5$.
   - *Locked resting states:* $P_{0,\mathrm{lA}}$ and $P_{0,\mathrm{lB}}$ overwrite box $1$ of $P_0$ to $S_{\mathrm{OUT}}$ and $S_{\mathrm{LOCK}}$, respectively; $P_{5,\mathrm{lA}}$ and $P_{5,\mathrm{lB}}$ overwrite box $0$ of $P_5$ to $S_{\mathrm{OUT}}$ and $S_{\mathrm{LOCK}}$, respectively.

2. **`ss_edge_win`** ($29$ vertices incl. $6$ entrances `E1..E5, FEB`; $35$ arcs):
   - Obtained from `ss_edge` by adding $3$ cycle vertices `FA, FB, FD`, $1$ entrance `FEB`, and $5$ arcs:
     `e1=(L9->FD,O)`, `e2=(FA->L9,O)`, `e3=(FB->FA,P)`, `e4=(FD->FB,O)`, `(FD->FEB,P)`,
     with initial (unflipped, `flag = 0`) tokens `FA=O, FB=P, FD=P, FEB=O`.
   - Note that `L9` is incident to $3$ orange arcs (`R9->L9`, `L9->FD`, `FA->L9`) and $2$ purple arcs (`L8->L9`, `L9->L10`); every other non-entrance vertex of `ss_edge_win` (and of `ss_edge`, `ss_and`, `ss_or`) is incident to at most $2$ arcs of each color.
   - Its $12$ unlocked resting states are $(P_i, \mathrm{fl})$ for $i \in \{0,\dots,5\}$ and $\mathrm{fl} \in \{0, 1\}$, where $\mathrm{fl} = 1$ differs from $\mathrm{fl} = 0$ solely by reversing the $4$ arcs `e1, e2, e3, e4` and setting `FA=P, FB=O` (`FD` stays `P`, `L9` stays unchanged). Specifically, from $(P_1, 0)$ (where `L9=O`), the `FEB` trip $\tau_2^{\mathrm{OSS}}$:
     `FD->FEB, L9->FD, FA->L9, FB->FA, FD->FB, FEB->FD`
     reaches $(P_1, 1)$. (Its $8$ locked resting states are $(P_0, \mathrm{fl})_{\mathrm{lA/lB}}$ and $(P_5, \mathrm{fl})_{\mathrm{lA/lB}}$.)

3. **`ss_and`** ($8$ vertices incl. $1$ entrance `EA`; $8$ arcs; from `arXiv:2003.09914v2` Fig. 4):
   - *Vertices:* `LT, LB, M, RT, RB, BL, BR, EA`.
   - *Oriented connector boxes:* box $0$ (`L_red`) $= (\mathrm{LB}, \mathrm{LT})$; box $1$ (`R_red`) $= (\mathrm{RT}, \mathrm{RB})$; box $2$ (`B_blue`) $= (\mathrm{BL}, \mathrm{BR})$.
   - *State `lockB` (all three inward, blue locked in mode B):* arcs `(LT->LB,O)`, `(M->LT,P)`, `(RT->M,P)`, `(RB->RT,O)`, `(BL->BR,O)`, `(LB->BL,P)`, `(BR->RB,O)`, `(M->EA,O)`; tokens `P` on `LB, RT`, and `O` on `LT, M, RB, BL, BR, EA`. Box states: `(S_IN, S_IN, S_LOCK)`.
   - *State `lockLR` (all three inward, `L_red` locked in mode A, `R_red` locked in mode B):* obtained from `lockB` via the `EA` trip `M->EA, RT->M, RB->RT, BR->RB, BL->BR, LB->BL, LT->LB, M->LT, EA->M`. Box states: `(S_OUT, S_LOCK, S_IN)`.
   - *Valid resting configurations ($6$ total):* `lockB` with each unlocked box in $\{0, 1\}$ independently set to $S_{\mathrm{IN}}$ or $S_{\mathrm{OUT}}$ ($4$ configs), plus `lockLR` with unlocked box $2$ set to $S_{\mathrm{IN}}$ or $S_{\mathrm{OUT}}$ ($2$ configs).

4. **`ss_or`** ($20$ vertices incl. $3$ entrances `ET, EL, ER`; $24$ arcs; from `arXiv:2003.09914v2` Fig. 5):
   - *Vertices:* `TL, TR, U1, ET, ML, MR, L0, L1, A, B, C, D, R0, R1, BL0, EL, BL1, BR1, BR0, ER`.
   - *Oriented connector boxes:* box $0$ (`L`, protected) $= (\mathrm{L1}, \mathrm{L0})$; box $1$ (`T`, unprotected) $= (\mathrm{TR}, \mathrm{TL})$; box $2$ (`R`, protected) $= (\mathrm{R1}, \mathrm{R0})$.
   - *Base state $S_1$ (`L` locked in mode A, `T = S_IN`, `R = S_OUT`):* arcs `(TL->TR,O)`, `(U1->TL,O)`, `(TR->MR,P)`, `(U1->ET,P)`, `(ML->U1,O)`, `(MR->ML,P)`, `(B->ML,P)`, `(MR->C,O)`, `(L1->L0,O)`, `(A->L1,P)`, `(B->A,O)`, `(C->B,O)`, `(D->C,P)`, `(D->R0,O)`, `(R1->R0,O)`, `(L0->BL0,P)`, `(BL1->A,P)`, `(BR1->D,O)`, `(R1->BR0,P)`, `(BL0->EL,O)`, `(BL0->BL1,P)`, `(BL1->BR1,O)`, `(BR0->BR1,P)`, `(BR0->ER,O)`; tokens `P` on `TR, U1, L0, A, B, D, R0`, and `O` on all other $13$ vertices (incl. `ET, EL, ER`).
   - *Base states $S_2, S_3, S_4, S_5$:* obtained by sequential entrance trips:
     - $S_1 \xrightarrow{\mathrm{ET}} S_2$: `U1->ET, ML->U1, B->ML, C->B, MR->C, TR->MR, TL->TR, U1->TL, ET->U1` (boxes: `S_OUT, S_LOCK, S_OUT`; locked $\{0, 1\}$).
     - $S_2 \xrightarrow{\mathrm{EL}} S_3$: `BL0->EL, L0->BL0, L1->L0, A->L1, B->A, ML->B, MR->ML, C->MR, D->C, BR1->D, BL1->BR1, BL0->BL1, EL->BL0` (boxes: `S_IN, S_LOCK, S_OUT`; locked $\{1\}$).
     - Overwrite boxes of $S_3$ to `(S_OUT, S_LOCK, S_IN)`, then $S_3 \xrightarrow{\mathrm{ER}} S_4$: `BR0->ER, R1->BR0, R0->R1, D->R0, C->D, MR->C, ML->MR, B->ML, A->B, BL1->A, BR1->BL1, BR0->BR1, ER->BR0` (boxes: `S_OUT, S_LOCK, S_LOCK`; locked $\{1, 2\}$).
     - $S_4 \xrightarrow{\mathrm{ET}} S_5$: `U1->ET, TL->U1, TR->TL, MR->TR, C->MR, B->C, ML->B, U1->ML, ET->U1` (boxes: `S_OUT, S_IN, S_LOCK`; locked $\{2\}$).
   - *Locked box sets and modes:* $S_1: \{0:\text{A}\}$; $S_2: \{0:\text{A}, 1:\text{B}\}$; $S_3: \{1:\text{B}\}$; $S_4: \{1:\text{B}, 2:\text{B}\}$; $S_5: \{2:\text{B}\}$, where mode A is $S_{\mathrm{OUT}}$ and mode B is $S_{\mathrm{LOCK}}$.
   - *Valid protected resting configurations ($9$ total):* for each $k \in \{1,\dots,5\}$, assign each unlocked box independently to $S_{\mathrm{IN}}$ or $S_{\mathrm{OUT}}$, excluding assignments where both box $0$ (`L`) and box $2$ (`R`) are inward (either locked or $S_{\mathrm{IN}}$): counts are $2 + 1 + 3 + 1 + 2 = 9$.

### 3.4 Exact Gadget Specifications and Hermetic Leak-Closure

For any isolated gadget $H$ in a valid resting state $s$ and any entrance $e_0$ of $H$, a *single trip* from $(s, e_0)$ sets $e_0$ empty and explores all legal `OSS` moves in $H$, stopping whenever the bubble reaches any entrance vertex again after $\ge 1$ move.

For any gadget $H$ in a valid resting state $s$, any connector box $b = (l, r)$ of $H$ with shared edge $e_{lr}$, either side $v_{\mathrm{in}} \in \{l, r\}$ (with opposite vertex $v_{\mathrm{oth}}$), and every choice of token $\chi(v_{\mathrm{oth}}) \in \{\mathrm{O}, \mathrm{P}\}$ and orientation of $e_{lr}$ (allowing pulls from $v_{\mathrm{oth}}$, since the neighboring gadget across $b$ may have modified $v_{\mathrm{oth}}$ and $\text{dir}(e_{lr})$), the *leak-closure* from $(s, b, v_{\mathrm{in}}, \chi(v_{\mathrm{oth}}), \text{dir}(e_{lr}))$ sets $v_{\mathrm{in}}$ empty, forbids crossing $e_{lr}$, and for each non-$e_{lr}$ incident arc $e_0 = (y \to v_{\mathrm{in}})$ of $H$ with $\chi(y) = \gamma(e_0)$, executes the pull $(y \to v_{\mathrm{in}})$ to state $s_1$ and explores all subsequent legal `OSS` moves in $H \setminus \{e_{lr}\}$ (including crossing $e_{l'r'}$ for all *other* boxes $b' \neq b$ of $H$!). We say $H$ satisfies *Hermetic Leak-Closure* if for every valid resting state $s$, every $(b, v_{\mathrm{in}}, \chi(v_{\mathrm{oth}}), \text{dir}(e_{lr}))$, and every such entering arc $e_0$, deleting the single backtracking edge $(s_1, s_0)$ across $e_0$ leaves a finite **tree** $K$ of states in which no move reaches any entrance vertex of $H$ and no move reaches either vertex of $\{l, r\}$; it is *box-isolated* if in addition the bubble never visits any vertex of any other box $b' \neq b$ during $K$.

**Lemma 2 (Isolated transitions, entrance invariant, and Hermetic Leak-Closure).**
1. *(No cross-entrance exits & entrance-arc invariant.)* For every $H \in \{\text{ss\_edge}, \text{ss\_edge\_win}, \text{ss\_and}, \text{ss\_or}\}$, every valid resting state $s$ of $H$, and every entrance $e_0$ of $H$, a single trip from $(s, e_0)$ never reaches any entrance $e_1 \neq e_0$; at every intermediate (non-entrance) state visited, $e_0$'s unique incident arc points *into* $H$ (away from $e_0$) and every other entrance's unique incident arc points *out* of $H$ (into that entrance); and whenever it returns to $e_0$ (after restoring token $\mathrm{O}$ on $e_0$), $H$ is either back in $s$ or in a single exact neighbor $s'$ specified below.
2. *(Exact single-trip transition tables.)*
   - **`ss_edge`:** The $6$ unlocked states form the path $P_0 \stackrel{\mathrm{E5}}{\longleftrightarrow} P_1 \stackrel{\mathrm{E4}}{\longleftrightarrow} P_2 \stackrel{\mathrm{E3}}{\longleftrightarrow} P_3 \stackrel{\mathrm{E2}}{\longleftrightarrow} P_4 \stackrel{\mathrm{E1}}{\longleftrightarrow} P_5$. All $4$ locked states $P_{0,\mathrm{lA}}, P_{0,\mathrm{lB}}, P_{5,\mathrm{lA}}, P_{5,\mathrm{lB}}$ are completely frozen (zero non-trivial single trips).
   - **`ss_edge_win`:** The $12$ unlocked states form the exact H-graph with two paths $(P_0, \mathrm{fl}) \stackrel{\mathrm{E5}}{\longleftrightarrow} \cdots \stackrel{\mathrm{E1}}{\longleftrightarrow} (P_5, \mathrm{fl})$ ($\mathrm{fl} \in \{0, 1\}$) joined by the single rung $(P_1, 0) \stackrel{\mathrm{FEB}}{\longleftrightarrow} (P_1, 1)$. All $8$ locked states are completely frozen.
   - **`ss_and`:** `EA` switches `lockB` $\leftrightarrow$ `lockLR` if and only if all $3$ boxes represent inward edges (both unlocked boxes equal $S_{\mathrm{IN}}$ in `lockB`, or unlocked box $2$ equals $S_{\mathrm{IN}}$ in `lockLR`); in the remaining $4$ valid configurations `ss_and` is completely frozen.
   - **`ss_or`:** Among the $9$ valid protected configurations, the exact single-trip transitions are: $S_1 \stackrel{\mathrm{ET}}{\longleftrightarrow} S_2$ (when box $1$ is $S_{\mathrm{IN}}$ in $S_1$; always from $S_2$), $S_2 \stackrel{\mathrm{EL}}{\longleftrightarrow} S_3$ (always from $S_2$; when box $0$ is $S_{\mathrm{IN}}$ in $S_3$), $S_3 \stackrel{\mathrm{ER}}{\longleftrightarrow} S_4$ (when box $2$ is $S_{\mathrm{IN}}$ in $S_3$; always from $S_4$), and $S_4 \stackrel{\mathrm{ET}}{\longleftrightarrow} S_5$ (always from $S_4$; when box $1$ is $S_{\mathrm{IN}}$ in $S_5$). Every transition preserves the inward/outward status of all three boxes and writes the exact locked/unlocked box states of the destination mode.
3. *(Hermetic Leak-Closure.)* All four gadgets satisfy Hermetic Leak-Closure across all valid resting states ($10$ for `ss_edge`, $20$ for `ss_edge_win`, $6$ for `ss_and`, $9$ for `ss_or`). Furthermore, `ss_edge` and `ss_edge_win` are **box-isolated** (only $4$ of $40$ `(state, box, side)` entries are non-empty for `ss_edge`, of tree sizes $2, 6, 6, 6$; only $8$ of $80$ for `ss_edge_win`, of tree sizes $4, 2, 6, 6, 6, 6, 6, 6$; none ever hits the opposite box).

*Proof.* Every claim is a finite exhaustive graph traversal verified directly by `verify.py` (`[2/4]`). $\square$

### 3.5 Global Assembly of $D$ and Correctness of Stage 2

Given $(G_2, O_1, e^*)$ from Stage 1 (with $e^*$ oriented $u^* \to v^*$ in $O_1$):
1. For each edge $e = (x \to y)$ of $G_2$, instantiate a fresh copy $H_e$ of `ss_edge` (or `ss_edge_win` if $e = e^*$) in state $P_0$ (resp. $(P_0, 0)$), assigning box $0 = (\mathrm{L0}, \mathrm{R0})$ to the incidence $(e, x)$ and box $1 = (\mathrm{R11}, \mathrm{L11})$ to the incidence $(e, y)$.
2. For each `AND` vertex $v$ with ordered incident edges $(e_L, e_R, e_B)$, instantiate a fresh copy $H_v$ of `ss_and` and identify its oriented boxes $0, 1, 2$ vertex-for-vertex (and shared $\mathrm{O}$-edge) with the boxes of $e_L, e_R, e_B$ at $v$. If $e_B$ enters $v$ in $O_1$, initialize $H_v$ in `lockB` (overwriting $e_B$'s box at $v$ to $S_{\mathrm{LOCK}}$, and setting boxes $0, 1$ to $S_{\mathrm{IN}}$ or $S_{\mathrm{OUT}}$ matching $O_1$); otherwise both $e_L, e_R$ enter $v$, and initialize $H_v$ in `lockLR` (overwriting $e_L$'s box to $S_{\mathrm{OUT}}$, $e_R$'s box to $S_{\mathrm{LOCK}}$, and box $2$ to $S_{\mathrm{OUT}}$).
3. For each `POR` vertex $v$ with ordered incident edges $(e_L, e_T, e_R)$ (`(e_L, e_R)` locally protected), instantiate a fresh copy $H_v$ of `ss_or` and identify its oriented boxes $0, 1, 2$ with the boxes of $e_L, e_T, e_R$ at $v$. Initialize $H_v$ in $S_3$ if $e_T$ enters $v$, else $S_1$ if $e_L$ enters $v$, else $S_5$ (in which case $e_R$ enters $v$), overwriting the locked box accordingly and setting unlocked boxes to $S_{\mathrm{IN}}/S_{\mathrm{OUT}}$ matching $O_1$. (By Lemma 1(5), $e_L$ and $e_R$ do not both enter $v$.)
4. For each `FREE` vertex $v$ (degree $1$, incident to $e$), leave $H_e$'s box at $v$ unattached. For each `LOCKED` vertex $v$ (degree $1$, incident to $e$, which enters $v$ in $O_1$), leave $H_e$'s box at $v$ unattached and overwrite it to $S_{\mathrm{LOCK}}$.
5. Let $E_{\mathrm{ent}}$ be the set of all gadget entrance vertices ($|E_{\mathrm{ent}}| = 5|E(G_2)| + 1 + |V_{\mathrm{AND}}| + 3|V_{\mathrm{POR}}| \ge 6$). Connect $E_{\mathrm{ent}}$ as the leaves of a full rooted binary tree $T_{\mathrm{ent}}$ with root $v_0$ ($|E_{\mathrm{ent}}| - 1$ fresh internal vertices, every internal vertex having $2$ children), coloring all edges of $T_{\mathrm{ent}}$ orange ($\mathrm{O}$), orienting all edges of $T_{\mathrm{ent}}$ toward $v_0$, placing token $\mathrm{O}$ on every vertex of $V(T_{\mathrm{ent}}) \setminus \{v_0\}$, and leaving $v_0$ empty.

Check simplicity and per-color degrees of $D$: because $G_2$ is loop-free and the three boxes of each vertex gadget are pairwise disjoint (and every box vertex has $1$ shared $\mathrm{O}$-edge + $1$ internal $\mathrm{P}$-edge in $H_e$, and $1$ shared $\mathrm{O}$-edge + $1$ internal edge in $H_v$), $D$ is a finite simple graph (even if $G_2$ has parallel edges between distinct vertices!), every shared box vertex has at most $2$ incident edges of each color, every entrance has $1$ gadget edge + $1$ $\mathrm{O}$-edge in $T_{\mathrm{ent}}$ (at most $2$ per color), every internal vertex of $T_{\mathrm{ent}}$ has at most $3$ $\mathrm{O}$-edges and $0$ $\mathrm{P}$-edges, and `L9` of $H_{e^*}$ has $3$ $\mathrm{O}$-edges and $2$ $\mathrm{P}$-edges. Thus every vertex $v \in V_D$ satisfies
$$|\{e \in E_D : v \in e,\; \gamma(e) = \kappa\}| \le 3 \qquad \forall \kappa \in \{\mathrm{O}, \mathrm{P}\}.$$
Furthermore $|V_D|, |E_D| = O(|V_0|)$.

Call a global `OSS` configuration *valid resting* if:
- the bubble lies at some $b \in V(T_{\mathrm{ent}})$, every edge of $T_{\mathrm{ent}}$ points toward $b$, and every vertex of $V(T_{\mathrm{ent}}) \setminus \{b\}$ holds $\mathrm{O}$;
- every $H_e$ is in a state $P_{i(e)}$ (with $i(e^*) \in \{0,\dots,5\}$ and $\mathrm{fl} \in \{0, 1\}$ for $H_{e^*}$), defining a ternary orientation $N(e)$ (`DOWN` if $i=0$, `UP` if $i=5$, *neutral* if $i \in \{1,2,3,4\}$);
- each $H_v$ is in one of its valid resting modes (`lockB`/`lockLR` for `AND`, $S_1..S_5$ for `POR`), every edge in $H_v$'s locked set has $N(e)$ pointing into $v$ (hence $i(e) \in \{0, 5\}$) and its shared box in $H_v$'s specified locking mode (mode A or B), every `LOCKED` vertex's incident edge has $i(e) = 0$ and its unattached box equal to $S_{\mathrm{LOCK}}$, and every unlocked box of every $H_e$ equals $S_{\mathrm{IN}}$ if $N(e)$ points into that endpoint and $S_{\mathrm{OUT}}$ otherwise.

Note that in every valid resting configuration, every `AND`, `POR`, and `LOCKED` vertex receives incoming weight $\ge 2$ from its locked incident edges alone (so $N$ is a valid ternary orientation of $G_2$), and by Lemma 1(5) every `POR` vertex automatically satisfies its protection constraint under $N$.

Let $\mathcal{M} \subseteq \mathcal{R}(D)$ be the subgraph whose vertices consist of all valid resting configurations together with all *single-active* configurations obtained by taking a valid resting configuration with bubble at an entrance $e_0$ of a single gadget $G_0$ and executing moves strictly inside $G_0$ (without returning to an entrance), keeping all edges of $D$ outside $G_0$ (and all non-box vertices outside $G_0$) fixed; edges of $\mathcal{M}$ are the `OSS` moves along $T_{\mathrm{ent}}$ (between valid resting states) and inside the active gadget $G_0$. By Lemma 2(1)–(2), moving along $T_{\mathrm{ent}}$ keeps configurations valid resting, and every single trip inside $G_0$ that returns to an entrance returns to $e_0$ and yields a valid resting configuration.

**Lemma 3 (Branching-tree attachment).** *Let $\mathcal{C}$ be the connected component of the initial `OSS` configuration $s_{\mathrm{init}}$ in $\mathcal{R}(D)$. Every edge of $\mathcal{R}(D)$ incident to a vertex $s \in V(\mathcal{M})$ that is not in $E(\mathcal{M})$ lies in a finite tree $K$ of $\mathcal{R}(D) - E(\mathcal{M})$ meeting $V(\mathcal{M})$ solely at $s$ (and disjoint from all trees attached at other edges out of $V(\mathcal{M})$). Consequently, any simple path in $\mathcal{R}(D)$ between two valid resting configurations lies entirely inside $\mathcal{M}$.*

*Proof.* Let $s \in V(\mathcal{M})$. If $s$ is valid resting (bubble $b \in V(T_{\mathrm{ent}})$), every legal move from $s$ either pulls along $T_{\mathrm{ent}}$ or (when $b \in E_{\mathrm{ent}}$) pulls along the unique entrance arc into the attached gadget $G_0$; both stay in $\mathcal{M}$.

Thus suppose $s \in V(\mathcal{M})$ is single-active with active gadget $G_0$ entered via $e_0$. By Lemma 2(1), $e_0$'s entrance arc is the **unique** entrance arc in all of $D$ pointing away from $T_{\mathrm{ent}}$, and the bubble of $s$ is at a non-entrance vertex $v_{\mathrm{in}} \in V(G_0)$. Any legal move from $s$ not in $E(\mathcal{M})$ must occur when $v_{\mathrm{in}}$ belongs to a connector box $b_1$ shared between $G_0$ and a neighboring gadget $H_1 \neq G_0$, and must pull along a non-$b_1$ arc $a_1$ of $H_1$.
- **Case 1 ($G_0$ is a vertex gadget, $H_1$ is an edge gadget):** Since $H_1$ is at its valid resting state (up to modifications of $b_1$'s opposite vertex and shared edge by $G_0$), Lemma 2(3) gives a finite tree $K_1$ of states reached from $(s, a_1)$ inside $H_1 \setminus \{e_{b_1}\}$ that never hits any entrance of $H_1$, never hits either vertex of $b_1$, and (by box-isolation) never hits $H_1$'s opposite box. Hence *no* move of $\mathcal{R}(D)$ leaves $K_1$ except the single edge back to $s$ across $a_1$.
- **Case 2 ($G_0$ is an edge gadget, $H_1$ is a vertex gadget):** By Lemma 2(3), stepping across $a_1$ enters a finite tree $K_1$ of states varying only inside $H_1 \setminus \{e_{b_1}\}$ (including shared edges of the other boxes $b_2 \neq b_1$ of $H_1$), never hitting any entrance of $H_1$ or either vertex of $b_1$. The only edges of $\mathcal{R}(D)$ leaving $K_1$ (besides back to $s$) arise at states $s' \in K_1$ where the bubble sits on a vertex of some other box $b_2 \neq b_1$ of $H_1$, pulling along a non-$b_2$ arc $a_2$ of the neighboring edge gadget $H_2$. Because $G_2$ is loop-free and $b_2 \neq b_1$, we have $H_2 \neq G_0$ (even if $G_2$ has parallel edges between the endpoints of $G_0$!), so $H_2$ is untouched and strictly in its valid resting interior state (with only $b_2$ possibly modified by $K_1$). By Lemma 2(3), each such $(s', a_2)$ enters a finite box-isolated tree $K_2(s', a_2)$ inside $H_2$'s strict interior with no exits except back to $s'$.

Finally, all attached sets are pairwise disjoint and disjoint from $V(\mathcal{M})$:
- Throughout $K_1$ and every $K_2$, the unique inward-pointing entrance arc remains $e_0$ (of $G_0$), whereas the bubble lies outside $V(G_0)$ (in $V(H_1) \setminus b_1$ on $K_1$, and in $V(H_2) \setminus (b_2 \cup b_2')$ on $K_2$), so $K_1 \cap V(\mathcal{M}) = K_2 \cap V(\mathcal{M}) = K_1 \cap K_2 = \emptyset$.
- Two distinct pairs $(s_a, a_a) \neq (s_b, a_b)$ leaving $V(\mathcal{M})$ into the same $H_1$ have disjoint $K_1$ trees: if they shared a state $w$, following $s_a \to \cdots \to w$ and reversing $s_b \to \cdots \to w$ would yield a walk inside $K_1(s_a, a_a)$ returning to a vertex of $b_1$ (either $v_{\mathrm{in}}(s_b) \neq v_{\mathrm{in}}(s_a)$, or returning to $v_{\mathrm{in}}(s_a)$ via $a_b \neq a_a$, since states outside $H_1 \setminus b_1$ and $(v_{\mathrm{oth}}, e_{b_1})$ are fixed along the walk), contradicting Hermetic Leak-Closure. (If $H_1 \neq H_1'$, their bubble vertices are disjoint; similarly the same argument separates $K_2(s', a_2)$ from $K_2(s'', a_2')$ for $(s', a_2) \neq (s'', a_2')$.)

Gluing finite disjoint trees $K_2(s', a_2)$ at single vertices of $K_1$ produces a finite tree $K$ attached to $V(\mathcal{M})$ solely at $s$. Since no simple path between two vertices of $V(\mathcal{M})$ can enter and leave $K$ through the single bridge edge $(s, s_1)$, every such simple path stays in $\mathcal{M}$. $\square$

---

## 4. Stage 3: Compiling Single-Bubble `OSS` to Radius-2 Tree `LECR`

### 4.1 Construction of $(T, C, L, f_0)$

Given a simple $2$-color `OSS` graph $D = (V_D, E_D)$ with initial bubble $v_0$, initial token map $\chi_0 : V_D \setminus \{v_0\} \to \{\mathrm{O}, \mathrm{P}\}$, and initial orientations $\vec{d}_0$ (writing each edge $e \in E_D$ as $e = (u_e \to v_e)$ under $\vec{d}_0$):

1. **Color set $C$:** Create $|V_D| + 2|E_D|$ pairwise distinct colors: one color $c_v$ for each $v \in V_D$, and two port colors $a_e, b_e$ for each $e = (u_e \to v_e) \in E_D$. Define $p(e, u_e) := a_e$ and $p(e, v_e) := b_e$.
2. **Port sets:** For each $v \in V_D$ and $\kappa \in \{\mathrm{O}, \mathrm{P}\}$, let
   $$P(v, \kappa) := \{p(e, v) : e \in E_D,\; v \in e,\; \gamma(e) = \kappa\}, \qquad s(v, \kappa) := |P(v, \kappa)|,$$
   equipped with a fixed canonical linear ordering.
   For $v = \mathrm{L9}$ of $H_{e^*}$ and $\kappa = \mathrm{O}$, fix the explicit ordering $(a_{e_1}, b_{e_2}, b_{e_0})$ where $e_0 = (\mathrm{R9} \to \mathrm{L9})$, $e_1 = (\mathrm{L9} \to \mathrm{FD})$, $e_2 = (\mathrm{FA} \to \mathrm{L9})$.
   For $v = \mathrm{FD}$ of $H_{e^*}$ and $\kappa = \mathrm{O}$, fix the explicit ordering $(a_{e_4}, b_{e_1})$ where $e_4 = (\mathrm{FD} \to \mathrm{FB})$.
3. **Tree $T$ (rooted at $r$) and list assignment $L$:**
   - *Star-track gadget of type $(v, \kappa)$ with initial position $x \in \{c_v\} \cup P(v, \kappa)$:* add a child $w$ of $r$ with root edge $e_w = \{r, w\}$, list $L(e_w) := \{c_v\} \cup P(v, \kappa)$, and initial color $f_0(e_w) := x$. If $s = s(v, \kappa) \ge 2$, add $s - 1$ leaf children $z_0, \dots, z_{s-2}$ of $w$ with leaf edges $\ell_j = \{w, z_j\}$, lists $L(\ell_j) := P(v, \kappa)$, and initial colors $f_0(\ell_0), \dots, f_0(\ell_{s-2})$ equal to the first $s - 1$ elements of $P(v, \kappa) \setminus \{x\}$ in canonical order. (If $s \le 1$, add no leaves at $w$.)
   - *Gate gadget for $e \in E_D$:* add a leaf child $w_e$ of $r$ with root edge $g_e = \{r, w_e\}$, list $L(g_e) := \{a_e, b_e\}$, and initial color $f_0(g_e) := a_e$.

   Attach to $r$ the following $|C| - 1$ disjoint gadgets:
   - for each $v \in V_D \setminus \{v_0\}$, one star-track gadget $\tau_v$ of type $(v, \chi_0(v))$ initialized at $c_v$;
   - for each $e = (u_e \to v_e) \in E_D$, one gate gadget $g_e$ initialized at $a_e$, and one star-track gadget $\beta_e$ of type $(v_e, \gamma(e))$ initialized at $b_e$.

**Structural properties:** $T$ is a finite simple tree rooted at $r$. Every root edge has length $1$ from $r$ and every leaf edge has length $2$ from $r$, and since $D$ has multiple vertices with $s(v, \kappa) \ge 2$, $T$ has radius $2$ and diameter $4$. Since $s(v, \kappa) \le 3$ everywhere, every non-root vertex has degree $\le 3$ and every edge satisfies $1 \le |L(e)| \le 4$. Moreover $|C| = |V_D| + 2|E_D| < 1 + (|C| - 1) + 2 \le |V(T)|$ and $|V(T)| \le 3|C| = O(|V_0|)$. In $f_0$, the $|C| - 1$ root edges receive the pairwise distinct colors $C \setminus \{c_{v_0}\}$, and at every child $w$ of $r$ the incident edges receive pairwise distinct colors from their lists; hence $f_0$ is a proper $L$-edge-coloring of $T$.

### 4.2 Exact Target Coloring $f_t$

Inside the target edge gadget $H_{e^*}$, abbreviate its five flag-adjacent arcs (with their initial orientations) by:
$$e_0 = (\mathrm{R9} \to \mathrm{L9}), \quad e_1 = (\mathrm{L9} \to \mathrm{FD}), \quad e_2 = (\mathrm{FA} \to \mathrm{L9}), \quad e_3 = (\mathrm{FB} \to \mathrm{FA}), \quad e_4 = (\mathrm{FD} \to \mathrm{FB}).$$
Define $f_t$ to equal $f_0$ on **every** edge of $T$ except the following $15$ edges ($11$ root edges and $4$ leaf edges):

| Edge in $T$ | Type | $f_0(e)$ | $f_t(e)$ |
|---|---|---|---|
| $g_{e_1}$ | gate $\{a_{e_1}, b_{e_1}\}$ | $a_{e_1}$ | $b_{e_1}$ |
| $g_{e_2}$ | gate $\{a_{e_2}, b_{e_2}\}$ | $a_{e_2}$ | $b_{e_2}$ |
| $g_{e_3}$ | gate $\{a_{e_3}, b_{e_3}\}$ | $a_{e_3}$ | $b_{e_3}$ |
| $g_{e_4}$ | gate $\{a_{e_4}, b_{e_4}\}$ | $a_{e_4}$ | $b_{e_4}$ |
| $\beta_{e_0}$ (root) | star $(\mathrm{L9}, \mathrm{O})$ | $b_{e_0}$ | $a_{e_1}$ |
| $\beta_{e_0}$ leaf $\ell_0$ | list $\{a_{e_1}, b_{e_2}, b_{e_0}\}$ | $a_{e_1}$ | $b_{e_2}$ |
| $\beta_{e_0}$ leaf $\ell_1$ | list $\{a_{e_1}, b_{e_2}, b_{e_0}\}$ | $b_{e_2}$ | $b_{e_0}$ |
| $\beta_{e_2}$ (root) | star $(\mathrm{L9}, \mathrm{O})$ | $b_{e_2}$ | $b_{e_0}$ |
| $\beta_{e_2}$ leaf $\ell_1$ *(note $\ell_0 = a_{e_1}$ unchanged)* | list $\{a_{e_1}, b_{e_2}, b_{e_0}\}$ | $b_{e_0}$ | $b_{e_2}$ |
| $\beta_{e_1}$ (root) | star $(\mathrm{FD}, \mathrm{O})$ | $b_{e_1}$ | $a_{e_4}$ |
| $\beta_{e_1}$ leaf $\ell_0$ | list $\{a_{e_4}, b_{e_1}\}$ | $a_{e_4}$ | $b_{e_1}$ |
| $\beta_{e_3}$ (root) | star $(\mathrm{FA}, \mathrm{P})$, $s=1$ | $b_{e_3}$ | $c_{\mathrm{FA}}$ |
| $\beta_{e_4}$ (root) | star $(\mathrm{FB}, \mathrm{O})$, $s=1$ | $b_{e_4}$ | $c_{\mathrm{FB}}$ |
| $\tau_{\mathrm{FA}}$ (root) | star $(\mathrm{FA}, \mathrm{O})$, $s=1$ | $c_{\mathrm{FA}}$ | $a_{e_2}$ |
| $\tau_{\mathrm{FB}}$ (root) | star $(\mathrm{FB}, \mathrm{P})$, $s=1$ | $c_{\mathrm{FB}}$ | $a_{e_3}$ |

Inspect the table: every changed color lies in its edge's list; the $11$ changed root edges occupy the exact same $11$-element set
$$U_{\mathrm{flag}} = \{a_{e_1}, b_{e_1}, a_{e_2}, b_{e_2}, a_{e_3}, b_{e_3}, a_{e_4}, b_{e_4}, b_{e_0}, c_{\mathrm{FA}}, c_{\mathrm{FB}}\}$$
in both $f_0$ and $f_t$ (so no color repeats at $r$, and $c_{v_0}$ remains the unique unused root color); and at each child vertex of $\beta_{e_0}, \beta_{e_2}, \beta_{e_1}$, the root and leaf colors are pairwise distinct. Thus $f_t$ is a proper $L$-edge-coloring of $T$.

Let $S_{\mathrm{flag}}$ denote the union of the $15$ changed edges together with the unchanged leaf $\ell_0$ of $\beta_{e_2}$ (so $S_{\mathrm{flag}}$ is a union of complete child-subtrees of $r$, sharing no non-root vertex with $E(T) \setminus S_{\mathrm{flag}}$).

### 4.3 Star-Track and 3-Step Subdivision Lemmas

**Lemma 4 (Star-track mobility).** *Let $w$ be the child of $r$ for a star-track gadget of type $(v, \kappa)$ with $s = |P(v, \kappa)|$, and let $f$ be any proper $L$-edge-coloring of $T$.*
1. *If $f(e_w) = p \in P(v, \kappa)$ and $s \ge 2$, then $\{f(\ell_0), \dots, f(\ell_{s-2})\} = P(v, \kappa) \setminus \{p\}$. Consequently, in one step from $f$, no leaf $\ell_j$ can be recolored, and $e_w$ can be recolored only to $c_v$ (never directly to another port in $P(v, \kappa)$).*
2. *If $f(e_w) = c_v$ and $s \ge 2$, then for any injective assignment $q : \{0, \dots, s-2\} \to P(v, \kappa)$ (in particular, leaving any chosen port $p \in P(v, \kappa)$ unused), the leaves $\ell_0, \dots, \ell_{s-2}$ can be reconfigured to $q$ by single-edge leaf recolorings alone without recoloring $e_w$ or any edge outside $w$.*

*Proof.* (1) The $s - 1$ leaves at $w$ and $e_w$ all meet at $w$ and have lists contained in $\{c_v\} \cup P(v, \kappa)$, with $L(\ell_j) = P(v, \kappa)$ of size $s$. When $f(e_w) = p \in P(v, \kappa)$, properness at $w$ leaves only $s - 1$ distinct colors $P(v, \kappa) \setminus \{p\}$ for the $s - 1$ leaves, freezing every leaf and blocking every $p' \in P(v, \kappa) \setminus \{p\}$ from $e_w$.  
(2) When $f(e_w) = c_v \notin P(v, \kappa)$, the $s - 1$ leaves carry distinct elements of $P(v, \kappa)$, leaving a unique free color $h \in P(v, \kappa)$ unused at $w$ (and the $z_j$ have degree $1$, so no external constraints apply). Since moving any leaf $\ell_j$ to $h$ is legal, we can swap any two leaves' colors $(a, b)$ in $3$ steps ($a \to h, b \to a, h \to b$) and slide the hole $h$ anywhere, so all $s!$ injective assignments of the $s - 1$ leaves into $P(v, \kappa)$ are mutually reachable. (For $s \le 3$, this is immediate on $K_2$ and $K_3$.) $\square$

For any proper $L$-edge-coloring $f$ of $T$, the $|C| - 1$ root edges receive pairwise distinct colors in $C$; denote the unique unused color by $h(f) \in C$.

**Lemma 5 (Exact 3-step `OSS` simulation).** *Call a proper $L$-edge-coloring $f$ of $T$ **canonical** if it has one of three types:*
- ***Type 0 (resting at $w \in V_D$):*** $h(f) = c_w$; for every $v \in V_D \setminus \{w\}$, the unique root edge colored $c_v$ is a star-track of type $(v, \chi(v))$ for some $\chi(v) \in \{\mathrm{O}, \mathrm{P}\}$; and for every $e = \{x, y\} \in E_D$, either $f(g_e) = p(e, x)$ and the root edge colored $p(e, y)$ is a star-track of type $(y, \gamma(e))$ (defining orientation $x \to y$), or symmetrically with $x, y$ swapped. Write $\Phi(f) := (\chi, \vec{d}, w)$ for the induced `OSS` configuration.
- ***Type 1 (on $e = (x \to y)$):*** $h(f) = p(e, y)$; $f(g_e) = p(e, x)$; every $v \in V_D$ has $c_v$ occupied by a star-track of type $(v, \chi'(v))$ with $\chi'(y) = \gamma(e)$; and every $e' \neq e$ satisfies the Type 0 edge condition.
- ***Type 2 (on $e = (x \to y)$):*** $h(f) = p(e, x)$; $f(g_e) = p(e, y)$; every $v \in V_D$ has $c_v$ occupied by a star-track of type $(v, \chi'(v))$ with $\chi'(y) = \gamma(e)$; and every $e' \neq e$ satisfies the Type 0 edge condition.

*Then:*
1. *(Forward lifting.)* If $f$ is Type 0 and $(x \to y)$ along $e \in E_D$ is a legal `OSS` pull from $\Phi(f)$ to $s'$, then there is a reconfiguration sequence from $f$ to a Type 0 coloring $f'$ with $\Phi(f') = s'$ consisting of: (i) moving the star-track at $p(e, y)$ to $c_y$, (ii) moving $g_e$ from $p(e, x)$ to $p(e, y)$, and (iii) rearranging the leaves of the star-track $r_x$ at $c_x$ (via Lemma 4(2)) to any chosen canonical ordering avoiding $p(e, x)$ and moving $r_x$ from $c_x$ to $p(e, x)$. Only $r_y$, $g_e$, $r_x$, and leaves of $r_x$ are recolored.
2. *(Backward projection.)* Every proper $L$-edge-coloring reachable from $f_0$ is canonical. Moreover, if $f_0, f_1, \dots, f_r$ is any reconfiguration sequence in $T$, restricting to its Type 0 subsequence $f_{i_0}, f_{i_1}, \dots, f_{i_q}$ yields a sequence $\Phi(f_{i_0}), \Phi(f_{i_1}), \dots, \Phi(f_{i_q})$ in which each consecutive pair is either equal or connected by a single legal `OSS` pull in $D$.

*Proof.* (1) Since $(x \to y)$ is legal from $\Phi(f)$, we have $h(f) = c_y$, $f(g_e) = p(e, x)$, $p(e, y)$ holds a star-track $r_y$ of type $(y, \gamma(e))$, and $c_x$ holds a star-track $r_x$ of type $(x, \gamma(e))$. Moving $r_y$ from $p(e, y)$ to $c_y$ is valid (since $c_y \notin P(y, \gamma(e))$ cannot clash with $r_y$'s leaves, and $c_y = h(f)$ is unused at $r$), freeing $p(e, y)$. Moving $g_e$ from $p(e, x)$ to $p(e, y)$ is valid (since $g_e$ has no leaves and $p(e, y)$ is unused at $r$), freeing $p(e, x)$. Rearranging $r_x$'s leaves by Lemma 4(2) and moving $r_x$ from $c_x$ to $p(e, x)$ is valid (since $p(e, x) \in L(r_x)$ is unused both at $r$ and on $r_x$'s leaves), yielding a Type 0 coloring with $\Phi(f') = s'$.

(2) Clearly $f_0$ is Type 0 with $\Phi(f_0) = s_{\mathrm{init}}$. Consider any single-edge step $f \to f'$ from a canonical coloring $f$. Recoloring a leaf preserves $h(f)$, all root-edge colors, the type, and $\Phi(f)$. Suppose $f \to f'$ recolors a root edge $\rho$ to $h(f)$ (necessarily the only available color at $r$):
- *From Type 0 at $w$ ($h(f) = c_w$):* Only star-tracks of type $(w, \kappa)$ contain $c_w$ in their list. Since $c_w$ is unoccupied, $\rho$ currently holds some port $p(e, w) \in P(w, \kappa)$ with $\gamma(e) = \kappa$. By Type 0, writing $e = \{x, w\}$, we have $f(g_e) = p(e, x)$ (so $e$ is oriented $x \to w$ in $\Phi(f)$). Moving $\rho$ to $c_w$ yields a Type 1 coloring on $e = (x \to w)$.
- *From Type 1 on $e = (x \to y)$ ($h(f) = p(e, y)$):* Because $D$ is simple and port colors are distinct across edges, the only root edges whose lists contain $p(e, y)$ are $g_e$ (currently at $p(e, x)$) and star-tracks of type $(y, \gamma(e))$. Any star-track of type $(y, \gamma(e))$ currently at another port $p(e', y) \neq p(e, y)$ is blocked from moving to $p(e, y)$ by Lemma 4(1). Thus either $\rho$ is the star-track at $c_y$ (returning to the unique Type 0 coloring with $\Phi(f') = s$, where $s$ is the pre-pull state at $y$), or $\rho = g_e$ (moving to Type 2 on $e = (x \to y)$).
- *From Type 2 on $e = (x \to y)$ ($h(f) = p(e, x)$):* Symmetrically, the only root edges whose lists contain $p(e, x)$ are $g_e$ (currently at $p(e, y)$) and star-tracks of type $(x, \gamma(e))$, and those sitting at ports $p(e', x) \neq p(e, x)$ are blocked by Lemma 4(1). If $\rho = g_e$, we return to Type 1 on $e = (x \to y)$ (leaving the pre-pull state $s$ unchanged). If $\rho$ is the star-track at $c_x$, then $\rho$ must have type $(x, \gamma(e))$, which means $\chi_s(x) = \gamma(e)$ — so $(x \to y)$ along $e$ *is* a legal `OSS` pull from $s$! Moving $\rho$ to $p(e, x)$ yields a Type 0 coloring with $\Phi(f')$ equal to the result of pulling $(x \to y)$ from $s$.

*(Note: when a coloring is simultaneously Type 1 on $(x \to y)$ and Type 2 on $(y \to x)$, i.e., $\chi'(x) = \chi'(y) = \gamma(e)$, the unique root-edge moves from it are to the Type 0 state at $y$ and to the Type 1/2 state with $g_e$ flipped, which are the exact same two transitions.)* Thus any maximal excursion between two Type 0 configurations $f_{i_j}$ and $f_{i_{j+1}}$ visits only Type 1 and Type 2 states on a single edge $e = (x \to y)$, and either returns to $\Phi(f_{i_j})$ or executes the single legal pull $(x \to y)$ along $e$. $\square$

---

## 5. Proof of Theorem 1 (Equivalence of `NCL` and `LECR`)

We show that $(G_2, O_1, e^*)$ is a YES instance of `CONFIGURATION-TO-EDGE` if and only if $(T, C, L, f_0, f_t)$ is a YES instance of `LECR`.

### ($\Rightarrow$) Forward direction

Suppose $O_1 = Q_0, Q_1, \dots, Q_t$ is a valid `NCL` sequence in $G_2$ reversing $e^* = (u^* \to v^*)$, chosen with $t$ minimal (so $e^*$ stays $u^* \to v^*$ in $Q_0, \dots, Q_{t-1}$ and flips to $v^* \to u^*$ in $Q_t$).

1. **Simulating $Q_0 \to \cdots \to Q_{t-1}$ and unlocking $e^*$:** Starting from $s_{\mathrm{init}}$, maintain a valid resting `OSS` configuration whose edge gadgets are all in $\{P_0, P_5\}$ (matching $Q_i$), with every `POR` gadget in $\{S_1, S_3, S_5\}$, and with $H_{e^*}$ at $(P_0, 0)$ (never entered!). For each flip $Q_i \to Q_{i+1}$ of an edge $e \neq e^*$ from $x \to y$ to $y \to x$ ($0 \le i \le t - 2$):
   - If $e$ is locked at $y$, since $Q_{i+1}$ is valid, $y$ receives in-weight $\ge 2$ from its other incoming edges in $Q_i$ (so $y$ is not `LOCKED`). Walk the bubble along $T_{\mathrm{ent}}$ to $H_y$'s entrance(s) and unlock $e$ via Lemma 2(2): if $y$ is `AND`, rotate `EA` once (`lockB` $\to$ `lockLR` if $e$ is blue, since both reds point in; `lockLR` $\to$ `lockB` if $e$ is red, since blue points in); if $y$ is `POR`, since $(e_L, e_R)$ cannot both point in by Lemma 1(5), unlock $e_L$ via $S_1 \xrightarrow{\mathrm{ET}} S_2 \xrightarrow{\mathrm{EL}} S_3$ (using $e_T$ in), unlock $e_R$ via $S_5 \xrightarrow{\mathrm{ET}} S_4 \xrightarrow{\mathrm{ER}} S_3$ (using $e_T$ in), or unlock $e_T$ via $S_3 \to S_2 \to S_1$ (if $e_L$ is in) or $S_3 \to S_4 \to S_5$ (if $e_R$ is in).
   - Now $H_e$ is unlocked ($P_0$ or $P_5$). Walk sequentially to `E5, E4, E3, E2, E1` (or reverse if $P_5 \to P_0$) and step $H_e$ through $P_0 \leftrightarrow P_1 \leftrightarrow P_2 \leftrightarrow P_3 \leftrightarrow P_4 \leftrightarrow P_5$ via Lemma 2(2).
   - Finally, at $Q_{t-1}$, since $Q_t$ flips $e^*$ away from $v^*$, if $e^*$ is locked at $v^*$ perform the exact same unlock routine on $H_{v^*}$, putting $H_{e^*}$'s bottom box into $S_{\mathrm{IN}}$, and walk the bubble along $T_{\mathrm{ent}}$ to $\mathrm{E5}(e^*)$.

   Lift this entire `OSS` sequence to a single-edge `LECR` sequence $\sigma$ on $T$ by Lemma 5(1), taking $f_0$ to a proper coloring $f_1$. Note that even if $H_{v^*}$ modified the shared box $(\mathrm{R11}, \mathrm{L11})$ of $H_{e^*}$, none of the arcs $e_0, e_1, e_2, e_3, e_4$, `(L9, L10)`, `(L10, E5)`, `(FD, FEB)`, or the vertices `L9, FA, FB, FD` was ever touched by $\sigma$. In particular, **no edge of $S_{\mathrm{flag}}$ was ever recolored during $\sigma$**, so $f_1|_{S_{\mathrm{flag}}} = f_0|_{S_{\mathrm{flag}}}$.

2. **Flipping the flag cycle:** From $f_1$:
   - Apply Lemma 5(1) to the `E5` trip $P_0 \xrightarrow{\mathrm{E5}} P_1$ on $H_{e^*}$ (`L10->E5, L9->L10, R9->L9, R11->R9, L11->R11, L10->L11, E5->L10`), yielding a `LECR` sequence $\tau_1$ to coloring $f_1'$. Notice $\beta_{e_0}$ (which started at $b_{e_0}$) is touched by $\tau_1$ in **exactly one** step — moving its root edge from $b_{e_0}$ to $c_{\mathrm{L9}}$ during pull `R9->L9` — and its two leaves are untouched during $\tau_1$; also $\beta_{e_2}$ and the rest of $S_{\mathrm{flag}}$ are completely untouched during $\tau_1$.
   - Lift the shortest path in $T_{\mathrm{ent}}$ from $\mathrm{E5}(e^*)$ to $\mathrm{FEB}(e^*)$ via Lemma 5(1), yielding $\rho$.
   - Lift the `FEB` flag-cycle trip $\tau_2^{\mathrm{OSS}}$ (`FD->FEB, L9->FD, FA->L9, FB->FA, FD->FB, FEB->FD`) via Lemma 5(1), using Lemma 4(2) on pull `L9->FD` to place the leaves of $\beta_{e_0}$ into their canonical colors $(b_{e_2}, b_{e_0})$ before moving $\beta_{e_0}$ from $c_{\mathrm{L9}}$ to $a_{e_1}$. Call this sequence $\tau_2$. Observe directly that after $\tau_2$:
     - `FEB`, `(FD, FEB)`, and $\tau_{\mathrm{FD}}$ (which returned from $a_{(\mathrm{FD},\mathrm{FEB})}$ to $c_{\mathrm{FD}}$, with no leaves since $s(\mathrm{FD}, \mathrm{P}) = 1$) are back at their exact post-$\rho$ colors;
     - $\beta_{e_2}$ sits at $c_{\mathrm{L9}}$ (the exact color previously held by $\beta_{e_0}$ in $f_1'$!);
     - every edge of $S_{\mathrm{flag}}$ outside $\{\beta_{e_2}, \text{leaves}(\beta_{e_2})\}$ already equals its target value in $f_t$.
   - Execute $\rho^{-1}$ (the exact step-by-step reverse of $\rho$): since $\tau_2$ left the set of root-edge colors occupied by the $11$ root edges of $S_{\mathrm{flag}}$ equal to $\{c_{\mathrm{L9}}\} \cup (U_{\mathrm{flag}} \setminus \{b_{e_0}\})$ — the exact same $11$-element set those $11$ root edges occupied in $f_1'$ — and touched no edge outside $S_{\mathrm{flag}}$ (and returned `FEB`, $g_{(\mathrm{FD},\mathrm{FEB})}$, $\beta_{(\mathrm{FD},\mathrm{FEB})}$, $\tau_{\mathrm{FD}}$ identically), $\rho^{-1}$ is valid step-by-step and restores the exact coloring of $f_1'$ everywhere outside $S_{\mathrm{flag}}$ (including all leaves of $T_{\mathrm{ent}}$).
   - Execute $\tilde{\tau}_1$, obtained from the exact step-by-step reverse $\tau_1^{-1}$ by replacing its unique step touching $\beta_{e_0}$ (moving $\beta_{e_0}$ from $c_{\mathrm{L9}}$ to $b_{e_0}$) with: rearrange the two leaves of $\beta_{e_2}$ (currently at $c_{\mathrm{L9}}$) via Lemma 4(2) to their canonical colors $(a_{e_1}, b_{e_2})$, then move $\beta_{e_2}$ from $c_{\mathrm{L9}}$ to $b_{e_0}$. Because $\beta_{e_2}$ has the identical list and leaf lists as $\beta_{e_0}$, and every non-$S_{\mathrm{flag}}$ root edge and leaf moves in exact reverse of $\tau_1$ (restoring whatever swapped tokens $H_{v^*}$ had placed at `R11, L11`, as well as `L10, R9` and $\tau_{\mathrm{L9}}$'s leaf!), $\tilde{\tau}_1$ reaches a proper coloring $f_2$ such that $f_2|_{E(T) \setminus S_{\mathrm{flag}}} = f_1|_{E(T) \setminus S_{\mathrm{flag}}}$ and $f_2|_{S_{\mathrm{flag}}} = f_t|_{S_{\mathrm{flag}}}$.

3. **Undoing $\sigma$:** Execute $\sigma^{-1}$ (the exact step-by-step reverse of $\sigma$) starting from $f_2$. Since $\sigma$ never recolored any edge of $S_{\mathrm{flag}}$, $S_{\mathrm{flag}}$ shares no non-root vertex with $E(T) \setminus S_{\mathrm{flag}}$, and the $11$ root edges of $S_{\mathrm{flag}}$ occupy the exact same $11$-element color set $U_{\mathrm{flag}}$ in $f_2$ as in $f_1$ (and $f_0$), every step of $\sigma^{-1}$ remains a proper $L$-edge-coloring (zero conflicts at $r$ or at any child vertex) and yields $f_t$.

### ($\Leftarrow$) Backward direction

Suppose there exists a `LECR` reconfiguration sequence from $f_0$ to $f_t$ in $T$. Both $f_0$ and $f_t$ are Type 0 colorings with $\Phi(f_0) = s_{\mathrm{init}}$ and $\Phi(f_t) = s_{\mathrm{fin}}$, where both $s_{\mathrm{init}}$ and $s_{\mathrm{fin}}$ are valid resting `OSS` configurations with bubble at $v_0$, differing solely in that $H_{e^*}$ is in $(P_0, 0)$ in $s_{\mathrm{init}}$ and in $(P_0, 1)$ in $s_{\mathrm{fin}}$. (Note: if $e^*$ is initially locked at $v^*$ by a `LOCKED`, `AND`, or `POR` vertex, they are in $(P_0, 0)_{\mathrm{lA}}$/$(P_0, 1)_{\mathrm{lA}}$ or $(P_0, 0)_{\mathrm{lB}}$/$(P_0, 1)_{\mathrm{lB}}$, still valid resting.)

1. By Lemma 5(2), the `LECR` sequence projects to a path in $\mathcal{R}(D)$ from $s_{\mathrm{init}}$ to $s_{\mathrm{fin}}$; taking a shortest (hence simple) such path and applying Lemma 3 yields a path in $\mathcal{M}$ from $s_{\mathrm{init}}$ to $s_{\mathrm{fin}}$.
2. Record the sequence of valid resting configurations along this path, and extract the induced sequence of valid ternary orientations $N_0, N_1, \dots, N_L$ of $G_2$ (with $N_0 = O_1$). By Lemma 2(2), from $(P_0, 0)$ the flag bit of $H_{e^*}$ cannot flip directly (only from $(P_1, 0)$ via `FEB`), and a locked $(P_0, 0)$ is frozen. Hence there exists a first index $m \in \{1, \dots, L\}$ at which $H_{e^*}$ transitions from $(P_0, 0)$ to $(P_1, 0)$, so $N_{m-1}(e^*) = (u^* \to v^*)$, $N_m(e^*) = \text{neutral}$, and $N_m(e) = N_{m-1}(e)$ for all $e \neq e^*$.
3. *(Neutral elimination.)* Define standard (non-neutral) orientations $Q_0, \dots, Q_{m-1}$ of $G_2$ inductively by $Q_0 := N_0 = O_1$, and for each $1 \le j \le m - 1$: if $N_{j-1} = N_j$ or $N_{j-1} \to N_j$ changes some edge $e$ into neutral, set $Q_j := Q_{j-1}$; if $N_{j-1} \to N_j$ changes some edge $e$ from neutral to a directed orientation $\vec{e}$, obtain $Q_j$ from $Q_{j-1}$ by orienting $e$ as $\vec{e}$. By induction, for every $0 \le j \le m - 1$ and every edge $e$, whenever $N_j(e)$ is non-neutral we have $Q_j(e) = N_j(e)$; thus $\mathrm{in}_{Q_j}(v) \ge \mathrm{in}_{N_j}(v) \ge \mathrm{min\text{-}in}(v)$ for every $v \in V(G_2)$ (since neutral contributes $0$ to both endpoints), so each $Q_j$ is valid and adjacent $Q_{j-1}, Q_j$ differ in at most one edge. Moreover, since $e^*$ remained $u^* \to v^*$ throughout $N_0, \dots, N_{m-1}$, we have $Q_{m-1}(e^*) = (u^* \to v^*)$.
4. Finally, let $Q_m$ be obtained from $Q_{m-1}$ by reversing $e^*$ to $v^* \to u^*$. Because $N_m(e^*) = \text{neutral}$ and $Q_m$ agrees with $N_m$ on every edge that is non-neutral in $N_m$, every vertex $v \in V(G_2)$ satisfies $\mathrm{in}_{Q_m}(v) \ge \mathrm{in}_{N_m}(v) \ge \mathrm{min\text{-}in}(v)$, so $Q_m$ is valid.

Deleting consecutive duplicates from $Q_0, \dots, Q_m$ gives a valid `NCL` sequence in $G_2$ reversing $e^*$. By Stage 1, $(G_0, O_0, e^*)$ is a YES instance. This completes the proof of Theorem 1. $\square$

---

## 6. Exact Mechanical Verification

The standalone, zero-float, zero-division (`0 float`, `0 ast.Div`, `0 float_calls`) Python script `targets/ito-2009-list-edge-coloring-trees/verify.py` is run via:

```bash
.venv/bin/python -B -W error -u targets/ito-2009-list-edge-coloring-trees/verify.py
```

It terminates with exit code `0` and `PASS` (in $\approx 1.6\text{ s}$), checking:
1. **Stage 1 (`[1/4]`):** Simplicity and degree/weight validity of $\mathcal{P}_{\mathrm{OR}}$; exact enumeration of all $1{,}632$ valid orientations among $2^{19}$; exact projection onto $\{0,1\}^3 \setminus \{(1,1,1)\}$; internal connectivity of all $7$ fibers; existence of single-flip bridges for all adjacent valid triples; explicit $7$ canonical orientations; and neutral-safe local protection of `o1` and `o2` over all $3^5 = 243$ ternary assignments of each $5$-edge neighborhood.
2. **Stage 2 (`[2/4]`):** Simplicity, box-disjointness, and per-color degree bounds of `ss_edge`, `ss_edge_win`, `ss_and`, and `ss_or` (including combined box-vertex degrees $\le 2$ per color); single-trip exit safety (zero cross-entrance exits, entrance-arc orientation invariant at every active state, all entrance resting tokens equal to $\mathrm{O}$); exact single-trip transition graphs of `ss_edge` ($6$ unlocked + $4$ frozen locked states), `ss_edge_win` ($12$-state H-graph + $8$ frozen locked states), `ss_and` ($6$ valid configs), and `ss_or` ($9$ valid protected configs); and Hermetic Leak-Closure across all $10 + 20 + 6 + 9 = 45$ gadget states (plus box-isolation of `ss_edge` and `ss_edge_win`).
3. **Stage 3 (`[3/4]`):** Full exact BFS of the `LECR` reconfiguration graph vs. direct `OSS` BFS on four small graphs covering $s \in \{0, 1, 2, 3\}$, mixed $\mathrm{O}/\mathrm{P}$ arcs, rotatable $3$-cycles, and blocked jumps (`64`, `560`, `76`, `3` `LECR` states respectively), confirming the Type $0$/$1$/$2$ invariant at every reachable coloring and exact equality of projected reachable `OSS` configuration sets.
4. **Stage 4 (`[4/4]`):** Full end-to-end compilation from `NCL` through Stages 1–3 to $(T, C, L, f_0, f_t)$ (checking tree structure, radius $\le 2$, non-root degree $\le 3$, $|L(e)| \le 4$, properness of $f_0, f_t$, and exact $15$-edge difference with identical $11$-color root set):
   - $7$ YES instances with complete verified single-edge `LECR` sequences $f_0 \to f_t$: `YES1` (`AND` blue unlock + parallel red edges, $772$ edges, $238$ steps), `YES2` (`AND` after flipping red input, $772$ edges, $676$ steps), `YES3` (`POR` $L$-unlock $S_1 \to S_2 \to S_3$, $647$ edges, $776$ steps), `YES4` (raw `OR` expanded via Stage 1b $\mathcal{P}_{\mathrm{OR}}$, $3{,}831$ edges, $3$ `NCL` flips, $2{,}284$ `LECR` steps), `YES5` (`POR` $R$-unlock $S_5 \to S_4 \to S_3$, $647$ edges, $774$ steps), `YES6` (`POR` $T$-unlock $S_3 \to S_2 \to S_1$, $647$ edges, $766$ steps), `YES7` (`AND` red target unlock `lockLR` $\to$ `lockB`, $772$ edges, $676$ steps).
   - $5$ NO instances verified by **unrestricted** global BFS of the entire assembled `OSS` graph $D$ (including all cross-box leakage): `NO1` ($128$ states), `NO2` ($107$ states), `NO3` ($32$ states), `NO4` ($807$ states), `NO5` ($1{,}141$ states).

---

## 7. Dependencies, Attribution, and What Remains Open

- **External theorems used:** (1) Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$); (2) Hearn and Demaine (2005), *Theor. Comput. Sci.* **343**(1–2):72–96, Theorem 5 (`CONFIGURATION-TO-EDGE` for `AND/OR` `NCL` graphs is $\mathsf{PSPACE}$-complete). All finite gadget properties (including $\mathcal{P}_{\mathrm{OR}}$ and the adapted $2$-color `OSS` gadgets of Brunner et al., `arXiv:2003.09914v2` / *FUN 2021*) are verified directly from first principles by `verify.py`.
- **What is NOT established (open subproblems):** Our reduction uses $k = |C| = \Theta(|V(T)|)$ total colors (and unbounded root degree $\deg(r) = k - 1$) while keeping $|L(e)| \le 4$ and radius $2$. The complexity of `LIST EDGE-COLORING RECONFIGURATION` on trees when restricted to a **fixed constant number of total colors** $k \ge 4$ (which forces $\Delta(T) \le k$, i.e., bounded-degree trees, such as $4$-`LECR` on subcubic caterpillars) or to **subdivided stars** ($|L(e)| \le 3$, non-root degree $\le 2$) remains open.
