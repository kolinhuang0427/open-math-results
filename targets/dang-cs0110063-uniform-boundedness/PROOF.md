# Proof: Uniform Mixed Linear Boundedness `(**)` Is Decidable

**Theorem.** Let $M = \langle S, \vec{X}, \vec{Y}, t \rangle$ be a mixed linear counter system (`arXiv:cs/0110063v2`, `mixedio.tex` `L1546–1578`), let $I$ be a set of configurations definable by a mixed formula, and let $l_1, \dots, l_p$ ($p \ge 1$) be linear combinations of $\vec{X}$ and $\vec{Y}$ with integer coefficients (`L1915–1923`). Then question `(**)` (`L1994–1998`) —
> *Are there numbers $B_1, \dots, B_p$ such that, for each infinite execution starting from $I$, every configuration on the execution satisfies $l_i \le B_i$ for each $1 \le i \le p$?*

— is **decidable**. (The statement is identical whether $B_i$ ranges over $\mathbb{R}$ or over $\mathbb{Z}$, since $l_i \le B_i \implies l_i \le \lceil B_i \rceil$.)

---

## 0. Preliminaries & Conventions

Encode the finite control-state set $S$ as integers $\{0, \dots, |S|-1\}$ and include the guard $0 \le s \le |S|-1$ in $t$, $\mathcal{T}$, and $I$ (if $S = \emptyset$, there are no executions and `(**)` is vacuously true with $B_i = 0$). Write a configuration as $c = (s, \vec{x}, \vec{y}) \in S \times \mathbb{R}^m \times \mathbb{Z}^n$. Our proof also handles degenerate $m = 0$ or $n = 0$ (empty tuples yield vacuous conjunctions).

For every real variable $x$, write its unique integer–fractional decomposition (`mixedio.tex`, `L497–503`) as
$$x = x^{\mathbf{Int}} + x^{\mathbf{Frac}}, \qquad x^{\mathbf{Int}} \in \mathbb{Z}, \quad x^{\mathbf{Frac}} \in [0, 1).$$
For any configuration $c = (s, \vec{x}, \vec{y})$, denote its separated parts by
$$c_{\mathrm{frac}} := (x_1^{\mathbf{Frac}}, \dots, x_m^{\mathbf{Frac}}) \in [0, 1)^m, \qquad c_{\mathbb{Z}} := (s, x_1^{\mathbf{Int}}, \dots, x_m^{\mathbf{Int}}, y_1, \dots, y_n) \in \mathbb{Z}^d,$$
where $d := m + n + 1$.

Recall two classical effective quantifier-elimination (QE) theorems used in `cs/0110063`:
- **Fourier–Motzkin QE** over $\langle \mathbb{R}, +, <, 0, 1 \rangle$: every first-order dense linear formula is effectively equivalent to a quantifier-free Boolean combination of dense linear constraints (`=`, `>`).
- **Presburger / Cooper QE** over $\langle \mathbb{Z}, +, <, 0, 1 \rangle$: every first-order Presburger formula (allowing `=`, `>`, and $\equiv_d$ for fixed $d \in \mathbb{Z}_{>0}$, since $a \equiv_d b \iff \exists q \in \mathbb{Z} : a - b = dq$) is effectively equivalent to a quantifier-free Boolean combination of discrete linear constraints and discrete mod constraints (`mixedio.tex`, `L472–477`).
- **Weispfenning QE (`Theorem~\ref{Weis}`, [Weis99], `mixedio.tex` `L518–547`):** the separation $\widehat{R}$ of any mixed formula $R$ is effectively equivalent to a quantifier-free Boolean combination of dense linear constraints (over the fractional variables only), discrete linear constraints (over the integer variables only), and discrete mod constraints (over the integer variables only).

*(Remark on quantifier-free carry separation.)* For completeness, any quantifier-free mixed linear constraint $\sum_{r=1}^m a_r x_r + \sum_{j=1}^n b_j y_j \sim c$ ($a_r, b_j, c \in \mathbb{Z}$, $\sim \in \{=, >\}$) separates elementarily without invoking [Weis99]: writing $Z := \sum a_r x_r^{\mathbf{Int}} + \sum b_j y_j \in \mathbb{Z}$ and $F := \sum a_r x_r^{\mathbf{Frac}} \in \mathbb{R}$, let $A_- := \sum_{a_r < 0} a_r$ and $A_+ := \sum_{a_r > 0} a_r$. Since $x_r^{\mathbf{Frac}} \in [0, 1)$, we have $e := \lfloor F \rfloor \in \{A_-, \dots, A_+\}$ always (if all $a_r = 0$, $A_- = A_+ = 0$ and $F = 0$; otherwise $A_- < F < A_+$ when both signs occur, $0 \le F < A_+$ when $A_- = 0$, and $A_- < F \le 0$ when $A_+ = 0$). Writing $F = e + f$ with $f \in [0, 1)$ gives:
- $Z + F = c \;\iff\; \bigvee_{e = A_-}^{A_+} \bigl(Z = c - e \;\land\; F = e\bigr)$,
- $Z + F > c \;\iff\; \bigvee_{e = A_-}^{A_+} \Bigl(\bigl(Z > c - e \;\land\; e \le F < e + 1\bigr) \;\lor\; \bigl(Z = c - e \;\land\; e < F < e + 1\bigr)\Bigr)$.

And notice that eliminating a mixed quantifier $\exists x$ separates into $\exists x^{\mathbf{Int}} \in \mathbb{Z} \; \exists x^{\mathbf{Frac}} \in [0, 1)$, separating the two sorts so Presburger QE and Fourier–Motzkin QE apply independently.

---

## Step 1. Strict Reachability and Characterization of `OnInfExec_I`

In `mixedio.tex` `L1558`, $\mathcal{T}$ is defined as reachability in "$k$ (for some $k$)" steps, without explicitly stating whether $k \ge 0$ or $k \ge 1$. Define the exact nonempty-path ($k \ge 1$) reachability relation by
$$\mathcal{T}^+(c, c') \;:=\; \exists c'' : t(c, c'') \land \bigl(c'' = c' \lor \mathcal{T}(c'', c')\bigr),$$
with the state guard $0 \le s'' \le |S|-1$ included in $t$. Under either convention ($\mathcal{T} = t^*$ or $\mathcal{T} = t^+$), $c'' = c' \lor \mathcal{T}(c'', c')$ equals $t^*(c'', c')$, so $\mathcal{T}^+ = t^+$ unconditionally. Moreover, $\mathcal{T}^+$ is a transitive mixed formula (so by `Theorem~\ref{Weis}`, its separation is effectively computable as a Boolean combination of dense linear, discrete linear, and discrete mod constraints).

For each configuration $\beta$, define the binary relation
$$R_\beta(\gamma, \gamma') \;:=\; \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma').$$
For every fixed $\beta$, $R_\beta$ is transitive in $(\gamma, \gamma')$: if $R_\beta(\gamma_1, \gamma_2)$ and $R_\beta(\gamma_2, \gamma_3)$, then $\mathcal{T}^+(\beta, \gamma_1)$ holds and $\mathcal{T}^+(\gamma_1, \gamma_2) \land \mathcal{T}^+(\gamma_2, \gamma_3)$ implies $\mathcal{T}^+(\gamma_1, \gamma_3)$ by transitivity of $t^+$.

Recall that an *$\omega$-chain* of a binary relation $R$ is an infinite sequence $\gamma^0, \gamma^1, \gamma^2, \dots$ such that $R(\gamma^k, \gamma^{k+1})$ for all $k \ge 0$; it is *strong* if $R(\gamma^{k_1}, \gamma^{k_2})$ for all $0 \le k_1 < k_2$. When $R$ is transitive, every $\omega$-chain is automatically strong.

Let $\mathrm{OnInfExec}_I(\beta)$ mean: *there exists an infinite $t$-execution $c_0, c_1, \dots$ with $c_0 \in I$ and $c_{t_0} = \beta$ for some $t_0 \ge 0$.*

**Lemma 1.** For every configuration $\beta$, $\mathrm{OnInfExec}_I(\beta)$ holds if and only if
$$\underbrace{\bigl(\exists \alpha \in I : \alpha = \beta \lor \mathcal{T}^+(\alpha, \beta)\bigr)}_{\mathrm{Reach}_I(\beta)} \;\land\; \Bigl[\underbrace{\bigl(\exists \gamma : \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma)\bigr)}_{\mathrm{Cycle}(\beta)} \;\lor\; \bigl(R_\beta \text{ has a strong } \omega\text{-chain}\bigr)\Bigr].$$

*Proof.*
- **($\implies$)** Let $c_0, c_1, \dots$ be an infinite $t$-execution with $c_0 = \alpha \in I$ and $c_{t_0} = \beta$ ($t_0 \ge 0$). If $t_0 = 0$, $\alpha = \beta$; if $t_0 \ge 1$, $\mathcal{T}^+(\alpha, \beta)$. So $\mathrm{Reach}_I(\beta)$ holds. For the tail $c_{t_0+1}, c_{t_0+2}, \dots$: if some configuration repeats ($c_a = c_b$ with $t_0 + 1 \le a < b$), setting $\gamma := c_a$ gives $\mathcal{T}^+(\beta, \gamma)$ (length $a - t_0 \ge 1$) and $\mathcal{T}^+(\gamma, \gamma)$ (length $b - a \ge 1$), so $\mathrm{Cycle}(\beta)$ holds. Otherwise (in fact, in all cases!), putting $\gamma^k := c_{t_0 + 1 + k}$ for $k \ge 0$, for every $0 \le k_1 < k_2$ we have $\mathcal{T}^+(\beta, \gamma^{k_1})$ (length $k_1 + 1 \ge 1$) and $\mathcal{T}^+(\gamma^{k_1}, \gamma^{k_2})$ (length $k_2 - k_1 \ge 1$), so $R_\beta(\gamma^{k_1}, \gamma^{k_2})$ holds; hence $\gamma^0, \gamma^1, \dots$ is a strong $\omega$-chain of $R_\beta$.
- **($\impliedby$)** Assume $\mathrm{Reach}_I(\beta)$ holds; fix $\alpha \in I$ and a finite $t$-path $\pi_{\mathrm{pre}}$ of length $\ge 0$ from $\alpha$ to $\beta$.
  - If $\mathrm{Cycle}(\beta)$ holds with witness $\gamma$, pick a nonempty finite $t$-path $\pi_1$ from $\beta$ to $\gamma$ and a nonempty finite $t$-path $\pi_2$ from $\gamma$ to $\gamma$. Concatenating $\pi_{\mathrm{pre}} \cdot \pi_1 \cdot \pi_2^\omega$ yields an infinite $t$-execution from $\alpha \in I$ visiting $\beta$.
  - If $\gamma^0, \gamma^1, \dots$ is a strong $\omega$-chain of $R_\beta$, then $\mathcal{T}^+(\beta, \gamma^0)$ and $\mathcal{T}^+(\gamma^k, \gamma^{k+1})$ hold for all $k \ge 0$. Picking a nonempty finite $t$-path $\sigma_0$ from $\beta$ to $\gamma^0$ and a nonempty finite $t$-path $\sigma_{k+1}$ from $\gamma^k$ to $\gamma^{k+1}$ for each $k \ge 0$, the concatenation $\pi_{\mathrm{pre}} \cdot \sigma_0 \cdot \sigma_1 \cdot \sigma_2 \cdots$ is an infinite $t$-execution from $\alpha \in I$ visiting $\beta$. $\square$

*(Remark: in fact $\mathrm{Cycle}(\beta)$ is even redundant logically, since repeating $\gamma$ gives a constant $\omega$-chain $\gamma, \gamma, \dots$ of $R_\beta$; keeping $\mathrm{Cycle}(\beta)$ explicitly makes the case analysis crystal clear and preserves the exact pattern of `cs/0110063`.)*

---

## Step 2. Separation, DNF Decomposition, and Discrete `mod` Elimination

Apply `Theorem~\ref{Weis}` to the mixed formula $R_\beta(\gamma, \gamma')$ with free variables $(\beta, \gamma, \gamma')$ (including the domain guards $0 \le \beta_s, \gamma_s, \gamma'_s \le |S|-1$). After separating all real variables into integer and fractional parts (with $0 \le x^{\mathbf{Frac}} < 1$ explicitly conjoined), push all negations inward:
- $\neg(a = b) \iff (a > b) \lor (b > a)$,
- $\neg(a > b) \iff (b > a) \lor (a = b)$ over $\mathbb{R}$, and $\neg(a > b) \iff (b > a - 1)$ over $\mathbb{Z}$,
- $\neg(a \equiv_d c) \iff \bigvee_{t=1}^{d-1} (a \equiv_d c + t)$ over $\mathbb{Z}$.

Converting to disjunctive normal form (DNF) yields a finite disjunction
$$\widehat{R_\beta}(\beta_{\mathrm{frac}}, \beta_{\mathbb{Z}}, \gamma_{\mathrm{frac}}, \gamma_{\mathbb{Z}}, \gamma'_{\mathrm{frac}}, \gamma'_{\mathbb{Z}}) \;\equiv\; \bigvee_{i=1}^q \Bigl(S_i(\beta_{\mathrm{frac}}; \gamma_{\mathrm{frac}}, \gamma'_{\mathrm{frac}}) \;\land\; T_i(\beta_{\mathbb{Z}}; \gamma_{\mathbb{Z}}, \gamma'_{\mathbb{Z}}) \;\land\; \mathrm{Mod}_i(\beta_{\mathbb{Z}}; \gamma_{\mathbb{Z}}, \gamma'_{\mathbb{Z}})\Bigr),$$
where for each $i \in \{1, \dots, q\}$:
- $S_i$ is a conjunction of dense linear equations and strict inequalities, written with $\beta_{\mathrm{frac}}$ and constant terms moved to the right-hand side:
  $$P_{i,j}^1(\gamma_{\mathrm{frac}}) + Q_{i,j}^1(\gamma'_{\mathrm{frac}}) = C_{i,j}^1(\beta_{\mathrm{frac}}) \;\;(1 \le j \le l_{i,1}), \qquad P_{i,j}^2(\gamma_{\mathrm{frac}}) + Q_{i,j}^2(\gamma'_{\mathrm{frac}}) > C_{i,j}^2(\beta_{\mathrm{frac}}) \;\;(1 \le j \le l_{i,2}),$$
  where $P_{i,j}^h, Q_{i,j}^h$ are **homogeneous** linear forms with integer coefficients, and $C_{i,j}^h(\beta_{\mathrm{frac}})$ is an affine linear combination of $\beta_{\mathrm{frac}}$ with integer coefficients plus an integer constant. (We also conjoin the range bounds $0 \le \gamma_{\mathrm{frac},r} < 1$ and $0 \le \gamma'_{\mathrm{frac},r} < 1$ into the quantifier domain.)
- $T_i$ is a conjunction of discrete linear equations and strict inequalities, written identically with homogeneous integer linear forms and affine right-hand sides in $\beta_{\mathbb{Z}}$:
  $$\hat{P}_{i,j}^1(\gamma_{\mathbb{Z}}) + \hat{Q}_{i,j}^1(\gamma'_{\mathbb{Z}}) = \hat{C}_{i,j}^1(\beta_{\mathbb{Z}}) \;\;(1 \le j \le \hat{l}_{i,1}), \qquad \hat{P}_{i,j}^2(\gamma_{\mathbb{Z}}) + \hat{Q}_{i,j}^2(\gamma'_{\mathbb{Z}}) > \hat{C}_{i,j}^2(\beta_{\mathbb{Z}}) \;\;(1 \le j \le \hat{l}_{i,2}),$$
  including the state guards $0 \le \gamma_s, \gamma'_s \le |S|-1$.
- $\mathrm{Mod}_i$ is a conjunction of positive discrete mod constraints of the form
  $$\vec{p}_{i,t} \cdot \beta_{\mathbb{Z}} + \vec{q}_{i,t} \cdot \gamma_{\mathbb{Z}} + \vec{q}\,'_{i,t} \cdot \gamma'_{\mathbb{Z}} \equiv_{d_{i,t}} c_{i,t} \qquad (1 \le t \le m_i,\; d_{i,t} \in \mathbb{Z}_{>0}).$$

For each disjunct $i$, let $D_i := \operatorname{lcm}\{d_{i,t} : 1 \le t \le m_i\}$ (with $D_i := 1$ if $m_i = 0$). For each residue vector $\vec{r} \in \{0, \dots, D_i - 1\}^d$:
- Let $\mathrm{Mod}_{i,\vec{r}}(\beta_{\mathbb{Z}})$ be the conjunction of pure mod constraints on $\beta_{\mathbb{Z}}$ alone obtained by substituting $\gamma_{\mathbb{Z}} = D_i \tilde\gamma + \vec{r}$ and $\gamma'_{\mathbb{Z}} = D_i \tilde\gamma' + \vec{r}$ into $\mathrm{Mod}_i$. Since $d_{i,t} \mid D_i$, every term involving $\tilde\gamma$ or $\tilde\gamma'$ vanishes modulo $d_{i,t}$, yielding
  $$\vec{p}_{i,t} \cdot \beta_{\mathbb{Z}} \equiv_{d_{i,t}} c_{i,t} - (\vec{q}_{i,t} + \vec{q}\,'_{i,t}) \cdot \vec{r} \qquad (1 \le t \le m_i).$$
- Let $T_{i,\vec{r}}(\beta_{\mathbb{Z}}; \tilde\gamma, \tilde\gamma')$ be the conjunction obtained by substituting $\gamma_{\mathbb{Z}} = D_i \tilde\gamma + \vec{r}$ and $\gamma'_{\mathbb{Z}} = D_i \tilde\gamma' + \vec{r}$ into $T_i$: each constraint takes the same form with homogeneous integer linear forms $\widetilde{P}_{i,\vec{r},j}^h(\tilde\gamma) := D_i \hat{P}_{i,j}^h(\tilde\gamma)$ and $\widetilde{Q}_{i,\vec{r},j}^h(\tilde\gamma') := D_i \hat{Q}_{i,j}^h(\tilde\gamma')$, and affine integer right-hand side $\widetilde{C}_{i,\vec{r},j}^h(\beta_{\mathbb{Z}}) := \hat{C}_{i,j}^h(\beta_{\mathbb{Z}}) - \hat{P}_{i,j}^h(\vec{r}) - \hat{Q}_{i,j}^h(\vec{r})$.

**Lemma 2.** For every fixed $\beta$, $R_\beta$ has a strong $\omega$-chain if and only if there exist $i \in \{1, \dots, q\}$ and $\vec{r} \in \{0, \dots, D_i - 1\}^d$ such that:
1. $\mathrm{Mod}_{i,\vec{r}}(\beta_{\mathbb{Z}})$ holds,
2. $S_i(\beta_{\mathrm{frac}}; \cdot, \cdot)$ has a monotonic strong $\omega$-chain in $[0, 1)^m$ (for some mode vector $\mathcal{M}_{\mathrm{frac}}$), and
3. $T_{i,\vec{r}}(\beta_{\mathbb{Z}}; \cdot, \cdot)$ has a monotonic strong $\omega$-chain in $\mathbb{Z}^d$ (for some mode vector $\mathcal{M}_{\mathrm{disc}}$).

*(Here a sequence $(a^k)_{k \ge 0}$ is monotonic of mode $\mathcal{M}$ if for every coordinate and every linear form $f$ appearing on the left-hand sides of the constraints, either $f(a^0) < f(a^1) < \cdots$ [mode $\nearrow$], $f(a^0) = f(a^1) = \cdots$ [mode $\to$], or $f(a^0) > f(a^1) > \cdots$ [mode $\searrow$].)*

*Proof.*
- **($\implies$)** Let $\gamma^0, \gamma^1, \dots$ be a strong $\omega$-chain of $R_\beta$. Color every pair $\{k_1, k_2\} \in [\mathbb{N}]^2$ ($k_1 < k_2$) by the smallest $i \in \{1, \dots, q\}$ for which disjunct $i$ of $\widehat{R_\beta}$ holds on $(\beta, \gamma^{k_1}, \gamma^{k_2})$. By the infinite Ramsey theorem for 2-tuples and finite colorings, there exist $i \in \{1, \dots, q\}$ and an infinite subsequence on which disjunct $i$ holds for all $k_1 < k_2$. Since $\{0, \dots, D_i - 1\}^d$ is finite, by the pigeonhole principle a single residue vector $\vec{r}$ satisfies $\gamma^k_{\mathbb{Z}} \equiv_{D_i} \vec{r}$ for infinitely many indices; passing to that subsequence and writing $\gamma^k_{\mathbb{Z}} = D_i \tilde\gamma^k + \vec{r}$ ($\tilde\gamma^k \in \mathbb{Z}^d$), condition (1) holds, and for all $k_1 < k_2$ both $S_i(\beta_{\mathrm{frac}}; \gamma^{k_1}_{\mathrm{frac}}, \gamma^{k_2}_{\mathrm{frac}})$ and $T_{i,\vec{r}}(\beta_{\mathbb{Z}}; \tilde\gamma^{k_1}, \tilde\gamma^{k_2})$ hold. Finally, recall the elementary fact that every real (or integer) sequence has a monotone subsequence, which in turn contains either a constant ($\to$), strictly increasing ($\nearrow$), or strictly decreasing ($\searrow$) infinite subsequence. Applying this successively to each of the finitely many coordinates of $\gamma_{\mathrm{frac}}$ and $\tilde\gamma$ and each of the finitely many linear forms $P_{i,j}^h, Q_{i,j}^h, \widetilde{P}_{i,\vec{r},j}^h, \widetilde{Q}_{i,\vec{r},j}^h$ preserves the strong $\omega$-chain property and yields (2) and (3).
- **($\impliedby$)** Given $i, \vec{r}$ satisfying (1)–(3), let $(W^k)_{k \ge 0}$ be a strong $\omega$-chain of $S_i(\beta_{\mathrm{frac}}; \cdot, \cdot)$ in $[0, 1)^m$ and $(\tilde\gamma^k)_{k \ge 0}$ be a strong $\omega$-chain of $T_{i,\vec{r}}(\beta_{\mathbb{Z}}; \cdot, \cdot)$ in $\mathbb{Z}^d$. Define $\gamma^k$ by setting $\gamma^k_{\mathrm{frac}} := W^k \in [0, 1)^m$ and $\gamma^k_{\mathbb{Z}} := D_i \tilde\gamma^k + \vec{r} \in \mathbb{Z}^d$ (note that the state guard $0 \le \gamma^k_s \le |S|-1$ is enforced by $T_{i,\vec{r}}$). For all $0 \le k_1 < k_2$, $S_i(\beta_{\mathrm{frac}}; W^{k_1}, W^{k_2})$, $T_i(\beta_{\mathbb{Z}}; \gamma^{k_1}_{\mathbb{Z}}, \gamma^{k_2}_{\mathbb{Z}})$, and $\mathrm{Mod}_i(\beta_{\mathbb{Z}}; \gamma^{k_1}_{\mathbb{Z}}, \gamma^{k_2}_{\mathbb{Z}})$ all hold simultaneously, so $R_\beta(\gamma^{k_1}, \gamma^{k_2})$ holds. $\square$

---

## Step 3. Dense Monotonic Strong $\omega$-Chains (`eq10`, Tightened)

Fix $i \in \{1, \dots, q\}$ and drop the subscript $i$ for readability. Let $S(\beta_{\mathrm{frac}}; U, U')$ consist of equations $P_j^1(U) + Q_j^1(U') = C_j^1(\beta_{\mathrm{frac}})$ ($1 \le j \le l_1$) and strict inequalities $P_j^2(U) + Q_j^2(U') > C_j^2(\beta_{\mathrm{frac}})$ ($1 \le j \le l_2$), with $U, U' \in [0, 1)^m$. Let $\mathcal{F} := \{x_1, \dots, x_m\} \cup \{P_j^2, Q_j^2 : 1 \le j \le l_2\}$ be the finite family of homogeneous integer linear forms (for $f(U) = \sum_{r=1}^m a_r U_r$, define its $\ell_1$-coefficient norm $L(f) := \sum_{r=1}^m |a_r| \in \mathbb{Z}_{\ge 0}$).

A *dense mode vector* $\mathcal{M}$ assigns a mode in $\{\nearrow, \to, \searrow\}$ to each $f \in \mathcal{F}$ and each $P_j^1, Q_j^1$, requiring $\mathcal{M}(P_j^1) = \mathcal{M}(Q_j^1) = \to$ for every equation $j$ and $\mathcal{M}(f) = \to$ whenever $L(f) = 0$. (There are finitely many such $\mathcal{M}$.)

Define the quantifier-free dense linear formula $H(\beta_{\mathrm{frac}}, U, U', U'', \mathcal{M})$ as the conjunction of:
1. For each variable $x_r$ ($1 \le r \le m$):
   - $\mathcal{M}(x_r) = \nearrow$: $U'_r < U''_r < U_r$;
   - $\mathcal{M}(x_r) = \to$: $U'_r = U''_r = U_r$;
   - $\mathcal{M}(x_r) = \searrow$: $U'_r > U''_r > U_r$.
   *(Note the **strict** inequalities $U''_r < U_r$ and $U''_r > U_r$, tightening `mixedio.tex` `L1010`'s non-strict $\le$/$\ge$, which alone would permit degenerate $U' = U'' = U$.)*
2. For each equation $P_j^1(U) + Q_j^1(U') = C_j^1(\beta_{\mathrm{frac}})$ ($1 \le j \le l_1$):
   $$P_j^1(U) + Q_j^1(U) = C_j^1(\beta_{\mathrm{frac}}), \quad P_j^1(U') = P_j^1(U'') = P_j^1(U), \quad Q_j^1(U') = Q_j^1(U'') = Q_j^1(U).$$
3. For each strict inequality $P_j^2(U) + Q_j^2(U') > C_j^2(\beta_{\mathrm{frac}})$ ($1 \le j \le l_2$):
   - For $f \in \{P_j^2, Q_j^2\}$: $f(U') < f(U'') < f(U)$ if $\mathcal{M}(f) = \nearrow$; $f(U') = f(U'') = f(U)$ if $\mathcal{M}(f) = \to$; $f(U') > f(U'') > f(U)$ if $\mathcal{M}(f) = \searrow$.
   - Limit inequality on $U$:
     - $P_j^2(U) + Q_j^2(U) > C_j^2(\beta_{\mathrm{frac}})$ if $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) \in \{(\nearrow, \nearrow), (\nearrow, \to), (\nearrow, \searrow), (\to, \nearrow), (\to, \to)\}$ (call this index set $J_>$);
     - $P_j^2(U) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$ if $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) \in \{(\to, \searrow), (\searrow, \nearrow), (\searrow, \to), (\searrow, \searrow)\}$.

Define the pure real first-order formula $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$ using the $\ell_\infty$ norm $\|V - U\|_\infty < \delta$ (a quantifier-free conjunction $\bigwedge_{r=1}^m (-\delta < V_r - U_r < \delta)$):
$$\exists U \in [0, 1]^m \;\forall \delta > 0 \;\exists U' \in [0, 1)^m \;\forall \delta' > 0 \;\exists U'' \in [0, 1)^m \; \Bigl(H(\beta_{\mathrm{frac}}, U, U', U'', \mathcal{M}) \;\land\; \|U' - U\|_\infty < \delta \;\land\; \|U'' - U\|_\infty < \delta'\Bigr).$$
(If $m = 0$, define $\Phi^{\mathrm{dense}}_{\mathcal{M}}$ as the quantifier-free conjunction of $0 = C_j^1(\beta_{\mathrm{frac}})$ and $0 > C_j^2(\beta_{\mathrm{frac}})$.)

**Lemma 3.** For every $\beta_{\mathrm{frac}} \in [0, 1)^m$ and every valid dense mode vector $\mathcal{M}$, $S(\beta_{\mathrm{frac}}; \cdot, \cdot)$ has a monotonic strong $\omega$-chain in $[0, 1)^m$ of mode $\mathcal{M}$ if and only if $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$ holds.

*Proof.* The case $m = 0$ is immediate; assume $m \ge 1$.
- **($\implies$)** Let $(U^k)_{k \ge 0}$ be a monotonic strong $\omega$-chain in $[0, 1)^m$ of mode $\mathcal{M}$. For each equation $j$, fixing $k_1 = 0$ and varying $k_2 \ge 1$ forces $Q_j^1(U^{k_2}) = C_j^1(\beta_{\mathrm{frac}}) - P_j^1(U^0)$ to be constant, so $\mathcal{M}(Q_j^1) = \to$, and then varying $k_1 < k_2$ forces $P_j^1(U^{k_1}) = C_j^1(\beta_{\mathrm{frac}}) - Q_j^1(U^{k_2})$ to be constant, so $\mathcal{M}(P_j^1) = \to$. Every bounded monotone sequence in $[0, 1)$ converges, so $U := \lim_{k \to \infty} U^k \in [0, 1]^m$ exists. For any $f \in \mathcal{F}$, by linearity $f(U^k) \to f(U)$. If $\mathcal{M}(f) = \nearrow$, then for every $k_1 < k_2$ we have $f(U^{k_1}) < f(U^{k_2}) < f(U^{k_2+1}) \le f(U)$, hence strict $f(U^{k_1}) < f(U^{k_2}) < f(U)$; symmetrically $\mathcal{M}(f) = \searrow$ yields $f(U^{k_1}) > f(U^{k_2}) > f(U)$, and $\mathcal{M}(f) = \to$ yields $f(U^{k_1}) = f(U^{k_2}) = f(U)$.
  For the limit inequality of each $j \in \{1, \dots, l_2\}$:
  - If $\mathcal{M}(P_j^2) = \nearrow$: fix $k_1 = 0$ and let $k_2 \to \infty$ in $P_j^2(U^0) + Q_j^2(U^{k_2}) > C_j^2(\beta_{\mathrm{frac}})$ to get $P_j^2(U^0) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$; since $P_j^2(U) > P_j^2(U^0)$, we get $P_j^2(U) + Q_j^2(U) > C_j^2(\beta_{\mathrm{frac}})$.
  - If $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) = (\to, \nearrow)$: $P_j^2(U) + Q_j^2(U) = P_j^2(U^0) + Q_j^2(U) > P_j^2(U^0) + Q_j^2(U^1) > C_j^2(\beta_{\mathrm{frac}})$.
  - If $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) = (\to, \to)$: $P_j^2(U) + Q_j^2(U) = P_j^2(U^0) + Q_j^2(U^1) > C_j^2(\beta_{\mathrm{frac}})$.
  - Otherwise ($\mathcal{M}(P_j^2) = \searrow$, or $(\to, \searrow)$): letting $k_1 \to \infty$ with $k_2 = k_1 + 1$ in $P_j^2(U^{k_1}) + Q_j^2(U^{k_2}) > C_j^2(\beta_{\mathrm{frac}})$ yields $P_j^2(U) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$.
  Finally, for any $\delta > 0$, since $U^k \to U$, choose $k_1$ with $\|U^{k_1} - U\|_\infty < \delta$ and set $U' := U^{k_1} \in [0, 1)^m$. Given any $\delta' > 0$, choose $k_2 > k_1$ with $\|U^{k_2} - U\|_\infty < \delta'$ and set $U'' := U^{k_2} \in [0, 1)^m$. Then $H(\beta_{\mathrm{frac}}, U, U', U'', \mathcal{M}) \land \|U'-U\|_\infty < \delta \land \|U''-U\|_\infty < \delta'$ holds.

- **($\impliedby$)** Suppose $U \in [0, 1]^m$ witnesses $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$. Notice first that for any homogeneous linear form $f$ with $L(f) > 0$ and any $V \in \mathbb{R}^m$ with $\|V - U\|_\infty < \eta$ ($\eta > 0$), we have the strict bound $|f(V) - f(U)| \le \sum_r |a_r| |V_r - U_r| < L(f)\eta$.
  Define
  $$\delta_0 := \min\Bigl(\{1\} \cup \Bigl\{\frac{P_j^2(U) + Q_j^2(U) - C_j^2(\beta_{\mathrm{frac}})}{L(P_j^2) + L(Q_j^2)} : j \in J_>,\; L(P_j^2) + L(Q_j^2) > 0\Bigr\}\Bigr) > 0.$$
  (Positivity holds because $P_j^2(U) + Q_j^2(U) > C_j^2(\beta_{\mathrm{frac}})$ for every $j \in J_>$.)
  Instantiate $\forall \delta > 0 \, \exists U'$ of $\Phi^{\mathrm{dense}}_{\mathcal{M}}(\beta_{\mathrm{frac}})$ at $\delta := \delta_0$ to obtain a fixed $W^0 \in [0, 1)^m$ satisfying $\|W^0 - U\|_\infty < \delta_0$ such that
  $$\forall \delta' > 0 \; \exists U'' \in [0, 1)^m \; \Bigl(H(\beta_{\mathrm{frac}}, U, W^0, U'', \mathcal{M}) \;\land\; \|U'' - U\|_\infty < \delta'\Bigr). \tag{$\dagger$}$$
  Notice that setting $\delta' = 1$ in ($\dagger$) shows that $W^0$ satisfies all single-point mode conditions of $H$ relative to $U$: $f(W^0) < f(U)$ if $\mathcal{M}(f) = \nearrow$, $f(W^0) = f(U)$ if $\mathcal{M}(f) = \to$, and $f(W^0) > f(U)$ if $\mathcal{M}(f) = \searrow$, for every $f \in \mathcal{F}$, and similarly $P_j^1(W^0) = P_j^1(U)$, $Q_j^1(W^0) = Q_j^1(U)$.

  We construct $W^1, W^2, \dots \in [0, 1)^m$ inductively so that for every $k \ge 0$: (a) $\|W^k - U\|_\infty < \delta_0$, (b) $W^k$ satisfies the same single-point mode conditions relative to $U$ as $W^0$ (so $|f(W^k) - f(U)| > 0$ for all $f \in \mathcal{F}$ with $\mathcal{M}(f) \neq \to$), and (c) for $k \ge 1$, every $f \in \mathcal{F}$ with $\mathcal{M}(f) = \nearrow$ satisfies $f(W^{k-1}) < f(W^k) < f(U)$, every $f \in \mathcal{F}$ with $\mathcal{M}(f) = \searrow$ satisfies $f(W^{k-1}) > f(W^k) > f(U)$, and every $j \in J_{\searrow,\nearrow} := \{j : (\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) = (\searrow, \nearrow)\}$ satisfies $Q_j^2(U) - Q_j^2(W^k) < P_j^2(W^{k-1}) - P_j^2(U)$.

  Given $W^k$ ($k \ge 0$), define
  $$\varepsilon_{k+1} := \min\Bigl(\{\delta_0\} \cup \Bigl\{\frac{|f(W^k) - f(U)|}{L(f)} : f \in \mathcal{F},\; \mathcal{M}(f) \neq \to\Bigr\} \cup \Bigl\{\frac{P_j^2(W^k) - P_j^2(U)}{L(Q_j^2)} : j \in J_{\searrow,\nearrow}\Bigr\}\Bigr).$$
  Since every non-flat $f \in \mathcal{F}$ has $L(f) \ge 1$ and $|f(W^k) - f(U)| > 0$ (and every $j \in J_{\searrow,\nearrow}$ has $\mathcal{M}(Q_j^2) = \nearrow$, so $L(Q_j^2) \ge 1$, and $P_j^2(W^k) - P_j^2(U) > 0$), we have $\varepsilon_{k+1} > 0$. Apply ($\dagger$) with $\delta' := \varepsilon_{k+1}$ to obtain $W^{k+1} := U'' \in [0, 1)^m$. Then:
  - $\|W^{k+1} - U\|_\infty < \varepsilon_{k+1} \le \delta_0$, giving (a);
  - $H(\beta_{\mathrm{frac}}, U, W^0, W^{k+1}, \mathcal{M})$ gives (b);
  - For any $f \in \mathcal{F}$ with $\mathcal{M}(f) = \nearrow$: $f(W^{k+1}) < f(U)$ and $f(U) - f(W^{k+1}) < L(f)\varepsilon_{k+1} \le f(U) - f(W^k)$, so $f(W^k) < f(W^{k+1}) < f(U)$; symmetrically for $\searrow$; and for any $j \in J_{\searrow,\nearrow}$, $Q_j^2(U) - Q_j^2(W^{k+1}) < L(Q_j^2)\varepsilon_{k+1} \le P_j^2(W^k) - P_j^2(U)$, giving (c).

  Finally, check that $(W^k)_{k \ge 0}$ is a monotonic strong $\omega$-chain of $S(\beta_{\mathrm{frac}}; \cdot, \cdot)$ in $[0, 1)^m$:
  - **Monotonicity:** immediate from (b) and (c) by transitivity.
  - **Equations:** for all $0 \le a < b$, $P_j^1(W^a) + Q_j^1(W^b) = P_j^1(U) + Q_j^1(U) = C_j^1(\beta_{\mathrm{frac}})$.
  - **Strict inequalities** $P_j^2(W^a) + Q_j^2(W^b) > C_j^2(\beta_{\mathrm{frac}})$ for all $0 \le a < b$:
    - *Case $j \in J_>$:* If $L(P_j^2) + L(Q_j^2) = 0$, then $P_j^2(W^a) + Q_j^2(W^b) = P_j^2(U) + Q_j^2(U) > C_j^2(\beta_{\mathrm{frac}})$. Otherwise, by (a), $|P_j^2(W^a) - P_j^2(U)| + |Q_j^2(W^b) - Q_j^2(U)| < (L(P_j^2) + L(Q_j^2))\delta_0 \le P_j^2(U) + Q_j^2(U) - C_j^2(\beta_{\mathrm{frac}})$, so $P_j^2(W^a) + Q_j^2(W^b) > C_j^2(\beta_{\mathrm{frac}})$.
    - *Case $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) \in \{(\to, \searrow), (\searrow, \to), (\searrow, \searrow)\}$:* by (b), $P_j^2(W^a) \ge P_j^2(U)$ and $Q_j^2(W^b) \ge Q_j^2(U)$ with at least one inequality strict; since $P_j^2(U) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$, we obtain $P_j^2(W^a) + Q_j^2(W^b) > C_j^2(\beta_{\mathrm{frac}})$.
    - *Case $j \in J_{\searrow,\nearrow}$:* since $a \le b - 1$, monotonicity gives $P_j^2(W^a) \ge P_j^2(W^{b-1})$, and (c) at $k = b$ gives $Q_j^2(U) - Q_j^2(W^b) < P_j^2(W^{b-1}) - P_j^2(U) \le P_j^2(W^a) - P_j^2(U)$, hence $P_j^2(W^a) + Q_j^2(W^b) > P_j^2(U) + Q_j^2(U) \ge C_j^2(\beta_{\mathrm{frac}})$. $\square$

---

## Step 4. Discrete Monotonic Strong $\omega$-Chains (`eq4354`, Tightened)

Fix $(i, \vec{r})$ and drop the subscripts for readability. Let $T(\beta_{\mathbb{Z}}; V, V')$ consist of equations $P_j^1(V) + Q_j^1(V') = C_j^1(\beta_{\mathbb{Z}})$ ($1 \le j \le \hat{l}_1$) and strict inequalities $P_j^2(V) + Q_j^2(V') > C_j^2(\beta_{\mathbb{Z}})$ ($1 \le j \le \hat{l}_2$), with $V, V' \in \mathbb{Z}^d$, homogeneous integer linear forms $P_j^h, Q_j^h$, and affine integer right-hand sides $C_j^h(\beta_{\mathbb{Z}})$.

A *valid discrete mode vector* $\mathcal{M}$ assigns a mode in $\{\nearrow, \to, \searrow\}$ to each coordinate $v_1, \dots, v_d$ and each term $P_j^1, Q_j^1, P_j^2, Q_j^2$, subject to:
- $\mathcal{M}(f) = \to$ whenever $f$ is identically $0$;
- $\mathcal{M}(P_j^1) = \mathcal{M}(Q_j^1) = \to$ for every equation $j$ ($1 \le j \le \hat{l}_1$);
- $(\mathcal{M}(P_j^2), \mathcal{M}(Q_j^2)) \in \{(\nearrow, \nearrow), (\to, \nearrow), (\searrow, \nearrow), (\nearrow, \to), (\to, \to)\}$ for every strict inequality $j$ ($1 \le j \le \hat{l}_2$).

*(Note the four excluded pairs $\{(\to, \searrow), (\searrow, \to), (\searrow, \searrow), (\nearrow, \searrow)\}$: in all four, $\mathcal{M}(Q_j^2) = \searrow$ or $\mathcal{M}(P_j^2) = \searrow$ with $\mathcal{M}(Q_j^2) = \to$, so fixing $k_1 = 0$ and letting $k_2 \to \infty$ [or letting $k_1 \to \infty, k_2 = k_1 + 1$] drives $P_j^2(V^{k_1}) + Q_j^2(V^{k_2}) \to -\infty$, violating $T$.)*

Let $\vec{C}$ be the tuple of integer constant variables consisting of $c_u$ (for each coordinate $v_u$ with $\mathcal{M}(v_u) = \to$), $p_j^1, q_j^1$ (for each equation $j$), $p_j^2$ (for each $j$ with $\mathcal{M}(P_j^2) = \to$), and $q_j^2$ (for each $j$ with $\mathcal{M}(Q_j^2) = \to$). Define the quantifier-free Presburger formula $G(\beta_{\mathbb{Z}}, k, \vec{C}, V, V', \mathcal{M})$ as the conjunction of:
1. $T(\beta_{\mathbb{Z}}; V, V')$;
2. For each coordinate $v_u$ ($1 \le u \le d$): $k < V_u < V'_u$ if $\mathcal{M}(v_u) = \nearrow$; $V_u = V'_u = c_u$ if $\mathcal{M}(v_u) = \to$; $-k > V_u > V'_u$ if $\mathcal{M}(v_u) = \searrow$;
3. For each equation $j$ ($1 \le j \le \hat{l}_1$): $P_j^1(V) = P_j^1(V') = p_j^1$ and $Q_j^1(V) = Q_j^1(V') = q_j^1$;
4. For each strict inequality $j$ ($1 \le j \le \hat{l}_2$):
   - For $P_j^2$ (with constant $p_j^2$ if flat): $k < P_j^2(V) < P_j^2(V')$ if $\nearrow$; $P_j^2(V) = P_j^2(V') = p_j^2$ if $\to$; $-k > P_j^2(V) > P_j^2(V')$ if $\searrow$.
   - For $Q_j^2$ (with constant $q_j^2$ if flat): $k < Q_j^2(V) < Q_j^2(V')$ if $\nearrow$; $Q_j^2(V) = Q_j^2(V') = q_j^2$ if $\to$.

Define the pure Presburger formula $\Phi^{\mathrm{disc}}_{\mathcal{M}}(\beta_{\mathbb{Z}})$:
$$\exists \vec{C} \in \mathbb{Z}^{|\vec{C}|} \;\forall k \in \mathbb{Z}_{\ge 0} \;\exists V, V' \in \mathbb{Z}^d \; G(\beta_{\mathbb{Z}}, k, \vec{C}, V, V', \mathcal{M}).$$
*(This tightens `mixedio.tex` `L1422` and `L1459` by explicitly including equality constraints in item 3 and including $|V'_u|$ in the $k_{r+1}$ step below to guarantee coordinate monotonicity.)*

**Lemma 4.** For every $\beta_{\mathbb{Z}} \in \mathbb{Z}^d$ and every valid discrete mode vector $\mathcal{M}$, $T(\beta_{\mathbb{Z}}; \cdot, \cdot)$ has a monotonic strong $\omega$-chain in $\mathbb{Z}^d$ of mode $\mathcal{M}$ if and only if $\Phi^{\mathrm{disc}}_{\mathcal{M}}(\beta_{\mathbb{Z}})$ holds.

*Proof.*
- **($\implies$)** Let $(V^r)_{r \ge 0}$ be a monotonic strong $\omega$-chain of $T(\beta_{\mathbb{Z}}; \cdot, \cdot)$ in $\mathbb{Z}^d$ of mode $\mathcal{M}$. As in Lemma 3, every equation $j$ forces $\mathcal{M}(P_j^1) = \mathcal{M}(Q_j^1) = \to$, and as noted above, no strict inequality $j$ can have any of the four excluded mode pairs; thus $\mathcal{M}$ is valid. Set every entry of $\vec{C}$ to the constant value of its corresponding flat coordinate or term on $(V^r)_{r \ge 0}$. Every integer sequence that is strictly increasing diverges to $+\infty$ (since $a^{r+1} \ge a^r + 1$), and every strictly decreasing integer sequence diverges to $-\infty$ (since $a^{r+1} \le a^r - 1$). Given any $k \in \mathbb{Z}_{\ge 0}$, pick $r_1$ sufficiently large that every $\nearrow$ coordinate/term satisfies $f(V^{r_1}) > k$ and every $\searrow$ coordinate/term satisfies $f(V^{r_1}) < -k$, and set $V := V^{r_1}$, $V' := V^{r_1+1}$. Then $T(\beta_{\mathbb{Z}}; V, V')$ holds (as $r_1 < r_1 + 1$), and all items (2)–(4) hold by monotonicity.
- **($\impliedby$)** Fix $\vec{C}$ witnessing $\Phi^{\mathrm{disc}}_{\mathcal{M}}(\beta_{\mathbb{Z}})$. Set $k_0 := 0$ and pick $(V_0, V_0')$ satisfying $G(\beta_{\mathbb{Z}}, k_0, \vec{C}, V_0, V_0', \mathcal{M})$. Inductively, for each $r \ge 0$, define
  $$k_{r+1} := \max\Bigl(\{k_r\} \cup \{|V'_{r,u}| : 1 \le u \le d\} \cup \{|P_j^2(V_r')|, |Q_j^2(V_r')| : 1 \le j \le \hat{l}_2\}\Bigr) \in \mathbb{Z}_{\ge 0},$$
  and pick $(V_{r+1}, V_{r+1}')$ satisfying $G(\beta_{\mathbb{Z}}, k_{r+1}, \vec{C}, V_{r+1}, V_{r+1}', \mathcal{M})$. Notice $0 = k_0 \le k_1 \le k_2 \le \cdots$. We verify that $(V_r)_{r \ge 0}$ is a monotonic strong $\omega$-chain of $T(\beta_{\mathbb{Z}}; \cdot, \cdot)$ of mode $\mathcal{M}$:
  - **Monotonicity:** take any $0 \le a < b$ (so $k_{a+1} \le k_b$). For any coordinate or term $f$ with $\mathcal{M}(f) = \nearrow$: $f(V_a) < f(V_a') \le |f(V_a')| \le k_{a+1} \le k_b < f(V_b)$. For $\mathcal{M}(f) = \searrow$: $f(V_a) > f(V_a') \ge -|f(V_a')| \ge -k_{a+1} \ge -k_b > f(V_b)$. For $\mathcal{M}(f) = \to$: $f(V_a) = c_f = f(V_b)$.
  - **Equations:** for all $0 \le a < b$, $P_j^1(V_a) + Q_j^1(V_b) = p_j^1 + q_j^1 = P_j^1(V_a) + Q_j^1(V_a') = C_j^1(\beta_{\mathbb{Z}})$ (since $T(\beta_{\mathbb{Z}}; V_a, V_a')$ holds).
  - **Strict inequalities:** for all $0 \le a < b$ and every $1 \le j \le \hat{l}_2$, since $T(\beta_{\mathbb{Z}}; V_a, V_a')$ holds we have $P_j^2(V_a) + Q_j^2(V_a') > C_j^2(\beta_{\mathbb{Z}})$. Because $\mathcal{M}$ is valid, $\mathcal{M}(Q_j^2) \in \{\nearrow, \to\}$. If $\mathcal{M}(Q_j^2) = \nearrow$, then $Q_j^2(V_b) > k_b \ge k_{a+1} \ge |Q_j^2(V_a')| \ge Q_j^2(V_a')$; if $\mathcal{M}(Q_j^2) = \to$, then $Q_j^2(V_b) = q_j^2 = Q_j^2(V_a')$. In either case $Q_j^2(V_b) \ge Q_j^2(V_a')$, so $P_j^2(V_a) + Q_j^2(V_b) \ge P_j^2(V_a) + Q_j^2(V_a') > C_j^2(\beta_{\mathbb{Z}})$. $\square$

---

## Step 5. Decidability of `(**)` via Separated DNF

Combine Lemmas 1–4:
1. By `Theorem~\ref{Weis}`, the separations of the mixed formulas $\mathrm{Reach}_I(\beta)$ and $\mathrm{Cycle}(\beta)$ are effectively equivalent to quantifier-free Boolean combinations of dense linear constraints (in $\beta_{\mathrm{frac}}$) and discrete linear / mod constraints (in $\beta_{\mathbb{Z}}$), including the domain guards $\bigwedge_{r=1}^m (0 \le \beta_{\mathrm{frac},r} < 1)$ and $0 \le \beta_s \le |S|-1$.
2. For each disjunct $i \in \{1, \dots, q\}$, each residue $\vec{r} \in \{0, \dots, D_i - 1\}^d$, and each valid dense mode vector $\mathcal{M}_{\mathrm{frac}}$: apply **Fourier–Motzkin QE** to the pure real formula $\Phi^{\mathrm{dense}}_{i,\mathcal{M}_{\mathrm{frac}}}(\beta_{\mathrm{frac}})$ to obtain an equivalent quantifier-free Boolean combination of dense linear constraints in $\beta_{\mathrm{frac}}$.
3. For each $(i, \vec{r})$ and each valid discrete mode vector $\mathcal{M}_{\mathrm{disc}}$: apply **Presburger QE** to the pure integer formula $\Phi^{\mathrm{disc}}_{i,\vec{r},\mathcal{M}_{\mathrm{disc}}}(\beta_{\mathbb{Z}})$ to obtain an equivalent quantifier-free Boolean combination of discrete linear and discrete mod constraints in $\beta_{\mathbb{Z}}$.
4. Combining (1), (2), (3), and $\mathrm{Mod}_{i,\vec{r}}(\beta_{\mathbb{Z}})$ in Lemmas 1–2 and expanding to DNF yields an effectively computable finite disjunction
   $$\mathrm{OnInfExec}_I(\beta) \;\equiv\; \bigvee_{u=1}^N \Bigl(A_u(\beta_{\mathrm{frac}}) \;\land\; B_u(\beta_{\mathbb{Z}})\Bigr),$$
   where each $A_u$ is a conjunction of dense linear constraints on $\beta_{\mathrm{frac}}$ (containing $0 \le \beta_{\mathrm{frac},r} < 1$) and each $B_u$ is a conjunction of discrete linear and mod constraints on $\beta_{\mathbb{Z}}$.

Now, swapping quantifiers and distributing $\exists B_1, \dots, B_p$ over $\bigwedge_{i=1}^p$ shows that `(**)` is equivalent to:
$$\bigwedge_{i=1}^p \;\exists B_i \in \mathbb{R} \;\forall \beta \;\bigl(\mathrm{OnInfExec}_I(\beta) \implies l_i(\beta) \le B_i\bigr).$$
(Note that if $\mathrm{OnInfExec}_I = \emptyset$, i.e. there are no infinite executions from $I$, every conjunct holds vacuously with $B_i = 0$.)

For each $i \in \{1, \dots, p\}$, write $l_i(\beta) = \sum_{k=1}^m a_{ik} (\beta_{\mathbb{Z},k} + \beta_{\mathrm{frac},k}) + \sum_{j=1}^n b_{ij} \beta_{y_j} + c_i = l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) + l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})$, and let $K_i := \sum_{k=1}^m |a_{ik}| \in \mathbb{Z}_{\ge 0}$. Because $\beta_{\mathrm{frac}} \in [0, 1)^m$, we have $|l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})| \le K_i$ everywhere on $\mathrm{OnInfExec}_I$.

**Claim.** For each $i \in \{1, \dots, p\}$, $\exists B_i \in \mathbb{R} \, \forall \beta \, (\mathrm{OnInfExec}_I(\beta) \implies l_i(\beta) \le B_i)$ holds if and only if for every $u \in \{1, \dots, N\}$,
$$\Bigl(\neg \exists \beta_{\mathrm{frac}} : A_u(\beta_{\mathrm{frac}})\Bigr) \;\lor\; \Bigl(\exists B \in \mathbb{Z} \;\forall \beta_{\mathbb{Z}} \in \mathbb{Z}^d : B_u(\beta_{\mathbb{Z}}) \implies l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) \le B\Bigr). \tag{$\ddagger$}$$

*Proof.*
- **($\implies$)** Suppose $l_i(\beta) \le B_i$ on all of $\mathrm{OnInfExec}_I$, and fix $u \in \{1, \dots, N\}$. If $A_u$ is satisfiable, pick any $\beta^*_{\mathrm{frac}}$ satisfying $A_u(\beta^*_{\mathrm{frac}})$. Then for every $\beta_{\mathbb{Z}} \in \mathbb{Z}^d$ satisfying $B_u(\beta_{\mathbb{Z}})$, the pair $(\beta^*_{\mathrm{frac}}, \beta_{\mathbb{Z}})$ satisfies $\mathrm{OnInfExec}_I$, so $l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) \le B_i - l_i^{\mathrm{frac}}(\beta^*_{\mathrm{frac}}) \le \lceil B_i + K_i \rceil \in \mathbb{Z}$.
- **($\impliedby$)** Assume ($\ddagger$) holds for all $u \in \{1, \dots, N\}$. For each $u$ with $A_u$ satisfiable, choose $B_{i,u} \in \mathbb{Z}$ such that $B_u(\beta_{\mathbb{Z}}) \implies l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) \le B_{i,u}$ (if no such $u$ exists, $\mathrm{OnInfExec}_I = \emptyset$ and $B_i := 0$ works). Set $B_i := \max_u B_{i,u} + K_i$. For any $\beta \in \mathrm{OnInfExec}_I$, pick $u$ with $A_u(\beta_{\mathrm{frac}}) \land B_u(\beta_{\mathbb{Z}})$; then $A_u$ is satisfiable and $l_i(\beta) = l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) + l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}}) \le B_{i,u} + K_i \le B_i$. $\square$

Each left disjunct of ($\ddagger$) is a closed sentence of $\langle \mathbb{R}, +, <, 0, 1 \rangle$ (decidable by Fourier–Motzkin QE), and each right disjunct of ($\ddagger$) is a closed sentence of $\langle \mathbb{Z}, +, <, 0, 1 \rangle$ (decidable by Presburger QE). Since $p$ and $N$ are finite, `(**)` is **decidable**. $\square$

---

## Remarks

1. **Relationship to `(*)` and `Reach(I)`.** Unlike reachability boundedness (which can be false even when `(**)` is true because unbounded configurations deadlock) and unlike `(*)` (which can be true even when `(**)` is false because each infinite execution stays at its own arbitrarily large constant $y_0$), `(**)` is captured exactly by boundedness of $l_i$ on $\mathrm{OnInfExec}_I$. See Systems A–D in [verify.py](verify.py).
2. **Alternative route via later Ramsey-quantifier elimination.** Bergsträßer, Ganardi, Lin, and Zetzsche (*Ramsey Quantifiers in Linear Arithmetics*, *POPL 2024*, `8(POPL):1–32`, `doi:10.1145/3632843`, `arXiv:2311.04031v1`) cite Dang–Ibarra 2002 and prove polynomial-time Ramsey-quantifier elimination for existential mixed linear arithmetic (`Theorem~\ref{thm:mixed-main}`, `L1766–1769`). While that paper does not mention or address `(**)` or uniform boundedness, combining our Step 1 reformulation ($\mathrm{OnInfExec}_I(\beta) \iff \mathrm{Reach}_I(\beta) \land \exists^{\mathrm{ram}} \gamma, \gamma' : R_\beta(\gamma, \gamma')$) with their Ramsey QE yields an alternative route (potentially with tighter complexity). Our proof above is completely self-contained and relies solely on Weispfenning (1999), Fourier–Motzkin, and Presburger QE.
3. **Note on minor fixes to `mixedio.tex`.** While adapting Dang–Ibarra's `eq10` and `eq4354` characterizations to carry the free parameter $\beta$, we fixed three small omissions in the original paper: (i) `L1010` writes non-strict $U''(x) \le U(x)$ / $\ge U(x)$ in $H$ (which must be strict $<$ / $>$ to construct a strictly monotone sequence); (ii) `L1422` omits $|V'_r(y)|$ from the maximum defining $k_{r+1}$ (needed to guarantee coordinate monotonicity); and (iii) `L1459` states Lemma `\ref{l4}` for inequalities only (we include equality constraints explicitly).
