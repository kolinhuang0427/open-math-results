# Proof: Unconditional Soundness of $\mathcal{U}_{\mathrm{opt}}$ for $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRSs (*RTA 2011* Cor. 4.6 / *LMCS 2012* Thm. 4.3)

- **Targets:**
  - Naoki Nishida, Masahiko Sakai, and Toshiki Sakabe, *RTA 2011*, *LIPIcs* **10**:267–282 (`doi:10.4230/LIPIcs.RTA.2011.267`, `CC-BY-NC-ND 3.0`), **Corollary 4.6** (p. 277 / PDF p. 11) and **Theorem 4.5**.
  - Journal version: *LMCS* **8**(3:04):1–49 (2012), `doi:10.2168/LMCS-8(3:4)2012` (`CC-BY-ND 2.0`, p. 49; `arXiv:1206.5694`), **Section 4.1, Theorem 4.3 (p. 13)** and **Section 4.4, Theorem 4.17 (p. 18)**.
- **Verdict:** **TRUE** — the `non-LV or non-collapsing` (`non-LV or non-RV`) hypothesis can be **removed completely**.

---

## 1. Exact Definitions (*RTA 2011*, pp. 269–273)

- $\mathcal{F}$ is a finite signature, $\mathcal{V}$ a countably infinite set of variables, $\mathcal{T}(\mathcal{F}, \mathcal{V})$ the terms over $\mathcal{F}$, and $\mathrm{Sub}(\mathcal{F}, \mathcal{V})$ substitutions with range in $\mathcal{T}(\mathcal{F}, \mathcal{V})$.
- An **extended oriented conditional rewrite rule** is $\rho : l \to r \Leftarrow s_1 \twoheadrightarrow t_1; \dots; s_k \twoheadrightarrow t_k$ ($k \ge 0$) with $l, r, s_i, t_i \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ (where $l \in \mathcal{V}$ is allowed, i.e., LV rules, and $r \in \mathcal{V}$ is allowed, i.e., collapsing/RV rules).
- An **eDCTRS** $R$ over $\mathcal{F}$ is a finite set of such rules satisfying **determinism**: $\mathrm{Var}(s_i) \subseteq \mathrm{Var}(l, t_1, \dots, t_{i-1})$ for every $1 \le i \le k$. It is a **3-eDCTRS** if additionally $\mathrm{Var}(r) \subseteq \mathrm{Var}(l, t_1, \dots, t_k)$ for every rule.
- Reduction $\to_R = \bigcup_{n \ge 0} \to_{(n), R}$ is defined by $\to_{(0), R} = \emptyset$ and $C[l\sigma]_p \to_{(n+1), R} C[r\sigma]_p$ whenever $\rho : l \to r \Leftarrow s_1 \twoheadrightarrow t_1; \dots; s_k \twoheadrightarrow t_k \in R$ and $s_j \sigma \to^*_{(n), R} t_j \sigma$ for all $1 \le j \le k$.
- The **optimized unraveling** $\mathcal{U}_{\mathrm{opt}}(R)$ over $\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)} = \mathcal{F} \cup \{U_i^\rho \mid \rho \in R,\; 1 \le i \le k_\rho\}$ maps an unconditional rule $\rho : l \to r$ to $\{l \to r\}$ and a conditional rule $\rho : l \to r \Leftarrow s_1 \twoheadrightarrow t_1; \dots; s_k \twoheadrightarrow t_k$ ($k \ge 1$) to
  $$\mathcal{U}_{\mathrm{opt}}(\rho) = \bigl\{\, l \to U_1^\rho(s_1, \overrightarrow{X_1}),\; U_1^\rho(t_1, \overrightarrow{X_1}) \to U_2^\rho(s_2, \overrightarrow{X_2}),\; \dots,\; U_k^\rho(t_k, \overrightarrow{X_k}) \to r \,\bigr\},$$
  where $X_i = \mathrm{Var}(l, t_1, \dots, t_{i-1}) \cap \mathrm{Var}(r, t_i, s_{i+1}, t_{i+1}, \dots, s_k, t_k)$.
  (By determinism, $\mathrm{Var}(s_1) \subseteq \mathrm{Var}(l)$, $X_1 \subseteq \mathrm{Var}(l)$, and for $1 \le i < k$, $\mathrm{Var}(s_{i+1}) \cup X_{i+1} \subseteq \mathrm{Var}(t_i) \cup X_i$. Hence the **only** rules of $\mathcal{U}_{\mathrm{opt}}(\rho)$ that can contain extra variables are the final rules $U_k^\rho(t_k, \overrightarrow{X_k}) \to r$ [or $l \to r$ if $k = 0$], with extra variables $\mathrm{EVar}(\rho) = \mathrm{Var}(r) \setminus \mathrm{Var}(l, t_1, \dots, t_k)$; in particular, a 3-eDCTRS produces no extra variables.)
- By *RTA 2011* Lemma 3.7, $R$ is **$\mathcal{U}_{\mathrm{opt}}$-LL** iff for every $\rho \in R$:
  1. $l, t_1, \dots, t_k$ are all linear, and
  2. $\mathrm{Var}(t_i) \cap \mathrm{Var}(l, t_1, \dots, t_{i-1}) = \emptyset$ for all $1 \le i \le k$ (which implies $\mathrm{Var}(t_i) \cap X_i = \emptyset$ and that $\mathrm{Var}(l), \mathrm{Var}(t_1), \dots, \mathrm{Var}(t_k)$ are pairwise disjoint).

---

## 2. The Preimage Simulation Relation ${\triangleright}$

Let $R$ be **any** $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRS over $\mathcal{F}$ (allowing arbitrary LV rules, arbitrary collapsing/RV rules, and arbitrary extra variables in $r$). Define ${\triangleright} \subseteq \mathcal{T}(\mathcal{F}, \mathcal{V}) \times \mathcal{T}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$ inductively as the **smallest** binary relation closed under the following three rules:

- **(R1)** If $u, w \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ and $u \to^*_R w$, then $u \triangleright w$.
- **(R2)** If $f \in \mathcal{F}^m$ ($m \ge 0$), $u, u_1, \dots, u_m \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $v_1, \dots, v_m \in \mathcal{T}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$, $u \to^*_R f(u_1, \dots, u_m)$, and $u_j \triangleright v_j$ for all $1 \le j \le m$, then $u \triangleright f(v_1, \dots, v_m)$.
- **(R3)** If $\rho : l \to r \Leftarrow s_1 \twoheadrightarrow t_1; \dots; s_k \twoheadrightarrow t_k \in R$ ($k \ge 1$), $1 \le i \le k$, $\theta_1, \dots, \theta_i \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ satisfy:
  - $u \to^*_R l\theta_1$,
  - for all $1 \le j < i$: $s_j \theta_j \to^*_R t_j \theta_{j+1}$ and $x\theta_j = x\theta_{j+1}$ for all $x \in X_j$,
  and $v_0, (v_y)_{y \in X_i} \in \mathcal{T}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$ satisfy $s_i \theta_i \triangleright v_0$ and $y\theta_i \triangleright v_y$ for all $y \in X_i$, then
  $$u \triangleright U_i^\rho(v_0, \vec{v}_y).$$

*(Note: in `(R3)`, $s_i \theta_i, y\theta_i \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ because $s_i \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ and $\theta_i \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$, while $v_0, v_y$ may contain arbitrary $U$-symbols.)*

---

## 3. Five Short Lemmas

**Lemma 1 (Left Monotonicity).** *If $u', u \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $u' \to^*_R u$, and $u \triangleright v$, then $u' \triangleright v$.*

*Proof.* Immediate by transitivity of $\to^*_R$ in whichever of `(R1)`, `(R2)`, `(R3)` derived $u \triangleright v$. $\square$

**Lemma 2 (Reflection on $\mathcal{T}(\mathcal{F}, \mathcal{V})$).** *If $u \triangleright w$ and $w \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, then $u \to^*_R w$.*

*Proof.* Structural induction on the derivation of $u \triangleright w$:
- `(R1)`: $u \to^*_R w$ directly.
- `(R2)`: $u \to^*_R f(u_1, \dots, u_m)$ and $w = f(v_1, \dots, v_m)$ with $v_j \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ and $u_j \triangleright v_j$. By IH, $u_j \to^*_R v_j$ for each $j$, so $u \to^*_R f(u_1, \dots, u_m) \to^*_R f(v_1, \dots, v_m) = w$.
- `(R3)`: impossible, since $\mathrm{root}(w) = U_i^\rho \notin \mathcal{F}$. $\square$

**Lemma 3 (Linear Matching).** *If $p \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ is linear, $\sigma \in \mathrm{Sub}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$, and $u \triangleright p\sigma$, then there exists $\theta \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ such that $u \to^*_R p\theta$ and $x\theta \triangleright x\sigma$ for all $x \in \mathrm{Var}(p)$.*

*Proof.* Structural induction on $p$:
- $p = x \in \mathcal{V}$: set $\theta = \{x \mapsto u\} \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$. Then $u \to^0_R u = p\theta$ and $x\theta = u \triangleright x\sigma$.
- $p = f(p_1, \dots, p_m)$ ($f \in \mathcal{F}^m$, $m \ge 0$): since $\mathrm{root}(p\sigma) = f \in \mathcal{F}$, `(R3)` cannot derive $u \triangleright p\sigma$.
  - If derived by `(R1)`: $u \to^*_R p\sigma \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, so $x\sigma \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ for all $x \in \mathrm{Var}(p)$. Set $\theta = \{x \mapsto x\sigma \mid x \in \mathrm{Var}(p)\} \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$; then $u \to^*_R p\sigma = p\theta$ and $x\theta = x\sigma \triangleright x\sigma$ by `(R1)`.
  - If derived by `(R2)`: $u \to^*_R f(u_1, \dots, u_m)$ and $u_j \triangleright p_j \sigma$ for each $j$. By IH, obtain $\theta_j \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ with $u_j \to^*_R p_j \theta_j$ and $x\theta_j \triangleright x\sigma$ for all $x \in \mathrm{Var}(p_j)$. Because $p$ is linear, the sets $\mathrm{Var}(p_j)$ are pairwise disjoint, so $\theta = \bigcup_{j=1}^m \theta_j|_{\mathrm{Var}(p_j)} \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ is well-defined and yields $u \to^*_R f(u_1, \dots, u_m) \to^*_R f(p_1 \theta_1, \dots, p_m \theta_m) = p\theta$ and $x\theta \triangleright x\sigma$ for all $x \in \mathrm{Var}(p)$. $\square$

**Lemma 4 (Substitution Lifting).** *If $q \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $\theta \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$, $\sigma \in \mathrm{Sub}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$, and $x\theta \triangleright x\sigma$ for all $x \in \mathrm{Var}(q)$, then $q\theta \triangleright q\sigma$.*

*Proof.* Structural induction on $q$: if $q = x \in \mathcal{V}$, $x\theta \triangleright x\sigma$ by hypothesis; if $q = f(q_1, \dots, q_m)$ ($f \in \mathcal{F}^m$, $m \ge 0$), IH gives $q_j \theta \triangleright q_j \sigma$, so `(R2)` (with $q\theta \to^0_R f(q_1 \theta, \dots, q_m \theta)$) gives $q\theta \triangleright q\sigma$. $\square$

**Lemma 5 (Single-Step Forward Simulation).** *Suppose $u \triangleright v$ and $v \to_{\rho_0, \pi, \mathcal{U}_{\mathrm{opt}}(R)} v'$ via a step $v|_\pi \equiv l_0 \sigma \to_{\rho_0} r_0 \sigma$ such that $z\sigma \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ for every $z \in \mathrm{EVar}(\rho_0)$. Then $u \triangleright v'$.*

*Proof.* By lexicographic induction on $(d, |v|)$, where $d$ is the number of rule applications in the derivation of $u \triangleright v$ and $|v|$ is the symbol count of $v$.

- **Case A ($\pi > \varepsilon$, non-root step):** Write $\pi = j \cdot \pi'$.
  - `(R1)`: $u \to^*_R v \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, so $v = f(v_1, \dots, v_m)$ with $f \in \mathcal{F}^m$, $v_\ell \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, and $v_j \to v'_j$. For each $\ell$, $v_\ell \triangleright v_\ell$ by `(R1)` (size $1 = d$), and $|v_j| < |v|$. By IH, $v_j \triangleright v'_j$. Since $u \to^*_R f(v_1, \dots, v_m)$, `(R2)` gives $u \triangleright v'$.
  - `(R2)`: $u \to^*_R f(u_1, \dots, u_m)$, $v = f(v_1, \dots, v_m)$, each premise $u_\ell \triangleright v_\ell$ has size $< d$, and $v_j \to v'_j$. By IH, $u_j \triangleright v'_j$; `(R2)` gives $u \triangleright v'$.
  - `(R3)`: $v = U_i^\rho(v_0, \vec{v}_y)$, each premise $s_i \theta_i \triangleright v_0$ and $y\theta_i \triangleright v_y$ has size $< d$, and $\pi$ lies inside $v_0$ or some $v_y$. By IH on that premise, `(R3)` gives $u \triangleright v'$.

- **Case B ($\pi = \varepsilon$, root step $v \equiv l_0 \sigma \to_{\rho_0} r_0 \sigma \equiv v'$, where $\rho_0 \in \mathcal{U}_{\mathrm{opt}}(\rho)$ for some $\rho : l \to r \Leftarrow s_1 \twoheadrightarrow t_1; \dots; s_k \twoheadrightarrow t_k \in R$):**
  - **Subcase B1 ($\rho_0$ is the entry rule $l \to r$ [if $k = 0$] or $l \to U_1^\rho(s_1, \overrightarrow{X_1})$ [if $k \ge 1$]):**
    By $\mathcal{U}_{\mathrm{opt}}$-LL, $l \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ is linear. Applying Lemma 3 to $u \triangleright l\sigma$ yields $\theta'_1 \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ with $u \to^*_R l\theta'_1$ and $x\theta'_1 \triangleright x\sigma$ for all $x \in \mathrm{Var}(l)$. *(This works equally when $l \in \mathcal{V}$ and when $\mathrm{root}(v)$ is a $U$-symbol!)*
    - If $k = 0$: let $\theta_1 = \theta'_1|_{\mathrm{Var}(l)} \cup \{z \mapsto z\sigma \mid z \in \mathrm{EVar}(\rho_0)\}$. Since $z\sigma \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ and $\mathrm{EVar}(\rho_0) \cap \mathrm{Var}(l) = \emptyset$, we have $\theta_1 \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$, $l\theta_1 \equiv l\theta'_1$, and $x\theta_1 \triangleright x\sigma$ for all $x \in \mathrm{Var}(r)$ (using `(R1)` for $z \in \mathrm{EVar}(\rho_0)$). By Lemma 4, $r\theta_1 \triangleright r\sigma \equiv v'$. Since $u \to^*_R l\theta_1 \to_R r\theta_1$, Lemma 1 yields $u \triangleright v'$.
    - If $k \ge 1$: by determinism, $\mathrm{Var}(s_1) \cup X_1 \subseteq \mathrm{Var}(l)$. By Lemma 4, $s_1 \theta'_1 \triangleright s_1 \sigma$, and directly $y\theta'_1 \triangleright y\sigma$ for all $y \in X_1$. By `(R3)` (with $i = 1$, $\theta_1 = \theta'_1$), $u \triangleright U_1^\rho(s_1, \overrightarrow{X_1})\sigma \equiv v'$.

  - **Subcase B2 ($\rho_0$ is $U_i^\rho(t_i, \overrightarrow{X_i}) \to u_{i+1}$, where $1 \le i \le k$ and $u_{i+1}$ is $U_{i+1}^\rho(s_{i+1}, \overrightarrow{X_{i+1}})$ if $i < k$, or $r$ if $i = k$):**
    Since $\mathrm{root}(v) = U_i^\rho \notin \mathcal{F}$, $u \triangleright v$ must be derived by `(R3)` with the same rule $\rho$ and index $i$. Thus there exist $\theta_1, \dots, \theta_i \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ with $u \to^*_R l\theta_1$, $s_j \theta_j \to^*_R t_j \theta_{j+1}$ and $x\theta_j = x\theta_{j+1}$ ($x \in X_j$, $1 \le j < i$), $s_i \theta_i \triangleright t_i \sigma$, and $y\theta_i \triangleright y\sigma$ ($y \in X_i$).
    By $\mathcal{U}_{\mathrm{opt}}$-LL, $t_i \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ is linear and $\mathrm{Var}(t_i) \cap X_i = \emptyset$. By Lemma 3 on $s_i \theta_i \triangleright t_i \sigma$, there exists $\theta'_{i+1} \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ with $s_i \theta_i \to^*_R t_i \theta'_{i+1}$ and $x\theta'_{i+1} \triangleright x\sigma$ for all $x \in \mathrm{Var}(t_i)$. Set
    $$\theta_{i+1} \triangleq \theta'_{i+1}|_{\mathrm{Var}(t_i)} \cup \theta_i|_{X_i} \cup \{z \mapsto z\sigma \mid z \in \mathrm{EVar}(\rho_0)\} \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$$
    (disjoint union since $\mathrm{Var}(t_i)$, $X_i$, and $\mathrm{EVar}(\rho_0)$ are pairwise disjoint; $\mathrm{EVar}(\rho_0) = \emptyset$ when $i < k$, and $z\sigma \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ when $i = k$). Then $s_i \theta_i \to^*_R t_i \theta_{i+1}$, $x\theta_i = x\theta_{i+1}$ for all $x \in X_i$, and $x\theta_{i+1} \triangleright x\sigma$ for all $x \in \mathrm{Var}(t_i) \cup X_i \cup \mathrm{EVar}(\rho_0)$ (by `(R1)` for $z \in \mathrm{EVar}(\rho_0)$).
    - If $i < k$: by determinism and the definition of $X_i$, $\mathrm{Var}(s_{i+1}) \subseteq \mathrm{Var}(l, t_1, \dots, t_i)$ and every variable in $\mathrm{Var}(s_{i+1}) \cap \mathrm{Var}(l, t_1, \dots, t_{i-1})$ belongs to $X_i$; thus $\mathrm{Var}(s_{i+1}) \subseteq \mathrm{Var}(t_i) \cup X_i$. Likewise $X_{i+1} \subseteq \mathrm{Var}(t_i) \cup X_i$. By Lemma 4, $s_{i+1} \theta_{i+1} \triangleright s_{i+1} \sigma$, and $y\theta_{i+1} \triangleright y\sigma$ for all $y \in X_{i+1}$. Applying `(R3)` (at index $i+1$, with $\theta_1, \dots, \theta_{i+1}$) gives $u \triangleright U_{i+1}^\rho(s_{i+1}, \overrightarrow{X_{i+1}})\sigma \equiv v'$.
    - If $i = k$: every variable in $\mathrm{Var}(r) \cap \mathrm{Var}(l, t_1, \dots, t_{k-1})$ belongs to $X_k$, so $\mathrm{Var}(r) \subseteq \mathrm{Var}(t_k) \cup X_k \cup \mathrm{EVar}(\rho_0)$. By Lemma 4, $r\theta_{k+1} \triangleright r\sigma \equiv v'$.
      Now define $\tau \in \mathrm{Sub}(\mathcal{F}, \mathcal{V})$ on the pairwise disjoint union $\mathrm{Var}(l) \uplus \mathrm{Var}(t_1) \uplus \cdots \uplus \mathrm{Var}(t_k) \uplus \mathrm{EVar}(\rho_0)$ by $\tau(x) = \theta_1(x)$ for $x \in \mathrm{Var}(l)$, $\tau(x) = \theta_{j+1}(x)$ for $x \in \mathrm{Var}(t_j)$ ($1 \le j \le k$), and $\tau(z) = z\sigma$ for $z \in \mathrm{EVar}(\rho_0)$.
      Then $l\tau \equiv l\theta_1$. For each $1 \le j \le k$ and every $x \in \mathrm{Var}(s_j) \subseteq \mathrm{Var}(l, t_1, \dots, t_{j-1})$, let $a = 1$ if $x \in \mathrm{Var}(l)$ and otherwise $a \in \{2, \dots, j\}$ with $x \in \mathrm{Var}(t_{a-1})$; for every $b \in \{a, \dots, j-1\}$ we have $x \in \mathrm{Var}(l, t_1, \dots, t_{b-1}) \cap \mathrm{Var}(s_j) \subseteq X_b$, so $\theta_b(x) = \theta_{b+1}(x)$ and hence $\tau(x) = \theta_a(x) = \theta_j(x)$. Thus $s_j \tau \equiv s_j \theta_j \to^*_R t_j \theta_{j+1} \equiv t_j \tau$ for all $1 \le j \le k$. By the same chain (taking $b \in \{a, \dots, k\}$), every $x \in \mathrm{Var}(r) \cap \mathrm{Var}(l, t_1, \dots, t_k)$ satisfies $\tau(x) = \theta_{k+1}(x)$, and every $z \in \mathrm{EVar}(\rho_0)$ satisfies $\tau(z) = z\sigma = \theta_{k+1}(z)$; hence $r\tau \equiv r\theta_{k+1}$. Therefore $u \to^*_R l\theta_1 \equiv l\tau \to_R r\tau \equiv r\theta_{k+1} \triangleright v'$, and Lemma 1 yields $u \triangleright v'$. $\square$

*(Notice this even simplifies *RTA 2011* Lemma 4.1 to a single step $l\tau \to_R r\tau$ because $x\theta_j = x\theta_{j+1}$ holds with equality!)*

---

## 4. Main Theorems

**Theorem 1 (Unconditional Soundness for $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRSs; removes `non-LV or non-collapsing` from *RTA 2011* Cor. 4.6 & *LMCS 2012* Thm. 4.3, p. 13).** *Let $R$ be any $\mathcal{U}_{\mathrm{opt}}$-LL 3-eDCTRS over $\mathcal{F}$ (with no `non-LV` or `non-collapsing` assumption). For all $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $s \to^*_{\mathcal{U}_{\mathrm{opt}}(R)} t \implies s \to^*_R t$.*

*Proof.* Since $R$ is a 3-eDCTRS, $\mathrm{EVar}(\rho_0) = \emptyset$ for every $\rho_0 \in \mathcal{U}_{\mathrm{opt}}(R)$, so the hypothesis of Lemma 5 holds vacuously at every step. Starting from $s \triangleright s$ by `(R1)`, iterate Lemma 5 along $s \to^*_{\mathcal{U}_{\mathrm{opt}}(R)} t$ to obtain $s \triangleright t$. Since $t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, Lemma 2 yields $s \to^*_R t$. $\square$

**Theorem 2 (Unconditional Soundness for $\mathcal{U}_{\mathrm{opt}}$-LL 4-eDCTRSs under EV-basic / EV-safe reduction; removes `non-LV or non-collapsing` from *RTA 2011* Thm. 4.5 & *LMCS 2012* Thm. 4.17, p. 18).** *Let $R$ be any $\mathcal{U}_{\mathrm{opt}}$-LL eDCTRS over $\mathcal{F}$. For all $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$, $s \mathrel{\smash{\to}^*_{\mathrm{evb},\,\mathcal{U}_{\mathrm{opt}}(R)}} t \implies s \to^*_R t$.*

*Proof.* Let $s = v_0 \to_{\rho_1, p_1} v_1 \to \cdots \to_{\rho_n, p_n} v_n = t$ be any EV-basic derivation (*RTA 2011* Def. 4.2, p. 275; called EV-safe $\xrightarrow{\mathrm{evs}}$ in *LMCS 2012* Def. 4.14, p. 17) with basic-position sets $B_0, B_1, \dots, B_n$ and $s, t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$. We construct inductively, for $\ell = 0, \dots, n$, a term $v'_\ell \in \mathcal{T}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$ and a substitution $\eta_\ell \in \mathrm{Sub}(\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}, \mathcal{V})$ satisfying:
1. $v_\ell \equiv v'_\ell \eta_\ell$;
2. for every $w \in \mathrm{Dom}(\eta_\ell)$, $\mathrm{root}(w\eta_\ell) \notin \mathcal{F}$ (i.e., $w\eta_\ell$ is $U$-rooted);
3. $B_\ell \subseteq \mathrm{Pos}_{\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}}(v'_\ell)$ (in particular, no position of $B_\ell$ lies at or below any occurrence of a variable in $\mathrm{Dom}(\eta_\ell)$);
4. for $\ell \ge 1$, $v'_{\ell-1} \to_{\rho_\ell, p_\ell} v'_\ell$ via a matching substitution $\sigma''_\ell$ satisfying $z\sigma''_\ell \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ for every $z \in \mathrm{EVar}(\rho_\ell)$.

For $\ell = 0$, take $v'_0 \triangleq s$ and $\eta_0 \triangleq \emptyset$ (conditions (1)–(3) hold trivially since $B_0 \subseteq \mathrm{Pos}_{\mathcal{F}}(s)$). For the step $\ell - 1 \to \ell$, write $\rho_\ell : l_\ell \to r_\ell$ with $p_\ell \in B_{\ell-1}$ and $v_{\ell-1}|_{p_\ell} \equiv l_\ell \sigma_\ell$. By (3), $p_\ell \in \mathrm{Pos}_{\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}}(v'_{\ell-1})$, so no $w \in \mathrm{Dom}(\eta_{\ell-1})$ occurs at or above $p_\ell$. Moreover, every proper non-variable position $q > \varepsilon$ of $l_\ell$ is labeled by a symbol in $\mathcal{F}$ (since $U$-symbols occur only at the root of conditional rules' LHSs); by (1) and (2), no $w \in \mathrm{Dom}(\eta_{\ell-1})$ can occur at $p_\ell q$ in $v'_{\ell-1}$ (otherwise $v_{\ell-1}|_{p_\ell q} \equiv w\eta_{\ell-1}$ would be $U$-rooted). Hence $l_\ell$ matches $v'_{\ell-1}|_{p_\ell}$ via some substitution $\sigma'_\ell$ satisfying $x\sigma_\ell \equiv (x\sigma'_\ell)\eta_{\ell-1}$ for all $x \in \mathrm{Var}(l_\ell)$.

Define $\sigma''_\ell$ and $\eta_\ell$ as follows: keep $x\sigma''_\ell \triangleq x\sigma'_\ell$ for $x \in \mathrm{Var}(l_\ell)$; and for each extra variable $z \in \mathrm{EVar}(\rho_\ell)$, obtain $z\sigma''_\ell \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ from $z\sigma_\ell$ by replacing each maximal $U$-rooted subterm with a distinct fresh variable $w \in \mathcal{V}$ (disjoint from $\mathrm{Dom}(\eta_{\ell-1})$ and all existing variables), extending $\eta_{\ell-1}$ to $\eta_\ell$ by mapping each such fresh $w$ to the replaced $U$-rooted subterm. Put $v'_\ell \triangleq v'_{\ell-1}[r_\ell \sigma''_\ell]_{p_\ell}$. Then:
- (4) holds by construction ($z\sigma''_\ell \in \mathcal{T}(\mathcal{F}, \mathcal{V})$ for all $z \in \mathrm{EVar}(\rho_\ell)$);
- (1) holds since $v'_\ell \eta_\ell \equiv (v'_{\ell-1}\eta_{\ell-1})[r_\ell \sigma''_\ell \eta_\ell]_{p_\ell} \equiv v_{\ell-1}[r_\ell \sigma_\ell]_{p_\ell} \equiv v_\ell$;
- (2) holds by IH and because every newly introduced $w$ maps to a $U$-rooted term;
- (3) holds because by *RTA 2011* Def. 4.2 (and *LMCS 2012* Def. 4.14), $B_\ell$ consists only of preserved positions of $B_{\ell-1}$ (outside $p_\ell$, or inside $x\sigma_\ell$ for $x \in \mathrm{Var}(l_\ell)$) and non-variable positions of $r_\ell$ — adding no positions inside $z\sigma_\ell$ for $z \in \mathrm{EVar}(\rho_\ell)$, so no position of $B_\ell$ reaches any fresh variable $w$ (and the preserved positions lie in $\mathrm{Pos}_{\mathcal{F}_{\mathcal{U}_{\mathrm{opt}}(R)}}(v'_\ell)$ by IH (3)).

*(This avoids the minor `δ ∈ Sub(F, V)` slip in *RTA 2011* Lemma 4.3 / *LMCS 2012* Lemma A.4 when $l_\ell \in \mathcal{V}$.)* At $\ell = n$, if any $w \in \mathrm{Dom}(\eta_n)$ occurred at a position $q$ in $v'_n$, then by (1)–(2) the subterm $v_n|_q \equiv w\eta_n$ would be $U$-rooted, contradicting $v_n = t \in \mathcal{T}(\mathcal{F}, \mathcal{V})$; hence $v'_n \equiv v'_n \eta_n \equiv v_n = t$. Finally, iterate Lemma 5 from $s \triangleright s$ along $v'_0 \to \cdots \to v'_n = t$ to get $s \triangleright t$, and apply Lemma 2 to conclude $s \to^*_R t$. $\square$

**Corollary 3 (Ohlebusch's $\mathcal{U}$).** *For every $\mathcal{U}$-LL 3-eDCTRS $R$ (allowing both LV and collapsing rules), $\mathcal{U}$ is sound w.r.t. unrestricted reduction; and for every $\mathcal{U}$-LL eDCTRS $R$, $\mathcal{U}$ is sound w.r.t. EV-basic / EV-safe reduction.*

*Proof.* By *RTA 2011* Lemma 3.8 (*LMCS 2012* Theorem 3.9(1), p. 11), $\mathcal{U}$-LL $\iff$ $\mathcal{U}_{\mathrm{opt}}$-LL. By *RTA 2011* Theorem 4.19 (*LMCS 2012* Corollary 5.5, p. 22, $\to^*_{\mathcal{U}(R)} \subseteq \to^*_{\mathcal{U}_{\mathrm{opt}}(R)}$ on $\mathcal{T}(\mathcal{F}, \mathcal{V})$, using no `non-LV`/`non-RV` assumption), Theorems 1 and 2 transfer immediately to $\mathcal{U}$. $\square$
