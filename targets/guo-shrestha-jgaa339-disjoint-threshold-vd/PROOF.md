# Polynomial-Time Algorithm for Disjoint Threshold Vertex Deletion (`jgaa.00339`, §4 p. 629)

> **Status notice:** This proof and algorithm are **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying exact-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal theorem.

## 1. Exact Problem Statement and Scope

In *Journal of Graph Algorithms and Applications* (*JGAA*) **18**(4):603–631 (Dec. 2014, `doi:10.7155/jgaa.00339`), Guo and Shrestha define **Disjoint $\Pi$-Vertex Deletion (`D-Π-VD`)** (§1, p. 604) as follows (the abstract on p. 603 writes $S, S'$ for the vertex sets denoted $X, X'$ on p. 604 and throughout this proof — the identical mathematical definition):

- **Input:** A finite simple undirected graph $G = (V, E)$ with $n = |V|$ and a vertex subset $X \subseteq V$ such that $G[V \setminus X] \in \Pi$.
- **Question:** Is there a vertex subset $X' \subseteq V$ with $|X'| < |X|$ and $X \cap X' = \emptyset$ such that $G[V \setminus X'] \in \Pi$?

In §4 (*Open Problems*, p. 629), they state:

> *"First, the computational complexity of D-Π-VD for the case, when ($\le 1$)-all stars are present in $\mathcal{H}$, is partially resolved, for instance, for $\Pi$ being threshold graphs. Here, the set $\mathcal{H}$ consists of $2K_2$, $C_4$ and $P_4$."*

We **settle the threshold-graph case (`D-Threshold-VD`) affirmatively in strongly polynomial time**:

**Theorem 1.** `Disjoint Threshold Vertex Deletion` (`D-Threshold-VD`) is solvable in deterministic worst-case strongly polynomial time $O(n^{11})$.

*(In fact, the algorithm computes $\max \{ |Z| : Z \subseteq V \setminus X,\; G[X \cup Z] \text{ is threshold} \}$ exactly, and answers `YES` iff this maximum exceeds $|V \setminus X| - |X|$ and $G[X]$ is threshold. Standard iterative compression yields an $O(2^k n^{12})$-time FPT algorithm for general `Threshold Vertex Deletion` parameterized by solution size $k$; we do not claim this improves specialized branching bounds in the literature.)*

**Non-claims:** We do **not** resolve the general dichotomy for all hereditary classes $\Pi$ with ($\le 1$)-all stars in $\mathcal{H}$, nor directed `D-Π-VD`, nor the edge-deletion variant of `D-Π-VD` mentioned in §4 p. 629.

---

## 2. Preliminaries and Split-Partition Reduction

Write $Y := V \setminus X$. Since thresholdness is hereditary, a solution $X' \subseteq Y$ exists if and only if $G[X]$ is a threshold graph and there exists $Z := Y \setminus X' \subseteq Y$ with $|Z| > |Y| - |X|$ such that $G[X \cup Z]$ is a threshold graph. (If $X = \emptyset$, $|X'| < 0$ is impossible, so return `NO`; if $G[X]$ is not threshold, return `NO`.)

**Lemma 1 (Creation-order characterization; Chvátal–Hammer 1977).** A finite simple graph $H = (V_H, E_H)$ is a threshold graph (i.e., $\{2K_2, C_4, P_4\}$-free) if and only if $V_H$ admits a partition $V_H = K \sqcup I$ (allowing empty parts) and a total order $\prec$ on $V_H$ such that:
1. $K$ is a clique and $I$ is an independent set in $H$;
2. for all $u \in I$ and $v \in K$, $uv \in E_H \iff u \prec v$.

Moreover, given a split partition $(K, I)$ of $H$ ($K$ a clique, $I$ an independent set), condition (2) holds for some total order $\prec$ if and only if the bipartite graph $B_H(I, K) := (I \sqcup K, E_H \cap (I \times K))$ is $2K_2$-free (a *chain graph*).

*Proof.* A graph is $\{2K_2, C_4, P_4\}$-free iff it is obtained from $\emptyset$ by repeatedly adding an isolated vertex (placed in $I$) or a universal/dominating vertex (placed in $K$); listing vertices in insertion order yields $(K, I, \prec)$ satisfying (1)–(2). Conversely, given $(K, I, \prec)$ satisfying (1)–(2), scanning vertices in $\prec$-order shows every $u \in I$ is non-adjacent to all earlier vertices and every $v \in K$ is adjacent to all earlier vertices, so $H$ is threshold. Finally, if $u_1 v_1, u_2 v_2 \in E_H$ is an induced $2K_2$ in $B_H(I, K)$ ($u_1, u_2 \in I$; $v_1, v_2 \in K$), then (2) forces $u_1 \prec v_1 \prec u_2 \prec v_2 \prec u_1$, impossible. Conversely, if $B_H(I, K)$ is $2K_2$-free, then $\{N_H(u) \cap K : u \in I\}$ is linearly ordered by inclusion (if $v_1 \in N(u_1) \setminus N(u_2)$ and $v_2 \in N(u_2) \setminus N(u_1)$, then $\{u_1, v_1, u_2, v_2\}$ induces $2K_2$), and symmetrically $\{N_H(v) \cap I : v \in K\}$ is linearly ordered by inclusion. Ordering $I$ by non-increasing $|N_H(u) \cap K|$ and $K$ by non-decreasing $|N_H(v) \cap I|$ and interleaving each $u \in I$ immediately before the $|N_H(u) \cap K|$ largest elements of $K$ produces a total order $\prec$ satisfying (2). $\square$

Note that testing whether $G[S]$ is threshold and computing one split partition $(K, I)$ takes $O(|S|^2)$ time: repeatedly delete any isolated vertex (add to $I$) or universal vertex (add to $K$) until empty or stuck.

**Lemma 2 (Reduction to Disjoint Chain-Graph Insertion).** Let $(K_X^0, I_X^0)$ and $(K_Y^0, I_Y^0)$ be fixed split partitions of the threshold graphs $G[X]$ and $G[Y]$, respectively. Consider all tuples
$$\tau = (a_X, b_X, a_Y, b_Y) \in (K_X^0 \cup \{\bot\}) \times (I_X^0 \cup \{\bot\}) \times (K_Y^0 \cup \{\bot\}) \times (I_Y^0 \cup \{\bot\}).$$
For each $\tau$, let $F_\tau := \{a_Y, b_Y\} \setminus \{\bot\}$, and set
$$K_{\mathrm{fix}} := (K_X^0 \setminus \{a_X\}) \cup (\{b_X, b_Y\} \setminus \{\bot\}), \qquad I_{\mathrm{fix}} := (I_X^0 \setminus \{b_X\}) \cup (\{a_X, a_Y\} \setminus \{\bot\}).$$
Call $\tau$ *valid* if $K_{\mathrm{fix}}$ is a clique, $I_{\mathrm{fix}}$ is an independent set, and $B_G(I_{\mathrm{fix}}, K_{\mathrm{fix}})$ is $2K_2$-free. For valid $\tau$, set
$$K_0 := \{ v \in K_Y^0 \setminus \{a_Y\} : K_{\mathrm{fix}} \subseteq N_G(v) \}, \qquad I_0 := \{ u \in I_Y^0 \setminus \{b_Y\} : I_{\mathrm{fix}} \cap N_G(u) = \emptyset \}.$$
Then:
1. $K_0 \cup K_{\mathrm{fix}}$ is a clique, $I_0 \cup I_{\mathrm{fix}}$ is an independent set, and $B_G(I_0, K_0)$ is a chain graph ($2K_2$-free).
2. A subset $Z \subseteq Y$ makes $G[X \cup Z]$ threshold if and only if there exists a valid tuple $\tau$ and a subset $Z_0 \subseteq I_0 \cup K_0$ such that $Z = F_\tau \cup Z_0$ (a disjoint union) and $B_G(I_{\mathrm{fix}} \cup (Z_0 \cap I_0),\, K_{\mathrm{fix}} \cup (Z_0 \cap K_0))$ is a chain graph.

*Proof.* (1) Immediate from definitions: $K_0 \subseteq K_Y^0$ and $I_0 \subseteq I_Y^0$ inherit clique/independent-set status and $2K_2$-freeness from $G[Y]$, and filtering enforces complete adjacency between $K_0$ and $K_{\mathrm{fix}}$ and no edges between $I_0$ and $I_{\mathrm{fix}}$.

(2) ($\Leftarrow$) For valid $\tau$ and such $Z_0$, $K := K_{\mathrm{fix}} \cup (Z_0 \cap K_0)$ is a clique, $I := I_{\mathrm{fix}} \cup (Z_0 \cap I_0)$ is an independent set, $K \sqcup I = X \cup F_\tau \cup Z_0 = X \cup Z$, and $B_G(I, K)$ is $2K_2$-free, so $G[X \cup Z]$ is threshold by Lemma 1.

($\Rightarrow$) Suppose $G[X \cup Z]$ is threshold, and fix a split partition $(K, I)$ of $G[X \cup Z]$ such that $B_G(I, K)$ is $2K_2$-free (Lemma 1). Since $K_X^0, K_Y^0$ are cliques and $I$ is an independent set, $|K_X^0 \cap I| \le 1$ and $|K_Y^0 \cap Z \cap I| \le 1$. Since $I_X^0, I_Y^0$ are independent sets and $K$ is a clique, $|I_X^0 \cap K| \le 1$ and $|I_Y^0 \cap Z \cap K| \le 1$. Let $a_X, b_X, a_Y, b_Y$ be the unique elements of these four sets (or $\bot$ if empty). Then $K \cap (X \cup F_\tau) = K_{\mathrm{fix}}$ and $I \cap (X \cup F_\tau) = I_{\mathrm{fix}}$, so $\tau$ is valid (as $B_G(I_{\mathrm{fix}}, K_{\mathrm{fix}})$ is an induced subgraph of $B_G(I, K)$). Let $Z_0 := Z \setminus F_\tau$. Every $v \in Z_0 \cap K_Y^0$ lies in $K$ (since $a_Y$ is the only possible element of $K_Y^0 \cap Z \cap I$), hence is adjacent to all of $K_{\mathrm{fix}} \subseteq K$, so $v \in K_0$. Symmetrically, every $u \in Z_0 \cap I_Y^0$ lies in $I$, hence is non-adjacent to all of $I_{\mathrm{fix}} \subseteq I$, so $u \in I_0$. Finally, $B_G(I_{\mathrm{fix}} \cup (Z_0 \cap I_0),\, K_{\mathrm{fix}} \cup (Z_0 \cap K_0)) = B_G(I, K)$ is $2K_2$-free. $\square$

There are at most $(|K_X^0| + 1)(|I_X^0| + 1)(|K_Y^0| + 1)(|I_Y^0| + 1) \le (n + 1)^4 = O(n^4)$ tuples $\tau$, and validity/filtering takes $O(n^2)$ per tuple.

---

## 3. Exact Polynomial-Time DP for Disjoint Chain-Graph Insertion

It remains to solve the following subproblem in polynomial time:

> **Subproblem (`MaxChainIns`).** Given disjoint vertex sets $I_{\mathrm{fix}}, K_{\mathrm{fix}}, I_0, K_0$ with $|I_{\mathrm{fix}} \cup K_{\mathrm{fix}} \cup I_0 \cup K_0| \le n$ and a bipartite graph $B = (I_{\mathrm{fix}} \cup I_0,\, K_{\mathrm{fix}} \cup K_0,\, E_B)$ such that both $B_{\mathrm{fix}} := B[I_{\mathrm{fix}}, K_{\mathrm{fix}}]$ and $B_0 := B[I_0, K_0]$ are $2K_2$-free (chain graphs), compute
> $$\max \{ |I' \cup K'| : I' \subseteq I_0,\; K' \subseteq K_0,\; B[I_{\mathrm{fix}} \cup I',\, K_{\mathrm{fix}} \cup K'] \text{ is } 2K_2\text{-free} \}.$$

### Step 3.1: Slot Decomposition of $B_{\mathrm{fix}}$

Group $I_{\mathrm{fix}}$ by exact neighborhood in $K_{\mathrm{fix}}$ (sorted by **decreasing** $|N_{B_{\mathrm{fix}}}(u)|$) and $K_{\mathrm{fix}}$ by exact neighborhood in $I_{\mathrm{fix}}$ (sorted by **increasing** $|N_{B_{\mathrm{fix}}}(v)|$). Interleaving these groups as in Lemma 1 produces the canonical alternating sequence of nonempty twin-blocks $B_0^{\mathrm{fix}}, B_1^{\mathrm{fix}}, \dots, B_{T-1}^{\mathrm{fix}}$ (where adjacent same-type vertices with identical opposite-side neighborhoods are placed in the same block; note $T = 0$ if $I_{\mathrm{fix}} = K_{\mathrm{fix}} = \emptyset$).

Define $2T + 1$ **slots** $s \in \{0, 1, \dots, 2T\}$:
- even slots $s = 2t$ are *gap* slots ($\mathrm{type}(s) = \mathrm{G}$, $V_s = \emptyset$);
- odd slots $s = 2t + 1$ are *block* slots ($\mathrm{type}(s) \in \{\mathrm{I}, \mathrm{K}\}$, $V_s = B_t^{\mathrm{fix}}$).

For each slot $s$, let $K_{<s} := \bigcup \{V_{s'} : s' < s,\; \mathrm{type}(s') = \mathrm{K}\}$, and define $K_{>s}, I_{<s}, I_{>s}$ analogously. For each $u \in I_0$ (resp. $k \in K_0$), call slot $s$ *compatible* with $u$ (resp. $k$) if
$$N_B(u) \cap K_{<s} = \emptyset \text{ and } K_{>s} \subseteq N_B(u) \qquad \text{(resp. } I_{<s} \subseteq N_B(k) \text{ and } N_B(k) \cap I_{>s} = \emptyset\text{)}.$$
Because $K_{<s}, I_{<s}$ are non-decreasing and $K_{>s}, I_{>s}$ are non-increasing in $s$, the set of compatible slots for any $v \in I_0 \cup K_0$ is either empty or a contiguous interval $[L(v), R(v)] \subseteq \{0, \dots, 2T\}$.

**Lemma 3 (Slot characterization).** A pair $(I', K') \subseteq I_0 \times K_0$ yields a $2K_2$-free graph $B[I_{\mathrm{fix}} \cup I', K_{\mathrm{fix}} \cup K']$ if and only if there exist a slot assignment $s : I' \cup K' \to \{0, \dots, 2T\}$ and a total order $\prec_Y$ on $I' \cup K'$ such that:
1. $s(v) \in [L(v), R(v)]$ for every $v \in I' \cup K'$, and $s(\cdot)$ is non-decreasing along $\prec_Y$;
2. for every $u \in I'$ and $k \in K'$, $uk \in E_B \iff u \prec_Y k$;
3. for every $\mathrm{K}$-slot $s$ and $u_1, u_2 \in I'$ with $s(u_1) = s(u_2) = s$ and $u_1 \prec_Y u_2$, we have $N_B(u_1) \cap V_s \supseteq N_B(u_2) \cap V_s$;
4. for every $\mathrm{I}$-slot $s$ and $k_1, k_2 \in K'$ with $s(k_1) = s(k_2) = s$ and $k_1 \prec_Y k_2$, we have $N_B(k_1) \cap V_s \subseteq N_B(k_2) \cap V_s$.

*Proof.* ($\Rightarrow$) By Lemma 1, fix a total order $\prec$ on $I_{\mathrm{fix}} \cup K_{\mathrm{fix}} \cup I' \cup K'$ such that $uk \in E_B \iff u \prec k$ for all $u \in I_{\mathrm{fix}} \cup I'$ and $k \in K_{\mathrm{fix}} \cup K'$. We first verify that distinct blocks $B_{t_1}^{\mathrm{fix}}, B_{t_2}^{\mathrm{fix}}$ ($t_1 < t_2$) are strictly separated under $\prec$: for any $x_1 \in B_{t_1}^{\mathrm{fix}}$ and $x_2 \in B_{t_2}^{\mathrm{fix}}$:
- if one is in $I_{\mathrm{fix}}$ and the other in $K_{\mathrm{fix}}$, adjacency directly forces $x_1 \prec x_2$;
- if both lie in $I_{\mathrm{fix}}$, then $N_{B_{\mathrm{fix}}}(x_1) \supsetneq N_{B_{\mathrm{fix}}}(x_2)$, so choosing $w \in N_{B_{\mathrm{fix}}}(x_1) \setminus N_{B_{\mathrm{fix}}}(x_2)$ yields $x_1 \prec w \prec x_2$;
- if both lie in $K_{\mathrm{fix}}$, then $N_{B_{\mathrm{fix}}}(x_1) \subsetneq N_{B_{\mathrm{fix}}}(x_2)$, so choosing $w \in N_{B_{\mathrm{fix}}}(x_2) \setminus N_{B_{\mathrm{fix}}}(x_1)$ yields $x_1 \prec w \prec x_2$.

Hence each block $V_{2t+1}$ lies strictly before $V_{2t+3}$, so every $v \in I' \cup K'$ sits either strictly inside the span $[\min_{\prec} V_{2t+1}, \max_{\prec} V_{2t+1}]$ of a unique block slot $s(v) = 2t + 1$, or in a unique gap slot $s(v) = 2t$ between $V_{2t-1}$ and $V_{2t+1}$. Taking $\prec_Y$ to be the restriction of $\prec$ to $I' \cup K'$, properties (1) and (2) hold immediately. For (3), if $x \in V_s$ and $u_2 x \in E_B$, then $u_1 \prec u_2 \prec x$, so $u_1 x \in E_B$. Property (4) is symmetric.

($\Leftarrow$) Given $(s, \prec_Y)$ satisfying (1)–(4), build a global order $\prec$ by placing the slots $0, 1, \dots, 2T$ sequentially. Each gap slot $2t$ contains the vertices $s^{-1}(2t)$ ordered by $\prec_Y$. For each $\mathrm{K}$-slot $s$, let $u_1 \prec_Y \dots \prec_Y u_d$ be the elements of $I' \cap s^{-1}(s)$; by (3), $N_B(u_1) \cap V_s \supseteq \dots \supseteq N_B(u_d) \cap V_s$, so $V_s$ partitions into $W_0 := V_s \setminus N_B(u_1)$, $W_j := (N_B(u_j) \cap V_s) \setminus N_B(u_{j+1})$ ($1 \le j < d$), and $W_d := N_B(u_d) \cap V_s$ (if $d = 0$, $W_0 := V_s$). Place $W_0 \prec u_1 \prec W_1 \prec \dots \prec u_d \prec W_d$ (any $k \in K' \cap s^{-1}(s)$ is placed immediately following its $\prec_Y$-predecessor in $s^{-1}(s)$, or before $W_0$ if it has none, preserving $\prec_Y$ relative to $u_1, \dots, u_d$ without affecting $K_{\mathrm{fix}} \cup K'$). Proceed symmetrically inside each $\mathrm{I}$-slot $s$ using (4). For every $u \in I_{\mathrm{fix}} \cup I'$ and $k \in K_{\mathrm{fix}} \cup K'$:
- if both lie in $I_{\mathrm{fix}} \cup K_{\mathrm{fix}}$, their relative block order matches $B_{\mathrm{fix}}$;
- if both lie in $I' \cup K'$, their relative order matches $\prec_Y$, hence matches $E_B$ by (2);
- if one lies in $I' \cup K'$ (slot $s$) and the other in $V_{s'}$: when $s' \neq s$, compatibility $s \in [L, R]$ matches $E_B$; when $s' = s$, the partition $W_0, \dots, W_d$ guarantees exact matching.

Thus $B[I_{\mathrm{fix}} \cup I', K_{\mathrm{fix}} \cup K']$ is $2K_2$-free by Lemma 1. $\square$

### Step 3.2: Exact Alternating-Run Staircase Dynamic Program

Since $B_0 = B[I_0, K_0]$ is $2K_2$-free, order $I_0 = (u_0, u_1, \dots, u_{a-1})$ by **non-increasing** $|N_{B_0}(u_i)|$ (breaking ties arbitrarily), so $N_{B_0}(u_0) \supseteq N_{B_0}(u_1) \supseteq \dots \supseteq N_{B_0}(u_{a-1})$. For each $k \in K_0$, let $\alpha(k) := |N_{B_0}(k)| \in \{0, \dots, a\}$. Then for every $i \in \{0, \dots, a - 1\}$ and $k \in K_0$:
$$u_i k \in E_B \iff i < \alpha(k).$$
*(Proof: if $u_i \in N_{B_0}(k)$ and $j < i$, then $k \in N_{B_0}(u_i) \subseteq N_{B_0}(u_j)$, so $u_j \in N_{B_0}(k)$. Thus $N_{B_0}(k)$ is a prefix of $(u_0, \dots, u_{a-1})$ of length $\alpha(k)$.)*

Let $0 = c_0 < c_1 < \dots < c_M = a$ be the sorted distinct elements of $\{0, a\} \cup \{\alpha(k) : k \in K_0\}$ (note $0 \le M \le |K_0| + 1 \le n + 1$; when $a = 0$, $M = 0$ and $c_0 = 0$).

**Slice subproblem (`best_slice`).** Fix a type $\mathrm{tp} \in \{\mathrm{I}, \mathrm{K}\}$ (write $\overline{\mathrm{tp}}$ for the opposite type), a subset $W$ of vertices of type $\mathrm{tp}$ from $I_0$ or $K_0$, slots $0 \le s_1 \le s_2 \le 2T$, and a boundary state $\sigma_1$ at slot $s_1$ (either $\bot$, or a subset of $V_{s_1}$ if $\mathrm{type}(s_1) = \overline{\mathrm{tp}}$). We compute, for every possible boundary state $\sigma_2$ at slot $s_2$, the maximum number of vertices of $W$ that can be assigned to slots in $[s_1, s_2]$ compatibly with $s_1$'s boundary $\sigma_1$ and ending with boundary $\sigma_2$ at $s_2$:
- For each $v \in W$ with $[L(v), R(v)] \cap [s_1, s_2] \neq \emptyset$, let $\ell_v := \max(L(v), s_1)$ and $r_v := \min(R(v), s_2)$.
  - **Key observation:** If $\ell_v < r_v$, OR if $\ell_v = r_v$ and $\mathrm{type}(\ell_v) \neq \overline{\mathrm{tp}}$, then $v$ can be placed in a gap slot or a same-type block slot inside $[\ell_v, r_v]$ (since odd and even slots alternate, every interval $[\ell_v, r_v]$ of length $\ge 2$ contains an even gap slot). Such a placement imposes **no** constraint on $\sigma_1$, $\sigma_2$, or any other vertex of $W$; count all such vertices into `free`.
  - Otherwise, $\ell_v = r_v = s^*$ for a unique $\overline{\mathrm{tp}}$-slot $s^* \in [s_1, s_2]$, so $v$ **must** be placed in $s^*$ with fixed neighborhood $\nu(v) := N_B(v) \cap V_{s^*}$.
- Group the forced vertices in each $\overline{\mathrm{tp}}$-slot $s^*$ by identical $\nu(v)$ (summing multiplicities). For each such slot $s^*$, find a maximum-weight chain of subsets under $\supseteq$ (if $\mathrm{tp} = \mathrm{I}$) or $\subseteq$ (if $\mathrm{tp} = \mathrm{K}$), starting at $\sigma_1$ if $s^* = s_1$ (if $\sigma_1 = \bot$, unconstrained) and recording the final subset $\sigma_2$ if $s^* = s_2$ (if no forced vertex is taken in $s_1 = s_2$, $\sigma_2 = \sigma_1$; if $s_1 < s_2$ and no forced vertex is taken in $s_2$, $\sigma_2 = \bot$).
- Note that if $s_1 = s_2$ and $\mathrm{type}(s_1) \neq \overline{\mathrm{tp}}$, every `free` vertex goes in $s_1$ without modifying $\sigma_1$, so we return $\{\sigma_1 \mapsto \mathrm{free}\}$. If $s_1 < s_2$ and $\mathrm{type}(s_2) \neq \overline{\mathrm{tp}}$, we return $\{\bot \mapsto \text{total}\}$.

**Lemma 4 (Exactness of `best_slice`).** The procedure above computes the exact maximum cardinality of a subset of $W$ validly assignable to $[s_1, s_2]$ under Lemma 3(1),(3),(4) with entry boundary $\sigma_1$ at $s_1$ and exit boundary $\sigma_2$ at $s_2$.

*Proof.* Every vertex placed outside its $\overline{\mathrm{tp}}$-slots imposes zero constraint on conditions (3)–(4). For any $v \in W$ whose intersection $[\ell_v, r_v]$ contains a gap or $\mathrm{tp}$-slot, moving $v$ into that slot preserves compatibility (1), never violates (3)–(4), and can only weaken the boundary restriction at $s_1$ or $s_2$ (yielding at least as large a valid extension). The remaining vertices have unique forced $\overline{\mathrm{tp}}$-slots $s^* \in [s_1, s_2]$, which are mutually independent across distinct $s^*$ and inside each $s^*$ reduce precisely to maximum-weight chains in $(\mathcal{P}(V_{s^*}), \supseteq)$ (for $\mathrm{tp} = \mathrm{I}$) or $(\mathcal{P}(V_{s^*}), \subseteq)$ (for $\mathrm{tp} = \mathrm{K}$). $\square$

**Alternating-run DP tables.** For each cut index $p \in \{0, 1, \dots, M\}$, slot $s \in \{0, \dots, 2T\}$, and boundary state $\sigma$, define two DP tables (initialized to $-\infty$ except `after_I[0][(0, ⊥)] = 0`):
- For $p = 1, \dots, M$:
  $$\mathrm{after\_I}[p][(s_2, \sigma_2)] := \max_{\substack{0 \le q < p \\ (s_1, \sigma_1) \in \mathrm{after\_K}[q],\; s_1 \le s_2}} \Bigl(\mathrm{after\_K}[q][(s_1, \sigma_1)] + \mathrm{best\_slice}\bigl(\mathrm{I},\, I_{\mathrm{ord}}[c_q : c_p],\, s_1, \sigma_1, s_2\bigr)[\sigma_2]\Bigr).$$
- For $p = 0, \dots, M$:
  $$\mathrm{after\_K}[p][(s_2, \sigma_2)] := \max_{\substack{0 \le q \le p \\ (s_1, \sigma_1) \in \mathrm{after\_I}[q],\; s_1 \le s_2}} \Bigl(\mathrm{after\_I}[q][(s_1, \sigma_1)] + \mathrm{best\_slice}\bigl(\mathrm{K},\, K[c_q, c_p],\, s_1, \sigma_1, s_2\bigr)[\sigma_2]\Bigr),$$
where $I_{\mathrm{ord}}[c_q : c_p] := \{u_i : c_q \le i < c_p\}$ and $K[c_q, c_p] := \{k \in K_0 : c_q \le \alpha(k) \le c_p\}$. Finally, return $\max(\max \mathrm{after\_I}[M],\; \max \mathrm{after\_K}[M])$ (note that when $a = 0$, $M = 0$, and this reduces to $\max \mathrm{after\_K}[0]$).

*(Evaluation order: for $p = 0$, compute `after_K[0]` from `after_I[0]`; for $p = 1, \dots, M$, compute `after_I[p]` from `after_K[0..p-1]`, then `after_K[p]` from `after_I[0..p]`. Thus the dependency graph is strictly acyclic.)*

**Lemma 5 (Correctness of the alternating-run DP).** The value returned equals the exact optimum of `MaxChainIns`.

*Proof.* ($\le$ — Soundness.) Every finite-value entry in `after_I[M]` or `after_K[M]` arises from a sequence of alternating transitions indexed by
$$0 = r_0 \le p_0 < r_1 \le p_1 < r_2 \le p_2 < \dots \le M$$
and non-decreasing slot indices $0 \le s_0 \le s_1 \le \dots$ with compatible boundary states $\sigma_0, \sigma_1, \dots$.
- The $\mathrm{K}$-runs draw from $\{k \in K_0 : c_{r_d} \le \alpha(k) \le c_{p_d}\}$, which are pairwise disjoint because $c_{p_d} < c_{r_{d+1}}$.
- The $\mathrm{I}$-runs draw from $\{u_i : c_{p_{d-1}} \le i < c_{r_d}\}$, which are pairwise disjoint because $c_{r_d} \le c_{p_d}$.
- Hence no vertex of $I_0 \cup K_0$ is counted more than once.
- Ordering the runs in transition order $K^{(0)} \prec_Y I^{(1)} \prec_Y K^{(1)} \prec_Y I^{(2)} \prec_Y \dots$ (and within each run by the slot/chain order of Lemma 4):
  - if $u_i \in I^{(c)}$ and $k \in K^{(d)}$ with $d < c$ (so $k \prec_Y u_i$), then $\alpha(k) \le c_{p_d} \le c_{p_{c-1}} \le i$, hence $i \ge \alpha(k)$ and $u_i k \notin E_B$;
  - if $u_i \in I^{(c)}$ and $k \in K^{(d)}$ with $d \ge c$ (so $u_i \prec_Y k$), then $i < c_{r_c} \le c_{r_d} \le \alpha(k)$, hence $i < \alpha(k)$ and $u_i k \in E_B$.
- Conditions (1), (3), and (4) of Lemma 3 hold across transitions because each transition passes the boundary state $(s, \sigma)$ to the next: when a $\mathrm{K}$-run starts and ends in a $\mathrm{K}$-slot $s$ (preserving $\sigma$), the next $\mathrm{I}$-run continues chaining from $\sigma$; symmetrically for $\mathrm{I}$-slots. Thus Lemma 3 yields a valid $2K_2$-free extension of the claimed cardinality.

($\ge$ — Completeness.) Let $(I', K')$ be an optimal solution with slot assignment $s$ and order $\prec_Y$ from Lemma 3. Partition $(I' \cup K', \prec_Y)$ into maximal nonempty contiguous runs of same-type vertices, prepending an empty $\mathrm{K}$-run $K^{(0)} = \emptyset$ if the first run is of type $\mathrm{I}$:
$$K^{(0)}, I^{(1)}, K^{(1)}, I^{(2)}, \dots, K^{(h)} \quad (\text{or ending with } I^{(h+1)}).$$
Set $r_0 := 0$. For $d = 0$ with $K^{(0)} = \emptyset$, set $p_0 := 0$ (moving from $(0, \bot)$ to $(s_0, \bot)$ with value $0$); otherwise set $p_0$ so that $c_{p_0} = \max_{k \in K^{(0)}} \alpha(k)$. For each $c \ge 1$ with nonempty $I^{(c)}$:
- Every $k \in K^{(c-1)}$ satisfies $k \prec_Y u_i$ for all $u_i \in I^{(c)}$, so $u_i k \notin E_B$, i.e., $c_{p_{c-1}} \le \min_{u_i \in I^{(c)}} i$.
- If $K^{(c)}$ exists (nonempty), define $r_c$ by $c_{r_c} = \min_{k \in K^{(c)}} \alpha(k)$ and $p_c$ by $c_{p_c} = \max_{k \in K^{(c)}} \alpha(k)$ (so $r_c \le p_c$). For every $u_i \in I^{(c)}$ and $k \in K^{(c)}$, $u_i \prec_Y k$ gives $u_i k \in E_B$, i.e., $i < \alpha(k)$, so $\max_{u_i \in I^{(c)}} i < c_{r_c}$. Since $I^{(c)} \neq \emptyset$, this forces $c_{p_{c-1}} < c_{r_c}$, i.e., $p_{c-1} < r_c$, and $I^{(c)} \subseteq I_{\mathrm{ord}}[c_{p_{c-1}} : c_{r_c}]$.
- If $I^{(h+1)}$ is the final run (no $K^{(h+1)}$), set $r_{h+1} := M$ (note $c_{p_h} \le \min_{u_i \in I^{(h+1)}} i < a = c_M$, so $p_h < M$ and $I^{(h+1)} \subseteq I_{\mathrm{ord}}[c_{p_h} : c_M]$).
- If $K^{(h)}$ is the final run with $p_h < M$, append one empty $\mathrm{I}$-transition to `after_I[M]` (using $p_h < M$); if $p_h = M$ (including the case $a = 0, M = 0$), $\max \mathrm{after\_K}[M]$ already captures it.

For each run $t$, let $(s_t, \sigma_t)$ be the last slot used by the run (or $s_{\mathrm{start}}$ for an empty run $K^{(0)} = \emptyset$) together with the boundary neighborhood of the last opposite-type vertex placed in $s_t$ up to the end of run $t$ (or $\bot$ if no such vertex has been placed in $s_t$ yet, or if $s_t$ is a gap slot). By Lemma 4, each transition achieves at least the size of the corresponding run, and since the DP maximizes over all valid sequences, the returned value is at least $|I' \cup K'|$. $\square$

### Step 3.3: Running-Time Analysis (Completing Theorem 1)

For a fixed valid tuple $\tau$ in the deterministic worst-case RAM model:
- $T \le n$, so there are at most $2n + 1$ slots, and $M \le n + 1$.
- For each slot $s$, a boundary state $\sigma$ is either $\bot$, $\emptyset$, $V_s$, or $N_B(v) \cap V_s$ for a vertex $v \in I_0 \cup K_0$ whose unique compatible slot is $s$ ($L(v) = R(v) = s$). (If $L(v) = s < R(v)$ or $L(v) < s = R(v)$ for an opposite-type block slot $s$, compatibility with the adjacent gap slot forces $N_B(v) \cap V_s \in \{\emptyset, V_s\}$; $L(v) < s < R(v)$ is impossible since $V_s \neq \emptyset$.) Thus the total number of distinct $(s, \sigma)$ keys across **all** slots is at most $(2T + 1) + 2T + |I_0 \cup K_0| = 4T + 1 + |I_0 \cup K_0| \le 4n + 1 \le 7n + 3 = O(n)$!
- Hence each table `after_I[p]` and `after_K[p]` has $O(n)$ entries (indexed by integer state IDs with DP backpointers to avoid hashing or list-copying overhead).
- The DP loops over $O(n^2)$ pairs $(q, p)$, $O(n)$ states $(s_1, \sigma_1)$, and $O(n)$ choices of $s_2 \ge s_1$: total $O(n^4)$ calls to `best_slice`.
- Representing neighborhoods in each $V_{s^*}$ as length-$|V_{s^*}|$ boolean vectors (grouped by trie/radix sort in $O(n_{s^*} |V_{s^*}|)$ time, where $n_{s^*}$ is the number of forced vertices in $s^*$), each `best_slice` call inspects $\le n$ vertices and executes subset-chain DP inside each forced $\overline{\mathrm{tp}}$-slot $s^*$ in $O(n_{s^*}^2 |V_{s^*}|)$ time. Since $\sum_{s^*} n_{s^*} \le n$ and $|V_{s^*}| \le n$, each call takes $O(n^3)$ deterministic time.
- Thus each tuple $\tau$ takes $O(n^7)$ time. Over at most $(n + 1)^4 = O(n^4)$ tuples $\tau$, the total running time is **$O(n^{11})$** (strongly polynomial). $\square$

---

## 4. Immediate Corollary: $O(2^k n^{12})$ FPT Algorithm for `Threshold Vertex Deletion`

Given $(G, k)$ with $n = |V(G)|$: if $k \ge n$, return `YES`. Otherwise order $V(G) = \{v_1, \dots, v_n\}$ and maintain a threshold vertex deletion set $S_i$ of size $\le k$ for $G_i := G[\{v_1, \dots, v_i\}]$ ($S_0 = \emptyset$). To pass from $i - 1$ to $i$, set $X := S_{i-1} \cup \{v_i\}$ (so $G_i - X$ is threshold). If $|X| \le k$, set $S_i := X$ directly; otherwise $|X| = k + 1$. Guess each proper subset $X_0 \subsetneq X$ retained in $S_i$ ($2^{k+1} - 1$ guesses), and run `D-Threshold-VD` on $(G_i - X_0,\; X \setminus X_0)$ in $O(n^{11})$ time to test whether there exists $X' \subseteq V(G_i) \setminus X$ with $|X'| < |X \setminus X_0|$ (i.e., $|X_0 \cup X'| \le |X| - 1 = k$) such that $G_i - (X_0 \cup X')$ is threshold. Across $n$ steps this runs in $O(2^k n^{12})$ time.

*(We state this as a direct corollary without claiming it improves every specialized branching bound in the literature.)*

---

## 5. Finite Sanity Check (`verify.py`)

`verify.py` (`783` L, `26,661` B, SHA-256 `df02f43684aac96173eb001cde811ce278bb6125d7ad5313c571a229205240e5`) is a pure-integer, AST-self-audited **finite sanity check only** (comparing the full algorithm against exact brute force on $8$ boundary cases and $1,200$ random `D-Threshold-VD` instances, verifying every witness against 4-vertex $\{2K_2, C_4, P_4\}$-freeness and the state-count bound, and testing the iterative-compression corollary on $80$ random graphs; it does **not** constitute a proof of Theorem 1 for all graphs). Static token counts in `verify.py`: `eval:1, exec:1, compile:1, float:3, complex:3, pow:1, divmod:1, round:1, abs:1, __import__:1, input:1, globals:1, locals:1, vars:1, __subclasses__:1, __globals__:1, __builtins__:1, __code__:1, open:2` (all inside the AST self-audit denylist/type checks except the single `open(path, "r", ...)` reading `sys.argv[0]`, and `float`/`complex` in the docstring).

Executed via `.venv/bin/python -B -W error -u verify.py` (exit `0`, `0.837s` wall / `0.83s` user / `0.01s` sys):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'BitAnd', 'BitOr', 'LShift', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=6709
JGAA339_PUSH_OK edge_cases=8 random=1200 yes=663 no=537 nonthresh_x=86 wit_2k2c4p4_ok=1114 max_states=16 tvd_ic=80(yes=58,no=22) ALL_CHECKS_PASSED
```
