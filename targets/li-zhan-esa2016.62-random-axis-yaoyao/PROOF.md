# Refutation of Li–Zhan's Random-Axis Yao–Yao Spanner Conjecture (ESA 2016)

- **Target:** `li-zhan-esa2016.62-random-axis-yaoyao`
- **Source:** Jian Li and Wei Zhan, *"Almost All Even Yao–Yao Graphs Are Spanners"*, 24th Annual European Symposium on Algorithms (ESA 2016), *LIPIcs* **57**, article 62, §5, p. 62:12, `doi:10.4230/LIPIcs.ESA.2016.62` (also `arXiv:1604.05814v2`, `p66-Li.tex`, §5, lines 696–700).
- **Date:** 2026-12-30
- **Verdict:** **FALSE** under both standard global-spanner readings — "spanner with high probability" (R1), including even bounded-away-from-zero constant probability (R1'), and "spanner in expectation" as bounded expected stretch factor $\mathbb{E}[\operatorname{str}(G)] \le t_k$ (R2) — for every odd integer $k \ge 7$ (as well as $k \in \{2, 3\}$, completely self-contained, where even the pairwise expected stretch is $+\infty$). In particular, there is no threshold $k_0$ such that random-axis $\mathrm{YY}_k$ is a spanner (w.h.p. or in expected stretch factor) for all $k > k_0$.
- **Exact open residuals (NOT claimed):** (i) the alternate *pairwise* expected stretch reading $\sup_P \max_{u \ne v \in P} \mathbb{E}[d_{\mathrm{YY}_k(P,\alpha)}(u,v)] / |uv| \le t_k$ (R3) for $k \ge 7$ (and $k \in \{4,5,6\}$); (ii) the restriction to *even* $k \ge 8$ for (R1)–(R2). See §6 for full scope accounting.
- **Exact zero-float verifier:** [verify.py](verify.py) (pure Python stdlib `int`, `fractions.Fraction`, `math.isqrt`; exits `0` under `.venv/bin/python -B -W error -u`).

---

## 1. Exact Statement, Definitions, and Readings

### Verbatim conjecture (Li–Zhan, ESA 2016, §5, p. 62:12)

> "Instead of insisting on one polar division for every node, we can let each point choose its polar axis individually by uniformly and independently randomizing a direction. We conjecture that such graphs are also spanners (in expectation or with high probability) for $k$ large enough."

(Note that the quantifier "for $k$ large enough" matches Conjecture 1 in §1 of the same paper: *"There exists a constant $k_0$ such that for any integer $k > k_0$, $\mathrm{YY}_k$ is a geometric spanner."*)

### Definitions

Fix an integer $k \ge 2$ and set $\theta := 2\pi / k$. For distinct points $u, v \in \mathbb{R}^2$, let $|uv| := \|v - u\|_2$ denote Euclidean distance and let $\varphi(uv) \in [0, 2\pi)$ denote the polar angle of $v - u$. For $\gamma_1 \in \mathbb{R}$ and $\gamma_2 = \gamma_1 + \theta$, define the two half-open cones and the open cone with apex $u$ (all excluding $u$):
$$
\begin{aligned}
C_u^{[\cdot,\cdot)}(\gamma_1, \gamma_2) &:= \bigl\{ v \in \mathbb{R}^2 \setminus \{u\} : (\varphi(uv) - \gamma_1) \bmod 2\pi \in [0, \theta) \bigr\}, \\
C_u^{(\cdot,\cdot]}(\gamma_1, \gamma_2) &:= \bigl\{ v \in \mathbb{R}^2 \setminus \{u\} : (\varphi(uv) - \gamma_1) \bmod 2\pi \in (0, \theta] \bigr\}, \\
C_u^{(\cdot,\cdot)}(\gamma_1, \gamma_2) &:= \bigl\{ v \in \mathbb{R}^2 \setminus \{u\} : (\varphi(uv) - \gamma_1) \bmod 2\pi \in (0, \theta) \bigr\},
\end{aligned}
$$
where $x \bmod 2\pi$ denotes the unique representative of $x + 2\pi\mathbb{Z}$ in $[0, 2\pi)$ (equivalently in $(0, 2\pi]$ for the second line, so $\varphi(uv) \equiv \gamma_2 \pmod{2\pi}$ belongs to $C_u^{(\cdot,\cdot]}(\gamma_1, \gamma_2)$ and $\varphi(uv) \equiv \gamma_1 \pmod{2\pi}$ belongs to $C_u^{[\cdot,\cdot)}(\gamma_1, \gamma_2)$). Li–Zhan (ESA 2016, §1–§2) use $C^{[\cdot,\cdot)}$; Jin–Li–Zhan (SoCG 2018, §1, Def. 2) use $C^{(\cdot,\cdot]}$.

Given a finite point set $P \subset \mathbb{R}^2$ with $|P| \ge 2$, a half-open cone convention $\star \in \{[\cdot,\cdot),\, (\cdot,\cdot]\}$, an assignment of polar axes $\alpha : P \to [0, 2\pi)$, and a tie-breaking rule $\tau$ for selecting a single minimum-distance point when a cone contains equidistant minimizers:
1. **Forward Yao step:** For each $u \in P$ and $j \in \{0, \dots, k-1\}$, let $C_{u,j}^\star(\alpha) := C_u^\star(\alpha(u) + j\theta, \alpha(u) + (j+1)\theta)$. If $C_{u,j}^\star(\alpha) \cap P \ne \emptyset$, select $v \in \arg\min_{w \in C_{u,j}^\star(\alpha) \cap P} |uw|$ (using $\tau$) and add the directed edge $\overrightarrow{uv}$ to $Y_k^\star(P, \alpha)$.
2. **Reverse Yao step:** For each $u \in P$ and $j \in \{0, \dots, k-1\}$, let $I_{u,j} := \{v \in C_{u,j}^\star(\alpha) \cap P : \overrightarrow{vu} \in Y_k^\star(P, \alpha)\}$. If $I_{u,j} \ne \emptyset$, select $v \in \arg\min_{w \in I_{u,j}} |uw|$ (using $\tau$) and retain $\overrightarrow{vu}$.
3. **Undirected Yao–Yao graph:** $\mathrm{YY}_k^\star(P, \alpha)$ is the simple undirected graph on $P$ containing $\{u, v\}$ iff at least one of $\overrightarrow{uv}, \overrightarrow{vu}$ is retained, with edge weights $|uv|$.

For any simple undirected graph $G = (P, E)$ with $|P| \ge 2$ weighted by Euclidean length, let $d_G(u, v) \in [0, \infty]$ be the shortest-path length between $u$ and $v$ (with $d_G(u, v) = +\infty$ if $u$ and $v$ lie in different connected components), and define its **stretch factor**
$$
\operatorname{str}(G) := \max_{\{u, v\} \in \binom{P}{2}} \frac{d_G(u, v)}{|uv|} \in [1, \infty].
$$
Following Li–Zhan (ESA 2016, §1), $G$ is a *geometric $t$-spanner* iff $\operatorname{str}(G) \le t$. When $\alpha \equiv 0$, we write $\mathrm{YY}_k^\star(P, 0)$ for the standard shared-axis Yao–Yao graph.

In the **random-axis model**, for a fixed finite $P \subset \mathbb{R}^2$, the angles $(\alpha(u))_{u \in P}$ are drawn independently and uniformly from $[0, 2\pi)$. (For every fixed $P$, the event that $\mathrm{YY}_k^\star(P, \alpha)$ equals a given graph $H$ on $P$ is a finite Boolean combination of half-open interval conditions on the coordinates $\alpha(u) \in [0, 2\pi)$, hence Borel measurable; thus $\operatorname{str}(\mathrm{YY}_k^\star(P, \alpha))$ is a measurable function taking finitely many values in $[1, \infty]$.)

### Formal readings of the conjecture

- **(R1 — With high probability):** $\exists k_0 \in \mathbb{N}$ and constants $t_k \in [1, \infty)$ ($k > k_0$) such that
  $$
  \lim_{n \to \infty} \inf_{P \subset \mathbb{R}^2,\, |P| = n} \Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P, \alpha)) \le t_k\bigr] = 1.
  $$
- **(R1' — Uniformly positive probability, strictly weaker than R1):** $\exists k_0 \in \mathbb{N}$ and constants $t_k \in [1, \infty)$, $c_k \in (0, 1]$ ($k > k_0$) such that
  $$
  \inf_{P \subset \mathbb{R}^2,\, 2 \le |P| < \infty} \Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P, \alpha)) \le t_k\bigr] \ge c_k.
  $$
- **(R2 — Expected stretch factor / global expectation):** $\exists k_0 \in \mathbb{N}$ and constants $t_k \in [1, \infty)$ ($k > k_0$) such that
  $$
  \sup_{P \subset \mathbb{R}^2,\, 2 \le |P| < \infty} \mathbb{E}\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P, \alpha))\bigr] \le t_k.
  $$
  Note that by Markov's inequality, **(R2) $\implies$ (R1')** (taking $t'_k = 2 t_k$ and $c_k = 1/2$).
- **(R3 — Pairwise expected stretch, alternate FRT-style reading, weaker than R2):** $\exists k_0 \in \mathbb{N}$ and constants $t_k \in [1, \infty)$ ($k > k_0$) such that $\sup_P \max_{u \ne v \in P} \mathbb{E}[d_{\mathrm{YY}_k^\star(P, \alpha)}(u, v)] / |uv| \le t_k$.

We also call a finite set $P \subset \mathbb{R}^2$ in **strong general position** if its points are pairwise distinct, no three are collinear, and all $\binom{|P|}{2}$ pairwise Euclidean distances are strictly distinct. (On such a set, $\mathrm{YY}_k^\star(P, \alpha)$ never encounters a distance tie for any $\alpha$, so the tie-breaking rule $\tau$ is irrelevant.)

---

## 2. Core Lemmas (Stability and Replication)

### Lemma 1 (Cone-convention duality via reflection)
Let $k \ge 2$, $\theta = 2\pi/k$, and let $\rho(x, y) := (x, -y)$ be reflection across the $x$-axis. For all distinct $u, v \in \mathbb{R}^2$ and every $j \in \{0, \dots, k-1\}$,
$$
v \in C_u^{(\cdot,\cdot]}(j\theta, (j+1)\theta) \iff \rho(v) \in C_{\rho(u)}^{[\cdot,\cdot)}\bigl((k-1-j)\theta,\, (k-j)\theta\bigr).
$$
In particular, since $\rho$ is an involution and an Euclidean isometry and $j \mapsto k - 1 - j$ permutes $\{0, \dots, k-1\}$, for any finite $Q \subset \mathbb{R}^2$ the map $\rho$ identifies the set of all realizations of $\mathrm{YY}_k^{(\cdot,\cdot]}(Q, 0)$ (across all tie-breaking rules) isometrically with the set of all realizations of $\mathrm{YY}_k^{[\cdot,\cdot)}(\rho(Q), 0)$.

*Proof.* Write $\varphi := \varphi(uv) \in [0, 2\pi)$. Then $\varphi(\rho(u)\rho(v)) = 0$ if $\varphi = 0$, and $\varphi(\rho(u)\rho(v)) = 2\pi - \varphi$ if $\varphi \in (0, 2\pi)$. Since $k\theta = 2\pi$, check all $j \in \{0, \dots, k-1\}$:
- If $j = k - 1$: $v \in C_u^{(\cdot,\cdot]}((k-1)\theta, 2\pi) \iff \varphi \in ((k-1)\theta, 2\pi) \cup \{0\} \iff \varphi(\rho(u)\rho(v)) \in (0, \theta) \cup \{0\} = [0, \theta) = [(k-1-j)\theta, (k-j)\theta)$.
- If $0 \le j \le k - 2$: $v \in C_u^{(\cdot,\cdot]}(j\theta, (j+1)\theta) \iff \varphi \in (j\theta, (j+1)\theta] \iff 2\pi - \varphi \in [2\pi - (j+1)\theta, 2\pi - j\theta) = [(k-1-j)\theta, (k-j)\theta)$.

Since $|\rho(u)\rho(v)| = |uv|$, every ordered pair retains its exact length and the cone partition at each point is preserved up to relabeling $j \mapsto k - 1 - j$. $\square$

---

### Lemma 2 (One-sided boundary clearance, independent axis stability, and integer perturbation)
Fix $k \ge 2$, $\theta = 2\pi/k$, and a convention $\star_0 \in \{[\cdot,\cdot),\, (\cdot,\cdot]\}$. Let $Q = \{q_1, \dots, q_s\} \subset \mathbb{R}^2$ be a finite set of $s \ge 2$ distinct points, and let $\alpha_0 : Q \to [0, 2\pi)$ be *any* fixed axis assignment (in particular, $\alpha_0 \equiv 0$).

**(a) Exact one-sided axis stability (no distance distortion).** There exists $\delta_0 \in (0, \theta]$ such that, defining the measurable subset $J_a \subset [0, 2\pi)$ for each $a \in \{1, \dots, s\}$ by
$$
J_a :=
\begin{cases}
\bigl\{\alpha \in [0, 2\pi) : (\alpha_0(q_a) - \alpha) \bmod \theta \in (0, \delta_0)\bigr\} & \text{if } \star_0 = [\cdot,\cdot), \\[4pt]
\bigl\{\alpha \in [0, 2\pi) : (\alpha - \alpha_0(q_a)) \bmod \theta \in (0, \delta_0)\bigr\} & \text{if } \star_0 = (\cdot,\cdot],
\end{cases}
$$
each $J_a$ has Lebesgue measure $k\delta_0$ (so $\Pr[\alpha(q_a) \in J_a] = \delta_0 / \theta > 0$ under $\mathrm{Unif}[0, 2\pi)$), and for every $\alpha \in \prod_{a=1}^s J_a$:
1. for all $a \ne b$, $q_b$ lies strictly inside an *open* cone $C_{q_a, j'_{a,b}}^{(\cdot,\cdot)}(\alpha)$ (hence $C^{[\cdot,\cdot)}$ and $C^{(\cdot,\cdot]}$ agree identically on $Q$ under $\alpha$);
2. for each $a$, the partition of $Q \setminus \{q_a\}$ into cones under $\alpha$ coincides with the partition under $\alpha_0$ (via a cyclic shift $j \mapsto (j - m_a) \bmod k$, and with $m_a = 0$ if $\alpha(q_a)$ is further restricted to the single interval of length $\delta_0$ adjacent to $\alpha_0(q_a)$);
3. within each cone of $q_a$, the relative cyclic ordering of polar angles is preserved, and all pairwise distances are unchanged. Consequently, $\mathrm{YY}_k^\star(Q, \alpha) = \mathrm{YY}_k^{\star_0}(Q, \alpha_0)$ for both $\star \in \{[\cdot,\cdot), (\cdot,\cdot]\}$ under any tie-breaking rule determined by vertex IDs, edge/pair ordering, or within-cone polar angle (and for every realization across all arbitrary tie-breaking rules).

**(b) Strong general-position integer perturbation (for $\alpha_0 \equiv 0$).** Suppose $\alpha_0 \equiv 0$ and suppose **every** realization of $\mathrm{YY}_k^{\star_0}(Q, 0)$ (under arbitrary choices among equidistant nearest points in each cone in the forward and reverse Yao steps) satisfies $\operatorname{str}(\mathrm{YY}_k^{\star_0}(Q, 0)) \ge T$ for some $T \in [1, \infty]$. Then there exist an integer point set $\widetilde{Q} = \{\tilde{q}_1, \dots, \tilde{q}_s\} \subset \mathbb{Z}^2$ in strong general position with $\tilde{q}_1 = (0, 0)$ and an open-mod-$2\pi$ axis window
$$
I_0 := \bigl\{ \gamma \in [0, 2\pi) : \exists m \in \mathbb{Z} \text{ with } |\gamma - m\theta| < \delta_0 / 4 \bigr\}
$$
of Lebesgue measure $k\delta_0 / 2$ (probability $p_0 := \delta_0 / (2\theta) \in (0, 1/2]$) such that for **every** $\alpha : \widetilde{Q} \to I_0$ and **both** conventions $\star \in \{[\cdot,\cdot), (\cdot,\cdot]\}$:
- no point $\tilde{q}_b$ ($b \ne a$) lies on any cone boundary of $\tilde{q}_a$ under $\alpha$;
- the graph $\mathrm{YY}_k^\star(\widetilde{Q}, \alpha)$ is unique (zero ties), independent of $\alpha \in I_0^{\widetilde{Q}}$ and of $\star$, and isomorphic via $\tilde{q}_a \mapsto q_a$ to a realization of $\mathrm{YY}_k^{\star_0}(Q, 0)$ (specifically, the one breaking distance ties by the strict total order $\{a, b\} \prec \{c, d\} \iff |\tilde{q}_a \tilde{q}_b| < |\tilde{q}_c \tilde{q}_d|$);
- $\operatorname{str}(\mathrm{YY}_k^\star(\widetilde{Q}, \alpha)) \ge T / 2$ (with $\infty / 2 := \infty$).

*Proof.*

**Part (a).** First suppose $\star_0 = [\cdot,\cdot)$. For each ordered pair $(a, b)$ with $a \ne b$, let $j_{a,b} \in \{0, \dots, k-1\}$ and $r_{a,b} \in [0, \theta)$ be the unique numbers such that
$$
\varphi(q_a q_b) - \alpha_0(q_a) \equiv j_{a,b}\theta + r_{a,b} \pmod{2\pi}.
$$
Since $Q$ is finite and $r_{a,b} < \theta$ for all $a \ne b$, set
$$
\delta_0 := \min_{a \ne b} (\theta - r_{a,b}) \in (0, \theta].
$$
Because $\theta = 2\pi/k$, the set $J_a$ is the union of the $k$ pairwise disjoint arcs $\bigl((\alpha_0(q_a) - m\theta - \delta_0) \bmod 2\pi,\, (\alpha_0(q_a) - m\theta) \bmod 2\pi\bigr)$ (each of length $\delta_0$, since $\delta_0 \le \theta$; as one may wrap around $0 = 2\pi$, $J_a$ has total Lebesgue measure $k\delta_0$). For any $\alpha(q_a) \in J_a$, write $\alpha(q_a) \equiv \alpha_0(q_a) + m_a \theta - \varepsilon_a \pmod{2\pi}$ with $m_a \in \mathbb{Z}$ and $\varepsilon_a \in (0, \delta_0)$. Then for all $b \ne a$,
$$
\varphi(q_a q_b) - \alpha(q_a) \equiv (j_{a,b} - m_a)\theta + (r_{a,b} + \varepsilon_a) \pmod{2\pi},
$$
and
$$
0 < \varepsilon_a \le r_{a,b} + \varepsilon_a < (\theta - \delta_0) + \delta_0 = \theta.
$$
Hence $q_b \in C_{q_a, j'_{a,b}}^{(\cdot,\cdot)}(\alpha)$ where $j'_{a,b} := (j_{a,b} - m_a) \bmod k$, and for $b_1, b_2$ with $j_{a,b_1} = j_{a,b_2}$ we have $r_{a,b_1} + \varepsilon_a < r_{a,b_2} + \varepsilon_a \iff r_{a,b_1} < r_{a,b_2}$. This proves (1)–(3) for $\star_0 = [\cdot,\cdot)$.

If $\star_0 = (\cdot,\cdot]$, write $\varphi(q_a q_b) - \alpha_0(q_a) \equiv j_{a,b}\theta + r'_{a,b} \pmod{2\pi}$ with $r'_{a,b} \in (0, \theta]$ and set $\delta_0 := \min_{a \ne b} r'_{a,b} \in (0, \theta]$. Writing $\alpha(q_a) \equiv \alpha_0(q_a) + m_a \theta + \varepsilon_a \pmod{2\pi}$ with $\varepsilon_a \in (0, \delta_0)$ gives
$$
\varphi(q_a q_b) - \alpha(q_a) \equiv (j_{a,b} - m_a)\theta + (r'_{a,b} - \varepsilon_a) \pmod{2\pi},
$$
with $0 < \delta_0 - \varepsilon_a \le r'_{a,b} - \varepsilon_a < \theta - 0 = \theta$. Again $J_a$ has measure $k\delta_0$ and (1)–(3) follow verbatim.

**Part (b).** Let $\sigma := +1$ if $\star_0 = [\cdot,\cdot)$ and $\sigma := -1$ if $\star_0 = (\cdot,\cdot]$, and rotate $Q$ counterclockwise by $\sigma \delta_0 / 2$ to obtain $Q' = \{q'_1, \dots, q'_s\}$. By the exact congruence in Part (a) (with $\varepsilon_a = \delta_0 / 2$ and $m_a = 0$), every ordered pair $a \ne b$ satisfies
$$
\varphi(q'_a q'_b) \equiv j_{a,b}\theta + \rho_{a,b} \pmod{2\pi}, \qquad \rho_{a,b} \in \bigl[\delta_0 / 2,\, \theta - \delta_0 / 2\bigr].
$$
Set
$$
d_{\min} := \min_{a \ne b} |q'_a q'_b| > 0, \qquad
g_{\min} := \min\bigl\{ \bigl||q'_a q'_b| - |q'_c q'_d|\bigr| : a \ne b,\; c \ne d,\; |q'_a q'_b| \ne |q'_c q'_d| \bigr\} \in (0, \infty],
$$
and choose
$$
\eta := \min\!\left(\frac{d_{\min}}{6},\; \frac{g_{\min}}{4},\; \frac{d_{\min}}{2} \sin\frac{\delta_0}{4}\right) > 0.
$$
(Note that $0 < \delta_0 / 4 \le \theta / 4 \le \pi / 4 < \pi / 2$, so $\sin(\delta_0 / 4) > 0$.)

Consider the nonempty open set $U := \prod_{a=1}^s D(q'_a, \eta) \subset (\mathbb{R}^2)^s$, where $D(x, \eta)$ is the open Euclidean disk of radius $\eta$ around $x$. In the $2s$ coordinates of $(\hat{q}_1, \dots, \hat{q}_s) \in (\mathbb{R}^2)^s$:
- for each triple of distinct indices $a, b, c$, the collinearity polynomial $\det(\hat{q}_b - \hat{q}_a, \hat{q}_c - \hat{q}_a)$ is not identically zero;
- for each pair of distinct unordered pairs $\{a, b\} \ne \{c, d\}$ (with $a \ne b$, $c \ne d$), the equal-distance polynomial $|\hat{q}_a - \hat{q}_b|^2 - |\hat{q}_c - \hat{q}_d|^2$ is not identically zero (picking e.g. $a \notin \{c, d\}$, its quadratic term in $\hat{q}_a$ is $|\hat{q}_a|^2 \not\equiv 0$).

The zero set of each nonzero real polynomial is closed and nowhere dense in $\mathbb{R}^{2s}$, so removing their finitely many zero sets from $U$ leaves a nonempty open set $U^* \subset U$. By density of $\mathbb{Q}^{2s}$ in $\mathbb{R}^{2s}$, pick $\hat{Q} = (\hat{q}_1, \dots, \hat{q}_s) \in U^* \cap (\mathbb{Q}^2)^s$. (Note $\hat{q}_a \ne \hat{q}_b$ for $a \ne b$ since $|\hat{q}_a \hat{q}_b| > d_{\min} - 2\eta \ge \frac{2}{3} d_{\min} > 0$, so $\hat{Q}$ is in strong general position.)

Check the angle and distance bounds for $\hat{Q}$:
1. *Angle:* For $a \ne b$, put $w := q'_b - q'_a$ and $\hat{w} := \hat{q}_b - \hat{q}_a$. Then $|w| \ge d_{\min}$ and $|\hat{w} - w| < 2\eta \le d_{\min}/3 < |w|$, so $\hat{w} \cdot w = |w|^2 + (\hat{w} - w) \cdot w \ge |w|(|w| - |\hat{w} - w|) > 0$. Thus the unoriented angle $\psi_{a,b}$ between $w$ and $\hat{w}$ lies in $[0, \pi/2)$ and satisfies
   $$
   |\hat{w} - w|^2 = |\hat{w}|^2 + |w|^2 - 2|\hat{w}||w|\cos\psi_{a,b} = \bigl(|\hat{w}| - |w|\cos\psi_{a,b}\bigr)^2 + |w|^2 \sin^2\psi_{a,b} \ge |w|^2 \sin^2\psi_{a,b},
   $$
   whence $\sin\psi_{a,b} \le \frac{|\hat{w} - w|}{|w|} < \frac{2\eta}{d_{\min}} \le \sin\frac{\delta_0}{4}$. Since $\psi_{a,b}, \delta_0/4 \in [0, \pi/2)$, we get $\psi_{a,b} < \delta_0 / 4$. Therefore
   $$
   \varphi(\hat{q}_a \hat{q}_b) \equiv j_{a,b}\theta + \hat{\rho}_{a,b} \pmod{2\pi}, \qquad \hat{\rho}_{a,b} \in (\delta_0 / 4,\, \theta - \delta_0 / 4).
   $$
2. *Axis window:* Since $\delta_0 \le \theta$, we have $\delta_0 / 4 \le \theta / 4 < \theta / 2$, so the $k$ open arcs $(m\theta - \delta_0/4,\, m\theta + \delta_0/4) \bmod 2\pi$ ($m = 0, \dots, k-1$) are pairwise disjoint and each has length $\delta_0 / 2$; thus $I_0$ has Lebesgue measure $k\delta_0 / 2$ and probability $p_0 = \delta_0 / (2\theta) \in (0, 1/2]$. For any $\alpha(\hat{q}_a) \in I_0$, write $\alpha(\hat{q}_a) = m_a \theta + \zeta_a$ with $m_a \in \mathbb{Z}$ and $|\zeta_a| < \delta_0 / 4$. Then $\hat{\rho}_{a,b} - \zeta_a \in (0, \theta)$, so $\hat{q}_b$ lies strictly inside the open cone $C_{\hat{q}_a, (j_{a,b} - m_a) \bmod k}^{(\cdot,\cdot)}(\alpha)$, and the cone partition of $\hat{Q} \setminus \{\hat{q}_a\}$ matches that of $Q \setminus \{q_a\}$ under $\alpha_0 \equiv 0$ (up to $j \mapsto (j - m_a) \bmod k$), independent of $\alpha \in I_0^{\hat{Q}}$ and $\star \in \{[\cdot,\cdot), (\cdot,\cdot]\}$.
3. *Strict distance order and realization matching:* If $|q_a q_c| < |q_a q_b|$, then $|q'_a q'_b| - |q'_a q'_c| \ge g_{\min} \ge 4\eta$, so
   $$
   |\hat{q}_a \hat{q}_c| < |q'_a q'_c| + 2\eta \le |q'_a q'_b| - 2\eta < |\hat{q}_a \hat{q}_b|.
   $$
   By contrapositive, whenever $|\hat{q}_a \hat{q}_b| < |\hat{q}_a \hat{q}_c|$, we have $|q_a q_b| \le |q_a q_c|$. Because $\hat{Q}$ has strictly distinct pairwise distances, the unique minimizer of $|\hat{q}_a \hat{q}_b|$ in every nonempty cone in the forward Yao step corresponds to a minimizer of $|q_a q_b|$ (specifically the one minimizing $|\hat{q}_a \hat{q}_b|$ among tied minimizers); hence $Y_k^\star(\hat{Q}, \alpha)$ corresponds identically to the forward Yao graph of $Q$ under the strict pair-order tie-breaker $\prec$ induced by $|\hat{q}_a \hat{q}_b|$. Repeating the same argument on each nonempty incoming cone $I_{a,j}$ in the reverse Yao step shows that $\mathrm{YY}_k^\star(\hat{Q}, \alpha)$ is isomorphic via $\hat{q}_a \mapsto q_a$ to the realization $G_0$ of $\mathrm{YY}_k^{\star_0}(Q, 0)$ under $\prec$.
4. *Stretch preservation:* Set $\lambda := 2\eta / d_{\min} \in (0, 1/3]$. For every $a \ne b$, $(1 - \lambda)|q_a q_b| < |\hat{q}_a \hat{q}_b| < (1 + \lambda)|q_a q_b|$. If $T = \infty$, $G_0$ is disconnected, hence $\mathrm{YY}_k^\star(\hat{Q}, \alpha)$ is disconnected and has stretch $\infty = T/2$. If $T < \infty$, pick $a \ne b$ with $d_{G_0}(q_a, q_b) \ge T |q_a q_b|$; every $\hat{q}_a$–$\hat{q}_b$ path $\hat{\pi}$ in $\mathrm{YY}_k^\star(\hat{Q}, \alpha)$ lifts to a $q_a$–$q_b$ path $\pi$ in $G_0$ with
   $$
   \frac{\operatorname{len}(\hat{\pi})}{|\hat{q}_a \hat{q}_b|} \ge \frac{1 - \lambda}{1 + \lambda} \cdot \frac{\operatorname{len}(\pi)}{|q_a q_b|} \ge \frac{1}{2} T,
   $$
   using $\frac{1 - \lambda}{1 + \lambda} - \frac{1}{2} = \frac{1 - 3\lambda}{2(1 + \lambda)} \ge 0$.

Finally, let $K \in \mathbb{Z}_{\ge 1}$ be a common denominator of all $2s$ rational coordinates of $\hat{Q}$, and define $\tilde{q}_a := K(\hat{q}_a - \hat{q}_1) \in \mathbb{Z}^2$ for $a = 1, \dots, s$. Translation and positive scaling preserve strong general position, all polar angles, all distance inequalities, and all distance ratios, while giving $\tilde{q}_1 = (0, 0)$. $\square$

---

### Lemma 3 (Disjoint replication, exact isolation, and amplification)
Fix $k \ge 2$ and $\star \in \{[\cdot,\cdot),\, (\cdot,\cdot]\}$. Let $\widetilde{Q} = \{\tilde{q}_1, \dots, \tilde{q}_s\} \subset \mathbb{Q}^2$ be a finite set of $s \ge 2$ points in strong general position with $\tilde{q}_1 = (0, 0)$ and diameter $D := \max_{a \ne b} |\tilde{q}_a \tilde{q}_b| > 0$. Suppose there exist a Borel set $I_0 \subset [0, 2\pi)$ of normalized measure $p_0 := \mathrm{Leb}(I_0)/(2\pi) \in (0, 1]$ and a real number $M \ge 1$ such that for every $\alpha : \widetilde{Q} \to I_0$, $\operatorname{str}(\mathrm{YY}_k^\star(\widetilde{Q}, \alpha)) \ge M + 1$.

Then for every integer $N \ge 1$ and every integer $r \ge 0$, there exists a finite set $P \subset \mathbb{Z}^2$ of cardinality $n = Ns + r$ in strong general position such that, for i.i.d. $(\alpha(u))_{u \in P} \sim \mathrm{Unif}[0, 2\pi)$ (and under any tie-breaking rule, as no distance ties occur),
$$
\Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P, \alpha)) \le M\bigr] \le (1 - p_0^s)^N \le e^{-N p_0^s}.
$$

*Proof.* Set $c_i^{(0)} := \bigl(i(2M + 7)D,\, 0\bigr) \in \mathbb{R}^2$ for $i = 1, \dots, N + r$, and consider the nonempty open set
$$
\Omega := (1, 2)^N \times \prod_{i=1}^{N+r} D\bigl(c_i^{(0)},\, D/2\bigr) \subset \mathbb{R}^{3N + 2r}.
$$
For a tuple $(\lambda_1, \dots, \lambda_N, c_1, \dots, c_{N+r}) \in \Omega$, define $n = Ns + r$ indexed points
$$
x_{i, a} := \lambda_i \tilde{q}_a + c_i \quad (1 \le i \le N,\; 1 \le a \le s), \qquad
x_{i, 1} := c_i \quad (N + 1 \le i \le N + r),
$$
and write $Q_i := \{x_{i, 1}, \dots, x_{i, s}\}$ for $1 \le i \le N$ and $Q_i := \{x_{i, 1}\}$ for $N + 1 \le i \le N + r$.

**Step 1: Separation.** For every $i \ne j$ in $\{1, \dots, N + r\}$,
$$
|c_i - c_j| > |c_i^{(0)} - c_j^{(0)}| - \frac{D}{2} - \frac{D}{2} \ge (2M + 7)D - D = (2M + 6)D.
$$
Since $\tilde{q}_1 = 0$, every $u \in Q_i$ satisfies $|u - c_i| \le \lambda_i D < 2D$ (for $i > N$, $|u - c_i| = 0$). Hence:
- for all $i \in \{1, \dots, N + r\}$ and all $u, v \in Q_i$, $|uv| \le \lambda_i D < 2D$;
- for all $i \ne j$ and all $u \in Q_i$, $w \in Q_j$, $|uw| \ge |c_i - c_j| - |u - c_i| - |w - c_j| > (2M + 6)D - 4D = (2M + 2)D$.

Since $M \ge 1$, $(2M + 2)D > 2D$, so the clusters $Q_1, \dots, Q_{N+r}$ are pairwise disjoint and $|P'| = Ns + r$, where $P' := \bigcup_{i=1}^{N+r} Q_i$.

**Step 2: Rational strong general position.** Setting $\lambda_i := 1$ for $i > N$ for uniform notation, check that every equal-distance polynomial $F := |x_{i,a} - x_{j,b}|^2 - |x_{i',a'} - x_{j',b'}|^2$ (for distinct unordered pairs $\{(i,a), (j,b)\} \ne \{(i',a'), (j',b')\}$ with $(i,a) \ne (j,b)$ and $(i',a') \ne (j',b')$) is not identically zero on $\mathbb{R}^{3N+2r}$:
- If $i = j$ and $i' = j'$, then $i, i' \le N$ and $F = \lambda_i^2 |\tilde{q}_a - \tilde{q}_b|^2 - \lambda_{i'}^2 |\tilde{q}_{a'} - \tilde{q}_{b'}|^2$. If $i = i'$, then $\{a, b\} \ne \{a', b'\}$, so the two squared distances differ by strong general position of $\widetilde{Q}$; if $i \ne i'$, $\lambda_i$ and $\lambda_{i'}$ are distinct variables with positive coefficients. Thus $F \not\equiv 0$.
- If $i = j$ and $i' \ne j'$ (or vice versa), the homogeneous quadratic part of $F$ in the $c$-variables is $-|c_{i'} - c_{j'}|^2 \not\equiv 0$.
- If $i \ne j$ and $i' \ne j'$ with $\{i, j\} \ne \{i', j'\}$, the quadratic part of $F$ in the $c$-variables is $|c_i - c_j|^2 - |c_{i'} - c_{j'}|^2 \not\equiv 0$ (an index in $\{i, j\} \triangle \{i', j'\}$ has coefficient $\pm 1$ on $|c_\ell|^2$).
- If $i \ne j$ and $\{i, j\} = \{i', j'\}$, assume WLOG $i = i'$ and $j = j'$. Writing $u := \lambda_i \tilde{q}_a - \lambda_j \tilde{q}_b$ and $v := \lambda_i \tilde{q}_{a'} - \lambda_j \tilde{q}_{b'}$, we have $F = 2(c_i - c_j) \cdot (u - v) + |u|^2 - |v|^2$. Since $(a, b) \ne (a', b')$, at least one of $a \ne a'$ (forcing $i \le N$) or $b \ne b'$ (forcing $j \le N$) holds; thus $u - v = \lambda_i(\tilde{q}_a - \tilde{q}_{a'}) - \lambda_j(\tilde{q}_b - \tilde{q}_{b'})$ is not identically zero as a polynomial in $(\lambda_1, \dots, \lambda_N)$, and pairing with the independent vector $c_i - c_j$ yields $F \not\equiv 0$.

Likewise, check every collinearity polynomial $G := \det(x_{j,b} - x_{i,a},\, x_{\ell,d} - x_{i,a})$ for three distinct indices $(i,a), (j,b), (\ell,d)$:
- If $i = j = \ell$, then $i \le N$ and $G = \lambda_i^2 \det(\tilde{q}_b - \tilde{q}_a, \tilde{q}_d - \tilde{q}_a) \not\equiv 0$ since $\widetilde{Q}$ has no three collinear points.
- If two cluster indices agree and the third differs (WLOG $i = j \ne \ell$, so $i \le N$ and $a \ne b$), then $x_{j,b} - x_{i,a} = \lambda_i(\tilde{q}_b - \tilde{q}_a) \ne 0$ while $x_{\ell,d} - x_{i,a}$ translates freely with $c_\ell$, so $G \not\equiv 0$.
- If $i, j, \ell$ are pairwise distinct, the coefficient of $(c_j)_1 (c_\ell)_2$ in $G$ is $1$, so $G \not\equiv 0$.

Removing the finitely many closed nowhere-dense zero sets from $\Omega$ and invoking density of $\mathbb{Q}^{3N+2r}$, choose $(\lambda_1, \dots, \lambda_N, c_1, \dots, c_{N+r}) \in \Omega \cap \mathbb{Q}^{3N+2r}$. Then $P' \subset \mathbb{Q}^2$ is in strong general position.

**Step 3: Exact induced-subgraph isolation.** Fix *any* $\alpha : P' \to [0, 2\pi)$ and *any* $i \in \{1, \dots, N\}$.
- *Forward Yao:* Take $u \in Q_i$ and $\ell \in \{0, \dots, k-1\}$. If $C_{u,\ell}^\star(\alpha) \cap Q_i \ne \emptyset$, then every $v \in C_{u,\ell}^\star(\alpha) \cap Q_i$ satisfies $|uv| < 2D < (2M + 2)D < |uw|$ for every $w \in P' \setminus Q_i$, so the unique nearest neighbor of $u$ in $C_{u,\ell}^\star(\alpha) \cap P'$ coincides with that in $C_{u,\ell}^\star(\alpha) \cap Q_i$. If $C_{u,\ell}^\star(\alpha) \cap Q_i = \emptyset$, then $u$ emits no edge to $Q_i$ in either $Y_k^\star(P', \alpha)$ or $Y_k^\star(Q_i, \alpha|_{Q_i})$. Hence for all $u, v \in Q_i$, $\overrightarrow{uv} \in Y_k^\star(P', \alpha) \iff \overrightarrow{uv} \in Y_k^\star(Q_i, \alpha|_{Q_i})$.
- *Reverse Yao:* Take $u \in Q_i$ and $\ell \in \{0, \dots, k-1\}$. If there exists $v \in C_{u,\ell}^\star(\alpha) \cap Q_i$ with $\overrightarrow{vu} \in Y_k^\star(Q_i, \alpha|_{Q_i})$ (equivalently $\in Y_k^\star(P', \alpha)$), then every $w \in C_{u,\ell}^\star(\alpha) \cap (P' \setminus Q_i)$ with $\overrightarrow{wu} \in Y_k^\star(P', \alpha)$ satisfies $|wu| > (2M + 2)D > 2D > |vu|$, so the unique shortest incoming edge at $u$ in $C_{u,\ell}^\star(\alpha)$ is the same in both graphs. Otherwise no edge $\overrightarrow{vu}$ with $v \in Q_i$ is retained in cone $\ell$ in either graph.

Thus the induced subgraph $\mathrm{YY}_k^\star(P', \alpha)[Q_i]$ equals $\mathrm{YY}_k^\star(Q_i, \alpha|_{Q_i})$ identically.

**Step 4: Stretch lower bound and probability.** For each $i \in \{1, \dots, N\}$, let $E_i$ be the event that $\alpha(u) \in I_0$ for all $u \in Q_i$. Since $Q_1, \dots, Q_N$ are pairwise disjoint and $(\alpha(u))_{u \in P'}$ are i.i.d. $\mathrm{Unif}[0, 2\pi)$, the events $E_1, \dots, E_N$ are mutually independent with $\Pr[E_i] = p_0^s$.

Suppose $E_i$ occurs. Because $q \mapsto \lambda_i q + c_i$ is a positive homothety composed with a translation, it preserves all polar angles and distance ratios, so $\mathrm{YY}_k^\star(Q_i, \alpha|_{Q_i})$ is isomorphic (preserving edge-length ratios) to $\mathrm{YY}_k^\star(\widetilde{Q}, \tilde{\alpha}_i)$ with $\tilde{\alpha}_i(\tilde{q}_a) := \alpha(x_{i,a}) \in I_0$. By hypothesis, there exist distinct $u, v \in Q_i$ with $d_{\mathrm{YY}_k^\star(Q_i, \alpha|_{Q_i})}(u, v) \ge (M + 1)|uv|$ (possibly $+\infty$). Let $\pi = (w_0, w_1, \dots, w_L)$ be any path from $u = w_0$ to $v = w_L$ in $\mathrm{YY}_k^\star(P', \alpha)$ (if none exists, $d_{\mathrm{YY}_k^\star(P', \alpha)}(u, v) = +\infty$):
- If $\{w_0, \dots, w_L\} \subseteq Q_i$, then by Step 3, $\pi$ is a path in $\mathrm{YY}_k^\star(Q_i, \alpha|_{Q_i})$, so $\operatorname{len}(\pi) \ge (M + 1)|uv|$.
- Otherwise pick $t \in \{1, \dots, L-1\}$ with $w_t \notin Q_i$, and let $a := \min\{q \ge 0 : w_{q+1} \notin Q_i\}$ and $b := \max\{q \le L-1 : w_q \notin Q_i\}$. Then $a + 1 \le t \le b$, so $a < b$, while both $(w_a, w_{a+1})$ and $(w_b, w_{b+1})$ join a point in $Q_i$ to a point in $P' \setminus Q_i$. Hence
  $$
  \operatorname{len}(\pi) \ge |w_a w_{a+1}| + |w_b w_{b+1}| > 2(2M + 2)D = (2M + 2)(2D) > (2M + 2)|uv| > (M + 1)|uv|.
  $$

Taking the infimum over all $u$–$v$ paths gives $\operatorname{str}(\mathrm{YY}_k^\star(P', \alpha)) \ge M + 1 > M$. Therefore
$$
\Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P', \alpha)) \le M\bigr] \le \Pr\!\left[\bigcap_{i=1}^N E_i^c\right] = (1 - p_0^s)^N \le e^{-N p_0^s},
$$
using $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$. Finally, multiplying every point of $P' \subset \mathbb{Q}^2$ by a common positive integer denominator yields $P \subset \mathbb{Z}^2$ with the identical random-axis stretch distribution and strong general position. $\square$

---

## 3. General Transfer Theorem

### Theorem 1 (Deterministic-to-random-axis transfer)
Fix an integer $k \ge 2$ and conventions $\star_0, \star \in \{[\cdot,\cdot),\, (\cdot,\cdot]\}$. Suppose there exists a sequence of finite point sets $\{Q_m\}_{m \ge 1}$ in $\mathbb{R}^2$ ($|Q_m| \ge 2$) and numbers $T_m \in [1, \infty]$ with $\lim_{m \to \infty} T_m = +\infty$ such that every realization of $\mathrm{YY}_k^{\star_0}(Q_m, 0)$ (under arbitrary choices among equidistant nearest points in each cone) has $\operatorname{str}(\mathrm{YY}_k^{\star_0}(Q_m, 0)) \ge T_m$.

Then there exist an integer $n_1 \ge 2$, a sequence of finite point sets $(P_n)_{n \ge n_1}$ with $P_n \subset \mathbb{Z}^2$, $|P_n| = n$, and $P_n$ in strong general position, and a diverging sequence of integers $M_n \to \infty$, such that for every $n \ge n_1$ (under i.i.d. $(\alpha(u))_{u \in P_n} \sim \mathrm{Unif}[0, 2\pi)$):
1. $\Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le M_n\bigr] \le e^{-\sqrt{n}}$, and
2. $\mathbb{E}\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha))\bigr] \ge (M_n + 1)(1 - e^{-\sqrt{n}}) \xrightarrow[n \to \infty]{} +\infty$.

In particular, for every fixed constant $t \ge 1$, $\Pr[\mathrm{YY}_k^\star(P_n, \alpha) \text{ is a } t\text{-spanner}] \le e^{-\sqrt{n}}$ for all sufficiently large $n$.

*Proof.* For each integer $M \ge 1$, choose $m = m(M)$ so that $T_m \ge 2M + 2$. Applying Lemma 2(b) to $Q_m$ yields $\widetilde{Q}^{(M)} \subset \mathbb{Z}^2$ of size $s_M := |Q_m| \ge 2$ in strong general position with $\tilde{q}_1^{(M)} = (0, 0)$ and an axis window $I_0^{(M)}$ of probability $p_0(M) \in (0, 1/2]$ on which $\operatorname{str}(\mathrm{YY}_k^\star(\widetilde{Q}^{(M)}, \alpha)) \ge T_m / 2 \ge M + 1$. Set $p_M := p_0(M)^{s_M} \in (0, 1]$.

Define strictly increasing integers $n_M$ recursively by $n_0 := 1$ and
$$
n_M := \max\!\left(n_{M-1} + 1,\; \left\lceil \frac{4 s_M^2}{p_M^2} \right\rceil\right) \qquad (M \ge 1).
$$
Since $s_M \ge 2$ and $p_M \le 1$, we have $n_M \ge 4 s_M^2 / p_M^2 \ge 4 s_M^2 \ge 8 s_M > 2 s_M$. For every integer $n \ge n_1$, define $M_n := \max\{M \ge 1 : n_M \le n\}$; clearly $M_n \to \infty$ as $n \to \infty$. Put $M := M_n$, $N := \lfloor n / s_M \rfloor$, and $r := n - N s_M \in \{0, \dots, s_M - 1\}$. Since $s_M - 1 < s_M \le n / 2$, we have
$$
N = \frac{n - r}{s_M} \ge \frac{n - (s_M - 1)}{s_M} > \frac{n}{2 s_M} \ge 1.
$$
Since $n \ge 4 s_M^2 / p_M^2$, we have $\sqrt{n} \ge 2 s_M / p_M$, and therefore
$$
N p_M > \frac{n p_M}{2 s_M} = \sqrt{n} \cdot \frac{\sqrt{n}\, p_M}{2 s_M} \ge \sqrt{n}.
$$
Let $P_n \subset \mathbb{Z}^2$ be the $n$-point strong-general-position set produced by Lemma 3 for $(\widetilde{Q}^{(M)}, I_0^{(M)}, M, N, r)$. Then
$$
\Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le M_n\bigr] \le e^{-N p_M} \le e^{-\sqrt{n}}.
$$
Because $\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \ge M_n + 1$ on the event $\bigcup_{i=1}^N E_i$ of probability $1 - (1 - p_M)^N \ge 1 - e^{-\sqrt{n}}$ (and $\operatorname{str} \ge 1 > 0$ everywhere), we obtain $\mathbb{E}[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha))] \ge (M_n + 1)(1 - e^{-\sqrt{n}})$ (valid in $[0, \infty]$ even if $\operatorname{str} = +\infty$ with positive probability). Finally, for any fixed $t \ge 1$ and all $n \ge n_{\lceil t \rceil}$, $M_n \ge \lceil t \rceil \ge t$, so $\Pr[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le t] \le \Pr[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le M_n] \le e^{-\sqrt{n}}$. $\square$

### Remarks on generalizations of Theorem 1
1. **No point perturbation (Lemma 2(a) + Lemma 1):** If a deterministic counterexample family $\{Q_m\}$ is only guaranteed to have stretch $T_m \to \infty$ under a *consistent* tie-breaking rule $\tau$ (e.g., lexicographic coordinate order, vertex-ID order, or within-cone polar-angle order), one can skip point perturbation entirely: apply Lemma 1 if $\star \ne \star_0$, then place $N$ pure translates $Q_m + (i(M+4)D_m, 0)$ (plus $r$ dummy translates) and apply Lemma 2(a). Translation preserves lexicographic order and within-cone polar-angle order, and the same probability bound $\Pr[\operatorname{str} \le M_n] \le e^{-\sqrt{n}}$ holds verbatim (only dropping the extra distinct-distance / $\mathbb{Z}^2$ guarantee).
2. **Arbitrary non-uniform fixed-axis counterexamples:** Lemma 2(a) (and a routine per-vertex-axis version of Lemma 2(b) and Lemma 3, taking $E_i = \bigcap_{a=1}^s \{\alpha(x_{i,a}) \in I_{0,a}\}$) works verbatim if $Q_m$ comes with an *arbitrary* deterministic individual polar-axis assignment $\alpha_0 : Q_m \to [0, 2\pi)$ rather than $\alpha_0 \equiv 0$.
3. **Independent forward and reverse axes, and general axis distributions:** If each vertex draws two independent random axes $\alpha_u^{\mathrm{fwd}}, \alpha_u^{\mathrm{rev}} \sim \mathrm{Unif}[0, 2\pi)$ for the forward and reverse Yao steps, requiring both to lie in $I_0$ simply replaces $p_0^s$ by $p_0^{2s}$. If $\alpha(u)$ are i.i.d. from any Borel distribution $\mu$ on $[0, 2\pi)$, rotating $\widetilde{Q}^{(M)}$ by any point $\alpha_* \in \operatorname{supp}(\mu)$ shifts $I_0$ to an open neighborhood of $\alpha_*$, giving $\mu(I_0) > 0$, so Theorem 1 still applies.

---

## 4. Refutation of Li–Zhan's Conjecture for All Odd $k \ge 7$

We cite the published theorem of Jin, Li, and Zhan (SoCG 2018):

> **Theorem A** (Jin–Li–Zhan, *"Odd Yao–Yao Graphs are Not Spanners"*, *34th International Symposium on Computational Geometry (SoCG 2018)*, LIPIcs **99**, pp. 49:1–49:15, `doi:10.4230/LIPIcs.SoCG.2018.49`; `arXiv:1704.03132v4`, Theorem 4 [`\label{thm:odd}`] and Lemma 28 [`\label{lm:length}`]).
> For every integer $r \ge 3$ and every $m \in \mathbb{Z}_{\ge 1}$, there exists a finite point set $\mathcal{P}_{r,m} \subset \mathbb{R}^2$ containing two distinct points $\mu_1, \mu_2$ such that in $\mathrm{YY}_{2r+1}^{(\cdot,\cdot]}(\mathcal{P}_{r,m}, 0)$ (built via Algorithm 2 [`\label{alg:yy}`], where each cone in the forward and reverse Yao steps selects *any* shortest eligible point, with no tie-breaking restriction),
> $$
> \frac{d_{\mathrm{YY}_{2r+1}^{(\cdot,\cdot]}(\mathcal{P}_{r,m}, 0)}(\mu_1, \mu_2)}{|\mu_1 \mu_2|} \ge (1 - 6 d_0^{-1}) \rho^{m-1},
> $$
> where $d_0 > \lceil 6\bigl(1 - \cos(\pi/(2r+1))\bigr)^{-1} \rceil$ is an integer constant depending only on $r$ and $\rho := (1 - 6 d_0^{-1})\cos^{-1}(\pi/(2r+1)) > 1$.

*(Audit note on tie-breaking in Theorem A: in `arXiv:1704.03132v4`, Definitions 2–3 and Algorithm 2 [`\label{alg:yy}`] impose no tie-breaking condition, and every edge-exclusion step in Observation 18 [`\label{obs:varphi}`], Lemmas 19–20 [`\label{lm:left}`, `\label{lm:right}`], and Lemmas 25–26 [`\label{lm:aux2norm}`, `\label{lm:aux}`] relies on a strictly closer blocker point $|x y| < |x z|$ in the same cone, while auxiliary blocking edges have strictly unique nearest endpoints by Property 24 [`\label{prop:aux}`]. Thus Theorem A holds for every realization across all arbitrary choices among equidistant nearest points — and even if restricted to consistent tie-breaking, Remark 1 above preserves the full probabilistic refutation.)*

### Theorem 2 (Refutation for all odd $k \ge 7$)
For every odd integer $k = 2r + 1 \ge 7$ and both half-open cone conventions $\star \in \{[\cdot,\cdot),\, (\cdot,\cdot]\}$, there exist $n_1 \ge 2$, a sequence of strong-general-position integer point sets $(P_n)_{n \ge n_1}$ with $P_n \subset \mathbb{Z}^2$ and $|P_n| = n$, and a sequence $M_n \to \infty$ such that under i.i.d. uniform polar axes $(\alpha(u))_{u \in P_n} \sim \mathrm{Unif}[0, 2\pi)$:
$$
\Pr\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le M_n\bigr] \le e^{-\sqrt{n}}
\qquad\text{and}\qquad
\mathbb{E}\!\bigl[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha))\bigr] \ge (M_n + 1)(1 - e^{-\sqrt{n}}) \to \infty.
$$
Consequently, Li–Zhan's ESA 2016 conjecture is **false** under readings **(R1)**, **(R1')**, and **(R2)** (even when restricted to integer point sets in strong general position, and under either cone convention).

*Proof.* Set $T_m := (1 - 6 d_0^{-1}) \rho^{m-1}$. Since $\rho > 1$ and $1 - 6 d_0^{-1} > 0$, we have $\lim_{m \to \infty} T_m = +\infty$. Applying Theorem 1 to $\{\mathcal{P}_{r,m}\}_{m \ge 1}$ with $\star_0 = (\cdot,\cdot]$ and $\star \in \{[\cdot,\cdot), (\cdot,\cdot]\}$ yields the exact bounds on $P_n$. For any candidate $k_0 \in \mathbb{N}$ and any candidate $t_k \in [1, \infty)$ at an odd $k > \max(k_0, 6)$, we have $\Pr[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le t_k] \le e^{-\sqrt{n}} \to 0$ (refuting (R1) and (R1')) and $\mathbb{E}[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha))] \to \infty$ (refuting (R2)). $\square$

---

## 5. Completely Self-Contained Refutation for $k = 2$ and $k = 3$ (Including Pairwise Expectation)

As an unconditional, zero-citation companion result — and to illustrate Theorem 1 on concrete integer sets — we prove that for $k \in \{2, 3\}$, even a **single** 4-point integer set in strong general position disconnects $\mathrm{YY}_k^\star$ with positive probability, refuting **(R1)**, **(R1')**, **(R2)**, **and** the pairwise expected-stretch reading **(R3)**.

### Theorem 3 (Explicit 4-point disconnected witnesses for $k = 2$ and $k = 3$)
Consider the two 4-point integer sets
$$
Q^{(2)} := \bigl\{v_0=(0,0),\; v_1=(0,-3),\; v_2=(1,2),\; v_3=(-3,-1)\bigr\}, \qquad
Q^{(3)} := \bigl\{v_0=(0,0),\; v_1=(1,-1),\; v_2=(-2,-2),\; v_3=(-2,1)\bigr\}.
$$
Under either cone convention $\star \in \{[\cdot,\cdot), (\cdot,\cdot]\}$ and i.i.d. uniform polar axes on $[0, 2\pi)$:
1. Both $Q^{(2)}$ and $Q^{(3)}$ are in strong general position.
2. $\Pr\!\bigl[\mathrm{YY}_2^\star(Q^{(2)}, \alpha) \text{ is disconnected}\bigr] \ge \frac{1}{1296}$, and $\mathbb{E}\!\bigl[d_{\mathrm{YY}_2^\star(Q^{(2)}, \alpha)}(v_0, v_3)\bigr] = +\infty$.
3. $\Pr\!\bigl[\mathrm{YY}_3^\star(Q^{(3)}, \alpha) \text{ is disconnected}\bigr] \ge \frac{1}{256}$, and $\mathbb{E}\!\bigl[d_{\mathrm{YY}_3^\star(Q^{(3)}, \alpha)}(v_0, v_2)\bigr] = +\infty$.
4. Applying Lemma 3 directly to $Q^{(k)}$ with the explicit window $I_0^{(k)}$ (following the threshold construction of Theorem 1 with $s_M = 4$ and $p_M = 1/1296$ for $k = 2$, $p_M = 1/256$ for $k = 3$) yields strong-general-position sequences $(P_n)_{n \ge n_1} \subset \mathbb{Z}^2$ with $\Pr[\operatorname{str}(\mathrm{YY}_k^\star(P_n, \alpha)) \le M_n] \le e^{-\sqrt{n}}$ and $M_n \to \infty$ (with $n_1 = 4 \cdot 4^2 \cdot 1296^2$ for $k = 2$ and $n_1 = 4 \cdot 4^2 \cdot 256^2$ for $k = 3$; indeed, for any $n \ge n_1$ one can choose $M_n$ arbitrarily large, e.g. $M_n = n$, since $T = +\infty$ holds for the fixed 4-point set $Q^{(k)}$).

*Proof.*

Note the exact inequalities $\tan(\pi/12) = 2 - \sqrt{3} < 1/3$ (since $\sqrt{3} > 5/3 \iff 27 > 25$) and $\arctan(1/2) < \pi/6$ (since $1/2 < 1/\sqrt{3} \iff 3 < 4$).

**Case $k = 2$ ($\theta = \pi$, cone boundaries $\{0, \pi\}$).**
- *Strong general position:* The 6 pairwise squared distances are $|v_0 v_2|^2 = 5$, $|v_0 v_1|^2 = 9$, $|v_0 v_3|^2 = 10$, $|v_1 v_3|^2 = 13$, $|v_2 v_3|^2 = 25$, $|v_1 v_2|^2 = 26$ (all distinct). The four $2 \times 2$ determinants $\det(v_b - v_a, v_c - v_a)$ for $(a,b,c) \in \{(0,1,2), (0,1,3), (0,2,3), (1,2,3)\}$ are $3, -9, 5, 17$ (all nonzero).
- *Angular margin:* Every pair has $\Delta y \ne 0$. Among pairs with $\Delta x \ne 0$, $|\Delta y / \Delta x| \in \{1/3, 2/3, 3/4, 2, 5\}$, so $\min |\Delta y / \Delta x| = 1/3 > \tan(\pi/12)$. Thus every ordered pair $(v_i, v_j)$ lies at angular distance strictly greater than $\pi/12$ from $\{0, \pi\}$.
- *Graph at $\alpha \equiv 0$:* Cone $0$ is the open upper half-plane (angles in $(0, \pi)$); cone $1$ is the open lower half-plane (angles in $(\pi, 2\pi)$).
  - Forward Yao: $v_0$ picks $v_2$ (cone 0, $d^2=5$) and $v_1$ over $v_3$ (cone 1, $9 < 10$); $v_1$ sees all three points in cone 0 and picks $v_0$ ($9 < 13 < 26$); $v_2$ sees all three in cone 1 and picks $v_0$ ($5 < 25 < 26$); $v_3$ picks $v_0$ over $v_2$ (cone 0, $10 < 25$) and $v_1$ (cone 1, $d^2=13$).
  - Reverse Yao: $v_3$ has no incoming edges; at $v_0$, incoming $\overrightarrow{v_3 v_0}$ (cone 1, $d^2=10$) is discarded in favor of $\overrightarrow{v_1 v_0}$ (cone 1, $d^2=9$); at $v_1$, incoming $\overrightarrow{v_3 v_1}$ (cone 0, $d^2=13$) is discarded in favor of $\overrightarrow{v_0 v_1}$ (cone 0, $d^2=9$).
  - Thus $v_3$ is isolated in $\mathrm{YY}_2^\star(Q^{(2)}, 0)$ (the edge set is $\{\{v_0, v_1\}, \{v_0, v_2\}\}$).
- *Probability:* Let $I_0^{(2)} := [0, \pi/12) \cup (11\pi/12, 13\pi/12) \cup (23\pi/12, 2\pi)$ (Lebesgue measure $\pi/3$, probability $1/6$). For every $\alpha \in (I_0^{(2)})^4$, every ordered pair stays strictly inside the same cone (up to index swap), so $v_3$ remains isolated and $d(v_0, v_3) = +\infty$. This event has probability $(1/6)^4 = 1/1296$.

**Case $k = 3$ ($\theta = 2\pi/3$, cone boundaries $\{0, 2\pi/3, 4\pi/3\}$).**
- *Strong general position:* The 6 pairwise squared distances are $|v_0 v_1|^2 = 2$, $|v_0 v_3|^2 = 5$, $|v_0 v_2|^2 = 8$, $|v_2 v_3|^2 = 9$, $|v_1 v_2|^2 = 10$, $|v_1 v_3|^2 = 13$ (all distinct). The four determinants $\det(v_b - v_a, v_c - v_a)$ for $(a,b,c) \in \{(0,1,2), (0,1,3), (0,2,3), (1,2,3)\}$ are $-4, -1, -6, -9$ (all nonzero).
- *Angular margin ($\ge \pi/12$ from $\{0, 2\pi/3, 4\pi/3\}$):*
  - $v_1 - v_0 = (1,-1)$ (angle $7\pi/4$, cone 2, dist $\pi/4$ from $2\pi$); $v_0 - v_1 = (-1,1)$ (angle $3\pi/4$, cone 1, dist $\pi/12$ from $2\pi/3$).
  - $v_2 - v_0 = (-2,-2)$ (angle $5\pi/4$, cone 1, dist $\pi/12$ from $4\pi/3$); $v_0 - v_2 = (2,2)$ (angle $\pi/4$, cone 0, dist $\pi/4$ from $0$).
  - $v_3 - v_0 = (-2,1)$ (angle $\pi - \arctan(1/2) \in (5\pi/6, \pi)$, cone 1, dist $> \pi/6$ from $2\pi/3$); $v_0 - v_3 = (2,-1)$ (angle $2\pi - \arctan(1/2)$, cone 2, dist $\arctan(1/2) > \pi/12$ from $2\pi$).
  - $v_2 - v_1 = (-3,-1)$ (angle $\pi + \arctan(1/3) \in (\pi, 7\pi/6)$, cone 1, dist $> \pi/6$ from $4\pi/3$); $v_1 - v_2 = (3,1)$ (angle $\arctan(1/3) \in (\pi/12, \pi/6)$, cone 0, dist $> \pi/12$ from $0$).
  - $v_3 - v_1 = (-3,2)$ (angle $\pi - \arctan(2/3) \in (3\pi/4, \pi)$ since $2/3 < 1$, cone 1, dist $> \pi/12$ from $2\pi/3$); $v_1 - v_3 = (3,-2)$ (angle $2\pi - \arctan(2/3)$, cone 2, dist $> \pi/12$ from $2\pi$).
  - $v_3 - v_2 = (0,3)$ (angle $\pi/2$, cone 0, dist $\pi/6$ from $2\pi/3$); $v_2 - v_3 = (0,-3)$ (angle $3\pi/2$, cone 2, dist $\pi/6$ from $4\pi/3$).
- *Graph at $\alpha \equiv 0$:*
  - Forward Yao: $v_0$ picks $v_1$ (cone 2, $d^2=2$) and $v_3$ over $v_2$ (cone 1, $5 < 8$); $v_1$ sees all three in cone 1 and picks $v_0$ ($2 < 10 < 13$); $v_2$ sees all three in cone 0 and picks $v_0$ ($8 < 9 < 10$); $v_3$ sees all three in cone 2 and picks $v_0$ ($5 < 9 < 13$).
  - Reverse Yao: $v_2$ has no incoming edges; at $v_0$, incoming $\overrightarrow{v_2 v_0}$ (cone 1, $d^2=8$) is discarded in favor of $\overrightarrow{v_3 v_0}$ (cone 1, $d^2=5$).
  - Thus $v_2$ is isolated in $\mathrm{YY}_3^\star(Q^{(3)}, 0)$ (the edge set is $\{\{v_0, v_1\}, \{v_0, v_3\}\}$).
- *Probability:* Let $I_0^{(3)} := [0, \pi/12) \cup (7\pi/12, 3\pi/4) \cup (5\pi/4, 17\pi/12) \cup (23\pi/12, 2\pi)$ (the points of $[0, 2\pi)$ at circular distance strictly less than $\pi/12$ from $\{0, 2\pi/3, 4\pi/3\}$, of Lebesgue measure $3 \cdot (\pi/6) = \pi/2$, probability $1/4$). For every $\alpha \in (I_0^{(3)})^4$, every ordered pair stays strictly inside the same open cone (up to cyclic shift), so $v_2$ remains isolated and $d(v_0, v_2) = +\infty$. This event has probability $(1/4)^4 = 1/256$.

*(Part 4 follows directly from Lemma 3 with the threshold calculation of Theorem 1; note also that for $k \in \{4, 5, 6\}$, deterministic shared-axis non-spanner families are known from Damian–Molla–Pinciu (EWCG 2009), El Molla (2009), and Barba et al. (*JoCG* 2015), so Theorem 1 / Remark 1 likewise refute (R1), (R1'), and (R2) for $k \in \{4, 5, 6\}$ whenever their deterministic bounds hold under arbitrary/consistent tie-breaking — we did not separately audit those three papers' tie-breaking, as Theorem 2 already settles all odd $k \ge 7$.)* $\square$

---

## 6. Verification, Scope Accounting, and Novelty Receipt

### Exact zero-float computational verification
[verify.py](verify.py) runs with zero floating-point literals, zero `float`/`complex` conversions, and zero third-party packages (only `int`, `fractions.Fraction`, `math.isqrt`, plus a self-checking AST audit):
1. Verifies $Q^{(2)}$ and $Q^{(3)}$ (strong general position, exact $\pi/12$ angular margins in $\mathbb{Q}(\sqrt{3})$, exact $Y_k$ and $\mathrm{YY}_k$ graphs under both $[\cdot,\cdot)$ and $(\cdot,\cdot]$, invariance under non-uniform rational-tangent axis perturbations inside $I_0^{(k)}$ with cyclic cone shifts, connectivity restoration at alternate axes, and exact $N = 3$ homothetic copies $+ r = 2$ dummy points replication of $Q^{(3)}$ in $\mathbb{Z}^2$ confirming induced-subgraph isolation and an exiting/re-entering path with stretch $> 10$).
2. Implements exact arithmetic in the degree-6 number field $\mathbb{Q}(\tan(\pi/7)) \cong \mathbb{Q}[x]/(x^6 - 21x^4 + 35x^2 - 7)$ (verifying the identity $-\operatorname{Im}((1+ix)^7)/x = x^6 - 21x^4 + 35x^2 - 7$, Eisenstein irreducibility at $7$, unique root isolation of $\tan(\pi/7) \in (0, 1/2)$, and exact `Fraction` interval-bisection sign tests) and tests Jin–Li–Zhan's core 6-point boundary-incident gadget (`longtoy`, `arXiv:1704.03132v4`, §5, Fig. 21 [`\label{fig:longtoy}`]) at odd $k = 7$ (`8` exact boundary incidences, `0` ties): verifies `uv` is present without `r` and blocked with `r` (leaving `u-xi1-xi2-r-v`), verifies Lemma 1 ($x$-axis reflection swapping $(\cdot,\cdot]$ and $[\cdot,\cdot)$), Lemma 2(a) (one-sided positive/negative individual axis perturbations eliminating all boundary incidences and preserving $\mathrm{YY}_7$), Lemma 2(b) (clockwise rotation + integer perturbation to a strong-general-position 6-point set $\widetilde{Q} \subset \mathbb{Z}^2$ preserving $\mathrm{YY}_7$ under both conventions and two-sided individual axis perturbations), and Lemma 3 ($N = 2$ homothetic copies $+ r = 1$ dummy point in $\mathbb{Z}^2$, one copy in the good window and one copy with `uv` restored, verifying induced-subgraph isolation and exact `isqrt`-certified stretch $> 1.05$).
3. Tests Lemmas 1, 2(a), and 2(b) on a $k = 4$ set possessing both cone-boundary incidences and nontrivial distance ties (where reversing tie-breaking changes $\mathrm{YY}_4$), confirming the perturbed integer set $\widetilde{Q}$ reproduces the exact consistent pair-order tie-breaking realization of $Q$.
4. Checks the exact rational/integer threshold inequalities in Lemma 2(b) and Theorem 1 ($2s_M N \ge n$ and $(N p_M)^2 \ge n$ for $n \ge \lceil 4 s_M^2 / p_M^2 \rceil$).

### What is established vs. what remains open
- **Established (modulo Jin–Li–Zhan, SoCG 2018, `arXiv:1704.03132v4`, Theorem 4 [`\label{thm:odd}`]):** Random-axis $\mathrm{YY}_k^\star$ fails (R1), (R1'), and (R2) for every odd $k \ge 7$, under both $[\cdot,\cdot)$ and $(\cdot,\cdot]$, even on strong-general-position subsets of $\mathbb{Z}^2$, with failure probability $\le e^{-\sqrt{n}}$ for a diverging stretch $M_n \to \infty$. (And the companion remark in Li–Zhan §5 on non-uniform non-centrosymmetric cones is already refuted directly by Jin–Li–Zhan 2018.)
- **Established unconditionally (zero external citations):** Theorem 1 (general transfer theorem) and Theorem 3 ($k \in \{2, 3\}$, refuting (R1), (R1'), (R2), and also pairwise expected stretch (R3)).
- **Not established (open):**
  1. **Pairwise expected stretch (R3)** for $k \ge 7$ (and $k \in \{4, 5, 6\}$): whether there exist $k_0, t_k$ such that $\sup_P \max_{u \ne v \in P} \mathbb{E}[d_{\mathrm{YY}_k(P,\alpha)}(u, v)] / |uv| \le t_k$. Because $\mathrm{YY}_k$ is a weak $t$-spanner for $k \ge 7$, disjoint replication does not refute (R3).
  2. **Even $k \ge 8$** for (R1)–(R2): deterministic shared-axis $\mathrm{YY}_{2m}$ is a spanner for all $m \ge 42$ (Li–Zhan 2016), while deterministic *arbitrary individual-axis* $\mathrm{YY}_{2m}$ ($2m \ge 8$) remains open. By Remark 2, any deterministic arbitrary-axis non-spanner family for $\mathrm{YY}_{2m}$ would immediately extend Theorem 2 to $k = 2m$.
  3. **Tie-breaking audit for $k \in \{4, 5, 6\}$** in Damian–Molla–Pinciu (2009), El Molla (2009), and Barba et al. (2015) (not needed to refute "for $k$ large enough").
  4. **Full proof audit of Jin–Li–Zhan (SoCG 2018):** Theorem 2 relies on the peer-reviewed SoCG 2018 result Theorem A (we audited its definitions, algorithm, and strict-inequality structure in `arXiv:1704.03132v4`, not every geometric case of its 40-page proof).

### Gate 2 Novelty Receipt (`2026-12-30T16:48Z`)
- **arXiv API (`tools/arxiv_fetch.py query`):**
  - `all:"Yao-Yao" AND all:spanner` $\to$ 7 results total, newest `1808.04744v1` (2018-08-14, *Spanning Properties of Theta-Theta-6*); includes `1704.03132v4` and `1604.05814v2`. None mentions or solves random individual polar axes.
  - `all:"sparse-Yao" AND all:spanner` $\to$ 2 results total (`1604.05814v2`, `1206.3628v1`).
- **Local `isitsolved` & watch snapshots:**
  - `tools/isitsolved_watch.py query "yao"` $\to$ 0 matches (only unrelated `IIS-O-0065` Yao's garbled circuits and author surname matches).
  - `grep -rni "yao-yao\|1604\.05814\|esa\.2016\.62\|polar axis" watch/snapshots/` $\to$ 0 hits.
- **GitHub read-only search (`gh search code`):**
  - `"1604.05814"` $\to$ 8 results (only bib/weekly-arxiv listings and unrelated numeric stock/CSV strings).
  - `"LIPIcs.ESA.2016.62"` $\to$ 3 results (only bib files, incl. `edemaine/topp`).
  - `"Yao-Yao" --repo 1337isnot1337/solved-conjectures` $\to$ 0 hits.
- **Web search (`search_web`):**
  - Queried `"Yao-Yao" ("polar axis" OR "random" OR "individual" OR "rotated") "spanner"`, `"Odd Yao-Yao Graphs are Not Spanners" "random" OR "polar axis" OR "individual"`, `"Odd Yao-Yao Graphs are Not Spanners" (erratum OR flaw OR bug OR corrected OR retraction OR SoCG 2018)`, `"1604.05814" OR "Almost All Even Yao-Yao Graphs Are Spanners" "random"`, `"Problem 70" "Yao-Yao" "random" OR "polar axis" OR "spanner"`, `"Yao-Yao" "2026" "polar axis" OR "spanner"`.
  - Confirmed `LIPIcs.SoCG.2018.49` has no reported erratum/retraction and no paper/note settles the random individual polar-axis conjecture of Li–Zhan (ESA 2016). (Also confirmed `arXiv:1704.03132v4` itself does not mention "random" or "polar axis" anywhere in its `.tex` source.)
- **Residuals:** OpenAlex `filter=cites:` was not queried (rate-limited per `TARGET.md`), and paywalled/unindexed papers after SoCG 2018 not matching the queries above are not covered. Note also that the published LIPIcs version `LIPIcs.ESA.2016.62` (not just `arXiv:1604.05814v2`) was quoted in `TARGET.md` and matches `arXiv:1604.05814v2` §5 verbatim.
