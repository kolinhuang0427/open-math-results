# Proof: `3-COLLAPSIBILITY` Is $\mathrm{NP}$-Complete

**Target:** Martin Tancer, *"$d$-collapsibility is NP-complete for $d \ge 4$"*, *Chicago Journal of Theoretical Computer Science*, **2010**, Article 3, pp. 1–28 (`doi:10.4086/cjtcs.2010.003`, `cjtcs:2010.003`, `arXiv:0808.1991v2`, `Zbl 1286.68210`; published June 21, 2010; prelim. *EuroComb 2009*, `Zbl 1272.05208`; `CC-BY 3.0`), Theorems 1.1–1.2 (pp. 2–3) and Section 4.3 (p. 19).

**Result:** **Wegner's `3-COLLAPSIBILITY` is $\mathrm{NP}$-complete.** Combined with Tancer's Theorem 1.1(i)–(ii), deciding Wegner's $d$-collapsibility of a finite abstract simplicial complex is solvable in polynomial time for $d \le 2$ and $\mathrm{NP}$-complete for every fixed $d \ge 3$.

*(Terminology note: This theorem concerns **Wegner's $d$-collapsibility** at $d = 3$ — repeatedly removing a face $\sigma$ of dimension $\le 2$ contained in a unique inclusion-maximal face $\tau(\sigma)$ together with $[\sigma, \tau(\sigma)]$. It is distinct from **Whitehead $3$-dimensional simplicial collapsibility**, proved $\mathrm{NP}$-complete by Tancer (2016), *DCG* 55:21–38, `arXiv:1211.6254`, and from **Whitehead $(d, k)$-collapsibility**, studied by Paolini (2018), `arXiv:1703.06983`.)*

---

## Main Theorem and Overview

**Theorem 1.** *`3-COLLAPSIBILITY` is $\mathrm{NP}$-complete.*

In Tancer (2010), every component of the `3-SAT` reduction — the connecting gadget $C_{\mathrm{glued}}(\sigma; \gamma_1, \dots, \gamma_t)$, the clause gadget $G^i$, the merge gadget $M_i$, the tidy connection $T$, and the dimension-reduction lemma (Lemma 5.2) — already operates at $d = 3$, subject to two technical defects in Tancer (2010) that we isolate and repair completely in Sections 2–3 below:
1. **Section 3.3 (`H/≈^+`) boundary-edge subdivision defect at $d = 3$:** Tancer's literal $H / \approx^+$ subdivides boundary edges $\{-e_i, e_j\}$ while leaving $\{e_i, e_j\} \subset \vartheta$ un-subdivided, creating $3$ spurious $3$-collapsible triangles $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ in addition to $\rho$. We fix this cleanly by omitting all boundary $1$-face subdivisions of $\partial P$, yielding a pure $3$-complex $C(\rho)$ with $103$ maximal $3$-simplices, $24$ vertices, and unique $3$-collapsible face $\rho$ (and $103 + 36t$ maximal $3$-simplices for $t \ge 1$ with pairwise distance $\ge 3$).
2. **Lemma 5.4 degree-$\le 2$ hypothesis:** Tancer's Lemma 5.4 asked that *every* $(d-1)$-face in $K \setminus L$ lie in at most two $d$-faces of $K \setminus L$, which fails on the $7$-fold glued boundary triangles of $C(\rho)$ at $d = 3$. Restricting the edges of the dual graph to degree-$\le 2$ interior $2$-faces ($G^{\le 2}_3(K \setminus L)$) fixes the statement while keeping the spanning-tree proof intact.

The sole fundamental obstruction to $d = 3$ in Tancer (2010) is the variable gadget $V_j$ (Section 4.3, Lemma 4.2(i), p. 19): any single full-simplex gadget $2^S$ with disjoint initial triangles $\iota^+, \iota^-$ runs into the $K_{3,3}$ edge-packing obstruction ($6 + 6 = 12 > 9$), preventing mutual blocking inside a single full simplex.

**The Breakthrough (Section 4).** We replace Tancer's single-simplex variable gadget with a **6-vertex non-simplex variable switch** consisting of **two $4$-simplices glued along a common tetrahedron**:
$$V_j = 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, s_j\}} \cup 2^{\{p^+_j, q^+_j, p^-_j, q^-_j, t_j\}}.$$
Here $V_j$ has $6$ vertices, $48$ faces (including $\emptyset$), $2$ maximal $4$-simplices ($\Delta^{\mathrm{start}}_j$ with apex $s_j$ and $\Delta^{\mathrm{out}}_j$ with apex $t_j$), and $16$ triangles partitioned into $2$ initial triangles $\iota^\pm_j = \{p^\pm_j, q^\pm_j, t_j\}$, $6$ free triangles $F_j = \{\lambda^\pm_j = \{p^\pm_j, q^\pm_j, s_j\}\} \cup \binom{Q_j}{3}$, and $8$ attaching triangles $A_j = \{\{x, y, z\} : x \in \{p^+_j, q^+_j\},\, y \in \{p^-_j, q^-_j\},\, z \in \{s_j, t_j\}\}$ locked by $T$. Collapsing $\lambda^+_j$ destroys $\Delta^{\mathrm{start}}_j$ and permanently locks the $4$-tetrahedron invariant
$$Z^+_j = \{p^-_j, q^-_j\} * C_4(p^+_j, s_j, q^+_j, t_j)$$
until $T$ activates, giving an elementary mutual-exclusion proof (Lemma 6) with full tidy-up to $\emptyset$ on both branches (Lemma 5) and linear total size $|\mathcal{F}(\Phi)| = O(m + n)$.

---

## 1. Preliminaries and Membership in $\mathrm{NP}$

All simplicial complexes are finite abstract simplicial complexes: finite families $K$ of finite sets closed under taking subsets (an elementary collapse of a maximal vertex $\{v\}$ removes $\{v\}$ and leaves $\emptyset$, so $K \searrow \emptyset$ means all non-empty faces are removed, matching Tancer (2010), Section 1.1). For a face $\sigma \in K$, its dimension is $\dim(\sigma) = |\sigma| - 1$.

A non-empty face $\sigma \in K$ is **$3$-collapsible** in $K$ if:
1. $\dim(\sigma) \le 2$ (i.e., $1 \le |\sigma| \le 3$: a vertex, edge, or triangle), and
2. $\sigma$ is contained in a **unique inclusion-maximal face** $\tau(\sigma)$ of $K$ (allowing $\tau(\sigma) = \sigma$).

The **elementary $3$-collapse** at $\sigma$ produces the subcomplex
$$K_\sigma = K \setminus [\sigma, \tau(\sigma)], \qquad [\sigma, \tau(\sigma)] = \{\eta \in K : \sigma \subseteq \eta \subseteq \tau(\sigma)\},$$
written $K \to K_\sigma$. We write $K \searrow L$ if $L$ is obtained from $K$ by a finite sequence of elementary $3$-collapses, and call $K$ **$3$-collapsible** if $K \searrow \emptyset$ (no non-empty faces remain). For a finite set $S$, $2^S$ denotes the full simplex of all subsets of $S$.

**Proposition 1 (Membership in $\mathrm{NP}$).** *`3-COLLAPSIBILITY` belongs to $\mathrm{NP}$.*

*Proof.* Given a finite simplicial complex $K$ encoded by its set of faces (size $|K|$), a certificate for $K \searrow \emptyset$ is a sequence of non-empty faces $(\sigma_1, \dots, \sigma_r)$ with $|\sigma_k| \le 3$. Each elementary $3$-collapse deletes at least $\sigma_k$, so $r \le |K|$. Starting from $K_1 = K$, a deterministic verifier checks at each step $k = 1, \dots, r$ that $\sigma_k \in K_k$, $|\sigma_k| \le 3$, and $\{\eta \in K_k : \sigma_k \subseteq \eta\}$ has a unique inclusion-maximal element $\tau_k$, deletes $[\sigma_k, \tau_k]$, and finally checks $K_{r+1}$ has no non-empty faces. This runs in polynomial time in $|K|$. $\square$

---

## 2. Auxiliary Lemmas for $3$-Collapsing

To keep the proof self-contained (and to fix Tancer's Lemma 5.4), we state and prove the four structural lemmas specialized to $d = 3$.

**Lemma 1 (Triangles-first $3$-collapsing; Tancer Lemmas 5.1–5.2).** *Let $K$ be a $3$-collapsible simplicial complex. Then there exists a $3$-collapsing $K = K_1 \to K_2 \to \cdots \to K_N = \emptyset$ in which all elementary $3$-collapses of $2$-faces (triangles) precede all removals of faces of dimension $\le 1$.*

*Proof.* First observe that if $\sigma \in K$ is $3$-collapsible with unique maximal superface $\tau = \tau(\sigma)$ and $\sigma' \supseteq \sigma$ is any face of $K$ with $\dim(\sigma') \le 2$, then $\tau$ is also the unique maximal superface of $\sigma'$ and $K_{\sigma'} \searrow K_\sigma$. Indeed, by induction on $|\sigma' \setminus \sigma|$ it suffices to treat $\sigma' = \sigma \cup \{v_1\}$; listing $\tau \setminus \sigma = \{v_1, \dots, v_s\}$, collapsing $\eta_1 = \sigma \cup \{v_1\}, \eta_2 = \sigma \cup \{v_2\}, \dots, \eta_s = \sigma \cup \{v_s\}$ in turn (each $\eta_i$ having unique maximal superface $\tau \setminus \{v_1, \dots, v_{i-1}\}$) removes all faces $\eta \in [\sigma, \tau]$ except $\sigma$ itself, which is then maximal and removed by one final collapse to $K_\sigma$.

Given any $3$-collapsing of $K$, repeatedly pick any step $K' \to K'_\sigma$ where $\dim(\sigma) \le 1$ and $\sigma$ is not maximal in $K'$, choose $\sigma' \supsetneq \sigma$ in $K'$ that is either a $2$-face or maximal in $K'$, and replace $K' \to K'_\sigma$ by $K' \to K'_{\sigma'} \searrow K'_\sigma$. Each replacement strictly increases the number of elementary $3$-collapses (bounded above by $|K|$), so this terminates with every collapsed face either a $2$-face or maximal of dimension $\le 1$. Finally, removing a maximal face $\mu$ of dimension $\le 1$ affects no face of dimension $\ge 2$, so every removal of a maximal face of dimension $\le 1$ commutes past any subsequent collapse of a $2$-face and can be deferred to the end. $\square$

**Lemma 2 (Collapsing a subcomplex; Tancer Lemma 5.3).** *Let $L' \subseteq K' \subseteq K$ be simplicial complexes such that every $\eta \in K$ containing some $\sigma \in K' \setminus L'$ satisfies $\eta \in K' \setminus L'$. If $K' \searrow L'$, then $L = (K \setminus K') \cup L'$ is a simplicial complex and $K \searrow L$.*

*Proof.* By induction on the length of $K' \searrow L'$, let $K' \to K'_{\sigma'}$ be the first elementary $3$-collapse with $L' \subseteq K'_{\sigma'}$. Then $\sigma' \in K' \setminus L'$. By hypothesis every superface of $\sigma'$ in $K$ belongs to $K' \setminus L' \subseteq K'$, so the maximal superfaces of $\sigma'$ in $K$ and in $K'$ coincide, making $\sigma'$ $3$-collapsible in $K$ with $K_{\sigma'} \cap K' = K'_{\sigma'}$, $K_{\sigma'} \setminus K'_{\sigma'} = K \setminus K'$, and preserving the hypothesis for $L' \subseteq K'_{\sigma'} \subseteq K_{\sigma'}$. $\square$

**Lemma 3 (Spanning-tree $3$-collapsing of a pure $3$-complex; strengthening of Tancer Lemma 5.4).** *Let $K$ be a $3$-dimensional simplicial complex and $L \subseteq K$ a subcomplex. Let $G^{\le 2}_3(K \setminus L)$ be the graph whose vertices are the $3$-faces ($4$-element sets) in $K \setminus L$, with an edge between two distinct $3$-faces $\tau_1, \tau_2$ whenever $\tau_1 \cap \tau_2$ is a $2$-face in $K \setminus L$ that is contained in **no other** $3$-face of $K$ (i.e., $\tau_1, \tau_2$ are the exact two $3$-faces of $K$ containing $\tau_1 \cap \tau_2$). Assume:*
1. *$K \setminus L$ contains a $3$-collapsible $2$-face $\sigma$ whose unique maximal superface in $K$ is a $3$-face $\tau_0 \in K \setminus L$;*
2. *$G^{\le 2}_3(K \setminus L)$ is connected.*

*Then $K \searrow L$.*

*(Remark: Tancer's Lemma 5.4 stated the stronger hypothesis that **every** $(d-1)$-face in $K \setminus L$ lies in at most two $d$-faces of $K \setminus L$, which does not hold on the $7$-fold glued boundary triangles of $C(\rho)$ at $d = 3$. Restricting edges of the dual graph to degree-$\le 2$ triangles repairs the statement while keeping the spanning-tree proof intact.)*

*Proof.* Order the vertices of $G^{\le 2}_3(K \setminus L)$ as $\tau_0, \tau_1, \dots, \tau_r$ via a BFS tree rooted at $\tau_0$, so each $\tau_i$ ($i \ge 1$) is adjacent in $G^{\le 2}_3(K \setminus L)$ to some $\tau_{p(i)}$ with $p(i) < i$, sharing a $2$-face $\sigma_i = \tau_i \cap \tau_{p(i)} \in K \setminus L$ whose only containing $3$-faces in $K$ are $\tau_i$ and $\tau_{p(i)}$. Set $K_0 = K_\sigma$ (which deletes $\tau_0$ and $\sigma$, leaving $L$ untouched since $\sigma \in K \setminus L$). Inductively, in $K_{i-1}$, $\tau_{p(i)}$ has already been deleted while $\tau_i$ remains, so $\tau_i$ is the unique $3$-face (hence unique maximal face) of $K_{i-1}$ containing $\sigma_i$; thus $K_{i-1} \to K_i = (K_{i-1})_{\sigma_i}$ is a valid elementary $3$-collapse preserving $L \subseteq K_i$. In $K_r$, no $3$-faces remain in $K_r \setminus L$, so every face in $K_r \setminus L$ has dimension $\le 2$; deleting all remaining faces of $K_r \setminus L$ in order of non-increasing dimension (each is maximal of dimension $\le 2$ when deleted) yields $K_r \searrow L$. $\square$

**Lemma 4 (Gluing distant faces; Tancer Lemmas 5.5–5.6).** *Two faces $\omega, \eta$ of a simplicial complex $K$ are **distant** if every $u \in \omega$ and $v \in \eta$ have graph distance $\operatorname{dist}_K(u, v) \ge 3$ in the $1$-skeleton of $K$. Let $C$ be a $3$-dimensional complex containing pairwise distant $2$-faces $\rho, \zeta_1, \dots, \zeta_t$ ($t \ge 0$), let $C' = 2^\rho \cup 2^{\zeta_1} \cup \cdots \cup 2^{\zeta_t}$, and suppose $C \searrow C' \setminus \{\rho\}$ and $\rho$ is the unique $3$-collapsible face of $C$. Let $L$ be any simplicial complex containing pairwise distinct (not necessarily disjoint) $2$-faces $\sigma, \gamma_1, \dots, \gamma_t$, and form $L \cup C_{\mathrm{glued}}(\sigma; \gamma_1, \dots, \gamma_t)$ from the disjoint union $L \dot{\cup} C$ by identifying $\rho$ with $\sigma$ and each $\zeta_r$ with $\gamma_r$ (via fixed vertex bijections). Then:*
1. *(No degeneracy or collision on $C \setminus C'$): The quotient map $\pi : V(C) \to V(L \cup C_{\mathrm{glued}})$ is injective on every face of $C$ and maps the faces of $C \setminus C'$ bijectively onto $C_{\mathrm{glued}} \setminus (2^\sigma \cup \bigcup_{r=1}^t 2^{\gamma_r})$. Every $3$-face of $C_{\mathrm{glued}}$ contains at least one interior vertex $w \in V(C) \setminus V(C')$ outside $V(L)$. In particular, $L \cap C_{\mathrm{glued}} = 2^\sigma \cup \bigcup_{r=1}^t 2^{\gamma_r}$, and no non-edge of $L$ becomes an edge of $C_{\mathrm{glued}}$.*
2. *(Activation): If $\sigma$ is inclusion-maximal in $L$, then $L \cup C_{\mathrm{glued}}(\sigma; \gamma_1, \dots, \gamma_t) \searrow L \setminus \{\sigma\}$.*
3. *(Unique collapsible face): Every face $\eta \in C_{\mathrm{glued}}$ of dimension $\le 2$ with $\eta \ne \sigma$ is contained in at least two distinct $3$-faces of $C_{\mathrm{glued}}$ (which are maximal in $L \cup C_{\mathrm{glued}}$). Thus no elementary $3$-collapse in any supercomplex containing $C_{\mathrm{glued}}$ can remove any face of $C_{\mathrm{glued}}$ unless $\sigma$ itself is collapsed while $\sigma$ is maximal in $L$.*

*Proof.*
1. Every face $\alpha \in C$ is a clique in the $1$-skeleton of $C$ (pairwise vertex distance $\le 1 < 3$), so $\alpha$ intersects at most one face in $\{\rho, \zeta_1, \dots, \zeta_t\}$. Hence $\pi$ is injective on $\alpha$. If $\alpha \in C \setminus C'$, then $\alpha$ contains at least one non-glued vertex $w \in V(C) \setminus V(C')$; every glued vertex of $\alpha$ is adjacent to $w$, and since distinct faces in $\{\rho, \zeta_1, \dots, \zeta_t\}$ are at distance $\ge 3$, $w$ can be adjacent to vertices of at most one face $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$. Hence any $\beta \in C$ with $\pi(\beta) = \pi(\alpha)$ must contain the same non-glued vertices (including $w$) and therefore its glued vertices must lie in the exact same $\xi$, forcing $\beta = \alpha$. Since every $3$-face of $C$ has $4$ vertices while every $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$ has only $3$ vertices, every $3$-face of $C$ lies in $C \setminus C'$ and has a vertex outside $V(L)$. Similarly, if $\pi(\alpha) \subseteq V(L)$ for some $\alpha \in C$, then $\alpha$ has no non-glued vertex and must lie inside a single $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$, so $\pi(\alpha) \in 2^\sigma \cup \bigcup_r 2^{\gamma_r} \subseteq L$.
2. Let $C = C_1 \to C_2 \to \cdots \to C_s = C' \setminus \{\rho\}$ be a $3$-collapsing with $C_{i+1} = (C_i)_{\alpha_i}$. Note $\alpha_i \in C_i \setminus (C' \setminus \{\rho\})$, so either $\alpha_i = \rho$ or $\alpha_i \in C \setminus C'$. We verify by induction on $i$ that $K_i := L \cup \pi(C_i) \to L \cup \pi(C_{i+1}) = K_{i+1}$ via collapsing $\pi(\alpha_i)$ (except when $\alpha_i = \rho$, where $\sigma$ is also deleted from $L$, giving $(L \setminus \{\sigma\}) \cup \pi(C_{i+1})$).
   - If $\alpha_i = \rho$: any face of $L$ containing $\sigma = \pi(\rho)$ equals $\sigma$ (since $\sigma$ is maximal in $L$). If $\beta \in C_i$ has $\pi(\beta) \supseteq \sigma$, then the three vertices of $\beta$ mapping to $\sigma$ form a clique in $C$, hence lie in a single $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$ with $\pi(\xi) = \sigma$; since $\sigma, \gamma_1, \dots, \gamma_t$ are pairwise distinct, $\xi = \rho$, so $\beta \supseteq \rho$. Thus the maximal faces of $K_i$ containing $\sigma$ are in bijection via $\pi$ with the maximal faces of $C_i$ containing $\rho$, so $\sigma$ is $3$-collapsible in $K_i$ with unique maximal superface $\pi(\tau_{C_i}(\rho))$, and collapsing $\sigma$ deletes $\pi([\rho, \tau_{C_i}(\rho)])$ (which includes $\sigma$ and no other face of $L$).
   - If $\alpha_i \in C_i \setminus C'$: $\alpha_i$ contains a non-glued vertex $w \notin V(L)$, so no face of $L$ contains $\pi(\alpha_i)$. For any $\beta \in C_i$ with $\pi(\beta) \supseteq \pi(\alpha_i)$, we have $w \in \beta$, and as in (1) all glued vertices of $\alpha_i$ and $\beta$ lie in the same single $\xi \in \{\rho, \zeta_1, \dots, \zeta_t\}$ adjacent to $w$, forcing $\beta \supseteq \alpha_i$. Thus $\pi(\alpha_i)$ has unique maximal superface $\pi(\tau_{C_i}(\alpha_i))$ in $K_i$, and collapsing it yields $K_{i+1}$.
   Since $\pi(C_s) = \pi(C' \setminus \{\rho\}) \subseteq L \setminus \{\sigma\}$, the final complex is exactly $L \setminus \{\sigma\}$.
3. Every face $\tilde{\eta} \in C \setminus \{\rho\}$ of dimension $\le 2$ is not $3$-collapsible in the pure $3$-complex $C$, so $\tilde{\eta}$ lies in at least two distinct $3$-faces $\tau_1, \tau_2 \in C$. By (1), $\pi(\tau_1) \ne \pi(\tau_2)$ are distinct $3$-faces of $C_{\mathrm{glued}}$, each containing an interior vertex outside $V(L)$ (so no face of $L$ or any other gadget can strictly contain $\pi(\tau_1)$ or $\pi(\tau_2)$). For any $\eta \in C_{\mathrm{glued}} \setminus \{\sigma\}$ of dimension $\le 2$, pick a preimage $\tilde{\eta} \in C$ with $\pi(\tilde{\eta}) = \eta$; since $\eta \ne \sigma$, $\tilde{\eta} \ne \rho$, so $\eta$ lies in $\ge 2$ maximal $3$-faces of $C_{\mathrm{glued}}$. Finally, if an elementary $3$-collapse at $\eta$ removes any face of $C_{\mathrm{glued}}$, downward closure forces $\eta \in C_{\mathrm{glued}}$, hence $\eta = \sigma$; and since $\sigma$ lies in a $3$-face $\pi(\tau_C(\rho))$ with a vertex outside $V(L)$, $\sigma$ can lie in a unique maximal face only if no face of $L$ strictly contains $\sigma$ (i.e., $\sigma$ is maximal in $L$). $\square$

---

## 3. Explicit Repaired Connecting Gadget $C(\rho; \zeta_1, \dots, \zeta_t)$ at $d = 3$

**Technical Note on Tancer (2010), Section 3.3.** In Tancer's original construction of $C(\rho) = H / \approx^+$ (pp. 11–12), $H$ is formed by subdividing all faces in $J \setminus 2^\vartheta$ where $\vartheta = \{0, e_1, \dots, e_d\}$. At $d = 2$ (Tancer's Figure 5), the proper boundary faces of $\vartheta$ are only vertices, so the triangulations of all glued facets $F_s$ ($s \ne (1, \dots, 1)$) match. At $d = 3$, however, the boundary edge $\{e_1, e_2\} \subset \vartheta$ is left un-subdivided in $F_{(1, 1, -1)} = \{e_1, e_2, -e_3\}$, whereas the corresponding edge $\{-e_1, e_2\}$ in $F_{(-1, 1, -1)}$ is subdivided; consequently $H / \approx^+$ acquires $3$ spurious $3$-collapsible triangles $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$ in addition to $\rho$ (verified explicitly in [verify.py](verify.py)). The repair below is completely elementary: omit all subdivisions of boundary edges of $\partial P$.

### Construction of $C(\rho)$ at $d = 3$

Let $J$ be the standard triangulation of the $3$-dimensional crosspolytope (octahedron) $P$ on the $7$ vertices $\{0, \pm e_1, \pm e_2, \pm e_3\}$, with the $8$ maximal $3$-simplices
$$\tau_s = \{0, s_1 e_1, s_2 e_2, s_3 e_3\}, \qquad s = (s_1, s_2, s_3) \in \{-1, 1\}^3.$$
Let $u = (1, 1, 1)$, $\vartheta = \tau_u = \{0, e_1, e_2, e_3\}$, and let $F_s = \{s_1 e_1, s_2 e_2, s_3 e_3\}$ be the $8$ boundary $2$-faces of $\partial P$. Let $\mathcal{S} \subset J \setminus 2^\vartheta$ consist of the $26$ faces of $J \setminus 2^\vartheta$ that are either:
- interior faces containing $0$ of dimension $\ge 1$: the $7$ tetrahedra $\tau_s$ ($s \ne u$), the $9$ interior triangles $\{0, s_i e_i, s_j e_j\} \not\subseteq \vartheta$, and the $3$ interior edges $\{0, -e_i\}$ ($i \in \{1, 2, 3\}$); or
- the $7$ boundary $2$-faces $F_s$ ($s \ne u$).

(No boundary $0$-face or boundary $1$-face of $\partial P$ is in $\mathcal{S}$.) Form $H_{\mathrm{fix}}$ from $J$ by iterated stellar subdivision of all faces in $\mathcal{S}$ in order of decreasing dimension (first all $3$-faces in $\mathcal{S}$, then all $2$-faces in $\mathcal{S}$, then all $1$-faces in $\mathcal{S}$), writing $v_\alpha$ for the stellar vertex introduced for $\alpha \in \mathcal{S}$. At each dimension stage, no current $3$-simplex contains two distinct faces of $\mathcal{S}$ of that dimension, so $H_{\mathrm{fix}}$ is canonically defined and triangulates the $3$-ball $P$ with $103$ maximal $3$-simplices.

Define the vertex quotient map $q : V(H_{\mathrm{fix}}) \to V(C(\rho))$ by
$$q(0) = \bar{0}, \qquad q(e_i) = q(-e_i) = \bar{e}_i \ (i \in \{1, 2, 3\}), \qquad q(v_{F_s}) = \bar{b} \ (s \ne u),$$
and $q(v_\alpha) = v_\alpha$ (kept pairwise distinct) for all $19$ interior faces $\alpha \in \mathcal{S}$ containing $0$. Define $C(\rho) = q(H_{\mathrm{fix}})$ as the simplicial complex with maximal faces $\{q(\Delta) : \Delta \in H_{\mathrm{fix}} \text{ maximal}\}$ and distinguish $\rho = \{\bar{e}_1, \bar{e}_2, \bar{e}_3\}$.

### Construction of $C(\rho; \zeta_1, \dots, \zeta_t)$ for $t \ge 1$

Pick the strictly interior $3$-simplex $\xi = \{\bar{0}, v_{\{0,-e_1\}}, v_{\{0,-e_1,-e_2\}}, v_{\{0,-e_1,-e_2,-e_3\}}\} \in C(\rho)$ (note $V(\xi) \cap \rho = \emptyset$, since every vertex of $\xi$ lies in $\operatorname{int}(P)$). Order its $4$ vertices as $w_{0,M}, w_{1,M}, w_{2,M}, w_{3,M}$ where $M = 3t + 1$. Introduce $4(M - 1) = 12t$ fresh vertices $w_{a, s}$ ($0 \le a \le 3$, $1 \le s \le M - 1$), and build the triangulation $D(\zeta_1, \dots, \zeta_t)$ of $\xi$ with $1 + 12(M - 1) = 36t + 1$ maximal $3$-simplices:
- Inner core $3$-simplex $Q_1 = \{w_{0,1}, w_{1,1}, w_{2,1}, w_{3,1}\}$;
- For each concentric layer $s = 2, \dots, M$, the $12$ staircase $3$-simplices triangulating $\partial \Delta^3 \times [0, 1]$: for every triple $0 \le a < b < c \le 3$,
  $$\{w_{a,s-1}, w_{b,s-1}, w_{c,s-1}, w_{c,s}\}, \quad \{w_{a,s-1}, w_{b,s-1}, w_{b,s}, w_{c,s}\}, \quad \{w_{a,s-1}, w_{a,s}, w_{b,s}, w_{c,s}\}.$$
  On every shared quadrilateral wall $\{w_{a,s-1}, w_{b,s-1}, w_{a,s}, w_{b,s}\}$ ($a < b$), both adjacent prisms use the exact same diagonal $\{w_{a,s-1}, w_{b,s}\}$, and the outer boundary on layer $M$ is precisely $\partial \xi$ un-subdivided.

Set $\zeta_j = \{w_{0, 3j-2}, w_{1, 3j-2}, w_{2, 3j-2}\}$ for $j = 1, \dots, t$, and define
$$C(\rho; \zeta_1, \dots, \zeta_t) = (C(\rho) \setminus \{\xi\}) \cup D(\zeta_1, \dots, \zeta_t).$$

**Proposition 2 (Tancer Proposition 3.2 at $d = 3$, repaired and self-contained).** *For every integer $t \ge 0$, $C = C(\rho; \zeta_1, \dots, \zeta_t)$ is a pure $3$-dimensional simplicial complex satisfying:*
1. *$\rho, \zeta_1, \dots, \zeta_t$ are pairwise distant $2$-faces of $C$ (graph distance $\ge 3$).*
2. *With $C' = 2^\rho \cup 2^{\zeta_1} \cup \cdots \cup 2^{\zeta_t}$, we have $C \searrow C' \setminus \{\rho\}$.*
3. *$\rho$ is the unique $3$-collapsible face of $C$.*
4. *$C$ has exactly $103$ maximal $3$-simplices ($24$ vertices) for $t = 0$, and $103 + 36t$ maximal $3$-simplices ($24 + 12t$ vertices) for $t \ge 1$; its total number of faces is $O(t)$ and it is constructible in $O(t)$ time.*

*Proof.*
- *Well-definedness of $C(\rho)$:* Every $3$-simplex $\Delta$ of $H_{\mathrm{fix}}$ lies in a unique octant $\tau_s$. For $s = u$, $\Delta = \vartheta$ is the unique $3$-simplex containing no octant centroid $v_{\tau_s}$. For $s \ne u$, every $3$-simplex in $\tau_s$ contains $v_{\tau_s}$ (fixed and distinct across the $7$ octants $s \ne u$), and within a fixed octant $\tau_s$ no two vertices are antipodal and only one boundary face $F_s$ exists, so $q$ is injective on $V(H_{\mathrm{fix}} \cap 2^{\tau_s})$. Hence $q$ maps every $3$-simplex injectively and maps all $103$ $3$-simplices of $H_{\mathrm{fix}}$ to $103$ distinct $3$-simplices of $C(\rho)$.
- *(3) Unique $3$-collapsible face:* By Lemma 1, any $3$-collapsible face in a pure $3$-complex lies in a $3$-collapsible $2$-face. In $H_{\mathrm{fix}}$, every interior $2$-face lies in exactly $2$ distinct $3$-simplices (whose images in $C(\rho)$ remain distinct), and every boundary $2$-face on $F_s$ ($s \ne u$) maps to $\{\bar{e}_i, \bar{e}_j, \bar{b}\}$, which lies in $7$ distinct $3$-simplices (one per octant $s \ne u$). Only $\rho = q(F_u)$ lies in a single $3$-simplex, namely $q(\vartheta) = \{\bar{0}, \bar{e}_1, \bar{e}_2, \bar{e}_3\}$; every proper subface of $\rho$ lies in $q(\vartheta)$ and in $\ge 7$ boundary $3$-simplices. When $t \ge 1$, replacing $\xi$ by the triangulated $3$-simplex $D$ keeps every $2$-face of $\partial \xi$ and every interior $2$-face of $D$ in exactly $2$ $3$-simplices (and every edge/vertex of $D$ in $\ge 2$ $3$-simplices), so $\rho$ remains the unique $3$-collapsible face.
- *(1) Pairwise distance $\ge 3$:* Every edge in $D$ changes the shell index $s \in \{1, \dots, M\}$ by at most $1$. For $1 \le j < k \le t$, $\zeta_j$ lies on shell $3j - 2$ and $\zeta_k$ on shell $3k - 2$: any path inside $D$ has length $\ge 3(k - j) \ge 3$, while any path exiting $D$ through shell $M = 3t + 1$ has length $\ge (M - (3j - 2)) + (M - (3k - 2)) \ge 3 + 3 = 6$. Any path from $\zeta_j$ to $\rho$ must exit $D$ through shell $M$ (length $\ge M - (3j - 2) \ge 3$) plus at least $1$ more edge since $V(\xi) \cap \rho = \emptyset$, giving distance $\ge 4 \ge 3$.
- *(2) $C \searrow C' \setminus \{\rho\}$:* Apply Lemma 3 with $K = C$ and $L = C' \setminus \{\rho\}$. The $2$-face $\rho \in K \setminus L$ is $3$-collapsible with unique maximal superface $q(\vartheta) \in K \setminus L$. Every interior $2$-face of the triangulated $3$-ball $H_{\mathrm{fix}}^\dagger$ (obtained from $H_{\mathrm{fix}}$ by replacing $\xi$ with $D$) lies in **exactly $2$** $3$-simplices of $C$. Removing the $t$ triangles $\zeta_1, \dots, \zeta_t$ from the interior dual graph of $H_{\mathrm{fix}}^\dagger$ leaves it connected: within each layer $Q_s$ ($2 \le s \le M$) the $4$ triangular prisms are glued along $6$ interior quadrilateral walls (each split into $2$ degree-$2$ triangles), so $Q_s$ is dual-connected; between $Q_s$ and $Q_{s-1}$ ($2 \le s \le M$) there are $4$ boundary triangles of shell $s - 1$, at most one of which is a $\zeta_j$, leaving at least $3$ connecting triangles; all $4$ triangles of $\partial \xi$ connect $D$ to $H_{\mathrm{fix}} \setminus \{\xi\}$; and $H_{\mathrm{fix}} \setminus \{\xi\}$ is dual-connected via its interior $2$-faces (since $P \setminus \operatorname{int}(\xi) \cong S^2 \times [0, 1]$ is connected). Hence $G^{\le 2}_3(K \setminus L)$ is connected, and Lemma 3 yields $C \searrow C' \setminus \{\rho\}$.
- *(4) Size:* Immediate from the exact counts ($103$ for $t = 0$, $103 - 1 + 1 + 12(3t) = 103 + 36t$ for $t \ge 1$). $\square$

---

## 4. The 6-Vertex Variable Switch Gadget $V_j$

For each variable $x_j$ ($j \in \{1, \dots, m\}$), define the **variable gadget** $V_j$ on the $6$ vertices
$$V(V_j) = \{p^+_j, q^+_j, p^-_j, q^-_j, s_j, t_j\}$$
as the union of two $4$-simplices sharing the tetrahedron $Q_j = \{p^+_j, q^+_j, p^-_j, q^-_j\}$:
$$V_j = 2^{\Delta^{\mathrm{start}}_j} \cup 2^{\Delta^{\mathrm{out}}_j}, \qquad \Delta^{\mathrm{start}}_j = \{p^+_j, q^+_j, p^-_j, q^-_j, s_j\}, \quad \Delta^{\mathrm{out}}_j = \{p^+_j, q^+_j, p^-_j, q^-_j, t_j\}.$$
Notice that $\{s_j, t_j\} \notin V_j$. The $16$ triangles ($2$-faces) of $V_j$ are partitioned into three disjoint sets:
1. **$2$ initial (output) triangles:**
   $$\iota^+_j = \{p^+_j, q^+_j, t_j\}, \qquad \iota^-_j = \{p^-_j, q^-_j, t_j\}.$$
2. **$6$ free (liberation) triangles $F_j$:** the two starter triangles
   $$\lambda^+_j = \{p^+_j, q^+_j, s_j\}, \qquad \lambda^-_j = \{p^-_j, q^-_j, s_j\},$$
   together with all $4$ triangles of the shared tetrahedron $Q_j$:
   $$\{p^+_j, q^+_j, p^-_j\}, \quad \{p^+_j, q^+_j, q^-_j\}, \quad \{p^-_j, q^-_j, p^+_j\}, \quad \{p^-_j, q^-_j, q^+_j\}.$$
3. **$8$ attaching triangles $A_j$** (glued to the tidy connection $T$):
   $$A_j = \bigl\{\{x, y, z\} : x \in \{p^+_j, q^+_j\},\ y \in \{p^-_j, q^-_j\},\ z \in \{s_j, t_j\}\bigr\}.$$

Observe the exact involutive automorphism $\pi_j$ of $V_j$ swapping $p^+_j \leftrightarrow p^-_j$ and $q^+_j \leftrightarrow q^-_j$ while fixing $s_j$ and $t_j$: it swaps $\iota^+_j \leftrightarrow \iota^-_j$ and $\lambda^+_j \leftrightarrow \lambda^-_j$, and preserves $F_j$ and $A_j$.

Define the two $4$-tetrahedron subcomplexes (joins of an edge with a $4$-cycle):
$$Z^+_j = \{p^-_j, q^-_j\} * C_4(p^+_j, s_j, q^+_j, t_j) = \bigcup_{\substack{x \in \{p^+_j, q^+_j\} \\ z \in \{s_j, t_j\}}} 2^{\{p^-_j, q^-_j, x, z\}},$$
$$Z^-_j = \{p^+_j, q^+_j\} * C_4(p^-_j, s_j, q^-_j, t_j) = \bigcup_{\substack{y \in \{p^-_j, q^-_j\} \\ z \in \{s_j, t_j\}}} 2^{\{p^+_j, q^+_j, y, z\}}.$$
(Note that $\pi_j(Z^+_j) = Z^-_j$.)

**Lemma 5 (Completeness and Tidy-Up of $V_j$).** *Starting from $V_j$:*
1. *(TRUE activation): Collapsing the three free triangles $\lambda^+_j = \{p^+_j, q^+_j, s_j\}$, then $\{p^+_j, q^+_j, p^-_j\}$, then $\{p^+_j, q^+_j, q^-_j\}$ is a valid $3$-collapsing $V_j \searrow R^+_j$ using only triangles in $F_j$, where the maximal faces of $R^+_j$ are the $4$ tetrahedra of $Z^+_j$ together with the maximal triangle $\iota^+_j = \{p^+_j, q^+_j, t_j\}$.*
2. *(TRUE tidy-up): From $R^+_j \setminus \{\iota^+_j\}$ (after $\iota^+_j$ is deleted by collapsing $O^+_j$), collapsing the four attaching triangles $\{p^-_j, p^+_j, s_j\}$, $\{p^-_j, q^+_j, s_j\}$, $\{p^-_j, p^+_j, t_j\}$, $\{p^-_j, q^+_j, t_j\} \in A_j$ is a valid $3$-collapsing $R^+_j \setminus \{\iota^+_j\} \searrow U^+_j$ in which every face of $U^+_j$ has dimension $\le 2$ and $\iota^-_j = \{p^-_j, q^-_j, t_j\}$ is a maximal triangle of $U^+_j$. In particular, $U^+_j \setminus \{\iota^-_j\} \searrow \emptyset$.*
3. *(FALSE activation and tidy-up): Symmetrically, via $\pi_j$, collapsing $\lambda^-_j$, $\{p^-_j, q^-_j, p^+_j\}$, $\{p^-_j, q^-_j, q^+_j\} \in F_j$ yields $V_j \searrow R^-_j$ with maximal faces the $4$ tetrahedra of $Z^-_j$ and $\iota^-_j$; and from $R^-_j \setminus \{\iota^-_j\}$, collapsing $\{p^+_j, p^-_j, s_j\}$, $\{p^+_j, q^-_j, s_j\}$, $\{p^+_j, p^-_j, t_j\}$, $\{p^+_j, q^-_j, t_j\} \in A_j$ yields a $2$-dimensional complex $U^-_j$ in which $\iota^+_j$ is maximal and $U^-_j \setminus \{\iota^+_j\} \searrow \emptyset$.*

*Proof.* We trace (1) and (2) directly (and (3) follows immediately from $\pi_j$):
1. Starting from maximal faces $\{\Delta^{\mathrm{start}}_j, \Delta^{\mathrm{out}}_j\}$:
   - $\lambda^+_j = \{p^+_j, q^+_j, s_j\}$ lies solely in $\Delta^{\mathrm{start}}_j$. Collapsing it removes $\Delta^{\mathrm{start}}_j$ and leaves maximal faces $\{p^-_j, q^-_j, p^+_j, s_j\}$, $\{p^-_j, q^-_j, q^+_j, s_j\}$, and $\Delta^{\mathrm{out}}_j$.
   - Next, $\{p^+_j, q^+_j, p^-_j\}$ lies solely in $\Delta^{\mathrm{out}}_j$ (neither $s_j$-tetrahedron contains both $p^+_j$ and $q^+_j$). Collapsing it splits $\Delta^{\mathrm{out}}_j$ into $\{p^-_j, q^-_j, p^+_j, t_j\}$, $\{p^-_j, q^-_j, q^+_j, t_j\}$, and $\{p^+_j, q^+_j, q^-_j, t_j\}$.
   - Next, $\{p^+_j, q^+_j, q^-_j\}$ lies solely in $\{p^+_j, q^+_j, q^-_j, t_j\}$. Collapsing this tetrahedron deletes it and leaves its other three boundary triangles $\{p^+_j, q^+_j, t_j\} = \iota^+_j$, $\{p^+_j, q^-_j, t_j\} \subset \{p^-_j, q^-_j, p^+_j, t_j\}$, and $\{q^+_j, q^-_j, t_j\} \subset \{p^-_j, q^-_j, q^+_j, t_j\}$.
   The resulting maximal faces are precisely the $4$ tetrahedra of $Z^+_j$ together with $\iota^+_j$.
2. Deleting $\iota^+_j$ leaves the $4$ maximal tetrahedra $\{p^-_j, q^-_j, p^+_j, s_j\}$, $\{p^-_j, q^-_j, q^+_j, s_j\}$, $\{p^-_j, q^-_j, p^+_j, t_j\}$, $\{p^-_j, q^-_j, q^+_j, t_j\}$ (plus the maximal edge $\{p^+_j, q^+_j\}$). The $4$ attaching triangles $\{p^-_j, p^+_j, s_j\}$, $\{p^-_j, q^+_j, s_j\}$, $\{p^-_j, p^+_j, t_j\}$, $\{p^-_j, q^+_j, t_j\}$ lie **respectively in a unique one** of these $4$ tetrahedra, and none is a subset of $\iota^-_j = \{p^-_j, q^-_j, t_j\}$ (each contains $p^+_j$ or $q^+_j$). Collapsing all $4$ deletes all $4$ tetrahedra without deleting $\iota^-_j$. Every remaining face has dimension $\le 2$, so $\iota^-_j$ is maximal in $U^+_j$, and after deleting $\iota^-_j$, every remaining face has dimension $\le 2$ and collapses directly to $\emptyset$. $\square$

---

## 5. Complete Reduction from `3-SAT` to `3-COLLAPSIBILITY`

### 5.1 Input Normalization and Construction of $\mathcal{F}(\Phi)$

We reduce from `3-SAT`, assuming without loss of generality that $\Phi = C^1 \wedge \cdots \wedge C^n$ on variables $x_1, \dots, x_m$ has $n \ge 2$ clauses and each clause $C^i$ contains $3$ literals over $3$ **distinct** variables. (Any general $3$-CNF formula reduces to this form in polynomial time: discard tautological clauses containing $x \lor \neg x$; eliminate repeated literals and pad shorter clauses with fresh variables, replacing $a \lor b$ by $(a \lor b \lor z) \wedge (a \lor b \lor \neg z)$ and $a$ by four $3$-clauses on $a, z_1, z_2$; and if $n \le 1$ after normalization, $\Phi$ is trivially satisfiable and we output $\emptyset$, which is $3$-collapsible.)

Construct $\mathcal{F} = \mathcal{F}(\Phi)$ from pairwise vertex-disjoint simplicial gadgets and glued copies of the $d = 3$ connecting gadget $C(\rho; \zeta_1, \dots, \zeta_t)$ of Section 3:

1. **Variable gadgets $V_j$ ($1 \le j \le m$):** Fresh copy of the $6$-vertex variable switch $V_j = 2^{\Delta^{\mathrm{start}}_j} \cup 2^{\Delta^{\mathrm{out}}_j}$ from Section 4, with initial triangles $\iota^+_j, \iota^-_j$, free triangles $F_j$, and $8$ attaching triangles $A_j$.
2. **Clause gadgets $G^i$ ($1 \le i \le n$):** For each clause $C^i$ over distinct variables $x_{j_1}, x_{j_2}, x_{j_3}$, take a fresh $3$-simplex $G^i = 2^{\{p^i_1, p^i_2, p^i_3, q^i\}}$ with initial triangle $\iota^i = \{p^i_1, p^i_2, p^i_3\}$ and $3$ liberation triangles $\lambda^i_{j_1} = \{p^i_2, p^i_3, q^i\}$, $\lambda^i_{j_2} = \{p^i_1, p^i_3, q^i\}$, $\lambda^i_{j_3} = \{p^i_1, p^i_2, q^i\}$.
3. **Merge gadgets $M_i$ ($2 \le i \le n$):** Fresh $4$-simplex $M_i = 2^{\{p^i_1, p^i_2, p^i_3, q^i, r^i\}}$ (on vertices distinct from $G^i$), with initial triangle $\iota^i_{\mathrm{merge}} = \{p^i_1, p^i_2, p^i_3\}$, two liberation triangles $\lambda^i_{\mathrm{merge}, 1} = \{p^i_2, p^i_3, q^i\}$ and $\lambda^i_{\mathrm{merge}, 2} = \{p^i_2, p^i_3, r^i\}$, and $7$ attaching triangles $A(M_i)$ (all remaining triangles of $M_i$).
4. **Occurrence connections $O^+_j, O^-_j$ ($1 \le j \le m$):** If $x_j$ appears positively in clauses $C^{i_1}, \dots, C^{i_k}$ ($k \ge 0$), attach
   $$O^+_j = C_{\mathrm{glued}}\bigl(\iota^+_j;\, \lambda^{i_1}_j, \dots, \lambda^{i_k}_j\bigr),$$
   and similarly if $x_j$ appears negatively in clauses $C^{i'_1}, \dots, C^{i'_{k'}}$ ($k' \ge 0$), attach
   $$O^-_j = C_{\mathrm{glued}}\bigl(\iota^-_j;\, \lambda^{i'_1}_j, \dots, \lambda^{i'_{k'}}_j\bigr).$$
   (Proposition 2 handles $k = 0$ or $k' = 0$ via $C(\rho)$.)
5. **Merge connections $I^i_1, I^i_2$:** Attach
   $$I^1_1 = I^1_2 = C_{\mathrm{glued}}\bigl(\iota^1;\, \lambda^2_{\mathrm{merge}, 2}\bigr), \qquad I^i_1 = C_{\mathrm{glued}}\bigl(\iota^i;\, \lambda^i_{\mathrm{merge}, 1}\bigr) \ (2 \le i \le n),$$
   $$I^i_2 = C_{\mathrm{glued}}\bigl(\iota^i_{\mathrm{merge}};\, \lambda^{i+1}_{\mathrm{merge}, 2}\bigr) \ (2 \le i \le n - 1).$$
6. **Tidy connection $T$:** Let $\alpha_1, \dots, \alpha_t$ enumerate all attaching triangles of all variable and merge gadgets:
   $$\{\alpha_1, \dots, \alpha_t\} = \bigcup_{j=1}^m A_j \cup \bigcup_{i=2}^n A(M_i), \qquad t = 8m + 7(n - 1).$$
   Attach $T = C_{\mathrm{glued}}\bigl(\iota^n_{\mathrm{merge}};\, \alpha_1, \dots, \alpha_t\bigr)$.

Set
$$\mathcal{F}(\Phi) = \bigcup_{j=1}^m V_j \cup \bigcup_{i=1}^n G^i \cup \bigcup_{i=2}^n M_i \cup \bigcup_{j=1}^m (O^+_j \cup O^-_j) \cup \bigcup_{i=1}^n I^i_1 \cup \bigcup_{i=2}^{n-1} I^i_2 \cup T.$$

**Size and polynomial-time constructibility.** Every connection uses fresh internal vertices outside the simplicial gadgets. There are $2m + n + (n - 2) + 1 = 2m + 2n - 1$ connections, and the sum of their parameter counts $t$ is $3n + n + (n - 2) + 8m + 7(n - 1) = 8m + 12n - 9$. By Proposition 2(4), the total number of maximal faces of $\mathcal{F}(\Phi)$ is at most
$$2m + n + (n - 1) + 103(2m + 2n - 1) + 36(8m + 12n - 9) = 496m + 640n - 428 = O(m + n),$$
(with equality when every literal appears at least once so every connection has $t \ge 1$; note for $t = 0$, $103 + 36 \cdot 0 = 103$ matches identically). Since $\dim \mathcal{F}(\Phi) = 4$, each maximal face has at most $2^5 = 32$ faces, so $|\mathcal{F}(\Phi)| = O(m + n)$, constructible in linear (hence polynomial) time.

**Key structural properties of the gluing.** By Lemma 4(1), every connection $N = C_{\mathrm{glued}}(\sigma; \gamma_1, \dots, \gamma_r)$ intersects the union of all other gadgets and connections strictly inside $2^\sigma \cup \bigcup_{a=1}^r 2^{\gamma_a}$. In particular:
- For each $j$, $\{s_j, t_j\}$ is **not** an edge of $\mathcal{F}(\Phi)$ (it is not in $V_j$, no single attaching triangle in $A_j$ contains both $s_j$ and $t_j$, and Lemma 4(1) ensures $T$ and $O^\pm_j$ add no edge between $s_j$ and $t_j$).
- For each $j$, the $4$-simplex $\Delta^{\mathrm{start}}_j$ lies in no simplex of $\mathcal{F}(\Phi) \setminus V_j$.
- Each pair $(O^+_j, O^-_j)$ shares only the single vertex $t_j \in \iota^+_j \cap \iota^-_j$ (since each clause has $3$ distinct variables).

---

### 5.2 Completeness: $\Phi$ Satisfiable $\implies \mathcal{F}(\Phi)$ Is $3$-Collapsible

Suppose $\Phi$ has a satisfying assignment $\nu : \{x_1, \dots, x_m\} \to \{\mathrm{TRUE}, \mathrm{FALSE}\}$. We execute a $6$-phase $3$-collapsing of $\mathcal{F}(\Phi)$ to $\emptyset$, invoking Lemma 2 and Lemma 4(2) at every step:

1. **Variable assignment phase:** For each $j = 1, \dots, m$:
   - If $\nu(x_j) = \mathrm{TRUE}$: none of $\lambda^+_j, \{p^+_j, q^+_j, p^-_j\}, \{p^+_j, q^+_j, q^-_j\} \in F_j$ belongs to any connection (Lemma 4(1)), so by Lemma 2 and Lemma 5(1) we collapse $V_j \searrow R^+_j$ inside the full complex. Now $\iota^+_j$ is maximal in $R^+_j$ and lies in neither $T$ nor $O^-_j$ (by Lemma 4(1), $\iota^+_j \notin A_j$ and $O^-_j \cap V_j = 2^{\iota^-_j}$ contains only $t_j \subsetneq \iota^+_j$). By Lemma 4(2), collapse $O^+_j$, deleting $\iota^+_j$ and leaving $2^{\iota^+_j} \setminus \{\iota^+_j\}$ (preserving $t_j$) and $2^{\lambda^{i_r}_j}$ at each clause $C^{i_r}$ containing $+x_j$.
   - If $\nu(x_j) = \mathrm{FALSE}$: symmetrically by Lemma 5(3) and Lemma 4(2), collapse $V_j \searrow R^-_j$ and collapse $O^-_j$, deleting $\iota^-_j$ and unlocking each $\lambda^{i'_r}_j$ where $\neg x_j$ occurs.
2. **Clause evaluation phase:** Since $\nu$ satisfies every clause $C^i$ ($1 \le i \le n$), at least one liberation triangle $\lambda^i_{j_r}$ of $G^i$ has had its attached occurrence connection collapsed in Phase 1 (so $\lambda^i_{j_r}$ now lies solely in $G^i$). Collapse $\lambda^i_{j_r}$ in $G^i$: this deletes $G^i$ and $\lambda^i_{j_r}$, leaving $\iota^i$ maximal (while keeping the other two liberation triangles intact for still-attached unused $O^\pm$ connections). Collapse $I^i_1$ via Lemma 4(2), deleting $\iota^i$ and leaving $2^{\lambda^i_{\mathrm{merge}, 1}}$ (or $2^{\lambda^2_{\mathrm{merge}, 2}}$ for $i = 1$).
3. **Merge chain and tidy activation phase:** Inductively for $i = 2, \dots, n$, both $I^i_1$ and $I^{i-1}_2$ are collapsed, so both $\lambda^i_{\mathrm{merge}, 1} = \{p^i_2, p^i_3, q^i\}$ and $\lambda^i_{\mathrm{merge}, 2} = \{p^i_2, p^i_3, r^i\}$ lie solely inside $M_i = 2^{\{p^i_1, p^i_2, p^i_3, q^i, r^i\}}$. Collapsing $\lambda^i_{\mathrm{merge}, 1}$ replaces $M_i$ with $\{p^i_1, p^i_2, p^i_3, r^i\}$, $\{p^i_1, p^i_2, q^i, r^i\}$, $\{p^i_1, p^i_3, q^i, r^i\}$; then collapsing $\lambda^i_{\mathrm{merge}, 2}$ (uniquely in $\{p^i_1, p^i_2, p^i_3, r^i\}$) isolates $\iota^i_{\mathrm{merge}} = \{p^i_1, p^i_2, p^i_3\}$ as a maximal triangle (leaving the two tetrahedra $\{p^i_1, p^i_2, q^i, r^i\}$ and $\{p^i_1, p^i_3, q^i, r^i\}$). By Lemma 4(2), collapse $I^i_2$ for $2 \le i \le n - 1$, and at $i = n$ collapse $T$, deleting $\iota^n_{\mathrm{merge}}$ and unlocking every attaching triangle $\alpha_1, \dots, \alpha_t$.
4. **Variable tidy-up and unused occurrence connections:** All $8$ attaching triangles of every $V_j$ are now unlocked. For each $j = 1, \dots, m$:
   - If $\nu(x_j) = \mathrm{TRUE}$: $V_j$ is in state $R^+_j \setminus \{\iota^+_j\}$. By Lemma 5(2) and Lemma 2, collapsing $\{p^-_j, p^+_j, s_j\}$, $\{p^-_j, q^+_j, s_j\}$, $\{p^-_j, p^+_j, t_j\}$, $\{p^-_j, q^+_j, t_j\}$ reduces $V_j$ to $U^+_j$ in which $\iota^-_j$ is maximal. Since all liberation triangles of clause gadgets attached to $O^-_j$ remain intact (Phase 2 collapsed only liberation triangles of satisfied literals, and each clause contains distinct variables), Lemma 4(2) collapses $O^-_j$, deleting $\iota^-_j$.
   - If $\nu(x_j) = \mathrm{FALSE}$: symmetrically by Lemma 5(3) and Lemma 4(2), collapse the $4$ attaching triangles to expose $\iota^+_j$ and collapse $O^+_j$.
5. **Merge gadget tidy-up:** For each $i = 2, \dots, n$, the remaining maximal faces of dimension $\ge 3$ in $M_i$ are $\{p^i_1, p^i_2, q^i, r^i\}$ and $\{p^i_1, p^i_3, q^i, r^i\}$. Their attaching triangles $\{p^i_1, p^i_2, q^i\}$ and $\{p^i_1, p^i_3, q^i\}$ are now unlocked and each lies in a unique tetrahedron; collapsing both deletes all remaining $3$-simplices of $M_i$.
6. **Final cleanup:** Every connection and every $3$- and $4$-simplex has been deleted. Every remaining maximal face has dimension $\le 2$, so removing remaining faces in non-increasing dimension order $3$-collapses the complex to $\emptyset$. $\square$

---

### 5.3 Soundness: $\mathcal{F}(\Phi)$ Is $3$-Collapsible $\implies \Phi$ Satisfiable

Suppose $\mathcal{F}(\Phi)$ is $3$-collapsible. By Lemma 1, there exists a $3$-collapsing
$$\mathcal{F}(\Phi) = \mathcal{F}_1 \to \mathcal{F}_2 \to \cdots \to \mathcal{F}_N = \emptyset, \qquad \mathcal{F}_{k+1} = \mathcal{F}_k \setminus [\sigma_k, \tau_k],$$
in which all collapses of $2$-faces occur before all removals of faces of dimension $\le 1$. Say a connection $N$ is **activated** in $\mathcal{F}_k$ if $N \not\subseteq \mathcal{F}_k$.

Let $\ell$ be the **largest** index such that $T$ is **not** activated in $\mathcal{F}_\ell$ (so $T \subseteq \mathcal{F}_\ell$ and $T \not\subseteq \mathcal{F}_{\ell+1}$). Because $T \subseteq \mathcal{F}_\ell$ contains $3$-faces, every $\sigma_k$ for $1 \le k \le \ell$ is a triangle ($\dim(\sigma_k) = 2$).

By Lemma 4(3), if a connection $N = C_{\mathrm{glued}}(\sigma; \gamma_1, \dots, \gamma_r)$ is first activated at step $k$ ($N \subseteq \mathcal{F}_k$, $N \not\subseteq \mathcal{F}_{k+1}$), then necessarily $\sigma_k = \sigma$, and no face of any simplicial gadget strictly containing $\sigma$ lies in $\mathcal{F}_k$. Moreover, if any triangle $\gamma_a$ attached to $N$ is collapsed at step $k'$, then $N$ must already be activated in $\mathcal{F}_{k'}$.

**Lemma 6 (Mutual exclusion at $V_j$; $d = 3$ replacement for Tancer Lemma 4.2(i)).** *For every $j \in \{1, \dots, m\}$, at most one of $O^+_j, O^-_j$ is activated in $\mathcal{F}_\ell$.*

*Proof.* Assume for contradiction that both $O^+_j$ and $O^-_j$ are activated in $\mathcal{F}_\ell$. Let $k_0 < \ell$ be the **smallest** index such that $\sigma_{k_0} \in V_j$ (which exists since activating $O^+_j$ collapses $\iota^+_j \in V_j$).
- Before step $k_0$, no triangle of $V_j$ has been collapsed, so $V_j, O^+_j, O^-_j, T \subseteq \mathcal{F}_{k_0}$.
- Every attaching triangle $\alpha \in A_j$ lies in $\ge 2$ maximal $3$-faces of $T \subseteq \mathcal{F}_{k_0}$ (Lemma 4(3)); every triangle of $Q_j$ lies in both $\Delta^{\mathrm{start}}_j$ and $\Delta^{\mathrm{out}}_j$ in $V_j \subseteq \mathcal{F}_{k_0}$; $\iota^+_j$ lies in $\Delta^{\mathrm{out}}_j$ and in a $3$-simplex of $O^+_j \subseteq \mathcal{F}_{k_0}$ (containing a vertex outside $V_j$); symmetrically $\iota^-_j$ is not $3$-collapsible.
- Hence $\sigma_{k_0} \in \{\lambda^+_j, \lambda^-_j\}$. By the symmetry $\pi_j$ of $V_j$, assume without loss of generality that $\sigma_{k_0} = \lambda^+_j = \{p^+_j, q^+_j, s_j\}$.
- Collapsing $\lambda^+_j$ deletes $[\lambda^+_j, \Delta^{\mathrm{start}}_j]$. In $\mathcal{F}_{k_0+1}$: (1) $\Delta^{\mathrm{start}}_j \notin \mathcal{F}_{k_0+1}$; (2) $Z^+_j \subseteq \mathcal{F}_{k_0+1}$ (each of the $4$ tetrahedra $\{p^-_j, q^-_j, x, z\}$ for $x \in \{p^+_j, q^+_j\}, z \in \{s_j, t_j\}$ omits at least one vertex of $\lambda^+_j$); and (3) $O^-_j \subseteq \mathcal{F}_{k_0+1}$ (as $\lambda^+_j \notin O^-_j$).
- Let $m^*$ be the smallest index in $\{k_0 + 1, \dots, \ell\}$ such that either $Z^+_j \not\subseteq \mathcal{F}_{m^*}$ or $O^-_j \not\subseteq \mathcal{F}_{m^*}$ ($m^* \ge k_0 + 2$ exists because $O^-_j$ is activated in $\mathcal{F}_\ell$). Consider step $m^* - 1 \to m^*$, collapsing the triangle $\sigma = \sigma_{m^*-1}$ in $\mathcal{F}_{m^*-1}$. We have $Z^+_j, O^-_j, T \subseteq \mathcal{F}_{m^*-1}$ and $\Delta^{\mathrm{start}}_j \notin \mathcal{F}_{m^*-1}$.
- If $O^-_j \not\subseteq \mathcal{F}_{m^*}$, Lemma 4(3) forces $\sigma = \iota^-_j \in Z^+_j$; if $Z^+_j \not\subseteq \mathcal{F}_{m^*}$, downward closure forces $\sigma \in Z^+_j$. Thus $\sigma$ is one of the $12$ triangles of $Z^+_j$:
  1. *The $8$ boundary triangles of $Z^+_j$:* precisely $A_j$, each lying in $\ge 2$ maximal $3$-faces of $T \subseteq \mathcal{F}_{m^*-1}$ — impossible.
  2. *$\sigma = \lambda^-_j = \{p^-_j, q^-_j, s_j\}$:* lies in both $\{p^-_j, q^-_j, p^+_j, s_j\}$ and $\{p^-_j, q^-_j, q^+_j, s_j\}$ of $Z^+_j \subseteq \mathcal{F}_{m^*-1}$. Any face containing both would contain their union $\Delta^{\mathrm{start}}_j \notin \mathcal{F}_{m^*-1}$ — impossible.
  3. *$\sigma = \{p^-_j, q^-_j, p^+_j\}$ (symmetrically $\{p^-_j, q^-_j, q^+_j\}$):* lies in both $\{p^-_j, q^-_j, p^+_j, s_j\}$ and $\{p^-_j, q^-_j, p^+_j, t_j\}$ of $Z^+_j \subseteq \mathcal{F}_{m^*-1}$. Any face containing both would contain the non-edge $\{s_j, t_j\} \notin \mathcal{F}(\Phi)$ — impossible.
  4. *$\sigma = \iota^-_j = \{p^-_j, q^-_j, t_j\}$:* lies in $\{p^-_j, q^-_j, p^+_j, t_j\} \in Z^+_j \subseteq \mathcal{F}_{m^*-1}$ and in a $3$-face $\tau^- \in O^-_j \subseteq \mathcal{F}_{m^*-1}$ containing an interior vertex $w \in V(O^-_j) \setminus V(V_j)$ (Lemma 4(1)). No face of $\mathcal{F}(\Phi)$ contains both $p^+_j$ and $w$ — impossible.

All $12$ triangles of $Z^+_j$ yield a contradiction. Hence at most one of $O^+_j, O^-_j$ is activated in $\mathcal{F}_\ell$. $\square$

**Lemma 7 (Propagation through $M_n$, $M_i$, and $G^i$ at $d = 3$).** *In $\mathcal{F}_\ell$:*
1. *Both $I^n_1$ and $I^{n-1}_2$ are activated in $\mathcal{F}_\ell$.*
2. *For every $2 \le i \le n - 1$, if $I^i_2$ is activated in $\mathcal{F}_\ell$, then both $I^i_1$ and $I^{i-1}_2$ are activated in $\mathcal{F}_\ell$.*
3. *For every $1 \le i \le n$, if $I^i_1$ is activated in $\mathcal{F}_\ell$, then at least one of the three occurrence connections attached to the liberation triangles of $G^i$ is activated in $\mathcal{F}_\ell$.*

*Proof.*
1. At step $\ell$, $T$ is first activated, so by Lemma 4(3), $\sigma_\ell = \iota^n_{\mathrm{merge}}$ and neither $\eta_1 = \{p^n_1, p^n_2, p^n_3, q^n\}$ nor $\eta_2 = \{p^n_1, p^n_2, p^n_3, r^n\}$ belongs to $\mathcal{F}_\ell$. Deleting $\eta_1$ at some step $k_1 < \ell$ collapses a triangle $\sigma_{k_1} \subset \eta_1$: it cannot be $\iota^n_{\mathrm{merge}} \in \mathcal{F}_\ell$, nor $\{p^n_1, p^n_2, q^n\}$ or $\{p^n_1, p^n_3, q^n\}$ (both in $A(M_n)$, locked in $T \subseteq \mathcal{F}_{k_1}$). Hence $\sigma_{k_1} = \lambda^n_{\mathrm{merge}, 1}$, requiring $I^n_1$ to be activated in $\mathcal{F}_{k_1}$, hence in $\mathcal{F}_\ell$. Symmetrically, deleting $\eta_2$ requires $I^{n-1}_2$ to be activated in $\mathcal{F}_\ell$.
2. Identical to (1), replacing $T$ and $M_n$ by $I^i_2$ and $M_i$.
3. At the first step $k < \ell$ where $I^i_1$ is activated, Lemma 4(3) gives $\sigma_k = \iota^i$ and $G^i \notin \mathcal{F}_k$. Deleting $G^i$ at some step $k' < k$ collapses a triangle $\sigma_{k'} \subset G^i$ with $\sigma_{k'} \ne \iota^i$, so $\sigma_{k'} = \lambda^i_{j_r}$ for some $r \in \{1, 2, 3\}$. By Lemma 4(3), the attached occurrence connection is already activated in $\mathcal{F}_{k'}$, hence in $\mathcal{F}_\ell$. $\square$

*Completion of the proof of Theorem 1.* By Lemma 7(1) and downward induction via Lemma 7(2) (with $I^1_1 = I^1_2$), every $I^i_1$ ($1 \le i \le n$) is activated in $\mathcal{F}_\ell$. By Lemma 7(3), every clause gadget $G^i$ has at least one attached occurrence connection ($O^+_j$ for $+x_j \in C^i$ or $O^-_j$ for $\neg x_j \in C^i$) activated in $\mathcal{F}_\ell$. By Lemma 6, for each $j$, at most one of $O^+_j, O^-_j$ is activated in $\mathcal{F}_\ell$. Setting $\nu(x_j) = \mathrm{TRUE}$ iff $O^+_j$ is activated in $\mathcal{F}_\ell$ yields a satisfying assignment for $\Phi$. Together with Proposition 1 and Sections 5.1–5.2, `3-COLLAPSIBILITY` is $\mathrm{NP}$-complete. $\square$

---

## Scope and Non-Claims

- This proof is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves the complexity of **Wegner's `3-COLLAPSIBILITY`** (the sole open gap $d = 3$ between Tancer 2010 Theorem 1.1(i) for $d \le 2$ and Theorem 1.1(ii) for $d \ge 4$). It does **not** address the distinct question on p. 4 of whether $d$-representability belongs to $\mathrm{NP}$, nor Whitehead collapsibility (where $3$-dimensional collapsibility was proved $\mathrm{NP}$-complete separately in Tancer 2016, `arXiv:1211.6254`).
- The exact pure-integer verifier [verify.py](verify.py) (imports `ast`, `sys` only; `+`, `-`, `*` arithmetic) checks the Tancer §3.3 defect and repaired $C(\rho; \zeta_1, \dots, \zeta_t)$ for $t \in \{0, 1, 2, 3, 5\}$, exhaustive BFS over all $36$ faces of dim $\le 2$ of the $6$-vertex switch $V_j$ (confirming the $Z^\pm_j$ invariant on all $12$ post-choice states and mutual exclusion), exhaustive $G^i$/$M_i$ checks, two full end-to-end satisfiable `3-SAT` collapses to $\emptyset$, and deadlock on all $8/8$ truth branches of an $8$-clause unsatisfiable `3-CNF` formula ($6,180$ maximal faces); it is not a machine-checked Lean 4 formalization of Theorem 1.
