# No Polynomial Kernel and $\mathsf{WK}[1]$-Hardness for `Multicut in DAGs` and `Skew Multicut`

## 1. Problem Statement and Main Results

In *"Fixed-parameter tractability of multicut in directed acyclic graphs"* (`arXiv:1202.5749v1` [cs.DS, cs.CC], Feb 2012; *ICALP 2012*, Part I, LNCS 7391, pp. 581–593, `doi:10.1007/978-3-642-31594-7_49`; *SIAM J. Discrete Math.* **29**(1):122–144, 2015, `doi:10.1137/120904202`), Stefan Kratsch, Marcin Pilipczuk, Michał Pilipczuk, and Magnus Wahlström proved that `Multicut in DAGs` parameterized by the cutset size $p$ plus the number of terminal pairs $r$ is fixed-parameter tractable in $O^*(2^{O(r^2 p + r 2^{O(p)})})$ time (`intro.tex`, Theorem 1.1, `\label{thm:main}`), while parameterization by $p$ alone is $\mathsf{W}[1]$-hard (Theorem 1.2, `\label{thm:lb-w1}`), and both `Skew Multicut` ($d = 2$ sources and $2$ sinks) and `Multicut in DAGs` ($r = 2$ pairs) are $\mathsf{NP}$-complete (Theorems 1.3–1.4, `\label{thm:lb-skew}`, `\label{thm:lb-np}`). In Section 5 (*Conclusions*, `conclusions.tex` L8–11), they posed the following open problem:

> *"We also note that, although an existence of a polynomial kernelization algorithm for most graph separation problems in directed graphs was recently refuted \cite{no-colours-ids}, the question of a polynomial kernel for \dagmulticut{} remains open."*

Here `\cite{no-colours-ids}` refers to Cygan, Kratsch, M. Pilipczuk, Mi. Pilipczuk, and Wahlström (`arXiv:1111.0570` / *ACM Trans. Comput. Theory* **6**(2), Article 6, 2014, `doi:10.1145/2594439`). Recall the exact problem definitions from `intro.tex` L29–31 and L49:

- **`Multicut in DAGs`** (parameterized by $p + r$): Given a directed acyclic graph (DAG) $G$, a set of terminal pairs $\mathcal{T} = \{(s_i, t_i) \mid 1 \le i \le r\}$ ($s_i, t_i \in V(G)$), and an integer $p \ge 0$, decide whether there exists a set $Z \subseteq V(G) \setminus \bigcup_{i=1}^r \{s_i, t_i\}$ of at most $p$ non-terminal vertices such that for every $1 \le i \le r$, $t_i$ is not reachable from $s_i$ in $G \setminus Z$.
- **`Skew Multicut` (in DAGs)** (parameterized by $p + d$, or by $p + |\mathcal{T}_{\mathrm{skew}}|$): The special case of `Multicut in DAGs` given by $d$ ordered sources $(s_1, \dots, s_d)$ and $d$ ordered sinks $(t_1, \dots, t_d)$ with forbidden terminal pairs $\mathcal{T}_{\mathrm{skew}} := \{(s_\alpha, t_\beta) \mid 1 \le \alpha \le \beta \le d\}$.

*(Attribution: Our acyclic depth gadget $R_d^{\mathrm{DAG}}$ in Section 3.1 unrolls the 4-cycle `Directed Feedback Vertex Set` selector of Tomohiro Koana and Soh Kumabe (`arXiv:2612.13108v1`, Dec 8, 2026) into a strictly acyclic DAG, and our multi-selector polynomial parameter transformation from `Set Cover` parameterized by universe size follows the framework of Madhumita Kundu, Daniel Lokshtanov, Fahad Panolan, M. S. Ramanujan, Saket Saurabh, and Meirav Zehavi (`arXiv:2612.15451v1`, Dec 9, 2026), replacing their cyclic Boolean constraint graph and feedback coverage arcs with a purely acyclic variable-pair / clause-chain construction that additionally satisfies the full upper-triangular `Skew Multicut` condition.)*

We settle the open question of Kratsch et al. completely in the negative, establishing both no polynomial compression (under $\mathsf{NP} \not\subseteq \mathsf{coNP}/\mathsf{poly}$) and $\mathsf{WK}[1]$-hardness (ruling out polynomial Turing kernels unless every problem in $\mathsf{WK}[1]$ admits one), simultaneously for `Multicut in DAGs` and `Skew Multicut` in both vertex- and arc-deletion variants:

- **Theorem 1 (Polynomial Parameter Transformation from `Set Cover(|U|)`).** *There is a polynomial-time algorithm that takes an instance $(U, \mathcal{F}, \ell)$ of `Set Cover` with universe size $n := |U|$ and produces a simple DAG $G$, an integer $p \le 5 n^2$, and $d \le 6 n^2 + 2 n + 1$ pairwise vertex-disjoint terminal pairs $((s_1, t_1), \dots, (s_d, t_d))$ (with every source of in-degree $0$, every sink of out-degree $0$, and no direct terminal-to-terminal arcs), together with an explicit topological order of $G$ and an explicit packing of $p$ pairwise vertex-disjoint terminal paths, such that the following three statements are equivalent:*
  1. *$(U, \mathcal{F}, \ell)$ is a **YES** instance of `Set Cover` (at most $\ell$ sets in $\mathcal{F}$ cover $U$);*
  2. *$(G, (s_\alpha)_{\alpha=1}^d, (t_\alpha)_{\alpha=1}^d, p)$ is a **YES** instance of `Skew Multicut` (with $\mathcal{T}_{\mathrm{skew}} = \{(s_\alpha, t_\beta) : 1 \le \alpha \le \beta \le d\}$);*
  3. *$(G, \mathcal{T}_{\mathrm{diag}}, p)$ is a **YES** instance of `Multicut in DAGs` (with $\mathcal{T}_{\mathrm{diag}} = \{(s_\alpha, t_\alpha) : 1 \le \alpha \le d\}$, so $r = d$).*

- **Corollary 1 (No Polynomial Kernel / Compression and $\mathsf{WK}[1]$-Hardness).** *Parameterized by $p + r$, `Multicut in DAGs` — and parameterized by $p + d$ (or even $p + |\mathcal{T}_{\mathrm{skew}}|$), `Skew Multicut` in DAGs — satisfy:*
  1. *Neither admits a **polynomial compression** (and in particular, neither admits a **polynomial kernel**) unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$.*
  2. *Both are **$\mathsf{WK}[1]$-hard**; consequently, neither admits a **polynomial Turing kernel** unless every problem in $\mathsf{WK}[1]$ admits a polynomial Turing kernel.*
  *All lower bounds persist when all terminal pairs are pairwise vertex-disjoint, every source has in-degree $0$ and every sink has out-degree $0$, and the input is supplied with an explicit packing of $p$ pairwise vertex-disjoint terminal paths.*

- **Corollary 2 (Simple-DAG Arc-Deletion Variant).** *Theorem 1 and Corollary 1 hold verbatim for the **arc-deletion** variants of `Multicut in DAGs` (parameterized by $p + r$) and `Skew Multicut` in DAGs (parameterized by $p + d$ or $p + |\mathcal{T}_{\mathrm{skew}}|$), even on simple DAGs without parallel arcs, with identical $p$ and $d$ and an explicit packing of $p$ pairwise arc-disjoint terminal paths.*

*(Scope note: Our construction is non-planar and uses $d = O(n^2)$ terminal pairs, so the kernelization status of `Skew Multicut` restricted to planar DAGs — e.g., Dagstuhl Report 24411 §4.8, `doi:10.4230/DagRep.14.10.1` — and of `Multicut in DAGs` with constant $r \ge 2$ remain separate open directions.)*

---

## 2. Preliminaries on Polynomial Compressions and $\mathsf{WK}[1]$-Hardness

Recall the standard kernelization lower-bound definitions (Dom, Lokshtanov, and Saurabh, *ACM Trans. Algorithms* **11**(2), Article 13, 2014, `doi:10.1145/2650261`; Hermelin, Kratsch, Sołtys, Wahlström, and Wu, *Algorithmica* **71**(3):702–730, 2015, `doi:10.1007/s00453-014-9910-8`; Fomin, Lokshtanov, Saurabh, and Zehavi, *Kernelization: Theory of Parameterized Preprocessing*, Cambridge University Press, 2019, `doi:10.1017/9781107415157`):

- A **polynomial parameter transformation (PPT)** from a parameterized problem $\Pi_1 \subseteq \Sigma^* \times \mathbb{N}$ to $\Pi_2 \subseteq \Sigma^* \times \mathbb{N}$ is a polynomial-time algorithm mapping any $(x, k)$ to an equivalent $(x', k')$ (i.e., $(x, k) \in \Pi_1 \iff (x', k') \in \Pi_2$) such that $k' \le (k + 1)^{O(1)}$.
- A **polynomial compression** of a parameterized problem $\Pi$ into a fixed language $L \subseteq \Sigma^*$ is a polynomial-time algorithm mapping $(x, k)$ to a string $y$ with $|y| \le (k + 1)^{O(1)}$ such that $(x, k) \in \Pi \iff y \in L$. A **polynomial kernel** is the special case where $L = \Pi$.
- A **polynomial Turing kernel** for $\Pi$ is a polynomial-time oracle algorithm deciding $(x, k) \in \Pi$ with oracle access to a fixed parameterized problem where every query has encoding size at most $(k + 1)^{O(1)}$.
- In **`Set Cover`** parameterized by universe size $n := |U|$, we are given a finite universe $U$, a family $\mathcal{F} \subseteq 2^U$, and a non-negative integer $\ell$, and ask whether at most $\ell$ members of $\mathcal{F}$ cover $U$.
  - **Fact 1** (Dom–Lokshtanov–Saurabh 2014; Fomin–Lokshtanov–Saurabh–Zehavi 2019, Theorem 19.7): `Set Cover` parameterized by $n = |U|$ admits **no polynomial compression** unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$.
  - **Fact 2** (Hermelin–Kratsch–Sołtys–Wahlström–Wu 2015): `Set Cover` parameterized by $n = |U|$ is **$\mathsf{WK}[1]$-complete** under polynomial parameter transformations.

**Proof of Corollary 1 from Theorem 1.** Theorem 1 yields a PPT from `Set Cover` parameterized by $n = |U|$ to `Multicut in DAGs` with parameter $p + r \le 11 n^2 + 2 n + 1$, to `Skew Multicut` with parameter $p + d \le 11 n^2 + 2 n + 1$, and also to `Skew Multicut` with parameter $p + |\mathcal{T}_{\mathrm{skew}}| = p + d(d+1)/2 = O(n^4)$. Composing this PPT with any polynomial compression of the target problem yields a polynomial compression of `Set Cover(|U|)`, contradicting $\mathsf{NP} \not\subseteq \mathsf{coNP}/\mathsf{poly}$ by Fact 1. By Fact 2, every problem $A \in \mathsf{WK}[1]$ admits a PPT to `Set Cover(|U|)` and hence by composition a PPT to the target problem, establishing $\mathsf{WK}[1]$-hardness; composing with a polynomial Turing kernel for the target problem then yields a polynomial Turing kernel for $A$ (preserving polynomial runtime and bounding all oracle queries by $(k_A + 1)^{O(1)}$). $\square$

---

## 3. Proof of Theorem 1

### 3.1. The Acyclic DAG Selector $H_h$

Fix an integer $h \ge 0$, and let $T$ be a complete ordered binary tree of height $h$ with root $r$ (at depth $0$) and leaves $w_1, \dots, w_{2^h}$ (at depth $h$, ordered left to right). For each depth $0 \le d \le h$, let $p_{d, 1}, \dots, p_{d, 2^d}$ denote the vertices of $T$ at depth $d$ from left to right (so $p_{0, 1} = r$ and $p_{h, i} = w_i$). When $d < h$, the left and right children of $p_{d, i}$ are $c_{d, i}^0 := p_{d+1, 2i-1}$ and $c_{d, i}^1 := p_{d+1, 2i}$.

We construct the **acyclic DAG selector** $H_h$ as follows. If $h = 0$, then $H_0$ consists solely of the single non-terminal vertex $r = w_1$, with no arcs and no terminal pairs. For $h \ge 1$, the vertex set of $H_h$ is the disjoint union of $V(T)$ (all non-terminals) and $h$ pairwise vertex-disjoint depth gadgets $R_0^{\mathrm{DAG}}, \dots, R_{h-1}^{\mathrm{DAG}}$. For each depth $0 \le d < h$, write $M := 2^d$ (omitting the depth subscript $d$ on internal vertex names when clear from context):

- **Vertices of $R_d^{\mathrm{DAG}}$:**
  - $5M + 3$ non-terminal vertices:
    $$\{a_0, a_1, \dots, a_M\} \;\cup\; \{u_i^0, v_i^0, u_i^1, v_i^1 : 1 \le i \le M\} \;\cup\; \{z^0, z^1\}.$$
  - $10$ terminal vertices forming $5$ pairwise vertex-disjoint terminal pairs:
    $$(s_{d, 0}, t_{d, 0}),\quad (s_{d, 1}, t_{d, 1}),\quad (s_{d, a}', t_{d, z}'),\quad (s_{d, a}, t_{d, a}),\quad (s_{d, z}, t_{d, z}).$$
- **Internal arcs of $R_d^{\mathrm{DAG}}$:**
  1. Four pairwise vertex-disjoint directed **forced terminal paths**:
     $$\begin{aligned}
     P_{d, a} &:\; s_{d, a} \to a_0 \to a_1 \to \dots \to a_M \to t_{d, a}, \\
     P_{d, 0} &:\; s_{d, 0} \to u_1^0 \to v_1^0 \to u_2^0 \to v_2^0 \to \dots \to u_M^0 \to v_M^0 \to t_{d, 0}, \\
     P_{d, 1} &:\; s_{d, 1} \to u_1^1 \to v_1^1 \to u_2^1 \to v_2^1 \to \dots \to u_M^1 \to v_M^1 \to t_{d, 1}, \\
     P_{d, z} &:\; s_{d, z} \to z^0 \to z^1 \to t_{d, z}.
     \end{aligned}$$
  2. Coupling source arc $s_{d, a}' \to a_0$, strictly forward **cross-arcs** $a_{i-1} \to v_i^0$ and $a_{i-1} \to v_i^1$ for every $1 \le i \le M$, and sink arcs $v_M^0 \to z^0 \to t_{d, z}'$ and $v_M^1 \to z^1 \to t_{d, z}'$.
- **Tree attachment arcs at depth $d$:** For each $1 \le i \le M$, add the seven arcs
  $$p_{d, i} \to a_i,\quad p_{d, i} \to u_i^0,\quad p_{d, i} \to u_i^1,\quad a_i \to c_{d, i}^0,\quad u_i^0 \to c_{d, i}^0,\quad a_i \to c_{d, i}^1,\quad u_i^1 \to c_{d, i}^1.$$

Note that $|V(H_h)| = (2^{h+1} - 1) + \sum_{d=0}^{h-1}(5 \cdot 2^d + 13) = 7 \cdot 2^h + 13 h - 6$ and $|A(H_h)| = \sum_{d=0}^{h-1}(14 \cdot 2^d + 12) = 14 \cdot 2^h + 12 h - 14$.

**Lemma 1 (Acyclic Selector Properties).** *For every integer $h \ge 0$, the digraph $H_h$ satisfies:*
1. *(Acyclicity and hygiene)* $H_h$ is a simple DAG admitting an explicit topological order $\prec_{H_h}$; its $5h$ terminal pairs are pairwise vertex-disjoint, every source has in-degree $0$, every sink has out-degree $0$, and there are no direct arcs between terminals.
2. *(Packing lower bound)* The $4h$ paths $\{P_{d, a}, P_{d, 0}, P_{d, 1}, P_{d, z} : 0 \le d < h\}$ are pairwise vertex-disjoint terminal paths disjoint from $V(T)$. Consequently, every diagonal multicut $X$ of $H_h$ has $|X| \ge 4h$, and if $|X| = 4h$ then $X \cap V(T) = \emptyset$ and $X$ contains exactly one non-terminal vertex from each of these $4h$ paths.
3. *(Reachability guarantee)* For every diagonal multicut $X$ of $H_h$ with $|X| = 4h$:
   - **(Observation 1)** For every $0 \le d < h$ and $1 \le i \le 2^d$, $X$ does not contain all three of $a_i, u_i^0, u_i^1$ in $R_d^{\mathrm{DAG}}$.
   - At least one leaf $w \in \{w_1, \dots, w_{2^h}\}$ is reachable from $r$ in $H_h \setminus X$.
4. *(Unique leaf selection and per-depth reachability)* For every leaf $w \in \{w_1, \dots, w_{2^h}\}$, define $X_w$ of size $4h$ by taking, for each depth $0 \le d < h$ where the root-to-$w$ path in $T$ traverses edge $p_{d, i_d} \to c_{d, i_d}^{b_d}$ ($b_d \in \{0, 1\}$), the four vertices
   $$X_w \cap R_d^{\mathrm{DAG}} \;:=\; \{a_{i_d},\; v_{i_d}^{b_d},\; u_{i_d}^{1 - b_d},\; z^{1 - b_d}\}.$$
   Then:
   - **(a)** In $H_h \setminus X_w$, the **only** vertices reachable from $r$ are $\{p_{d, i_d}, u_{i_d}^{b_d} : 0 \le d < h\} \cup \{w\}$; in particular, $w$ is the **unique** leaf reachable from $r$ and no sink of $H_h$ is reachable from $r$.
   - **(b)** Within the induced subgraph $R_d^{\mathrm{DAG}} \setminus X_w$ at each depth $0 \le d < h$:
     - $s_{d, 0}$ and $s_{d, 1}$ reach **no** sink of $R_d^{\mathrm{DAG}}$;
     - $s_{d, a}'$ and $s_{d, a}$ reach **only** the sink $t_{d, 1 - b_d}$ among sinks of $R_d^{\mathrm{DAG}}$;
     - $s_{d, z}$ reaches **only** a subset of $\{t_{d, z}'\}$ (specifically $\{t_{d, z}'\}$ if $b_d = 0$, and $\emptyset$ if $b_d = 1$) among sinks of $R_d^{\mathrm{DAG}}$.

*Proof.*
**(1)** For $h = 0$, the claim is vacuous. For $h \ge 1$, order $V(H_h)$ by increasing depth $d = 0, 1, \dots, h-1$, placing $\{p_{d, 1}, \dots, p_{d, 2^d}\}$ before $R_d^{\mathrm{DAG}}$ and placing the leaves $\{w_1, \dots, w_{2^h}\}$ last; within each $R_d^{\mathrm{DAG}}$ ($M = 2^d$), order
$$\{s_{d, a}, s_{d, a}', s_{d, 0}, s_{d, 1}, s_{d, z}\} \;\prec\; a_0 \;\prec\; \underbrace{u_1^0, u_1^1 \prec v_1^0, v_1^1 \prec a_1}_{\text{block } 1} \;\prec\; \dots \;\prec\; \underbrace{u_M^0, u_M^1 \prec v_M^0, v_M^1 \prec a_M}_{\text{block } M} \;\prec\; z^0 \;\prec\; z^1 \;\prec\; \{t_{d, a}, t_{d, 0}, t_{d, 1}, t_{d, z}, t_{d, z}'\}.$$
Every arc of $P_{d, a}, P_{d, 0}, P_{d, 1}, P_{d, z}$ advances strictly in this order; each cross-arc $a_{i-1} \to v_i^b$ goes from $a_0$ (if $i = 1$) or the end of block $i - 1$ (if $i \ge 2$) into block $i$; $v_M^b \to z^b \to t_{d, z}'$ advances strictly; and tree attachment arcs go strictly from depth $d$ into $R_d^{\mathrm{DAG}}$ and from $R_d^{\mathrm{DAG}}$ into depth $d + 1$. Terminal disjointness and degree hygiene hold directly by construction.

**(2)** The $4h$ paths $P_{d, a}, P_{d, 0}, P_{d, 1}, P_{d, z}$ ($0 \le d < h$) lie in pairwise disjoint vertex sets, each disjoint from $V(T)$, and connect distinct terminal pairs in $\mathcal{T}_{\mathrm{diag}}$. Any diagonal multicut must contain at least one non-terminal vertex from each path.

**(3)** For $h = 0$, $r = w_1$ reaches itself. For $h \ge 1$, suppose for contradiction that $X$ ($|X| = 4h$) contains all three of $a_i, u_i^0, u_i^1$ in $R_d^{\mathrm{DAG}}$ for some $0 \le d < h$ and $1 \le i \le 2^d$. By (2), $a_i, u_i^0, u_i^1$ are the *only* vertices of $X$ on $P_{d, a}, P_{d, 0}, P_{d, 1}$ respectively, and $X$ contains exactly one of $\{z^0, z^1\}$. Choose $b \in \{0, 1\}$ with $z^b \notin X$. Then the directed path
$$s_{d, a}' \to a_0 \to a_1 \to \dots \to a_{i-1} \to v_i^b \to u_{i+1}^b \to v_{i+1}^b \to \dots \to u_{2^d}^b \to v_{2^d}^b \to z^b \to t_{d, z}'$$
completely avoids $X$ (using indices $< i$ on $P_{d, a}$, indices $\ge i$ after $u_i^b$ on $P_{d, b}$, and $z^b$), contradicting that $X$ separates $(s_{d, a}', t_{d, z}')$. This proves Observation 1. Since $X \cap V(T) = \emptyset$, every internal tree vertex $p_{d, i}$ reaches at least one of its out-neighbors $a_i, u_i^0, u_i^1$ in $H_h \setminus X$, each of which has an arc to a child of $p_{d, i}$ at depth $d + 1$. Starting at $r$ and advancing one depth at a time reaches a leaf $w_i$ in $H_h \setminus X$.

**(4)** Fix a leaf $w$ with root-to-$w$ path $p_{0, i_0}, p_{1, i_1}, \dots, p_{h, i_h} = w$ and branch bits $b_d \in \{0, 1\}$. Clearly $|X_w| = 4h$ and $X_w$ avoids $V(T)$ and all terminals.
- For **(a)**: At each depth $0 \le d < h$, $p_{d, i_d}$ has out-neighbors $\{a_{i_d}, u_{i_d}^{b_d}, u_{i_d}^{1 - b_d}\}$, of which $a_{i_d}, u_{i_d}^{1 - b_d} \in X_w$, leaving $u_{i_d}^{b_d}$ as its unique surviving out-neighbor. Next, $u_{i_d}^{b_d}$ has out-neighbors $\{v_{i_d}^{b_d}, c_{d, i_d}^{b_d}\}$, of which $v_{i_d}^{b_d} \in X_w$, leaving $c_{d, i_d}^{b_d} = p_{d+1, i_{d+1}}$ as its unique surviving out-neighbor. Since $w$ has out-degree $0$ in $H_h$, induction on $d$ proves **(a)**.
- For **(b)**: Fix depth $0 \le d < h$ and write $i := i_d, b := b_d$, so $X_w \cap R_d^{\mathrm{DAG}} = \{a_i, v_i^b, u_i^{1-b}, z^{1-b}\}$. Inside $R_d^{\mathrm{DAG}} \setminus X_w$:
  - From $s_{d, b}$, the path $P_{d, b}$ has no internal cross-arcs leaving it before $v_M^b$ and is cut at $v_i^b \in X_w$; hence $s_{d, b}$ reaches only $\{u_1^b, v_1^b, \dots, u_i^b\}$ and **no** sink of $R_d^{\mathrm{DAG}}$.
  - From $s_{d, 1 - b}$, $P_{d, 1 - b}$ has no internal cross-arcs leaving it before $v_M^{1-b}$ and is cut at $u_i^{1-b} \in X_w$; hence $s_{d, 1 - b}$ reaches only $\{u_1^{1-b}, v_1^{1-b}, \dots, v_{i-1}^{1-b}\}$ and **no** sink of $R_d^{\mathrm{DAG}}$.
  - From $s_{d, a}$ or $s_{d, a}'$, the surviving prefix of $P_{d, a}$ is $\{a_0, \dots, a_{i-1}\}$ (cut at $a_i \in X_w$, so $t_{d, a}$ is unreachable). Any cross-arc $a_{j-1} \to v_j^b$ ($1 \le j \le i$) hits $v_i^b \in X_w$ (either immediately if $j = i$, or along $P_{d, b}$ if $j < i$), reaching no sink of $R_d^{\mathrm{DAG}}$. Any cross-arc $a_{j-1} \to v_j^{1-b}$ with $j < i$ hits $u_i^{1-b} \in X_w$, while $a_{i-1} \to v_i^{1-b}$ traverses $v_i^{1-b} \to u_{i+1}^{1-b} \to \dots \to v_M^{1-b}$, which reaches $t_{d, 1 - b}$ and is blocked from $z^{1-b} \in X_w$ (hence reaches neither $t_{d, z}'$ nor $t_{d, z}$). Thus $s_{d, a}$ and $s_{d, a}'$ reach **only** $t_{d, 1 - b}$ among sinks of $R_d^{\mathrm{DAG}}$.
  - From $s_{d, z}$: if $b = 1$, then $z^0 = z^{1-b} \in X_w$, so $s_{d, z}$ reaches no sink; if $b = 0$, then $z^1 = z^{1-b} \in X_w$, so $s_{d, z}$ reaches only $z^0$ and $t_{d, z}'$ (and not $t_{d, z}$). $\square$

---

### 3.2. Full `Set Cover` Reduction, Topological Order, and Skew Ordering

Given an instance $(U, \mathcal{F}, \ell)$ of `Set Cover` with $n := |U|$:

**Boundary cases (decided in polynomial time):**
- If $U = \emptyset$, $(U, \mathcal{F}, \ell)$ is a YES instance; output the 2-vertex DAG $V = \{s_1, t_1\}$, $A = \emptyset$, $d = 1$, $p = 0$.
- If $U \neq \emptyset$ and ($\ell = 0$ or $\mathcal{F} = \emptyset$), $(U, \mathcal{F}, \ell)$ is a NO instance; output the 3-vertex DAG $V = \{s_1, v, t_1\}$, $A = \{(s_1, v), (v, t_1)\}$, $d = 1$, $p = 0$.
- If $U \neq \emptyset$, $\mathcal{F} \neq \emptyset$, and $\ell > n$, check in polynomial time whether $\bigcup_{S \in \mathcal{F}} S = U$ (since picking one covering set per element gives a cover of size $\le n < \ell$, the instance is YES iff $\bigcup_{S \in \mathcal{F}} S = U$); output the trivial YES or trivial NO DAG above ($d = 1, p = 0$).

In all three boundary cases, $p = 0 \le 5 n^2$, $d = 1 \le 6 n^2 + 2 n + 1$, and all structural and equivalence properties of Theorem 1 hold trivially.

**Main case ($n \ge 1$, $\mathcal{F} \neq \emptyset$, $1 \le \ell \le n$):**
1. Deduplicate $\mathcal{F}$ in polynomial time so that $1 \le |\mathcal{F}| \le 2^n$. Set $h := \lceil \log_2 |\mathcal{F}| \rceil \in \{0, 1, \dots, n\}$ (so $2^h \le 2 |\mathcal{F}|$), and list the members of $\mathcal{F}$ as $S_1, \dots, S_{2^h}$, repeating $S_1$ if $|\mathcal{F}| < 2^h$. Write $U = \{e_1, \dots, e_n\}$.
2. **$\ell$ Selectors:** For each $t \in \{1, \dots, \ell\}$, create a vertex-disjoint copy $H_t$ of the acyclic DAG selector $H_h$ from Section 3.1, with root $r_t$ and leaves $w_1^t, \dots, w_{2^h}^t$.
3. **Acyclic Coverage & Variable-Clause Layer:**
   - For each $t \in \{1, \dots, \ell\}$, add a private coverage terminal pair $(s_t^{\mathrm{cov}}, t_t^{\mathrm{cov}})$ and the arc $s_t^{\mathrm{cov}} \to r_t$.
   - For each $e \in U$ and $t \in \{1, \dots, \ell\}$, add two non-terminal vertices $q_{e, t}, \bar{q}_{e, t}$, a private variable terminal pair $(s_{e, t}^{\mathrm{var}}, t_{e, t}^{\mathrm{var}})$, the forced variable path
     $$P_{e, t}^{\mathrm{var}} :\; s_{e, t}^{\mathrm{var}} \to q_{e, t} \to \bar{q}_{e, t} \to t_{e, t}^{\mathrm{var}},$$
     the arc $q_{e, t} \to t_t^{\mathrm{cov}}$, and for every leaf index $i \in \{1, \dots, 2^h\}$ such that **$e \notin S_i$**, the coverage-check arc $w_i^t \to q_{e, t}$.
   - For each $e \in U$, add a private clause terminal pair $(s_e^{\mathrm{cl}}, t_e^{\mathrm{cl}})$ and the directed clause chain
     $$s_e^{\mathrm{cl}} \to \bar{q}_{e, 1} \to \bar{q}_{e, 2} \to \dots \to \bar{q}_{e, \ell} \to t_e^{\mathrm{cl}}.$$
4. **Budget and Skew Ordering of Terminal Pairs:** Set
   $$p \;:=\; 4 h \ell + n \ell, \qquad d \;:=\; 5 h \ell + n \ell + n + \ell.$$
   Order the $d$ pairwise vertex-disjoint terminal pairs $((s_1, t_1), \dots, (s_d, t_d))$ into four consecutive blocks (ordered arbitrarily within each listed sub-block):
   - **Block 1 (lowest indices):** $(s_t^{\mathrm{cov}}, t_t^{\mathrm{cov}})$ for all $t \in \{1, \dots, \ell\}$.
   - **Block 2:** $(s_{e, t}^{\mathrm{var}}, t_{e, t}^{\mathrm{var}})$ for all $e \in U, t \in \{1, \dots, \ell\}$.
   - **Block 3:** $(s_e^{\mathrm{cl}}, t_e^{\mathrm{cl}})$ for all $e \in U$.
   - **Block 4 (strictly decreasing depth $d' = h - 1, h - 2, \dots, 0$):** for each $d'$ from $h - 1$ down to $0$, append in order:
     - **Block 4a($d'$):** $(s_{t, d', 0}, t_{t, d', 0})$ and $(s_{t, d', 1}, t_{t, d', 1})$ for all $t \in \{1, \dots, \ell\}$;
     - **Block 4b($d'$):** $(s_{t, d', a}', t_{t, d', z}')$ and $(s_{t, d', a}, t_{t, d', a})$ for all $t \in \{1, \dots, \ell\}$;
     - **Block 4c($d'$):** $(s_{t, d', z}, t_{t, d', z})$ for all $t \in \{1, \dots, \ell\}$.

**Parameter Bounds, Runtime, Acyclicity, Hygiene, and Packing:**
- Since $0 \le h \le n$ and $1 \le \ell \le n$:
  $$p = 4 h \ell + n \ell \le 5 n^2, \qquad d = 5 h \ell + n \ell + n + \ell \le 6 n^2 + 2 n, \qquad p + d \le 11 n^2 + 2 n.$$
- Exact vertex count: $|V(G)| = \ell(7 \cdot 2^h + 13 h + 4 n - 4) + 2 n = O(n |\mathcal{F}|)$, and $|A(G)| \le \ell((n + 14) 2^h + 12 h + 5 n - 13) + n = O(n^2 |\mathcal{F}|)$, so $G$ and its orderings are constructed in polynomial time.
- **Explicit global topological order of $G$:**
  $$\{s_t^{\mathrm{cov}}\} \;\prec\; H_1 \prec \dots \prec H_\ell \;\prec\; \{s_{e, t}^{\mathrm{var}}\} \;\prec\; \{q_{e, t}\} \;\prec\; \{t_t^{\mathrm{cov}}, s_e^{\mathrm{cl}}\} \;\prec\; (\bar{q}_{e, 1} \prec \dots \prec \bar{q}_{e, \ell})_{e \in U} \;\prec\; \{t_{e, t}^{\mathrm{var}}, t_e^{\mathrm{cl}}\},$$
  where each $H_t$ uses its internal topological order $\prec_{H_t}$ from Lemma 1(1). Every arc points strictly forward, so $G$ is a simple DAG.
- **Terminal hygiene:** All $2d$ terminals are pairwise distinct, every source has in-degree $0$, every sink has out-degree $0$, and there are no direct arcs between terminals.
- **Explicit $p$-path packing:** The $4 h \ell$ forced paths inside $H_1, \dots, H_\ell$ together with the $n \ell$ paths $\{P_{e, t}^{\mathrm{var}} : e \in U, t \in [\ell]\}$ form an explicit packing of $p$ pairwise vertex-disjoint terminal paths, all disjoint from $\bigcup_{t=1}^\ell V(T_t)$.

---

### 3.3. Equivalence Proof (Sandwich: $(1) \implies (2) \implies (3) \implies (1)$)

The implication **$(2) \implies (3)$** is immediate since $\mathcal{T}_{\mathrm{diag}} \subseteq \mathcal{T}_{\mathrm{skew}}$.

**Proof of $(1) \implies (2)$ (Set Cover YES $\implies$ `Skew Multicut` YES):**
Suppose $(U, \mathcal{F}, \ell)$ admits a cover of size at most $\ell$. Because $U \neq \emptyset$, the cover is nonempty; repeating one of its sets if necessary yields a sequence of $\ell$ indices $i_1, \dots, i_\ell \in \{1, \dots, 2^h\}$ such that $\bigcup_{t=1}^\ell S_{i_t} = U$. For each $t \in \{1, \dots, \ell\}$, let $X_t := X_{w_{i_t}^t}$ be the size-$4h$ selector cut of $H_t$ from Lemma 1(4). Define
$$Z \;:=\; \bigcup_{t=1}^\ell X_t \;\cup\; \bigl\{\bar{q}_{e, t} : e \in S_{i_t}\bigr\} \;\cup\; \bigl\{q_{e, t} : e \notin S_{i_t}\bigr\}.$$
Then $Z$ consists solely of non-terminals and $|Z| = 4 h \ell + n \ell = p$.

We verify that for every pair of indices $1 \le \alpha \le \beta \le d$, no path from $s_\alpha$ to $t_\beta$ survives in $G \setminus Z$:

1. **Key Structural Observation (Decoupling of $\bar{q}$-chains):** For every $(e, t)$, exactly one of $q_{e, t}, \bar{q}_{e, t}$ belongs to $Z$, so **no** arc $q_{e, t} \to \bar{q}_{e, t}$ survives in $G \setminus Z$. Consequently:
   - Every surviving $q_{e, t} \notin Z$ has only one surviving outgoing arc, namely $q_{e, t} \to t_t^{\mathrm{cov}}$, so $q_{e, t}$ reaches **only** $t_t^{\mathrm{cov}}$ (in Block 1) in $G \setminus Z$.
   - No path from any selector $H_t$ or any $s_{e, t}^{\mathrm{var}}$ can ever enter any $\bar{q}_{e', t'}$ or reach any sink in Blocks 2–4.
2. **Block 1 (`cov`, source $s_t^{\mathrm{cov}}$):** By Lemma 1(4)(a), in $H_t \setminus X_t$ the only leaf reachable from $r_t$ is $w_{i_t}^t$ and no sink of $H_t$ is reachable from $r_t$. Every outgoing arc of $w_{i_t}^t$ in $G$ goes to some $q_{e, t}$ with $e \notin S_{i_t}$, all of which belong to $Z$. Thus $s_t^{\mathrm{cov}}$ reaches **zero** sinks in $G \setminus Z$.
3. **Block 2 (`var`, source $s_{e, t}^{\mathrm{var}}$):** Its unique out-neighbor is $q_{e, t}$. By (1), $s_{e, t}^{\mathrm{var}}$ reaches at most $\{t_t^{\mathrm{cov}}\}$ (Block 1, strictly before Block 2). Hence $s_{e, t}^{\mathrm{var}}$ reaches no sink in Blocks 2–4.
4. **Block 3 (`cl`, source $s_e^{\mathrm{cl}}$):** Since $\bigcup_{t=1}^\ell S_{i_t} = U$, there is a smallest index $t^*(e) \in \{1, \dots, \ell\}$ such that $e \in S_{i_{t^*(e)}}$, and thus $\bar{q}_{e, t^*(e)} \in Z$. Starting from $s_e^{\mathrm{cl}}$, the surviving vertices of the clause chain are $\bar{q}_{e, 1}, \dots, \bar{q}_{e, t^*(e) - 1}$, whose only reachable sinks are $\{t_{e, t}^{\mathrm{var}} : 1 \le t < t^*(e)\}$ (all in Block 2, strictly before Block 3). Hence $s_e^{\mathrm{cl}}$ reaches no sink in Blocks 3–4 (in particular, not $t_e^{\mathrm{cl}}$).
5. **Block 4 (selector depth $d' \in \{0, \dots, h-1\}$, selector $t \in \{1, \dots, \ell\}$):** Consider any source $s_\alpha$ in $R_{t, d'}^{\mathrm{DAG}}$. Any path from $s_\alpha$ in $G \setminus Z$ that *leaves* $R_{t, d'}^{\mathrm{DAG}}$ enters a tree vertex of $T_t$ at depth $d' + 1$; from there it can only reach vertices at strictly greater depths $d'' > d'$ of $H_t$ (all whose sinks lie in Block 4($d''$), strictly *before* Block 4($d'$) because Block 4 orders depths from $h - 1$ down to $0$) or vertices $q_{e, t} \notin Z$ (which by (1) reach only $t_t^{\mathrm{cov}}$ in Block 1, strictly before Block 4). It can never re-enter $R_{t, d'}^{\mathrm{DAG}}$, never enter any smaller depth $d'' < d'$, never enter another selector $H_{t'}$ ($t' \neq t$), and never reach any sink in Blocks 2–3. Therefore, it suffices to check sinks reachable *within* $R_{t, d'}^{\mathrm{DAG}} \setminus X_t$:
   - If $s_\alpha \in \{s_{t, d', 0}, s_{t, d', 1}\}$ (Block 4a($d'$)): by Lemma 1(4)(b), $s_\alpha$ reaches **no** sink of $R_{t, d'}^{\mathrm{DAG}}$.
   - If $s_\alpha \in \{s_{t, d', a}', s_{t, d', a}\}$ (Block 4b($d'$)): by Lemma 1(4)(b), $s_\alpha$ reaches **only** $t_{t, d', 1 - b_{d'}}$ in $R_{t, d'}^{\mathrm{DAG}}$, which lies in Block 4a($d'$) (strictly before Block 4b($d'$)).
   - If $s_\alpha = s_{t, d', z}$ (Block 4c($d'$)): by Lemma 1(4)(b), $s_\alpha$ reaches at most $\{t_{t, d', z}'\}$ in $R_{t, d'}^{\mathrm{DAG}}$, which lies in Block 4b($d'$) (strictly before Block 4c($d'$)).

In every case, $s_\alpha$ reaches no sink $t_\beta$ with $\beta \ge \alpha$. Hence $Z$ is a valid `Skew Multicut` solution of size $p$.

**Proof of $(3) \implies (1)$ (`Multicut in DAGs` YES $\implies$ `Set Cover` YES):**
Let $Z$ be a non-terminal vertex set of size $|Z| \le p$ separating every diagonal pair $(s_\alpha, t_\alpha) \in \mathcal{T}_{\mathrm{diag}}$ in $G$. Because $G$ contains the explicit packing of $p = 4 h \ell + n \ell$ pairwise vertex-disjoint terminal paths (the $4h$ forced paths in each $H_t$ and the $n \ell$ variable paths $P_{e, t}^{\mathrm{var}}$), we must have $|Z| = p$, with:
- $|Z \cap V(H_t)| = 4 h$ for every $t \in \{1, \dots, \ell\}$,
- $|Z \cap \{q_{e, t}, \bar{q}_{e, t}\}| = 1$ for every $e \in U$ and $t \in \{1, \dots, \ell\}$, and
- $Z \cap V(T_t) = \emptyset$ for every $t \in \{1, \dots, \ell\}$.

For each $t \in \{1, \dots, \ell\}$, $Z \cap V(H_t)$ is a diagonal multicut of $H_t$ of size $4h$; by Lemma 1(3), at least one leaf $w_{i_t}^t$ is reachable from $r_t$ in $H_t \setminus Z$. We claim that $\{S_{i_1}, \dots, S_{i_\ell}\}$ covers $U$. Fix any $e \in U$. Since $Z$ separates $(s_e^{\mathrm{cl}}, t_e^{\mathrm{cl}})$, the directed clause chain $s_e^{\mathrm{cl}} \to \bar{q}_{e, 1} \to \dots \to \bar{q}_{e, \ell} \to t_e^{\mathrm{cl}}$ must intersect $Z$, so $\bar{q}_{e, t} \in Z$ for some $t \in \{1, \dots, \ell\}$. Since $|Z \cap \{q_{e, t}, \bar{q}_{e, t}\}| = 1$, it follows that $q_{e, t} \notin Z$. If $e \notin S_{i_t}$, then the arc $w_{i_t}^t \to q_{e, t}$ would exist in $G$, yielding a surviving path
$$s_t^{\mathrm{cov}} \to r_t \leadsto_{H_t \setminus Z} w_{i_t}^t \to q_{e, t} \to t_t^{\mathrm{cov}}$$
in $G \setminus Z$, contradicting that $Z$ separates $(s_t^{\mathrm{cov}}, t_t^{\mathrm{cov}})$. Therefore $e \in S_{i_t}$. Since $e \in U$ was arbitrary, $\{S_{i_1}, \dots, S_{i_\ell}\}$ is a set cover of $U$ of size at most $\ell$. This completes the proof of Theorem 1. $\square$

---

## 4. Proof of Corollary 2 (Simple-DAG Arc-Deletion Variant)

Let $(G, (s_\alpha)_{\alpha=1}^d, (t_\alpha)_{\alpha=1}^d, p)$ be the instance produced by Theorem 1 (with terminal set $T := \{s_1, \dots, s_d, t_1, \dots, t_d\}$). Construct a simple DAG $G_{\mathrm{arc}}$ as follows:
- Keep every terminal $x \in T$ as a single vertex.
- Replace each non-terminal vertex $v \in V(G) \setminus T$ by two vertices $v^-, v^+$ and one directed **splitting arc** $(v^-, v^+)$.
- For each original arc $(x, y) \in A(G)$, set $x_{\mathrm{out}} := x$ if $x \in T$ else $x^+$, and $y_{\mathrm{in}} := y$ if $y \in T$ else $y^-$; introduce $p + 1$ fresh vertices $m_1^{xy}, \dots, m_{p+1}^{xy}$ and $p + 1$ length-2 paths $x_{\mathrm{out}} \to m_j^{xy} \to y_{\mathrm{in}}$ ($1 \le j \le p + 1$).

Then $G_{\mathrm{arc}}$ has no parallel arcs, has size $O((|V(G)| + |A(G)|)(p + 1)) = \mathrm{poly}(|U| + |\mathcal{F}|)$, and inherits an explicit topological order directly from $G$ (replacing each non-terminal $v$ by $v^- \prec v^+$ and placing every $m_j^{xy}$ immediately after $x_{\mathrm{out}}$). Every source $s_\alpha$ still has in-degree $0$ and every sink $t_\alpha$ has out-degree $0$; the $p$ pairwise vertex-disjoint terminal paths of $G$ lift (using $m_1^{xy}$ on each arc) to $p$ pairwise arc-disjoint terminal paths of $G_{\mathrm{arc}}$.

Let $\mathcal{T}$ denote either $\mathcal{T}_{\mathrm{skew}}$ or $\mathcal{T}_{\mathrm{diag}}$:
- ($\Rightarrow$) If $Z \subseteq V(G) \setminus T$ is a vertex multicut of $(G, \mathcal{T})$ with $|Z| \le p$, then $F := \{(v^-, v^+) : v \in Z\}$ has size $|Z| \le p$. Any $s_\alpha \leadsto t_\beta$ path in $G_{\mathrm{arc}} \setminus F$ projects (by contracting each $(v^-, v^+)$ to $v$ and each $x_{\mathrm{out}} \to m_j^{xy} \to y_{\mathrm{in}}$ to $(x, y)$) to a directed $s_\alpha \leadsto t_\beta$ walk in $G \setminus Z$, impossible.
- ($\Leftarrow$) Conversely, let $F \subseteq A(G_{\mathrm{arc}})$ be an arc multicut of $(G_{\mathrm{arc}}, \mathcal{T})$ with $|F| \le p$, and define $Z := \{v \in V(G) \setminus T : (v^-, v^+) \in F\}$ (so $|Z| \le |F| \le p$). If some directed $s_\alpha \leadsto t_\beta$ path $(v_0, v_1, \dots, v_q)$ survived in $G \setminus Z$, then every internal non-terminal $v_i$ ($0 < i < q$) has $(v_i^-, v_i^+) \notin F$, and for every arc $(v_i, v_{i+1})$ at least one of its $p + 1$ arc-disjoint length-2 paths $v_{i, \mathrm{out}} \to m_j \to v_{i+1, \mathrm{in}}$ avoids $F$ (since $|F| \le p$). Concatenating them yields an $s_\alpha \leadsto t_\beta$ path in $G_{\mathrm{arc}} \setminus F$, a contradiction.

Thus $(G_{\mathrm{arc}}, \mathcal{T}, p)$ is equivalent to $(G, \mathcal{T}, p)$ with identical $p$ and $d$, proving Corollary 2. $\square$

---

## 5. Exact Computational Verification (`verify.py`)

The companion script [verify.py](file:///Users/kolin/Documents/open-math/targets/kratsch-1202.5749-dag-multicut-kernel/verify.py) (pure exact integer arithmetic, zero float literals, zero `/`, passing `.venv/bin/python -B -W error -u` in ~2.3 s) independently verifies all claims across four suites:
1. **Suite 1 — Acyclic DAG Selector $H_h$ ($h \in \{0, 1, 2, 3, 4\}$):** Checks exact vertex/arc counts ($7 \cdot 2^h + 13 h - 6$ vertices, $14 \cdot 2^h + 12 h - 14$ arcs), explicit topological order, pairwise vertex-disjoint terminals, $4h$-path packing disjoint from $V(T)$, full `Skew Multicut` + unique-leaf reachability for $X_w$ across every leaf $w \in \{1, \dots, 2^h\}$, zero-assumption brute-force enumeration of all $562$ non-terminal subsets of size $\le 4$ for $h = 1$ ($0$ cuts of size $< 4$, $12/12$ size-$4$ diagonal cuts satisfy Observation 1, avoid $V(T)$, reach $\ge 1$ leaf, and are full `Skew Multicut`s), and all $1{,}536$ path-hitting tuples for $h = 2$ ($768/768$ valid diagonal cuts satisfy Observation 1 and `Skew Multicut`).
2. **Suite 2 — Black-Box Exact End-to-End Equivalence (19 `Set Cover` YES/NO Instances):** Covers all 4 boundary cases ($U = \emptyset$, $\ell = 0$, $\mathcal{F} = \emptyset$, $\ell > n$ YES/NO), $h = 0$, $\ell = 1$, duplicate sets, non-power-of-two $|\mathcal{F}|$, repeated-set subcovers, and near-miss NO instances (`11` YES, `8` NO). Verifies exact parameter bounds, global topological order, terminal hygiene, $p$-path packing, full $\binom{d+1}{2}$ `Skew Multicut` cuts on every YES instance, and a completely generic zero-assumption exact 0-1 BFS branch-and-bound vertex-multicut solver confirming exact YES/NO equivalence (including `OPT = p` on YES and no cut of size $\le p$ on every NO instance) for both `Multicut in DAGs` and `Skew Multicut`.
3. **Suite 3 — Larger Scaling & Extraction Audit ($n \in \{4, 5, 6\}$, $h \in \{3, 4\}$, $\ell \in \{3, 4\}$):** Up to $|V| = 748, p = 88, d = 114$ ($6{,}555$ skew pairs on the largest instance, $10{,}981$ total skew pairs checked), verifying exact formulas, full `Skew Multicut` validity, and direct cover extraction from $G \setminus Z$.
4. **Suite 4 — Simple-DAG Arc-Deletion Variant (Corollary 2):** On `7` YES/NO instances (`3` YES, `4` NO), builds the simple-DAG vertex-split graph $G_{\mathrm{arc}}$ (zero parallel arcs, explicit topological order, lifted packing of $p$ arc-disjoint terminal paths), verifies the lifted splitting-arc cut separates all $\binom{d+1}{2}$ `Skew Multicut` pairs on YES instances, and runs a generic zero-assumption exact arc-multicut branch-and-bound solver confirming exact equivalence at budgets $p$ and $p - 1$.
