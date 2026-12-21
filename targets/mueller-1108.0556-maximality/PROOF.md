# Resolution of Conjecture 7.2 (Maximality Conjecture)

## Statement and Complete Dichotomy

We settle **Conjecture 7.2 (Maximality Conjecture)** (`\label{c:maximality}`, Section 7, p. 33 of Fritz Müller, *"On Berry's conjectures about the stable order in PCF"*, `arXiv:1108.0556v3`, *LMCS* 8(4:7):1–39, 2012, `doi:10.2168/LMCS-8(4:7)2012`):

> Every PCF-term without $\mathbf{Y}$ that is syntactically maximal (i.e. contains no $\bot$) is also stably maximal.

*(Note: in `T2.tex`, the bottom constant is written `\Om` and rendered as $\bot$ in `1108.0556.pdf`; the stable order is written `\lst` and rendered as $\le$ in `1108.0556.pdf`, while the extensional order is $\sqsubseteq$ and extensional glb is $\sqcap$.)*

Because Section 2 (p. 6) specifies $\mathrm{pre}\, n \to n - 1$ only for $n \ge 1$ (with no rule for $\mathrm{pre}\, 0$, and Section 4 `T4.tex` explicitly reducing $\mathrm{pre}\, 0$ to $\bot$), the truth value depends cleanly on whether $\mathrm{pre}$ is partial (verbatim §2/§4) or total ($\mathrm{pre}\, 0 \to 0$, as in some alternative PCF presentations). We resolve **both** cases completely:

- **Theorem A (Verbatim partial $\mathrm{pre}$, $\mathrm{pre}\, 0 \mapsto \bot$):** **FALSE.** There exist closed, $\mathbf{Y}$-free, $\bot$-free PCF-terms (including a $\beta$-$\delta$-normal first-order term) that are not stably maximal in any f-model.
- **Theorem B (Total $\mathrm{pre}\, 0 \to 0$, or the $\mathrm{pre}$-free fragment under partial $\mathrm{pre}$):** **TRUE.** Every closed $\mathbf{Y}$-free, $\bot$-free PCF-term $M : \sigma$ (arbitrary if $\mathrm{pre}\, 0 \to 0$; $\mathrm{pre}$-free if $\mathrm{pre}$ is partial) is stably maximal in $D^\sigma$ for **every** f-model $D$ (even against non-definable elements $g \in D^\sigma$). Moreover, every open such term $M$ admits no PCF-term $N$ with $\llbracket M \rrbracket < \llbracket N \rrbracket$ in $\mathrm{ENV} \to D^\sigma$.

---

## 1. Proof of Theorem A (Verbatim Partial $\mathrm{pre}$)

Under the reduction rules of Section 2 (p. 6), $\mathrm{pre}\, n \to n - 1$ for $n \ge 1$ and there is no reduction rule for $\mathrm{pre}\, 0$ (matching the reduction rule in Section 4 `T4.tex`, where $\mathrm{pre}$ maps $0 := \bot$).

1. **Ground-type counterexample:** Let $M_0 := \mathrm{pre}\, 0 : \iota$. It contains neither $\mathbf{Y}$ nor $\bot$, yet $\mathrm{pre}\, 0$ does not reduce to any numeral, so in every f-model $D$, $\llbracket M_0 \rrbracket = \bot \sqsubset 0 = \llbracket 0 \rrbracket$. Since the stable order $\le$ coincides with $\sqsubseteq$ on $D^\iota$ (Definition 3.10, p. 9), $\llbracket M_0 \rrbracket < \llbracket 0 \rrbracket$, so $M_0$ is not stably maximal.
2. **$\beta$-$\delta$-normal first-order counterexample:** Let $M_1 := \mathrm{pre} : \iota \to \iota$, and let
   $$N_1 := \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}\, x : \iota \to \iota.$$
   Clearly $M_1$ contains neither $\mathbf{Y}$ nor $\bot$ and is in $\beta$-$\delta$-normal form (and $N_1$ is a closed PCF-term). In every f-model $D$, the functions $f := \llbracket M_1 \rrbracket$ and $g := \llbracket N_1 \rrbracket$ on $D^\iota = \mathbb{N}_\bot$ satisfy:
   $$f(\bot) = \bot, \quad f(0) = \bot, \quad f(n) = n - 1 \;\; (n \ge 1),$$
   $$g(\bot) = \bot, \quad g(0) = 0, \quad g(n) = n - 1 \;\; (n \ge 1).$$
   Thus $f(x) \le g(x)$ for all $x \in D^\iota$, and $f(0) = \bot \neq 0 = g(0)$, so $f \neq g$. To check $f \le g$ via Definition 3.10 (p. 9), take any $x, y \in F^\iota$ with $x \le y$ (i.e., $x \sqsubseteq y$ in the flat domain $\mathbb{N}_\bot$):
   - If $x = y$, then $f(x) \sqsubseteq g(x)$ gives $f(x) = f(x) \sqcap g(x)$.
   - If $x = \bot$ and $y \in \mathbb{N}$, then $f(x) = \bot = f(y) \sqcap \bot = f(y) \sqcap g(x)$.

   Hence $f < g$ in $D^{\iota \to \iota}$ (in trace terms, $T(f) = \{n \mapsto n-1 : n \ge 1\} \subsetneq \{0 \mapsto 0\} \cup \{n \mapsto n-1 : n \ge 1\} = T(g)$). Therefore $M_1$ is not stably maximal in any f-model. $\square$

---

## 2. Proof of Theorem B (Total $\mathrm{pre}$, or $\mathrm{pre}$-Free / $N_1$-Guarded Fragment)

We work **entirely** inside Müller's unmodified partial-$\mathrm{pre}$ PCF of Sections 2–4 ($\mathrm{pre}\, n \to n - 1$ for $n \ge 1$, no rule for $\mathrm{pre}\, 0$), and then transfer the total-$\mathrm{pre}$ case directly via mutual faithful interdefinability. Fix an arbitrary f-model $D$.

### Lemma 1 (Hereditary Termination via Tait Logical Relations)

For each type $\tau$, define the set $\mathcal{R}_\tau \subseteq \mathrm{PCF}^\tau_c$ of closed terms (under unmodified partial $\mathrm{pre}$, with $\mathrm{case}_i$ viewed as shorthand for its macro expansion in Section 4, p. 12) recursively by:
- $t \in \mathcal{R}_\iota \iff \exists m \in \mathbb{N},\; t \to^* m$;
- $t \in \mathcal{R}_{\alpha \to \beta} \iff \forall s \in \mathcal{R}_\alpha,\; t s \in \mathcal{R}_\beta$.

Then:
1. *(Backward closure.)* For every type $\tau$, if $t, t' \in \mathrm{PCF}^\tau_c$, $t \to^* t'$, and $t' \in \mathcal{R}_\tau$, then $t \in \mathcal{R}_\tau$.
2. *(Zero-terms.)* Define closed terms $Z^\tau : \tau$ by $Z^\iota := 0$ and $Z^{\alpha \to \beta} := \lambda u^\alpha.\, Z^\beta$. Then $Z^\tau \in \mathcal{R}_\tau$ for every type $\tau$.
3. *(Safe $\mathrm{case}$-completion.)* For any game term $A : \sigma$ of grade $i$ (Definition 4.1, p. 12), define its **$0$-completion** $\mathrm{comp}(A) : \sigma$ inductively by replacing every $\bot^\tau$ with $Z^\tau$ and expanding every $\mathrm{case}_i\, E\, E_0 \dots E_i$ as
   $$\mathrm{if}\, E\, \mathrm{then}\, E_0\, \mathrm{else}\, \mathrm{if}\, (\mathrm{pre}^1 E)\, \mathrm{then}\, E_1\, \mathrm{else} \cdots \mathrm{else}\, \mathrm{if}\, (\mathrm{pre}^i E)\, \mathrm{then}\, E_i\, \mathrm{else}\, 0.$$
   (Equivalently, $\mathrm{comp}(A)$ is obtained by replacing every occurrence of $\bot^\tau$ in the macro expansion of $A$ by $Z^\tau$.) If $A$ is closed, then $\mathrm{comp}(A) \in \mathcal{R}_\sigma$.
4. *(Safe $\mathbf{Y},\bot$-free terms.)* Every closed $\mathbf{Y},\bot$-free partial-$\mathrm{pre}$ PCF-term $M : \sigma$ in which every occurrence of $\mathrm{pre}$ appears inside a copy of $N_1 = \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}\, x$ (in particular, every $\mathbf{Y},\bot,\mathrm{pre}$-free term) belongs to $\mathcal{R}_\sigma$.

*Proof of Lemma 1.*
1. By induction on $\tau$. For $\tau = \iota$, $t \to^* t' \to^* m$ gives $t \to^* m$. For $\tau = \alpha \to \beta$ and any $s \in \mathcal{R}_\alpha$, compatibility of $\to^*$ with application gives $t s \to^* t' s \in \mathcal{R}_\beta$, so $t s \in \mathcal{R}_\beta$ by the induction hypothesis.
2. By induction on $\tau$: $Z^\iota = 0 \to^* 0$; for $s \in \mathcal{R}_\alpha$, $Z^{\alpha \to \beta} s \to Z^\beta \in \mathcal{R}_\beta$, so $Z^{\alpha \to \beta} s \in \mathcal{R}_\beta$ by (1).
3. Say a substitution $\theta$ mapping free variables of a term to closed terms is *good* if $\theta(x) \in \mathcal{R}_\tau$ for every variable $x^\tau$ in its domain. We prove by structural induction on game terms $A : \sigma$ of grade $i$ (Definition 4.1, p. 12) that $\mathrm{comp}(A)[\theta] \in \mathcal{R}_\sigma$ for every good substitution $\theta$ covering $\mathrm{FV}(A)$:
   - $A = \bot^\sigma$: $\mathrm{comp}(A)[\theta] = Z^\sigma \in \mathcal{R}_\sigma$ by (2).
   - $A = \lambda x_1 \dots x_r.\, m$ ($m \in \mathbb{N}$): for any $s_1, \dots, s_r \in \mathcal{R}$, $\mathrm{comp}(A)[\theta] s_1 \cdots s_r \to^* m \in \mathcal{R}_\iota$, so $\mathrm{comp}(A)[\theta] \in \mathcal{R}_\sigma$ by (1).
   - $A = \lambda x_1 \dots x_r.\, \mathrm{case}_i\, (y M_1 \cdots M_p)\, N_0 \cdots N_i$: given any $s_1, \dots, s_r \in \mathcal{R}$, extend $\theta$ to $\theta' := \theta[x_1 := s_1, \dots, x_r := s_r]$ (still good, covering $\mathrm{FV}(y M_1 \cdots M_p)$ and each $\mathrm{FV}(N_q)$). By the induction hypothesis, $\mathrm{comp}(M_j)[\theta'] \in \mathcal{R}$ for each $j$ and $\mathrm{comp}(N_q)[\theta'] \in \mathcal{R}_\iota$ for each $0 \le q \le i$, so $\mathrm{comp}(N_q)[\theta'] \to^* n_q$ for some $n_q \in \mathbb{N}$. Since $\theta'(y) \in \mathcal{R}$, repeated application gives
     $$H := (\theta'(y))\,\mathrm{comp}(M_1)[\theta'] \cdots \mathrm{comp}(M_p)[\theta'] \in \mathcal{R}_\iota,$$
     so $H \to^* v$ for some $v \in \mathbb{N}$. Now consider the expanded $\mathrm{comp}(A)[\theta] s_1 \cdots s_r$, which $\beta$-reduces to
     $$K := \mathrm{if}\, H\, \mathrm{then}\, \mathrm{comp}(N_0)[\theta']\, \mathrm{else}\, \cdots\, \mathrm{else}\, \mathrm{if}\, (\mathrm{pre}^i H)\, \mathrm{then}\, \mathrm{comp}(N_i)[\theta']\, \mathrm{else}\, 0.$$
     Note that for any $0 \le \ell \le v$, we have $\mathrm{pre}^\ell H \to^* \mathrm{pre}^\ell v \to^* v - \ell$ using only applications of $\mathrm{pre}$ to integers $\ge 1$.
     - If $v \le i$: for each $0 \le \ell < v$, $\mathrm{pre}^\ell H \to^* v - \ell \ge 1$ takes the $\mathrm{else}$-branch, and at $\ell = v$, $\mathrm{pre}^v H \to^* 0$ takes the $\mathrm{then}$-branch, so $K \to^* \mathrm{comp}(N_v)[\theta'] \to^* n_v \in \mathbb{N}$.
     - If $v > i$: for each $0 \le \ell \le i$, $\mathrm{pre}^\ell H \to^* v - \ell \ge 1$ takes the $\mathrm{else}$-branch, so $K \to^* 0 \in \mathbb{N}$.
     Hence $K \in \mathcal{R}_\iota$, so $\mathrm{comp}(A)[\theta] \in \mathcal{R}_\sigma$ by (1). Taking $\theta = \emptyset$ for closed $A$ proves (3).
4. First verify the building blocks: every numeral $m \in \mathcal{R}_\iota$; $\mathrm{suc} \in \mathcal{R}_{\iota \to \iota}$ (if $s \to^* m$, then $\mathrm{suc}\, s \to^* m + 1$); $\mathrm{if} \in \mathcal{R}_{\iota \to \iota \to \iota \to \iota}$ (if $s_0 \to^* m, s_1 \to^* m_1, s_2 \to^* m_2$, then $\mathrm{if}\, s_0\, s_1\, s_2 \to^* m_1$ if $m = 0$ and $\to^* m_2$ if $m \ge 1$); and $N_1 \in \mathcal{R}_{\iota \to \iota}$ (for any $s \in \mathcal{R}_\iota$ with $s \to^* m$: if $m = 0$, $N_1 s \to \mathrm{if}\, s\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}\, s \to^* 0$; if $m \ge 1$, $N_1 s \to^* \mathrm{pre}\, s \to^* \mathrm{pre}\, m \to m - 1$). Now prove by structural induction on terms built from variables, numerals, $\mathrm{suc}$, $\mathrm{if}$, $N_1$, application, and $\lambda$-abstraction that $M[\theta] \in \mathcal{R}_\sigma$ for every good substitution $\theta$ covering $\mathrm{FV}(M)$: variables hold by goodness; building blocks hold above; applications follow directly from the definition of $\mathcal{R}_{\alpha \to \beta}$; and for $\lambda x^\alpha. E : \alpha \to \beta$ and any $s \in \mathcal{R}_\alpha$, $(\lambda x. E)[\theta] s \to E[\theta, x := s] \in \mathcal{R}_\beta$ by the induction hypothesis, so $(\lambda x. E)[\theta] \in \mathcal{R}_{\alpha \to \beta}$ by (1). Taking $\theta = \emptyset$ for closed $M$ yields (4). $\square$

### Proof of Theorem B

We first prove the result in unmodified partial-$\mathrm{pre}$ PCF for any $\mathbf{Y},\bot$-free term $M : \sigma$ whose occurrences of $\mathrm{pre}$ appear only inside copies of $N_1$ (in particular, any $\mathbf{Y},\bot,\mathrm{pre}$-free term).

Suppose first that $M : \sigma$ is **closed**, and write $\sigma = \sigma_1 \to \dots \to \sigma_n \to \iota$ ($n \ge 0$). Suppose for contradiction that there exists $g \in D^\sigma$ such that $\llbracket M \rrbracket < g$ (i.e., $\llbracket M \rrbracket \le g$ and $\llbracket M \rrbracket \neq g$).

1. **Separating finite arguments.** By Proposition 3.11 (p. 10), $\llbracket M \rrbracket \le g$ implies $\llbracket M \rrbracket \sqsubseteq g$; since $\llbracket M \rrbracket \neq g$, we have $g \not\sqsubseteq \llbracket M \rrbracket$. Applying order-extensionality (Proposition 3.4, p. 8) inductively $n$ times yields finite elements $x_1 \in F^{\sigma_1}, \dots, x_n \in F^{\sigma_n}$ such that
   $$g x_1 \cdots x_n \not\sqsubseteq \llbracket M \rrbracket x_1 \cdots x_n$$
   in $D^\iota = \mathbb{N}_\bot$. (For $n = 0$, this is simply $g \not\sqsubseteq \llbracket M \rrbracket$.) Since $\llbracket M \rrbracket x_1 \cdots x_n \sqsubseteq g x_1 \cdots x_n$ and $\mathbb{N}_\bot$ is flat, we must have
   $$\llbracket M \rrbracket x_1 \cdots x_n = \bot \qquad \text{and} \qquad g x_1 \cdots x_n = j$$
   for some $j \in \mathbb{N}$.

2. **Stably larger total arguments.** For each $i \in \{1, \dots, n\}$, by Definition 3.1 (p. 7) there is a closed finite PCF-term $F_i : \sigma_i$ of some grade $k_i \ge 0$ with $\llbracket F_i \rrbracket = x_i$. By Theorem 4.12 (Game Term Theorem, p. 19), there is a game term $A_i : \sigma_i$ of grade $k_i$ with $F_i \cong A_i$, hence $\llbracket A_i \rrbracket = x_i$ (by Proposition 3.9, p. 9; note $A_i$ is closed since $F_i$ is closed and the construction of $\mathcal{G}^{\sigma_i}_{k_i}(F_i)$ preserves closedness).
   Let $B_i := \mathrm{comp}(A_i) : \sigma_i$ be the $0$-completion of Lemma 1(3). Because $B_i$ is obtained by replacing occurrences of $\bot$ in the macro expansion $\mathrm{exp}(A_i)$ of $A_i$ with the terms $Z^\tau$, we have $\mathrm{exp}(A_i) \prec B_i$. Since $\mathrm{exp}(A_i) \cong A_i$, Berry's syntactic monotony (Proposition 3.14, p. 10) gives
   $$x_i = \llbracket A_i \rrbracket = \llbracket \mathrm{exp}(A_i) \rrbracket \le \llbracket B_i \rrbracket =: y_i.$$
   Because $B_i$ is a closed PCF-term, $y_i \in D^{\sigma_i}$ (Definition 3.2, p. 7).

3. **Termination and contradiction.** By Lemma 1(3)–(4), $M \in \mathcal{R}_\sigma$ and $B_i \in \mathcal{R}_{\sigma_i}$ for all $i = 1, \dots, n$. Therefore $M B_1 \cdots B_n \in \mathcal{R}_\iota$, i.e., $M B_1 \cdots B_n \to^* m$ for some $m \in \mathbb{N}$. By Proposition 3.7 (p. 9) and semantic soundness of reduction (full abstraction, Proposition 3.9, p. 9),
   $$\llbracket M \rrbracket y_1 \cdots y_n = \llbracket M B_1 \cdots B_n \rrbracket = m \in \mathbb{N}.$$
   (For $n = 0$, this immediately gives $\bot = \llbracket M \rrbracket = m \in \mathbb{N}$, a contradiction.)
   For $n \ge 1$, since $(x_1, \dots, x_n) \le (y_1, \dots, y_n)$ and $\llbracket M \rrbracket \le g$, the uncurried characterization of $\le$ (Proposition 3.11, p. 10) gives
   $$\bot = \llbracket M \rrbracket x_1 \cdots x_n = (\llbracket M \rrbracket y_1 \cdots y_n) \sqcap (g x_1 \cdots x_n) = m \sqcap j.$$
   On the other hand, since $x_i \le y_i$ implies $x_i \sqsubseteq y_i$ and $\llbracket M \rrbracket \le g$ implies $\llbracket M \rrbracket \sqsubseteq g$ (Proposition 3.11), monotonicity yields
   $$m = \llbracket M \rrbracket y_1 \cdots y_n \sqsubseteq g y_1 \cdots y_n \qquad \text{and} \qquad j = g x_1 \cdots x_n \sqsubseteq g y_1 \cdots y_n.$$
   Because $D^\iota = \mathbb{N}_\bot$ is flat and $m, j \in \mathbb{N}$, this forces $m = g y_1 \cdots y_n = j$, so $m \sqcap j = j \in \mathbb{N}$, contradicting $\bot = m \sqcap j$.

4. **Open terms.** Note that `T3.tex` Definition 3.10 (L232–237) accidentally omits the pointwise $\le$ conjunct (without which even $\lambda z^\iota.\, \mathrm{if}\, z\, \mathrm{then}\, 0\, \mathrm{else}\, 0$ and $\lambda z^\iota.\, 0$ would satisfy the stated formula for $\sigma = \iota \to \iota$ despite being stably incomparable); the intended Berry stable order on $\mathrm{ENV} \to D^\sigma$ (matching Proposition 3.11, p. 10) is
   $$f \le g \iff (\forall \rho \in \mathrm{ENV},\; f \rho \le g \rho) \;\land\; (\forall \rho, \varepsilon \in \mathrm{ENV},\; \rho \le \varepsilon \implies f \rho = f \varepsilon \sqcap g \rho).$$
   Suppose $M : \sigma$ (with $\sigma = \sigma_1 \to \dots \to \sigma_n \to \iota$, $n \ge 0$) may have free variables and $\llbracket M \rrbracket < \llbracket N \rrbracket$ in $\mathrm{ENV} \to D^\sigma$ for some PCF-term $N : \sigma$. Let $z_1 : \tau_1, \dots, z_r : \tau_r$ list all variables in $\mathrm{FV}(M) \cup \mathrm{FV}(N)$, and form the closed terms $\widetilde{M} := \lambda z_1 \dots z_r.\, M$ and $\widetilde{N} := \lambda z_1 \dots z_r.\, N$ of type $\tau_1 \to \dots \to \tau_r \to \sigma_1 \to \dots \to \sigma_n \to \iota$. Fixing any base environment $\rho_0 \in \mathrm{ENV}$ (say $\rho_0(v) = \bot$ for all $v$), take any $(\vec{u}, \vec{a}) \le (\vec{v}, \vec{b})$ in $D^{\tau_1} \times \dots \times D^{\tau_r} \times D^{\sigma_1} \times \dots \times D^{\sigma_n}$, and set $\rho_u := \rho_0[z_1 := u_1, \dots, z_r := u_r]$ and $\rho_v := \rho_0[z_1 := v_1, \dots, z_r := v_r]$, so $\rho_u \le \rho_v$. By Proposition 3.7 (p. 9):
   - Since $\llbracket M \rrbracket \rho_u \le \llbracket N \rrbracket \rho_u$ and $\vec{a} \le \vec{b}$, uncurried Proposition 3.11 (p. 10) gives
     $$\llbracket \widetilde{M} \rrbracket \vec{u} \vec{a} = (\llbracket M \rrbracket \rho_u) \vec{a} = ((\llbracket M \rrbracket \rho_u) \vec{b}) \sqcap ((\llbracket N \rrbracket \rho_u) \vec{a}).$$
   - Since $\rho_u \le \rho_v$, the second conjunct gives $\llbracket M \rrbracket \rho_u = \llbracket M \rrbracket \rho_v \sqcap \llbracket N \rrbracket \rho_u$ in $D^\sigma$. Because $\sqcap$ on $D^\sigma$ is computed pointwise via $\inf^\sigma$ (Lemma 3.3, `T3.tex` L120–127, and `T3.tex` L59), evaluating at $\vec{b}$ gives $(\llbracket M \rrbracket \rho_u) \vec{b} = ((\llbracket M \rrbracket \rho_v) \vec{b}) \sqcap ((\llbracket N \rrbracket \rho_u) \vec{b})$.
   - Substituting and using monotonicity $(\llbracket N \rrbracket \rho_u) \vec{a} \sqsubseteq (\llbracket N \rrbracket \rho_u) \vec{b}$ (since $\vec{a} \le \vec{b} \implies \vec{a} \sqsubseteq \vec{b}$ by Proposition 3.11) yields
     $$\llbracket \widetilde{M} \rrbracket \vec{u} \vec{a} = ((\llbracket M \rrbracket \rho_v) \vec{b}) \sqcap ((\llbracket N \rrbracket \rho_u) \vec{b}) \sqcap ((\llbracket N \rrbracket \rho_u) \vec{a}) = ((\llbracket M \rrbracket \rho_v) \vec{b}) \sqcap ((\llbracket N \rrbracket \rho_u) \vec{a}) = \llbracket \widetilde{M} \rrbracket \vec{v} \vec{b} \sqcap \llbracket \widetilde{N} \rrbracket \vec{u} \vec{a}.$$
   By uncurried Proposition 3.11, $\llbracket \widetilde{M} \rrbracket \le \llbracket \widetilde{N} \rrbracket$ in $D^{\tau_1 \to \dots \to \tau_r \to \sigma}$. Moreover, since $\llbracket M \rrbracket \rho$ and $\llbracket N \rrbracket \rho$ depend only on $\rho(z_1), \dots, \rho(z_r)$ (by the definition of $\llbracket \cdot \rrbracket$, `T3.tex` L106 / p. 8), picking $\rho \in \mathrm{ENV}$ with $\llbracket M \rrbracket \rho \neq \llbracket N \rrbracket \rho$ and setting $u_i := \rho(z_i)$ yields $\llbracket \widetilde{M} \rrbracket \vec{u} = \llbracket M \rrbracket \rho \neq \llbracket N \rrbracket \rho = \llbracket \widetilde{N} \rrbracket \vec{u}$, so $\llbracket \widetilde{M} \rrbracket < \llbracket \widetilde{N} \rrbracket$. Since $\widetilde{M}$ is closed, $\mathbf{Y},\bot$-free, and has $\mathrm{pre}$ appearing only inside $N_1$ (or none at all if $M$ is $\mathrm{pre}$-free), this contradicts the closed case above.

5. **Transfer to total-$\mathrm{pre}$ PCF ($\mathrm{pre}_{\mathrm{total}}\, 0 \to 0$).** Partial-$\mathrm{pre}$ PCF and total-$\mathrm{pre}$ PCF are mutually faithfully interdefinable:
   $$\mathrm{pre}_{\mathrm{total}} \;\cong\; N_1 = \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, 0\, \mathrm{else}\, \mathrm{pre}_{\mathrm{partial}}\, x, \qquad \mathrm{pre}_{\mathrm{partial}} \;\cong\; \lambda x^\iota.\, \mathrm{if}\, x\, \mathrm{then}\, \bot^\iota\, \mathrm{else}\, \mathrm{pre}_{\mathrm{total}}\, x.$$
   Hence both languages share the exact same operational preorder/equivalence classes on closed terms, finite elements $F^\sigma$, f-models $D^\sigma$, and stable order $\le$ (in particular, all of Müller's §3–§4 results hold verbatim on the shared model). Given any $\mathbf{Y},\bot$-free total-$\mathrm{pre}$ PCF-term $M : \sigma$, let $\widehat{M}$ be the partial-$\mathrm{pre}$ term obtained by replacing every occurrence of $\mathrm{pre}_{\mathrm{total}}$ with $N_1$. Then $\widehat{M}$ is $\mathbf{Y},\bot$-free, has $\mathrm{pre}_{\mathrm{partial}}$ appearing only inside copies of $N_1$, and satisfies $\llbracket \widehat{M} \rrbracket = \llbracket M \rrbracket$ in every f-model $D$ (and similarly for any competing total-$\mathrm{pre}$ term $N$, $\llbracket \widehat{N} \rrbracket = \llbracket N \rrbracket$). Thus the unmodified partial-$\mathrm{pre}$ result above immediately implies that $M$ is stably maximal (in $D^\sigma$ for closed $M$, and against all PCF-terms $N$ for open $M$). $\square$
