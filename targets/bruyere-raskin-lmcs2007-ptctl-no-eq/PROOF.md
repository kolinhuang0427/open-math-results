# Decidability of Equality-Free PTCTL Over One-Parametric-Clock Discrete-Timed Automata

**Answer: YES.** Over one-parametric-clock discrete-timed automata, the model-checking problem for equality-free `PTCTL` — where equality `$=$` is forbidden in all temporal operators $\exists \mathrm{U}_{\sim \alpha}$ and $\forall \mathrm{U}_{\sim \alpha}$, while all four inequalities $\{<, \le, >, \ge\}$ are permitted in **both** $\exists \mathrm{U}_{\sim \alpha}$ and $\forall \mathrm{U}_{\sim \alpha}$ — is **decidable**, and the parameter synthesis problem is effectively solvable in Presburger arithmetic.

This settles the open problem posed in Véronique Bruyère and Jean-François Raskin, *Real-Time Model-Checking: Parameters everywhere*, *Logical Methods in Computer Science* **3**(1:7), 2007, pp. 1–30 (`doi:10.2168/LMCS-3(1:7)2007`, `Zbl 1128.68052`, `arXiv:cs/0701138v2`), §5 p. 29, and resolves the fragment left open after Footnote 6 (p. 7).

---

## 1. Definitions and Notation (Following Bruyère–Raskin 2007)

We recall the exact definitions from §§2–3 of Bruyère–Raskin (2007) (hereafter BR07).

- **Parameters and linear terms (Notation 2.1, p. 3):** $\Theta$ is a fixed finite set of parameters; a parameter valuation is $v : \Theta \to \mathbb{N}$. A linear term is $\alpha = \sum_{i \in I} c_i \theta_i + c$ with $c_i, c \in \mathbb{N}$ and $\theta_i \in \Theta$, so $v(\alpha) \in \mathbb{N}$ for every valuation $v$. The unique parametric clock is $x$ (taking values in $\mathbb{N}$).
- **One-parametric-clock discrete-timed automaton (Def. 2.2, p. 4):** $A = (Q, E, L, I)$, where $Q$ is finite, $E \subseteq Q \times \{0, 1\} \times G \times 2^{\{x\}} \times Q$ is finite, $L : Q \to 2^\Sigma$ labels states with atomic propositions, and $I : Q \to G$ assigns invariants. A configuration is $(q, x) \in Q \times \mathbb{N}$. Under a valuation $v$, $A^v$ denotes the resulting one-clock discrete-timed automaton.
- **Transitions and runs (Def. 2.3, p. 4):** With time increment $\tau \in \{0, 1\}$, a transition $(q, x) \xrightarrow{\tau} (q', x')$ is allowed in $A^v$ iff:
  1. $x \models_v I(q)$ and $x' \models_v I(q')$;
  2. there is an edge $(q, \tau, g, r, q') \in E$ with $x + \tau \models_v g$, and $x' = 0$ if $r = \{x\}$, $x' = x + \tau$ if $r = \emptyset$.

  A *run* $\rho = (q_i, x_i)_{i \ge 0}$ of $A^v$ is an infinite sequence of transitions $(q_i, x_i) \xrightarrow{\tau_i} (q_{i+1}, x_{i+1})$ that is **non-Zeno**: $\sum_{i \ge 0} \tau_i = \infty$. Its cumulative duration at index $i$ is $D_\rho(q_i, x_i) := \sum_{0 \le j < i} \tau_j \in \mathbb{N}$ (so $D_\rho(q_0, x_0) = 0$). A finite run is a finite sequence of transitions with duration $D_\rho$ equal to the sum of its increments.
- **Syntax of `PTCTL` (Def. 2.4, p. 4) and `F-PTCTL` (Def. 3.1, p. 7):** A `PTCTL` formula is $f = Q_1 \theta_1 \cdots Q_k \theta_k\, \phi$ with $Q_j \in \{\exists, \forall\}$, $\{\theta_1, \dots, \theta_k\} \subseteq \Theta$, and quantifier-free body:
  $$\phi ::= \sigma \mid \alpha \sim \beta \mid \neg \phi \mid \phi \vee \phi \mid \exists \bigcirc \phi \mid \phi\, \exists \mathrm{U}_{\sim \alpha}\, \phi \mid \phi\, \forall \mathrm{U}_{\sim \alpha}\, \phi,$$
  where $\sigma \in \Sigma$ and ${\sim} \in \{=, <, \le, >, \ge\}$. We abbreviate $\exists \mathrm{U} := \exists \mathrm{U}_{\ge 0}$, $\forall \mathrm{U} := \forall \mathrm{U}_{\ge 0}$, $\exists \diamondsuit_{\sim \alpha} \phi := \top\, \exists \mathrm{U}_{\sim \alpha}\, \phi$, and $\exists \square \phi := \neg(\top\, \forall \mathrm{U}\, \neg \phi)$ (with $\top := \sigma \vee \neg \sigma$ or $0 = 0$). Let `PTCTL`$_{{\neq}}$ denote the equality-free fragment (all ${\sim} \in \{<, \le, >, \ge\}$ allowed in both $\exists \mathrm{U}_{\sim \alpha}$ and $\forall \mathrm{U}_{\sim \alpha}$), and `QF-PTCTL`$_{{\neq}}$ its quantifier-free subfragment. The fragment `F-PTCTL` (Def. 3.1) additionally forbids $>, \ge$ in $\forall \mathrm{U}_{\sim \alpha}$.
  *(Note: Footnote 6 on p. 7 explains that the preliminary version of BR07 attempted to include $\phi\, \forall \mathrm{U}_{>\alpha}\, \phi$ [sic] and $\phi\, \forall \mathrm{U}_{\ge\alpha}\, \phi$ [sic], but contained a mistake in the decidability proof.)*
- **Semantics (Def. 2.5, p. 5):** For a configuration $(q, x)$ and valuation $v$:
  - $(q, x) \models_v \sigma$ iff there exists a run $\rho$ from $(q, x)$ and $\sigma \in L(q)$;
  - $(q, x) \models_v \alpha \sim \beta$ iff there exists a run $\rho$ from $(q, x)$ and $v(\alpha) \sim v(\beta)$;
  - $\neg, \vee$ are classical Boolean connectives;
  - $(q, x) \models_v \exists \bigcirc \phi$ iff there exists a run $\rho = (q_i, x_i)_{i \ge 0}$ from $(q, x)$ with $(q_1, x_1) \models_v \phi$;
  - $(q, x) \models_v \phi\, \exists \mathrm{U}_{\sim \alpha}\, \psi$ iff there exists a run $\rho = (q_i, x_i)_{i \ge 0}$ from $(q, x)$ and $i \ge 0$ such that $D_\rho(q_i, x_i) \sim v(\alpha)$, $(q_i, x_i) \models_v \psi$, and $(q_j, x_j) \models_v \phi$ for all $0 \le j < i$;
  - $(q, x) \models_v \phi\, \forall \mathrm{U}_{\sim \alpha}\, \psi$ iff for every run $\rho = (q_i, x_i)_{i \ge 0}$ from $(q, x)$, there exists $i \ge 0$ such that $D_\rho(q_i, x_i) \sim v(\alpha)$, $(q_i, x_i) \models_v \psi$, and $(q_j, x_j) \models_v \phi$ for all $0 \le j < i$;
  - Quantifiers $\exists \theta, \forall \theta$ range over $\mathbb{N}$.
  *(Note the zero-run convention enforced by Def. 2.5 and its footnote 4: if no non-Zeno run starts at $(q, x)$, then $\sigma$, $\alpha \sim \beta$, $\exists \bigcirc \phi$, $\phi\, \exists \mathrm{U}_{\sim \alpha}\, \psi$, and $\exists \square \phi$ are all **false**, while $\phi\, \forall \mathrm{U}_{\sim \alpha}\, \psi$ is **vacuously true** and $\neg(\phi\, \forall \mathrm{U}_{\sim \alpha}\, \psi)$ is **false**.)*
- **Extended guards $B_{x, \Theta}$ (Notation 3.6, p. 10):** Comparison symbols inside automata are extended to $\{=, <, \le, >, \ge, \equiv_{a, \le}, \equiv_{a, \ge}\}$ ($a \in \mathbb{N}_+$), where $z \equiv_{a, \le} z'$ means $z \equiv z' \pmod a \land z \le z'$ and $z \equiv_{a, \ge} z'$ means $z \equiv z' \pmod a \land z \ge z'$, and linear terms inside $B_{x, \Theta}$ may carry constants in $\mathbb{Z}$. $B_{x, \Theta}$ is the set of Boolean combinations of $x$-atoms ($x \sim \alpha$) and $\theta$-atoms ($\alpha \sim \beta$). By Lemma 3.7 (p. 10), every formula in $B_{x, \Theta}$ is an effective Presburger formula.

---

## 2. Exact Elimination of $\forall \mathrm{U}_{>\alpha}$ and $\forall \mathrm{U}_{\ge \alpha}$

Introduce the one-tick existential next operator $\exists \bigcirc_{\tau=1}$ with semantics:
$$(q, x) \models_v \exists \bigcirc_{\tau=1} \theta \iff \exists \text{ run } \rho = (q_i, x_i)_{i \ge 0} \text{ in } A^v \text{ with } (q_0, x_0) = (q, x),\; \tau_0 = 1,\; \text{and } (q_1, x_1) \models_v \theta.$$
Given formulas $\phi, \psi$ of `QF-PTCTL`$_{{\neq}}$, abbreviate:
$$\chi(\phi, \psi) := (\exists \square\, \neg \psi) \;\vee\; \bigl((\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi)\bigr).$$
Observe that $\exists \square$ and $\exists \mathrm{U} = \exists \mathrm{U}_{\ge 0}$ already lie inside `QF-F-PTCTL` (using only the $\exists \square$ and $\exists \mathrm{U}_{\ge 0}$ clauses of BR07 Theorem 3.8).

**Lemma 1 (Exact Elimination).** *For every one-parametric-clock discrete-timed automaton $A$, every valuation $v : \Theta \to \mathbb{N}$, every configuration $(q, x)$ of $A^v$, every linear term $\alpha$ (with coefficients and constant in $\mathbb{N}$), and all `QF-PTCTL`$_{{\neq}}$ formulas $\phi, \psi$:*
1. *(Strict lower bound)*
   $$(q, x) \models_v \phi\, \forall \mathrm{U}_{>\alpha}\, \psi \iff (q, x) \models_v \phi\, \forall \mathrm{U}_{\ge \alpha + 1}\, \psi.$$
2. *(Boundary $v(\alpha) = 0$)* If $v(\alpha) = 0$, then
   $$(q, x) \models_v \neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi) \iff (q, x) \models_v \chi(\phi, \psi).$$
3. *(Positive lower bound $v(\alpha) \ge 1$)* If $v(\alpha) \ge 1$, then
   $$(q, x) \models_v \neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi) \iff (q, x) \models_v \bigl(\exists \diamondsuit_{<\alpha}\, (\neg \phi)\bigr) \;\vee\; \bigl(\exists \diamondsuit_{<\alpha}\, (\exists \bigcirc_{\tau=1}\, \chi(\phi, \psi))\bigr).$$

*Note on the formula syntax.* In item (1), $\alpha + 1$ is a valid linear term under Notation 2.1 (adding $1 \in \mathbb{N}$ to the constant term of $\alpha$). In item (3), $\exists \diamondsuit_{<\alpha} \theta = \top\, \exists \mathrm{U}_{<\alpha}\, \theta$ uses only strict inequality $<$. No equality subscript appears in any temporal operator.

**Proof.**

*Item (1).* Both $D_\rho(q_i, x_i)$ and $v(\alpha)$ belong to $\mathbb{N}$, so for every run $\rho$ and every index $i \ge 0$, $D_\rho(q_i, x_i) > v(\alpha) \iff D_\rho(q_i, x_i) \ge v(\alpha) + 1 = v(\alpha + 1)$.

*Item (2).* Write $c = v(\alpha) = 0$, so $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ is $\phi\, \forall \mathrm{U}\, \psi$.
- If no run starts at $(q, x)$, then $\phi\, \forall \mathrm{U}\, \psi$ holds vacuously, so the LHS is false. Both disjuncts of $\chi(\phi, \psi)$ require a run starting at $(q, x)$ (as $\exists \square \neg \psi = \neg(\top\, \forall \mathrm{U}\, \psi)$ is false when no run exists, and $\exists \mathrm{U}$ requires a run), so the RHS is also false.
- Suppose at least one run starts at $(q, x)$. Then $(q, x) \models_v \neg(\phi\, \forall \mathrm{U}\, \psi)$ iff there exists a run $\rho = (q_i, x_i)_{i \ge 0}$ from $(q, x)$ such that for every $i \ge 0$, either $(q_i, x_i) \models_v \neg \psi$ or there exists $j < i$ with $(q_j, x_j) \models_v \neg \phi$.
  - **($\Rightarrow$):** If $(q_i, x_i) \models_v \neg \psi$ for all $i \ge 0$, then $\rho$ witnesses $\exists \square\, \neg \psi$. Otherwise let $i^* \ge 0$ be the least index with $(q_{i^*}, x_{i^*}) \models_v \psi$. By assumption, there exists $0 \le j < i^*$ with $(q_j, x_j) \models_v \neg \phi$ (in particular $i^* \ge 1$). By minimality of $i^*$, $(q_k, x_k) \models_v \neg \psi$ for every $0 \le k \le j$ (and in particular $(q_j, x_j) \models_v \neg \phi \land \neg \psi$). Since $D_\rho(q_j, x_j) \ge 0$, $\rho$ witnesses $(\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi)$.
  - **($\Leftarrow$):** If $\rho$ witnesses $\exists \square\, \neg \psi$, no index satisfies $\psi$, so $\rho$ violates $\phi\, \mathrm{U}\, \psi$. If $\rho$ witnesses $(\neg \psi)\, \exists \mathrm{U}\, (\neg \phi \land \neg \psi)$ at index $j \ge 0$, then $(q_k, x_k) \models_v \neg \psi$ for all $0 \le k \le j$ (since $k < j$ gives $\neg \psi$ and $k = j$ gives $\neg \phi \land \neg \psi$), while every $i > j$ has index $j < i$ with $(q_j, x_j) \models_v \neg \phi$; thus $\rho$ violates $\phi\, \mathrm{U}\, \psi$.

*Item (3).* Write $c := v(\alpha) \ge 1$.
- **Zero-run case:** If no run starts at $(q, x)$, then $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ is vacuously true, so the LHS is false. Both disjuncts of the RHS are of the form $\exists \diamondsuit_{<\alpha} (\cdots)$, which require a run starting at $(q, x)$, so the RHS is also false.
- **($\Rightarrow$):** Assume there exists a run $\rho = (q_i, x_i)_{i \ge 0}$ in $A^v$ with $(q_0, x_0) = (q, x)$ violating $\phi\, \mathrm{U}_{\ge c}\, \psi$; that is, for every $i \ge 0$ with $D_\rho(q_i, x_i) \ge c$, either $(q_i, x_i) \models_v \neg \psi$ or there exists $j < i$ with $(q_j, x_j) \models_v \neg \phi$.
  - *Case A:* There exists $k \ge 0$ with $D_\rho(q_k, x_k) < c$ and $(q_k, x_k) \models_v \neg \phi$. (This includes the boundary $k = 0$, since $D_\rho(q_0, x_0) = 0 < 1 \le c$.) Then $\rho$ directly witnesses $\exists \diamondsuit_{<\alpha} (\neg \phi)$ at index $k$.
  - *Case B:* For every $k \ge 0$ with $D_\rho(q_k, x_k) < c$, we have $(q_k, x_k) \models_v \phi$. Since $D_\rho(q_0, x_0) = 0 < c$, $\sum_{j \ge 0} \tau_j = \infty$ (non-Zenoness), and every increment satisfies $\tau_j \in \{0, 1\}$, the cumulative duration $D_\rho$ increases by at most $1$ per step and eventually reaches $\ge c$. Hence there exists a **unique** index $m \ge 1$ such that
    $$D_\rho(q_{m-1}, x_{m-1}) = c - 1 < c, \qquad \tau_{m-1} = 1, \qquad D_\rho(q_m, x_m) = c.$$
    Consider the suffix $\rho' := (q_{m + r}, x_{m + r})_{r \ge 0}$. Because $\rho$ is a valid non-Zeno run and removing finitely many transitions preserves $\sum_{r \ge 0} \tau_{m+r} = \infty$, $\rho'$ is a valid non-Zeno run of $A^v$ starting at $(q_m, x_m)$. Moreover, we claim $\rho'$ violates $\phi\, \mathrm{U}\, \psi$: for any $r \ge 0$, index $i := m + r$ satisfies $D_\rho(q_i, x_i) \ge D_\rho(q_m, x_m) = c$, so either $(q_{m+r}, x_{m+r}) \models_v \neg \psi$, or there exists $j < m + r$ with $(q_j, x_j) \models_v \neg \phi$; in the latter case, every $k < m$ satisfies $D_\rho(q_k, x_k) \le D_\rho(q_{m-1}, x_{m-1}) = c - 1 < c$ and therefore $(q_k, x_k) \models_v \phi$ by Case B, forcing $j \ge m$, i.e., $j = m + j'$ with $0 \le j' < r$ and $(q_{m+j'}, x_{m+j'}) \models_v \neg \phi$. By Item (2), $(q_m, x_m) \models_v \chi(\phi, \psi)$. Since $\tau_{m-1} = 1$ and $\rho'$ is a non-Zeno run witnessing $\chi(\phi, \psi)$, the suffix $(q_{m-1+r}, x_{m-1+r})_{r \ge 0}$ shows $(q_{m-1}, x_{m-1}) \models_v \exists \bigcirc_{\tau=1} \chi(\phi, \psi)$. Finally, because $D_\rho(q_{m-1}, x_{m-1}) = c - 1 < c$, $\rho$ witnesses $\exists \diamondsuit_{<\alpha}(\exists \bigcirc_{\tau=1} \chi(\phi, \psi))$ at index $m - 1$.
- **($\Leftarrow$):**
  - *Disjunct 1:* Suppose $\rho$ is a run from $(q, x)$ with some $k \ge 0$ such that $D_\rho(q_k, x_k) < c$ and $(q_k, x_k) \models_v \neg \phi$. For every $i \ge 0$ with $D_\rho(q_i, x_i) \ge c$, monotonicity of $D_\rho$ forces $k < i$, so $(q_k, x_k) \models_v \neg \phi$ witnesses that $\rho$ fails $\phi\, \mathrm{U}_{\ge c}\, \psi$.
  - *Disjunct 2:* Suppose $\rho = (q_i, x_i)_{i \ge 0}$ is a run from $(q, x)$ and $p \ge 0$ satisfies $D_\rho(q_p, x_p) < c$ (so $D_\rho(q_p, x_p) \le c - 1$) and $(q_p, x_p) \models_v \exists \bigcirc_{\tau=1} \chi(\phi, \psi)$. By definition of $\exists \bigcirc_{\tau=1}$, there is a run $\sigma = (s_r, y_r)_{r \ge 0}$ in $A^v$ with $(s_0, y_0) = (q_p, x_p)$, transition increment $\tau_0^\sigma = 1$ from $(s_0, y_0)$ to $(s_1, y_1)$, and $(s_1, y_1) \models_v \chi(\phi, \psi)$. Because transitions of $A^v$ depend only on the current configuration (Def. 2.3), splicing the finite prefix $(q_0, x_0) \xrightarrow{\tau_0} \cdots \xrightarrow{\tau_{p-1}} (q_p, x_p) = (s_0, y_0)$ with the non-Zeno run $\sigma$ produces a valid non-Zeno run $\widehat{\eta} = (\widehat{q}_i, \widehat{x}_i)_{i \ge 0}$ in $A^v$ starting at $(q, x)$ (with $(\widehat{q}_i, \widehat{x}_i) = (q_i, x_i)$ for $0 \le i \le p$ and $(\widehat{q}_{p+r}, \widehat{x}_{p+r}) = (s_r, y_r)$ for all $r \ge 0$; note that $\sum \tau_j^{\widehat{\eta}} \ge \sum \tau_j^\sigma = \infty$).

    Consider the duration of $\widehat{\eta}$ at index $p + 1$:
    $$D_{\widehat{\eta}}(\widehat{q}_{p+1}, \widehat{x}_{p+1}) = D_\rho(q_p, x_p) + \tau_0^\sigma = D_\rho(q_p, x_p) + 1 \le (c - 1) + 1 = c.$$
    Moreover, for every $i \le p$, $D_{\widehat{\eta}}(\widehat{q}_i, \widehat{x}_i) \le D_\rho(q_p, x_p) \le c - 1 < c$. Therefore **every** index $i \ge 0$ with $D_{\widehat{\eta}}(\widehat{q}_i, \widehat{x}_i) \ge c$ satisfies $i \ge p + 1$, so $(\widehat{q}_i, \widehat{x}_i) = (s_{i-p}, y_{i-p})$ lies on the suffix $\sigma' := (s_{1+t}, y_{1+t})_{t \ge 0}$ starting at $(s_1, y_1)$.

    Because $(s_1, y_1) \models_v \chi(\phi, \psi)$, Item (2) provides a non-Zeno run $\sigma'' = (u_t, z_t)_{t \ge 0}$ starting at $(s_1, y_1)$ that violates $\phi\, \mathrm{U}\, \psi$. Replace $\sigma'$ in $\widehat{\eta}$ by $\sigma''$, forming the valid non-Zeno run $\eta = (\eta_i)_{i \ge 0}$ from $(q, x)$ with $\eta_i = \widehat{\eta}_i$ for $0 \le i \le p$ and $\eta_{p+1+t} = (u_t, z_t)$ for all $t \ge 0$. (Again $D_\eta(\eta_i) \le c - 1 < c$ for all $i \le p$, and $\eta$ is non-Zeno because $\sigma''$ is non-Zeno.) For every $i \ge 0$ with $D_\eta(\eta_i) \ge c$, we have $i = p + 1 + t$ for some $t \ge 0$. Since $\sigma''$ violates $\phi\, \mathrm{U}\, \psi$, either $(u_t, z_t) \models_v \neg \psi$ (so $\eta_i \models_v \neg \psi$), or there exists $0 \le t' < t$ with $(u_{t'}, z_{t'}) \models_v \neg \phi$ (so $j := p + 1 + t' < i$ satisfies $\eta_j \models_v \neg \phi$). Hence $\eta$ violates $\phi\, \mathrm{U}_{\ge c}\, \psi$, proving $(q, x) \models_v \neg(\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi)$. $\square$

*Remark (why naive $\exists \diamondsuit_{\le \alpha}$ fails, and why $\exists \bigcirc_{\tau=1}$ is essential).* One might attempt to replace $\exists \diamondsuit_{<\alpha}(\exists \bigcirc_{\tau=1} \chi)$ by $\exists \diamondsuit_{\le \alpha} \chi$. This is **false** in discrete time with zero-time transitions: consider a chain $(q_0, 0) \xrightarrow{1} (q_1, 1) \xrightarrow{0} (q_2, 1) \xrightarrow{0} (q_3, 1)$ with a $\tau = 1$ self-loop at $q_3$, where $\phi$ holds on $\{q_0, q_1, q_2\}$ and $\psi$ holds on $\{q_1, q_2\}$ (so $\neg \phi \land \neg \psi$ holds at $q_3$). At duration $\alpha = 1$, every run satisfies $\phi\, \forall \mathrm{U}_{\ge 1}\, \psi$ (witnessed immediately at $(q_1, 1)$), yet $\exists \diamondsuit_{\le 1} \chi$ holds because $(q_3, 1)$ also has duration $1$ and satisfies $\exists \square \neg \psi$! Requiring $\tau = 1$ in $\exists \bigcirc_{\tau=1} \chi$ forces entry at the **first** configuration of duration $d \le c$ (never skipping past an earlier $\psi$ at duration $d$), while allowing $d < c$ is harmless because any $\chi$-violation starting at $d < c$ still forces every $i$ with duration $\ge c$ to lie strictly inside the violating suffix $\sigma''$.

*Remark (deadlocked and Zeno non-root states).* A state $(q', x')$ from which no non-Zeno run starts satisfies $\neg \phi$ vacuously, yet can never appear on any non-Zeno run from $(q, x)$; thus both $\exists \diamondsuit_{<\alpha}(\neg \phi)$ and $\exists \bigcirc_{\tau=1} \chi$ correctly exclude it via $\mathrm{Run}_{\overline{q'}}$.

---

## 3. Presburger Translation and Audit of BR07 §3.2 & §4

**Theorem 2 (Extension of BR07 Theorem 3.8 to `QF-PTCTL`$_{{\neq}}$).** *Let $A = (Q, E, L, I)$ be a one-parametric-clock discrete-timed automaton (with guards and invariants in $B_{x, \Theta}$), $q \in Q$, and $\phi$ a `QF-PTCTL`$_{{\neq}}$ formula. Then one can effectively construct a $B_{x, \Theta}$ formula $\Delta_{q, \phi}(x, \Theta)$ with free variables $x$ and $\Theta$ such that for every valuation $v : \Theta \to \mathbb{N}$ and every clock value $x_0 \in \mathbb{N}$,*
$$(q, x_0) \models_v \phi \iff \Delta_{q, \phi}(x_0, v(\Theta)) \text{ holds.}$$

**Proof.** We proceed by structural induction on $\phi$ (measured by nesting depth of temporal operators, with $\phi\, \forall \mathrm{U}_{>\alpha}\, \psi$ counted above $\phi\, \forall \mathrm{U}_{\ge \alpha+1}\, \psi$, and $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ counted above $\phi$ and $\psi$).

1. **Base cases and `F-PTCTL` connectives ($\sigma$, $\alpha \sim \beta$, $\neg$, $\vee$, $\exists \bigcirc$, $\exists \square$, $\exists \mathrm{U}_{<, \le, >, \ge}$, $\forall \mathrm{U}_{<, \le}$, $\forall \mathrm{U}_{\ge 0}$):** Given by BR07 Theorem 3.8 (pp. 11–13), Propositions 3.9–3.10 (p. 11, proved p. 28), and §4 — incorporating the four explicit minor corrections documented in §3.1 below. In particular, for $\exists \bigcirc \psi$, for each edge $e = (q, \tau, g, r, q') \in E$, we form the automaton $A_{\overline{q'}, \psi}$ by adding a fresh copy $\overline{q'}$ of $q'$ with $L(\overline{q'}) = L(q')$, $I(\overline{q'}) = I(q') \land \Delta_{q', \psi}(x, \Theta)$, and a copy $(\overline{q'}, \tau', g', r', p)$ of every edge $(q', \tau', g', r', p) \in E$ leaving $q'$ (redirecting even self-loops from $\overline{q'}$ to the original $q'$, so $\Delta_{q', \psi}$ is enforced strictly at the first step of the suffix run). Applying Proposition 3.9 gives $\mathrm{Run}_{\overline{q'}}(x, \Theta) \in B_{x, \Theta}$, and we set:
   $$\Delta_{q, \exists \bigcirc \psi}(x, \Theta) := \bigvee_{(q, \tau, g, \{x\}, q') \in E} \bigl(I(q)(x, \Theta) \land g(x + \tau, \Theta) \land \mathrm{Run}_{\overline{q'}}(0, \Theta)\bigr)$$
   $$\quad \vee\; \bigvee_{(q, \tau, g, \emptyset, q') \in E} \bigl(I(q)(x, \Theta) \land g(x + \tau, \Theta) \land \mathrm{Run}_{\overline{q'}}(x + \tau, \Theta)\bigr).$$
   Notice that substituting $x + \tau$ ($\tau \in \{0, 1\}$) into any $B_{x, \Theta}$ formula keeps it inside $B_{x, \Theta}$ because Notation 3.6 permits integer constants in $\mathbb{Z}$ (e.g., $(x + 1) \sim \alpha \iff x \sim \alpha - 1$, and $(x + 1) \equiv_{a, \le} \alpha \iff x \equiv_{a, \le} \alpha - 1$).

2. **One-tick next $\exists \bigcirc_{\tau=1} \theta$ (given $\Delta_{p, \theta} \in B_{x, \Theta}$ for all $p \in Q$):** Restrict the disjunction above to edges with $\tau = 1$:
   $$\Delta_{q, \exists \bigcirc_{\tau=1} \theta}(x, \Theta) := \bigvee_{(q, 1, g, \{x\}, q') \in E} \bigl(I(q)(x, \Theta) \land g(x + 1, \Theta) \land \mathrm{Run}_{\overline{q'}}(0, \Theta)\bigr)$$
   $$\quad \vee\; \bigvee_{(q, 1, g, \emptyset, q') \in E} \bigl(I(q)(x, \Theta) \land g(x + 1, \Theta) \land \mathrm{Run}_{\overline{q'}}(x + 1, \Theta)\bigr).$$
   By Def. 2.3 and Proposition 3.9, $\Delta_{q, \exists \bigcirc_{\tau=1} \theta}(x_0, v(\Theta))$ holds iff there exists an edge $(q, 1, g, r, q') \in E$ such that $x_0 \models_v I(q)$, $x_0 + 1 \models_v g$, and the resulting target $(q', x'_0)$ satisfies $x'_0 \models_v I(q')$, $(q', x'_0) \models_v \theta$, and starts a non-Zeno run in $A^v$ — which is precisely $(q, x_0) \models_v \exists \bigcirc_{\tau=1} \theta$. Note that any edge leading to a deadlocked or Zeno-only configuration $(q', x'_0)$ is rejected by $\mathrm{Run}_{\overline{q'}}$, and any self-loop $(q', 1, g, r, q')$ is handled faithfully because $\overline{q'}$ transitions back into the original state $q'$. Moreover $\Delta_{q, \exists \bigcirc_{\tau=1} \theta} \in B_{x, \Theta}$.

3. **Case $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$:** By induction hypothesis, $\Delta_{p, \phi}, \Delta_{p, \psi} \in B_{x, \Theta}$ are effectively constructed for all $p \in Q$.
   - Using the $\exists \square$ and $\exists \mathrm{U}_{\ge 0}$ clauses of BR07 Theorem 3.8 (applied to $\Delta_{p, \neg \psi} = \neg \Delta_{p, \psi}$ and $\Delta_{p, \neg \phi \land \neg \psi} = \neg \Delta_{p, \phi} \land \neg \Delta_{p, \psi}$ — which are valid $B_{x, \Theta}$ state-invariant augmentations because $B_{x, \Theta}$ is closed under Boolean operations), construct $\Delta_{p, \chi} \in B_{x, \Theta}$ for all $p \in Q$.
   - Using Step (2), construct $\Delta_{p, \exists \bigcirc_{\tau=1} \chi} \in B_{x, \Theta}$ for all $p \in Q$.
   - Using the $\exists \mathrm{U}_{<\alpha}$ clause of BR07 Theorem 3.8 (with $\top = (0 = 0)$ and augmented target invariants $\Delta_{p, \neg \phi}$ resp. $\Delta_{p, \exists \bigcirc_{\tau=1} \chi}$, invoking Proposition 3.10 solely for strict `<`), construct $\Delta_{q, \exists \diamondsuit_{<\alpha}(\neg \phi)} \in B_{x, \Theta}$ and $\Delta_{q, \exists \diamondsuit_{<\alpha}(\exists \bigcirc_{\tau=1} \chi)} \in B_{x, \Theta}$.
   - Define:
     $$\Delta_{q, \phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi}(x, \Theta) := \neg \Bigl( \bigl((\alpha = 0) \land \Delta_{q, \chi}(x, \Theta)\bigr) \;\vee\; \bigl((\alpha \ge 1) \land \bigl(\Delta_{q, \exists \diamondsuit_{<\alpha}(\neg \phi)}(x, \Theta) \lor \Delta_{q, \exists \diamondsuit_{<\alpha}(\exists \bigcirc_{\tau=1} \chi)}(x, \Theta)\bigr)\bigr) \Bigr).$$
   Since $\alpha = 0$ and $\alpha \ge 1$ are valid $\theta$-atoms in $B_{x, \Theta}$, we have $\Delta_{q, \phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi} \in B_{x, \Theta}$, and because $v(\alpha) \in \mathbb{N}$ partitions into $v(\alpha) = 0$ and $v(\alpha) \ge 1$, Lemma 1(2)–(3) yields exact equivalence for all $v$ and $x_0$.

4. **Case $\phi\, \forall \mathrm{U}_{>\alpha}\, \psi$:** By Lemma 1(1), set $\Delta_{q, \phi\, \forall \mathrm{U}_{>\alpha}\, \psi} := \Delta_{q, \phi\, \forall \mathrm{U}_{\ge \alpha+1}\, \psi} \in B_{x, \Theta}$ (noting $\alpha + 1$ has coefficients and constant in $\mathbb{N}$). $\square$

### 3.1 Minor Editorial Corrections to BR07 §3.2 & §4

While verifying that BR07's cited `F-PTCTL` machinery (Lemma 3.7, Theorem 3.8, Propositions 3.9–3.10, and §4 Propositions 4.2, 4.4, 4.6 and Lemmas 4.8–4.12) applies rigorously without hidden gaps, we identify and repair five minor editorial slips in BR07 (plus one signed-constant remark for $t \equiv_{a, \ge} \alpha$):

1. **Missing guard in $\exists \bigcirc \psi$ (BR07 p. 12):** The displayed formula for $\Delta_{q, \exists \bigcirc \psi}(x, \Theta)$ omits the edge guard $\land g(x + \tau, \Theta)$ required by Def. 2.3(2). Restored explicitly in Step (1)–(2) of Theorem 2 above.
2. **Signed residue atoms $\equiv_{a, \ge}$ (BR07 Prop. 4.4 p. 17, Lemma 4.12 p. 27):** BR07 writes $\alpha \equiv_{a, \ge} b$ (p. 17) and $\beta' - x \equiv_{a, \ge} b$, $\alpha \equiv_{a, \ge} c$ (p. 27) to record congruence modulo $a$. Because $B_{x, \Theta}$ allows constants in $\mathbb{Z}$ (Notation 3.6), a linear term $z$ can be negative under some valuations $v$, making $z \equiv_{a, \ge} b$ false even when $z \equiv b \pmod a$. Replacing every such congruence atom by $(z \equiv_{a, \ge} b) \lor (z \equiv_{a, \le} b)$ (still in $B_{x, \Theta}$) restores exactness for all $z \in \mathbb{Z}$.
3. **Missing non-negativity guard on durations (BR07 Lemmas 4.8–4.12, pp. 25–27):** For $\lambda_t^i$ of the form $t = \alpha$ (resp. $t = \alpha - x$), equations (4.14)–(4.15) and the corresponding cases of Lemma 4.12 omit the explicit guard $\alpha \ge 0$ (resp. $\alpha - x \ge 0$) needed when $\mathbb{Z}$ constants occur so that $t \in \mathbb{N}$ is a genuine run duration. Adding $\land (\alpha \ge 0)$ (resp. $\land (\alpha - x \ge 0)$) restores exactness. Similarly, if $\lambda_t^i$ is $t \equiv_{a, \ge} \alpha$ (resp. $\alpha - x$) and the term can take negative values, splitting on $\alpha \ge 0$ vs. $\alpha < 0$ (when $\alpha < 0$, the least nonnegative $t \equiv \alpha \pmod a$ is the unique $r \in \{0, \dots, a - 1\}$ with $(\alpha \equiv_{a, \le} r) \lor (\alpha \equiv_{a, \ge} r)$, i.e., replacing $\alpha$ by $r$) preserves exactness in $B_{x, \Theta}$.
4. **Reset-state cycle justification for $K^+$ (BR07 Lemma 4.10, p. 26):** The clause $\mathrm{NonZeno}_{K^+}(\Theta) = \mathrm{NonNull}_K(\Theta)$ relies on every $K^+$ subexpression in $\mathrm{Rat}_{B_R}(\cdot, +)$ arising from a cycle starting and ending at the **same** reset-state $p \in Q_R$ (so clock value $x = 0$ holds at both endpoints and any positive-duration run in $K$ may be repeated indefinitely to form a valid non-Zeno run). All other clauses of Propositions 3.9–3.10 (including $\mathrm{NonZeno}_{L_i}$ requiring $\lambda_\le^i = \top$) follow directly.
5. **Missing emptiness guard in $\mathrm{Max}_{K^+}$ (BR07 Lemma 4.12, p. 28):** For $K_i = K^+$, BR07 writes $\mathrm{Max}_{K_i}(t, \Theta) = ((t = \infty) \land \mathrm{NonNull}_K(\Theta)) \lor ((t = 0) \land \neg \mathrm{NonNull}_K(\Theta))$. When $K$ contains no valid runs ($\neg \mathrm{NonEmpty}_K(\Theta)$), $\neg \mathrm{NonNull}_K(\Theta)$ holds and falsely yields maximum duration $t = 0$. Adding $\mathrm{NonEmpty}_K(\Theta) \land$ to the second disjunct — giving $((t = \infty) \land \mathrm{NonNull}_K(\Theta)) \lor ((t = 0) \land \mathrm{NonEmpty}_K(\Theta) \land \neg \mathrm{NonNull}_K(\Theta))$ — restores exactness (note that $\mathrm{NonEmpty}_K(\Theta) \in B_{x, \Theta}$ is already constructed in Lemma 4.8).

*(Notice also in BR07 Lemma 3.7, p. 10: $\neg(z \equiv_{a, \le} z') \iff (z > z') \lor \bigvee_{0 < b < a} (z + b \equiv_{a, \le} z')$ is exact since for $z \le z'$, writing $z' - z = qa + r$ with $0 \le r < a$ gives $r \in \{1, \dots, a-1\}$ iff $z \not\equiv z' \pmod a$; and symmetrically for $\neg(z \equiv_{a, \ge} z')$.)*

---

## 4. Main Corollary: Decidability and Parameter Synthesis

**Corollary 3 (Answer to BR07 §5, p. 29).** *For every one-parametric-clock discrete-timed automaton $A$, every configuration $(q, x_0)$, and every equality-free `PTCTL` formula $f = Q_1 \theta_1 \cdots Q_k \theta_k\, \phi$:*
1. *(Model checking)* *If $f$ has no free parameters (and $A$ contains only those parameters bound by $Q_1 \cdots Q_k$), whether $(q, x_0) \models f$ holds is **decidable**.*
2. *(Parameter synthesis)* *More generally, the set $\{v : \Theta_f \to \mathbb{N} \mid (q, x_0) \models_v f\}$ is effectively definable by a Presburger arithmetic formula (hence semilinear and computable).*

**Proof.** By Theorem 2, effectively construct $\Delta_{q, \phi}(x, \Theta) \in B_{x, \Theta}$. By BR07 Lemma 3.7 (p. 10), $\Delta_{q, \phi}(x_0, \Theta)$ is effectively equivalent to a Presburger formula $\Psi(\Theta)$. Prepending the quantifier block $Q_1 \theta_1 \cdots Q_k \theta_k$ (ranging over $\mathbb{N}$) yields a Presburger formula
$$\Phi_f := Q_1 \theta_1 \cdots Q_k \theta_k\, \Psi(\Theta)$$
defining the exact set of satisfying valuations $v$ (item 2). When $f$ has no free parameters, $\Phi_f$ is a Presburger sentence, whose truth is decidable (item 1). $\square$

---

## 5. Verification Summary

The pure-integer, AST-audited script [verify.py](verify.py) (imports only `ast` and `sys`; arithmetic restricted to `+`, `-`, `*` with zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations; single `open` inside `ast_self_audit`) ran with exit status `0` via `.venv/bin/python -B -W error -u targets/bruyere-raskin-lmcs2007-ptctl-no-eq/verify.py`, producing:

```text
AST_SELF_AUDIT=PASS nodes=4563
CLEAN_BR07_PTCTL_NO_EQ_OK pta_div=11808 zero_chain=102400 rand_graphs=5000 dead_zeno=8 nested=18 neg_witnesses=True signed_cong=294
ALL_CHECKS_PASSED
```

Specifically, it verifies:
1. AST self-audit of [verify.py](verify.py);
2. **BR07 Fig. 2 divisibility automaton $A_{z \mid z'}$** (plus dead state with no non-Zeno run) across $z \in \{1..4\}, z' \in \{0..6\}$ and $16$ proposition pairs (`11,808` configuration checks): exact match between product-automaton semantics of $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ and the Lemma 1 reduction;
3. **Zero-time chain at duration $\alpha$ with branching** across all $32 \times 32$ proposition pairs on $5$ states and $\alpha \in \{0..3\}$ (`102,400` configuration checks): exact match;
4. **5,000 deterministic-LCG random branching discrete-timed graphs** ($n \in \{2..6\}$, $\tau \in \{0, 1\}$, $\alpha \in \{0..4\}$): exact match (`0` mismatches);
5. **Deadlocked and Zeno-only root & non-root configurations** (`0`-run vacuousness): root with no non-Zeno run makes $\phi\, \forall \mathrm{U}_{\ge \alpha}\, \psi$ true and the negated RHS false; non-root deadlocked and Zeno-only states satisfying $\neg \phi$ cannot trigger false witnesses in $\exists \diamondsuit_{<\alpha}(\neg \phi)$ or $\exists \bigcirc_{\tau=1} \chi$;
6. **Nested $\forall \mathrm{U}_{\ge \alpha}$ formulas** inside outer $\forall \mathrm{U}_{\ge \beta}$ and $\exists \mathrm{U}_{<\gamma}$ across concrete branching graphs: exact match;
7. **Negative witness against naive $\exists \diamondsuit_{\le \alpha} \chi$**: on a $0$-time chain at duration $\alpha = 1$ visiting $\psi$ then $\neg \phi \land \neg \psi$, $\phi\, \forall \mathrm{U}_{\ge 1}\, \psi$ holds while $\neg \exists \diamondsuit_{\le 1} \chi$ is falsely **false**, whereas the $\exists \bigcirc_{\tau=1}$ reduction is **true**;
8. **Negative witness against omitted $g(x + 1, \Theta)$ in $\exists \bigcirc$**: on a guarded $\tau = 1$ edge $x + 1 \ge 2$ at $x = 0$, omitting $g(x + 1, \Theta)$ yields a false positive while the corrected formula matches exact semantics;
9. **Signed congruence, non-negativity guard, and boundary/strict-`>` reductions**: $(\alpha \equiv_{a, \ge} b) \lor (\alpha \equiv_{a, \le} b)$ agrees with mathematical congruence modulo $a \in \{2, 3, 4, 5\}$ for all $\alpha \in \{-10..10\}$, $\alpha \ge 0$ rejects negative durations, and $v(\alpha) = 0$ / $\phi\, \forall \mathrm{U}_{>\alpha}\, \psi \iff \phi\, \forall \mathrm{U}_{\ge \alpha+1}\, \psi$ hold across all tested graphs.

---

## 6. Scope and Non-Claims

- **Time domain and clocks:** This proof applies strictly to **discrete-time** ($\tau \in \{0, 1\}$) timed automata with **one** parametric clock (as in BR07 §5 p. 29). It makes **no** claim for dense/real time, for $\ge 2$ parametric clocks, or for `PTCTL` with equality subscripts `$=$` (already undecidable by BR07 Theorem 3.2).
- **Complexity:** We establish decidability and effective Presburger definability only; we do **not** claim tight `3EXPTIME` or optimal complexity bounds under arbitrary alternation/nesting of $\forall \mathrm{U}_{\ge \alpha}$ (which BR07 §5 likewise leaves open).
- **Relation to prior summaries:** Several subsequent surveys and papers loosely paraphrase BR07 as covering `PTCTL` *"without equality"*, without addressing the exclusion of $\forall \mathrm{U}_{\ge \alpha}$ / $\forall \mathrm{U}_{>\alpha}$ in BR07 Def. 3.1 / Footnote 6 or proving any elimination lemma.
- **Review and formalization:** This proof and [verify.py](verify.py) are **not externally peer-reviewed** and **not formalized in Lean 4**.
