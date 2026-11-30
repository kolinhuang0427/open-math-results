# Lower Bounds for $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ and $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$

## Primary Source & Exact Quoted Problem Statement

- **Primary source:** Barnaby Martin and Juraj Stacho, *"Constraint Satisfaction with Counting Quantifiers 2"*, `arXiv:1312.7605v1` (`cq-2-arxiv-1.tex`, Section 8 *Final remarks*, lines 2877–2885); published in *Computer Science – Theory and Applications (CSR 2014)*, LNCS 8476, pp. 262–275 (`DOI:10.1007/978-3-319-06686-8_20`), unified with Florent Madelaine, Barnaby Martin, and Juraj Stacho (`arXiv:1112.2974v1` / *CSR 2012*) in *SIAM J. Discrete Math.* **29**(2):1065–1113, 2015 (`DOI:10.1137/140981332`).
- **Exact quote (`cq-2-arxiv-1.tex`, Section 8, lines 2877–2885):**
  > *"Of course there is still a wide vista of work remaining, not the least of which is to improve our P/ NP-hard dichotomy for $\{1,2\}$-CSP on undirected graphs to a P/ NP-complete/ Pspace-complete trichotomy (if indeed the latter exists). The absence of a similar trichotomy for QCSP, together with our reliance on [Hell–Nešetřil], suggests this could be a challenging task. Some more approachable questions include lower bounds for $\{2\}$-CSP($\mathbf{K}_4$) and $\{1,2\}$-CSP($\mathbf{P}_\infty$). For example, intuition suggests these might be NL-hard (even P-hard for the former). Another question would be to study $X$-CSP($\mathbf{P}_\infty$), for $\{1,2\} \not\subseteq X \subset \mathbb{N}$."*

## Summary of Main Results & Exact Scope

We completely settle **both** lower-bound questions posed in Section 8 (lines 2881–2884), confirming Martin and Stacho's exact conjecture for both templates via completely self-contained game-theoretic proofs (independent of the paper's internal closure/walk characterizations):

- **Theorem 1 ($\mathsf{P}$-completeness of $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$):** $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is **$\mathsf{P}$-complete** under $\mathrm{AC}^0$ (hence deterministic logspace) many-one reductions. Combining our $\mathsf{P}$-hardness proof with Martin and Stacho's polynomial-time algorithm (`arXiv:1312.7605v1`, Section 2, Theorem `thm:2csp-k4`) determines the exact complexity of $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$.
- **Theorem 2 ($\mathsf{NL}$-hardness of $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$):** $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is **$\mathsf{NL}$-hard** under $\mathrm{AC}^0$ (hence deterministic logspace) many-one reductions.

**Scope transparency:** Both lower-bound questions from Section 8 (lines 2881–2884) are settled cleanly. Whether $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-complete or harder (up to $\mathsf{P}$-complete), the behavior of $X$-$\mathrm{CSP}(\mathbf{P}_\infty)$ for $\{1,2\} \not\subseteq X$, and the general $\mathsf{P} / \mathsf{NP}\text{-complete} / \mathsf{PSPACE}\text{-complete}$ trichotomy for $\{1,2\}$-$\mathrm{CSP}(H)$ on non-bipartite undirected graphs $H$ remain open and are not claimed here.

---

## 1. Preliminaries

Following `arXiv:1312.7605v1` (Section 1.1 *Preliminaries*, Definition `def:instance` and Lemma `lem:game`, lines 236–266), let $H = (V(H), E(H))$ be an undirected graph (without self-loops unless specified) and $X \subseteq \mathbb{N}_{>0}$. An instance of **$X$-$\mathrm{CSP}(H)$** is a positive conjunctive sentence
$$\Psi \;=\; \exists^{\ge \beta(v_1)} v_1\, \exists^{\ge \beta(v_2)} v_2 \cdots \exists^{\ge \beta(v_n)} v_n \bigwedge_{\{u, w\} \in E(G)} E(u, w),$$
specified equivalently by a finite simple undirected graph $G = (V(G), E(G))$ (allowing self-loops if present in $\Psi$, though our constructions are loopless), a total quantifier ordering $\prec$ on $V(G)$ (written $v_1 \prec v_2 \prec \dots \prec v_n$), and a quantifier function $\beta : V(G) \to X$.

By Lemma `lem:game` (`cq-2-arxiv-1.tex`, lines 239–253), $H \models \Psi$ if and only if **Prover** has a winning strategy in the finite-horizon ($n$-round) perfect-information game $\mathscr{G}(\Psi, H)$: proceeding through vertices $v_1, v_2, \dots, v_n$ in $\prec$-order, at vertex $v_t$ Prover selects a subset $S_{v_t} \subseteq V(H)$ of cardinality $|S_{v_t}| = \beta(v_t)$, and **Adversary** picks one element $f(v_t) \in S_{v_t}$. After all $n$ rounds, Prover wins if and only if $f : V(G) \to V(H)$ is a graph homomorphism (i.e. $\{f(u), f(w)\} \in E(H)$ for every $\{u, w\} \in E(G)$); otherwise Adversary wins. Since the game has finite horizon $n$ and perfect information, it is determined (and in both theorems below we construct explicit winning strategies directly).

We consider the two target templates defined in `arXiv:1312.7605v1`:
1. **$\mathbf{K}_4$** (Section 2, line 274): vertex set $\{1, 2, 3, 4\}$ with edges $\{ab : a, b \in \{1, 2, 3, 4\},\, a \neq b\}$. In $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$, $\beta(v) = 2$ for every $v \in V(G)$, and a mapping $f : V(G) \to \{1, 2, 3, 4\}$ is a homomorphism iff $f(u) \neq f(w)$ for every $\{u, w\} \in E(G)$.
2. **$\mathbf{P}_\infty$** (Section 4, lines 1517–1518): the bi-infinite path with vertex set $\mathbb{Z}$ and edges $\{ab : a, b \in \mathbb{Z},\, |a - b| = 1\}$. In $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$, $\beta(v) \in \{1, 2\}$ for every $v \in V(G)$, and $f : V(G) \to \mathbb{Z}$ is a homomorphism iff $|f(u) - f(w)| = 1$ for every $\{u, w\} \in E(G)$.

Since $\mathsf{P} = \mathrm{co}\mathsf{P}$ and $\mathsf{NL} = \mathrm{co}\mathsf{NL}$ (Immerman 1988; Szelepcsényi 1988), an $\mathrm{AC}^0$ (or logspace) many-one reduction from a $\mathsf{P}$-complete (resp. $\mathsf{NL}$-complete) problem to the complement $\mathrm{co}\text{-}L$ proves $\mathsf{P}$-hardness (resp. $\mathsf{NL}$-hardness) of $L$ under $\mathrm{AC}^0$ (resp. logspace) many-one reductions.

---

## 2. Proof of Theorem 1: $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is $\mathsf{P}$-complete

Membership $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4) \in \mathsf{P}$ is Theorem `thm:2csp-k4` of Martin and Stacho (`arXiv:1312.7605v1`, Section 2, line 270). It remains to prove $\mathsf{P}$-hardness.

### 2.1 Source Problem and Bounded Fan-Out Preprocessing

Recall the **Monotone Circuit Value Problem (`MCVP`)**: given a topologically ordered sequence of $N \ge 1$ gates $g_0, g_1, \dots, g_{N-1}$, where each gate $g_i$ is one of `TRUE`, `FALSE`, `OR(j, k)`, or `AND(j, k)` with $0 \le j, k < i$, decide whether the output gate $g_{N-1}$ evaluates to $1$. Standard `MCVP` is $\mathsf{P}$-complete under $\mathrm{AC}^0$ / logspace many-one reductions (Goldschlager 1977; Greenlaw–Hoover–Ruzzo 1995, Theorem 6.2.1 / Problem A.1.3).

For an instance $C = (g_0, \dots, g_{N-1})$, let the **consumer list** of gate $g_i$ be the multiset of pairs $(m, p) \in \{i+1, \dots, N-1\} \times \{0, 1\}$ such that gate $g_m$ reads $g_i$ on input pin $p$ (so pin $0$ is $j$ and pin $1$ is $k$ in `OR(j, k)` / `AND(j, k)`), and let $\mathrm{outdeg}(i)$ be its cardinality.

**Lemma 1.1 (Fan-Out Reduction).** *There is a logspace (and $\mathrm{AC}^0$) many-one reduction transforming any fan-in $\le 2$ monotone circuit $C$ with $N$ gates into an equivalent fan-in $\le 2$ monotone circuit $C'$ with $O(N^2)$ gates in which every gate satisfies $\mathrm{outdeg}(i) \le 2$, the output gate satisfies $\mathrm{outdeg}(N'-1) = 0$, and every binary gate has distinct inputs $0 \le j < k < i$.*

*Proof.* For each gate $g_i$ of $C$ ($0 \le i < N$) and each chain index $s \in \{1, \dots, 2N\}$, allocate a fresh constant gate $F_{i,s} = \texttt{FALSE}$ (with $\mathrm{outdeg} = 1$) and build a chain of identity copies $c_{i,0}, c_{i,1}, \dots, c_{i,2N}$ where $c_{i,0}$ computes the same operation as $g_i$ and $c_{i,s} = \texttt{OR}(c_{i,s-1}, F_{i,s})$ for $1 \le s \le 2N$ (for the output gate $i = N - 1$, truncate at $c_{N-1, 0}$). Order the gates of $C'$ topologically by $i = 0, 1, \dots, N - 1$, and within each $i < N - 1$ in the order $c_{i,0}, F_{i,1}, c_{i,1}, \dots, F_{i,2N}, c_{i,2N}$, ending with $c_{N-1, 0}$. For every $s$, $\mathrm{val}(c_{i,s}) = \mathrm{val}(g_i)$. If gate $g_m$ ($m > i$) reads $g_i$ on input pin $p \in \{0, 1\}$, wire pin $p$ of $c_{m,0}$ to $c_{i,\, 2m + p}$ (note $2 \le 2m + p \le 2N - 1 < 2N$, and $c_{i,\, 2m + p}$ strictly precedes $c_{m,0}$). Every $c_{i,s}$ ($0 \le s < 2N$) feeds at most two destinations ($c_{i,s+1}$ and at most one pin $(m, p)$ with $2m + p = s$); every $c_{i,2N}$ and $c_{N-1,0}$ has $\mathrm{outdeg} = 0$; and every $F_{i,s}$ feeds only $c_{i,s}$. Even if an original gate $g_m$ had $j = k$, its two pins receive distinct indices $c_{j, 2m}$ and $c_{j, 2m+1}$, so every binary gate has strictly distinct inputs (and sorting the two input indices of commutative `OR`/`AND` gives $j' < k'$). Every gate index in $C'$ is a closed-form linear expression in $(i, s, N)$ ($|C'| = (4N + 1)(N - 1) + 1 = O(N^2)$), so the transformation is in $\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$. $\square$

*(Remark: Our compiler below also works cleanly even if $j = k$, provided $\mathrm{outdeg}(i) \le 2$ for every gate; Lemma 1.1 ensures both $\mathrm{outdeg}(i) \le 2$ and $j < k$ without relying on any external fan-out-2 citation.)*

### 2.2 Explicit $\mathrm{AC}^0$ / Logspace Reduction $C \mapsto \Psi_C$

Let $C = (g_0, g_1, \dots, g_{N-1})$ be a monotone circuit with fan-in $\le 2$, $\mathrm{outdeg}(i) \le 2$ for all $0 \le i < N-1$, and $\mathrm{outdeg}(N-1) = 0$. Let $\mathrm{val}(g_i) \in \{0, 1\}$ denote the Boolean value of gate $g_i$.

We construct an instance $\Psi_C = (G_C, \prec)$ of $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ on vertex set $V(G_C) = \{0, 1, \dots, 11N - 1\}$ with the natural integer ordering $0 \prec 1 \prec \dots \prec 11N - 1$. Gates are laid out in **reverse topological order**: gate $g_i$ owns the contiguous 11-vertex block
$$\mathrm{slot}(i, r) \;:=\; 11(N - 1 - i) + r \qquad (r \in \{0, 1, \dots, 10\}).$$
Thus for any $m > i$ and any $r, r' \in \{0, \dots, 10\}$, we have $\mathrm{slot}(m, r) \prec \mathrm{slot}(i, r')$.

Name the 11 slots of block $i$ as follows:

| Slot $r$ | Symbol | Role in block $i$ |
|---:|---|---|
| `0` | $w_{\mathrm{mid}, i}$ | Fan-Out-2 midpoint (used iff $i < N-1$ and $\mathrm{outdeg}(i) = 2$) |
| `1` | $q_{R, i}$ | Fan-Out-2 Copy-$R$ bridge (used iff $i < N-1$ and $\mathrm{outdeg}(i) = 2$) |
| `2` | $y_{\mathrm{mid}, i}$ | Fan-Out-2 Copy-$R$ upper vertex (used iff $i < N-1$ and $\mathrm{outdeg}(i) = 2$) |
| `3` | $q_{L, i}$ | Fan-Out-2 Copy-$L$ bridge (used iff $i < N-1$ and $\mathrm{outdeg}(i) = 2$) |
| `4` | $a_i$ | Output wire left endpoint of gate $g_i$ (always active) |
| `5` | $q_i$ / $q_{\mathrm{top}, i}$ / $d_{\mathrm{mid}}$ | Wire bridge ($\mathrm{outdeg} = 1$) / Fan-Out top bridge ($\mathrm{outdeg} = 2$) / Output Detector midpoint ($i = N-1$) |
| `6` | $c_i$ | Output wire right endpoint of gate $g_i$ (always active) |
| `7` | $z_{\mathrm{det}}$ | Output Detector trigger vertex (used iff $i = N-1$) |
| `8` | $y_i$ | `AND`-gate auxiliary vertex (used iff $g_i = \texttt{AND}(j, k)$) |
| `9` | $q^{\mathrm{and}}_i$ | `AND`-gate bridge vertex (used iff $g_i = \texttt{AND}(j, k)$) |
| `10` | $z_i$ | `AND`-gate top vertex (used iff $g_i = \texttt{AND}(j, k)$) |

Unused slots in any block have degree $0$ (isolated vertices).

**Target slots of binary gates.** Each input pin $(m, p)$ of a binary gate $g_m$ defines a **target pair** $(w, u)$ inside block $m$ with $w \prec u$:
- If $g_m = \texttt{OR}(j, k)$, **both** pins $p \in \{0, 1\}$ share the same target pair $(a_m, c_m)$.
- If $g_m = \texttt{AND}(j, k)$, pin $0$ (reading $g_j$) has target pair $(c_m, z_m)$ and pin $1$ (reading $g_k$) has target pair $(y_m, z_m)$.

Notice that whenever gate $g_i$ ($i < N-1$) has a consumer $(m, p)$ with target pair $(w, u)$, we have $m > i$ and therefore $w \prec u \prec \mathrm{slot}(i, 0)$.

**Edge set $E(G_C)$.** For each gate $i \in \{0, \dots, N-1\}$, include the following undirected edges:
1. **Output Detector** (for $i = N - 1$):
   $$\{a_{N-1}, z_{\mathrm{det}}\},\quad \{d_{\mathrm{mid}}, z_{\mathrm{det}}\},\quad \{c_{N-1}, z_{\mathrm{det}}\}.$$
2. **1-to-1 Wire** (for $i < N - 1$ with $\mathrm{outdeg}(i) = 1$, consumer target pair $(w_L, u_L)$):
   $$\{w_L, q_i\},\quad \{q_i, c_i\},\quad \{u_L, c_i\}.$$
3. **Disjoint Fan-Out-2** (for $i < N - 1$ with $\mathrm{outdeg}(i) = 2$, consumer target pairs $(w_L, u_L)$ and $(w_R, u_R)$, ordered canonically by $(m, p)$):
   - *Copy $R$:* $\{w_R, q_{R,i}\},\; \{q_{R,i}, y_{\mathrm{mid}, i}\},\; \{u_R, y_{\mathrm{mid}, i}\}$;
   - *Copy $L$:* $\{w_L, q_{L,i}\},\; \{q_{L,i}, a_i\},\; \{u_L, a_i\}$;
   - *Core split:* $\{w_{\mathrm{mid}, i}, q_{\mathrm{top}, i}\},\; \{q_{\mathrm{top}, i}, c_i\},\; \{y_{\mathrm{mid}, i}, c_i\}$.
4. **Gate Logic** (for all $0 \le i \le N - 1$):
   - If $g_i = \texttt{TRUE}$: add the edge $\{a_i, c_i\}$.
   - If $g_i = \texttt{FALSE}$ or $g_i = \texttt{OR}(j, k)$: add no additional edges (for `OR`, inputs $g_j$ and $g_k$ directly drive $(a_i, c_i)$ via their own Wire / Fan-Out-2 edges).
   - If $g_i = \texttt{AND}(j, k)$: add the two edges $\{a_i, q^{\mathrm{and}}_i\}$ and $\{q^{\mathrm{and}}_i, z_i\}$.

**Uniformity check ($\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$).** The number of vertices is $11N$, every vertex identifier $\mathrm{slot}(i, r) = 11(N-1-i)+r$ is an explicit linear function of $(i, r, N)$, and testing whether an edge $\{x, y\}$ lies in $E(G_C)$ requires only decoding $i = N - 1 - \lfloor x/11 \rfloor$, $i' = N - 1 - \lfloor y/11 \rfloor$, reading gates $g_i, g_{i'}$, and checking whether gate $g_{i'}$ has $0$, $1$, or $2$ consumers in $\{i'+1, \dots, N-1\}$ (a bounded constant-threshold check over the circuit description). Hence $C \mapsto \Psi_C$ is computable in $\mathrm{AC}^0$ (and deterministic logspace).

---

### 2.3 Completeness ($\mathrm{val}(g_{N-1}) = 1 \implies$ Adversary Wins $\mathscr{G}(\Psi_C, \mathbf{K}_4)$)

Define the set $\mathcal{W}_1$ of **active (TRUE) wires** as the collection of ordered pairs $(w, u)$ ($w \prec u$) consisting of:
- $(a_i, c_i)$ for every gate $i \in \{0, \dots, N-1\}$ with $\mathrm{val}(g_i) = 1$;
- $(c_i, z_i)$ for every `AND`-gate $g_i = \texttt{AND}(j, k)$ with $\mathrm{val}(g_j) = 1$;
- $(y_i, z_i)$ for every `AND`-gate $g_i = \texttt{AND}(j, k)$ with $\mathrm{val}(g_k) = 1$.

Notice that every active wire $(w, u) \in \mathcal{W}_1$ satisfies $w \prec u$, and every non-`TRUE`, non-`AND` active wire $(w, u) \in \mathcal{W}_1$ (namely, $(a_i, c_i)$ for an `OR`-gate with $\mathrm{val}(g_i) = 1$, or an active `AND`-input slot $(c_i, z_i)$ / $(y_i, z_i)$) is a consumer target pair of at least one gate $g_r$ ($r < i$) with $\mathrm{val}(g_r) = 1$.

**Lemma 1.2 (Inductive Forcing Lemma).** *For every active wire $(w, u) \in \mathcal{W}_1$, from any partial play of $\mathscr{G}(\Psi_C, \mathbf{K}_4)$ up through vertex $u$ in which $f(w) = f(u)$, Adversary has a winning strategy on the remaining vertices $\succ u$.*

*Proof.* We proceed by backward induction on the second coordinate $u$ (from the largest vertex $11N - 1$ down to $0$). Suppose we have reached a partial play through vertex $u$ with $f(w) = f(u) =: \gamma_1 \in \{1, 2, 3, 4\}$. (On any vertices $\succ u$ not explicitly mentioned below, Adversary picks an arbitrary color from Prover's 2-element offer $S_v$.) We distinguish five exhaustive cases for $(w, u) \in \mathcal{W}_1$:

- **Case 1: $(w, u) = (a_i, c_i)$ where $g_i = \texttt{TRUE}$.**
  Then $\{a_i, c_i\} \in E(G_C)$ is a literal edge with $f(a_i) = f(c_i)$, so the homomorphism condition is already violated; Adversary wins regardless of subsequent moves.

- **Case 2: $(w, u) = (a_i, c_i)$ where $g_i = \texttt{AND}(j, k)$.**
  Since $\mathrm{val}(g_i) = 1$, we have $\mathrm{val}(g_j) = \mathrm{val}(g_k) = 1$, so both $(c_i, z_i) \in \mathcal{W}_1$ and $(y_i, z_i) \in \mathcal{W}_1$. In block $i$ we have $a_i \prec c_i \prec y_i \prec q^{\mathrm{and}}_i \prec z_i$ with edges $\{a_i, q^{\mathrm{and}}_i\}, \{q^{\mathrm{and}}_i, z_i\} \in E(G_C)$.
  1. At $y_i \succ c_i$: since $|S_{y_i}| = 2$, Adversary picks $\gamma_2 \in S_{y_i} \setminus \{\gamma_1\}$.
  2. At $q^{\mathrm{and}}_i \succ y_i$: if $\gamma_1 \in S_{q^{\mathrm{and}}_i}$, Adversary picks $f(q^{\mathrm{and}}_i) = \gamma_1 = f(a_i)$, violating edge $\{a_i, q^{\mathrm{and}}_i\}$ and winning immediately. Otherwise $S_{q^{\mathrm{and}}_i} \subseteq \{1, 2, 3, 4\} \setminus \{\gamma_1\}$ has size $2$, so Adversary picks $\gamma_3 \in S_{q^{\mathrm{and}}_i} \setminus \{\gamma_2\}$.
  3. At $z_i \succ q^{\mathrm{and}}_i$: the three colors $\{f(c_i), f(y_i), f(q^{\mathrm{and}}_i)\} = \{\gamma_1, \gamma_2, \gamma_3\}$ are pairwise distinct. Because $|S_{z_i}| = 2$ and $|\{1,2,3,4\}| = 4$, the set $S_{z_i} \cap \{\gamma_1, \gamma_2, \gamma_3\}$ is non-empty:
     - If $\gamma_3 \in S_{z_i}$, Adversary picks $\gamma_3 = f(q^{\mathrm{and}}_i)$, violating edge $\{q^{\mathrm{and}}_i, z_i\}$ and winning.
     - Else if $\gamma_1 \in S_{z_i}$, Adversary picks $\gamma_1 = f(c_i)$ on $(c_i, z_i) \in \mathcal{W}_1$ and switches to the inductive winning strategy for $(c_i, z_i)$ (valid since $z_i \succ c_i$).
     - Else $\gamma_2 \in S_{z_i}$, and Adversary picks $\gamma_2 = f(y_i)$ on $(y_i, z_i) \in \mathcal{W}_1$ and switches to the inductive winning strategy for $(y_i, z_i)$ (valid since $z_i \succ c_i$).

- **Remaining cases:** $(w, u)$ is a consumer target pair of some gate $g_r$ ($r < i$, so $u \prec \mathrm{slot}(r, 0)$) with $\mathrm{val}(g_r) = 1$, hence $(a_r, c_r) \in \mathcal{W}_1$ with $c_r \succ u$. Since $g_r$ has $(w, u)$ as a consumer, $\mathrm{outdeg}(r) \in \{1, 2\}$.

- **Case 3: $\mathrm{outdeg}(r) = 1$ (1-to-1 Wire).**
  Here $w \prec u \prec a_r \prec q_r \prec c_r$ with edges $\{w, q_r\}, \{q_r, c_r\}, \{u, c_r\} \in E(G_C)$.
  1. At $a_r \succ u$: Adversary picks $\gamma_2 \in S_{a_r} \setminus \{\gamma_1\}$.
  2. At $q_r \succ a_r$: if $\gamma_1 \in S_{q_r}$, Adversary picks $\gamma_1 = f(w)$, violating edge $\{w, q_r\}$ and winning; else Adversary picks $\gamma_3 \in S_{q_r} \setminus \{\gamma_2\}$.
  3. At $c_r \succ q_r$: $\{f(u), f(a_r), f(q_r)\} = \{\gamma_1, \gamma_2, \gamma_3\}$ has size $3$, so $S_{c_r} \cap \{\gamma_1, \gamma_2, \gamma_3\} \neq \emptyset$. Picking $\gamma_1$ violates $\{u, c_r\}$; picking $\gamma_3$ violates $\{q_r, c_r\}$; picking $\gamma_2$ achieves $f(c_r) = f(a_r)$ on $(a_r, c_r) \in \mathcal{W}_1$ with $c_r \succ u$, invoking the inductive hypothesis.

- **Case 4: $\mathrm{outdeg}(r) = 2$ and $(w, u) = (w_R, u_R)$ (Fan-Out-2, Copy $R$).**
  Here $w_R \prec u_R \prec w_{\mathrm{mid}, r} \prec q_{R, r} \prec y_{\mathrm{mid}, r} \prec q_{L, r} \prec a_r \prec q_{\mathrm{top}, r} \prec c_r$ with Copy-$R$ edges $\{w_R, q_{R, r}\}, \{q_{R, r}, y_{\mathrm{mid}, r}\}, \{u_R, y_{\mathrm{mid}, r}\}$ and Core-split edges $\{w_{\mathrm{mid}, r}, q_{\mathrm{top}, r}\}, \{q_{\mathrm{top}, r}, c_r\}, \{y_{\mathrm{mid}, r}, c_r\}$.
  1. At $w_{\mathrm{mid}, r} \succ u_R$: pick $\gamma_2 \in S_{w_{\mathrm{mid}, r}} \setminus \{\gamma_1\}$.
  2. At $q_{R, r}$: if $\gamma_1 \in S_{q_{R, r}}$, pick $\gamma_1$ (violates $\{w_R, q_{R, r}\}$); else pick $\gamma_3 \in S_{q_{R, r}} \setminus \{\gamma_2\}$.
  3. At $y_{\mathrm{mid}, r}$: $\{f(u_R), f(w_{\mathrm{mid}, r}), f(q_{R, r})\} = \{\gamma_1, \gamma_2, \gamma_3\}$ has size $3$. If $\gamma_1 \in S_{y_{\mathrm{mid}, r}}$ (violates $\{u_R, y_{\mathrm{mid}, r}\}$) or $\gamma_3 \in S_{y_{\mathrm{mid}, r}}$ (violates $\{q_{R, r}, y_{\mathrm{mid}, r}\}$), Adversary picks it and wins; otherwise $\gamma_2 \in S_{y_{\mathrm{mid}, r}}$ and Adversary sets $f(y_{\mathrm{mid}, r}) = \gamma_2 = f(w_{\mathrm{mid}, r})$.
  4. At $a_r \succ y_{\mathrm{mid}, r}$: pick $\delta_2 \in S_{a_r} \setminus \{\gamma_2\}$.
  5. At $q_{\mathrm{top}, r}$: if $\gamma_2 \in S_{q_{\mathrm{top}, r}}$, pick $\gamma_2$ (violates $\{w_{\mathrm{mid}, r}, q_{\mathrm{top}, r}\}$); else pick $\delta_3 \in S_{q_{\mathrm{top}, r}} \setminus \{\delta_2\}$.
  6. At $c_r$: $\{f(y_{\mathrm{mid}, r}), f(a_r), f(q_{\mathrm{top}, r})\} = \{\gamma_2, \delta_2, \delta_3\}$ has size $3$. Picking $\gamma_2$ violates $\{y_{\mathrm{mid}, r}, c_r\}$; picking $\delta_3$ violates $\{q_{\mathrm{top}, r}, c_r\}$; picking $\delta_2$ sets $f(c_r) = f(a_r)$ on $(a_r, c_r) \in \mathcal{W}_1$ ($c_r \succ u_R$), invoking the inductive hypothesis.

- **Case 5: $\mathrm{outdeg}(r) = 2$ and $(w, u) = (w_L, u_L)$ (Fan-Out-2, Copy $L$).**
  Here $w_L \prec u_L \prec w_{\mathrm{mid}, r} \prec q_{R, r} \prec y_{\mathrm{mid}, r} \prec q_{L, r} \prec a_r \prec q_{\mathrm{top}, r} \prec c_r$ with Copy-$L$ edges $\{w_L, q_{L, r}\}, \{q_{L, r}, a_r\}, \{u_L, a_r\}$ and Core-split edges $\{w_{\mathrm{mid}, r}, q_{\mathrm{top}, r}\}, \{q_{\mathrm{top}, r}, c_r\}, \{y_{\mathrm{mid}, r}, c_r\}$.
  1. At $w_{\mathrm{mid}, r} \succ u_L$: pick $\gamma_2 \in S_{w_{\mathrm{mid}, r}} \setminus \{\gamma_1\}$.
  2. At $y_{\mathrm{mid}, r} \succ w_{\mathrm{mid}, r}$: pick **$\delta_2 \in S_{y_{\mathrm{mid}, r}} \setminus \{\gamma_2\}$** (crucially ensuring $f(y_{\mathrm{mid}, r}) = \delta_2 \neq \gamma_2 = f(w_{\mathrm{mid}, r})$ prior to reaching $a_r$).
  3. At $q_{L, r}$: if $\gamma_1 \in S_{q_{L, r}}$, pick $\gamma_1$ (violates $\{w_L, q_{L, r}\}$); else pick $\gamma_3 \in S_{q_{L, r}} \setminus \{\gamma_2\}$.
  4. At $a_r$: $\{f(u_L), f(w_{\mathrm{mid}, r}), f(q_{L, r})\} = \{\gamma_1, \gamma_2, \gamma_3\}$ has size $3$. If $\gamma_1 \in S_{a_r}$ (violates $\{u_L, a_r\}$) or $\gamma_3 \in S_{a_r}$ (violates $\{q_{L, r}, a_r\}$), Adversary wins; otherwise $\gamma_2 \in S_{a_r}$ and Adversary sets $f(a_r) = \gamma_2 = f(w_{\mathrm{mid}, r})$.
  5. At $q_{\mathrm{top}, r}$: if $\gamma_2 \in S_{q_{\mathrm{top}, r}}$, pick $\gamma_2$ (violates $\{w_{\mathrm{mid}, r}, q_{\mathrm{top}, r}\}$); else pick $\delta_3 \in S_{q_{\mathrm{top}, r}} \setminus \{\delta_2\}$.
  6. At $c_r$: $\{f(a_r), f(y_{\mathrm{mid}, r}), f(q_{\mathrm{top}, r})\} = \{\gamma_2, \delta_2, \delta_3\}$ has size $3$ (since $\delta_2 \neq \gamma_2$ by Step 2 and $\delta_3 \notin \{\gamma_2, \delta_2\}$ by Step 5). Picking $\delta_2$ violates $\{y_{\mathrm{mid}, r}, c_r\}$; picking $\delta_3$ violates $\{q_{\mathrm{top}, r}, c_r\}$; picking $\gamma_2$ sets $f(c_r) = f(a_r)$ on $(a_r, c_r) \in \mathcal{W}_1$ ($c_r \succ u_L$), invoking the inductive hypothesis.

This completes the induction. Notice that Adversary commits to at most one active wire at any time, so strategies across different wires never conflict. $\square$

**Corollary 1.2 (Completeness).** *If $\mathrm{val}(g_{N-1}) = 1$, then Adversary has a winning strategy in $\mathscr{G}(\Psi_C, \mathbf{K}_4)$.*

*Proof.* Since $\mathrm{val}(g_{N-1}) = 1$, we have $(a_{N-1}, c_{N-1}) \in \mathcal{W}_1$. In the Output Detector (slots $4, 5, 6, 7$ of block $N - 1$, namely $a_{N-1} \prec d_{\mathrm{mid}} \prec c_{N-1} \prec z_{\mathrm{det}}$ with edges $\{a_{N-1}, z_{\mathrm{det}}\}, \{d_{\mathrm{mid}}, z_{\mathrm{det}}\}, \{c_{N-1}, z_{\mathrm{det}}\}$):
1. At $a_{N-1}$: Adversary picks any $\gamma_1 \in S_{a_{N-1}}$.
2. At $d_{\mathrm{mid}}$: Adversary picks $\gamma_2 \in S_{d_{\mathrm{mid}}} \setminus \{\gamma_1\}$.
3. At $c_{N-1}$: if $\gamma_1 \in S_{c_{N-1}}$, Adversary picks $f(c_{N-1}) = \gamma_1 = f(a_{N-1})$ and wins on the remaining vertices $\succ c_{N-1}$ by Lemma 1.2 applied to $(a_{N-1}, c_{N-1}) \in \mathcal{W}_1$. Otherwise $\gamma_1 \notin S_{c_{N-1}}$, so Adversary picks $\gamma_3 \in S_{c_{N-1}} \setminus \{\gamma_2\}$.
4. At $z_{\mathrm{det}}$: $\{f(a_{N-1}), f(d_{\mathrm{mid}}), f(c_{N-1})\} = \{\gamma_1, \gamma_2, \gamma_3\}$ has size $3$, so $S_{z_{\mathrm{det}}}$ intersects it; Adversary picks an element in the intersection and violates one of the three edges incident to $z_{\mathrm{det}}$. $\square$

---

### 2.4 Soundness ($\mathrm{val}(g_{N-1}) = 0 \implies$ Prover Wins $\mathscr{G}(\Psi_C, \mathbf{K}_4)$)

We first record an elementary two-line observation on $\mathbf{K}_4$.

**Collapse Observation.** *Let $c_w, c_a, c_b \in \{1, 2, 3, 4\}$ satisfy $c_a \neq c_w$ and $c_b \neq c_w$. Define a 2-element set $S \subseteq \{1, 2, 3, 4\} \setminus \{c_w\}$ by setting $S := \{c_a, c_b\}$ if $c_a \neq c_b$, and choosing any 2-element subset $S \subseteq \{1, 2, 3, 4\} \setminus \{c_w\}$ if $c_a = c_b$. Then for every choice $c_q \in S$, we have $c_q \neq c_w$ and $|\{c_a, c_b, c_q\}| \le 2$ (hence $|\{1, 2, 3, 4\} \setminus \{c_a, c_b, c_q\}| \ge 2$).*

*Proof.* Immediate: if $c_a \neq c_b$ then $c_q \in \{c_a, c_b\}$ so $\{c_a, c_b, c_q\} = \{c_a, c_b\}$ has size $2$; if $c_a = c_b$ then $\{c_a, c_b, c_q\} = \{c_a, c_q\}$ has size at most $2$. In both cases $c_w \notin S$. $\square$

**Lemma 1.3 (Soundness).** *If $\mathrm{val}(g_{N-1}) = 0$, then Prover has a winning strategy in $\mathscr{G}(\Psi_C, \mathbf{K}_4)$.*

*Proof.* Prover plays through the blocks $i = N - 1, N - 2, \dots, 0$ in $\prec$-order while inductively maintaining the following **Invariant $(\mathcal{I})$** after every vertex $v$:
1. Every literal edge $\{x, y\} \in E(G_C)$ with $x, y \preceq v$ satisfies $f(x) \neq f(y)$.
2. Every active wire $(w, u) \in \mathcal{W}_1$ with $u \preceq v$ satisfies $f(w) \neq f(u)$.

On every isolated (unused) slot, Prover offers $\{1, 2\}$. We specify Prover's move on every active slot of block $i$ and verify that at least $2$ legal colors are available and that $(\mathcal{I})$ is preserved.

**Part A: Output Detector & Fan-Out Sub-block (slots $0$ through $7$ of block $i$).**

- **Case A1: Output gate $i = N - 1$ (where $\mathrm{val}(g_{N-1}) = 0$, so $(a_{N-1}, c_{N-1}) \notin \mathcal{W}_1$).**
  - At $a_{N-1}$ and $d_{\mathrm{mid}}$ (no earlier neighbors): offer $\{1, 2\}$.
  - At $c_{N-1}$ (no earlier neighbors, and $(a_{N-1}, c_{N-1}) \notin \mathcal{W}_1$): if $f(a_{N-1}) \neq f(d_{\mathrm{mid}})$, offer $\{f(a_{N-1}), f(d_{\mathrm{mid}})\}$; else offer $\{1, 2\}$. In both cases $|\{f(a_{N-1}), f(d_{\mathrm{mid}}), f(c_{N-1})\}| \le 2$.
  - At $z_{\mathrm{det}}$ (earlier neighbors $a_{N-1}, d_{\mathrm{mid}}, c_{N-1}$): offer any $2$ colors from $\{1, 2, 3, 4\} \setminus \{f(a_{N-1}), f(d_{\mathrm{mid}}), f(c_{N-1})\}$ (at least $2$ remain).

- **Case A2: $i < N - 1$ with $\mathrm{outdeg}(i) = 0$.**
  - At $a_i$: offer $\{1, 2\}$.
  - At $c_i$: if $\mathrm{val}(g_i) = 1$, offer $2$ colors from $\{1, 2, 3, 4\} \setminus \{f(a_i)\}$; else offer $\{1, 2\}$.

- **Case A3: $i < N - 1$ with $\mathrm{outdeg}(i) = 1$ (consumer target pair $(w_L, u_L) \prec a_i \prec q_i \prec c_i$).**
  - If $\mathrm{val}(g_i) = 0$: at $a_i$ offer $\{1, 2\}$; at $q_i$ (earlier neighbor $w_L$) offer $2$ colors $\neq f(w_L)$; at $c_i$ (earlier neighbors $u_L, q_i$; no wire constraint $(a_i, c_i)$) offer $2$ colors $\notin \{f(u_L), f(q_i)\}$ (size $\le 2$, so $\ge 2$ remain).
  - If $\mathrm{val}(g_i) = 1$: then $(w_L, u_L) \in \mathcal{W}_1$, so by Invariant $(\mathcal{I})$ we already have $f(u_L) \neq f(w_L)$.
    - At $a_i$ (no earlier neighbors): offer $2$ colors $\neq f(w_L)$, forcing $f(a_i) \neq f(w_L)$.
    - At $q_i$ (earlier neighbor $w_L$): apply the **Collapse Observation** with $(c_w, c_a, c_b) = (f(w_L), f(u_L), f(a_i))$, guaranteeing $f(q_i) \neq f(w_L)$ and $|\{f(u_L), f(a_i), f(q_i)\}| \le 2$.
    - At $c_i$ (earlier neighbors $u_L, q_i$, plus required wire $(a_i, c_i) \in \mathcal{W}_1$): offer $2$ colors $\notin \{f(u_L), f(q_i), f(a_i)\}$ (size $\le 2$, so $\ge 2$ remain), ensuring $f(c_i) \notin \{f(u_L), f(q_i)\}$ and $f(c_i) \neq f(a_i)$.

- **Case A4: $i < N - 1$ with $\mathrm{outdeg}(i) = 2$ (consumer target pairs $(w_L, u_L)$ and $(w_R, u_R)$, both $\prec w_{\mathrm{mid}, i}$).**
  - If $\mathrm{val}(g_i) = 0$: every vertex in $\{w_{\mathrm{mid}, i}, q_{R, i}, y_{\mathrm{mid}, i}, q_{L, i}, a_i, q_{\mathrm{top}, i}, c_i\}$ has at most $2$ earlier neighbors in $G_C$ (namely $\emptyset$, $\{w_R\}$, $\{u_R, q_{R, i}\}$, $\{w_L\}$, $\{u_L, q_{L, i}\}$, $\{w_{\mathrm{mid}, i}\}$, $\{y_{\mathrm{mid}, i}, q_{\mathrm{top}, i}\}$, respectively) and $(a_i, c_i) \notin \mathcal{W}_1$. At each vertex Prover offers $2$ colors avoiding its $\le 2$ earlier neighbors.
  - If $\mathrm{val}(g_i) = 1$: then both $(w_L, u_L) \in \mathcal{W}_1$ and $(w_R, u_R) \in \mathcal{W}_1$, so by Invariant $(\mathcal{I})$ we already have $f(u_L) \neq f(w_L)$ and $f(u_R) \neq f(w_R)$. Prover plays the $7$ vertices in order:
    1. At $w_{\mathrm{mid}, i}$ (no earlier neighbors): since $|\{f(w_L), f(w_R)\}| \le 2$, offer $2$ colors $\notin \{f(w_L), f(w_R)\}$, guaranteeing $f(w_{\mathrm{mid}, i}) \neq f(w_R)$ and $f(w_{\mathrm{mid}, i}) \neq f(w_L)$.
    2. At $q_{R, i}$ (earlier neighbor $w_R$): apply the **Collapse Observation** with $(f(w_R), f(u_R), f(w_{\mathrm{mid}, i}))$, yielding $f(q_{R, i}) \neq f(w_R)$ and $|\{f(u_R), f(w_{\mathrm{mid}, i}), f(q_{R, i})\}| \le 2$.
    3. At $y_{\mathrm{mid}, i}$ (earlier neighbors $u_R, q_{R, i}$): offer $2$ colors $\notin \{f(u_R), f(q_{R, i}), f(w_{\mathrm{mid}, i})\}$ ($\ge 2$ remain), yielding $f(y_{\mathrm{mid}, i}) \neq f(w_{\mathrm{mid}, i})$ as well as both edge constraints.
    4. At $q_{L, i}$ (earlier neighbor $w_L$): apply the **Collapse Observation** with $(f(w_L), f(u_L), f(w_{\mathrm{mid}, i}))$, yielding $f(q_{L, i}) \neq f(w_L)$ and $|\{f(u_L), f(w_{\mathrm{mid}, i}), f(q_{L, i})\}| \le 2$.
    5. At $a_i$ (earlier neighbors $u_L, q_{L, i}$): offer $2$ colors $\notin \{f(u_L), f(q_{L, i}), f(w_{\mathrm{mid}, i})\}$ ($\ge 2$ remain), yielding $f(a_i) \neq f(w_{\mathrm{mid}, i})$ as well as both edge constraints.
    6. At $q_{\mathrm{top}, i}$ (earlier neighbor $w_{\mathrm{mid}, i}$): since both $f(y_{\mathrm{mid}, i}) \neq f(w_{\mathrm{mid}, i})$ and $f(a_i) \neq f(w_{\mathrm{mid}, i})$, apply the **Collapse Observation** with $(f(w_{\mathrm{mid}, i}), f(y_{\mathrm{mid}, i}), f(a_i))$, yielding $f(q_{\mathrm{top}, i}) \neq f(w_{\mathrm{mid}, i})$ and $|\{f(y_{\mathrm{mid}, i}), f(a_i), f(q_{\mathrm{top}, i})\}| \le 2$.
    7. At $c_i$ (earlier neighbors $y_{\mathrm{mid}, i}, q_{\mathrm{top}, i}$, plus required wire $(a_i, c_i) \in \mathcal{W}_1$): offer $2$ colors $\notin \{f(y_{\mathrm{mid}, i}), f(q_{\mathrm{top}, i}), f(a_i)\}$ ($\ge 2$ remain), yielding $f(c_i) \neq f(a_i)$ and both edge constraints.

**Part B: Gate Logic Sub-block (slots $8, 9, 10$ of block $i$, plus edge check on $(a_i, c_i)$).**

- If $g_i = \texttt{TRUE}$: $\mathrm{val}(g_i) = 1$, so Part A already guaranteed $f(c_i) \neq f(a_i)$, satisfying the literal edge $\{a_i, c_i\} \in E(G_C)$.
- If $g_i = \texttt{FALSE}$ or $g_i = \texttt{OR}(j, k)$: no edges are added in slots $8, 9, 10$. For `OR(j, k)`, if $\mathrm{val}(g_j) = 1$ or $\mathrm{val}(g_k) = 1$ then $\mathrm{val}(g_i) = 1$, so Part A already guaranteed $f(a_i) \neq f(c_i)$ for the shared target pair $(a_i, c_i)$.
- If $g_i = \texttt{AND}(j, k)$ (vertices $y_i \prec q^{\mathrm{and}}_i \prec z_i$, edges $\{a_i, q^{\mathrm{and}}_i\}$ and $\{q^{\mathrm{and}}_i, z_i\}$, target slots $(c_i, z_i)$ for $g_j$ and $(y_i, z_i)$ for $g_k$):
  - **Subcase $(\mathrm{val}(g_j), \mathrm{val}(g_k)) = (1, 1)$:** Then $\mathrm{val}(g_i) = 1$, so Part A already guaranteed $f(c_i) \neq f(a_i)$.
    1. At $y_i$ (no earlier neighbors): offer $2$ colors $\neq f(a_i)$, forcing $f(y_i) \neq f(a_i)$.
    2. At $q^{\mathrm{and}}_i$ (earlier neighbor $a_i$): apply the **Collapse Observation** with $(f(a_i), f(c_i), f(y_i))$, yielding $f(q^{\mathrm{and}}_i) \neq f(a_i)$ and $|\{f(c_i), f(y_i), f(q^{\mathrm{and}}_i)\}| \le 2$.
    3. At $z_i$ (earlier neighbor $q^{\mathrm{and}}_i$, plus both active wires $(c_i, z_i), (y_i, z_i) \in \mathcal{W}_1$): offer $2$ colors $\notin \{f(c_i), f(y_i), f(q^{\mathrm{and}}_i)\}$ ($\ge 2$ remain), satisfying the edge and both wires!
  - **Subcase $(\mathrm{val}(g_j), \mathrm{val}(g_k)) \neq (1, 1)$:** At most one of $(c_i, z_i)$ and $(y_i, z_i)$ belongs to $\mathcal{W}_1$.
    1. At $y_i$: offer $\{1, 2\}$.
    2. At $q^{\mathrm{and}}_i$ (earlier neighbor $a_i$): offer $2$ colors $\neq f(a_i)$.
    3. At $z_i$: the forbidden set consists of $f(q^{\mathrm{and}}_i)$ plus at most one color (either $f(c_i)$ if $\mathrm{val}(g_j) = 1$, or $f(y_i)$ if $\mathrm{val}(g_k) = 1$, or neither), so it has size at most $2$. Prover offers $2$ remaining colors, preserving $(\mathcal{I})$.

By induction over all vertices $0, 1, \dots, 11N - 1$, Invariant $(\mathcal{I})$ holds at the end of the game; in particular $f$ satisfies every edge of $G_C$ and is a homomorphism $G_C \to \mathbf{K}_4$. Thus Prover wins $\mathscr{G}(\Psi_C, \mathbf{K}_4)$. $\square$

### 2.5 Proof of Theorem 1

Combining Lemma 1.1, Corollary 1.2, and Lemma 1.3 gives an $\mathrm{AC}^0$ (hence deterministic logspace) many-one reduction from `MCVP` to $\mathrm{co}\text{-}\{2\}\text{-}\mathrm{CSP}(\mathbf{K}_4)$. Because `MCVP` is $\mathsf{P}$-complete and $\mathsf{P} = \mathrm{co}\mathsf{P}$, $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is $\mathsf{P}$-hard under $\mathrm{AC}^0$ / logspace reductions. Together with $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4) \in \mathsf{P}$ (Martin–Stacho, `arXiv:1312.7605v1`, Theorem `thm:2csp-k4`), $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$ is **$\mathsf{P}$-complete**. $\blacksquare$

---

## 3. Proof of Theorem 2: $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is $\mathsf{NL}$-hard

### 3.1 Reduction from Directed `STCON` to Even-Depth Layered DAG `STCON`

Recall the standard $\mathsf{NL}$-complete problem **`STCON`**: given a directed graph $H = (V, E)$ with $|V| = n \ge 2$ and distinct vertices $s, t \in V$, decide whether there exists a directed path from $s$ to $t$ in $H$.

**Lemma 2.1 (Even-Depth Layered DAG Reduction).** *There is an $\mathrm{AC}^0$ (hence deterministic logspace) many-one reduction mapping any `STCON` instance $(H, s, t)$ with $n = |V(H)| \ge 2$ to an acyclic directed graph $D = (V(D), E_D)$ whose vertex set is partitioned into layers $L_0 \sqcup L_1 \sqcup \dots \sqcup L_d$ with $d := 2\lceil n/2 \rceil \ge 2$ even, $L_0 = \{s_0\}$, $L_d = \{t_d\}$, and $E_D \subseteq \bigcup_{i=0}^{d-1} (L_i \times L_{i+1})$, such that $s \leadsto t$ in $H$ if and only if $s_0 \leadsto t_d$ in $D$.*

*Proof.* Set $d := 2\lceil n/2 \rceil$ (even, $d \ge n \ge 2$), $L_0 := \{(s, 0)\}$, $L_d := \{(t, d)\}$, and $L_i := V(H) \times \{i\}$ for $1 \le i \le d - 1$. For each $0 \le i \le d - 1$, place a directed edge $((x, i), (y, i+1)) \in E_D$ (for $(x, i) \in L_i$ and $(y, i+1) \in L_{i+1}$) whenever $x = y$ or $(x, y) \in E(H)$.
- If $H$ has a directed path $s = v_0 \to v_1 \to \dots \to v_\ell = t$, we may take it simple so $1 \le \ell \le n - 1 < d$; padding with stay-edges at $t$ produces the directed path $(s, 0) \to (v_1, 1) \to \dots \to (t, \ell) \to (t, \ell+1) \to \dots \to (t, d)$ in $D$.
- Conversely, projecting any directed path $(s, 0) = (v_0, 0) \to (v_1, 1) \to \dots \to (v_d, d) = (t, d)$ in $D$ onto its first coordinate and removing consecutive duplicates yields a directed walk (hence directed path) from $s$ to $t$ in $H$.

The size $|V(D)| = (d - 1)n + 2 = O(n^2)$ and all vertex/edge predicates are explicit closed-form formulas, so the map is in $\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$. $\square$

Let $U(D)$ be the underlying undirected graph of $D$, and let $\mathrm{dist}_D(x, y) \in \mathbb{Z}_{\ge 0} \cup \{\infty\}$ denote shortest-path distance in $U(D)$. Write $\mathrm{layer}(x) = i$ for $x \in L_i$.

**Lemma 2.2 (Layer-Distance Equivalence).** *In any layered DAG $D$ as in Lemma 2.1:*
1. *For every walk $x_0, x_1, \dots, x_\ell$ in $U(D)$ from $s_0 \in L_0$ to $t_d \in L_d$, we have $\ell \ge d$ and $\ell \equiv d \pmod 2$.*
2. *Equality $\ell = d$ holds if and only if $(x_0, x_1, \dots, x_d)$ is a directed path from $s_0$ to $t_d$ in $D$.*
3. *Consequently, $s_0 \leadsto t_d$ in $D \iff \mathrm{dist}_D(s_0, t_d) = d$, and $s_0 \not\leadsto t_d$ in $D \iff \mathrm{dist}_D(s_0, t_d) \ge d + 2$.*

*Proof.* Every edge $\{x, y\}$ of $U(D)$ connects adjacent layers, so $\mathrm{layer}(x_{r+1}) - \mathrm{layer}(x_r) \in \{-1, +1\}$ for every $0 \le r < \ell$. Summing over $r$ gives
$$d \;=\; \mathrm{layer}(t_d) - \mathrm{layer}(s_0) \;=\; \sum_{r=0}^{\ell - 1} \bigl(\mathrm{layer}(x_{r+1}) - \mathrm{layer}(x_r)\bigr) \;\le\; \ell,$$
with $\ell \equiv d \pmod 2$ since each summand is $\pm 1 \equiv 1 \pmod 2$. Equality $\ell = d$ holds iff every summand is $+1$, i.e., iff $(x_r, x_{r+1}) \in E_D$ for all $0 \le r < d$. Since $d$ and $\ell$ share the same parity, $\ell > d$ implies $\ell \ge d + 2$. $\square$

---

### 3.2 Explicit $\mathrm{AC}^0$ / Logspace Reduction $D \mapsto \Psi_D$

Given an even-depth layered DAG $D$ with layers $L_0 = \{s_0\}, L_1, \dots, L_d = \{t_d\}$ and $d = 2k$ ($k \ge 1$), define an instance $\Psi_D = (G_D, \prec, \beta)$ of $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ as follows:

- **Vertex set and quantifier ordering $\prec$:** Introduce $2k$ fresh chain vertices $u_k, v_k, u_{k-1}, v_{k-1}, \dots, u_1, v_1$, identify $u_0 := s_0$ and $v_0 := t_d$, and order all vertices of $G_D$ as
  $$u_k \prec v_k \prec u_{k-1} \prec v_{k-1} \prec \dots \prec u_1 \prec v_1 \prec (u_0 = s_0) \prec (v_0 = t_d) \prec L_1 \prec L_2 \prec \dots \prec L_{d-1},$$
  with vertices inside each layer $L_i$ ordered canonically.
- **Quantifier multiplicities $\beta : V(G_D) \to \{1, 2\}$:**
  $$\beta(u_k) = 1,\qquad \beta(v_k) = 2,\qquad \beta(u_j) = \beta(v_j) = 2 \;\; (0 \le j \le k-1),\qquad \beta(x) = 1 \;\; (x \in L_1 \cup \dots \cup L_{d-1}).$$
- **Edges $E(G_D)$:**
  - Chain edges: $\{u_j, u_{j-1}\}$ and $\{v_j, v_{j-1}\}$ for every $j \in \{1, \dots, k\}$;
  - Undirected DAG edges: $\{x, y\}$ for every directed edge $(x, y) \in E_D$.

Notice that $G_D$ is **bipartite**: defining $\pi(u_j) = \pi(v_j) := j \bmod 2$ ($0 \le j \le k$) and $\pi(x) := \mathrm{layer}(x) \bmod 2$ ($x \in V(D)$) is well-defined at $u_0 = s_0 \in L_0$ ($\pi = 0$) and $v_0 = t_d \in L_d$ ($\pi = d \bmod 2 = 0$, as $d = 2k$ is even), and every edge of $G_D$ connects opposite parities. The construction adds $2k = d$ vertices and $2k$ edges with explicit closed-form indices, so $D \mapsto \Psi_D$ is in $\mathrm{AC}^0 \subseteq \mathrm{LOGSPACE}$.

---

### 3.3 Completeness ($s_0 \leadsto t_d \implies$ Adversary Wins $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$)

**Lemma 2.3 (Completeness).** *If $s_0 \leadsto t_d$ in $D$, then Adversary has a winning strategy in $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$.*

*Proof.* Let $s_0 = x_0 \to x_1 \to \dots \to x_d = t_d$ be a directed path in $D$. Adversary plays on the prefix $u_k \prec v_k \prec \dots \prec u_0 \prec v_0$ as follows (and makes arbitrary picks once a violation is forced):

1. At $u_k$ ($\beta(u_k) = 1$): Prover offers a singleton $S_{u_k} = \{c\}$; Adversary sets $f(u_k) := c$.
2. At $v_k$ ($\beta(v_k) = 2$): Prover offers two distinct integers $S_{v_k} = \{p, q\}$.
   - *Case A (parity mismatch):* Suppose some $y \in S_{v_k}$ satisfies $y \not\equiv c \pmod 2$. Adversary picks $f(v_k) := y$. Observe that
     $$u_k - u_{k-1} - \dots - u_0 (= s_0) - x_1 - \dots - x_{d-1} - t_d (= v_0) - v_1 - \dots - v_k$$
     is a walk in $G_D$ of length $k + d + k = 2d$ (**even**). Every homomorphism $f : G_D \to \mathbf{P}_\infty$ flips parity across every edge, so any homomorphism must satisfy $f(v_k) \equiv f(u_k) + 2d \equiv c \pmod 2$. Hence no valid extension exists and Adversary wins.
   - *Case B (same parity):* Both $p, q$ satisfy $p \equiv q \equiv c \pmod 2$. Since $p \neq q$, at least one element $y \in \{p, q\}$ is distinct from $c$, and being of the same parity as $c$ satisfies $|y - c| \ge 2$. Adversary picks $f(v_k) := y$. By reflection symmetry $z \mapsto -z$ of $\mathbb{Z}$, assume without loss of generality that $f(v_k) - f(u_k) \ge 2$ (if $f(u_k) - f(v_k) \ge 2$, reverse the $+1 / -1$ directions in Step 3).
3. For $j = k - 1$ down to $0$, Adversary maintains $f(v_j) - f(u_j) \ge 2 + 2(k - j)$:
   - At $u_j$ ($\beta(u_j) = 2$): if Prover's 2-element offer $S_{u_j}$ contains an integer outside $\{f(u_{j+1}) - 1, f(u_{j+1}) + 1\}$, Adversary picks it, violating edge $\{u_{j+1}, u_j\}$ and winning immediately. Otherwise $S_{u_j} = \{f(u_{j+1}) - 1, f(u_{j+1}) + 1\}$, and Adversary picks $f(u_j) := f(u_{j+1}) - 1$.
   - At $v_j$ ($\beta(v_j) = 2$): if $S_{v_j} \not\subseteq \{f(v_{j+1}) - 1, f(v_{j+1}) + 1\}$, Adversary picks an out-of-range integer and wins immediately. Otherwise $S_{v_j} = \{f(v_{j+1}) - 1, f(v_{j+1}) + 1\}$, and Adversary picks $f(v_j) := f(v_{j+1}) + 1$.
   - Thus $f(v_j) - f(u_j) = (f(v_{j+1}) - f(u_{j+1})) + 2 \ge 2 + 2(k - j)$.

At $j = 0$, either a chain edge has already been violated or
$$|f(t_d) - f(s_0)| \;=\; f(v_0) - f(u_0) \;\ge\; 2 + 2k \;=\; d + 2.$$
However, along the length-$d$ path $s_0 = x_0 - x_1 - \dots - x_d = t_d$ in $G_D$, any homomorphism $f : G_D \to \mathbf{P}_\infty$ must satisfy $|f(x_{r+1}) - f(x_r)| = 1$ for every $0 \le r < d$, hence $|f(t_d) - f(s_0)| \le d < d + 2$ by the triangle inequality. Therefore no homomorphism extends $f$, and Adversary wins $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$. $\square$

*(Remark connecting to `arXiv:1312.7605v1`, Section 4, Theorem `thm:inf-path` and characterization Theorem `thm:12csp-path`: the walk $u_k, u_{k-1}, \dots, u_0, x_1, \dots, x_{d-1}, v_0, \dots, v_k$ is a looping walk of length $2k + d$ containing $2k$ interior vertices of $\beta = 2$ and $d - 1$ interior vertices of $\beta = 1$, hence $\lambda(Q) = (2k + d) - 2(2k) = d - 2k = 0 = \beta(v_k) - 2$, i.e., a bad walk.)*

---

### 3.4 Soundness ($s_0 \not\leadsto t_d \implies$ Prover Wins $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$)

**Lemma 2.4 (Soundness).** *If $s_0 \not\leadsto t_d$ in $D$, then Prover has a winning strategy in $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$.*

*Proof.* Since $s_0 \not\leadsto t_d$ in $D$, Lemma 2.2 yields $\mathrm{dist}_D(s_0, t_d) \ge d + 2$ (possibly $\infty$). Prover plays as follows:

1. **Chain phase ($u_k, v_k, \dots, u_0, v_0$):**
   - At $u_k$ ($\beta = 1$): offer $S_{u_k} := \{0\}$, so $f(u_k) = 0$.
   - At $v_k$ ($\beta = 2$): offer $S_{v_k} := \{0, 2\}$, so Adversary picks $f(v_k) \in \{0, 2\}$. In either case $f(v_k) \equiv f(u_k) \pmod 2$ and $|f(v_k) - f(u_k)| \le 2$.
   - For $j = k - 1$ down to $0$: at $u_j$ offer $\{f(u_{j+1}) - 1,\, f(u_{j+1}) + 1\}$, and at $v_j$ offer $\{f(v_{j+1}) - 1,\, f(v_{j+1}) + 1\}$.
   - Every chain edge $\{u_{j+1}, u_j\}$ and $\{v_{j+1}, v_j\}$ satisfies $|f(u_j) - f(u_{j+1})| = 1$ and $|f(v_j) - f(v_{j+1})| = 1$. Writing $a := f(u_0) = f(s_0)$ and $b := f(v_0) = f(t_d)$, we have:
     $$a \equiv 0 + k \equiv b \pmod 2, \qquad |a - b| \le |f(u_k) - f(v_k)| + \sum_{j=0}^{k-1} |f(u_j) - f(u_{j+1})| + \sum_{j=0}^{k-1} |f(v_j) - f(v_{j+1})| \le 2 + k + k = d + 2.$$

2. **DAG interior phase ($L_1 \cup \dots \cup L_{d-1}$, where every vertex has $\beta(x) = 1$):**
   Let $C_s, C_t \subseteq V(D)$ be the connected components of $s_0$ and $t_d$ in the undirected graph $U(D)$, respectively. Define a mapping $g : V(D) \to \mathbb{Z}$ (with the standard convention $z + \infty = \infty$) by:
   $$g(x) \;:=\; \begin{cases} \min\bigl(\,a + \mathrm{dist}_D(s_0, x),\; b + \mathrm{dist}_D(t_d, x)\,\bigr), & \text{if } x \in C_s \cup C_t, \\ \mathrm{layer}(x), & \text{if } x \in V(D) \setminus (C_s \cup C_t). \end{cases}$$
   For every remaining vertex $x \in L_1 \cup \dots \cup L_{d-1}$, Prover offers the singleton $S_x := \{g(x)\}$, forcing $f(x) = g(x)$.

We verify that $f$ agrees with $g$ on $V(D)$ and is a homomorphism $G_D \to \mathbf{P}_\infty$:
- **Finiteness:** For every $x \in C_s \cup C_t$, at least one of $\mathrm{dist}_D(s_0, x)$ and $\mathrm{dist}_D(t_d, x)$ is finite, so $g(x) \in \mathbb{Z}$ is well-defined.
- **Boundary agreement at $s_0$ and $t_d$:** Since $\mathrm{dist}_D(s_0, t_d) \ge d + 2 \ge |a - b|$, we have $b + \mathrm{dist}_D(t_d, s_0) \ge b + (a - b) = a$ and $a + \mathrm{dist}_D(s_0, t_d) \ge a + (b - a) = b$. Hence
  $$g(s_0) = \min(a + 0,\, b + \mathrm{dist}_D(t_d, s_0)) = a = f(s_0), \qquad g(t_d) = \min(a + \mathrm{dist}_D(s_0, t_d),\, b + 0) = b = f(t_d).$$
- **Edge preservation on $E_D$:** Let $\{x, y\} \in E(U(D))$. Since $x$ and $y$ lie in the same connected component of $U(D)$ and $|\mathrm{layer}(x) - \mathrm{layer}(y)| = 1$:
  - If $x, y \notin C_s \cup C_t$, then $|g(x) - g(y)| = |\mathrm{layer}(x) - \mathrm{layer}(y)| = 1$.
  - If $x, y \in C_s \cup C_t$:
    1. *Step bound $|g(x) - g(y)| \le 1$:* By the triangle inequality on $\{x, y\}$, $\mathrm{dist}_D(s_0, y) \le \mathrm{dist}_D(s_0, x) + 1$ and $\mathrm{dist}_D(t_d, y) \le \mathrm{dist}_D(t_d, x) + 1$ (including when either distance is $\infty$). Hence $g(y) \le g(x) + 1$, and symmetrically $g(x) \le g(y) + 1$, giving $|g(x) - g(y)| \le 1$.
    2. *Opposite parity $g(x) \not\equiv g(y) \pmod 2$:* For any $z \in C_s$, every walk from $s_0 \in L_0$ to $z$ flips layer parity at every step, so $\mathrm{dist}_D(s_0, z) \equiv \mathrm{layer}(z) \pmod 2$, whence $a + \mathrm{dist}_D(s_0, z) \equiv a + \mathrm{layer}(z) \pmod 2$. Likewise, for any $z \in C_t$, since $d$ is even and $b \equiv a \pmod 2$, $\mathrm{dist}_D(t_d, z) \equiv d - \mathrm{layer}(z) \equiv \mathrm{layer}(z) \pmod 2$, whence $b + \mathrm{dist}_D(t_d, z) \equiv b + \mathrm{layer}(z) \equiv a + \mathrm{layer}(z) \pmod 2$. Thus whichever branch attains the minimum, $g(z) \equiv a + \mathrm{layer}(z) \pmod 2$ for every $z \in C_s \cup C_t$. Because $\mathrm{layer}(x) \not\equiv \mathrm{layer}(y) \pmod 2$, we obtain $g(x) \not\equiv g(y) \pmod 2$.
    3. Combining $|g(x) - g(y)| \le 1$ with $g(x) \not\equiv g(y) \pmod 2$ forces $|g(x) - g(y)| = 1$.

Thus $f : G_D \to \mathbf{P}_\infty$ is a valid graph homomorphism against every possible play of Adversary, so Prover wins $\mathscr{G}(\Psi_D, \mathbf{P}_\infty)$. $\square$

### 3.5 Proof of Theorem 2

Composing the $\mathrm{AC}^0$ / logspace reductions of Lemma 2.1 and Section 3.2 yields, by Lemmas 2.3 and 2.4, an $\mathrm{AC}^0$ (hence deterministic logspace) many-one reduction from `STCON` to $\mathrm{co}\text{-}\{1,2\}\text{-}\mathrm{CSP}(\mathbf{P}_\infty)$. Since `STCON` is $\mathsf{NL}$-complete and $\mathsf{NL} = \mathrm{co}\mathsf{NL}$ (Immerman 1988; Szelepcsényi 1988), $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$ is **$\mathsf{NL}$-hard** under $\mathrm{AC}^0$ / logspace reductions. $\blacksquare$

---

## 4. Computational Verification

All reductions, characterizations, and explicit Prover/Adversary strategies are independently verified by the pure-Python stdlib, strictly exact-arithmetic script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/martin-1312.7605-counting-quantifier-cliques/verify.py) (AST-verified zero floating-point literals, zero `float()` calls, and zero `/` true divisions):

- **Suite 1 (Theorem 1 — $\{2\}$-$\mathrm{CSP}(\mathbf{K}_4)$):**
  - Exact minimax game solver vs Martin–Stacho's `(X1)–(X7)` forcing-triple closure (`arXiv:1312.7605v1`, Section 2, Theorem `thm:2csp-k4-char`) across all elementary gadgets (Output Detector, 1-to-1 Wire, Disjoint Fan-Out-2, `OR`, `AND`) and $18$ small circuits (`0` mismatches).
  - Direct game-tree verification of our explicit Prover strategy (Lemma 1.3) against **all** $2^n$ Adversary responses on FALSE circuits, and of our explicit Adversary strategy (Lemma 1.2) against **every possible** Prover strategy on TRUE circuits, confirming all five Adversary states (`DETECTOR`, `AND_CORE`, `WIRE`, `FANOUT_L`, `FANOUT_R`) are exercised exhaustively with `0` failures; plus `24` fan-out-2 diamond instances, `50/50` unrestricted fan-out reductions (Lemma 1.1), and `120/120` random fan-in $\le 2$, fan-out $\le 2$ circuits up to $94$ vertices (`TRUE=52, FALSE=68`, `0` mismatches, verified in both fixed 11-slot and isolated-stripped forms).
- **Suite 2 (Theorem 2 — $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$):**
  - `100/100` random directed `STCON` instances verified through Lemma 2.1 (and full composition into $\{1,2\}$-$\mathrm{CSP}(\mathbf{P}_\infty)$).
  - Canonical zig-zag `N`-graph ($d = 4$, undirected distance $6 = d + 2$, directed reachability `False`): confirmed YES-instance via Martin–Stacho's exact $\delta$ DP (Theorem `thm:inf-path` / characterization Theorem `thm:12csp-path`) and verified our closed-form Prover strategy $g(x)$ across all $32/32$ Adversary chain plays.
  - `200/200` random layered DAGs across even depths $d \in \{2, 4, 6, 8\}$ (`reach=91, unreach=109`, `0` mismatches against exact $\delta$ DP), verifying our explicit Prover strategy $g(x)$ exhaustively across `3,384` Adversary chain plays ($d \le 6$) and verifying our explicit Adversary strategy on all `91` reachable DAGs.
