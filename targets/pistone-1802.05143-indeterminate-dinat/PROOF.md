# Proof: Syntactic Dinaturality over $\mathcal{F}$ Implies Indeterminate Dinaturality

## Theorem

Let $x : \sigma \vdash M : \tau$ be a morphism in the syntactic category $\mathcal{F}$ of Curry-style System F (Definition 6.4, p. 6:39; so $M' := \lambda x. M$ is a closed $\lambda$-term with $\vdash M' : \sigma \to \tau$). Suppose $M$ satisfies the syntactic dinaturality equations (Equation (6.4), Section 6.1.2, p. 6:39): for all System F types $\vec{\tau}, \vec{\rho}$ and all arrows $P_i \in \mathcal{F}(\tau_i, \rho_i)$ ($i = 1, \dots, n$, where $\{Z_1, \dots, Z_n\} = \mathrm{FV}(\sigma) \cup \mathrm{FV}(\tau)$),
$$\widehat{\tau}(\vec{\tau}, \vec{P}) \circ M \circ \widehat{\sigma}(\vec{P}, \vec{\tau}) \;\simeq_{\beta\eta}\; \widehat{\tau}(\vec{P}, \vec{\rho}) \circ M \circ \widehat{\sigma}(\vec{\rho}, \vec{P}). \tag{1}$$
*(Note: Equation (6.4), p. 6:39, has a harmless $\vec{\tau} \leftrightarrow \vec{\rho}$ swap typo; the type-correct equation above matches Diagram (6.1), Section 6.1.1, p. 6:38, and Diagram (6.9), Section 6.1.3, p. 6:41, and has the exact same untyped terms.)*
Then $M'$ is $\beta\eta$-dinatural at $\sigma \to \tau$ (Equation (6.11) / Definition 6.9, Section 6.1.3, p. 6:41):
$$\mathsf{H}_{\sigma \to \tau} M' \;\simeq_{\beta\eta}\; \mathsf{K}_{\sigma \to \tau} M', \tag{2}$$
where $f_1, \dots, f_n$ are fresh indeterminate term variables corresponding to $Z_1, \dots, Z_n$.

*(The same proof shows that even if `(1)` holds only up to $\beta$-equivalence, `(2)` still holds up to $\beta\eta$-equivalence. Moreover, it extends immediately to closed $\vdash M' : \forall \vec{W}.(\sigma \to \tau)$ by setting $f_W := \lambda x. x$ after applying the theorem to $\sigma \to \tau$.)*

This resolves affirmatively the open question in Pistone (`arXiv:1802.05143v5`, *LMCS* `15(4:6)2019`, Section 1.1.2, p. 6:4, and Section 6, p. 6:37).

---

## Step 1: Typing and Structural Normal-Form Lemma for $A$ and $B$

After $\alpha$-renaming bound type variables of $\sigma$ and $\tau$ to be disjoint from $\{Z_1, \dots, Z_n\} = \mathrm{FV}(\sigma) \cup \mathrm{FV}(\tau)$, choose pairwise distinct fresh type variables $X_1, \dots, X_n, Y_1, \dots, Y_n, U$ disjoint from all free and bound type variables of $\sigma$ and $\tau$. Set
$$\Gamma_0 := \{f_1 : X_1 \to Y_1, \dots, f_n : X_n \to Y_n\},$$
where $f_1, \dots, f_n$ are distinct fresh term variables (associated with $Z_1, \dots, Z_n$ in the definitions of $\mathsf{H}, \mathsf{K}$ from Equation (6.5), Section 6.1.3, p. 6:40).

*(Edge case $n = 0$: if $\mathrm{FV}(\sigma) \cup \mathrm{FV}(\tau) = \emptyset$, then $\mathsf{H}_{\sigma \to \tau}$ and $\mathsf{K}_{\sigma \to \tau}$ contain no $f_i$ and are definitionally identical, so `(2)` holds trivially. Assume $n \ge 1$ below.)*

**Claim 1 (Typing of $\mathsf{H}_\alpha, \mathsf{K}_\alpha$).** For every System F type $\alpha$ (with bound type variables disjoint from $\{X_1, \dots, X_n, Y_1, \dots, Y_n\}$ and from $\mathrm{FV}(\sigma \to \tau) \setminus \mathrm{BV}(\alpha)$), let $\vec{Z} = (Z_1, \dots, Z_n)$ and let $\Gamma$ be any extension of $\Gamma_0$ containing $\{f_W : W \to W \mid W \in \mathrm{FV}(\alpha) \setminus \{Z_1, \dots, Z_n\}\}$ (for distinct fresh term variables $f_W$). Then $\mathsf{H}_\alpha$ and $\mathsf{K}_\alpha$ are syntactically $\lambda$-abstractions and admit both pairs of typings:
$$\Gamma \vdash \mathsf{H}_\alpha : \widehat{\alpha}(\vec{Y}, \vec{X}) \to \widehat{\alpha}(\vec{Y}, \vec{Y}), \qquad \Gamma \vdash \mathsf{H}_\alpha : \widehat{\alpha}(\vec{X}, \vec{X}) \to \widehat{\alpha}(\vec{X}, \vec{Y}),$$
$$\Gamma \vdash \mathsf{K}_\alpha : \widehat{\alpha}(\vec{Y}, \vec{X}) \to \widehat{\alpha}(\vec{X}, \vec{X}), \qquad \Gamma \vdash \mathsf{K}_\alpha : \widehat{\alpha}(\vec{Y}, \vec{Y}) \to \widehat{\alpha}(\vec{X}, \vec{Y}).$$
*(Here $\widehat{\alpha}(\vec{A}, \vec{B})$ replaces negative occurrences of $Z_i$ by $A_i$ and positive occurrences of $Z_i$ by $B_i$, leaving all other free type variables unchanged.)*

*Proof of Claim 1.* Routine simultaneous induction on $\alpha$:
- If $\alpha = Z_i$: $\widehat{\alpha}(\vec{Y}, \vec{X}) = \widehat{\alpha}(\vec{X}, \vec{X}) = X_i$ and $\widehat{\alpha}(\vec{Y}, \vec{Y}) = \widehat{\alpha}(\vec{X}, \vec{Y}) = Y_i$; $\mathsf{H}_{Z_i} = \lambda x. f_i x$ has type $X_i \to Y_i$, and $\mathsf{K}_{Z_i} = \lambda x. x$ has types $X_i \to X_i$ and $Y_i \to Y_i$.
- If $\alpha = W \notin \{Z_1, \dots, Z_n\}$: $\mathsf{H}_W = \mathsf{K}_W = \lambda x. x$ (or $\lambda x. f_W x$, which has type $W \to W$ under $f_W : W \to W$, and reduces to $\lambda x. x$ after substituting $\lambda x. x$ for $f_W$).
- If $\alpha = \beta \to \delta$: note $\widehat{\beta \to \delta}(\vec{A}, \vec{B}) = \widehat{\beta}(\vec{B}, \vec{A}) \to \widehat{\delta}(\vec{A}, \vec{B})$, and $\mathsf{H}_{\beta \to \delta} = \lambda x. \lambda y. \mathsf{H}_\delta(x(\mathsf{K}_\beta y))$, $\mathsf{K}_{\beta \to \delta} = \lambda x. \lambda y. \mathsf{K}_\delta(x(\mathsf{H}_\beta y))$ (remembering Pistone's macro `(T => U) = \lambda x. \lambda y. U(x(T y))`). All four typings follow directly from the induction hypotheses on $\beta$ and $\delta$.
- If $\alpha = \forall W. \beta$ (with $W$ fresh from $\vec{X}, \vec{Y}, \vec{Z}$ and $\mathrm{FV}(\Gamma)$): apply the induction hypothesis to $\beta$ in context $\Gamma \cup \{f_W : W \to W\}$ and substitute $\lambda x. x : W \to W$ for $f_W$ to obtain $\Gamma \vdash h : T_1 \to T_2$ (for each of the four pairs $(T_1, T_2)$). Because $\mathsf{H}_\beta$ and $\mathsf{K}_\beta$ are syntactically $\lambda$-abstractions, so is $h = \lambda x. s$. By generation (or directly from the inductive construction of $\mathsf{H}_\beta, \mathsf{K}_\beta$), $\Gamma, x : T_1 \vdash s : T_2$. Applying $\forall$E to $x : \forall W. T_1$ yields $\Gamma, x : \forall W. T_1 \vdash s : T_2$; since $W \notin \mathrm{FV}(\Gamma) \cup \mathrm{FV}(\forall W. T_1)$, applying $\forall$I gives $\Gamma, x : \forall W. T_1 \vdash s : \forall W. T_2$, and $\to$I gives $\Gamma \vdash \lambda x. s : (\forall W. T_1) \to (\forall W. T_2)$ without needing any $\eta$-expansion. $\square$

Applying Appendix A, Lemma A.1 (p. 6:48) to $\vdash M' : \sigma \to \tau$ with $\vec{X}/\vec{Z}$ and $\vec{Y}/\vec{Z}$ gives $\vdash M' : \widehat{\sigma}(\vec{X}, \vec{X}) \to \widehat{\tau}(\vec{X}, \vec{X})$ and $\vdash M' : \widehat{\sigma}(\vec{Y}, \vec{Y}) \to \widehat{\tau}(\vec{Y}, \vec{Y})$. Combining with Claim 1 (with $\Gamma = \Gamma_0$, since $\mathrm{FV}(\sigma \to \tau) = \{Z_1, \dots, Z_n\}$) gives
$$\Gamma_0 \vdash \mathsf{H}_{\sigma \to \tau} M' : \widehat{\sigma}(\vec{Y}, \vec{X}) \to \widehat{\tau}(\vec{X}, \vec{Y}), \qquad \Gamma_0 \vdash \mathsf{K}_{\sigma \to \tau} M' : \widehat{\sigma}(\vec{Y}, \vec{X}) \to \widehat{\tau}(\vec{X}, \vec{Y}).$$
Set $\rho_0 := \widehat{\sigma}(\vec{Y}, \vec{X}) \to \widehat{\tau}(\vec{X}, \vec{Y})$. By strong normalization of Curry-style System F (Girard's theorem), $\beta$-reduction terminates on both terms, yielding unique (up to $\alpha$-equivalence) $\beta$-normal forms $A_\beta$ of $\mathsf{H}_{\sigma \to \tau} M'$ and $B_\beta$ of $\mathsf{K}_{\sigma \to \tau} M'$. By **subject $\beta$-reduction** (which holds in Curry-style System F; Section 2.1.2, p. 6:7), we have $\Gamma_0 \vdash A_\beta : \rho_0$ and $\Gamma_0 \vdash B_\beta : \rho_0$. (We do *not* invoke subject $\eta$-reduction, which fails in Curry-style System F as noted in Section 2.1.2, p. 6:7.) Moreover, $\mathrm{FV}(A_\beta) \cup \mathrm{FV}(B_\beta) \subseteq \{f_1, \dots, f_n\}$.

**Claim 2 (Shape of $f_i$-occurrences in $A_\beta, B_\beta$ and in $A, B$).** Let $\Gamma$ be any System F context extending $\Gamma_0$ with bindings whose types are arbitrary (only $f_i$ has binding $X_i \to Y_i$), and let $t$ be a $\beta$-normal pure $\lambda$-term with $\Gamma \vdash t : \rho$ for some type $\rho$. Then:
1. If $t = \lambda y. s$, then $\rho$ has the form $\forall \vec{W}. (\alpha \to \beta)$ (for some possibly empty prefix $\vec{W}$). In particular, $\rho$ is not a type variable.
2. If $t = f_i$, then $\rho$ has the form $\forall \vec{W}. (X_i \to Y_i)$ with every $W \in \vec{W}$ disjoint from $\{X_i, Y_i\}$.
3. If $t = f_i u$, then $\Gamma \vdash u : X_i$, and $\rho$ has the form $\forall \vec{W}. Y_i$ with every $W \in \vec{W}$ disjoint from $\{X_1, \dots, X_n, Y_1, \dots, Y_n\}$.
4. $t$ cannot contain a subterm of the form $f_i u_1 \dots u_r$ with $r \ge 2$.
5. Every subterm of $t$ of the form $f_i u$ has $u = y u_1 \dots u_r$ for some variable $y \notin \{f_1, \dots, f_n\}$ and some $r \ge 0$.

*Proof of Claim 2.* Parts (1)–(3) follow directly by induction on the Curry-style System F typing derivation of $\Gamma \vdash t : \rho$:
- **(1):** Only $\to$I, $\forall$I, and $\forall$E can conclude a typing of $\lambda y. s$. Rule $\to$I yields $\alpha \to \beta$; $\forall$I prepends a quantifier; $\forall$E substitutes into the body of $\forall W. \forall \vec{W}'. (\alpha \to \beta)$, preserving the outer arrow shape $\forall \vec{W}'. (\alpha' \to \beta')$.
- **(2):** Only `Var`, $\forall$I, and $\forall$E can conclude a typing of $f_i$. Rule `Var` gives $X_i \to Y_i$ (as $f_i : X_i \to Y_i \in \Gamma$); $\forall$I only quantifies a variable $W \notin \mathrm{FV}(\Gamma)$, hence $W \notin \{X_i, Y_i\}$; $\forall$E strips one such vacuous quantifier without changing $X_i \to Y_i$.
- **(3):** Only $\to$E, $\forall$I, and $\forall$E can conclude a typing of $f_i u$. For $\to$E, the premises are $\Gamma \vdash f_i : \alpha \to \rho$ and $\Gamma \vdash u : \alpha$; by (2), $\alpha \to \rho = X_i \to Y_i$, so $\alpha = X_i$ and $\rho = Y_i$. Rules $\forall$I and $\forall$E only add or strip vacuous quantifiers $W \notin \mathrm{FV}(\Gamma)$, leaving $Y_i$ unchanged (and $W \notin \{X_1, \dots, X_n, Y_1, \dots, Y_n\}$).
- **(4)–(5):** Every subterm of a $\beta$-normal, typed term is $\beta$-normal and typed in some extension $\Gamma' \supseteq \Gamma$ (with fresh variable bindings for enclosing $\lambda$'s). If $(f_i u_1) u_2$ occurs in $t$, then by $\to$E we would have $\Gamma' \vdash f_i u_1 : \alpha \to \rho'$, contradicting (3). If $f_i u$ occurs in $t$, then by (3) $\Gamma' \vdash u : X_i$. Since $u$ is $\beta$-normal, $u$ is either a $\lambda$-abstraction (ruled out by (1), since $X_i$ is a type variable) or $u = y u_1 \dots u_r$ for some variable $y$ and $r \ge 0$. Could $y = f_j$ for some $j \in \{1, \dots, n\}$? By (2) $r = 0$ gives type $\forall \vec{W}. (X_j \to Y_j) \neq X_i$; by (3) $r = 1$ gives type $\forall \vec{W}. Y_j \neq X_i$ (as $X_i$ and $Y_j$ are distinct); and $r \ge 2$ is ruled out by (4). Hence $y \notin \{f_1, \dots, f_n\}$. $\square$

In particular, $A_\beta$ and $B_\beta$ satisfy properties (4)–(5) (for all their subterms). Now let $A$ and $B$ be the unique $\eta$-normal forms of $A_\beta$ and $B_\beta$ (which are the unique $\beta\eta$-normal forms of $\mathsf{H}_{\sigma \to \tau} M'$ and $\mathsf{K}_{\sigma \to \tau} M'$, since $\eta$-reduction preserves $\beta$-normality and terminates by strictly decreasing term size). We verify that one-step $\eta$-reduction preserves $\beta$-normality and syntactic properties (4)–(5): suppose $t$ is $\beta$-normal and satisfies (4)–(5), and $t \to_\eta t'$ replaces a subterm $\lambda x. (s x)$ ($x \notin \mathrm{FV}(s)$) by $s$. Then $s$ is not a $\lambda$-abstraction (by $\beta$-normality of $t$), and $\lambda x. (s x)$ is neither in function position of an application (by $\beta$-normality of $t$) nor the argument of any $f_i$ (by (5) on $t$). Thus $t'$ remains $\beta$-normal and cannot create any subterm $f_i u_1 u_2$, so (4) holds for $t'$. Moreover, any subterm $f_i u'$ of $t'$ either comes from $\lambda x. (f_i x) \to_\eta f_i$ (in which case $f_i$ is unapplied in $t'$) or comes from some $f_i u$ in $t$ with $u = y u_1 \dots u_r$ ($y \notin \{f_1, \dots, f_n\}$) where the $\eta$-step occurs inside some $u_j$ (so $u' = y u_1 \dots u_j' \dots u_r$ still has head $y \notin \{f_1, \dots, f_n\}$), so (5) holds for $t'$. By induction on the $\eta$-reduction sequence, the $\beta\eta$-normal forms $A$ and $B$ satisfy (4)–(5), and still have $\mathrm{FV}(A) \cup \mathrm{FV}(B) \subseteq \{f_1, \dots, f_n\}$ (since $\eta$-reduction preserves free variables).

---

## Step 2: Instantiating Equation `(1)` with the Curried Reader Encoding

Let $\mathrm{size}(t)$ be the number of syntactic nodes in a $\lambda$-term $t$, and choose any integer
$$m > \mathrm{size}(A) + \mathrm{size}(B)$$
(in particular, every subterm of $A$ or $B$ has strictly fewer than $m$ leading $\lambda$-abstractions). Define the simple System F type constructor
$$R(T) := (X_1 \to Y_1) \to \cdots \to (X_n \to Y_n) \to \underbrace{U \to \cdots \to U}_{m \text{ times}} \to T.$$
For each $i = 1, \dots, n$, set
$$\tau_i := R(X_i), \qquad \rho_i := R(Y_i),$$
and choose fresh term variables $z, g_1, \dots, g_n, h_1, \dots, h_m$ (pairwise distinct and disjoint from $\{f_1, \dots, f_n\}$ and from all free and bound variables occurring in $A$ and $B$). Define
$$P_i := \lambda g_1 \dots g_n h_1 \dots h_m.\; g_i(z \, g_1 \dots g_n h_1 \dots h_m), \qquad Q_i := \lambda z.\; P_i.$$
Check typing: under $z : R(X_i)$, $g_1 : X_1 \to Y_1, \dots, g_n : X_n \to Y_n$, $h_1 : U, \dots, h_m : U$, we have $z \, g_1 \dots g_n h_1 \dots h_m : X_i$, hence $g_i(z \, g_1 \dots g_n h_1 \dots h_m) : Y_i$, hence $z : \tau_i \vdash P_i : \rho_i$ in pure System F with $z$ as its sole free variable. Thus (after renaming $z$ to the distinguished variable $x$ of $\mathcal{F}$) $P_i \in \mathcal{F}(\tau_i, \rho_i)$ for every $i = 1, \dots, n$.

Let $\theta$ denote the capture-avoiding substitution $[Q_1/f_1, \dots, Q_n/f_n]$. By hypothesis `(1)` applied to $\vec{\tau}, \vec{\rho}, \vec{P}$, we have
$$\widehat{\tau}(\vec{\tau}, \vec{P}) \circ M \circ \widehat{\sigma}(\vec{P}, \vec{\tau}) \;\simeq_{\beta\eta}\; \widehat{\tau}(\vec{P}, \vec{\rho}) \circ M \circ \widehat{\sigma}(\vec{\rho}, \vec{P}).$$
By Proposition 6.8 (Equation (6.7), Section 6.1.3, p. 6:40, which holds for arbitrary type arguments),
$$\widehat{\tau}(\vec{\tau}, \vec{P}) \simeq_\beta \theta(\mathsf{H}_\tau x), \quad \widehat{\sigma}(\vec{P}, \vec{\tau}) \simeq_\beta \theta(\mathsf{K}_\sigma x), \quad \widehat{\tau}(\vec{P}, \vec{\rho}) \simeq_\beta \theta(\mathsf{K}_\tau x), \quad \widehat{\sigma}(\vec{\rho}, \vec{P}) \simeq_\beta \theta(\mathsf{H}_\sigma x).$$
Therefore (since composition $A \circ B$ in $\mathcal{F}$ is substitution $A[B/x]$, which also satisfies $\lambda x. M[N/x] \simeq_\beta (\lambda x. M) \circ (\lambda x. N)$ under eq. (2.4) so both readings of Equation (6.4) agree, and $\theta$ does not touch $x$ or $M$ because $f_1, \dots, f_n$ are fresh):
$$\theta(\mathsf{H}_\tau(M'(\mathsf{K}_\sigma x))) \;\simeq_{\beta\eta}\; \theta(\mathsf{K}_\tau(M'(\mathsf{H}_\sigma x))).$$
Abstracting over $x$ and noting $\mathsf{H}_{\sigma \to \tau} M' \simeq_\beta \lambda x. \mathsf{H}_\tau(M'(\mathsf{K}_\sigma x))$ and $\mathsf{K}_{\sigma \to \tau} M' \simeq_\beta \lambda x. \mathsf{K}_\tau(M'(\mathsf{H}_\sigma x))$ yields
$$\theta(\mathsf{H}_{\sigma \to \tau} M') \;\simeq_{\beta\eta}\; \theta(\mathsf{K}_{\sigma \to \tau} M').$$
Since $\mathsf{H}_{\sigma \to \tau} M' \to_{\beta\eta}^* A$ and $\mathsf{K}_{\sigma \to \tau} M' \to_{\beta\eta}^* B$, and $\beta\eta$-reduction is preserved by substitution, we obtain
$$\theta(A) \;\simeq_{\beta\eta}\; \theta(B). \tag{3}$$

---

## Step 3: Exact Normal Form $\theta^*(t)$

Write $\vec{g}\vec{h}$ for the variable sequence $g_1 \dots g_n h_1 \dots h_m$, and $\lambda \vec{g}\vec{h}$ for $\lambda g_1 \dots g_n h_1 \dots h_m$. Let $S_{\mathrm{fresh}} := \{g_1, \dots, g_n, h_1, \dots, h_m\}$ (note all bound variables of $A$ and $B$ are assumed $\alpha$-renamed disjoint from $S_{\mathrm{fresh}} \cup \{f_1, \dots, f_n, z\}$).

For every subterm $t$ of $A$ or of $B$, Claim 2(4)–(5) guarantees that $t$ falls into exactly one of the following five cases, so we may define $\theta^*(t)$ recursively by:
1. $\theta^*(y) := y$ for any variable $y \notin \{f_1, \dots, f_n\}$;
2. $\theta^*(f_i) := \lambda z. \lambda \vec{g}\vec{h}.\; g_i(z \, \vec{g}\vec{h})$ (unapplied occurrence of $f_i$);
3. $\theta^*(f_i u) := \lambda \vec{g}\vec{h}.\; g_i(\theta^*(u) \, \vec{g}\vec{h})$ (applied occurrence of $f_i$);
4. $\theta^*(y u_1 \dots u_r) := y \, \theta^*(u_1) \dots \theta^*(u_r)$ for any variable $y \notin \{f_1, \dots, f_n\}$ and $r \ge 1$;
5. $\theta^*(\lambda y. s) := \lambda y. \theta^*(s)$ (with $y \notin \{f_1, \dots, f_n\} \cup S_{\mathrm{fresh}}$).

*(In case (3), the recursive call $\theta^*(u)$ is in a subterm of $f_i u$, and by Claim 2(5), $u$ itself falls into case (1) or case (4).)*

**Claim 3 (Reduction and $\beta\eta$-normality).** For every subterm $t$ of $A$ or of $B$:
1. $\theta(t) \to_\beta^* \theta^*(t)$;
2. $\theta^*(t)$ is in $\beta$-normal form;
3. $\mathrm{FV}(\theta^*(t)) = \mathrm{FV}(t) \setminus \{f_1, \dots, f_n\}$;
4. $\theta^*(t)$ is in $\eta$-normal form.

*Proof of Claim 3.* By structural induction on $t$:
- **Case (1):** $\theta(y) = y = \theta^*(y)$, clearly $\beta\eta$-normal with $\mathrm{FV} = \{y\}$.
- **Case (2):** $\theta(f_i) = Q_i = \theta^*(f_i)$. It is $\beta$-normal (body $g_i(z \, \vec{g}\vec{h})$ is neutral), has $\mathrm{FV} = \emptyset$, and is $\eta$-normal: the outer $\lambda z$ wraps a $\lambda$-abstraction (not an application), and every inner binder in $\lambda \vec{g}\vec{h}$ wraps $g_i(z \, \vec{g}\vec{h})$ which is not of the form $W v$ with $v$ a variable absent from $W$ (since its sole argument $z \, \vec{g}\vec{h}$ contains every variable in $\vec{g}\vec{h}$).
- **Case (3):** $\theta(f_i u) = Q_i \, \theta(u) \to_\beta^* Q_i \, \theta^*(u) \to_\beta \lambda \vec{g}\vec{h}.\; g_i(\theta^*(u) \, \vec{g}\vec{h}) = \theta^*(f_i u)$ (no variable capture since $\mathrm{FV}(\theta^*(u)) \subseteq \mathrm{FV}(u)$ is disjoint from $S_{\mathrm{fresh}}$). By Claim 2(5), $u = y u_1 \dots u_r$ with $y \notin \{f_1, \dots, f_n\}$ ($r \ge 0$), so $\theta^*(u) = y \, \theta^*(u_1) \dots \theta^*(u_r)$ is neutral (not a $\lambda$-abstraction) and $\beta\eta$-normal by IH; hence $\theta^*(u) \, \vec{g}\vec{h}$ is neutral and $\beta$-normal, so $\theta^*(f_i u)$ is $\beta$-normal. Clearly $\mathrm{FV}(\theta^*(f_i u)) = \mathrm{FV}(\theta^*(u)) = \mathrm{FV}(u) \setminus \{f_1, \dots, f_n\} = \mathrm{FV}(f_i u) \setminus \{f_1, \dots, f_n\}$. For $\eta$-normality, no binder in $\lambda \vec{g}\vec{h}$ can $\eta$-reduce because the unique argument $\theta^*(u) \, \vec{g}\vec{h}$ contains every variable in $\vec{g}\vec{h}$, and all proper subterms $\theta^*(u_j)$ are $\eta$-normal by IH.
- **Case (4):** $\theta(y u_1 \dots u_r) = y \, \theta(u_1) \dots \theta(u_r) \to_\beta^* y \, \theta^*(u_1) \dots \theta^*(u_r) = \theta^*(t)$. Since $y$ is a variable (not a $\lambda$) and each $\theta^*(u_j)$ is $\beta\eta$-normal by IH, $\theta^*(t)$ is $\beta\eta$-normal, with $\mathrm{FV}(\theta^*(t)) = \{y\} \cup \bigcup_j (\mathrm{FV}(u_j) \setminus \{f_1, \dots, f_n\}) = \mathrm{FV}(t) \setminus \{f_1, \dots, f_n\}$.
- **Case (5):** $\theta(\lambda y. s) = \lambda y. \theta(s) \to_\beta^* \lambda y. \theta^*(s) = \theta^*(t)$. By IH, $\theta^*(s)$ is $\beta\eta$-normal, so $\theta^*(t)$ is $\beta$-normal with $\mathrm{FV}(\theta^*(t)) = (\mathrm{FV}(s) \setminus \{f_1, \dots, f_n\}) \setminus \{y\} = \mathrm{FV}(\lambda y. s) \setminus \{f_1, \dots, f_n\}$. Suppose for contradiction that $\theta^*(t) = \lambda y. \theta^*(s)$ were an $\eta$-redex, i.e., $\theta^*(s) = W y$ with $y \notin \mathrm{FV}(W)$. Since $\theta^*(s)$ is an application (not a $\lambda$ and not a variable), $s$ must be in case (4): $s = y' u_1 \dots u_r$ ($y' \notin \{f_1, \dots, f_n\}$, $r \ge 1$), so $\theta^*(s) = y' \, \theta^*(u_1) \dots \theta^*(u_r)$. Then $\theta^*(u_r) = y$ (which forces $u_r = y$, since only case (1) produces a variable) and $y \notin \mathrm{FV}(y' \, \theta^*(u_1) \dots \theta^*(u_{r-1}))$, which by part (3) implies $y \notin \mathrm{FV}(y' u_1 \dots u_{r-1})$ (as $y \notin \{f_1, \dots, f_n\}$). Hence $\lambda y. s = \lambda y. (y' u_1 \dots u_{r-1}) y$ is an $\eta$-redex, contradicting that $A$ (resp. $B$) is $\eta$-normal! $\square$

By `(3)`, Claim 3(1)–(2),(4), and the Church–Rosser theorem for $\beta\eta$-reduction, we deduce
$$\theta^*(A) =_\alpha \theta^*(B). \tag{4}$$

---

## Step 4: Injectivity of $\theta^*$ on $A$ and $B$

For a finite bijection $\pi : V_1 \xrightarrow{\sim} V_2$ between sets of variables disjoint from $\{f_1, \dots, f_n\} \cup S_{\mathrm{fresh}}$, extend $\pi$ to fix $\{f_1, \dots, f_n\} \cup S_{\mathrm{fresh}}$ pointwise, and write $\pi(t)$ for the result of renaming each free variable $y$ of $t$ to $\pi(y)$ (alpha-renaming bound variables if needed).

**Claim 4.** Let $t_1$ be a subterm of $A$ and $t_2$ be a subterm of $B$, and let $\pi$ be a bijection between finite variable sets disjoint from $\{f_1, \dots, f_n, z\} \cup S_{\mathrm{fresh}}$ containing $\mathrm{FV}(t_1) \setminus \{f_1, \dots, f_n\}$ and $\mathrm{FV}(t_2) \setminus \{f_1, \dots, f_n\}$, respectively. If $\pi(\theta^*(t_1)) =_\alpha \theta^*(t_2)$, then $\pi(t_1) =_\alpha t_2$.

*Proof of Claim 4.* Define the **leading-$\lambda$ count** $\ell(t)$ as the number of consecutive outer $\lambda$-abstractions of $t$. For any subterm $t$ of $A$ or of $B$, write $t = \lambda y_1 \dots y_p. s$ where $s$ is not a $\lambda$-abstraction (so $p = \ell(t) < m$, since $m > \mathrm{size}(A) + \mathrm{size}(B)$). From the definition of $\theta^*$, we obtain a complete partition into three kinds:
- **(Kind 0):** $s$ is in case (1) or (4) ($s = y$ or $s = y u_1 \dots u_r$ with $y \notin \{f_1, \dots, f_n\}$). Then $\ell(\theta^*(t)) = p \in [0, m - 1]$.
- **(Kind 1):** $s$ is in case (3) ($s = f_i u$). Then $\ell(\theta^*(t)) = p + n + m \in [n + m, n + 2m - 1]$, and stripping the $p$ outer binders leaves $\lambda \vec{g}\vec{h}.\; g_i(\theta^*(u)\vec{g}\vec{h})$.
- **(Kind 2):** $s$ is in case (2) ($s = f_i$). Then $\ell(\theta^*(t)) = p + 1 + n + m \in [n + m + 1, n + 2m]$, and stripping the $p$ outer binders leaves $\lambda z. \lambda \vec{g}\vec{h}.\; g_i(z \vec{g}\vec{h})$.

We argue by strong induction on $\mathrm{size}(t_1) + \mathrm{size}(t_2)$. Assume $\pi(\theta^*(t_1)) =_\alpha \theta^*(t_2)$. Since $\alpha$-equivalence preserves leading-$\lambda$ count, $\ell(\theta^*(t_1)) = \ell(\theta^*(t_2)) =: L$.

- **Subcase A: $L < m$.** Then both $t_1$ and $t_2$ are of Kind 0, so $t_1 = \lambda y_1 \dots y_L. s_1$ and $t_2 = \lambda w_1 \dots w_L. s_2$, where $s_1, s_2$ are each in case (1) or (4). After $\alpha$-renaming $y_1, \dots, y_L$ (resp. $w_1, \dots, w_L$) to be pairwise distinct and disjoint from $\mathrm{dom}(\pi) \cup \mathrm{cod}(\pi) \cup \{f_1, \dots, f_n, z\} \cup S_{\mathrm{fresh}}$, extend $\pi$ to $\pi'$ by setting $\pi'(y_k) := w_k$ for $1 \le k \le L$. Stripping the $L$ outer binders gives $\pi'(\theta^*(s_1)) =_\alpha \theta^*(s_2)$. Since $\theta^*(s_1), \theta^*(s_2)$ are neutral with heads $\pi'(y)$ and $y'$ (both outside $\{f_1, \dots, f_n\}$) and arguments $\pi'(\theta^*(u_j))$ and $\theta^*(v_j)$, we get $\pi'(y) = y'$, the same number of arguments $r$, and $\pi'(\theta^*(u_j)) =_\alpha \theta^*(v_j)$ for each $1 \le j \le r$. By the induction hypothesis, $\pi'(u_j) =_\alpha v_j$ for all $j$, hence $\pi'(s_1) =_\alpha s_2$, and therefore $\pi(t_1) =_\alpha t_2$.

- **Subcase B: $L \ge m$.** Since $n \ge 1$, both $t_1$ and $t_2$ must be of Kind 1 or Kind 2. Write $t_1 = \lambda y_1 \dots y_{p_1}. s_1$ and $t_2 = \lambda w_1 \dots w_{p_2}. s_2$ with $p_1, p_2 \ge 0$. Set $q := \min(p_1, p_2)$. Stripping the first $q$ outer binders (extending $\pi$ to $\pi'$ with $\pi'(y_k) := w_k$ for $1 \le k \le q$, after safely $\alpha$-renaming $y_1, \dots, y_q$ and $w_1, \dots, w_q$ to be pairwise distinct and disjoint from $\mathrm{dom}(\pi) \cup \mathrm{cod}(\pi) \cup \{f_1, \dots, f_n, z\} \cup S_{\mathrm{fresh}}$) yields $\pi'(\theta^*(t_1')) =_\alpha \theta^*(t_2')$ where $t_1' = \lambda y_{q+1} \dots y_{p_1}. s_1$ and $t_2' = \lambda w_{q+1} \dots w_{p_2}. s_2$ have $\ell(\theta^*(t_1')) = \ell(\theta^*(t_2')) = L - q$.
  - **If $p_1 = p_2$ ($t_1' = s_1$, $t_2' = s_2$):** Since $\ell(\theta^*(f_i u)) = n + m \neq 1 + n + m = \ell(\theta^*(f_j))$, $s_1$ and $s_2$ are both in case (2) or both in case (3).
    - If both are in case (2) ($s_1 = f_i, s_2 = f_j$): stripping the $1 + n + m$ binders $\lambda z. \lambda g_1 \dots g_n h_1 \dots h_m$ matches the $n$ bound variables $g_1, \dots, g_n$ in positional order, so the heads $g_i$ and $g_j$ correspond to the same binder index, forcing $i = j$. Thus $\pi'(s_1) = f_i = s_2$, hence $\pi(t_1) =_\alpha t_2$.
    - If both are in case (3) ($s_1 = f_i u_1, s_2 = f_j u_2$): stripping the $n + m$ binders $\lambda g_1 \dots g_n h_1 \dots h_m$ gives $g_i(\pi'(\theta^*(u_1))\vec{g}\vec{h}) =_\alpha g_j(\theta^*(u_2)\vec{g}\vec{h})$ (with the binder correspondence mapping each $g_k \mapsto g_k, h_k \mapsto h_k$). Comparing heads gives $i = j$, and stripping the $n + m$ trailing arguments $\vec{g}\vec{h}$ gives $\pi'(\theta^*(u_1)) =_\alpha \theta^*(u_2)$. By the induction hypothesis, $\pi'(u_1) =_\alpha u_2$, hence $\pi'(s_1) = f_i \pi'(u_1) =_\alpha f_j u_2 = s_2$, and therefore $\pi(t_1) =_\alpha t_2$.
  - **If $p_1 \neq p_2$:** By symmetry, assume $p_1 > p_2$, so $t_2' = s_2$ and $t_1' = \lambda y_{q+1} \dots y_{p_1}. s_1$ with $p_1 - q \ge 1$. Since $\ell(\theta^*(t_1')) \ge 1 + n + m$ while $\ell(\theta^*(s_2)) \le 1 + n + m$, the only possibility is $\ell(\theta^*(t_1')) = \ell(\theta^*(s_2)) = 1 + n + m$, i.e., $p_1 - q = 1$, $s_1 = f_i u_1$ (case (3)), and $s_2 = f_j$ (case (2))! Comparing
    $$\pi'(\theta^*(\lambda y_{p_1}. f_i u_1)) = \lambda y_{p_1}. \lambda \vec{g}\vec{h}.\; g_i(\pi'(\theta^*(u_1))\vec{g}\vec{h}) \quad \text{and} \quad \theta^*(f_j) = \lambda z. \lambda \vec{g}\vec{h}.\; g_j(z \vec{g}\vec{h})$$
    (with $y_{p_1}$ $\alpha$-renamed disjoint from $\mathrm{dom}(\pi') \cup \mathrm{cod}(\pi') \cup \{f_1, \dots, f_n, z\} \cup S_{\mathrm{fresh}}$, and setting $\pi'' := \pi' \cup \{y_{p_1} \mapsto z\}$ — a bijection since $z \notin \mathrm{cod}(\pi')$) gives $i = j$ and $\pi''(\theta^*(u_1)) =_\alpha z$. Since $z$ is a variable outside $\{f_1, \dots, f_n\}$, $\pi''(\theta^*(u_1)) = z$ forces $u_1$ to be a variable (case (1)) with $\pi''(u_1) = z$. Because $\pi''$ is a bijection and $\pi''(y_{p_1}) = z$, we get $u_1 = y_{p_1}$! Thus $t_1' = \lambda y_{p_1}. f_i y_{p_1}$ is an $\eta$-redex inside $A$, contradicting that $A$ is $\eta$-normal! $\square$

Applying Claim 4 to $t_1 = A$, $t_2 = B$, and $\pi = \mathrm{id}_\emptyset$ using `(4)` yields $A =_\alpha B$. Therefore
$$\mathsf{H}_{\sigma \to \tau} M' \;\simeq_{\beta\eta}\; A =_\alpha B \;\simeq_{\beta\eta}\; \mathsf{K}_{\sigma \to \tau} M',$$
completing the proof! $\square$

---

## Remarks

1. **Why $m > \mathrm{size}(A) + \mathrm{size}(B)$ is necessary.** With $m = 0$ and $n = 1$, the substitution $Q_1 = \lambda z. \lambda g_1. g_1(z g_1)$ collides on the distinct $\beta\eta$-normal terms $A = \lambda w. \lambda y. y(w y)$ and $B = f_1$, giving $\theta^*(A) =_\alpha \lambda w. \lambda g_1. g_1(w g_1) =_\alpha \theta^*(B)$. Adding $m$ dummy arguments $h_1, \dots, h_m$ of a fresh type $U$ separates their leading-$\lambda$ counts ($2$ vs $2 + m$).
2. **$\beta$-only premise.** If `(1)` holds up to $\beta$-equivalence only, then since $\simeq_\beta \subseteq \simeq_{\beta\eta}$, `(3)` and `(4)` still hold by Claim 3(1)–(2),(4) and Church–Rosser for $\beta\eta$-reduction, and Claim 4 still yields $A =_\alpha B$ for the $\beta\eta$-normal forms $A, B$ of $\mathsf{H}_{\sigma \to \tau} M', \mathsf{K}_{\sigma \to \tau} M'$, hence `(2)` holds up to $\beta\eta$-equivalence.
3. **Closed terms of universally quantified type.** If $\vdash M' : \forall W_1 \dots W_k. (\sigma \to \tau)$ is closed in System F, then $x : \sigma \vdash M' x : \tau$ is in $\mathcal{F}[\sigma, \tau]$ (using $\forall$E with $W_j$); applying the theorem yields $\mathsf{H}_{\sigma \to \tau} M' \simeq_{\beta\eta} \mathsf{K}_{\sigma \to \tau} M'$, and substituting $\lambda x. x$ for $f_{W_1}, \dots, f_{W_k}$ yields $\mathsf{H}_{\forall \vec{W}.(\sigma \to \tau)} M' \simeq_{\beta\eta} \mathsf{K}_{\forall \vec{W}.(\sigma \to \tau)} M'$.
