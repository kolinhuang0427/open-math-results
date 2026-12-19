# `#P`-Hardness of the Sign and Inapproximability of the Tutte Polynomial on the Half-Line $x < -1, y = 1$

## 1. Main Theorem

Fix any rational number $x < -1$. Write $x = -a/b$ with integers $a > b \ge 1$ and $\gcd(a, b) = 1$, and put $r = -x = a/b > 1$ and $w = x - 1 = -(a+b)/b < -2$.

Recall the forest-polynomial specialization of the Tutte polynomial at $y = 1$: for any finite graph $G = (V, E)$ with $c(G)$ connected components and rank $r(G) = |V| - c(G)$,
$$
T(G; x, 1) \;=\; \sum_{\substack{F \subseteq E \\ F\text{ acyclic}}} (x - 1)^{c(F) - c(G)} \;=\; P_G(w),
$$
where for any graph $G$ we define the **univariate forest polynomial**
$$
P_G(z) \;:=\; T(G; 1 + z, 1) \;=\; \sum_{\substack{F \subseteq E(G) \\ F\text{ acyclic}}} z^{c(F) - c(G)} \;\in\; \mathbb{Z}[z].
$$
Note that $\deg P_G \le r(G) \le |V(G)| - 1$, $P_G(1) = T(G; 2, 1)$ is the exact number of forests (acyclic edge subsets) of $G$, and the constant term $P_G(0) \ge 1$ is the number of maximal forests of $G$.

Define `Sign-Real-NonzeroTutte(x, 1)` (following Goldberg–Jerrum `arXiv:1409.5627v4`, and strictly easier than `Sign-Tutte(x, 1)` of `arXiv:1202.0313v5` and than any constant-relative-error approximation or FPRAS for $T(G; x, 1)$) as: given a graph $G$, output `"T(G; x, 1) >= 0"` or `"T(G; x, 1) <= 0"` (at least one correct statement; if $T(G; x, 1) \ne 0$, the strict sign is uniquely determined).

> **Theorem 1.** For every fixed rational $x < -1$:
> 1. `Sign-Real-NonzeroTutte(x, 1)` (and hence `Sign-Tutte(x, 1)`) is **$\#\mathrm{P}$-hard** under polynomial-time Turing reductions, **even restricted to simple planar graphs**.
> 2. There is **no FPRAS** (indeed, no randomized polynomial-time algorithm achieving any fixed relative error tolerance $\varepsilon \in (0, 1)$, even if allowed arbitrary output when $T(G; x, 1) = 0$) for evaluating $T(G; x, 1)$ on simple planar graphs unless $\mathrm{P}^{\#\mathrm{P}} = \mathrm{BPP}$ (equivalently $\#\mathrm{P} \subseteq \mathrm{FBPP}$), and in particular unless $\mathrm{RP} = \mathrm{NP}$.

*(Remark: This completely resolves the open half-line $x < -1, y = 1$ in Goldberg–Jerrum [I&C 206(7):908–929, 2008; `arXiv:cs/0605140v2`, L99–100 & L984], as well as the corresponding $y = 1$ sign-complexity question noted as unclear in Goldberg–Jerrum [SICOMP 43(6):1921–1952, 2014; `arXiv:1202.0313v5`, L834–840], strengthening the desired non-FPRASability from $\mathrm{RP} \ne \mathrm{NP}$ to $\mathrm{P}^{\#\mathrm{P}} \ne \mathrm{BPP}$ and restricting inputs to simple planar graphs. Note that `arXiv:cs/0605140v2` states the standard FPRAS specification $e^{-\varepsilon} f(x) \le z \le e^{\varepsilon} f(x)$ for positive $f$, which for signed $f(x) \ne 0$ reads $e^{-\varepsilon} \le z / f(x) \le e^{\varepsilon}$ with probability $\ge 3/4$; any output $z$ satisfying this inequality has the exact same strict sign as $f(x)$.)*

---

## 2. Two-Terminal Gadget Algebra at $y = 1$

Fix $x < -1$ and $w = x - 1 < -2$. For any finite graph $H$ with two distinct designated terminal vertices $s, t \in V(H)$, partition the forests (acyclic edge subsets) $F \subseteq E(H)$ into those connecting $s$ and $t$ (written $s \sim_F t$) and those disconnecting them ($s \not\sim_F t$), and define
$$
C_H \;:=\; \sum_{\substack{F \subseteq E(H)\text{ forest} \\ s \sim_F t}} w^{c(F) - 1},
\qquad
D_H \;:=\; \sum_{\substack{F \subseteq E(H)\text{ forest} \\ s \not\sim_F t}} w^{c(F) - 2}.
$$
When $D_H \ne 0$, define the gadget ratio $\alpha(H) := C_H / D_H \in \mathbb{Q}$.

**Lemma 1 (Elementary 2-terminal operations).**
1. **Path $S_L$ of length $L \ge 1$** (with endpoints $s, t$):
   $$C_{S_L} = 1, \qquad D_{S_L} = \frac{x^L - 1}{x - 1}.$$
   In particular, for every odd $L = 2j + 1 \ge 1$, since $x = -r < -1$,
   $$D_{S_L} = \frac{r^L + 1}{r + 1} > 0, \qquad \alpha(S_L) = \frac{r + 1}{r^L + 1} > 0.$$
2. **Parallel composition $H_1 \parallel H_2$** (identifying the terminals $s_1 = s_2 = s$ and $t_1 = t_2 = t$, with otherwise disjoint vertex sets):
   $$C_{H_1 \parallel H_2} = C_{H_1} D_{H_2} + D_{H_1} C_{H_2}, \qquad D_{H_1 \parallel H_2} = D_{H_1} D_{H_2}.$$
   Hence if $D_{H_1}, D_{H_2} \ne 0$, then $D_{H_1 \parallel H_2} \ne 0$ and $\alpha(H_1 \parallel H_2) = \alpha(H_1) + \alpha(H_2)$.
3. **Series composition with a single edge $B \circ K_2$** (taking a 2-terminal graph $(B, s, v_{\mathrm{mid}})$ and adding a new terminal $t$ with a single edge $e = v_{\mathrm{mid}} t$):
   $$C_{B \circ K_2} = C_B, \qquad D_{B \circ K_2} = x D_B + C_B.$$
   Hence if $D_B \ne 0$ and $x + \alpha(B) \ne 0$, then $D_{B \circ K_2} = (x + \alpha(B)) D_B \ne 0$ and
   $$\alpha(B \circ K_2) = \frac{\alpha(B)}{x + \alpha(B)}.$$

*Proof.*
(1) The unique forest of $S_L$ connecting $s$ and $t$ is all of $E(S_L)$, which has $c(F) = 1$, so $C_{S_L} = w^0 = 1$. The forests disconnecting $s$ and $t$ are precisely the proper subsets $F \subsetneq E(S_L)$; a subset of size $j$ has $c(F) = L + 1 - j$ components, so
$$D_{S_L} = \sum_{j=0}^{L-1} \binom{L}{j} w^{L - 1 - j} = w^{-1}\bigl((1 + w)^L - 1\bigr) = \frac{x^L - 1}{x - 1}.$$
For odd $L$ and $x = -r < -1$, $x^L - 1 = -(r^L + 1)$ and $x - 1 = -(r + 1)$, giving $D_{S_L} = (r^L + 1)/(r + 1) > 0$.

(2) A subset $F = F_1 \cup F_2$ is acyclic iff $F_1, F_2$ are acyclic and not both connect $s$ and $t$. If $s \not\sim_{F_1} t$ and $s \not\sim_{F_2} t$, then $s \not\sim_F t$ and $c(F) - 2 = (c(F_1) - 2) + (c(F_2) - 2)$, yielding $D_{H_1 \parallel H_2} = D_{H_1} D_{H_2}$. If $s \sim_{F_1} t$ and $s \not\sim_{F_2} t$, then $s \sim_F t$ and $c(F) - 1 = (c(F_1) - 1) + (c(F_2) - 2)$; summing symmetrically yields $C_{H_1 \parallel H_2} = C_{H_1} D_{H_2} + D_{H_1} C_{H_2}$.

(3) Write $H = B \circ K_2$ and consider $F = F_B \cup F_e$ with $F_e \subseteq \{e\}$. For $s \sim_F t$, we must have $s \sim_{F_B} v_{\mathrm{mid}}$ and $e \in F$, giving $c(F) = c(F_B)$ and $C_H = C_B$. For $s \not\sim_F t$, there are three disjoint cases:
- $e \notin F$ and $s \not\sim_{F_B} v_{\mathrm{mid}}$: $c(F) - 2 = (c(F_B) + 1) - 2 = (c(F_B) - 2) + 1$, contributing $w D_B$;
- $e \notin F$ and $s \sim_{F_B} v_{\mathrm{mid}}$: $c(F) - 2 = (c(F_B) + 1) - 2 = c(F_B) - 1$, contributing $C_B$;
- $e \in F$ and $s \not\sim_{F_B} v_{\mathrm{mid}}$: $c(F) - 2 = c(F_B) - 2$, contributing $D_B$.
Summing gives $D_H = (w + 1) D_B + C_B = x D_B + C_B$. $\square$

**Lemma 2 (Edge replacement and gluing identities).** Let $G = (V, E)$ be any finite graph (not necessarily connected) with rank $r(G) = |V| - c(G)$.
1. Let $K$ be a connected 2-terminal graph with $D_K \ne 0$ and $\gamma := \alpha(K) \ne 0$. Let $G^K$ be obtained by replacing every edge $e \in E$ by a fresh copy of $K$ (identifying $e$'s endpoints with $K$'s terminals). Setting $z := w / \gamma$,
   $$T(G^K; x, 1) \;=\; D_K^{|E|} \gamma^{r(G)} P_G(z).$$
2. Let $u, v \in V$ be distinct vertices in the **same connected component** of $G$ with $uv \notin E(G)$, and let $H$ be a connected 2-terminal graph with $D_H \ne 0$ and $\alpha := \alpha(H)$. Let $G^K \cup_{u,v} H$ be obtained by attaching a fresh copy of $H$ with terminals identified to $u$ and $v$. Then
   $$T(G^K \cup_{u,v} H; x, 1) \;=\; D_H D_K^{|E|} \gamma^{r(G)} \Bigl(P_G(z) + \frac{\alpha}{\gamma}\, P_{G/uv}(z)\Bigr),$$
   where $G/uv$ denotes the graph obtained by identifying $u$ and $v$ (retaining parallel edges and loops; note loops never belong to any forest and do not affect $P_{G/uv}$).

*Proof.*
(1) Since $K$ is connected, $c(G^K) = c(G)$. Any forest $F'$ of $G^K$ induces a unique subset $F \subseteq E$ consisting of those edges whose copy $K_e$ satisfies $u_e \sim_{F' \cap K_e} v_e$. Then $F'$ is acyclic iff $F$ is acyclic and each $F_e := F' \cap K_e$ is acyclic, and the total component count satisfies
$$c(F') - c(G^K) \;=\; \bigl(c(F) - c(G)\bigr) + \sum_{e \in F} (c(F_e) - 1) + \sum_{e \in E \setminus F} (c(F_e) - 2).$$
(Verify: removing all internal vertices of $K_e$ leaves $c(F)$ components on $V$; re-inserting $K_e$ adds $c(F_e) - 1$ new components when $u_e \sim_{F_e} v_e$, and adds $c(F_e) - 2$ new components when $u_e \not\sim_{F_e} v_e$.) Summing $w^{c(F') - c(G^K)}$ over all $(F_e)_{e \in E}$ compatible with $F$ yields $w^{c(F) - c(G)} C_K^{|F|} D_K^{|E| - |F|} = D_K^{|E|} \gamma^{|F|} w^{c(F) - c(G)}$. Since $F$ is acyclic, $|F| = |V| - c(F) = r(G) - (c(F) - c(G))$, so $\gamma^{|F|} w^{c(F) - c(G)} = \gamma^{r(G)} (w / \gamma)^{c(F) - c(G)}$. Summing over all forests $F$ of $G$ gives (1).

(2) Since $H$ is connected and $u, v$ lie in the same component of $G^K$, we have $c(G^K \cup_{u,v} H) = c(G^K) = c(G^K / uv)$ and $r(G/uv) = r(G) - 1$. A forest $F'$ of $G^K \cup_{u,v} H$ splits into $F_1 = F' \cap G^K$ and $F_H = F' \cap H$:
- If $u \not\sim_{F_H} v$, then $F_1$ ranges over all forests of $G^K$ with $c(F') - c(G^K) = (c(F_1) - c(G^K)) + (c(F_H) - 2)$, contributing $D_H T(G^K; x, 1)$.
- If $u \sim_{F_H} v$, then $F_1$ ranges over all forests of $G^K$ with $u \not\sim_{F_1} v$, which are in bijection with forests of $G^K / uv = (G/uv)^K$ with $c(F_1 / uv) = c(F_1) - 1$, and $c(F') - c(G^K) = (c(F_1 / uv) - c(G^K / uv)) + (c(F_H) - 1)$. Summing gives $C_H T((G/uv)^K; x, 1) = \alpha D_H D_K^{|E|} \gamma^{r(G) - 1} P_{G/uv}(z)$.
Adding the two terms yields (2). Note that in (2), $G/uv$ may contain parallel edges (and loops if $uv \in E(G)$); in our application $uv \notin E(G)$, and the proof of (1) extends verbatim to multigraphs with edge-disjoint copies of $K$ replacing parallel edges. $\square$

---

## 3. Greedy Odd-Path Gadget Construction

For any integer $t \ge 1$ and non-negative integer multiplicities $(k_1, \dots, k_t)$, let $B(k_1, \dots, k_t)$ be the parallel composition of $k_j$ copies of the odd path $S_{2j+1}$ for each $1 \le j \le t$, and let
$$H(k_1, \dots, k_t) \;:=\; B(k_1, \dots, k_t) \circ K_2.$$
Observe that because every path in $B$ has length $2j + 1 \ge 3$:
- Whenever $\sum_{j=1}^t k_j \ge 1$ (equivalently $u > 0$, guaranteed by $u_t > \delta$), $H$ is a **simple, connected, planar** 2-terminal graph (in fact series-parallel) with terminals $s, t$ on its outer face and **no edge between $s$ and $t$** (indeed $\operatorname{dist}_H(s, t) \ge 4$).
- By Lemma 1, writing $u := \alpha(B) = \sum_{j=1}^t k_j \frac{r+1}{r^{2j+1}+1}$, we have $D_B = \prod_{j=1}^t \bigl(\frac{r^{2j+1}+1}{r+1}\bigr)^{k_j} > 0$, $C_H = u D_B$, and $D_H = (u - r) D_B$. Thus $D_H \ne 0$ whenever $u \ne r$, and $\alpha(H) = \frac{u}{u - r}$.

**Lemma 3 (Polynomial-size greedy approximation).** Recall $r = -x > 1$ is fixed. Given any rational numbers $u_t > 0$ and $\delta > 0$, the greedy algorithm that sets $\mathrm{rem}_0 := u_t$ and for $j = 1, 2, \dots, t$ sets
$$k_j := \left\lfloor \frac{\mathrm{rem}_{j-1}}{\alpha(S_{2j+1})} \right\rfloor, \qquad \mathrm{rem}_j := \mathrm{rem}_{j-1} - k_j \alpha(S_{2j+1}),$$
stopping at $t := \max\bigl(1, \lceil \frac{\ln((r+1)/\delta)}{2\ln r} \rceil\bigr)$ (if $\mathrm{rem}_0 > \delta$; else $k_1 = 0, t = 1$; in exact rational arithmetic one simply runs the loop until $\mathrm{rem}_j \le \delta$, which stops at some $j \le t$), produces $H = H(k_1, \dots, k_t)$ satisfying:
1. $u_t - \delta \le u \le u_t$ (where $u = \alpha(B)$).
2. $k_1 \le \lfloor u_t (r^3 + 1)/(r + 1) \rfloor$ and $k_j \le \lfloor r^2 \rfloor$ for all $j \ge 2$.
3. $|V(H)| \le |E(H)| + 2$ and $|E(H)| = 1 + \sum_{j=1}^t (2j + 1) k_j = O_x(u_t + t^2)$, computable in time $\operatorname{poly}_x(t, \operatorname{bits}(u_t), \operatorname{bits}(\delta))$.
4. If $u_t \in (\delta, r)$ (so $u > 0$), then $D_H < 0$ and, putting $\tilde{z} := w / \alpha(H) = \frac{(r+1)(r - u)}{u}$, the denominator of $\tilde{z}$ in lowest terms satisfies
   $$\operatorname{denom}(\tilde{z}) \;\le\; b \prod_{j=1}^t (a^{2j+1} + b^{2j+1}) \;\le\; b (2a)^{t^2 + 2t}.$$

*Proof.*
(1) By induction, $0 \le \mathrm{rem}_j < \alpha(S_{2j+1})$ for every $j \ge 1$. At $j = t$, if $t = \lceil \frac{\ln((r+1)/\delta)}{2\ln r} \rceil$, then $r^{2t} \ge (r+1)/\delta$, so
$$0 \le u_t - u = \mathrm{rem}_t < \alpha(S_{2t+1}) = \frac{r + 1}{r^{2t+1} + 1} < \frac{r + 1}{r \cdot r^{2t}} \le \frac{\delta}{r} < \delta.$$
(And if $\mathrm{rem}_{j} \le \delta$ already holds at some earlier $j$, stopping there gives $0 \le \mathrm{rem}_j \le \delta$ immediately.)

(2) For $j = 1$, $k_1 \le u_t / \alpha(S_3) = u_t (r^3 + 1)/(r + 1)$. For $j \ge 2$, $\mathrm{rem}_{j-1} < \alpha(S_{2j-1})$, so
$$k_j \le \frac{\alpha(S_{2j-1})}{\alpha(S_{2j+1})} = \frac{r^{2j+1} + 1}{r^{2j-1} + 1} < r^2,$$
since $r^{2j+1} + 1 < r^2(r^{2j-1} + 1) = r^{2j+1} + r^2 \iff 1 < r^2$. As $k_j \in \mathbb{Z}$, $k_j \le \lfloor r^2 \rfloor$.

(3) Each path of length $2j + 1$ contributes $2j + 1$ edges and $2j$ internal vertices, plus $3$ vertices $s, v_{\mathrm{mid}}, t$ and the edge $v_{\mathrm{mid}} t$. Thus $|E(H)| = 1 + 3k_1 + \sum_{j=2}^t (2j+1) k_j \le 1 + 3k_1 + \lfloor r^2 \rfloor (t^2 + 2t - 3) = O_x(u_t + t^2)$, and $|V(H)| = |E(H)| + 2 - \sum_{j=1}^t k_j \le |E(H)| + 2$.

(4) Writing $r = a/b$ with $a > b \ge 1$, $\alpha(S_{2j+1}) = \frac{(a+b) b^{2j}}{a^{2j+1} + b^{2j+1}}$. Setting $D^* := \prod_{j=1}^t (a^{2j+1} + b^{2j+1})$, we can write $u = (a + b) N / D^*$ with $N \in \mathbb{Z}_{>0}$ (assuming $u > 0$). Since $u < u_t < r = a/b$, we have $b^2 N < \frac{a b}{a+b} D^* < b D^*$. Substituting into $\tilde{z} = \frac{(r+1)(r - u)}{u}$ cancels the factor $(a + b)$:
$$\tilde{z} = \frac{a+b}{b} \cdot \frac{a/b - (a+b)N/D^*}{(a+b)N/D^*} = \frac{a D^* - b(a+b)N}{b^2 N}.$$
Hence $\operatorname{denom}(\tilde{z}) \le b^2 N < b D^* = b \prod_{j=1}^t (a^{2j+1} + b^{2j+1}) \le b \prod_{j=1}^t (2 a^{2j+1}) \le b (2a)^{t^2 + 2t}$. $\square$

---

## 4. Proof of Theorem 1

We give a polynomial-time Turing reduction from counting forests $T(G; 2, 1)$ on **simple planar** graphs $G = (V, E)$ (which is $\#\mathrm{P}$-complete, even for bipartite planar graphs by Vertigan–Welsh 1992 and max-degree-$3$ planar graphs by Vertigan 2005; see also Calkin–Merino–Noble–Noy 2003) to `Sign-Real-NonzeroTutte(x, 1)` on **simple planar** graphs.

Let $G = (V, E)$ be a simple planar graph (fix a planar embedding). Delete all isolated vertices (which leaves $T(G; 2, 1)$ unchanged), and let $n = |V|$ and $m = |E|$. If $n \le 1$ or $m = 0$, output $T(G; 2, 1) = 1$. Assume $n \ge 2$ and $m \ge 1$; note $n \le 2m$, so $\log n = O(m)$ holds unconditionally.

### Step 1: Choose $n$ exact small positive evaluation points $\tilde{z}_1 < \dots < \tilde{z}_n$

For each $k \in \{1, \dots, n\}$, set
$$z_{k,t} := \frac{k}{16 n 2^m} + \frac{1}{64 n 2^m}, \qquad u_{k,t} := \frac{r(r+1)}{r + 1 + z_{k,t}}, \qquad \delta_k := \min\!\left(\frac{r}{4},\; \frac{r}{16(r+1) \cdot 64 n 2^m}\right).$$
Observe that $0 < z_{k,t} < 1 < r + 1$, so $\frac{r}{2} < \frac{r(r+1)}{r+2} < u_{k,t} < r$ (using $r > 1 \implies 2(r+1) > r+2$). Apply Lemma 3 to $(u_{k,t}, \delta_k)$ to construct a gadget $K_k = H(k_1, \dots, k_{t_k})$ with $t_k = O_x(m + \log n)$ and $|E(K_k)| = O_x(m^2)$. Let $u_k = \alpha(B_k) \in [u_{k,t} - \delta_k, u_{k,t}]$. Then:
- $\frac{r}{4} < u_{k,t} - \frac{r}{4} \le u_k \le u_{k,t} < r$, so $C_{K_k} = u_k D_{B_k} > 0$, $D_{K_k} = (u_k - r) D_{B_k} < 0$, and $\gamma_k := \alpha(K_k) = \frac{u_k}{u_k - r} < 0$.
- Put $\tilde{z}_k := w / \gamma_k = \frac{(r+1)(r - u_k)}{u_k} = \frac{r(r+1)}{u_k} - (r+1) \in \mathbb{Q}$. Since $u_k \le u_{k,t}$, $u_k > r/4$, and $u_{k,t} > r/2$, we have
  $$z_{k,t} \;\le\; \tilde{z}_k \;\le\; z_{k,t} + \frac{r(r+1)\delta_k}{u_k u_{k,t}} \;\le\; z_{k,t} + \frac{8(r+1)\delta_k}{r} \;\le\; z_{k,t} + \frac{1}{128 n 2^m} \;<\; \frac{k}{16 n 2^m} + \frac{1}{32 n 2^m}.$$
- Hence $0 < \tilde{z}_1 < \tilde{z}_2 < \dots < \tilde{z}_n < \frac{n + 1/2}{16 n 2^m} < 2^{-m-3}$ (for all $n \ge 1$), so the $n$ exact rationals $\tilde{z}_k$ are pairwise distinct, and $|\gamma_k| = \frac{r+1}{\tilde{z}_k} > 2 \cdot 2^{m+3} = 2^{m+4}$.
- By Lemma 3(4), $q_k := \operatorname{denom}(\tilde{z}_k) \le b (2a)^{t_k^2 + 2 t_k}$, so $\log_2 q_k = O_x(m^2)$.

### Step 2: Recover $P_G(\tilde{z}_k)$ exactly for each $k$ via binary search

Fix $k \in \{1, \dots, n\}$ and write $Q_k := q_k^{n-1}$. Order the edges of $G$ arbitrarily as $e_1, \dots, e_m$, and define the spanning subgraphs $G_i = (V, \{e_1, \dots, e_i\})$ for $0 \le i \le m$. Note that $P_{G_0}(\tilde{z}_k) = 1$, and for every graph $G'$ with at most $m$ edges and any $z \in (0, 1]$, every term of $P_{G'}(z)$ lies in $(0, 1]$ and the constant term $P_{G'}(0)$ (counting maximal forests) is at least $1$, while there are at most $2^m$ forests in total; hence
$$1 \;\le\; P_{G'}(\tilde{z}_k) \;\le\; 2^m.$$
Moreover, since $\deg P_{G'} \le r(G') \le n - 1$, the scaled value $Q_k P_{G'}(\tilde{z}_k)$ is a **positive integer** in $[Q_k, 2^m Q_k]$.

We compute $P_{G_i}(\tilde{z}_k)$ exactly by induction on $i = 0, \dots, m$. Given exact $P_{G_{i-1}}(\tilde{z}_k)$ and edge $e_i = u_i v_i$:

- **Case 1 ($e_i$ is a bridge of $G_i$, i.e., $u_i$ and $v_i$ lie in distinct components of $G_{i-1}$):** Every forest of $G_i$ is either a forest $F$ of $G_{i-1}$ (with $c(F) - c(G_i) = c(F) - c(G_{i-1}) + 1$) or $F \cup \{e_i\}$ (with $c(F \cup \{e_i\}) - c(G_i) = c(F) - c(G_{i-1})$). Thus
  $$P_{G_i}(\tilde{z}_k) = (1 + \tilde{z}_k)\, P_{G_{i-1}}(\tilde{z}_k).$$

- **Case 2 ($u_i$ and $v_i$ lie in the same component of $G_{i-1}$):** Then $c(G_i) = c(G_{i-1})$, so $P_{G_i}(\tilde{z}_k) = P_{G_{i-1}}(\tilde{z}_k) + P_{G_{i-1}/e_i}(\tilde{z}_k)$. Note $G_{i-1}/e_i$ has at most $m - 1$ edges and rank $r(G_{i-1}) - 1 \le n - 2$ (and ignoring loops leaves all forest counts unchanged), so
  $$A := Q_k\, P_{G_{i-1}/e_i}(\tilde{z}_k) \in \mathbb{Z} \cap [\mathrm{lo}_0, \mathrm{hi}_0], \qquad \mathrm{lo}_0 := Q_k,\quad \mathrm{hi}_0 := 2^m Q_k =: M.$$
  Put $B := Q_k P_{G_{i-1}}(\tilde{z}_k) \in \mathbb{Z} \cap [Q_k, M]$ (already known exactly).

  We determine the integer $A$ by binary search over $[\mathrm{lo}, \mathrm{hi}] \subseteq [\mathrm{lo}_0, M]$: while $\mathrm{lo} < \mathrm{hi}$, let $\mathrm{mid} := \lfloor (\mathrm{lo} + \mathrm{hi})/2 \rfloor$ and define
  $$\rho_{\mathrm{test}} := \frac{B}{\mathrm{mid} + 1/2}, \qquad \alpha_{\mathrm{test}} := |\gamma_k|\, \rho_{\mathrm{test}}, \qquad \varepsilon_{\mathrm{test}} := \frac{|\gamma_k|}{6 M^2}.$$
  Verify the bounds:
  - Since $B \in [Q_k, M]$ and $\mathrm{mid} + 1/2 \in [Q_k, M]$, we have $\rho_{\mathrm{test}} \in [2^{-m}, 2^m]$.
  - Since $|\gamma_k| = (r+1)/\tilde{z}_k \in (2^{m+4}, 16(r+1)n 2^m)$, we have $\alpha_{\mathrm{test}} > 2^4 = 16 > 1$ and $\log_2 \alpha_{\mathrm{test}} = O_x(m)$.
  - Put $u_t := r + \frac{r}{\alpha_{\mathrm{test}} - 1} > r$ (so $\frac{u_t}{u_t - r} = \alpha_{\mathrm{test}}$ and $u_t < \frac{16}{15} r = O_x(1)$), and
    $$\delta := \min\!\left(\frac{r}{2(\alpha_{\mathrm{test}} - 1)},\; \frac{r\, \varepsilon_{\mathrm{test}}}{2(\alpha_{\mathrm{test}} - 1)^2}\right) > 0.$$
  - Note $\log_2(1/\delta) = O_x(m + \log M) = O_x(m^2 n)$. Apply Lemma 3 to $(u_t, \delta)$ to build a simple planar 2-terminal gadget $H = H(k_1, \dots, k_t)$ with $t = O_x(m^2 n)$ and $|E(H)| = O_x(m^4 n^2)$.
  - Let $\tilde{u} = \alpha(B_H) \in [u_t - \delta, u_t]$. Then $\tilde{u} - r \ge u_t - r - \delta \ge \frac{1}{2}(u_t - r) = \frac{r}{2(\alpha_{\mathrm{test}} - 1)} > 0$, so $D_H = (\tilde{u} - r) D_{B_H} > 0$, and $\tilde{\alpha} := \alpha(H) = \frac{\tilde{u}}{\tilde{u} - r}$ satisfies
    $$0 \le \tilde{\alpha} - \alpha_{\mathrm{test}} = \frac{r(u_t - \tilde{u})}{(\tilde{u} - r)(u_t - r)} \le \frac{2(\alpha_{\mathrm{test}} - 1)^2}{r}\,\delta \le \varepsilon_{\mathrm{test}}.$$
  - Form the graph $G_M := G_{i-1}^{K_k} \cup_{u_i, v_i} H$. Since $G_i$ is a subgraph of the simple planar graph $G$ (so $u_i v_i \notin E(G_{i-1})$) and both $K_k$ and $H$ are simple planar 2-terminal graphs with no edge between their terminals, drawing each copy of $K_k$ inside a thin disk around the embedded edge $e_j$ ($j < i$) and drawing $H$ inside a thin disk around the embedded edge $e_i$ (so $u_i, v_i$ share a face of $G_{i-1}$) shows that $G_M$ is **simple and planar** with $|V(G_M)|, |E(G_M)| \le m |E(K_k)| + |E(H)| + n = O_x(m^4 n^2)$.
  - By Lemma 2(2) (using $\gamma_k = -|\gamma_k| < 0$ and setting $\tilde{\rho} := \tilde{\alpha}/|\gamma_k| \in [\rho_{\mathrm{test}}, \rho_{\mathrm{test}} + \frac{1}{6M^2}]$),
    $$T(G_M; x, 1) \;=\; \underbrace{D_H D_{K_k}^{i-1} \gamma_k^{r(G_{i-1})}}_{\ne 0} \cdot \frac{B - \tilde{\rho} A}{Q_k}.$$
    The exact sign of the nonzero prefactor is computed in $O(n + m)$ time: $D_H > 0$, $\operatorname{sgn}(D_{K_k}^{i-1}) = (-1)^{i-1}$, and $\operatorname{sgn}(\gamma_k^{r(G_{i-1})}) = (-1)^{r(G_{i-1})}$, giving $(-1)^{i - 1 + r(G_{i-1})}$.
  - Moreover, $B - \tilde{\rho} A$ is **strictly nonzero** and has the **exact same sign** as $B - \rho_{\mathrm{test}} A$:
    - If $A \le \mathrm{mid}$, then $B - \rho_{\mathrm{test}} A \ge B\bigl(1 - \frac{\mathrm{mid}}{\mathrm{mid}+1/2}\bigr) = \frac{B}{2\,\mathrm{mid}+1} \ge \frac{B}{2M+1}$.
    - If $A \ge \mathrm{mid} + 1$, then $B - \rho_{\mathrm{test}} A \le B\bigl(1 - \frac{\mathrm{mid}+1}{\mathrm{mid}+1/2}\bigr) = -\frac{B}{2\,\mathrm{mid}+1} \le -\frac{B}{2M+1}$.
    - Meanwhile, $|(\tilde{\rho} - \rho_{\mathrm{test}}) A| \le \frac{M}{6 M^2} = \frac{1}{6M} < \frac{1}{2(2M+1)} \le \frac{B}{2(2M+1)}$ (since $B \ge Q_k \ge 1$ and $M = 2^m Q_k \ge 2$ implies $2(2M+1) = 4M + 2 < 6M$).
    - Hence $|B - \tilde{\rho} A| \ge \frac{B}{2(2M+1)} > 0$ strictly, with $B - \tilde{\rho} A > 0 \iff A \le \mathrm{mid}$.
  - Query `Sign-Real-NonzeroTutte(x, 1)` on $G_M$, multiply by $(-1)^{i - 1 + r(G_{i-1})}$ to obtain the exact sign of $B - \tilde{\rho} A$: if negative, set $\mathrm{lo} := \mathrm{mid} + 1$; if positive, set $\mathrm{hi} := \mathrm{mid}$.

  After at most $\lceil \log_2 M \rceil = O_x(m^2 n)$ iterations, $\mathrm{lo} = \mathrm{hi} = A$, giving $P_{G_i}(\tilde{z}_k) = P_{G_{i-1}}(\tilde{z}_k) + A / Q_k$ **exactly**.

### Step 3: Exact Lagrange interpolation

After Steps 1–2, we hold $n$ exact pairs $(\tilde{z}_k, P_G(\tilde{z}_k))$ with pairwise distinct $\tilde{z}_k$. Since $\deg P_G \le n - 1$, Lagrange interpolation over $\mathbb{Q}$ recovers
$$T(G; 2, 1) \;=\; P_G(1) \;=\; \sum_{k=1}^n P_G(\tilde{z}_k) \prod_{j \ne k} \frac{1 - \tilde{z}_j}{\tilde{z}_k - \tilde{z}_j}$$
**exactly** in time $\operatorname{poly}_x(n, m)$.

### Complexity and non-FPRAS consequence

- Total oracle queries: at most $n \cdot m \cdot \lceil \log_2 M \rceil = O_x(m^3 n^2)$, each a simple planar graph of size $O_x(m^4 n^2)$, with every polynomial/binary-search rational ($\tilde{z}_k, P_{G_i}(\tilde{z}_k), M, \rho_{\mathrm{test}}, \alpha_{\mathrm{test}}, \varepsilon_{\mathrm{test}}, \delta$) having bit-length $O_x(m^2 n)$ and every internal greedy remainder $\mathrm{rem}_j$ in Lemma 3 having bit-length $O_x(t^2) = O_x(m^4 n^2)$ (polynomial in $n, m$). Thus `Sign-Real-NonzeroTutte(x, 1)` is $\#\mathrm{P}$-hard on simple planar graphs, proving (1).
- For (2): suppose there is a randomized polynomial-time algorithm $\mathcal{A}$ that, for some fixed $\varepsilon \in (0, 1)$, outputs $z$ satisfying $e^{-\varepsilon} \le z / T(G'; x, 1) \le e^{\varepsilon}$ (or $|z - T| \le \varepsilon' |T|$ for fixed $\varepsilon' \in (0, 1)$) with probability $\ge 3/4$ on every simple planar graph $G'$ with $T(G'; x, 1) \ne 0$. Since every query graph $G_M$ in Step 2 satisfies $T(G_M; x, 1) \ne 0$ strictly, repeating $\mathcal{A}$ independently $O(\log(mn))$ times and taking the majority sign yields the exact sign of every query simultaneously with probability $\ge 3/4$ (by Hoeffding's inequality and a union bound over all $O_x(m^3 n^2)$ queries). Thus $\#\mathrm{P} \subseteq \mathrm{FBPP}$ (hence $\mathrm{P}^{\#\mathrm{P}} = \mathrm{BPP}$). In particular, $\mathrm{NP} \subseteq \mathrm{BPP}$, which implies $\mathrm{RP} = \mathrm{NP}$ by standard self-reduction: given a Boolean formula $\phi(x_1, \dots, x_N)$, amplify the $\mathrm{BPP}$ decider for `SAT` to error probability $\le \frac{1}{4(N+1)}$, test satisfiability of $\phi$, assign $x_1, \dots, x_N$ sequentially while keeping the remaining formula satisfiable to obtain a candidate assignment $w^*$, and deterministically verify $\phi(w^*) = 1$ (zero false positives on unsatisfiable $\phi$, and success probability $\ge 3/4$ on satisfiable $\phi$ by a union bound over the $N + 1$ calls). $\square$

---

## 5. Verification Receipt

- `targets/goldberg-cs0605140-tutte-y1/verify.py` (strict zero-float `Fraction`, run with `.venv/bin/python -B -W error -u`):
  - **Check 1:** Exact brute-force forest enumeration vs Lemma 1 formulas ($S_L$ for $L=1..7$, parallel bundle, series-$K_2$ composition) across $x \in \{-2, -3/2, -5/2, -11/7, -10/9\}$.
  - **Check 2:** Exact brute-force forest enumeration vs Lemma 2 edge-replacement and gluing formulas on connected and disconnected base graphs (all verified simple).
  - **Check 3:** Exact end-to-end recovery of $T(G; 2, 1) = \#\mathrm{forests}(G)$ on $C_3$ ($x = -2$), $C_4$ ($x = -3/2$), $K_4 - e$ ($x = -5/2$), $K_4$ ($x = -11/7$ and $x = -2$), and disconnected $C_3 \sqcup K_2$ ($x = -5/3$) using only the strict sign of $B - \tilde{\rho} A$ (with worst-case perturbations $\tilde{\alpha} \in \{\alpha_{\mathrm{test}}, \alpha_{\mathrm{test}} + \varepsilon_{\mathrm{test}}\}$ checked nonzero and sign-preserving at every iteration, plus exact greedy gadget construction and denominator/multiplicity bounds checked).
  - **Check 4:** Materialized simple planar gadget $H(k_1, \dots, k_t)$ verified for $x = -2, \alpha_{\mathrm{test}} = 10$.
