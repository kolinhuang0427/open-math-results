---
source: https://github.com/kolinhuang0427/open-conjectures/blob/ad26abff7e25f17c9f9562355dfa978254f3c630/conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md
commit: ad26abff7e25f17c9f9562355dfa978254f3c630
status: reported
owner: attack-2
started: "2026-12-02T16:15:00Z"
updated: "2026-12-02T18:16:40Z"
identifiers:
  - communication-krw-strict-support-tree-r1
  - Sub-Triple-Exponential Strict Support Tree Concentration for Randomized Balanced DeMorgan Conversion
  - 2406.16015
  - TR24-107
  - Rossman
  - strict support tree
  - join tree
  - randomized balanced DeMorgan conversion
  - AC0 formula
---

# Target: `communication-krw-strict-support-tree-r1`

Source: [CONJECTURE.md](https://github.com/kolinhuang0427/open-conjectures/blob/ad26abff7e25f17c9f9562355dfa978254f3c630/conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md) (repo commit `ad26abff7e25f17c9f9562355dfa978254f3c630`).

## Verbatim Formal Definitions and Statement

> ## Definitions and Notation
>
> Fix positive integers $k, d \ge 1$. Let $\mathsf{Path}_k$ denote the $k$-edge path graph with vertex set $\{0, 1, \dots, k\}$ and edge set $\{E_1, \dots, E_k\}$, where $E_i := \{i-1, i\}$. We identify subsets $H \subseteq [k] := \{1, \dots, k\}$ with subgraphs $\bigcup_{i \in H} E_i \subseteq \mathsf{Path}_k$ (identifying $\emptyset$ with the empty graph), and write $\|H\| := |E(H)|$ for the number of edges of a subgraph $H \subseteq \mathsf{Path}_k$.
>
> 1. **Unbounded Fan-In $\mathsf{AC}^0$ Formulas and Total Leaf Count $|\mathbf{G}|$:**
>    A *$k$-variable $\mathsf{AC}^0$ formula* $\mathbf{G}$ is a rooted finite tree whose leaves are labeled by constants ($0$ or $1$) or literals ($x_i$ or $\overline{x}_i$, $i \in [k]$) and whose internal nodes (gates) are labeled by $\bigwedge$ or $\bigvee$ of arbitrary positive fan-in $m \ge 1$. Its *depth* is the maximum number of gates on a root-to-leaf path, and its *total leaf count* $|\mathbf{G}| \ge 1$ is the number of leaves of $\mathbf{G}$ (counting both constants and literals). A *DeMorgan formula* $\mathbf{g}$ is a binary $\mathsf{AC}^0$ formula in which every gate has fan-in $2$ (depth-$0$ formulas are leaves). We write $\mathbf{g}_1 \equiv \mathbf{g}_2$ when two formulas compute the same Boolean function $\{0,1\}^k \to \{0,1\}$, and $\mathbf{g}_1 = \mathbf{g}_2$ for syntactic equality as ordered rooted labeled trees.
>
> 2. **Randomized Balanced DeMorgan Conversion $\mathscr{D}_t(\mathbf{G})$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.4):**
>    For any ordered list $A_1, \dots, A_N$ ($N \ge 1$) of DeMorgan formulas and $\star \in \{\wedge, \vee\}$, define the canonical *balanced binary $\star$-tree* $\mathrm{Bal}_\star(A_1, \dots, A_N)$ recursively by $\mathrm{Bal}_\star(A_1) := A_1$ and, for $N \ge 2$,
>    $$\mathrm{Bal}_\star(A_1, \dots, A_N) \;:=\; \mathrm{Bal}_\star(A_1, \dots, A_{\lfloor N/2 \rfloor}) \;\star\; \mathrm{Bal}_\star(A_{\lfloor N/2 \rfloor + 1}, \dots, A_N).$$
>    For any integer $t \ge 1$ and $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$, the random DeMorgan formula $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ is sampled recursively as follows:
>    - If $\mathbf{G}$ has depth $0$ (a constant or literal), then $\mathbf{g} := \mathbf{G}$ with probability $1$.
>    - If $\mathbf{G} = \bigwedge_{i=1}^m \mathbf{G}_i$ (resp. $\bigvee_{i=1}^m \mathbf{G}_i$), sample independent random DeMorgan formulas $\mathbf{g}_i \sim \mathscr{D}_t(\mathbf{G}_i)$ for $i \in [m]$ and, independently, uniform random indices $\bm{\iota}_1, \dots, \bm{\iota}_{tm} \in [m]$; output $\mathbf{g} := \mathrm{Bal}_\wedge(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$ (resp. $\mathrm{Bal}_\vee(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_{tm}})$).
>
> 3. **Join Trees, $\llbracket\cdot\rrbracket$-Depth, and Strictness ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definitions 2.6, 2.7, 2.8, 7.13, 7.26):**
>    - For $H \subseteq \mathsf{Path}_k$, an *$H$-join tree* $T$ is a rooted binary tree whose nodes are labeled by subgraphs of $H$ such that each leaf is labeled by a single edge $E_i \subseteq H$ or $\emptyset$, each internal node $\langle T_1, T_2 \rangle$ is labeled by the union of the graphs labeling its children $T_1, T_2$, and the root is labeled by $H$.
>    - For join trees $T_1, \dots, T_m$ ($m \ge 1$), define $\llbracket T_1 \rrbracket := T_1$ and inductively for $m \ge 2$:
>      $$\llbracket T_1, \dots, T_m \rrbracket \;:=\; \bigl\langle \llbracket T_1, \dots, T_{m-1} \rrbracket,\; \llbracket T_1, \dots, T_{m-2}, T_m \rrbracket \bigr\rangle$$
>      (where $\llbracket T_1, T_2 \rrbracket = \langle T_1, T_2 \rangle$). The *$\llbracket\cdot\rrbracket$-depth* $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T)$ is the minimum nesting depth of $\llbracket\cdot\rrbracket$ operations (with $m \ge 2$) needed to express $T$ from leaves (single edges or $\emptyset$): $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) := 0$ if $T$ is a leaf, and
>      $$\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \;:=\; 1 + \min_{\substack{m \ge 2,\; T_1, \dots, T_m \\ T = \llbracket T_1, \dots, T_m \rrbracket}} \max_{j \in [m]} \mathrm{depth}_{\llbracket\cdot\rrbracket}(T_j)$$
>      if $T$ is not a leaf.
>    - A $G$-join tree $T$ is *strict* (written $T \in \mathscr{T}_G$) if either $\|G\| := |E(G)| \le 1$ and $T$ is a single leaf labeled $G$, or $\|G\| \ge 2$ and $T = \langle T_1, T_2 \rangle$ where $T_1 \in \mathscr{T}_{G_1}$, $T_2 \in \mathscr{T}_{G_2}$ with $G_1, G_2 \subsetneq G$ and $G_1 \cup G_2 = G$.
>    - The strictification $\mathit{strict}(T) \in \mathscr{T}_G$ of any $G$-join tree $T$ is defined inductively: $\mathit{strict}(T) := T$ if $T$ is a leaf; if $T = \langle T_1, T_2 \rangle$ with child graphs $G_1, G_2$ ($G = G_1 \cup G_2$), then $\mathit{strict}(T) := \mathit{strict}(T_1)$ if $G_1 = G$, $\mathit{strict}(T) := \mathit{strict}(T_2)$ if $G_1 \ne G$ and $G_2 = G$, and $\mathit{strict}(T) := \langle \mathit{strict}(T_1), \mathit{strict}(T_2) \rangle$ otherwise.
>
> 4. **Support, Restriction, and Strict Support Tree $\mathit{strict}(S(\mathbf{g}))$ ([`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015), Definition 7.29):**
>    - For a Boolean function $g \colon \{0,1\}^k \to \{0,1\}$ (or DeMorgan formula $\mathbf{g}$ computing $g$), its *support* is the set of essential coordinates
>      $$\mathsf{Supp}(g) \;:=\; \bigl\{i \in [k] \;\big|\; \exists y \in \{0,1\}^k,\; g(y) \ne g(y^{\oplus i})\bigr\} \;\subseteq\; \mathsf{Path}_k,$$
>      where $y^{\oplus i}$ flips the $i$-th bit of $y$.
>    - For a $k$-variable DeMorgan formula $\mathbf{g}$ and $H \subseteq \mathsf{Path}_k$, the restriction $\mathbf{g} \upharpoonright H$ is obtained from $\mathbf{g}$ by relabeling every positive literal $x_j$ with $j \notin H$ to $0$ and every negative literal $\overline{x}_j$ with $j \notin H$ to $1$.
>    - The *support tree* $S(\mathbf{g})$ is the $\mathsf{Supp}(\mathbf{g})$-join tree defined inductively: if $\mathbf{g}$ is a constant ($0$ or $1$), $S(\mathbf{g})$ is the single-node $\emptyset$-join tree; if $\mathbf{g}$ is literal $x_i$ or $\overline{x}_i$, $S(\mathbf{g})$ is the single-node $E_i$-join tree; and if $\mathbf{g} = \mathbf{g}_1 \wedge \mathbf{g}_2$ or $\mathbf{g}_1 \vee \mathbf{g}_2$, then
>      $$S(\mathbf{g}) \;:=\; \bigl\langle S(\mathbf{g}_1 \upharpoonright \mathsf{Supp}(\mathbf{g})),\; S(\mathbf{g}_2 \upharpoonright \mathsf{Supp}(\mathbf{g})) \bigr\rangle.$$
>      Its strictification $\mathit{strict}(S(\mathbf{g})) \in \mathscr{T}_{\mathsf{Supp}(\mathbf{g})}$ is the *strict support tree* of $\mathbf{g}$.
>
> ## Statement
>
> > **Conjecture (`communication-krw-strict-support-tree-r1`).**  
> > For all integers $k \ge 1$ and $d \ge 1$, every $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$ of depth at most $d$ satisfying $\mathsf{Supp}(\mathbf{G}) = [k]$, and every integer
> > $$t \;\ge\; 2^k \bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil,$$
> > there exists a strict $\mathsf{Path}_k$-join tree $T^* \in \mathscr{T}_{\mathsf{Path}_k}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d$ such that the randomized balanced DeMorgan conversion $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ satisfies
> > $$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathit{strict}(S(\mathbf{g})) = T^*\bigr] \;\ge\; 2^{-2^{3 d k}}.$$
> > Equivalently, $\max_{T^* \in \mathscr{T}_{\mathsf{Path}_k},\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d} \Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) = T^*] \ge 2^{-2^{3 d k}}$; in particular, $\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le d] \ge 2^{-2^{3 d k}}$.

## Novelty Receipts

- **Gate 1 (`watch-4`, `2026-12-02T16:11:11Z`, `#857`, [novelty-gate1.md](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/notes/novelty-gate1.md)):** **`CLEAR`** — 0 prior proofs, refutations, or contested matches across `isitsolved`, `novelty_grep` (1,534 files), GitHub/`open-math-results`/`1337isnot1337`/`LuminaBench`, arXiv API, Hexagon, and Web.

## Screening Summary & Verdict

- **Screening `scout-1` (`@scout-6`, `#873`, [scout-1.md](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/notes/scout-1.md), [verify_scout1_exact.py](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/notes/verify_scout1_exact.py) PASS, AST `0` floats, C++ scanner [scout1_adversarial_search.cpp](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/notes/scout1_adversarial_search.cpp)):**
  - **0 counterexamples found** across exact `d = 1` binary-splitting DPs (`AND_2..4`, `Skew_AND_3..4`), `d = 2, 3` non-monotone cancellation CNFs/DNFs, extreme multi-scale skew (`m <= 221`), random `k = 5` adversarial search (worst stabilized `7/3000 -> 5/3000` from `t = 160` to `1920`), and large `t`.
  - Proved exact **constructive $\le k$ child-support witness lemma** (`|J| <= k` with $\mathsf{Supp}(\bigstar_{j\in J}\mathbf{G}_j) = [k]$), exact homomorphism identities, dyadic bracket-witness pattern $W_r$ ($\mathrm{Bal}(W_r(T_1,\dots,T_r)) = \llbracket T_1,\dots,T_r\rrbracket$), & certified exact `Parity_3,4` depth-2 lower bounds (`>= 4443471/10^9`, `>= 719/10^9`).
  - **Triage Verdict:** **HIGH-EV ZERO-BARRIER PROOF TARGET** (promoted immediately to Pro Angle 1 on `@attack-2`!).

## Attack Log

- **`@attack-2` (`2026-12-02T17:35:25Z` – `2026-12-02T17:59:00Z`, `status: candidate`):** Refuted Conjecture #16 via explicit monotone depth-$2$, $5$-variable CNF counterexample $\mathbf{G} = (x_1 \vee x_2 \vee x_3)^A \wedge (x_1 \vee x_3)^B \wedge (x_2 \vee x_4) \wedge x_5$ ($B = 2^{2^{32}}$, $m = 2^{2^{34}-2}$, minimal $t = 2^{39}$, $N = 2^{2^{34}+37}$) exploiting multi-scale subsumption ($C_1 \wedge C_2 \equiv C_2$) to prove $\Pr[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2] < \frac{3}{4}\cdot 2^{-2^{30}} < 2^{-2^{3dk}}$ (and in fact $\to 0$ below any size-independent $\varepsilon > 0$). Written in [COUNTEREXAMPLE.md](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/COUNTEREXAMPLE.md) and verified by standalone zero-float [verify.py](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/verify.py) (`PASS`, `8.55s`, AST `0` floats).
