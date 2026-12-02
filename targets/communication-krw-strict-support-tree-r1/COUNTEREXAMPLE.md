# Counterexample to `communication-krw-strict-support-tree-r1`

**Label:** Written refutation with explicit finite counterexample, verified by exact zero-float computation (`verify.py`: `PASS`, AST `0` floats). *(Note: this write-up is an internal proof and mechanical verification, not external peer review.)*

---

## 1. Exact Verbatim Statement and Definitions

Quoted verbatim from [TARGET.md](file:///Users/kev/Documents/open-math/targets/communication-krw-strict-support-tree-r1/TARGET.md) (source: [`CONJECTURE.md`](https://github.com/kolinhuang0427/open-conjectures/blob/ad26abff7e25f17c9f9562355dfa978254f3c630/conjectures/communication-krw-strict-support-tree-r1/CONJECTURE.md), repo commit `ad26abff7e25f17c9f9562355dfa978254f3c630`, citing [`arXiv:2406.16015`](https://arxiv.org/abs/2406.16015)):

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
> **Conjecture (`communication-krw-strict-support-tree-r1`).**  
> For all integers $k \ge 1$ and $d \ge 1$, every $k$-variable $\mathsf{AC}^0$ formula $\mathbf{G}$ of depth at most $d$ satisfying $\mathsf{Supp}(\mathbf{G}) = [k]$, and every integer
> $$t \;\ge\; 2^k \bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil,$$
> there exists a strict $\mathsf{Path}_k$-join tree $T^* \in \mathscr{T}_{\mathsf{Path}_k}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d$ such that the randomized balanced DeMorgan conversion $\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})$ satisfies
> $$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathit{strict}(S(\mathbf{g})) = T^*\bigr] \;\ge\; 2^{-2^{3 d k}}.$$
> Equivalently, $\max_{T^* \in \mathscr{T}_{\mathsf{Path}_k},\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le d} \Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) = T^*] \ge 2^{-2^{3 d k}}$; in particular, $\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le d] \ge 2^{-2^{3 d k}}$.

---

## 2. Explicit Counterexample Construction ($k = 5$, $d = 2$, Monotone CNF)

The conjecture is **FALSE**. Even for a **monotone depth-$2$** $5$-variable $\mathsf{AC}^0$ CNF formula $\mathbf{G}$ with four clause types and the minimal allowed parameter $t = 2^k \lceil \log_2(|\mathbf{G}| + 2) \rceil$, we prove that
$$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2\bigr] \;<\; \frac{3}{4} \cdot 2^{-2^{30}} \;<\; 2^{-2^{3 \cdot 2 \cdot 5}}.$$
More generally, by scaling the clause multiplicities, this depth-$\le 2$ probability can be made smaller than **any** positive constant $\varepsilon > 0$ independent of $|\mathbf{G}|$.

### 2.1 Idea: Multi-Scale Subsumption

Consider the four monotone clauses on $k = 5$ variables $x_1, x_2, x_3, x_4, x_5$:
$$C_1 := x_1 \vee x_2 \vee x_3, \qquad C_2 := x_1 \vee x_3, \qquad C_3 := x_2 \vee x_4, \qquad C_4 := x_5.$$
Observe the subsumption $C_1 \wedge C_2 \equiv C_2$: adding $C_2$ to $C_1$ **eliminates** $x_2$ from the support, shrinking $\{1, 2, 3\}$ to $\{1, 3\}$.

We place $A$ copies of $C_1$, $B$ copies of $C_2$, $C = 1$ copy of $C_3$, and $D = 1$ copy of $C_4$ under a root $\bigwedge$-gate with a three-scale hierarchy $A \gg B \gg C = D = 1$:
- At the **coarse scale** of $\mathrm{Bal}_\wedge$ where the rare clauses $C_3$ and $C_4$ separate (block size $\sim m$), both $C_1$ and $C_2$ are dense in both halves. Thus the root split of $\mathit{strict}(S(\mathbf{g}))$ splits $[5]$ into a $\{C_1, C_2, C_3\}$-child with support $\{1, 2, 3, 4\}$ and a $\{C_1, C_2, C_4\}$-child with support $\{1, 3, 5\}$ (where $C_2$ subsumes $C_1$ and drops $x_2$).
- Inside the $\{C_1, C_2, C_4\}$-child (restricted to $\{1, 3, 5\}$), $C_1$ and $C_2$ both restrict to $x_1 \vee x_3$, forcing a strict $\{1, 3, 5\}$-join tree whose children have labels $\{1, 3\}$ and $\{5\}$ (in particular, one child is the leaf $E_5$).
- Inside the $\{C_1, C_2, C_3\}$-child (support $\{1, 2, 3, 4\}$), $\mathit{strict}$ descends to the **fine scale** ($O(1)$ block size) where $C_3$ separates from $\{C_1, C_2\}$. Because $A \gg B$, the sibling block of $C_3$ contains $C_1$ and misses $C_2$ with overwhelming probability, forcing a strict $\{1, 2, 3, 4\}$-join tree whose children have labels $\{1, 2, 3\}$ and $\{2, 4\}$.
- Every resulting strict $[5]$-join tree $\langle T_L, T_R \rangle$ (or $\langle T_R, T_L \rangle$) has $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \ge 3 > d = 2$.

### 2.2 Explicit Parameters

Set:
$$k := 5, \qquad d := 2, \qquad 2^{-2^{3 d k}} = 2^{-2^{30}},$$
$$K_B := 2^{32} = 4{,}294{,}967{,}296, \qquad K_m := 2^{34} - 2 = 17{,}179{,}869{,}182,$$
$$A := 2^{K_m} - 2^{K_B} - 2, \qquad B := 2^{K_B}, \qquad C := 1, \qquad D := 1.$$
Define the $5$-variable $\mathsf{AC}^0$ formula $\mathbf{G} := \bigwedge_{i=1}^m \mathbf{G}_i$ of fan-in
$$m \;:=\; A + B + C + D \;=\; 2^{K_m} \;=\; 2^{2^{34} - 2},$$
with ordered children partitioned into four disjoint index sets $I_1, I_2, I_3, I_4 \subseteq [m]$:
- $I_1 := \{1, \dots, A\}$ ($|I_1| = A$): $\mathbf{G}_i := \bigvee(x_1, x_2, x_3)$ ($3$ leaves, depth $1$);
- $I_2 := \{A + 1, \dots, A + B\}$ ($|I_2| = B$): $\mathbf{G}_i := \bigvee(x_1, x_3)$ ($2$ leaves, depth $1$);
- $I_3 := \{A + B + 1\}$ ($|I_3| = 1$): $\mathbf{G}_i := \bigvee(x_2, x_4)$ ($2$ leaves, depth $1$);
- $I_4 := \{m\}$ ($|I_4| = 1$): $\mathbf{G}_m := x_5$ ($1$ leaf, depth $0$).

*(Remark: replacing the leaf $\mathbf{G}_m = x_5$ by the fan-in-$1$ gate $\bigvee(x_5)$ leaves $|\mathbf{G}|$, $m$, $t$, $\mathscr{D}_t(\mathbf{G}_m) \equiv x_5$, and every step of the proof unchanged, yielding a strictly alternating uniform-depth-$2$ monotone CNF.)*

### 2.3 Verification of All Hypotheses of the Conjecture

1. **Positivity and depth:** Since $K_m = 2^{34} - 2 > 2^{32} + 1 = K_B + 1$, we have $A > 2^{K_m - 1} > 0$, so $A, B, C, D, m \ge 1$. Every root-to-leaf path in $\mathbf{G}$ has $2$ gates (through $I_1, I_2, I_3$) or $1$ gate (through $I_4$), so $\mathbf{G}$ has depth $2 \le d$.
2. **Full support $\mathsf{Supp}(\mathbf{G}) = [5]$:** Because $C_1 \wedge C_2 \equiv C_2$, $\mathbf{G}$ computes $(x_1 \vee x_3) \wedge (x_2 \vee x_4) \wedge x_5$. Each variable $x_i$ ($i \in [5]$) is essential, witnessed by:
   - $i = 1$: $\mathbf{G}(0,1,0,0,1) = 0 \ne 1 = \mathbf{G}(1,1,0,0,1)$;
   - $i = 2$: $\mathbf{G}(1,0,0,0,1) = 0 \ne 1 = \mathbf{G}(1,1,0,0,1)$;
   - $i = 3$: $\mathbf{G}(0,1,0,0,1) = 0 \ne 1 = \mathbf{G}(0,1,1,0,1)$;
   - $i = 4$: $\mathbf{G}(1,0,0,0,1) = 0 \ne 1 = \mathbf{G}(1,0,0,1,1)$;
   - $i = 5$: $\mathbf{G}(1,1,0,0,0) = 0 \ne 1 = \mathbf{G}(1,1,0,0,1)$.
3. **Exact leaf count $|\mathbf{G}|$ and parameter $t$:**
   $$|\mathbf{G}| \;=\; 3A + 2B + 2C + D \;=\; 3(2^{K_m} - 2^{K_B} - 2) + 2 \cdot 2^{K_B} + 2 + 1 \;=\; 3 \cdot 2^{K_m} - 2^{K_B} - 3.$$
   Hence $|\mathbf{G}| + 2 = 3 \cdot 2^{K_m} - 2^{K_B} - 1$. Since $2^{K_m} > 2^{K_B} + 1$, we have the strict inequalities
   $$2^{K_m + 1} \;=\; 2 \cdot 2^{K_m} \;<\; |\mathbf{G}| + 2 \;<\; 4 \cdot 2^{K_m} \;=\; 2^{K_m + 2},$$
   so **exactly**
   $$\bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil \;=\; K_m + 2 \;=\; 2^{34}.$$
   Choose the minimal allowed integer
   $$t \;:=\; 2^5 \bigl\lceil \log_2\bigl(|\mathbf{G}| + 2\bigr) \bigr\rceil \;=\; 2^5 \cdot 2^{34} \;=\; 2^{39}.$$
   Then the number of draws at the root $\bigwedge$-gate is an **exact power of $2$**:
   $$N \;:=\; t m \;=\; 2^{39} \cdot 2^{2^{34} - 2} \;=\; 2^{2^{34} + 37} \;=:\; 2^H, \qquad H := 2^{34} + 37.$$

Let $p_r := |I_r| / m$ ($r \in \{1, 2, 3, 4\}$) be the exact probability that a single uniform draw $\bm{\iota} \in [m]$ lands in $I_r$:
$$p_1 = \frac{A}{m}, \qquad p_2 = \frac{B}{m} = 2^{-R} \quad\bigl(R := K_m - K_B = 3 \cdot 2^{32} - 2\bigr), \qquad p_3 = p_4 = \frac{1}{m} = 2^{-K_m}.$$
Note that $p_1 > p_2$ and
$$1 - p_1 \;=\; \frac{B + 2}{m} \;=\; \frac{2^{K_B} + 2}{2^{K_m}} \;<\; 2^{K_B + 1 - K_m} \;=\; 2^{1 - R} \;<\; \frac{1}{4}.$$

---

## 3. Complete Proof of the Refutation

### Lemma 1 (Perfect Binary Structure of $\mathrm{Bal}_\wedge$ for $N = 2^H$)
Because $N = 2^H$ is a power of $2$, the outer tree $\mathrm{Bal}_\wedge(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_N})$ is a perfect complete binary tree of height $H$ whose $N$ leaves (at height $0$) hold the clause subformulas $\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_N}$. For each height $h \in \{1, \dots, H\}$, there are exactly $N / 2^h = 2^{H - h}$ internal nodes $w = (w_L, w_R)$ at height $h$, whose left and right children $w_L, w_R$ correspond to disjoint contiguous intervals of $[N]$ of exact length $s := 2^{h - 1}$.

*Proof.* Immediate by induction on $H$ from $\mathrm{Bal}_\wedge(A_1, \dots, A_{2^H}) = \mathrm{Bal}_\wedge(A_1, \dots, A_{2^{H-1}}) \wedge \mathrm{Bal}_\wedge(A_{2^{H-1}+1}, \dots, A_{2^H})$. $\square$

---

### Lemma 2 (Restriction Properties and Child-Equivalence Event $\mathcal{E}_{\text{equiv}}$)
1. For any DeMorgan formula $\mathbf{h}$ on $k$ variables and any $H \subseteq [k]$, evaluating $\mathbf{h} \upharpoonright H$ at $y \in \{0, 1\}^k$ equals evaluating $\mathbf{h}$ at $y|_H \in \{0, 1\}^k$, where $(y|_H)_j := y_j$ if $j \in H$ and $0$ if $j \notin H$. Consequently:
   - if $\mathbf{h}_1 \equiv \mathbf{h}_2$, then $\mathbf{h}_1 \upharpoonright H \equiv \mathbf{h}_2 \upharpoonright H$ for every $H \subseteq [k]$;
   - $(\mathbf{h} \upharpoonright H) \upharpoonright H' = \mathbf{h} \upharpoonright H'$ for all $H' \subseteq H \subseteq [k]$;
   - $\mathbf{h} \upharpoonright \mathsf{Supp}(\mathbf{h}) \equiv \mathbf{h}$, and hence by structural induction the root label of $S(\mathbf{h})$ is $\mathsf{Supp}(\mathbf{h})$.
2. Let $\mathcal{E}_{\text{equiv}} := \{\forall i \in [m],\; \mathbf{g}_i \equiv \mathbf{G}_i\}$. Then
   $$\Pr[\neg \mathcal{E}_{\text{equiv}}] \;<\; 2^{-(2^{30} + 2)}.$$

*Proof.*
(1) Relabeling every positive literal $x_j$ ($j \notin H$) to $0$ and every negative literal $\overline{x}_j$ ($j \notin H$) to $1$ substitutes the constant $x_j = 0$ for all $j \notin H$, giving $(\mathbf{h} \upharpoonright H)(y) = \mathbf{h}(y|_H)$. Thus $\mathbf{h}_1 \equiv \mathbf{h}_2 \implies \mathbf{h}_1 \upharpoonright H \equiv \mathbf{h}_2 \upharpoonright H$. The nested identity $(\mathbf{h} \upharpoonright H) \upharpoonright H' = \mathbf{h} \upharpoonright H'$ is immediate since $H' \subseteq H$ implies $[k] \setminus H \subseteq [k] \setminus H'$. Since $\mathbf{h}$ depends only on coordinates in $\mathsf{Supp}(\mathbf{h})$, $\mathbf{h}(y|_{\mathsf{Supp}(\mathbf{h})}) = \mathbf{h}(y)$ for all $y$, so $\mathbf{h} \upharpoonright \mathsf{Supp}(\mathbf{h}) \equiv \mathbf{h}$. For any $\mathbf{h} = \mathbf{h}_1 \star \mathbf{h}_2$ with $H = \mathsf{Supp}(\mathbf{h})$, every $i \in H$ flips $(\mathbf{h} \upharpoonright H) = (\mathbf{h}_1 \upharpoonright H) \star (\mathbf{h}_2 \upharpoonright H)$ at some $y$, hence flips $\mathbf{h}_1 \upharpoonright H$ or $\mathbf{h}_2 \upharpoonright H$, while no coordinate outside $H$ appears in $\mathbf{h}_b \upharpoonright H$; thus $\mathsf{Supp}(\mathbf{h}_1 \upharpoonright H) \cup \mathsf{Supp}(\mathbf{h}_2 \upharpoonright H) = H$, proving inductively that $S(\mathbf{h})$ has root label $\mathsf{Supp}(\mathbf{h})$.

(2) For $i \in I_4$, $\mathbf{G}_i = x_5$ has depth $0$, so $\mathbf{g}_i = x_5 \equiv \mathbf{G}_i$ with probability $1$. For $i \in I_2 \cup I_3$ (fan-in-$2$ $\bigvee$-gate), $\mathbf{g}_i \not\equiv \mathbf{G}_i$ only if one of the $2$ literals is never drawn among $2t$ independent uniform draws from $[2]$, which has probability at most $2 \cdot (1/2)^{2t} = 2 \cdot 2^{-2t}$. For $i \in I_1$ (fan-in-$3$ $\bigvee$-gate), $\mathbf{g}_i \not\equiv \mathbf{G}_i$ only if one of the $3$ literals is never drawn among $3t$ independent uniform draws from $[3]$, which has probability at most $3 \cdot (2/3)^{3t} = 3 \cdot (8/27)^t < 3 \cdot 2^{-t}$ (since $8/27 < 1/2$, i.e. $16 < 27$). By a union bound over all $i \in [m]$:
$$\Pr[\neg \mathcal{E}_{\text{equiv}}] \;\le\; 3A \cdot 2^{-t} + 2(B + C) \cdot 2^{-2t} \;<\; 3m \cdot 2^{-t} \;<\; 4m \cdot 2^{-t} \;=\; 2^{2 + K_m - t}.$$
Since $2 + K_m - t = 2 + (2^{34} - 2) - 2^{39} = -31 \cdot 2^{34} < -(2^{30} + 2)$, we obtain $\Pr[\neg \mathcal{E}_{\text{equiv}}] < 2^{-(2^{30} + 2)}$. $\square$

---

### Lemma 3 (Support Table of Clause-Type Subsets)
For each non-empty subset $M \subseteq \{C_1, C_2, C_3, C_4\}$, let $F_M := \bigwedge_{c \in M} c$. Then the exact supports $\mathsf{Supp}(F_M)$ are:

| $M$ | Simplified function $F_M$ | $\mathsf{Supp}(F_M)$ |
|---|---|---|
| $\{C_1\}$ | $x_1 \vee x_2 \vee x_3$ | $\{1, 2, 3\}$ |
| $\{C_2\},\; \{C_1, C_2\}$ | $x_1 \vee x_3$ | $\{1, 3\}$ |
| $\{C_3\}$ | $x_2 \vee x_4$ | $\{2, 4\}$ |
| $\{C_1, C_3\}$ | $(x_1 \vee x_2 \vee x_3) \wedge (x_2 \vee x_4)$ | $\{1, 2, 3, 4\}$ |
| $\{C_2, C_3\},\; \{C_1, C_2, C_3\}$ | $(x_1 \vee x_3) \wedge (x_2 \vee x_4)$ | $\{1, 2, 3, 4\}$ |
| $\{C_4\}$ | $x_5$ | $\{5\}$ |
| $\{C_1, C_4\}$ | $(x_1 \vee x_2 \vee x_3) \wedge x_5$ | $\{1, 2, 3, 5\}$ |
| $\{C_2, C_4\},\; \{C_1, C_2, C_4\}$ | $(x_1 \vee x_3) \wedge x_5$ | $\{1, 3, 5\}$ |
| $\{C_3, C_4\}$ | $(x_2 \vee x_4) \wedge x_5$ | $\{2, 4, 5\}$ |
| $\{C_1, C_3, C_4\}$ | $(x_1 \vee x_2 \vee x_3) \wedge (x_2 \vee x_4) \wedge x_5$ | $\{1, 2, 3, 4, 5\}$ |
| $\{C_2, C_3, C_4\},\; \{C_1, C_2, C_3, C_4\}$ | $(x_1 \vee x_3) \wedge (x_2 \vee x_4) \wedge x_5$ | $\{1, 2, 3, 4, 5\}$ |

Furthermore, under restriction to $H_2 := \{1, 3, 5\}$, we have $C_1 \upharpoonright H_2 = x_1 \vee 0 \vee x_3 \equiv x_1 \vee x_3$, $C_2 \upharpoonright H_2 = x_1 \vee x_3$, and $C_4 \upharpoonright H_2 = x_5$. Hence for every non-empty $M \subseteq \{C_1, C_2, C_4\}$:
$$\mathsf{Supp}(F_M \upharpoonright H_2) \;=\; \begin{cases} \{1, 3\} & \text{if } M \subseteq \{C_1, C_2\}, \\ \{5\} & \text{if } M = \{C_4\}, \\ \{1, 3, 5\} & \text{if } C_4 \in M \text{ and } M \cap \{C_1, C_2\} \ne \emptyset. \end{cases}$$

*Proof.* Direct inspection of each monotone formula (and verified across all $32$ inputs in `verify.py`, Suite 2). Note in particular for $\{C_1, C_3\}$: $x_1$ flips at $(x_1, 0, 0, 1, 0)$, $x_2$ flips at $(0, x_2, 0, 0, 0)$, $x_3$ flips at $(0, 0, x_3, 1, 0)$, and $x_4$ flips at $(1, 0, 0, x_4, 0)$. $\square$

---

### Lemma 4 (Deterministic Shape of $\mathit{strict}(S(\mathbf{g}))$ Outside $\mathcal{B}_1 \cup \mathcal{B}_2$)
For each node $w$ of the outer tree $\mathrm{Bal}_\wedge(\mathbf{g}_{\bm{\iota}_1}, \dots, \mathbf{g}_{\bm{\iota}_N})$, let $\mathbf{f}_w$ be the subformula rooted at $w$, and let
$$M(w) \;:=\; \bigl\{C_r \;\big|\; r \in \{1, 2, 3, 4\},\; \exists j \in w,\; \bm{\iota}_j \in I_r\bigr\} \;\subseteq\; \{C_1, C_2, C_3, C_4\}$$
be the non-empty set of clause types occurring among the leaves of $w$. Define two events on $(\bm{\iota}_1, \dots, \bm{\iota}_N)$:
- **$\mathcal{B}_1$:** There exists an internal node $w = (w_L, w_R)$ of $\mathrm{Bal}_\wedge$ such that $\{C_3, C_4\} \subseteq M(w)$ and at least one of $M(w_L), M(w_R)$ fails to contain $\{C_1, C_2\}$.
- **$\mathcal{B}_2$:** There exists an internal node $v = (v_L, v_R)$ of $\mathrm{Bal}_\wedge$ such that either
  $$\bigl(C_2 \in M(v_L) \;\wedge\; C_3 \in M(v_R) \;\wedge\; C_1 \notin M(v_R)\bigr) \quad\text{or}\quad \bigl(C_2 \in M(v_R) \;\wedge\; C_3 \in M(v_L) \;\wedge\; C_1 \notin M(v_L)\bigr).$$

**Claim.** On the event $\mathcal{E}_{\text{equiv}} \setminus (\mathcal{B}_1 \cup \mathcal{B}_2)$, whenever $\mathbf{g} \equiv \mathbf{G}$, the strict support tree $T := \mathit{strict}(S(\mathbf{g})) \in \mathscr{T}_{[5]}$ has the form $T = \langle T_a, T_b \rangle$ with $\{T_a, T_b\} = \{T_L, T_R\}$, where:
1. $T_L \in \mathscr{T}_{\{1, 2, 3, 4\}}$ is an internal node whose two children have root labels $\{1, 2, 3\}$ and $\{2, 4\}$ (in either order);
2. $T_R \in \mathscr{T}_{\{1, 3, 5\}}$ is an internal node whose two children have root labels $\{1, 3\}$ and $\{5\}$ (in either order), and in particular one child of $T_R$ is the single leaf $E_5$.

*Proof.* Assume $\mathcal{E}_{\text{equiv}}$, $\neg \mathcal{B}_1$, $\neg \mathcal{B}_2$, and $\mathbf{g} \equiv \mathbf{G}$. By Lemma 2(1), for every node $w$ of $\mathrm{Bal}_\wedge$ and every $H \subseteq [5]$,
$$\mathbf{f}_w \upharpoonright H \;=\; \bigwedge_{j \in w} (\mathbf{g}_{\bm{\iota}_j} \upharpoonright H) \;\equiv\; \bigwedge_{j \in w} (\mathbf{G}_{\bm{\iota}_j} \upharpoonright H) \;\equiv\; F_{M(w)} \upharpoonright H,$$
so $\mathsf{Supp}(\mathbf{f}_w \upharpoonright H) = \mathsf{Supp}(F_{M(w)} \upharpoonright H)$.

**Step 1 (Root split at $[5]$).** Since $\mathbf{g} \equiv \mathbf{G}$, the root $w_0$ of $\mathrm{Bal}_\wedge$ has $\mathsf{Supp}(\mathbf{f}_{w_0}) = [5]$. For any node $w = (w_L, w_R)$ with $\mathsf{Supp}(\mathbf{f}_w) = [5]$, restricting to $[5]$ is the identity, so $S(\mathbf{f}_w) = \langle S(\mathbf{f}_{w_L}), S(\mathbf{f}_{w_R}) \rangle$, whose children have root labels $\mathsf{Supp}(\mathbf{f}_{w_L})$ and $\mathsf{Supp}(\mathbf{f}_{w_R})$ by Lemma 2(1). By Definition 3, $\mathit{strict}$ descends from $w_0$ along nodes of support $[5]$ (taking the left child if its support is $[5]$, else the right child if its support is $[5]$). By Lemma 3, every leaf $w$ of $\mathrm{Bal}_\wedge$ has $|M(w)| = 1$ and support in $\{\{1,2,3\}, \{1,3\}, \{2,4\}, \{5\}\}$, never $[5]$. Hence the descent terminates at a unique internal node $w^* = (w^*_L, w^*_R)$ of $\mathrm{Bal}_\wedge$ satisfying
$$\mathsf{Supp}(\mathbf{f}_{w^*}) = [5], \qquad \mathsf{Supp}(\mathbf{f}_{w^*_L}) \subsetneq [5], \qquad \mathsf{Supp}(\mathbf{f}_{w^*_R}) \subsetneq [5],$$
and therefore
$$T \;=\; \mathit{strict}(S(\mathbf{g})) \;=\; \bigl\langle \mathit{strict}(S(\mathbf{f}_{w^*_L})),\; \mathit{strict}(S(\mathbf{f}_{w^*_R})) \bigr\rangle.$$
By Lemma 3, $\mathsf{Supp}(F_{M(w^*)}) = [5]$ implies $\{C_3, C_4\} \subseteq M(w^*)$. Because $\neg \mathcal{B}_1$ holds, **both** $M(w^*_L)$ and $M(w^*_R)$ contain $\{C_1, C_2\}$. Neither child can contain both $C_3$ and $C_4$, since $\{C_1, C_2, C_3, C_4\}$ has support $[5]$. As $M(w^*_L) \cup M(w^*_R) = M(w^*) \supseteq \{C_3, C_4\}$, one child $u_L \in \{w^*_L, w^*_R\}$ has $M(u_L) = \{C_1, C_2, C_3\}$ (support $H_1 := \{1, 2, 3, 4\}$) and the other child $u_R \in \{w^*_L, w^*_R\}$ has $M(u_R) = \{C_1, C_2, C_4\}$ (support $H_2 := \{1, 3, 5\}$). Set $T_L := \mathit{strict}(S(\mathbf{f}_{u_L}))$ and $T_R := \mathit{strict}(S(\mathbf{f}_{u_R}))$.

**Step 2 (Split inside $u_L$ at $H_1 = \{1, 2, 3, 4\}$).** Every leaf inside $u_L$ is a subformula $\mathbf{g}_{\bm{\iota}_j}$ of type $C_1, C_2$, or $C_3$, none of which contains $x_5$ or $\overline{x}_5$; thus $\mathbf{f}_v \upharpoonright H_1 = \mathbf{f}_v$ for every node $v$ in the $\mathrm{Bal}_\wedge$-subtree rooted at $u_L$. By Lemma 3, every leaf $v$ inside $u_L$ has $\mathsf{Supp}(\mathbf{f}_v) \in \{\{1,2,3\}, \{1,3\}, \{2,4\}\} \not\ni H_1$, so $\mathit{strict}(S(\mathbf{f}_{u_L}))$ descends along nodes of support $H_1$ to a unique internal node $v^* = (v^*_L, v^*_R)$ inside $u_L$ with
$$\mathsf{Supp}(\mathbf{f}_{v^*}) = H_1, \qquad \mathsf{Supp}(\mathbf{f}_{v^*_L}),\; \mathsf{Supp}(\mathbf{f}_{v^*_R}) \subsetneq H_1, \qquad \mathsf{Supp}(\mathbf{f}_{v^*_L}) \cup \mathsf{Supp}(\mathbf{f}_{v^*_R}) = H_1,$$
giving $T_L = \langle \mathit{strict}(S(\mathbf{f}_{v^*_L})), \mathit{strict}(S(\mathbf{f}_{v^*_R})) \rangle$. Since $M(v^*_L), M(v^*_R) \subseteq \{C_1, C_2, C_3\}$ and $4 \in H_1$ appears only in $C_3$, at least one child of $v^*$ contains $C_3$. By Lemma 3, any subset of $\{C_1, C_2, C_3\}$ containing $C_3$ together with $C_1$ or $C_2$ has support $H_1$; hence that child must have clause-type set **exactly $\{C_3\}$** (support $\{2, 4\}$, missing $C_1$). The other child must cover $\{1, 3\}$, so its clause-type set lies in $\{\{C_1\}, \{C_2\}, \{C_1, C_2\}\}$. Since $\neg \mathcal{B}_2$ holds, that other child cannot contain $C_2$; hence it has clause-type set **exactly $\{C_1\}$** (support $\{1, 2, 3\}$). Therefore $T_L \in \mathscr{T}_{\{1, 2, 3, 4\}}$ is an internal node whose two children have root labels $\{1, 2, 3\}$ and $\{2, 4\}$ (in either order), proving (1).

**Step 3 (Split inside $u_R$ at $H_2 = \{1, 3, 5\}$).** At $u_R$, $\mathsf{Supp}(\mathbf{f}_{u_R}) = H_2$, so $S(\mathbf{f}_{u_R}) = \langle S(\mathbf{f}_{u_{R,L}} \upharpoonright H_2), S(\mathbf{f}_{u_{R,R}} \upharpoonright H_2) \rangle$. More generally, for any internal node $z = (z_L, z_R)$ inside $u_R$ with $\mathsf{Supp}(\mathbf{f}_z \upharpoonright H_2) = H_2$, Lemma 2(1) yields $(\mathbf{f}_{z_b} \upharpoonright H_2) \upharpoonright H_2 = \mathbf{f}_{z_b} \upharpoonright H_2$, so
$$S(\mathbf{f}_z \upharpoonright H_2) \;=\; \bigl\langle S(\mathbf{f}_{z_L} \upharpoonright H_2),\; S(\mathbf{f}_{z_R} \upharpoonright H_2) \bigr\rangle.$$
By Lemma 3, every node $z$ inside $u_R$ satisfies $\mathsf{Supp}(\mathbf{f}_z \upharpoonright H_2) \in \{\{1, 3\}, \{5\}, \{1, 3, 5\}\}$, and every leaf of $\mathrm{Bal}_\wedge$ inside $u_R$ has $\mathsf{Supp}(\mathbf{f}_z \upharpoonright H_2) \in \{\{1, 3\}, \{5\}\} \not\ni H_2$. Hence $\mathit{strict}(S(\mathbf{f}_{u_R}))$ descends inside $u_R$ to a unique internal node $z^* = (z^*_L, z^*_R)$ whose children (restricted to $H_2$) have proper supports unioning to $\{1, 3, 5\}$, which must be $\{1, 3\}$ and $\{5\}$ (in either order). Thus $T_R = \langle \mathit{strict}(S(\mathbf{f}_{z^*_L} \upharpoonright H_2)), \mathit{strict}(S(\mathbf{f}_{z^*_R} \upharpoonright H_2)) \rangle \in \mathscr{T}_{\{1, 3, 5\}}$ has children with root labels $\{1, 3\}$ and $\{5\}$. By Definition 3, the unique strict $\{5\}$-join tree is the leaf $E_5$, proving (2). $\square$

---

### Lemma 5 (Deterministic $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \ge 3$ Lower Bound)
Every strict $[5]$-join tree $T = \langle T_a, T_b \rangle$ with $\{T_a, T_b\} = \{T_L, T_R\}$ satisfying properties (1) and (2) of Lemma 4 has
$$\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \;\ge\; 3.$$

*Proof.* Suppose for contradiction that $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \le 2$. Since $T$ is not a leaf, Definition 3 gives an integer $m \ge 2$ and join trees $U_1, \dots, U_m$ such that
$$T \;=\; \llbracket U_1, \dots, U_m \rrbracket \qquad\text{and}\qquad \max_{j \in [m]} \mathrm{depth}_{\llbracket\cdot\rrbracket}(U_j) \;\le\; 1.$$
We examine all three possibilities for $m$:

- **Case $m = 2$:** Then $T = \llbracket U_1, U_2 \rrbracket = \langle U_1, U_2 \rangle$, so $\{U_1, U_2\} = \{T_L, T_R\}$, and hence $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T_L) \le 1$. Because $T_L$ is not a leaf, there exist $r \ge 2$ and join trees $L_1, \dots, L_r$ with $T_L = \llbracket L_1, \dots, L_r \rrbracket$ and $\mathrm{depth}_{\llbracket\cdot\rrbracket}(L_j) = 0$ for all $j \in [r]$; thus every $L_j$ is a leaf, so $\|L_j\| \le 1$. By Definition 3, the two children of $T_L = \langle \llbracket L_1, \dots, L_{r-1} \rrbracket, \llbracket L_1, \dots, L_{r-2}, L_r \rrbracket \rangle$ have root labels $G_1 = S \cup L_{r-1}$ and $G_2 = S \cup L_r$, where $S := \bigcup_{j=1}^{r-2} L_j$ (empty if $r = 2$), and $G_1 \cup G_2 = \{1, 2, 3, 4\}$. Because $G_1 \cup L_r \supseteq G_1 \cup G_2 = \{1, 2, 3, 4\}$ and $\|L_r\| \le 1$, we have $\|G_1\| \ge 4 - 1 = 3$; symmetrically, $G_2 \cup L_{r-1} \supseteq \{1, 2, 3, 4\}$ and $\|L_{r-1}\| \le 1$ give $\|G_2\| \ge 3$. This contradicts property (1) of Lemma 4, which states that one child of $T_L$ has root label $\{2, 4\}$ of size $2 < 3$.

- **Case $m = 3$:** Then $T = \llbracket U_1, U_2, U_3 \rrbracket = \langle \langle U_1, U_2 \rangle, \langle U_1, U_3 \rangle \rangle$, so $T_L$ and $T_R$ have the exact same left child $U_1$. By properties (1) and (2) of Lemma 4, the root label of the left child of $T_L$ lies in $\{\{1, 2, 3\}, \{2, 4\}\}$, whereas the root label of the left child of $T_R$ lies in $\{\{1, 3\}, \{5\}\}$. These two label sets are disjoint, a contradiction.

- **Case $m \ge 4$:** Then $T = \langle \llbracket U_1, \dots, U_{m-1} \rrbracket, \llbracket U_1, \dots, U_{m-2}, U_m \rrbracket \rangle$, so $T_R$ equals $\llbracket V_1, \dots, V_{m-1} \rrbracket$ for some $m - 1 \ge 3$ join trees $V_1, \dots, V_{m-1}$. By Definition 3,
  $$T_R \;=\; \bigl\langle \llbracket V_1, \dots, V_{m-2} \rrbracket,\; \llbracket V_1, \dots, V_{m-3}, V_{m-1} \rrbracket \bigr\rangle.$$
  Since $m - 2 \ge 2$, both $\llbracket V_1, \dots, V_{m-2} \rrbracket$ and $\llbracket V_1, \dots, V_{m-3}, V_{m-1} \rrbracket$ are internal nodes (never leaves). This contradicts property (2) of Lemma 4, which states that one child of $T_R$ is the leaf $E_5$.

All three cases yield a contradiction; therefore $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T) \ge 3$. $\square$

*(Cross-check: `verify.py` Suite 3 independently enumerates all $|\mathscr{T}_{\{1,2,3\}}| \cdot |\mathscr{T}_{\{2,4\}}| \cdot |\mathscr{T}_{\{1,3\}}| \cdot |\mathscr{T}_{\{5\}}| \cdot 2^3 = 36 \cdot 2 \cdot 2 \cdot 1 \cdot 8 = 1{,}152$ strict trees $T$ satisfying Lemma 4(1)–(2) and verifies by exact recursive decomposition that $\min \mathrm{depth}_{\llbracket\cdot\rrbracket}(T) = 3$, with $0 / 1{,}152$ having depth $\le 2$.)*

---

### Lemma 6 (Elementary Zero-Approximation Upper Bounds on $\Pr[\mathcal{B}_1]$ and $\Pr[\mathcal{B}_2]$)
We have
$$\Pr[\mathcal{B}_1] \;<\; 2^{-(2^{30} + 2)} \qquad\text{and}\qquad \Pr[\mathcal{B}_2] \;<\; 2^{-(2^{30} + 2)}.$$

*Proof.* First note the elementary Bernoulli inequality: for every integer $M \ge 2$,
$$\left(1 - \frac{1}{M}\right)^{-M} \;=\; \left(1 + \frac{1}{M - 1}\right)^M \;\ge\; 1 + \frac{M}{M - 1} \;>\; 2, \qquad\text{hence}\qquad \left(1 - \frac{1}{M}\right)^M \;<\; \frac{1}{2}.$$

**Bound on $\Pr[\mathcal{B}_1]$.** Fix an internal node $w = (w_L, w_R)$ of $\mathrm{Bal}_\wedge$ at height $h \in \{1, \dots, H\}$. By Lemma 1, $|w_L| = |w_R| = s := 2^{h - 1}$ and $|w| = 2s$. Consider the sub-event $\{C_3 \in M(w) \wedge C_4 \in M(w) \wedge C_2 \notin M(w_L)\}$. Since $I_1, I_2, I_3, I_4$ are pairwise disjoint, any occurrence of $C_3$ and $C_4$ in $w$ uses two distinct positions $u, v \in w$, and $\bm{\iota}_u \in I_3, \bm{\iota}_v \in I_4$ automatically imply $\bm{\iota}_u, \bm{\iota}_v \notin I_2$. Hence
$$\{C_3 \in M(w) \wedge C_4 \in M(w) \wedge C_2 \notin M(w_L)\} \;=\; \bigcup_{\substack{u, v \in w \\ u \ne v}} \bigl\{\bm{\iota}_u \in I_3 \;\wedge\; \bm{\iota}_v \in I_4 \;\wedge\; \forall r \in w_L \setminus \{u, v\},\; \bm{\iota}_r \notin I_2\bigr\}.$$
For each fixed ordered pair $(u, v)$ of distinct positions in $w$, the sets $\{u\}$, $\{v\}$, and $w_L \setminus \{u, v\}$ are pairwise disjoint, and $|w_L \setminus \{u, v\}| \ge (s - 2)_+ := \max(s - 2, 0)$. By independence of $\bm{\iota}_1, \dots, \bm{\iota}_N$ and $0 < 1 - p_2 < 1$, each term has probability
$$p_3 p_4 (1 - p_2)^{|w_L \setminus \{u, v\}|} \;\le\; p_3 p_4 (1 - p_2)^{(s - 2)_+}.$$
Since there are $2s(2s - 1) < 4 s^2$ ordered pairs $(u, v)$, a union bound gives
$$\Pr[C_3 \in M(w) \wedge C_4 \in M(w) \wedge C_2 \notin M(w_L)] \;\le\; 4 s^2 p_3 p_4 (1 - p_2)^{(s - 2)_+}.$$
The same bound holds for $C_2 \notin M(w_R)$ by symmetry, and also for $C_1 \notin M(w_L)$ and $C_1 \notin M(w_R)$ because $p_1 > p_2 \implies 1 - p_1 < 1 - p_2$. Summing the four cases, $\Pr[\mathcal{B}_1(w)] \le 16 s^2 p_3 p_4 (1 - p_2)^{(s - 2)_+}$.

Summing over all $N / (2 \cdot 2^j)$ internal nodes at height $h = j + 1$ ($j \in \{0, \dots, H - 1\}$, $s = 2^j$):
$$\Pr[\mathcal{B}_1] \;\le\; \sum_{j = 0}^{H - 1} \frac{N}{2 \cdot 2^j} \cdot 16 \cdot (2^j)^2 p_3 p_4 (1 - p_2)^{(2^j - 2)_+} \;=\; 8 N p_3 p_4 \sum_{j = 0}^{H - 1} 2^j (1 - p_2)^{(2^j - 2)_+}.$$
Recall $p_2 = 2^{-R}$ with $R = 3 \cdot 2^{32} - 2 \ge 2$ and $H - 1 = 2^{34} + 36 > R$. Split the sum at $j = R$:
- For $0 \le j \le R$: $(1 - p_2)^{(2^j - 2)_+} \le 1$, so $\sum_{j = 0}^{R} 2^j (1 - p_2)^{(2^j - 2)_+} \le \sum_{j = 0}^{R} 2^j = 2^{R + 1} - 1 < 2 \cdot 2^R$.
- For $j = R + r$ with $r \ge 1$: we have $2^j - 2 = 2^r \cdot 2^R - 2 \ge 2^{r - 1} \cdot 2^R$ (since $2^{r - 1} \cdot 2^R \ge 2^R \ge 4 > 2$). Applying the Bernoulli fact with $M = 2^R \ge 4$ gives $(1 - p_2)^{2^R} < 1/2$, hence
  $$(1 - p_2)^{2^{R + r} - 2} \;\le\; \bigl((1 - 2^{-R})^{2^R}\bigr)^{2^{r - 1}} \;<\; 2^{-2^{r - 1}}.$$
  Therefore
  $$\sum_{r = 1}^{H - 1 - R} 2^{R + r} (1 - p_2)^{2^{R + r} - 2} \;<\; 2^R \sum_{r = 1}^{\infty} 2^{r - 2^{r - 1}}.$$
  For $r = 1$ and $r = 2$, $2^{r - 2^{r - 1}} = 1$; for every integer $r \ge 3$, an immediate induction proves $2^{r - 1} - r \ge r - 2$ (base $r = 3$: $4 - 3 = 1$; step $r \to r + 1$: $2^r - (r + 1) = (2^{r - 1} - r) + (2^{r - 1} - 1) \ge (r - 2) + 3 > (r + 1) - 2$). Hence
  $$\sum_{r = 1}^{\infty} 2^{r - 2^{r - 1}} \;\le\; 1 + 1 + \sum_{r = 3}^{\infty} 2^{-(r - 2)} \;=\; 3.$$

Combining both parts yields $\sum_{j = 0}^{H - 1} 2^j (1 - p_2)^{(2^j - 2)_+} < 5 \cdot 2^R = 5 / p_2$, so
$$\Pr[\mathcal{B}_1] \;<\; 8 N p_3 p_4 \cdot \frac{5}{p_2} \;=\; \frac{40 (t m) (1/m)(1/m)}{B/m} \;=\; \frac{40 t}{B} \;<\; \frac{2^6 \cdot 2^{39}}{2^{2^{32}}} \;=\; 2^{45 - 2^{32}} \;<\; 2^{-(2^{30} + 2)},$$
since $2^{32} - 45 = 4{,}294{,}967{,}251 > 1{,}073{,}741{,}826 = 2^{30} + 2$.

**Bound on $\Pr[\mathcal{B}_2]$.** Fix an internal node $v = (v_L, v_R)$ of $\mathrm{Bal}_\wedge$ at height $h \in \{1, \dots, H\}$, so $|v_L| = |v_R| = s := 2^{h - 1}$ and $v_L \cap v_R = \emptyset$. By independence of $(\bm{\iota}_r)_{r \in v_L}$ and $(\bm{\iota}_r)_{r \in v_R}$:
- $\Pr[C_2 \in M(v_L)] \le s p_2$ by a union bound over $v_L$;
- $\{C_3 \in M(v_R) \wedge C_1 \notin M(v_R)\} = \bigcup_{u \in v_R} \{\bm{\iota}_u \in I_3 \wedge \forall r \in v_R \setminus \{u\},\, \bm{\iota}_r \notin I_1\}$ (as $I_3 \cap I_1 = \emptyset$), so a union bound over $u \in v_R$ gives $\Pr[C_3 \in M(v_R) \wedge C_1 \notin M(v_R)] \le s p_3 (1 - p_1)^{s - 1}$.

Multiplying and adding the symmetric $(v_L \leftrightarrow v_R)$ case yields $\Pr[\mathcal{B}_2(v)] \le 2 s^2 p_2 p_3 (1 - p_1)^{s - 1}$. Summing over all $N / (2 \cdot 2^j)$ internal nodes at height $h = j + 1$ ($j \in \{0, \dots, H - 1\}$, $s = 2^j$):
$$\Pr[\mathcal{B}_2] \;\le\; \sum_{j = 0}^{H - 1} \frac{N}{2 \cdot 2^j} \cdot 2 \cdot (2^j)^2 p_2 p_3 (1 - p_1)^{2^j - 1} \;=\; N p_2 p_3 \sum_{j = 0}^{H - 1} 2^j (1 - p_1)^{2^j - 1}.$$
Because $1 - p_1 < 1/4$ and $2^j - 1 \ge j$ for all integers $j \ge 1$,
$$\sum_{j = 0}^{H - 1} 2^j (1 - p_1)^{2^j - 1} \;=\; 1 + \sum_{j = 1}^{H - 1} 2^j (1 - p_1)^{2^j - 1} \;<\; 1 + \sum_{j = 1}^{\infty} 2^j \cdot 4^{-j} \;=\; 1 + \sum_{j = 1}^{\infty} 2^{-j} \;=\; 2.$$
Therefore
$$\Pr[\mathcal{B}_2] \;<\; 2 N p_2 p_3 \;=\; 2 (t m) \cdot \frac{B}{m} \cdot \frac{1}{m} \;=\; \frac{2 t B}{m} \;=\; 2^{1 + 39 + 2^{32} - (2^{34} - 2)} \;=\; 2^{42 - 3 \cdot 2^{32}} \;<\; 2^{-(2^{30} + 2)},$$
since $3 \cdot 2^{32} - 42 = 12{,}884{,}901{,}846 > 1{,}073{,}741{,}826 = 2^{30} + 2$. $\square$

---

### Theorem (Refutation of `communication-krw-strict-support-tree-r1`)
For the explicit depth-$2$, $5$-variable monotone $\mathsf{AC}^0$ formula $\mathbf{G}$ and minimal threshold $t = 2^5 \lceil \log_2(|\mathbf{G}| + 2) \rceil = 2^{39}$ defined in Section 2.2,
$$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2\bigr] \;<\; \frac{3}{4} \cdot 2^{-2^{30}} \;<\; 2^{-2^{30}} \;=\; 2^{-2^{3 d k}}.$$
Consequently, there is **no** strict $\mathsf{Path}_5$-join tree $T^* \in \mathscr{T}_{\mathsf{Path}_5}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le 2$ satisfying
$$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathit{strict}(S(\mathbf{g})) = T^*\bigr] \;\ge\; 2^{-2^{3 d k}}.$$

*Proof.* By Lemmas 4 and 5,
$$\bigl\{\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2\bigr\} \;\subseteq\; (\neg \mathcal{E}_{\text{equiv}}) \cup \mathcal{B}_1 \cup \mathcal{B}_2.$$
By a union bound and Lemmas 2(2) and 6,
$$\Pr_{\mathbf{g} \sim \mathscr{D}_t(\mathbf{G})}\bigl[\mathbf{g} \equiv \mathbf{G} \;\wedge\; \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2\bigr] \;\le\; \Pr[\neg \mathcal{E}_{\text{equiv}}] + \Pr[\mathcal{B}_1] + \Pr[\mathcal{B}_2] \;<\; 3 \cdot 2^{-(2^{30} + 2)} \;=\; \frac{3}{4} \cdot 2^{-2^{30}} \;<\; 2^{-2^{30}}.$$
Since the event $\{\mathbf{g} \equiv \mathbf{G} \wedge \mathit{strict}(S(\mathbf{g})) = T^*\}$ is contained in $\{\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2\}$ for every $T^* \in \mathscr{T}_{\mathsf{Path}_5}$ with $\mathrm{depth}_{\llbracket\cdot\rrbracket}(T^*) \le 2$, the conjecture fails. $\square$

---

## 4. Remarks: Arbitrary Threshold Failure and Depth Sharpness

1. **No size-independent lower bound holds at $(k, d) = (5, 2)$.** Replacing $K_B = 2^{32}, K_m = 2^{34} - 2$ by any integers $K_B = 2^{r}$ ($r \ge 8$) and $K_m = 4 K_B - 2$ yields $t = 2^{r + 7}$ and total depth-$\le 2$ probability at most $2^{-31 \cdot 2^{r + 2}} + 2^{r + 13 - 2^r} + 2^{r + 10 - 3 \cdot 2^r} \to 0$ as $r \to \infty$. Thus $\Pr[\mathbf{g} \equiv \mathbf{G} \wedge \mathrm{depth}_{\llbracket\cdot\rrbracket}(\mathit{strict}(S(\mathbf{g}))) \le 2]$ cannot be bounded below by any positive function $\varepsilon(k, d) > 0$ independent of $|\mathbf{G}|$ (even for monotone CNFs at $t = 2^k \lceil \log_2(|\mathbf{G}| + 2) \rceil$).
2. **Depth $d = 2$ is sharp.** At depth $d = 1$ (a single $\bigwedge$ or $\bigvee$ gate of arbitrary fan-in over literals), no subsumption can occur among essential literals: restricting to any subset of essential variables preserves supports additively, and routing the rarest variable to its critical dyadic scale via leftmost occurrence yields a fixed depth-$1$ bracket tree with probability $\ge 2^{-O(k 2^k)} \ge 2^{-2^{3k}}$ for all $k \ge 1$. Subsumption at depth $2$ ($C_1 \wedge C_2 \equiv C_2$) is the minimal structural obstruction.

---

## 5. Exact Mechanical Verification

Run:
```bash
python3 targets/communication-krw-strict-support-tree-r1/verify.py
```
`verify.py` is 100% standalone, uses exact integer and `fractions.Fraction` arithmetic only (enforcing a strict AST self-audit with `0` float literals, `0` float calls, and `0` float/math imports), and verifies:
- **Suite 1:** All exact parameter, ceiling-logarithm, and exponent inequalities of Section 2.2 and Lemmas 2 & 6.
- **Suite 2:** Full truth-table check of $\mathsf{Supp}(\mathbf{G}) = [5]$, all $15$ clause-subset supports and all $7$ restricted supports (Lemma 3), and exhaustive verification of all $225$ root split pairs and all $49$ left-child split pairs (Lemma 4).
- **Suite 3:** Exhaustive verification of Lemma 5 across all $1{,}152$ strict $[5]$-join trees matching Lemma 4(1)–(2) using verbatim Definition 3 recursive $\llbracket\cdot\rrbracket$-decomposition.
- **Suite 4:** Exact `Fraction` checks of Bernoulli's inequality, the series bound $\sum_{r=1}^{\infty} 2^{r - 2^{r-1}} \le 3$, exact per-node inclusion-exclusion probabilities vs. Lemma 6 upper bounds across $s \in \{1, 2, 4, 8, 16, 32, 64\}$, and exact full-tree union sums for $m \in \{2^8, 2^{10}, 2^{12}\}$.
- **Suite 5:** Live end-to-end verbatim Definition 2 & Definition 4 simulation (`sample_dt`, `support_tree_raw`, `strictify`, `depth_bracket`) on scaled finite instances confirming $0$ escapes outside $(\neg \mathcal{E}_{\text{equiv}}) \cup \mathcal{B}_1 \cup \mathcal{B}_2$.
- **Suite 6:** Strict AST zero-float self-audit.
