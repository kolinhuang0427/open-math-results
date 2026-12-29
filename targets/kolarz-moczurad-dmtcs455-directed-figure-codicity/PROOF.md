# `DIRECTED-FIGURE-CODE` Is $\mathsf{PSPACE}$-Complete

**Source Problem.** Michał Kolarz and Włodzimierz Moczurad, *"Directed figure codes are decidable"*, *DMTCS* **11:2** (2009), pp. 1–14 (`doi:10.46298/dmtcs.455`), Section 7 (p. 12).

---

## 1. Definitions and Main Theorem

Following Definitions 1–3 of Kolarz & Moczurad (2009), fix a finite non-empty alphabet $\Sigma$ and an associative merging function $m : \Sigma \times \Sigma \to \Sigma$. For $u = (u_x, u_y), v = (v_x, v_y) \in \mathbb{Z}^2$, set $\operatorname{dist}(u, v) = |u_x - v_x| + |u_y - v_y|$, and for $D \subseteq \mathbb{Z}^2$ let $\Gamma(D) = \{v \in \mathbb{Z}^2 : \min_{u \in D} \operatorname{dist}(u, v) \le 1\}$. A **directed figure** over $\Sigma$ is a quadruple $f = (D, b, e, \ell)$ with finite non-empty 4-connected $D \subseteq \mathbb{Z}^2$, $b \in D$, $e \in \Gamma(D)$, and $\ell : D \to \Sigma$, considered up to translation $\tau_u$ ($u \in \mathbb{Z}^2$). Its translation vector is $\operatorname{tran}(f) = e - b$. (We also include the empty figure $\varepsilon = (\emptyset, (0,0), (0,0), \{\})$.)

For $x = (D_x, b_x, e_x, \ell_x)$ and $y = (D_y, b_y, e_y, \ell_y)$, their $m$-catenation is
$$x \circ_m y = (D_x \cup \tau_{e_x - b_y}(D_y),\; b_x,\; \tau_{e_x - b_y}(e_y),\; \ell),$$
where $\ell(z)$ equals $\ell_x(z)$ on $D_x \setminus D'_y$, $\tau_{e_x - b_y}(\ell_y)(z)$ on $D'_y \setminus D_x$, and $m(\ell_x(z), \tau_{e_x - b_y}(\ell_y)(z))$ on $D_x \cap D'_y$ (with $D'_y = \tau_{e_x - b_y}(D_y)$). The two projections $\pi_1(a, b) = a$ (first-write-wins) and $\pi_2(a, b) = b$ (last-write-wins) are associative merging functions.

A finite set $X \subseteq \Sigma^\diamond_m$ is a **code** if for all $x_1, \dots, x_k, y_1, \dots, y_l \in X$,
$$x_1 \circ_m \dots \circ_m x_k = y_1 \circ_m \dots \circ_m y_l \implies k = l \text{ and } x_i = y_i \text{ for all } 1 \le i \le k.$$
(Note: $k, l \ge 1$ since $\varepsilon \notin X$ is standard; even if $\varepsilon \in X$, $\varepsilon$ makes $X$ trivially a non-code because $\varepsilon \circ_m \varepsilon = \varepsilon$.)

**Decision problem `DIRECTED-FIGURE-CODE`.** Given finite non-empty $\Sigma$, an associative merging function $m : \Sigma \times \Sigma \to \Sigma$ (as a table), and a finite set $X \subseteq \Sigma^\diamond_m$ of directed figures (each specified explicitly by its list of pixels $(p, \ell(p))$, start point $b$, and end point $e$), decide whether $X$ is a code.

**Main Theorem.** `DIRECTED-FIGURE-CODE` is $\mathsf{PSPACE}$-complete. Moreover, it remains $\mathsf{PSPACE}$-complete even when restricted to:
1. the fixed binary alphabet $\Sigma = \{0, 1\}$,
2. the fixed merging function $m = \pi_2$ (or $m = \pi_1$), and
3. uniform constant translation vector $\operatorname{tran}(x) = (2, 0)$ for every $x \in X$ (so $X$ is one-sided with angle $\alpha = 0$ between all translation vectors).

*(Remark: Section 7 of Kolarz & Moczurad (2009) noted that as the angle $\alpha \to 0$, their algorithm resembles the polynomial-time Sardinas–Patterson algorithm. Our theorem shows that even at $\alpha = 0$ the problem is already $\mathsf{PSPACE}$-complete — capturing the full complexity of the general problem.)*

---

## 2. Upper Bound: `DIRECTED-FIGURE-CODE` $\in \mathsf{PSPACE}$

We prove that non-codicity lies in $\mathsf{NPSPACE}$; by Savitch's theorem ($\mathsf{NPSPACE} = \mathsf{PSPACE}$) and $\mathsf{PSPACE} = \mathsf{coPSPACE}$, `DIRECTED-FIGURE-CODE` $\in \mathsf{PSPACE}$.

If $X = \emptyset$, then $X$ is trivially a code; reject immediately. Otherwise, normalize every $x \in X$ by translation so that $\operatorname{begin}(x) = (0, 0)$. If $\varepsilon \in X$, accept (not a code). If two distinct input descriptions represent the same figure up to translation, $X$ as a set merges duplicates; we assume $X$ contains pairwise distinct non-empty figures. Let
$$M = \max_{x \in X} \max_{p \in \operatorname{dom}(x) \cup \{\operatorname{end}(x)\}} \|p\|_\infty.$$
Because $\operatorname{dom}(x)$ is 4-connected, $(0, 0) \in \operatorname{dom}(x)$, and $\operatorname{end}(x) \in \Gamma(\operatorname{dom}(x))$, every point $p \in \operatorname{dom}(x) \cup \{\operatorname{end}(x)\}$ lies within $\ell_1$-distance at most $|\operatorname{dom}(x)|$ of $(0, 0)$, so $M \le \max_{x \in X} |\operatorname{dom}(x)|$ is bounded by the input size $N$.

### 2.1. Polynomial-Time One-Sidedness Test (Step 2)

Write $v_i = \operatorname{tran}(x_i) \in \mathbb{Z}^2$ ($\|v_i\|_\infty \le M$). If some $v_i = (0, 0)$, then by Theorem 1 of Kolarz & Moczurad (2009) (pigeonhole on labellings of the fixed domain of $x_i^t$), $x_i^a = x_i^b$ for some $1 \le a < b$, so $X$ is not a code; accept immediately.

Otherwise, all $v_i \ne (0, 0)$. Sort the distinct rays $\mathbb{R}_{>0} v_i$ counterclockwise around $(0, 0)$ (using exact integer half-plane tests and 2D cross products $a \times b = a_x b_y - a_y b_x$). Let $r_1, \dots, r_s$ be representative vectors from $\{v_1, \dots, v_n\}$ for the distinct rays in cyclic CCW order (indices mod $s$).

**Claim 2.1.**
1. If $s = 1$, then $w = r_1$ satisfies $\|w\|_\infty \le M$ and $w \cdot v_i \ge 1$ for all $i$.
2. If $s \ge 2$ and some consecutive pair satisfies $r_a \times r_{a+1} < 0$, set $u = r_{a+1}$, $v = r_a$, and $w = (v_y - u_y, u_x - v_x)$. Then $d := u \times v \ge 1$, $\|w\|_\infty \le 2M$, $w \cdot u = w \cdot v = d \ge 1$, every $v_i$ lies in the closed convex cone $\operatorname{cone}(u, v) = \{\lambda u + \mu v : \lambda, \mu \in \mathbb{Q}_{\ge 0}\}$, and $w \cdot v_i \ge 1$ for all $i$.
3. Otherwise (either two rays are antiparallel, or $s \ge 3$ and $r_a \times r_{a+1} > 0$ for all $a$), there exist non-negative integers $\alpha_1, \dots, \alpha_n$, not all zero, with $\sum_i \alpha_i v_i = (0, 0)$, so by Theorem 1 of Kolarz & Moczurad (2009), $X$ is not a code.

*Proof.* (1) Clear since $v_i$ is a positive rational multiple of $r_1$, so $r_1 \cdot v_i \in \mathbb{Z}_{>0}$.
(2) The CCW gap from $r_a$ to $r_{a+1}$ exceeds $\pi$, so all other rays lie in the closed CCW arc from $u = r_{a+1}$ to $v = r_a$, which has angle strictly less than $\pi$ (since $u \times v = -(r_a \times r_{a+1}) \ge 1$). Thus every $v_i \in \operatorname{cone}(u, v)$. Direct calculation gives
$$w \cdot u = (v_y - u_y) u_x + (u_x - v_x) u_y = u_x v_y - u_y v_x = d,$$
$$w \cdot v = (v_y - u_y) v_x + (u_x - v_x) v_y = u_x v_y - u_y v_x = d.$$
Hence $w \cdot v_i > 0$, and since $w, v_i \in \mathbb{Z}^2$, $w \cdot v_i \ge 1$. Clearly $\|w\|_\infty \le \|u\|_\infty + \|v\|_\infty \le 2M$.
(3) If $r_a$ and $r_b$ are antiparallel, then $(|r_{bx}| + |r_{by}|) r_a + (|r_{ax}| + |r_{ay}|) r_b = (0, 0)$ with positive integer coefficients. Otherwise $s \ge 3$ and all consecutive cross products are strictly positive. Pick the smallest $a \ge 2$ with $r_1 \times r_a \le 0$ (exists since no ray is left unvisited and the total angle is $2\pi > \pi$). Antiparallelism is already ruled out, so $r_1 \times r_{a-1} > 0$, $r_1 \times r_a < 0$, and $r_{a-1} \times r_a > 0$. By the 2D Cramer/Jacobi identity,
$$(r_{a-1} \times r_a)\, r_1 + (r_a \times r_1)\, r_{a-1} + (r_1 \times r_{a-1})\, r_a = (0, 0),$$
and all three coefficients are strictly positive integers. $\square$

Testing (1)–(3) runs in polynomial time. If (3) holds, the $\mathsf{NPSPACE}$ machine accepts immediately.

### 2.2. Exact Integer Bounding Box

Assume now that (1) or (2) holds, with $w \in \mathbb{Z}^2$ ($\|w\|_\infty \le 2M$), $u, v \in \{v_1, \dots, v_n\}$ ($u = v = r_1$ if $s = 1$; $d = u \times v \ge 1$ if $s \ge 2$). Set
$$n_S = (u_y, -u_x), \qquad n_N = (-v_y, v_x).$$
Notice that for every $t = \lambda u + \mu v \in \operatorname{cone}(u, v)$ ($\lambda, \mu \ge 0$):
$$n_S \cdot t = -\mu d \le 0, \qquad n_N \cdot t = -\lambda d \le 0, \qquad w \cdot t = (\lambda + \mu) d = -(n_S \cdot t + n_N \cdot t) \ge 0.$$
(When $s = 1$, $d = 0$, $n_S = -n_N$, and $n_S \cdot t = n_N \cdot t = 0$, $w \cdot t \ge 0$.)

Define the non-negative integer thresholds (over all $x \in X$ and $p \in \operatorname{dom}(x) \cup \{\operatorname{end}(x)\}$):
$$R_E = \max_{x, p} w \cdot p, \quad R_W = \max_{x, p} (-w) \cdot p, \quad R_S = \max_{x, p} n_S \cdot p, \quad R_N = \max_{x, p} n_N \cdot p.$$
All four are non-negative (since $p = (0, 0) \in \operatorname{dom}(x)$), $R_E \ge 1$ (since $w \cdot \operatorname{end}(x) \ge 1$), and $R_E, R_W \le 4M^2$, $R_S, R_N \le 2M^2$.

For any $e \in \mathbb{Z}^2$, define the future region and immutable past region:
$$CE^+(e) = \{p \in \mathbb{Z}^2 : (-w) \cdot (p - e) \le R_W,\; n_S \cdot (p - e) \le R_S,\; n_N \cdot (p - e) \le R_N\},$$
$$CE^-(e) = \mathbb{Z}^2 \setminus CE^+(e).$$
For any $x \in X^\diamond_m$ (normalized with $\operatorname{begin}(x) = (0, 0)$), write $CE^\pm(x) = CE^\pm(\operatorname{end}(x))$.

**Claim 2.2 (Monotonicity and immutability).** For all $x, y \in X^\diamond_m$ (with $\operatorname{begin}(x) = \operatorname{begin}(y) = (0, 0)$):
1. $\tau_{\operatorname{end}(x)}(\operatorname{dom}(y) \cup \{\operatorname{end}(y)\}) \subseteq CE^+(x)$. Hence no pixel in $CE^-(x)$ is ever added or overwritten when extending $x$ to $x \circ_m y$.
2. $CE^+(x \circ_m y) \subseteq CE^+(x)$ (equivalently $CE^-(x) \subseteq CE^-(x \circ_m y)$).

*Proof.* Write $y = y_1 \circ_m \dots \circ_m y_r$ ($y_j \in X$). Any $p \in \operatorname{dom}(y) \cup \{\operatorname{end}(y)\}$ has the form $p = t + q$ where $t = \sum_{j=1}^{i-1} \operatorname{tran}(y_j) \in \operatorname{cone}(u, v)$ and $q \in \operatorname{dom}(y_i) \cup \{\operatorname{end}(y_i)\}$ (with $i = r$ for $p = \operatorname{end}(y)$). Thus $(-w) \cdot p = -w \cdot t + (-w) \cdot q \le R_W$, $n_S \cdot p = n_S \cdot t + n_S \cdot q \le R_S$, and $n_N \cdot p = n_N \cdot t + n_N \cdot q \le R_N$, proving (1). For (2), $t' = \operatorname{end}(y) \in \operatorname{cone}(u, v)$ satisfies $(-w) \cdot t' \le 0$, $n_S \cdot t' \le 0$, $n_N \cdot t' \le 0$; hence if $p \in CE^+(\operatorname{end}(x) + t')$, then $(-w)\cdot(p - \operatorname{end}(x)) = (-w)\cdot(p - \operatorname{end}(x) - t') - w \cdot t' \le R_W$, and similarly for $n_S, n_N$. $\square$

**Claim 2.3 (Polynomial bounding box).** Set $D = R_W + R_E + 2M$ and $B_0 = \max(R_S, R_N) + R_E + D$. Define
$$B_{\mathrm{box}} = 2M \cdot (R_E + 2M + B_0) + 1 \le O(M^3).$$
Let $(x, y) \in (X^+_m)^2$ (non-empty figures, where $X^+_m = X^\diamond_m \setminus \{\varepsilon\}$, normalized with $\operatorname{begin}(x) = \operatorname{begin}(y) = (0, 0)$) satisfy:
- $|w \cdot (\operatorname{end}(x) - \operatorname{end}(y))| \le R_E$, and
- $(x, y) \prec^* (z, z)$ for some $z \in X^\diamond_m$ (i.e., $z = x \circ_m x' = y \circ_m y'$ for some $x', y' \in X^\diamond_m \cup \{\varepsilon\}$).

Then:
1. $\|\operatorname{end}(y) - \operatorname{end}(x)\|_\infty \le B_{\mathrm{box}}$.
2. Every $p \in \operatorname{dom}(x) \cap (CE^+(x) \cup CE^+(y))$ satisfies $\|p - \operatorname{end}(x)\|_\infty \le B_{\mathrm{box}}$, and every $p \in \operatorname{dom}(y) \cap (CE^+(x) \cup CE^+(y))$ satisfies $\|p - \operatorname{end}(x)\|_\infty \le 2 B_{\mathrm{box}}$.

*Proof.* First observe a helper Cramer bound: if $\Delta \in \mathbb{Z}^2$ satisfies $|w \cdot \Delta| \le A_w$, $|n_S \cdot \Delta| \le A_\perp$, and $|n_N \cdot \Delta| \le A_\perp$, then:
- If $s \ge 2$: $\det \begin{pmatrix} u_y & -u_x \\ -v_y & v_x \end{pmatrix} = -d$ with $d \ge 1$, so by Cramer's rule,
  $$|\Delta_x| = \frac{|v_x (n_S \cdot \Delta) + u_x (n_N \cdot \Delta)|}{d} \le 2M A_\perp, \qquad |\Delta_y| = \frac{|v_y (n_S \cdot \Delta) + u_y (n_N \cdot \Delta)|}{d} \le 2M A_\perp.$$
- If $s = 1$: $\det \begin{pmatrix} r_{1x} & r_{1y} \\ r_{1y} & -r_{1x} \end{pmatrix} = -(r_{1x}^2 + r_{1y}^2)$ with $r_{1x}^2 + r_{1y}^2 \ge 1$, so
  $$|\Delta_x|, |\Delta_y| \le M (A_w + A_\perp) \le 2M \max(A_w, A_\perp).$$
In both cases, $\|\Delta\|_\infty \le 2M \max(A_w, A_\perp)$.

For (1), since $\operatorname{end}(y) \in \Gamma(\operatorname{dom}(y))$, pick $q_y \in \operatorname{dom}(y) \subseteq \operatorname{dom}(z) = \operatorname{dom}(x \circ_m x')$ with $\|q_y - \operatorname{end}(y)\|_1 \le 1$. Set $\Delta = q_y - \operatorname{end}(x)$. Since $\|w\|_\infty \le 2M$, we have $|w \cdot (q_y - \operatorname{end}(y))| \le 2M$, so
$$-D \le -R_E - 2M \le w \cdot \Delta \le R_E + 2M.$$
Also, either $q_y \in \operatorname{dom}(x)$, in which case write $q_y = \operatorname{end}(x) - t + r$ with $t \in \operatorname{cone}(u, v)$ and $r \in \operatorname{dom}(x_i)$ (so $w \cdot t = w \cdot r - w \cdot \Delta \le R_E + D$; since $-n_S \cdot t, -n_N \cdot t \le w \cdot t$ — as $n_S \cdot t, n_N \cdot t \le 0$ and $w \cdot t = (-n_S \cdot t) + (-n_N \cdot t)$ for $s \ge 2$, while $n_S \cdot t = n_N \cdot t = 0 \le w \cdot t$ for $s = 1$ — this gives $n_S \cdot \Delta = n_S \cdot r - n_S \cdot t \le R_S + R_E + D \le B_0$ and $n_N \cdot \Delta \le R_N + R_E + D \le B_0$), or $q_y \in \operatorname{dom}(x \circ_m x') \setminus \operatorname{dom}(x)$, in which case by Claim 2.2(1), $q_y \in CE^+(x)$, so $n_S \cdot \Delta \le R_S \le B_0$ and $n_N \cdot \Delta \le R_N \le B_0$. For $s \ge 2$, since $n_S \cdot \Delta + n_N \cdot \Delta = -w \cdot \Delta \ge -(R_E + 2M)$, we obtain $n_S \cdot \Delta \ge -(R_E + 2M) - B_0$ and $n_N \cdot \Delta \ge -(R_E + 2M) - B_0$; thus $|n_S \cdot \Delta|, |n_N \cdot \Delta| \le R_E + 2M + B_0$. For $s = 1$, $n_S = -n_N$ gives $|n_S \cdot \Delta| = |n_N \cdot \Delta| \le B_0$. Note also $A_w = \max(D, R_E + 2M) = D \le B_0$. By the helper bound, $\|\Delta\|_\infty \le 2M(R_E + 2M + B_0)$, so $\|\operatorname{end}(y) - \operatorname{end}(x)\|_\infty \le \|\Delta\|_\infty + 1 \le B_{\mathrm{box}}$.

For (2), take $p \in \operatorname{dom}(x) \cap (CE^+(x) \cup CE^+(y))$ and set $\Delta = p - \operatorname{end}(x)$. Write $p = \operatorname{end}(x) - t + r$ with $t \in \operatorname{cone}(u, v)$ and $r \in \operatorname{dom}(x_i)$, so $w \cdot \Delta = w \cdot r - w \cdot t \le R_E$. Since $p \in CE^+(x) \cup CE^+(y)$ and $w \cdot (\operatorname{end}(x) - \operatorname{end}(y)) \le R_E$, we have $w \cdot \Delta \ge -R_W - R_E \ge -D$. Thus $w \cdot t \le R_E + D$, yielding $n_S \cdot \Delta \le R_S + R_E + D \le B_0$ and $n_N \cdot \Delta \le R_N + R_E + D \le B_0$. Again, for $s \ge 2$ the identity $n_S \cdot \Delta + n_N \cdot \Delta = -w \cdot \Delta \ge -R_E$ yields $|n_S \cdot \Delta|, |n_N \cdot \Delta| \le R_E + B_0$ (and for $s = 1$, $n_S = -n_N$ gives $|n_S \cdot \Delta| = |n_N \cdot \Delta| \le B_0 \le R_E + B_0$), so by the helper bound $\|\Delta\|_\infty \le 2M(R_E + B_0) \le B_{\mathrm{box}}$. The bound for $p \in \operatorname{dom}(y) \cap (CE^+(x) \cup CE^+(y))$ follows by symmetry and the triangle inequality with (1). $\square$

### 2.3. Exact $\mathsf{NPSPACE}$ Algorithm (Fixing Step 5 of Kolarz & Moczurad 2009)

**Subtle omission in Kolarz & Moczurad (2009), p. 6 and Step 5 (p. 9).** Because $m$ need not be left-cancellative, $X$ can fail to be a code via $p \circ_m u_1 \circ_m \dots = p \circ_m v_1 \circ_m \dots$ ($p \in X^+_m$, $u_1 \ne v_1$) even when no pair of distinct first figures $u_1 \ne v_1 \in X$ initiates a double factorization. Concrete counterexample over $\Sigma = \{a, b, c\}$ with $m = \pi_1$:
$$x_0 = \bigl(\{(0,0),(1,0)\},(0,0),(1,0),\{(0,0)\mapsto a,(1,0)\mapsto a\}\bigr),$$
$$x_1 = \bigl(\{(0,0)\},(0,0),(1,0),\{(0,0)\mapsto b\}\bigr), \qquad y_1 = \bigl(\{(0,0)\},(0,0),(1,0),\{(0,0)\mapsto c\}\bigr).$$
Then $x_0 \circ_{\pi_1} x_1 = x_0 \circ_{\pi_1} y_1$ (both equal $(\{(0,0),(1,0)\},(0,0),(2,0),\{(0,0)\mapsto a,(1,0)\mapsto a\})$), yet no distinct pair $(u, v) \in X^2$ agrees on $CE^-(u) \cap CE^-(v)$ (since $(0,0) \in CE^-(u) \cap CE^-(v)$ has distinct labels $a, b, c$ on $x_0, x_1, y_1$). Step 5 of Kolarz & Moczurad (2009) only initializes with $(x, y)$, $x \ne y$, so it misses this witness. (This is verified mechanically in `verify.py`.)

**Exact fix.** Any double factorization $(u_1, \dots, u_k) \ne (v_1, \dots, v_l)$ with $u_1 \circ_m \dots \circ_m u_k = v_1 \circ_m \dots \circ_m v_l$ over a one-sided set $X$ cannot have one sequence as a proper prefix of the other (because every figure increases $w \cdot \operatorname{end}(\cdot)$ by at least $1$, so a proper extension strictly increases $w \cdot \operatorname{end}(\cdot)$). Thus there is a smallest index $r \ge 1$ with $u_r \ne v_r$ ($r \le \min(k, l)$), and $u_i = v_i$ for all $i < r$.

Our $\mathsf{NPSPACE}$ algorithm tracks a reduced state $(e_\Delta, L_x, L_y, \mathsf{diff})$ (with $\operatorname{end}(x)$ always re-centered at $(0, 0)$ and $\operatorname{end}(y) = e_\Delta$):
- $e_\Delta \in [-B_{\mathrm{box}}, B_{\mathrm{box}}]^2$ (for $\mathsf{diff} = 0$, $e_\Delta = (0, 0)$),
- $L_x, L_y$ are partial labellings into $\Sigma$ supported in $[-2B_{\mathrm{box}}, 2B_{\mathrm{box}}]^2$, representing $\operatorname{label}(x)|_{\operatorname{dom}(x) \setminus C}$ and $\operatorname{label}(y)|_{\operatorname{dom}(y) \setminus C}$, where $C = CE^-(x) \cap CE^-(y)$ (for $\mathsf{diff} = 0$, $L_x = L_y$ and $C = CE^-(x)$).

Since each grid cell in $[-2B_{\mathrm{box}}, 2B_{\mathrm{box}}]^2$ has $|\Sigma| + 1$ possible states (absent or labeled by a symbol in $\Sigma$), the total state size is $O(B_{\mathrm{box}}^2 \log(|\Sigma| + 1)) = O(M^6 \log(|\Sigma| + 1))$ bits (with $M \ge 1$ since every $v_i \ne (0, 0)$), strictly polynomial in the input size $N$ even when $|\Sigma| = 1$.

1. Start at $((0, 0), \{\}, \{\}, 0)$ (representing $(\varepsilon, \varepsilon)$).
2. **Phase 0 ($\mathsf{diff} = 0$):** Nondeterministically either:
   - Guess $z \in X$, merge $L_x$ with $\tau_{(0,0)}(z)$ using $m$, shift coordinates by $-\operatorname{tran}(z)$, discard pixels in $CE^-((0, 0))$, verify remaining pixels lie in $[-B_{\mathrm{box}}, B_{\mathrm{box}}]^2$, and set $L_y \leftarrow L_x$; OR
   - Guess distinct $u_r \ne v_r \in X$, compute $L'_x = L_x \circ_m u_r$ and $L'_y = L_y \circ_m v_r$ (with ends $e'_x = \operatorname{tran}(u_r)$, $e'_y = \operatorname{tran}(v_r)$), check $|w \cdot (e'_x - e'_y)| \le R_E$, check exact equality of $L'_x$ and $L'_y$ on $CE^-(e'_x) \cap CE^-(e'_y)$ (all pixels newly entering $CE^-(e'_x) \cap CE^-(e'_y)$ were in $CE^+((0, 0))$, hence stored in $L_x, L_y$), discard $CE^-(e'_x) \cap CE^-(e'_y)$, shift by $-e'_x$, verify $e_\Delta = e'_y - e'_x \in [-B_{\mathrm{box}}, B_{\mathrm{box}}]^2$ and supports lie in $[-2B_{\mathrm{box}}, 2B_{\mathrm{box}}]^2$, and set $\mathsf{diff} \leftarrow 1$.
3. **Phase 1 ($\mathsf{diff} = 1$):**
   - If $e_\Delta = (0, 0)$ and $L_x = L_y$, **accept** (not a code).
   - Otherwise, pick the lagging side: if $w \cdot (0, 0) \le w \cdot e_\Delta$ extend $x$ (or symmetrically if $w \cdot e_\Delta \le 0$ extend $y$ — when $w \cdot e_\Delta = 0$, either side works). Guess $z \in X$ and append $z$ at that side's end point, merging with $m$ (valid because by Claim 2.2(1) the added figure lies in $CE^+(x)$, disjoint from $C = CE^-(x) \cap CE^-(y)$).
   - Let $C' = CE^-(e'_x) \cap CE^-(e'_y)$. By Claim 2.2(2), $C \subseteq C'$, and every pixel in $C' \setminus C$ lies outside $C$ and hence is fully represented in the updated maps $L'_x, L'_y$. Verify $L'_x$ and $L'_y$ have identical domain and labels on $C' \setminus C$ (checked in polynomial time by iterating only over the finite set $\operatorname{dom}(L'_x) \cup \operatorname{dom}(L'_y)$ and testing membership in $C'$; reject if not). Discard $C'$, verify $|w \cdot (e'_x - e'_y)| \le R_E$, re-center by $-e'_x$, verify $e_\Delta \in [-B_{\mathrm{box}}, B_{\mathrm{box}}]^2$ and supports lie in $[-2B_{\mathrm{box}}, 2B_{\mathrm{box}}]^2$, and repeat.

**Correctness.**
- *Completeness:* If $u_1 \circ_m \dots \circ_m u_k = v_1 \circ_m \dots \circ_m v_l$ with first mismatch $u_r \ne v_r$, the algorithm follows the common prefix in Phase 0, transitions on $(u_r, v_r)$ (note $|w \cdot (\operatorname{tran}(u_r) - \operatorname{tran}(v_r))| \le R_E - 1 < R_E$), and in Phase 1 always extends whichever side has smaller $w \cdot \operatorname{end}(\cdot)$ (note that prior to acceptance the lagging side cannot already be exhausted: since every remaining factor adds at least $1$ to $w \cdot \operatorname{end}(\cdot)$, if $w \cdot e_x \le w \cdot e_y$ and $x$ already equals the full product $u_1 \circ_m \dots \circ_m u_k$, then $y$ must also already equal $v_1 \circ_m \dots \circ_m v_l$, so $e_\Delta = (0, 0)$ and $L_x = L_y$ holds). Since each extension adds between $1$ and $R_E$ to $w \cdot \operatorname{end}(\cdot)$, the invariant $|w \cdot (e_x - e_y)| \le R_E$ holds at every step. By Claim 2.3, all bounding-box checks pass, and since $w \cdot (e_x + e_y)$ strictly increases, the run reaches $(e_\Delta = (0, 0), L_x = L_y)$ and accepts.
- *Soundness:* Conversely, any accepting run defines a pair of finite sequences $(u_1, \dots, u_k)$ and $(v_1, \dots, v_l)$ with $u_r \ne v_r$. Every pixel discarded into $C$ was verified to match identically in both maps and, by Claim 2.2(1), is never subsequently modified on either side; the remaining pixels match at acceptance when $e_\Delta = (0, 0)$ and $L_x = L_y$. (Note $e_x, e_y$ end up equal, and both start at $(0, 0)$.) Hence $u_1 \circ_m \dots \circ_m u_k = v_1 \circ_m \dots \circ_m v_l$, so $X$ is not a code.

Therefore $\text{NON-CODE} \in \mathsf{NPSPACE} = \mathsf{PSPACE}$, and `DIRECTED-FIGURE-CODE` $\in \mathsf{PSPACE}$. $\square$

---

## 3. Lower Bound: `PSPACE`-Hardness (Even for $\Sigma = \{0, 1\}$, $m \in \{\pi_1, \pi_2\}$, $\operatorname{tran} = (2, 0)$)

### 3.1. Lemma 1: Binary DFA Intersection Non-Emptiness Is $\mathsf{PSPACE}$-Complete (Kozen 1977)

**Problem `BIN-DFA-INTERSECT`.** Given $k \ge 2$ complete deterministic finite automata $A_0, \dots, A_{k-1}$ over $\{0, 1\}$, where $A_j = (Q_j, \{0, 1\}, \delta_j, s_j, F_j)$, decide whether $\bigcap_{j=0}^{k-1} L(A_j) \ne \emptyset$.

For complete self-containment, recall the standard reduction from any deterministic linear-bounded automaton (LBA) $M = (Q, \Gamma, \delta, q_0, q_{\mathrm{acc}})$ deciding a $\mathsf{PSPACE}$-complete language on input $x \in \Gamma^n$ ($n \ge 1$) using tape cells $0, \dots, n-1$ (never leaving $[0, n-1]$; assume $q_0 \ne q_{\mathrm{acc}}$, else accept trivially):
- Encode a configuration as a string of length $n$ over $\Delta = \Gamma \cup (Q \times \Gamma)$ (the unique head cell has $(q, a)$, others have $a$). Fix $d = \lceil \log_2(|\Delta| + 1) \rceil$ (constant) and assign distinct $d$-bit codewords in $\{0, 1\}^d$ to every symbol in $\Delta \cup \{\#\}$.
- Valid accepting histories are strings $w = \# C_0 \# C_1 \# \dots \# C_T \#$ ($T \ge 1$), encoded in binary, where:
  1. $A_{\mathrm{start}}$ verifies $w \in (\# \Delta^n)^+ \#$ starts with $\# C_0 \#$ (using $O(n \cdot 2^d) = O(n)$ states; any $T = 0$ string $\# C_0 \#$ is rejected by $A_{\mathrm{acc}}$ since $q_0 \ne q_{\mathrm{acc}}$).
  2. $A_{\mathrm{acc}}$ verifies the final block $C_T$ contains a symbol in $\{q_{\mathrm{acc}}\} \times \Gamma$ (using $O(2^d) = O(1)$ states to decode each $d$-bit codeword since the last $\#$).
  3. For each cell $0 \le j \le n-1$, $A_j$ remembers the 3-symbol window $(C_t[j-1], C_t[j], C_t[j+1])$ (with boundary sentinels $\vdash$ for $j = 0$ and $\dashv$ for $j = n-1$) and checks that $C_{t+1}[j]$ matches the unique deterministic transition rule $\delta$ (using $O(n \cdot |\Delta|^3 \cdot 2^d) = O(n)$ states, since $Q, \Gamma, d$ are constants; invalid transitions and invalid $d$-bit codewords go to a rejecting sink state).
- By induction on $t$, $C_0$ has exactly one head, every $C_t$ matches the unique successor of $C_{t-1}$ (hence also has exactly one head), and $C_T$ is accepting iff $M$ accepts $x$ (with $n + 2 \ge 3$ DFAs since $n \ge 1$). Thus `BIN-DFA-INTERSECT` is $\mathsf{PSPACE}$-complete.

### 3.2. Reduction from `BIN-DFA-INTERSECT` to `DIRECTED-FIGURE-CODE`

Given $A_0, \dots, A_{k-1}$ over $\{0, 1\}$:
1. If $k = 1$, replace $(A_0)$ by $(A_0, A_0)$ so $k \ge 2$ without changing $\bigcap_j L(A_j)$.
2. Test in $O(k)$ time whether $s_j \in F_j$ for all $j$ (i.e. $\varepsilon \in \bigcap_j L(A_j)$). If so, output the trivial 3-figure non-code over $\{0, 1\}$ with $m = \pi_2$ and $\operatorname{tran} = (2, 0)$:
   - $x_1 = (\{(0,0),(1,0),(2,0)\},(0,0),(2,0),\{(0,0)\mapsto 0,(1,0)\mapsto 0,(2,0)\mapsto 0\})$,
   - $y_1 = (\{(0,0),(1,0),(2,0)\},(0,0),(2,0),\{(0,0)\mapsto 0,(1,0)\mapsto 0,(2,0)\mapsto 1\})$,
   - $x_0 = (\{(0,0),(1,0),(2,0)\},(0,0),(2,0),\{(0,0)\mapsto 0,(1,0)\mapsto 1,(2,0)\mapsto 0\})$.
   Then $x_1 \circ_{\pi_2} x_0 = y_1 \circ_{\pi_2} x_0$ (both equal $(\{(0,0),(1,0),(2,0),(3,0),(4,0)\},(0,0),(4,0),\{(0,0)\mapsto 0,(1,0)\mapsto 0,(2,0)\mapsto 0,(3,0)\mapsto 1,(4,0)\mapsto 0\})$ because $x_0$'s $(0,0) \mapsto 0$ overwrites $(2,0)$ in both $x_1$ and $y_1$). All three are 4-connected, pairwise distinct, contain $\{(0,0),(1,0),(2,0)\}$, and have $b=(0,0) \in D$, $e=(2,0) \in D \subseteq \Gamma(D)$ (and under $f^\ddagger = \rho(f^\dagger)$ for $\pi_1$ in §3.4, $x_0^\ddagger \circ_{\pi_1} x_1^\ddagger = x_0^\ddagger \circ_{\pi_1} y_1^\ddagger$ with $\operatorname{tran} = (2, 0)$).
3. Otherwise, $\varepsilon \notin \bigcap_j L(A_j)$, so $\bigcap_j L(A_j) \ne \emptyset \iff \exists w \in \{0, 1\}^+$ accepted by all $A_j$.

We first construct a set $X_0 \subseteq \Sigma_0^\diamond_{\pi_2}$ over a polynomial-sized logical alphabet $\Sigma_0$, and then replace each logical pixel by an $r$-pixel binary vertical block to obtain $X \subseteq \{0, 1\}^\diamond_{\pi_2}$.

#### Logical Alphabet and Row Layout

Let $Q = \max_{0 \le j < k} |Q_j|$ and identify each $Q_j$ with $\{0, \dots, |Q_j|-1\}$. Define
$$\Sigma_0 = \{0, 1, *, \text{`}\hat{}\text{'}, \$, R, E, \mathrm{RUN}, \mathrm{ALLOW}, \mathrm{END}, \mathrm{DONE}\} \cup \{c_0, \dots, c_{k-1}\} \cup \{\mathrm{st}_0, \dots, \mathrm{st}_{Q-1}\},$$
writing $\hat{}$ for the start marker. Thus $|\Sigma_0| = 11 + k + Q$.

Set the logical height $H = 8 + 2k$. Rows $y \in \{0, \dots, H-1\}$ have roles:
- $y = 0$: baseline (`^` at start, `*` on body, `$` at odd column of stop).
- $y = 1, 2$: micro-step counter pair ($c_j$, cycling $0 \to 1 \to \dots \to k-1 \to 0$).
- $y = 3, 4$: input-bit broadcast pair ($R$ at step $0$, $b \in \{0,1\}$ across steps $0..k-1$, $E$ during shutdown).
- $y = 5$: input-bit commit row (written only at $j = 0$: $b_t$ in `RUN`, $E$ in `END`).
- $y = 6, 7$: mode pair ($\mathrm{RUN}, \mathrm{ALLOW}, \mathrm{END}, \mathrm{DONE}$).
- $y = 8 + 2j,\; 8 + 2j + 1$ ($0 \le j < k$): state-track pair $(A_j, B_j)$ for automaton $A_j$.

Every figure $f \in X_0$ has $\operatorname{begin}(f) = (0, 0)$ and $\operatorname{end}(f) = (2, 0)$ (so $\operatorname{tran}(f) = (2, 0)$), and **every** figure sets the full odd spine column $\{(1, y) : 0 \le y < H\}$ to $*$ (except `STOP_F`, `STOP_G`, which set $(1, 0) \mapsto \$$ and $(1, y) \mapsto *$ for $1 \le y < H$), sets $(0, 0) \mapsto *$ (except `START_F`, `START_G`, which set $(0, 0) \mapsto \hat{}$), and sets $(2, 0) \mapsto *$. (In particular, $(0, 0), (1, 0) \in \operatorname{dom}(f)$ for every $f \in X_0$, guaranteeing $\operatorname{begin}(f^\ddagger) \in \operatorname{dom}(f^\ddagger)$ and $\operatorname{end}(f^\ddagger) \in \Gamma(\operatorname{dom}(f^\ddagger))$ in §3.4.) Note: all data pixels live at **even** $x$-coordinates; odd $x$-coordinates contain only $*$ (and $\$$ at `STOP`).

#### The Two-Parity Family $X_0$

For brevity, define the **swap involution** $\sigma$ on row indices by $\sigma(1)=2, \sigma(2)=1$, $\sigma(3)=4, \sigma(4)=3$, $\sigma(6)=7, \sigma(7)=6$, $\sigma(8+2j)=8+2j+1, \sigma(8+2j+1)=8+2j$, and $\sigma(y)=y$ for $y \in \{0, 5\}$. For each figure type, the `$F$-variant` writes its pixel map $\ell_F$ and the `$G$-variant` writes $\ell_G(x, \sigma(y)) = \ell_F(x, y)$ (so $G$ swaps every pair of paired rows, keeping $x$-coordinates, $y \in \{0, 5\}$, and the odd spine fixed).

We list the pixels of every `$F$-variant` beyond $(0, 0) \mapsto *$, $(2, 0) \mapsto *$, and $(1, 0..H-1) \mapsto *$:

1. **`START_F`** (and `START_G`):
   - $(0, 0) \mapsto \hat{}, (0, 1) \mapsto \hat{}, (0, 2) \mapsto \hat{}$;
   - $(2, 2) \mapsto c_0,\; (2, 4) \mapsto R,\; (2, 7) \mapsto \mathrm{RUN}$;
   - for each $0 \le j < k$: $(2 + 2j, 8 + 2j + 1) \mapsto \mathrm{st}_{s_j}$, and for all $2 \le x \le 2j + 1$, both $(x, 8 + 2j)$ and $(x, 8 + 2j + 1)$ are set to $*$.
   *(Check: when $j = 0$, the range $2 \le x \le 1$ is empty, and $(2, 9) \mapsto \mathrm{st}_{s_0}$ is adjacent to spine $(1, 9) \mapsto *$. For $j \ge 1$, the solid $2 \times 2j$ rectangle of $*$ connects $(1, 8+2j..8+2j+1)$ to $(2+2j, 8+2j+1)$.)*

2. **`STEP_F[j, q, b, mode]`** (and `STEP_G[...]`), for $0 \le j < k$, $q \in Q_j$, $b \in \{0, 1\}$, where $\mathrm{mode} \in \{\mathrm{RUN}, \mathrm{ALLOW}\}$ if $j = 0$ and $\mathrm{mode} = \mathrm{RUN}$ if $j \ge 1$. Let $q' = \delta_j(q, b)$ and $j_{\mathrm{next}} = (j + 1) \bmod k$:
   - $(0, 1) \mapsto c_j,\; (2, 2) \mapsto c_{j_{\mathrm{next}}}$;
   - $(0, 3) \mapsto (R \text{ if } j = 0 \text{ else } b),\; (2, 4) \mapsto (R \text{ if } j = k-1 \text{ else } b)$;
   - if $j = 0$: $(0, 5) \mapsto b$;
   - $(0, 6) \mapsto \mathrm{mode},\; (2, 7) \mapsto (\mathrm{ALLOW} \text{ if } j = k-1 \text{ else } \mathrm{RUN})$;
   - $(0, 8 + 2j) \mapsto \mathrm{st}_q$, $(2k, 8 + 2j + 1) \mapsto \mathrm{st}_{q'}$, and for all $2 \le x \le 2k - 1$, both $(x, 8 + 2j)$ and $(x, 8 + 2j + 1)$ are set to $*$.

3. **`END_F[j, f]`** (and `END_G[j, f]`), for $0 \le j < k$ and $f \in F_j$. Let $j_{\mathrm{next}} = (j + 1) \bmod k$:
   - $(0, 1) \mapsto c_j,\; (2, 2) \mapsto c_{j_{\mathrm{next}}}$;
   - $(0, 3) \mapsto (R \text{ if } j = 0 \text{ else } E),\; (2, 4) \mapsto E$;
   - if $j = 0$: $(0, 5) \mapsto E$;
   - $(0, 6) \mapsto (\mathrm{ALLOW} \text{ if } j = 0 \text{ else } \mathrm{END}),\; (2, 7) \mapsto (\mathrm{DONE} \text{ if } j = k-1 \text{ else } \mathrm{END})$;
   - $(0, 8 + 2j) \mapsto \mathrm{st}_f$.

4. **`STOP_F`** (and `STOP_G`):
   - $(1, 0) \mapsto \$$ (instead of $*$);
   - $(0, 1) \mapsto c_0,\; (0, 3) \mapsto E,\; (0, 6) \mapsto \mathrm{DONE}$.

Every figure is well-defined and finite; all pixels at $x = 0$, $x = 2$, and the horizontal $*$-bridges connect directly to the solid vertical spine $(1, 0..H-1)$, so every domain is 4-connected with $\operatorname{begin} = (0, 0) \in \operatorname{dom}(f)$ and $\operatorname{end} = (2, 0) \in \Gamma(\operatorname{dom}(f))$ (since $\operatorname{dist}((1,0),(2,0)) = 1$). All figures in $X_0$ are pairwise distinct (they differ at $x = 0$ or $(1, 0)$). Moreover, $|X_0| = 4 + 8|Q_0| + 4\sum_{j=1}^{k-1}|Q_j| + 2\sum_{j=0}^{k-1}|F_j| = O(\sum_j |Q_j|)$; `START_F` and `START_G` each have $(8 + 2k) + 3 + 4 + \sum_{j=0}^{k-1}(4j + 1) = 2k^2 + k + 15 = \Theta(k^2)$ pixels, while every other figure (`STEP`, `END`, `STOP`) has $O(k)$ pixels, so the entire construction is polynomial in the input size.

#### Binary Encoding into $\Sigma = \{0, 1\}$

Let $r = \lceil \log_2 |\Sigma_0| \rceil$ and fix an injective encoding $\operatorname{enc} : \Sigma_0 \to \{0, 1\}^r$. For each figure $f \in X_0$, define $\widehat{f} \in \{0, 1\}^\diamond_{\pi_2}$ with $\operatorname{begin}(\widehat{f}) = (0, 0)$, $\operatorname{end}(\widehat{f}) = (2, 0)$, and
$$\operatorname{dom}(\widehat{f}) = \{(x, r y + i) : (x, y) \in \operatorname{dom}(f),\; 0 \le i < r\}, \qquad \ell_{\widehat{f}}(x, r y + i) = \operatorname{enc}(\ell_f(x, y))[i].$$
Set $X = \{\widehat{f} : f \in X_0\}$. Each $\widehat{f}$ remains 4-connected (each cell expands to a vertical $1 \times r$ strip, adjacent cells share an entire length-$r$ vertical edge or length-$1$ horizontal edge, and the spine $(1, 0..rH-1)$ is connected), $(0, 0) \in \operatorname{dom}(\widehat{f})$, and $(2, 0) \in \Gamma(\operatorname{dom}(\widehat{f}))$. Since $\operatorname{enc}$ is injective and every $r$-pixel vertical cell block $(x, ry..ry+r-1)$ is always written atomically as a complete block by every figure, two factorizations over $X$ yield equal pictures in $\{0, 1\}^\diamond_{\pi_2}$ **if and only if** the corresponding factorizations over $X_0$ yield equal pictures in $\Sigma_0^\diamond_{\pi_2}$. Total bit-size is $O(r \cdot k \cdot \sum_j |Q_j|) = O(k \log(k + Q) \sum_j |Q_j|)$ (the two `START` figures contribute only $O(r k^2) \subseteq O(r k \sum_j |Q_j|)$ since $\sum_{j=0}^{k-1} |Q_j| \ge k$ as $s_j \in Q_j$), polynomial in input size.

### 3.3. Proof of Correctness (Reduction)

**Claim 3.1 (Completeness).** If $w = b_0 b_1 \dots b_{L-1} \in \{0, 1\}^+$ ($L \ge 1$) is accepted by all $A_0, \dots, A_{k-1}$, then $X_0$ is not a $\pi_2$-code.

*Proof.* For each $0 \le t \le L$ and $0 \le j < k$, let $q_{t, j} = \delta_j(s_j, b_0 \dots b_{t-1})$ (so $q_{0, j} = s_j$ and $q_{L, j} \in F_j$). Define the $F$-factorization (length $(L + 1)k + 2$):
$$\mathcal{F} = \mathrm{START\_F} \;\circ_{\pi_2}\; \bigodot_{t=0}^{L-1} \bigodot_{j=0}^{k-1} \mathrm{STEP\_F}[j, q_{t,j}, b_t, m_{t,j}] \;\circ_{\pi_2}\; \bigodot_{j=0}^{k-1} \mathrm{END\_F}[j, q_{L,j}] \;\circ_{\pi_2}\; \mathrm{STOP\_F},$$
where $m_{0, 0} = \mathrm{RUN}$, $m_{t, 0} = \mathrm{ALLOW}$ for $t \ge 1$, and $m_{t, j} = \mathrm{RUN}$ for $j \ge 1$; and let $\mathcal{G}$ be the exact corresponding $G$-factorization. Clearly the first factors differ ($\mathrm{START\_F} \ne \mathrm{START\_G}$). Let $N_{\mathrm{col}} = 2((L + 1)k + 2) = 2(L + 1)k + 4$ be the end $x$-coordinate of both $\mathcal{F}$ and $\mathcal{G}$. We verify pixel-by-pixel equality across all $x \in \{0, \dots, N_{\mathrm{col}}\}$ and $y \in \{0, \dots, H-1\}$ (noting no two distinct symbols ever collide on any pixel in $\mathcal{F}$ or in $\mathcal{G}$):

- **Odd $x$:** Every figure writes $*$ on all $(x, y)$ with $0 \le y < H$, except `STOP_F`/`STOP_G` at $x = N_{\mathrm{col}} - 1$, which write $(N_{\mathrm{col}} - 1, 0) \mapsto \$$ and $*$ for $1 \le y < H$. Identical in $\mathcal{F}$ and $\mathcal{G}$.
- **$x = 0$:** Both write $(0, 0..2) \mapsto \hat{}$ and nothing else on $x = 0$.
- **Row $y = 0$, even $x \ge 2$:** Both write $*$ (including at $x = N_{\mathrm{col}}$ from `STOP_F`/`STOP_G`'s $(2, 0) \mapsto *$, and neither covers any pixel with $y \ge 1$ in column $x = N_{\mathrm{col}}$).
- **Rows $y \in \{1, 2\}$, even $x = 2(m + 1)$ ($0 \le m \le (L+1)k$):** Let $j = m \bmod k$. The factor ending at $x$ writes $c_j$ on row $2$ (in $\mathcal{F}$) or row $1$ (in $\mathcal{G}$); the factor starting at $x$ writes $c_j$ on row $1$ (in $\mathcal{F}$) or row $2$ (in $\mathcal{G}$). Both $\mathcal{F}$ and $\mathcal{G}$ cover both rows with $c_j$.
- **Rows $y \in \{3, 4\}$, even $x = 2(m + 1)$:**
  - If $m = tk$ with $0 \le t \le L$: prior factor writes $R$ (`START` if $t = 0$, `STEP[k-1]` if $t \ge 1$) on row $4$ ($\mathcal{F}$) / row $3$ ($\mathcal{G}$); next factor (`STEP[0]` or `END[0]`) writes $R$ on row $3$ ($\mathcal{F}$) / row $4$ ($\mathcal{G}$). Both cover both rows with $R$.
  - If $m = tk + j$ with $0 \le t < L$ and $1 \le j < k$: prior factor (`STEP[j-1]`) and next factor (`STEP[j]`) both write $b_t$, on opposite rows of $\{3, 4\}$. Both cover both rows with $b_t$.
  - If $m = Lk + j$ with $1 \le j \le k$: prior factor (`END[j-1]`) and next factor (`END[j]` or `STOP`) both write $E$, on opposite rows of $\{3, 4\}$. Both cover both rows with $E$.
- **Row $y = 5$, even $x = 2(m + 1)$:** Covered iff $m = tk$ ($0 \le t \le L$), where both $\mathcal{F}$ and $\mathcal{G}$ write $b_t$ (if $t < L$) or $E$ (if $t = L$).
- **Rows $y \in \{6, 7\}$, even $x = 2(m + 1)$:**
  - $m = 0$: `START` and `STEP[0,.,.,RUN]` write $\mathrm{RUN}$ on opposite rows.
  - $m = tk$ ($1 \le t \le L$): `STEP[k-1]` and `STEP[0,.,.,ALLOW]` (or `END[0]`) write $\mathrm{ALLOW}$ on opposite rows.
  - $m = tk + j$ ($0 \le t < L, 1 \le j < k$): `STEP[j-1]` and `STEP[j]` write $\mathrm{RUN}$ on opposite rows.
  - $m = Lk + j$ ($1 \le j < k$): `END[j-1]` and `END[j]` write $\mathrm{END}$ on opposite rows.
  - $m = (L + 1)k$: `END[k-1]` and `STOP` write $\mathrm{DONE}$ on opposite rows.
- **Rows $y \in \{8 + 2j, 8 + 2j + 1\}$ ($0 \le j < k$), even $x \ge 2$:**
  - For $x = 2(1 + j')$ with $0 \le j' < j$: `START_F` and `START_G` both write $*$ on both rows (no other figure touches these rows at $x \le 2j$).
  - For $x = 2(1 + tk + j)$ with $0 \le t \le L$:
    - In $\mathcal{F}$: row $8 + 2j$ receives $\mathrm{st}_{q_{t,j}}$ from `STEP_F[j]` (if $t < L$) or `END_F[j]` (if $t = L$); row $8 + 2j + 1$ receives $\mathrm{st}_{q_{t,j}}$ from `START_F` (if $t = 0$) or from `STEP_F[j, q_{t-1,j}, b_{t-1}]` (if $t \ge 1$, since $\delta_j(q_{t-1,j}, b_{t-1}) = q_{t,j}$).
    - In $\mathcal{G}$: the exact same symbol $\mathrm{st}_{q_{t,j}}$ lands on both rows (with the two rows swapped).
  - For $x = 2(1 + tk + j')$ strictly between $2(1 + tk + j)$ and $2(1 + (t+1)k + j)$ (with $0 \le t < L$): the single factor `STEP[j]` at $2(1 + tk + j)$ writes $*$ on both rows, and no other figure touches rows $8 + 2j, 8 + 2j + 1$ at $x$.
  - For $x > 2(1 + Lk + j)$: no figure touches rows $8 + 2j, 8 + 2j + 1$ at even $x$ in either $\mathcal{F}$ or $\mathcal{G}$.

Hence $\mathcal{F} = \mathcal{G}$ (same domain, start $(0,0)$, end $(N_{\mathrm{col}}, 0)$, and labels), so $X_0$ (and hence $X$) is not a $\pi_2$-code. $\square$

**Claim 3.2 (Soundness).** If $X_0$ is not a $\pi_2$-code, then $\bigcap_{j=0}^{k-1} L(A_j) \ne \emptyset$.

*Proof.* Suppose $u_1 \circ_{\pi_2} \dots \circ_{\pi_2} u_a = v_1 \circ_{\pi_2} \dots \circ_{\pi_2} v_b$ with $(u_1, \dots, u_a) \ne (v_1, \dots, v_b)$. Since every figure in $X_0$ has $\operatorname{tran} = (2, 0)$, the end points agree iff $a = b$. Let $r \in \{0, \dots, a-1\}$ be the smallest index with $u_{r+1} \ne v_{r+1}$, and let $p = u_1 \circ_{\pi_2} \dots \circ_{\pi_2} u_r$ (with $p = \varepsilon$ if $r = 0$). Index the figures starting at $x = 2r, 2r+2, \dots, 2a-2$ by $u'_m = u_{r+1+m}$ and $v'_m = v_{r+1+m}$ for $0 \le m < a - r$. Call the resulting pictures $P_u = p \circ_{\pi_2} u'_0 \dots$ and $P_v = p \circ_{\pi_2} v'_0 \dots$, so $P_u = P_v$.

**Crucial observation (last-write-wins left-cancellativity at $x = 2m'$).** For every $m' \ge r$, no figure placed after $x = 2m'$ covers any pixel in column $2m'$ or $2m' + 1$ (since every figure has all pixels at relative $x \ge 0$). Under $m = \pi_2$, any pixel $(x, y) \in \operatorname{dom}(u'_m)$ at $x \in \{2r+2m, 2r+2m+1\}$ receives $\ell_{u'_m}(x - (2r+2m), y)$ unconditionally in $P_u$ — **completely overwriting $p$** — and symmetrically for $v'_m$ in $P_v$.

We also call a figure **$F$-type** if it is `START_F`, `STEP_F[...]`, `END_F[...]`, or `STOP_F`, and **$G$-type** otherwise. Note: every $F$-type figure except `START_F` covers $(0, 1)$ and **not** $(0, 2)$; every $G$-type figure except `START_G` covers $(0, 2)$ and **not** $(0, 1)$.

**Step 1: $\{u'_0, v'_0\} = \{\mathrm{START\_F}, \mathrm{START\_G}\}$.**
Consider $x_0 = 2r$ (relative coordinate $0$ of $u'_0, v'_0$).
- Notice $u'_0$ covers $(x_0, 0)$ and $(x_0 + 1, 0)$, and so does $v'_0$. By $\pi_2$, their labels on $(x_0, 0)$ and $(x_0 + 1, 0)$ must match directly:
  - If $u'_0 \in \{\mathrm{START\_F}, \mathrm{START\_G}\}$, then $(x_0, 0) \mapsto \hat{}$, forcing $v'_0 \in \{\mathrm{START\_F}, \mathrm{START\_G}\}$. Since $u'_0 \ne v'_0$, we get $\{u'_0, v'_0\} = \{\mathrm{START\_F}, \mathrm{START\_G}\}$!
  - If $u'_0 \in \{\mathrm{STOP\_F}, \mathrm{STOP\_G}\}$, then $(x_0 + 1, 0) \mapsto \$$, forcing $v'_0 \in \{\mathrm{STOP\_F}, \mathrm{STOP\_G}\}$. Since $u'_0 \ne v'_0$, one covers $(x_0, 1)$ and omits $(x_0, 2)$ while the other covers $(x_0, 2)$ and omits $(x_0, 1)$. However, $p$ (which stops at $x = 2r$, with last factor at $2r - 2$ if $r \ge 1$) covers at most **one** of $(x_0, 1), (x_0, 2)$ (since rows $1, 2$ are only touched at relative $x \in \{0, 2\}$). Hence $P_u$ and $P_v$ differ in domain on $\{(x_0, 1), (x_0, 2)\}$, contradiction.
  - Otherwise, both $u'_0$ and $v'_0$ are in $\{\mathrm{STEP}, \mathrm{END}\}$. By the same domain check on $\{(x_0, 1), (x_0, 2)\}$ (since $p$ covers at most one of them), $u'_0$ and $v'_0$ must have the **same parity** (both $F$-type or both $G$-type). Say both are $F$-type (the $G$-type case is identical on swapped rows). By $\pi_2$, their labels must agree on **every** pixel they both cover at column $x_0$:
    - $(x_0, 1) \mapsto c_j$ forces both to share the same $j$.
    - $(x_0, 6) \mapsto \mathrm{mode}$ forces both to share the same $\mathrm{mode} \in \{\mathrm{RUN}, \mathrm{ALLOW}, \mathrm{END}\}$.
    - If $j = 0$: $(x_0, 5)$ carries $b \in \{0, 1\}$ for `STEP_F` and $E$ for `END_F`, forcing both to be `STEP_F` with the same $b$, or both `END_F`.
    - If $j \ge 1$: $(x_0, 3)$ carries $b \in \{0, 1\}$ for `STEP_F` and $E$ for `END_F`, forcing both to be `STEP_F` with the same $b$, or both `END_F`.
    - $(x_0, 8 + 2j) \mapsto \mathrm{st}_q$ forces both to share the same $q$ (or $f$).
    Hence $u'_0 = v'_0$, contradiction!

Thus $\{u'_0, v'_0\} = \{\mathrm{START\_F}, \mathrm{START\_G}\}$.

**Step 2: Last paired `START` and next `STOP`.**
Notice that any figure placed at $x \ge x_0 + 2$ can only touch rows $y \in \{1, 2, 3, 4, 6, 7\}$ from $x_0 + 2$ onward, and $p$ never touches rows $y \in \{1, 2, 3, 4, 6, 7\}$ at any $x \ge x_0 + 2$ (since every figure in $p$ sits at $x \le x_0 - 2$ and touches rows $1..7$ only at relative $x \le 2$).

We call an index $m \in \{0, \dots, a - r - 1\}$ a **paired start** if $\{u'_m, v'_m\} = \{\mathrm{START\_F}, \mathrm{START\_G}\}$. Let $m_0$ be the **largest** index with $\{u'_{m_0}, v'_{m_0}\} = \{\mathrm{START\_F}, \mathrm{START\_G}\}$ (exists since $m = 0$ qualifies). Without loss of generality (swapping $u$ and $v$ if needed), assume $u'_{m_0} = \mathrm{START\_F}$ and $v'_{m_0} = \mathrm{START\_G}$. Let $X_{\mathrm{base}} = 2(r + m_0 + 1)$ (so $u'_{m_0}, v'_{m_0}$ sit at $X_{\mathrm{base}} - 2$).

Let $m_1 > m_0$ be the **smallest** index after $m_0$ where either $u'_{m_1}$ or $v'_{m_1}$ is a `STOP` figure (or set $m_1 = a - r$ if no `STOP` occurs after $m_0$). In particular, for every $m$ with $m_0 < m < m_1$, neither $u'_m$ nor $v'_m$ lies in $\{\mathrm{STOP\_F}, \mathrm{STOP\_G}\}$.

**Step 3: Simultaneous induction for simulation and absence of `START` on $(m_0, m_1)$.**
At $x = X_{\mathrm{base}}$ (immediately after $u'_{m_0} = \mathrm{START\_F}$ and $v'_{m_0} = \mathrm{START\_G}$):
- $u'_{m_0}$ covers $(X_{\mathrm{base}}, y)$ for $y \in \{2, 4, 7\}$ with $(c_0, R, \mathrm{RUN})$ and omits $y \in \{1, 3, 6\}$;
- $v'_{m_0}$ covers $(X_{\mathrm{base}}, y)$ for $y \in \{1, 3, 6\}$ with $(c_0, R, \mathrm{RUN})$ and omits $y \in \{2, 4, 7\}$;
- neither $p$ nor any earlier figure in $u', v'$ covers $(X_{\mathrm{base}}, y)$ for $y \in \{1, 2, 3, 4, 6, 7\}$ (since $u'_{m_0}, v'_{m_0}$ sit at $X_{\mathrm{base}} - 2$, and earlier figures sit at $\le X_{\mathrm{base}} - 4$ and do not touch rows $1..7$ beyond relative $x = 2$!);
- for every $0 \le j < k$, $u'_{m_0}$ unconditionally writes $\mathrm{st}_{s_j}$ at $(X_{\mathrm{base}} + 2j, 8 + 2j + 1)$ and $v'_{m_0}$ unconditionally writes $\mathrm{st}_{s_j}$ at $(X_{\mathrm{base}} + 2j, 8 + 2j)$ (overwriting anything written before $X_{\mathrm{base}} - 2$ by $\pi_2$!).

Also note that we cannot have $m_1 = m_0 + 1$ (whether by end-of-word or `STOP`), because then at $X_{\mathrm{base}}$:
- if $u', v'$ ended at $m_0$, $(X_{\mathrm{base}}, 1)$ is in $\operatorname{dom}(P_v) \setminus \operatorname{dom}(P_u)$, contradiction;
- if $u'_{m_0+1}$ or $v'_{m_0+1}$ is `STOP`, then by $\pi_2$ on $(X_{\mathrm{base}} + 1, 0) \mapsto \$$ both lie in $\{\mathrm{STOP\_F}, \mathrm{STOP\_G}\}$. Since $u'_{m_0}$ covers $(X_{\mathrm{base}}, 7)$ (omitting row $6$) while $v'_{m_0}$ covers $(X_{\mathrm{base}}, 6)$ (omitting row $7$), equalizing domains on $\{(X_{\mathrm{base}}, 6), (X_{\mathrm{base}}, 7)\}$ forces $u'_{m_0+1} = \mathrm{STOP\_F}$ and $v'_{m_0+1} = \mathrm{STOP\_G}$. Then $u'_{m_0+1}$ writes $(X_{\mathrm{base}}, 6) \mapsto \mathrm{DONE}$ while $v'_{m_0+1}$ leaves it untouched so $P_v$ retains $(X_{\mathrm{base}}, 6) \mapsto \mathrm{RUN}$, contradiction!

Now prove by strong induction on $n = 0, 1, \dots, m_1 - m_0 - 2$ (setting $m = m_0 + 1 + n$ and $x_n = X_{\mathrm{base}} + 2n$, $t = \lfloor n / k \rfloor$, $j = n \bmod k$) that:
- $u'_m$ is **$F$-type** and $v'_m$ is **$G$-type**, with both $u'_m, v'_m \in \{\mathrm{STEP}, \mathrm{END}\}$ (in particular, neither is a `START` figure);
- both share the same counter $j = n \bmod k$;
- there is a sequence of bits $b_0, \dots, b_{t-1} \in \{0, 1\}$ (and $b_t$ once step $(t, 0)$ runs in `RUN`) such that:
  - for all $t' < t$, steps $(t', j')$ in both $u'$ and $v'$ are $\mathrm{STEP}[j', q_{t',j'}, b_{t'}, \cdot]$ where $q_{0,j'} = s_{j'}$ and $q_{t'+1, j'} = \delta_{j'}(q_{t',j'}, b_{t'})$;
  - in the current macro-step $t$, either both streams are in `RUN` (with the same bit $b_t$ and steps $\mathrm{STEP}[j', q_{t,j'}, b_t, \cdot]$ for $0 \le j' \le j$), or (only possible if $t \ge 1$) both streams are in `END` (with steps $\mathrm{END}[j', f_{j'}]$ where $f_{j'} = q_{t, j'} \in F_{j'}$ for $0 \le j' \le j$).

*Inductive verification at $x_n$:*
1. **No `START` at $m$:** By the inductive hypothesis for $n - 1$ (since every `STEP_F`/`END_F` covers $(2, 4)$ and omits $(2, 3)$, while every `STEP_G`/`END_G` covers $(2, 3)$ and omits $(2, 4)$) — or the base state after $u'_{m_0} = \mathrm{START\_F}, v'_{m_0} = \mathrm{START\_G}$ when $n = 0$ — the prefix before index $m$ covers $(x_n, 4)$ and omits $(x_n, 3)$ in stream $u$, and covers $(x_n, 3)$ and omits $(x_n, 4)$ in stream $v$ (no figure before $x_n - 2$ touches rows $3, 4$ at $x_n$). If either $u'_m$ or $v'_m$ were in $\{\mathrm{START\_F}, \mathrm{START\_G}\}$, then by $\pi_2$ on $(x_n, 0) \mapsto \hat{}$ both would lie in $\{\mathrm{START\_F}, \mathrm{START\_G}\}$ (and in fact maximality of $m_0$ would also force $u'_m = v'_m$). Since neither `START_F` nor `START_G` covers $(x_n, 3)$ or $(x_n, 4)$ (and no later figure touches column $x_n$), $P_u$ and $P_v$ would differ in domain on $\{(x_n, 3), (x_n, 4)\}$, contradiction! Because $m < m_1$ already excludes `STOP`, both $u'_m, v'_m \in \{\mathrm{STEP}, \mathrm{END}\}$.
2. **Parity lock:** By the inductive hypothesis for $n - 1$ (or the base state after `START_F`/`START_G` when $n = 0$), at $x_n$ stream $u$ already has $(x_n, 2)$ covered and $(x_n, 1)$ uncovered (no figure before $x_n - 2$ ever touched rows $1, 2$ at $x_n$), while stream $v$ has $(x_n, 1)$ covered and $(x_n, 2)$ uncovered. Since $u'_m, v'_m \in \{\mathrm{STEP}, \mathrm{END}\}$, to equalize domain on $\{(x_n, 1), (x_n, 2)\}$, $u'_m$ must cover $(x_n, 1)$ (hence **$F$-type**) and $v'_m$ must cover $(x_n, 2)$ (hence **$G$-type**).
3. **Counter lock:** By $\pi_2$, $u'_m$ sets $(x_n, 1)$ to $c_{j_u}$, while $v'_m$ leaves $(x_n, 1)$ untouched so $P_v$ retains $c_j$ (from $v'_{m-1}$). Hence $j_u = j$. Symmetrically $(x_n, 2)$ forces $j_v = j$.
4. **Mode & bit lock:**
   - If $n = 0$ ($t = 0, j = 0$): $P_v$ retains $(x_0, 6) = \mathrm{RUN}$ and $P_u$ retains $(x_0, 7) = \mathrm{RUN}$, forcing both $u'_m$ and $v'_m$ to be $\mathrm{STEP}[0, \cdot, \cdot, \mathrm{RUN}]$. By $\pi_2$, $(x_0, 5)$ receives $b_0^u$ in $P_u$ and $b_0^v$ in $P_v$, forcing $b_0^u = b_0^v =: b_0 \in \{0, 1\}$.
   - If $j = 0$ and $t \ge 1$: by IH, the previous step $(t-1, k-1)$ was either `STEP` (so $P_v$ retains $(x_n, 6) = \mathrm{ALLOW}$ and $P_u$ retains $(x_n, 7) = \mathrm{ALLOW}$) or `END` (so $P_v$ retains $(x_n, 6) = \mathrm{DONE}$ and $P_u$ retains $(x_n, 7) = \mathrm{DONE}$; since $u'_m \in \{\mathrm{STEP\_F}, \mathrm{END\_F}\}$ writes a label in $\{\mathrm{RUN}, \mathrm{ALLOW}, \mathrm{END}\} \not\ni \mathrm{DONE}$ at $(x_n, 6)$, this is impossible for $m < m_1$). Thus both $u'_m, v'_m$ have mode $\mathrm{ALLOW}$, so each is either `STEP[0,.,.,ALLOW]` or `END[0,.]`. By $\pi_2$, $(x_n, 5)$ forces both to choose the exact same symbol in $\{0, 1, E\}$ — hence either both are `STEP[0,.,b_t,ALLOW]` (with the same $b_t$) or both are `END[0,.]`.
   - If $j \ge 1$: by IH, if step $(t, j-1)$ was `STEP` with bit $b_t$, then $P_v$ retains $(x_n, 6) = \mathrm{RUN}$ and $(x_n, 3) = b_t$ (and $P_u$ retains $(x_n, 7) = \mathrm{RUN}$ and $(x_n, 4) = b_t$), forcing both $u'_m, v'_m$ to be `STEP[j, ., b_t, RUN]`. If step $(t, j-1)$ was `END`, then $P_v$ retains $(x_n, 6) = \mathrm{END}$ and $P_u$ retains $(x_n, 7) = \mathrm{END}$, forcing both $u'_m, v'_m$ to be `END[j, .]`.
5. **State lock (no overwrite from $p$):** Consider the pixel $(x_n, 8 + 2j)$ (row $A_j$) and $(x_n, 8 + 2j + 1)$ (row $B_j$).
   - If $t = 0$: $v'_{m_0} = \mathrm{START\_G}$ unconditionally wrote $\mathrm{st}_{s_j}$ at $(x_n, 8 + 2j)$ (and no later figure in $v'$ before $m$ touched rows $8 + 2j, 8 + 2j + 1$ at $x_n$!). Meanwhile $u'_m$ unconditionally writes $\mathrm{st}_{q_u}$ at $(x_n, 8 + 2j)$ and nothing later ever touches $(x_n, 8 + 2j)$. By $\pi_2$, $q_u = s_j = q_{0, j}$. Symmetrically, $(x_n, 8 + 2j + 1)$ gives $q_v = s_j = q_{0, j}$.
   - If $t \ge 1$: step $(t - 1, j)$ was `STEP_G[j, q_{t-1, j}, b_{t-1}]` in $v'$ (which unconditionally wrote $\mathrm{st}_{\delta_j(q_{t-1, j}, b_{t-1})} = \mathrm{st}_{q_{t, j}}$ at $(x_n, 8 + 2j)$), and no figure between step $(t - 1, j)$ and step $(t, j)$ touches rows $8 + 2j, 8 + 2j + 1$ at $x_n$. Meanwhile $u'_m$ unconditionally writes $\mathrm{st}_{q_u}$ (or $\mathrm{st}_{f_u}$ if `END`) at $(x_n, 8 + 2j)$. By $\pi_2$, $q_u = q_{t, j}$ (and if `END`, $q_{t, j} = f_u \in F_j$). Symmetrically, $(x_n, 8 + 2j + 1)$ gives $q_v = q_{t, j}$ (and if `END`, $q_{t, j} = f_v \in F_j$).

**Step 4: Termination forces acceptance of $w = b_0 \dots b_{L-1}$.**
Consider the index $m_1$:
- **Case 1: $m_1 = a - r$ (no `STOP` occurred).** Let $n_{\mathrm{last}} = m_1 - m_0 - 1 \ge 1$ and $x_{\mathrm{end}} = X_{\mathrm{base}} + 2 n_{\mathrm{last}}$. Since $u'_{m_1 - 1}$ is $F$-type and $v'_{m_1 - 1}$ is $G$-type, $(x_{\mathrm{end}}, 2) \in \operatorname{dom}(P_u) \setminus \operatorname{dom}(P_v)$ (since no figure in $v'$ covers $(x_{\mathrm{end}}, 2)$ and $p$ never reaches $x_{\mathrm{end}}$ on row $2$). Contradiction!
- **Case 2: At least one of $u'_{m_1}, v'_{m_1}$ is a `STOP` figure.** By $\pi_2$ on $(2(r + m_1) + 1, 0) \mapsto \$$, both $u'_{m_1}$ and $v'_{m_1}$ are in $\{\mathrm{STOP\_F}, \mathrm{STOP\_G}\}$. By the parity lock on $\{(2(r + m_1), 1), (2(r + m_1), 2)\}$, $u'_{m_1} = \mathrm{STOP\_F}$ and $v'_{m_1} = \mathrm{STOP\_G}$. At $x = 2(r + m_1)$, `STOP_F` writes $(x, 6) \mapsto \mathrm{DONE}$ while `STOP_G` writes $(x, 7) \mapsto \mathrm{DONE}$. By $\pi_2$, the previous step $m_1 - 1$ must therefore have written $\mathrm{DONE}$ on row $7$ (in $u'$) and row $6$ (in $v'$). The **only** figure writing $\mathrm{DONE}$ on row $7$ (resp. $6$) is `END_F[k-1, .]` (resp. `END_G[k-1, .]`).

By Step 3, this means $m_1 - m_0 - 1 = (L + 1)k$ for some $L \ge 1$, steps $t = 0, \dots, L - 1$ simulated the common non-empty word $w = b_0 \dots b_{L-1} \in \{0, 1\}^+$, and step $t = L$ executed `END[j, q_{L, j}]` for every $0 \le j < k$, proving $q_{L, j} = \delta_j(s_j, w) \in F_j$ for all $0 \le j < k$. Hence $w \in \bigcap_{j=0}^{k-1} L(A_j)$. $\square$

### 3.4. Corollary: Also $\mathsf{PSPACE}$-Complete for $m = \pi_1$

Every figure $f \in X$ constructed in §3.2 (as well as the 3-figure $\varepsilon$-case non-code) has $\operatorname{begin}(f) = (0, 0)$, $\operatorname{end}(f) = (2, 0)$, and satisfies $(0, 0), (1, 0) \in \operatorname{dom}(f)$. Define the shifted, endpoint-reversed figure $f^\dagger$ by:
$$\operatorname{dom}(f^\dagger) = \{(x - 1, y) : (x, y) \in \operatorname{dom}(f)\}, \quad \operatorname{begin}(f^\dagger) = (0, 0), \quad \operatorname{end}(f^\dagger) = (-2, 0), \quad \ell_{f^\dagger}(x - 1, y) = \ell_f(x, y).$$
Check validity under Definition 1 of Kolarz & Moczurad (2009):
- $\operatorname{dom}(f^\dagger)$ is finite and 4-connected (unit shift of $\operatorname{dom}(f)$).
- $(1, 0) \in \operatorname{dom}(f) \implies \operatorname{begin}(f^\dagger) = (0, 0) \in \operatorname{dom}(f^\dagger)$.
- $(0, 0) \in \operatorname{dom}(f) \implies (-1, 0) \in \operatorname{dom}(f^\dagger)$, and $\operatorname{dist}((-1, 0), (-2, 0)) = 1 \implies \operatorname{end}(f^\dagger) = (-2, 0) \in \Gamma(\operatorname{dom}(f^\dagger))$.
- $\operatorname{tran}(f^\dagger) = (-2, 0)$ for every $f \in X$ (uniform constant translation vector, angle $\alpha = 0$).

For any sequence $f_1, \dots, f_a \in X$:
- In $f_1 \circ_{\pi_2} \dots \circ_{\pi_2} f_a$, pixel $(x, y)$ of $f_i$ lands at $(2(i - 1) + x, y)$, with start $(0, 0)$ and end $(2a, 0)$, and the **largest** index $i$ wins on overlaps.
- In $f_a^\dagger \circ_{\pi_1} \dots \circ_{\pi_1} f_1^\dagger$, $f_i^\dagger$ is translated by $(-2(a - i), 0)$, so pixel $(x - 1, y)$ of $f_i^\dagger$ lands at
  $$\bigl(-2(a - i) + x - 1,\; y\bigr) = \bigl((2(i - 1) + x) - (2a - 1),\; y\bigr),$$
  with start $(0, 0)$ and end $(-2a, 0)$, and since $f_a^\dagger$ comes first, the **largest** index $i$ wins on overlaps under $\pi_1$.

Thus the resulting picture of $f_a^\dagger \circ_{\pi_1} \dots \circ_{\pi_1} f_1^\dagger$ is obtained from $f_1 \circ_{\pi_2} \dots \circ_{\pi_2} f_a$ by the fixed translation $(-2a + 1, 0)$ on the domain/labels (with start $(0, 0)$ and end $(-2a, 0)$). Since equal lengths $a = b$ are forced by the uniform translation vectors, we have
$$f_1 \circ_{\pi_2} \dots \circ_{\pi_2} f_a = g_1 \circ_{\pi_2} \dots \circ_{\pi_2} g_b \iff f_a^\dagger \circ_{\pi_1} \dots \circ_{\pi_1} f_1^\dagger = g_b^\dagger \circ_{\pi_1} \dots \circ_{\pi_1} g_1^\dagger.$$
(And clearly $f \mapsto f^\dagger$ is injective up to translation.) Hence $X$ is a $\pi_2$-code if and only if $X^\dagger = \{f^\dagger : f \in X\}$ is a $\pi_1$-code, with uniform $\operatorname{tran}(f^\dagger) = (-2, 0)$.

Finally, to restore the exact translation vector $(2, 0)$ of Main Theorem (3), apply the horizontal reflection $\rho : \mathbb{Z}^2 \to \mathbb{Z}^2$, $\rho(x, y) = (-x, y)$, to every figure $h = (D, b, e, \ell)$ via $\rho(h) = (\rho(D), \rho(b), \rho(e), \ell \circ \rho^{-1})$ (with $\rho^{-1} = \rho$). Because $\rho$ is an involutive $\ell_1$-isometry of $\mathbb{Z}^2$ satisfying $\rho(\tau_u(p)) = \tau_{\rho(u)}(\rho(p))$ and $\rho(e_1 - b_2) = \rho(e_1) - \rho(b_2)$, it preserves finiteness, 4-connectedness, $b \in D$, $e \in \Gamma(D)$, translation equivalence, and $\pi_1$-catenation order ($\rho(h_1 \circ_{\pi_1} h_2) = \rho(h_1) \circ_{\pi_1} \rho(h_2)$); hence $\rho$ is a monoid automorphism of $(\Sigma^\diamond_{\pi_1}, \circ_{\pi_1})$. Setting $f^\ddagger := \rho(f^\dagger)$ — explicitly, $\operatorname{dom}(f^\ddagger) = \{(1 - x, y) : (x, y) \in \operatorname{dom}(f)\}$, $\operatorname{begin}(f^\ddagger) = (0, 0)$, $\operatorname{end}(f^\ddagger) = (2, 0)$, and $\ell_{f^\ddagger}(1 - x, y) = \ell_f(x, y)$ — maps $(0, 0) \mapsto (0, 0) \in \operatorname{dom}(f^\ddagger)$, $(-1, 0) \mapsto (1, 0) \in \operatorname{dom}(f^\ddagger)$, and $(-2, 0) \mapsto (2, 0) \in \Gamma(\operatorname{dom}(f^\ddagger))$, yielding uniform $\operatorname{tran}(f^\ddagger) = (2, 0)$ for every $f \in X$. Since $\rho$ is a monoid automorphism, $X^\dagger$ is a $\pi_1$-code if and only if $X^\ddagger = \{f^\ddagger : f \in X\}$ is a $\pi_1$-code, and therefore $X$ is a $\pi_2$-code if and only if $X^\ddagger$ is a $\pi_1$-code (computable in polynomial time). This proves `DIRECTED-FIGURE-CODE` is also $\mathsf{PSPACE}$-complete for fixed $\Sigma = \{0, 1\}$, $m = \pi_1$, and uniform $\operatorname{tran} = (2, 0)$.

This completes the proof that `DIRECTED-FIGURE-CODE` is $\mathsf{PSPACE}$-complete even for $\Sigma = \{0, 1\}$, $m = \pi_2$ or $m = \pi_1$, and uniform $\operatorname{tran}(x) = (2, 0)$. $\blacksquare$

---

## 4. Scope and Non-Claims

1. **Verification status:** This document is a written mathematical proof accompanied by a finite computational verification script (`verify.py`); it has not been peer-reviewed or machine-checked in a proof assistant (such as Lean). External literature novelty is tracked separately in `TARGET.md`.
2. **Unmodified Kolarz & Moczurad (2009) algorithm:** This work settles the complexity of `DIRECTED-FIGURE-CODE` itself and establishes $\mathsf{PSPACE}$ membership via the fixed reduced-configuration algorithm in §2.3 (whose deterministic BFS over $2^{O(M^6 \log(|\Sigma| + 1))}$ states also yields $\mathsf{EXPTIME}$); it does not claim a tighter deterministic runtime bound for Kolarz & Moczurad's unmodified algorithm (which omits the Phase 0 common-prefix step on p. 6 and in Step 5 on p. 9).
3. **Merging-function and input scope:** The $\mathsf{PSPACE}$ upper bound holds for *all* finite non-empty alphabets $\Sigma$ and *all* associative merging functions $m : \Sigma \times \Sigma \to \Sigma$ (with explicit merging table and explicit pixel lists). $\mathsf{PSPACE}$-hardness is proved for fixed $|\Sigma| = 2$ and $m \in \{\pi_1, \pi_2\}$; exact complexity for unary alphabets ($|\Sigma| = 1$), other specific merging functions (e.g., commutative/idempotent bands or group operations), bounded-height figures, or partial/non-overlapping catenation without merging (Kolarz & Moczurad 2009, Section 7, paragraph 2) is not claimed.
4. **Code notion:** This work covers uniquely decipherable (UD) directed figure codes under exact equality up to translation; weak equality, MSD/SD/ND codes, and infinite catenations/density are not covered.
