# Counterexample: No Quasi-Polynomial Size Model Property for $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$

## Main Theorem

**Theorem 1 (Negative Resolution of `1204.1196` §6 Open Question `L11`).** *The $\mathsf{PSPACE}$-complete monotone hybrid logic $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$ does **not** admit a quasi-polynomial (or subexponential $2^{o(|\varphi|)}$) size model property. Specifically, for every integer $k \ge 0$, there is an explicit formula $\Phi_k(u_0, v_0) \in \mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ with two free state variables $u_0, v_0$ (and a closed sentence $\Phi_k^{\mathrm{closed}}$ with zero free variables) of syntactic size $O(k)$ (`35k + 25` AST nodes) such that:*
1. *$\Phi_k(u_0, v_0)$ is satisfiable over $(\mathbb{N}, <)$ (with $g(u_0) = 3$ and $g(v_0) = 3 + 2^k$ at evaluation world $w_0 = 0$);*
2. *In **every** satisfying model $((\mathbb{N}, <), g, w_0) \models \Phi_k(u_0, v_0)$, we have $g(v_0) - g(u_0) \ge 2^k$, so the interval $[g(u_0), g(v_0)] \subseteq \mathbb{N}$ between the two nominal states $g(u_0)$ and $g(v_0)$ contains at least $2^k - 1 = 2^{\Omega(|\Phi_k|)}$ intermediary states (and in $\Phi_k^{\mathrm{closed}}$, every witness valuation over $(\mathbb{N}, <)$ or any discrete linear order requires an interval of $\ge 2^k + 4$ states).*

---

## 1. Explicit Construction of $\Phi_k$

Following the conventions of Göller et al. (`arXiv:1204.1196v1`, `prelim.tex L88–106`), our formulae use no atomic propositions, no nominals (free state variables simulate nominals), only the monotone Boolean connectives $\land, \lor$ (not even $\top, \bot$), and all state variables are pairwise distinct with every bound state variable bound at most once.

Let $o, r, s, w, u_0, v_0$ and $\{z_j, b_j, u_j, v_j : 1 \le j \le k\}$ be pairwise distinct state variables in $\mathrm{SVAR}$.

1. **Immediate successor gadget (`dirSuc` over $(\mathbb{N}, <)$):**
   $$\mathrm{suc}(r, s) := \at_r \Diamond s \;\land\; \at_r \Box \downarrow w.\,\big(s \lor \at_s \Diamond w\big).$$
2. **Exponential distance-halving formula $\Psi_j(u_{k-j}, v_{k-j})$ ($0 \le j \le k$):**
   - Base case ($j = 0$):
     $$\Psi_0(u_k, v_k) := \at_{u_k} \Diamond v_k.$$
   - Inductive step ($1 \le j \le k$, writing $u = u_{k-j}$, $v = v_{k-j}$, $u' = u_{k-j+1}$, $v' = v_{k-j+1}$):
     $$\Psi_j(u, v) := \at_u \Diamond \downarrow z_j.\,\Big( \at_{z_j} \Diamond v \;\land\; \at_r \Box \downarrow b_j.\,\at_o \Diamond \downarrow u'.\,\at_o \Diamond \downarrow v'.\,\big[ \big((\at_s b_j \land \at_u u' \land \at_{z_j} v') \lor (\at_s \Diamond b_j \land \at_{z_j} u' \land \at_v v')\big) \land \Psi_{j-1}(u', v') \big] \Big).$$
3. **Full counterexample family $\Phi_k(u_0, v_0)$ (two free state variables $u_0, v_0$):**
   $$\Phi_k(u_0, v_0) := \downarrow o.\,\Diamond \downarrow r.\,\Diamond \downarrow s.\,\Big( \at_r \Box \downarrow w.\,\big(s \lor \at_s \Diamond w\big) \;\land\; \at_s \Diamond u_0 \;\land\; \at_{u_0} \Diamond v_0 \;\land\; \Psi_k(u_0, v_0) \Big).$$
   Its closed variant (zero free variables) simply binds $u_0, v_0$ via $\at_s \Diamond \downarrow u_0.\,\at_{u_0} \Diamond \downarrow v_0$:
   $$\Phi_k^{\mathrm{closed}} := \downarrow o.\,\Diamond \downarrow r.\,\Diamond \downarrow s.\,\Big( \at_r \Box \downarrow w.\,\big(s \lor \at_s \Diamond w\big) \;\land\; \at_s \Diamond \downarrow u_0.\,\at_{u_0} \Diamond \downarrow v_0.\,\Psi_k(u_0, v_0) \Big).$$

---

## 2. Syntactic Size & Well-Formedness

Counting each constructor (`Var`, `And`, `Or`, `Dia`, `Box`, `Down`, `At`) as `1` AST node, every level $j \in \{1, \dots, k\}$ adds `35` AST nodes, while the outer prefix and $\Psi_0$ contribute `25` AST nodes (`23` in $\Phi_k^{\mathrm{closed}}$). Hence:
$$|\Phi_k(u_0, v_0)|_{\mathrm{AST}} = 35k + 25 = O(k), \qquad |\Phi_k^{\mathrm{closed}}|_{\mathrm{AST}} = 35k + 23 = O(k).$$
Even counting binary bit-length encoding $O(\log k)$ per variable index gives string length $O(k \log k)$. Every variable in $\{o, r, s, w, z_1, b_1, u_1, v_1, \dots, z_k, b_k, u_k, v_k\}$ is bound once and never overlaps $\{u_0, v_0\}$.

---

## 3. Soundness & Tightness Proof over $(\mathbb{N}, <)$

**Lemma 1 (Immediate successor forcing).** *In $(\mathbb{N}, <)$, for any assignment $g$ with $g(r) < g(s)$, we have $(\mathbb{N}, <), g, w_0 \models \at_r \Box \downarrow w.\,(s \lor \at_s \Diamond w)$ if and only if $g(s) = g(r) + 1$.*

*Proof.* By definition of $\models$, $(\mathbb{N}, <), g, w_0 \models \at_r \Box \downarrow w.\,(s \lor \at_s \Diamond w)$ holds iff for every $m > g(r)$ in $\mathbb{N}$, either $m = g(s)$ or $g(s) < m$, i.e., $m \ge g(s)$. Because $\mathbb{N}$ is discrete and $g(r) + 1 > g(r)$, this holds for all $m > g(r)$ iff $g(r) + 1 \ge g(s)$, which combined with $g(r) < g(s)$ is equivalent to $g(s) = g(r) + 1$. $\square$

**Lemma 2 (Exponential interval invariant).** *Let $0 \le j \le k$, and let $g$ be any assignment to $\{o, r, s, u, v\}$ in $\mathbb{N}$ satisfying $g(o) < g(r) < g(s) = g(r) + 1 \le g(u) < g(v)$ (writing $u = u_{k-j}, v = v_{k-j}$). Then for every $w_0 \in \mathbb{N}$:*
$$(\mathbb{N}, <), g, w_0 \models \Psi_j(u, v) \quad \Longleftrightarrow \quad g(v) - g(u) \ge 2^j.$$

*Proof.* We proceed by induction on $j$.
- **Base case ($j = 0$):** $(\mathbb{N}, <), g, w_0 \models \at_{u_k} \Diamond v_k$ iff $g(u_k) < g(v_k)$, i.e., $g(v_k) - g(u_k) \ge 1 = 2^0$.
- **Inductive step ($j \ge 1$):** Assume the equivalence holds for $j - 1$.
  - **($\Rightarrow$):** Suppose $(\mathbb{N}, <), g, w_0 \models \Psi_j(u, v)$. By the outer $\at_u \Diamond \downarrow z_j$ and $\at_{z_j} \Diamond v$, there exists $m \in \mathbb{N}$ with $g(u) < m < g(v)$ such that for $g_1 := g^{z_j}_m$, we have for all $b \in \mathbb{N}$ with $b > g(r)$ that there exist $a_u, a_v \in \mathbb{N}$ with $a_u > g(o)$ and $a_v > g(o)$ satisfying (with $g_2 := ((g_1)^{b_j}_b)^{u'}_{a_u}{}^{v'}_{a_v}$):
    $$(\mathbb{N}, <), g_2, a_v \models \big((\at_s b_j \land \at_u u' \land \at_{z_j} v') \lor (\at_s \Diamond b_j \land \at_{z_j} u' \land \at_v v')\big) \land \Psi_{j-1}(u', v').$$
    1. Instantiate $b = g(s) > g(r)$. Since $<$ is irreflexive on $\mathbb{N}$, $(\mathbb{N}, <), g_2, a_v \not\models \at_s \Diamond b_j$ (as $g_2(s) = g(s) \not< g(s) = g_2(b_j)$). Hence the first disjunct must hold, forcing $a_u = g(u)$ and $a_v = m$. Since $g(o) < g(u) < m$, the hypotheses of the induction hypothesis hold for $(u', v')$ under $g_2$, yielding $m - g(u) \ge 2^{j-1}$.
    2. Instantiate $b = g(s) + 1 > g(r)$. Then $g_2(b_j) = g(s) + 1 \neq g(s)$, so $(\mathbb{N}, <), g_2, a_v \not\models \at_s b_j$. Thus the second disjunct must hold, forcing $a_u = m$ and $a_v = g(v)$. By the induction hypothesis, $g(v) - m \ge 2^{j-1}$.
    Adding both inequalities gives $g(v) - g(u) \ge 2^{j-1} + 2^{j-1} = 2^j$.
  - **($\Leftarrow$):** Suppose $g(v) - g(u) \ge 2^j$. Choose $m := g(u) + 2^{j-1}$. Then $m - g(u) = 2^{j-1} \ge 1$ and $g(v) - m \ge 2^j - 2^{j-1} = 2^{j-1} \ge 1$, so $g(o) < g(u) < m < g(v)$. Given any $b > g(r)$, since $g(s) = g(r) + 1$, by trichotomy either $b = g(s)$ or $g(s) < b$:
    - if $b = g(s)$, pick $a_u := g(u) > g(o)$ and $a_v := m > g(o)$, satisfying the first disjunct and $\Psi_{j-1}(u', v')$ by the induction hypothesis;
    - if $g(s) < b$, pick $a_u := m > g(o)$ and $a_v := g(v) > g(o)$, satisfying the second disjunct and $\Psi_{j-1}(u', v')$ by the induction hypothesis.
    Hence $(\mathbb{N}, <), g, w_0 \models \Psi_j(u, v)$. $\square$

**Proof of Theorem 1.** By Lemma 1 and Lemma 2 applied at $j = k$:
- Setting $w_0 = 0$, $g(u_0) = 3$, $g(v_0) = 3 + 2^k$ (with witnesses $r = 1, s = 2$ for $o = w_0 = 0$) satisfies $\Phi_k(u_0, v_0)$ over $(\mathbb{N}, <)$ (and likewise $\Phi_k^{\mathrm{closed}}$ at $w_0 = 0$).
- Conversely, in **any** satisfying model $((\mathbb{N}, <), g, w_0) \models \Phi_k(u_0, v_0)$, the prefixes $\downarrow o.\Diamond\downarrow r.\Diamond\downarrow s$ choose integers $w_0 = o < r < s$, Lemma 1 forces $s = r + 1$, the next two conjuncts force $s < g(u_0) < g(v_0)$, and Lemma 2 forces $g(v_0) - g(u_0) \ge 2^k$. Since $u_0, v_0$ are the only free variables (`nominal states` per `prelim.tex L88`), every satisfying model over $(\mathbb{N}, <)$ has at least $2^k - 1$ states strictly between its two consecutive nominal states $g(u_0)$ and $g(v_0)$. Because $|\Phi_k(u_0, v_0)|_{\mathrm{AST}} = 35k + 25 = O(k)$ (or $O(k \log k)$ bit-length), $2^k$ asymptotically dominates every quasi-polynomial $2^{O(\log^c |\Phi_k|)}$ (indeed every $2^{o(|\Phi_k| / \log |\Phi_k|)}$), refuting any quasi-polynomial size model property for $\mathcal{MHL}(\Diamond, \Box, \downarrow, @)$ over $(\mathbb{N}, <)$. Moreover, for $\Phi_k^{\mathrm{closed}}$, no discrete prefix or finite linear order $(W, <)$ of size $< 2^k + 4$ can embed the witness interval $[o, v_0]$ (removing any state inside $[g(u_0), g(v_0)]$ reduces $g(v_0) - g(u_0) < 2^k$ and falsifies $\Psi_k$). $\square$
