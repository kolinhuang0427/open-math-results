# Proof of Conjecture 6.1 (Computability of $\mathrm{Fix}^{-1}$ in 2D Smooth Uniformly Convex Banach Spaces)

> **Scope & prior-art notice:** **Only Conjecture 6.1 (Theorem 2, §4 below) is claimed as a novel settlement.** Conjecture 6.5 ($\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f)$ without a `weakly inward` / boundary condition) was already proved 9 years before *LMCS* 2015 by **S. Matsushita and W. Takahashi**, *"Strong convergence theorems for nonexpansive nonself-mappings without boundary conditions"*, *Nonlinear Analysis: Theory, Methods & Applications* **68**(2):412–419 (Jan. 2008; online Dec. 13, 2006; `doi:10.1016/j.na.2006.11.007`, **Lemmas 3.1 & 3.3**; primary Elsevier PDF closed-access and not directly read, verified verbatim via OA **R. Wangkeeree and P. Markshoe**, *Appl. Math. Sci.* **2**(22):1053–1062, 2008). Sections 2–3 (Theorem 1 and Propositions 1–2) are included strictly as **expository, self-contained helper statements**.

## 1. Statements and Definitions

Recall the definitions from Eike Neumann, *"Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees"*, *Logical Methods in Computer Science* **11**(4:20):1–44 (December 29, 2015, `doi:10.2168/LMCS-11(4:20)2015`, `https://lmcs.episciences.org/1621/pdf`, `CC-BY-ND 2.0`, byte-identical to `arXiv:1506.05127`), §4 p. 28 and §6 pp. 38–39:
- A real Banach space $(E, \|\cdot\|)$ is **strictly convex** if for all $u, v \in E$ with $\|u\| = \|v\| = 1$ and $u \neq v$, we have $\|\frac{1}{2}(u + v)\| < 1$. It is **uniformly convex** if for every $\varepsilon \in (0, 2]$ there exists $\delta(\varepsilon) > 0$ such that $\|u\| = \|v\| = 1$ and $\|u - v\| \ge \varepsilon$ imply $\|\frac{1}{2}(u + v)\| \le 1 - \delta(\varepsilon)$. Clearly every uniformly convex space is strictly convex.
- A mapping $f : K \to E$ is **nonexpansive** if $\|f(x) - f(y)\| \le \|x - y\|$ for all $x, y \in K$; denote $\mathcal{N}(K)$ for the space of nonexpansive self-maps of $K$ and $\mathrm{Fix}(f) := \{x \in K : f(x) = x\}$.
- Let $K \subseteq C \subseteq E$ be nonempty sets. A mapping $P : C \to K$ is a **retraction** onto $K$ if $P(x) = x$ for all $x \in K$. It is **sunny** if for every $x \in C$ and every $\alpha \in [0, 1]$ such that $\alpha x + (1 - \alpha)P(x) \in C$ (which holds automatically whenever $C$ is convex),
  $$P\big(\alpha x + (1 - \alpha)P(x)\big) = P(x).$$
  *(Equivalently, setting $t = \alpha \in [0, 1]$, $P(P(x) + t(x - P(x))) = P(x)$, matching §6, VoR p. 38 verbatim.)*
- A Banach space $E$ is **smooth** if its dual $E'$ is strictly convex.

---

## 2. Expository Self-Contained Proof of Conjecture 6.5 (Prior Art: Matsushita & Takahashi 2006/2008)

> **Expository helper statement — NOT claimed as novel.** Prior art: S. Matsushita and W. Takahashi, *Nonlinear Anal.* **68**(2):412–419, 2008 (online Dec. 13, 2006), `doi:10.1016/j.na.2006.11.007`, Lemmas 3.1 & 3.3, verified via OA Wangkeeree & Markshoe, *Appl. Math. Sci.* **2**(22):1053–1062, 2008 (primary Elsevier PDF closed-access).

**Theorem 1 (expository helper; prior art: Matsushita & Takahashi 2006/2008).**
Let $E$ be any **strictly convex** real normed space (in particular, any uniformly convex Banach space of any dimension, without requiring smoothness). Let $K \subseteq C \subseteq E$ be nonempty sets with $C$ convex (e.g., $C = E$ and $K$ nonempty, closed, bounded, convex). Let $f : K \to C$ be nonexpansive with $\mathrm{Fix}(f) \neq \emptyset$, and let $P : C \to K$ be any sunny nonexpansive retraction of $C$ onto $K$. Then $P \circ f : K \to K$ is nonexpansive and
$$\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f).$$

*Proof.*
For any $a, b \in K$, $\|P(f(a)) - P(f(b))\| \le \|f(a) - f(b)\| \le \|a - b\|$, so $P \circ f \in \mathcal{N}(K)$.

- **($\supseteq$):** If $x \in \mathrm{Fix}(f)$, then $x \in K$ and $f(x) = x \in K$. Because $P$ is a retraction onto $K$, $P(f(x)) = P(x) = x$, so $x \in \mathrm{Fix}(P \circ f)$.

- **($\subseteq$):** Let $x \in \mathrm{Fix}(P \circ f)$, so $x \in K$ and $P(f(x)) = x$. Since $\mathrm{Fix}(f) \neq \emptyset$, choose $y \in \mathrm{Fix}(f) \subseteq K$ (so $f(y) = y$ and $P(y) = y$).
  - If $x = y$, then $f(x) = f(y) = y = x$, so $x \in \mathrm{Fix}(f)$.
  - Assume $x \neq y$, and write $z := f(x) \in C$ and $r := \|x - y\| > 0$. Consider the midpoint
    $$m := \tfrac{1}{2} z + \tfrac{1}{2} x = \tfrac{1}{2} z + \tfrac{1}{2} P(z).$$
    Because $z \in C$, $x = P(z) \in K \subseteq C$, and $C$ is convex, we have $m \in C$.
    1. By sunniness of $P$ (at $\alpha = \frac{1}{2}$): $P(m) = P(z) = x$.
    2. By nonexpansiveness of $P$ (with $P(y) = y$):
       $$r = \|x - y\| = \|P(z) - P(y)\| \le \|z - y\| = \|f(x) - f(y)\| \le \|x - y\| = r,$$
       so $\|z - y\| = r$.
    3. Applying nonexpansiveness of $P$ to $m$ and $y$, and the triangle inequality to $m - y = \frac{1}{2}(x - y) + \frac{1}{2}(z - y)$:
       $$r = \|x - y\| = \|P(m) - P(y)\| \le \|m - y\| \le \tfrac{1}{2}\|x - y\| + \tfrac{1}{2}\|z - y\| = \tfrac{1}{2} r + \tfrac{1}{2} r = r.$$
       Hence $\|m - y\| = r$.
    4. Setting $u := (x - y)/r$ and $v := (z - y)/r$, we have $\|u\| = \|v\| = 1$ and $\|\frac{1}{2}(u + v)\| = \|m - y\|/r = 1$. By strict convexity of $E$, it follows that $u = v$, hence $z - y = x - y$, i.e., $f(x) = z = x$. Thus $x \in \mathrm{Fix}(f)$. $\square$

*(Remark: Setting $C = E$ and noting that uniform convexity implies strict convexity gives a self-contained proof of Conjecture 6.5 (§6, VoR p. 39) — even without assuming $E$ is smooth, $\dim E = 2$, $K$ is bounded, or $\partial K$ is free of line segments. This fact is prior art due to Matsushita & Takahashi 2006/2008, Lemmas 3.1 & 3.3, and is included here solely to keep the proof of Theorem 2 self-contained.)*

---

## 3. Expository Sharpness Notes for Theorem 1

Neither **strict convexity** nor **sunniness** can be dropped from Theorem 1:

**Proposition 1 (Strict convexity is necessary).**
In the smooth-free, non-strictly-convex 2D Banach space $E = (\mathbb{R}^2, \|\cdot\|_\infty)$, let $K = [0, 1]^2$, let $P(u, v) = (\mathrm{clamp}(u, 0, 1), \mathrm{clamp}(v, 0, 1))$ where $\mathrm{clamp}(s, 0, 1) = \min(\max(s, 0), 1)$, and let $f : K \to E$ be $f(u, v) = (u, -u)$. Then:
1. $P : E \to K$ is a sunny nonexpansive retraction onto $K$.
2. $f$ is nonexpansive with $(0, 0) \in \mathrm{Fix}(f) \neq \emptyset$.
3. $(1, 0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$.

*Proof.*
(1) Clearly $P(u, v) = (u, v)$ on $K$. Since $\mathrm{clamp}(\cdot, 0, 1)$ is 1-Lipschitz on $\mathbb{R}$, $\|P(a) - P(b)\|_\infty \le \|a - b\|_\infty$. For any $s \in \mathbb{R}$ and $\alpha \in [0, 1]$, letting $c = \mathrm{clamp}(s, 0, 1)$, if $s \in [0, 1]$ then $\alpha s + (1-\alpha)c = s$; if $s > 1$ then $c = 1$ and $\alpha s + (1-\alpha) \ge 1$; if $s < 0$ then $c = 0$ and $\alpha s \le 0$. In all cases $\mathrm{clamp}(\alpha s + (1-\alpha)c, 0, 1) = c$, so $P$ is sunny.
(2) For any $(u_1, v_1), (u_2, v_2) \in K$, $\|f(u_1, v_1) - f(u_2, v_2)\|_\infty = \max(|u_1 - u_2|, |u_1 - u_2|) = |u_1 - u_2| \le \|(u_1, v_1) - (u_2, v_2)\|_\infty$, and $f(0, 0) = (0, 0)$.
(3) $f(1, 0) = (1, -1) \neq (1, 0)$, yet $P(f(1, 0)) = P(1, -1) = (1, 0)$. $\square$

**Proposition 2 (Sunniness is necessary).**
In the 2D Hilbert space $E = (\mathbb{R}^2, \|\cdot\|_2)$ (smooth and uniformly convex), let $K = [0, 1] \times \{0\}$, let $P : E \to K$ be the radial retraction $P(u, v) = (\min(\|(u, v)\|_2, 1), 0)$, and let $f : K \to E$ be $f(u, 0) = (0, u)$. Then:
1. $P : E \to K$ is a nonexpansive retraction onto $K$ (not sunny).
2. $f$ is an isometry (hence nonexpansive) with $(0, 0) \in \mathrm{Fix}(f) \neq \emptyset$.
3. $(1, 0) \in \mathrm{Fix}(P \circ f) \setminus \mathrm{Fix}(f)$.

*Proof.*
(1) For $(u, 0) \in K$, $\|(u, 0)\|_2 = u \in [0, 1]$, so $P(u, 0) = (u, 0)$. For any $a, b \in E$, since $t \mapsto \min(t, 1)$ is 1-Lipschitz on $\mathbb{R}_{\ge 0}$, $\|P(a) - P(b)\|_2 = |\min(\|a\|_2, 1) - \min(\|b\|_2, 1)| \le |\|a\|_2 - \|b\|_2| \le \|a - b\|_2$. (Non-sunniness: $P(0, 1) = (1, 0)$, while $P(\frac{1}{2}(0, 1) + \frac{1}{2}(1, 0)) = P(\frac{1}{2}, \frac{1}{2}) = (1/\sqrt{2}, 0) \neq (1, 0)$.)
(2) $\|f(u_1, 0) - f(u_2, 0)\|_2 = |u_1 - u_2| = \|(u_1, 0) - (u_2, 0)\|_2$, and $f(0, 0) = (0, 0)$.
(3) $f(1, 0) = (0, 1) \neq (1, 0)$, yet $P(f(1, 0)) = P(0, 1) = (1, 0)$. $\square$

---

## 4. Proof of Conjecture 6.1 (VoR §6, p. 38 — Sole Novel Claim)

**Theorem 2 (Conjecture 6.1, VoR p. 38).**
Let $E$ be a uniformly convex, smooth, computable real Banach space of dimension two, and let $K \subseteq E$ be bounded, convex, and located (hence nonempty and closed by Definition 2.14(i), VoR p. 10; if $K = \emptyset$ under any convention permitting empty located sets, the domain $\mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\}$ is empty and the claim holds vacuously). Then the multi-valued mapping
$$\mathrm{Fix}^{-1} : \mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\} \rightrightarrows \mathcal{N}(K)$$
is computable.

*Proof.*
We fill every step of the proof strategy following Conjecture 6.5 (§6, VoR p. 39), verifying all computability and Banach-space hypotheses explicitly:

1. **Computability of the dual $E'$, inverse coordinates, and pairing:** Since $E$ is a 2-dimensional computable Banach space, choose a computable linearly independent basis $\{e_1, e_2\} \subseteq E$, giving a computable linear isomorphism $\Phi : \mathbb{R}^2 \to E$, $\Phi(\alpha_1, \alpha_2) = \alpha_1 e_1 + \alpha_2 e_2$. By compactness of the $\ell_\infty$-unit sphere, fix a rational constant $M > 1 / \min_{\|\alpha\|_\infty = 1} \|\Phi(\alpha)\|$, so $\|\alpha\|_\infty \le M \|\Phi(\alpha)\|$ for all $\alpha \in \mathbb{R}^2$.
   - *Computability of $\Phi^{-1} : E \to \mathbb{R}^2$:* Given a $\delta_E$-name of $x \in E$ and precision $k \in \mathbb{N}$, search over $\alpha \in \mathbb{Q}^2$ until $\|\Phi(\alpha) - x\| < 2^{-k} / M$ (guaranteed to terminate since $\Phi(\mathbb{Q}^2)$ is dense in $E$ and $\|\cdot\|$ is computable); then $\|\Phi^{-1}(x) - \alpha\|_\infty \le M \|x - \Phi(\alpha)\| < 2^{-k}$. Hence $\Phi^{-1}$ is $(\delta_E, \rho^2)$-computable.
   - *Computability of the dual norm $\|\cdot\|_{E'}$:* Identify $E'$ with $\mathbb{R}^2$ via the dual basis $\{\varphi_1, \varphi_2\}$ ($\varphi_i(e_j) = \delta_{ij}$) and linear isomorphism $\Psi(\beta_1, \beta_2) = \beta_1 \varphi_1 + \beta_2 \varphi_2$, so $\langle \Phi(\alpha), \Psi(\beta) \rangle = \alpha_1 \beta_1 + \alpha_2 \beta_2$. Under $\Phi^{-1}$, the closed unit ball $B_E = \{x \in E : \|x\| \le 1\}$ corresponds to $\widehat{B} := \{\alpha \in \mathbb{R}^2 : \|\Phi(\alpha)\| \le 1\} \subseteq [-M, M]^2$, which is co-semi-decidable in the computably compact box $[-M, M]^2$ and therefore **computably compact** (a $\mathcal{K}$-name is computable). Moreover, $\widehat{B}$ contains a **computable dense sequence** (hence is computably overt, cf. VoR p. 19): enumerate all $\alpha \in \mathbb{Q}^2$ satisfying the semi-decidable condition $\|\Phi(\alpha)\| < 1$; this is nonempty ($0 \in \mathbb{Q}^2$) and dense in $\widehat{B}$ (for any $\alpha \in \widehat{B}$ and $\varepsilon > 0$, take $t \in (0, 1)$ close to $1$ so $\|\Phi(t\alpha)\| \le t < 1$, then approximate $t\alpha$ by $q \in \mathbb{Q}^2$ keeping $\|\Phi(q)\| < 1$ and $\|q - \alpha\|_\infty < \varepsilon$). Having both a $\mathcal{K}$-name and a computable dense sequence in $\widehat{B}$, **Theorem 2.9 (VoR p. 8)** yields uniform computability of the dual norm $\|\Psi(\beta)\|_{E'} = \max_{\alpha \in \widehat{B}} |\alpha_1 \beta_1 + \alpha_2 \beta_2|$ (upper semi-computable from finite rational covers of $\widehat{B}$, and lower semi-computable as the supremum over the computable dense sequence).
   - *Dual structure and pairing:* Since $\Psi$ is a linear isomorphism onto the finite-dimensional space $E'$ and $\|\cdot\|_{E'}$ is computable, picking rational constants $0 < c_1 \le \min_{\|\beta\|_\infty=1} \|\Psi(\beta)\|_{E'}$ and $c_2 \ge \max_{\|\beta\|_\infty=1} \|\Psi(\beta)\|_{E'}$ gives $c_1 \|\beta\|_\infty \le \|\Psi(\beta)\|_{E'} \le c_2 \|\beta\|_\infty$, so $\Psi : (\mathbb{R}^2, \rho^2) \to (E', \delta_{E'})$ and $\Psi^{-1}$ are computable (with $\{\varphi_1, \varphi_2\}$ a computable basis generating the normed structure). Composing with $\Phi^{-1}$, the pairing $\langle x, \varphi \rangle = \langle \Phi(\Phi^{-1}(x)), \Psi(\Psi^{-1}(\varphi)) \rangle$ is $(\delta_E \times \delta_{E'}, \rho)$-computable. Thus $(E', \|\cdot\|_{E'})$ satisfies **Definition 2.16 (VoR p. 11)** with computable pairing.

2. **Translating $\mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\}$ to rational half-spaces:** First we establish computable equivalence $\delta_E \equiv \delta_{E_w}$ on $E$:
   - $\delta_E \le \delta_{E_w}$ follows from the $(\delta_E \times \delta_{E'}, \rho)$-computability of the duality pairing $(\cdot, \cdot)$ proved in Step 1 (Remark 4.3, VoR p. 25);
   - $\delta_{E_w} \le \delta_E$ follows by evaluating $\alpha_i := \langle x, \varphi_i \rangle$ on the computable dual basis $\{\varphi_1, \varphi_2\} \subseteq E'$ and computing $x = \alpha_1 e_1 + \alpha_2 e_2$ in $(E, \delta_E)$ (cf. also Proposition 4.13, VoR p. 29 on compact sets).
   Hence $\kappa^E \equiv \kappa^{E_w}$, $\psi^E \equiv \psi^{E_w}$, and $\upsilon^E \equiv \upsilon^{E_w}$. Given $A \in \mathcal{K}^{\mathrm{co}}(K) \setminus \{\emptyset\}$, we compose the computable inclusion $K \hookrightarrow E$ with $\kappa^E \equiv \kappa^{E_w}$ and **Theorem 4.11 (VoR p. 28)** ($\kappa_{\mathrm{HB}} \equiv (\kappa^{E_w})|_{\mathcal{K}^{\mathrm{co}}(E_w)}$) to uniformly compute a $\kappa_{\mathrm{HB}}$-name of $A$, which provides a sequence $(h_n)_{n \in \mathbb{N}}$ of *all* closed rational half-spaces $h_n = \{x \in E : \langle x, x'_n \rangle + a_n \le 0\}$ **containing $A$ in their interior** (Definition 4.9, VoR p. 28). In particular:
   - $\bigcap_{n \in \mathbb{N}} h_n = A$ (by the Hahn–Banach separation lemma, Lemma 4.10, VoR p. 28);
   - because $\emptyset \neq A \subseteq K$ and $A \subseteq \mathrm{int}(h_n)$, we have $K \cap \mathrm{int}(h_n) \neq \emptyset$ for every $n \in \mathbb{N}$.

3. **Computing $\psi_{\mathrm{dist}}$-names of $h_n \cap K$:** Since $K$ is nonempty, bounded, closed, convex, and located, in finite dimension it is both co-semi-decidable and computably overt (cf. Conjecture 6.1, footnote 5, VoR p. 38), giving $\psi^E \sqcap \upsilon^E$ and hence $\psi^{E_w} \sqcap \upsilon^{E_w}$ by Step 2. Applying **Corollary 5.6 (VoR p. 33)** to each $(K, h_n)$ (whose hypothesis $K \cap \mathrm{int}(h_n) \neq \emptyset$ holds by Step 2) uniformly computes a $\psi_{\mathrm{dist}}$-name of each nonempty closed convex subset $K_n := h_n \cap K \subseteq K$.

4. **Computing sunny nonexpansive retractions $f_n : K \to K_n$:** By **Theorem 6.4 (VoR p. 38)** (applied with $C = K$, using that $E$ is smooth, computable, and 2-dimensional, and $K, K_n$ are nonempty, closed, bounded, convex, and located), we uniformly compute a sequence $(f_n)_{n \in \mathbb{N}}$ in $\mathcal{N}(K)$ such that $f_n = \operatorname{SRet}_K(K_n)$ is the unique sunny nonexpansive retraction of $K$ onto $K_n = h_n \cap K$. In particular, $\mathrm{Fix}(f_n) = K_n = h_n \cap K$.
   *(Note: Also, if any step produces a nonexpansive map $g : K \to E$ with $\mathrm{Fix}(g) = A \neq \emptyset$, picking rational $x_0 \in E, r_0 > 0$ with $K \subseteq \overline{B}(x_0, r_0)$ gives $g(K) \subseteq \overline{B}(x_0, 3r_0) =: C$, because for $a \in A \subseteq K$ and $x \in K$, $\|g(x) - x_0\| \le \|g(x) - a\| + \|a - x_0\| \le \|x - a\| + r_0 \le 3r_0$. Moreover, $C$ is nonempty, closed, bounded, convex, and **located** since $d(x, \overline{B}(x_0, 3r_0)) = \max(0, \|x - x_0\| - 3r_0)$ is computable. Hence $P := \operatorname{SRet}_C(K) : C \to K$ is computable by Theorem 6.4 (VoR p. 38) and equals the restriction to $C$ of the unique sunny nonexpansive retraction of $E$ onto $K$ by Theorems 6.2–6.3 (VoR p. 38), and Theorem 1 gives $P \circ g \in \mathcal{N}(K)$ with $\mathrm{Fix}(P \circ g) = \mathrm{Fix}(g) = A$.)*

5. **Combining into a single self-map $f \in \mathcal{N}(K)$:** Choose $\lambda_n := 2^{-n-1} \in (0, 1)$, so $\sum_{n=0}^{\infty} \lambda_n = 1$. Since $E$ is uniformly convex (hence strictly convex), $K$ is nonempty, closed, bounded, and convex (Definition 2.14(i), VoR p. 10), each $f_n \in \mathcal{N}(K)$, and $\bigcap_{n \in \mathbb{N}} \mathrm{Fix}(f_n) = \bigcap_{n \in \mathbb{N}} (h_n \cap K) = A \neq \emptyset$, the series
   $$f(x) := \sum_{n=0}^{\infty} 2^{-n-1} f_n(x)$$
   converges uniformly on $K$ (fixing a rational constant $B \ge \sup_{x \in K} \|x\|$, the tail satisfies $\|\sum_{n > N} 2^{-n-1} f_n(x)\| \le 2^{-N-1} B$). Each partial convex combination $y_N := \sum_{n=0}^N 2^{-n-1} f_n(x) + 2^{-N-1} f_0(x)$ lies in $K$ by convexity (as the weights sum to $1$) and satisfies $\|y_N - f(x)\| \le 2^{-N} B \to 0$, so $f(x) \in K$ by closedness of $K$. By Bruck's theorem (**Theorem 5.3, VoR p. 32**), $f \in \mathcal{N}(K)$ satisfies $\mathrm{Fix}(f) = \bigcap_{n \in \mathbb{N}} \mathrm{Fix}(f_n) = A$, and the explicit uniform error bound $2^{-N-1} B$ makes $f$ uniformly computable in $\mathcal{N}(K)$ from $(f_n)_{n \in \mathbb{N}}$. *(Note: even if the theorem is read with $f_n : K \to E$ as in the sketch on VoR p. 39, applying Step 4's located enclosing-ball sunny nonexpansive retraction $P = \operatorname{SRet}_{\overline{B}(x_0, 3r_0)}(K)$ and **Theorem 1** yields $P \circ f \in \mathcal{N}(K)$ with $\mathrm{Fix}(P \circ f) = \mathrm{Fix}(f) = A$.)* $\square$

---

## References
- E. Neumann, *"Computational Problems in Metric Fixed Point Theory and their Weihrauch Degrees"*, *Logical Methods in Computer Science* **11**(4:20):1–44, Dec. 29, 2015 (`doi:10.2168/LMCS-11(4:20)2015`, `https://lmcs.episciences.org/1621/pdf`, `CC-BY-ND 2.0`, byte-identical to `arXiv:1506.05127`).
- R. E. Bruck, *"Properties of fixed-point sets of nonexpansive mappings in Banach spaces"*, *Trans. AMS* **179**:251–262, 1973; *"Nonexpansive projections on subsets of Banach spaces"*, *Pacific J. Math.* **47**:341–355, 1973.
- L. Karlovitz, *"The construction and application of contractive retractions in 2-dimensional normed linear spaces"*, *Indiana Univ. Math. J.* **22**:473–481, 1972 (cited as [38] in Neumann 2015, VoR p. 42).
- S. Matsushita and W. Takahashi, *"Strong convergence theorems for nonexpansive nonself-mappings without boundary conditions"*, *Nonlinear Analysis: Theory, Methods & Applications* **68**(2):412–419, Jan. 2008 (online Dec. 13, 2006; `doi:10.1016/j.na.2006.11.007`, Lemmas 3.1 & 3.3; prior art for Conjecture 6.5 / Theorem 1; primary Elsevier VoR PDF closed-access, not directly read).
- R. Wangkeeree and P. Markshoe, *"Viscosity Approximative Methods for Nonexpansive Nonself-Mappings without Boundary Conditions in Banach Spaces"*, *Applied Mathematical Sciences* **2**(22):1053–1062, 2008 (OA citing paper used to verify Matsushita & Takahashi Lemmas 3.1 & 3.3 verbatim as Lemmas 2.2 & 2.4).
