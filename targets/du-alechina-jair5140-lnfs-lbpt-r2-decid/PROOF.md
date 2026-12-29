# Complete Undecidability Proof for `LNFS` and `LBPT` over $\mathbb{R}^2$

- **Target:** `targets/du-alechina-jair5140-lnfs-lbpt-r2-decid`
- **Source Problem:** Heshan Du & Natasha Alechina, *Qualitative Spatial Logics for Buffered Geometries*, *Journal of Artificial Intelligence Research* **56** (2016), 693–745 (`doi:10.1613/jair.5140`), Section 8 / p. 734:
  > *"whether the satisfiability problem for a finite set of $\mathrm{LNFS}/\mathrm{LBPT}$ formulas in a 2D Euclidean space is decidable is still unknown."*
- **Author:** `attack-5` (`2026-12-29`) | **Prior lead:** `notes/scout-1-attack.md`, `notes/scout-1-verify.py` (`TARGET.md` and root `verify.py` untouched).
- **Exact Verifier:** `notes/attack-5-verify.py` (pure integer, zero-float, stdlib-only `ast`/`sys` AST self-audited).

---

## Main Theorem

**Theorem 1 (Undecidability of `LNFS` and `LBPT` over $\mathbb{R}^2$).**
*The satisfiability problem for a finite set of `LNFS` formulas over the 2D Euclidean plane $(\mathbb{R}^2, d_2)$ (with arbitrary non-empty subsets $I(a) \subseteq \mathbb{R}^2$ and margin $\sigma \in \mathbb{R}_{\ge 0}$, Definition 3 of Du & Alechina 2016) is **undecidable** (in fact, $\Pi^0_1$-hard). The same holds for `LBPT`, and indeed already for finite conjunctions of literals of the form $\mathrm{BEQ}(a,b)$ (resp. $\mathrm{BPT}(a,b)$), $\mathrm{FAR}(a,b)$, and $\neg\mathrm{NEAR}(a,b)$.*

---

## 1. Exact Definitions and Normalization to $\sigma = 1$

By Definition 3 of Du & Alechina (JAIR 56, 2016, pp. 699–700), an $\mathbb{R}^2$-model of `LNFS` (resp. `LBPT`) is a tuple $M = (\mathbb{R}^2, d, I, \sigma)$, where $d$ is the Euclidean metric on $\mathbb{R}^2$, $\sigma \in \mathbb{R}_{\ge 0}$, and $I$ maps each individual name $a$ to a **non-empty** subset $I(a) \subseteq \mathbb{R}^2$, with truth conditions:
- $M \models \mathrm{BPT}(a, b) \iff \forall p \in I(a)\;\exists q \in I(b): d(p, q) \le \sigma$,
- $M \models \mathrm{BEQ}(a, b) \iff M \models \mathrm{BPT}(a, b) \land \mathrm{BPT}(b, a)$,
- $M \models \mathrm{NEAR}(a, b) \iff \exists p \in I(a)\;\exists q \in I(b): d(p, q) \le 2\sigma$,
- $M \models \mathrm{FAR}(a, b) \iff \forall p \in I(a)\;\forall q \in I(b): d(p, q) > 4\sigma$.

Hence $M \models \neg\mathrm{NEAR}(a, b) \iff \forall p \in I(a)\;\forall q \in I(b): d(p, q) > 2\sigma$. Every `LNFS` literal translates linearly into an equivalent `LBPT` formula via $\mathrm{BEQ}(a, b) \equiv \mathrm{BPT}(a, b) \land \mathrm{BPT}(b, a)$, so proving Theorem 1 for `LNFS` immediately proves it for `LBPT`.

**Lemma 1 (Exclusion of $\sigma = 0$ and scaling to $\sigma = 1$).**
*Any `LNFS` formula $\Phi$ containing a 5-step `BEQ` chain $\mathrm{BEQ}(x_0, x_1) \land \dots \land \mathrm{BEQ}(x_4, x_5)$ together with $\mathrm{FAR}(x_0, x_5)$ has no $\mathbb{R}^2$-model with $\sigma = 0$. Consequently, $\Phi$ is satisfiable over $\mathbb{R}^2$ (with $\sigma \in \mathbb{R}_{\ge 0}$) if and only if $\Phi$ is satisfiable over $\mathbb{R}^2$ with $\sigma = 1$.*

*Proof.* If $\sigma = 0$, then $d(p, q) \le 0 \iff p = q$, so $\mathrm{BEQ}(a, b)$ holds iff $I(a) = I(b)$. Transitivity gives $I(x_0) = I(x_5)$. Since $I(x_0) \neq \emptyset$, picking any $p \in I(x_0) = I(x_5)$ yields $d(p, p) = 0 \notin (0, \infty)$, contradicting $\mathrm{FAR}(x_0, x_5)$. Thus every $\mathbb{R}^2$-model has $\sigma > 0$, and rescaling $\mathbb{R}^2$ by $x \mapsto x/\sigma$ produces an isomorphic $\mathbb{R}^2$-model with $\sigma = 1$. $\square$

We henceforth work with $\sigma = 1$, and reduce from the **unconstrained Wang tiling (domino) problem** (Berger 1966; Robinson 1971): given a finite non-empty set $T = \{0, 1, \dots, m - 1\}$ ($m \ge 1$) and adjacency relations $H, V \subseteq T \times T$, decide whether there exists $f : \mathbb{Z}^2 \to T$ such that $(f(x, y), f(x + 1, y)) \in H$ and $(f(x, y), f(x, y + 1)) \in V$ for all $(x, y) \in \mathbb{Z}^2$.

---

## 2. The 15-Gon Rigidity, Cluster-Isolation, and Pocket Lemmas

### 2.1 Exact Angle Bounds in the Annulus $(4, 5]$

**Lemma 2 (Annulus angle lower bounds).**
*Let $p, w_1, w_2 \in \mathbb{R}^2$ satisfy $4 < r_1, r_2 \le 5$ where $r_i = d(p, w_i)$, and let $\theta = \angle w_1 p w_2 \in [0, \pi]$.*
1. *If $d(w_1, w_2) > 2$, then $\cos\theta < \frac{37}{40}$, so $\theta > \theta_1 := \arccos\!\left(\frac{37}{40}\right) \in (0, \frac{\pi}{2})$.*
2. *If $d(w_1, w_2) > 4$, then $\cos\theta < \frac{17}{25}$, so $\theta > \theta_2 := \arccos\!\left(\frac{17}{25}\right) \in (0, \frac{\pi}{2})$.*

*Proof.* Write $r_1 = 4 + u$, $r_2 = 4 + v$ with $u, v \in (0, 1]$. By the law of cosines, $2 r_1 r_2 \cos\theta = r_1^2 + r_2^2 - d(w_1, w_2)^2$.
1. If $d(w_1, w_2) > 2$, then $2 r_1 r_2 \cos\theta < r_1^2 + r_2^2 - 4$. Using the exact polynomial identity
   $$74 r_1 r_2 - 40(r_1^2 + r_2^2 - 4) = 40 u(1-u) + 40 v(1-v) + 64(1-u)(1-v) + 10 uv \ge 0$$
   on $[0, 1]^2$, we obtain $40(r_1^2 + r_2^2 - 4) \le 74 r_1 r_2$, hence $\cos\theta < \frac{74}{80} = \frac{37}{40}$.
2. If $d(w_1, w_2) > 4$, then $2 r_1 r_2 \cos\theta < r_1^2 + r_2^2 - 16$. Using the exact polynomial identity
   $$34 r_1 r_2 - 25(r_1^2 + r_2^2 - 16) = 144(1-u)(1-v) + 55 u(1-v) + 55(1-u)v + 25 u(1-u) + 25 v(1-v) \ge 0$$
   on $[0, 1]^2$, we obtain $25(r_1^2 + r_2^2 - 16) \le 34 r_1 r_2$, hence $\cos\theta < \frac{34}{50} = \frac{17}{25}$. $\square$

### 2.2 Exact Gaussian-Integer Angle Certificates

Define the Gaussian integers $z_1 = 3700 + 1519i$ and $z_2 = 1700 + 1833i$ with polar angles $\phi_1 = \arg(z_1), \phi_2 = \arg(z_2) \in (0, \frac{\pi}{2})$.

**Lemma 3 (Certified angle inequalities).**
*The following strict inequalities hold:*
1. $\phi_1 < \theta_1$ *and* $\phi_2 < \theta_2$;
2. $13\phi_1 + 2\phi_2 > 2\pi$;
3. $9\phi_2 > 2\pi$;
4. $\frac{\pi}{2} < 2\phi_2 + \phi_1 < \pi$;
5. $\pi < 5\phi_2 + \phi_1 < \frac{3\pi}{2}$;
6. $7\phi_2 \in (\frac{3\pi}{2}, 2\pi)$ *and* $\cos\!\left(\frac{2\pi - 7\phi_2}{2}\right) > \frac{24}{25}$;
7. $7\phi_2 + \phi_1 \in (\frac{3\pi}{2}, 2\pi)$ *and* $\cos(2\pi - 7\phi_2 - \phi_1) > \frac{99}{100}$.

*Proof.* Verified with zero floating-point arithmetic in `notes/attack-5-verify.py` (`verify_gaussian_angles`):
- (1) $\cos\phi_1 > \frac{37}{40} \iff 231 \cdot 3700^2 > 1369 \cdot 1519^2$, and $\cos\phi_2 > \frac{17}{25} \iff 336 \cdot 1700^2 > 289 \cdot 1833^2$.
- (2)–(7) Multiplying step-by-step by $z_1$ or $z_2$ (each with argument strictly in $(0, \frac{\pi}{2})$) advances the quadrant by at most $1$ at every step, giving the exact unwrapped turn count $t$ and quadrant of $z_1^{n_1} z_2^{n_2} = x + iy$:
  - $z_1^{13} z_2^2$: $t = 1, q = 0, y > 0 \implies 13\phi_1 + 2\phi_2 > 2\pi$.
  - $z_2^9$: $t = 1, q = 0, y > 0 \implies 9\phi_2 > 2\pi$.
  - $z_1 z_2^2$: $t = 0, q = 1, x < 0, y > 0 \implies \frac{\pi}{2} < 2\phi_2 + \phi_1 < \pi$.
  - $z_1 z_2^5$: $t = 0, q = 2, y < 0 \implies \pi < 5\phi_2 + \phi_1 < \frac{3\pi}{2}$.
  - $z_2^7 = x_7 + i y_7$: $t = 0, q = 3, x_7 > 0, y_7 < 0$, so $\Delta := 2\pi - 7\phi_2 \in (0, \frac{\pi}{2})$ satisfies $\cos\Delta = \frac{x_7}{\sqrt{x_7^2 + y_7^2}}$. Since $2(\frac{24}{25})^2 - 1 = \frac{527}{625}$ and $625^2 x_7^2 > 527^2(x_7^2 + y_7^2)$, we have $\cos(\Delta/2) > \frac{24}{25}$.
  - $z_1 z_2^7 = x_W + i y_W$: $t = 0, q = 3, x_W > 0, y_W < 0$, so $W := 2\pi - 7\phi_2 - \phi_1 \in (0, \frac{\pi}{2})$ satisfies $100^2 x_W^2 > 99^2(x_W^2 + y_W^2)$, hence $\cos W > \frac{99}{100}$. $\square$

### 2.3 The 15-Gon Gadget $\mathrm{Ring}(X)$ and Cluster Isolation

For any individual name $X$, define the **15-gon gadget** $\mathrm{Ring}(X)$ introducing $75$ fresh variables $R^X_{k, s}$ ($k \in \mathbb{Z}_{15}$, $s \in \{1, 2, 3, 4, 5\}$) with literals:
1. **5-step spokes:** $\mathrm{BEQ}(X, R^X_{k, 1})$ and $\mathrm{BEQ}(R^X_{k, s}, R^X_{k, s+1})$ for all $k \in \mathbb{Z}_{15}$, $s \in \{1, 2, 3, 4\}$;
2. **Outer annulus:** $\mathrm{FAR}(X, R^X_{k, 5})$ for all $k \in \mathbb{Z}_{15}$;
3. **1-step repulsion:** $\neg\mathrm{NEAR}(R^X_{k, 5}, R^X_{k+1, 5})$ for all $k \in \mathbb{Z}_{15}$;
4. **$\ge 2$-step repulsion:** $\mathrm{FAR}(R^X_{k, 5}, R^X_{\ell, 5})$ for all $k, \ell \in \mathbb{Z}_{15}$ with $\mathrm{cyc}(k, \ell) := \min((k-\ell)\bmod 15, (\ell-k)\bmod 15) \ge 2$.

We write $\mathrm{Iso}(X)$ to assert $\mathrm{Ring}(X)$ for a variable $X$.

**Lemma 4 (15-Gon Cyclic Order Lock and Angular Rigidity).**
*Let $p \in \mathbb{R}^2$ and $w_0, \dots, w_{14} \in \mathbb{R}^2$ satisfy $4 < d(p, w_k) \le 5$ for all $k \in \mathbb{Z}_{15}$, $d(w_k, w_{k+1}) > 2$ for all $k$, and $d(w_k, w_\ell) > 4$ whenever $\mathrm{cyc}(k, \ell) \ge 2$. Then:*
1. *All 15 rays $\overrightarrow{p w_k}$ are distinct, and their counterclockwise cyclic order around $p$ is $(w_0, w_1, \dots, w_{14})$ up to cyclic shift and reflection of $\mathbb{R}^2$.*
2. *After reflecting $\mathbb{R}^2$ if necessary so the counterclockwise order is $(w_0, w_1, \dots, w_{14})$, let $\alpha_k \in (0, 2\pi)$ be the counterclockwise angle from $\overrightarrow{p w_k}$ to $\overrightarrow{p w_{k+1}}$. Then for all $k \in \mathbb{Z}_{15}$:*
   - $\alpha_k > \theta_1 > \phi_1$, *and* $\alpha_k + \alpha_{k+1} > \theta_2 > \phi_2$;
   - $\alpha_k < 2\pi - 7\phi_2 = \Delta < \frac{\pi}{2}$;
   - *every 4-step arc satisfies* $\alpha_{k-2} + \alpha_{k-1} + \alpha_k + \alpha_{k+1} < 2\pi - 5\phi_2 - \phi_1 < \pi$.

*Proof.* By Lemma 2, every pair $k \neq \ell$ has unoriented angle $\theta_{k, \ell} > \theta_1 > 0$, so all 15 rays are distinct. Let $\pi : \mathbb{Z}_{15} \to \mathbb{Z}_{15}$ list them in counterclockwise order around $p$, with consecutive counterclockwise gaps $\gamma_0, \dots, \gamma_{14} \in (0, 2\pi)$ summing to $2\pi$. For each $j$, if $\gamma_j \le \pi$ then $\gamma_j = \theta_{\pi(j), \pi(j+1)}$; if $\gamma_j > \pi$ then $\gamma_j > \pi > \theta_2 > \theta_1$ automatically. Thus $\gamma_j > \theta_2$ whenever $\mathrm{cyc}(\pi(j), \pi(j+1)) \ge 2$, and $\gamma_j > \theta_1$ whenever $\mathrm{cyc}(\pi(j), \pi(j+1)) = 1$.

Let $s$ be the number of $j \in \mathbb{Z}_{15}$ with $\mathrm{cyc}(\pi(j), \pi(j+1)) \ge 2$. If $s \ge 2$, then since $\theta_2 > \theta_1$:
$$2\pi = \sum_{j=0}^{14} \gamma_j > (15 - s)\theta_1 + s\theta_2 \ge 13\theta_1 + 2\theta_2 > 13\phi_1 + 2\phi_2 > 2\pi$$
(Lemma 3(2)), a contradiction. Moreover, $s = 1$ is impossible: deleting one edge from the 15-cycle leaves a Hamiltonian path of length 14 in the 2-regular cycle $C_{15}$, whose endpoints are necessarily adjacent in $C_{15}$. Hence $s = 0$, proving (1).

For (2), after orienting so $\pi(j) = j$: each $\alpha_k > \theta_1 > \phi_1$, and each 2-step sum satisfies $\alpha_k + \alpha_{k+1} > \theta_2 > \phi_2$ (if $\alpha_k + \alpha_{k+1} \le \pi$ this is Lemma 2(2); if $> \pi$ it holds since $\theta_2 < \frac{\pi}{2}$). Pairing the 14 edges other than $\alpha_k$ into 7 disjoint 2-steps gives
$$2\pi = \alpha_k + \sum_{j=1}^{7}(\alpha_{k+2j-1} + \alpha_{k+2j}) > \alpha_k + 7\phi_2 \implies \alpha_k < 2\pi - 7\phi_2 = \Delta < \frac{\pi}{2}.$$
Decomposing the 11 edges outside a 4-step arc into 5 disjoint 2-steps plus 1 single step gives
$$\alpha_{k-2} + \alpha_{k-1} + \alpha_k + \alpha_{k+1} < 2\pi - 5\phi_2 - \phi_1 < \pi$$
by Lemma 3(5). $\square$

**Lemma 5 (Universal Cluster-Isolation Lemma).**
*Let $\delta := \frac{53}{50} = 1.06$ and $D := \frac{192}{25} = 7.68$. In every $\mathbb{R}^2$-model (with $\sigma = 1$) of $\mathrm{Iso}(X)$, for every $p, q \in I(X)$:*
$$\text{either } d(p, q) < \delta \quad \text{or} \quad d(p, q) > D.$$
*Consequently, the relation $p \sim_X q \iff d(p, q) < \delta$ is an equivalence relation on $I(X)$, partitioning $I(X)$ into a non-empty family $\mathcal{C}(X)$ of disjoint clusters of diameter $< \delta$, pairwise separated by distance $> D$.*

*Proof.* Suppose $p, q \in I(X)$ satisfy $r := d(p, q) \in [\delta, D]$. Walking the 15 five-step `BEQ` chains from $p$ gives $w_0, \dots, w_{14}$ ($w_k \in I(R^X_{k, 5})$) satisfying all hypotheses of Lemma 4. The ray $\overrightarrow{p q}$ either coincides with some $\overrightarrow{p w_k}$ ($\alpha = 0$) or lies inside a gap $(w_k, w_{k+1})$ of angle $\alpha_k < \Delta < \frac{\pi}{2}$, in which case its angle $\alpha$ to the closer of $\overrightarrow{p w_k}, \overrightarrow{p w_{k+1}}$ satisfies $0 \le \alpha \le \frac{\alpha_k}{2} < \frac{\Delta}{2} < \frac{\pi}{4}$. By Lemma 3(6), $\cos\alpha > \cos(\frac{\Delta}{2}) > \frac{24}{25}$. Let $w^*$ be that closer ring vertex, with $R := d(p, w^*) \in (4, 5]$. Then
$$d(q, w^*)^2 = r^2 + R^2 - 2 r R \cos\alpha < r^2 + R^2 - \frac{48}{25} r R =: 16 + f(R).$$
Since $f(R) = R^2 - \frac{48}{25} r R + r^2 - 16$ is convex in $R$, its maximum on $[4, 5]$ is $\max(f(4), f(5))$:
- $f(4) = r\bigl(r - \frac{192}{25}\bigr) \le 0$ for all $r \in [0, D]$;
- $f(5) = r^2 - \frac{48}{5} r + 9$ is convex in $r$, and at the endpoints $r = \frac{53}{50}$ and $r = \frac{384}{50} = D$ we have $2500 f(\frac{53}{50}) = 53^2 - 480\cdot 53 + 22500 = -131 < 0$ and $2500 f(\frac{384}{50}) = 384^2 - 480\cdot 384 + 22500 = -14364 < 0$.

Thus $d(q, w^*)^2 < 16$, so $d(q, w^*) < 4$, contradicting $\mathrm{FAR}(X, R^X_{*, 5})$. Finally, transitivity of $\sim_X$ follows because $d(p, q) < \delta$ and $d(q, r) < \delta$ imply $d(p, r) < 2\delta = 2.12 < D$, hence $d(p, r) < \delta$. $\square$

**Lemma 6 (Well-Defined Cluster Bijections and Square Commutation).**
*In any $\mathbb{R}^2$-model ($\sigma = 1$):*
1. *If $\mathrm{Iso}(X)$, $\mathrm{Iso}(Y)$, and $\mathrm{BEQ}(X, Y)$ hold, then $\mathrm{BEQ}(X, Y)$ induces a unique well-defined bijection $\mu_{X \to Y} : \mathcal{C}(X) \to \mathcal{C}(Y)$ characterized by: for every $p \in c \in \mathcal{C}(X)$ and every $q \in I(Y)$ with $d(p, q) \le 1$, we have $q \in \mu_{X \to Y}(c)$. Moreover, $\mu_{Y \to X} = \mu_{X \to Y}^{-1}$.*
2. *If $\mathrm{Iso}(X), \mathrm{Iso}(Y), \mathrm{Iso}(Z), \mathrm{Iso}(W)$ and $\mathrm{BEQ}(X, Y), \mathrm{BEQ}(Y, W), \mathrm{BEQ}(X, Z), \mathrm{BEQ}(Z, W)$ hold, then the square commutes exactly:*
   $$\mu_{Y \to W} \circ \mu_{X \to Y} = \mu_{Z \to W} \circ \mu_{X \to Z}.$$

*Proof.*
1. Existence: for $p \in c$, $\mathrm{BEQ}(X, Y)$ yields $q \in I(Y)$ with $d(p, q) \le 1$. Uniqueness: if $p, p' \in c$ (so $d(p, p') < \delta$) and $q, q' \in I(Y)$ satisfy $d(p, q) \le 1, d(p', q') \le 1$, then $d(q, q') < 2 + \delta = 3.06 < D$, so $q \sim_Y q'$ by Lemma 5. For invertibility, walking $p \to q \to p''$ with two steps $\le 1$ gives $d(p, p'') \le 2 < D$, so $p'' \sim_X p$.
2. Pick $p \in c \in \mathcal{C}(X)$. Walking $p \to p_Y \to p_{YW}$ and $p \to p_Z \to p_{ZW}$ (each step $\le 1$) gives $p_{YW}, p_{ZW} \in I(W)$ with $d(p_{YW}, p_{ZW}) \le 4 < D$, so $p_{YW} \sim_W p_{ZW}$ by Lemma 5. $\square$

### 2.4 Pocket Localization, Diameter, and Separation

For any $p$ and 15-gon $w_0, \dots, w_{14}$ satisfying Lemma 4 (oriented counterclockwise) and any index $s \in \mathbb{Z}_{15}$, define the **pocket** $P_s(p; w)$ to be the set of all $x \in \mathbb{R}^2$ such that $4 < d(p, x) \le 5$, $d(x, w_{s-2}) > 4$, $d(x, w_{s+2}) > 4$, and the ray $\overrightarrow{p x}$ lies strictly inside the counterclockwise open 4-step sector $(w_{s-2}, w_{s+2})$. For any non-empty subset $A \subseteq \mathbb{Z}_{15}$ whose distinct elements have pairwise cyclic distance $\ge 5$, define its **forbidden mask**
$$\mathcal{F}_A := \{k \in \mathbb{Z}_{15} : \forall s \in A,\; \mathrm{cyc}(k, s) \ge 2\}.$$
(We use $A \in \{\{0\}, \{5\}, \{0, 5\}, \{5, 10\}, \{10, 0\}, \{0, 7\}, \{5, 12\}, \{10, 2\}, \{0, 5, 10\}\}$.)

**Lemma 7 (Pocket Localization, Diameter, and Separation).**
*Under the hypotheses of Lemma 4:*
1. *(Localization) If $x \in \mathbb{R}^2$ satisfies $4 < d(p, x) \le 5$ and $d(x, w_k) > 4$ for all $k \in \mathcal{F}_A$, then $x \in \bigcup_{s \in A} P_s(p; w)$. Moreover, $w_s \in P_s(p; w)$ for every $s \in \mathbb{Z}_{15}$.*
2. *(Diameter) Every pocket satisfies $\mathrm{diam}(P_s(p; w)) < \rho_P := \frac{123}{100} = 1.23$.*
3. *(Separation) If $\mathrm{cyc}(s_1, s_2) \ge 5$, then every $x \in P_{s_1}(p; w)$ and $y \in P_{s_2}(p; w)$ satisfy $d(x, y)^2 > 32$ (in particular, $d(x, y) > 4$ and $d(x, y) > 2\rho_P = 2.46$).*

*Proof.*
1. Since $d(x, w_k) > 4$ while $4 < d(p, x), d(p, w_k) \le 5$, the ray $\overrightarrow{p x}$ cannot coincide with any forbidden ray $\overrightarrow{p w_k}$ ($k \in \mathcal{F}_A$). Because distinct elements of $A$ have cyclic distance $\ge 5$, the 3-element zones $\{s-1, s, s+1\}$ ($s \in A$) are pairwise disjoint and separated on every side by at least two consecutive indices of $\mathcal{F}_A$. Thus the open cyclic gaps between consecutive elements of $\mathcal{F}_A$ are strictly of two kinds:
   - **Forbidden 1-step gaps** $(w_k, w_{k+1})$ ($k, k+1 \in \mathcal{F}_A$): here $\alpha_k < \Delta < \frac{\pi}{2}$, so any $x$ in $(w_k, w_{k+1})$ would have unoriented angles $\beta_1, \beta_2 > \phi_2$ to $w_k, w_{k+1}$, forcing $2\phi_2 < \beta_1 + \beta_2 = \alpha_k < 2\pi - 7\phi_2$, i.e. $9\phi_2 < 2\pi$, contradicting Lemma 3(3).
   - **Allowed 4-step gaps** $(w_{s-2}, w_{s+2})$ ($s \in A$): any $x$ here lies in $P_s(p; w)$ by definition.
   Finally, $w_s$ itself lies in $(w_{s-2}, w_{s+2})$ with $d(w_s, w_{s\pm 2}) > 4$, so $w_s \in P_s(p; w)$.
2. By Lemma 4(2), the 4-step arc $(w_{s-2}, w_{s+2})$ has total angle $\gamma_4 < 2\pi - 5\phi_2 - \phi_1 < \pi$. Hence for any $x \in P_s(p; w)$, the counterclockwise angles $\beta_1 = \angle_{\text{ccw}}(w_{s-2}, x)$ and $\beta_2 = \angle_{\text{ccw}}(x, w_{s+2})$ are both $< \pi$ and therefore equal the unoriented angles $\angle w_{s-2} p x$ and $\angle x p w_{s+2}$, so by Lemma 2(2) both exceed $\phi_2$. Thus $\beta_1 \in (\phi_2, \gamma_4 - \phi_2)$, an angular interval of width $\gamma_4 - 2\phi_2 < 2\pi - 7\phi_2 - \phi_1 = W$. Any $x, y \in P_s(p; w)$ therefore have unoriented angle $\beta \in [0, W)$ with $\cos\beta > \cos W > \frac{99}{100}$ (Lemma 3(7)), so for $r_1, r_2 \in (4, 5]$:
   $$d(x, y)^2 = r_1^2 + r_2^2 - 2 r_1 r_2 \cos\beta < (r_1 - r_2)^2 + \frac{1}{50} r_1 r_2 \le 1 + \frac{25}{50} = \frac{3}{2} < \left(\frac{123}{100}\right)^2 = \rho_P^2.$$
3. Let $\mathrm{cyc}(s_1, s_2) \ge 5$, $x \in P_{s_1}(p; w)$, $y \in P_{s_2}(p; w)$. Both the counterclockwise arc from $x$ to $y$ and the counterclockwise arc from $y$ to $x$ cross two $\phi_2$-exclusion zones plus at least $(5 - 4) = 1$ full 1-step gap ($> \phi_1$), so both exceed $2\phi_2 + \phi_1 > \frac{\pi}{2}$ (Lemma 3(4)). Hence the unoriented angle $\angle x p y > \frac{\pi}{2}$, giving $\cos(\angle x p y) < 0$ and $d(x, y)^2 > 4^2 + 4^2 = 32 > 16$ (and $2.46^2 = 6.0516 < 32$). $\square$

---

## 3. Boolean Bit, Clause, and Micro-Step Bit-Transfer Gadgets

### 3.1 Canonical Bits and Cluster Synchronization

Suppose a variable $U$ carries $\mathrm{Iso}(U)$ (primary 15-gon $R^U_{k, s}$), and its spoke variables for $k \in \{0, 5\}$ also carry $\mathrm{Iso}(R^U_{k, s})$ for $s = 1, \dots, 5$.

A **pocket-pair bit** at $U$ on a pair $(s_1, s_2)$ (with $\mathrm{cyc}(s_1, s_2) \ge 5$) consists of two variables $(B, \overline{B})$, each connected to $U$ by a fresh 5-step `BEQ` chain, together with $\mathrm{FAR}(U, B)$, $\mathrm{FAR}(U, \overline{B})$, $\mathrm{FAR}(B, \overline{B})$, and $\mathrm{FAR}(R^U_{k, 5}, B) \land \mathrm{FAR}(R^U_{k, 5}, \overline{B})$ for all $k \in \mathcal{F}_{\{s_1, s_2\}}$. A **canonical bit** uses $(s_1, s_2) = (0, 5)$ (encoding $1$ in $P_0$, $0$ in $P_5$).

**Lemma 8 (Cluster Synchronization of Canonical Bits).**
*For every canonical bit $(B, \overline{B})$ at $U$ and every cluster $c \in \mathcal{C}(U)$, there is a unique bit value $\mathrm{val}_B(c) \in \{0, 1\}$ such that for every $p \in c$, every choice of 5-step ring witnesses $u_0(p), \dots, u_{14}(p)$ ($u_k(p) \in I(R^U_{k, 5})$), and every 5-step witnesses $x \in I(B)$ and $\overline{x} \in I(\overline{B})$ from $p$:*
- *if $\mathrm{val}_B(c) = 1$, then $x \in P_0(p; u(p))$ and $\overline{x} \in P_5(p; u(p))$;*
- *if $\mathrm{val}_B(c) = 0$, then $x \in P_5(p; u(p))$ and $\overline{x} \in P_0(p; u(p))$.*

*Proof.* By Lemma 7(1), $x, \overline{x} \in P_0(p; u(p)) \cup P_5(p; u(p))$. For any $p_1, p_2 \in c$, since $d(p_1, p_2) < \delta$ and each step in $U \to R^U_{k, 1} \to \dots \to R^U_{k, 5}$ ($k \in \{0, 5\}$) connects cluster-isolated variables, Lemma 6(1) implies $u_k(p_1) \sim u_k(p_2)$ in $\mathcal{C}(R^U_{k, 5})$, hence $d(u_k(p_1), u_k(p_2)) < \delta = 1.06$. If $x_1 \in P_k(p_1; u(p_1))$ and $\overline{x}_2 \in P_k(p_2; u(p_2))$ for the same $k \in \{0, 5\}$, then Lemma 7(2) gives
$$d(x_1, \overline{x}_2) \le d(x_1, u_k(p_1)) + d(u_k(p_1), u_k(p_2)) + d(u_k(p_2), \overline{x}_2) < \rho_P + \delta + \rho_P = 3.52 < 4,$$
contradicting $\mathrm{FAR}(B, \overline{B})$. Taking $p_1 = p_2 = p$ shows $x$ and $\overline{x}$ always occupy opposite pockets; varying $p_1, p_2 \in c$ shows the choice is invariant across the entire cluster $c$. $\square$

### 3.2 Arbitrary 2-Clauses and 3-Clauses at $G_{0, 0}$

Evaluating all local copy and clause variables at a **single** representative $p \in c \in \mathcal{C}(G_{0, 0})$ with a single fixed 15-gon $u_0(p), \dots, u_{14}(p)$:
- **Negation:** swapping $(B, \overline{B}) \mapsto (\overline{B}, B)$ negates a canonical bit.
- **Pocket-pair copying:** given a canonical bit $(A, \overline{A})$ on $(0, 5)$ with value $a \in \{0, 1\}$:
  1. Introduce $(C, \overline{C})$ on $(5, 10)$ with $\mathrm{FAR}(A, C) \land \mathrm{FAR}(\overline{A}, \overline{C})$. Since $\mathrm{diam}(P_5) < \rho_P < 4$, $A \in P_0 \implies \overline{A} \in P_5 \implies \overline{C} \in P_{10} \implies C \in P_5$, and $A \in P_5 \implies C \in P_{10}$. Thus $C \in P_5 \iff a = 1$.
  2. Introduce $(D, \overline{D})$ on $(10, 0)$ with $\mathrm{FAR}(C, D) \land \mathrm{FAR}(\overline{C}, \overline{D})$. Identically, $D \in P_{10} \iff \overline{D} \in P_0 \iff a = 1$.
  3. Introduce $(U_1, \overline{U}_1)$ on $(0, 7)$ with $\mathrm{FAR}(A, \overline{U}_1) \land \mathrm{FAR}(\overline{A}, U_1)$; $(U_2, \overline{U}_2)$ on $(5, 12)$ with $\mathrm{FAR}(C, \overline{U}_2) \land \mathrm{FAR}(\overline{C}, U_2)$; $(U_3, \overline{U}_3)$ on $(10, 2)$ with $\mathrm{FAR}(D, \overline{U}_3) \land \mathrm{FAR}(\overline{D}, U_3)$. By the same shared-pocket exclusion ($\rho_P < 4$), $U_1 \in P_0 \iff U_2 \in P_5 \iff U_3 \in P_{10} \iff a = 1$.
- **2-Clause $\neg(a \land b)$:** given canonical bits $a = (A, \overline{A})$ and $b = (B, \overline{B})$, copy $b$ to $(D_b, \overline{D}_b)$ on $(10, 0)$ (so $\overline{D}_b \in P_0 \iff b = 1$ and $\overline{D}_b \in P_{10} \iff b = 0$) and assert $\mathrm{FAR}(A, \overline{D}_b)$. If $a = b = 1$, both witnesses at $p$ lie in $P_0(p)$ (distance $< \rho_P < 4$), contradiction; the other 3 assignments place them in distinct pockets of $\{P_0, P_5, P_{10}\}$. (Taking $a = b$ also implements a unit clause $\neg a$.)
- **3-Clause $\neg(a_1 \land a_2 \land a_3)$:** copy $a_1 \mapsto U_1 \in \{P_0, P_7\}$, $a_2 \mapsto U_2 \in \{P_5, P_{12}\}$, $a_3 \mapsto U_3 \in \{P_{10}, P_2\}$. Introduce a **selector** variable $S$ connected by a 5-step `BEQ` chain to $G_{0, 0}$ with $\mathrm{FAR}(G_{0, 0}, S)$ and $\mathrm{FAR}(R^{G_{0,0}}_{k, 5}, S)$ for all $k \in \mathcal{F}_{\{0, 5, 10\}} = \{2, 3, 7, 8, 12, 13\}$, and assert
  $$\mathrm{FAR}(S, U_1) \;\land\; \mathrm{FAR}(S, U_2) \;\land\; \mathrm{FAR}(S, U_3).$$
  By Lemma 7(1), any 5-step witness $w_S \in I(S)$ from $p$ lies in $P_0(p) \cup P_5(p) \cup P_{10}(p)$. If $a_1 = a_2 = a_3 = 1$, then $U_1 \in P_0(p)$, $U_2 \in P_5(p)$, $U_3 \in P_{10}(p)$, so whichever pocket $w_S$ enters has diameter $< \rho_P < 4$, contradicting one of the three `FAR` literals. Conversely, if some $a_j = 0$, placing $w_S$ at $u_{5(j-1)}$ gives cyclic distance $\ge 2$ from all three witnesses $U_1, U_2, U_3$ (each of $\{0, 5, 10\}$ is at cyclic distance $\ge 2$ from all five other vertices in $\{0, 7, 5, 12, 10, 2\}$).

### 3.3 Micro-Step Bit Transfer ($U \to V$)

Suppose $U$ and $V$ are consecutive rail nodes (in the standard model, $I(V) = I(U) + (h, 0)$ or $I(U) + (0, h)$ with $h = \frac{1}{50} = 0.02$), both carrying $\mathrm{Iso}(U)$ and $\mathrm{Iso}(V)$, with $\mathrm{Iso}(R^U_{k, s})$ for $k \in \{0, 5\}, s \in \{1..5\}$. Define the **bridge** $\mathrm{Bridge}(U, V)$ by asserting:
1. $\mathrm{BEQ}(U, V)$;
2. $\mathrm{BEQ}(V, R^U_{k, 1})$ and $\mathrm{FAR}(V, R^U_{k, 5})$ for all $k \in \mathbb{Z}_{15}$;
3. $\mathrm{FAR}(R^U_{k, 5}, R^V_{\ell, 5})$ for all $k, \ell \in \mathbb{Z}_{15}$ with $\mathrm{cyc}(k, \ell) \ge 2$.

To **transfer** a canonical bit $(B^U, \overline{B}^U)$ at $U$ to a canonical bit $(B^V, \overline{B}^V)$ at $V$, introduce an intermediate pair $(B^{\text{mid}}, \overline{B}^{\text{mid}})$, each connected by a fresh 5-step `BEQ` chain to $V$, and assert:
- $\mathrm{FAR}(V, B^{\text{mid}})$, $\mathrm{FAR}(V, \overline{B}^{\text{mid}})$, $\mathrm{FAR}(B^{\text{mid}}, \overline{B}^{\text{mid}})$;
- $\mathrm{FAR}(R^U_{k, 5}, B^{\text{mid}})$, $\mathrm{FAR}(R^U_{k, 5}, \overline{B}^{\text{mid}})$, $\mathrm{FAR}(R^V_{k, 5}, B^{\text{mid}})$, $\mathrm{FAR}(R^V_{k, 5}, \overline{B}^{\text{mid}})$ for all $k \in \mathcal{F}_{\{0, 5\}}$;
- $\mathrm{FAR}(B^U, \overline{B}^{\text{mid}}) \land \mathrm{FAR}(\overline{B}^U, B^{\text{mid}}) \land \mathrm{FAR}(B^{\text{mid}}, \overline{B}^V) \land \mathrm{FAR}(\overline{B}^{\text{mid}}, B^V)$.

**Lemma 9 (Exact Micro-Step Bit Transfer).**
*In every $\mathbb{R}^2$-model ($\sigma = 1$) of $\mathrm{Bridge}(U, V)$ and the transfer gadget above, for every cluster $c \in \mathcal{C}(U)$:*
$$\mathrm{val}_{B^V}\bigl(\mu_{U \to V}(c)\bigr) = \mathrm{val}_{B^U}(c).$$

*Proof.* Pick $p \in c$ and $p' \in c' := \mu_{U \to V}(c)$ with $d(p, p') \le 1$.
- **Step A ($U \to V$ on ring $R^U$):** Walk $p \to u_{k,1}(p) \to \dots \to u_k(p) \in I(R^U_{k,5})$ and $p' \to u_{k,1}(p') \to \dots \to u_k(p') \in I(R^U_{k,5})$ for all $k \in \mathbb{Z}_{15}$ (valid by $\mathrm{BEQ}(V, R^U_{k,1})$ and $\mathrm{FAR}(V, R^U_{k,5})$, so $u_0(p'), \dots, u_{14}(p')$ satisfies Lemma 4 around $p'$). For $k \in \{0, 5\}$, $d(u_{k,1}(p), u_{k,1}(p')) \le 1 + 1 + 1 = 3 < D$, so by $\mathrm{Iso}(R^U_{k,1})$ and Lemma 6(1) along $s = 1 \to 5$, $u_k(p) \sim u_k(p')$, hence $d(u_k(p), u_k(p')) < \delta = 1.06$. Let $x \in I(B^U), \overline{x} \in I(\overline{B}^U)$ be 5-step witnesses from $p$, and $y \in I(B^{\text{mid}}), \overline{y} \in I(\overline{B}^{\text{mid}})$ be 5-step witnesses from $p'$. By Lemma 7(1), $y, \overline{y} \in P_0(p'; u(p')) \cup P_5(p'; u(p'))$. If $\mathrm{val}_{B^U}(c) = 1$, then $x \in P_0(p; u(p))$; if $\overline{y} \in P_0(p'; u(p'))$, then
  $$d(x, \overline{y}) \le d(x, u_0(p)) + d(u_0(p), u_0(p')) + d(u_0(p'), \overline{y}) < \rho_P + \delta + \rho_P = 3.52 < 4,$$
  contradicting $\mathrm{FAR}(B^U, \overline{B}^{\text{mid}})$. Thus $\overline{y} \in P_5(p'; u(p'))$, and by $\mathrm{FAR}(B^{\text{mid}}, \overline{B}^{\text{mid}})$ ($\rho_P < 4$), $y \in P_0(p'; u(p'))$. Symmetrically, $\mathrm{val}_{B^U}(c) = 0 \implies y \in P_5(p'; u(p'))$.
- **Step B (Ring change $R^U \to R^V$ at the single point $p'$):** Let $v_0(p'), \dots, v_{14}(p')$ be 5-step witnesses of $R^V$ from $p'$. For $k \in \{0, 5\}$, $u_k(p')$ satisfies $4 < d(p', u_k(p')) \le 5$ and $d(u_k(p'), v_\ell(p')) > 4$ for all $\ell \in \mathcal{F}_{\{k\}}$ (by Bridge (3)), so Lemma 7(1) applied to $A = \{k\}$ forces $u_k(p') \in P_k(p'; v(p'))$, whence $d(u_k(p'), v_k(p')) < \rho_P = 1.23$. Meanwhile, $y$ is `FAR` from $\{v_\ell(p') : \ell \in \mathcal{F}_{\{0, 5\}}\}$, so $y \in P_0(p'; v(p')) \cup P_5(p'; v(p'))$. If $y \in P_0(p'; u(p'))$, then
  $$d(y, v_0(p')) \le d(y, u_0(p')) + d(u_0(p'), v_0(p')) < 2\rho_P = 2.46.$$
  By Lemma 7(3), every point in $P_5(p'; v(p'))$ has squared distance $> 32 > 2.46^2 = 6.0516$ from $v_0(p') \in P_0(p'; v(p'))$, so $y \in P_0(p'; v(p'))$. Then $\mathrm{FAR}(B^{\text{mid}}, \overline{B}^V)$ and $\mathrm{FAR}(B^V, \overline{B}^V)$ force $\overline{z} \in P_5(p'; v(p'))$ and $z \in P_0(p'; v(p'))$, i.e., $\mathrm{val}_{B^V}(c') = 1$. Symmetrically, $y \in P_5(p'; u(p')) \implies \mathrm{val}_{B^V}(c') = 0$. $\square$

---

## 4. The Full Reduction $\Phi(T, H, V)$

Fix a Wang tiling instance $(T, H, V)$ with $T = \{0, 1, \dots, m - 1\}$ ($m \ge 1$). Set macro-period $L = 15$ and micro-step $h = \frac{1}{50}$ ($50$ micro-steps per unit, $750$ micro-steps per macro-period). Construct the finite conjunction of `LNFS` literals $\Phi(T, H, V)$ in three layers:

1. **Layer 1 (2D Commutation Grid):**
   Variables $G_{i, j}$ for $(i, j) \in \mathbb{Z}_{15}^2$, with $\mathrm{Iso}(G_{i, j})$, $\mathrm{BEQ}(G_{i, j}, G_{i+1, j})$, and $\mathrm{BEQ}(G_{i, j}, G_{i, j+1})$ for all $(i, j) \in \mathbb{Z}_{15}^2$.
   - By Lemma 6, each $e_{i,j} := \mu_{G_{i,j} \to G_{i+1,j}}$ and $n_{i,j} := \mu_{G_{i,j} \to G_{i,j+1}}$ is a well-defined bijection satisfying $n_{i+1,j} \circ e_{i,j} = e_{i,j+1} \circ n_{i,j}$.
   - Define the **macro-moves** on $\mathcal{C}_{0,0} := \mathcal{C}(G_{0, 0})$:
     $$E_{\text{macro}} := e_{14,0} \circ \dots \circ e_{0,0}, \qquad N_{\text{macro}} := n_{0,14} \circ \dots \circ n_{0,0}.$$
     Tiling the $15 \times 15$ torus by $225$ commuting $1 \times 1$ squares yields **$E_{\text{macro}} \circ N_{\text{macro}} = N_{\text{macro}} \circ E_{\text{macro}}$** (both bijections on the non-empty set $\mathcal{C}_{0, 0}$).

2. **Layer 2 (East and North Micro-Rails with Macro-Ties):**
   - East rail $E_0, \dots, E_{749}$ with $E_{50i} := G_{i, 0}$ ($i \in \mathbb{Z}_{15}$) and $E_{750} := E_0 = G_{0,0}$; North rail $N_0, \dots, N_{749}$ with $N_{50j} := G_{0, j}$ ($j \in \mathbb{Z}_{15}$) and $N_{750} := N_0 = G_{0,0}$.
   - Every rail node $U$ carries $\mathrm{Iso}(U)$ (reusing Layer 1's 15-gon on $G_{i,0}, G_{0,j}$) plus $\mathrm{Iso}(R^U_{k, s})$ for $k \in \{0, 5\}, s \in \{1..5\}$.
   - Consecutive bridges $\mathrm{Bridge}(E_t, E_{t+1})$ and $\mathrm{Bridge}(N_t, N_{t+1})$ for all $t \in \{0, \dots, 749\}$.
   - **Macro-ties:** $\mathrm{BEQ}(G_{i, 0}, E_{50i + r})$ and $\mathrm{BEQ}(G_{0, i}, N_{50i + r})$ for all $i \in \mathbb{Z}_{15}$ and $r \in \{1, \dots, 49\}$ (for $r = 50$, $\mathrm{BEQ}(G_{i,0}, G_{i+1,0})$ and $\mathrm{BEQ}(G_{0,i}, G_{0,i+1})$ are already in Layer 1).

   **Lemma 10 (Rail-to-Macro Synchronization).**
   *Writing $e^{(t)} := \mu_{E_t \to E_{t+1}}$, we have $e^{(50i+49)} \circ \dots \circ e^{(50i)} = e_{i, 0}$ for every $i \in \mathbb{Z}_{15}$, hence $e^{(749)} \circ \dots \circ e^{(0)} = E_{\text{macro}}$. Symmetrically, $n^{(749)} \circ \dots \circ n^{(0)} = N_{\text{macro}}$.*

   *Proof.* Fix $p \in c \in \mathcal{C}(G_{i,0})$. Prove by induction on $r \in \{0, \dots, 50\}$ that $c_r := e^{(50i+r-1)} \circ \dots \circ e^{(50i)}(c) \in \mathcal{C}(E_{50i+r})$ contains a point $q_r^*$ with $d(p, q_r^*) \le 1$. Base $r = 0$: $q_0^* = p$. Step $r \to r+1$: by $\mathrm{BEQ}(E_{50i+r}, E_{50i+r+1})$, there is $q_{r+1} \in c_{r+1}$ with $d(q_r^*, q_{r+1}) \le 1$, so $d(p, q_{r+1}) \le 2$; by the macro-tie $\mathrm{BEQ}(G_{i,0}, E_{50i+r+1})$, there is $q_{r+1}^* \in I(E_{50i+r+1})$ with $d(p, q_{r+1}^*) \le 1$. Then $d(q_{r+1}, q_{r+1}^*) \le 3 < D$, so $q_{r+1}^* \in [q_{r+1}] = c_{r+1}$ by Lemma 5. At $r = 50$, $q_{50}^* \in c_{50} \cap I(G_{i+1,0})$ has $d(p, q_{50}^*) \le 1$, so $c_{50} = e_{i,0}(c)$ by Lemma 6(1). $\square$

3. **Layer 3 (One-Hot Tile Encoding, Rail Transport, and Local Adjacency):**
   - At $G_{0, 0}$, place $3m$ canonical bits: $T_0, \dots, T_{m-1}$ (current tile), $T^W_0, \dots, T^W_{m-1}$ (West neighbor's tile), and $T^S_0, \dots, T^S_{m-1}$ (South neighbor's tile).
   - For each $a \in T$, chain $750$ micro-step bit transfers along the East rail from $T_a$ at $E_0 = G_{0,0}$ to $T^W_a$ at $E_{750} = G_{0,0}$, and $750$ transfers along the North rail from $T_a$ at $N_0 = G_{0,0}$ to $T^S_a$ at $N_{750} = G_{0,0}$.
   - At $G_{0, 0}$, enforce the local 2/3-CNF via Section 3.2:
     - **At-most-one:** 2-clause $\neg(t_a \land t_b)$ for all $0 \le a < b < m$;
     - **At-least-one:**
       - $m = 1$: 2-clause $\neg(\neg t_0 \land \neg t_0)$;
       - $m = 2$: 2-clause $\neg(\neg t_0 \land \neg t_1)$;
       - $m \ge 3$: introduce $m - 2$ canonical Tseitin bits $z_1, \dots, z_{m-2}$ at $G_{0,0}$ and assert the $(m - 2)$ 3-clauses $(t_0 \lor t_1 \lor z_1)$, $(\neg z_{j-1} \lor t_j \lor z_j)$ ($2 \le j \le m - 2$), and the 2-clause $(\neg z_{m-2} \lor t_{m-1})$;
     - **Horizontal adjacency:** 2-clause $\neg(t^W_a \land t_b)$ for all $(a, b) \in T^2 \setminus H$;
     - **Vertical adjacency:** 2-clause $\neg(t^S_a \land t_b)$ for all $(a, b) \in T^2 \setminus V$.

The reduction $(T, H, V) \mapsto \Phi(T, H, V)$ is computable in polynomial time (size $O(m^2)$ plus fixed constant grid/rail overhead).

---

## 5. Proof of Equisatisfiability (Soundness & Completeness)

### 5.1 Completeness ($\mathbb{R}^2$-Model $\implies$ Valid $\mathbb{Z}^2$-Tiling)

Suppose $M = (\mathbb{R}^2, d, I, \sigma)$ satisfies $\Phi(T, H, V)$.
1. By Lemma 1, $\sigma > 0$; rescaling $\mathbb{R}^2$ gives $\sigma = 1$.
2. By Layer 1, $\mathcal{C}_{0,0}$ is non-empty and carries commuting bijections $E_{\text{macro}}, N_{\text{macro}}$.
3. By Lemma 8 and Section 3.2, every $c \in \mathcal{C}_{0,0}$ assigns well-defined bits $t_a(c), t^W_a(c), t^S_a(c) \in \{0, 1\}$. The at-most-one and at-least-one clauses ensure that for every $c \in \mathcal{C}_{0,0}$ there is a unique tile $\tau(c) \in T$ with $t_{\tau(c)}(c) = 1$ (for $m \ge 3$, if all $t_a(c) = 0$ then induction on the Tseitin clauses gives $z_1(c) = \dots = z_{m-2}(c) = 1$, contradicting $(\neg z_{m-2} \lor t_{m-1})$).
4. By Lemma 9 and Lemma 10, for every $c \in \mathcal{C}_{0,0}$ and $a \in T$:
   $$t^W_a(E_{\text{macro}}(c)) = t_a(c), \qquad t^S_a(N_{\text{macro}}(c)) = t_a(c).$$
   Applying the horizontal exclusion clauses at $E_{\text{macro}}(c)$ yields $(\tau(c), \tau(E_{\text{macro}}(c))) \in H$; applying the vertical exclusion clauses at $N_{\text{macro}}(c)$ yields $(\tau(c), \tau(N_{\text{macro}}(c))) \in V$.
5. Fix any $c_0 \in \mathcal{C}_{0,0}$ and define $f : \mathbb{Z}^2 \to T$ by
   $$f(x, y) := \tau\bigl(E_{\text{macro}}^x \circ N_{\text{macro}}^y(c_0)\bigr) \qquad ((x, y) \in \mathbb{Z}^2).$$
   Because $E_{\text{macro}}$ and $N_{\text{macro}}$ are commuting bijections, setting $c = E_{\text{macro}}^x N_{\text{macro}}^y(c_0)$ gives $E_{\text{macro}}(c) = E_{\text{macro}}^{x+1} N_{\text{macro}}^y(c_0)$ and $N_{\text{macro}}(c) = E_{\text{macro}}^x N_{\text{macro}}^{y+1}(c_0)$, so $(f(x,y), f(x+1,y)) \in H$ and $(f(x,y), f(x,y+1)) \in V$ for all $(x,y) \in \mathbb{Z}^2$.

### 5.2 Soundness (Valid $\mathbb{Z}^2$-Tiling $\implies$ Explicit $\mathbb{R}^2$-Model)

Conversely, let $f : \mathbb{Z}^2 \to T$ be a valid Wang tiling. Work at scale $S = 10000$ ($\sigma = 10000$, $2\sigma = 20000$, $4\sigma = 40000$, $h = 200$, $L = 150000$, equivalently divide all coordinates below by $10000$ for $\sigma = 1$). Let `RING15[k][s]` ($k \in \mathbb{Z}_{15}$, $s \in \{0..4\}$) be the exact integer 15-gon chains of `notes/attack-5-verify.py` (with radii $\approx 9700, 19690, 29680, 39670, 49660$).

Interpret every variable as a non-empty subset of $\mathbb{R}^2$ indexed by $(x, y) \in \mathbb{Z}^2$:
- **Grid & Rails:**
  - $I(G_{i, j}) := \{(L x + S i, L y + S j) : x, y \in \mathbb{Z}\}$,
  - $I(E_t) := \{(L x + h t, L y) : x, y \in \mathbb{Z}\}$ ($0 \le t \le 749$),
  - $I(N_t) := \{(L x, L y + h t) : x, y \in \mathbb{Z}\}$ ($0 \le t \le 749$).
- **15-Gons:** for every variable $X$ carrying $\mathrm{Iso}(X)$, set $I(R^X_{k, s}) := I(X) + \text{RING15}[k][s - 1]$.
- **Bits, Transfers, Copies, and Selectors:** for each cell $(x, y) \in \mathbb{Z}^2$:
  - At $G_{0,0}$ cell center $p_{x,y} = (L x, L y)$: set $t_a(x, y) = \mathbf{1}[f(x, y) = a]$, $t^W_a(x, y) = \mathbf{1}[f(x-1, y) = a]$, $t^S_a(x, y) = \mathbf{1}[f(x, y-1) = a]$. For $m \ge 3$, set $z_j(x, y) = \mathbf{1}[f(x, y) > j]$ ($1 \le j \le m - 2$).
  - Along the East rail ($1 \le t \le 749$), at $(L x + h t, L y)$ set $b^{(E, t)}_a(x, y) = \mathbf{1}[f(x, y) = a]$; along the North rail ($1 \le t \le 749$), at $(L x, L y + h t)$ set $b^{(N, t)}_a(x, y) = \mathbf{1}[f(x, y) = a]$.
  - Each bit variable on pocket-pair $(s_1, s_2)$ with value $b \in \{0, 1\}$ at base point $q$ places its 5-step chain at $q + \text{RING15}[s_1][0..4]$ if $b = 1$, and at $q + \text{RING15}[s_2][0..4]$ if $b = 0$ (and its complement at the opposite index).
  - For each micro-step transfer $U \to V$ ($V = U + \Delta$, $\Delta \in \{(h,0), (0,h)\}$), $B^{\text{mid}}$ and its 4 intermediate chain variables share the exact points of $B^U$ (centered at $U$; note at $t = 749 \to 750$, $(L x + 749 h, L y) + (h, 0) = (L(x+1), L y)$ matches $t^W_a(x+1, y) = \mathbf{1}[f(x, y) = a] = b^{(E, 749)}_a(x, y)$, and symmetrically for the North rail!).
  - For each 3-clause $\neg(a_1 \land a_2 \land a_3)$ at $p_{x,y}$, since the clause holds there is a first $j \in \{1, 2, 3\}$ with $a_j = 0$; place the selector $S$'s 5-step chain at $p_{x,y} + \text{RING15}[5(j-1)][0..4]$.

**Verification of all literals in the standard model** (machine-verified in exact integer arithmetic in `notes/attack-5-verify.py`):
- **Non-emptiness:** every variable receives one point per $(x, y) \in \mathbb{Z}^2$.
- **All `BEQ` literals:** every grid edge has $d^2 = 10000^2 \le S^2$; every macro-tie has $d \le 50 h = 10000$; every micro-step has $d = 200 \le 10000$; every 15-gon, bit, copy, selector, and bridge step has $d^2 \le 99818225 < 10^8 = S^2$ in both directions (every point in $I(M_s)$ is paired bijectively with its cell's point in $I(M_{s\pm 1})$).
- **All within-cell $\neg\mathrm{NEAR}$ and `FAR` literals:**
  - Center to outer ring (including $(h,0)$ and $(0,h)$ micro-shifts): $d^2 \ge 2446291600 > 1.6 \times 10^9 = (4S)^2$.
  - 15-gon 1-steps: $d^2 \ge 426386665 > 4 \times 10^8 = (2S)^2$.
  - 15-gon $\ge 2$-steps (including East/North micro-shifts for bridges and $B^{\text{mid}}$): $d^2 \ge 1615879204 > 1.6 \times 10^9 = (4S)^2$.
  - Every copy, 2-clause, 3-clause, and transfer `FAR` pair connects vertices of cyclic distance $\ge 2$ on `RING15`, hence $d^2 \ge 1615879204 > (4S)^2$.
- **All cross-cell $\neg\mathrm{NEAR}$ and `FAR` literals:** any two points belonging to distinct cells $(x, y) \neq (x', y')$ have cell-center separation $\ge L = 150000$, and every attached point lies strictly within radius $50000$ of its cell center (indeed $\max r_5 < 49900$). By the triangle inequality, their distance is strictly greater than $150000 - 2 \cdot 50000 = 50000 > 40000 = 4S > 2S$.

Hence $M \models \Phi(T, H, V)$. Combining Sections 5.1 and 5.2 completes the reduction and proves Theorem 1. $\square$

---

## 6. Verification Summary

Command:
```text
.venv/bin/python -B -W error -u targets/du-alechina-jair5140-lnfs-lbpt-r2-decid/notes/attack-5-verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=7633 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | ALG_IDS=50 GAUSS_ANGLES=8 | RING15 max_beq2=99818225 min_adj2=426386665 min_far2=1615879204 wrap=17280 | GADGETS masks=150 copy=24 c2=6 c3=8 transfer=36 | ONEHOT_TSEITIN=62 | CONCRETE_MODELS=5964 | SIGMA0_LBPT=49 | ALL_CHECKS_PASSED
```

Checks verified (zero floats, stdlib-only `ast`/`sys`, `Add`/`Sub`/`Mult` only):
1. `ALG_IDS=50`: exact polynomial identities for $\cos\theta < \frac{37}{40}$ and $\cos\theta < \frac{17}{25}$, convex quadratic cluster-isolation endpoints ($-131 < 0$, $-14364 < 0$), pocket diameter ($< 1.23$), pocket separation ($d^2 > 32$), and all cluster/commutation/sync/transfer/wrapping margins.
2. `GAUSS_ANGLES=8`: exact quadrant-tracked Gaussian-integer certificates for all 8 angle inequalities in Lemma 3.
3. `RING15`: exact integer 15-gon at scale $10000$, all `BEQ` ($\max d^2 = 99818225 \le 10^8$), $\neg\mathrm{NEAR}$ ($\min d^2 = 426386665 > 4\cdot 10^8$), `FAR` including East/North micro-shifts ($\min d^2 = 1615879204 > 1.6\cdot 10^9$), and `17280` cross-cell periodic wrapping checks.
4. `GADGETS`: all 9 pocket masks (`masks=150`), all 6 pocket-pair copy gadgets (`copy=24`), 2-clause & unit-clause gadgets (`c2=6`), 3-clause gadget across all 8 assignments (`c3=8`), and micro-step bit transfer across both bits and both directions (`transfer=36`).
5. `ONEHOT_TSEITIN=62`: exhaustive truth-table verification of one-hot + Tseitin CNF for $m = 1, 2, 3, 4, 5$.
6. `CONCRETE_MODELS=5964`: full 9-cell concrete integer models for both a 2-tile checkerboard tiling and a 3-tile diagonal-stripe tiling, checking grid `BEQ`, rail macro-ties, full copy chains $t_a \to C \to D \to \overline{D}$, one-hot, Tseitin 3-clause, and $H$/$V$ cross-cell `FAR` pairs.
7. `SIGMA0_LBPT=49`: exhaustive $\sigma = 0$ non-empty-set check and linear `LNFS` $\to$ `LBPT` literal translation check.

## Scope and Non-Claims

- Resolves the open decidability question in Du & Alechina (JAIR 56, 2016, p. 734) for **both** `LNFS` and `LBPT` over $\mathbb{R}^2$ in the negative (undecidable, $\Pi^0_1$-hard), under the exact semantics of Definition 3 (arbitrary non-empty subsets of $\mathbb{R}^2$, $\sigma \in \mathbb{R}_{\ge 0}$).
- Does **not** claim an upper bound in the arithmetical/analytical hierarchy beyond $\Pi^0_1$-hardness, nor does it make any claim about fragments restricted to bounded/finite/convex geometries (though note as an immediate corollary that choosing an aperiodic Wang tileset yields a satisfiable `LNFS` formula with zero bounded $\mathbb{R}^2$-models, since any finite $\mathcal{C}_{0,0}$ with commuting bijections $E_{\text{macro}}, N_{\text{macro}}$ forces a periodic tiling).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
