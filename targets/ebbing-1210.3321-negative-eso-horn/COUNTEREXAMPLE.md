# Refutation of Downwards-Closed $\mathrm{P}$ Capture by $R$-Negative $\exists\text{SO-HORN}$ and Open $\SDHORN$ (`arXiv:1210.3321v5`)

## 1. Setup and Definitions (`d-horn.tex` `L398, L461–470, L931–966`)

Let $\tau_0 := \{0, \max, \mathrm{succ}\}$ be the successor vocabulary, and for each $n \ge 2$ let $\mathfrak{A}_n := (\{0, \dots, n-1\}, 0, n-1, \mathrm{succ}_n)$ be the unique $\tau_0$-successor structure of size $n$ (`d-horn.tex` `L398`). Let $R \notin \tau_0$ be a **binary** relation symbol.

By `Definition \ref{Gradel_HORN}` (`L461–470`), a sentence $\psi \in \exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ has the form
$$\psi = \exists P_1 \cdots \exists P_k\; \forall \overline{x}\; \bigwedge_{j=1}^m C_j,$$
where each $C_j$ is a disjunction of atomic and negated atomic formulas over $\tau_0 \cup \{R, P_1, \dots, P_k\}$ (possibly including $\top, \bot$) containing **at most one positive occurrence** of a bound predicate $P_i$. We say $\psi$ is in the **$R$-negative fragment** of $\exists\text{SO-HORN}$ (`L933, L943, L959, L965`) if **no** clause $C_j$ contains a positive occurrence of $R$ (every occurrence of $R$ in $\psi$ is negated, $\neg R(t_1, t_2)$).

For any relation $R^{\mathfrak{A}_n} \subseteq \{0, \dots, n-1\}^2$, let $X_{u, v} \in \{0, 1\}$ denote the indicator of $(u, v) \in R^{\mathfrak{A}_n}$. When $G = ([n], E)$ is an undirected simple graph ($[n] := \{0, \dots, n-1\}$), encode $G$ symmetrically as $R_G := \{(u, v) \in [n]^2 : \{u, v\} \in E\}$ (so $X_{u, v} = X_{v, u} = e_{\{u, v\}}$ for $u \neq v$ and $X_{u, u} = 0$). Conversely, any $R \subseteq [n]^2$ induces the simple undirected graph
$$G(R) := \bigl([n],\; E(R)\bigr), \qquad E(R) := \bigl\{\{u, v\} \subseteq [n] : u \neq v \text{ and } \bigl((u, v) \in R \lor (v, u) \in R\bigr)\bigr\}.$$

---

## 2. Monotone Circuit Upper Bound for Complements of $R$-Negative $\exists\text{SO-HORN}$

**Lemma 1 (Monotone Circuit Collapse).** *Let $\psi \in \exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ be any sentence in which $R$ occurs only negatively. Then there is a polynomial $p(n)$ and a family of monotone Boolean circuits $\{C_n\}_{n \ge 2}$ (using only $\land$ and $\lor$ gates and constants $0, 1$, with zero negation gates) of size $|C_n| \le p(n)$ over the input variables $\{X_{u,v} : u, v \in [n]\}$ such that for every $n \ge 2$ and every $R \subseteq [n]^2$,*
$$(\mathfrak{A}_n, R) \models \psi \iff C_n\bigl(X(R)\bigr) = 0.$$
*In particular, restricting to symmetric graph encodings $R = R_G$ yields a polynomial-size monotone Boolean circuit $C_n^{\mathrm{graph}}(e)$ in the $\binom{n}{2}$ edge variables $\{e_{\{u,v\}}\}_{u < v}$ computing $(\mathfrak{A}_n, R_G) \not\models \psi$.*

*Proof.* Fix $n \ge 2$, and write $\psi = \exists P_1 \cdots \exists P_k\; \forall x_1 \cdots \forall x_r\; \bigwedge_{j=1}^m C_j$. Because $\tau_0$ contains no function symbols (only constants $0, \max$ and relation $\mathrm{succ}$), every term in $C_j$ is either a variable $x_t$ or a constant $0, \max$. Expanding $\forall \overline{x}$ over $\mathfrak{A}_n$ produces $M := m \cdot n^r$ ground clauses $C_j[\overline{a}]$ ($\overline{a} \in [n]^r$) over the $N := \sum_{i=1}^k n^{\mathrm{arity}(P_i)}$ ground propositional variables $p_{i, \overline{u}}$ (for $P_i(\overline{u})$) and the $n^2$ input variables $X_{u, v}$.

For each ground clause $C = C_j[\overline{a}]$:
1. Evaluate every $\tau_0$-literal (`t_1 = t_2`, `\mathrm{succ}(t_1, t_2)`, `\top`, `\bot`, or their negations) on $\mathfrak{A}_n$ to a Boolean constant. Notice these depend **only** on $n$ and $\overline{a}$, not on $R$.
2. If any $\tau_0$-literal in $C$ evaluates to `True`, omit $C$ (it is identically satisfied). Otherwise delete all `False` $\tau_0$-literals from $C$.
3. Because $\psi$ is $R$-negative and contains at most one positive $P_i$ per clause, the surviving clause $C'$ has one of two propositional Horn forms:
   - **Rule clause** (one positive $p_{i, \overline{u}}$): $\bigvee_{(\ell, \overline{v}) \in B_P} \neg p_{\ell, \overline{v}} \;\lor\; \bigvee_{(u, v) \in B_R} \neg X_{u, v} \;\lor\; p_{i, \overline{u}}$, equivalently
     $$\Bigl(\bigwedge_{(\ell, \overline{v}) \in B_P} p_{\ell, \overline{v}} \;\land\; \bigwedge_{(u, v) \in B_R} X_{u, v}\Bigr) \longrightarrow p_{i, \overline{u}}.$$
   - **Goal clause** (no positive $P_i$; an empty disjunction is $\bot$, i.e. empty conjunction $\to \bot$): $\bigvee_{(\ell, \overline{v}) \in B_P} \neg p_{\ell, \overline{v}} \;\lor\; \bigvee_{(u, v) \in B_R} \neg X_{u, v}$, equivalently
     $$\Bigl(\bigwedge_{(\ell, \overline{v}) \in B_P} p_{\ell, \overline{v}} \;\land\; \bigwedge_{(u, v) \in B_R} X_{u, v}\Bigr) \longrightarrow \bot.$$

Notice that in **every** clause, every input variable $X_{u, v}$ appears **positively** in the antecedent (`\land X_{u, v}`) and nowhere else.

Let $\Phi_n(p; X)$ be the conjunction of all surviving rule and goal clauses. By definition, $(\mathfrak{A}_n, R) \models \psi$ if and only if $\Phi_n(p; X(R))$ is satisfiable as a propositional Horn formula in $p$. Define the iterative sequence $p^{(0)}, p^{(1)}, \dots, p^{(N)} \in \{0, 1\}^N$ by $p^{(0)}_{i, \overline{u}} := 0$ and, for $0 \le t < N$,
$$p^{(t+1)}_{i, \overline{u}}(X) := p^{(t)}_{i, \overline{u}}(X) \;\lor\; \bigvee_{\substack{\text{rule } (B_P, B_R) \to p_{i, \overline{u}}}} \Bigl(\bigwedge_{(\ell, \overline{v}) \in B_P} p^{(t)}_{\ell, \overline{v}}(X) \;\land\; \bigwedge_{(u, v) \in B_R} X_{u, v}\Bigr).$$
Since $p^{(t)}$ is componentwise non-decreasing in $t$ and there are $N$ variables, $p^{(t)}$ stabilizes by step $t = N$ to the **unique minimal model** $p^*(X) := p^{(N)}(X)$ of all rule clauses (every satisfying assignment of the rule clauses dominates $p^{(t)}$ by induction on $t$). Hence $\Phi_n(p; X)$ is unsatisfiable if and only if $p^*(X)$ violates at least one goal clause, i.e., if and only if
$$C_n(X) := \bigvee_{\substack{\text{goal } (B_P, B_R) \to \bot}} \Bigl(\bigwedge_{(\ell, \overline{v}) \in B_P} p^{(N)}_{\ell, \overline{v}}(X) \;\land\; \bigwedge_{(u, v) \in B_R} X_{u, v}\Bigr)$$
evaluates to $1$. By construction, $C_n(X)$ uses only $\land$, $\lor$, and constants $0, 1$ (`empty \lor = 0`, `empty \land = 1`), and has size $O(N \cdot (M + N) \cdot |C_{\max}|) = \mathrm{poly}(n)$. Substituting $X_{u, v} \leftarrow e_{\{u, v\}}$ for $u \neq v$ and $X_{u, u} \leftarrow 0$ preserves monotonicity and polynomial size. $\square$

**Corollary 2 (Extension to Open $\SDHORN[\tau_0]$ Formulae).** *If $\varphi(z_1, z_2) \in \SDHORN[\tau_0]$ defines a class $D$ on finite successor structures with non-empty binary teams $X \neq \emptyset$ (via $(\mathfrak{A}_n, \mathrm{rel}(X)) \in D \iff \mathfrak{A}_n \models_X \varphi$), then by `d-horn.tex` `L931–935` (`Lemma \ref{lemma1}` + `Lemma \ref{SDHORN_in_ESOHORN}`), there exists $n_0$ and an $R$-negative sentence $\psi \in \exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ equivalent to $\varphi$ for all $n \ge n_0$ and all non-empty $X \neq \emptyset$. By Lemma 1, for every $n \ge n_0$, a polynomial-size monotone circuit $C_n^{\mathrm{graph}}(e)$ computes $(\mathfrak{A}_n, R_G) \notin D$ for all non-empty graphs $G$ ($E(G) \neq \emptyset$).*

---

## 3. Explicit Downwards-Closed $\mathrm{P}$ Counterexample via Tardos (`1988`)

For $n \ge 2$ and $R \subseteq [n]^2$, let $G = G(R)$ have $m := |E(G)|$ edges ($0 \le m \le \binom{n}{2} < n^2/2$), and let $\vartheta(\overline{G})$ be the **Lovász theta number** of the complement graph $\overline{G}$. Recall two classical facts:
1. **Sandwich & monotonicity (Lovász `1979`):** $\omega(G) \le \vartheta(\overline{G}) \le \chi(G)$, where $\omega(G)$ is the clique number and $\chi(G)$ is the chromatic number. Moreover, $\vartheta(\overline{G}) = \max\{\mathbf{1}^T B \mathbf{1} : B \succeq 0,\, \mathrm{Tr}(B) = 1,\, B_{uv} = 0 \text{ for } u \neq v,\, \{u,v\} \notin E(G)\}$ is **monotone non-decreasing** under edge addition ($G \subseteq G' \implies \vartheta(\overline{G}) \le \vartheta(\overline{G'})$, since adding edges removes equality constraints).
2. **Deterministic polynomial-time approximation (Grötschel–Lovász–Schrijver `1981`, `1988`):** Using the ellipsoid method with precision parameter $\varepsilon = \frac{1}{2n^3}$ ($O(\log n)$ bits of accuracy), there is a deterministic polynomial-time algorithm computing a rational number $\tilde{\vartheta}(G)$ satisfying
   $$\bigl|\tilde{\vartheta}(G) - \vartheta(\overline{G})\bigr| < \frac{1}{2n^3}.$$

Define $s(n) := \lfloor n^{1/4} \rfloor$ (computable in $\mathrm{P}$ by integer binary search), and set
$$\psi_{\mathrm{T}}(G) := \tilde{\vartheta}(G) + \frac{|E(G)|}{n^2}.$$
Define the graph property $\mathcal{T}_n(G)$ and the class $D \subseteq \mathcal{O}[\tau_0 \cup \{R\}]$ by:
$$\mathcal{T}_n(G) \iff \psi_{\mathrm{T}}(G) \ge s(n) - \frac{1}{4}, \qquad D := \bigl\{ (\mathfrak{A}_n, R) \in \mathcal{O}[\tau_0 \cup \{R\}] : n \ge 2 \text{ and } \neg \mathcal{T}_n(G(R)) \bigr\}.$$

**Theorem 3 (Refutation of Open Question 2 in `arXiv:1210.3321v5`).**
1. *$D \in \mathrm{P}$.*
2. *$D$ is downwards closed with respect to $R$.*
3. *Neither any $R$-negative sentence $\psi \in \exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ nor any open formula $\varphi(z_1, z_2) \in \SDHORN[\tau_0]$ defines $D$ over $\mathcal{O}[\tau_0 \cup \{R\}]$ (nor even agrees with $D$ on all non-empty graphs for sufficiently large $n$).*

*Proof.*
1. **Polynomial-time decidability ($D \in \mathrm{P}$):** Given $(\mathfrak{A}_n, R)$, testing successor structure validity, extracting $G(R)$ and $|E(G(R))|$, computing $s(n) = \lfloor n^{1/4} \rfloor$, running the GLS ellipsoid algorithm to error $< \frac{1}{2n^3}$, and testing $\psi_{\mathrm{T}}(G(R)) < s(n) - \frac{1}{4}$ all run in deterministic polynomial time in $n$.
2. **Downwards closure in $R$:** Suppose $Q \subseteq R \subseteq [n]^2$ with $n \ge 2$. Then $G(Q) \subseteq G(R)$. If $G(Q) = G(R)$, then $\psi_{\mathrm{T}}(G(Q)) = \psi_{\mathrm{T}}(G(R))$. If $G(Q) \subsetneq G(R)$, then $|E(G(R))| - |E(G(Q))| \ge 1$ and $\vartheta(\overline{G(R)}) \ge \vartheta(\overline{G(Q)})$, so:
   $$\psi_{\mathrm{T}}(G(R)) - \psi_{\mathrm{T}}(G(Q)) \ge \bigl(\vartheta(\overline{G(R)}) - \vartheta(\overline{G(Q)})\bigr) - \frac{2}{2n^3} + \frac{1}{n^2} \ge \frac{n - 1}{n^3} > 0 \quad (n \ge 2).$$
   Thus $\mathcal{T}_n(G(R))$ is monotone non-decreasing in $R$, so its complement $D$ is downwards closed with respect to $R$.
3. **Clique / colorability sandwich:** For any simple graph $G$ on $n \ge 2$ vertices ($0 \le |E(G)| \le \frac{n(n-1)}{2} < \frac{n^2}{2}$):
   - If $\omega(G) \ge s(n)$, then $\vartheta(\overline{G}) \ge s(n)$, so
     $$\psi_{\mathrm{T}}(G) > s(n) - \frac{1}{2n^3} \ge s(n) - \frac{1}{16} > s(n) - \frac{1}{4},$$
     hence $\mathcal{T}_n(G) = \text{TRUE}$ and $(\mathfrak{A}_n, R_G) \notin D$.
   - If $\chi(G) \le s(n) - 1$, then $\vartheta(\overline{G}) \le s(n) - 1$, so
     $$\psi_{\mathrm{T}}(G) < (s(n) - 1) + \frac{1}{2n^3} + \frac{n(n-1)}{2n^2} \le s(n) - \frac{1}{2} - \frac{1}{2n} + \frac{1}{2n^3} < s(n) - \frac{1}{4},$$
     hence $\mathcal{T}_n(G) = \text{FALSE}$ and $(\mathfrak{A}_n, R_G) \in D$.
4. **Monotone circuit lower bound contradiction:** For all $n \ge 81$, $s(n) = \lfloor n^{1/4} \rfloor \ge 3$, and for all $n \ge 16{,}384$ we have $4 n^{1/4} (\log_2 n)^{2/3} \le n^{2/3}$, hence $s(n) \le \frac{1}{4}(n / \log_2 n)^{2/3}$ (which in fact already holds for all $n \ge 895$). Moreover, every $s(n)$-clique and every complete $(s(n)-1)$-partite graph on $n \ge s(n) \ge 3$ vertices has at least one edge ($R_G \neq \emptyset$). If $D$ were defined by an $R$-negative $\exists\text{SO-HORN}[\tau_0 \cup \{R\}]$ sentence $\psi$ (or, on non-empty $R$, by an open $\SDHORN[\tau_0]$ formula $\varphi(z_1, z_2)$), then by Lemma 1 (and Corollary 2) there would exist a family of polynomial-size monotone Boolean circuits $C_n^{\mathrm{graph}}(e)$ outputting $1$ on every $s(n)$-clique and $0$ on every complete $(s(n)-1)$-partite graph for all sufficiently large $n$. This contradicts **Alon–Boppana (`1987`) / Tardos (`1988`)**, which proves that any monotone circuit separating $s(n)$-cliques from $(s(n)-1)$-colorable graphs has superpolynomial size $\exp(\Omega(\sqrt{s(n)})) = \exp(\Omega(n^{1/8}))$ (in fact $n^{\Omega(n^{1/8})}$).

Hence $R$-negative $\exists\text{SO-HORN}$ and open $\SDHORN$ strictly fail to capture all downwards-closed $\mathrm{P}$ properties over finite successor structures, answering Open Question 2 of `arXiv:1210.3321v5` (`L965–966, L984`) in the negative. $\blacksquare$
