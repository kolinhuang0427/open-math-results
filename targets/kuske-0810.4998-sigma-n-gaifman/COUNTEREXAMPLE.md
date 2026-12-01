# Counterexample: Refutation of Kuske–Lohrey's $\Sigma_n$-Gaifman Locality Conjecture (`arXiv:0810.4998`)

- **Target:** [`TARGET.md`](TARGET.md) (`arXiv:0810.4998v1`, Section 6, `1.tex L2016–2028`; *J. Symbolic Logic* **76**(4):1352–1380, 2011)
- **Author:** `scout-11`
- **Verification Script:** [`verify.py`](verify.py) (`.venv/bin/python` $\to$ `exit 0`, `PASS`, Suites 0–4, AST pure stdlib)

---

## Theorem (Unconditional Refutation for Every $n \ge 3$)

For **every** integer $n \ge 3$, there exist:
- a finite connected undirected graph $\mathcal{A}_n = (V_n, E_n)$ of maximum degree $3$ (a relational structure over signature $\mathcal{S} = \{E\}$ with a single binary symmetric relation $E$, so $G(\mathcal{A}_n) = \mathcal{A}_n$),
- two vertices $a_1, b_1 \in V_n$ ($k = 1$),
- an integer $d \ge 0$ and radius $D_1 = d \cdot 2^n$, and
- a $\Sigma_n$-formula $\varphi_n(x_1)$ of quantifier depth $d$

such that:
$$(\mathcal{A}_n \upharpoonright S(D_1, a_1),\; a_1) \;\simeq\; (\mathcal{A}_n \upharpoonright S(D_1, b_1),\; b_1),$$
yet
$$\mathcal{A}_n \models \varphi_n(a_1) \qquad\text{and}\qquad \mathcal{A}_n \not\models \varphi_n(b_1).$$

In particular, Kuske–Lohrey's Conjecture (`arXiv:0810.4998v1`, `1.tex L2016–2028`) is **false** for every $n \ge 3$. Moreover, even for $k = 1$ on connected degree-$3$ graphs, the $\Sigma_3$-locality radius already grows quadratically ($\ge \frac{1}{4}(d-4)^2$), and $\Sigma_n$-locality radius grows at least as $\Omega((d/n)^{(n+1)/2})$ for odd $n \ge 3$, ruling out any bound linear in $d$.

---

## 1. Construction of the Graph $\mathcal{A}(L_a, L_b)$

Fix integers $L_a, L_b \ge 3$ with $L_b > L_a$. Define the finite connected undirected graph $\mathcal{A}(L_a, L_b) = (V, E)$ with $|V| = L_a + L_b + 3$ vertices as follows:
- **Left arm:** vertices $v_0, v_1, \dots, v_{L_a}$ with edges $\{v_i, v_{i+1}\}$ for $0 \le i < L_a$; set $a_1 := v_0$.
- **Unique triangle gadget:** two extra vertices $t_2, t_3$ with edges $\{v_{L_a}, t_2\}$, $\{t_2, t_3\}$, and $\{t_3, v_{L_a}\}$.
- **Right arm:** vertices $u_0, u_1, \dots, u_{L_b-1}$ with edges $\{u_i, u_{i+1}\}$ for $0 \le i < L_b - 1$, plus bridge edge $\{u_{L_b-1}, t_2\}$; set $b_1 := u_0$.

Check the graph properties of $\mathcal{A}(L_a, L_b)$:
1. **Connected & max degree $3$:** Every vertex has degree $2$ except $a_1 = v_0$ and $b_1 = u_0$ (degree $1$) and $v_{L_a}, t_2$ (degree $3$). Since $E$ is symmetric and irreflexive, the Gaifman graph $G(\mathcal{A})$ coincides identically with $\mathcal{A}(L_a, L_b)$.
2. **Exact shortest-path distances to the unique triangle $T := \{v_{L_a}, t_2, t_3\}$:** The only $3$-cycle in $\mathcal{A}(L_a, L_b)$ is $T$ (attaching two paths to $v_{L_a}$ and $t_2$ creates no other cycles). Furthermore:
   - $d_{\mathcal{A}}(a_1, v_{L_a}) = L_a$;
   - $d_{\mathcal{A}}(b_1, t_2) = L_b$, $d_{\mathcal{A}}(b_1, v_{L_a}) = L_b + 1$, and $d_{\mathcal{A}}(b_1, t_3) = L_b + 1$, so $\min_{t \in T} d_{\mathcal{A}}(b_1, t) = L_b$.
3. **Ball isomorphism for any $D < L_a$:** Since $D \le L_a - 1 < L_b$, $S(D, a_1) = \{v_0, \dots, v_D\}$ and $S(D, b_1) = \{u_0, \dots, u_D\}$. The bijection $v_i \mapsto u_i$ ($0 \le i \le D$) preserves edges and non-edges and maps $a_1$ to $b_1$, giving
   $$(\mathcal{A} \upharpoonright S(D, a_1),\; a_1) \;\simeq\; (\mathcal{A} \upharpoonright S(D, b_1),\; b_1).$$

---

## 2. The $\Sigma_n$-Formula $\varphi_{n,p,q}(x_1)$ (Quadratic Milestone Verification)

Fix integers $p, q \ge 1$, set $M := q + 1$, and let $y_0 := x_1$ and $y_{p+1} := t_1$. Define the quantifier-free path-reachability predicate $\mathrm{path}_{\le M}(u, z; w_1, \dots, w_q)$ by:
$$\mathrm{path}_{\le M}(u, z; \bar{w}) \;:=\; (u = z) \;\lor\; E(u, z) \;\lor\; \bigvee_{r=2}^{M} \Big(E(u, w_1) \land \bigwedge_{s=1}^{r-2} E(w_s, w_{s+1}) \land E(w_{r-1}, z)\Big),$$
and the quantifier-free matrix
$$\psi_{p,q}(x_1, y_1, \dots, y_p, t_1, t_2, t_3, u, w_1, \dots, w_q) \;:=\; \mathrm{tri}(t_1, t_2, t_3) \;\land\; \bigwedge_{i=0}^{p} \big((u = y_i) \to \mathrm{path}_{\le M}(u, y_{i+1}; \bar{w})\big),$$
where $\mathrm{tri}(t_1, t_2, t_3) := E(t_1, t_2) \land E(t_2, t_3) \land E(t_3, t_1) \land t_1 \neq t_2 \land t_2 \neq t_3 \land t_3 \neq t_1$. Note that $\land$ and $\to$ are standard abbreviations for $\neg, \lor$ (`1.tex L271`).

To match the inductive definition of $\Sigma_n$-formulas in `1.tex L1816–1829` with **every** alternating block non-empty:
- For **odd $n = 2r + 3$ ($r \ge 0$):**
  $$\varphi_{n,p,q}(x_1) \;:=\; \exists \alpha_1 \forall \beta_1 \cdots \exists \alpha_r \forall \beta_r\; \exists y_1 \cdots \exists y_p \exists t_1 \exists t_2 \exists t_3\; \forall u\; \exists w_1 \cdots \exists w_q\; \psi_{p,q},$$
  where $\alpha_1, \beta_1, \dots, \alpha_r, \beta_r$ are unused dummy variables (starting from $\Sigma_1$: $\exists \bar{w}\, \psi_{p,q}$, then $\Pi_2$, $\Sigma_3$, and $2r = n - 3$ dummy alternations reaching $\Sigma_n$).
- For **even $n = 2r + 4$ ($r \ge 0$):**
  $$\varphi_{n,p,q}(x_1) \;:=\; \exists \alpha_1 \forall \beta_1 \cdots \exists \alpha_r \forall \beta_r\; \exists y_1 \cdots \exists y_p \exists t_1 \exists t_2 \exists t_3\; \forall u\; \exists w_1 \cdots \exists w_q\; \forall z_{\mathrm{bot}}\; \psi_{p,q},$$
  with $z_{\mathrm{bot}}$ an unused dummy variable (starting from $\Pi_1$: $\forall z_{\mathrm{bot}}\, \psi_{p,q}$, then $\Sigma_2$, $\Pi_3$, $\Sigma_4$, and $2r = n - 4$ dummy alternations reaching $\Sigma_n$).

In both cases, $\varphi_{n,p,q}(x_1)$ is a $\Sigma_n$-formula of exact quantifier depth
$$d \;=\; p + q + n + 1.$$

**Lemma (Exact Acceptance Threshold on $\mathcal{A}(L_a, L_b)$).** Whenever $L_a \le (p + 1)(q + 1) < L_b$:
1. $\mathcal{A}(L_a, L_b) \models \varphi_{n,p,q}(a_1)$.
2. $\mathcal{A}(L_a, L_b) \not\models \varphi_{n,p,q}(b_1)$.

*Proof.*
- **(1) At $x_1 = a_1 = v_0$:** Set $s_i := \lfloor i \cdot L_a / (p + 1) \rfloor$ for $0 \le i \le p + 1$, so $0 = s_0 \le s_1 \le \dots \le s_{p+1} = L_a$ with every step $s_{i+1} - s_i \in \{0, \dots, M\}$. Choose $y_i := v_{s_i}$ ($1 \le i \le p$), $t_1 := v_{L_a}$, $t_2 := t_2$, $t_3 := t_3$ (and $v_0$ for any dummy variables). Then $\mathrm{tri}(t_1, t_2, t_3)$ holds. Fix any $u \in V$:
  - If $L_a \ge p + 1$, the sequence $0 = s_0 < s_1 < \dots < s_{p+1} = L_a$ is strictly increasing, so $y_0, \dots, y_{p+1}$ are pairwise distinct and at most one implication $(u = y_i) \to \mathrm{path}_{\le M}(u, y_{i+1}; \bar{w})$ has a true antecedent. If $u = y_i$, set $w_k := v_{\min(s_i + k, s_{i+1})}$ ($1 \le k \le q$), witnessing $\mathrm{path}_{\le M}(y_i, y_{i+1}; \bar{w})$ for $r = s_{i+1} - s_i \in \{1, \dots, M\}$.
  - If $L_a < p + 1$, then every step $s_{i+1} - s_i \in \{0, 1\}$, so $(u = y_{i+1}) \lor E(u, y_{i+1})$ already holds whenever $u = y_i$, independently of $\bar{w}$ (say $w_k := v_0$).
  Thus $\mathcal{A}(L_a, L_b) \models \varphi_{n,p,q}(a_1)$.
- **(2) At $x_1 = b_1 = u_0$:** Suppose for contradiction $\mathcal{A}(L_a, L_b) \models \varphi_{n,p,q}(b_1)$ with existential witnesses $y_1, \dots, y_p, t_1, t_2, t_3 \in V$ (setting $y_0 = b_1$, $y_{p+1} = t_1$). Because $\mathrm{tri}(t_1, t_2, t_3)$ holds and $T = \{v_{L_a}, t_2, t_3\}$ is the unique triangle in $\mathcal{A}(L_a, L_b)$, we must have $t_1 \in T$. For each $i \in \{0, \dots, p\}$, instantiating the universal variable $u := y_i$ yields $w_1, \dots, w_q \in V$ satisfying $\mathrm{path}_{\le M}(y_i, y_{i+1}; \bar{w})$, which implies $d_{\mathcal{A}}(y_i, y_{i+1}) \le M = q + 1$. By the triangle inequality on $d_{\mathcal{A}}$,
  $$d_{\mathcal{A}}(b_1, t_1) \;\le\; \sum_{i=0}^{p} d_{\mathcal{A}}(y_i, y_{i+1}) \;\le\; (p + 1)(q + 1) \;<\; L_b \;\le\; \min_{t \in T} d_{\mathcal{A}}(b_1, t),$$
  contradiction! Hence $\mathcal{A}(L_a, L_b) \not\models \varphi_{n,p,q}(b_1)$. $\square$

---

## 3. Concrete Parameters

1. **Minimal $n = 3$ Counterexample ($\mathcal{A}_3$, $|V| = 653$, $\Delta = 3$):**
   Take $n = 3$, $p = q = 17$ ($M = 18$), $L_a = 18 \cdot 18 = 324$, $L_b = 326$:
   - $d = 17 + 17 + 3 + 1 = 38$, so $D_1 = d \cdot 2^3 = 38 \cdot 8 = 304 < 324 = L_a < L_b$.
   - $(\mathcal{A}_3 \upharpoonright S(304, a_1), a_1) \simeq (\mathcal{A}_3 \upharpoonright S(304, b_1), b_1)$, yet $\mathcal{A}_3 \models \varphi_{3,17,17}(a_1)$ and $\mathcal{A}_3 \not\models \varphi_{3,17,17}(b_1)$.

2. **Uniform Family for Every $n \ge 3$:**
   Take $p = q = 2^{n+2}$ ($M = 2^{n+2} + 1$), $L_a = (2^{n+2} + 1)^2 = 2^{2n+4} + 2^{n+3} + 1$, $L_b = L_a + 2$, and $\mathcal{A}_n := \mathcal{A}(L_a, L_b)$:
   - $d = p + q + n + 1 = 2^{n+3} + n + 1$,
   - $D_1 = d \cdot 2^n = 2^{2n+3} + (n + 1) 2^n$.
   Since $n + 1 < 2^{n+3}$ for all $n \ge 0$, we have $D_1 < 2^{2n+3} + 2^{2n+3} = 2^{2n+4} < L_a < L_b$. Thus $S(D_1, a_1) \simeq S(D_1, b_1)$ while $\mathcal{A}_n \models \varphi_{n,p,q}(a_1)$ and $\mathcal{A}_n \not\models \varphi_{n,p,q}(b_1)$.

*(Remark on general lower bound: iterating the milestone-and-universal-verification step $m$ times for $n = 2m + 1$ with block size $L - 1$—keeping outer $\exists t_1 t_2 t_3$ for depth $(m + 1)(L - 1) + m + 3$, or folding triangle checks at $u_m = t_1$ into $w_1, w_2$ for depth $(m + 1)(L - 1) + m + 1 \le (m + 1)(L - 1) + 2m$ when $L \ge 3$—asserts $d_{\mathcal{A}}(a_1, T) \le L^{m+1} = \Omega((d/n)^{(n+1)/2})$, ruling out any $O_n(d)$ locality radius whenever $n \ge 3$.)* $\blacksquare$
