# Counterexample to Completeness of $\mathfrak{MAC}$ for the Modal Aleatoric Calculus (`arXiv:1812.11741v1`)

**Verdict:** **DISPROVED (`CONJECTURE FALSE`)**. The equational system $\mathfrak{MAC}$ of French, Gozzard, and Reynolds, *"A modal aleatoric calculus for probabilistic reasoning: extended version"* (`arXiv:1812.11741v1`, long version of ICLA 2019, `AleatoryArxiv.tex:901–903`), is **incomplete** for $\mathbf{MAC}$:

The equation
$$(\bot \mid x \wedge x)_i \;\cong\; (\bot \mid x)_i \tag{$\dagger$}$$
(where $x \wedge x$ abbreviates $(x ? x : \bot)$) is **semantically valid** in every pointed probability model of $\mathbf{MAC}$, yet is **not derivable** in $\mathfrak{MAC}$ (even with full congruence added).

*(Note: A single-agent instance of $(\dagger)$ already suffices. Also, the proof uses a non-standard algebra over the lexicographic unit interval in the dual numbers $\mathbb{R}[\varepsilon]/(\varepsilon^2)$, which satisfies every axiom of $\mathfrak{AC}$ and **A0–A4**, all rules `Trans`, `Sym`, `Subs`, and congruence — showing that $\mathfrak{MAC}$ fails to capture the positivity/no-nilpotents property $E_w^i(x) > 0 \implies E_w^i(x \wedge x) > 0$ of real probabilities.)*

---

## 1. Semantic Validity of $(\dagger)$ in $\mathbf{MAC}$

Recall `Definition~\ref{def:semantics}` (`AleatoryArxiv.tex:234–249`): in any pointed probability model $P_w$ (with $\pi_i(w, u) \ge 0$ and $P_u(\alpha) \in [0, 1]$ for all $u \in W$ and all $\alpha \in \mathcal{MAC}$),
$$E_w^i(\alpha) = \sum_{u \in W} \pi_i(w, u) \cdot P_u(\alpha), \qquad P_w((\bot \mid \beta)_i) = \begin{cases} 0 & \text{if } E_w^i(\beta) > 0, \\ 1 & \text{if } E_w^i(\beta) = 0, \end{cases}$$
since $P_u(\bot \wedge \beta) = P_u(\bot) \cdot P_u(\beta) = 0$, so $E_w^i(\bot \wedge \beta) = 0$.

For $\beta = x \wedge x = (x ? x : \bot)$, we have $P_u(x \wedge x) = P_u(x)^2 + (1 - P_u(x)) \cdot 0 = P_u(x)^2$ for every $u \in W$. Because $\pi_i(w, u) \ge 0$ and $P_u(x) \in [0, 1]$ (in particular $t \ge 0$ and $t^2 = 0 \iff t = 0$):
$$\begin{aligned}
E_w^i(x \wedge x) = 0
&\iff \sum_{u \in W} \pi_i(w, u) P_u(x)^2 = 0 \\
&\iff \forall u \in W,\; \pi_i(w, u) > 0 \implies P_u(x) = 0 \\
&\iff \sum_{u \in W} \pi_i(w, u) P_u(x) = 0 \\
&\iff E_w^i(x) = 0.
\end{aligned}$$
Hence $P_w((\bot \mid x \wedge x)_i) = P_w((\bot \mid x)_i)$ in every pointed probability model $P_w$ (even allowing empty distributions $\pi_i(w, \cdot) \equiv 0$, where both expectations equal $0$ and both sides equal $1$). Thus $(\bot \mid x \wedge x)_i \cong (\bot \mid x)_i$. $\square$

---

## 2. Soundness Model $L$ Refuting $\mathfrak{MAC} \vdash (\dagger)$

Consider the commutative ring of dual numbers $R := \mathbb{R}[\varepsilon]/(\varepsilon^2)$, whose elements are written $a_0 + a_1 \varepsilon$ ($a_0, a_1 \in \mathbb{R}$) with
$$(a_0 + a_1 \varepsilon) + (b_0 + b_1 \varepsilon) = (a_0 + b_0) + (a_1 + b_1)\varepsilon, \qquad (a_0 + a_1 \varepsilon)(b_0 + b_1 \varepsilon) = a_0 b_0 + (a_0 b_1 + a_1 b_0)\varepsilon.$$
Endow $R$ with the total **lexicographic order** $\le_{\mathrm{lex}}$:
$$a_0 + a_1 \varepsilon \le_{\mathrm{lex}} b_0 + b_1 \varepsilon \iff (a_0 < b_0) \;\vee\; (a_0 = b_0 \wedge a_1 \le b_1).$$
Note that $(R, +, \le_{\mathrm{lex}})$ is a totally ordered abelian group, and multiplying an inequality $u \le_{\mathrm{lex}} v$ by any $w \ge_{\mathrm{lex}} 0$ preserves it:
- Write $d = v - u \ge_{\mathrm{lex}} 0$. Either $d_0 > 0, w_0 > 0 \implies (dw)_0 > 0$; or $d_0 = 0, d_1 \ge 0, w_0 > 0 \implies (dw)_0 = 0, (dw)_1 = d_1 w_0 \ge 0$; or $d_0 > 0, w_0 = 0, w_1 \ge 0 \implies (dw)_0 = 0, (dw)_1 = d_0 w_1 \ge 0$; or $d_0 = w_0 = 0 \implies dw = 0$.

Define the carrier set (the lexicographic unit interval):
$$L := \{u \in R : 0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} 1\} = \{a_0 + a_1 \varepsilon \in R : 0 < a_0 < 1, \text{ or } (a_0 = 0 \wedge a_1 \ge 0), \text{ or } (a_0 = 1 \wedge a_1 \le 0)\}.$$

Define the operations on $L$:
- $\top^L := 1 = 1 + 0\varepsilon$, $\bot^L := 0 = 0 + 0\varepsilon$.
- $\mathrm{ite}^L(x, y, z) := xy + (1 - x)z$ (computed in $R$).
- For every agent index $i$, define $\mathrm{cond}_i^L(x, y) := \mathrm{div}(xy, y)$, where for $u, v \in L$ with $u \le_{\mathrm{lex}} v$:
  $$\mathrm{div}(u, v) := \begin{cases}
    \dfrac{u_0}{v_0} + \dfrac{u_1 v_0 - u_0 v_1}{v_0^2}\,\varepsilon & \text{if } v_0 > 0, \\[8pt]
    \dfrac{u_1}{v_1} + 0\,\varepsilon & \text{if } v_0 = 0 \text{ and } v_1 > 0, \\[6pt]
    1 + 0\,\varepsilon & \text{if } v_0 = 0 \text{ and } v_1 = 0.
  \end{cases}$$

*(Note: when $v_0 > 0$, $\mathrm{div}(u, v) = u \cdot v^{-1}$ in $R$, since $v^{-1} = \frac{1}{v_0} - \frac{v_1}{v_0^2}\varepsilon$.)*

### Verification 1: Closure of $L$ under all operations

1. **Multiplication and $1 - x$:** If $x \in L$, then $0 \le_{\mathrm{lex}} 1 - x \le_{\mathrm{lex}} 1$, so $1 - x \in L$. If $x, y \in L$, then $0 \le_{\mathrm{lex}} xy \le_{\mathrm{lex}} y \le_{\mathrm{lex}} 1$ (since $x \ge_{\mathrm{lex}} 0, y \ge_{\mathrm{lex}} 0, 1 - x \ge_{\mathrm{lex}} 0$), so $xy \in L$.
2. **$\mathrm{ite}^L$:** If $x, y, z \in L$, then $0 \le_{\mathrm{lex}} xy \le_{\mathrm{lex}} x$ and $0 \le_{\mathrm{lex}} (1 - x)z \le_{\mathrm{lex}} 1 - x$, so summing gives $0 \le_{\mathrm{lex}} xy + (1 - x)z \le_{\mathrm{lex}} 1$, hence $\mathrm{ite}^L(x, y, z) \in L$.
3. **$\mathrm{div}$ (and hence $\mathrm{cond}_i^L$):** Let $u, v \in L$ with $0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} v$.
   - If $v = 0$: $\mathrm{div}(u, 0) = 1 \in L$.
   - If $v_0 = 0, v_1 > 0$: then $0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} v$ forces $u_0 = 0$ and $0 \le u_1 \le v_1$, so $0 \le u_1/v_1 \le 1$, hence $\mathrm{div}(u, v) = (u_1/v_1) + 0\varepsilon \in L$.
   - If $v_0 > 0$: then $0 \le u_0 \le v_0$, so $0 \le u_0/v_0 \le 1$. If $u_0 = 0$, then $u_1 \ge 0$ and the $\varepsilon$-part is $u_1/v_0 \ge 0$, so $\mathrm{div}(u, v) \in L$. If $u_0 = v_0$, then $u_1 \le v_1$ and the $\varepsilon$-part is $(u_1 - v_1)/v_0 \le 0$, so $\mathrm{div}(u, v) \in L$. If $0 < u_0 < v_0$, then $\mathrm{div}(u, v) \in L$ for any $\varepsilon$-part.
   For any $x, y \in L$, we have $0 \le_{\mathrm{lex}} xy \le_{\mathrm{lex}} y$, so $\mathrm{cond}_i^L(x, y) = \mathrm{div}(xy, y) \in L$.

### Verification 2: Algebraic lemmas on $\mathrm{div}$

- **(D1) Additivity (for $v \neq 0$):** If $u, u', v \in L$ with $0 \le_{\mathrm{lex}} u, u'$ and $u + u' \le_{\mathrm{lex}} v$, and $v \neq 0$, then $\mathrm{div}(u + u', v) = \mathrm{div}(u, v) + \mathrm{div}(u', v)$.
  - *Proof:* If $v_0 > 0$, $(u + u')v^{-1} = uv^{-1} + u'v^{-1}$ in $R$. If $v_0 = 0, v_1 > 0$, then $u_0 = u'_0 = 0$, and $(u_1 + u'_1)/v_1 = u_1/v_1 + u'_1/v_1$. $\square$
- **(D2) Complement (for $v \neq 0$):** If $0 \le_{\mathrm{lex}} u \le_{\mathrm{lex}} v$ and $v \neq 0$, then $1 - \mathrm{div}(u, v) = \mathrm{div}(v - u, v)$.
  - *Proof:* Immediate from **(D1)** applied to $u$ and $v - u$, since $\mathrm{div}(v, v) = 1$ (check: if $v_0 > 0$, $v v^{-1} = 1$; if $v_0 = 0, v_1 > 0$, $v_1/v_1 = 1$). $\square$
- **(D3) Chain rule (for $v \neq 0$):** If $0 \le_{\mathrm{lex}} r \le_{\mathrm{lex}} p \le_{\mathrm{lex}} v$ in $L$ and $v \neq 0$, then
  $$\mathrm{div}(p, v) \cdot \mathrm{div}(r, p) = \mathrm{div}(r, v).$$
  - *Proof by cases:*
    1. $p = 0$: then $r = 0$, $\mathrm{div}(0, v) = 0$ (since $v \neq 0$), and $\mathrm{div}(0, 0) = 1$, so $0 \cdot 1 = 0 = \mathrm{div}(0, v)$.
    2. $p_0 = 0, p_1 > 0, v_0 > 0$: then $r_0 = 0$, $\mathrm{div}(p, v) = (p_1/v_0)\varepsilon$, and $\mathrm{div}(r, p) = r_1/p_1$, so their product is $(r_1/v_0)\varepsilon = \mathrm{div}(r, v)$.
    3. $p_0 = 0, p_1 > 0, v_0 = 0, v_1 > 0$: then $r_0 = 0$, $\mathrm{div}(p, v) = p_1/v_1$, and $\mathrm{div}(r, p) = r_1/p_1$, so their product is $r_1/v_1 = \mathrm{div}(r, v)$.
    4. $p_0 > 0, v_0 > 0$: in $R$, $(pv^{-1})(rp^{-1}) = rv^{-1} = \mathrm{div}(r, v)$. $\square$

### Verification 3: Every axiom of $\mathfrak{MAC}$ holds identically in $L$

Recall `AleatoryArxiv.tex:428–447, 791–798` (note line 798 writes `{\bf A0}-{\bf A5}`, a typo for `{\bf A0}-{\bf A4}`, as only `A0`–`A4` are defined, matching lines 829 and 896).

1. **$\mathfrak{AC}$ axioms (`id`, `vacuous`, `ignore`, `always`, `never`, `tree`, `swap`):**
   Every axiom holds identically in any commutative ring $R$ with $1$ for $\mathrm{ite}(x, y, z) = xy + (1 - x)z$:
   - `id`: $x = x$.
   - `vacuous`: $x \cdot 1 + (1 - x) \cdot 0 = x$.
   - `ignore`: $xy + (1 - x)y = y$.
   - `always`: $1 \cdot x + 0 \cdot y = x$.
   - `never`: $0 \cdot x + 1 \cdot y = y$.
   - `tree`: Note $1 - (xy + (1 - x)z) = x(1 - y) + (1 - x)(1 - z)$, so $(xy + (1 - x)z)p + (1 - xy - (1 - x)z)q = x(yp + (1 - y)q) + (1 - x)(zp + (1 - z)q)$.
   - `swap`: $x(yp + (1 - y)q) + (1 - x)(yr + (1 - y)s) = y(xp + (1 - x)r) + (1 - y)(xq + (1 - x)s)$.
2. **Axiom A0:** $(\mathrm{ite}(x, y, z) \mid c)_i \simeq \mathrm{ite}((x \mid c)_i,\; (y \mid \mathrm{ite}(x, c, \bot))_i,\; (z \mid \mathrm{ite}(x, \bot, c))_i)$.
   Set $v := c$, $p_1 := xc = \mathrm{ite}^L(x, c, 0)$, $p_2 := (1 - x)c = \mathrm{ite}^L(x, 0, c)$, $r_1 := yxc$, $r_2 := z(1 - x)c$. Note $0 \le_{\mathrm{lex}} r_k \le_{\mathrm{lex}} p_k \le_{\mathrm{lex}} v$ ($k = 1, 2$), $p_1 + p_2 = v$, and $r_1 + r_2 = (xy + (1 - x)z)c = \mathrm{ite}^L(x, y, z)c$.
   - If $v = 0$: $p_1 = p_2 = r_1 = r_2 = 0$, so $\mathrm{LHS} = \mathrm{div}(0, 0) = 1 = \mathrm{ite}^L(1, 1, 1) = \mathrm{RHS}$.
   - If $v \neq 0$: by **(D2)**, **(D3)**, and **(D1)**,
     $$\begin{aligned}
     \mathrm{RHS} &= \mathrm{div}(p_1, v)\,\mathrm{div}(r_1, p_1) + \big(1 - \mathrm{div}(p_1, v)\big)\,\mathrm{div}(r_2, p_2) \\
     &= \mathrm{div}(p_1, v)\,\mathrm{div}(r_1, p_1) + \mathrm{div}(p_2, v)\,\mathrm{div}(r_2, p_2) \\
     &= \mathrm{div}(r_1, v) + \mathrm{div}(r_2, v) = \mathrm{div}(r_1 + r_2, v) = \mathrm{LHS}.
     \end{aligned}$$
3. **Axiom A1:** $(\bot \mid x)_i \wedge (x \mid y)_i \simeq (\bot \mid x \vee y)_i$ (where $x \vee y = \mathrm{ite}(x, \top, y)$).
   Note $\mathrm{cond}_i^L(0, u) = \mathrm{div}(0, u) = 1$ if $u = 0$, else $0$. Also $x \vee^L y = x + (1 - x)y \ge_{\mathrm{lex}} 0$; since both summands are $\ge_{\mathrm{lex}} 0$, we have $x + (1 - x)y = 0 \iff x = 0 \wedge (1 - x)y = 0 \iff x = 0 \wedge y = 0$.
   - If $x = 0, y = 0$: $\mathrm{LHS} = 1 \cdot 1 = 1 = \mathrm{div}(0, 0) = \mathrm{RHS}$.
   - If $x = 0, y \neq 0$: $\mathrm{LHS} = 1 \cdot \mathrm{div}(0, y) = 0 = \mathrm{div}(0, y) = \mathrm{RHS}$.
   - If $x \neq 0$: then $x \vee^L y \neq 0$, so $\mathrm{LHS} = 0 \cdot \mathrm{cond}_i^L(x, y) = 0 = \mathrm{div}(0, x \vee^L y) = \mathrm{RHS}$.
4. **Axiom A2 (printed typo + repaired axiom):** `AleatoryArxiv.tex:793` prints $(\bot \mid x)_i \simeq \mathrm{ite}((\bot \mid x)_i, (\bot \mid x)_i, \neg(\bot \mid x)_i)$, which is itself unsound as printed (at $p := (\bot \mid x)_i = 0$, e.g. $x = \top$, $\mathrm{LHS} = 0$ while $\mathrm{RHS} = \mathrm{ite}(0, 0, 1) = 1$). The intended axiom encoding $p \in \{0, 1\}$ is $p \simeq \mathrm{ite}(p, p, \bot)$ (i.e. $p = p^2$, equivalently $p \simeq p \wedge p$ or $p \simeq \mathrm{ite}(p, \top, p)$). In $L$, $p := \mathrm{cond}_i^L(0, x) \in \{0, 1\}$ for every $x \in L$, so **every** sound formula characterizing $p \in \{0, 1\}$ (in particular $\mathrm{ite}^L(p, p, 0) = p^2 = p$ and $\mathrm{ite}^L(p, 1, p) = p + (1 - p)p = p$) holds identically in $L$! *(Our refutation therefore disproves completeness of the **repaired** system $\mathfrak{MAC}' = \mathfrak{AC} + \{\mathbf{A0}, \mathbf{A1}, \mathbf{A2}', \mathbf{A3}, \mathbf{A4}\}$ — and in fact of $\mathfrak{AC} + \{\mathbf{A0}, \mathbf{A1}, \mathbf{A3}, \mathbf{A4}\}$ plus **all** sound equations stating $(\bot \mid x)_i \in \{0, 1\}$!)*
5. **Axiom A3:** $(\top \mid x)_i \simeq \top$.
   $\mathrm{cond}_i^L(1, x) = \mathrm{div}(x, x) = 1$ for all $x \in L$ (checked for $x_0 > 0$, $x_0 = 0 < x_1$, and $x = 0$).
6. **Axiom A4:** $(x \mid \bot)_i \simeq \top$.
   $\mathrm{cond}_i^L(x, 0) = \mathrm{div}(0, 0) = 1$ for all $x \in L$.
7. **Inference rules (`Trans`, `Sym`, `Subs`, and congruence):**
   Define $\alpha \equiv_L \beta$ iff $\lsem \alpha \rsem_\rho = \lsem \beta \rsem_\rho$ for every variable assignment $\rho : X \to L$. Because $\equiv_L$ is defined by universal equality in a total algebra $(L, 0, 1, \mathrm{ite}^L, \{\mathrm{cond}_i^L\}_i)$, it is reflexive, symmetric (`Sym`), transitive (`Trans`), a congruence for every connective, and closed under uniform substitution (`Subs`: if $\alpha \equiv_L \beta$ and $\gamma \equiv_L \delta$, then for every $\rho$, $\lsem \alpha[x \backslash \gamma] \rsem_\rho = \lsem \alpha \rsem_{\rho[x \mapsto \lsem \gamma \rsem_\rho]} = \lsem \beta \rsem_{\rho[x \mapsto \lsem \delta \rsem_\rho]} = \lsem \beta[x \backslash \delta] \rsem_\rho$).

Therefore, by induction on derivation length:
$$\mathfrak{MAC} \vdash \alpha \simeq \beta \implies \alpha \equiv_L \beta.$$

### Verification 4: Failure of $(\dagger)$ in $L$

Evaluate both sides of $(\dagger)$ under the assignment $\rho(x) := \varepsilon = 0 + 1\varepsilon \in L$:
- $\lsem x \rsem_\rho = \varepsilon \neq 0$, so
  $$\lsem (\bot \mid x)_i \rsem_\rho = \mathrm{div}(0, \varepsilon) = \frac{0}{1} + 0\varepsilon = 0.$$
- $\lsem x \wedge x \rsem_\rho = \mathrm{ite}^L(\varepsilon, \varepsilon, 0) = \varepsilon \cdot \varepsilon = \varepsilon^2 = 0$, so
  $$\lsem (\bot \mid x \wedge x)_i \rsem_\rho = \mathrm{div}(0, 0) = 1.$$

Since $0 \neq 1$ in $L$, we have $(\bot \mid x \wedge x)_i \not\equiv_L (\bot \mid x)_i$, and therefore
$$\mathfrak{MAC} \not\vdash (\bot \mid x \wedge x)_i \simeq (\bot \mid x)_i.$$

Hence $\mathfrak{MAC}$ is **not complete** for $\mathbf{MAC}$. $\square$

---

## Remark: Even Adding $(\bot \mid x \wedge x)_i \simeq (\bot \mid x)_i$?

The same dual-number idea extends to $\mathbb{R}[\varepsilon]/(\varepsilon^m)$ (killing $x^m$ while keeping $x^{m-1} \neq 0$, e.g. at $x = \varepsilon^2$ in $\mathbb{R}[\varepsilon]/(\varepsilon^3)$ where $(\bot \mid x)_i = 0$ and $(\bot \mid x \wedge x)_i = 1$). Notice that $(\dagger)$ implies $(\bot \mid x^{2^k})_i \simeq (\bot \mid x)_i$ by induction, so adding $(\dagger)$ rules out nilpotents in $\mathbb{R}[\varepsilon]/(\varepsilon^m)$; whether adding $(\dagger)$ (or a positivity/Archimedean axiom) suffices for completeness remains open and is outside the scope of this refutation.

---

## Exact Verification (`verify.py`)

Run:
```bash
.venv/bin/python -B -W error -u targets/french-1812.11741-mac-completeness/verify.py
```
Using pure stdlib `fractions.Fraction` (zero floating point!), `verify.py` tests a finite grid $G \subset L$ of 35 dual numbers covering $a_0 \in \{0, 1/3, 1/2, 2/3, 1\}$ and boundary/interior $a_1 \in \{-2, -1, 0, 1, 2\}$ (including $\varepsilon = 0 + 1\varepsilon$, $2\varepsilon$, $1 - \varepsilon$, $1 - 2\varepsilon$) for:
- Closure of $L$ under $1 - x$, $xy$, $\mathrm{ite}^L$, and $\mathrm{cond}_i^L$ on all triples/pairs.
- All 3 algebraic lemmas **(D1)**, **(D2)**, **(D3)** exhaustively.
- All 7 $\mathfrak{AC}$ axioms and all 5 $\mathfrak{MAC}$ axioms **A0–A4** exhaustively (note A0 tested on a broad deterministic subset of $G^4$ plus all boundary tuples containing $0, \varepsilon, 2\varepsilon, 1-\varepsilon, 1$).
- Semantic validity of $(\dagger)$ on finite multi-world probability models (exact `Fraction`), and exact failure $0 \neq 1$ in $L$ at $x = \varepsilon$ (and at $x = 2\varepsilon$, $x = \frac{1}{2}\varepsilon$).
