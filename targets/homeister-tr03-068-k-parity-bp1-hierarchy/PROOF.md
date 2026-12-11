# Strict Hierarchy and Non-Well-Structuredness Separations for Graph-Driven Read-Once Parity Branching Programs

**Target:** `targets/homeister-tr03-068-k-parity-bp1-hierarchy`  
**Primary Source:** Matthias Homeister, *"Lower Bounds for the Sum of Graph–driven Read–Once Parity Branching Programs"*, ECCC TR03-068 (2003), `tools/.arxiv_cache/eccc/tr03-068.pdf` (§1–§4, pp. 1–15; Figure 3, p. 14).  
**Journal Version:** Matthias Homeister, *"Lower bounds for restricted read-once parity branching programs"*, *Theoretical Computer Science* **359**(1–3):1–14 (August 2006), `doi:10.1016/j.tcs.2006.01.052`. *(Note: the paywalled journal full text was not inspected; all model definitions, propositions, and Figure 3 open arrows below are matched verbatim to ECCC TR03-068.)*  
**Related MFCS 2003 Reference (Ref. [9] of TR03-068):** Henrik Brosenne, Matthias Homeister, and Stephan Waack, *"Lower Bounds for General Graph–Driven Read–Once Parity Branching Programs"*, *MFCS 2003*, LNCS, pp. 290–299 (2003), `doi:10.1007/978-3-540-45138-9_23`.

---

## 1. Main Results and Resolved Open Questions

In Figure 3 (*"The landscape of the mentioned function classes"*, ECCC TR03-068, p. 14), Homeister maps all polynomial-size restricted read-once parity branching program classes and marks several inclusions with `?` as open problems. Specifically:

1. $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$, equivalently $\mathcal{P}(\mathrm{wsGraph}\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1})$ (whether polynomial-size graph-driven $\oplus\mathrm{BP1}$s with arbitrary-size graph orderings are strictly more powerful than well-structured / polynomial-ordering graph-driven $\oplus\mathrm{BP1}$s).
2. $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(2\text{-}\oplus\mathrm{BP1})$ (and more generally $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(k\text{-}\oplus\mathrm{BP1})$ for every $k \ge 1$).
3. $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(3^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \cdots \subseteq^{?} \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ (whether the polynomial-ordering sum hierarchy $k^*\text{-}\oplus\mathrm{BP1}$ is strict beyond $k = 1$).
4. $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP1})$ (for $k \ge 2$).

We resolve **all four** questions unconditionally via two explicit Boolean function families and a single self-contained lower-bound engine (no external complexity-theoretic black boxes).

### Theorem 1 (Arbitrary-Size vs. Polynomial-Size Graph Orderings — All Constant $k \ge 1$)
For every fixed integer $k \ge 1$, there exists an explicit sequence of Boolean functions $H_k = (H_{k, n})_{n \ge n_0(k)}$ on $n$ variables such that:
1. **(Upper bound in $1\text{-}\oplus\mathrm{BP1}$):** With $c := \lceil \log_2(4k) \rceil$, $H_{k, n}$ is computed by an explicit **unambiguous** graph-driven read-once parity branching program ($1\text{-}\oplus\mathrm{BP1}$) of size $O_k\!\left(n^{(c+2)/2}\right) = \mathrm{poly}(n)$, guided by an explicit (exponential-size) graph ordering $G$. In particular, $H_k \in \mathcal{P}(1\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1})$.
2. **(Exponential lower bound against $k^*\text{-}\oplus\mathrm{BP1}$):** Every $(G'_1, \dots, G'_k)$-driven sum $\mathcal{B}'$ of $k$ graph-driven $\oplus\mathrm{BP1}$s computing $H_{k, n}$ with total ordering size $|G'| = \sum_{i=1}^k |G'_i|$ satisfies, for all sufficiently large $n \ge n_0(k)$,
   $$\text{either}\quad |G'| > 2^{\Omega_k(\sqrt{n})} \qquad\text{or}\qquad \mathrm{SIZE}(\mathcal{B}') \ge \frac{2^{\Omega_k(n^{1/2^{k+1}})}}{2k \prod_{i=1}^k |G'_i|}.$$
   In particular, for every polynomial-size sequence of graph orderings $|G'| = n^{O(1)}$, $\mathrm{SIZE}(\mathcal{B}') = 2^{\Omega_k(n^{1/2^{k+1}})}$, so $H_k \notin \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$.

### Corollary 1 (Resolution of Open Questions 1 & 2 and Incomparability)
For every fixed integer $k \ge 1$:
1. $\mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{wsGraph}\text{-}\oplus\mathrm{BP1}) \;\subsetneq\; \mathcal{P}(1\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1})$.
2. $\mathcal{P}(1\text{-}\oplus\mathrm{BP1}) \;\not\subseteq\; \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$, and consequently
   $$\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \;\subsetneq\; \mathcal{P}(k\text{-}\oplus\mathrm{BP1}) \qquad \text{for every } k \ge 1$$
   (in particular $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(2\text{-}\oplus\mathrm{BP1})$).
3. Combined with Brosenne–Homeister–Waack (MFCS 2003) / Homeister (TR03-068, Cor. 1 & Prop. 5), which gives $\mathcal{P}(2^*\text{-}\oplus\mathrm{BP1}) \not\subseteq \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$, the classes $\mathcal{P}(1\text{-}\oplus\mathrm{BP1})$ and $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ are **incomparable** for every $k \ge 2$.

### Theorem 2 (Strict Hierarchy of $k^*\text{-}\oplus\mathrm{BP1}$ for All $k \ge 1$ and Growing $k(n)$)
For every integer $k \ge 1$ and every prime $q$ with $q \ge \max\!\big(2k+1,\; 2^{(2k+5)2^{k-1}+2}\big)$, let $F_{k+1, q} : \{0,1\}^{q^2} \to \{0,1\}$ be the sum over $\mathbb{F}_2$ of the $k+1$ affine-plane line-parity functions of slopes $0, 1, \dots, k$ on $\mathbb{F}_q^2$, padded to $n \ge q^2$ variables as $F_{k+1, n}$ (taking $q$ to be the largest prime with $q^2 \le n$). Then:
1. **(Upper bound in $(\oplus, k+1)\text{-}\mathrm{OBDD} \subseteq (k+1)^*\text{-}\oplus\mathrm{BP1}$):** $F_{k+1, n}$ is computed by the parity sum of $k+1$ disjoint deterministic width-$2$ OBDDs of total size $(k+1)(2q^2 - q) + 2 \le 2(k+1)n + 2$, guided by $k+1$ fixed-order OBDD graph orderings of total size $(k+1)(n + 2)$.
2. **(Exponential lower bound against $k^*\text{-}\oplus\mathrm{BP1}$):** Every $(G_1, \dots, G_k)$-driven sum $\mathcal{B}$ of $k$ graph-driven $\oplus\mathrm{BP1}$s computing $F_{k+1, n}$ satisfies
   $$\mathrm{SIZE}(\mathcal{B}) \;\ge\; \frac{2^{\sqrt{R} / 2^k}}{k \prod_{i=1}^k |G_i|}, \qquad\text{where}\quad R := \left\lfloor \frac{(q/4)^{1/2^{k-1}}}{2^{2k+4}} \right\rfloor \ge 2.$$
   - For every **constant** $k \ge 1$ and polynomial ordering size $|G| = \sum_{i=1}^k |G_i| = n^{O(1)}$, this gives a strongly exponential lower bound $\mathrm{SIZE}(\mathcal{B}) = 2^{\Omega_k(n^{1/2^{k+1}})}$.
   - For **growing** $k = k(n)$ satisfying $1 \le k(n) \le \lfloor \frac{1}{2} \log_2 \log_2 n \rfloor$ and any polynomial ordering size $|G| = n^{O(1)}$ (even quasipolynomial $|G| = 2^{\log^{O(1)} n}$), we have $\sqrt{R} / 2^k > 2^{\frac{1}{4}\sqrt{\log_2 n}}$ for all $n \ge 2^{4096}$, giving $\mathrm{SIZE}(\mathcal{B}) = 2^{2^{\Omega(\sqrt{\log n})}}$, while the $(k+1)^*\text{-}\oplus\mathrm{BP1}$ upper bound remains polynomial $O(n \log\log n)$.

### Corollary 2 (Resolution of Open Questions 3 & 4 and Incomparability with $(\oplus, k+1)\text{-}\mathrm{BP1}$)
1. For every constant $k \ge 1$ (and up to $k(n) \le \lfloor \frac{1}{2} \log_2 \log_2 n \rfloor$):
   $$\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \;\subsetneq\; \mathcal{P}((k+1)^*\text{-}\oplus\mathrm{BP1}) \;\subseteq\; \mathcal{P}(\oplus\mathrm{BP1}),$$
   and in particular $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subsetneq \mathcal{P}(\oplus\mathrm{BP1})$.
2. Because $F_{k+1, n} \in \mathcal{P}((\oplus, k+1)\text{-}\mathrm{OBDD}) \subseteq \mathcal{P}((\oplus, k+1)\text{-}\mathrm{BP1}) \setminus \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$, whereas Homeister (TR03-068, pp. 5–6, proof of Prop. 6 applied at $k+1$) exhibits Savický–Sieling's pointer function $f_n^{k+1} \in \mathcal{P}(\oplus\mathrm{OBDD}) \setminus \mathcal{P}((\oplus, k+1)\text{-}\mathrm{BP1})$ and $\mathcal{P}(\oplus\mathrm{OBDD}) \subseteq \mathcal{P}(1^*\text{-}\oplus\mathrm{BP1}) \subseteq \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$, the classes $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ and $\mathcal{P}((\oplus, k+1)\text{-}\mathrm{BP1})$ are **incomparable** for every constant $k \ge 1$.

**Scope transparency (what remains open in TR03-068 Figure 3):** The separations $\mathcal{P}(k\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}((k+1)\text{-}\oplus\mathrm{BP1})$ for $k \ge 2$, $\mathcal{P}(2\text{-}\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP1})$, and $\mathcal{P}(\oplus\mathrm{BP1}) \subseteq^{?} \mathcal{P}(\oplus\mathrm{BP}) = \oplus\mathrm{L}/\mathrm{Poly}$ are not claimed here and remain open.

---

## 2. Exact Definitions (Matching ECCC TR03-068 §1 Verbatim)

We follow Homeister (TR03-068, §1, pp. 1–6) verbatim.

- **Branching program ($\mathrm{BP}$) and parity mode ($\oplus\text{-}\mathrm{BP}$):** A branching program $\mathcal{B}$ on variables $X = \{x_1, \dots, x_n\}$ is a directed acyclic graph with one source $s$ (indegree $0$) and one target $t$ (outdegree $0$). The source $s$ is joined to its successors by unlabeled directed edges. Every node $v \notin \{s, t\}$ (a *branching node*) is labeled with a variable from $X$, and its outgoing edges are labeled with $0$ or $1$. The size $\mathrm{SIZE}(\mathcal{B}) = |\mathcal{B}|$ is the total number of nodes of $\mathcal{B}$. $\mathcal{B}$ is *deterministic* if $s$ has outdegree $1$ and every branching node has at most one $0$-edge and at most one $1$-edge.  
  An input $a \in \{0,1\}^n$ activates all edges leaving $s$ and all $a_i$-labeled edges leaving $x_i$-labeled nodes. A *computation path* for $a$ is a directed path from $s$ whose edges are activated by $a$; it is *accepting* if it ends at $t$. In parity mode ($\oplus\text{-}\mathrm{BP}$), $\mathcal{B}$ computes $f : \{0,1\}^n \to \{0,1\}$ defined by $f(a) = 1$ iff the number of accepting computation paths for $a$ is odd. For any node $w$ of $\mathcal{B}$, $\mathrm{Res}_w : \{0,1\}^n \to \mathbb{F}_2$ denotes the parity of the number of $a$-activated paths from $w$ to $t$ (with $\mathrm{Res}_t \equiv 1$ and $\mathrm{Res}_s = \mathrm{Res}(\mathcal{B}) = f$).
- **Read-once ($\oplus\text{-}\mathrm{BP1}$):** A $\oplus\text{-}\mathrm{BP}$ is *read-once* ($\oplus\text{-}\mathrm{BP1}$) if on every path from $s$ to $t$, each variable is tested at most once. (All upper-bound programs we construct satisfy the stronger *syntactic* read-once property on all paths from $s$; all lower bounds require only Homeister's exact definition on $s \to t$ paths.)
- **Graph ordering and graph-driven $\oplus\text{-}\mathrm{BP1}$ (TR03-068, Def. 1, p. 2):** A *graph ordering* $G$ on $X$ is a deterministic $\mathrm{BP1}$ in which every branching node has outdegree $2$ (one $0$-edge and one $1$-edge) and every variable in $X$ is tested on every $s \to t$ path **exactly once**. Note that for every node $w$ of $G$, the set $V(w) \subseteq X$ of variables tested strictly before $w$ on a path from $s$ to $w$ is uniquely determined by $w$ (if two paths from $s$ to $w$ tested different variable sets, extending them by any path from $w$ to $t$ would contradict every variable being tested exactly once).  
  A $\oplus\text{-}\mathrm{BP1}$ $\mathcal{B}$ on $X$ is *graph-driven guided by $G$* if for every input $a \in \{0,1\}^n$, the sequence of variables inspected along **every** computation path for $a$ in $\mathcal{B}$ is a subsequence of the variable sequence along the unique computation path for $a$ in $G$.
- **$k\text{-}\oplus\mathrm{BP1}$ and well-structured / $k^*\text{-}\oplus\mathrm{BP1}$ (TR03-068, Defs. 2–4 & Props. 1–4, pp. 2–5):**
  - A *$k\text{-}\oplus\mathrm{BP1}$* is a $\oplus\text{-}\mathrm{BP1}$ such that for every input $a \in \{0,1\}^n$, there exist at most $k$ variable orderings $\sigma_1(a), \dots, \sigma_k(a)$ such that every computation path for $a$ queries variables according to some $\sigma_i(a)$. By Brosenne–Homeister–Waack (MFCS 2003; TR03-068 Props. 1–2), $\mathcal{P}(\mathrm{graph}\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$, where no size bound is imposed on the guiding graph ordering $G$.
  - Given $G = (G_1, \dots, G_k)$, a *$G$-driven sum of $k$ graph-driven $\oplus\text{-}\mathrm{BP1}$s* is a $\oplus\text{-}\mathrm{BP1}$ $\mathcal{B}$ formed by joining $k$ disjoint graph-driven $\oplus\text{-}\mathrm{BP1}$s $\mathcal{B}_1, \dots, \mathcal{B}_k$ (with $\mathcal{B}_i$ guided by $G_i$) to a common source $s$ (and target $t$), so $\mathrm{Res}(\mathcal{B}) = \bigoplus_{i=1}^k \mathrm{Res}(\mathcal{B}_i)$.
  - $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ is the class of Boolean function sequences representable by polynomial-size $G$-driven sums of $k$ graph-driven $\oplus\text{-}\mathrm{BP1}$s with polynomial total ordering size $|G| = \sum_{i=1}^k |G_i| = n^{O(1)}$. By TR03-068 Propositions 3–4, $\mathcal{P}(\mathrm{wsGraph}\text{-}\oplus\mathrm{BP1}) = \mathcal{P}(1^*\text{-}\oplus\mathrm{BP1})$. Clearly $\mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \subseteq \mathcal{P}(k\text{-}\oplus\mathrm{BP1})$ for every $k \ge 1$.
- **OBDD and $(\oplus, k)\text{-}\mathrm{OBDD}$:** An OBDD is a deterministic $\mathrm{BP1}$ guided by a fixed-order graph ordering $G_\tau$ (a chain of $n$ branching nodes with parallel $0$- and $1$-edges, $|G_\tau| = n + 2$). A $(\oplus, k)\text{-}\mathrm{OBDD}$ is a sum of $k$ OBDDs joined at a common source; clearly $\mathcal{P}((\oplus, k)\text{-}\mathrm{OBDD}) \subseteq \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1}) \cap \mathcal{P}((\oplus, k)\text{-}\mathrm{BP1})$.

---

## 3. Unified Lower-Bound Engine (Self-Contained Lemmas 1–5)

We establish five elementary lemmas from first principles.

### Lemma 1 (Subfunction Span Bound for Graph-Driven $\oplus\text{-}\mathrm{BP1}$s — Self-Contained Proof of TR03-068 Lemma 1)
Let $\mathcal{B}_i$ be a $\oplus\text{-}\mathrm{BP1}$ on variable set $W$ guided by a graph ordering $G_i$, representing $g^i : \{0,1\}^W \to \mathbb{F}_2$. Let $v_i$ be any node of $G_i$, with tested variable set $V(v_i) \subseteq W$ and complement $\overline{V(v_i)} := W \setminus V(v_i)$. Let $\Pi(v_i)$ be the set of all partial assignments $\tilde{\beta} \in \{0,1\}^{V(v_i)}$ corresponding to paths from the source of $G_i$ to $v_i$. Then
$$\dim_{\mathbb{F}_2} \mathrm{span}_{\mathbb{F}_2}\!\left\{g^i|_{\tilde{\beta}} : \tilde{\beta} \in \Pi(v_i)\right\} \;\le\; \mathrm{SIZE}(\mathcal{B}_i),$$
where $g^i|_{\tilde{\beta}} : \{0,1\}^{\overline{V(v_i)}} \to \mathbb{F}_2$ is defined by $g^i|_{\tilde{\beta}}(\eta) := g^i(\tilde{\beta}, \eta)$.

**Proof.** Fix any $\tilde{\beta} \in \Pi(v_i)$. Define the *frontier* $F_{\tilde{\beta}}$ to be the set of all nodes $w$ of $\mathcal{B}_i$ such that: (i) $w = t$ or $w$ is labeled by a variable in $\overline{V(v_i)}$, and (ii) there exists at least one $\tilde{\beta}$-activated directed path in $\mathcal{B}_i$ from $s$ to $w$ whose internal nodes (strictly between $s$ and $w$) are all labeled by variables in $V(v_i)$. For each $w \in F_{\tilde{\beta}}$, let $c(\tilde{\beta}, w) \in \mathbb{F}_2$ be the parity of the number of such paths from $s$ to $w$.

We claim that for every $w \in F_{\tilde{\beta}}$, **no directed path from $w$ to $t$ in $\mathcal{B}_i$ contains any node labeled by a variable in $V(v_i)$**. Indeed, if $w = t$ this is vacuous. Otherwise, suppose for contradiction that some directed path $P_2$ from $w$ to $t$ contains a node labeled by a variable in $V(v_i)$, and let $u$ be the *first* such node on $P_2$, labeled by $z \in V(v_i)$. Let $Q_1$ be a $\tilde{\beta}$-activated path from $s$ to $w$ with all internal nodes in $V(v_i)$. Then $Q_1 \circ P_2$ is an $s \to t$ path in $\mathcal{B}_i$; since $\mathcal{B}_i$ is read-once, all nodes on $P_2$ carry pairwise distinct variable labels. In particular, all nodes on $P_2$ from $w$ up to (and excluding) $u$ carry pairwise distinct variables in $\overline{V(v_i)}$. Hence there exists an assignment $\eta \in \{0,1\}^{\overline{V(v_i)}}$ activating every edge on $P_2$ from $w$ to $u$. Under the full input $a := (\tilde{\beta}, \eta)$, the concatenation of $Q_1$ with the $w \leadsto u$ prefix of $P_2$ is an $a$-activated computation path in $\mathcal{B}_i$ that queries the variable of $w$ (in $\overline{V(v_i)}$) before querying $z$ (in $V(v_i)$). Yet on input $a$, the graph ordering $G_i$ follows the path corresponding to $\tilde{\beta}$ to $v_i$, querying all of $V(v_i)$ before any variable of $\overline{V(v_i)}$ — contradicting that $\mathcal{B}_i$ is guided by $G_i$.

It follows that for every $w \in F_{\tilde{\beta}}$, $\mathrm{Res}_w(\tilde{\beta}, \eta)$ depends only on $\eta \in \{0,1\}^{\overline{V(v_i)}}$ (let $\widehat{\mathrm{Res}}_w : \{0,1\}^{\overline{V(v_i)}} \to \mathbb{F}_2$ denote this function). Moreover, for every $\eta \in \{0,1\}^{\overline{V(v_i)}}$, every accepting $(\tilde{\beta}, \eta)$-activated path from $s$ to $t$ splits uniquely at its first node $w \in F_{\tilde{\beta}}$ into a $\tilde{\beta}$-activated prefix $s \leadsto w$ (with internal nodes in $V(v_i)$) and an $\eta$-activated suffix $w \leadsto t$. Counting mod $2$ yields
$$g^i|_{\tilde{\beta}}(\eta) \;=\; \bigoplus_{w \in F_{\tilde{\beta}}} c(\tilde{\beta}, w) \, \widehat{\mathrm{Res}}_w(\eta) \qquad \forall \eta \in \{0,1\}^{\overline{V(v_i)}}.$$
Thus every $g^i|_{\tilde{\beta}}$ lies in the $\mathbb{F}_2$-span of $\{\widehat{\mathrm{Res}}_w : w \in \mathcal{B}_i \text{ has no } w \to t \text{ path testing } V(v_i)\}$, whose dimension is at most $\mathrm{SIZE}(\mathcal{B}_i)$. $\square$

---

### Lemma 2 (Dense Tensor Kernel Lemma)
Let $U = U_1 \sqcup \dots \sqcup U_r$ be a disjoint union of finite variable sets, let $A := \{0,1\}^U$, and let $\mathcal{P} \subseteq A$ be any nonempty subset. Let $Z$ be a variable set disjoint from $U$. Suppose $f : \{0,1\}^{U \sqcup Z} \to \mathbb{F}_2$ decomposes as $f = \sum_{i=1}^k h^i$ (over $\mathbb{F}_2$), where for each $i \in \{1, \dots, k\}$ there is a nonempty subset $J_i \subseteq \{1, \dots, r\}$ such that, letting $W_i := \bigsqcup_{a \in J_i} U_a$, $\overline{W}_i := U \setminus W_i$, and $\mathcal{P}_i := \{\alpha|_{W_i} : \alpha \in \mathcal{P}\} \subseteq \{0,1\}^{W_i}$, the restricted subfunctions $h^i|_{\beta} : \{0,1\}^{\overline{W}_i \sqcup Z} \to \mathbb{F}_2$ satisfy
$$d_i \;:=\; \dim_{\mathbb{F}_2} \mathrm{span}_{\mathbb{F}_2}\!\left\{h^i|_{\beta} : \beta \in \mathcal{P}_i\right\}.$$
Assume further that for every $\alpha^* \in \mathcal{P}$, there exists an assignment $\delta_{\alpha^*} \in \{0,1\}^Z$ such that
$$f(\alpha, \delta_{\alpha^*}) \;=\; \mathbf{1}[\alpha = \alpha^*] \qquad \forall \alpha \in \mathcal{P}.$$
Then
$$\sum_{i=1}^k \frac{d_i}{2^{|W_i|}} \;\ge\; \frac{|\mathcal{P}|}{|A|}.$$
In particular, if $d_i \le S$ for every $i \in \{1, \dots, k\}$, then
$$S \;\ge\; \frac{|\mathcal{P}|}{|A|} \cdot \frac{\min_{1 \le i \le k} 2^{|W_i|}}{k}.$$

**Proof.** Let $Z_{\mathcal{P}} := \{z \in \mathbb{F}_2^A : z(\alpha) = 0 \text{ for all } \alpha \in A \setminus \mathcal{P}\}$, so $\dim_{\mathbb{F}_2}(Z_{\mathcal{P}}) = |\mathcal{P}|$. Fix any $i \in \{1, \dots, k\}$, write $A_{J_i} := \{0,1\}^{W_i}$ and $A_{\bar{J}_i} := \{0,1\}^{\overline{W}_i}$ (so $A = A_{J_i} \times A_{\bar{J}_i}$ and $|A_{J_i}| \cdot |A_{\bar{J}_i}| = |A|$), and choose a basis $e_{i,1}, \dots, e_{i, d_i}$ of $\mathrm{span}_{\mathbb{F}_2}\{h^i|_{\beta} : \beta \in \mathcal{P}_i\}$. For every $\beta \in \mathcal{P}_i$, write $h^i|_{\beta} = \sum_{\ell=1}^{d_i} c_{i,\ell}(\beta)\, e_{i,\ell}$ with $c_{i,\ell}(\beta) \in \mathbb{F}_2$.

Define the $\mathbb{F}_2$-linear map $\Psi_i : Z_{\mathcal{P}} \to \mathbb{F}_2^{A_{\bar{J}_i} \times \{1, \dots, d_i\}}$ by
$$\big(\Psi_i(z)\big)_{(\theta, \ell)} \;:=\; \sum_{\beta \in \mathcal{P}_i} z(\beta, \theta)\, c_{i,\ell}(\beta) \qquad (\theta \in A_{\bar{J}_i},\; 1 \le \ell \le d_i),$$
and set $\widetilde{K}_i := \ker(\Psi_i) \subseteq Z_{\mathcal{P}}$. By rank-nullity,
$$\mathrm{codim}_{Z_{\mathcal{P}}}(\widetilde{K}_i) \;=\; \mathrm{rank}(\Psi_i) \;\le\; d_i \cdot |A_{\bar{J}_i}| \;=\; \frac{d_i}{2^{|W_i|}} \cdot |A|.$$
Suppose for contradiction that $\sum_{i=1}^k \frac{d_i}{2^{|W_i|}} < \frac{|\mathcal{P}|}{|A|}$. Then by subadditivity of codimension,
$$\mathrm{codim}_{Z_{\mathcal{P}}}\!\left(\bigcap_{i=1}^k \widetilde{K}_i\right) \;\le\; \sum_{i=1}^k \mathrm{codim}_{Z_{\mathcal{P}}}(\widetilde{K}_i) \;\le\; |A| \sum_{i=1}^k \frac{d_i}{2^{|W_i|}} \;<\; |\mathcal{P}| \;=\; \dim_{\mathbb{F}_2}(Z_{\mathcal{P}}).$$
Hence $\bigcap_{i=1}^k \widetilde{K}_i$ contains a nonzero vector $z \in Z_{\mathcal{P}}$. Pick $\alpha^* \in \mathcal{P}$ with $z(\alpha^*) = 1$, and let $\delta := \delta_{\alpha^*} \in \{0,1\}^Z$. We evaluate $\sum_{\alpha \in \mathcal{P}} z(\alpha) f(\alpha, \delta) \in \mathbb{F}_2$ in two ways:
- Using $f(\alpha, \delta) = \mathbf{1}[\alpha = \alpha^*]$ for all $\alpha \in \mathcal{P}$, the sum equals $z(\alpha^*) = 1$.
- Using $f = \sum_{i=1}^k h^i$ and the fact that $z(\beta, \theta) = 0$ whenever $(\beta, \theta) \notin \mathcal{P}$ (in particular whenever $\beta \notin \mathcal{P}_i$),
  $$\sum_{\alpha \in \mathcal{P}} z(\alpha) f(\alpha, \delta) = \sum_{i=1}^k \sum_{\theta \in A_{\bar{J}_i}} \sum_{\beta \in \mathcal{P}_i} z(\beta, \theta)\, h^i|_{\beta}(\theta, \delta) = \sum_{i=1}^k \sum_{\theta \in A_{\bar{J}_i}} \sum_{\ell=1}^{d_i} \underbrace{\big(\Psi_i(z)\big)_{(\theta, \ell)}}_{= \, 0}\, e_{i,\ell}(\theta, \delta) = 0,$$
  because $z \in \ker(\Psi_i)$ for every $i$.

Thus $1 = 0$ in $\mathbb{F}_2$, a contradiction. Therefore $\sum_{i=1}^k \frac{d_i}{2^{|W_i|}} \ge \frac{|\mathcal{P}|}{|A|}$. If $d_i \le S$ for all $i$, then $\frac{k S}{\min_i 2^{|W_i|}} \ge \sum_{i=1}^k \frac{d_i}{2^{|W_i|}} \ge \frac{|\mathcal{P}|}{|A|}$, giving the stated bound. $\square$

---

### Lemma 3 (Affine-Plane Incidence Pigeonhole & Line-Parity Completion Lemma)
Let $q$ be a prime and consider the $q^2$ Boolean variables $Y = (y_{a, b})_{(a, b) \in \mathbb{F}_q^2}$. For each slope $s \in \mathbb{F}_q$ and intercept $d \in \mathbb{F}_q$, define the line
$$L_{s, d} \;:=\; \{(a, sa + d) : a \in \mathbb{F}_q\} \subseteq \mathbb{F}_q^2,$$
and the line-parity indicator function
$$g_s(Y) \;:=\; \bigwedge_{d \in \mathbb{F}_q} \mathbf{1}\!\left[\bigoplus_{(a,b) \in L_{s, d}} y_{a,b} = 0\right].$$
For any subset $S \subseteq \mathbb{F}_q^2$, let $\mathrm{lines}_s(S) := \{d \in \mathbb{F}_q : L_{s, d} \cap S \neq \emptyset\}$ and $N(S, s) := |\mathrm{lines}_s(S)|$. Then:

1. **(Incidence Pigeonhole):** For any $S \subseteq \mathbb{F}_q^2$ and any two distinct slopes $s \neq s'$ in $\mathbb{F}_q$,
   $$N(S, s) \cdot N(S, s') \;\ge\; |S|.$$
   Consequently, for any $S \subseteq \mathbb{F}_q^2$, **at most one** slope $s \in \mathbb{F}_q$ satisfies $N(S, s) < \sqrt{|S|}$.
2. **(Single-Slope Completion):** Let $S_{\mathrm{tot}} \subseteq \mathbb{F}_q^2$ satisfy $|S_{\mathrm{tot}}| \le \lfloor q/2 \rfloor$, and let $Z := \mathbb{F}_q^2 \setminus S_{\mathrm{tot}}$. Let $s^* \in \mathbb{F}_q$, let $U \subseteq S_{\mathrm{tot}}$ satisfy $|U \cap L_{s^*, d}| \le 1$ for every $d \in \mathbb{F}_q$, and let $V' := S_{\mathrm{tot}} \setminus U$. Then for every $\gamma \in \{0,1\}^{V'}$ and every $\alpha^* \in \{0,1\}^U$, there exists $\delta \in \{0,1\}^Z$ such that
   $$g_{s^*}(\alpha, \gamma, \delta) \;=\; \mathbf{1}[\alpha = \alpha^*] \qquad \forall \alpha \in \{0,1\}^U.$$
3. **(Multi-Slope Simultaneous Completion):** Under the hypotheses of Part 2, assume additionally that $k \ge 1$, $q \ge 2k + 1$, and $s^* \in \{0, 1, \dots, k\}$. Define $F_{k+1, q}(Y) := \bigoplus_{s=0}^k g_s(Y)$. Then for every $\gamma \in \{0,1\}^{V'}$ and every $\alpha^* \in \{0,1\}^U$, there exists $\delta \in \{0,1\}^Z$ such that
   $$g_{s^*}(\alpha, \gamma, \delta) = \mathbf{1}[\alpha = \alpha^*] \quad\text{and}\quad g_s(\alpha, \gamma, \delta) = 0 \quad (\forall s \in \{0, \dots, k\} \setminus \{s^*\}), \qquad \forall \alpha \in \{0,1\}^U,$$
   and hence $F_{k+1, q}(\alpha, \gamma, \delta) = \mathbf{1}[\alpha = \alpha^*]$ for all $\alpha \in \{0,1\}^U$.

**Proof.**
1. For any $s \neq s'$ in $\mathbb{F}_q$, the linear system $b - sa = d$, $b - s'a = d'$ has unique solution $a = (s - s')^{-1}(d' - d)$, $b = sa + d$ (since $q$ is prime and $s - s' \neq 0$ in $\mathbb{F}_q$). Hence $|L_{s, d} \cap L_{s', d'}| = 1$ for all $d, d' \in \mathbb{F}_q$, so the map $(a, b) \mapsto (b - sa, b - s'a)$ injects $S$ into $\mathrm{lines}_s(S) \times \mathrm{lines}_{s'}(S)$, yielding $|S| \le N(S, s) N(S, s')$. If two distinct slopes both had $N(S, s) < \sqrt{|S|}$, their product would be strictly less than $|S|$, impossible.
2. For each $d \in \mathbb{F}_q$, $|L_{s^*, d} \cap Z| \ge q - |S_{\mathrm{tot}}| \ge \lceil q/2 \rceil \ge 1$, and the sets $\{L_{s^*, d} \cap Z\}_{d \in \mathbb{F}_q}$ partition $Z$. Choose $\delta \in \{0,1\}^Z$ independently on each nonempty block $L_{s^*, d} \cap Z$ so that
   $$\bigoplus_{p \in L_{s^*, d} \cap Z} \delta_p \;=\; \bigoplus_{p \in L_{s^*, d} \cap V'} \gamma_p \;\oplus\; \bigoplus_{p \in L_{s^*, d} \cap U} \alpha^*_p.$$
   For any $\alpha \in \{0,1\}^U$, the parity of line $L_{s^*, d}$ under $(\alpha, \gamma, \delta)$ is $0$ if $L_{s^*, d} \cap U = \emptyset$, and $\alpha_u \oplus \alpha^*_u$ if $L_{s^*, d} \cap U = \{u\}$. Thus $g_{s^*}(\alpha, \gamma, \delta) = 1 \iff \alpha = \alpha^*$.
3. For each $s \in \{0, \dots, k\} \setminus \{s^*\}$, the $q$ lines of slope $s$ are pairwise disjoint and $|S_{\mathrm{tot}}| \le \lfloor q/2 \rfloor < q$, so there exists at least one line $M_s = L_{s, d_s}$ completely contained in $Z$ ($M_s \cap S_{\mathrm{tot}} = \emptyset$). Consider the $q + k$ indicator vectors in $\mathbb{F}_2^Z$:
   $$v_d := \mathbf{1}_{L_{s^*, d} \cap Z} \quad (d \in \mathbb{F}_q), \qquad w_s := \mathbf{1}_{M_s} \quad (s \in \{0, \dots, k\} \setminus \{s^*\}).$$
   We show these $q + k$ vectors are linearly independent over $\mathbb{F}_2$. Suppose $\sum_{d \in C} v_d + \sum_{s \in T} w_s = 0$ in $\mathbb{F}_2^Z$ for some $C \subseteq \mathbb{F}_q$ and $T \subseteq \{0, \dots, k\} \setminus \{s^*\}$.
   - If some $d_0 \in C$ exists, restrict to $L_{s^*, d_0} \cap Z$. On this set (of size $\ge q - \lfloor q/2 \rfloor = \lceil q/2 \rceil \ge k + 1$ since $q \ge 2k + 1$), $\sum_{d \in C} v_d$ is identically $1$, whereas each $M_s$ ($s \in T$) intersects $L_{s^*, d_0}$ in at most $1$ point, so $\sum_{s \in T} w_s$ is nonzero on at most $|T| \le k < \lceil q/2 \rceil$ points of $L_{s^*, d_0} \cap Z$. Hence at least one point of $L_{s^*, d_0} \cap Z$ evaluates to $1 \neq 0$, contradiction. Thus $C = \emptyset$.
   - Now $\sum_{s \in T} w_s = 0$ on $Z$. If some $s_0 \in T$ exists, every other $M_s$ ($s \in T \setminus \{s_0\}$) intersects $M_{s_0} \subseteq Z$ in $1$ point, covering at most $|T| - 1 < k < q = |M_{s_0}|$ points of $M_{s_0}$. Thus at least one point of $M_{s_0}$ evaluates to $1 \neq 0$, contradiction. Hence $T = \emptyset$.

   Because the $q + k$ linear forms are linearly independent over $\mathbb{F}_2$, the linear system
   $$\langle v_d, \delta \rangle = \bigoplus_{p \in L_{s^*, d} \cap V'} \gamma_p \;\oplus\; \bigoplus_{p \in L_{s^*, d} \cap U} \alpha^*_p \quad (d \in \mathbb{F}_q), \qquad \langle w_s, \delta \rangle = 1 \quad (s \neq s^*)$$
   has a solution $\delta \in \mathbb{F}_2^Z$. As in Part 2, the first $q$ equations give $g_{s^*}(\alpha, \gamma, \delta) = \mathbf{1}[\alpha = \alpha^*]$ for all $\alpha \in \{0,1\}^U$. Since each $M_s \subseteq Z$ is disjoint from $U \sqcup V'$, the last $k$ equations guarantee that line $M_s$ has odd parity under $(\alpha, \gamma, \delta)$ for *every* $\alpha \in \{0,1\}^U$, so $g_s(\alpha, \gamma, \delta) = 0$ for all $s \neq s^*$ and all $\alpha \in \{0,1\}^U$. $\square$

---

### Lemma 4 (Multi-Scale Venn-Cell Extraction Lemma)
Let $k \ge 1$ and $R \ge 1$ be integers, set $C_k := 2^{k+2}$, and define the exact integer scales
$$t_m \;:=\; C_k^{\, 2^{k-m+1} - 2} \, R^{\, 2^{k-m}} \qquad (m = 1, 2, \dots, k).$$
Then:
1. $t_k = R$, $\frac{\sqrt{t_m}}{C_k} = t_{m+1}$ holds **exactly** for all $m \in \{1, \dots, k-1\}$, and $\sum_{j=i+1}^k t_j \le 2 t_{i+1} = \frac{\sqrt{t_i}}{2^{k+1}}$ for all $i \in \{1, \dots, k-1\}$; moreover $\sum_{m=1}^k t_m < 2 t_1$.
2. Let $q$ be a prime with $2 t_1 \le \lfloor q/2 \rfloor$, let $s^* \in \mathbb{F}_q$, and let $S_1, \dots, S_k \subseteq \mathbb{F}_q^2$ be subsets satisfying $|S_i| = t_i$ and $N(S_i, s^*) \ge \sqrt{t_i}$ for every $i \in \{1, \dots, k\}$. Then there exist pairwise disjoint subsets $U_1, \dots, U_k \subseteq \bigcup_{i=1}^k S_i$ and index sets $J_1, \dots, J_k \subseteq \{1, \dots, k\}$ such that, setting $U := \bigsqcup_{a=1}^k U_a$:
   - **(a) Disjoint $s^*$-lines:** $|U \cap L_{s^*, d}| \le 1$ for every $d \in \mathbb{F}_q$.
   - **(b) Exact Venn alignment:** For every $i \in \{1, \dots, k\}$, $S_i \cap U = \bigsqcup_{a \in J_i} U_a$ and $i \in J_i$.
   - **(c) Exponential size:** For every $a \in \{1, \dots, k\}$, $|U_a| \ge \frac{\sqrt{t_a}}{2^k} \ge \frac{\sqrt{R}}{2^k}$.

**Proof.**
1. For $m = k$, $2^{0+1} - 2 = 0$ and $2^0 = 1$, so $t_k = R$. For $1 \le m \le k-1$,
   $$\frac{\sqrt{t_m}}{C_k} = C_k^{\, (2^{k-m+1} - 2)/2 - 1} R^{\, 2^{k-m}/2} = C_k^{\, 2^{k-m} - 2} R^{\, 2^{k-m-1}} = t_{m+1}.$$
   Since $t_m \ge 1$ and $C_k = 2^{k+2} \ge 8$, we have $t_{m+1} = \sqrt{t_m} / C_k \le t_m / 8 < t_m / 2$, so $\sum_{j=i+1}^k t_j \le t_{i+1} \sum_{\ell \ge 0} 2^{-\ell} = 2 t_{i+1} = \frac{2\sqrt{t_i}}{2^{k+2}} = \frac{\sqrt{t_i}}{2^{k+1}}$, and similarly $\sum_{m=1}^k t_m < 2 t_1$.
2. Partition $\bigcup_{i=1}^k S_i$ into the $2^k - 1$ pairwise disjoint Venn cells
   $$C_T \;:=\; \left(\bigcap_{j \in T} S_j\right) \setminus \left(\bigcup_{j \notin T} S_j\right) \qquad (\emptyset \neq T \subseteq \{1, \dots, k\}).$$
   Fix any $i \in \{1, \dots, k\}$. Because $S_i = \bigsqcup_{T \ni i} C_T$ and $N(\cdot, s^*)$ is subadditive,
   $$\sqrt{t_i} \;\le\; N(S_i, s^*) \;\le\; \sum_{\substack{T \ni i \\ \max(T) = i}} N(C_T, s^*) \;+\; \sum_{\substack{T \ni i \\ \max(T) > i}} N(C_T, s^*).$$
   Every cell $C_T$ with $\max(T) > i$ is contained in $\bigcup_{j=i+1}^k S_j$, and these cells are pairwise disjoint, so (with the sum empty and equal to $0$ when $i = k$)
   $$\sum_{\substack{T \ni i \\ \max(T) > i}} N(C_T, s^*) \;\le\; \sum_{\substack{T \ni i \\ \max(T) > i}} |C_T| \;\le\; \left|\bigcup_{j=i+1}^k S_j\right| \;\le\; \sum_{j=i+1}^k t_j \;\le\; \frac{\sqrt{t_i}}{2^{k+1}} \;\le\; \frac{1}{4}\sqrt{t_i}.$$
   Hence $\sum_{T \ni i,\, \max(T) = i} N(C_T, s^*) \ge \frac{3}{4}\sqrt{t_i}$. Since there are exactly $2^{i-1} \le 2^{k-1}$ subsets $T \subseteq \{1, \dots, k\}$ with $\max(T) = i$, by averaging there exists a subset $T_i$ with $\max(T_i) = i$ such that
   $$N(C_{T_i}, s^*) \;\ge\; \frac{\frac{3}{4}\sqrt{t_i}}{2^{i-1}} \;\ge\; \frac{3\sqrt{t_i}}{2^{k+1}}.$$
   Note that $\max(T_1) = 1 < \max(T_2) = 2 < \dots < \max(T_k) = k$, so $T_1, \dots, T_k$ are pairwise distinct and the cells $C_{T_1}, \dots, C_{T_k}$ are pairwise disjoint. Now define for each $a \in \{1, \dots, k\}$:
   $$\mathcal{L}_a^* \;:=\; \mathrm{lines}_{s^*}(C_{T_a}) \;\setminus\; \bigcup_{b=a+1}^k \mathrm{lines}_{s^*}(C_{T_b}).$$
   - The sets $\mathcal{L}_1^*, \dots, \mathcal{L}_k^* \subseteq \mathbb{F}_q$ are pairwise disjoint (for $a < b$, every $d \in \mathcal{L}_b^* \subseteq \mathrm{lines}_{s^*}(C_{T_b})$ is excluded from $\mathcal{L}_a^*$).
   - Because $C_{T_b} \subseteq S_b$ has $|C_{T_b}| \le t_b$, we have
     $$\sum_{b=a+1}^k |\mathrm{lines}_{s^*}(C_{T_b})| \;\le\; \sum_{b=a+1}^k t_b \;\le\; \frac{\sqrt{t_a}}{2^{k+1}},$$
     and therefore
     $$|\mathcal{L}_a^*| \;\ge\; \frac{3\sqrt{t_a}}{2^{k+1}} - \frac{\sqrt{t_a}}{2^{k+1}} \;=\; \frac{\sqrt{t_a}}{2^k} \;\ge\; \frac{\sqrt{R}}{2^k}.$$
   For each $a \in \{1, \dots, k\}$ and each $d \in \mathcal{L}_a^*$, pick one representative point $y_{a, d} \in C_{T_a} \cap L_{s^*, d}$, and set $U_a := \{y_{a, d} : d \in \mathcal{L}_a^*\} \subseteq C_{T_a}$. Then $|U_a| = |\mathcal{L}_a^*| \ge \frac{\sqrt{t_a}}{2^k} \ge \frac{\sqrt{R}}{2^k}$, and since $\mathcal{L}_1^*, \dots, \mathcal{L}_k^*$ are pairwise disjoint, $U = \bigsqcup_{a=1}^k U_a$ intersects each line $L_{s^*, d}$ in at most one point, proving (a) and (c). Finally, for any $i, a \in \{1, \dots, k\}$, $U_a \subseteq C_{T_a}$ is contained in $S_i$ if $i \in T_a$ and disjoint from $S_i$ if $i \notin T_a$. Defining $J_i := \{a \in \{1, \dots, k\} : i \in T_a\}$, we obtain $S_i \cap U = \bigsqcup_{a \in J_i} U_a$, and $i \in J_i$ because $i = \max(T_i) \in T_i$, proving (b). $\square$

---

### Lemma 5 (Self-Contained Distributional BP1 Lower Bound for the Weighted Sum Function $\mathrm{WS}_p$)
Let $p$ be an odd prime. Define the weighted sum function $\mathrm{WS}_p : \{0,1\}^p \to \{0,1\}$ by
$$\mathrm{WS}_p(x_0, \dots, x_{p-1}) \;:=\; x_{s(x)}, \qquad s(x) \;:=\; \left(\sum_{j=0}^{p-1} j\, x_j\right) \bmod p.$$
Let $D$ be any *complete* deterministic $\mathrm{BP1}$ on $\{x_0, \dots, x_{p-1}\}$ (testing every variable exactly once on every path from its source to its $0$- and $1$-sinks) of size $S = \mathrm{SIZE}(D)$, computing a Boolean function $h : \{0,1\}^p \to \{0,1\}$. Then for every integer $m$ with $4 \le m \le p - 1$ and every real $\varepsilon \in (0, 1)$,
$$\left|\mathbb{E}_{x \in \{0,1\}^p}\!\left[(-1)^{h(x) \oplus \mathrm{WS}_p(x)}\right]\right| \;\le\; \frac{m}{p} \;+\; \sqrt{\varepsilon} \;+\; \sqrt{2 p S}\, e^{-\varepsilon^2 p / 4} \;+\; 2 p\, e^{-\frac{m \lfloor m/4 \rfloor^2}{p^2}}.$$

**Proof.** Set $k := p - m$, and let $L_k$ be the set of nodes $v$ in $D$ at depth $k$ (so $|V(v)| = k$, where $V(v) \subseteq \mathbb{Z}_p$ is the well-defined set of variables tested before $v$). Clearly $|L_k| \le S$. For each $v \in L_k$, write $T_v := V(v)$ ($|T_v| = k$), $\overline{T}_v := \mathbb{Z}_p \setminus T_v$ ($|\overline{T}_v| = m$), and let $P_v \subseteq \{0,1\}^{T_v}$ be the set of assignments to $T_v$ reaching $v$. The paths of $D$ partition $\{0,1\}^p$ into $\bigsqcup_{v \in L_k} (P_v \times \{0,1\}^{\overline{T}_v})$, so $\sum_{v \in L_k} |P_v| = 2^k$. On $P_v \times \{0,1\}^{\overline{T}_v}$, $h(y, z) = h_v(z)$ depends only on $z \in \{0,1\}^{\overline{T}_v}$.

For $y \in \{0,1\}^{T_v}$ and $z \in \{0,1\}^{\overline{T}_v}$, write $s_{T_v}(y) := \sum_{j \in T_v} j y_j \bmod p$ and $s_{\overline{T}_v}(z) := \sum_{j \in \overline{T}_v} j z_j \bmod p$, so $s(y, z) = (s_{T_v}(y) + s_{\overline{T}_v}(z)) \bmod p$. Splitting each term according to whether $s(y, z) \in \overline{T}_v$ or $s(y, z) \in T_v$ (in which case $\mathrm{WS}_p(y, z) = y_{s(y,z)}$), the triangle inequality gives
$$\left|\mathbb{E}_{x}\!\left[(-1)^{h(x) \oplus \mathrm{WS}_p(x)}\right]\right| \;\le\; \underbrace{\frac{1}{2^p} \sum_{v \in L_k} \sum_{y \in P_v} \sum_{z \in \{0,1\}^{\overline{T}_v}} \mathbf{1}\!\left[s(y, z) \in \overline{T}_v\right]}_{\text{Term I}} \;+\; \underbrace{\frac{1}{2^p} \sum_{v \in L_k} \sum_{z \in \{0,1\}^{\overline{T}_v}} \big|B(P_v, s_{\overline{T}_v}(z))\big|}_{\text{Term II}},$$
where for each $r \in \mathbb{Z}_p$,
$$B(P_v, r) \;:=\; \sum_{y \in P_v} \mathbf{1}\!\left[(s_{T_v}(y) + r) \bmod p \in T_v\right]\, (-1)^{y_{(s_{T_v}(y) + r) \bmod p}}.$$

**Step 1 (Uniformity of $s_{\overline{T}}(z) \bmod p$):** Fix any $\overline{T} \subseteq \mathbb{Z}_p$ of size $m \ge 4$ and let $\omega := e^{2\pi i / p}$. By orthogonality of characters on $\mathbb{Z}_p$, for every $r \in \mathbb{Z}_p$,
$$\Pr_{z \in \{0,1\}^{\overline{T}}}\!\big[s_{\overline{T}}(z) = r\big] \;=\; \frac{1}{p} \sum_{t=0}^{p-1} \omega^{-tr} \prod_{j \in \overline{T}} \frac{1 + \omega^{tj}}{2} \;=\; \frac{1}{p} + \frac{1}{p} \sum_{t=1}^{p-1} \omega^{-tr} \prod_{j \in \overline{T}} \frac{1 + \omega^{tj}}{2}.$$
For any $t \in \{1, \dots, p-1\}$, let $u_j := (t j) \bmod p \in \{0, \dots, p-1\}$ and $d_j := \min(u_j, p - u_j) \in \{0, \dots, (p-1)/2\}$. Since $p$ is prime and $t \not\equiv 0 \pmod p$, the $m$ residues $\{u_j : j \in \overline{T}\}$ are pairwise distinct, and $\big|\frac{1 + \omega^{tj}}{2}\big| = |\cos(\pi u_j / p)| = \cos(\pi d_j / p)$. Set $q_0 := \lfloor m/4 \rfloor \ge 1$. At most $2 q_0 - 1 \le \frac{m}{2} - 1 < \frac{m}{2}$ residues in $\mathbb{Z}_p$ have $\min(u, p-u) < q_0$, so at least $m - (2q_0 - 1) > \frac{m}{2}$ elements $j \in \overline{T}$ satisfy $d_j \ge q_0$. Because $\sin x \ge \frac{2}{\pi} x$ on $[0, \pi/2]$ (by concavity of $\sin$), every $\phi \in [0, \pi/2]$ satisfies $\cos \phi = 1 - 2\sin^2(\phi/2) \le 1 - \frac{2\phi^2}{\pi^2} \le e^{-2\phi^2/\pi^2}$. Taking $\phi = \pi d_j / p \in [\pi q_0 / p, \pi/2)$ gives $\cos(\pi d_j / p) \le e^{-2 q_0^2 / p^2}$. Multiplying over the at least $m/2$ elements with $d_j \ge q_0$ (and bounding the remaining factors by $1$) gives
$$\prod_{j \in \overline{T}} \left|\frac{1 + \omega^{tj}}{2}\right| \;\le\; \exp\!\left(-\frac{m q_0^2}{p^2}\right) \;=:\; \eta,$$
and summing over $t = 1, \dots, p-1$ yields
$$\left|\Pr_{z \in \{0,1\}^{\overline{T}}}\!\big[s_{\overline{T}}(z) = r\big] - \frac{1}{p}\right| \;\le\; \frac{p-1}{p}\,\eta \;<\; \eta \qquad \forall r \in \mathbb{Z}_p.$$
Immediately, for every $v \in L_k$ and $y \in P_v$, $\Pr_z[s(y, z) \in \overline{T}_v] \le m\big(\frac{1}{p} + \eta\big)$, so $\text{Term I} \le \frac{m}{p} + m \eta$. Moreover, since $|B(P_v, r)| \le |P_v|$,
$$\frac{1}{2^m} \sum_{z \in \{0,1\}^{\overline{T}_v}} \big|B(P_v, s_{\overline{T}_v}(z))\big| \;=\; \sum_{r \in \mathbb{Z}_p} \Pr_z[s_{\overline{T}_v}(z) = r]\, |B(P_v, r)| \;\le\; \frac{1}{p} \sum_{r \in \mathbb{Z}_p} |B(P_v, r)| + p \eta |P_v|.$$

**Step 2 (Second-moment + Hoeffding bound on $\frac{1}{p} \sum_{r \in \mathbb{Z}_p} |B(P_v, r)|$):** Fix $v \in L_k$. Expanding the square and substituting $j := (s_{T_v}(y) + r) \bmod p$ (which bijects $\mathbb{Z}_p$ onto itself for fixed $y$), with $d(y, y') := (s_{T_v}(y') - s_{T_v}(y)) \bmod p$ and $I_d := \{j \in T_v : (j + d) \bmod p \in T_v\}$, we obtain the exact identity
$$\frac{1}{p} \sum_{r \in \mathbb{Z}_p} B(P_v, r)^2 \;=\; \frac{1}{p} \sum_{y \in P_v} \sum_{y' \in P_v} Z_{y, d(y, y')}(y'), \qquad\text{where}\quad Z_{y, d}(y') \;:=\; \sum_{j \in I_d} (-1)^{y_j \oplus y'_{(j+d) \bmod p}}.$$
Fix $y \in P_v$ and any $d \in \mathbb{Z}_p$, and set $N := |I_d| \le k < p$. As $j$ varies over $I_d$, the indices $(j + d) \bmod p$ are $N$ pairwise distinct elements of $T_v$. Hence, as $y'$ ranges uniformly over $\{0,1\}^{T_v}$, the terms $X_j := (-1)^{y_j \oplus y'_{(j+d)\bmod p}}$ ($j \in I_d$) are $N$ i.i.d. uniform $\{-1, +1\}$ random variables. For any $\lambda > 0$, using $(2n)! \ge 2^n n!$ ($\forall n \ge 0$) gives $\cosh \lambda = \sum_{n=0}^{\infty} \frac{\lambda^{2n}}{(2n)!} \le \sum_{n=0}^{\infty} \frac{(\lambda^2/2)^n}{n!} = e^{\lambda^2/2}$, so $\mathbb{E}_{y'}[e^{\lambda Z_{y,d}(y')}] = (\cosh \lambda)^N \le e^{N \lambda^2 / 2}$. Set $\Delta := \varepsilon p$. If $N \ge 1$, Markov's inequality with $\lambda := \Delta / N$ gives $\Pr_{y'}[Z_{y,d}(y') > \Delta] \le e^{-\Delta^2/(2N)} \le e^{-\Delta^2/(2p)}$, and by symmetry $\Pr_{y'}[|Z_{y,d}(y')| > \Delta] \le 2 e^{-\Delta^2/(2p)} = 2 e^{-\varepsilon^2 p / 2}$ (which also holds trivially when $N = 0$).

Taking a union bound over all $p$ values of $d \in \mathbb{Z}_p$, for each fixed $y \in P_v$ the number of $y' \in P_v \subseteq \{0,1\}^{T_v}$ with $|Z_{y, d(y, y')}(y')| > \Delta$ is at most $2 p \cdot 2^k e^{-\varepsilon^2 p / 2}$. Bounding $|Z| \le p$ on these pairs and $|Z| \le \Delta = \varepsilon p$ on all remaining pairs yields
$$\frac{1}{p} \sum_{r \in \mathbb{Z}_p} B(P_v, r)^2 \;\le\; \frac{1}{p} \Big(|P_v|^2 \cdot \varepsilon p + |P_v| \cdot p \cdot 2 p \cdot 2^k e^{-\varepsilon^2 p / 2}\Big) \;=\; \varepsilon |P_v|^2 + 2 p |P_v| 2^k e^{-\varepsilon^2 p / 2}.$$
By Cauchy–Schwarz and $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$,
$$\frac{1}{p} \sum_{r \in \mathbb{Z}_p} |B(P_v, r)| \;\le\; \sqrt{\frac{1}{p} \sum_{r \in \mathbb{Z}_p} B(P_v, r)^2} \;\le\; \sqrt{\varepsilon}\, |P_v| + \sqrt{2 p |P_v| 2^k}\, e^{-\varepsilon^2 p / 4}.$$
Summing over $v \in L_k$, dividing by $2^k$, and applying Cauchy–Schwarz ($\sum_{v \in L_k} \sqrt{|P_v|} \le \sqrt{|L_k| \sum_{v \in L_k} |P_v|} \le \sqrt{S \cdot 2^k}$) gives
$$\text{Term II} \;\le\; \sqrt{\varepsilon} + \sqrt{2 p S}\, e^{-\varepsilon^2 p / 4} + p \eta.$$
Combining Term I and Term II (using $m \eta + p \eta < 2 p \eta$) completes the proof. $\square$

---

## 4. Proof of Theorem 2 (Strict $k^*\text{-}\oplus\mathrm{BP1}$ Hierarchy for All $k \ge 1$ and Growing $k(n)$)

### 4.1 Explicit Construction and Upper Bound in $(\oplus, k+1)\text{-}\mathrm{OBDD}$
Let $k \ge 1$ and let $q \ge 2k + 1$ be a prime. For any input length $n \ge q^2$, partition the $n$ variables into $Y = (y_{a, b})_{(a, b) \in \mathbb{F}_q^2}$ and $n - q^2$ unused padding variables $W_{\mathrm{pad}}$, and define
$$F_{k+1, n}(Y, W_{\mathrm{pad}}) \;:=\; F_{k+1, q}(Y) \;=\; \bigoplus_{s=0}^{k} g_s(Y).$$
(For a general sequence indexed by $n$, pick $q = q(n)$ to be the largest prime with $q^2 \le n$; by Bertrand's postulate, whenever $\lfloor \sqrt{n} \rfloor \ge 2$, $q > \frac{1}{2} \lfloor \sqrt{n} \rfloor$, and for $n \ge 9$, $q > \frac{1}{2} \sqrt{n}$ when $\sqrt{n}$ is large — specifically $q \ge \frac{1}{2} \sqrt{n}$ for all $n \ge 4$ since for $L = \lfloor \sqrt{n} \rfloor \ge 2$ there is a prime $q \in (\lfloor L/2 \rfloor, L]$, and for $L \ge 4$, $q \ge \lfloor L/2 \rfloor + 1 > \frac{\sqrt{n}}{2}$.)

For each fixed slope $s \in \{0, \dots, k\}$, order $Y$ line-by-line as $\tau_s$: for $d = 0, \dots, q-1$, list the $q$ variables on line $L_{s, d}$ as $z_{d, j} := y_{j, (sj + d) \bmod q}$ ($j = 0, \dots, q-1$). Build a deterministic width-$2$ OBDD $B_s$ as follows:
- For each $d \in \{0, \dots, q-1\}$, create one node $u_{d, 0, 0}$ labeled $z_{d, 0}$, and two nodes $u_{d, j, 0}, u_{d, j, 1}$ labeled $z_{d, j}$ for $j = 1, \dots, q-1$ (tracking the partial line parity $r \in \{0, 1\}$).
- From $u_{d, 0, 0}$, send the $b$-edge ($b \in \{0, 1\}$) to $u_{d, 1, b}$. From $u_{d, j, r}$ ($1 \le j \le q-2$), send the $b$-edge to $u_{d, j+1, r \oplus b}$. From $u_{d, q-1, r}$, include *only* the $r$-edge (enforcing total parity $r \oplus z_{d, q-1} = 0$), going to $u_{d+1, 0, 0}$ if $d < q-1$ and to the target $t$ if $d = q-1$.

Each $B_s$ is a syntactic read-once deterministic OBDD with $q(2q - 1) = 2q^2 - q$ branching nodes; on input $y$, it has $1$ accepting path if $g_s(y) = 1$ and $0$ otherwise. Joining $B_0, \dots, B_k$ (with disjoint branching nodes) to a common source $s$ and common target $t$ produces a $(\oplus, k+1)\text{-}\mathrm{OBDD}$ of exact size $(k+1)(2q^2 - q) + 2 \le 2(k+1)n + 2$ computing $F_{k+1, n}$, guided by the $k+1$ fixed-order graph orderings $G_s$ (testing $\tau_s$ followed by $W_{\mathrm{pad}}$ in fixed order), of total size $(k+1)(n + 2)$.

### 4.2 Lower Bound Against $k^*\text{-}\oplus\mathrm{BP1}$
Let $q \ge \max\!\big(2k+1,\; 2^{(2k+5)2^{k-1}+2}\big)$ be prime and $n \ge q^2$. Let $\mathcal{B} = (\mathcal{B}_1, \dots, \mathcal{B}_k)$ be any $(G_1, \dots, G_k)$-driven sum of $k$ graph-driven $\oplus\text{-}\mathrm{BP1}$s computing $F_{k+1, n}$, with $g^i := \mathrm{Res}(\mathcal{B}_i)$ so $\bigoplus_{i=1}^k g^i = F_{k+1, n}$.

Set $C_k := 2^{k+2}$ and
$$R \;:=\; \left\lfloor \frac{(q/4)^{1/2^{k-1}}}{2^{2k+4}} \right\rfloor.$$
Because $q \ge 4 \cdot 2^{(2k+5) 2^{k-1}}$, we have $\frac{(q/4)^{1/2^{k-1}}}{2^{2k+4}} \ge 2$, hence $R \ge 2$ and
$$R \;\ge\; \frac{1}{2} \cdot \frac{(q/4)^{1/2^{k-1}}}{2^{2k+4}} \;\implies\; \frac{\sqrt{R}}{2^k} \;\ge\; \frac{(q/4)^{1/2^k}}{\sqrt{2} \cdot 2^{2k+2}} \;>\; \frac{(q/4)^{1/2^k}}{2^{2k+3}}.$$
Define the exact integer scales $t_m := C_k^{2^{k-m+1} - 2} R^{2^{k-m}}$ ($m = 1, \dots, k$) from Lemma 4. Since $C_k^2 R \le (q/4)^{1/2^{k-1}}$, raising to power $2^{k-1}$ gives $t_1 = C_k^{2^k - 2} R^{2^{k-1}} \le \frac{q}{4 C_k^2} \le \frac{q}{4}$, and by Lemma 4(1), $\sum_{m=1}^k t_m < 2 t_1 \le \lfloor q/2 \rfloor$ (also $t_i < q^2$ for all $i$).

For each $i \in \{1, \dots, k\}$, define the cut
$$K_i \;:=\; \{v \in G_i : v \text{ is labeled by a } Y\text{-variable and } |V(v) \cap Y| = t_i\}.$$
Because every $s \to t$ path in $G_i$ tests all $q^2 > t_i$ variables of $Y$ exactly once, every input $(y, 0)$ (with all padding variables $W_{\mathrm{pad}}$ fixed to $0$) passes through a **unique** node $v_i(y) \in K_i$ (the node testing the $(t_i + 1)$-th $Y$-variable along that path). Since $|K_1 \times \dots \times K_k| \le \prod_{i=1}^k |G_i|$, by pigeonhole there exists a tuple $v = (v_1, \dots, v_k) \in K_1 \times \dots \times K_k$ such that the set
$$\mathcal{Y}_v \;:=\; \left\{y \in \{0,1\}^{q^2} : (y, 0) \text{ passes through } v_i \text{ in } G_i \text{ for all } i \in \{1, \dots, k\}\right\}$$
satisfies $|\mathcal{Y}_v| \ge \frac{2^{q^2}}{\prod_{i=1}^k |G_i|}$.

Let $S_i := V(v_i) \cap Y$ for $i = 1, \dots, k$, so $|S_i| = t_i$ and $S_{\mathrm{tot}} := \bigcup_{i=1}^k S_i$ has $|S_{\mathrm{tot}}| \le \sum_{i=1}^k t_i \le \lfloor q/2 \rfloor$. By Lemma 3(1) (Incidence Pigeonhole), each $S_i$ has **at most one** slope $s \in \{0, \dots, k\}$ with $N(S_i, s) < \sqrt{t_i}$. Since there are $k + 1$ slopes in $\{0, \dots, k\}$ and only $k$ sets $S_1, \dots, S_k$, there exists a slope $s^* \in \{0, \dots, k\}$ such that
$$N(S_i, s^*) \;\ge\; \sqrt{t_i} \qquad \forall i \in \{1, \dots, k\}.$$
Apply Lemma 4(2) (Multi-Scale Venn-Cell Extraction) to $S_1, \dots, S_k$ and slope $s^*$, obtaining pairwise disjoint subsets $U_1, \dots, U_k \subseteq S_{\mathrm{tot}}$ with $U := \bigsqcup_{a=1}^k U_a$, $|U_a| \ge \frac{\sqrt{R}}{2^k}$, $|U \cap L_{s^*, d}| \le 1$ ($\forall d \in \mathbb{F}_q$), and index sets $J_1, \dots, J_k \subseteq \{1, \dots, k\}$ with $S_i \cap U = \bigsqcup_{a \in J_i} U_a$ and $i \in J_i$.

Set $V' := S_{\mathrm{tot}} \setminus U$ and $Z := \mathbb{F}_q^2 \setminus S_{\mathrm{tot}}$. By averaging over the $2^{|V'|}$ assignments to $V'$, there exists $\gamma \in \{0,1\}^{V'}$ such that $\mathcal{Y}_\gamma := \{y \in \mathcal{Y}_v : y|_{V'} = \gamma\}$ has size $|\mathcal{Y}_\gamma| \ge \frac{2^{q^2 - |V'|}}{\prod_{i=1}^k |G_i|}$. Let $\mathcal{P} := \{y|_U : y \in \mathcal{Y}_\gamma\} \subseteq \{0,1\}^U =: A$. Since each $\alpha \in \mathcal{P}$ has at most $2^{|Z|} = 2^{q^2 - |V'| - |U|}$ extensions in $\mathcal{Y}_\gamma$,
$$\frac{|\mathcal{P}|}{|A|} \;=\; \frac{|\mathcal{P}|}{2^{|U|}} \;\ge\; \frac{|\mathcal{Y}_\gamma|}{2^{q^2 - |V'|}} \;\ge\; \frac{1}{\prod_{i=1}^k |G_i|}.$$
Now define $f : \{0,1\}^{U \sqcup Z} \to \mathbb{F}_2$ and $h^i : \{0,1\}^{U \sqcup Z} \to \mathbb{F}_2$ ($i = 1, \dots, k$) by restricting $F_{k+1, n}$ and $g^i$ to $V' = \gamma$ and $W_{\mathrm{pad}} = 0$, so $f = \sum_{i=1}^k h^i$. For each $i \in \{1, \dots, k\}$, let $W_i := S_i \cap U = \bigsqcup_{a \in J_i} U_a$ and $\mathcal{P}_i := \{\alpha|_{W_i} : \alpha \in \mathcal{P}\}$. For every $\beta \in \mathcal{P}_i$, there exists $y \in \mathcal{Y}_\gamma$ with $y|_{W_i} = \beta$; since $(y, 0)$ passes through $v_i$ in $G_i$, the fixed partial assignment $\tilde{\beta} := (\gamma|_{S_i \cap V'},\, 0|_{V(v_i) \cap W_{\mathrm{pad}}},\, \beta)$ on $V(v_i)$ belongs to $\Pi(v_i)$. Moreover, $h^i|_{\beta}$ is obtained from $g^i|_{\tilde{\beta}}$ by applying the fixed linear restriction map $R_i$ that sets $V' \setminus S_i$ to $\gamma|_{V' \setminus S_i}$ and $W_{\mathrm{pad}} \setminus V(v_i)$ to $0$. Because a linear map cannot increase dimension, Lemma 1 gives
$$d_i \;:=\; \dim_{\mathbb{F}_2} \mathrm{span}_{\mathbb{F}_2}\!\left\{h^i|_{\beta} : \beta \in \mathcal{P}_i\right\} \;\le\; \dim_{\mathbb{F}_2} \mathrm{span}_{\mathbb{F}_2}\!\left\{g^i|_{\tilde{\beta}} : \tilde{\beta} \in \Pi(v_i)\right\} \;\le\; \mathrm{SIZE}(\mathcal{B}_i) \;\le\; \mathrm{SIZE}(\mathcal{B}).$$
By Lemma 3(3) (Multi-Slope Simultaneous Completion), for every $\alpha^* \in \mathcal{P}$ there exists $\delta_{\alpha^*} \in \{0,1\}^Z$ such that $f(\alpha, \delta_{\alpha^*}) = F_{k+1, q}(\alpha, \gamma, \delta_{\alpha^*}) = \mathbf{1}[\alpha = \alpha^*]$ for all $\alpha \in \mathcal{P}$. Finally, since $i \in J_i$ implies $|W_i| \ge |U_i| \ge \frac{\sqrt{R}}{2^k}$ for every $i \in \{1, \dots, k\}$, Lemma 2 (Dense Tensor Kernel Lemma) yields
$$\mathrm{SIZE}(\mathcal{B}) \;\ge\; \frac{|\mathcal{P}|}{|A|} \cdot \frac{\min_{1 \le i \le k} 2^{|W_i|}}{k} \;\ge\; \frac{2^{\sqrt{R} / 2^k}}{k \prod_{i=1}^k |G_i|}.$$

### 4.3 Quantitative Verification for Constant $k$ and Growing $k(n) \le \lfloor \frac{1}{2} \log_2 \log_2 n \rfloor$
- **Constant $k \ge 1$:** For $q = q(n) > \frac{1}{2}\sqrt{n}$, we have $\frac{\sqrt{R}}{2^k} > \frac{(q/4)^{1/2^k}}{2^{2k+3}} = \Omega_k\!\left(n^{1/2^{k+1}}\right)$. Whenever $|G| = \sum_{i=1}^k |G_i| = n^{O(1)}$, $\prod_{i=1}^k |G_i| = n^{O(k)}$, so $\mathrm{SIZE}(\mathcal{B}) = 2^{\Omega_k(n^{1/2^{k+1}})}$.
- **Growing $k = k(n) \le \lfloor \frac{1}{2} \log_2 \log_2 n \rfloor$:** Let $n \ge 2^{4096}$, write $u := \sqrt{\log_2 n} \ge 64$, and take $1 \le k \le \lfloor \log_2 u \rfloor = \lfloor \frac{1}{2} \log_2 \log_2 n \rfloor$, so $2^k \le u$ and $2^{k-1} \le u/2$. Since $q > \frac{1}{2}\sqrt{n}$, we have $\log_2(q/4) > \frac{1}{2} u^2 - 3$. First,
  $$(2k + 5) 2^{k-1} \;\le\; (2 \log_2 u + 5) \cdot \frac{u}{2} \;=\; u \log_2 u + \frac{5}{2} u \;<\; \frac{1}{2} u^2 - 3$$
  for all $u \ge 64$ (at $u = 64$, LHS $= 544 < 2045 =$ RHS, and $\frac{d}{du}(\frac{1}{2}u^2 - u\log_2 u - \frac{5}{2}u) = u - \log_2 u - \frac{1}{\ln 2} - \frac{5}{2} > 0$ for all $u \ge 64$). Hence $q \ge 4 \cdot 2^{(2k+5)2^{k-1}}$ holds automatically (as does $q \ge 2k+1$), so $R \ge 2$ and
  $$\log_2\!\left(\frac{\sqrt{R}}{2^k}\right) \;>\; \frac{\log_2(q/4)}{2^k} - (2k + 3) \;>\; \frac{\frac{1}{2} u^2 - 3}{u} - (2 \log_2 u + 3) \;>\; \frac{1}{2} u - 2 \log_2 u - 4 \;\ge\; \frac{1}{4} u$$
  for all $u \ge 64$ (at $u = 64$, $\frac{1}{2}(64) - 2(6) - 4 = 16 = \frac{1}{4}(64)$, and $\frac{d}{du}(\frac{1}{4} u - 2 \log_2 u) = \frac{1}{4} - \frac{2}{u \ln 2} > 0$ for all $u \ge 64$). Therefore $\frac{\sqrt{R}}{2^k} > 2^{\frac{1}{4} \sqrt{\log_2 n}}$, whereas for any $|G| \le n^C$ (any constant $C \ge 1$), $\log_2\!\left(k \prod_{i=1}^k |G_i|\right) \le \log_2 k + k C \log_2 n = O(C \log n \cdot \log\log n) = o\!\left(2^{\frac{1}{4}\sqrt{\log_2 n}}\right)$. Thus $\mathrm{SIZE}(\mathcal{B}) = 2^{2^{\Omega(\sqrt{\log n})}}$. This proves Theorem 2 and Corollary 2. $\square$

---

## 5. Proof of Theorem 1 ($\mathcal{P}(1\text{-}\oplus\mathrm{BP1}) \not\subseteq \mathcal{P}(k^*\text{-}\oplus\mathrm{BP1})$ for All Constant $k \ge 1$)

### 5.1 Explicit Function Family $H_{k, n}$ and Upper Bound in $1\text{-}\oplus\mathrm{BP1}$
Fix an integer $k \ge 1$, and set
$$c \;:=\; \lceil \log_2(4k) \rceil, \qquad M \;:=\; 2^c \in [4k, 8k).$$
Set the explicit prime threshold
$$P_0(k) \;:=\; \max\!\Big(2^{27} k^4,\; 2^{(2k+5)2^{k-1} + 2}\Big).$$
For any $n \ge c P_0(k) + P_0(k)^2$, let $p = p(n)$ be the largest prime with $c p + p^2 \le n$. (Writing $L := \lfloor \frac{\sqrt{4n + c^2} - c}{2} \rfloor \ge P_0(k)$, Bertrand's postulate yields a prime $p \in (\lfloor L/2 \rfloor, L]$, so $p = \Theta(\sqrt{n})$, and for $n \ge n_0(k)$ sufficiently large, $p \ge P_0(k) > M$.) Partition the $n$ input variables into:
- $c$ disjoint blocks $X^{(1)}, \dots, X^{(c)}$, each of $p$ variables $X^{(j)} = (x^{(j)}_0, \dots, x^{(j)}_{p-1})$, with $X := (X^{(1)}, \dots, X^{(c)})$,
- an affine-plane grid $Y = (y_{a, b})_{(a, b) \in \mathbb{F}_p^2}$ of $p^2$ variables,
- $n - (cp + p^2)$ unused padding variables $W_{\mathrm{pad}}$.

Define the slope selector $I : (\{0,1\}^p)^c \to \{0, 1, \dots, M-1\}$ and the Boolean function $H_{k, n} : \{0,1\}^n \to \{0,1\}$ by
$$I(X) \;:=\; \sum_{j=1}^c 2^{j-1}\, \mathrm{WS}_p(X^{(j)}), \qquad H_{k, n}(X, Y, W_{\mathrm{pad}}) \;:=\; g_{I(X)}(Y).$$

**Upper bound (`1-⊕BP1`):** Fix the canonical variable ordering $\Pi := (x^{(1)}_0, \dots, x^{(1)}_{p-1}, x^{(2)}_0, \dots, x^{(c)}_{p-1})$ on $X$. Build a $\oplus\text{-}\mathrm{BP1}$ $\mathcal{B}$ on $X \sqcup Y \sqcup W_{\mathrm{pad}}$ as follows:
1. For each slope $s \in \{0, \dots, M-1\}$, construct the deterministic width-$2$ OBDD $B_s$ for $g_s(Y)$ in slope-$s$ order $\tau_s$ (as in Section 4.1, with $2p^2 - p$ branching nodes and entry node $\mathrm{entry}(B_s)$, leading to the common target $t$). All $B_0, \dots, B_{M-1}$ have pairwise disjoint branching nodes.
2. For every tuple $(\vec{a}, \vec{b}) \in \mathbb{Z}_p^c \times \{0, 1\}^c$ (there are $(2p)^c$ such tuples), let $s(\vec{b}) := \sum_{j=1}^c 2^{j-1} b_j \in \{0, \dots, M-1\}$, and construct a disjoint deterministic $\Pi$-OBDD $D_{\vec{a}, \vec{b}}$ testing $X$ in fixed order $\Pi$:
   - For each block $j \in \{1, \dots, c\}$, create node $(j, 0, 0)$ labeled $x^{(j)}_0$ and nodes $(j, \ell, \sigma)$ labeled $x^{(j)}_\ell$ for $\ell \in \{1, \dots, p-1\}$ and $\sigma \in \mathbb{Z}_p$ (tracking the partial weighted sum $\sum_{r < \ell} r x^{(j)}_r \bmod p$).
   - Let $\mathrm{next}_j := (j+1, 0, 0)$ if $j < c$, and $\mathrm{next}_c := \mathrm{entry}(B_{s(\vec{b})})$.
   - From node $(j, \ell, \sigma)$: if $\ell \neq a_j$, allow both $b \in \{0, 1\}$; if $\ell = a_j$, include **only** the edge labeled $b = b_j$ (omitting the $(1-b_j)$-edge). For each allowed bit $b$, let $\sigma' := (\sigma + b \ell) \bmod p$. If $\ell < p - 1$, direct the $b$-edge to $(j, \ell + 1, \sigma')$; if $\ell = p - 1$, include the $b$-edge to $\mathrm{next}_j$ **if and only if** $\sigma' = a_j$ (otherwise omit it).
3. Connect the source $s$ via $(2p)^c$ unlabeled edges to the entry nodes $(1, 0, 0)$ of all $D_{\vec{a}, \vec{b}}$. Finally, delete all branching nodes that are unreachable from $s$ or have no directed path to $t$ (this preserves every $s \to t$ path, can only remove unreachable or dead-end nodes, and ensures $s$ is the unique source of indegree $0$ and $t$ is the unique sink of outdegree $0$).

**Verification of $\mathcal{B}$:**
- **Size:** Before pruning, each $D_{\vec{a}, \vec{b}}$ has $c(1 + (p-1)p) = c(p^2 - p + 1)$ branching nodes, and each $B_s$ has $2p^2 - p$ branching nodes. Hence
  $$\mathrm{SIZE}(\mathcal{B}) \;\le\; (2p)^c \cdot c(p^2 - p + 1) + 2^c (2p^2 - p) + 2 \;=\; O_k\!\left(p^{c+2}\right) \;=\; O_k\!\left(n^{(c+2)/2}\right) \;=\; \mathrm{poly}(n).$$
- **Syntactic read-once and unambiguous correctness:** Every directed path follows a subsequence of $\Pi$ inside one $D_{\vec{a}, \vec{b}}$ and then a subsequence of $\tau_{s(\vec{b})}$ inside $B_{s(\vec{b})}$; since $X \cap Y = \emptyset$, $\mathcal{B}$ is a syntactic read-once DAG. On any input $(x, y, w)$, set $a^*_j := s(x^{(j)})$ and $b^*_j := x^{(j)}_{a^*_j} = \mathrm{WS}_p(x^{(j)})$ for $j = 1, \dots, c$. Because each $D_{\vec{a}, \vec{b}}$ is deterministic, it has at most one computation path on $x$, and that path reaches $\mathrm{entry}(B_{s(\vec{b})})$ **if and only if** $x^{(j)}_{a_j} = b_j$ and $s(x^{(j)}) = a_j$ for all $j = 1, \dots, c$, i.e., **if and only if** $(\vec{a}, \vec{b}) = (\vec{a}^*, \vec{b}^*)$. Thus:
  - Every branch $(\vec{a}, \vec{b}) \neq (\vec{a}^*, \vec{b}^*)$ terminates strictly inside $X$ (producing $0$ accepting paths and querying *no* $Y$-variables).
  - The unique branch $(\vec{a}^*, \vec{b}^*)$ enters $B_{s(\vec{b}^*)} = B_{I(x)}$ with multiplicity $1$, which produces $1$ accepting path if $g_{I(x)}(y) = 1$ and $0$ otherwise.
  Hence $\mathcal{B}$ computes $H_{k, n}$ in parity mode (and is in fact unambiguous).
- **Explicit guiding graph ordering $G$ (Definition 1):** Construct $G$ as a complete binary tree of depth $cp$ querying $X$ in order $\Pi$ (size $2^{cp} - 1$), whose $2^{cp}$ leaf-edges corresponding to assignment $x \in \{0,1\}^{cp}$ transition to a shared chain testing $Y$ in order $\tau_{I(x)}$ followed by $W_{\mathrm{pad}}$ in fixed order, ending at $t$ (total size $|G| = (2^{cp} - 1) + M(n - cp) + 2$). Every branching node of $G$ has outdegree $2$ (one $0$-edge, one $1$-edge) and every variable of $X \sqcup Y \sqcup W_{\mathrm{pad}}$ is tested **exactly once** on every $s \to t$ path. On every input $a = (x, y, w)$, the variable list of $G$ is $\Pi \circ \tau_{I(x)} \circ \pi_{\mathrm{pad}}$, and **every** computation path for $a$ in $\mathcal{B}$ (whether accepting or terminating early inside any $D_{\vec{a}, \vec{b}}$ or $B_{I(x)}$) queries a subsequence of $\Pi \circ \tau_{I(x)} \circ \pi_{\mathrm{pad}}$. Thus $\mathcal{B}$ is a graph-driven $\oplus\text{-}\mathrm{BP1}$ ($1\text{-}\oplus\mathrm{BP1}$), proving $H_k \in \mathcal{P}(1\text{-}\oplus\mathrm{BP1})$.

---

### 5.2 Exponential Lower Bound Against $k^*\text{-}\oplus\mathrm{BP1}$
Let $p \ge P_0(k)$, $n \ge c p + p^2$, and let $\mathcal{B}' = (\mathcal{B}'_1, \dots, \mathcal{B}'_k)$ be any $(G'_1, \dots, G'_k)$-driven sum of $k$ graph-driven $\oplus\text{-}\mathrm{BP1}$s computing $H_{k, n}$, with total ordering size $|G'| = \sum_{i=1}^k |G'_i|$.

Assume that
$$|G'| \;\le\; \frac{1}{1024\, p\, k^2}\, \exp\!\left(\frac{p}{2^{17} k^4}\right) \qquad (= 2^{\Omega_k(\sqrt{n})});$$
otherwise the first branch of Theorem 1(2) already holds.

As in Section 4.2, set $C_k := 2^{k+2}$, $R := \left\lfloor \frac{(p/4)^{1/2^{k-1}}}{2^{2k+4}} \right\rfloor \ge 2$ (using $p \ge P_0(k) \ge 2^{(2k+5)2^{k-1} + 2}$), and $t_m := C_k^{2^{k-m+1} - 2} R^{2^{k-m}}$ ($m = 1, \dots, k$), so $\sum_{m=1}^k t_m < 2 t_1 \le \lfloor p/2 \rfloor$ and $\frac{\sqrt{R}}{2^k} > \frac{(p/4)^{1/2^k}}{2^{2k+3}}$.

Fix $W_{\mathrm{pad}} = 0$ throughout. For each $i \in \{1, \dots, k\}$, define the cut
$$K_i \;:=\; \left\{v \in G'_i : v \text{ is labeled by a } Y\text{-variable and } |V(v) \cap Y| = t_i\right\}.$$
Because $G'_i$ tests every variable of $X \sqcup Y \sqcup W_{\mathrm{pad}}$ exactly once on every $s \to t$ path and $t_i < p^2$, **every** $s \to t$ path in $G'_i$ contains a **unique** node in $K_i$ (the node testing the $(t_i + 1)$-th variable of $Y$ along that path). For $(x, y) \in \{0,1\}^{cp} \times \{0,1\}^{p^2}$, denote by $v_i(x, y) \in K_i$ this unique cut node on the path of $(x, y, 0)$ in $G'_i$.

For every $v \in K_i$, let $S(v) := V(v) \cap Y$ (so $|S(v)| = t_i$). By Lemma 3(1) (Incidence Pigeonhole), **at most one** slope $s \in \{0, \dots, M-1\}$ satisfies $N(S(v), s) < \sqrt{t_i}$. Define $\sigma_i(v) \in \{0, \dots, M-1\}$ to be that unique slope if it exists, and $\sigma_i(v) := 0$ otherwise. Write $\sigma_i(v) = \sum_{j=1}^c 2^{j-1} b_{i, j}(v)$ in binary with $b_{i, j}(v) \in \{0, 1\}$.

**Step 1 (Cut-duplication & variable-contraction reduction to Lemma 5):** Fix $i \in \{1, \dots, k\}$, a nonempty subset $S \subseteq \{1, \dots, c\}$, an assignment $y \in \{0,1\}^{p^2}$, and let $j_0 := \min(S)$. Fix all other $X$-blocks $x^{(-j_0)} := (x^{(j)})_{j \neq j_0}$ arbitrarily, and define the node labeling $\chi : K_i \to \{0, 1\}$ by $\chi(v) := \bigoplus_{j \in S} b_{i, j}(v)$. We construct a complete deterministic $\mathrm{BP1}$ $D$ on $X^{(j_0)}$ of size $\le 2 |G'_i|$ computing $h(x^{(j_0)}) := \chi(v_i(x, y))$:
- Partition the nodes of $G'_i$ into three pairwise disjoint sets:
  $$V_{\mathrm{pre}} := \{w \in G'_i \setminus \{t\} : w \notin K_i,\; |V(w) \cap Y| \le t_i\}, \qquad K_i, \qquad V_{\mathrm{post}} := \{w \in G'_i : |V(w) \cap Y| \ge t_i + 1\}.$$
  Note $s \in V_{\mathrm{pre}}$ and $t \in V_{\mathrm{post}}$. No edge $(w, w')$ of $G'_i$ can jump directly from $V_{\mathrm{pre}}$ to $V_{\mathrm{post}}$ (that would require $|V(w) \cap Y| = t_i$ and $w$ labeled by a $Y$-variable, forcing $w \in K_i$), and $|V(\cdot) \cap Y|$ is non-decreasing along edges so no edge leaves $K_i \sqcup V_{\mathrm{post}}$ back into $V_{\mathrm{pre}} \sqcup K_i$.
- Form a deterministic DAG $\widetilde{G}_i$ on node set $V_{\mathrm{pre}} \sqcup K_i \sqcup (V_{\mathrm{post}} \times \{0, 1\})$ with two sinks $(t, 0)$ (output $0$) and $(t, 1)$ (output $1$): keep all edges inside $V_{\mathrm{pre}} \sqcup K_i$; redirect each outgoing edge $(v, w')$ from $v \in K_i$ to $(w', \chi(v))$; and replicate each edge $(w, w')$ inside $V_{\mathrm{post}}$ as $((w, a), (w', a))$ for $a \in \{0, 1\}$. Clearly $|\widetilde{G}_i| = |V_{\mathrm{pre}}| + |K_i| + 2|V_{\mathrm{post}}| \le 2 |G'_i|$.
- Hardwire $Y = y$, $W_{\mathrm{pad}} = 0$, and $X^{(j)} = x^{(j)}$ ($j \neq j_0$) by contracting every node of $\widetilde{G}_i$ labeled by a fixed variable $z$ with assigned bit $e$ (redirecting incoming edges to its unique $e$-successor and deleting the node). Because every path from $s$ to $\{(t, 0), (t, 1)\}$ in $\widetilde{G}_i$ tested every variable of $X \sqcup Y \sqcup W_{\mathrm{pad}}$ **exactly once**, the resulting program $D$ is a *complete* deterministic $\mathrm{BP1}$ on $X^{(j_0)}$ with $\mathrm{SIZE}(D) \le |\widetilde{G}_i| \le 2 |G'_i|$, outputting $\chi(v_i(x, y)) = h(x^{(j_0)})$.

**Step 2 (Fourier upper bound on $\Pr_{x}[I(x) = \sigma_i(v_i(x, y))]$):** Apply Lemma 5 to $D$ (with size $S_D \le 2 |G'_i| \le 2 |G'|$), choosing
$$m_0 \;:=\; \left\lfloor \frac{p}{16 k} \right\rfloor, \qquad \varepsilon \;:=\; \frac{1}{256 k^2}.$$
Because $p \ge P_0(k) \ge 2^{27} k^4 \ge 256 k$, we have $m_0 \ge 16 \ge 4$, $m_0 \ge \frac{p}{32 k}$, and $\lfloor m_0 / 4 \rfloor \ge \frac{m_0}{4} - 1 \ge \frac{p}{128 k} - 1 \ge \frac{p}{256 k}$, so
$$\frac{m_0 \lfloor m_0/4 \rfloor^2}{p^2} \;\ge\; \frac{p}{32 \cdot 256^2 k^3} \;=\; \frac{p}{2^{21} k^3}.$$
Write $z := \frac{p}{2^{21} k^3} \ge 64 k$. Then $2 p\, e^{-z} = 2^{22} k^3 z\, e^{-z} \le \frac{1}{16 k}$ holds iff $e^z / z \ge 2^{26} k^4$. Since $e^z / z > 2^z / z$ and $z \ge 64 k$, we have $2^z / z \ge 2^{64k} / (64k) = 2^{64k - 6} / k \ge 2^{26} k^4$ for all $k \ge 1$ (as $k^5 \le 2^{5k} \implies 2^{32} k^5 \le 2^{32 + 5k} < 2^{64k}$). Next, by our hypothesis on $|G'|$,
$$\sqrt{2 p S_D}\, e^{-\varepsilon^2 p / 4} \;\le\; 2 \sqrt{p |G'|}\, e^{-p / (2^{18} k^4)} \;\le\; \frac{1}{16 k}.$$
Summing the four terms of Lemma 5 gives, for every fixed $y$ and $x^{(-j_0)}$,
$$\left|\mathbb{E}_{x^{(j_0)}}\!\left[(-1)^{\left(\bigoplus_{j \in S} b_{i, j}(v_i(x, y))\right) \oplus \mathrm{WS}_p(x^{(j_0)})}\right]\right| \;\le\; \frac{1}{16 k} + \frac{1}{16 k} + \frac{1}{16 k} + \frac{1}{16 k} \;=\; \frac{1}{4 k}.$$
Multiplying by the constant sign $(-1)^{\bigoplus_{j \in S \setminus \{j_0\}} \mathrm{WS}_p(x^{(j)})}$ and averaging over $x^{(-j_0)}$ preserves the $\frac{1}{4k}$ bound. Now expand the indicator $\mathbf{1}[I(x) = \sigma_i(v_i(x, y))]$ over $\{0, 1\}^c$:
$$\mathbf{1}\!\left[I(x) = \sigma_i(v_i(x, y))\right] \;=\; \prod_{j=1}^c \frac{1 + (-1)^{b_{i,j}(v_i(x,y)) \oplus \mathrm{WS}_p(x^{(j)})}}{2} \;=\; \frac{1}{2^c} \sum_{S \subseteq \{1, \dots, c\}} (-1)^{\left(\bigoplus_{j \in S} b_{i,j}(v_i(x,y))\right) \oplus \left(\bigoplus_{j \in S} \mathrm{WS}_p(x^{(j)})\right)}.$$
Taking expectation over uniform $x \in (\{0,1\}^p)^c$ (using $2^c = M \ge 4k$) yields, for every $i \in \{1, \dots, k\}$ and every $y \in \{0,1\}^{p^2}$,
$$\Pr_{x}\!\left[I(x) = \sigma_i(v_i(x, y))\right] \;\le\; \frac{1}{2^c} + \frac{2^c - 1}{2^c} \cdot \frac{1}{4 k} \;<\; \frac{1}{4 k} + \frac{1}{4 k} \;=\; \frac{1}{2 k}.$$

**Step 3 (Averaging, Venn-Cell Extraction, and Dense Tensor Kernel Lemma):** Taking a union bound over $i = 1, \dots, k$ and averaging over uniform $y \in \{0,1\}^{p^2}$,
$$\Pr_{x, y}\!\left[\exists\, i \in \{1, \dots, k\} \text{ with } I(x) = \sigma_i(v_i(x, y))\right] \;<\; k \cdot \frac{1}{2k} \;=\; \frac{1}{2}.$$
Hence there exists a fixed assignment $x^* \in (\{0,1\}^p)^c$ (set $s^* := I(x^*) \in \{0, \dots, M-1\}$) such that for strictly more than half of all $y \in \{0,1\}^{p^2}$, we have $s^* \neq \sigma_i(v_i(x^*, y))$ for all $i \in \{1, \dots, k\}$. By definition of $\sigma_i$, whenever $s^* \neq \sigma_i(v)$, we necessarily have $N(S(v), s^*) \ge \sqrt{t_i}$.

By pigeonhole over the at most $\prod_{i=1}^k |G'_i|$ tuples in $K_1 \times \dots \times K_k$, there exists a single tuple $v = (v_1, \dots, v_k) \in K_1 \times \dots \times K_k$ such that:
1. $S_i := V(v_i) \cap Y$ satisfies $|S_i| = t_i$ and $N(S_i, s^*) \ge \sqrt{t_i}$ for **all** $i \in \{1, \dots, k\}$, and
2. $\mathcal{Y}_v := \{y \in \{0,1\}^{p^2} : (x^*, y, 0) \text{ passes through } v_i \text{ in } G'_i \text{ for all } i \in \{1, \dots, k\}\}$ satisfies
   $$|\mathcal{Y}_v| \;>\; \frac{2^{p^2}}{2 \prod_{i=1}^k |G'_i|}.$$

Apply Lemma 4(2) (Multi-Scale Venn-Cell Extraction) to $S_1, \dots, S_k$ and slope $s^*$, producing $U = \bigsqcup_{a=1}^k U_a \subseteq S_{\mathrm{tot}} := \bigcup_{i=1}^k S_i$ with $|U_a| \ge \frac{\sqrt{R}}{2^k}$, $|U \cap L_{s^*, d}| \le 1$, and $W_i := S_i \cap U = \bigsqcup_{a \in J_i} U_a$ with $i \in J_i$. Set $V' := S_{\mathrm{tot}} \setminus U$ and $Z := \mathbb{F}_p^2 \setminus S_{\mathrm{tot}}$. Choose $\gamma \in \{0,1\}^{V'}$ maximizing $|\mathcal{Y}_\gamma| \ge \frac{2^{p^2 - |V'|}}{2 \prod_{i=1}^k |G'_i|}$, and let $\mathcal{P} := \{y|_U : y \in \mathcal{Y}_\gamma\} \subseteq \{0,1\}^U =: A$. Then
$$\frac{|\mathcal{P}|}{|A|} \;\ge\; \frac{1}{2 \prod_{i=1}^k |G'_i|}.$$
Restricting $H_{k, n}$ and $g^i := \mathrm{Res}(\mathcal{B}'_i)$ to $X = x^*$, $V' = \gamma$, and $W_{\mathrm{pad}} = 0$ produces $f = \sum_{i=1}^k h^i$ on $U \sqcup Z$, where $f(\alpha, \delta) = g_{s^*}(\alpha, \gamma, \delta)$. For each $i \in \{1, \dots, k\}$ and each $\beta \in \mathcal{P}_i := \{\alpha|_{W_i} : \alpha \in \mathcal{P}\}$, the partial assignment $\tilde{\beta} := (x^*|_{V(v_i) \cap X},\, \gamma|_{S_i \cap V'},\, 0|_{V(v_i) \cap W_{\mathrm{pad}}},\, \beta)$ on $V(v_i)$ belongs to $\Pi(v_i)$, and $h^i|_{\beta}$ is the image of $g^i|_{\tilde{\beta}}$ under the fixed linear restriction map setting $X \setminus V(v_i)$ to $x^*|_{X \setminus V(v_i)}$, $V' \setminus S_i$ to $\gamma|_{V' \setminus S_i}$, and $W_{\mathrm{pad}} \setminus V(v_i)$ to $0$. By Lemma 1,
$$d_i \;:=\; \dim_{\mathbb{F}_2} \mathrm{span}_{\mathbb{F}_2}\!\left\{h^i|_{\beta} : \beta \in \mathcal{P}_i\right\} \;\le\; \mathrm{SIZE}(\mathcal{B}'_i) \;\le\; \mathrm{SIZE}(\mathcal{B}').$$
By Lemma 3(2) (Single-Slope Completion, valid since $|S_{\mathrm{tot}}| \le \lfloor p/2 \rfloor$), for every $\alpha^* \in \mathcal{P}$ there exists $\delta_{\alpha^*} \in \{0,1\}^Z$ with $f(\alpha, \delta_{\alpha^*}) = g_{s^*}(\alpha, \gamma, \delta_{\alpha^*}) = \mathbf{1}[\alpha = \alpha^*]$ for all $\alpha \in \mathcal{P}$. Finally, since $|W_i| \ge |U_i| \ge \frac{\sqrt{R}}{2^k} > \frac{(p/4)^{1/2^k}}{2^{2k+3}}$, Lemma 2 (Dense Tensor Kernel Lemma) yields
$$\mathrm{SIZE}(\mathcal{B}') \;\ge\; \frac{|\mathcal{P}|}{|A|} \cdot \frac{\min_{1 \le i \le k} 2^{|W_i|}}{k} \;\ge\; \frac{2^{\sqrt{R} / 2^k}}{2 k \prod_{i=1}^k |G'_i|} \;>\; \frac{2^{(p/4)^{1/2^k} / 2^{2k+3}}}{2 k \prod_{i=1}^k |G'_i|}.$$
Since $p = \Theta(\sqrt{n})$, whenever $|G'| = n^{O(1)}$ we have $|G'| \le \frac{1}{1024 p k^2} e^{p/(2^{17}k^4)}$ for all sufficiently large $n$, and therefore $\mathrm{SIZE}(\mathcal{B}') = 2^{\Omega_k(n^{1/2^{k+1}})}$. This completes the proof of Theorem 1 and Corollary 1. $\square$

---

## 6. Mechanical Verification Summary (`verify.py`)

The standalone pure-stdlib exact script `verify.py` (passing `.venv/bin/python -B -W error -u` with strict AST purity: `int`/`Fraction`/`itertools` + exact integer `math` only, zero `float`/`complex`/`/`/`**`/`pow()`/`random`) independently verifies every core construction and lemma:

1. **Suite 1 (`AST_PURITY_OK`):** Self-audits `verify.py`'s AST for strict purity.
2. **Suite 2 (Theorem 2 Upper Bound):** Exhaustively builds and checks $B_0, \dots, B_k$ and $F_{k+1, q}$ on all $2^9 = 512$ inputs for $q = 3$ ($k = 1, 2$), plus structural/exact-size checks $(k+1)(2q^2-q)+2$ for $q = 5$ ($k = 1, 2, 3, 4$), verifying DAG acyclicity, syntactic read-once, unambiguous $g_s$ counts, exact $F_{k+1, q}$ parity, and every computation path (including dead-ends) respecting $G_s$.
3. **Suite 3 (Theorem 1 Upper Bound):** Exhaustively builds and checks the unambiguous $1\text{-}\oplus\mathrm{BP1}$ $\mathcal{B}$ and explicit graph ordering $G$ on all $2^{12} = 4096$ inputs for $(p=3, c=1, M=2)$, and on $567$ structured inputs covering all $4$ slopes for the exact $k = 1$ Theorem 1 instance $(p=5, c=2, M=4)$ (pruned size $1542$), confirming unique source $s$, unique target $t$, and Definition 1 $G$-guidance on every computation path (accepting and dead-end).
4. **Suite 4 (Lemma 3):** Verifies Incidence Pigeonhole on $\mathbb{F}_q^2$ ($q \in \{3, 5, 7\}$) and exact $\mathbb{F}_2$ full rank $q + k$ and exact indicator property $F_{k+1, q}(\alpha, \gamma, \delta_{\alpha^*}) = \mathbf{1}[\alpha = \alpha^*]$ for $(q, k) \in \{(5, 1), (5, 2), (7, 1), (7, 2), (7, 3), (11, 4)\}$.
5. **Suite 5 (Lemma 4 & Growing-$k$ Arithmetic):** Verifies exact integer scale identities $t_{m+1} C_k = \sqrt{t_m}$ for $k = 1..4$, runs the Venn-cell extraction algorithm on adversarial nested/overlapping/disjoint set configurations on $\mathbb{F}_{1031}^2$ and $\mathbb{F}_{16411}^2$, and verifies the growing-$k$ threshold $k(n) \le \lfloor \frac{1}{2}\log_2\log_2 n \rfloor$ via exact integer powers of $2$.
6. **Suite 6 (Lemma 2):** Verifies the Dense Tensor Kernel Lemma via exact $\mathbb{F}_2$ Gaussian elimination on overlapping hypergraphs with non-product dense subsets $\mathcal{P} \subsetneq A$, constructing explicit nonzero kernel vectors $z \in \bigcap_i \ker(\Psi_i)$ and confirming $\mathrm{codim}_{Z_{\mathcal{P}}}(\widetilde{K}_i) \le d_i |A_{\bar{J}_i}|$.
7. **Suite 7 (Lemma 5):** Verifies the exact integer second-moment identity $\sum_{r \in \mathbb{Z}_p} B(P, r)^2 = \sum_{y, y' \in P} Z_{y, d(y,y')}(y')$ for $p \in \{3, 5, 7\}$, the exact factorial bound $(2n)! \ge 2^n n!$, exact rational Hoeffding tail comparison, exact Fourier indicator expansion ($c = 1, 2, 3$), and exact residue distribution on $\mathbb{Z}_7$.
8. **Suite 8 (Cut-Duplication & Contraction):** Exhaustively constructs the duplicated DAG $\widetilde{G}$ and contracted complete deterministic $\mathrm{BP1}$ $D$ from a nontrivial adaptive interleaved graph ordering $G$ on $(X, Y)$, confirming $|D| \le |\widetilde{G}| \le 2|G|$, completeness on $X$, and exact agreement with $\chi(v(x, y))$ on all $2^7 = 128$ inputs.
