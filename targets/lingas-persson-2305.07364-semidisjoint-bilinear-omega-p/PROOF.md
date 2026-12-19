# Unconditional $\Omega(p)$ Monotone AND-Gate Lower Bound for All Semi-Disjoint Bilinear Boolean Forms (and $\Omega(n^2)$ for Boolean Convolution)

## 1. Main Results and Exact Scope

Let $X = \{x_1, \dots, x_n\}$ and $Y = \{y_1, \dots, y_m\}$ be disjoint finite sets of Boolean variables. Following Lingas–Persson (`arXiv:2305.07364v1`, §2) and Paterson (`arXiv:1708.03523v1`, §2), a finite collection $F = \{f_1, \dots, f_K\}$ of monotone Boolean functions over $X \cup Y$ is a **semi-disjoint bilinear Boolean form** if:
1. Each function $f_k \in F$ is a disjunction $f_k = \bigvee_{(i, j) \in E_k} (x_i \wedge y_j)$ over a subset $E_k \subseteq [n] \times [m]$ of bilinear degree-2 monomials;
2. For each $k \in \{1, \dots, K\}$, $E_k$ is a **matching** in $[n] \times [m]$ (every variable $z \in X \cup Y$ appears in at most one prime implicant of $f_k$);
3. The sets $E_1, \dots, E_K$ are **pairwise disjoint** (distinct functions in $F$ share no prime implicants).

Since every prime implicant of every $f_k$ has degree $2$ and the sets $E_k$ are pairwise disjoint, the set of prime implicants of $F$ is $\mathrm{PI}(F) = \bigsqcup_{k=1}^K \{x_i y_j : (i, j) \in E_k\}$, and its cardinality (the domain size of $F$) is
$$p \;:=\; |\mathrm{PI}(F)| \;=\; \sum_{k=1}^K |E_k|.$$

A **monotone Boolean circuit** computing $F$ is a finite directed acyclic graph whose source nodes (input gates) are labeled by variables in $X \cup Y$ or Boolean constants $\{0, 1\}$, whose internal nodes are fan-in-$2$ AND gates ($\wedge$) or OR gates ($\vee$) (unlimited fan-out), and which contains output gates computing every function $f_k \in F$. Its *size* is the total number of internal gates, denoted $C_m(F)$, and its *AND-complexity* $C_\wedge^+(F)$ is the minimum number of fan-in-$2$ AND gates (even if arbitrary-fan-in OR gates are permitted at zero cost).

**Theorem 1 (Linear AND-Gate Lower Bound for All Semi-Disjoint Bilinear Forms).**
*For every semi-disjoint bilinear Boolean form $F$ with $p = |\mathrm{PI}(F)|$ prime implicants, every monotone Boolean circuit (with fan-in-$2$ AND gates, arbitrary-fan-in OR gates, unlimited fan-out, and constants $0, 1$) computing $F$ uses at least*
$$C_\wedge^+(F) \;\ge\; \frac{31250}{780201}\, p \;\ge\; \frac{p}{25}$$
*AND-gates (with strict inequality $C_\wedge^+(F) > p / 25$ whenever $p \ge 1$). In particular, the total monotone circuit size satisfies*
$$C_m(F) \;\ge\; C_\wedge^+(F) \;\ge\; \frac{31250}{780201}\, p \;=\; \Omega(p).$$

This resolves unconditionally the open problem stated verbatim in Lingas–Persson (`arXiv:2305.07364v1`, §1, May 2023): *"A central challenge here is to show that any monotone Boolean circuit computing a semi-disjoint bilinear Boolean form with $p$ prime implicants has $\Omega(p)$ size."*

**Corollary 1 (Unwrapped Boolean Convolution).**
*For the $n$-dimensional Boolean convolution $\mathrm{Conv}_n = \{f_0, \dots, f_{2n-2}\}$ with $f_k(x, y) = \bigvee_{0 \le i, j < n,\, i+j=k} x_i y_j$ (a semi-disjoint bilinear form with $p = n^2$),*
$$C_m(\mathrm{Conv}_n) \;\ge\; C_\wedge^+(\mathrm{Conv}_n) \;\ge\; \frac{31250}{780201}\, n^2 \;>\; \frac{n^2}{25} \;=\; \Omega(n^2).$$
*Combined with the naive $2n^2 - 2n + 1$ circuit, $C_m(\mathrm{Conv}_n) = \Theta(n^2)$ and $C_\wedge^+(\mathrm{Conv}_n) = \Theta(n^2)$, improving the prior best unconditional bounds of $\Omega(n^{4/3})$ AND-gates (Blum 1981/1985), $\Omega(n^{3/2})$ total gates (Weiss 1983), and $\Omega(n^2 / \log^6 n)$ OR/total gates (Grinchuk–Sergeev 2011, `arXiv:1701.08557v1`).*

**Corollary 2 (Wrapped / Cyclic Boolean Convolution).**
*For the $n$-dimensional wrapped Boolean convolution $\mathrm{CyclicConv}_n = \{f_0, \dots, f_{n-1}\}$ with $f_k(x, y) = \bigvee_{0 \le i < n} x_i y_{(k-i) \bmod n}$ (a semi-disjoint bilinear form with $p = n^2$),*
$$C_m(\mathrm{CyclicConv}_n) \;\ge\; C_\wedge^+(\mathrm{CyclicConv}_n) \;\ge\; \frac{31250}{780201}\, n^2 \;>\; \frac{n^2}{25} \;=\; \Omega(n^2).$$

> **Scope and Caveats:**
> - Theorem 1 holds unconditionally for arbitrary monotone Boolean circuits (over $\{\wedge, \vee, 0, 1\}$, arbitrary depth, arbitrary fan-out, arbitrary fan-in OR gates, fan-in-$2$ AND gates).
> - Theorem 1 settles the asymptotic $\Omega(p)$ / $\Omega(n^2)$ lower bound completely, but does **not** settle the exact leading-constant-$1$ conjectures $C_\wedge^+(F) \ge p$ (Paterson 2017, withdrawn `arXiv:1708.03523v1`) or $C_m(\mathrm{Conv}_n) \ge 2n^2 - 2n + 1$ (Wegener 1987, §6.7, corrected from its printed $2n^2 - 2n - 1$), nor does it apply to non-monotone circuits (where FFT yields $O(n \log^2 n \log \log n)$ size).

---

## 2. The Modular Pollutant Progress Measure $\Psi^*$

Without loss of generality, remove from $F$ any identically-$0$ function ($E_k = \emptyset$), which contributes $0$ to $p$; if $p = 0$, Theorem 1 holds vacuously. Assume therefore $p \ge 1$ and $m_k := |E_k| \ge 1$ for every $k \in \{1, \dots, K\}$. Let $\mathrm{dom}(F) := \bigsqcup_{k=1}^K E_k$.

Identify each assignment $w \in \{0, 1\}^{X \cup Y}$ with the pair of active index sets $(X(w), Y(w))$, where $X(w) := \{i \in [n] : w_{x_i} = 1\}$ and $Y(w) := \{j \in [m] : w_{y_j} = 1\}$. Let $e_{x_i}, e_{y_j} \in \{0, 1\}^{X \cup Y}$ be the weight-$1$ unit vectors with a single $1$ at $x_i$ or $y_j$, respectively. For any $(i, j) \in [n] \times [m]$ and any assignment $w$ with $w_{x_i} = w_{y_j} = 0$, write
$$w^{00} := w, \qquad w^{10} := w \vee e_{x_i}, \qquad w^{01} := w \vee e_{y_j}.$$

### 2.1 Semantic Pollutant and Modular Intersection

For any monotone Boolean function $g : \{0, 1\}^{X \cup Y} \to \{0, 1\}$ and any $(i, j) \in \mathrm{dom}(F)$:
- Notice that $x_i y_j$ is a **prime implicant** of $g$ (written $x_i y_j \in \mathrm{PI}(g)$) if and only if
  $$g(e_{x_i} \vee e_{y_j}) = 1, \qquad g(e_{x_i}) = 0, \qquad g(e_{y_j}) = 0.$$
  *(Indeed, $g(e_{x_i}) = 0$ forces $g(\mathbf{0}) = 0$ by monotonicity, so neither $1$, $x_i$, nor $y_j$ is an implicant of $g$, while $x_i y_j$ is.)*
- For any assignment $w$ with $w_{x_i} = w_{y_j} = 0$, define the **semantic pollutant evaluation** of $g$ at $(i, j, w)$ by
  $$p_{i, j}(g)(w) \;:=\; g(w^{10}) \;\vee\; g(w^{01}) \;\in\; \{0, 1\}.$$
- For any finite set $G$ of monotone Boolean functions over $X \cup Y$, let
  $$G_{i, j} \;:=\; \{\, g \in G \;:\; x_i y_j \in \mathrm{PI}(g) \,\},$$
  and define the **pointwise pollutant conjunction**
  $$\widehat{P}_{i, j}(G)(w) \;:=\; \bigwedge_{g \in G_{i, j}} p_{i, j}(g)(w) \;\in\; \{0, 1\},$$
  with the standard convention that the empty conjunction ($G_{i, j} = \emptyset$) equals $1$.

> **Key Conceptual Innovation (Fixing Paterson's Withdrawn Approach):**
> In `arXiv:1708.03523v1`, Paterson first formed the gate intersection $S_{i,j}(G) = \bigwedge_{g \in G_{i,j}} g$ and then evaluated the pollutant of $S_{i,j}(G)$; this broke supermodularity (Lemma 5) and local-gain (Lemma 6) and collapses to $\le 2n$ on $G_{2n} = \{x_i \bigvee_\ell y_\ell\} \cup \{(\bigvee_k x_k) y_j\}$. Here we **reverse the order**: we strip $(x_i, y_j, f_k)$ into $p_{i,j}(g)(w)$ *before* taking the pointwise conjunction $\widehat{P}_{i,j}(G)(w)$. Pointwise conjunction of $\{0,1\}$-indicators makes local-gain (Lemma 3) and OR-invariance (Lemma 2) immediate tautologies; the remaining challenge—controlling Case `QQ` ($x_i y_j \in \mathrm{PI}(g') \cap \mathrm{PI}(g'')$) across all outputs simultaneously—is solved by the Beta-mixture distribution $D_{i,j}$ below together with maximal chains (Lemma 4) and König's theorem (Lemma 5).

### 2.2 The Beta-Mixture Distribution $D_{i, j}$

Fix the rational parameter $c := \frac{4}{5}$.
For each $(i, j) \in \mathrm{dom}(F)$, let $k \in \{1, \dots, K\}$ be the unique output index with $(i, j) \in E_k$. Let $M_k^- := E_k \setminus \{(i, j)\}$ be the set of the other $m_k - 1$ mate pairs of $f_k$, and let
$$U_k \;:=\; (X \cup Y) \setminus \bigcup_{(r, s) \in E_k} \{x_r, y_s\}$$
be the set of variables that do not appear in $f_k$.

Define a probability distribution $D_{i, j}$ on $\{0, 1\}^{X \cup Y}$ by the following sampling procedure:
1. Set $w_{x_i} := 0$ and $w_{y_j} := 0$.
2. Set $w_z := 1$ deterministically for every unpaired variable $z \in U_k$.
3. Draw a real threshold $\theta \sim \mathrm{Unif}[c, 1]$ (with $c = 4/5$). Conditioned on $\theta$, independently for each mate pair $(r, s) \in M_k^-$, sample
   $$(w_{x_r}, w_{y_s}) \;=\; \begin{cases} (0, 0) & \text{with probability } 1 - \theta, \\ (1, 0) & \text{with probability } \theta / 2, \\ (0, 1) & \text{with probability } \theta / 2. \end{cases}$$

*(When $m_k = 1$, $M_k^- = \emptyset$, so $D_{i, j}$ is a point mass on the unique assignment with $w_{x_i} = w_{y_j} = 0$ and $w_z = 1$ for all $z \in U_k$.)*

Because every $(r, s) \in E_k$ is a distinct pair of variables (condition 2 of semi-disjointness) and $D_{i, j}$ never assigns $(w_{x_r}, w_{y_s}) = (1, 1)$ for any $(r, s) \in M_k^-$, every $w \in \mathrm{supp}(D_{i, j})$ satisfies
$$w_{x_i} = w_{y_j} = 0 \qquad \text{and} \qquad f_k(w^{00}) = f_k(w^{10}) = f_k(w^{01}) = 0.$$
Indeed, $f_k = \bigvee_{(r, s) \in E_k} x_r y_s$ depends only on variables in $E_k$, and changing only $x_i$ or only $y_j$ from $0$ to $1$ leaves $x_i y_j = 0$ and leaves every other mate pair $(r, s) \in M_k^-$ untouched.

Finally, define the **modular pollutant progress measure** for any set $G$ of monotone Boolean functions:
$$\Psi^*_{i, j}(G) \;:=\; \Pr_{w \sim D_{i, j}}\bigl[\,\widehat{P}_{i, j}(G)(w) = 0\,\bigr], \qquad \Psi^*(G) \;:=\; \sum_{(i, j) \in \mathrm{dom}(F)} \Psi^*_{i, j}(G).$$

---

## 3. Endpoint Values and OR-Gate Invariance

Let $\mathcal{C}$ be any monotone Boolean circuit computing $F$, with internal gates ordered topologically as $g_1, g_2, \dots, g_T$. Let $G_0 := X \cup Y \cup \{0, 1\}$ (viewing each input variable and constant as a monotone Boolean function on $\{0, 1\}^{X \cup Y}$), and inductively set $G_t := G_{t-1} \cup \{g_t\}$ for $t = 1, \dots, T$. Since $\mathcal{C}$ computes $F$, we have $F \subseteq G_T$.

**Lemma 1 (Initial and Final Values).**
*$\Psi^*(G_0) = 0$ and $\Psi^*(G_T) = p$.*

*Proof.*
- For every $g \in G_0$: if $g \equiv 0$, then $g(e_{x_i} \vee e_{y_j}) = 0$; if $g \equiv 1$, then $g(e_{x_i}) = 1$; if $g = x_r$, then either $r = i$ (so $g(e_{x_i}) = 1$) or $r \neq i$ (so $g(e_{x_i} \vee e_{y_j}) = 0$); symmetrically if $g = y_s$. Thus $(G_0)_{i, j} = \emptyset$ for every $(i, j) \in \mathrm{dom}(F)$, so $\widehat{P}_{i, j}(G_0) \equiv 1$ and $\Psi^*_{i, j}(G_0) = 0$. Summing over $\mathrm{dom}(F)$ yields $\Psi^*(G_0) = 0$.
- For every $(i, j) \in \mathrm{dom}(F)$, let $k$ be the unique index with $(i, j) \in E_k$. Since $f_k \in F \subseteq G_T$ and $f_k = \bigvee_{(r, s) \in E_k} x_r y_s$, we have $f_k(e_{x_i} \vee e_{y_j}) = 1$ and $f_k(e_{x_i}) = f_k(e_{y_j}) = 0$, so $f_k \in (G_T)_{i, j}$. For every $w \in \mathrm{supp}(D_{i, j})$, $p_{i, j}(f_k)(w) = f_k(w^{10}) \vee f_k(w^{01}) = 0 \vee 0 = 0$. Therefore $\widehat{P}_{i, j}(G_T)(w) = 0$ identically on $\mathrm{supp}(D_{i, j})$, giving $\Psi^*_{i, j}(G_T) = 1$ for every $(i, j) \in \mathrm{dom}(F)$. Summing over all $|\mathrm{dom}(F)| = p$ pairs yields $\Psi^*(G_T) = p$. $\square$

**Lemma 2 (Exact OR-Gate Invariance).**
*If $g^\dagger = \bigvee_{\ell=1}^s g^{(\ell)}$ for any $s \ge 1$ and any $g^{(1)}, \dots, g^{(s)} \in G$, then $\Psi^*(G \cup \{g^\dagger\}) = \Psi^*(G)$.*

*Proof.*
Fix any $(i, j) \in \mathrm{dom}(F)$. If $x_i y_j \notin \mathrm{PI}(g^\dagger)$, then $(G \cup \{g^\dagger\})_{i, j} = G_{i, j}$, so $\Psi^*_{i, j}$ is unchanged.
Suppose $x_i y_j \in \mathrm{PI}(g^\dagger)$. Then $g^\dagger(e_{x_i} \vee e_{y_j}) = \bigvee_{\ell=1}^s g^{(\ell)}(e_{x_i} \vee e_{y_j}) = 1$, so there exists $\ell^* \in \{1, \dots, s\}$ with $g^{(\ell^*)}(e_{x_i} \vee e_{y_j}) = 1$. Since $g^{(\ell^*)} \le g^\dagger$ pointwise and $g^\dagger(e_{x_i}) = g^\dagger(e_{y_j}) = 0$, we also have $g^{(\ell^*)}(e_{x_i}) = g^{(\ell^*)}(e_{y_j}) = 0$. Hence $x_i y_j \in \mathrm{PI}(g^{(\ell^*)})$, so $g^{(\ell^*)} \in G_{i, j}$. Moreover, for every $w \in \mathrm{supp}(D_{i, j})$, $g^{(\ell^*)}(w^{10}) \le g^\dagger(w^{10})$ and $g^{(\ell^*)}(w^{01}) \le g^\dagger(w^{01})$, whence $p_{i, j}(g^{(\ell^*)})(w) \le p_{i, j}(g^\dagger)(w)$. Since $p_{i, j}(g^{(\ell^*)})(w)$ is already a factor in $\widehat{P}_{i, j}(G)(w)$, we obtain
$$\widehat{P}_{i, j}(G \cup \{g^\dagger\})(w) \;=\; \widehat{P}_{i, j}(G)(w) \wedge p_{i, j}(g^\dagger)(w) \;=\; \widehat{P}_{i, j}(G)(w)$$
for every $w \in \mathrm{supp}(D_{i, j})$. Thus $\Psi^*_{i, j}(G \cup \{g^\dagger\}) = \Psi^*_{i, j}(G)$. Summing over $(i, j) \in \mathrm{dom}(F)$ completes the proof. $\square$

---

## 4. Local-Gain Reduction and Universal AND-Gate Characterization

Consider now any fan-in-$2$ AND gate $g^\dagger = g' \wedge g''$ with $g', g'' \in G$. Define the **active bilinear graph** of $g^\dagger$ and the **disjunction** of its inputs by
$$E \;:=\; \bigl\{\,(i, j) \in \mathrm{dom}(F) \;:\; x_i y_j \in \mathrm{PI}(g^\dagger)\,\bigr\} \;\subseteq\; [n] \times [m], \qquad h \;:=\; g' \vee g''.$$
For every $(i, j) \in \mathrm{dom}(F)$, define the step gain
$$\Delta_{i, j} \;:=\; \Psi^*_{i, j}(G \cup \{g^\dagger\}) - \Psi^*_{i, j}(G) \;=\; \Pr_{w \sim D_{i, j}}\bigl[\,\widehat{P}_{i, j}(G)(w) = 1 \;\land\; \widehat{P}_{i, j}(G \cup \{g^\dagger\})(w) = 0\,\bigr] \;\ge\; 0,$$
and the total step gain $\Delta \Psi^* := \Psi^*(G \cup \{g^\dagger\}) - \Psi^*(G) = \sum_{(i, j) \in \mathrm{dom}(F)} \Delta_{i, j}$.

**Lemma 3 (Universal Event Characterization and $E$-Avoidance).**
*For every $(i, j) \in \mathrm{dom}(F)$ and every $w \in \mathrm{supp}(D_{i, j})$, if $\widehat{P}_{i, j}(G)(w) = 1$ and $\widehat{P}_{i, j}(G \cup \{g^\dagger\})(w) = 0$, then:*
1. $(i, j) \in E$ *(hence $\Delta_{i, j} = 0$ for all $(i, j) \notin E$)*;
2. *The four bit values $(u_1, v_1, u_2, v_2) := (g'(w^{10}), g'(w^{01}), g''(w^{10}), g''(w^{01}))$ belong to $\{(1, 0, 0, 1),\, (0, 1, 1, 0)\}$;*
3. ***(Boundary jump of $h$)*** *$h(w^{00}) = 0$ and $h(w^{10}) = h(w^{01}) = 1$;*
4. ***($E$-avoidance)*** *The graph $E$ contains no edge in $(X(w) \times Y(w)) \cup (\{i\} \times Y(w)) \cup (X(w) \times \{j\})$.*

*Proof.*
Assume $\widehat{P}_{i, j}(G)(w) = 1$ and $\widehat{P}_{i, j}(G \cup \{g^\dagger\})(w) = 0$.
1. Since $(G \cup \{g^\dagger\})_{i, j}$ can differ from $G_{i, j}$ only by including $g^\dagger$, we must have $g^\dagger \in (G \cup \{g^\dagger\})_{i, j}$—that is, $(i, j) \in E$—and $p_{i, j}(g^\dagger)(w) = 0$.
2. Because $g^\dagger = g' \wedge g''$, we have
   $$0 \;=\; p_{i, j}(g^\dagger)(w) \;=\; g^\dagger(w^{10}) \vee g^\dagger(w^{01}) \;=\; (u_1 \wedge u_2) \vee (v_1 \wedge v_2),$$
   so $u_1 u_2 = 0$ and $v_1 v_2 = 0$.
   Suppose for contradiction that $(u_1, v_1) = (0, 0)$. Since $e_{x_i} \le w^{10}$, $e_{y_j} \le w^{01}$, and $g'$ is monotone, $g'(e_{x_i}) \le u_1 = 0$ and $g'(e_{y_j}) \le v_1 = 0$. On the other hand, $(i, j) \in E$ gives $(g' \wedge g'')(e_{x_i} \vee e_{y_j}) = 1$, hence $g'(e_{x_i} \vee e_{y_j}) = 1$. Therefore $x_i y_j \in \mathrm{PI}(g')$, so $g' \in G_{i, j}$ (as $g' \in G$), which implies
   $$\widehat{P}_{i, j}(G)(w) \;\le\; p_{i, j}(g')(w) \;=\; u_1 \vee v_1 \;=\; 0,$$
   contradicting $\widehat{P}_{i, j}(G)(w) = 1$. Thus $(u_1, v_1) \neq (0, 0)$. By exact symmetry between $g'$ and $g''$, $(u_2, v_2) \neq (0, 0)$.
   Combining $u_1 u_2 = 0$, $v_1 v_2 = 0$, $(u_1, v_1) \neq (0, 0)$, and $(u_2, v_2) \neq (0, 0)$ leaves exactly two possibilities in $\{0, 1\}^4$:
   - if $u_1 = 1$, then $u_2 = 0$, so $v_2 = 1$, so $v_1 = 0$, giving $(1, 0, 0, 1)$;
   - if $u_1 = 0$, then $v_1 = 1$, so $v_2 = 0$, so $u_2 = 1$, giving $(0, 1, 1, 0)$.
3. Since $w^{00} \le w^{10}$ and $w^{00} \le w^{01}$, monotonicity of $g'$ and $g''$ together with item 2 gives $g'(w^{00}) \le \min(u_1, v_1) = 0$ and $g''(w^{00}) \le \min(u_2, v_2) = 0$, so $h(w^{00}) = g'(w^{00}) \vee g''(w^{00}) = 0$. Meanwhile $h(w^{10}) = u_1 \vee u_2 = 1$ and $h(w^{01}) = v_1 \vee v_2 = 1$.
4. Every edge $(r, s) \in E$ satisfies $g^\dagger(e_{x_r} \vee e_{y_s}) = 1$, hence $g'(z) = g''(z) = 1$ for every assignment $z$ with $z_{x_r} = z_{y_s} = 1$.
   - If $(r, s) \in E \cap (X(w) \times Y(w))$, then $w^{00}$ has $x_r = y_s = 1$, forcing $h(w^{00}) = 1$, contradicting item 3.
   - If $(i, s) \in E$ with $s \in Y(w)$, then $w^{10}$ has $x_i = y_s = 1$, forcing $u_1 = g'(w^{10}) = 1$ and $u_2 = g''(w^{10}) = 1$, contradicting $u_1 u_2 = 0$.
   - If $(r, j) \in E$ with $r \in X(w)$, then $w^{01}$ has $x_r = y_j = 1$, forcing $v_1 = g'(w^{01}) = 1$ and $v_2 = g''(w^{01}) = 1$, contradicting $v_1 v_2 = 0$. $\square$

---

## 5. Single-Output Maximal-Chain Bound

**Lemma 4 (Single-Output Bound).**
*For every output $k \in \{1, \dots, K\}$,*
$$\sum_{(i, j) \in E_k} \Delta_{i, j} \;\le\; \frac{1}{1 - c} \;=\; 5.$$

*Proof.*
Fix $k \in \{1, \dots, K\}$ with $m_k = |E_k| \ge 1$. Under $D_{i, j}$ for every $(i, j) \in E_k$, all unpaired variables $z \in U_k$ are fixed identically to $1$. Restrict $h = g' \vee g''$ by setting $z = 1$ for all $z \in U_k$, obtaining a monotone Boolean function $h_k$ on the $2 m_k$ variables of $E_k$.

Identify the partial-order space of assignments on $E_k$ avoiding $(1, 1)$ on every mate pair with the poset $\mathcal{P}_k := \{0, 1, 2\}^{E_k}$, equipped with the product partial order generated coordinatewise by $0 < 1$ and $0 < 2$ (with $1$ and $2$ incomparable), where coordinate $e = (r, s) \in E_k$ encodes $(x_r, y_s)$ via $0 \leftrightarrow (0, 0)$, $1 \leftrightarrow (1, 0)$, $2 \leftrightarrow (0, 1)$. Because $h_k$ is a monotone Boolean function on $E_k$, its restriction to $\mathcal{P}_k$ is order-preserving: $W \le W'$ in $\mathcal{P}_k \implies h_k(W) \le h_k(W')$.

Consider a uniformly random **maximal chain** $\Gamma = (W_0 < W_1 < \dots < W_{m_k})$ in $\mathcal{P}_k$. Each maximal chain starts at $W_0 = (0, \dots, 0)$ and at step $t + 1$ ($t = 0, \dots, m_k - 1$) flips a previously-$0$ coordinate $e_{t+1} \in E_k$ to a sign $b_{t+1} \in \{1, 2\}$; hence there are exactly $m_k! \cdot 2^{m_k}$ maximal chains in $\mathcal{P}_k$.

Fix any $e = (i, j) \in E_k$ and any $w \in \mathrm{supp}(D_{i, j})$. Denote by $w_{\mathrm{mate}} \in \{0, 1, 2\}^{E_k \setminus \{e\}}$ the coordinates of $w$ on $M_k^- = E_k \setminus \{e\}$, and let $t \in \{0, 1, \dots, m_k - 1\}$ be the number of nonzero coordinates of $w_{\mathrm{mate}}$. Let $\mathcal{T}_{e, w}$ be the event that the random maximal chain $\Gamma$ satisfies
$$W_t = w^{00}|_{E_k} \qquad \text{and} \qquad W_{t+1} \in \bigl\{\,w^{10}|_{E_k},\; w^{01}|_{E_k}\,\bigr\}.$$
How many maximal chains lie in $\mathcal{T}_{e, w}$?
- The first $t$ steps must activate the $t$ nonzero coordinates of $w_{\mathrm{mate}}$ with their prescribed signs: $t!$ choices.
- Step $t + 1$ must activate coordinate $e$ to either $1$ or $2$: $2$ choices.
- The remaining $m_k - 1 - t$ coordinates may be activated in any order and with any signs in $\{1, 2\}$: $(m_k - 1 - t)! \cdot 2^{m_k - 1 - t}$ choices.

Dividing by $m_k! \cdot 2^{m_k}$ yields
$$\Pr_\Gamma[\mathcal{T}_{e, w}] \;=\; \frac{t!\, \cdot 2 \cdot (m_k - 1 - t)!\, 2^{m_k - 1 - t}}{m_k!\, 2^{m_k}} \;=\; \frac{t!\, (m_k - 1 - t)!}{m_k!\, 2^t}.$$
Recall the standard Beta-function identity (verified immediately by induction on $b$ via integration by parts): for all integers $a, b \ge 0$,
$$\int_0^1 \theta^a (1 - \theta)^b \, d\theta \;=\; \frac{a!\, b!}{(a + b + 1)!}.$$
Setting $a = t$ and $b = m_k - 1 - t$ (so $a + b + 1 = m_k$), and noting that the integrand is nonnegative on $[0, c]$, the probability mass of $w$ under $D_{i, j}$ satisfies
$$\Pr_{D_{i, j}}[w] \;=\; \frac{1}{1 - c} \int_c^1 \left(\frac{\theta}{2}\right)^t (1 - \theta)^{m_k - 1 - t} \, d\theta \;\le\; \frac{1}{1 - c} \cdot \frac{1}{2^t} \int_0^1 \theta^t (1 - \theta)^{m_k - 1 - t} \, d\theta \;=\; \frac{1}{1 - c} \Pr_\Gamma[\mathcal{T}_{e, w}].$$

Now let $\mathcal{B}_k$ be the set of all pairs $(e, w)$ with $e = (i, j) \in E_k$, $w \in \mathrm{supp}(D_{i, j})$, such that $h_k(w^{00}|_{E_k}) = 0$ and $h_k(w^{10}|_{E_k}) = h_k(w^{01}|_{E_k}) = 1$. We claim that the events $\{\mathcal{T}_{e, w} : (e, w) \in \mathcal{B}_k\}$ are **pairwise disjoint**:
- If a maximal chain $\Gamma = (W_0 < \dots < W_{m_k})$ belongs to $\mathcal{T}_{e, w}$ for some $(e, w) \in \mathcal{B}_k$, then at index $t = |\{e' \neq e : (w_{\mathrm{mate}})_{e'} \neq 0\}|$ we have $h_k(W_t) = 0$ and $h_k(W_{t+1}) = 1$.
- Because $h_k$ is monotone along $\Gamma$ ($h_k(W_0) \le h_k(W_1) \le \dots \le h_k(W_{m_k})$), there is at most one index $t \in \{0, \dots, m_k - 1\}$ with $h_k(W_t) = 0$ and $h_k(W_{t+1}) = 1$.
- This unique index $t$ determines $W_t$ and $W_{t+1}$, which in turn uniquely determine both $e$ (the single coordinate where $W_t$ and $W_{t+1}$ differ) and $w$ (since $w|_{U_k} \equiv \mathbf{1}$ and $w|_{E_k} = W_t$).

By Lemma 3(3), every $(i, j, w)$ contributing to $\Delta_{i, j}$ lies in $\mathcal{B}_k$. Therefore
$$\sum_{(i, j) \in E_k} \Delta_{i, j} \;\le\; \sum_{(e, w) \in \mathcal{B}_k} \Pr_{D_e}[w] \;\le\; \frac{1}{1 - c} \sum_{(e, w) \in \mathcal{B}_k} \Pr_\Gamma[\mathcal{T}_{e, w}] \;\le\; \frac{1}{1 - c} \;=\; 5. \qquad \square$$

---

## 6. Cross-Output Bound via König's Theorem and Block-Matching Independence

If $E = \emptyset$, then $\Delta \Psi^* = 0$ by Lemma 3(1). Assume now $E \neq \emptyset$. Let $M \subseteq E$ be a **maximum matching** in the bipartite graph $E \subseteq [n] \times [m]$, and let $\nu := |M| \ge 1$.
By **König's theorem**, $E$ admits a **vertex cover** $U_X \cup U_Y$ ($U_X \subseteq [n]$, $U_Y \subseteq [m]$, every edge $(i, j) \in E$ has $i \in U_X$ or $j \in U_Y$) of total size
$$|U_X| + |U_Y| \;=\; \nu.$$
Choose an output index $k^* \in \{1, \dots, K\}$ maximizing $|M \cap E_k|$.

**Lemma 5 (Cross-Output Bound).**
*With $c = 4/5$,*
$$\sum_{(i, j) \in E \setminus E_{k^*}} \Delta_{i, j} \;\le\; \nu \cdot \max_{d \ge 1} \left[\, d \left(\frac{3}{5}\right)^{d - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d) / 3} \,\right].$$

*Proof.*
First observe that for every $k \neq k^*$, the pairwise disjointness of $E_k$ and $E_{k^*}$ gives $|M \cap E_k| + |M \cap E_{k^*}| \le |M| = \nu$. By maximality of $|M \cap E_{k^*}|$, we have $2 |M \cap E_k| \le \nu$, so $|M \cap E_k| \le \lfloor \nu / 2 \rfloor$, and hence
$$|M \setminus E_k| \;=\; \nu - |M \cap E_k| \;\ge\; \frac{\nu}{2} \qquad (\forall k \neq k^*).$$

For each $i \in [n]$, write $N_E(i) := \{j \in [m] : (i, j) \in E\}$ and $d_i := |N_E(i)|$; symmetrically, for each $j \in [m]$, write $N_E(j) := \{i \in [n] : (i, j) \in E\}$ and $d'_j := |N_E(j)|$. Since $U_X \cup U_Y$ covers every edge of $E$ and $\Delta_{i, j} \ge 0$,
$$\sum_{(i, j) \in E \setminus E_{k^*}} \Delta_{i, j} \;\le\; \sum_{i \in U_X} \sum_{\substack{j \in N_E(i) \\ (i, j) \notin E_{k^*}}} \Delta_{i, j} \;+\; \sum_{j \in U_Y} \sum_{\substack{i \in N_E(j) \\ (i, j) \notin E_{k^*}}} \Delta_{i, j}.$$

Fix any $i \in U_X$ with $d_i \ge 1$ (vertices with $d_i = 0$ contribute $0$) and any $j \in N_E(i)$ with $(i, j) \notin E_{k^*}$. Let $k \neq k^*$ be the unique output index such that $(i, j) \in E_k$, and let $M_{\mathrm{out}} := M \setminus E_k$ (so $|M_{\mathrm{out}}| \ge \nu / 2$).

Partition the variable set $X \cup Y$ into **blocks** of $D_{i, j}$:
- the $m_k$ two-variable blocks $\{x_r, y_s\}$ for $(r, s) \in E_k$, and
- the $|U_k|$ one-variable blocks $\{z\}$ for $z \in U_k$.

Notice three properties of this partition:
1. Conditioned on any fixed threshold $\theta \in [c, 1]$, the assignments across distinct blocks are **mutually independent**.
2. Every variable $v \in (X \cup Y) \setminus \{x_i, y_j\}$ satisfies $\Pr_{w \sim D_{i,j}}[w_v = 1 \mid \theta] \in \{\theta/2, 1\} \subseteq [c/2, 1]$, hence $\Pr[w_v = 1 \mid \theta] \ge \frac{c}{2} = \frac{2}{5}$ and $\Pr[w_v = 0 \mid \theta] \le 1 - \frac{c}{2} = \frac{3}{5}$.
3. Every block contains **at most one** variable from $X$ and **at most one** variable from $Y$.

Let $B := N_E(i) \setminus \{j\}$, so $|B| = d_i - 1$, and let $\mathcal{F}$ be the set of blocks containing $\{x_i, y_j\} \cup \{y_s : s \in B\}$. By property 3, the $y$-variables $\{y_j\} \cup \{y_s : s \in B\}$ lie in $d_i$ distinct blocks, and $x_i$ shares a block with $y_j$; therefore $|\mathcal{F}| = d_i$, and the blocks $\{\mathrm{block}(y_s) : s \in B\}$ are $d_i - 1$ pairwise distinct blocks distinct from $\mathrm{block}(x_i, y_j)$.

Now form $M' \subseteq M_{\mathrm{out}}$ by deleting every edge $(r, s) \in M_{\mathrm{out}}$ such that $\mathrm{block}(x_r) \in \mathcal{F}$ or $\mathrm{block}(y_s) \in \mathcal{F}$. Because $M_{\mathrm{out}}$ is a matching and each block in $\mathcal{F}$ contains at most one $x$-variable and at most one $y$-variable, each block in $\mathcal{F}$ is incident to at most $2$ edges of $M_{\mathrm{out}}$. Therefore
$$|M'| \;\ge\; |M_{\mathrm{out}}| - 2 |\mathcal{F}| \;\ge\; \frac{\nu}{2} - 2 d_i.$$

Construct an auxiliary multigraph $H$ whose vertex set is the collection of all blocks outside $\mathcal{F}$ and whose edges are the pairs $\{\mathrm{block}(x_r), \mathrm{block}(y_s)\}$ for $(r, s) \in M'$.
- *$H$ has no self-loops:* $\mathrm{block}(x_r) = \mathrm{block}(y_s)$ holds if and only if $(r, s) \in E_k$, which is impossible since $M' \subseteq M_{\mathrm{out}} = M \setminus E_k$.
- *$H$ has maximum degree $\Delta(H) \le 2$:* $M'$ is a matching in $[n] \times [m]$, and each block contains at most one $x$-variable and at most one $y$-variable.

Every connected component of a loopless multigraph of maximum degree $\le 2$ is either an isolated vertex ($0$ edges), a path of $\ell \ge 1$ edges (which contains a matching of size $\lceil \ell / 2 \rceil \ge \ell / 3$), or a cycle of $\ell \ge 2$ edges (including a $2$-cycle of parallel edges; every cycle of length $\ell \ge 2$ contains a matching of size $\lfloor \ell / 2 \rfloor \ge \ell / 3$, with equality at $\ell = 3$). Summing over all components yields a matching $M'' \subseteq M'$ in $H$ of size
$$|M''| \;\ge\; \frac{|M'|}{3} \;\ge\; \frac{\nu / 2 - 2 d_i}{3}.$$
*(Note that if $|M'| \le 0$, then $M'' = \emptyset$ has $|M''| = 0 \ge \frac{\nu / 2 - 2 d_i}{3}$ automatically.)*

By construction, the $2 |M''|$ blocks $\{\mathrm{block}(x_r), \mathrm{block}(y_s) : (r, s) \in M''\}$ are pairwise distinct and disjoint from $\mathcal{F}$, and the $d_i - 1$ blocks $\{\mathrm{block}(y_s) : s \in B\}$ are pairwise distinct and belong to $\mathcal{F} \setminus \{\mathrm{block}(x_i, y_j)\}$.

By Lemma 3(4), whenever $(i, j)$ gains at $w \in \mathrm{supp}(D_{i, j})$, we have $Y(w) \cap B = \emptyset$ (since $\{i\} \times B \subseteq E$) AND $(r, s) \notin X(w) \times Y(w)$ for every $(r, s) \in M''$ (since $M'' \subseteq E$). Conditioned on any fixed $\theta \in [c, 1]$, these events depend on pairwise disjoint collections of blocks, so by mutual independence (property 1) and the marginal bounds (property 2):
$$\Pr_{w \sim D_{i,j}}\bigl[\,Y(w) \cap B = \emptyset \;\land\; (X(w) \times Y(w)) \cap M'' = \emptyset \;\big|\; \theta\,\bigr] \;=\; \prod_{s \in B} \Pr[w_{y_s} = 0 \mid \theta] \cdot \prod_{(r, s) \in M''} \bigl(1 - \Pr[w_{x_r} = 1 \mid \theta]\Pr[w_{y_s} = 1 \mid \theta]\bigr)$$
$$\le\; \left(1 - \frac{c}{2}\right)^{d_i - 1} \left(1 - \frac{c^2}{4}\right)^{|M''|} \;=\; \left(\frac{3}{5}\right)^{d_i - 1} \left(\frac{21}{25}\right)^{|M''|}.$$
Since $0 < \frac{21}{25} < 1$ and $|M''| \ge \frac{\nu / 2 - 2 d_i}{3}$, we have $\left(\frac{21}{25}\right)^{|M''|} \le \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d_i) / 3}$. Integrating over $\theta \sim \mathrm{Unif}[c, 1]$ gives
$$\Delta_{i, j} \;\le\; \left(\frac{3}{5}\right)^{d_i - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d_i) / 3}.$$
Summing over the at most $d_i$ neighbors $j \in N_E(i)$ with $(i, j) \notin E_{k^*}$ yields
$$\sum_{\substack{j \in N_E(i) \\ (i, j) \notin E_{k^*}}} \Delta_{i, j} \;\le\; d_i \left(\frac{3}{5}\right)^{d_i - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d_i) / 3} \;\le\; \max_{d \ge 1} \left[\, d \left(\frac{3}{5}\right)^{d - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d) / 3} \,\right].$$
By exact symmetry between $X$ and $Y$ (replacing $B = N_E(i) \setminus \{j\}$ by $A = N_E(j) \setminus \{i\}$ and using $A \times \{j\} \subseteq E$), the identical upper bound holds for every $j \in U_Y$. Summing over all $|U_X| + |U_Y| = \nu$ vertices in $U_X \cup U_Y$ proves Lemma 5. $\square$

---

## 7. Purely Elementary Constant Bound and Proof of Theorem 1

**Lemma 6 (Explicit Rational Bound).**
*For all integers $\nu \ge 1$ and $d \ge 1$,*
$$5 \;+\; \nu \cdot d \left(\frac{3}{5}\right)^{d - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d) / 3} \;\le\; \frac{780201}{31250} \;<\; 25.$$

*Proof.*
Factor the product cleanly into a function of $d$ alone and a function of $\nu$ alone:
$$\nu \cdot d \left(\frac{3}{5}\right)^{d - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d) / 3} \;=\; \frac{5}{3} \cdot \left[\, d \left(\frac{3}{5}\left(\frac{25}{21}\right)^{2/3}\right)^d \,\right] \cdot \left[\, \nu \left(\frac{21}{25}\right)^{\nu / 6} \,\right].$$
We bound the two bracketed factors separately using exact elementary inequalities:

1. **Bound on the $d$-factor:** Cube both sides of $\frac{3}{5}\left(\frac{25}{21}\right)^{2/3} < \frac{17}{25}$:
   $$\left(\frac{3}{5}\right)^3 \left(\frac{25}{21}\right)^2 \;=\; \frac{27}{125} \cdot \frac{625}{441} \;=\; \frac{15}{49} \;<\; \frac{4913}{15625} \;=\; \left(\frac{17}{25}\right)^3,$$
   since $15 \times 15625 = 234375 < 240737 = 49 \times 4913$.
   Hence for every integer $d \ge 1$, $d \left(\frac{3}{5}\left(\frac{25}{21}\right)^{2/3}\right)^d < d \left(\frac{17}{25}\right)^d$.
   For $d \ge 3$, the consecutive ratio satisfies $\frac{d + 1}{d} \cdot \frac{17}{25} \le \frac{4}{3} \cdot \frac{17}{25} = \frac{68}{75} < 1$, so $d (17/25)^d$ is strictly decreasing for $d \ge 3$. Comparing $d = 1$ ($\frac{17}{25} = \frac{10625}{15625}$), $d = 2$ ($\frac{578}{625} = \frac{14450}{15625}$), and $d = 3$ ($\frac{14739}{15625}$), we conclude that for every integer $d \ge 1$,
   $$d \left(\frac{3}{5}\left(\frac{25}{21}\right)^{2/3}\right)^d \;\le\; \frac{14739}{15625}.$$

2. **Bound on the $\nu$-factor:** For every $x > 0$, $\ln(1 + x) \ge \frac{2 x}{2 + x}$ (indeed, $g(x) := \ln(1 + x) - \frac{2 x}{2 + x}$ satisfies $g(0) = 0$ and $g'(x) = \frac{1}{1 + x} - \frac{4}{(2 + x)^2} = \frac{x^2}{(1 + x)(2 + x)^2} > 0$). Setting $x = \frac{4}{21}$ gives
   $$\ln\!\left(\frac{25}{21}\right) \;=\; \ln\!\left(1 + \frac{4}{21}\right) \;\ge\; \frac{8/21}{46/21} \;=\; \frac{4}{23}.$$
   Since $u e^{-u} \le e^{-1}$ for every $u > 0$ (as $e^{u - 1} \ge 1 + (u - 1) = u$), applying this at $u = \frac{2 \nu}{69}$ gives
   $$\nu \left(\frac{21}{25}\right)^{\nu / 6} \;=\; \nu \exp\!\left(-\frac{\nu}{6}\ln\frac{25}{21}\right) \;\le\; \nu \exp\!\left(-\frac{2 \nu}{69}\right) \;\le\; \frac{69}{2 e}.$$
   From the Taylor series $e = \sum_{r=0}^\infty \frac{1}{r!} > \sum_{r=0}^6 \frac{1}{r!} = \frac{1957}{720} > \frac{1359}{500}$ (since $1957 \times 500 = 978500 > 978480 = 1359 \times 720$), we obtain
   $$\nu \left(\frac{21}{25}\right)^{\nu / 6} \;<\; \frac{69}{2 \cdot (1359 / 500)} \;=\; \frac{5750}{453} \;<\; \frac{127}{10},$$
   since $5750 \times 10 = 57500 < 57531 = 127 \times 453$.
   *(Alternative purely discrete check: $\nu^6 (21/25)^\nu$ is strictly decreasing for $\nu \ge 34$ since $(35/34)^6 < 25/21$, and its exact maximum over $\nu \in \{1, \dots, 34\}$ is attained at $\nu = 34$, strictly below $(127/10)^6$.)*

Combining the two bounds gives
$$5 \;+\; \nu \cdot d \left(\frac{3}{5}\right)^{d - 1} \left(\frac{21}{25}\right)^{(\nu / 2 - 2 d) / 3} \;\le\; 5 + \frac{5}{3} \cdot \frac{14739}{15625} \cdot \frac{127}{10} \;=\; 5 + \frac{4913 \times 127}{31250} \;=\; \frac{780201}{31250} \;<\; 25. \qquad \square$$

### Proof of Theorem 1 and Corollaries 1–2

Let $\mathcal{C}$ be any monotone Boolean circuit computing a semi-disjoint bilinear form $F$ with $p$ prime implicants, and let $G_0 \subseteq G_1 \subseteq \dots \subseteq G_T$ be the sequence of gate sets in topological order.
- By Lemma 1, $\Psi^*(G_0) = 0$ and $\Psi^*(G_T) = p$.
- For every OR gate $g_t$, Lemma 2 gives $\Psi^*(G_t) - \Psi^*(G_{t-1}) = 0$.
- For every fan-in-$2$ AND gate $g_t = g' \wedge g''$, Lemma 3(1) gives $\Psi^*(G_t) - \Psi^*(G_{t-1}) = \sum_{(i, j) \in E} \Delta_{i, j}$. If $E = \emptyset$, this equals $0$; if $E \neq \emptyset$, splitting $E = (E \cap E_{k^*}) \sqcup (E \setminus E_{k^*})$ and combining Lemmas 4, 5, and 6 yields
  $$\Psi^*(G_t) - \Psi^*(G_{t-1}) \;=\; \sum_{(i, j) \in E \cap E_{k^*}} \Delta_{i, j} \;+\; \sum_{(i, j) \in E \setminus E_{k^*}} \Delta_{i, j} \;\le\; \frac{780201}{31250} \;<\; 25.$$

Let $A(\mathcal{C})$ be the number of fan-in-$2$ AND gates in $\mathcal{C}$. Telescoping over $t = 1, \dots, T$:
$$p \;=\; \Psi^*(G_T) - \Psi^*(G_0) \;=\; \sum_{t=1}^T \bigl(\Psi^*(G_t) - \Psi^*(G_{t-1})\bigr) \;\le\; \frac{780201}{31250}\, A(\mathcal{C}).$$
Therefore
$$A(\mathcal{C}) \;\ge\; \frac{31250}{780201}\, p \;>\; \frac{p}{25},$$
proving Theorem 1.

For Corollary 1, $\mathrm{Conv}_n$ over $X = \{x_0, \dots, x_{n-1}\}$ and $Y = \{y_0, \dots, y_{n-1}\}$ has $E_k = \{(i, k - i) : \max(0, k - n + 1) \le i \le \min(n - 1, k)\}$ ($0 \le k \le 2n - 2$), which are pairwise disjoint matchings with $\sum_{k=0}^{2n-2} |E_k| = n^2$; Theorem 1 gives $C_m(\mathrm{Conv}_n) \ge C_\wedge^+(\mathrm{Conv}_n) \ge \frac{31250}{780201} n^2 > n^2 / 25$.
For Corollary 2, $\mathrm{CyclicConv}_n$ has $E_k = \{(i, (k - i) \bmod n) : 0 \le i < n\}$ ($0 \le k < n$), which are $n$ pairwise disjoint perfect matchings with $\sum_{k=0}^{n-1} |E_k| = n^2$; Theorem 1 gives $C_m(\mathrm{CyclicConv}_n) \ge C_\wedge^+(\mathrm{CyclicConv}_n) \ge \frac{31250}{780201} n^2 > n^2 / 25$. $\blacksquare$

---

## 8. Computational Verification (`verify.py`)

The accompanying zero-float exact script `verify.py` (using exclusively `int` and `fractions.Fraction`) independently verifies:
1. Every exact integer/rational inequality in Lemma 6 (both the Taylor-series analytic proof and the direct discrete verification over $\nu \in \{1, \dots, 34\}$, confirming $\frac{780201}{31250} < 25$).
2. The exact Beta-function integral identity, exact normalization $\sum_w \Pr_{D_{i,j}}[w] = 1$, and exact dominance $\Pr_{D_{i,j}}[w] \le \frac{1}{1-c} \Pr_\Gamma[\mathcal{T}_{e, w}]$ for all $m_k \in \{1, \dots, 6\}$ and $t \in \{0, \dots, m_k - 1\}$.
3. Exhaustive verification of the 16-case bit-tuple deduction in Lemma 3 and exact single-output maximal-chain bound (Lemma 4) across exhaustive/random monotone function pairs on $m_k \in \{1, 2, 3, 4\}$, including the worst-case top-slice parity pairs achieving $(1 - c^{m_k}) / (1 - c) \to 5$.
4. Exact rational end-to-end circuit evaluation of Lemmas 1–3 ($\Psi^*(G_0) = 0$, $\Psi^*(G_T) = p$, OR-invariance $= 0$, local-gain inequality, and $\Delta \Psi^* \le 780201/31250$) on `Conv_2`, `Conv_3`, `CyclicConv_2`, `CyclicConv_3`, `BMM_2`, Paterson's `Example 1`, the $G_{2n}$ barrier circuits ($n = 2, 3$), and random semi-disjoint bilinear forms with constants $0, 1$ and arbitrary extra gates.
5. Full structural and probabilistic verification of Lemma 5 (König's vertex cover $|U_X| + |U_Y| = \nu$, heavy-output exclusion $|M \setminus E_k| \ge \lceil \nu/2 \rceil$, block partition, $|M'| \ge |M_{\mathrm{out}}| - 2 d_i$, loopless $\Delta(H) \le 2$ matching $|M''| \ge \lceil |M'| / 3 \rceil$, and exact rational probability bound vs actual $\Delta_{i, j}$) across $200$ random semi-disjoint bilinear forms.
