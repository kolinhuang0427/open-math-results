# Resolution of Both Open Complexity Questions in Dujmović, Pór, and Wood (*DMTCS* 2004, §8): $(2,2)$-Track Recognition (Q1) and Fixed-Order $3$-Track Colouring (Q3)

- **Primary Source:** Vida Dujmović, Attila Pór, and David R. Wood, *"Track Layouts of Graphs"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **6:2** (2004), pp. 497–522 (received November 4, 2003, revised September 7, 2004, accepted December 2, 2004; 0 errata), Section 8 (*Computational Complexity*), p. 518 (PDF p. 22).
- **Identifiers:** `doi:10.46298/dmtcs.315`, `hal:hal-00959023` (`version_i=1`), `dmtcs:315`, `arXiv:cs/0407033v1`, `zbl:1066.68095`.
- **VoR & License:** `https://dmtcs.episciences.org/315` (`https://dmtcs.episciences.org/315/pdf`, `255,240` bytes, `26` pages matching pp. 497–522, SHA-256 `bd8b562567bcd38437e9b6efd753e38b1f3b93aff264a456075a1d46fc3e7845`, license `https://about.hal.science/hal-authorisation-v1`).
- **Outcome:** **Proved** — both remaining open problems in Section 8 (**Q1** and **Q3**) are $\mathsf{NP}$-complete.
- **Verification Companion:** `verify.py` (same directory; pure exact integer arithmetic using `+`, `-`, `*` only, imports `{'ast', 'sys'}`, AST-audited).
- **Disclaimer:** Written proof and finite exact integer verification only; **not** externally peer reviewed and **not** formalized in Lean 4.

---

## 1. Verbatim Open Questions & Literature Status (2004–2026)

From Dujmović, Pór, and Wood (*DMTCS* **6:2** (2004), §8, p. 518, PDF p. 22, verbatim):

> *"We conclude with some open problems regarding the computational complexity of determining whether a given graph admits a particular type of track layout. Note that there is a simple linear time algorithm to recognise 2-track graphs. Is it $\mathcal{NP}$-complete to recognise $(2,2)$-track graphs? Is it $\mathcal{NP}$-complete to recognise $3$-track graphs? Given a vertex ordering $\sigma$ of a graph $G$, is it $\mathcal{NP}$-complete to test if $G$ has a $3$-colouring $\{V_1, V_2, V_3\}$ such that $\{(V_1, \sigma), (V_2, \sigma), (V_3, \sigma)\}$ is a track layout?"*

Status of all three questions in Section 8:

1. **Q1 ($(2,2)$-track recognition):** Open since 2004; **proved $\mathsf{NP}$-complete in Theorem 1 below** (linear-time $3$-twin subdivision reduction from $1$-queue graph recognition).
2. **Q2 ($3$-track recognition):** Already resolved as $\mathsf{NP}$-complete by M. J. Bannister, W. E. Devanny, V. Dujmović, D. Eppstein, and D. R. Wood, *"Track Layouts, Layered Path Decompositions, and Leveled Planarity"*, *Algorithmica* **81**(4):1561–1583 (2019; online 2018; `arXiv:1506.09145v2`, `doi:10.1007/s00453-018-0487-5`).
3. **Q3 (Fixed-order $3$-track colouring):** Open since 2004; **proved $\mathsf{NP}$-complete in Theorem 2 below** ($O(MN^2)$ layered reference-shift bus and compiled $13$-vertex pinwheel crossover reduction from `3-COLORING`).

**Terminology and related literature:**

- **Track layouts vs. Gyárfás–West track-interval graphs:** A *track layout* (Dujmović–Pór–Wood 2004) is a proper vertex $t$-colouring with a total order on each colour class and no X-crossings between edges (or within each edge colour class for a $(k,t)$-track layout). In particular, $2$-track graphs are recognizable in linear time (as noted in §8, p. 518). This model is completely distinct from Gyárfás–West *track-interval* graphs (union of interval graphs on parallel tracks).
- **$2$-track thickness:** V. Dujmović and D. R. Wood, *"Stacks, Queues and Tracks: Layouts of Graph Subdivisions"*, *DMTCS* **7**:155–202 (2005, `doi:10.46298/dmtcs.346`), define $2$-track thickness $\theta_2(G)$ and prove structural properties of $(2,2)$-track graphs (e.g., planarity), without resolving the recognition complexity of $(2,2)$-track graphs or fixed-order $3$-track colouring.
- **Mixed and separated linear layouts:** J. Katheder, M. Kaufmann, S. Pupyrev, and T. Ueckerdt, *"Transforming Stacks into Queues: Mixed and Separated Layouts of Graphs"*, *STACS 2025*, `LIPIcs.STACS.2025.56` (`arXiv:2409.17776v2`), study structural bounds between separated stack/queue/mixed layouts and fixed-order separated pure stack/queue layouts, not unfixed $(2,2)$-track recognition or fixed-order $3$-track colouring.

---

## 2. Exact Definitions from Dujmović, Pór, and Wood (2004)

All graphs $G = (V, E)$ are finite, simple, and undirected (§1, p. 498).

- **Track assignment:** A proper vertex $t$-colouring $\{V_1, \dots, V_t\}$ of $G$ together with a total order $<_i$ on each colour class $V_i$ (track).
- **X-crossing:** Two edges $vw, xy \in E(G)$ such that $v, x \in V_i$, $w, y \in V_j$ for distinct $i \neq j$, $v <_i x$, and $y <_j w$. (Two edges sharing an endpoint never form an X-crossing.)
- **$(k, t)$-track layout:** A $t$-track assignment together with a (not necessarily proper) edge $k$-colouring $\{E_1, \dots, E_k\}$ of $E(G)$ such that no two edges in the same $E_\ell$ form an X-crossing. A graph admitting one is a **$(k, t)$-track graph**.
- **$t$-track layout:** A $(1, t)$-track layout (no X-crossing at all).
- **Fixed-order X-crossing criterion (Lemma 16, p. 511):** Given a vertex ordering $\sigma$ of $G$ and a proper $3$-colouring $c: V(G) \to \{0, 1, 2\}$ with $V_i = c^{-1}(i)$, two vertex-disjoint edges $e_1 = u_1 v_1$ and $e_2 = u_2 v_2$ with $u_1 <_\sigma v_1$, $u_2 <_\sigma v_2$, and $u_1 <_\sigma u_2$ form an X-crossing in $\{(V_0, \sigma), (V_1, \sigma), (V_2, \sigma)\}$ **if and only if**:
  1. **(Nested)** $u_1 <_\sigma u_2 <_\sigma v_2 <_\sigma v_1$ and $\{c(u_1), c(v_1)\} = \{c(u_2), c(v_2)\}$; or
  2. **(Interleaved)** $u_1 <_\sigma u_2 <_\sigma v_1 <_\sigma v_2$ and $(c(u_1), c(v_1)) = (c(v_2), c(u_2))$.

  *(If $u_1 <_\sigma v_1 <_\sigma u_2 <_\sigma v_2$, the edges are **separated** and never form an X-crossing.)*
- **$1$-queue layout (§5, p. 509):** A total vertex ordering $\sigma$ of $H = (V, E)$ such that no two vertex-disjoint edges $e_1, e_2 \in E(H)$ **nest** in $\sigma$, i.e., there is no $L(e_1) <_\sigma L(e_2) <_\sigma R(e_2) <_\sigma R(e_1)$, where $L(e) <_\sigma R(e)$ denote the endpoints of $e$.

---

## 3. Theorem 1 (Q1): Recognising $(2,2)$-Track Graphs is $\mathsf{NP}$-Complete

> **Theorem 1.** Deciding whether an input graph $G$ is a $(2,2)$-track graph is $\mathsf{NP}$-complete.

### Proof

**Membership in $\mathsf{NP}$.** Given $G = (V, E)$, a certificate is a vertex bipartition $\{V_1, V_2\}$, total orders $<_1$ on $V_1$ and $<_2$ on $V_2$, and an edge partition $\{E_1, E_2\}$ of $E(G)$. Verifying that $V_1, V_2$ are independent sets, that $E_1, E_2$ partition $E(G)$, and that neither $E_1$ nor $E_2$ contains an X-crossing takes $O(|V| + |E|^2)$ deterministic time.

**$\mathsf{NP}$-hardness via reduction from $1$-Queue Graph Recognition.** By L. S. Heath and A. L. Rosenberg, *"Laying Out Graphs Using Queues"*, *SIAM J. Comput.* **21**(5):927–958 (1992, `doi:10.1137/0221055`), deciding whether an arbitrary simple undirected graph $H = (V, E)$ admits a $1$-queue layout is $\mathsf{NP}$-complete.

Given an instance $H = (V, E)$ of $1$-Queue Graph Recognition:

- If $E = \emptyset$, then $H$ trivially admits a $1$-queue layout; output the fixed $(2, 2)$-track YES-instance $K_{2, 3}$ (which has non-empty tracks and non-empty edge colour classes).
- Otherwise ($|E| \ge 1$), construct the simple bipartite graph $G = S_3(H)$ obtained by replacing each edge $e = uv \in E(H)$ with three degree-$2$ twin vertices $e^{(1)}, e^{(2)}, e^{(3)}$, each adjacent to both $u$ and $v$:
  $$V(S_3(H)) := A \sqcup B, \qquad A := V(H), \qquad B := \{e^{(1)}, e^{(2)}, e^{(3)} : e \in E(H)\},$$
  $$E(S_3(H)) := \{u e^{(r)}, v e^{(r)} : e = uv \in E(H),\ r \in \{1, 2, 3\}\}.$$

Clearly $S_3(H)$ is a simple bipartite graph with $|V(S_3(H))| = |V(H)| + 3|E(H)|$ and $|E(S_3(H))| = 6|E(H)|$, constructed in $O(|V(H)| + |E(H)|)$ time. We prove that $H$ admits a $1$-queue layout **if and only if** $S_3(H)$ is a $(2, 2)$-track graph.

#### ($\Rightarrow$) Forward direction: $H$ is $1$-queue $\implies$ $S_3(H)$ is $(2, 2)$-track.

Let $\sigma$ be a $1$-queue vertex ordering of $H$. For each edge $e \in E(H)$, write its endpoints as $L(e) <_\sigma R(e)$. Order $E(H) = \{e_1, e_2, \dots, e_m\}$ lexicographically by $(L(e), R(e))$ with respect to $<_\sigma$:
$$e_i \prec e_j \iff L(e_i) <_\sigma L(e_j), \quad \text{or} \quad \bigl(L(e_i) = L(e_j) \text{ and } R(e_i) <_\sigma R(e_j)\bigr).$$
Because $H$ is simple, distinct edges have distinct ordered pairs $(L(e), R(e))$, so $\prec$ is a strict total order on $E(H)$.

**Claim.** For all $1 \le i < j \le m$, we have $L(e_i) \le_\sigma L(e_j)$ and $R(e_i) \le_\sigma R(e_j)$.

*Proof of Claim.* By definition of $\prec$, $L(e_i) \le_\sigma L(e_j)$. Suppose for contradiction that $R(e_j) <_\sigma R(e_i)$. Then $L(e_i) = L(e_j)$ is impossible (since $e_i \prec e_j$ would require $R(e_i) <_\sigma R(e_j)$), so $L(e_i) <_\sigma L(e_j) <_\sigma R(e_j) <_\sigma R(e_i)$. These four vertices are strictly ordered, hence pairwise distinct, meaning $e_i$ and $e_j$ are vertex-disjoint and nested in $\sigma$, contradicting that $\sigma$ is a $1$-queue layout of $H$. $\square$

Now define a $(2, 2)$-track layout of $S_3(H)$ as follows:

- Set $V_1 := A = V(H)$ with order $<_1 := <_\sigma$, and $V_2 := B$ with the lexicographic order $<_2$ given by
  $$e_k^{(r)} <_2 e_{k'}^{(r')} \iff (k < k') \text{ or } (k = k' \text{ and } r < r').$$
  Both $V_1$ and $V_2$ are non-empty independent sets (since $|E(H)| \ge 1$).
- Partition $E(S_3(H)) = E_1 \sqcup E_2$ into non-empty sets:
  $$E_1 := \{L(e_k)\, e_k^{(r)} : 1 \le k \le m,\ r \in \{1, 2, 3\}\}, \qquad E_2 := \{R(e_k)\, e_k^{(r)} : 1 \le k \le m,\ r \in \{1, 2, 3\}\}.$$
  *(Note that $E_1 \cap E_2 = \emptyset$ because $L(e_k) <_\sigma R(e_k)$ implies $L(e_k) \neq R(e_k)$.)*

Consider any two edges $f = L(e_k) e_k^{(r)}$ and $f' = L(e_{k'}) e_{k'}^{(r')}$ in $E_1$ with $e_k^{(r)} <_2 e_{k'}^{(r')}$. Then $k \le k'$, so by the Claim $L(e_k) \le_1 L(e_{k'})$. Thus $L(e_{k'}) <_1 L(e_k)$ never holds, so $f$ and $f'$ do not form an X-crossing. Identically, any two edges $R(e_k) e_k^{(r)}$ and $R(e_{k'}) e_{k'}^{(r')}$ in $E_2$ with $e_k^{(r)} <_2 e_{k'}^{(r')}$ satisfy $k \le k'$, hence $R(e_k) \le_1 R(e_{k'})$, so no two edges in $E_2$ form an X-crossing. Therefore $S_3(H)$ is a $(2, 2)$-track graph.

#### ($\Leftarrow$) Reverse direction: $S_3(H)$ is $(2, 2)$-track $\implies$ $H$ is $1$-queue.

Suppose $S_3(H)$ admits a $(2, 2)$-track layout with track assignment $\{(V_1, <_1), (V_2, <_2)\}$ and edge $2$-colouring $\{E_1, E_2\}$. Decompose $H = H_1 \sqcup \dots \sqcup H_c$ into its connected components.

- Any component $H_i$ with $|E(H_i)| = 0$ is an isolated vertex, which trivially has a $1$-queue layout.
- Fix any component $H_i$ with $|E(H_i)| \ge 1$. Its image $S_3(H_i)$ is a connected bipartite subgraph of $S_3(H)$ with bipartition $A_i = V(H_i)$ and $B_i = \{e^{(r)} : e \in E(H_i),\ r \in \{1, 2, 3\}\}$. Because $S_3(H_i)$ is connected, its proper $2$-colouring is unique up to swapping colour classes; thus either ($A_i \subseteq V_1$ and $B_i \subseteq V_2$) or ($A_i \subseteq V_2$ and $B_i \subseteq V_1$). Let $<_{A_i}$ and $<_{B_i}$ be the total orders induced on $A_i$ and $B_i$ by $<_1, <_2$.

We claim that $<_{A_i}$ is a $1$-queue vertex ordering of $H_i$. Suppose for contradiction that two vertex-disjoint edges $e_1 = u_1 v_1$ and $e_2 = u_2 v_2$ of $H_i$ nest in $<_{A_i}$, without loss of generality:
$$u_1 <_{A_i} u_2 <_{A_i} v_2 <_{A_i} v_1.$$
Order the three distinct twin vertices of $e_2$ in $B_i$ as $b_1 <_{B_i} b_2 <_{B_i} b_3$, and let $a_1 := e_1^{(1)} \in B_i$. Since $e_1 \neq e_2$, we have $a_1 \notin \{b_1, b_2, b_3\}$, and in particular $a_1 \neq b_2$.

- **Case 1 ($a_1 <_{B_i} b_2$).** Then $a_1 <_{B_i} b_2 <_{B_i} b_3$ and $u_2 <_{A_i} v_2 <_{A_i} v_1$. Consider the three pairwise vertex-disjoint edges of $S_3(H_i)$:
  $$f_1 := u_2 b_3, \qquad f_2 := v_2 b_2, \qquad f_3 := v_1 a_1.$$
  Every pair among $\{f_1, f_2, f_3\}$ forms an X-crossing ($u_2 <_{A_i} v_2$ with $b_2 <_{B_i} b_3$; $u_2 <_{A_i} v_1$ with $a_1 <_{B_i} b_3$; and $v_2 <_{A_i} v_1$ with $a_1 <_{B_i} b_2$).
- **Case 2 ($b_2 <_{B_i} a_1$).** Then $b_1 <_{B_i} b_2 <_{B_i} a_1$ and $u_1 <_{A_i} u_2 <_{A_i} v_2$. Consider the three pairwise vertex-disjoint edges of $S_3(H_i)$:
  $$f_1 := u_1 a_1, \qquad f_2 := u_2 b_2, \qquad f_3 := v_2 b_1.$$
  Every pair among $\{f_1, f_2, f_3\}$ forms an X-crossing ($u_1 <_{A_i} u_2$ with $b_2 <_{B_i} a_1$; $u_1 <_{A_i} v_2$ with $b_1 <_{B_i} a_1$; and $u_2 <_{A_i} v_2$ with $b_1 <_{B_i} b_2$).

In both cases $\{f_1, f_2, f_3\}$ is a crossing $3$-tuple. By the pigeonhole principle, at least two of $\{f_1, f_2, f_3\}$ belong to the same edge colour class ($E_1$ or $E_2$), forming a monochromatic X-crossing — contradiction.

Hence every connected component $H_i$ of $H$ admits a $1$-queue ordering $<_{A_i}$. Concatenating the component orderings $(<_{A_1}, <_{A_2}, \dots, <_{A_c})$ yields a $1$-queue ordering of $H$ (edges from distinct components are separated and cannot nest). This completes the proof of Theorem 1. $\blacksquare$

> **Tightness Remark.** The twin multiplicity $t = 3$ is sharp. On any fixed ordering of two tracks, the X-crossing relation $(a, b) \prec_{\mathrm{cross}} (a', b') \iff (a <_1 a' \text{ and } b' <_2 b)$ is a strict partial order (whose chains are pairwise-crossing tuples and whose antichains are X-crossing-free edge sets), so by Mirsky's theorem the edges admit an X-crossing-free $2$-colouring if and only if they contain no pairwise-crossing $3$-tuple. Exhaustive verification in `verify.py` confirms that for both $K_4$ and the $4$-wheel $W_4$ (neither is a $1$-queue graph, as $|E(K_4)| = 6 > 2 \cdot 4 - 3 = 5$ and $|E(W_4)| = 8 > 2 \cdot 5 - 3 = 7$), both $S_1(H)$ and $S_2(H)$ admit $(2, 2)$-track layouts, whereas $S_3(K_4)$ and $S_3(W_4)$ do not.

---

## 4. Theorem 2 (Q3): Fixed-Order $3$-Track Colouring is $\mathsf{NP}$-Complete

> **Theorem 2.** Given a graph $G$ and a fixed vertex ordering $\sigma$ of $G$, deciding whether $G$ admits a proper $3$-colouring $\{V_1, V_2, V_3\}$ such that $\{(V_1, \sigma), (V_2, \sigma), (V_3, \sigma)\}$ is a $3$-track layout is $\mathsf{NP}$-complete.

### Proof Overview

Membership in $\mathsf{NP}$ is immediate: given a candidate $3$-colouring $c: V(G) \to \{0, 1, 2\}$, verifying properness and checking all $\binom{|E(G)|}{2}$ edge pairs for X-crossings takes $O(|E(G)|^2)$ time.

For $\mathsf{NP}$-hardness, we give a direct polynomial-time reduction from **Graph $3$-Colouring** (`3-COLORING`): given a simple graph $H = (V, E)$ with $N = |V|$ and $M = |E|$, we construct $(G, \sigma)$ of size $O(MN^2)$ such that $H$ is $3$-colourable if and only if $(G, \sigma)$ admits an X-crossing-free $3$-colouring.

The key construction is a **reference-shift bus**:

- Every layer $k$ starts with a **reference triple** $A^{(k)} = (a_0^{(k)}, a_1^{(k)}, a_2^{(k)})$ followed by bus vertices $W^{(k)}$.
- **Only $A^{(0)}$ carries triangle edges** $T_0$; subsequent triples $A^{(1)}, \dots, A^{(L)}$ have **no internal edges**, avoiding nested-edge collisions with passing wires.
- The three pairwise-interleaved reference edges $a_r^{(k)} a_r^{(k+1)}$ ($r \in \{0, 1, 2\}$) alone force a uniform cyclic shift $c(a_r^{(k+1)}) \equiv c(a_r^{(k)}) + \varepsilon_k \pmod 3$ with a single sign $\varepsilon_k \in \{+1, -1\}$, forcing every bus edge $(u, v)$ from $W^{(k)}$ to $W^{(k+1)}$ to shift by the same $+\varepsilon_k$. This propagates arbitrary **trit vectors** in $\{0, 1, 2\}^m$ across arbitrarily many parallel wires with zero X-crossings.
- Any pair of **nested** edges inside a shift layer $E_k$ enforces an exact inequality (`NEQ`) between their relative trits.
- Using three atomic layer operations (`FANOUT`, `NEQ_SWAP`, and `SPAWN_NEQ_ABSORB`), we compile a $13$-vertex, $24$-edge **pinwheel $3$-colouring crossover graph** $H_{\mathrm{pin}}$ into a constant-depth ($24$-layer) `SWAP` macro on any two adjacent bus wires, allowing arbitrary non-planar `3-COLORING` instances to be encoded by bubbling edge endpoints adjacent and applying `NEQ_SWAP`.

---

### 4.1 Layered Reference-Shift Bus and Core Lemmas

Throughout, colours lie in $\mathbb{Z}_3 = \{0, 1, 2\}$. A layered bus $(G, \sigma)$ consists of $L + 1$ consecutive blocks (layers) in $\sigma$:
$$L_0 <_\sigma L_1 <_\sigma \dots <_\sigma L_L, \qquad L_k = (A^{(k)}, W^{(k)}),$$
where $A^{(k)} = (a_0^{(k)}, a_1^{(k)}, a_2^{(k)})$ and $W^{(k)} = (w_0^{(k)}, \dots, w_{m_k - 1}^{(k)})$ with $m_k \ge 2$ for every $k$. The edge set of $G$ is
$$E(G) = T_0 \sqcup \bigsqcup_{k=0}^{L-1} E_k,$$
where:

- $T_0 = \{a_0^{(0)} a_1^{(0)},\, a_1^{(0)} a_2^{(0)},\, a_0^{(0)} a_2^{(0)}\}$ is a triangle on $A^{(0)}$ (the **only** intra-layer edges in $G$);
- for each $0 \le k \le L - 1$, $E_k$ consists of the three **reference edges** $\{a_0^{(k)} a_0^{(k+1)},\, a_1^{(k)} a_1^{(k+1)},\, a_2^{(k)} a_2^{(k+1)}\}$ together with a non-empty set $E_k^{\mathrm{bus}}$ of edges between $W^{(k)}$ and $W^{(k+1)}$.

For any colouring $c: V(G) \to \mathbb{Z}_3$ such that $c(A^{(k)}) = \{0, 1, 2\}$ (i.e., $c(a_0^{(k)}), c(a_1^{(k)}), c(a_2^{(k)})$ are pairwise distinct), define the **relative trit** of any vertex $x \in L_k$ as the unique index $\operatorname{val}^{(k)}(x) \in \{0, 1, 2\}$ satisfying
$$c(x) = c\bigl(a_{\operatorname{val}^{(k)}(x)}^{(k)}\bigr).$$

We establish four lemmas using Lemma 16 of Dujmović–Pór–Wood (2004).

#### Lemma 1 (Reference Shift Lemma)
*Suppose $c(a_0^{(k)}), c(a_1^{(k)}), c(a_2^{(k)})$ are pairwise distinct. A proper $3$-colouring of the three edges $e_r = a_r^{(k)} a_r^{(k+1)}$ ($r \in \{0, 1, 2\}$) avoids X-crossings among $\{e_0, e_1, e_2\}$ **if and only if** there exists a single $\varepsilon_k \in \{+1, -1\}$ such that*
$$c(a_r^{(k+1)}) \equiv c(a_r^{(k)}) + \varepsilon_k \pmod 3 \qquad \text{for all } r \in \{0, 1, 2\}.$$
*In particular, $c(a_0^{(k+1)}), c(a_1^{(k+1)}), c(a_2^{(k+1)})$ are again pairwise distinct.*

*Proof.* Since $a_0^{(k)} <_\sigma a_1^{(k)} <_\sigma a_2^{(k)} <_\sigma a_0^{(k+1)} <_\sigma a_1^{(k+1)} <_\sigma a_2^{(k+1)}$, the three edges $e_0, e_1, e_2$ are pairwise interleaved. Properness requires $\delta_r := c(a_r^{(k+1)}) - c(a_r^{(k)}) \in \{+1, -1\} \pmod 3$ for each $r$.

- If $\delta_0 = \delta_1 = \delta_2 = \varepsilon_k$, then every edge has ordered colour pair $(x, x + \varepsilon_k)$; no two can be reverses $(x, y)$ and $(y, x)$ because $y - x = \varepsilon_k \not\equiv -\varepsilon_k \pmod 3$. Thus there is no X-crossing.
- Conversely, suppose not all $\delta_r$ are equal. By reversing the sign if needed, assume two edges have $+1$ and one edge has $-1$; let $r^*$ be the unique edge with $\delta_{r^*} = -1$ and let $z = c(a_{r^*}^{(k)})$, so $e_{r^*}$ has ordered colour pair $(z, z - 1)$. Since $c(A^{(k)}) = \mathbb{Z}_3$, there is a unique $r' \neq r^*$ with $c(a_{r'}^{(k)}) = z - 1$; because $r' \neq r^*$, we have $\delta_{r'} = +1$, so $e_{r'}$ has ordered colour pair $(z - 1, z)$ — the exact reverse of $(z, z - 1)$. Since $e_{r^*}$ and $e_{r'}$ are interleaved, they form an X-crossing. $\square$

#### Lemma 2 (Wire Shift Lemma)
*Assume Lemma 1 holds on $E_k$ with shift $\varepsilon_k \in \{+1, -1\}$. Then a properly coloured bus edge $e = uv \in E_k^{\mathrm{bus}}$ ($u \in W^{(k)}, v \in W^{(k+1)}$) avoids X-crossings with all three reference edges $\{e_0, e_1, e_2\}$ **if and only if** $c(v) \equiv c(u) + \varepsilon_k \pmod 3$, which is equivalent to*
$$\operatorname{val}^{(k+1)}(v) = \operatorname{val}^{(k)}(u).$$

*Proof.* Because $A^{(k)} <_\sigma W^{(k)} <_\sigma A^{(k+1)} <_\sigma W^{(k+1)}$, the edge $uv$ is interleaved with all three reference edges $e_0, e_1, e_2$. Since $uv$ is proper, $c(v) - c(u) \in \{+\varepsilon_k, -\varepsilon_k\} \pmod 3$.

- If $c(v) \equiv c(u) - \varepsilon_k \pmod 3$, let $r^* \in \{0, 1, 2\}$ be the unique index with $c(a_{r^*}^{(k)}) = c(v)$; then $c(a_{r^*}^{(k+1)}) \equiv c(v) + \varepsilon_k \equiv c(u) \pmod 3$, so $e_{r^*}$ has ordered pair $(c(v), c(u))$, forming an interleaved X-crossing with $uv$.
- If $c(v) \equiv c(u) + \varepsilon_k \pmod 3$, then $uv$ and every $e_r$ share step $+\varepsilon_k$, so no pair has opposite ordered colours and no X-crossing occurs. Finally, if $x = \operatorname{val}^{(k)}(u)$, then $c(v) \equiv c(a_x^{(k)}) + \varepsilon_k \equiv c(a_x^{(k+1)}) \pmod 3$, so $\operatorname{val}^{(k+1)}(v) = x$. $\square$

#### Lemma 3 (Intra-Layer & Inter-Layer Crossing Characterization)
*Suppose every edge $(u, v) \in E_k$ ($0 \le k \le L - 1$, $u \in L_k, v \in L_{k+1}$) satisfies $c(v) \equiv c(u) + \varepsilon_k \pmod 3$ for some $\varepsilon_k \in \{+1, -1\}$, and $T_0$ is properly $3$-coloured.*

1. ***Intra-layer criterion (per layer $\varepsilon_k$):*** *Two vertex-disjoint edges $u_1 v_1, u_2 v_2 \in E_k$ ($u_1 <_\sigma u_2$) never form an interleaved X-crossing; if they are **nested** ($u_1 <_\sigma u_2 <_\sigma v_2 <_\sigma v_1$), they avoid an X-crossing **if and only if** $\operatorname{val}^{(k)}(u_1) \neq \operatorname{val}^{(k)}(u_2)$.*
2. ***$T_0$-safety:*** *No edge of $T_0$ forms an X-crossing with any edge of $E(G) \setminus T_0$.*
3. ***Inter-layer safety (uniform $\varepsilon$):*** *If $\varepsilon_0 = \varepsilon_1 = \dots = \varepsilon_{L-1} = \varepsilon$, then no edge of $E_k$ forms an X-crossing with any edge of $E_{k'}$ for $k \neq k'$.*

*Proof.*

1. Within $E_k$, two interleaved edges both step by $+\varepsilon_k$ and cannot have opposite ordered colour pairs. If $u_1 <_\sigma u_2 <_\sigma v_2 <_\sigma v_1$ (nested), their unordered colour pairs are $\{c(u_1), c(u_1) + \varepsilon_k\}$ and $\{c(u_2), c(u_2) + \varepsilon_k\}$. In $\mathbb{Z}_3$, for fixed $\varepsilon_k \in \{+1, -1\}$, the map $x \mapsto \{x, x + \varepsilon_k\}$ is a bijection from $\mathbb{Z}_3$ to $\binom{\mathbb{Z}_3}{2}$ (its complement is the unique element $x - \varepsilon_k$). Hence $\{c(u_1), c(u_1) + \varepsilon_k\} = \{c(u_2), c(u_2) + \varepsilon_k\} \iff c(u_1) = c(u_2) \iff \operatorname{val}^{(k)}(u_1) = \operatorname{val}^{(k)}(u_2)$.
2. Write $c_r := c(a_r^{(0)})$ ($r \in \{0, 1, 2\}$), a permutation of $\mathbb{Z}_3$. Every edge in $E_0^{\mathrm{bus}}$ and every edge in $E_k$ ($k \ge 1$) lies strictly to the right of $A^{(0)}$, hence is separated from $T_0$. Among vertex-disjoint pairs between $T_0$ and $\{a_0^{(0)} a_0^{(1)}, a_1^{(0)} a_1^{(1)}, a_2^{(0)} a_2^{(1)}\}$:
   - $a_0^{(0)} a_1^{(0)}$ and $a_2^{(0)} a_2^{(1)}$ are separated;
   - $a_1^{(0)} a_2^{(0)}$ and $a_0^{(0)} a_0^{(1)}$ are nested, with unordered colour pairs $\{c_1, c_2\}$ and $\{c_0, c_0 + \varepsilon_0\}$, which are distinct since $c_0 \notin \{c_1, c_2\}$;
   - $a_0^{(0)} a_2^{(0)}$ and $a_1^{(0)} a_1^{(1)}$ are interleaved, with ordered colour pairs $(c_0, c_2)$ and $(c_1, c_1 + \varepsilon_0)$, which cannot be reverses since $c_1 \neq c_2$.
3. If $|k - k'| \ge 2$, then $E_k$ and $E_{k'}$ are separated. If $k' = k + 1$, take $u_1 v_1 \in E_k$ ($u_1 \in L_k, v_1 \in L_{k+1}$) and $u_2 v_2 \in E_{k+1}$ ($u_2 \in L_{k+1}, v_2 \in L_{k+2}$). Since $L_k <_\sigma L_{k+1} <_\sigma L_{k+2}$, we have $u_1 <_\sigma u_2$ and $v_1 <_\sigma v_2$, so the edges are separated, share a vertex, or are interleaved — never nested. Because both step by $+\varepsilon$, they cannot have opposite ordered colour pairs, so they do not X-cross. $\square$

*(Remark on sign locking: in any valid Q3 colouring of our bus, any edge $uw \in E_{k-1}^{\mathrm{bus}}$ satisfies $u <_\sigma a_r^{(k)} <_\sigma w <_\sigma a_r^{(k+1)}$ and is interleaved with all three reference edges of $E_k$, forcing $\varepsilon_k = \varepsilon_{k-1}$ across all layers; Soundness below uses only Lemma 3(1) layer-by-layer and does not even require sign locking, while Completeness applies Lemma 3(1)–(3) with $\varepsilon = +1$ globally.)*

---

### 4.2 Three Atomic Bus Operations

At layer $k$, let the **active wires** be an ordered list $W_{\mathrm{act}}^{(k)}$ of vertices in $W^{(k)}$ (any remaining vertices of $W^{(k)}$ are **sinks** with no outgoing edges into $L_{k+1}$). Each atomic operation advances the layer counter by $1$ or $2$, adds reference edges $a_r^{(k)} a_r^{(k+1)}$, and adds the following bus edges (note that all bus edges are interleaved with all reference edges, since $A^{(k)} <_\sigma W^{(k)} <_\sigma A^{(k+1)} <_\sigma W^{(k+1)}$):

1. **`FANOUT(idx, copies)` ($1$ layer, `copies >= 1`):** Active wire $W_{\mathrm{act}}^{(k)}[\text{idx}]$ connects to `copies` consecutive new active vertices in $W^{(k+1)}$; every other active wire connects monotonically ($1$-to-$1$) to one new active vertex in $W^{(k+1)}$.
   - *Nested pairs in $E_k$:* **None** (images of distinct active wires remain strictly ordered, and edges leaving the same wire share an endpoint).
   - *Exact effect on relative trits:* Replaces trit $x_{\text{idx}}$ with `copies` consecutive copies of $x_{\text{idx}}$; all other trits unchanged.
2. **`NEQ_SWAP(idx)` ($1$ layer, `0 <= idx < len - 1`):** Let $u = W_{\mathrm{act}}^{(k)}[\text{idx}] <_\sigma v = W_{\mathrm{act}}^{(k)}[\text{idx}+1]$. In $W^{(k+1)}$, allocate two consecutive active vertices $v' <_\sigma u'$ and add edges $(u, u')$ and $(v, v')$; all other active wires connect monotonically $1$-to-$1$.
   - *Nested pairs in $E_k$:* **Exactly one**, namely $(u, u')$ wraps $(v, v')$ ($u <_\sigma v <_\sigma v' <_\sigma u'$).
   - *Exact effect on relative trits (by Lemma 3(1)):* **Forces $x_{\text{idx}} \neq x_{\text{idx}+1}$**, and swaps them to $(x_{\text{idx}+1}, x_{\text{idx}})$; all other trits unchanged.
3. **`SPAWN_NEQ_ABSORB(lo, hi, out_copies)` ($2$ layers, `0 <= lo <= hi < len`, `out_copies >= 1`):**
   - *Layer 1 (`INSERT`):* Connect all active wires monotonically $1$-to-$1$ to $W^{(k+1)}$, and insert one fresh vertex $v_{\mathrm{new}}$ (with no incoming edge from $L_k$) into $W^{(k+1)}$ immediately **before** the image of wire `lo`. *(Zero nested pairs.)*
   - *Layer 2 (`ABSORB`):* Active wires strictly before `lo` and strictly after `hi` connect monotonically $1$-to-$1$ to $W^{(k+2)}$. The target wires $w_{\text{lo}}, \dots, w_{\text{hi}}$ (now immediately after $v_{\mathrm{new}}$ in $W^{(k+1)}$) connect monotonically $1$-to-$1$ to $c = \text{hi} - \text{lo} + 1$ consecutive **sink** vertices $z_0 <_\sigma \dots <_\sigma z_{c-1}$ in $W^{(k+2)}$ (which receive no outgoing edges into $L_{k+3}$). Immediately **after** $z_{c-1}$, allocate `out_copies` consecutive active vertices $v_1^{\mathrm{out}} <_\sigma \dots <_\sigma v_{\mathrm{out\_copies}}^{\mathrm{out}}$ in $W^{(k+2)}$, all connected to $v_{\mathrm{new}}$.
   - *Nested pairs in Layer 2:* Pass-through edges and sink edges are pairwise interleaved (none are nested); edges leaving $v_{\mathrm{new}}$ share $v_{\mathrm{new}}$ and are interleaved with all pass-through edges; each edge $v_{\mathrm{new}} v_p^{\mathrm{out}}$ wraps each sink edge $w_j z_{j-\text{lo}}$. Thus the **exact** set of nested pairs in Layer 2 is $\{(v_{\mathrm{new}} v_p^{\mathrm{out}},\, w_j z_{j-\text{lo}}) : 1 \le p \le \text{out\_copies},\ \text{lo} \le j \le \text{hi}\}$.
   - *Exact effect on relative trits:* Introduces a fresh trit $y = \operatorname{val}^{(k+1)}(v_{\mathrm{new}}) \in \mathbb{Z}_3$ constrained **if and only if** $y \neq x_j$ for all $\text{lo} \le j \le \text{hi}$, drops wires $\text{lo} \dots \text{hi}$, and outputs `out_copies` consecutive copies of $y$; all other trits unchanged.

---

### 4.3 The $13$-Vertex, $24$-Edge Pinwheel Crossover Graph $H_{\mathrm{pin}}$ and Compiled `SWAP` Macro

Define the $13$-vertex, $24$-edge planar graph $H_{\mathrm{pin}}$ with terminals $N, S, W, E$ (cyclic boundary order $N$–$E$–$S$–$W$), central vertex $C$, axial vertices $a_N, a_E, a_S, a_W$, and corner vertices $NW, NE, SE, SW$, and edges:

- Central $4$-wheel $W_4$: $C$ adjacent to $a_N, a_E, a_S, a_W$, plus the $4$-cycle $a_N - a_E - a_S - a_W - a_N$ ($8$ edges);
- Four $4$-fold rotationally symmetric corner fans ($16$ edges):
  - $N$ adjacent to $NW, a_N, NE$, plus $NE - a_N$;
  - $E$ adjacent to $NE, a_E, SE$, plus $SE - a_E$;
  - $S$ adjacent to $SE, a_S, SW$, plus $SW - a_S$;
  - $W$ adjacent to $SW, a_W, NW$, plus $NW - a_W$.

#### Lemma 4 (Pinwheel Crossover Lemma)
*Every proper $3$-colouring $g: V(H_{\mathrm{pin}}) \to \mathbb{Z}_3$ satisfies $g(N) = g(S)$ and $g(W) = g(E)$. Conversely, for every $(x, y) \in \mathbb{Z}_3^2$, there is an explicit proper $3$-colouring of $H_{\mathrm{pin}}$ with $g(N) = g(S) = x$ and $g(W) = g(E) = y$.*

*Proof.*

- *(Soundness)* In any proper $3$-colouring $g$ of $H_{\mathrm{pin}}$, the central $4$-wheel $W_4$ forces $g(a_N) = g(a_S) \neq g(a_W) = g(a_E)$ and both distinct from $g(C)$. By relabelling colours, set $g(C) = 0$, $g(a_N) = g(a_S) = 1$, and $g(a_W) = g(a_E) = 2$. Then $g(N), g(S) \in \{0, 2\}$ and $g(W), g(E) \in \{0, 1\}$. Using the four corner triangles:
  - In $(N, NE, a_N)$: if $g(N) = 2$, then $g(NE) = 0$; since $E$ is adjacent to $NE(0)$ and $a_E(2)$, this forces $g(E) = 1$.
  - In $(E, SE, a_E)$: if $g(E) = 1$, then $g(SE) = 0$; since $S$ is adjacent to $SE(0)$ and $a_S(1)$, this forces $g(S) = 2$.
  - In $(S, SW, a_S)$: if $g(S) = 2$, then $g(SW) = 0$; since $W$ is adjacent to $SW(0)$ and $a_W(2)$, this forces $g(W) = 1$.
  - In $(W, NW, a_W)$: if $g(W) = 1$, then $g(NW) = 0$; since $N$ is adjacent to $NW(0)$ and $a_N(1)$, this forces $g(N) = 2$.
  Thus $g(N) = 2 \Rightarrow g(E) = 1 \Rightarrow g(S) = 2 \Rightarrow g(W) = 1 \Rightarrow g(N) = 2$. Hence either all four hold ($g(N) = g(S) = 2$ and $g(W) = g(E) = 1$) or none hold ($g(N) = g(S) = g(W) = g(E) = 0$). In both cases $g(N) = g(S)$ and $g(W) = g(E)$.
- *(Completeness — explicit closed form)* Given $(x, y) \in \mathbb{Z}_3^2$:
  - If $x = y$: set $g(N) = g(S) = g(W) = g(E) = g(C) = x$, $g(a_N) = g(a_S) = g(NW) = g(SE) = (x + 1) \bmod 3$, and $g(a_W) = g(a_E) = g(NE) = g(SW) = (x + 2) \bmod 3$.
  - If $x \neq y$: let $z \in \mathbb{Z}_3 \setminus \{x, y\}$; set $g(N) = g(S) = g(a_W) = g(a_E) = x$, $g(W) = g(E) = g(a_N) = g(a_S) = y$, and $g(C) = g(NW) = g(NE) = g(SE) = g(SW) = z$.
  Direct inspection confirms all $24$ edges connect distinct colours in both cases. $\square$

#### The $24$-Layer `SWAP(i)` Macro

Given any bus with adjacent active wires $i$ (carrying $N$) and $i + 1$ (carrying $W$), execute the following $13$ atomic operations ($2$ `FANOUT` + $11$ `SPAWN_NEQ_ABSORB` = **$24$ layers**), operating strictly within the contiguous slice starting at index $i$:

| Step | Atomic Operation | Vertex Created | Enforced Edges of $H_{\mathrm{pin}}$ | Active Slice Starting at $i$ |
|---:|---|---|---|---|
| 0a | `FANOUT(i, 3)` | — | — | `[N, N, N, W]` |
| 0b | `FANOUT(i+3, 3)` | — | — | `[N, N, N, W, W, W]` |
| 1 | `SPAWN_NEQ_ABSORB(i+2, i+3, 1)` | $NW$ | $(NW, N), (NW, W)$ | `[N, N, NW, W, W]` |
| 2 | `SPAWN_NEQ_ABSORB(i+2, i+3, 3)` | $a_W$ | $(a_W, NW), (a_W, W)$ | `[N, N, aW, aW, aW, W]` |
| 3 | `SPAWN_NEQ_ABSORB(i+1, i+2, 3)` | $a_N$ | $(a_N, N), (a_N, a_W)$ | `[N, aN, aN, aN, aW, aW, W]` |
| 4 | `SPAWN_NEQ_ABSORB(i+0, i+1, 1)` | $NE$ | $(NE, N), (NE, a_N)$ | `[NE, aN, aN, aW, aW, W]` |
| 5 | `SPAWN_NEQ_ABSORB(i+2, i+3, 2)` | $C$ | $(C, a_N), (C, a_W)$ | `[NE, aN, C, C, aW, W]` |
| 6 | `SPAWN_NEQ_ABSORB(i+1, i+2, 3)` | $a_E$ | $(a_E, a_N), (a_E, C)$ | `[NE, aE, aE, aE, C, aW, W]` |
| 7 | `SPAWN_NEQ_ABSORB(i+6, i+6, 2)` | $SW$ | $(SW, W)$ | `[NE, aE, aE, aE, C, aW, SW, SW]` |
| 8 | `SPAWN_NEQ_ABSORB(i+3, i+6, 1)` | $a_S$ | $(a_S, a_E), (a_S, C), (a_S, a_W), (a_S, SW)$ | `[NE, aE, aE, aS, SW]` |
| 9 | `SPAWN_NEQ_ABSORB(i+0, i+1, 2)` | $E$ | $(E, NE), (E, a_E)$ | `[E, E, aE, aS, SW]` |
| 10 | `SPAWN_NEQ_ABSORB(i+1, i+2, 1)` | $SE$ | $(SE, E), (SE, a_E)$ | `[E, SE, aS, SW]` |
| 11 | `SPAWN_NEQ_ABSORB(i+1, i+3, 1)` | $S$ | $(S, SE), (S, a_S), (S, SW)$ | `[E, S]` |

Across Steps 1–11, the enforced edges count $2 + 2 + 2 + 2 + 2 + 2 + 1 + 4 + 2 + 2 + 3 = 24$ and bijectively cover all $24$ edges of $H_{\mathrm{pin}}$:

- Central $W_4$: $C$–$a_N, a_W$ (Step 5), $C$–$a_E$ (Step 6), $C$–$a_S$ (Step 8), $a_N$–$a_W$ (Step 3), $a_N$–$a_E$ (Step 6), $a_E$–$a_S$ (Step 8), $a_S$–$a_W$ (Step 8).
- Corner fans: $N$–$NW$ (1), $N$–$a_N$ (3), $N$–$NE$ (4), $NE$–$a_N$ (4); $E$–$NE$ (9), $E$–$a_E$ (9), $E$–$SE$ (10), $SE$–$a_E$ (10); $S$–$SE$ (11), $S$–$a_S$ (11), $S$–$SW$ (11), $SW$–$a_S$ (8); $W$–$SW$ (7), $W$–$a_W$ (2), $W$–$NW$ (1), $NW$–$a_W$ (2).

By Lemmas 1–4, `SWAP(i)` preserves all spectator wires outside $\{i, i + 1\}$ and maps $(x_i, x_{i+1}) \mapsto (x_{i+1}, x_i)$ for every $(x_i, x_{i+1}) \in \mathbb{Z}_3^2$.

---

### 4.4 Full Reduction from `3-COLORING` and Proof of Correctness

Given a simple graph $H = (V, E)$ with $V = \{0, 1, \dots, N - 1\}$ and $|E| = M$:

- If $N \le 3$ or $M = 0$, then $H$ is trivially $3$-colourable; output the fixed YES-instance $(K_3, (0, 1, 2))$.
- Otherwise ($N \ge 4$ and $M \ge 1$), initialize a bus with $N$ active wires representing the current vertex permutation $\pi = [0, 1, \dots, N - 1]$.
- For each edge $uv \in E(H)$:
  1. Let $i_u < i_v$ be the current positions of $u$ and $v$ in $\pi$ (swapping labels $u, v$ if $i_u > i_v$).
  2. While $i_u + 1 < i_v$, emit `SWAP(i_u)`, swap $\pi[i_u] \leftrightarrow \pi[i_u + 1]$, and increment $i_u$.
  3. Now $u$ and $v$ occupy adjacent positions $i_u$ and $i_u + 1$; emit `NEQ_SWAP(i_u)` and swap $\pi[i_u] \leftrightarrow \pi[i_u + 1]$.

**Polynomial size and time.** Each edge of $H$ performs at most $N - 2$ `SWAP` macros ($24$ layers each) plus $1$ `NEQ_SWAP` ($1$ layer), so total layers $L \le M(24(N - 2) + 1) = O(MN)$. Across all steps of `SWAP`, the active-plus-sink bus width peaks at $N + 7$ (at Step 3 Layer 2 [layer 8], Step 6 Layer 2 [layer 14], Step 7 Layer 2 [layer 16], and Step 8 Layers 1–2 [layers 17–18], where the $2$-wire slice expands to $9$ vertices), plus $3$ reference vertices, so $|L_k| \le N + 10$ and $m_k \ge N \ge 2$ at every layer $k$. Every shift layer has $3$ reference edges and at most $N + 7$ bus edges, so $|E_k| \le N + 10$. Hence $|V(G)| \le (L + 1)(N + 10) = O(MN^2)$ and $|E(G)| \le 3 + L(N + 10) = O(MN^2)$, constructed deterministically in $O(MN^2)$ time.

**Soundness ($\Rightarrow$).** Suppose $c: V(G) \to \mathbb{Z}_3$ yields a $3$-track layout $\{(c^{-1}(0), \sigma), (c^{-1}(1), \sigma), (c^{-1}(2), \sigma)\}$ of $G$. Since $T_0$ is a triangle, $c(A^{(0)}) = \mathbb{Z}_3$. By induction on $k = 0, 1, \dots, L - 1$ using Lemma 1 and Lemma 2, every $A^{(k)}$ receives all $3$ colours, every $E_k$ shifts all vertices by a uniform $\varepsilon_k \in \{+1, -1\}$, and every edge $(u, v) \in E_k^{\mathrm{bus}}$ satisfies $\operatorname{val}^{(k+1)}(v) = \operatorname{val}^{(k)}(u)$. Define $f: V(H) \to \mathbb{Z}_3$ by $f(v) := \operatorname{val}^{(0)}(w_v^{(0)})$. By induction over all emitted operations:

- each `FANOUT` replicates a wire's relative trit and leaves all others unchanged;
- each `SWAP` enforces all $24$ inequalities of $H_{\mathrm{pin}}$ via Lemma 3(1) (each nested pair shares a single layer's $\varepsilon_k$), so by Lemma 4 it swaps the relative trits of its two wires while preserving all other wires;
- each `NEQ_SWAP` for edge $uv \in E(H)$ is applied to adjacent wires carrying relative trits $f(u)$ and $f(v)$, and by Lemma 3(1) forces $f(u) \neq f(v)$ while swapping them.

Thus $f(u) \neq f(v)$ for every $uv \in E(H)$, so $H$ is $3$-colourable.

**Completeness ($\Leftarrow$).** Suppose $f: V(H) \to \mathbb{Z}_3$ is a proper $3$-colouring of $H$. Define the relative trit $x(w) \in \mathbb{Z}_3$ of every bus vertex $w \in W^{(k)}$ along the construction:

- at layer $0$, $x(w_v^{(0)}) := f(v)$;
- across each `FANOUT` and `NEQ_SWAP`, propagate $x$ along every bus edge;
- across each `SWAP` macro applied to adjacent wires carrying $(x_1, x_2) \in \mathbb{Z}_3^2$, assign the $11$ fresh vertices of $H_{\mathrm{pin}}$ using the explicit closed-form colouring from Lemma 4, and propagate $x$ along every bus edge (including into sinks).

Now set the global colouring $c: V(G) \to \mathbb{Z}_3$ with uniform shift $\varepsilon = +1$:
$$c(a_r^{(k)}) := (r + k) \bmod 3 \quad (r \in \{0, 1, 2\}), \qquad c(w) := (x(w) + k) \bmod 3 \quad (w \in W^{(k)}).$$
Then:

- $T_0$ receives $(0, 1, 2)$, which is proper (and all three colour classes $V_0, V_1, V_2$ are non-empty);
- every edge $(u, v) \in E_k$ ($0 \le k \le L - 1$) satisfies $c(v) \equiv c(u) + 1 \pmod 3$, hence is proper;
- every nested edge pair in $E_k$ occurs either at `NEQ_SWAP` (where $x(u_1) = f(u) \neq f(v) = x(u_2)$) or at Layer 2 of `SPAWN_NEQ_ABSORB` (where $x(v_{\mathrm{new}}) \neq x(w_j)$ by properness of the explicit $H_{\mathrm{pin}}$ colouring from Lemma 4).

By Lemma 3(1)–(3) (with uniform $\varepsilon = +1$), $c$ has **zero X-crossings** across all of $G$. Hence $\{(c^{-1}(0), \sigma), (c^{-1}(1), \sigma), (c^{-1}(2), \sigma)\}$ is a valid $3$-track layout of $G$. This completes the proof of Theorem 2. $\blacksquare$

---

## 5. Verification

Command:

```bash
.venv/bin/python -B -W error -u targets/dujmovic-dmtcs315-track-layout-3col/verify.py
```

Exact verbatim stdout (exit code `0`, pure exact integer arithmetic using `+`, `-`, `*`, imports `{'ast', 'sys'}`, zero floats/divisions/mods/powers/shifts/bitwise ops):

```text
AST_SELF_AUDIT=PASS nodes=7211
Q1_PIGEONHOLE_LEMMA_OK cases_checked=4 all_crossing_triples_verified=True
Q1_INSTANCE_OK name=K4_minus_e is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=C5 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=K2_3 is_1q=True S1=True S2=True S3=True
Q1_INSTANCE_OK name=W4 is_1q=False S1=True S2=True S3=False
Q1_INSTANCE_OK name=Prism is_1q=True S1=True S2=True S3=True
Q3_LEMMA1_REF_SHIFT_OK valid_A1_count=2 exact=[(1,2,0),(2,0,1)]
Q3_T0_SAFETY_OK checked=12/12
Q3_LEMMA2_WIRE_SHIFT_OK m=3 sols=54 invariant=True
Q3_LEMMA3_INTERLAYER_LOCK_OK m=2 sols=18 sign_locked=True
Q3_PINWHEEL_H_PIN_OK verts=13 edges=24 total_3cols=12 exact_crossover=True
Q3_SWAP_2WIRE_OK n=248 m=235 pairs=9/9 total_sols=24
Q3_SWAP_4WIRE_OK n=298 m=283 tuples=81/81 total_sols=216
Q3_E2E_EXHAUSTIVE_OK name=K4_minus_e n=42 m=38 sat=6/6 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K4 n=49 m=45 sat=0/0 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=C5 n=1623 m=1563 sat=30/30 mismatches=0
Q3_E2E_EXHAUSTIVE_OK name=K5 n=88 m=83 sat=0/0 mismatches=0
Q3_E2E_GLOBAL_OK name=W5 n=1794 m=1733 sat=False
Q3_E2E_GLOBAL_OK name=K3_3 n=1107 m=1068 sat=True
ALL_CHECKS_PASSED
```

Every positive Q1 witness is verified by `verify_22_track_witness` directly against the p. 498 X-crossing definition, and positive Q3 witnesses (for `SWAP`, `K4-e`, `C5`, and non-planar $K_{3,3}$) are independently re-verified by `valid_track_3col_direct` straight from the p. 498 definition.

---

## 6. Scope and Non-Claims

- **Claimed results:** **Q1** ($(2,2)$-track graph recognition) and **Q3** (fixed-order $3$-track colouring) from Section 8 (p. 518) of Dujmović, Pór, and Wood (*DMTCS* **6:2**, 2004) are both proved $\mathsf{NP}$-complete (Theorems 1 and 2 above).
- **Prior work (not claimed here):** **Q2** ($3$-track graph recognition) is already proved $\mathsf{NP}$-complete by Bannister, Devanny, Dujmović, Eppstein, and Wood (*Algorithmica* **81**(4):1561–1583, 2019; online 2018; `arXiv:1506.09145v2`). $\mathsf{NP}$-completeness of $1$-queue graph recognition is due to Heath and Rosenberg (*SIAM J. Comput.* **21**(5):927–958, 1992).
- **Out of scope:** All other questions in *DMTCS* **6:2** (2004) and complexity of Gyárfás–West track-interval graphs are out of scope.
- **Finite verification scope:** `verify.py` is a finite sanity/witness checker only (it checks the $4$ Q1 pigeonhole placements, $6$ small Q1 instances for $t = 1, 2, 3$, Q3 Lemmas 1–3 and $T_0$-safety on small layers, all $3$-colourings and the closed-form formula of $H_{\mathrm{pin}}$, the $2$-wire and $4$-wire `SWAP` macros on all $9$ and $81$ inputs, and the compiled `3-COLORING` $\to$ Q3 reduction on $K_4 - e, K_4, C_5, K_5$ exhaustively and $W_5, K_{3,3}$ globally). The general $\mathsf{NP}$-completeness proofs for all instances are the analytic proofs in Sections 3 and 4.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
