# Polynomial Calculus Degree and Size Lower Bounds for Independent Set and Vertex Cover Formulas

**Target:** `targets/miksa-1505.01358-pc-bis07-indset`  
**Primary Source:** Mladen Mikša and Jakob Nordström, *A Generalized Method for Proving Polynomial Calculus Degree Lower Bounds*, [`arXiv:1505.01358v1`](https://arxiv.org/abs/1505.01358v1) (*CCC 2015* / *J. ACM* 71(6), Art. 37, pp. 37:1–37:43, Nov 2024, `DOI:10.1145/3675668`), §6 Concluding Remarks, lines 6386–6394. Also re-stated as an open problem in Jonas Conneryd, Susanna F. de Rezende, Jakob Nordström, Shuo Pang, and Kilian Risse, *Graph Colouring Is Hard on Average for Polynomial Calculus and Nullstellensatz* (*FOCS 2023* / `arXiv:2503.17022v1`), §7 Concluding Remarks, lines 4670–4673.  
**Label:** Written proof, internally audited (key lemmas mechanically verified by exact arithmetic in `verify.py` and independent `notes/check-62-verify.py`; blind Pro adversarial audit PASS; Gate 3 novelty check PASS; not externally peer-reviewed).

---

## 1. Statement of the Problem and Main Results

### 1.1 Verbatim Open Question

From Mikša and Nordström (`arXiv:1505.01358v1`, §6 Concluding Remarks, L6386–6394):

> *"...also be used to attack other interesting formula families which are known to be hard for resolution but for which there are currently no lower bounds in polynomial calculus. In particular, can our framework or some modification of it prove a lower bound for refuting the formulas encoding that a graph does not contain an independent set of size $k$, which were proven hard for resolution in [BIS07]?"*

And from Conneryd, de Rezende, Nordström, Pang, and Risse (`arXiv:2503.17022v1`, §7 Concluding Remarks, L4670–4673):

> *"Another problem is to establish polynomial calculus size lower bounds for independent set and vertex cover, analogously to what was done for the resolution proof system in [BIS07]."*

We resolve this problem affirmatively over **every field $\mathbb{F}$** (arbitrary characteristic), establishing optimal linear degree and strongly exponential size lower bounds in Polynomial Calculus (PC), Polynomial Calculus Resolution (PCR), and Nullstellensatz (NS) for **all** standard encodings of the `BIS07` Independent Set and Vertex Cover formulas on sparse Erdős–Rényi random graphs $\mathcal{G}(n, d/n)$ and sparse random $d$-regular graphs $\mathcal{G}_{n,d}$, as well as polynomial-factor inapproximability barriers for Independent Set and $(3/2 - o(1))$-inapproximability for Vertex Cover, plus a complementary worst-case bounded-degree construction via line graphs of boundary expanders.

### 1.2 Overview of the Key Technical Insight

In Conneryd et al. (`CDNRP25`, `arXiv:2503.17022v1`), proving average-case PC degree lower bounds for $3$-colourability of sparse random graphs required ordering vertices by a proper $c$-colouring and closing vertex sets under **descendants** $\mathrm{Desc}(U)$ (in addition to $2,3,4$-hops and lassos). That descendant closure was necessary because in $3$-colouring, an edge $\{u, v\}$ between $u \notin W$ and $v \in W$ forbids *all three* diagonal colour pairs $(1,1),(2,2),(3,3)$, forcing the substitution $\rho$ on $u$ to depend linearly on $x_{v, \cdot}$ (which requires $v \prec u$ in the monomial order and incurs a $\Delta^{c-1}$ blowup in closure size).

Our central observation is that when $V(G)$ is partitioned into $k$ disjoint blocks $V_1, \dots, V_k$ of size $b \ge 3$ ($n = bk$) and we form the **block quotient multigraph** $H = ([k], E_H)$, the block-respecting independent set formula $\mathrm{IS}_{\mathrm{block}}(G, k)$ behaves like a *relaxed $b$-CSP* in which each simple inter-block edge $e = \{(u, a), (v, c)\} \in E(G)$ forbids **only a single pair** $(a, c) \in [b]^2$. Consequently, for every boundary block $u \in N_{U \setminus W}(W)$ whose unique edge to $W$ hits vertex $(u, a_0(u))$, any choice $\chi(u) \in [b] \setminus \{a_0(u)\}$ is **completely decoupled from $W$** regardless of the assignment on $W$. This yields two decisive simplifications and strengthenings:

1. **Pure $\{0,1\}$-constant extension $\rho$ (zero descendant closure, arbitrary admissible monomial order):** Every variable in $U \setminus W$ is sent to a constant $0$ or $1$ that syntactically annihilates every axiom in $\mathcal{P}[U] \setminus \mathcal{P}[W]$. Hence we need **no** descendant closure $\mathrm{Desc}(W)$, **no** auxiliary $c$-colouring order, and **no** $\Delta^{c-1}$ factor: the closure size grows by only a universal constant factor ($|\mathrm{Cl}(W_0)| \le C_\varepsilon |W_0|$).
2. **Two clean regimes:**
   - **Block size $b \ge 4$ ($k \le n/4$):** No star contraction and no maximum-degree cutoff $\Delta$ are needed at all—forbidding $\{2,3,4\}$-hops leaves each leaf $w \in R$ with list size $|L(w)| \ge b - 1 \ge 3$, which greedily peels on any $(\ell, \varepsilon)$-sparse multigraph ($\varepsilon < 1/3$). This gives **polynomial** dependence on the average degree $d$: degree $\Omega_\varepsilon(n / d^{1+1/\varepsilon})$ and PCR size $\exp(\Omega_\varepsilon(n / d^{2+2/\varepsilon}))$, holding all the way up to $d = n^{1/8 - \delta}$ and across near-optimal $k = \Theta(n^\gamma \ln n)$ at edge density $p = n^{-\gamma}$.
   - **Block size $b = 3$ ($k = n/3$):** Using a **3-colour star-contraction and leaf-relabeling** $\pi_w$ that partitions the leaves of each star $B_u$ into three classes according to whether their edge to $u$ hits $c_1(u)$, $c_2(u)$, or $a_0(u)$ (where $\{c_1(u), c_2(u)\} = [3] \setminus \{a_0(u)\}$), every contracted star colour $\widetilde{\chi}(\widetilde{u}) \in \{1, 2, 3\}$ still leaves a *constant* safe vertex in $\{c_1(u), c_2(u)\}$ for $u$. Moreover, at $b = 3$, both standard sequential counting encodings $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, n/3)$ and $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, n/3)$ collapse to $\mathrm{IS}_{\mathrm{block}}(G, n/3)$ under an **exact literal substitution**, transferring both linear PC degree and strongly exponential PCR size with only a constant factor $10$ size overhead and yielding $(3/2 - o(1))$-inapproximability for Vertex Cover.

### 1.3 Summary of Main Theorems

Let $\mathbb{F}$ be an arbitrary field.

- **Theorem 1 (Deterministic Structural Lower Bound, $b \ge 4$):** Let $b \ge 4$, $\varepsilon \in (0, 1/3)$, $\ell \in \mathbb{N}^+$, and $C_\varepsilon := 4 + 3\lceil (1+\varepsilon)/(1-3\varepsilon) \rceil$. If $G$ on $n = bk$ vertices has a $k$-block partition ($|V_i| = b$) whose block quotient multigraph $H$ is $(\ell, \varepsilon)$-sparse, then
  $$\mathrm{Deg}_{\mathrm{PC}}\bigl(\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k) \vdash \bot\bigr) > \left\lfloor \frac{\ell}{C_\varepsilon} \right\rfloor - |B_{\mathrm{multi}}(H)|,$$
  and the same lower bound holds for $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$ whenever the right-hand side is at least $b$.

- **Theorem 2 (Deterministic Structural Lower Bound, $b = 3$):** Let $\Delta \ge 2$ and $\ell \in \mathbb{N}^+$. If $G$ on $n = 3k$ vertices has a $k$-block partition ($|V_i| = 3$) whose block quotient multigraph $H$ is $(\ell, \frac{1}{3\Delta})$-sparse, and $T_\Delta \subseteq [k]$ satisfies $B_{\mathrm{multi}}(H) \subseteq T_\Delta$ and $\Delta(H[[k] \setminus T_\Delta]) \le \Delta - 1$, then
  $$\mathrm{Deg}_{\mathrm{PC}}\bigl(\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k) \vdash \bot\bigr) > \left\lfloor \frac{\ell}{10} \right\rfloor - |T_\Delta|,$$
  and the same lower bound holds for $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$ whenever the right-hand side is at least $3$.

- **Theorem 3 (Average-Case Hardness at $k = n/3$ for All `BIS07` Encodings & Vertex Cover $3/2$-Inapproximability):** There exists an absolute constant $C > 0$ such that:
  1. *(Erdős–Rényi $\mathcal{G}(n, d/n)$):* For $n$ divisible by $3$ and $d \ge 12$ with $d^4 \ln d = o(\ln n)$ (in particular, any constant $d \ge 12$), asymptotically almost surely (a.a.s.) $\alpha(G) < n/3$, and over every field $\mathbb{F}$, every PC, PCR, or Nullstellensatz refutation of $\mathrm{IS}_{\mathrm{block}}(G, n/3)$, $\mathrm{IS}_{\mathrm{map}}(G, n/3)$, $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, n/3)$, $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, n/3)$, and the corresponding Vertex Cover formulas $\mathrm{VC}(G, 2n/3)$ requires degree at least $d^{-C d^4} n$ and PCR size at least $\exp\!\bigl(d^{-2 C d^4} n\bigr)$ (hence $\Omega_d(n)$ degree and $2^{\Omega_d(n)}$ size for every constant $d \ge 12$).
  2. *(Random $d$-regular $\mathcal{G}_{n, d}$):* For $n$ divisible by $3$ ($dn$ even) and $d \ge 8$ with $d^2 \le \frac{1}{4}\ln n$ (in particular, any constant $d \ge 8$), a.a.s. $\alpha(G) < n/3$, and over every field $\mathbb{F}$, all the above formulas require degree at least $d^{-C d} n$ and PCR size at least $\exp\!\bigl(d^{-2 C d} n\bigr)$.
  3. *(Vertex Cover $(3/2 - o(1))$-Inapproximability):* Since $\alpha(G) \le \frac{2\ln d + 3}{d} n$ a.a.s. for large constant $d$, we have $\tau(G) = (1 - o_d(1)) n$ while PC/PCR requires size $2^{\Omega_d(n)}$ to rule out a vertex cover of size $\frac{2}{3}n$.

- **Theorem 4 (Average-Case Polynomial-Degree Regime $k \le n/4$, Polynomial IS Gap, and Near-Optimal $k$):** Fix any $\varepsilon \in (0, 1/3)$ and set $\beta := 1 + 1/\varepsilon > 4$.
  1. *(General $\mathcal{G}(n, p)$ with $4k \le n$):* Let $G \sim \mathcal{G}(n, p)$ and $d' := 4kp$. Whenever $d' \ge 19$, $(k - 1) p > 2 \ln(e n / k) + \omega(1/k)$, and $(d')^{\beta + 2} = o(k)$, a.a.s. $\alpha(G) < k$, and over every field $\mathbb{F}$ every PC/PCR refutation of $\mathrm{IS}_{\mathrm{map}}(G, k)$ (and of $\mathrm{IS}_{\mathrm{block}}(G[S], k)$ for any fixed $4k$-vertex set $S$) requires degree $\Omega_\varepsilon\!\bigl(k / (d')^\beta\bigr)$ and PCR size $\exp\!\bigl(\Omega_\varepsilon(k / (d')^{2\beta})\bigr)$.
  2. *(Polynomial average degree & $\Omega(n^{1/8-\delta}/\log n)$ IS inapproximability gap):* Taking $k = \lfloor n/4 \rfloor$ and $p = d/n$ with $19 \le d \le n^{1/8 - \delta}$ ($\delta > 0$, choosing $\varepsilon$ close to $1/3$) yields PC/PCR degree $\Omega_\delta(n / d^{4+\delta})$ and PCR size $\exp\!\bigl(\Omega_\delta(n / d^{8+2\delta})\bigr) = \exp(n^{\Omega(\delta)})$, while $\alpha(G) \le \frac{3\ln d}{d} n$ a.a.s.
  3. *(Near-optimal $k$ across densities $p = n^{-\gamma}$):* For any constant $\gamma \in (0, 1)$, $p = n^{-\gamma}$, and $k = \lceil 3 n^\gamma \ln n \rceil$ (within a constant factor of $\alpha(G) \approx 2(1 - \gamma) n^\gamma \ln n$), $d' = 12 \ln n + o(1)$, giving PC/PCR degree $\Omega_\varepsilon\!\bigl(n^\gamma / (\ln n)^{\beta - 1}\bigr)$ and PCR size $\exp\!\bigl(\Omega_\varepsilon(n^\gamma / (\ln n)^{2\beta - 1})\bigr)$ for $\mathrm{IS}_{\mathrm{map}}(G, k)$.
  4. *(Random $d$-regular $\mathcal{G}_{n, d}$ at $k = n/4$):* For $n$ divisible by $4$ ($dn$ even) and $d \ge 14$ with $d^2 \le \frac{1}{4}\ln n$, a.a.s. $\alpha(G) < n/4$ and every PC/PCR refutation of $\mathrm{IS}_{\mathrm{block}}(G, n/4)$ and $\mathrm{IS}_{\mathrm{map}}(G, n/4)$ requires degree $\Omega_\varepsilon(n / d^\beta)$ and PCR size $\exp\!\bigl(\Omega_\varepsilon(n / d^{2\beta})\bigr)$.

- **Theorem 5 (Worst-Case Bounded-Degree Graphs via Line Graphs $G = L(B)$):** For any bipartite $(s, \delta)$-boundary expander $B = (U \dot\cup W, E_B)$ with $|U| = k$, $|W| = m < k$, left degree $3$, right degree $O(1)$, and constant $\delta > 0$, the block encoding $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(L(B), k)$ on the $3k$-vertex bounded-degree line graph $L(B)$ is **syntactically identical** to the graph functional pigeonhole principle $\mathrm{G\text{-}FPHP}(B)$. By Mikša–Nordström (`MN15`, `arXiv:1505.01358v1` Theorems 4.9–4.10) and Propositions 4.1–4.3, all encodings $\mathrm{IS}_{\mathrm{block}}, \mathrm{IS}_{\mathrm{map}}, \mathrm{IS}_{\mathrm{cnt}}^{\ge}, \mathrm{IS}_{\mathrm{cnt}}^{=}$, and $\mathrm{VC}$ on $L(B)$ require PC degree $\Omega(\delta s)$ and PCR size $\exp(\Omega(\delta^2 s^2 / k))$ over every field $\mathbb{F}$, while $\alpha(L(B)) \le m$ (arbitrarily large constant IS gap $k/m$ and VC gap $3/2 - \epsilon$).

---

## 2. Preliminaries: Proof Systems, Formulas, and the Pseudo-Reduction Framework

### 2.1 Polynomial Calculus (PC) and Polynomial Calculus Resolution (PCR)

Let $\mathbb{F}$ be an arbitrary field and $X = \{x_1, \dots, x_N\}$ a finite set of Boolean variables. We adopt the standard Boolean evaluation convention **$1 = \text{true}$ and $0 = \text{false}$** (note: Mikša–Nordström [`MN15`] uses the opposite convention $0 = \text{true}$, $1 = \text{false}$; the ring automorphism $x_i \mapsto 1 - x_i$ preserves PC/PCR degree and, with formal twin variables $x_i \leftrightarrow \bar{x}_i$, preserves PCR size identically, so all lower bounds hold identically under either convention).

- **Polynomial Calculus (PC)** (`CEI96`): Given a set $\mathcal{P} \subseteq \mathbb{F}[X]$ of initial polynomials (always including the Boolean axioms $x_i^2 - x_i$ for all $x_i \in X$), a PC *refutation* of $\mathcal{P}$ is a sequence $\pi = (P_1, \dots, P_\tau)$ of polynomials in $\mathbb{F}[X]$ with $P_\tau = 1$ such that each $P_t$ is either an axiom in $\mathcal{P}$, a linear combination $\alpha P_r + \beta P_s$ ($r, s < t$, $\alpha, \beta \in \mathbb{F}$), or a multiplication $x_i P_r$ ($r < t$, $x_i \in X$). The *degree* of $\pi$ is $\max_{t} \deg(P_t)$; the minimum degree of a PC refutation is $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot)$.
- **Polynomial Calculus Resolution (PCR)** (`ABRW02`): Extends PC by adding a formal twin variable $\bar{x}_i$ for each $x_i \in X$, together with the Boolean axioms $\bar{x}_i^2 - \bar{x}_i$ and complementarity axioms $x_i + \bar{x}_i - 1$. A clause $C = \bigvee_{x \in L^+} x \vee \bigvee_{y \in L^-} \neg y$ translates to the single monomial
  $$\mathrm{tr}_{\mathrm{PCR}}(C) := \prod_{x \in L^+} \bar{x} \cdot \prod_{y \in L^-} y$$
  (which vanishes on $\{0,1\}^N$ iff $C$ is satisfied under $1 = \text{true}$), and in PC to $\mathrm{tr}_{\mathrm{PC}}(C) := \prod_{x \in L^+} (1 - x) \cdot \prod_{y \in L^-} y$. The *size* $S_{\mathrm{PCR}}(\pi)$ is the total number of monomials (with repetition) across all lines of $\pi$. Substituting $\bar{x}_i \mapsto 1 - x_i$ turns any PCR refutation into a PC refutation of the same degree, so $\mathrm{Deg}_{\mathrm{PCR}}(\mathcal{P} \vdash \bot) = \mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot)$.
- **Nullstellensatz (NS):** Every degree-$D$ NS refutation is a degree-$D$ PC refutation, so all PC degree lower bounds apply directly to NS.
- **Size–Degree Relation (`IPS99`, Theorem 6.2; `AR03`; `MN15`, Theorem 2.2):** If $\mathcal{P}$ is an unsatisfiable set of polynomials over $N$ variables (with twin variables in PCR) of initial degree at most $d_0$ containing all Boolean (and complementarity) axioms, and $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot) \ge D$, then
  $$S_{\mathrm{PCR}}(\mathcal{P} \vdash \bot) = \exp\!\left(\Omega\!\left(\frac{(D - d_0)^2}{N}\right)\right).$$

### 2.2 The `BIS07` Independent Set and Vertex Cover Encodings

Let $G = (V, E)$ be a simple undirected graph on $n = |V|$ vertices and $k \in [n]$.

1. **Block-Respecting Encoding $\mathrm{IS}_{\mathrm{block}}(G, k)$:** Given a partition $V = V_1 \dot\cup \cdots \dot\cup V_k$ into $k$ disjoint blocks of size $b = n/k$ (indexing $V_i = \{(i, 1), \dots, (i, b)\}$), over variables $X = \{x_{i, a} : i \in [k], a \in [b]\}$:
   - *CNF version $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$:*
     - Block clauses: $\bigvee_{a=1}^b x_{i, a}$ for each $i \in [k]$ (polynomial translation $\prod_{a=1}^b (1 - x_{i, a}) = 0$ in PC, $\prod_{a=1}^b \bar{x}_{i, a} = 0$ in PCR).
     - Intra-block functionality clauses: $\neg x_{i, a} \vee \neg x_{i, a'}$ for $i \in [k]$, $1 \le a < a' \le b$ (polynomial $x_{i, a} x_{i, a'} = 0$).
     - Inter-block edge clauses: $\neg x_{i, a} \vee \neg x_{j, c}$ for $\{(i, a), (j, c)\} \in E$ with $i \neq j$ (polynomial $x_{i, a} x_{j, c} = 0$). (Intra-block edges are already included among the intra-block functionality clauses.)
     - Boolean axioms $x_{i, a}^2 - x_{i, a} = 0$ (and $\bar{x}_{i, a}^2 - \bar{x}_{i, a} = 0$, $x_{i, a} + \bar{x}_{i, a} - 1 = 0$ in PCR).
   - *Algebraic version $\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k)$:* Replaces the degree-$b$ block polynomial $\prod_{a=1}^b (1 - x_{i, a})$ with the degree-$1$ linear equation $\sum_{a=1}^b x_{i, a} - 1 = 0$, retaining $x_{i, a} x_{i, a'} = 0$, $x_{i, a} x_{j, c} = 0$, and $x_{i, a}^2 - x_{i, a} = 0$.
   - *Non-functional variant $\mathrm{IS}_{\mathrm{block}}^*(G, k)$:* Omits the intra-block functionality clauses for non-edges within a block. Since its axioms are a subset of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$, any PC/PCR degree or size lower bound for $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$ immediately implies the same lower bound for $\mathrm{IS}_{\mathrm{block}}^*(G, k)$.

2. **Mapping Encoding $\mathrm{IS}_{\mathrm{map}}(G, k)$ (`BIS07`):** Over variables $\{x_{v, i} : v \in V, i \in [k]\}$ ("vertex $v$ is the $i$-th chosen vertex"):
   - Existence axioms: $\bigvee_{v \in V} x_{v, i}$ (or $\sum_{v \in V} x_{v, i} - 1 = 0$) for $i \in [k]$.
   - Edge and injectivity axioms: $\neg x_{u, i} \vee \neg x_{v, j}$ ($x_{u, i} x_{v, j} = 0$) for $i \neq j \in [k]$ and ($u = v$ or $\{u, v\} \in E$).
   - Optional functionality axioms: $\neg x_{u, i} \vee \neg x_{v, i}$ ($x_{u, i} x_{v, i} = 0$) for $i \in [k]$, $u \neq v \in V$.

3. **Sequential Counting Encodings $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k)$ and $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)$ (`BIS07`):** Fix any vertex ordering $v_1, \dots, v_n$ of $V$, with vertex variables $x_1, \dots, x_n$ and edge axioms $\neg x_t \vee \neg x_{t'}$ for $\{v_t, v_{t'}\} \in E$.
   - *"At least $i$" counter $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k)$:* Auxiliary variables $c_{t, i}$ ($0 \le t \le n$, $0 \le i \le k+1$) with boundary values $c_{t, 0} \equiv 1$, $c_{0, i} \equiv 0$ ($i \ge 1$), $c_{t, k+1} \equiv 0$, target clause $c_{n, k}$, and for each $t \in [n]$, $i \in [k+1]$ the 3-CNF encoding of $c_{t, i} \leftrightarrow c_{t-1, i} \vee (c_{t-1, i-1} \wedge x_t)$:
     $$(\neg c_{t-1, i} \vee c_{t, i}),\quad (\neg c_{t-1, i-1} \vee \neg x_t \vee c_{t, i}),\quad (\neg c_{t, i} \vee c_{t-1, i} \vee c_{t-1, i-1}),\quad (\neg c_{t, i} \vee c_{t-1, i} \vee x_t).$$
   - *"Exactly $i$" counter $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)$:* Auxiliary variables $e_{t, i}$ ($0 \le t \le n$, $0 \le i \le k+1$) with $e_{0, 0} \equiv 1$, $e_{0, i} \equiv 0$ ($i \neq 0$), $e_{t, -1} \equiv 0$, $e_{t, k+1} \equiv 0$, target clause $e_{n, k}$, and for each $t \in [n]$, $0 \le i \le k+1$ the 3-CNF encoding of $e_{t, i} \leftrightarrow (e_{t-1, i} \wedge \neg x_t) \vee (e_{t-1, i-1} \wedge x_t)$ (either the 4 standard clauses $(x_t \vee \neg e_{t,i} \vee e_{t-1,i})$, $(x_t \vee e_{t,i} \vee \neg e_{t-1,i})$, $(\neg x_t \vee \neg e_{t,i} \vee e_{t-1,i-1})$, $(\neg x_t \vee e_{t,i} \vee \neg e_{t-1,i-1})$, or all 6 prime implicates including $(\neg e_{t,i} \vee e_{t-1,i} \vee e_{t-1,i-1})$ and $(e_{t,i} \vee \neg e_{t-1,i} \vee \neg e_{t-1,i-1})$).

4. **Vertex Cover Encodings $\mathrm{VC}(G, n - k)$:** Obtained from each Independent Set encoding by replacing every vertex variable $x_v$ with $\neg y_v$ (in PC, $x_v \mapsto 1 - y_v$; in PCR, $x_v \leftrightarrow \bar{y}_v$): edge clauses become $y_u \vee y_v$ (at least one endpoint covered), and the size constraint becomes "at most $n - k$ vertices have $y_v = 1$" (equivalently, at least $k$ vertices have $\neg y_v = 1$).

### 2.3 Admissible Orders, Ideal Reductions, and the Alekhnovich–Razborov Framework

We work in the full polynomial ring $\mathbb{F}[X]$. A total well-order $\prec$ on all monomials in $\mathbb{F}[X]$ is *admissible* if $1 \prec m$ for every monomial $m \neq 1$, and $m_1 \prec m_2 \implies m m_1 \prec m m_2$ for all monomials $m, m_1, m_2$ (e.g., graded lexicographical order). The *leading monomial* $\mathrm{LM}(p)$ of a nonzero polynomial $p \in \mathbb{F}[X]$ is the $\prec$-largest monomial with nonzero coefficient in $p$. For an ideal $I \subseteq \mathbb{F}[X]$, a monomial $m$ is *reducible modulo $I$* if $m = \mathrm{LM}(q)$ for some $q \in I$, and *irreducible modulo $I$* otherwise. Every $p \in \mathbb{F}[X]$ has a unique representation $p = q + r$ with $q \in I$ and $r$ an $\mathbb{F}$-linear combination of monomials irreducible modulo $I$; we denote $R_I(p) := r$. Clearly $R_I$ is $\mathbb{F}$-linear, $R_I(p) = 0$ for all $p \in I$, and if $I_1 \subseteq I_2$ are ideals then $R_{I_2}(m' R_{I_1}(m)) = R_{I_2}(m' m)$ for all monomials $m, m'$ (since $m - R_{I_1}(m) \in I_1 \subseteq I_2$).

**Lemma 2.1 (Razborov's Pseudo-Reduction Lemma [`Raz98`]).** *Let $D \in \mathbb{N}^+$ and $\mathcal{P} \subseteq \mathbb{F}[X]$. Suppose there exists an $\mathbb{F}$-linear operator $\widetilde{R} \colon \mathbb{F}[X] \to \mathbb{F}[X]$ such that:*
1. $\widetilde{R}(1) = 1$,
2. $\widetilde{R}(p) = 0$ *for every $p \in \mathcal{P}$, and*
3. $\widetilde{R}(x m) = \widetilde{R}(x \widetilde{R}(m))$ *for every variable $x \in X$ and every monomial $m$ with $\deg(m) \le D - 1$.*

*Then $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot) > D$.*

*Proof.* By induction on a purported degree-$\le D$ PC derivation $(P_1, \dots, P_\tau)$ from $\mathcal{P}$: axioms satisfy $\widetilde{R}(P_t) = 0$ by (2); linear combinations preserve $\widetilde{R} = 0$ by $\mathbb{F}$-linearity; if $\deg(P_r) \le D - 1$ and $\widetilde{R}(P_r) = 0$, writing $P_r = \sum_j a_j m_j$ with $\deg(m_j) \le D - 1$ gives $\widetilde{R}(x P_r) = \sum_j a_j \widetilde{R}(x m_j) = \sum_j a_j \widetilde{R}(x \widetilde{R}(m_j)) = \widetilde{R}(x \widetilde{R}(P_r)) = 0$ by (3) and linearity. Thus $\widetilde{R}(P_\tau) = 0 \neq 1 = \widetilde{R}(1)$, so $P_\tau \neq 1$. $\square$

We next record the abstract support-map lemma extracted from Alekhnovich–Razborov (`AR03`) and formalized in `CDNRP25` (`arXiv:2503.17022v1`, Lemma 4.6), included with a complete proof for self-containment.

**Definition 2.2 (Acceptable Support Map).** *Fix $\mathcal{P} \subseteq \mathbb{F}[X]$ and an admissible monomial order $\prec$. A map $S \colon 2^X \to 2^{\mathcal{P}}$ (writing $S(m) := S(\mathrm{Vars}(m))$ for a monomial $m$) is a $\mathcal{P}$-acceptable support if:*
1. *For all variables $x \in X$ and monomials $m, m'$, if $S(m') \subseteq S(m)$ then $S(x m') \subseteq S(x m)$.*
2. *For all monomials $m, m'$, if $\mathrm{Vars}(m') \subseteq \mathrm{Vars}(S(m))$ then $S(m') \subseteq S(m)$.*
3. *For every $p \in \mathcal{P}$, $p \in S(\mathrm{LM}(p))$.*

**Lemma 2.3 (Support-Map Degree Lower Bound [`AR03`, `CDNRP25` Lemma 4.6]).** *Let $D \in \mathbb{N}^+$, let $\mathcal{P} \subseteq \mathbb{F}[X]$ consist of polynomials of degree at most $D$, and let $S$ be a $\mathcal{P}$-acceptable support. Suppose that for every monomial $m$ of degree at most $D$:*
- *(Satisfiability): $S(m)$ has a common root in $\{0,1\}^X$ (equivalently, $1 \notin \langle S(m) \rangle$); and*
- *(Reducibility): For every monomial $m'$ with $S(m') \subseteq S(m)$, $m'$ is reducible modulo $\langle S(m') \rangle$ if and only if $m'$ is reducible modulo $\langle S(m) \rangle$.*

*Then $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot) > D$.*

*Proof.* Define $\widetilde{R}(m) := R_{\langle S(m) \rangle}(m)$ on monomials and extend $\mathbb{F}$-linearly. We verify Conditions 1–3 of Lemma 2.1.

First, we claim that for any monomial $m$ and any monomial $m'$ appearing with nonzero coefficient in $R_{\langle S(m) \rangle}(m)$, we have $S(m') \subseteq S(m)$ (and hence $S(x m') \subseteq S(x m)$ for all $x \in X$ by Definition 2.2(1)). Indeed, we first note $\mathrm{Vars}(m') \subseteq \mathrm{Vars}(m) \cup \mathrm{Vars}(S(m))$: otherwise, applying the ring homomorphism $\tau$ sending all variables in $\mathrm{Vars}(m') \setminus (\mathrm{Vars}(m) \cup \mathrm{Vars}(S(m)))$ to $0$ (and fixing all other variables) fixes $m$ and maps $\langle S(m) \rangle$ into itself, while mapping $R_{\langle S(m) \rangle}(m)$ to a strictly different linear combination of a subset of the same irreducible monomials (since $\tau$ merely deletes the terms containing variables outside $\mathrm{Vars}(m) \cup \mathrm{Vars}(S(m))$ and fixes all other terms), contradicting uniqueness of the reduction modulo $\langle S(m) \rangle$. Factor $m' = m_1' m_2'$ with $\mathrm{Vars}(m_1') \subseteq \mathrm{Vars}(m)$ and $\mathrm{Vars}(m_2') \subseteq \mathrm{Vars}(S(m))$. By Definition 2.2(2), $S(m_2') \subseteq S(m)$. Applying Definition 2.2(1) repeatedly for each variable in $\mathrm{Vars}(m_1')$ yields $S(m') = S(m_1' m_2') \subseteq S(m_1' m) = S(m)$ (since $\mathrm{Vars}(m_1' m) = \mathrm{Vars}(m)$).

Second, we claim that for any monomial $m$ of degree at most $D$ and any monomial $m'$ with $S(m') \subseteq S(m)$, we have $R_{\langle S(m) \rangle}(m') = R_{\langle S(m') \rangle}(m')$. Indeed, write $R_{\langle S(m') \rangle}(m') = \sum_i a_i m_i$. Each $m_i$ is irreducible modulo $\langle S(m') \rangle$ and satisfies $S(m_i) \subseteq S(m') \subseteq S(m)$ by the first claim. Thus each $m_i$ is irreducible modulo $\langle S(m_i) \rangle$, hence irreducible modulo $\langle S(m) \rangle$ by the Reducibility hypothesis applied to $m$ and $m_i$. Since $m' - \sum_i a_i m_i \in \langle S(m') \rangle \subseteq \langle S(m) \rangle$, uniqueness of reduction gives $R_{\langle S(m) \rangle}(m') = \sum_i a_i m_i = R_{\langle S(m') \rangle}(m')$.

Now check Lemma 2.1:
1. Since $S(1)$ is satisfiable, $1 \notin \langle S(1) \rangle$, so $1$ is irreducible modulo $\langle S(1) \rangle$ and $\widetilde{R}(1) = R_{\langle S(1) \rangle}(1) = 1$.
2. For $p = \sum_j a_j m_j \in \mathcal{P}$ with leading monomial $m_1$, we have $\deg(m_1) \le D$ and $p \in S(m_1)$ by Definition 2.2(3). Hence $\mathrm{Vars}(m_j) \subseteq \mathrm{Vars}(p) \subseteq \mathrm{Vars}(S(m_1))$, so $S(m_j) \subseteq S(m_1)$ for all $j$ by Definition 2.2(2). By the second claim, $\widetilde{R}(p) = \sum_j a_j R_{\langle S(m_j) \rangle}(m_j) = \sum_j a_j R_{\langle S(m_1) \rangle}(m_j) = R_{\langle S(m_1) \rangle}(p) = 0$.
3. Let $\deg(m) \le D - 1$ and $x \in X$, so $\deg(xm) \le D$. Note $S(m) \subseteq S(xm)$: since $\mathrm{Vars}(1) = \emptyset \subseteq \mathrm{Vars}(S(x))$, Definition 2.2(2) gives $S(1) \subseteq S(x)$, and applying Definition 2.2(1) for each variable in $\mathrm{Vars}(m)$ gives $S(m) \subseteq S(xm)$. Write $\widetilde{R}(m) = R_{\langle S(m) \rangle}(m) = \sum_j a_j m_j$. By the first claim, $S(x m_j) \subseteq S(x m)$ for every $j$. Applying the second claim to $x m$ (degree $\le D$) and $x m_j$ yields
$$\widetilde{R}(x \widetilde{R}(m)) = \sum_j a_j R_{\langle S(x m_j) \rangle}(x m_j) = \sum_j a_j R_{\langle S(x m) \rangle}(x m_j) = R_{\langle S(x m) \rangle}\!\bigl(x R_{\langle S(m) \rangle}(m)\bigr) = R_{\langle S(x m) \rangle}(x m) = \widetilde{R}(x m),$$
where the second-to-last equality uses $\langle S(m) \rangle \subseteq \langle S(xm) \rangle$. Lemma 2.1 concludes the proof. $\square$

---

## 3. Block Quotient Multigraph, Closure, and Deterministic Lower Bounds (Theorems 1 & 2)

Fix a simple graph $G = (V, E)$ on $n = bk$ vertices ($b \ge 3$) and a $k$-block partition $V = V_1 \dot\cup \cdots \dot\cup V_k$ with $V_i = \{(i, 1), \dots, (i, b)\}$.

**Definition 3.1 (Block Quotient Multigraph & Sparsity).**
- The *block quotient multigraph* $H = ([k], E_H)$ has vertex set $[k]$ and one edge $e = \{i, j\}$ (carrying the forbidden-pair label $(a, c) \in [b]^2$) for each inter-block edge $\{(i, a), (j, c)\} \in E(G)$ with $i \neq j$. Thus $H$ has no self-loops, though parallel edges between two distinct blocks $i, j$ may exist.
- Let $B_{\mathrm{multi}}(H) \subseteq [k]$ be the set of blocks $i \in [k]$ incident to a parallel pair of edges in $H$, i.e., those $i$ for which there exists $j \neq i$ with at least two edges in $E(G)$ between $V_i$ and $V_j$.
- For $\ell \in \mathbb{N}^+$ and $\varepsilon > 0$, we say $H$ is *$(\ell, \varepsilon)$-sparse* if every subset $U \subseteq [k]$ of size $|U| \le \ell$ satisfies $|E_H(U)| \le (1 + \varepsilon)|U|$, where $E_H(U)$ is the multiset of edges of $H$ with both endpoints in $U$ (counted **with multiplicity**).
- For $U \subseteq [k]$, let $\mathcal{P}_{\mathrm{alg}}[U]$ (resp. $\mathcal{P}_{\mathrm{CNF}}[U]$) denote the subset of axioms of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k)$ (resp. $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$) whose variables all lie in $V_U = \bigcup_{i \in U} V_i$. Note that a common root of $\mathcal{P}_{\mathrm{alg}}[U]$ (or $\mathcal{P}_{\mathrm{CNF}}[U]$) in $\{0,1\}^{V_U}$ corresponds bijectively to a map $\chi \colon U \to [b]$ such that $(\chi(i), \chi(j)) \neq (a, c)$ for every edge $e = \{i, j\} \in E_H(U)$ with label $(a, c)$.

### 3.1 Local Satisfiability

**Lemma 3.1 (Local Satisfiability on Sparse Multigraphs).** *Suppose $H$ is $(\ell, \varepsilon)$-sparse for some $\varepsilon < 1/2$, and $b \ge 3$. Then for every $U \subseteq [k]$ with $|U| \le \ell$, the subformula $\mathcal{P}_{\mathrm{alg}}[U]$ (and hence $\mathcal{P}_{\mathrm{CNF}}[U]$) is satisfiable.*

*Proof.* By induction on $|U|$. The base case $|U| = 0$ is vacuous. For $|U| = s \in [1, \ell]$, the sum of multigraph degrees in $H[U]$ satisfies
$$\sum_{i \in U} \deg_{H[U]}(i) = 2 |E_H(U)| \le 2(1 + \varepsilon) s < 3s.$$
Since degrees are integers, some block $i \in U$ has $\deg_{H[U]}(i) \le 2$ (counting multiplicity). By the induction hypothesis, there is a valid assignment $\chi \colon U \setminus \{i\} \to [b]$ for $H[U \setminus \{i\}]$. Each of the at most $2$ edges in $E_H(U)$ incident to $i$ forbids at most one value in $[b]$ for $\chi(i)$. Since $b \ge 3$, at least $b - 2 \ge 1$ value remains available for $\chi(i)$, extending $\chi$ to $U$. $\square$

### 3.2 Hop and Lasso Closure (Without Descendants)

Let $H_{\mathrm{simp}} = ([k], E_{\mathrm{simp}})$ be the underlying simple graph of $H$. For a set $W \subseteq [k]$:
- A *$\tau$-hop with respect to $W$* ($\tau \in \{2, 3, 4\}$) is a simple path $(v_0, v_1, \dots, v_\tau)$ or simple cycle $(v_0, v_1, \dots, v_\tau = v_0)$ ($\tau \ge 3$) in $H_{\mathrm{simp}}$ such that $v_0, v_\tau \in W$ and $v_1, \dots, v_{\tau-1} \notin W$.
- A *lasso with respect to $W$* is a subgraph in $H_{\mathrm{simp}}$ consisting of four distinct vertices $v_0, u_1, u_2, u_3$ with $v_0 \in W$, $u_1, u_2, u_3 \notin W$, and edges $\{v_0, u_1\}, \{u_1, u_2\}, \{u_2, u_3\}, \{u_3, u_1\}$.

We define two closure notions:
- A set $W \subseteq [k]$ is *hop-closed* if there are no $2$-, $3$-, or $4$-hops w.r.t. $W$.
- A set $W \subseteq [k]$ is *lasso-closed* if there are no $2$-, $3$-, $4$-hops or lassos w.r.t. $W$.

**Lemma 3.2 (Uniqueness, Monotonicity, and Idempotence of Closure).** *In both closure notions (hop-closed and lasso-closed), the intersection $W_1 \cap W_2$ of two closed sets is closed. Consequently, every $A \subseteq [k]$ has a unique minimal closed superset $\mathrm{Cl}(A)$, which satisfies:*
1. $A \subseteq \mathrm{Cl}(A)$,
2. $A \subseteq B \implies \mathrm{Cl}(A) \subseteq \mathrm{Cl}(B)$,
3. $\mathrm{Cl}(\mathrm{Cl}(A)) = \mathrm{Cl}(A)$, and $\mathrm{Cl}(A) \cup \mathrm{Cl}(B) \subseteq \mathrm{Cl}(A \cup B)$.

*Proof.* Let $W_1, W_2$ be closed and set $W_\cap := W_1 \cap W_2$. Suppose for contradiction that $Q$ is a forbidden pattern w.r.t. $W_\cap$.
- *Case 1: $Q = (v_0, v_1, \dots, v_\tau)$ is a $\tau$-hop ($\tau \in \{2, 3, 4\}$) w.r.t. $W_\cap$.* Thus $v_0, v_\tau \in W_1 \cap W_2$ and $I := \{v_1, \dots, v_{\tau-1}\}$ is disjoint from $W_1 \cap W_2$.
  - If $I \cap W_1 = \emptyset$, then $Q$ is a $\tau$-hop w.r.t. $W_1$, contradiction.
  - If $I \subseteq W_1$, then since $I \cap W_1 \cap W_2 = \emptyset$ we have $I \cap W_2 = \emptyset$, so $Q$ is a $\tau$-hop w.r.t. $W_2$, contradiction.
  - Otherwise, both $I \cap W_1$ and $I \setminus W_1$ are nonempty. Choose a maximal contiguous index interval $\{a+1, \dots, b-1\} \subseteq \{1, \dots, \tau-1\}$ with $v_j \notin W_1$ for $a < j < b$ and $v_a, v_b \in W_1$. Since $b - a \ge 2$ and $b - a < \tau \le 4$, the subpath $(v_a, v_{a+1}, \dots, v_b)$ is a simple path of length $b - a \in \{2, 3\}$ with distinct endpoints in $W_1$ and internal vertices outside $W_1$, i.e., a $2$- or $3$-hop w.r.t. $W_1$, contradiction.
- *Case 2 (for lasso-closed): $Q$ is a lasso with $v_0 \in W_\cap$ and triangle $\{u_1, u_2, u_3\} \cap W_\cap = \emptyset$, edge $\{v_0, u_1\}$.* Inspect all $8$ possibilities for $S_1 := \{u_1, u_2, u_3\} \cap W_1$:
  - $S_1 = \emptyset$: $Q$ is a lasso w.r.t. $W_1$.
  - $S_1 = \{u_1\}$: $(u_1, u_2, u_3, u_1)$ is a $3$-hop (triangle) w.r.t. $W_1$.
  - $S_1 = \{u_1, u_2\}$: $(u_1, u_3, u_2)$ is a $2$-hop w.r.t. $W_1$.
  - $S_1 = \{u_1, u_3\}$: $(u_1, u_2, u_3)$ is a $2$-hop w.r.t. $W_1$.
  - $S_1 = \{u_2\}$ or $\{u_2, u_3\}$: $(v_0, u_1, u_2)$ is a $2$-hop w.r.t. $W_1$.
  - $S_1 = \{u_3\}$: $(v_0, u_1, u_3)$ is a $2$-hop w.r.t. $W_1$.
  - $S_1 = \{u_1, u_2, u_3\}$: then $\{u_1, u_2, u_3\} \cap W_2 = \emptyset$, so $Q$ is a lasso w.r.t. $W_2$.

Every case yields a contradiction, so $W_\cap$ is closed. Thus $\mathrm{Cl}(A)$ is the intersection of all closed supersets of $A$, immediately giving (1)–(3). $\square$

Clearly $\mathrm{Cl}(A)$ is computed by starting with $W_0 = A$ and iteratively setting $W_t = W_{t-1} \cup V(Q_t)$ whenever a forbidden pattern $Q_t$ w.r.t. $W_{t-1}$ exists, until none remains.

**Lemma 3.3 (Linear Closure Size Bound).** *Let $H$ be $(\ell, \varepsilon)$-sparse for some $\varepsilon \in (0, 1/3)$, and let $W_0 \subseteq [k]$ satisfy $B_{\mathrm{multi}}(H) \subseteq W_0$. Define $C_\varepsilon := 4 + 3 \lceil (1+\varepsilon)/(1-3\varepsilon) \rceil$.*
1. *For either hop-closure or lasso-closure, if $C_\varepsilon |W_0| \le \ell$, then $|\mathrm{Cl}(W_0)| \le C_\varepsilon |W_0| \le \ell$.*
2. *Moreover, if $\varepsilon \le 1/6$ and $10 |W_0| \le \ell$, then $|\mathrm{Cl}(W_0)| \le 10 |W_0| \le \ell$.*

*Proof.* Set $s := |W_0|$. If $s = 0$ then no forbidden pattern has an endpoint in $W_0 = \emptyset$, so $\mathrm{Cl}(\emptyset) = \emptyset$. Assume $s \ge 1$. Consider the iterative sequence $W_0 \subsetneq W_1 \subsetneq \cdots \subsetneq W_T = \mathrm{Cl}(W_0)$ where $W_i = W_{i-1} \cup V(Q_i)$. At each step $i$, let $\Delta v_i := |W_i \setminus W_{i-1}|$ and $\Delta e_i := |E_H(W_i) \setminus E_H(W_{i-1})|$. Since every newly added vertex lies outside $W_{i-1} \supseteq B_{\mathrm{multi}}(H)$, all edges of $Q_i$ are distinct edges of $E_H(W_i) \setminus E_H(W_{i-1})$, giving:
- $2$-hop: $\Delta v_i = 1$, $\Delta e_i \ge 2$;
- $3$-hop (path or $3$-cycle): $\Delta v_i = 2$, $\Delta e_i \ge 3$;
- $4$-hop (path or $4$-cycle): $\Delta v_i = 3$, $\Delta e_i \ge 4$;
- lasso: $\Delta v_i = 3$, $\Delta e_i \ge 4$.

Hence $1 \le \Delta v_i \le 3$ and $\Delta e_i \ge \Delta v_i + 1$ for every $i \in [T]$. For any $t \le T$, setting $V_t := \sum_{i=1}^t \Delta v_i \le 3t$, we have $|W_t| = s + V_t \le s + 3t$ and $|E_H(W_t)| \ge \sum_{i=1}^t (\Delta v_i + 1) = V_t + t$.

For (1), set $q := \lceil (1+\varepsilon)/(1-3\varepsilon) \rceil$ and suppose $T \ge t := qs + 1$. Then
$$|W_t| \le s + 3(qs + 1) = (1 + 3q)s + 3 \le (4 + 3q)s = C_\varepsilon s \le \ell,$$
yet
$$|E_H(W_t)| - (1+\varepsilon)|W_t| \ge (V_t + t) - (1+\varepsilon)(s + V_t) = t - (1+\varepsilon)s - \varepsilon V_t \ge (1 - 3\varepsilon)t - (1+\varepsilon)s \ge 1 - 3\varepsilon > 0,$$
contradicting $(\ell, \varepsilon)$-sparsity of $H$. Thus $T \le qs$ and $|\mathrm{Cl}(W_0)| \le s + 3qs < C_\varepsilon s \le \ell$.

For (2), if $\varepsilon \le 1/6$ and $T \ge t := 3s$, then $|W_{3s}| \le s + 9s = 10s \le \ell$, yet
$$|E_H(W_{3s})| - (1+\varepsilon)|W_{3s}| \ge (V_{3s} + 3s) - \tfrac{7}{6}(s + V_{3s}) = \tfrac{11}{6}s - \tfrac{1}{6}V_{3s} \ge \tfrac{11}{6}s - \tfrac{9}{6}s = \tfrac{1}{3}s > 0,$$
contradicting $(\ell, \varepsilon)$-sparsity. Thus $T \le 3s - 1$ and $|\mathrm{Cl}(W_0)| \le s + 3(3s - 1) < 10s \le \ell$. $\square$

### 3.3 Pure Constant Extensions for $b \ge 4$ and $b = 3$

We say a map $\chi \colon U \setminus W \to [b]$ is a *decoupled extension from $W$ to $U$* if:
1. For every edge $e = \{x, y\} \in E_H(U \setminus W)$ with forbidden pair $(a, c)$, we have $(\chi(x), \chi(y)) \neq (a, c)$; and
2. For every edge $e = \{u, v\} \in E_H(U)$ with $u \in U \setminus W$, $v \in W$, and forbidden pair $(a, c)$ ($a$ at $u$, $c$ at $v$), we have $\chi(u) \neq a$.

Condition (2) ensures that $\chi$ satisfies every boundary edge between $U \setminus W$ and $W$ **unconditionally**, without depending on the variables of $W$.

**Lemma 3.4 (Decoupled Constant Extension for $b \ge 4$).** *Let $b \ge 4$ and let $H$ be $(\ell, \varepsilon)$-sparse for some $\varepsilon < 1/2$. Let $B_{\mathrm{multi}}(H) \subseteq W \subseteq U \subseteq [k]$ with $|U| \le \ell$ and $W$ hop-closed. Then there exists a decoupled extension $\chi \colon U \setminus W \to [b]$.*

*Proof.* Partition $U \setminus W = N \dot\cup R$ where $N := N_{U \setminus W}(W)$ is the set of blocks in $U \setminus W$ adjacent to $W$ in $H$, and $R := (U \setminus W) \setminus N$.
1. Since $W$ has no $2$-hops, every $u \in N$ has a *unique* neighbour $v_u \in W$. Since $u \notin B_{\mathrm{multi}}(H)$, there is a *unique* edge $e_0(u) = \{(u, a_0(u)), (v_u, c_0(u))\} \in E(G)$ between block $u$ and $V_W$.
2. Since $W$ has no $3$-hops (paths or $3$-cycles), $N$ is an independent set in $H$.
3. Since $W$ has no $4$-hops (paths or $4$-cycles), every $w \in R$ has **at most one** neighbour $u \in N$. Indeed, if $w \in R$ were adjacent to distinct $u_1, u_2 \in N$, then $(v_{u_1}, u_1, w, u_2, v_{u_2})$ would be a $4$-hop (a $4$-path if $v_{u_1} \neq v_{u_2}$, or a $4$-cycle if $v_{u_1} = v_{u_2}$). Moreover, since $w \notin B_{\mathrm{multi}}(H)$, if $w$ has a neighbour $u \in N$ there is a single edge $\{(u, a_w), (w, b_w)\} \in E(G)$ between blocks $u$ and $w$; set $L(w) := [b] \setminus \{b_w\}$ ($|L(w)| = b - 1 \ge 3$). If $w \in R$ has no neighbour in $N$, set $L(w) := [b]$ ($|L(w)| = b \ge 4$).
4. Every nonempty subset $T \subseteq R$ satisfies $|T| \le |U| \le \ell$, hence $2|E_H(T)| \le 2(1+\varepsilon)|T| < 3|T|$, so some $w \in T$ has $\deg_{H[T]}(w) \le 2$. By induction on $|R|$, peeling a vertex of degree $\le 2$ at each step and selecting a value from $L(w)$ avoiding the at most $2$ values forbidden by its neighbours in $R$ (always possible since $|L(w)| \ge 3$), we obtain $\chi \colon R \to [b]$ satisfying all edges in $E_H(R)$ and having $\chi(w) \in L(w)$ for all $w \in R$.
5. For every $u \in N$, choose any constant $\chi(u) \in [b] \setminus \{a_0(u)\}$ (nonempty since $b \ge 4$).

Verify every edge of $E_H(U)$ with at least one endpoint in $U \setminus W$:
- Edges in $E_H(R)$ are satisfied by step 4.
- Edges in $E_H(N)$ do not exist by step 2.
- Edges between $R$ and $W$ do not exist by definition of $R$.
- For any edge $\{(u, a_w), (w, b_w)\}$ between $u \in N$ and $w \in R$, step 4 gives $\chi(w) \in L(w) = [b] \setminus \{b_w\}$, so $\chi(w) \neq b_w$.
- For the unique edge $\{(u, a_0(u)), (v_u, c_0(u))\}$ between $u \in N$ and $v_u \in W$, step 5 gives $\chi(u) \neq a_0(u)$.

Hence $\chi$ is a decoupled extension from $W$ to $U$. $\square$

**Lemma 3.5 (Decoupled Constant Extension for $b = 3$ via Star Contraction & Relabeling).** *Let $b = 3$, $\Delta \ge 2$, and let $H$ be $(\ell, \frac{1}{3\Delta})$-sparse. Let $B_{\mathrm{multi}}(H) \subseteq W \subseteq U \subseteq [k]$ satisfy $|U| \le \ell$, $W$ lasso-closed, and $\deg_{H[U \setminus W]}(u) \le \Delta - 1$ for every $u \in N_{U \setminus W}(W)$. Then there exists a decoupled extension $\chi \colon U \setminus W \to [3]$.*

*Proof.* Set $N := N_{U \setminus W}(W)$ and $R := (U \setminus W) \setminus N$. As in Lemma 3.4, since $W$ is lasso-closed and contains $B_{\mathrm{multi}}(H)$:
- Every $u \in N$ has a unique neighbour $v_u \in W$ connected by a single edge $e_0(u) = \{(u, a_0(u)), (v_u, c_0(u))\} \in E(G)$. Let $\{c_1(u), c_2(u)\} := [3] \setminus \{a_0(u)\}$ denote the two remaining values in block $u$.
- $N$ is an independent set in $H$ (no $3$-hops w.r.t. $W$).
- For each $u \in N$, the neighbourhood $L_u := N_{U \setminus W}(u) \subseteq R$ is an independent set in $H$ (no lassos w.r.t. $W$), so $B_u := H[\{u\} \cup L_u]$ is a star with centre $u$ and $|L_u| \le \Delta - 1$ leaves.
- The stars $\{B_u : u \in N\}$ are pairwise vertex-disjoint (no $3$-hops or $4$-hops w.r.t. $W$).

For each $u \in N$ and each leaf $w \in L_u$, since $u, w \notin B_{\mathrm{multi}}(H)$, there is a unique edge $e_{u, w} = \{(u, a_w), (w, b_w)\} \in E(G)$ between blocks $u$ and $w$. Choose a bijection $\pi_w \colon [3] \to [3]$ according to which of the three elements of $[3]$ the endpoint $a_w$ equals:
$$\pi_w(b_w) := \begin{cases} 1 & \text{if } a_w = c_1(u), \\ 2 & \text{if } a_w = c_2(u), \\ 3 & \text{if } a_w = a_0(u), \end{cases}$$
mapping the other two elements of $[3] \setminus \{b_w\}$ bijectively to $[3] \setminus \{\pi_w(b_w)\}$. For every uncontracted vertex $z \in Z := (U \setminus W) \setminus \bigcup_{u \in N} V(B_u)$, set $\pi_z := \mathrm{id}_{[3]}$.

Form the contracted multigraph $H'$ from $H[U \setminus W]$ by contracting each star $B_u$ ($u \in N$) to a single vertex $\widetilde{u}$, keeping **all** edges between distinct vertices of $V(H') = \{\widetilde{u} : u \in N\} \cup Z$ with multiplicity and discarding the star edges inside each $B_u$. Since each $L_u$ is an independent set in $H$, $H'$ has **no self-loops**. Moreover, every edge $e \in E(H')$ between distinct $x, y \in V(H')$ arises from an edge $\{(w_1, \alpha), (w_2, \beta)\} \in E(G)$ where neither $w_1$ nor $w_2$ can be a star centre $u \in N$ (all neighbours of $u$ in $U \setminus W$ are contracted into $\widetilde{u}$); thus $\pi_{w_1}$ and $\pi_{w_2}$ are defined, and we assign edge $e$ in $H'$ the forbidden pair $(\pi_{w_1}(\alpha), \pi_{w_2}(\beta)) \in [3]^2$.

We claim that the multigraph $H'$ is $(|V(H')|, 1/3)$-sparse (counting multiplicity). Fix any subset $T' \subseteq V(H')$, and let $T \subseteq U \setminus W$ be its preimage under star contraction. Let $\{u_1, \dots, u_t\}$ be the star centres whose contracted nodes lie in $T'$, and let $s := \sum_{j=1}^t |L_{u_j}|$. Since $|L_{u_j}| \le \Delta - 1$ for every $j$, we have $s \le (\Delta - 1)t \le (\Delta - 1)|T'|$. Furthermore, $|T| = |T'| + s \le |U| \le \ell$, and every edge of $H'[T']$ (with multiplicity) corresponds to a distinct edge of $H[T]$ disjoint from the $s$ contracted star edges, so $|E_{H'}(T')| + s \le |E_H(T)|$. By $(\ell, \frac{1}{3\Delta})$-sparsity of $H$,
$$|E_{H'}(T')| + s \le \left(1 + \frac{1}{3\Delta}\right)(|T'| + s) \implies |E_{H'}(T')| \le \left(1 + \frac{1}{3\Delta}\right)|T'| + \frac{(\Delta - 1)|T'|}{3\Delta} = \left(1 + \frac{1}{3}\right)|T'|.$$

Since $H'$ has no self-loops and is $(|V(H')|, 1/3)$-sparse, every nonempty $T' \subseteq V(H')$ has a vertex of multigraph degree at most $2$ (as $2|E_{H'}(T')| \le \frac{8}{3}|T'| < 3|T'|$). By induction on $|V(H')|$ (exactly as in Lemma 3.1), there exists an assignment $\widetilde{\chi} \colon V(H') \to [3]$ avoiding the forbidden pair on every edge of $H'$.

Unpack $\widetilde{\chi}$ to $\chi \colon U \setminus W \to [3]$ by setting:
- $\chi(z) := \widetilde{\chi}(z)$ for each $z \in Z$;
- $\chi(w) := \pi_w^{-1}(\widetilde{\chi}(\widetilde{u}))$ for each $u \in N$ and leaf $w \in L_u$;
- for each star centre $u \in N$:
  $$\chi(u) := \begin{cases} c_2(u) & \text{if } \widetilde{\chi}(\widetilde{u}) = 1, \\ c_1(u) & \text{if } \widetilde{\chi}(\widetilde{u}) \in \{2, 3\}. \end{cases}$$

We verify all five types of edges in $E_H(U)$ incident to $U \setminus W$:
1. *Edges between distinct contracted/uncontracted nodes $x \neq y \in V(H')$:* For $e = \{(w_1, \alpha), (w_2, \beta)\}$, since $(\widetilde{\chi}(x), \widetilde{\chi}(y)) \neq (\pi_{w_1}(\alpha), \pi_{w_2}(\beta))$, applying $(\pi_{w_1}^{-1}, \pi_{w_2}^{-1})$ gives $(\chi(w_1), \chi(w_2)) \neq (\alpha, \beta)$.
2. *Edges between two leaves of the same star $B_u$:* Nonexistent (no lassos).
3. *Edges between two centres in $N$:* Nonexistent (no $3$-hops).
4. *Star edge $e_{u, w} = \{(u, a_w), (w, b_w)\}$ ($u \in N$, $w \in L_u$):*
   - If $\widetilde{\chi}(\widetilde{u}) = 1$, then $\chi(u) = c_2(u)$. If $a_w = c_2(u)$, then $\pi_w(b_w) = 2$, so $\chi(w) = \pi_w^{-1}(1) \neq \pi_w^{-1}(2) = b_w$.
   - If $\widetilde{\chi}(\widetilde{u}) \in \{2, 3\}$, then $\chi(u) = c_1(u)$. If $a_w = c_1(u)$, then $\pi_w(b_w) = 1$, so $\chi(w) = \pi_w^{-1}(\widetilde{\chi}(\widetilde{u})) \neq \pi_w^{-1}(1) = b_w$.
   In all cases, $(\chi(u), \chi(w)) \neq (a_w, b_w)$.
5. *Boundary edge $e_0(u) = \{(u, a_0(u)), (v_u, c_0(u))\}$ ($u \in N$, $v_u \in W$):* Always $\chi(u) \in \{c_1(u), c_2(u)\} = [3] \setminus \{a_0(u)\}$, so $\chi(u) \neq a_0(u)$.

Thus $\chi$ is a decoupled extension from $W$ to $U$. $\square$

### 3.4 Syntactic Reducibility Lemma and Proofs of Theorems 1 & 2

**Lemma 3.6 (Syntactic Reducibility Lemma).** *Fix ANY admissible monomial order $\prec$ on $\mathbb{F}[X]$. Let $W \subseteq U \subseteq [k]$, and let $\mathcal{P} \in \{\mathcal{P}_{\mathrm{alg}}, \mathcal{P}_{\mathrm{CNF}}\}$. Suppose there exists a decoupled extension $\chi \colon U \setminus W \to [b]$. Then for every monomial $m \in \mathbb{F}[X]$ with $\mathrm{Vars}(m) \subseteq V_W$, $m$ is reducible modulo $\langle \mathcal{P}[U] \rangle$ if and only if $m$ is reducible modulo $\langle \mathcal{P}[W] \rangle$.*

*Proof.* Since $\mathcal{P}[W] \subseteq \mathcal{P}[U]$, reducibility modulo $\langle \mathcal{P}[W] \rangle$ implies reducibility modulo $\langle \mathcal{P}[U] \rangle$.

For the converse, define the ring homomorphism $\rho \colon \mathbb{F}[X] \to \mathbb{F}[X]$ on variables by:
$$\rho(x_{i, a}) := \begin{cases} 1 & \text{if } i \in U \setminus W \text{ and } a = \chi(i), \\ 0 & \text{if } i \in U \setminus W \text{ and } a \neq \chi(i), \\ x_{i, a} & \text{if } i \notin U \setminus W. \end{cases}$$

Check the action of $\rho$ on every axiom $p \in \mathcal{P}[U]$:
- If $p \in \mathcal{P}[W]$: $\mathrm{Vars}(p) \subseteq V_W$, so $\rho(p) = p \in \langle \mathcal{P}[W] \rangle$.
- If $p$ is a block sum axiom $\sum_{a=1}^b x_{i, a} - 1$, CNF block axiom $\prod_{a=1}^b (1 - x_{i, a})$, intra-block axiom $x_{i, a} x_{i, a'}$, or Boolean axiom $x_{i, a}^2 - x_{i, a}$ for $i \in U \setminus W$: directly $\rho(p) = 0$.
- If $p = x_{i, a} x_{j, c}$ is an edge axiom with $i, j \in U \setminus W$: since $(\chi(i), \chi(j)) \neq (a, c)$, at least one factor maps to $0$, so $\rho(p) = 0$.
- If $p = x_{u, a} x_{v, c}$ is a boundary edge axiom with $u \in U \setminus W$ and $v \in W$: by Condition (2) of a decoupled extension, $\chi(u) \neq a$, so $\rho(x_{u, a}) = 0$ and $\rho(p) = 0 \cdot x_{v, c} = 0$.

Therefore, for every $q = \sum_r q_r p_r \in \langle \mathcal{P}[U] \rangle$ ($p_r \in \mathcal{P}[U]$), we have $\rho(q) = \sum_r \rho(q_r) \rho(p_r) \in \langle \mathcal{P}[W] \rangle$ **syntactically** over any field $\mathbb{F}$.

Now suppose $m$ (with $\mathrm{Vars}(m) \subseteq V_W$) is reducible modulo $\langle \mathcal{P}[U] \rangle$, so $m = \mathrm{LM}(q)$ for some $q = \alpha m + \sum_{m' \prec m} \alpha_{m'} m' \in \langle \mathcal{P}[U] \rangle$ with $\alpha \neq 0$. Since $\mathrm{Vars}(m) \subseteq V_W$, $\rho(m) = m$. For every monomial $m' \prec m$, $\rho(m')$ is either $0$ or a monomial dividing $m'$ (i.e., $m' = \rho(m') \cdot m''$ for some monomial $m''$). Because $\prec$ is admissible, $1 \preceq m''$ implies $\rho(m') \preceq \rho(m') m'' = m' \prec m$. Hence no term $\alpha_{m'} \rho(m')$ can equal or exceed $m$, so $\mathrm{LM}(\rho(q)) = m$ with $\rho(q) \in \langle \mathcal{P}[W] \rangle$. Thus $m$ is reducible modulo $\langle \mathcal{P}[W] \rangle$. $\square$

*Proof of Theorems 1 and 2.* We prove both theorems simultaneously.
- In Theorem 1 ($b \ge 4$): set $T := B_{\mathrm{multi}}(H)$, let $\mathrm{Cl}(\cdot)$ be hop-closure, set $K := C_\varepsilon$, and let $D := \lfloor \ell / C_\varepsilon \rfloor - |T|$.
- In Theorem 2 ($b = 3$): set $T := T_\Delta$ (so $B_{\mathrm{multi}}(H) \subseteq T$ and $\Delta(H[[k] \setminus T]) \le \Delta - 1$), let $\mathrm{Cl}(\cdot)$ be lasso-closure, set $K := 10$, and let $D := \lfloor \ell / 10 \rfloor - |T|$.

Let $\mathcal{P} = \mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k)$. If $D \le 0$, the bound $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot) > D$ is vacuous. If $D = 1$, note that the only axioms of $\mathcal{P}_{\mathrm{alg}}$ of degree at most $1$ are the block sum equations $\sum_{a=1}^b x_{i, a} - 1 = 0$ ($i \in [k]$), which are simultaneously satisfiable over every field $\mathbb{F}$ (e.g., $x_{i, 1} = 1$, $x_{i, a} = 0$ for $a \ge 2$); since no axiom of degree $2$ can participate in a degree-$1$ PC refutation, $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P}_{\mathrm{alg}} \vdash \bot) \ge 2 > 1 = D$.

Thus assume $D \ge 2$ for $\mathcal{P} = \mathcal{P}_{\mathrm{alg}}$ (and $D \ge b$ for $\mathcal{P} = \mathcal{P}_{\mathrm{CNF}}$), so every axiom in $\mathcal{P}$ has degree at most $D$. Fix any admissible monomial order $\prec$ on $\mathbb{F}[X]$. For a monomial $m$, let $V(m) \subseteq [k]$ be the set of blocks $i$ such that some $x_{i, a}$ divides $m$; note $|V(m)| \le \deg(m)$. Define the support map
$$S(m) := \mathcal{P}\bigl[\mathrm{Cl}(V(m) \cup T)\bigr].$$

We verify the three axioms of Definition 2.2:
1. Since every block $i \in U$ contributes its block axiom (mentioning all $x_{i, a}$, $a \in [b]$) to $\mathcal{P}[U]$, we have $S(m') \subseteq S(m) \iff \mathrm{Cl}(V(m') \cup T) \subseteq \mathrm{Cl}(V(m) \cup T)$. If this holds, then for any variable $x \in X$, Lemma 3.2 gives
   $$V(xm') \cup T = V(x) \cup V(m') \cup T \subseteq V(x) \cup \mathrm{Cl}(V(m) \cup T) \subseteq \mathrm{Cl}(V(xm) \cup T),$$
   and applying $\mathrm{Cl}(\cdot)$ with idempotence gives $\mathrm{Cl}(V(xm') \cup T) \subseteq \mathrm{Cl}(V(xm) \cup T)$, i.e., $S(xm') \subseteq S(xm)$.
2. If $\mathrm{Vars}(m') \subseteq \mathrm{Vars}(S(m)) = V_{\mathrm{Cl}(V(m) \cup T)}$, then $V(m') \subseteq \mathrm{Cl}(V(m) \cup T)$, so $\mathrm{Cl}(V(m') \cup T) \subseteq \mathrm{Cl}(\mathrm{Cl}(V(m) \cup T)) = \mathrm{Cl}(V(m) \cup T)$, i.e., $S(m') \subseteq S(m)$.
3. For every axiom $p \in \mathcal{P}$:
   - If $p$ is a block sum $\sum_a x_{i,a} - 1$, CNF block $\prod_a (1 - x_{i,a})$ (whose leading monomial is $\prod_a x_{i,a}$ since $\prec$ is admissible, so $1 \prec x_{i,a}$ for each $a$), intra-block $x_{i,a} x_{i,a'}$, or Boolean axiom $x_{i,a}^2 - x_{i,a}$, then $V(\mathrm{LM}(p)) = \{i\}$, so $i \in \mathrm{Cl}(\{i\} \cup T)$ and $p \in S(\mathrm{LM}(p))$.
   - If $p = x_{i,a} x_{j,c}$ is an inter-block edge axiom, then $\mathrm{LM}(p) = p$ has $V(\mathrm{LM}(p)) = \{i, j\}$, so $p \in S(\mathrm{LM}(p))$.

Now verify the two hypotheses of Lemma 2.3 for every monomial $m$ with $\deg(m) \le D$:
- *Satisfiability:* We have $|V(m) \cup T| \le \deg(m) + |T| \le D + |T| \le \ell / K$. By Lemma 3.3, $|\mathrm{Cl}(V(m) \cup T)| \le \ell$. By Lemma 3.1, $S(m) = \mathcal{P}[\mathrm{Cl}(V(m) \cup T)]$ is satisfiable.
- *Reducibility:* Let $m'$ be any monomial with $S(m') \subseteq S(m)$, and set $W := \mathrm{Cl}(V(m') \cup T) \subseteq U := \mathrm{Cl}(V(m) \cup T)$. Then $B_{\mathrm{multi}}(H) \subseteq T \subseteq W \subseteq U$, $|U| \le \ell$, $W$ is closed, and $\mathrm{Vars}(m') \subseteq V_W$. In Theorem 1, Lemma 3.4 provides a decoupled extension $\chi \colon U \setminus W \to [b]$; in Theorem 2, since $U \setminus W \subseteq [k] \setminus T_\Delta$ has maximum degree $\le \Delta - 1$, Lemma 3.5 provides a decoupled extension $\chi \colon U \setminus W \to [3]$. Applying Lemma 3.6 yields that $m'$ is reducible modulo $\langle S(m') \rangle = \langle \mathcal{P}[W] \rangle$ iff $m'$ is reducible modulo $\langle S(m) \rangle = \langle \mathcal{P}[U] \rangle$.

By Lemma 2.3, $\mathrm{Deg}_{\mathrm{PC}}(\mathcal{P} \vdash \bot) > D$. $\square$

---

## 4. Reductions Across All `BIS07` Independent Set and Vertex Cover Encodings

**Proposition 4.1 ($\mathrm{IS}_{\mathrm{map}} \to \mathrm{IS}_{\mathrm{block}}$ by $0/1$-Restriction).** *Let $G = (V, E)$ be any graph, $S \subseteq V$ any subset of size $bk$, and $S = V_1 \dot\cup \cdots \dot\cup V_k$ any $k$-block partition with $|V_i| = b$. Then for both CNF and algebraic encodings (with or without functionality axioms),*
$$\mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{map}}(G, k) \vdash \bot) \ge \mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{block}}(G[S], k) \vdash \bot), \quad S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{map}}(G, k) \vdash \bot) \ge S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{block}}(G[S], k) \vdash \bot).$$

*Proof.* Apply the partial $0/1$-restriction $\rho$ setting $x_{v, i} := 0$ (and $\bar{x}_{v, i} := 1$ in PCR) for all $i \in [k]$ and all $v \in V \setminus V_i$, and renaming $x_{v, i}$ to $x_{i, a}$ for the $a$-th vertex $v \in V_i$. Every existence axiom $\bigvee_{v \in V} x_{v, i}$ (resp. $\sum_{v \in V} x_{v, i} - 1$) restricts to the block axiom $\bigvee_{v \in V_i} x_{v, i}$ (resp. $\sum_{v \in V_i} x_{v, i} - 1$); every edge/injectivity axiom $x_{u, i} x_{v, j}$ ($i \neq j$) restricts to $0$ unless $u \in V_i, v \in V_j$ (in which case $u \neq v$ automatically and $\{u, v\} \in E(G[S])$); every functionality axiom $x_{u, i} x_{v, i}$ restricts to $0$ unless $u, v \in V_i$. Since $0/1$-restrictions preserve valid PC/PCR derivations without increasing degree or monomial count, the bounds follow. $\square$

**Proposition 4.2 (Exact Literal Substitution from Sequential Counting $\mathrm{IS}_{\mathrm{cnt}}^{\ge}, \mathrm{IS}_{\mathrm{cnt}}^{=}$ to $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}$ at $b = 3$).** *Let $G = (V, E)$ be any graph on $n = 3k$ vertices with vertex ordering $v_1, \dots, v_n$, and partition $V$ into consecutive blocks of size $3$: $V_r := \{v_{3(r-1)+1}, v_{3(r-1)+2}, v_{3(r-1)+3}\}$ for $r \in [k]$ (identifying $x_{3(r-1)+j} \equiv x_{r, j}$). Then for $\mathcal{F} \in \{\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k),\ \mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)\}$ and any field $\mathbb{F}$:*
$$\mathrm{Deg}_{\mathrm{PC}}(\mathcal{F} \vdash \bot) \ge \mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k) \vdash \bot) \quad (\text{whenever } \mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k) \vdash \bot) > 3),$$
$$S_{\mathrm{PCR}}(\mathcal{F} \vdash \bot) \ge \frac{1}{10} \, S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k) \vdash \bot).$$

*Proof.* Define a literal substitution $\sigma$ mapping each counter variable (and its PCR twin) to a constant in $\{0, 1\}$ or a single variable/twin from $\{x_{r, j}, \bar{x}_{r, j}\}$ (with $\sigma(\bar{y}) = \overline{\sigma(y)}$, where $\bar{0} = 1, \bar{1} = 0$):
- *For $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k)$:* For $t = 3(r-1) + j$ ($r \in [k]$, $j \in \{1, 2, 3\}$) and $i \in [k+1]$:
  $$\sigma(c_{t, i}) := \begin{cases} 1 & \text{if } i < r, \text{ or } (i = r \text{ and } j = 3), \\ x_{r, 1} & \text{if } i = r \text{ and } j = 1, \\ \bar{x}_{r, 3} & \text{if } i = r \text{ and } j = 2, \\ 0 & \text{if } i > r. \end{cases}$$
  Check every clause of $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, k)$ under $\sigma$:
  - Target clause $c_{n, k}$ becomes $1$ (polynomial $0$).
  - Edge clauses $\neg x_t \vee \neg x_{t'}$ remain exact edge (or intra-block) axioms of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$.
  - For $j = 1$ (predecessor $c_{(r-1, 3), i}$ is $1$ for $i \le r-1$, $0$ for $i \ge r$): the recurrence $c_{(r,1), i} \leftrightarrow c_{(r-1,3), i} \vee (c_{(r-1,3), i-1} \wedge x_{r,1})$ evaluates for $i < r$ to $1 \leftrightarrow 1 \vee (\dots)$; for $i = r$ to $x_{r,1} \leftrightarrow 0 \vee (1 \wedge x_{r,1})$ (giving tautological clauses $\neg x_{r,1} \vee x_{r,1}$); for $i > r$ to $0 \leftrightarrow 0 \vee 0$. All clauses either evaluate to $0$ or contain a complementary pair $x_{r,1} \bar{x}_{r,1}$.
  - For $j = 2$ (predecessor $c_{(r,1), i}$ is $1$ for $i < r$, $x_{r,1}$ for $i = r$, $0$ for $i > r$):
    - $i < r$ or $i \ge r + 2$: all clauses evaluate to $0$.
    - $i = r$: the four clauses of $\bar{x}_{r,3} \leftrightarrow x_{r,1} \vee (1 \wedge x_{r,2})$ simplify to $(\neg x_{r,1} \vee \neg x_{r,3})$, $(\neg x_{r,2} \vee \neg x_{r,3})$, tautology $(x_{r,3} \vee x_{r,1} \vee 1)$, and $(x_{r,3} \vee x_{r,1} \vee x_{r,2})$ — **exact axioms** of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$!
    - $i = r + 1$: the clause $(\neg c_{(r,1), r} \vee \neg x_{r,2} \vee c_{(r,2), r+1})$ becomes $(\neg x_{r,1} \vee \neg x_{r,2})$ (exact intra-block axiom); the other three clauses evaluate to $0$.
  - For $j = 3$ (predecessor $c_{(r,2), i}$ is $1$ for $i < r$, $\bar{x}_{r,3}$ for $i = r$, $0$ for $i > r$):
    - $i < r$ or $i \ge r + 2$: all clauses evaluate to $0$.
    - $i = r$: the four clauses of $1 \leftrightarrow \bar{x}_{r,3} \vee (1 \wedge x_{r,3})$ simplify to $0$, $0$, $0$, and $(\bar{x}_{r,3} \vee x_{r,3})$ (monomial $x_{r,3} \bar{x}_{r,3}$).
    - $i = r + 1$: the clause $(\neg c_{(r,2), r} \vee \neg x_{r,3} \vee 0)$ becomes $(x_{r,3} \vee \neg x_{r,3})$ (monomial $x_{r,3} \bar{x}_{r,3}$); the other three evaluate to $0$.
- *For $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)$:* For $t = 3(r-1) + j$ and $0 \le i \le k+1$:
  $$\sigma(e_{t, i}) := \begin{cases} \bar{x}_{r, 1} & \text{if } j = 1, i = r-1, \\ x_{r, 1} & \text{if } j = 1, i = r, \\ x_{r, 3} & \text{if } j = 2, i = r-1, \\ \bar{x}_{r, 3} & \text{if } j = 2, i = r, \\ 1 & \text{if } j = 3, i = r, \\ 0 & \text{otherwise.} \end{cases}$$
  By the exact same case check (mechanically verified across all $t, i$ in `verify.py` Test 4), every clause of $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, k)$ transforms under $\sigma$ into either $0$, a tautological monomial of degree $\le 3$ divisible by $x \bar{x}$ for some variable $x$, an exact axiom of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$, or a width-$3$ weakening (product of a width-$2$ functionality axiom of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}$ by one literal).

Now apply $\sigma$ line-by-line to any PCR refutation $\pi$ of $\mathcal{F}$ of degree $D$ and size $S$:
- Every Boolean or complementarity axiom of $\mathcal{F}$ maps to $0$ or a Boolean/complementarity axiom of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$.
- Every initial clause axiom $M$ of $\mathcal{F}$ that actually appears in $\pi$ maps to either $0$, an axiom of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$, a product $\ell \cdot A$ of a single literal with a degree-$2$ axiom $A$ of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}$ (derivable in $2$ lines: $A$ then $\ell \cdot A$, degree $3$, total $2$ monomials), or a product $\ell \cdot x \bar{x}$ (or $x \bar{x}$) of degree $\le 3$. In PCR, $x \bar{x}$ is derived in $4$ lines: $x + \bar{x} - 1$ ($3$ monomials), $x^2 + x\bar{x} - x$ ($3$ monomials), $x^2 - x$ ($2$ monomials), and $x \bar{x} = (x^2 + x\bar{x} - x) - (x^2 - x)$ ($1$ monomial), followed if needed by $\ell \cdot x \bar{x}$ ($1$ monomial), for a total of at most $10$ monomials and degree $\le 3$. Since each axiom line in $\pi$ already contributes at least $1$ monomial to $S$, replacing all such initial axioms replaces each axiom's $1$ monomial by at most $10$ monomials, adding at most $9S$ monomials.
- Every linear combination and every multiplication rule $y \cdot P$ remains a valid PCR step under $\sigma$ (since $\sigma(y) \in \{0, 1, x, \bar{x}\}$), with no increase in degree or monomial count, and the final line $1$ maps to $1$.

Thus $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$ admits a PCR refutation of degree $\le \max(D, 3)$ and size $\le 10 S$. (In PC, substituting $\bar{x} \mapsto 1 - x$ gives degree $\le \max(D, 3)$.) $\square$

**Proposition 4.3 (Vertex Cover Reduction).** *For every graph $G$ on $n$ vertices, $k \in [n]$, and any of the encodings $\mathrm{IS}_{\mathrm{block}}, \mathrm{IS}_{\mathrm{map}}, \mathrm{IS}_{\mathrm{cnt}}^{\ge}, \mathrm{IS}_{\mathrm{cnt}}^{=}$, the corresponding Vertex Cover formula $\mathrm{VC}(G, n - k)$ is isomorphic to $\mathrm{IS}(G, k)$ via the involution $y_v \leftrightarrow \bar{x}_v$ (in PC, $y_v \leftrightarrow 1 - x_v$), preserving PC/PCR degree and PCR size identically.* $\square$

**Remark 4.4 (Tseitin 3-CNF Block Encoding).** *For constant block size $b \in \{3, 4\}$, $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, k)$ already has width $b \le 4$. If a block clause $\bigvee_{a=1}^4 x_{i, a}$ is split into 3-CNF via a Tseitin variable $z_i \leftrightarrow x_{i, 1} \vee x_{i, 2}$, then substituting $z_i \mapsto x_{i, 1} + x_{i, 2}$ gives a degree-$1$ substitution into $\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(G, k)$, preserving the linear PC degree lower bound (and since there are $5k = O(n)$ variables and width $3$, `IPS99` immediately yields the same $\exp(\Omega(D^2/n))$ PCR size lower bound).*

---

## 5. Probabilistic Analysis and Proofs of Average-Case Theorems (Theorems 3 & 4)

### 5.1 Erdős–Rényi Random Graphs $\mathcal{G}(n, p)$

**Lemma 5.1 (Block Multigraph Sparsity and $|B_{\mathrm{multi}}|$ in $\mathcal{G}(n, p)$).** *Fix integers $b \ge 3$ and $k \ge 2$, let $n = bk$, let $G \sim \mathcal{G}(n, p)$ with $d := np \ge 1$, and let $H$ be the block quotient multigraph of $G$ for a fixed balanced $k$-partition. Let $\varepsilon \in (0, 1/2)$ and set*
$$A := \frac{e b d}{2(1+\varepsilon)}, \qquad B := e^{1/\varepsilon} A^{1 + 1/\varepsilon}, \qquad \ell := \left\lfloor \frac{k}{2 B} \right\rfloor.$$
*Assume $B / (\varepsilon^2 k) \to 0$ and $\varepsilon \sqrt{k / B} - \log_2(1/\varepsilon) \to \infty$ as $k \to \infty$. Then:*
1. *$\Pr\bigl[H \text{ is not } (\ell, \varepsilon)\text{-sparse}\bigr] = O\!\left(\frac{B}{\varepsilon^2 k}\right) + O\!\left(\frac{2^{-\varepsilon\sqrt{k/B}}}{1 - 2^{-\varepsilon}}\right) = o(1)$.*
2. *$\mathbb{E}[|B_{\mathrm{multi}}(H)|] \le \frac{1}{2} b^2 d^2$, so for any threshold $M \ge 1$, $\Pr[|B_{\mathrm{multi}}(H)| \ge M] \le \frac{b^2 d^2}{2M}$.*

*Proof.*
*(1)* For $s = 1$, $|E_H(U)| = 0 \le 1 + \varepsilon$. For any integer $s \in [2, \ell]$, set $m := \lceil (1+\varepsilon)s \rceil$, so $m \ge (1+\varepsilon)s$ and $m - s = \lceil \varepsilon s \rceil \ge \max(1, \varepsilon s)$. For a fixed $U \subseteq [k]$ of size $s$, there are $M_s = b^2 \binom{s}{2} < \frac{1}{2} b^2 s^2$ potential inter-block edges inside $V_U$, each present independently with probability $p = d / (bk)$. By a union bound over all $\binom{k}{s}$ subsets $U$ and $\binom{M_s}{m}$ sets of $m$ potential edges:
$$\begin{aligned}
P_s := \Pr\bigl[\exists U \subseteq [k],\, |U|=s,\, |E_H(U)| \ge m\bigr]
&\le \binom{k}{s} \binom{M_s}{m} p^m
\le \left(\frac{ek}{s}\right)^s \left(\frac{e b^2 s^2}{2 m} \cdot \frac{d}{bk}\right)^m \\
&= e^s \left(\frac{e b d}{2 (m/s)}\right)^m \left(\frac{s}{k}\right)^{m-s}
\le e^s A^m \left(\frac{s}{k}\right)^{m-s}.
\end{aligned}$$
Since $m - s \ge \varepsilon s$, we have $\frac{s}{m - s} \le \frac{1}{\varepsilon}$ and $\frac{m}{m - s} = 1 + \frac{s}{m - s} \le 1 + \frac{1}{\varepsilon}$. Because $e \ge 1$ and $A \ge \frac{e \cdot 3 \cdot 1}{3} > 1$,
$$e^s A^m = \left(e^{s/(m-s)} A^{m/(m-s)}\right)^{m-s} \le \left(e^{1/\varepsilon} A^{1+1/\varepsilon}\right)^{m-s} = B^{m-s}.$$
Hence for **every** $s \in [2, \ell]$,
$$P_s \le \left(\frac{B s}{k}\right)^{\lceil \varepsilon s \rceil}.$$
Split the sum $\sum_{s=2}^\ell P_s$ at $s_1 := \lfloor 2/\varepsilon \rfloor$ and $s_2 := \lfloor \sqrt{k/B} \rfloor$ (assuming $s_1 < s_2 < \ell$, which holds for large $k$ since $B / (\varepsilon^2 k) \to 0$):
- For $2 \le s \le s_1$: $\lceil \varepsilon s \rceil \ge 1$ and $\frac{Bs}{k} \le \frac{2B}{\varepsilon k}$, so $\sum_{s=2}^{s_1} P_s \le s_1 \cdot \frac{2B}{\varepsilon k} \le \frac{4B}{\varepsilon^2 k}$.
- For $s_1 < s \le s_2$: $\lceil \varepsilon s \rceil \ge 3$ and $\frac{Bs}{k} \le \sqrt{B/k}$, so $\sum_{s=s_1+1}^{s_2} P_s \le \sqrt{k/B} \cdot (B/k)^{3/2} = \frac{B}{k}$.
- For $s_2 < s \le \ell = \lfloor k/(2B) \rfloor$: $\frac{Bs}{k} \le \frac{1}{2}$ and $\lceil \varepsilon s \rceil \ge \varepsilon s$, so $\sum_{s=s_2+1}^{\ell} P_s \le \sum_{s > s_2} 2^{-\varepsilon s} \le \frac{2^{-\varepsilon s_2}}{1 - 2^{-\varepsilon}} = O(\varepsilon^{-1} 2^{-\varepsilon\sqrt{k/B}}) = o(1)$ (since $1 - 2^{-\varepsilon} = \Omega(\varepsilon)$ and $\varepsilon\sqrt{k/B} - \log_2(1/\varepsilon) \to \infty$).

Summing the three regimes gives (1).

*(2)* Each pair $\{i, j\} \in \binom{[k]}{2}$ has $b^2$ potential edges between $V_i$ and $V_j$, so the probability of $\ge 2$ edges is at most $\binom{b^2}{2} p^2 < \frac{b^4}{2} \cdot \frac{d^2}{b^2 k^2} = \frac{b^2 d^2}{2 k^2}$. Each such pair adds at most $2$ vertices to $B_{\mathrm{multi}}(H)$, giving
$$\mathbb{E}[|B_{\mathrm{multi}}(H)|] \le 2 \binom{k}{2} \cdot \frac{b^2 d^2}{2 k^2} < \frac{1}{2} b^2 d^2.$$
Markov's inequality yields (2). $\square$

**Lemma 5.2 (High-Degree Block Removal in $\mathcal{G}(n, d/n)$ at $b = 3$).** *Let $n = 3k$, $G \sim \mathcal{G}(n, d/n)$, and let $\Delta \ge 3d$ be an integer satisfying $(\Delta / (3ed))^\Delta = o(k)$. Set $t := \left\lceil 2ek \left(\frac{3ed}{\Delta}\right)^\Delta \right\rceil$. Then with probability at least $1 - 2^{-t} = 1 - o(1)$, there exists a set $B_{\mathrm{deg}} \subseteq [k]$ of size at most $t$ such that $H[[k] \setminus B_{\mathrm{deg}}]$ has maximum degree at most $\Delta - 1$.*

*Proof.* Scan blocks $1, 2, \dots, k$ in fixed order, greedily adding a block $i$ to $B_{\mathrm{deg}}$ if its degree in the remaining multigraph (after removing previously added blocks) is at least $\Delta$. Clearly $H[[k] \setminus B_{\mathrm{deg}}]$ has maximum degree $\le \Delta - 1$. If $|B_{\mathrm{deg}}| \ge t$, then there exist indices $1 \le i_1 < i_2 < \cdots < i_t \le k$ such that for each $j \in [t]$, the set $E_j$ of potential inter-block edges of $G$ between $V_{i_j}$ and $\bigcup_{r \in [k] \setminus \{i_1, \dots, i_j\}} V_r$ contains at least $\Delta$ edges of $G$. Crucially, for any $j_1 < j_2$, every potential edge between $V_{i_{j_1}}$ and $V_{i_{j_2}}$ belongs to $E_{j_1}$ and not to $E_{j_2}$; hence $E_1, \dots, E_t$ are **pairwise disjoint** sets of potential edges, each of size at most $3(n - 3) < 3n$. Consequently, the events $\{|E(G) \cap E_j| \ge \Delta\}$ ($j \in [t]$) are mutually independent, each of probability at most $\binom{3n}{\Delta} (d/n)^\Delta \le (3ed / \Delta)^\Delta$. By a union bound over all $\binom{k}{t}$ subsets $\{i_1 < \dots < i_t\}$,
$$\Pr[|B_{\mathrm{deg}}| \ge t] \le \binom{k}{t} \left(\frac{3ed}{\Delta}\right)^{\Delta t} \le \left(\frac{ek}{t} \left(\frac{3ed}{\Delta}\right)^\Delta\right)^t \le 2^{-t}.$$
Since $(\Delta / (3ed))^\Delta = o(k)$, we have $t \to \infty$ and $2^{-t} = o(1)$. $\square$

### 5.2 Random $d$-Regular Graphs $\mathcal{G}_{n, d}$

**Lemma 5.3 (Block Multigraph Sparsity and $|B_{\mathrm{multi}}|$ in $\mathcal{G}_{n, d}$).** *Fix integers $b \ge 3$ and $k \ge 2$ with $n = bk$ and $dn$ even, and let $G \sim \mathcal{G}_{n, d}$ with $d \ge 2$ and $d = o(n^{1/3})$. Let $\varepsilon \in (0, 1/2)$, set $D_0 := bd$, $B_{\mathrm{reg}} := e^{1/\varepsilon} (e D_0)^{1 + 1/\varepsilon}$, and $\ell := \lfloor k / (2 B_{\mathrm{reg}}) \rfloor$. Assume $(b^2 d^2 + \varepsilon^{-2}) B_{\mathrm{reg}} e^{d^2/4} = o(k)$ and $\varepsilon \sqrt{k / B_{\mathrm{reg}}} - \frac{d^2}{4\ln 2} - \log_2(1/\varepsilon) \to \infty$ as $k \to \infty$. Then a.a.s.:*
1. *$H$ is $(\ell, \varepsilon)$-sparse; and*
2. *$|B_{\mathrm{multi}}(H)| \le \ell / 30$.*

*Proof.* Sample $G_M$ from the configuration model $\mathcal{M}_{dn}$ (uniform perfect matching on $dn$ half-edges grouped into $n$ vertex cells of size $d$). Merging the $b$ vertex cells in each block $V_i$ produces $k$ block super-cells $C_1, \dots, C_k$ of size $D_0 = bd$, so the block quotient multigraph $H_M$ (with intra-block self-loops omitted) is distributed as a random $D_0$-regular configuration-model multigraph on $k$ vertices (with self-loops deleted). By McKay–Wormald (`MW91`, `Wormald99`), for $d = o(n^{1/3})$ the probability that $G_M$ is a simple graph satisfies
$$\Pr_{M \sim \mathcal{M}_{dn}}[G_M \text{ is simple}] = \exp\!\left(-\frac{d^2 - 1}{4} - \frac{d^3}{12n} + O\!\left(\frac{d^2}{n}\right)\right) = \exp\!\left(-\frac{d^2 - 1}{4} + o(1)\right) \ge e^{-d^2 / 4}$$
for all sufficiently large $n$. Thus for any event $\mathcal{E}$, $\Pr_{G \sim \mathcal{G}_{n, d}}[\neg \mathcal{E}] \le e^{d^2/4} \Pr_{M \sim \mathcal{M}_{dn}}[\neg \mathcal{E}]$.

*(1) Sparsity in $\mathcal{M}_{D_0 k}$:* For $s = 1$, $|E_{H_M}(U)| = 0$. Fix $s \in [2, \ell]$ (noting $\ell \le k/2$ since $B_{\mathrm{reg}} \ge 1$) and $m := \lceil (1+\varepsilon)s \rceil$. Note $2m \le 2(\frac{3}{2}s + 1) \le 4s \le D_0 s \le \frac{1}{2} D_0 k$ (since $D_0 = bd \ge 6$). For a fixed $U \subseteq [k]$ of size $s$ (containing $D_0 s$ half-edges), every matching $M$ with $|E_{H_M}(U)| \ge m$ contains a set of $m$ disjoint unordered pairs of half-edges inside $U$. There are at most $\frac{1}{m!} \binom{D_0 s}{2}^m \le \frac{1}{m!} \bigl(\frac{D_0^2 s^2}{2}\bigr)^m$ such sets of $m$ disjoint pairs, and any specific set of $m$ disjoint pairs appears in $M$ with exact probability
$$\frac{(D_0 k - 2m - 1)!!}{(D_0 k - 1)!!} = \prod_{j=0}^{m-1} \frac{1}{D_0 k - 2j - 1} \le \left(\frac{1}{D_0 k - 2m}\right)^m \le \left(\frac{2}{D_0 k}\right)^m.$$
Using $m! \ge (m/e)^m$,
$$\Pr_{M \sim \mathcal{M}_{D_0 k}}[|E_{H_M}(U)| \ge m] \le \frac{1}{m!} \left(\frac{D_0 s^2}{k}\right)^m \le \left(\frac{e D_0 s^2}{m k}\right)^m.$$
Summing over $\binom{k}{s} \le (ek/s)^s$ sets $U$ and using $m/s \ge 1$, $s/(m-s) \le 1/\varepsilon$, $m/(m-s) \le 1 + 1/\varepsilon$:
$$P_s^{\mathrm{reg}} \le \left(\frac{ek}{s}\right)^s \left(\frac{e D_0 s}{k}\right)^m = e^s (e D_0)^m \left(\frac{s}{k}\right)^{m-s} \le \left(\frac{B_{\mathrm{reg}} s}{k}\right)^{\lceil \varepsilon s \rceil}.$$
Splitting the sum $\sum_{s=2}^\ell P_s^{\mathrm{reg}}$ at $s_1 = \lfloor 2/\varepsilon \rfloor$ and $s_2 = \lfloor \sqrt{k / B_{\mathrm{reg}}} \rfloor$ exactly as in Lemma 5.1 and multiplying by $e^{d^2/4}$ gives
$$\Pr_{G \sim \mathcal{G}_{n, d}}[H \text{ not } (\ell, \varepsilon)\text{-sparse}] \le e^{d^2/4} \left( \frac{4 B_{\mathrm{reg}}}{\varepsilon^2 k} + \frac{B_{\mathrm{reg}}}{k} + \frac{2^{-\varepsilon s_2}}{1 - 2^{-\varepsilon}} \right) = o(1)$$
since $e^{d^2/4} \cdot \varepsilon^{-1} 2^{-\varepsilon s_2} = O\bigl(2^{-\varepsilon\sqrt{k/B_{\mathrm{reg}}} + d^2/(4\ln 2) + \log_2(1/\varepsilon)}\bigr) = o(1)$.

*(2) $|B_{\mathrm{multi}}(H)|$ in $\mathcal{M}_{D_0 k}$:* For any fixed pair of blocks $i \neq j$, there are at most $\frac{1}{2} D_0^4$ ways to choose $2$ disjoint pairs of half-edges between $C_i$ and $C_j$, each occurring in $M$ with probability $\frac{1}{(D_0 k - 1)(D_0 k - 3)} \le \frac{2}{(D_0 k)^2}$ (valid for all $D_0 k \ge 8$, and here $D_0 k = b d k \ge 3 \cdot 2 \cdot 2 = 12$). Thus $\mathbb{E}_{M}[|B_{\mathrm{multi}}(H_M)|] \le 2 \binom{k}{2} \cdot \frac{1}{2} D_0^4 \cdot \frac{2}{(D_0 k)^2} < D_0^2 = b^2 d^2$. By Markov's inequality and conditioning on simplicity,
$$\Pr_{G \sim \mathcal{G}_{n, d}}\!\left[|B_{\mathrm{multi}}(H)| \ge \frac{\ell}{30}\right] \le e^{d^2/4} \cdot \frac{30 b^2 d^2}{\ell} = O\!\left(\frac{b^2 d^2 B_{\mathrm{reg}} e^{d^2/4}}{k}\right) = o(1),$$
since $(b^2 d^2 + \varepsilon^{-2}) B_{\mathrm{reg}} e^{d^2/4} = o(k)$. $\square$

### 5.3 Self-Contained Unsatisfiability Thresholds ($\alpha(G) < k$)

**Lemma 5.4 (Independence Number Upper Bounds).** *Let $H_e(\theta) := -\theta \ln \theta - (1-\theta)\ln(1-\theta)$.*
1. *For $G \sim \mathcal{G}(n, p)$ and $k \in [n]$:*
   - *If $p = d/n$ and $k = \lfloor n/3 \rfloor$ with $d \ge 12$, then $\alpha(G) < k$ a.a.s.*
   - *If $p = d/n$ and $k = \lfloor n/4 \rfloor$ with $d \ge 19$, then $\alpha(G) < k$ a.a.s.*
   - *For general $k \in [n]$, if $(k - 1) p > 2 \ln(e n / k) + \omega(1/k)$, then $\alpha(G) < k$ a.a.s. (In particular, for $p = d/n$ with $d \ge 3$ and $d = o(n)$, $\alpha(G) \le \frac{2\ln d + 3}{d} n$ a.a.s.)*
2. *For $G \sim \mathcal{G}_{n, d}$ ($dn$ even, $d = o(n^{1/3})$):*
   - *If $k = n/3$ and $d \ge 8$, then $\alpha(G) < n/3$ a.a.s.*
   - *If $k = n/4$ and $d \ge 14$, then $\alpha(G) < n/4$ a.a.s.*
   - *For general $k = \theta n$ ($\theta \in (0, 1/2)$), if $d \theta^2 > 2 H_e(\theta) + \omega\!\left(\frac{d^2 + \ln n}{n}\right)$, then $\alpha(G) < \theta n$ a.a.s. (In particular, for $d \ge 3$ with $d^3 = o(n \ln d)$—including all $d^2 \le \frac{1}{4}\ln n$—$\alpha(G) \le \frac{2\ln d + 3}{d} n$ a.a.s.)*

*Proof.*
*(1)* For $G \sim \mathcal{G}(n, p)$, using $\binom{n}{k} \le \exp(n H_e(k/n))$ (and $\binom{n}{k} \le (en/k)^k$) and $1 - p \le e^{-p}$:
$$\mathbb{E}[\#\text{IS of size } k] = \binom{n}{k} (1 - p)^{\binom{k}{2}} \le \exp\!\left(k \left(\ln\frac{en}{k} - \frac{(k-1)p}{2}\right)\right).$$
When $(k - 1)p > 2\ln(en/k) + \omega(1/k)$, this expectation is $o(1)$. Using the sharper binomial bound $\binom{n}{k} \le e^{n H_e(k/n)}$ for $k = \lfloor \theta n \rfloor = \theta n - O(1)$ with $p = d/n$ gives $\mathbb{E}[\#\text{IS of size } k] \le \exp\!\bigl(n(H_e(\theta) - \frac{d \theta^2}{2}) + O(d)\bigr)$. Numerically, $H_e(1/3) = 0.636514\ldots < \frac{12}{18} = 0.666666\ldots$ (so $d \ge 12$ suffices; when $d$ grows, $d = o(n)$ or $k$-bound applies, and $n(H_e(1/3) - d/18) + O(d) \to -\infty$ for all $d \ge 12$ since $d/18$ dominates $O(d/n)$ for large $n$) and $H_e(1/4) = 0.562335\ldots < \frac{19}{32} = 0.59375$ (so $d \ge 19$ suffices for all $d \ge 19$ and large $n$). For $k = \lceil \frac{2\ln d + 3}{d} n \rceil$ with $d \ge 3$ and $d = o(n)$: $\ln(en/k) \le 1 + \ln d - \ln(2\ln d + 3) < \ln d$, whereas $\frac{(k-1)p}{2} \ge \ln d + \frac{3}{2} - \frac{d}{2n}$, so for large $n$ the exponent is $\le -\frac{1}{4} k \to -\infty$.

*(2)* In the configuration model $\mathcal{M}_{dn}$, a fixed set $I$ of size $k = \theta n$ ($\theta < 1/2$) is an independent set iff all $dk$ half-edges of $I$ match into the $d(n-k)$ half-edges of $V \setminus I$, which occurs with exact probability
$$q(n, d, \theta) = \frac{(d(1-\theta)n)!}{(d(1-2\theta)n)!} \cdot \frac{(d(1-2\theta)n - 1)!!}{(dn - 1)!!}.$$
By Stirling's formula ($\ln(m!) = m\ln m - m + O(\ln m)$ and $\ln((2m-1)!!) = \ln\frac{(2m)!}{2^m m!} = m\ln(2m) - m + O(1)$),
$$\frac{1}{n} \ln\!\left(\binom{n}{\theta n} q(n, d, \theta)\right) = H_e(\theta) + d \cdot f(\theta) + O\!\left(\frac{\ln(dn)}{n}\right), \qquad f(\theta) := (1-\theta)\ln(1-\theta) - \frac{1-2\theta}{2}\ln(1-2\theta).$$
Since $d = o(n^{1/3})$, multiplying by McKay–Wormald's conditioning factor $e^{d^2/4}$ yields $\Pr_{\mathcal{G}_{n,d}}[\alpha(G) \ge \theta n] \le \exp\!\bigl(n(H_e(\theta) + d f(\theta)) + d^2/4 + O(\ln(dn))\bigr)$.
- At $\theta = 1/3$: $f(1/3) = \frac{2}{3}\ln(2/3) - \frac{1}{6}\ln(1/3) = -0.087208\ldots$, so $H_e(1/3) + 8 f(1/3) < -0.061 < 0$ ($d \ge 8$ suffices).
- At $\theta = 1/4$: $f(1/4) = \frac{3}{4}\ln(3/4) + \frac{1}{4}\ln 2 = -0.042475\ldots$, so $H_e(1/4) + 14 f(1/4) < -0.032 < 0$ ($d \ge 14$ suffices).
- For general $\theta \in (0, 1/2)$, the convergent power series $(1-x)\ln(1-x) = -x + \sum_{m=2}^\infty \frac{x^m}{m(m-1)}$ gives
  $$f(\theta) = -\sum_{m=2}^\infty \frac{2^{m-1} - 1}{m(m-1)} \theta^m \le -\frac{\theta^2}{2},$$
  since every term is negative and the $m = 2$ term is $-\theta^2/2$. Hence $d \theta^2 > 2 H_e(\theta) + \omega\!\left(\frac{d^2 + \ln n}{n}\right)$ forces $\alpha(G) < \theta n$ a.a.s.; taking $k = \lceil \frac{2\ln d + 3}{d} n \rceil$ gives $n(H_e(\theta) - d\theta^2/2) \le -\frac{1}{2} k = -\Omega(\frac{n\ln d}{d})$, which dominates $d^2/4 + O(\ln(dn))$ whenever $d^3 = o(n \ln d)$. $\square$

### 5.4 Proofs of Theorems 3 and 4

*Proof of Theorem 3.*
- **Part (1) ($\mathcal{G}(n, d/n)$ at $k = n/3$, $d \ge 12$, $d^4 \ln d = o(\ln n)$):**
  Set $b = 3$, $\Delta := \lceil (20 d)^4 \rceil$, and $\varepsilon := \frac{1}{3\Delta}$. By Lemma 5.4(1), $\alpha(G) < n/3$ a.a.s. By Lemma 5.1, with $A = \frac{3ed}{2(1+\varepsilon)} < \frac{3ed}{2}$:
  $$B = e^{3\Delta} A^{3\Delta + 1} \le \frac{3ed}{2} \left(\frac{3 e^2 d}{2}\right)^{3\Delta} \le d^{O(d^4)}.$$
  Since $d^4 \ln d = o(\ln n)$, we have $B = n^{o(1)}$ and $\log_2(1/\varepsilon) = O(\log d) = o(\log n)$, so $B / (\varepsilon^2 k) \to 0$ and $\varepsilon \sqrt{k / B} - \log_2(1/\varepsilon) \to \infty$. Thus by Lemma 5.1(1), $H$ is a.a.s. $(\ell, \frac{1}{3\Delta})$-sparse with $\ell = \lfloor k / (2B) \rfloor \ge d^{-C_1 d^4} n$.
  By Lemma 5.2, since $(\Delta / (3ed))^\Delta = n^{o(1)} = o(k)$, a.a.s. there exists $B_{\mathrm{deg}}$ of size at most $t = \lceil 2ek (3ed/\Delta)^\Delta \rceil$ such that $\Delta(H[[k] \setminus B_{\mathrm{deg}}]) \le \Delta - 1$. Compare $t$ with $\ell / 30$: since $\Delta \ge (20 d)^4$ and
  $$\frac{\Delta}{3ed \cdot (3 e^2 d / 2)^3} \ge \frac{20^4}{81 e^7 / 8} \approx 14.41 > 10,$$
  we have $t \le \frac{\ell}{30}$ for all $d \ge 12$ and sufficiently large $n$. Moreover, by Lemma 5.1(2), $\Pr[|B_{\mathrm{multi}}(H)| \ge \ell/30] \le \frac{135 d^2}{\ell} = o(1)$.
  Setting $T_\Delta := B_{\mathrm{deg}} \cup B_{\mathrm{multi}}(H)$ gives $|T_\Delta| \le \ell / 15$ a.a.s. Applying Theorem 2 yields
  $$\mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, n/3) \vdash \bot) > \left\lfloor \frac{\ell}{10} \right\rfloor - \frac{\ell}{15} \ge \frac{\ell}{30} - 1 \ge d^{-C d^4} n$$
  for a universal constant $C > 0$. Since $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, n/3)$ has $n$ variables and width $3$, the `IPS99` size–degree relation gives $S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, n/3) \vdash \bot) \ge \exp\!\bigl(\Omega(D^2 / n)\bigr) \ge \exp\!\bigl(d^{-2 C d^4} n\bigr)$. By Propositions 4.1, 4.2, and 4.3, the identical asymptotic degree and PCR size lower bounds transfer to $\mathrm{IS}_{\mathrm{map}}(G, n/3)$, $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, n/3)$, $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, n/3)$, and the corresponding Vertex Cover formulas $\mathrm{VC}(G, 2n/3)$.

- **Part (2) ($\mathcal{G}_{n, d}$ at $k = n/3$, $d \ge 8$, $d^2 \le \frac{1}{4}\ln n$):**
  Every block $V_i$ has degree at most $3d$ in $H$, so setting $\Delta := 3d + 1$ gives $B_{\mathrm{deg}} = \emptyset$ and $T_\Delta = B_{\mathrm{multi}}(H)$. Set $\varepsilon := \frac{1}{3\Delta} = \frac{1}{9d + 3}$. Then $d = o(n^{1/3})$, $B_{\mathrm{reg}} = e^{9d+3} (3ed)^{9d+4} = d^{O(d)} = n^{o(1)}$ (since $d \ln d = o(\ln n)$ follows from $d^2 \le \frac{1}{4}\ln n$), and $e^{d^2/4} \le n^{1/16}$, so $(9 d^2 + \varepsilon^{-2}) B_{\mathrm{reg}} e^{d^2/4} / k \le n^{-15/16 + o(1)} \to 0$ and $\varepsilon \sqrt{k / B_{\mathrm{reg}}} \ge n^{1/2 - o(1)} \gg \frac{d^2}{4\ln 2} + \log_2(1/\varepsilon)$. By Lemma 5.3 and Lemma 5.4(2), a.a.s. $\alpha(G) < n/3$, $H$ is $(\ell, \frac{1}{3\Delta})$-sparse with $\ell = \lfloor k/(2 B_{\mathrm{reg}}) \rfloor \ge d^{-C_2 d} n$, and $|B_{\mathrm{multi}}(H)| \le \ell / 30$. Applying Theorem 2, `IPS99`, and Propositions 4.1–4.3 yields PC/PCR degree $\ge d^{-C d} n$ and PCR size $\ge \exp(d^{-2 C d} n)$ for all the encodings.

- **Part (3) (Vertex Cover $(3/2 - o(1))$-Inapproximability):** Immediate from Lemma 5.4 ($\tau(G) = n - \alpha(G) \ge (1 - \frac{2\ln d + 3}{d}) n$ a.a.s.) and Parts (1)–(2) (refuting $\tau(G) \le \frac{2}{3} n$ requires PCR size $2^{\Omega_d(n)}$). $\square$

*Proof of Theorem 4.*
Fix $\varepsilon \in (0, 1/3)$ and set $\beta := 1 + 1/\varepsilon > 4$ and $C_\varepsilon = 4 + 3\lceil (1+\varepsilon)/(1-3\varepsilon) \rceil$.
- **Part (1):** Fix any subset $S \subseteq V(G)$ of size $4k$ partitioned into $k$ blocks of size $4$. The induced subgraph $G' := G[S]$ is distributed as $\mathcal{G}(4k, p) = \mathcal{G}(4k, d' / (4k))$ with $d' = 4kp \ge 19$. By Lemma 5.4(1), a.a.s. $\alpha(G) < k$ (and $\alpha(G') < k$). Apply Lemma 5.1 to $G'$ with $b = 4$ and average degree $d'$: $B = \Theta_\varepsilon((d')^\beta)$ and $\ell = \lfloor k / (2B) \rfloor = \Theta_\varepsilon(k / (d')^\beta)$. Since $(d')^{\beta + 2} = o(k)$ and $\varepsilon$ is constant, we have $B / (\varepsilon^2 k) = O_\varepsilon((d')^\beta / k) \to 0$, $\varepsilon \sqrt{k / B} - \log_2(1/\varepsilon) \to \infty$, and $\Pr[|B_{\mathrm{multi}}(H')| \ge \ell / (2 C_\varepsilon)] = O_\varepsilon((d')^2 / \ell) = O_\varepsilon((d')^{\beta + 2} / k) \to 0$. Thus a.a.s. Theorem 1 yields
  $$D := \mathrm{Deg}_{\mathrm{PC}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G', k) \vdash \bot) > \left\lfloor \frac{\ell}{C_\varepsilon} \right\rfloor - \frac{\ell}{2 C_\varepsilon} = \Omega_\varepsilon\!\left(\frac{k}{(d')^\beta}\right).$$
  Since $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G', k)$ has $4k$ variables and width $4$, `IPS99` gives $S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G', k) \vdash \bot) = \exp\!\bigl(\Omega_\varepsilon(D^2 / (4k))\bigr) = \exp\!\bigl(\Omega_\varepsilon(k / (d')^{2\beta})\bigr)$. By Proposition 4.1, the same lower bounds hold for $\mathrm{IS}_{\mathrm{map}}(G, k)$.
- **Part (2):** Given $\delta > 0$, pick constant $\varepsilon \in (0, 1/3)$ so that $\beta = 1 + 1/\varepsilon \le 4 + \delta$. Set $k = \lfloor n/4 \rfloor$ and $p = d/n$ with $19 \le d \le n^{1/8 - \delta}$. Fix any $4k$-vertex set $S \subseteq V(G)$; then $G' = G[S] \sim \mathcal{G}(4k, d'/(4k))$ with $d' = 4kp = d(1 - O(1/n)) \ge 1$ (for large $n$). By Lemma 5.4(1)'s sharper $H_e(1/4)$ bound, a.a.s. $\alpha(G) < \lfloor n/4 \rfloor$ for all $d \ge 19$; moreover, for $d \in [19, 21]$ we have $\frac{3\ln d}{d} > \frac{1}{4}$ (so $\alpha(G) < n/4 < \frac{3\ln d}{d}n$), while for $d \ge 21$ we have $2\ln d + 3 < 3\ln d$ (so Lemma 5.4(1) gives $\alpha(G) \le \frac{2\ln d + 3}{d}n < \frac{3\ln d}{d}n$). Applying Lemma 5.1 directly to $G'$ with $b = 4$ and $d' = \Theta(d)$ (since $(d')^{\beta + 2} \le O(n^{(6+\delta)(1/8-\delta)}) = o(k)$) and repeating the identical Theorem 1 + `IPS99` + Proposition 4.1 derivation yields PC/PCR degree $\Omega_\delta(n / d^{4+\delta})$ and PCR size $\exp(\Omega_\delta(n / d^{8+2\delta})) = \exp(n^{\Omega(\delta)})$.
- **Part (3):** Immediate specialization of Part (1): for $p = n^{-\gamma}$ and $k = \lceil 3 n^\gamma \ln n \rceil$, we have $d' = 12 \ln n + o(1) \ge 19$ (for large $n$), $(k - 1)p = 3\ln n - o(1) > 2(1 - \gamma)\ln n + O(1) = 2\ln(en/k) + \omega(1/k)$, and $(d')^{\beta + 2} = O((\ln n)^{\beta + 2}) = o(n^\gamma \ln n)$.
- **Part (4) ($\mathcal{G}_{n, d}$ at $k = n/4$):** Apply Lemma 5.3 with $b = 4$, fixed $\varepsilon \in (0, 1/3)$, so $d = o(n^{1/3})$ and $B_{\mathrm{reg}} = \Theta_\varepsilon(d^\beta)$. Since $d^2 \le \frac{1}{4}\ln n$, we have $e^{d^2/4} \le n^{1/16}$, $(16 d^2 + \varepsilon^{-2}) B_{\mathrm{reg}} e^{d^2/4} / k \to 0$, and $\varepsilon\sqrt{k/B_{\mathrm{reg}}} - \frac{d^2}{4\ln 2} - \log_2(1/\varepsilon) \to \infty$. By Lemma 5.3 and Lemma 5.4(2), a.a.s. $\alpha(G) < n/4$, $H$ is $(\ell, \varepsilon)$-sparse with $\ell = \Omega_\varepsilon(n / d^\beta)$, and $|B_{\mathrm{multi}}(H)| \le \ell / (2 C_\varepsilon)$ (from Markov's bound $O(d^2 e^{d^2/4} / \ell) = o(1)$). Theorem 1, `IPS99`, and Proposition 4.1 complete the proof. $\square$

---

## 6. Worst-Case Bounded-Degree Graphs via Line Graphs $G = L(B)$ (Theorem 5)

Let $B = (U \dot\cup W, E_B)$ be a bipartite graph with $|U| = k$ left vertices (*pigeons*), $|W| = m < k$ right vertices (*holes*), left degree $3$, and right degree at most $\Delta_R = O(1)$. Recall that the graph functional pigeonhole principle $\mathrm{G\text{-}FPHP}(B)$ over variables $\{p_{u, w} : (u, w) \in E_B\}$ consists of:
- Pigeon clauses: $\bigvee_{w \in N_B(u)} p_{u, w}$ ($u \in U$),
- Functionality clauses: $\neg p_{u, w} \vee \neg p_{u, w'}$ ($u \in U$, $w \neq w' \in N_B(u)$),
- Hole clauses: $\neg p_{u, w} \vee \neg p_{u', w}$ ($w \in W$, $u \neq u' \in N_B(w)$).

Let $G = L(B)$ be the **line graph** of $B$: vertex set $V(G) = E_B$ ($n = |V(G)| = 3k$), where two edges $e, e' \in E_B$ are adjacent in $L(B)$ iff they share an endpoint in $U \cup W$. Partition $V(G)$ into $k$ disjoint blocks of size $3$, one per pigeon: $V_u := \{(u, w) : w \in N_B(u)\}$ for $u \in U$.

*Proof of Theorem 5.*
1. **Graph properties:** $L(B)$ has $n = 3k$ vertices and maximum degree $\Delta(L(B)) \le (3 - 1) + (\Delta_R - 1) = \Delta_R + 1 = O(1)$. An independent set in $L(B)$ is a matching in $B$, which has size at most $|W| = m$; hence $\alpha(L(B)) \le m < k$.
2. **Syntactic identity:** Under the bijection $x_{(u, w)} \leftrightarrow p_{u, w}$, the block clauses $\bigvee_{e \in V_u} x_e$ are the pigeon clauses; the intra-block edge/functionality clauses (edges sharing $u \in U$) are the functionality clauses; and the inter-block edge clauses (edges sharing $w \in W$) are the hole clauses. Thus $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(L(B), k)$ is **syntactically identical** to $\mathrm{G\text{-}FPHP}(B)$.
3. **PC/PCR lower bounds:** Let $B$ be an $(s, \delta)$-boundary expander (every $I \subseteq U$ with $|I| \le s$ has at least $\delta |I|$ unique neighbours in $W$, with constant $\delta > 0$). For any rational ratio $k/m = C > 1$ with $3C \in \mathbb{N}$ (e.g., any integer $C \ge 2$), a standard $(3, 3C)$-regular bipartite configuration model on $k$ left and $m = k/C$ right vertices produces with positive probability a simple left-degree-$3$, right-degree-$3C$ bipartite graph $B$ that is an $(s, \delta)$-boundary expander with $s = \Omega_C(k)$ and $\delta = 1/4$: any $I \subseteq U$ of size $t \le c_C k$ having $u < \frac{1}{4} t$ unique neighbours satisfies $|N_B(I)| \le u + \frac{3t - u}{2} < \frac{13}{8} t$, so all $3t$ half-edges of $I$ match into some $J \subseteq W$ of size $r := \lfloor \frac{13}{8} t \rfloor$, giving union bound $\sum_{t=1}^{c_C k} \binom{k}{t}\binom{m}{r} \prod_{j=0}^{3t-1} \frac{3Cr - j}{3k - j} \le \sum_{t=1}^{c_C k} O_C(1)^t (t/k)^{3t - t - r} \le \sum_{t=1}^{c_C k} (O_C(1) (t/k)^{3/8})^t = o(1)$ for sufficiently small constant $c_C > 0$, while simplicity holds with probability $\Omega_C(1)$ (`BC78`). By Mikša–Nordström (`MN15`, `arXiv:1505.01358v1` Theorems 4.9–4.10; *J. ACM* 2024 Corollary 4.13), $\mathrm{Deg}_{\mathrm{PC}}(\mathrm{G\text{-}FPHP}(B) \vdash \bot) = \Omega(\delta s)$ over every field $\mathbb{F}$. By `IPS99` (with $3k$ variables and width $3$), $S_{\mathrm{PCR}}(\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(L(B), k) \vdash \bot) = \exp(\Omega(\delta^2 s^2 / k))$. By Propositions 4.1, 4.2, and 4.3, the same degree and PCR size bounds hold for $\mathrm{IS}_{\mathrm{map}}(L(B), k)$, $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(L(B), k)$, $\mathrm{IS}_{\mathrm{cnt}}^{=}(L(B), k)$, and $\mathrm{VC}(L(B), 2k)$. (Note that $L(B)$ has clique cover number $\le m$, so $\mathrm{IS}_{\mathrm{block}}^{\mathrm{alg}}(L(B), k)$ admits polynomial-size Cutting Planes and degree-$2$ Sum-of-Squares refutations — degree-$3$ for $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(L(B), k)$ due to its degree-$3$ block axioms — paralleling the separation observed for $k$-colouring in `LN17`.) $\square$

---

## 7. Verification Summary and Scope Limitations

### 7.1 Mechanical Verification (`verify.py`)

Running `.venv/bin/python -B -W error -u targets/miksa-1505.01358-pc-bis07-indset/verify.py` executes seven pure-stdlib exact-arithmetic test suites (Suites 0–6) and outputs `PASS`:
0. **AST purity self-audit:** Confirms pure Python standard library only, zero `float`/`complex`, zero `ast.Div` (`/`), and zero negative `ast.Pow`.
1. **Closure uniqueness (Lemma 3.2):** Exhaustively verifies all subset intersections for $2$-, $3$-, $4$-hop paths/cycles and all $8$ cases of a lasso.
2. **Exact algebraic pseudo-reduction (Lemmas 2.1, 2.3, 3.1–3.6):** Cross-checks our exact RREF ideal reduction against an independent pure-Python Buchberger Gröbner basis over $\mathbb{F}_3$ ($78/78$ quadratic monomials match identically), then constructs the full pseudo-reduction operator $\widetilde{R}(m) = R_{\langle S(m) \rangle}(m)$ over **four fields** ($\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{Q}$) for both **$b = 3$** (with lassos and a multi-edge in $B_{\mathrm{multi}}$) and **$b = 4$** (no lassos, with a multi-edge in $B_{\mathrm{multi}}$), verifying $\widetilde{R}(1) = 1$, $\widetilde{R}(p) = 0$ for all algebraic and CNF axioms, and $\widetilde{R}(xm) = \widetilde{R}(x\widetilde{R}(m))$ across all $600$ variable–monomial pairs in each regime.
3. **Random sparse graph stress test (Lemmas 3.4 & 3.5):** Tests both the $b = 3$ star-contraction/relabeling extension and the $b = 4$ list-peeling extension on random nested closures via exact integer sampling (including nontrivial closure growth and multi-edges inside $W$), passing 100% of sparse trials.
4. **Sequential counting literal substitution (Proposition 4.2):** Verifies clause-by-clause that both $\mathrm{IS}_{\mathrm{cnt}}^{\ge}(G, n/3)$ and $\mathrm{IS}_{\mathrm{cnt}}^{=}(G, n/3)$ transform under $\sigma$ solely into tautologies and (exact or weakened) axioms of $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(G, n/3)$, and verifies the exact $10$-monomial degree-$3$ PCR tautology derivation.
5. **Line-graph FPHP identity (Theorem 5):** Verifies exact syntactic equality of clause sets for $\mathrm{IS}_{\mathrm{block}}^{\mathrm{CNF}}(L(B), k)$ and $\mathrm{G\text{-}FPHP}(B)$.
6. **Exact rational interval inequalities (Lemmas 3.3, 5.1–5.4, Theorem 3):** Verifies in exact `Fraction` interval arithmetic all closure-size inequalities, unsatisfiability thresholds ($d \ge 12, 19$ for $\mathcal{G}(n, d/n)$ and $d \ge 8, 14$ for $\mathcal{G}_{n, d}$), $f(\theta) \le -\theta^2/2$, and the $\Delta = (20d)^4$ margin.

### 7.2 What Is Not Established

- This document is a written proof with mechanical verification of its finite algebraic/combinatorial components (`verify.py`); it has not been formally mechanized in Lean or externally peer-reviewed.
- Theorem 4 requires $p \ll k^{-7/8}$ (sparse independent set / dense clique regime); proving PC/PCR size lower bounds for the *dense* independent-set / *sparse* $k$-clique regime $G \sim \mathcal{G}(n, 1/2)$ with $k = O(\log n)$ (or $k = n^{c}$ at edge density $p_{\mathrm{clique}} = n^{-2/(k-1)}$) remains open.
- For $\mathrm{IS}_{\mathrm{cnt}}(G, k)$ at $k = n/4$ ($b = 4$) with polynomial average degree $d = n^{\delta}$, our degree-1 linear substitution $c_{(r,2), r} \mapsto x_{r,1} + x_{r,2}$ yields PC degree $\Omega_\varepsilon(n / d^{4+\varepsilon})$, whereas transferring PCR *size* without blowup via Proposition 4.2 uses $b = 3$ (Theorem 3, covering constant $d \ge 12$ up to $d^4 \ln d = o(\ln n)$ for $\mathcal{G}(n, d/n)$ and $d^2 \le \frac{1}{4}\ln n$ for $\mathcal{G}_{n, d}$).
- For $\mathrm{IS}_{\mathrm{cnt}}(G, k)$, Proposition 4.2 applies to the standard sequential unary counter encodings $\mathrm{IS}_{\mathrm{cnt}}^{\ge}, \mathrm{IS}_{\mathrm{cnt}}^{=}$ (and block-aligned counting circuits); arbitrary non-aligned binary adder circuits (Extended Resolution strength) are outside the scope of `BIS07` and of this proof.
