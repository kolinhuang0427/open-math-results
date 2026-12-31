# NP-Hardness of Stochastic Canadian Traveler Problem on Tree-Structured and Series-Parallel Graphs

- **Target:** `targets/fried-1207.4710-ctp-series-parallel/`
- **Primary source:** Dror Fried, Solomon Eyal Shimony, Amit Benbassat, and Cenny Wenner, *"Complexity of Canadian Traveler Problem Variants"*, `arXiv:1207.4710v1` (2012); VoR *Theoretical Computer Science* **487** (2013), pp. 1–16, `doi:10.1016/j.tcs.2013.03.016`.
- **Outcome:** **Tractability refuted (NP-hard)** for both tree-structured graphs and 2-terminal series-parallel graphs (Theorem 1).
- **Standalone zero-float verifier:** [verify.py](verify.py)

---

## 1. Verbatim Open Question and Exact Model

From `arXiv:1207.4710v1`, `CTP-PSPACE.tex`, lines 868–872 (§Discussion):

> *"An open research question is whether CTP is tractable or easy to approximate for graph topologies in which st-reliability is tractable, such as ``tree-structured'' graphs, or the more general series-parallel graphs."*

**Exact Stochastic CTP Model (`CTP-PSPACE.tex`, lines 83–125):**
An instance of stochastic CTP is a 5-tuple $(G, w, p, s, t)$ where:
- $G = (V, E)$ is a connected undirected graph with source $s \in V$ and target $t \in V$;
- $w : E \to \mathbb{Q}_{\ge 0}$ assigns non-negative rational traversal costs;
- $p : E \to [0, 1] \cap \mathbb{Q}$ assigns independent edge blocking probabilities (edge $e$ is blocked with probability $p(e)$ and open/traversable with probability $1 - p(e)$), where the state of $e$ is revealed to the traveler **only upon reaching an endpoint of $e$** (and remains fixed thereafter);
- It is guaranteed that at least one unblocked $s$-$t$ path always exists (so the optimal expected cost is finite).

The objective is to find an adaptive traversal policy $\pi$ minimizing the expected total traversal cost $V^* = \min_\pi \mathbb{E}[\mathrm{Cost}(\pi)]$ from $s$ to $t$. Throughout, we use `CTP-D` as shorthand for Fried et al.'s optimal-first-action decision formulation (`CTP-PSPACE.tex:119`): deciding the **optimal first action** at $s$ (equivalently, whether traversing a designated edge $e = (s, v)$ is an optimal first move at $s$).

**Graph classes addressed (simultaneously):**
- **Tree-structured graphs** (as in Karger–Nikolova 2008 and Bnaya–Felner–Shimony 2009, cited as `[BFS]` in `CTP-PSPACE.tex:860`): undirected graphs $G$ such that $G \setminus \{t\}$ is a tree rooted at $s$ (all leaves of the tree connect to $t$). In our construction, $G_{\mathrm{simple}} \setminus \{t\}$ is a rooted tree of **depth 2** (and $G'_{\mathrm{simple}} \setminus \{t\}$ has **depth 3**).
- **2-terminal series-parallel graphs** (planar, treewidth $\le 2$): undirected graphs reducible to a single $(s, t)$-edge via standard series contractions of degree-2 non-terminal vertices and parallel merges. While the unsubdivided multigraph versions have SP alternation depth 3 (and 5 for $G'$), our simple subdivided graphs have SP alternation depth **4** (`S-P-S-P`, for $G_{\mathrm{simple}}$ and $V^* \le h$) and **6** (`S-P-S-P-S-P`, for $G'_{\mathrm{simple}}$ and optimal first action at $s'$).

---

## 2. Main Result

**Theorem 1 (NP-Hardness on Tree-Structured and Series-Parallel Graphs — Refuting Tractability).**
*Computing the optimal expected cost $V^*$ — and deciding the optimal first action (`CTP-D`, `CTP-PSPACE.tex:119`) — for stochastic CTP is **NP-hard**, even when restricted to **simple**, **planar**, **treewidth-2** undirected graphs with strictly positive edge weights $w(e) > 0$, blocking probabilities $p(e) \in [0, 1)$, and a guaranteed safe $s$-$t$ path, that are **simultaneously**:*
- ***tree-structured graphs** of depth 2 (for $V^* \le h$) and depth 3 (for optimal first action), and*
- ***2-terminal series-parallel graphs** of SP alternation depth 4 (`S-P-S-P`, for $V^* \le h$) and SP alternation depth 6 (`S-P-S-P-S-P`, for optimal first action).*

*Key technical novelty relative to Fu–Li–Liu (STOC 2023, `arXiv:2207.09545v2`):*
In star-to-$t$ SP-CTP, unlike non-obligatory Pandora's Box (PNOI), a traveler cannot avoid the forward edge cost $w_i$ of a branch; instead, committing at $u_i$ avoids the **backtrack** cost $w_i$ (saving round-trip cost $c_i = 2 w_i$ relative to backtracking). Naively embedding a 3-support PNOI instance (`LCLRS3`) into SP-CTP fails because during the Weitzman fallback phase ($F = L - \frac{1}{2}$), a traveler visiting branch $i$ who observes the middle value $L - \frac{1}{2}$ can avoid backtracking on the last box of the phase (and on $B_{n+1}$), introducing a $\Theta(\Delta^2)$ leakage that swamps the $\Theta(1/\Gamma^3)$ `PARTITION` signal. We eliminate this leakage **to exact zero** via two structural gadgets:
1. lowering the switch branch's middle value and Weitzman index to $\tilde{\tau}_L = \frac{15}{32} < \frac{1}{2}$ (so $B_{n+1}$ is strictly never visited after any $i \in [n]$ reveals $\frac{1}{2}$, while preserving the non-exposed property everywhere); and
2. adding a **sentinel 2-outcome branch $B_0$** ($p_0 = 2^{-10}$, $q_0 = 0$, $\tilde{\tau}_0 = \frac{9}{16} \in (\frac{1}{2}, \tau_H)$) that is provably pinned to the second-to-last position $\sigma^*(n+2) = 0$ (right before $\sigma^*(n+3) = n+2$) by a direct 5-line algebraic swap argument, guaranteeing that every item branch $B_i$ strictly prefers backtracking on $V_i = \frac{1}{2}$.

Furthermore, we eliminate Fu–Li–Liu's artificial $s_i \le 2^n$ assumption (working directly for arbitrary positive integer `PARTITION` inputs via $K = 3\lceil\log_2(8\max a_i + 1)\rceil + 2\lceil\log_2(n+1)\rceil + 30$), repair two mutually-canceling sign errors in `hardness-app.tex`, provide **completely explicit non-asymptotic bounds** (zero $O(\cdot)$ notation), and add a **1-edge series isolation gadget** $(s', s)$ of weight $D = 2L$ to reduce `PARTITION` directly to Fried et al.'s `CTP-D` optimal-first-action decision problem without perturbing the fallback state at $s$.

*(Note: A separate restricted 2-approximation for 2-hop star-to-$t$ graphs with deterministic terminal edges is kept in `notes/` and is not claimed as part of this proof.)*

---

## 3. Novelty Context

- CrossRef VoR verified: `doi:10.1016/j.tcs.2013.03.016` (*TCS* 487:1–16, 2013); OpenAlex single-work `W2009831508` (`cited_by_count = 46`).
- Related literature checked (`10.1016/j.tcs.2026.116096`, deterministic online $k$-CTP on outerplanar graphs; and PNOI papers `arXiv:2207.09545v2` Fu–Li–Liu STOC'23, `arXiv:2212.01524v1` Beyhaghi–Cai STOC'23, `arXiv:1905.01428v1` Beyhaghi–Kleinberg EC'19, `arXiv:2612.07825v1` Beyhaghi–Han–Luqman Dec 2026): none addresses stochastic CTP on series-parallel or tree-structured graphs.
- Broad web and arXiv searches found **0 prior resolutions** of stochastic CTP NP-hardness on series-parallel or tree-structured graphs. Full OpenAlex citation enumeration beyond 2024 remains pending post-reset verification.

---

## 4. Proof of Theorem 1 (NP-Hardness on Tree-Structured & Series-Parallel Graphs)

### 4.1 Reduction from `PARTITION` and Explicit Parameters

Let $(a_1, \dots, a_n) \in \mathbb{Z}_{\ge 1}^n$ be an arbitrary instance of `PARTITION` (asking whether there exists $I \subseteq [n]$ with $\sum_{i \in I} a_i = \sum_{i \notin I} a_i$).
- **Trivial pre-check ($O(n)$ time):** If $n = 1$ or $\sum_{i=1}^n a_i$ is odd, the `PARTITION` instance is trivially **NO**; output a fixed 3-vertex NO instance (edge $e_h = (s', t)$ of weight $2$, safe path $s' - s - t$ of weight $2 + 2 = 4$, threshold $h = 1$), so $V^* = 2 > 1 = h$ (NO for $V^* \le h$) and $e_h$ is uniquely optimal at $s'$ (NO for `CTP-D`).
- Otherwise, $n \ge 2$ and $\sum_{i=1}^n a_i$ is even. Set:
  $$s_i := 8 a_i \ge 8 \quad (i \in [n]), \qquad S_{\max} := \max_{i \in [n]} s_i \ge 8, \qquad b := \lceil \log_2(S_{\max} + 1) \rceil \ge 4.$$
  Define the scaling parameter
  $$K := 3 b + 2 \lceil \log_2(n + 1) \rceil + 30, \qquad \Gamma := 2^K, \qquad \Delta := \frac{S_{\max}}{\Gamma}.$$
  Because $S_{\max} < 2^b$ and $n < 2^{\lceil \log_2(n + 1) \rceil}$, we have the following **explicit non-asymptotic bounds** for all $n \ge 2$ and all $a_1, \dots, a_n \ge 1$:
  $$\Gamma \ge 2^{30} n^2 S_{\max}^3 \ge 2^{41}, \qquad n^2 \Delta^3 = \frac{n^2 S_{\max}^3}{\Gamma^3} \le \frac{2^{-30}}{\Gamma^2}, \qquad n \Delta^2 \le \frac{2^{-30}}{n S_{\max} \Gamma} \le \frac{2^{-34}}{\Gamma}, \qquad n \Delta \le 2^{-37}, \qquad \Delta \le 2^{-38}. \tag{1}$$

Set $L := 2$, $D := 2L = 4$, $\varepsilon_0 := \frac{1}{32}$, and $\tilde{\tau}_L := \frac{1}{2} - \varepsilon_0 = \frac{15}{32}$. We specify $m = n + 3$ branches indexed by $\{0, 1, \dots, n, n+1, n+2\}$ via probabilities $(p_i, q_i, r_i)$, adjusted costs $\tilde{c}_i$, round-trip costs $c_i := \frac{\tilde{c}_i}{1 - p_i}$, stem weights $w_i := \frac{c_i}{2}$, and Weitzman indices $\tilde{\tau}_i := 1 - \frac{\tilde{c}_i}{p_i}$:

1. **Prize/commit branch $B_{n+2}$** (2 outcomes, $V_{n+2} \in \{0, 1\}$):
   $$p_{n+2} := \frac{1}{8}, \quad q_{n+2} := 0, \quad r_{n+2} := \frac{7}{8}, \quad \tilde{\tau}_{n+2} := \frac{3}{4}, \quad \tilde{c}_{n+2} := \frac{1}{32}, \quad c_{n+2} := \frac{1}{28}.$$
2. **Sentinel branch $B_0$** (2 outcomes, $V_0 \in \{0, 1\}$):
   $$p_0 := \frac{1}{1024}, \quad q_0 := 0, \quad r_0 := \frac{1023}{1024}, \quad \tilde{\tau}_0 := \frac{9}{16}, \quad \tilde{c}_0 := \frac{7}{16384}, \quad c_0 := \frac{7}{16368}.$$
3. **Switch branch $B_{n+1}$** (3 outcomes, $V_{n+1} \in \{0, \tilde{\tau}_L, 1\}$ with $\tilde{\tau}_L = \frac{15}{32}$):
   $$p_{n+1} := \frac{1}{\Gamma}, \quad r_{n+1} := \frac{40}{\Gamma}, \quad q_{n+1} := 1 - \frac{41}{\Gamma}, \quad \tilde{\tau}_{n+1} := \frac{15}{32}, \quad \tilde{c}_{n+1} := \frac{17}{32\Gamma}, \quad c_{n+1} := \frac{17}{32(\Gamma - 1)}.$$
4. **Item branches $B_1, \dots, B_n$** (3 outcomes, $V_i \in \{0, \frac{1}{2}, 1\}$):
   $$p_i := q_i := \frac{s_i}{\Gamma}, \qquad r_i := 1 - 2 p_i.$$
   Define the exact rational quantities:
   $$y := \sum_{i=1}^n (p_i + p_i^2) \le n \Delta (1 + \Delta) \le 2^{-36}, \qquad t := 2 \sum_{k=0}^5 \frac{(y/2)^k}{k!} \in (2,\; 2 + 2^{-35}). \tag{2}$$
   Define $\tau_H$ to be the unique rational solution to the linear equation $k_2(\tau_H) = t \cdot k_1(\tau_H)$, where
   $$k_1(\tau_H) := -\frac{1}{2} p_{n+2}(\tilde{\tau}_{n+2} - \tau_H)(1 - r_{n+1}) + p_{n+1}\bigl[p_{n+2}(\tilde{\tau}_{n+2} - \tilde{\tau}_L) + (1 - p_{n+2})(\tau_H - \tilde{\tau}_L)\bigr],$$
   $$k_2(\tau_H) := p_{n+1}(1 - p_{n+2})\Bigl[\bigl(\tau_H - \tfrac{1}{2}\bigr) - p_0\bigl(\tilde{\tau}_0 - \tfrac{1}{2}\bigr)\Bigr].$$
   Writing $\delta_H := \frac{3}{4} - \tau_H$, the constants simplify identically to:
   $$k_2 = \frac{7}{8\Gamma}\left(\frac{4095}{16384} - \delta_H\right), \qquad k_1 = \frac{9}{32\Gamma} - \left(\frac{1}{16} - \frac{13}{8\Gamma}\right)\delta_H,$$
   so $k_2 = t k_1$ becomes
   $$\left(\frac{t}{16} - \frac{13 t + 7}{8\Gamma}\right)\delta_H = \frac{1}{\Gamma}\left(\frac{9 t}{32} - \frac{28665}{131072}\right).$$
   Since $t \in (2, 2 + 2^{-35})$ and $\Gamma \ge 2^{41}$, the parenthetical numerator lies in $(\frac{45063}{131072}, \frac{3}{8}) \subset (\frac{11}{32}, \frac{3}{8})$ and the parenthetical denominator lies in $(\frac{7}{64}, \frac{9}{64})$, hence
   $$\frac{22}{9\Gamma} < \delta_H < \frac{24}{7\Gamma}, \qquad k_2 \in \left(\frac{1}{5\Gamma},\; \frac{1}{4\Gamma}\right), \qquad k_1 \in \left(\frac{1}{11\Gamma},\; \frac{1}{8\Gamma}\right). \tag{3}$$
   Now set for each $i \in [n]$:
   $$\beta := \frac{k_2}{2 p_{n+2}} = 4 k_2 < \frac{1}{\Gamma}, \qquad \tilde{\tau}_i := \tau_H + \beta p_i, \qquad \tilde{c}_i := p_i(1 - \tilde{\tau}_i), \qquad c_i := \frac{\tilde{c}_i}{1 - p_i}.$$
   Since $0 < \beta p_i < \frac{\Delta}{\Gamma} \le \frac{2^{-38}}{\Gamma} < \frac{22}{9\Gamma} < \delta_H$, we have the strict index chain:
   $$\frac{15}{32} = \tilde{\tau}_{n+1} < \frac{1}{2} < \frac{9}{16} = \tilde{\tau}_0 < \frac{11}{16} < \tau_H < \tilde{\tau}_i < \frac{3}{4} = \tilde{\tau}_{n+2} \qquad \forall\, i \in [n]. \tag{4}$$

### 4.2 Explicit Simple Graph Construction ($G_{\mathrm{simple}}$ and $G'_{\mathrm{simple}}$)

- **Graph $G_{\mathrm{simple}}$** (terminals $s, t$):
  - Safe fallback edge $e_M = (s, t)$ of weight $w(e_M) = L = 2$, blocking probability $0$.
  - For each branch $i \in \{0, 1, \dots, n+2\}$: a safe stem edge $(s, u_i)$ of weight $w_i = c_i / 2 > 0$ (blocking probability $0$), and:
    - For $i \in \{0, n+2\}$ (2 outcomes): two subdivided 2-edge paths $u_i - z_{i,1} - t$ and $u_i - z_{i,0} - t$, where $y_{i,1} = L - 1 - w_i > 0$ and $y_{i,0} = L - w_i > 0$:
      - $(u_i, z_{i,1})$ has weight $y_{i,1}/2$ and blocking prob $1 - p_i$; $(z_{i,1}, t)$ has weight $y_{i,1}/2$ and blocking prob $0$.
      - $(u_i, z_{i,0})$ has weight $y_{i,0}/2$ and blocking prob $0$; $(z_{i,0}, t)$ has weight $y_{i,0}/2$ and blocking prob $0$.
    - For $i \in \{1, \dots, n, n+1\}$ (3 outcomes, with $v_i^{\mathrm{mid}} = \frac{1}{2}$ for $i \in [n]$ and $v_{n+1}^{\mathrm{mid}} = \tilde{\tau}_L = \frac{15}{32}$): three subdivided 2-edge paths $u_i - z_{i,1} - t$, $u_i - z_{i,m} - t$, $u_i - z_{i,0} - t$, where $y_{i,1} = L - 1 - w_i < y_{i,m} = L - v_i^{\mathrm{mid}} - w_i < y_{i,0} = L - w_i$:
      - $(u_i, z_{i,1})$: weight $y_{i,1}/2$, blocking prob $1 - p_i$; $(z_{i,1}, t)$: weight $y_{i,1}/2$, blocking prob $0$.
      - $(u_i, z_{i,m})$: weight $y_{i,m}/2$, blocking prob $1 - \frac{q_i}{1 - p_i} = \frac{r_i}{1 - p_i} \in (0, 1)$; $(z_{i,m}, t)$: weight $y_{i,m}/2$, blocking prob $0$.
      - $(u_i, z_{i,0})$: weight $y_{i,0}/2$, blocking prob $0$; $(z_{i,0}, t)$: weight $y_{i,0}/2$, blocking prob $0$.

  **Exact realization & non-backtracking at $z_{i, k}$:**
  Upon reaching $u_i$, the traveler observes all incident edges $(u_i, z_{i, k})$ simultaneously. Because each $z_{i, k}$ has degree 2 and $(z_{i, k}, t)$ is deterministic (blocking prob $0$), traversing $(u_i, z_{i, k})$ and backtracking to $u_i$ strictly wastes $y_{i, k} > 0$ with zero information gain; hence any optimal policy committing to $(u_i, z_{i, k})$ proceeds directly to $t$ at cost $y_{i, k}$. The minimum open $(u_i, t)$ path cost $Y_i$ therefore equals $L - w_i - V_i$, where $V_i$ takes values $(1, v_i^{\mathrm{mid}}, 0)$ with exact probabilities $(p_i,\; (1 - p_i)\cdot\frac{q_i}{1 - p_i} = q_i,\; (1 - p_i)\cdot\frac{r_i}{1 - p_i} = r_i)$.
  - **Topology of $G_{\mathrm{simple}}$:** Simple undirected graph ($4n + 12$ vertices, $7n + 18$ edges), all edge weights $> 0$, all blocking probabilities $\in [0, 1)$, safe edge $e_M = (s, t)$. Removing $t$ leaves a rooted tree of **depth 2** rooted at $s$ (root $s \to u_i \to z_{i, k}$). Contracting each $z_{i, k}$ (series), merging the 2–3 parallel $(u_i, t)$ edges (parallel), contracting each $u_i$ (series), and merging all parallel $(s, t)$ edges (parallel) reduces $G_{\mathrm{simple}}$ to a single edge $(s, t)$ — proving it is **2-terminal series-parallel of SP alternation depth 4 (`S-P-S-P`)** (planar, treewidth $2$; the unsubdivided multigraph version has SP depth 3).

- **Graph $G'_{\mathrm{simple}}$ for `CTP-D` (terminals $s', t$):**
  Given the exact rational threshold $h_{\mathrm{thresh}} \in (0, L)$ defined in Section 4.5, add a new source $s'$ and two safe edges: $(s', s)$ of weight $D = 2L = 4$ (blocking prob $0$) and $e_h = (s', t)$ of weight $D + h_{\mathrm{thresh}}$ (blocking prob $0$).
  - Once at $s$, backtracking $s \to s' \to t$ via $e_h$ costs $D + (D + h_{\mathrm{thresh}}) > 2D > L = w(e_M)$, strictly dominated by taking $e_M = (s, t)$! Thus $V^*(G'_{\mathrm{simple}}) = \min(D + h_{\mathrm{thresh}},\; D + V^*(G_{\mathrm{simple}}))$, and traversing $e_h$ is the unique optimal first action at $s'$ iff $V^*(G_{\mathrm{simple}}) > h_{\mathrm{thresh}}$.
  - **Topology of $G'_{\mathrm{simple}}$:** Simple undirected graph ($4n + 13$ vertices, $7n + 20$ edges); $G'_{\mathrm{simple}} \setminus \{t\}$ is a rooted tree of **depth 3** rooted at $s'$; and $G'_{\mathrm{simple}} = ((s', s) \cdot G_{\mathrm{simple}}) \parallel e_h$ is **2-terminal series-parallel of SP alternation depth 6 (`S-P-S-P-S-P`)** (planar, treewidth $2$; the unsubdivided multigraph version has SP depth 5).

- **Polynomial bit-length & runtime:**
  Let $N_{\mathrm{in}} := n + \sum_{i=1}^n \lceil \log_2(a_i + 1) \rceil$. Then $K = O(N_{\mathrm{in}})$; all parameters $\Gamma, y, t, \tau_H, \tilde{\tau}_i, c_i, w_i, y_{i,k}$ and edge probabilities have $O(N_{\mathrm{in}})$ bits. As shown in Section 4.5, $W(\pi_P)$ and $\prod_{i=1}^n r_i$ are computed exactly in $O(n^2)$ rational operations with $O(n N_{\mathrm{in}}) = O(N_{\mathrm{in}}^2)$ bits, so $G_{\mathrm{simple}}, G'_{\mathrm{simple}}, h_{\mathrm{thresh}}$ are constructed in polynomial time.

### 4.3 Exact Bellman Equation and Non-Exposed Decomposition

At vertex $s$, the exact sufficient state is $(S, f)$ where $S \subseteq \{0, 1, \dots, n+2\}$ is the set of unvisited branches and $f := L - F \in \{0, \tilde{\tau}_L, \frac{1}{2}, 1\}$ is the best known saving among $e_M$ and visited branches. Defining $W(S, f) := L - V(S, L - f)$, the exact unrestricted CTP Bellman equation is
$$W(S, f) = \max\left\{\; f,\;\; \max_{i \in S} \mathbb{E}_{V_i}\Bigl[\max\bigl(V_i,\;\; W(S \setminus \{i\},\; \max(f, V_i)) - c_i\bigr)\Bigr]\;\right\}. \tag{5}$$
Let $\mathcal{I}_{\mathrm{PB}}$ be the classical (obligatory-inspection) Pandora's Box instance with the same $n + 3$ boxes, values $V_i$, inspection costs $\tilde{c}_i = (1 - p_i) c_i$, Weitzman indices $\tilde{\tau}_i$, amortized values $\kappa_i := \min(V_i, \tilde{\tau}_i)$, and outside option $0$. By Weitzman (*Econometrica* **47**(3), 1979) and Kleinberg–Waggoner–Weyl (*EC* 2016), its optimal payoff is $W(\pi_P) = \mathbb{E}[\max_j \kappa_j]$.

**Proposition 1 (Exact Non-Exposed Decomposition Identity).**
*Let $\pi$ be any deterministic CTP policy on $G$ that exits immediately upon observing $V_i = 1$ (which holds for every optimal policy since every $s$-$t$ path has cost $\ge L - 1$) and never revisits an already-visited branch except as its final terminal exit. For each branch $i \in \{0, \dots, n+2\}$, let $I_i, E_i, A_i \in \{0, 1\}$ indicate respectively whether $\pi$ visits $u_i$, immediately exits at $u_i$, or uses branch $i$ for its final $s$-$t$ exit, and let $E_i^{(<1)} := E_i \cdot \mathbf{1}[V_i < 1]$. Then:*
$$W(\pi) = W^{\mathrm{PB}}(\pi') + \sum_{i=0}^{n+2} c_i \Pr\bigl[E_i^{(<1)} = 1\bigr], \qquad W(\pi_P) - W^{\mathrm{PB}}(\pi') = \mathbb{E}\left[\max_{j} \kappa_j - \sum_{i=0}^{n+2} A_i \kappa_i\right] \ge 0. \tag{6}$$

*Proof.* On every realization, $\pi$ backtracks from $u_i$ iff $I_i - E_i = 1$, paying $c_i$, so $W(\pi) = \sum_i \mathbb{E}[A_i V_i - (I_i - E_i) c_i]$. Writing $E_i = E_i^{(1)} + E_i^{(<1)}$ with $E_i^{(1)} = I_i \mathbf{1}[V_i = 1]$, we have $I_i - E_i^{(1)} = I_i \mathbf{1}[V_i < 1]$. Because $I_i$ is determined before observing $V_i$, $I_i$ and $V_i$ are independent, giving $\mathbb{E}[(I_i - E_i^{(1)}) c_i] = \mathbb{E}[I_i](1 - p_i) c_i = \mathbb{E}[I_i] \tilde{c}_i$. Thus $W(\pi) = \sum_i \mathbb{E}[A_i V_i - I_i \tilde{c}_i] + \sum_i c_i \Pr[E_i^{(<1)} = 1]$. Since $A_i \le I_i$ and $I_i$ is non-anticipating, $\pi'$ is a valid obligatory-inspection policy for $\mathcal{I}_{\mathrm{PB}}$. Moreover, by (4), $V_i > \tilde{\tau}_i$ holds iff $V_i = 1$ (for $i = n+1$, $\tilde{\tau}_{n+1} = \tilde{\tau}_L$ so $V_{n+1} = \tilde{\tau}_L \not> \tilde{\tau}_{n+1}$!). Whenever $I_i = 1$ and $V_i = 1$, $\pi$ immediately exits, so $A_i = 1$. Hence $(I_i - A_i)(V_i - \tilde{\tau}_i)_+ = 0$ identically (the non-exposed property). Using $\tilde{c}_i = \mathbb{E}[(V_i - \tilde{\tau}_i)_+]$ and independence of $I_i$ and $V_i$,
$$W^{\mathrm{PB}}(\pi') = \sum_i \mathbb{E}\bigl[A_i V_i - I_i (V_i - \tilde{\tau}_i)_+\bigr] = \sum_i \mathbb{E}\bigl[A_i(V_i - (V_i - \tilde{\tau}_i)_+)\bigr] = \sum_i \mathbb{E}[A_i \kappa_i].$$
Since $\sum_i A_i \le 1$ and $\kappa_j \ge 0$, $\sum_i A_i \kappa_i \le \max_j \kappa_j$ pointwise, yielding (6). $\square$

### 4.4 Structural Lemmas: Every Optimal CTP Policy Is Normal

**Lemma 1 (Exact Weitzman Optimality at $f = \frac{1}{2}$).**
*(i) For every $S \subseteq \{0, \dots, n+2\}$, $W(S, \frac{1}{2}) = W(S \setminus \{n+1\}, \frac{1}{2})$ (branch $B_{n+1}$ is strictly never visited at $f = \frac{1}{2}$).*
*(ii) For every $S \subseteq \{0, 1, \dots, n, n+2\}$ with $0 \in S$, $W(S, \frac{1}{2}) = W^{\mathrm{PB}}(S, \frac{1}{2}) = \mathbb{E}[\max\{\frac{1}{2}, \max_{j \in S} \kappa_j\}]$, achieved by visiting $S$ in decreasing $\tilde{\tau}$-order and backtracking on every outcome $V_i < 1$.*

*Proof.*
For (i), we induct on $|S|$. If $n+1 \notin S$ there is nothing to show. Otherwise, assume $n+1 \in S$. If a policy visits any $i \in S \setminus \{n+1\}$ first, then upon any outcome $V_i < 1$ it transitions to $(S \setminus \{i\}, \frac{1}{2})$ (since $\max(\frac{1}{2}, V_i) = \frac{1}{2}$), where by the induction hypothesis $W(S \setminus \{i\}, \frac{1}{2}) = W(S \setminus \{i, n+1\}, \frac{1}{2})$ so $B_{n+1}$ is never visited. If instead a policy visits $B_{n+1}$ first at $f = \frac{1}{2}$, we have $W(S \setminus \{n+1\}, \frac{1}{2}) \ge \frac{1}{2}$ and $c_{n+1} = \frac{17}{32(\Gamma - 1)} < \frac{1}{32} = \varepsilon_0$, so $W(S \setminus \{n+1\}, \frac{1}{2}) - c_{n+1} > \frac{1}{2} - \varepsilon_0 = \tilde{\tau}_L > 0$. Thus both $V_{n+1} = \tilde{\tau}_L$ and $V_{n+1} = 0$ strictly backtrack, giving value
$$p_{n+1} \cdot 1 + (1 - p_{n+1})\bigl(W(S \setminus \{n+1\}, \tfrac{1}{2}) - c_{n+1}\bigr) = W(S \setminus \{n+1\}, \tfrac{1}{2}) + p_{n+1}\bigl(\tilde{\tau}_L - W(S \setminus \{n+1\}, \tfrac{1}{2})\bigr) < W(S \setminus \{n+1\}, \tfrac{1}{2}).$$
Hence visiting $B_{n+1}$ first is strictly dominated, completing the induction.

For (ii), we induct on $|S|$. Base case $S = \{0\}$: since $q_0 = 0$ and $\frac{1}{2} - c_0 > 0$, $V_0 = 0$ strictly backtracks, giving $p_0 + (1 - p_0)(\frac{1}{2} - c_0) = \frac{1}{2} + p_0(\tilde{\tau}_0 - \frac{1}{2}) = \frac{1}{2} + \frac{1}{16384} = W^{\mathrm{PB}}(\{0\}, \frac{1}{2})$.
For the inductive step, let $S = \{0\} \cup T$ with $T \subseteq [n] \cup \{n+2\}$ non-empty. Stopping immediately gives $\frac{1}{2} < W(\{0\}, \frac{1}{2})$. Suppose a policy $\pi$ visits $B_0$ first at $(S, \frac{1}{2})$: on $V_0 = 1$ (prob $p_0$) it exits immediately ($\kappa_0 = \tilde{\tau}_0$); on $V_0 = 0$ it backtracks (since $W(T, \frac{1}{2}) - c_0 \ge \frac{1}{2} - c_0 > 0$) and runs optimal CTP on $(T, \frac{1}{2})$. Applying Proposition 1 (with outside option $\frac{1}{2}$):
- Whenever $V_0 = 1$ and $\exists j \in T$ with $V_j = 1$, $\pi'$ takes $\kappa_0 = \tilde{\tau}_0$ while $\max_{j \in S} \kappa_j \ge \tau_H$, losing at least $\tau_H - \tilde{\tau}_0 > \frac{11}{16} - \frac{9}{16} = \frac{1}{8}$. Since $\min_{j \in T} p_j \ge \frac{8}{\Gamma}$,
  $$W^{\mathrm{PB}}(S, \tfrac{1}{2}) - W^{\mathrm{PB}}(\pi') \ge p_0 \cdot \frac{8}{\Gamma} \cdot \frac{1}{8} = \frac{1}{1024\Gamma} = \frac{2^{-10}}{\Gamma}.$$
- On the other hand, at $f = \frac{1}{2}$, for every $i \in S$ we have $\frac{1}{2} - c_i > 0$, so $V_i = 0$ never exits immediately; since $q_0 = q_{n+2} = 0$, $E_i^{(<1)} = 1$ can occur only for $i \in T \cap [n]$ on $V_i = \frac{1}{2}$ (prob $\le q_i$). Hence by (1),
  $$\sum_{i \in S} c_i \Pr\bigl[E_i^{(<1)} = 1\bigr] \le \sum_{i=1}^n q_i c_i \le n \Delta^2 \le \frac{2^{-34}}{\Gamma} < \frac{2^{-10}}{\Gamma}.$$
Thus visiting $B_0$ first yields strictly less than $W^{\mathrm{PB}}(S, \frac{1}{2})$ (which is achievable since Weitzman's policy on $S$ visits $B_0$ last). Therefore the optimal first move must be some $i \in T$. Since $0 \in S \setminus \{i\}$, the induction hypothesis gives $W(S \setminus \{i\}, \frac{1}{2}) = W^{\mathrm{PB}}(S \setminus \{i\}, \frac{1}{2}) \ge \frac{1}{2} + \frac{1}{16384}$. For $i \in [n]$, $c_i < \Delta < \frac{1}{16384}$ so $V_i = \frac{1}{2}$ and $V_i = 0$ strictly backtrack; for $i = n+2$, $q_{n+2} = 0$ and $V_{n+2} = 0$ strictly backtracks. Hence the Bellman value of choosing $i \in T$ is $p_i + (1 - p_i) W^{\mathrm{PB}}(S \setminus \{i\}, \frac{1}{2}) - \tilde{c}_i$, whose maximum over $i \in T$ equals $W^{\mathrm{PB}}(S, \frac{1}{2})$ and is achieved by choosing $\arg\max_{i \in T} \tilde{\tau}_i$. $\square$

**Lemma 2 (Exact Weitzman Optimality at $f = \tilde{\tau}_L$).**
*For every $S \subseteq \{0, 1, \dots, n, n+2\}$ with $0 \in S$, $W(S, \tilde{\tau}_L) = W^{\mathrm{PB}}(S, \tilde{\tau}_L) = \mathbb{E}[\max\{\tilde{\tau}_L, \max_{j \in S} \kappa_j\}]$, achieved by visiting $S$ in decreasing $\tilde{\tau}$-order and backtracking on every outcome $V_i < 1$.*

*Proof.* Identical induction on $|S|$. Base case $S = \{0\}$: $q_0 = 0$ and $\tilde{\tau}_L - c_0 > 0$, giving $\tilde{\tau}_L + p_0(\tilde{\tau}_0 - \tilde{\tau}_L) = W^{\mathrm{PB}}(\{0\}, \tilde{\tau}_L)$. For $S = \{0\} \cup T$ ($T \ne \emptyset$), visiting $B_0$ first loses $\ge \frac{2^{-10}}{\Gamma}$ in $W^{\mathrm{PB}}$ while the backtrack-avoidance bonus on $T$ is at most $\sum_{i=1}^n q_i c_i \le \frac{2^{-34}}{\Gamma}$ (since $\tilde{\tau}_L - c_i > 0$ forbids exiting on $V_i = 0$). For any $i \in T$, since $0 \in S \setminus \{i\}$, on $V_i = \frac{1}{2}$ Lemma 1 gives $W(S \setminus \{i\}, \frac{1}{2}) - c_i \ge \frac{1}{2} + \frac{1}{16384} - c_i > \frac{1}{2}$ (strictly backtrack!), and on $V_i = 0$ we strictly backtrack by induction. Thus the Bellman recurrence matches $\mathcal{I}_{\mathrm{PB}}$ identically. $\square$

**Definition (Normal CTP Policy).**
For any permutation $\sigma$ of $\{0, 1, \dots, n+2\}$ with $\sigma(n+3) = n+2$ and $\sigma(n+2) = 0$, the **normal policy $\pi_\sigma$** visits boxes in order $\sigma(1), \dots, \sigma(n+2)$ while observing $V = 0$, backtracking on $V = 0$; exits immediately upon observing $V = 1$; switches to backtracking and running Weitzman's index policy upon observing any middle value $V_i = \frac{1}{2}$ ($i \in [n]$) or $V_{n+1} = \tilde{\tau}_L$ (exact by Lemmas 1–2 since $0$ remains unvisited); and commits immediately to $B_{n+2}$ (exiting on both $V_{n+2} = 1$ and $V_{n+2} = 0$) if all earlier $n + 2$ boxes yield $0$.

For any normal policy $\pi_\sigma$, Proposition 1 yields the **exact zero-error identity**:
$$W(\pi_\sigma) = W(\pi_P) + \tilde{c}_{n+2} \prod_{j=0}^{n+1} r_j - \mathcal{L}(\sigma), \qquad \mathcal{L}(\sigma) := \sum_{i=0}^{n+2} p_i \, g\bigl(i, T_\sigma(i)\bigr) \prod_{j=1}^{\sigma^{-1}(i) - 1} r_{\sigma(j)}, \tag{7}$$
where $T_\sigma(i) := \{j : \sigma^{-1}(j) > \sigma^{-1}(i) \text{ and } \tilde{\tau}_j > \tilde{\tau}_i\}$ and $g(i, T) := \mathbb{E}[(\max_{j \in T} \kappa_j - \tilde{\tau}_i)_+]$.
*(Check: the only event with $E_j^{(<1)} = 1$ is committing to $B_{n+2}$ on $V_{n+2} = 0$ after all earlier boxes yield $0$, giving bonus $c_{n+2}(1 - p_{n+2})\prod_{j=0}^{n+1} r_j = \tilde{c}_{n+2}\prod_{j=0}^{n+1} r_j$. For $W(\pi_P) - W^{\mathrm{PB}}(\pi_\sigma')$, if a middle value $V_k \in \{\tilde{\tau}_L, \frac{1}{2}\}$ is seen first, Weitzman's policy on the remaining boxes achieves $\max(\kappa_k, \max_{j \text{ remaining}} \kappa_j) = \max_{\text{all } j} \kappa_j$ — noting that when $k \in [n]$ yields $\frac{1}{2}$, skipping $B_{n+1}$ incurs zero loss since $\kappa_{n+1} \le \tilde{\tau}_L < \frac{1}{2}$; if all earlier boxes yield $0$, committing to $B_{n+2}$ achieves $\kappa_{n+2} = \max_{\text{all } j} \kappa_j$. Hence $\sum_i A_i \kappa_i < \max_j \kappa_j$ occurs strictly and solely when all boxes before $i$ yield $0$ and $V_i = 1$, contributing $p_i g(i, T_\sigma(i)) \prod_{j < \sigma^{-1}(i)} r_{\sigma(j)}$.)*

**Lemma 3 (Benchmark Lower Bound).**
*The optimal CTP saving satisfies $W^* - W(\pi_P) > \frac{7}{8\Gamma}$.*

*Proof.* Evaluate (7) on the normal permutation $\sigma_0$ placing $B_{n+1}$ first, then $B_1, \dots, B_n$, then $B_0$, then $B_{n+2}$:
- Commit bonus: $\tilde{c}_{n+2} r_0 r_{n+1} \prod_{i=1}^n r_i = \frac{1}{32}\cdot\frac{1023}{1024}\cdot\frac{40}{\Gamma}\prod_{i=1}^n(1 - 2p_i) > \frac{1}{32}\cdot\frac{1023}{1024}\cdot\frac{40}{\Gamma}(1 - 2^{-36}) > \frac{39}{32\Gamma}$.
- Loss $\mathcal{L}(\sigma_0)$:
  - $B_{n+1}$ term: $p_{n+1} g(n+1, [n] \cup \{0, n+2\}) \le \frac{1}{\Gamma}(\frac{3}{4} - \frac{15}{32}) = \frac{9}{32\Gamma}$;
  - $[n]$ terms: $\le r_{n+1} \sum_{i=1}^n p_i \cdot \frac{1}{8} \le \frac{40}{\Gamma} \cdot 2^{-40} < \frac{1}{32\Gamma}$;
  - $B_0$ term: $\le r_{n+1} p_0 p_{n+2} (\frac{3}{4} - \frac{9}{16}) = \frac{40}{\Gamma}\cdot\frac{3}{131072} < \frac{1}{32\Gamma}$.
Hence $W^* - W(\pi_P) \ge W(\pi_{\sigma_0}) - W(\pi_P) > \frac{39 - 11}{32\Gamma} = \frac{7}{8\Gamma}$. $\square$

**Lemma 4 (Every Optimal CTP Policy Is Normal with $\sigma^*(n+3) = n+2$ and $\sigma^*(n+2) = 0$).**
*Let $\pi^*$ be any optimal deterministic CTP policy from $(S_{\mathrm{all}}, 0)$. Then $\pi^* = \pi_{\sigma^*}$ for some permutation $\sigma^*$ with $\sigma^*(n+3) = n+2$ and $\sigma^*(n+2) = 0$.*

*Proof.* We prove three claims in sequence.

1. *Claim 4a: $\pi^*$ must visit all $n + 2$ boxes $\{0, 1, \dots, n, n+1\}$ along the all-zero path (backtracking on $V = 0$) and commit to $B_{n+2}$ last.*
   First suppose for contradiction that $\Pr[E_{n+2}^{(<1)} = 1] = 0$. We bound $\sum_{i \ne n+2} c_i \Pr[E_i^{(<1)} = 1]$:
   - For $i \in [n]$: $\pi^*$ cannot exit on $V_i = 0$ while $B_{n+1}$ is unvisited, since backtracking ($c_i < 2^{-38}$) and committing to $B_{n+1}$ gains $\ge \mathbb{E}[V_{n+1}] - c_i > \frac{14}{32} - 2^{-38} > 0$. Hence $E_i^{(<1)} = 1$ on $V_i = 0$ requires $B_{n+1}$ to have already yielded $V_{n+1} = 0$ (prob $\le r_{n+1} = \frac{40}{\Gamma}$), while $V_i = \frac{1}{2}$ has prob $q_i$. Thus $\sum_{i=1}^n c_i \Pr[E_i^{(<1)} = 1] \le \sum_{i=1}^n c_i(q_i + r_{n+1}) \le n\Delta^2 + \frac{40}{\Gamma} n\Delta < \frac{2^{-30}}{\Gamma}$.
   - For $i = 0$: $q_0 = 0$, and exiting on $V_0 = 0$ while $B_{n+1}$ is unvisited is strictly suboptimal since $c_0 < \frac{1}{2000} \ll \mathbb{E}[V_{n+1}]$. Hence $c_0 \Pr[E_0^{(<1)} = 1] \le c_0(1 - p_0) r_{n+1} = \tilde{c}_0 r_{n+1} = \frac{7}{16384}\cdot\frac{40}{\Gamma} < \frac{1}{50\Gamma}$.
   - For $i = n+1$: exiting on $V_{n+1} = 0$ while $B_{n+2}$ is unvisited is strictly suboptimal ($\mathbb{E}[V_{n+2}] = \frac{1}{8} \gg c_{n+1}$). Exiting on $V_{n+1} = \tilde{\tau}_L$ while ANY box $j \in \{0, 1, \dots, n, n+2\}$ remains unvisited is ALSO strictly suboptimal: backtracking ($c_{n+1} = \frac{17}{32(\Gamma - 1)} < \frac{18}{32\Gamma}$) and probing $j$ (exiting only on $V_j = 1$) yields net gain above $\tilde{\tau}_L$ at least $p_j(\tilde{\tau}_j - \tilde{\tau}_L) \ge \min(\frac{1}{16384},\; \frac{8}{\Gamma}(\frac{9}{16} - \frac{15}{32})) = \frac{24}{32\Gamma} > c_{n+1}$! Thus $E_{n+1}^{(<1)} = 1$ requires ALL other boxes (including $B_{n+2}$) to have already yielded $0$ (prob $\le r_{n+2} = \frac{7}{8}$), so $c_{n+1} \Pr[E_{n+1}^{(<1)} = 1] \le \tilde{c}_{n+1} \cdot \frac{7}{8} = \frac{119}{256\Gamma} < \frac{1}{2\Gamma}$.
   Summing via Proposition 1 gives $W(\pi^*) - W(\pi_P) < \frac{1}{2\Gamma} + \frac{1}{50\Gamma} + \frac{2^{-30}}{\Gamma} < \frac{5}{8\Gamma} < \frac{7}{8\Gamma}$, contradicting Lemma 3!

   Therefore $\pi^*$ exits immediately on $V_{n+2} = 0$ at some node of the decision tree. Since $\tilde{\tau}_L - c_{n+2} = \frac{15}{32} - \frac{1}{28} > 0$, this node must have $f = 0$ (on the unique all-zero path). Moreover, NO other box $j$ can remain unvisited at this node:
   - If $B_{n+1}$ remained unvisited, backtracking on $V_{n+2} = 0$ and committing to $B_{n+1}$ gives $\mathbb{E}[V_{n+1}] - c_{n+2} > \frac{14}{32} - \frac{1}{28} > 0$, beating $0$;
   - If $j \in [n] \cup \{0\}$ remained unvisited, visiting $j$ first and committing to $B_{n+2}$ on $V_j = 0$ (and backtracking to probe $B_{n+2}$ on $V_j = \frac{1}{2}$) yields saving $\ge p_{n+2} + p_j(\tilde{\tau}_j - p_{n+2}) > p_{n+2} = \mathbb{E}[V_{n+2}]$ (since $\tilde{\tau}_j \ge \frac{9}{16} > \frac{1}{8} = p_{n+2}$).
   Hence the all-zero path of $\pi^*$ visits a permutation $\sigma^*(1), \dots, \sigma^*(n+2)$ of $\{0, 1, \dots, n, n+1\}$ (backtracking on $V = 0$ at each) and commits to $\sigma^*(n+3) = n+2$.

2. *Claim 4b: $B_0$ must be placed at $\sigma^*(n+2) = 0$ along the all-zero path.*
   - First, if $\sigma^{*-1}(0) < \sigma^{*-1}(n+1)$, then on the event that all boxes before $B_0$ yield $0$, $V_0 = 1$, and $V_{n+2} = 1$ (probability $\ge (\prod_{i=1}^n r_i) p_0 p_{n+2} > \frac{1}{2}\cdot\frac{1}{1024}\cdot\frac{1}{8} = 2^{-14}$), $\pi^{*\prime}$ stops at $\kappa_0 = \tilde{\tau}_0 = \frac{9}{16}$ while $\max_j \kappa_j = \frac{3}{4}$, losing $\frac{3}{16}$. Hence $W(\pi_P) - W^{\mathrm{PB}}(\pi^{*\prime}) \ge 3 \cdot 2^{-18}$, while the total backtrack-avoidance bonus $\sum_i c_i \Pr[E_i^{(<1)} = 1] \le \tilde{c}_{n+2} r_{n+1} + \sum_{i=1}^n q_i c_i \le \frac{41}{32\Gamma} \ll 3 \cdot 2^{-18}$ (note $E_{n+1}^{(<1)} = 0$ because $n+2$ is still unvisited when $B_{n+1}$ is visited on the all-zero path, and $B_{n+1}$ is skipped at $f = \frac{1}{2}$). Thus $W(\pi^*) < W(\pi_P) < W(\pi_{\sigma_0})$, contradiction! So $\sigma^{*-1}(0) > \sigma^{*-1}(n+1)$.
   - Second, suppose for contradiction that $\sigma^*(k) = 0$ and $\sigma^*(k+1) = i \in [n]$ for some $k > \sigma^{*-1}(n+1)$. Let $S_k = \{\sigma^*(k), \dots, \sigma^*(n+3)\}$ be the remaining boxes at step $k$ on the all-zero path (note $n+1 \notin S_k$, and $0, i, n+2 \in S_k$). Compare the value of $\pi^*$ from $(S_k, 0)$ against swapping $(B_0, B_i) \mapsto (B_i, B_0)$ and running optimal CTP on $(S_k \setminus \{0, i\}, 0)$ after $(0, 0)$:
     - Since $n+2 \in S_k \setminus \{0, i\}$, in $\pi^*$ branch $B_i$ backtracks on $V_i = \frac{1}{2}$ (as $W(S_k \setminus \{0, i\}, \frac{1}{2}) - c_i \ge \frac{1}{2} + \frac{1}{32} - c_i > \frac{1}{2}$). Moreover, by Proposition 1, $W(S_k \setminus \{0, i\}, \frac{1}{2}) \le M_0 + n\Delta^2$, where $M_0 := W^{\mathrm{PB}}(S_k \setminus \{0, i\}, \frac{1}{2}) \ge W^{\mathrm{PB}}(\{n+2\}, \frac{1}{2}) = \frac{17}{32}$.
     - Using $p_j - (1 - p_j) c_j = p_j \tilde{\tau}_j$, the $W(S_k \setminus \{0, i\}, 0)$ terms cancel identically (both have coefficient $(1 - p_0) r_i$), and by Lemma 1 ($0 \in S_k \setminus \{i\}$) the swapped policy achieves $W(S_k \setminus \{i\}, \frac{1}{2}) = W^{\mathrm{PB}}(S_k \setminus \{i\}, \frac{1}{2}) \ge M_0$. Therefore:
       $$\mathrm{Val}(\mathrm{Original}) \le p_0 \tilde{\tau}_0 + (1 - p_0)\bigl[p_i \tilde{\tau}_i + q_i(M_0 + n\Delta^2)\bigr] + (1 - p_0) r_i W(S_k \setminus \{0, i\}, 0),$$
       $$\mathrm{Val}(\mathrm{Swapped}) \ge p_i \tilde{\tau}_i + q_i M_0 + r_i p_0 \tilde{\tau}_0 + (1 - p_0) r_i W(S_k \setminus \{0, i\}, 0).$$
     - Subtracting and substituting $q_i = p_i$ and $1 - r_i = 2 p_i$:
       $$\mathrm{Val}(\mathrm{Swapped}) - \mathrm{Val}(\mathrm{Original}) \ge p_0 p_i \bigl(\tilde{\tau}_i + M_0 - 2\tilde{\tau}_0\bigr) - p_i n\Delta^2.$$
     - Since $\tilde{\tau}_i > \frac{11}{16} = \frac{22}{32}$, $M_0 \ge \frac{17}{32}$, and $2\tilde{\tau}_0 = \frac{36}{32}$, we have $\tilde{\tau}_i + M_0 - 2\tilde{\tau}_0 > \frac{3}{32}$, so
       $$\mathrm{Val}(\mathrm{Swapped}) - \mathrm{Val}(\mathrm{Original}) > p_i\left(\frac{3}{32768} - 2^{-34}\right) > 0,$$
       contradicting the optimality of $\pi^*$! Hence $\sigma^*(n+2) = 0$.

3. *Claim 4c: $\pi^*$ is normal.*
   Because $\sigma^*(n+2) = 0$ and $\sigma^*(n+3) = n+2$, at every step $k \le n+1$ along the all-zero path both $0$ and $n+2$ remain unvisited. Hence upon seeing any middle outcome ($\frac{1}{2}$ or $\tilde{\tau}_L$), Lemmas 1–2 imply backtracking strictly beats staying at $u_{\sigma^*(k)}$ (since $\frac{1}{16384} > \max(c_i, c_{n+1})$) and the continuation is identically Weitzman's index policy. Thus $\pi^* = \pi_{\sigma^*}$. $\square$

### 4.5 Explicit Non-Asymptotic Error Budget and Threshold Separation

For any normal permutation $\sigma$ (with $\sigma(n+3) = n+2$ and $\sigma(n+2) = 0$), let $T_{\mathrm{before}} := \{i \in [n] : \sigma^{-1}(i) < \sigma^{-1}(n+1)\}$ and $T_{\mathrm{after}} := [n] \setminus T_{\mathrm{before}}$. Define
$$f(T_{\mathrm{before}}) := \prod_{i \in T_{\mathrm{before}}} r_i = \prod_{i \in T_{\mathrm{before}}}(1 - 2p_i), \qquad g(T_{\mathrm{after}}) := \prod_{i \in T_{\mathrm{after}}}(1 - p_i), \qquad x := \sum_{i \in T_{\mathrm{before}}}(p_i + p_i^2), \qquad z := \frac{1}{2}\sum_{i \in T_{\mathrm{after}}} p_i^2,$$
and define the $\sigma$-independent constants
$$g_H := p_{n+2}(\tilde{\tau}_{n+2} - \tau_H), \qquad D_L := (1 - p_{n+2})(1 - p_0)\bigl(\tfrac{1}{2} - \tilde{\tau}_L\bigr),$$
$$C_0 := \frac{g_H}{2}\left(1 - r_{n+1}\prod_{i=1}^n r_i\right) - \frac{1}{2} k_2 \sum_{i=1}^n p_i^2 + \Bigl(-p_{n+1} D_L + p_0 p_{n+2}(\tilde{\tau}_{n+2} - \tilde{\tau}_0) r_{n+1}\Bigr)\prod_{i=1}^n r_i.$$
Define the smooth strictly convex function $h(u) := e^{-2u}(1 - t e^{-y + u}) = e^{-2u} - t e^{-y - u}$.

**Lemma 5 (Explicit Approximation of $\mathcal{L}(\sigma)$ by $h(x)$).**
*For every normal permutation $\sigma$,*
$$\left|\frac{\mathcal{L}(\sigma) - C_0}{k_1} - h(x)\right| < \frac{2^{-23}}{\Gamma^2}. \tag{8}$$

*Proof.* Split $\mathcal{L}(\sigma)$ in (7) into its four parts: $T_{\mathrm{before}}$, $B_{n+1}$, $T_{\mathrm{after}}$, and $B_0$.
1. *Exact $B_0$ term:* Since $T_\sigma(0) = \{n+2\}$, the $B_0$ contribution is $p_0 p_{n+2}(\tilde{\tau}_{n+2} - \tilde{\tau}_0) r_{n+1} \prod_{i=1}^n r_i$ (absorbed identically into $C_0$).
2. *Bounds on $g_i$ ($i \in [n]$):* Since $B_0 \notin T_\sigma(i)$ (as $\tilde{\tau}_0 < \tilde{\tau}_i$) and $p_{n+2}(\tilde{\tau}_{n+2} - \tilde{\tau}_i) = g_H - p_{n+2}\beta p_i = g_H - \frac{1}{2} k_2 p_i$, we have $g_i = g_H - \frac{1}{2} k_2 p_i + E_i^{(g)}$ where
   $$0 \le E_i^{(g)} = (1 - p_{n+2})\mathbb{E}\Bigl[\max_{j \in T_\sigma(i) \setminus \{n+2\}} (\kappa_j - \tilde{\tau}_i)_+\Bigr] \le \sum_{j=1}^n p_j (\tilde{\tau}_j - \tau_H) = \sum_{j=1}^n 4 k_2 p_j^2 \le 4 k_2 n \Delta^2.$$
3. *Exact $B_{n+1}$ approximation:* Let $M := \max_{j \in T_{\mathrm{after}} \cup \{0, n+2\}} \kappa_j$, and let $g_L$ be the expectation $\mathbb{E}[(M - \tilde{\tau}_L)_+]$ when each $\tilde{\tau}_j$ ($j \in T_{\mathrm{after}}$) is replaced by $\tau_H$. By (4), the values of $M$ above $\tilde{\tau}_L = \frac{15}{32}$ are $\tilde{\tau}_{n+2}$ (prob $p_{n+2}$), $\tau_H$ (prob $(1 - p_{n+2})(1 - g(T_{\mathrm{after}}))$), $\tilde{\tau}_0$ (prob $(1 - p_{n+2}) g(T_{\mathrm{after}}) p_0$), and $\frac{1}{2}$ (prob $(1 - p_{n+2})(1 - p_0)(g(T_{\mathrm{after}}) - f(T_{\mathrm{after}}))$). Evaluating the expectation (and noting that $\tilde{\tau}_L$ cancels cleanly from the $g(T_{\mathrm{after}})$ coefficient: $(\tau_H - \tilde{\tau}_L) - p_0(\tilde{\tau}_0 - \tilde{\tau}_L) - (1 - p_0)(\frac{1}{2} - \tilde{\tau}_L) = (\tau_H - \frac{1}{2}) - p_0(\tilde{\tau}_0 - \frac{1}{2})$!) gives
   $$p_{n+1} g_L = p_{n+1}\bigl[p_{n+2}(\tilde{\tau}_{n+2} - \tilde{\tau}_L) + (1 - p_{n+2})(\tau_H - \tilde{\tau}_L)\bigr] - k_2 g(T_{\mathrm{after}}) - p_{n+1} D_L f(T_{\mathrm{after}}),$$
   with error $0 \le g_{n+1} - g_L \le (1 - p_{n+2})(1 - g(T_{\mathrm{after}})) \cdot 4 k_2 \Delta \le 4 k_2 n \Delta^2$.
4. *Telescoping sums over $T_{\mathrm{before}}$ and $T_{\mathrm{after}}$:* Because $\frac{p_i}{1 - r_i} = \frac{1}{2}$ for every $i \in [n]$, induction gives the exact identity $\sum_{a=1}^{|U|} p_{u_a}\prod_{b=1}^{a-1} r_{u_b} = \frac{1}{2}(1 - \prod_{u \in U} r_u)$ for any ordered subset $U \subseteq [n]$. Applying this to $T_{\mathrm{before}}$ and $T_{\mathrm{after}}$, noting $f(T_{\mathrm{before}}) f(T_{\mathrm{after}}) = \prod_{i=1}^n r_i$ and $-\frac{1}{2} k_2 \sum_{i \in T_{\mathrm{before}}} p_i^2 = -\frac{1}{2} k_2 \sum_{i=1}^n p_i^2 + k_2 z$, yields
   $$\mathcal{L}(\sigma) - C_0 = k_1 f(T_{\mathrm{before}}) - k_2 f(T_{\mathrm{before}}) g(T_{\mathrm{after}}) + k_2 z + \mathcal{E}_1,$$
   where $|\mathcal{E}_1|$ is bounded by summing the four residual pieces:
   - $\sum_{i \in [n]} p_i E_i^{(g)} \le 4 k_2 n^2 \Delta^3$;
   - dropping $\prod_{j < \sigma^{-1}(i)} r_{\sigma(j)} \in [1 - 2 n \Delta, 1]$ on $-\frac{1}{2} k_2 \sum_{i \in T_{\mathrm{before}}} p_i^2$: $\le k_2 n^2 \Delta^3$;
   - $p_{n+1}(g_{n+1} - g_L) f(T_{\mathrm{before}}) \le \frac{4 k_2 n \Delta^2}{\Gamma}$;
   - $T_{\mathrm{after}}$ quadratic + $E_i^{(g)}$ terms multiplied by $r_{n+1} = \frac{40}{\Gamma}$: $\le \frac{40}{\Gamma}(\frac{1}{2} k_2 n \Delta^2 + 4 k_2 n^2 \Delta^3) \le \frac{21 k_2 n \Delta^2}{\Gamma}$.
   Dividing by $k_1$ (using $k_2 / k_1 = t < 3$ and (1)):
   $$\frac{|\mathcal{E}_1|}{k_1} \le 3\left(5 n^2 \Delta^3 + \frac{25 n \Delta^2}{\Gamma}\right) \le \frac{15 \cdot 2^{-30} + 75 \cdot 2^{-34}}{\Gamma^2} < \frac{2^{-25}}{\Gamma^2}.$$
5. *Exponential approximation:* For $0 \le u \le \frac{1}{4}$, $0 \le -(u + \frac{u^2}{2}) - \ln(1 - u) = \sum_{k=3}^\infty \frac{u^k}{k} \le \frac{u^3}{3(1 - u)} < \frac{1}{2} u^3$. Applying this to $u = 2 p_i$ ($i \in T_{\mathrm{before}}$) and $u = p_i$ ($i \in T_{\mathrm{after}}$) gives
   $$0 \le e^{-2x} - f(T_{\mathrm{before}}) \le 4 n \Delta^3 \le \frac{2^{-29}}{\Gamma^2}, \qquad 0 \le e^{-y + x + z} - g(T_{\mathrm{after}}) \le \frac{1}{2} n \Delta^3 \le \frac{2^{-31}}{\Gamma^2},$$
   hence $|(f(T_{\mathrm{before}}) - t f(T_{\mathrm{before}}) g(T_{\mathrm{after}})) - (e^{-2x} - t e^{-y - x + z})| \le (1 + t) 4 n \Delta^3 + \frac{t}{2} n \Delta^3 < 18 n \Delta^3 < \frac{2^{-25}}{\Gamma^2}$.
   Finally, using $1 + z \le e^z \le 1 + z + z^2$ (for $0 \le z \le \frac{1}{2}$) and $1 - x - y \le e^{-y - x} \le 1$,
   $$\bigl|t(e^{-y - x + z} - e^{-y - x}) - t z\bigr| \le t\bigl((x + y) z + z^2\bigr) \le 3\bigl(4 n \Delta \cdot \tfrac{1}{2} n \Delta^2 + \tfrac{1}{4} n^2 \Delta^4\bigr) \le 7 n^2 \Delta^3 < \frac{2^{-27}}{\Gamma^2}.$$
Summing $\frac{2^{-25} + 2^{-25} + 2^{-27}}{\Gamma^2} < \frac{2^{-23}}{\Gamma^2}$ proves (8). $\square$

**Lemma 6 (Strong Convexity and Exact Threshold Separation).**
*Define the exact polynomial-time computable rational threshold*
$$h_{\mathrm{approx}}\bigl(\tfrac{y}{2}\bigr) := \left(\sum_{k=0}^5 \frac{(-y)^k}{k!}\right)\left(1 - t \sum_{k=0}^5 \frac{(-y/2)^k}{k!}\right), \qquad W_{\mathrm{thresh}} := W(\pi_P) + \tilde{c}_{n+2}\prod_{j=0}^{n+1} r_j - \left(C_0 + k_1 h_{\mathrm{approx}}\bigl(\tfrac{y}{2}\bigr) + \frac{k_1}{\Gamma^2}\right),$$
*and $h_{\mathrm{thresh}} := L - W_{\mathrm{thresh}}$. Then:*
- *If $(a_1, \dots, a_n)$ is a **YES** instance of `PARTITION`, then $V^*(G_{\mathrm{simple}}) < h_{\mathrm{thresh}} - \frac{k_1}{2\Gamma^2}$ (and $(s', s)$ is the unique optimal first action in $G'_{\mathrm{simple}}$).*
- *If $(a_1, \dots, a_n)$ is a **NO** instance of `PARTITION`, then $V^*(G_{\mathrm{simple}}) > h_{\mathrm{thresh}} + \frac{22 k_1}{\Gamma^2}$ (and $e_h = (s', t)$ is the unique optimal first action in $G'_{\mathrm{simple}}$).*

*Proof.*
First, note $y \le \frac{2 n S_{\max}}{\Gamma}$, so by (1),
$$y^4 \le \frac{16 n^4 S_{\max}^4}{\Gamma^4} = \frac{16}{\Gamma^2}\left(\frac{n^2 S_{\max}^2}{\Gamma}\right)^2 \le \frac{16}{\Gamma^2}\left(\frac{2^{-30}}{S_{\max}}\right)^2 \le \frac{2^{-62}}{\Gamma^2}.$$
The unique global minimizer of $h(u) = e^{-2u} - t e^{-y - u}$ satisfies $h'(x^*) = 0 \iff x^* = y - \ln(t/2)$. Since $0 < e^{y/2} - t/2 = \sum_{k=6}^\infty \frac{(y/2)^k}{k!} < \frac{y^6}{40000} < \frac{2^{-75}}{\Gamma^2}$, we have $0 < x^* - \frac{y}{2} = -\ln(1 - e^{-y/2}(e^{y/2} - t/2)) < \frac{2^{-70}}{\Gamma^2}$.
Moreover, for all $u \in [0, \frac{1}{8}]$, $h''(u) = 4 e^{-2u} - t e^{-y - u} \in [4 e^{-1/4} - 2.01,\; 4] \subset [1, 4]$, so for all $u \in [0, \frac{1}{8}]$,
$$\frac{1}{2}(u - x^*)^2 \le h(u) - h(x^*) \le 2(u - x^*)^2. \tag{9}$$
By alternating Taylor bounds, $|h_{\mathrm{approx}}(y/2) - h(y/2)| < \frac{2^{-68}}{\Gamma^2}$, and by (9), $0 \le h(y/2) - h(x^*) \le 2(x^* - y/2)^2 < \frac{2^{-139}}{\Gamma^4}$, hence $|h_{\mathrm{approx}}(y/2) - h(x^*)| < \frac{2^{-67}}{\Gamma^2}$.

- **YES case:** Pick $I \subseteq [n]$ with $\sum_{i \in I} a_i = \sum_{i \notin I} a_i$, and let $\sigma$ be any normal permutation with $T_{\mathrm{before}} = I$, $T_{\mathrm{after}} = [n] \setminus I$. Then $\sum_{i \in T_{\mathrm{before}}} p_i = \frac{1}{2}\sum_{i=1}^n p_i$, so $|x(T_{\mathrm{before}}) - \frac{y}{2}| = |\sum_{i \in T_{\mathrm{before}}} p_i^2 - \frac{1}{2}\sum_{i=1}^n p_i^2| \le \frac{1}{2} n\Delta^2 \le \frac{2^{-35}}{\Gamma}$, giving $|x(T_{\mathrm{before}}) - x^*| \le \frac{2^{-34}}{\Gamma}$. By (9) and Lemma 5,
  $$\frac{\mathcal{L}(\sigma) - C_0}{k_1} - h_{\mathrm{approx}}\bigl(\tfrac{y}{2}\bigr) \le 2\left(\frac{2^{-34}}{\Gamma}\right)^2 + \frac{2^{-67}}{\Gamma^2} + \frac{2^{-23}}{\Gamma^2} < \frac{2^{-22}}{\Gamma^2} < \frac{1}{2\Gamma^2},$$
  hence $W^* \ge W(\pi_\sigma) > W_{\mathrm{thresh}} + \frac{k_1}{2\Gamma^2}$, i.e., $V^*(G_{\mathrm{simple}}) < h_{\mathrm{thresh}} - \frac{k_1}{2\Gamma^2}$.

- **NO case:** By Lemma 4, any optimal policy is $\pi_{\sigma^*}$ for some normal permutation $\sigma^*$ with partition $(T_{\mathrm{before}}^*, T_{\mathrm{after}}^*)$. Since $(a_1, \dots, a_n)$ has no equal-sum partition and $\sum a_i$ is even, $|\sum_{i \in T_{\mathrm{before}}^*} a_i - \frac{1}{2}\sum_{i=1}^n a_i| \ge 1$, so $|\sum_{i \in T_{\mathrm{before}}^*} s_i - \frac{1}{2}\sum_{i=1}^n s_i| \ge 8$. Thus $|x(T_{\mathrm{before}}^*) - x^*| \ge \frac{8}{\Gamma} - \frac{2^{-35}}{\Gamma} - \frac{2^{-70}}{\Gamma^2} > \frac{7}{\Gamma}$. By (9) and Lemma 5,
  $$\frac{\mathcal{L}(\sigma^*) - C_0}{k_1} - h_{\mathrm{approx}}\bigl(\tfrac{y}{2}\bigr) \ge \frac{1}{2}\left(\frac{7}{\Gamma}\right)^2 - \frac{2^{-67}}{\Gamma^2} - \frac{2^{-23}}{\Gamma^2} > \frac{23}{\Gamma^2},$$
  hence $W^* = W(\pi_{\sigma^*}) < W_{\mathrm{thresh}} - \frac{22 k_1}{\Gamma^2}$, i.e., $V^*(G_{\mathrm{simple}}) > h_{\mathrm{thresh}} + \frac{22 k_1}{\Gamma^2}$.

Finally, $W(\pi_P) = \mathbb{E}[\max_j \kappa_j] = \sum_{\ell=1}^{r} (\theta_\ell - \theta_{\ell-1})(1 - \prod_{j=0}^{n+2} \Pr[\kappa_j \le \theta_{\ell-1}])$ where $0 = \theta_0 < \theta_1 < \dots < \theta_r$ are the at most $n + 6$ distinct support values of $\kappa_j$; hence $W(\pi_P)$ and $h_{\mathrm{thresh}}$ are exact rationals of $O(N_{\mathrm{in}}^2)$ bits computable in polynomial time. Since `PARTITION` is NP-complete, Theorem 1 follows. $\square$

---

## 5. Exact Zero-Float Verification Receipt

Command:
```bash
.venv/bin/python -B -W error -u targets/fried-1207.4710-ctp-series-parallel/verify.py
```
`verify.py` uses pure stdlib `Fraction` arithmetic (zero floating-point operations and zero `/` true-division operators; exits `0`, prints `ALL_CHECKS_PASSED`):
- **Theorem 1 (`19/19` `PARTITION` instances, both YES and NO, up to $n = 5$, $|V(G'_{\mathrm{simple}})| = 33$):**
  - Mechanical verification of simplicity, strictly positive weights, probabilities in $[0, 1)$, guaranteed safe path, tree-structuredness ($G_{\mathrm{simple}} \setminus \{t\}$ depth 2; $G'_{\mathrm{simple}} \setminus \{t\}$ depth 3), and 2-terminal series-parallel reducibility (SP alternation depth 4 for $G_{\mathrm{simple}}$ and 6 for $G'_{\mathrm{simple}}$).
  - Unrestricted graph-level Bellman MDP solver (no normality assumption) confirming exact zero-error identity $W^* = W(\pi_P) + \tilde{c}_{n+2}\prod_{j=0}^{n+1} r_j - \mathcal{L}(\sigma^*)$, exact pinning of $B_0$ and $B_{n+2}$, YES margin $> +0.999 \, k_1/\Gamma^2$, NO margin $< -22 \, k_1/\Gamma^2$, and exact `CTP-D` optimal first action separation in $G'_{\mathrm{simple}}$.
- **Auxiliary Check 3 in `verify.py`:** Retained verbatim from the original script as an auxiliary sanity check on a restricted 2-hop class only; it is **not** claimed as a theorem in this proof.

---

## 6. What Is Not Established (Open Residuals)

1. **Approximability of tree-structured and series-parallel graphs:** Theorem 1 settles exact tractability negatively for **all** tree-structured and **all** series-parallel graphs. Whether **general (arbitrary-depth)** tree-structured or 2-terminal series-parallel graphs (or even arbitrary depth-3 SP graphs) admit a constant-factor or polylogarithmic approximation (or are APX-hard) remains open here. (A restricted 2-approximation for 2-hop star-to-$t$ graphs with deterministic terminal edges is archived in `notes/`.)
2. **Tighter complexity classification & approximation schemes:** Whether our restricted class admits a PTAS/FPTAS or is strongly NP-hard (as opposed to weakly NP-hard from `PARTITION`), and whether general SP-CTP lies in $\mathsf{NP}$ or is `#P`-hard / `PSPACE`-hard, remain open.
