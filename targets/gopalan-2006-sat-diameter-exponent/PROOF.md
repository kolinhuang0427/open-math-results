# Proof of the Gopalan–Kolaitis–Maneva–Papadimitriou $2^{\Omega(n)}$ Diameter Conjecture (`arXiv:cs/0609072v2` §5, L2266–2267)

## 1. Theorem Statement

Let $\mathcal{S}$ be any finite set of logical relations that is **not tight** in the sense of Gopalan, Kolaitis, Maneva, and Papadimitriou (`cs/0609072v2` §2 / *SIAM J. Comput.* 2009). Then there exist constants $c_{\mathcal{S}} \ge 0$ and $\alpha_{\mathcal{S}} = \frac{1}{3 + 7 c_{\mathcal{S}}} > 0$ and an infinite family of $\mathrm{CNF}(\mathcal{S})$-formulas $\{\Phi_{2K}\}_{K \ge 2}$ such that $\Phi_{2K}$ has $N'_K \le (3 + 7 c_{\mathcal{S}}) K$ variables and its solution graph $G(\Phi_{2K})$ has diameter at least $2^{K+1} - 2 \ge 2^{\alpha_{\mathcal{S}} N'_K} = 2^{\Omega(N'_K)}$.

Equivalently, we resolve `cs/0609072v2` §5 (`\label{sec:disc}`, `jsiam.tex` lines 2266–2267) in the **affirmative**.

---

## 2. Why the Original Construction Stopped at $2^{\Omega(\sqrt{n})}$

In `Lemma \ref{lem:longpath}` (`jsiam.tex` Section 3, Subsection *"Hardness Results for $3$-CNF formulas"*, lines 1590–1640) of `cs/0609072v2`, for even $2K \ge 4$ the authors define a $3$-CNF formula $\varphi_{2K}(x_1, \dots, x_{2K})$ on $2K$ variables whose solution graph $G(\varphi_{2K})$ is a single induced path of length $2^{K+1} - 2$ from $\mathbf{s}_{2K} = (0,\dots,0)$ to $\mathbf{t}_{2K} = (0,\dots,0,1,1)$:
- For each level $j \in \{1, \dots, K\}$, forbid $(x_{2j-1}=1, x_{2j}=0)$ via the $2$-clause $(\neg x_{2j-1} \lor x_{2j})$. *(Note: `jsiam.tex` line 1630 prints $\bar{x}_{n-1} \wedge x_n$ as a typographic slip for forbidding $(1,0)$, i.e. $\neg(\bar{x}_{n-1} \dots)$ / $(\bar{x}_{n-1} \lor x_n)$; the allowed pairs at lines 1602–1613 are $(0,0), (0,1), (1,1)$.)*
- For each bridge level $j \in \{2, \dots, K\}$, enforce
  $$(x_{2j-1} = 0 \land x_{2j} = 1) \implies (x_1, \dots, x_{2j-2}) = \mathbf{t}_{2j-2} = (\underbrace{0,\dots,0}_{2j-4}, 1, 1)$$
  directly using $2j-2$ clauses of size $3$: $(x_{2j-1} \lor \neg x_{2j} \lor \neg x_i)$ for $1 \le i \le 2j-4$, together with $(x_{2j-1} \lor \neg x_{2j} \lor x_{2j-3})$ and $(x_{2j-1} \lor \neg x_{2j} \lor x_{2j-2})$.

Summing across $j = 2, \dots, K$, $\varphi_{2K}$ uses $\Theta(K^2)$ clauses. When Lemma `\ref{lem:expr}` and Corollary `\ref{cor:red}`(2) faithfully express each clause over a non-tight set $\mathcal{S}$, each clause introduces $O_{\mathcal{S}}(1)$ auxiliary witness variables, inflating the variable count to $N' = \Theta(K^2)$ and compressing the diameter $2^K$ to $2^{\Omega(\sqrt{N'})}$.

---

## 3. Explicit Linear-Size $3$-CNF Family $\psi_{2K}$

Fix any integer $K \ge 2$. Define the $3$-CNF formula $\psi_{2K}(\mathbf{x}, \mathbf{z})$ over $N_K = 3K - 2$ Boolean variables
$$\mathbf{x} = (x_1, \dots, x_{2K}), \qquad \mathbf{z} = (z_1, \dots, z_{K-2})$$
(for $K = 2$, $\mathbf{z}$ is empty and $N_2 = 4$) as the conjunction of three groups of clauses:

1. **Pair orientation ($K$ clauses of size $2$):** For each $j \in \{1, \dots, K\}$,
   $$(\neg x_{2j-1} \lor x_{2j}).$$
2. **Auxiliary zero-prefix witness chain ($K=2$: $0$ clauses; $K \ge 3$: $3K - 7$ clauses of size $2$):** For each $j \in \{1, \dots, K-2\}$,
   $$(\neg z_j \lor \neg x_{2j-1}), \qquad (\neg z_j \lor \neg x_{2j}),$$
   and whenever $j \ge 2$, additionally
   $$(\neg z_j \lor z_{j-1}).$$
3. **Local bridge guards ($3K - 4$ clauses of size $3$):** For each $j \in \{2, \dots, K\}$,
   $$(x_{2j-1} \lor \neg x_{2j} \lor x_{2j-3}), \qquad (x_{2j-1} \lor \neg x_{2j} \lor x_{2j-2}),$$
   and whenever $j \ge 3$, additionally
   $$(x_{2j-1} \lor \neg x_{2j} \lor z_{j-2}).$$

Let $\mathbf{s}^*_{2K} := (\mathbf{s}_{2K}, 0^{K-2})$ and $\mathbf{t}^*_{2K} := (\mathbf{t}_{2K}, 0^{K-2})$, where $\mathbf{s}_{2K} = (0,\dots,0) \in \{0,1\}^{2K}$ and $\mathbf{t}_{2K} = (0,\dots,0,1,1) \in \{0,1\}^{2K}$.

### Lemma 1 (Linear Size & Distinct Variables)
For every $K \ge 2$, $\psi_{2K}$ has $N_K = 3K - 2$ variables, $m_K$ clauses ($m_2 = 4$, and $m_K = K + (3K-7) + (3K-4) = 7K - 11$ for $K \ge 3$), every clause has size $2$ or $3$ (so $\psi_{2K} \in \mathrm{CNF}(\mathcal{S}_2 \cup \mathcal{S}_3)$), and **no variable appears more than once in any clause**.

*Proof.* Immediate from the explicit definitions of Groups 1–3: Group 1 pairs $\{x_{2j-1}, x_{2j}\}$; Group 2 pairs $z_j$ with $x_{2j-1}, x_{2j}$, or $z_{j-1}$; Group 3 pairs $\{x_{2j-1}, x_{2j}\}$ with one of $x_{2j-3}, x_{2j-2}$, or $z_{j-2}$. All indices within every clause are distinct. $\square$

---

## 4. Proof of Soundness, Connectivity, and Exponential Diameter

### Lemma 2 (Projection Soundness & $2^{K+1} - 2$ Distance Lower Bound)
For every satisfying assignment $(\mathbf{x}, \mathbf{z})$ of $\psi_{2K}$, the $\mathbf{x}$-projection satisfies $\varphi_{2K}(\mathbf{x})$. Consequently,
$$\operatorname{dist}_{G(\psi_{2K})}(\mathbf{s}^*_{2K}, \mathbf{t}^*_{2K}) \ge \operatorname{dist}_{G(\varphi_{2K})}(\mathbf{s}_{2K}, \mathbf{t}_{2K}) = 2^{K+1} - 2 \ge 2^K.$$

*Proof.* First observe from Group 2 by induction on $j \in \{1, \dots, K-2\}$ that if $z_j = 1$, then $x_{2j-1} = x_{2j} = 0$ and (for $j \ge 2$) $z_{j-1} = 1$; hence
$$z_j = 1 \implies x_1 = x_2 = \dots = x_{2j} = 0.$$
Next consider any $j \in \{2, \dots, K\}$ with $(x_{2j-1}, x_{2j}) = (0, 1)$. Group 3 forces $x_{2j-3} = 1$, $x_{2j-2} = 1$, and (when $j \ge 3$) $z_{j-2} = 1$, which implies $x_1 = \dots = x_{2j-4} = 0$. Together with Group 1, $\mathbf{x}$ satisfies every clause of $\varphi_{2K}$.

In $G(\varphi_{2K})$, any single-bit flip in $(\mathbf{x}, \mathbf{z})$ changes at most one bit of $\mathbf{x}$. Thus any path in $G(\psi_{2K})$ from $\mathbf{s}^*_{2K}$ to $\mathbf{t}^*_{2K}$ projects to a walk in $G(\varphi_{2K})$ from $\mathbf{s}_{2K}$ to $\mathbf{t}_{2K}$ of at most the same length. Inductively in $G(\varphi_{2K})$ (base $L_2 = 6 = 2^3 - 2$; each step $K-1 \to K$ concatenates $G_{2K-2}$ at $(0,0)$, the $2$-step bridge across $(\mathbf{t}_{2K-2}, 0, 1)$, and the reverse of $G_{2K-2}$ at $(1,1)$, giving $L_K = 2 L_{K-1} + 2 = 2^{K+1} - 2$), the unique path in $G(\varphi_{2K})$ from $\mathbf{s}_{2K}$ to $\mathbf{t}_{2K}$ has length $2^{K+1} - 2$. $\square$

### Lemma 3 (Reachability & Global Connectivity of $G(\psi_{2K})$)
For every $K \ge 2$, the graph $G(\psi_{2K})$ is connected, and in particular $\mathbf{s}^*_{2K}$ and $\mathbf{t}^*_{2K}$ lie in the same connected component.

*Proof.* First we show by induction on $K \ge 2$ that $\mathbf{s}^*_{2K}$ is connected to $\mathbf{t}^*_{2K}$ in $G(\psi_{2K})$:
- **Base ($K = 2$):** $(0,0,0,0) \to (0,1,0,0) \to (1,1,0,0) \to (1,1,0,1) \to (1,1,1,1) \to (0,1,1,1) \to (0,0,1,1)$ is a valid path in $G(\psi_4)$ from $\mathbf{s}^*_4$ to $\mathbf{t}^*_4$.
- **Inductive step ($K \ge 3$):** Using the fixed coordinate ordering $(\mathbf{x}, \mathbf{z}) = (\mathbf{x}_{1..2K-2}, x_{2K-1}, x_{2K};\, \mathbf{z}_{1..K-3}, z_{K-2})$ (where $(\mathbf{x}_{1..2K-2}; \mathbf{z}_{1..K-3})$ are the level-$(K-1)$ coordinates):
  1. Fix $(x_{2K-1}, x_{2K}) = (0,0)$ and $z_{K-2} = 0$. Every clause mentioning $x_{2K-1}, x_{2K}$, or $z_{K-2}$ is identically satisfied ($\neg x_{2K-1} = 1$, $\neg x_{2K} = 1$, $\neg z_{K-2} = 1$), so the remaining constraints are $\psi_{2K-2}(\mathbf{x}_{1..2K-2}; \mathbf{z}_{1..K-3})$. By the induction hypothesis, walk from $\mathbf{s}^*_{2K} = (\mathbf{s}_{2K-2}, 0, 0;\, 0^{K-3}, 0)$ to $(\mathbf{t}_{2K-2}, 0, 0;\, 0^{K-3}, 0)$.
  2. Since $\mathbf{t}_{2K-2} = (0,\dots,0,1,1)$ satisfies $x_1 = \dots = x_{2K-4} = 0$, flip $z_1, z_2, \dots, z_{K-2}$ sequentially from $0$ to $1$ in increasing order. Each step keeps Group 2 satisfied (as $x_1 = \dots = x_{2K-4} = 0$ and $z_{j-1}$ is already $1$ before $z_j$ flips) and keeps Group 1 and Group 3 satisfied, reaching $(\mathbf{t}_{2K-2}, 0, 0;\, 1^{K-3}, 1)$.
  3. Cross the level-$K$ bridge: flip $x_{2K}$ from $0$ to $1$ to reach $(\mathbf{t}_{2K-2}, 0, 1;\, 1^{K-3}, 1)$ (Group 3 for $j=K$ is satisfied because $x_{2K-3} = x_{2K-2} = 1$ and $z_{K-2} = 1$), and then flip $x_{2K-1}$ from $0$ to $1$ to reach $(\mathbf{t}_{2K-2}, 1, 1;\, 1^{K-3}, 1)$.
  4. Unwind $z_{K-2}, z_{K-3}, \dots, z_1$ sequentially from $1$ to $0$ in decreasing order: Group 2 stays satisfied at every step (each $z_j$ flips $1 \to 0$ only after all $z_{>j}$ are already $0$), and Group 3 stays satisfied at every step because at $(\mathbf{t}_{2K-2}, 1, 1) = (0^{2K-4}, 1, 1, 1, 1)$ no pair $(x_{2j-1}, x_{2j})$ equals $(0, 1)$. This reaches $(\mathbf{t}_{2K-2}, 1, 1;\, 0^{K-3}, 0)$.
  5. Fix $(x_{2K-1}, x_{2K}) = (1,1)$ and $z_{K-2} = 0$. Again all clauses mentioning $x_{2K-1}, x_{2K}$, or $z_{K-2}$ are identically satisfied ($x_{2K} = 1$, $x_{2K-1} = 1$, $\neg z_{K-2} = 1$), so running the induction-hypothesis path in reverse moves from $(\mathbf{t}_{2K-2}, 1, 1;\, 0^{K-3}, 0)$ to $(\mathbf{s}_{2K-2}, 1, 1;\, 0^{K-3}, 0) = \mathbf{t}^*_{2K}$.

We next prove global connectivity of $G(\psi_{2K})$ by induction on $K \ge 2$:
- **Base ($K = 2$):** Exhaustive check shows $G(\psi_4)$ consists solely of the $7$-vertex path above.
- **Inductive step ($K \ge 3$):** Given any solution $(\mathbf{x}, \mathbf{z}) = (\mathbf{x}_{1..2K-2}, x_{2K-1}, x_{2K};\, \mathbf{z}_{1..K-3}, z_{K-2})$ of $\psi_{2K}$:
  - *Case $(x_{2K-1}, x_{2K}) = (0, 1)$:* By Group 3 for $j=K$, $(\mathbf{x}_{1..2K-2}, x_{2K-1}, x_{2K};\, \mathbf{z}_{1..K-3}, z_{K-2}) = (\mathbf{t}_{2K-2}, 0, 1;\, 1^{K-3}, 1)$. Flipping $x_{2K-1}: 0 \to 1$ moves in one step to $(\mathbf{t}_{2K-2}, 1, 1;\, 1^{K-3}, 1)$ (Case $(1,1)$ below).
  - *Case $(x_{2K-1}, x_{2K}) \in \{(0,0), (1,1)\}$:* If $z_{K-2} = 1$, then because $(x_{2K-1}, x_{2K}) \neq (0,1)$ does not trigger Group 3 for $j=K$ and no Group 2 clause places $z_{K-2}$ in the consequent (positive literal), we can flip $z_{K-2}: 1 \to 0$ in one legal step. Once $z_{K-2} = 0$, the prefix $(\mathbf{x}_{1..2K-2};\, \mathbf{z}_{1..K-3})$ satisfies $\psi_{2K-2}$, so by the induction hypothesis it connects inside the $(x_{2K-1}, x_{2K}, z_{K-2})$-constant slice to $\mathbf{s}^*_{2K}$ (if $(0,0)$) or to $\mathbf{t}^*_{2K}$ (if $(1,1)$), and $\mathbf{t}^*_{2K}$ connects to $\mathbf{s}^*_{2K}$ via the bridge path constructed above. $\square$

---

## 5. Proof of the Main Theorem (`2^{\Omega(n)}` Diameter for Non-Tight $\mathcal{S}$)

Let $\mathcal{S}$ be any finite set of logical relations that is not tight.
1. By Gopalan et al.'s `Lemma \ref{lem:expr}` (`cs/0609072v2` §3, lines 919–940) — and `Theorem \ref{thm:expr}` — every $2$-clause relation in $\mathcal{S}_2$ and every $3$-clause relation in $\mathcal{S}_3$ is faithfully expressible from $\mathcal{S}$. Let $c_{\mathcal{S}}$ be the maximum number of auxiliary witness variables used by these finitely many faithful expressions of $\mathcal{S}_2 \cup \mathcal{S}_3$ from $\mathcal{S}$.
2. Apply Gopalan et al.'s `Lemma \ref{lem:red}` (`jsiam.tex` lines 831–884) and `Corollary \ref{cor:red}(2)` (`lines 894–898`) to $\psi_{2K}$ for each $K \ge 2$. As observed by Schwerdtfeger (`arXiv:1510.06700`, `diss.tex` lines 1149–1160), GKMP's `Lemma \ref{lem:red}` proof assumes no clause has repeated variables; because Lemma 1 guarantees $\psi_{2K}$ has $N_K = 3K - 2$ variables, $m_K \le 7K - 10$ clauses, **no constants**, and **no repeated variables within any clause**, `Lemma \ref{lem:red}` and `Corollary \ref{cor:red}(2)` apply validly without modification, producing a $\mathrm{CNF}(\mathcal{S})$-formula $\Phi_{2K}(\mathbf{x}, \mathbf{z}, \mathbf{y})$ over
   $$N'_K \le N_K + c_{\mathcal{S}} m_K \le (3 + 7 c_{\mathcal{S}}) K$$
   variables such that:
   - for any witnesses $\mathbf{w}^{\mathbf{s}}, \mathbf{w}^{\mathbf{t}}$ of $\mathbf{s}^*_{2K}$ and $\mathbf{t}^*_{2K}$ (note $G(\Phi_{2K})$ is connected by Lemma 3 and `Lemma \ref{lem:red}(3)`), $(\mathbf{s}^*_{2K}, \mathbf{w}^{\mathbf{s}})$ and $(\mathbf{t}^*_{2K}, \mathbf{w}^{\mathbf{t}})$ are connected in $G(\Phi_{2K})$, and
   - by `Lemma \ref{lem:red}(2)` and Lemma 2, every path between them in $G(\Phi_{2K})$ has length at least $\operatorname{dist}_{G(\psi_{2K})}(\mathbf{s}^*_{2K}, \mathbf{t}^*_{2K}) \ge 2^{K+1} - 2$.
3. Taking $\alpha_{\mathcal{S}} = \frac{1}{3 + 7 c_{\mathcal{S}}} > 0$, we obtain
   $$\operatorname{diam}(G(\Phi_{2K})) \ge 2^{K+1} - 2 \ge 2^K \ge 2^{\alpha_{\mathcal{S}} N'_K} = 2^{\Omega(N'_K)}.$$

*(Remark on no-constants $\mathrm{CNF}(\mathcal{S})$: For any finite relation set $\mathcal{S}$ that is not safely tight, Schwerdtfeger (`arXiv:1510.06700`, `diss.tex`) **Corollary 2.4.5** (`\label{cor:c33}`, lines 1214–1230) and **Theorem 2.4.8** (`\label{thm:se}`, lines 1555–1559) extend the $2^{\Omega(n)}$ diameter bound from $\psi_{2K}$ to $\mathrm{CNF}_{\mathrm{C}}(\mathcal{S})$ (allowing constants and variable identifications), and **Lemma 3.1.5** (`\label{lem:red}`, lines 2803–2830) via $O_{\mathcal{S}}(1)$ variable-adding $0$-/$1$-isolating gadgets (`\label{lem:iso}`, lines 2593–2632) lifts the same $2^{\Omega(n)}$ bound to no-constants $\mathrm{CNF}(\mathcal{S})$ (with variable identifications allowed; note that if both constants and repeated variables in constraints are forbidden as in $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$, e.g. $R=\{0100,1000,1100,0011,0111,1011\}$ is not safely tight yet every $\mathrm{CNF}_{\mathrm{ni}}(\{R\})$-formula has diameter $\le n$, so no claim is made here for $\mathrm{CNF}_{\mathrm{ni}}(\mathcal{S})$).* $\blacksquare$
