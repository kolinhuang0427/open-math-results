# `OCT-R` (and `IBS-R`, `IF-R`) Is Fixed-Parameter Tractable Parameterized by $\ell$ on Planar and All Minor-Free Graphs

**Target:** `targets/mouawad-1405.2447-octr-planar`
**Source:** Mouawad–Nishimura–Raman–Wrochna, *Reconfiguration over tree decompositions*, `arXiv:1405.2447v2` / *IPEC 2014* / *Algorithmica 2017*, §6 (`twrecon15.tex` L792–798).
**Answer:** **YES — FPT** parameterized by reconfiguration length $\ell$ on planar graphs, and more generally on every graph class excluding a fixed minor $K_h$ (in time $f(\ell, h) \cdot |V(G)|^c$, where $f$ is computable and $c$ is an absolute constant).
**External dependency:** Uses **Theorem `thm:main-mc`** of Mählmann, Ossona de Mendez, Schirrmacher, Siebertz, Stamoulis, Thilikos, and Vigny, *A Logic for Minor-Free Graph Classes: Model Checking, Dependence, and Combinatorial Reconfiguration* (`arXiv:2610.05263v1`, Oct 2026, `main.tex` L3220–3234). *(Scope note: this settles `OCT-R` parameterized by $\ell$ — the exact parameterization of `arXiv:1405.2447v2` L256–257 — and hence also by $k+\ell$, for arbitrary $k$; the separate question with parameter $k$ alone and unbounded $\ell$ is outside scope.)*

---

## 1. Key Observation: Precomputing a 2-Coloring Bypasses `even-scon`

In `arXiv:2610.05263v1` (L4015–4040), the authors note that expressing bipartiteness or deletion-aware even-length paths (`even-scon(x, y; \bar z)`) in $\mathsf{FOscon}$ is open in general. However, in `OCT-R`, the input already supplies an odd cycle transversal $S_s \subseteq V(G)$, so the residual graph $G - S_s$ is **already bipartite**. A proper 2-coloring $B$ of $G - S_s$ can be computed in $O(|V| + |E|)$ time and stored as a unary predicate (preserving the Gaifman graph $G$ and its Hadwiger number $h(G)$). Because deleting vertices $U$ from a bipartite graph preserves $B$ as a proper 2-coloring of every surviving connected component, parity-aware connectivity in $G - (S_s \cup U)$ reduces directly to ordinary $\mathsf{scon}(x_1, x_2; U)$ plus $B(x_1) \leftrightarrow B(x_2)$!

---

## 2. Exact Theorem

**Theorem.** There exist a computable function $f$ and an absolute constant $c$ such that, given a simple undirected graph $G$, integers $k, \ell \ge 0$, and sets $S_s, S_t \subseteq V(G)$, one can decide $\mathrm{OCT-R}(G, S_s, S_t, k, \ell)$ (both the at-most-$\ell$ and exact-length-$\ell$ simple-path and walk versions in the TAR model, and analogously in TJ and TS) in time
$$f(\ell, h(G)) \cdot |V(G)|^c,$$
where $h(G)$ is the Hadwiger number of $G$. In particular, for planar graphs ($h(G) \le 4$), $\mathrm{OCT-R}$ is solvable in time $f(\ell, 4) \cdot |V(G)|^c$, hence is fixed-parameter tractable parameterized by $\ell$.

The same time bound holds for $\mathrm{IBS-R}(G, S_s, S_t, k, \ell)$ and $\mathrm{IF-R}(G, S_s, S_t, k, \ell)$ parameterized by $\ell$ alone (for arbitrary $k$), immediately by Proposition 1 (`prop-dual`) of `arXiv:1405.2447v2` (L284–302). *(Together with Corollary L3670 of `arXiv:2610.05263v1` for $\mathrm{FVS-R}$ and `VC-R`/`IS-R` from `arXiv:1405.2447v2`, all six problems of `arXiv:1405.2447v2` are FPT parameterized by $\ell$ on every proper minor-closed graph class.)*

---

## 3. Characterization Lemma

Let $G = (V, E)$ be a simple undirected graph, let $S_s \subseteq V$ be an odd cycle transversal of $G$, and let $B \subseteq V \setminus S_s$ be one color class of a fixed proper 2-coloring of $G - S_s$ (so for every $xy \in E(G - S_s)$, $x \in B \iff y \notin B$; and $v \notin B$ for all $v \in S_s$).

**Lemma 1.** Let $F \subseteq S_s$ and $U \subseteq V \setminus S_s$, and put $S' := (S_s \setminus F) \cup U$. Then $G - S'$ is bipartite if and only if there exists a subset $C \subseteq F$ such that:
1. *(Properness inside $F$):* for all $v, w \in F$, if $vw \in E(G)$ then $(v \in C) \neq (w \in C)$.
2. *(Consistency across $G - (S_s \cup U)$):* for all $v, w \in F$ (not necessarily distinct) and all $x_1, x_2 \in V \setminus (S_s \cup U)$ (not necessarily distinct), if $vx_1 \in E(G)$, $wx_2 \in E(G)$, and $x_1, x_2$ belong to the same connected component of $G - (S_s \cup U)$, then
   $$\mathbf{1}[v \in C] \oplus \mathbf{1}[x_1 \in B] = \mathbf{1}[w \in C] \oplus \mathbf{1}[x_2 \in B].$$

*Proof.* Note that $V(G - S') = F \sqcup (V \setminus (S_s \cup U))$ (since $F \subseteq S_s$ and $U \subseteq V \setminus S_s$ are disjoint).

($\Rightarrow$) Suppose $G - S'$ admits a proper 2-coloring $\psi : V(G - S') \to \{0, 1\}$. Set $C := \{v \in F : \psi(v) = 1\}$. Condition (1) holds immediately because $\psi$ is proper on $G[F]$. For (2), let $v, w \in F$ and $x_1, x_2 \in V \setminus (S_s \cup U)$ satisfy $vx_1, wx_2 \in E(G)$ and lie in the same connected component of $G - (S_s \cup U)$. Take a path $P = (y_0, y_1, \dots, y_r)$ in $G - (S_s \cup U)$ with $y_0 = x_1$ and $y_r = x_2$ (allowing $r = 0$). Since both $\psi$ and $\mathbf{1}_B$ are proper 2-colorings of $G - (S_s \cup U)$, each edge $y_j y_{j+1}$ flips both $\psi$ and $\mathbf{1}_B$, so $\psi(y_j) \oplus \mathbf{1}[y_j \in B]$ is constant along $P$. Hence $\psi(x_1) \oplus \mathbf{1}[x_1 \in B] = \psi(x_2) \oplus \mathbf{1}[x_2 \in B]$. Because $vx_1, wx_2 \in E(G - S')$ and $\psi$ is proper, $\mathbf{1}[v \in C] = \psi(v) = 1 \oplus \psi(x_1)$ and $\mathbf{1}[w \in C] = \psi(w) = 1 \oplus \psi(x_2)$. Adding $1$ to both sides yields (2).

($\Leftarrow$) Suppose $C \subseteq F$ satisfies (1) and (2). Define $\psi : V(G - S') \to \{0, 1\}$ as follows:
- For $v \in F$, set $\psi(v) := \mathbf{1}[v \in C]$.
- For each connected component $K$ of $G - (S_s \cup U)$:
  - if $K$ has no neighbor in $F$, set $\psi(x) := \mathbf{1}[x \in B]$ for all $x \in K$;
  - otherwise, fix any edge $v_0 x_0 \in E(G)$ with $v_0 \in F$ and $x_0 \in K$, set $\sigma_K := 1 \oplus \mathbf{1}[v_0 \in C] \oplus \mathbf{1}[x_0 \in B]$, and set $\psi(x) := \mathbf{1}[x \in B] \oplus \sigma_K$ for all $x \in K$.

We verify every edge $ab \in E(G - S')$:
- If $a, b \in F$: $\psi(a) \neq \psi(b)$ by (1).
- If $a, b \in V \setminus (S_s \cup U)$: then $a$ and $b$ lie in the same component $K$ of $G - (S_s \cup U)$, so $\psi(a) \oplus \psi(b) = \mathbf{1}[a \in B] \oplus \mathbf{1}[b \in B] = 1$ since $B$ is a proper 2-coloring of $G - S_s$.
- If $a \in F$ and $b \in K$ for some component $K$ of $G - (S_s \cup U)$: then $K$ has neighbor $a \in F$, so $\sigma_K$ was defined via some edge $v_0 x_0$ with $v_0 \in F, x_0 \in K$. Since $b$ and $x_0$ lie in the same component $K$, condition (2) gives $\mathbf{1}[a \in C] \oplus \mathbf{1}[b \in B] = \mathbf{1}[v_0 \in C] \oplus \mathbf{1}[x_0 \in B] = 1 \oplus \sigma_K$. Therefore $\psi(a) \oplus \psi(b) = \mathbf{1}[a \in C] \oplus \mathbf{1}[b \in B] \oplus \sigma_K = 1$, so $\psi(a) \neq \psi(b)$.

Thus $\psi$ is a proper 2-coloring of $G - S'$. $\square$

*(Remark: when $F = \emptyset$, $G - S' = G - (S_s \cup U)$ is a subgraph of the bipartite graph $G - S_s$, and conditions (1)–(2) hold vacuously with $C = \emptyset$. When $G$ has a self-loop on $v \in F$, condition (1) with $v = w$ fails as required; we consider simple graphs as in `arXiv:1405.2447v2`.)*

---

## 4. Proof of the Theorem: $\mathsf{FOscon}$ Encoding and Model Checking

Recall `arXiv:2610.05263v1` (L678–691, L3220–3234): for a finite binary relational signature $\sigma$ containing a distinguished symmetric irreflexive binary relation $Z$, the logic $\mathsf{FOscon}[\sigma]$ extends first-order logic with atoms $\mathsf{scon}(x, y; \bar z)$, where $\mathbf{M} \models \mathsf{scon}(x, y; \bar z)$ iff $x$ and $y$ lie outside the set of vertices in $\bar z$ and belong to the same connected component of $\mathbf{M}\!\upharpoonright_Z - \bar z$ (allowing length-0 paths when $x = y \notin \bar z$). **Theorem `thm:main-mc`** decides $\mathbf{M} \models \varphi$ in time $f_0(|\varphi|, h(\mathrm{Gaif}(\mathbf{M}))) \cdot \|\mathbf{M}\|^c$ for a computable $f_0$ and absolute constant $c$.

### Step 1: Preprocessing and Structure $\mathbf{M}$
Given $(G, S_s, S_t, k, \ell)$:
0. If $V(G) = \emptyset$, handle directly: return YES iff $S_s = S_t = \emptyset$, $k \ge 0$, $\ell \ge 0$, and (for exact-length-$\ell$ simple paths or walks) $\ell = 0$ (since $R_{\min}(\emptyset, k)$ has a single vertex $\emptyset$ and no edges). Assume henceforth $V(G) \neq \emptyset$ so $\mathbf{M}$ has nonempty universe.
1. Verify in $O(|V| + |E|)$ time that $|S_s| \le k$, $|S_t| \le k$, and both $G - S_s$ and $G - S_t$ are bipartite; if not, reject.
2. Compute $a_0 := |S_s \setminus S_t|$ and $b_0 := |S_t \setminus S_s|$. If $a_0 + b_0 > \ell$, reject immediately (each TAR step modifies one vertex, so any path has length $\ge |S_s \triangle S_t| = a_0 + b_0$).
3. Compute $\Delta := \min(k - |S_s|, \ell) \in \{0, 1, \dots, \ell\}$. (Along any sequence of length $\le \ell$ starting at $S_s$, every set $S_i = (S_s \setminus F_i) \cup U_i$ satisfies $|U_i| \le \ell$, so $|S_i| \le k \iff |U_i| - |F_i| \le k - |S_s| \iff |U_i| - |F_i| \le \Delta$.)
4. By BFS 2-coloring in $O(|V| + |E|)$ time, compute one color class $B \subseteq V \setminus S_s$ of a proper 2-coloring of $G - S_s$.
5. Over the binary signature $\sigma = \{E, Z, P_S, P_T, B\}$ (where $E, Z$ are binary and $P_S, P_T, B$ are unary), construct the $\sigma$-structure $\mathbf{M}$ with universe $V(G)$:
   $$E(\mathbf{M}) := E(G), \quad Z(\mathbf{M}) := \{uv \in E(G) : u \notin S_s \land v \notin S_s\}, \quad P_S(\mathbf{M}) := S_s, \quad P_T(\mathbf{M}) := S_t, \quad B(\mathbf{M}) := B.$$
   Clearly $Z(\mathbf{M})$ is symmetric and irreflexive, $Z(\mathbf{M}) \subseteq E(\mathbf{M})$, and adding unary predicates leaves the Gaifman graph unchanged: $\mathrm{Gaif}(\mathbf{M}) = G$, so $h(\mathrm{Gaif}(\mathbf{M})) = h(G)$. Moreover, $\|\mathbf{M}\| = O(|V(G)| + |E(G)|) = O(|V(G)|^2)$.

### Step 2: Abstract Traces and $\mathsf{FOscon}[\sigma]$-Sentence
Define an **abstract TAR trace** for $(\ell, \Delta, a_0, b_0)$ to be a tuple $\tau = (m, a, b, (A_i, D_i)_{i=0}^m, (c_i)_{i=0}^m)$ such that:
- $0 \le m \le \ell$ (for exact-length $\ell$, restrict to $m = \ell$), $a_0 \le a$, $b_0 \le b$, and $a + b \le \ell$;
- $A_i \subseteq [a]$ and $D_i \subseteq [b]$ for every $0 \le i \le m$, with $A_0 = D_0 = \emptyset$, $A_m = [a_0]$, $D_m = [b_0]$, $\bigcup_{i=0}^m A_i = [a]$, and $\bigcup_{i=0}^m D_i = [b]$;
- for every $1 \le i \le m$, $|A_i \triangle A_{i-1}| + |D_i \triangle D_{i-1}| = 1$;
- *(simple-path condition)* for every $0 \le i < j \le m$, $(A_i, D_i) \neq (A_j, D_j)$ (since $f_1,\dots,f_a$ and $u_1,\dots,u_b$ are pairwise distinct, this enforces $S_i \neq S_j$ for all $i \neq j$, deciding exact-length-$\ell$ **simple paths**; omitting this condition decides exact-length-$\ell$ walks; for at-most-$\ell$, both coincide);
- for every $0 \le i \le m$, $|D_i| - |A_i| \le \Delta$;
- for every $0 \le i \le m$, $c_i : A_i \to \{0, 1\}$.

Let $\mathcal{T} = \mathcal{T}(\ell, \Delta, a_0, b_0)$ be the set of all such abstract traces. Clearly $\mathcal{T}$ is finite and computable solely from $(\ell, \Delta, a_0, b_0)$, with $|\mathcal{T}|$ and every parameter $(m, a, b)$ bounded by a computable function of $\ell$.

For each $\tau \in \mathcal{T}$, define the $\mathsf{FOscon}[\sigma]$-sentence:
$$\varphi_\tau := \exists f_1 \dots \exists f_a \;\exists u_1 \dots \exists u_b \;\left(\psi_{\mathrm{dom}}(\bar f, \bar u) \;\wedge\; \bigwedge_{i=0}^m \psi_{\mathrm{bip}}^{(A_i, D_i, c_i)}(\bar f, \bar u)\right),$$
where:
- $\psi_{\mathrm{dom}}(\bar f, \bar u)$ is the conjunction of:
  - $f_p \neq f_{p'}$ for $1 \le p < p' \le a$, and $u_q \neq u_{q'}$ for $1 \le q < q' \le b$;
  - $P_S(f_p)$ for all $1 \le p \le a$, and $\neg P_S(u_q)$ for all $1 \le q \le b$;
  - $\neg P_T(f_p)$ for all $1 \le p \le a_0$, and $P_T(u_q)$ for all $1 \le q \le b_0$.
- $\psi_{\mathrm{bip}}^{(A_i, D_i, c_i)}(\bar f, \bar u)$ is the conjunction of (taking empty conjunctions as $\top$):
  - $\neg E(f_p, f_{p'})$ for all $p, p' \in A_i$ with $c_i(p) = c_i(p')$;
  - for all $p, p' \in A_i$,
    $$\forall x_1 \forall x_2 \;\Big[\big(\neg P_S(x_1) \wedge \neg P_S(x_2) \wedge E(f_p, x_1) \wedge E(f_{p'}, x_2) \wedge \mathsf{scon}(x_1, x_2; \bar u_{D_i})\big) \longrightarrow \chi_{c_i(p), c_i(p')}(x_1, x_2)\Big],$$
    where $\bar u_{D_i}$ lists $(u_q)_{q \in D_i}$, $\chi_{\beta, \beta}(x_1, x_2) := (B(x_1) \leftrightarrow B(x_2))$, and $\chi_{\beta, 1-\beta}(x_1, x_2) := (B(x_1) \leftrightarrow \neg B(x_2))$.

Set $\Phi := \bigvee_{\tau \in \mathcal{T}} \varphi_\tau$ (taking the empty disjunction as $\bot$).

### Step 3: Correctness
We prove $\mathbf{M} \models \Phi \iff (G, S_s, S_t, k, \ell)$ is a YES-instance of $\mathrm{OCT-R}$.

Observe first that for any assignment of distinct vertices $f_1, \dots, f_a \in S_s$ and distinct vertices $u_1, \dots, u_b \in V \setminus S_s$, putting $F_i := \{f_p : p \in A_i\}$, $U_i := \{u_q : q \in D_i\}$, and $C_i := \{f_p : p \in A_i,\, c_i(p) = 1\}$:
- Since $Z(\mathbf{M}) = E(G - S_s)$, every vertex in $S_s$ is isolated in $\mathbf{M}\!\upharpoonright_Z$. Thus for any $x_1, x_2 \in V \setminus S_s$, $\mathbf{M} \models \mathsf{scon}(x_1, x_2; \bar u_{D_i})$ holds iff $x_1, x_2 \in V \setminus (S_s \cup U_i)$ and $x_1, x_2$ belong to the same connected component of $G - (S_s \cup U_i)$.
- Note that $\chi_{c_i(p), c_i(p')}(x_1, x_2)$ is logically equivalent to $\mathbf{1}[f_p \in C_i] \oplus \mathbf{1}[x_1 \in B] = \mathbf{1}[f_{p'} \in C_i] \oplus \mathbf{1}[x_2 \in B]$.
- Hence by Lemma 1, $\mathbf{M} \models \psi_{\mathrm{bip}}^{(A_i, D_i, c_i)}(\bar f, \bar u)$ iff $C_i \subseteq F_i$ certifies that $G - ((S_s \setminus F_i) \cup U_i)$ is bipartite.

($\Rightarrow$) Suppose $\mathbf{M} \models \varphi_\tau$ for some $\tau \in \mathcal{T}$ via witnesses $\bar f, \bar u$. Define $S_i := (S_s \setminus F_i) \cup U_i$ for $0 \le i \le m$.
- $S_0 = S_s$ (since $A_0 = D_0 = \emptyset$).
- Since $f_1, \dots, f_{a_0}$ are $a_0 = |S_s \setminus S_t|$ distinct elements of $S_s \setminus S_t$, we have $F_m = S_s \setminus S_t$. Similarly $U_m = S_t \setminus S_s$. Thus $S_m = (S_s \setminus (S_s \setminus S_t)) \cup (S_t \setminus S_s) = S_t$.
- Since $F_i \subseteq S_s$ and $U_i \subseteq V \setminus S_s$ are disjoint and the $f_p$'s and $u_q$'s are pairwise distinct, $|S_i| = |S_s| - |A_i| + |D_i| \le |S_s| + \Delta \le k$, and $|S_i \triangle S_{i-1}| = |F_i \triangle F_{i-1}| + |U_i \triangle U_{i-1}| = |A_i \triangle A_{i-1}| + |D_i \triangle D_{i-1}| = 1$ for every $1 \le i \le m$.
- By Lemma 1, each $G - S_i$ is bipartite. Thus $(S_0, \dots, S_m)$ is a valid TAR sequence of length $m \le \ell$.

($\Leftarrow$) Suppose $(S_0, \dots, S_m)$ ($m \le \ell$) is a valid TAR sequence from $S_s$ to $S_t$ in $R_{\min}(G, k)$. Let $F_i := S_s \setminus S_i$, $U_i := S_i \setminus S_s$, $F := \bigcup_{i=0}^m F_i \subseteq S_s$, and $U := \bigcup_{i=0}^m U_i \subseteq V \setminus S_s$. Since every vertex in $F \cup U$ is toggled at least once across the $m$ single-vertex steps, $a := |F|$ and $b := |U|$ satisfy $a + b \le m \le \ell$. Since $F_m = S_s \setminus S_t \subseteq F$ and $U_m = S_t \setminus S_s \subseteq U$, we can enumerate $F = \{f_1, \dots, f_a\}$ with $\{f_1, \dots, f_{a_0}\} = S_s \setminus S_t$ and $U = \{u_1, \dots, u_b\}$ with $\{u_1, \dots, u_{b_0}\} = S_t \setminus S_s$. Put $A_i := \{p : f_p \in F_i\}$ and $D_i := \{q : u_q \in U_i\}$. Then:
- $A_0 = D_0 = \emptyset$, $A_m = [a_0]$, $D_m = [b_0]$, $\bigcup_i A_i = [a]$, $\bigcup_i D_i = [b]$;
- $|A_i \triangle A_{i-1}| + |D_i \triangle D_{i-1}| = |S_i \triangle S_{i-1}| = 1$;
- $|D_i| - |A_i| = |S_i| - |S_s| \le k - |S_s|$, and since $|D_i| \le b \le \ell$, also $|D_i| - |A_i| \le \ell$, so $|D_i| - |A_i| \le \Delta$.
For each $0 \le i \le m$, since $G - S_i$ is bipartite, Lemma 1 yields $C_i \subseteq F_i$; setting $c_i(p) := \mathbf{1}[f_p \in C_i]$ yields a valid trace $\tau \in \mathcal{T}$ with $\mathbf{M} \models \varphi_\tau$ witnessed by $(\bar f, \bar u)$.

### Step 4: Running Time and Variants
Since $|\Phi|$ is bounded by a computable function of $\ell$, applying Theorem `thm:main-mc` of `arXiv:2610.05263v1` to $(\mathbf{M}, \Phi)$ runs in time $f_0(|\Phi|, h(G)) \cdot \|\mathbf{M}\|^c$. For $K_h$-minor-free graphs $|E(G)| = O(h\sqrt{\log h}\, |V(G)|)$, so under word-RAM/tuple encoding $\|\mathbf{M}\| = O_h(|V(G)|)$ (giving exponent $c$), while under bit-length encoding $\|\mathbf{M}\| = O_h(|V(G)|\log |V(G)|)$ (absorbed into $O_h(|V(G)|^{c'})$ for $c' = c + 1$); in either model the total time including preprocessing is $f(\ell, h(G)) \cdot |V(G)|^{c'}$ for a computable $f$ and absolute constant $c'$.

**Other models (TJ, TS) and `IBS-R` / `IF-R`:**
- **TJ and TS models:** In Step 1 check $|S_s| = |S_t| \le k$ and $a_0 = b_0 \le \ell$ (otherwise reject). Since each TJ/TS step vacates one vertex and occupies one distinct vertex, relax the touched-vertex bound in Step 2 from $a + b \le \ell$ to $a \le \ell, b \le \ell$ (hence $a + b \le 2\ell$), enforce $|D_i| = |A_i|$ for all $0 \le i \le m$ (replacing $|D_i| - |A_i| \le \Delta$), and replace $|A_i \triangle A_{i-1}| + |D_i \triangle D_{i-1}| = 1$ with the two conditions
  $$|A_i \setminus A_{i-1}| + |D_{i-1} \setminus D_i| = 1 \quad \text{and} \quad |A_{i-1} \setminus A_i| + |D_i \setminus D_{i-1}| = 1,$$
  since $S_{i-1} \setminus S_i = (F_i \setminus F_{i-1}) \sqcup (U_{i-1} \setminus U_i)$ is the unique vacated vertex $v_i$ and $S_i \setminus S_{i-1} = (F_{i-1} \setminus F_i) \sqcup (U_i \setminus U_{i-1})$ is the unique newly occupied vertex $w_i$. (The unique element of $(A_i \setminus A_{i-1}) \sqcup (D_{i-1} \setminus D_i)$ determines the variable $v_i \in \{f_1,\dots,f_a,u_1,\dots,u_b\}$, and the unique element of $(A_{i-1} \setminus A_i) \sqcup (D_i \setminus D_{i-1})$ determines $w_i$.) For TS, additionally conjoin the atom $E(v_i, w_i)$ for every $1 \le i \le m$. Correctness and the $f(\ell, h(G)) \cdot |V(G)|^{c'}$ running time follow verbatim.
- **`IBS-R` and `IF-R` (parameterized by $\ell$ alone):** By Proposition 1 (`prop-dual`) of `arXiv:1405.2447v2` (L284–302), complementing $(G, S_s, S_t, k, \ell) \mapsto (G, V(G) \setminus S_s, V(G) \setminus S_t, |V(G)| - k, \ell)$ preserves $G$, $h(G)$, and $\ell$ while reducing $\mathrm{IBS-R}$ to $\mathrm{OCT-R}$ (proved above) and $\mathrm{IF-R}$ to $\mathrm{FVS-R}$ (Corollary L3670 and TAR remark L3682–3686 of `arXiv:2610.05263v1`). *(Direct $\mathsf{FOscon}$ check for $\mathrm{IBS-R}$ also holds by taking $Z(\mathbf{M}) = E(G[S_s])$, 2-coloring $B$ of $G[S_s]$, $\Delta' = \max(k - |S_s|, -\ell)$, $|D_i| - |A_i| \ge \Delta'$, and applying Lemma 1 with roles $(V \setminus S_s, U_i, F_i)$ and $P_S(x_1) \wedge P_S(x_2)$ in place of $\neg P_S(x_1) \wedge \neg P_S(x_2)$.)* $\square$

---

## 5. Exact Verification

Run `.venv/bin/python targets/mouawad-1405.2447-octr-planar/verify.py` (strictly zero-float):
1. Exhaustively checks **Lemma 1** (`iff` equivalence against exact BFS 2-colorability) on random planar, grid+chord, wheel, $K_4$-based, and arbitrary graphs (including disconnected components, $F = \emptyset$, $U = \emptyset$, edges inside $F$, and vertices of $F$ with multiple neighbors in the same component of $G - (S_s \cup U)$).
2. Evaluates the **exact $\mathsf{FOscon}[\sigma]$-sentence $\Phi$** directly via its literal semantic definition against exact brute-force BFS/DFS on $R_{\min}(G, k)$ (for `OCT-R`: at-most-$\ell$, exact-length-$\ell$ **simple paths**, exact-length-$\ell$ walks, **TJ**, and **TS**, varying $k, \ell$ including slack $0, 1, \dots, \ell+1$) across adversarial planar test suites (odd cycles, wheels, $K_4$, prisms, ladders with triangles, disconnected graphs) and random planar graphs!
3. Exhaustively verifies the **`IBS-R`** complement reduction (`prop-dual`) and direct $\mathsf{FOscon}$ formula against exact brute-force BFS on $R_{\max}(G, k)$!
