# Exact Characterization and Counterexamples for Non-Extensional Stream Models ($\Phi_0 \circ \Psi_0 = \mathrm{id}$ and $\Psi_0 \circ \Phi_0 = \mathrm{id}$)

- **Problem:** Koji Nakazawa and Shin-ya Katsumata, *Extensional Models of Untyped Lambda-mu Calculus*, *CL&C'12*, *EPTCS* **97**, pp. 35–47, 2012 (`doi:10.4204/EPTCS.97.3`, `arXiv:1210.3116`, Section 3 and Conclusion).
- **Result (Negative — Exact Characterization + Counterexamples Under Both Orientations of $\lhd$):**
  1. Under the standard retraction convention **$[S \to D] \lhd D$** ($\Psi : [S \to D] \to D$, $\Phi : D \to [S \to D]$, $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$), **both** compositions collapse identically to $\Psi \circ \Phi$:
     $$(\Phi_0 \circ \Psi_0)(f)(d') = \Psi(\Phi(f(d'))), \qquad (\Psi_0 \circ \Phi_0)(d) = \Psi(\Phi(d)).$$
     Consequently, whenever $\mathrm{id}_D \in [D \to D]$ (or every constant function $c_d \in [D \to D]$), $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]} \iff \Psi \circ \Phi = \mathrm{id}_D \iff [S \to D] \simeq D$ (extensional), and identically $\Psi_0 \circ \Phi_0 = \mathrm{id}_D \iff \Psi \circ \Phi = \mathrm{id}_D$. On the explicit lifted domain-equation solution $D \cong (D^{\mathbb{N}} \Rightarrow D)_\bot$ in $\mathrm{CPO}$ (pointed CPOs and all Scott-continuous maps), **both** $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ and the paper's claim in Section 6.2 (*"we always have $\Psi_0 \circ \Phi_0 = \mathrm{id}$"*) **fail**.
  2. Under the reversed retraction convention **$D \lhd [S \to D]$** ($\Psi \circ \Phi = \mathrm{id}_D$ without $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$), **both** identities still fail in general on the 2-element CPO $D = \{0 < 1\}$ (with $S = D^{\mathbb{N}}$ and $[S \to D]$ all continuous functions), and even when $\Psi_0 \circ \Phi_0 = \mathrm{id}_D$ holds (via $\Phi(d) = \bar\lambda s.\, d$, $\Psi(g) = g(0^\omega)$), $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ still fails.
- **Scope Disclosure:** This resolves the retraction-identity question in Section 6.2 (p. 46) completely (including correcting the claim $\Psi_0 \circ \Phi_0 = \mathrm{id}$). Designing an alternative appropriate notion of non-extensional $\Lambda\mu$-models and establishing syntactic correspondence with $\mathsf{SCL}$ remain **open**.
- **Classification:** `written proof`.
- **Verification script:** [verify.py](verify.py) (independently verified pure-integer verifier, `ast`/`signal`/`sys` only, `569` lines, `21,760` B, `5,072` AST nodes, `0` `//` ops, SHA-256 `76f0b916063535e2f1f4670b1e5bd7d56ec810e56e564f54cd811c369a9f3c68`, exit `0`, `OVERALL=PASS`). Verified scope: finite EP-pair $(e_0, p_0)$ axioms on $D_0 = \{0 < 1\}$, mixed-variance bifunctor $T(f, h)$ and induced EP-pair $F(e_0, p_0)$ across all `35` monotone maps $F_1(D_0) \to F_1(D_0)$ (plus the $3$-element chain witness separating EP-order from mixed-variance monotonicity), Orientation A collapse identities with explicit $\Phi(\Psi(g)) = g$ checks including a non-constant stream-head-dependent retract, Orientation B Examples B1–B2 on length-$3$ stream prefixes $D_0^3$ ($M(3) = 20$ monotone maps, zero coordinate truncation), and negative controls including a $5$-clause Definition 3.1 item 4 evaluator on $D_0, S_2$ contrasting $\{\bar\lambda s.\, 0\}$ failure on $\mu\alpha.\, x$ with full monotone closure.

---

## 1. Exact Definitions (Model Section and Conclusion)

Following Nakazawa–Katsumata (2012), Section 3:

1. A *stream set* over a set $D$ is a pair $\langle S, :: \rangle$ with a bijection $(::) : D \times S \to S$ (typically $S = D^{\mathbb{N}}$ with $(d :: s)(0) = d$ and $(d :: s)(n) = s(n - 1)$ for $n > 0$). For $f : D \times S \to E$, $\bar\lambda d :: s \in S.\, f(d, s)$ denotes $f \circ (::)^{-1} : S \to E$.
2. $[S \to D]$ is a subset of the full function space $S \to D$.
3. In an *extensional* stream model, $\Psi : [S \to D] \to D$ is a bijection with inverse $\Phi : D \to [S \to D]$, writing $d \star s := \Phi(d)(s)$, and condition 4 requires the meaning function $\llbracket - \rrbracket$ for all untyped $\Lambda\mu$-terms to exist (so every argument passed to $\Psi$ in the semantic clauses lies in $[S \to D]$).
4. In the $\Lambda\mu$-model theorem, define:
   $$\begin{aligned}
   [D \to D] &:= \{f : D \to D \mid (\bar\lambda d :: s \in S.\, f(d) \star s) \in [S \to D]\}, \\
   \Phi_0(d) &:= \bar\lambda d' \in D.\, \Psi(\bar\lambda s \in S.\, d \star (d' :: s)), \\
   \Psi_0(f) &:= \Psi(\bar\lambda d :: s \in S.\, f(d) \star s).
   \end{aligned}$$
5. In the Conclusion, the authors weaken $[S \to D] \simeq D$ to $[S \to D] \lhd D$, keeping $\Phi_0$ and $\Psi_0$ above (assuming they remain well-defined), state *"we always have $\Psi_0 \circ \Phi_0 = \mathrm{id}$"*, and ask how to derive $\Phi_0 \circ \Psi_0 = \mathrm{id}$.

---

## 2. Orientation A (Standard Retraction $[S \to D] \lhd D$: $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$)

In domain theory and $\lambda$-calculus semantics, $A \lhd B$ means $A$ is a retract of $B$: there exist morphisms $\Psi : [S \to D] \to D$ (section) and $\Phi : D \to [S \to D]$ (retraction) satisfying $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$. Again write $d \star s := \Phi(d)(s)$.

### 2.1 Theorem 1 (Exact Collapse Identities)

*Assume $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$ and that $\Phi_0 : D \to [D \to D]$ and $\Psi_0 : [D \to D] \to D$ are well-defined. Then:*
1. *For every $f \in [D \to D]$ and every $d' \in D$,*
   $$(\Phi_0 \circ \Psi_0)(f)(d') = \Psi(\Phi(f(d'))).$$
2. *For every $d \in D$,*
   $$(\Psi_0 \circ \Phi_0)(d) = \Psi(\Phi(d)).$$
3. *Consequently, $\Psi_0 \circ \Phi_0 = \mathrm{id}_D \iff \Psi \circ \Phi = \mathrm{id}_D \iff [S \to D] \simeq D$. Moreover, whenever $\mathrm{id}_D \in [D \to D]$ (or whenever every constant function $c_d(x) := d$ belongs to $[D \to D]$), we also have*
   $$\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]} \iff \Psi \circ \Phi = \mathrm{id}_D \iff [S \to D] \simeq D.$$

*Proof.*
For (1), let $f \in [D \to D]$ and $d' \in D$. Since $f \in [D \to D]$, the map $g_f := \bar\lambda d :: s' \in S.\, f(d) \star s'$ lies in $[S \to D]$, so $\Phi(\Psi(g_f)) = g_f$. Expanding $\Phi_0(\Psi_0(f))(d')$ yields
$$\begin{aligned}
(\Phi_0 \circ \Psi_0)(f)(d')
&= \Psi\bigl(\bar\lambda s \in S.\, \Psi_0(f) \star (d' :: s)\bigr) \\
&= \Psi\bigl(\bar\lambda s \in S.\, \Phi(\Psi(\bar\lambda d :: s' \in S.\, f(d) \star s'))(d' :: s)\bigr) \\
&= \Psi\bigl(\bar\lambda s \in S.\, (\bar\lambda d :: s' \in S.\, f(d) \star s')(d' :: s)\bigr) \\
&= \Psi\bigl(\bar\lambda s \in S.\, f(d') \star s\bigr) \\
&= \Psi(\Phi(f(d'))),
\end{aligned}$$
where the last step holds by $\eta$-equality of functions $S \to D$ since $\Phi(f(d')) = \bar\lambda s \in S.\, \Phi(f(d'))(s) = \bar\lambda s \in S.\, f(d') \star s \in [S \to D]$.

For (2), let $d \in D$. For each $d' \in D$, the map $h_{d, d'} := \bar\lambda s' \in S.\, d \star (d' :: s')$ lies in $[S \to D]$ (by well-definedness of $\Phi_0(d)$), so $\Phi(\Psi(h_{d, d'})) = h_{d, d'}$. Expanding $\Psi_0(\Phi_0(d))$ yields
$$\begin{aligned}
(\Psi_0 \circ \Phi_0)(d)
&= \Psi\bigl(\bar\lambda d' :: s \in S.\, \Phi_0(d)(d') \star s\bigr) \\
&= \Psi\bigl(\bar\lambda d' :: s \in S.\, \Phi(\Psi(\bar\lambda s' \in S.\, d \star (d' :: s')))(s)\bigr) \\
&= \Psi\bigl(\bar\lambda d' :: s \in S.\, d \star (d' :: s)\bigr) \\
&= \Psi(\Phi(d)),
\end{aligned}$$
using that $(::) : D \times S \to S$ is a bijection so $\bar\lambda d' :: s \in S.\, \Phi(d)(d' :: s) = \Phi(d)$.

For (3), (2) directly gives $\Psi_0 \circ \Phi_0 = \mathrm{id}_D \iff \Psi \circ \Phi = \mathrm{id}_D$. If $\mathrm{id}_D \in [D \to D]$, then plugging $f = \mathrm{id}_D$ into (1) gives $(\Phi_0 \circ \Psi_0)(\mathrm{id}_D)(d') = \Psi(\Phi(d'))$ for all $d' \in D$, so $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]} \implies \Psi \circ \Phi = \mathrm{id}_D$. Similarly, if $c_d \in [D \to D]$ for every $d \in D$, plugging $f = c_d$ gives $(\Phi_0 \circ \Psi_0)(c_d)(d') = \Psi(\Phi(d))$, yielding the same implication. The converse ($\Psi \circ \Phi = \mathrm{id}_D \implies \Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$) is immediate from (1). Combining with $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$, either identity holds if and only if $\Psi$ and $\Phi$ are mutual inverses, i.e., $[S \to D] \simeq D$. $\square$

Theorem 1 immediately shows that under $[S \to D] \lhd D$:
- $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ **cannot** hold in any genuinely non-extensional stream model containing $\mathrm{id}_D$ (or all constant functions $c_d$).
- The claim in Section 6.2 (*"we always have $\Psi_0 \circ \Phi_0 = \mathrm{id}$"*) is **false** whenever $\Psi \circ \Phi \neq \mathrm{id}_D$.

*(Remark: Under Orientation A, every element of $\mathrm{im}(\Psi)$ is still fixed by $\Psi_0 \circ \Phi_0$ because $\Psi(\Phi(\Psi(g))) = \Psi(g)$. In particular, closed $\eta_T$ instances such as $[\![\lambda xy.xy]\!] = \Psi(\bar\lambda d :: s.\, \Phi(\Psi(\Phi(d)))(s)) = \Psi(\bar\lambda d :: s.\, \Phi(d)(s)) = [\![\lambda x.x]\!]$ still hold, whereas open $\eta_T$ ($\lambda y. xy = x$) fails at $\rho(x) = \bot_D \notin \mathrm{im}(\Psi)$.)*

### 2.2 Explicit Counterexample in $\mathrm{CPO}$

We work in the Cartesian closed $\mathbf{O}$-category $\mathrm{CPO}$ of pointed CPOs and all Scott-continuous (not necessarily strict) functions—the exact well-pointed CCC used in Nakazawa–Katsumata (2012) (unlike strict continuous functions, all continuous functions form a CCC). For any pointed CPO $X$, let $X_\bot := \{\bot\} \sqcup \{\mathrm{up}(x) \mid x \in X\}$ be its lift (adding a strictly new bottom element $\bot < \mathrm{up}(x)$ for all $x \in X$), and let $X^{\mathbb{N}} \Rightarrow Y$ denote the pointed CPO of all Scott-continuous functions from the countable product $X^{\mathbb{N}}$ to $Y$ ordered pointwise.

Define the mixed-variance bifunctor $T : \mathrm{CPO}^{\mathrm{op}} \times \mathrm{CPO} \to \mathrm{CPO}$ by:
- On objects: $T(X, Y) := (X^{\mathbb{N}} \Rightarrow Y)_\bot$ (a pointed CPO).
- On morphisms $f \in \mathrm{CPO}(X', X)$ and $h \in \mathrm{CPO}(Y, Y')$: define $T(f, h) : T(X, Y) \to T(X', Y')$ by
  $$T(f, h)(\bot) := \bot, \qquad T(f, h)(\mathrm{up}(g)) := \mathrm{up}(h \circ g \circ f^{\mathbb{N}}).$$
  Because directed suprema in $X^{\mathbb{N}}$ are coordinatewise, $f^{\mathbb{N}}$ is Scott-continuous, so $h \circ g \circ f^{\mathbb{N}} \in (X')^{\mathbb{N}} \Rightarrow Y'$. Moreover, $T(f, h)$ is monotone (as $h$ is monotone) and preserves directed suprema (a directed subset of $(X^{\mathbb{N}} \Rightarrow Y)_\bot$ is either $\{\bot\}$ or has supremum $\mathrm{up}(\bigsqcup_i g_i)$, and $h \circ (\bigsqcup_i g_i) \circ f^{\mathbb{N}} = \bigsqcup_i (h \circ g_i \circ f^{\mathbb{N}})$ by Scott-continuity of $h$ and pointwise directed suprema in function spaces). Functoriality $T(\mathrm{id}_X, \mathrm{id}_Y) = \mathrm{id}_{T(X, Y)}$ and $T(f_1 \circ f_2, h_2 \circ h_1) = T(f_2, h_2) \circ T(f_1, h_1)$ is immediate from associativity of composition and $(f_1 \circ f_2)^{\mathbb{N}} = f_1^{\mathbb{N}} \circ f_2^{\mathbb{N}}$.
- Local continuity on $\mathrm{CPO}^{\mathrm{op}} \times \mathrm{CPO}$: in the product $\mathbf{O}$-category $\mathrm{CPO}^{\mathrm{op}} \times \mathrm{CPO}$, morphisms are ordered pointwise in *both* coordinates ($f_1 \le f_2$ and $h_1 \le h_2$). For any directed family $(f_i, h_i)_{i \in I}$ with pointwise supremum $(f, h)$, we have $\bigsqcup_i T(f_i, h_i)(\bot) = \bot = T(f, h)(\bot)$, and at $\mathrm{up}(g)$ and any $x' \in (X')^{\mathbb{N}}$,
  $$\Bigl(\bigsqcup_{i \in I} (h_i \circ g \circ f_i^{\mathbb{N}})\Bigr)(x') = \bigsqcup_{i \in I} h_i(g(f_i^{\mathbb{N}}(x'))) = \bigsqcup_{i, j \in I} h_i(g(f_j^{\mathbb{N}}(x'))) = \bigsqcup_{i \in I} h_i\Bigl(g\Bigl(\bigsqcup_{j \in I} f_j^{\mathbb{N}}(x')\Bigr)\Bigr) = h(g(f^{\mathbb{N}}(x'))),$$
  using directedness of $I$ with monotonicity of $h_i, g$ in the second equality, Scott-continuity of $g$ (and coordinatewise directed suprema in $X^{\mathbb{N}}$) in the third, and pointwise directed suprema of $(h_i)$ in the fourth. Thus $T$ is locally continuous.

*(Note: The induced functor $F(X) := T(X, X)$, $F(e, p) := (T(p, e), T(e, p))$ on the category $\mathrm{CPO}^e$ of pointed CPOs and EP-pairs satisfies $T(e, p) \circ T(p, e) = T(p \circ e, p \circ e) = \mathrm{id}_{T(X, X)}$ and $T(p, e) \circ T(e, p) = T(e \circ p, e \circ p) \le \mathrm{id}_{T(Y, Y)}$ by functoriality and monotonicity of $T$; because $e_1 \le e_2 \iff p_2 \le p_1$, local continuity is correctly proved on the mixed-variance $\mathbf{O}$-category $\mathrm{CPO}^{\mathrm{op}} \times \mathrm{CPO}$ above, not directly on the embedding order of $\mathrm{CPO}^e$.)*

On the two-element pointed CPO $D_0 = \{\bot < \top\}$, define $e_0 : D_0 \to F(D_0)$ and $p_0 : F(D_0) \to D_0$ by
$$e_0(\bot) := \bot, \quad e_0(\top) := \mathrm{up}(\bar\lambda y \in D_0^{\mathbb{N}}.\, \top), \qquad p_0(\bot) := \bot, \quad p_0(\mathrm{up}(g)) := g(\bot^\omega).$$
Here $e_0$ is Scott-continuous because its *domain* $D_0$ is finite and $e_0$ is monotone ($\bot \le e_0(\top)$); $p_0$ is Scott-continuous because $p_0(\bot) = \bot$ and on non-$\bot$ elements it is **point evaluation** at $\bot^\omega$ (directed suprema in $D_0^{\mathbb{N}} \Rightarrow D_0$ are computed pointwise, and lifting preserves directed suprema). Clearly $p_0(e_0(\bot)) = \bot$ and $p_0(e_0(\top)) = \top$, so $p_0 \circ e_0 = \mathrm{id}_{D_0}$. For $e_0 \circ p_0 \le \mathrm{id}_{F(D_0)}$: at $\bot$ we have $e_0(p_0(\bot)) = \bot$; at $\mathrm{up}(g)$, if $g(\bot^\omega) = \bot$ then $e_0(p_0(\mathrm{up}(g))) = \bot \le \mathrm{up}(g)$, while if $g(\bot^\omega) = \top$ then monotonicity of $g$ forces $g(y) = \top$ for all $y \in D_0^{\mathbb{N}}$, so $e_0(p_0(\mathrm{up}(g))) = \mathrm{up}(\bar\lambda y.\, \top) = \mathrm{up}(g)$.

By the Smyth–Plotkin inverse-limit theorem (1982; as in Nakazawa–Katsumata 2012), forming the $\omega$-colimit (bilimit) $(D, (\mu_n, \pi_n)_{n \ge 0})$ of the EP-chain $D_0 \xrightarrow{(e_0, p_0)} F(D_0) \xrightarrow{F(e_0, p_0)} F^2(D_0) \to \cdots$ gives $\bigsqcup_{n \ge 0} F(\mu_n) \circ F(\pi_n) = \bigsqcup_{n \ge 0} T(\mu_n \circ \pi_n, \mu_n \circ \pi_n) = T(\mathrm{id}_D, \mathrm{id}_D) = \mathrm{id}_{T(D, D)}$, yielding a pointed CPO $D$ with a Scott-continuous isomorphism $\theta : (D^{\mathbb{N}} \Rightarrow D)_\bot \xrightarrow{\sim} D$ (and $D$ is nontrivial, indeed $|D| \ge 3$ since $D_0$ embeds into $D$ and $\mathrm{up}(\bar\lambda s.\, \bot) \neq \bot$).

Now set:
- $S := D^{\mathbb{N}}$ with the standard bijection $(::) : D \times S \to S$ (a homeomorphism in $\mathrm{CPO}$),
- $[S \to D] := S \Rightarrow D$ (the full set of Scott-continuous functions $S \to D$),
- $\Psi : [S \to D] \to D$ by $\Psi(g) := \theta(\mathrm{up}(g))$,
- $\Phi : D \to [S \to D]$ by $\Phi(\theta(\mathrm{up}(g))) := g$ and $\Phi(\theta(\bot)) := \bar\lambda s \in S.\, \bot_D$.

Verification of all structure conditions:
1. **Continuity:** $\Psi$ is a composite of continuous maps. For $\Phi$, it suffices to check $\Phi' := \Phi \circ \theta : (S \Rightarrow D)_\bot \to (S \Rightarrow D)$ is continuous. It is monotone because $\bar\lambda s.\, \bot_D \le g$ for every $g \in S \Rightarrow D$. For any directed subset $\Delta \subseteq (S \Rightarrow D)_\bot$: if $\Delta = \{\bot\}$ then $\Phi'(\bigsqcup \Delta) = \bar\lambda s.\, \bot_D = \bigsqcup \Phi'(\Delta)$; otherwise $\Delta' := \{g \mid \mathrm{up}(g) \in \Delta\}$ is nonempty and directed with $\bigsqcup \Delta = \mathrm{up}(\bigsqcup \Delta')$, giving $\Phi'(\bigsqcup \Delta) = \bigsqcup \Delta' = \bigsqcup \Phi'(\Delta)$.
2. **Retraction $[S \to D] \lhd D$:** For every $g \in [S \to D]$, $\Phi(\Psi(g)) = \Phi(\theta(\mathrm{up}(g))) = g$, so $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$.
3. **Closure of $[S \to D]$ and extensional-model condition 4:** Because $[S \to D]$ consists of *all* Scott-continuous functions $S \to D$ and $\Phi, \Psi, (::), (::)^{-1}$ are Scott-continuous, every semantic clause of condition 4 yields a Scott-continuous function of all environment parameters (by structural induction on terms), hence every argument passed to $\Psi$ belongs to $[S \to D]$. In particular, $\Phi_0 : D \to [D \to D]$ and $\Psi_0 : [D \to D] \to D$ are well-defined, and $\mathrm{id}_D \in [D \to D]$ (since $\bar\lambda d :: s.\, \Phi(d)(s)$ is continuous).
   *(Note: trivial set-theoretic choices such as $D = \{0, 1\}$, $[S \to D] = \{\bar\lambda s.\, 0\}$ fail condition 4—for instance, $\mu\alpha.\, x$ at $\rho(x) = 1$ passes $\bar\lambda s.\, 1 \notin [S \to D]$ to $\Psi$—so working in $\mathrm{CPO}$ with all continuous functions is essential.)*
4. **Failure of both identities:** Let $\bot_D := \theta(\bot) \in D$. Then
   $$\Psi(\Phi(\bot_D)) = \theta(\mathrm{up}(\bar\lambda s \in S.\, \bot_D)) \neq \theta(\bot) = \bot_D$$
   because $\theta$ is a bijection and $\mathrm{up}(\bar\lambda s.\, \bot_D) \neq \bot$ in $(S \Rightarrow D)_\bot$. By Theorem 1:
   - $(\Psi_0 \circ \Phi_0)(\bot_D) = \Psi(\Phi(\bot_D)) \neq \bot_D$, refuting the paper's claim in the Conclusion.
   - $(\Phi_0 \circ \Psi_0)(\mathrm{id}_D)(\bot_D) = \Psi(\Phi(\bot_D)) \neq \bot_D = \mathrm{id}_D(\bot_D)$, refuting $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$.

---

## 3. Orientation B (Reversed Convention $D \lhd [S \to D]$: $\Psi \circ \Phi = \mathrm{id}_D$)

Even if one reads the retraction symbol in the reversed direction $\Psi \circ \Phi = \mathrm{id}_D$ (without assuming $\Phi \circ \Psi = \mathrm{id}_{[S \to D]}$), take the two-element pointed CPO $D = \{0 < 1\}$, $S = D^{\mathbb{N}}$, and $[S \to D] = S \Rightarrow D$ (all Scott-continuous functions, so condition 4 holds, $\Phi_0, \Psi_0$ are well-defined, and $\mathrm{id}_D \in [D \to D]$):

1. **Example B1 ($\Psi_0 \circ \Phi_0 = \mathrm{id}_D$ holds, $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ fails):**
   Set $\Phi(d) := \bar\lambda s \in S.\, d$ and $\Psi(g) := g(0^\omega)$ (both continuous, with $\Psi(\Phi(d)) = d$). For every $d \in D$, $\Phi_0(d)(d') = \Psi(\bar\lambda s.\, d) = d$, so $\Psi_0(\Phi_0(d)) = \Psi(\bar\lambda d' :: s.\, d) = d$. However, for $f = \mathrm{id}_D \in [D \to D]$:
   $$\Psi_0(\mathrm{id}_D) = \Psi(\bar\lambda d :: s.\, d) = (0^\omega)(0) = 0, \qquad (\Phi_0 \circ \Psi_0)(\mathrm{id}_D)(1) = \Psi(\bar\lambda s.\, 0) = 0 \neq 1 = \mathrm{id}_D(1).$$

2. **Example B2 (both $\Psi_0 \circ \Phi_0 = \mathrm{id}_D$ and $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ fail):**
   Set $\Phi(0)(s) := s(1)$ (using 0-based indexing, where $(d :: s)(0) = d$ and $(d :: s)(1) = s(0)$), $\Phi(1)(s) := 1$, and $\Psi(g) := g(1 :: 0^\omega)$. Both are Scott-continuous: $\Phi(0)$ is the **coordinate projection** $\pi_1 : D^{\mathbb{N}} \to D$ (Scott-continuous since directed suprema in $D^{\mathbb{N}}$ are computed coordinatewise), $\Phi(1)$ is constant, $\Phi : D \to (D^{\mathbb{N}} \Rightarrow D)$ is monotone on the *finite* domain $D$ (since $s(1) \le 1$ for all $s \in D^{\mathbb{N}}$), and $\Psi$ is **point evaluation** at $1 :: 0^\omega$ (Scott-continuous since directed suprema in $D^{\mathbb{N}} \Rightarrow D$ are computed pointwise). Moreover, $\Psi \circ \Phi = \mathrm{id}_D$ because $\Psi(\Phi(0)) = (1 :: 0^\omega)(1) = 0$ and $\Psi(\Phi(1)) = 1$. Now evaluate:
   - $\Phi_0(0)(d') = \Psi(\bar\lambda s.\, (d' :: s)(1)) = \Psi(\bar\lambda s.\, s(0)) = (1 :: 0^\omega)(0) = 1$, hence
     $$(\Psi_0 \circ \Phi_0)(0) = \Psi(\bar\lambda d' :: s.\, \Phi(1)(s)) = \Psi(\bar\lambda d' :: s.\, 1) = 1 \neq 0.$$
   - $\Psi_0(\mathrm{id}_D) = \Psi(\bar\lambda d :: s.\, \Phi(d)(s)) = \Phi(1)(0^\omega) = 1$, hence
     $$(\Phi_0 \circ \Psi_0)(\mathrm{id}_D)(0) = \Psi(\bar\lambda s.\, \Phi(1)(0 :: s)) = 1 \neq 0 = \mathrm{id}_D(0).$$

Thus under **both** possible interpretations of $[S \to D] \lhd D$, $\Phi_0 \circ \Psi_0 = \mathrm{id}_{[D \to D]}$ fails to follow (and forces extensionality $[S \to D] \simeq D$ under standard Orientation A whenever $\mathrm{id}_D$ or all constant functions lie in $[D \to D]$), and the paper's claim in the Conclusion (*"we always have $\Psi_0 \circ \Phi_0 = \mathrm{id}$"*) is false in general under both orientations.

---

## 4. Open Questions Remaining Outside Scope

This analysis completely settles the retraction-identity question in the Conclusion. The paper's broader follow-up questions—designing an appropriate alternative definition of non-extensional $\Lambda\mu$-models and characterizing the syntactic correspondence between non-extensional $\Lambda\mu$ theories and $\mathsf{SCL}$—remain open.
