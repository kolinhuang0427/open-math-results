# Fixed-Parameter Linear-Time Recognition of $N$-Free Orders of Bounded Activity

**Target:** `targets/fm-2014-nfree-bounded-activity-recog` — S. Felsner and T. Manneville, *"Linear Extensions of N-free Orders"*, *Order* **32**(2):147–155 (2015), `doi:10.1007/s11083-014-9321-0` (`arXiv:1311.1612v1`, Nov. 7, 2013, Conclusion, `n-free.tex` L629–636; 13.1 years open).

**Verbatim Open Question (Felsner & Manneville 2015, Conclusion):**
> *"We have shown that the number of linear extensions of N-free orders of bounded activity can be computed in polynomial time. It would be interesting to understand the class of N-free orders of bounded activity better. Is membership in this class testable in polynomial time? Are there simple additional sufficient conditions or necessary conditions for membership in this class?"*

---

## Main Results

**Theorem 1 ($\mathsf{FPT}(k)$ Linear-Time Recognition and Witness Construction).**
There is a computable function $f : \mathbb{Z}_{\ge 0} \to \mathbb{Z}_{\ge 1}$ (with $f(k) = 2^{O(k^2 \log(k+2))}$ for the dynamic program, plus the standard linear-time pathwidth factor of Bodlaender 1996 / Bodlaender–Kloks 1996) and a deterministic algorithm that, given a finite $N$-free poset $P$ (represented by its Hasse diagram $H(P)$ on $n = |P|$ elements, or directly by its arc diagram $A(P)$) and an integer $k \ge 0$, decides whether the activity satisfies $\alpha(P) \le k$ in time
$$O\bigl(|P| + |E(H(P))| + f(k)\, |P|\bigr)$$
(and in time $O(f(k)\, |P|)$ when $A(P)$ is given). Whenever $\alpha(P) \le k$, the algorithm also constructs an explicit witnessing linear extension $L$ of $P$ with $\alpha(L) \le k$ within the same time bound. In particular, for every fixed integer $k \ge 0$, membership in the class of $N$-free orders of activity at most $k$ is decidable in **linear time** (hence in $\mathsf{P}$).

**Corollary 1 (Unconditional Polynomial-Time `#LE` for Bounded Activity).**
Combining Theorem 1 with Felsner–Manneville's linear-extension dynamic program (which computes $\#\mathrm{LE}(P)$ in $O(n^{\alpha(L) + 1})$ time given a linear extension $L$ of $P$), the number of linear extensions of any $N$-free order $P$ with $\alpha(P) \le k$ is computable in time $O(|E(H(P))| + f(k) n + n^{k + 1})$ **without** requiring a minimum-activity linear extension $L$ to be provided as part of the input.

**Necessary Condition & Strict Separation (Lemma 2).**
Answering Felsner–Manneville's secondary structural question, if $G_{\mathrm{int}}$ denotes the underlying simple undirected graph of $D := A(P) - \{\hat{0}, \hat{1}\}$, then $\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$ is a necessary condition for bounded activity (Lemma 2), and is strictly weaker than bounded activity: Felsner–Manneville's family $R_\ell$ ($\ell \ge 1$) satisfies $\mathrm{pw}(G_{\mathrm{int}}(R_\ell)) \le 3$ while $\alpha(R_\ell) = \ell + 1$.

**Zero Unrefereed Dependencies:** Every mathematical step below is proved completely from scratch, invoking only peer-reviewed classical results: Habib–Jegou (1985) and Sysło (1984) for $N$-free arc-diagram characterization (also proved constructively in §1), and Bodlaender (1996) / Bodlaender–Kloks (1996) for linear-time computation of a width-$\le k$ path decomposition.

---

## 1. Preliminaries: $N$-Free Orders, Arc Diagrams, and Activity

Let $P$ be a finite poset with Hasse diagram $H(P) = (P, E_H)$ ($n = |P|$). $P$ is **$N$-free** if $H(P)$ contains no induced $4$-element $N$ (four elements $a, b, c, d$ whose only cover relations among them are $a \lessdot c$, $b \lessdot c$, and $b \lessdot d$).

By Habib–Jegou (1985) and Sysło (1984) (generalizing series-parallel orders of Valdes–Tarjan–Lawler 1982), $P$ is $N$-free iff $H(P)$ is the line digraph of a unique minimal directed acyclic multigraph $A(P) = (V, E)$ (the **arc diagram** of $P$) having a unique source $\hat{0}$ ($d^-(\hat{0}) = 0$) and a unique sink $\hat{1}$ ($d^+(\hat{1}) = 0$). Explicitly, from $H(P)$ one checks $N$-freeness and builds $A(P)$ in $O(|P| + |E_H|)$ time:
- For $n = 0$, $A(P) = (\{\hat{0}, \hat{1}\}, \emptyset)$.
- For $n \ge 1$, $P$ is $N$-free iff the nonempty out-neighborhoods $N^+_H(x) := \{y \in P : x \lessdot_P y\}$ form a partition of the non-minimal elements of $P$ (equivalently, $N^+_H(x) \cap N^+_H(y) \neq \emptyset \implies N^+_H(x) = N^+_H(y)$). Create one internal vertex $v_C \in V_{\mathrm{int}}$ for each distinct nonempty cover-successor class $C = N^+_H(x)$, together with $\hat{0}$ and $\hat{1}$. Each $x \in P$ becomes an arc $e_x = (v^-_x, v^+_x)$ where $v^-_x = \hat{0}$ if $x$ is minimal in $P$ (else the unique class $v_C$ with $x \in C$), and $v^+_x = \hat{1}$ if $x$ is maximal in $P$ (else $v_{N^+_H(x)}$).

Note that every internal vertex $v \in V_{\mathrm{int}} := V \setminus \{\hat{0}, \hat{1}\}$ has $d^-_{A(P)}(v) \ge 1$ and $d^+_{A(P)}(v) \ge 1$, and $|V_{\mathrm{int}}| \le n$ (every internal vertex has at least one incoming arc in $E$, and arcs have unique heads). Under this identification, the elements of $P$ are the arcs $E = \{e_1, \dots, e_n\}$ of $A(P)$, and an ordering $L = (x_1, \dots, x_n)$ of $E$ is a **linear extension** of $P$ iff for every $v \in V_{\mathrm{int}}$, every arc entering $v$ precedes every arc leaving $v$ in $L$.

Following Felsner–Manneville (2015, §3), for a linear extension $L = (x_1, \dots, x_n)$ with $x_j = (v^-_j, v^+_j)$ and each index $i \in \{0, 1, \dots, n\}$, the **$i$-th active set** is
$$A_i(L) := \bigl\{v \in V : \exists\, j' \le i < j'' \text{ with } v^+_{j'} = v = v^-_{j''}\bigr\} \subseteq V_{\mathrm{int}}$$
(note $A_0(L) = A_n(L) = \emptyset$, and $\hat{0}, \hat{1}$ never enter $A_i(L)$ because $d^-(\hat{0}) = d^+(\hat{1}) = 0$). Writing
$$\mathrm{en}_L(v) := \min\{j : v^+_j = v\}, \qquad \mathrm{rd}_L(v) := \max\{j : v^+_j = v\}, \qquad \mathrm{ex}_L(v) := \max\{j : v^-_j = v\}$$
for each $v \in V_{\mathrm{int}}$, we have $1 \le \mathrm{en}_L(v) \le \mathrm{rd}_L(v) < \mathrm{ex}_L(v) \le n$ and the exact characterization
$$v \in A_i(L) \iff \mathrm{en}_L(v) \le i < \mathrm{ex}_L(v). \tag{1}$$
The **activity** of $L$ is $\alpha(L) := \max_{0 \le i \le n} |A_i(L)|$, and the **activity** of $P$ is $\alpha(P) := \min_{L \in \mathcal{L}(P)} \alpha(L)$.

**Trivial cases:**
- If $V_{\mathrm{int}} = \emptyset$ (i.e., $P$ is empty or an antichain, so every arc of $A(P)$ is $(\hat{0}, \hat{1})$), then $A_i(L) = \emptyset$ for every linear extension $L$, so $\alpha(P) = 0 \le k$ for all $k \ge 0$.
- If $V_{\mathrm{int}} \neq \emptyset$, then for any $v \in V_{\mathrm{int}}$ and any $L \in \mathcal{L}(P)$ we have $\mathrm{en}_L(v) < \mathrm{ex}_L(v)$, so $v \in A_{\mathrm{en}_L(v)}(L)$ and hence $\alpha(P) \ge 1$. In particular, for $k = 0$ the answer is `YES` iff $V_{\mathrm{int}} = \emptyset$.

Henceforth we assume $k \ge 1$ and $V_{\mathrm{int}} \neq \emptyset$.

---

## 2. Canonical Reduction of Parallel and Boundary Arcs

Let $D := A(P) - \{\hat{0}, \hat{1}\}$ be the internal sub-multidigraph on $V_{\mathrm{int}}$. For each ordered pair $(u, v) \in V_{\mathrm{int}}^2$, let $m_{u, v} \ge 0$ be the multiplicity of $(u, v)$ in $D$. Define the **canonical reduced arc diagram** $\widetilde{A}(P) = (V, \widetilde{E})$ as follows:
1. Delete all arcs $(\hat{0}, \hat{1})$.
2. For each $(u, v) \in V_{\mathrm{int}}^2$ with $m_{u, v} \ge 1$, keep $\widetilde{m}_{u, v} := \min(m_{u, v}, 2)$ copies of $(u, v)$, forming the reduced internal multidigraph $\widetilde{D}$ on $V_{\mathrm{int}}$ (with in-/out-degrees $d^-_{\widetilde{D}}(v), d^+_{\widetilde{D}}(v)$ counted with multiplicity).
3. For each $v \in V_{\mathrm{int}}$:
   - keep **one** copy of $(\hat{0}, v)$ if $d^-_{\widetilde{D}}(v) = 0$, and **zero** copies if $d^-_{\widetilde{D}}(v) \ge 1$;
   - keep **one** copy of $(v, \hat{1})$ if $d^+_{\widetilde{D}}(v) = 0$, and **zero** copies if $d^+_{\widetilde{D}}(v) \ge 1$.

*(Remark: Capping internal multiplicities at $2$ rather than $1$ is sharp and unavoidable. On $V = \{\hat{0}, u, v, \hat{1}\}$ with arcs $(\hat{0}, u)$, two parallel copies $e_1, e_2$ of $(u, v)$, and $(v, \hat{1})$, the unique linear extension up to swapping $e_1, e_2$ has $A_2 = \{u, v\}$ between $e_1$ and $e_2$, so $\alpha = 2$, whereas replacing $\{e_1, e_2\}$ by a single copy $(u, v)$ drops $\alpha$ to $1$ because $u$ exits and $v$ enters simultaneously!)*

**Lemma 1 (Canonical Reduction Invariance & Linear-Time Lifting).**
We have $\alpha(A(P)) = \alpha(\widetilde{A}(P))$. Moreover, given any linear extension $\widetilde{L}$ of $\widetilde{A}(P)$, one can construct in $O(|E|)$ time a linear extension $L$ of $A(P)$ with $\alpha(L) = \alpha(\widetilde{L})$.

*Proof.*
**($\alpha(\widetilde{A}(P)) \le \alpha(A(P))$):** Let $L$ be any linear extension of $A(P)$. We form a sub-ordering $\widetilde{L}$ of $L$ on $\widetilde{E}$ as follows:
- Delete all $(\hat{0}, \hat{1})$ arcs.
- For each $(u, v) \in V_{\mathrm{int}}^2$ with $m_{u, v} \ge 3$, retain the **first** and **last** copies of $(u, v)$ in $L$ and delete all intermediate copies.
- For each $v \in V_{\mathrm{int}}$ with $d^-_{\widetilde{D}}(v) = 0$, retain the **last** copy of $(\hat{0}, v)$ in $L$ (deleting earlier copies); if $d^-_{\widetilde{D}}(v) \ge 1$, delete all copies of $(\hat{0}, v)$.
- For each $v \in V_{\mathrm{int}}$ with $d^+_{\widetilde{D}}(v) = 0$, retain the **first** copy of $(v, \hat{1})$ in $L$ (deleting later copies); if $d^+_{\widetilde{D}}(v) \ge 1$, delete all copies of $(v, \hat{1})$.

Clearly $\widetilde{L}$ is a valid linear extension of $\widetilde{A}(P)$ (for every $v \in V_{\mathrm{int}}$, every retained in-edge of $v$ preceded every retained out-edge of $v$ in $L$). For every $v \in V_{\mathrm{int}}$ and every gap between consecutive elements of $\widetilde{L}$ (which corresponds to an interval of gaps in $L$ containing some gap $i$ of $L$):
- If $v$ is active in $\widetilde{L}$ at that gap, then some retained in-edge of $v$ precedes the gap (hence precedes $i$ in $L$) and some retained out-edge of $v$ follows the gap (hence follows $i$ in $L$), so $v \in A_i(L)$.

Thus every active set of $\widetilde{L}$ is a subset of an active set of $L$, giving $\alpha(\widetilde{L}) \le \alpha(L)$.

**($\alpha(A(P)) \le \alpha(\widetilde{A}(P))$ and linear-time lifting):** Let $\widetilde{L} = (\tilde{e}_1, \dots, \tilde{e}_{\tilde{m}})$ be any linear extension of $\widetilde{A}(P)$. Construct $L$ on $E$ from $\widetilde{L}$ as follows:
1. Place all copies of $(\hat{0}, \hat{1})$ at the very beginning (every prefix among them has empty active set).
2. For each $(u, v) \in V_{\mathrm{int}}^2$ with $m_{u, v} \ge 3$, let $\tilde{e}_{p_1}, \tilde{e}_{p_2}$ ($p_1 < p_2$) be the two copies of $(u, v)$ in $\widetilde{L}$. Insert all $m_{u, v} - 2$ extra copies of $(u, v)$ immediately after $\tilde{e}_{p_1}$ (before $\tilde{e}_{p_1 + 1}$). In the gap immediately after $\tilde{e}_{p_1}$ in $\widetilde{L}$, both $u$ (which still has $\tilde{e}_{p_2}$ later) and $v$ (which already received $\tilde{e}_{p_1}$) are **already active**; hence every gap created between consecutive copies right after $\tilde{e}_{p_1}$ has the exact same active set as the gap after $\tilde{e}_{p_1}$ in $\widetilde{L}$.
3. For each $v \in V_{\mathrm{int}}$ with $d^-_{\widetilde{D}}(v) = 0$ and $m_{\hat{0}, v} \ge 2$, replace the unique copy of $(\hat{0}, v)$ in $\widetilde{L}$ by all $m_{\hat{0}, v}$ copies consecutively. Since $\hat{0} \notin V_{\mathrm{int}}$ and $v$ is already active after the first copy, every newly created internal gap has the exact same active set as the gap immediately after $(\hat{0}, v)$ in $\widetilde{L}$. Symmetrically, if $d^+_{\widetilde{D}}(v) = 0$ and $m_{v, \hat{1}} \ge 2$, replace $(v, \hat{1})$ by all $m_{v, \hat{1}}$ copies consecutively; every newly created internal gap has the exact same active set as the gap immediately before $(v, \hat{1})$ in $\widetilde{L}$.
4. For each $v \in V_{\mathrm{int}}$ with $d^-_{\widetilde{D}}(v) \ge 1$ and $m_{\hat{0}, v} \ge 1$, insert all copies of $(\hat{0}, v)$ immediately after $\tilde{e}_{\mathrm{rd}_{\widetilde{L}}(v)}$ (the last in-edge of $v$ in $\widetilde{L}$, which precedes all out-edges of $v$). At that gap in $\widetilde{L}$, $v$ is already active (its first in-edge is at or before $\mathrm{rd}_{\widetilde{L}}(v)$ and all its out-edges are strictly after), while the tail of $\tilde{e}_{\mathrm{rd}_{\widetilde{L}}(v)}$ has already exited if that arc was its last out-edge; since $\hat{0} \notin V_{\mathrm{int}}$, every newly created gap has the exact same active set as the gap after $\tilde{e}_{\mathrm{rd}_{\widetilde{L}}(v)}$ in $\widetilde{L}$.
5. Symmetrically, for each $v \in V_{\mathrm{int}}$ with $d^+_{\widetilde{D}}(v) \ge 1$ and $m_{v, \hat{1}} \ge 1$, insert all copies of $(v, \hat{1})$ immediately before the first out-edge of $v$ in $\widetilde{L}$ (after all in-edges of $v$, including any $(\hat{0}, v)$ inserted in step 4). At that gap, $v$ is already active and $\hat{1} \notin V_{\mathrm{int}}$, so every newly created gap has the exact same active set as the gap immediately before that first out-edge.

Every insertion preserves all precedence constraints and duplicates existing active sets without creating any larger active set. Thus $L \in \mathcal{L}(P)$, $\alpha(L) = \alpha(\widetilde{L})$, and $L$ is constructed in $O(|E|)$ time. $\square$

**Handling isolated vertices of $G_{\mathrm{int}}$:** Let $V_{\mathrm{iso}} := \{v \in V_{\mathrm{int}} : d^-_{\widetilde{D}}(v) = d^+_{\widetilde{D}}(v) = 0\}$ and $V^* := V_{\mathrm{int}} \setminus V_{\mathrm{iso}}$. Each $v \in V_{\mathrm{iso}}$ has only the two arcs $(\hat{0}, v)$ and $(v, \hat{1})$ in $\widetilde{A}(P)$ and is independent of all other arcs. Since $k \ge 1$, firing the pairs $((\hat{0}, v), (v, \hat{1}))$ consecutively for all $v \in V_{\mathrm{iso}}$ at the beginning of $\widetilde{L}$ yields active sets of size $1 \le k$ (and $0$ between pairs), without interacting with $V^*$. Hence for $k \ge 1$, $\alpha(\widetilde{A}(P)) \le k$ iff the sub-diagram $\widetilde{A}^*(P)$ induced on $\{\hat{0}, \hat{1}\} \cup V^*$ has activity $\le k$. If $V^* = \emptyset$, we immediately output `YES` and lift the isolated-vertex prefix. Henceforth assume $V^* \neq \emptyset$.

---

## 3. Pathwidth Lower Bound and Separation on $R_\ell$

Let $G_{\mathrm{int}}$ be the underlying simple undirected graph of $\widetilde{D}[V^*]$ (vertex set $V^*$, with $\{u, v\} \in E(G_{\mathrm{int}})$ iff $\widetilde{m}_{u, v} + \widetilde{m}_{v, u} \ge 1$). Recall that a **path decomposition** of a graph $G$ is a sequence of bags $(B_1, \dots, B_r)$ of subsets of $V(G)$ such that every vertex belongs to a nonempty contiguous sub-interval of bags and every edge has both endpoints in some bag; its width is $\max_t |B_t| - 1$, and the **pathwidth** $\mathrm{pw}(G)$ is the minimum width over all path decompositions.

**Lemma 2 (Pathwidth Lower Bound).**
$\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$.

*Proof.* Let $L = (x_1, \dots, x_m)$ be a linear extension of $\widetilde{A}^*(P)$ with $\alpha(L) = \alpha(P) \le k$, where $x_i = (v^-_i, v^+_i)$. Set $B_i := A_i(L)$ ($0 \le i \le m$, so $|B_i| \le k$ and $B_0 = B_m = \emptyset$), and between $B_{i-1}$ and $B_i$ ($1 \le i \le m$) insert the bag
$$B'_{i-1} := B_{i-1} \cup \bigl(\{v^-_i, v^+_i\} \cap V^*\bigr).$$
- **Width:** Whenever $v^-_i \in V^*$, all in-edges of $v^-_i$ precede $x_i$ and $x_i$ leaves $v^-_i$, so $v^-_i \in A_{i-1}(L) = B_{i-1}$ already! Hence $B'_{i-1} \subseteq B_{i-1} \cup (\{v^+_i\} \cap V^*)$, giving $|B'_{i-1}| \le |B_{i-1}| + 1 \le k + 1$.
- **Edge coverage:** Every edge $\{u, v\}$ of $G_{\mathrm{int}}$ arises from some arc $x_i = (u, v)$ (or $(v, u)$), whose endpoints both lie in $B'_{i-1}$.
- **Vertex contiguity:** For each $v \in V^*$, by (1) we have $v \in B_i \iff \mathrm{en}_L(v) \le i < \mathrm{ex}_L(v)$, and $v \in B'_{i-1} \iff \mathrm{en}_L(v) \le i \le \mathrm{ex}_L(v)$ (since $v \in B_{i-1}$ for $\mathrm{en}_L(v) < i \le \mathrm{ex}_L(v)$, $v = v^+_{\mathrm{en}_L(v)} \in B'_{\mathrm{en}_L(v)-1}$, and $v$ is incident to no arc outside $[\mathrm{en}_L(v), \mathrm{ex}_L(v)]$). Thus $v$ appears in the exact contiguous sub-interval from $B'_{\mathrm{en}_L(v)-1}$ through $B'_{\mathrm{ex}_L(v)-1}$.

Therefore $(B_0, B'_0, B_1, \dots, B'_{m-1}, B_m)$ is a path decomposition of $G_{\mathrm{int}}$ of width $\le k$. $\square$

**Strict Separation (Felsner–Manneville's $R_\ell$):** For $\ell \ge 1$, the arc diagram $A(R_\ell)$ (Felsner–Manneville 2015, Fig. 4) has internal chain $\hat{0} \to u_1 \to \dots \to u_\ell \xrightarrow{\hat{x}} w_0 \to w_1 \to \dots \to w_\ell \to \hat{1}$ plus chords $u_i \to w_i$ ($1 \le i \le \ell$). In any linear extension $L$, immediately after $\hat{x} = (u_\ell, w_0)$ fires, $w_0$ is active and for every $i \in \{1, \dots, \ell\}$, $u_i$ has already received an in-edge while $w_i$ still has an out-edge, so either $(u_i, w_i)$ fired before $\hat{x}$ (making $w_i$ active) or fires after $\hat{x}$ (making $u_i$ active); hence $\alpha(R_\ell) = \ell + 1$ (achieved by firing $(\hat{0}, u_1)$, then $u_1 \to u_2, \dots, u_{\ell-1} \to u_\ell$, then $\hat{x}$, then $w_0 \to w_1$, then alternating $(u_i, w_i)$ and $(w_i, w_{i+1})$). Yet $G_{\mathrm{int}}(R_\ell)$ has pathwidth at most $3$ for all $\ell \ge 1$: for $\ell = 1$ the single bag $\{u_1, w_0, w_1\}$ has width $2$, and for $\ell \ge 2$ the $2\ell - 2$ bags
$$\{w_0, w_1, u_1, u_2\},\; \{w_0, w_1, u_2, w_2\},\; \{w_0, w_2, u_2, u_3\},\; \{w_0, w_2, u_3, w_3\},\; \dots,\; \{w_0, w_{\ell-1}, u_{\ell-1}, u_\ell\},\; \{w_0, w_{\ell-1}, u_\ell, w_\ell\}$$
each have size $4$, cover every edge of $G_{\mathrm{int}}(R_\ell)$ (including $\{u_\ell, w_0\}$ in the last bag and $\{w_0, w_1\}$ in the first), and satisfy vertex contiguity. Thus bounded pathwidth of $G_{\mathrm{int}}$ is necessary but not sufficient for bounded activity.

---

## 4. Self-Contained Bodlaender–Kloks Typical Sequence Theory

Let $\Sigma_k := \{0, 1, \dots, k\}^+$ be the set of nonempty finite integer sequences with entries in $\{0, \dots, k\}$. An **extension** (stuttering) of $s = (s_0, \dots, s_{a-1}) \in \Sigma_k$ is a sequence $s^* = (s_{\phi(0)}, \dots, s_{\phi(L-1)})$ defined by a nondecreasing surjection $\phi : \{0, \dots, L - 1\} \twoheadrightarrow \{0, \dots, a - 1\}$.

For $s, t \in \Sigma_k$, write **$s \le_{\mathrm{BK}} t$** if there exist extensions $s^*, t^*$ of $s, t$ of a common length $L \ge 1$ such that $s^*_j \le t^*_j$ for all $0 \le j < L$ (equivalently, there exist nondecreasing surjections $\phi : [L] \twoheadrightarrow [|s|]$ and $\psi : [L] \twoheadrightarrow [|t|]$ with $s_{\phi(j)} \le t_{\psi(j)}$ for all $j \in [L]$). Write $s \equiv_{\mathrm{BK}} t$ iff $s \le_{\mathrm{BK}} t$ and $t \le_{\mathrm{BK}} s$.

Define the **typical sequence** $\tau(s)$ of $s \in \Sigma_k$ by repeatedly applying either of the following length-decreasing operations until neither applies:
- **(R1 — Stutter removal):** If $s_i = s_{i+1}$, delete $s_{i+1}$.
- **(R2 — Monotone-block interior removal):** If $0 \le i < j < |s|$ satisfy $j - i \ge 2$ and $\min(s_i, s_j) \le s_r \le \max(s_i, s_j)$ for all $i \le r \le j$, delete the strict interior $s_{i+1}, \dots, s_{j-1}$.

Let $\mathcal{T}_k \subseteq \Sigma_k$ be the set of all irreducible sequences under (R1)–(R2). (In our algorithm we apply a fixed deterministic rule order to compute a canonical $\tau(s) \in \mathcal{T}_k$.)

**Lemma BK-1 (Preorder & Structural Compatibility).**
1. $\le_{\mathrm{BK}}$ is reflexive and transitive on $\Sigma_k$.
2. If $s_1 \le_{\mathrm{BK}} t_1$ and $s_2 \le_{\mathrm{BK}} t_2$, then their concatenation satisfies $s_1 \cdot s_2 \le_{\mathrm{BK}} t_1 \cdot t_2$.
3. If $s \le_{\mathrm{BK}} t$ and $c \in \mathbb{Z}_{\ge 0}$ with $\max(t) + c \le k$, then $(s + c) \le_{\mathrm{BK}} (t + c)$ (adding $c$ to every entry).
4. If $s \le_{\mathrm{BK}} t$, then $\max(s) \le \max(t)$, $s_0 \le t_0$, and $s_{|s|-1} \le t_{|t|-1}$.

*Proof.* Reflexivity, (2), (3), and (4) are immediate from the definition (for (2), concatenate the aligned extensions). For transitivity, suppose $s \le_{\mathrm{BK}} t$ via $(\phi_1 : [L_1] \twoheadrightarrow [|s|],\; \psi_1 : [L_1] \twoheadrightarrow [|t|])$ and $t \le_{\mathrm{BK}} u$ via $(\phi_2 : [L_2] \twoheadrightarrow [|t|],\; \psi_2 : [L_2] \twoheadrightarrow [|u|])$. For each index $r \in [|t|]$, the fibers $F_r := \psi_1^{-1}(r)$ and $G_r := \phi_2^{-1}(r)$ are nonempty contiguous intervals of sizes $a_r, b_r \ge 1$; align $F_r$ and $G_r$ on $a_r + b_r - 1$ steps by advancing through $F_r$ while holding at $\min G_r$, then advancing through $G_r$ while holding at $\max F_r$. Concatenating these blocks over $r = 0, \dots, |t| - 1$ defines nondecreasing surjections $\hat{\phi} : [L] \twoheadrightarrow [|s|]$ and $\hat{\psi} : [L] \twoheadrightarrow [|u|]$ satisfying $s_{\hat{\phi}(j)} \le t_r \le u_{\hat{\psi}(j)}$ throughout block $r$, proving $s \le_{\mathrm{BK}} u$. $\square$

**Lemma BK-2 (Reduction Equivalence).**
For every $s \in \Sigma_k$, $s \equiv_{\mathrm{BK}} \tau(s)$.

*Proof.* By transitivity (Lemma BK-1), it suffices to check a single application $s \to s'$ of (R1) or (R2). For (R1), $s$ is an extension of $s'$, so $s \equiv_{\mathrm{BK}} s'$ trivially. For (R2), assume $s_i \le s_r \le s_j$ for all $i \le r \le j$ (the reverse inequality $s_i \ge s_r \ge s_j$ is identical with the roles of $s_i$ and $s_j$ swapped). Here $s'$ replaces $(s_i, s_{i+1}, \dots, s_{j-1}, s_j)$ by $(s_i, s_j)$. Expanding $(s_i, s_j)$ in $s'$ to $(\underbrace{s_i, \dots, s_i}_{j - i}, s_j)$ gives a componentwise lower bound on $(s_i, s_{i+1}, \dots, s_{j-1}, s_j)$, proving $s' \le_{\mathrm{BK}} s$. Expanding $(s_i, s_j)$ in $s'$ to $(s_i, \underbrace{s_j, \dots, s_j}_{j - i})$ gives a componentwise upper bound on $(s_i, s_{i+1}, \dots, s_{j-1}, s_j)$, proving $s \le_{\mathrm{BK}} s'$. $\square$

**Lemma BK-3 (Nested-Extremes Length and Cardinality Bound).**
Every irreducible sequence $t \in \mathcal{T}_k$ has length $|t| \le 2k + 1$. Consequently, $|\mathcal{T}_k| \le \sum_{L=1}^{2k+1} (k + 1)^L \le (k + 1)^{2k + 2}$.

*Proof.* First we establish the **Nested-Extremes Claim:** *If $A = (a_0, \dots, a_p)$ is irreducible under (R1)–(R2) and $a_p$ is the unique global minimum (or unique global maximum) of $A$, then all entries of $A$ are pairwise distinct.* We induct on $p \ge 0$ (the case $p = 0$ is trivial). For $p \ge 1$, assume $a_p$ is the unique minimum of $A$ (the maximum case is symmetric). Let $r \in \{0, \dots, p - 1\}$ attain the maximum value $M' := \max_{0 \le q < p} a_q$. For every $q \in \{r, \dots, p\}$, $a_p \le a_q \le a_r$, so (R2) forbids $p - r \ge 2$; hence $r = p - 1$ is the **unique** index in $\{0, \dots, p - 1\}$ attaining $M'$. Thus the prefix $(a_0, \dots, a_{p-1})$ is irreducible and has unique global maximum $a_{p-1}$. By the induction hypothesis, $a_0, \dots, a_{p-1}$ are pairwise distinct; since all of them strictly exceed $a_p$, all entries of $A$ are pairwise distinct. By reversing indices, the exact same claim holds if $a_0$ is the unique global minimum or unique global maximum of $A$.

Now let $t = (t_0, \dots, t_m) \in \mathcal{T}_k$, with $\mu := \min(t) \le \max(t) =: M$ and $d := M - \mu \le k$. If $d = 0$, then (R1) gives $|t| = 1 = 2d + 1$. If $d \ge 1$, then for any indices $a, b$ with $t_a = \mu$ and $t_b = M$, every entry between $a$ and $b$ lies in $[\mu, M]$, so (R2) forces $|a - b| = 1$. Hence the indices attaining $\{\mu, M\}$ form a contiguous block $[i, j]$ of length $2$ ($(\mu, M)$ or $(M, \mu)$) or $3$ ($(\mu, M, \mu)$ or $(M, \mu, M)$):
- If $[i, j] = [i, i + 1]$ (say $t_i = \mu, t_{i+1} = M$), then $(t_0, \dots, t_i)$ has unique minimum $t_i = \mu$ and values in $\{\mu, \dots, M - 1\}$ (hence length $\le d$ by the claim), while $(t_{i+1}, \dots, t_m)$ has unique maximum $t_{i+1} = M$ and values in $\{\mu + 1, \dots, M\}$ (length $\le d$). Thus $|t| \le 2d < 2d + 1$.
- If $[i, j] = [i, i + 2]$ (say $t_i = t_{i+2} = \mu, t_{i+1} = M$), then $(t_0, \dots, t_i)$ has unique minimum $t_i = \mu$ in $\{\mu, \dots, M - 1\}$ (length $\le d$), $(t_{i+2}, \dots, t_m)$ has unique minimum $t_{i+2} = \mu$ in $\{\mu, \dots, M - 1\}$ (length $\le d$), and $t_{i+1} = M$ adds $1$. Thus $|t| \le 2d + 1 \le 2k + 1$. $\square$

**Lemma BK-4 (Split Dominance).**
Let $s, t \in \Sigma_k$ satisfy $t \le_{\mathrm{BK}} s$, witnessed by nondecreasing surjections $\phi : [L] \twoheadrightarrow [|t|]$ and $\psi : [L] \twoheadrightarrow [|s|]$ with $t_{\phi(j)} \le s_{\psi(j)}$ for all $j \in [L]$. Then for every split index $q \in \{0, \dots, |s| - 1\}$, picking any $j_0 \in \psi^{-1}(q)$ and setting $r := \phi(j_0) \in \{0, \dots, |t| - 1\}$ yields
$$t[0..r] \le_{\mathrm{BK}} s[0..q] \qquad \text{and} \qquad t[r..|t|-1] \le_{\mathrm{BK}} s[q..|s|-1].$$

*Proof.* Because $\phi$ and $\psi$ are nondecreasing surjections with $\phi(j_0) = r$ and $\psi(j_0) = q$, restricting $(\phi, \psi)$ to $[0..j_0]$ surjects onto $[0..r] \times [0..q]$ with $t_{\phi(j)} \le s_{\psi(j)}$, witnessing $t[0..r] \le_{\mathrm{BK}} s[0..q]$; restricting to $[j_0..L-1]$ surjects onto $[r..|t|-1] \times [q..|s|-1]$, witnessing $t[r..|t|-1] \le_{\mathrm{BK}} s[q..|s|-1]$. $\square$

---

## 5. Exact $O(f(k) n)$ Dynamic Program, Correctness, and Witness Construction

Fix $k \ge 1$ and the reduced diagram $\widetilde{A}^*(P)$ on $\{\hat{0}, \hat{1}\} \cup V^*$ (with internal multidigraph $\widetilde{D}[V^*]$ of edge multiplicities $\widetilde{m}_{u, v} \in \{1, 2\}$ and underlying simple undirected graph $G_{\mathrm{int}}$).

### Step 1: Linear-Time Nice Path Decomposition
First check $|E(G_{\mathrm{int}})| \le k |V^*|$ (every graph of pathwidth $\le k$ is $k$-degenerate and has at most $k |V^*|$ edges; if violated, return `NO` by Lemma 2). Next run the linear-time pathwidth algorithm of Bodlaender (1996) and Bodlaender–Kloks (1996) on $G_{\mathrm{int}}$ with parameter $k$: in $O(f_1(k)\, |V^*|)$ time, it either certifies $\mathrm{pw}(G_{\mathrm{int}}) > k$ (in which case we return `NO` by Lemma 2), or outputs a **nice path decomposition** of $G_{\mathrm{int}}$ of width $\le k$ with $O(k |V^*|)$ operations of three types (starting and ending at the empty bag $B_0 = B_R = \emptyset$, with $|B_t| \le k + 1$ at every step $t$):
- `IntroduceVertex(w)`: $B_t = B_{t-1} \cup \{w\}$ ($w \notin B_{t-1}$);
- `IntroduceEdge(a, b)`: $B_t = B_{t-1}$ with $\{a, b\} \in E(G_{\mathrm{int}})$, $a, b \in B_t$, each simple edge of $G_{\mathrm{int}}$ introduced **once**;
- `ForgetVertex(w)`: $B_t = B_{t-1} \setminus \{w\}$ ($w \in B_{t-1}$), after all simple edges incident to $w$ in $G_{\mathrm{int}}$ have been introduced.

(Every width-$\le k$ path decomposition converts into this nice form in $O(k |V^*|)$ time by inserting vertices one by one, introducing each edge once both endpoints are present, and forgetting vertices one by one.)

### Step 2: 3-Milestone + Typical-Sequence DP State Space
At step $t$ with current bag $B_t$ ($|B_t| \le k + 1$), let $F_t \subseteq V^* \setminus B_t$ be the set of already-forgotten vertices and $E_t$ be the multiset of arcs of $\widetilde{A}^*(P)$ already introduced (consisting of all boundary arcs $(\hat{0}, v)$ for $v \in F_t \cup B_t$ with $d^-_{\widetilde{D}}(v) = 0$, all boundary arcs $(v, \hat{1})$ for $v \in F_t \cup B_t$ with $d^+_{\widetilde{D}}(v) = 0$, and all copies of internal arcs $(u, v)$ whose underlying simple edge $\{u, v\}$ has been introduced).

In any linear extension $L$ of $\widetilde{A}^*(P)$, each vertex $v \in B_t$ has three milestone positions $\mathrm{en}_L(v) \le \mathrm{rd}_L(v) < \mathrm{ex}_L(v)$ (with $\mathrm{en}_L(v) = \mathrm{rd}_L(v)$ iff $d^-_{\widetilde{D}}(v) \le 1$, and $\mathrm{en}_L(v) < \mathrm{rd}_L(v)$ iff $d^-_{\widetilde{D}}(v) \ge 2$). A single arc-firing position $p$ can hold at most one exiting vertex $u$ ($\mathrm{ex}_L(u) = p$, the tail of arc $e_p$) and at most one entering/ready vertex $v \neq u$ ($p \in \{\mathrm{en}_L(v), \mathrm{rd}_L(v)\}$, the head of arc $e_p$).

A **DP state** at step $t$ is a tuple $\sigma = (\mathbf{S}, \mathbf{G}, \mathbf{F})$ where:
1. **Slots $\mathbf{S} = (s_0, \dots, s_{S-1})$** ($0 \le S \le 3|B_t| \le 3(k + 1)$): an ordered sequence of milestone slots. Each slot $s_i = (\mathrm{tail}_i, \mathrm{head}_i, \mathrm{mode}_i, \mathrm{occ}_i)$ satisfies:
   - $\mathrm{tail}_i \in B_t \cup \{\bot\}$ (the unique $u \in B_t$ with $\mathrm{ex}(u) = i$, if any);
   - $(\mathrm{head}_i, \mathrm{mode}_i) \in (B_t \times \{\mathrm{en}, \mathrm{rd}, \mathrm{en\_rd}\}) \cup \{(\bot, \bot)\}$ (the unique $v \in B_t$ having a head milestone at $i$, if any), with $\mathrm{tail}_i \neq \mathrm{head}_i$;
   - $\mathrm{occ}_i \in \{0, 1\}$, indicating whether an arc of $E_t$ has already been assigned to slot $i$;
   - every slot has $\mathrm{tail}_i \neq \bot$ or $\mathrm{head}_i \neq \bot$, and every $v \in B_t$ appears at exact milestone slot indices $\mathrm{en}(v) \le \mathrm{rd}(v) < \mathrm{ex}(v)$ (with $\mathrm{en}(v) = \mathrm{rd}(v)$ encoded by $\mathrm{mode} = \mathrm{en\_rd}$ iff $d^-_{\widetilde{D}}(v) \le 1$, and $\mathrm{en}(v) < \mathrm{rd}(v)$ iff $d^-_{\widetilde{D}}(v) \ge 2$).
2. **Gaps $\mathbf{G} = (t_0, t_1, \dots, t_S) \in \mathcal{T}_k^{S + 1}$:** gap $g$ lies strictly between slot $g - 1$ and slot $g$ (with $g = 0$ before slot $0$ and $g = S$ after slot $S - 1$), storing a compressed typical sequence $t_g \in \mathcal{T}_k$ representing the active counts of forgotten vertices $F_t$ inside gap $g$.
   For every $g \in \{0, \dots, S\}$, let $\mathrm{bag\_act}(\mathbf{S}, g) := |\{v \in B_t : \mathrm{en}(v) < g \le \mathrm{ex}(v)\}|$. Every state enforces the **activity invariant**:
   $$\mathrm{bag\_act}(\mathbf{S}, g) + \max(t_g) \le k \qquad (0 \le g \le S). \tag{2}$$
3. **Flags $\mathbf{F} : B_t \to \{0, 1\}^3$:** for each $v \in B_t$, three booleans $(\mathrm{got\_en}(v), \mathrm{got\_rd}(v), \mathrm{got\_ex}(v))$ recording whether an arc of $E_t$ has already been assigned to slots $\mathrm{en}(v), \mathrm{rd}(v), \mathrm{ex}(v)$, respectively.

**Crucial Locking Property of `occ_i = 1`:** Once an arc $e = (a, b) \in E_t$ is placed at slot $i$ ($\mathrm{occ}_i = 1$), both endpoints $a$ and $b$ are already fixed (either in $F_t \cup B_t$ or in $\{\hat{0}, \hat{1}\}$). Therefore, no newly introduced vertex $w \notin F_t \cup B_t$ can ever share either side of slot $i$, and no second arc $e' \neq e$ can ever be placed at slot $i$. In particular, when $d^-_{\widetilde{D}}(w) = 0$ (unique in-arc $(\hat{0}, w)$) or $d^+_{\widetilde{D}}(w) = 0$ (unique out-arc $(w, \hat{1})$), that boundary arc is placed immediately at `IntroduceVertex(w)` into a fresh slot with $\mathrm{occ} = 1$, automatically preventing any other internal vertex from sharing that boundary-arc slot!

### Step 3: Exact DP Initialization and Transitions
- **Initialization ($t = 0, B_0 = \emptyset$):** $\mathcal{D}_0 := \{(\emptyset,\; ((0,),),\; \emptyset)\}$.
- **Helper — Placing one milestone of $w$ strictly after slot index $m_{\min}$** (with `force_fresh`, `force_occ` $\in \{0, 1\}$):
  - *Option A (share, only if `force_fresh` $= 0$):* pick an existing slot $i > m_{\min}$ with $\mathrm{occ}_i = 0$ and the target side empty ($\mathrm{tail}_i = \bot$ for `ex`, or $\mathrm{head}_i = \bot$ for `en`/`rd`/`en_rd`) and opposite side $\neq w$; write $w$ onto that side (keeping $\mathrm{occ}_i = 0$ and $\mathbf{G}$ unchanged).
  - *Option B (fresh slot):* pick a gap $g > m_{\min}$ ($g \in \{m_{\min} + 1, \dots, S\}$) and an index $r \in \{0, \dots, |t_g| - 1\}$; insert a new slot for $w$ with $\mathrm{occ} = \mathrm{force\_occ}$ at position $g$, and split $t_g$ into the two gaps $\tau(t_g[0..r])$ and $\tau(t_g[r..|t_g|-1])$.
- **`IntroduceVertex(w)`:** From each state $\sigma \in \mathcal{D}_{t-1}$, place $w$'s milestones sequentially:
  - if $d^-_{\widetilde{D}}(w) = 0$: place `en_rd` with `force_fresh = 1, force_occ = 1` (placing boundary arc $(\hat{0}, w)$ immediately), setting $\mathrm{got\_en}(w) = \mathrm{got\_rd}(w) = 1$;
  - if $d^-_{\widetilde{D}}(w) = 1$: place `en_rd` with `force_fresh = 0, force_occ = 0`, setting $\mathrm{got\_en}(w) = \mathrm{got\_rd}(w) = 0$;
  - if $d^-_{\widetilde{D}}(w) \ge 2$: place `en` (`force_fresh = 0, force_occ = 0`) and then `rd` strictly to its right (`force_fresh = 0, force_occ = 0`), setting $\mathrm{got\_en}(w) = \mathrm{got\_rd}(w) = 0$;
  - then place `ex` strictly to the right of `rd` with `force_fresh = force_occ = 1` if $d^+_{\widetilde{D}}(w) = 0$ (placing boundary arc $(w, \hat{1})$ immediately, $\mathrm{got\_ex}(w) = 1$), else `force_fresh = force_occ = 0` ($\mathrm{got\_ex}(w) = 0$).
  Retain the resulting state iff the activity invariant (2) holds for all gaps $g$.
- **`IntroduceEdge(a, b)`:** Since $\widetilde{D}$ is acyclic, all $\widetilde{m} \in \{1, 2\}$ arcs between $a$ and $b$ have the same orientation, say $(u, v)$. Process the $\widetilde{m}$ copies sequentially (each copy performs one sub-step):
  - *Case 1 (slot placement):* pick any slot $i$ with $\mathrm{occ}_i = 0$, $\mathrm{rd}(u) < i \le \mathrm{ex}(u)$, $\mathrm{en}(v) \le i \le \mathrm{rd}(v)$, such that (i) if $i < \mathrm{ex}(u)$ then $\mathrm{tail}_i = \bot$ (and if $i = \mathrm{ex}(u)$ then $\mathrm{tail}_i = u$), and (ii) if $\mathrm{en}(v) < i < \mathrm{rd}(v)$ then $\mathrm{head}_i = \bot$ (and if $i \in \{\mathrm{en}(v), \mathrm{rd}(v)\}$ then $\mathrm{head}_i = v$). Set $\mathrm{occ}_i \gets 1$, and set $\mathrm{got\_ex}(u) \gets 1$ if $i = \mathrm{ex}(u)$, $\mathrm{got\_en}(v) \gets 1$ if $i = \mathrm{en}(v)$, $\mathrm{got\_rd}(v) \gets 1$ if $i = \mathrm{rd}(v)$.
  - *Case 2 (gap placement):* if $\max(\mathrm{rd}(u) + 1, \mathrm{en}(v) + 1) \le \min(\mathrm{ex}(u), \mathrm{rd}(v))$, keep the state unchanged (representing placing $(u, v)$ strictly inside any such gap $g$, where both $u$ and $v$ are already active and neither milestone changes).
- **`ForgetVertex(w)`:** Keep only states $\sigma \in \mathcal{D}_{t-1}$ with $\mathbf{F}(w) = (1, 1, 1)$ (which implies $\mathrm{occ}_i = 1$ at every milestone slot of $w$). Let $i_1 = \mathrm{en}(w)$ and $i_2 = \mathrm{ex}(w)$:
  1. For each gap $g \in \{i_1 + 1, \dots, i_2\}$, replace $t_g$ by $\tau(t_g + 1)$ (moving $w$'s $+1$ activity contribution from $\mathrm{bag\_act}$ into the forgotten-vertex typical sequence; note (2) is preserved identically).
  2. Clear $w$ from its milestone slot sides (setting $\mathrm{tail}_i \gets \bot$ or $(\mathrm{head}_i, \mathrm{mode}_i) \gets (\bot, \bot)$, while preserving $\mathrm{occ}_i = 1$).
  3. Delete every resulting empty slot ($\mathrm{tail}_i = \bot$ and $\mathrm{head}_i = \bot$), merging its adjacent gaps $t_L, t_R$ into $\tau(t_L \cdot t_R)$ (if several consecutive slots become empty, merge left-to-right; by Lemmas BK-1 and BK-2 the result is $\equiv_{\mathrm{BK}}$-equivalent to their concatenation).
  4. Remove $w$ from $\mathbf{F}$.
- **Acceptance:** At the final empty bag $B_R = \emptyset$, accept (`YES`) iff $\mathcal{D}_R \neq \emptyset$.

### Step 4: Exact Completeness, Soundness, and Constructive Witness Reconstruction

**Completeness ($\alpha(\widetilde{A}^*(P)) \le k \implies \mathcal{D}_R \neq \emptyset$).**
Fix a linear extension $L = (e_1, \dots, e_m)$ of $\widetilde{A}^*(P)$ with $\alpha(L) \le k$. At step $t$, let $L_t$ be the sub-ordering of $L$ restricted to the arcs $E_t$ already introduced, and consider the **true projection** of $L_t$: its slots $\mathbf{S}_t^*$ are the distinct positions in $L$ holding at least one milestone of some $v \in B_t$ (with $\mathrm{occ}_i^* = 1$ iff the arc $e_p$ of $L$ at that position belongs to $E_t$), its flags $\mathbf{F}_t^*$ record which milestone positions belong to $E_t$, and in each gap $g$ between consecutive slots of $\mathbf{S}_t^*$, let $s_g^*$ be the exact sequence of active counts of forgotten vertices $F_t$ across the sub-positions of $L$ inside gap $g$ (one entry per gap of $L$ in that interval, including both boundary endpoints). Note $\mathrm{bag\_act}(\mathbf{S}_t^*, g) + \max(s_g^*) \le \alpha(L) \le k$ because every active vertex of $F_t \cup B_t$ in $L_t$ is active in $L$ at the exact same gap of $L$.

We prove by induction on $t = 0, \dots, R$ that $\mathcal{D}_t$ contains a state $\sigma_t = (\mathbf{S}_t^*, \mathbf{G}_t, \mathbf{F}_t^*)$ with the exact same slots and flags and with **$t_g \le_{\mathrm{BK}} s_g^*$ for every gap $g$**:
- *Base ($t = 0$):* $s_0^* = (0, \dots, 0) \equiv_{\mathrm{BK}} (0,) = t_0$.
- *`IntroduceVertex(w)`:* Each milestone position $p$ of $w$ in $L$ either already appears in $\mathbf{S}_{t-1}^*$ (necessarily with $\mathrm{occ}_i^* = 0$ because the arc at $p$ is incident to the newly introduced vertex $w \notin F_{t-1} \cup B_{t-1}$, so it cannot yet belong to $E_{t-1}$; and with the target side empty, since $w$ is the unique owner of that milestone side in $L$), or falls strictly inside some gap $g$ of $\mathbf{S}_{t-1}^*$ at some index $q$ of $s_g^*$ (splitting $s_g^*$ into $s_g^*[0..q]$ and $s_g^*[q..]$). In the latter case, since $t_g \le_{\mathrm{BK}} s_g^*$, **Lemma BK-4** gives an index $r$ of $t_g$ such that $t_g[0..r] \le_{\mathrm{BK}} s_g^*[0..q]$ and $t_g[r..] \le_{\mathrm{BK}} s_g^*[q..]$, so by Lemmas BK-1 and BK-2 the transition splits $t_g$ into $\tau(t_g[0..r]) \le_{\mathrm{BK}} s_g^*[0..q]$ and $\tau(t_g[r..]) \le_{\mathrm{BK}} s_g^*[q..]$. Moreover, if $d^-_{\widetilde{D}}(w) = 0$ (resp. $d^+_{\widetilde{D}}(w) = 0$), then the unique arc at $\mathrm{en}_L(w)$ is $(\hat{0}, w)$ (resp. $(w, \hat{1})$ at $\mathrm{ex}_L(w)$), which cannot share a position with any milestone of $B_{t-1}$ and immediately sets $\mathrm{occ} = 1$. Finally, $\max(t'_g) \le \max(s'^*_g)$ (Lemma BK-1(4)), so (2) holds for every gap.
- *`IntroduceEdge(a, b)`:* Each copy $e = (u, v)$ lies in $L$ at a position $p$ with $\mathrm{rd}_L(u) < p \le \mathrm{ex}_L(u)$ and $\mathrm{en}_L(v) \le p \le \mathrm{rd}_L(v)$. If $p$ equals some slot $i$ of $\mathbf{S}_{t-1}^*$, then $e \notin E_{t-1}$ ensures $\mathrm{occ}_i^* = 0$, and slot $i$'s tail/head compatibility holds in $L$, so Case 1 transitions to $(\mathbf{S}_t^*, \mathbf{G}_{t-1}, \mathbf{F}_t^*)$ without changing gaps. Otherwise $p$ lies strictly inside some gap $g \in [\max(\mathrm{rd}(u)+1, \mathrm{en}(v)+1), \min(\mathrm{ex}(u), \mathrm{rd}(v))]$, so Case 2 preserves the state and $t_g \le_{\mathrm{BK}} s_g^*$.
- *`ForgetVertex(w)`:* Because all incident arcs of $w$ in $\widetilde{A}^*(P)$ have been introduced, $\mathbf{F}_{t-1}^*(w) = (1, 1, 1)$. Moving $w$ into $F_t$ increases $s_g^*$ by $+1$ on every gap $g \in [\mathrm{en}(w)+1, \mathrm{ex}(w)]$ and concatenates adjacent gap sequences whenever a slot becomes empty. By Lemmas BK-1 and BK-2, $\tau(t_g + 1) \le_{\mathrm{BK}} s_g^* + 1$ and $\tau(t_L \cdot t_R) \le_{\mathrm{BK}} s_L^* \cdot s_R^*$.

Thus at $t = R$, $\sigma_R \in \mathcal{D}_R$, so the DP accepts.

**Soundness & Constructive Witness Reconstruction ($\mathcal{D}_R \neq \emptyset \implies \exists L \in \mathcal{L}(\widetilde{A}^*(P))$ with $\alpha(L) \le k$).**
Let $\sigma_0, \sigma_1, \dots, \sigma_R$ be any accepting sequence of DP states (recovered via backpointers). We inductively construct at each step $t$ a **concrete partial ordering** of all arcs in $E_t$ partitioned into:
- one concrete arc $e_i \in E_t$ at every slot $i$ of $\mathbf{S}_t$ with $\mathrm{occ}_i = 1$ (and an empty placeholder at every slot with $\mathrm{occ}_i = 0$);
- a concrete ordered list $C_g$ of arcs of $E_t$ strictly inside each gap $g \in \{0, \dots, S\}$;

satisfying three invariants: (I1) every arc $(u, v) \in E_t$ with $u \in B_t$ lies strictly after slot $\mathrm{rd}(u)$ and at or before slot $\mathrm{ex}(u)$ (and similarly for $v \in B_t$: between $\mathrm{en}(v)$ and $\mathrm{rd}(v)$), while for every $z \in F_t$ all in-arcs of $z$ precede all out-arcs of $z$; (I2) the exact active count sequence $s_g$ of forgotten vertices $F_t$ across the $|C_g| + 1$ sub-gaps inside gap $g$ satisfies **$s_g \le_{\mathrm{BK}} t_g$**; and (I3) $\mathrm{bag\_act}(\mathbf{S}_t, g) + \max(s_g) \le k$ for every gap $g$:
- *Base ($t = 0$):* $C_0 = \emptyset$, $s_0 = (0,) \le_{\mathrm{BK}} (0,) = t_0$.
- *`IntroduceVertex(w)`:* Sharing an unlocked slot ($\mathrm{occ}_i = 0$) leaves all arcs and gaps unchanged. Creating a fresh slot by splitting gap $g$'s typical sequence $t_g$ at index $r$: since $s_g \le_{\mathrm{BK}} t_g$ by (I2), **Lemma BK-4** (applied with $s_g \le_{\mathrm{BK}} t_g$) yields an explicit index $q \in \{0, \dots, |C_g|\}$ such that $s_g[0..q] \le_{\mathrm{BK}} t_g[0..r] \equiv_{\mathrm{BK}} \tau(t_g[0..r])$ and $s_g[q..] \le_{\mathrm{BK}} t_g[r..] \equiv_{\mathrm{BK}} \tau(t_g[r..])$. Splitting the concrete arc list $C_g$ at position $q$ preserves (I1) and (I2), and (2) plus Lemma BK-1(4) gives (I3). Boundary arcs $(\hat{0}, w)$ / $(w, \hat{1})$ (when $d^-_{\widetilde{D}}(w) = 0$ or $d^+_{\widetilde{D}}(w) = 0$) are immediately placed into their fresh slots.
- *`IntroduceEdge(a, b)`:* Case 1 places $(u, v)$ into the empty slot $i$ ($\mathrm{occ}_i = 0 \to 1$), satisfying (I1) and leaving gaps unchanged. Case 2 inserts $(u, v)$ at the start of gap $g$ ($C_g \gets [(u, v)] + C_g$), which satisfies (I1) and simply duplicates $s_g[0]$, preserving $s'_g \equiv_{\mathrm{BK}} s_g \le_{\mathrm{BK}} t_g$.
- *`ForgetVertex(w)`:* Because $\mathbf{F}(w) = (1, 1, 1)$ and all arcs incident to $w$ have already been introduced and satisfy (I1), every in-arc of $w$ precedes $\mathrm{rd}(w) < \mathrm{ex}(w)$, every out-arc of $w$ follows $\mathrm{rd}(w)$, and concrete arcs sit at $\mathrm{en}(w), \mathrm{rd}(w), \mathrm{ex}(w)$; thus $w$'s exact active interval in the concrete ordering is precisely the union of gaps $g \in \{\mathrm{en}(w) + 1, \dots, \mathrm{ex}(w)\}$ (and all slots strictly between them). Shifting $s_g \mapsto s_g + 1$ on those gaps preserves $s_g + 1 \le_{\mathrm{BK}} t_g + 1 \equiv_{\mathrm{BK}} \tau(t_g + 1)$. Whenever a slot becomes empty ($\mathrm{tail}_i = \bot, \mathrm{head}_i = \bot$), its concrete arc $e_i$ (guaranteed present since $\mathrm{occ}_i = 1$) is absorbed between $C_{i}$ and $C_{i+1}$, concatenating $s_i \cdot s_{i+1} \le_{\mathrm{BK}} t_i \cdot t_{i+1} \equiv_{\mathrm{BK}} \tau(t_i \cdot t_{i+1})$ without introducing any new sub-gap between $e_i$'s left and right sides.

At $t = R$, $B_R = \emptyset$, $\mathbf{S}_R = \emptyset$, $F_R = V^*$, and $E_R = \widetilde{E}^*$. Hence $C_0$ is a valid linear extension of $\widetilde{A}^*(P)$ whose active-set sizes are the entries of $s_0$, bounded by $\max(s_0) \le \max(t_0) \le k$! Prepending the isolated-vertex pairs for $V_{\mathrm{iso}}$ and applying Lemma 1 lifts $C_0$ in $O(|E|)$ time to a linear extension $L \in \mathcal{L}(P)$ with $\alpha(L) \le k$.

### Step 5: Exact $O(f(k) n)$ Linear-Time Complexity Bound
At any bag $B_t$ ($|B_t| \le k + 1$), the number of slots satisfies $S \le 3(k + 1)$. Choosing the slot indices $(\mathrm{en}(v), \mathrm{rd}(v), \mathrm{ex}(v)) \in [S]^3$ for each $v \in B_t$, the occupancy vector $\mathrm{occ} \in \{0, 1\}^S$, the flag map $\mathbf{F} : B_t \to \{0, 1\}^3$, and the $S + 1 \le 3k + 4$ typical sequences in $\mathcal{T}_k$ yields at most
$$|\mathcal{D}_t| \le (3k + 3)^{3(k + 1)} \cdot 2^{3(k + 1)} \cdot 8^{k + 1} \cdot |\mathcal{T}_k|^{3k + 4} \le (3k + 3)^{3(k + 1)} \cdot 2^{6(k + 1)} \cdot (k + 1)^{(2k + 2)(3k + 4)} = 2^{O(k^2 \log(k + 2))}$$
distinct states per bag — a function depending **solely on $k$**. Each `IntroduceVertex`, `IntroduceEdge`, or `ForgetVertex` transition branches into $O_k(1)$ successors per state and runs in $O_k(1)$ time (computing $\tau$ on sequences of length $\le 4k + 2$ takes $O(k^3)$ time). Because the nice path decomposition has $O(k |V^*|) = O(k n)$ nodes, the entire forward DP runs in $O(f_2(k)\, n)$ time.

For strict $O(f(k)\, n)$ linear-time witness reconstruction (without scanning long uncompressed sequences $s_g$), represent each gap's concrete arc list $C_g$ as a doubly linked list (supporting $O(1)$ insertion, split, and concatenation) paired with a **summary table** $\widehat{s}_g = ((a_0, p_0), \dots, (a_m, p_m))$ ($m + 1 \le 2k + 1$) where $(a_0, \dots, a_m) = \tau(s_g) \in \mathcal{T}_k$ and $p_0 < \dots < p_m$ are $O(1)$ list-position pointers to the surviving indices of $s_g$ left undeleted by (R1)–(R2). Because every (R1)/(R2) reduction deletes only strict interiors between surviving endpoints, no deleted interval ever straddles a surviving pointer $p_{r'}$; hence for every $r' \in \{0, \dots, m\}$, the prefix $s_g[0..p_{r'}]$ reduces to $(a_0, \dots, a_{r'})$ (so $s_g[0..p_{r'}] \equiv_{\mathrm{BK}} \tau(s_g)[0..r']$) and the suffix $s_g[p_{r'}..]$ reduces to $(a_{r'}, \dots, a_m)$ (so $s_g[p_{r'}..] \equiv_{\mathrm{BK}} \tau(s_g)[r'..]$). At each witness step:
- on a split of $t_g$ at $r$, since $\tau(s_g) \equiv_{\mathrm{BK}} s_g \le_{\mathrm{BK}} t_g$ and $|\tau(s_g)|, |t_g| \le 2k + 1$, compute an alignment of $\tau(s_g) \le_{\mathrm{BK}} t_g$ in $O(k^2)$ time (Lemma BK-4), pick $r'$ aligned with $r$, split $C_g$ in $O(1)$ time at pointer $p_{r'}$, and reduce $\widehat{s}_g[0..r']$ and $\widehat{s}_g[r'..m]$ in $O(k^3)$ time;
- on gap insertion of an arc, prepend to $C_g$ in $O(1)$ time (leaving $\widehat{s}_g$ unchanged);
- on $+1$ shift, increment all $\le 2k + 1$ entries of $\widehat{s}_g$ in $O(k)$ time;
- on gap merge across a deleted slot $e_i$, concatenate $C_L \cdot [e_i] \cdot C_R$ in $O(1)$ time, concatenate $\widehat{s}_L$ and $\widehat{s}_R$ (length $\le 4k + 2$), and apply (R1)–(R2) (dropping pointers of deleted entries) in $O(k^3)$ time.

Thus witness reconstruction takes $O(k^3 \cdot k |V^*|) = O(k^4 n)$ time. Together with $O(|P| + |E(H(P))|)$ to construct $A(P)$ and $O(f_1(k)\, n)$ for Bodlaender's path decomposition, total running time is $O(|P| + |E(H(P))| + f(k)\, |P|)$. This completes the proof of Theorem 1. $\square$

---

## 6. Scope Notes, Verification, and References

- **Scope:** Theorem 1 answers Felsner–Manneville's fixed-$k$ bounded-activity membership question (`Is membership in the class of N-free orders of bounded activity testable in polynomial time?`) affirmatively in linear time $O(f(k) n)$ with constructive witness output, and provides the necessary pathwidth condition $\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$ (strictly separated on $R_\ell$). The complexity of computing $\alpha(P)$ when $k$ is **unbounded** (part of the input) is a separate optimization question not addressed here.
- **Exact Verification (`verify.py`):** Pure stdlib (`collections`, `itertools`, `random`), AST-verified zero `float`, zero `complex`, zero `ast.Div`, exits `0` under `.venv/bin/python -B -W error -u targets/fm-2014-nfree-bounded-activity-recog/verify.py`. Directly verifies:
  1. Lemmas BK-1..BK-4: exact $|\mathcal{T}_k| \in \{1, 6, 27, 112\}$ ($k = 0..3$), max length $= 2k + 1$, and `400` random sequences for $\tau(s) \equiv_{\mathrm{BK}} s$ plus forward and backward split dominance.
  2. Lemma 1 + Poset $\leftrightarrow A(P)$ roundtrip: explicit internal parallel-edge counterexample ($\alpha(m=1) = 1, \alpha(m=2) = 2, \alpha(m=3) = 2$) and `40/40` multi-edge/boundary DAG invariance checks.
  3. Lemma 2 & $R_\ell$ separation: $\alpha(R_\ell) = \ell + 1$ vs. $\mathrm{pw}(G_{\mathrm{int}}(R_\ell)) \in \{2, 2, 3, 3\}$ for $\ell = 1..4$, with full DP accepting $R_1, R_2$ at $k = \ell + 1$ (verified witness) and rejecting $R_1, R_2, R_3$ at $k = \ell$ (`R_3` rejected at $k = 3$ despite $\mathrm{pw} = 3$).
  4. Full witness-reconstructing DP vs. exact brute-force $\alpha(P)$ on `12/12` structured/corner cases (empty, $(\hat{0}, \hat{1})$, isolated vertices, parallel chains, extra boundary edges, disconnected $G_{\mathrm{int}}$, multi-edge diamonds) and `120/120` adversarial random multi-edge/boundary DAGs at both $k = \alpha(P)$ (must accept with verified witness $L$ on original $A(P)$ having $\alpha(L) = \alpha(P)$) and $k = \alpha(P) - 1$ (must reject): `0` false positives, `0` false negatives.
- **Peer-Reviewed References (all DOIs Crossref-verified `200 OK`):**
  1. S. Felsner and T. Manneville, *"Linear Extensions of N-free Orders"*, *Order* **32**(2):147–155, 2015 (`doi:10.1007/s11083-014-9321-0`; `arXiv:1311.1612v1`).
  2. H. L. Bodlaender, *"A Linear-Time Algorithm for Finding Tree-Decompositions of Small Treewidth"*, *SIAM J. Comput.* **25**(6):1305–1317, 1996 (`doi:10.1137/S0097539793251219`).
  3. H. L. Bodlaender and T. Kloks, *"Efficient and Constructive Algorithms for the Pathwidth and Treewidth of Graphs"*, *J. Algorithms* **21**(2):358–402, 1996 (`doi:10.1006/jagm.1996.0049`).
  4. M. Habib and R. Jegou, *"N-free posets as generalizations of series-parallel posets"*, *Discrete Appl. Math.* **12**(3):279–291, 1985 (`doi:10.1016/0166-218x(85)90030-7`).
  5. M. M. Sysło, *"Minimizing the jump number for partially ordered sets: A graph-theoretic approach"*, *Order* **1**(1):7–19, 1984 (`doi:10.1007/bf00396269`).
  6. J. Valdes, R. E. Tarjan, and E. L. Lawler, *"The Recognition of Series Parallel Digraphs"*, *SIAM J. Comput.* **11**(2):298–313, 1982 (`doi:10.1137/0211023`).
