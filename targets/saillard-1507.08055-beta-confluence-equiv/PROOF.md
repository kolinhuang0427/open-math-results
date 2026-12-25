# Proof: Equivalence of Saillard's and Blanqui's Rewriting Modulo $\beta$ for Confluence

**Question** (R. Saillard, *LFMTP 2015*, *EPTCS* `185:87–101`, `doi:10.4204/EPTCS.185.6`, `arXiv:1507.08055v1`, pp. 100–101): Are Saillard's encoding-based rewriting modulo $\beta$ ($\to_{\beta\Gamma^b}$, Def. 6.1) and Blanqui's direct rewriting modulo $\beta$ ($\to_{\beta B} := \to_\beta \cup \to_{\Gamma,\beta}$, adapted from Blanqui `arXiv:1509.00649` Defs. 23, 25, 26 without $\eta$) equivalent with respect to confluence?

---

## 1. Exact Definitions

Work on untyped $\lambda\Pi$-terms modulo $\alpha$-equivalence (Saillard Fig. 1, p. 88):
$$t, u, v ::= x \mid c \mid C \mid u\, v \mid \lambda x:A.\, t \mid \Pi x:A.\, B \mid \mathsf{Type} \mid \mathsf{Kind}.$$
Write $\to_\beta$ for the compatible closure of $(\lambda x:A.\, u)\, v \to_\beta u[v/x]$ (note that reducing a $\beta$-redex discards the domain annotation $A$, and $\to_\beta$ also acts inside $A$). By standard Tait–Martin-Löf parallel reduction $\Rightarrow_\beta$ (extended with $A \Rightarrow_\beta A', u \Rightarrow_\beta u' \implies \lambda x:A.\, u \Rightarrow_\beta \lambda x:A'.\, u'$ and similarly for $\Pi$), **$\to_\beta$ is confluent ($\mathrm{CR}(\to_\beta)$)** on untyped $\lambda\Pi$-terms.

Let $\Gamma$ be a global context of rewrite rules $(l \hookrightarrow r)$ satisfying:
- **Saillard Def. 5.6 (p. 97):** $l$ is a $\lambda\Pi$-pattern (Def. 5.5, with arity map $\mathcal{A}$), $\mathrm{FV}(r) \subseteq \mathrm{FV}(l)$, and every free occurrence of each $f \in \mathrm{FV}(l)$ in $l$ and $r$ is applied to exactly $\mathcal{A}(f)$ arguments.
- **Blanqui Defs. 23 & 26 (`arXiv:1509.00649`, pp. 31–34):** $l$ is a **$\beta$-normal, constant-headed** pattern of the form $c\, \vec{l}$ (where $c$ is a constant symbol; in particular, $l$ contains no $\beta$-redex and is neither a variable nor a $\lambda$-abstraction).

Define the two rewrite-modulo-$\beta$ relations (restricting Blanqui's Def. 26 to $\beta$, i.e. dropping $=_\eta$, as in Saillard p. 101):

1. **Saillard's $\to_S := \to_{\Gamma^b}$ (Def. 6.1, p. 97):** $t_1 \to_S t_2$ iff $\|t_1\| \to_{\mathrm{HRS}(\Gamma)} \|t_2\|$, where $\|\cdot\|$ is the bijection (Lemma 5.1, p. 95) from untyped $\lambda\Pi$-terms to well-typed $\mathrm{Sig}(\lambda\Pi)$-HRS terms of base type $\mathsf{Term}$ (in long $\beta\eta$-normal form), and $\mathrm{HRS}(\Gamma) = \{ \|l\|_\emptyset \hookrightarrow \|r\|_\emptyset \mid (l \hookrightarrow r) \in \Gamma \}$ (Def. 5.4, p. 96). Put $\to_{\beta S} := \to_\beta \cup \to_S$ (which equals $\to_{\beta\Gamma^b}$ by Lemma 6.1).
   Concretely, let $\tilde{\sigma}$ assign to each $f \in \mathrm{FV}(l)$ with $\mathcal{A}(f) = n$ a long $\beta\eta$-normal HRS term $\underline{\lambda} y_1 \dots \underline{\lambda} y_n.\, \|a_f\|$ (with $y_1, \dots, y_n$ pairwise distinct and $a_f$ a $\lambda\Pi$-term). Write $r_S(\tilde{\sigma}) := (\tilde{\sigma}(\|r\|_\emptyset)\downarrow_\beta^\eta)^{\|\cdot\|^{-1}}$. Then $t_1 \to_S t_2$ iff there exist $p \in \mathrm{Pos}(t_1)$, $(l \hookrightarrow r) \in \Gamma$, and such a $\tilde{\sigma}$ with $t_1|_p = (\tilde{\sigma}(\|l\|_\emptyset)\downarrow_\beta^\eta)^{\|\cdot\|^{-1}}$ and $t_2 = t_1[r_S(\tilde{\sigma})]_p$.

2. **Blanqui's $\to_B := \to_{\Gamma,\beta}$ (Def. 26 without $\eta$, pp. 33–34):** A substitution $\sigma$ on $\mathrm{FV}(l)$ is *valid wrt $l$* if for every $f \in \mathrm{FV}(l)$ with $\mathcal{A}(f) = n$, $\sigma(f) = \lambda y_1:T_1 \dots \lambda y_n:T_n.\, a_f$ for pairwise distinct variables $y_1, \dots, y_n$ and a $\lambda\Pi$-term $a_f$ (with $\sigma(f) = a_f$ when $n = 0$; the annotations $T_i$ are arbitrary type terms, or the matching types in the typed setting). The valuation $\hat{\sigma}$ (Def. 25) is defined inductively by:
   - $\hat{\sigma}(c) = c$, $\hat{\sigma}(\mathsf{Type}) = \mathsf{Type}$, $\hat{\sigma}(\mathsf{Kind}) = \mathsf{Kind}$, and $\hat{\sigma}(z) = z$ for bound variables $z \notin \mathrm{FV}(l)$,
   - $\hat{\sigma}(\lambda x:A.\, u) = \lambda x:\hat{\sigma}(A).\, \hat{\sigma}(u)$ and $\hat{\sigma}(\Pi x:A.\, B) = \Pi x:\hat{\sigma}(A).\, \hat{\sigma}(B)$ (with $\sigma$ renamed away from $x$),
   - $\hat{\sigma}(f\, t_1 \dots t_n) = a_f[t_1/y_1, \dots, t_n/y_n]$ for $f \in \mathrm{FV}(l)$ with $\mathcal{A}(f) = n$ (note that in a pattern $l$, $t_1, \dots, t_n$ are distinct bound variables),
   - $\hat{\sigma}(u\, v) = \hat{\sigma}(u)\, \hat{\sigma}(v)$ otherwise.
   Then $t_1 \to_B t_2$ iff there exist $p \in \mathrm{Pos}(t_1)$, $(l \hookrightarrow r) \in \Gamma$, and $\sigma$ valid wrt $l$ with $t_1|_p = \hat{\sigma}(l)$ and $t_2 = t_1[r\sigma]_p$ (ordinary capture-avoiding substitution $r\sigma$). Put $\to_{\beta B} := \to_\beta \cup \to_B$.

*(Note: literal Saillard Def. 5.5 bullet 5 writes $p\, (\lambda x:A.\, q) \in \mathcal{P}_V$, which already covers his own rule $\mathrm{D}(\lambda x:R.\, \mathrm{Exp}\,(f\, x))$ with $p = \mathrm{D} \in \mathcal{P}_V$, but omits bare $\lambda x:A.\, q$ inside abstractions; the proof below allows bare $\lambda x:A.\, q$ inside constant-headed $\beta$-normal LHSs $c\, \vec{l}$. Also note that literal Def. 5.5 permits $\beta$-redexes inside domain annotations $A$, which Theorem 1's $\beta$-normality hypothesis excludes.)*

---

## 2. Main Theorem

**Theorem 1.** Under the hypotheses of §1 ($\Gamma$ obeys Saillard Def. 5.6 and every LHS $l$ is a $\beta$-normal, constant-headed pattern $c\, \vec{l}$),
$$\mathrm{CR}(\to_{\beta S}) \iff \mathrm{CR}(\to_{\beta B}).$$

### Lemma 1 (Substitution correspondence)
Let $(l \hookrightarrow r) \in \Gamma$ with arity map $\mathcal{A}$. For any $\sigma$ valid wrt $l$ with $\sigma(f) = \lambda y_1:T_1 \dots \lambda y_n:T_n.\, a_f$ ($n = \mathcal{A}(f)$), define $\tilde{\sigma}(f) := \underline{\lambda} y_1 \dots \underline{\lambda} y_n.\, \|a_f\|$. Conversely, given any well-typed HRS substitution $\tilde{\sigma}$ into long $\beta\eta$-normal forms such that $\tilde{\sigma}(\|l\|_\emptyset)\downarrow_\beta^\eta = \|u\|$ for a $\lambda\Pi$-term $u$, each $\tilde{\sigma}(f)$ has the form $\underline{\lambda} y_1 \dots \underline{\lambda} y_n.\, \|a_f\|$ for a unique $\lambda\Pi$-term $a_f$ (containing no higher-order free variables), and setting $\sigma(f) := \lambda y_1:T_1 \dots \lambda y_n:T_n.\, a_f$ (with any type annotations $T_i$, e.g. $\mathsf{Type}$) gives a substitution valid wrt $l$. In both directions:
1. $\hat{\sigma}(l) = (\tilde{\sigma}(\|l\|_\emptyset)\downarrow_\beta^\eta)^{\|\cdot\|^{-1}}$, and
2. $r\sigma \twoheadrightarrow_\beta r_S(\tilde{\sigma})$.

*Proof.*
First check the converse well-formedness: in $\mathrm{Sig}(\lambda\Pi)$, the only base type is $\mathsf{Term}$, so a long $\beta\eta$-normal form of type $\mathsf{Term}^n \to \mathsf{Term}$ has shape $\underline{\lambda} y_1 \dots \underline{\lambda} y_n.\, M$ with $M : \mathsf{Term}$. Every $f \in \mathrm{FV}(l)$ occurs in $l$ applied to $n$ pairwise distinct bound variables $\vec{w}$, so $\tilde{\sigma}(f(\vec{w}))\downarrow_\beta^\eta = M[\vec{w}/\vec{y}]$ occurs inside $\|u\|$, which contains no higher-order free variables (since $u$ is a $\lambda\Pi$-term). Thus $M$ contains no higher-order free variables (every $y_i$ also has type $\mathsf{Term}$), and by the bijection $\|\cdot\|$ (Lemma 5.1) $M = \|a_f\|$ for a unique $\lambda\Pi$-term $a_f$.

Part (1) follows by structural induction on the pattern $l$ (Def. 5.5):
- constants, $\mathsf{Type}$, $\mathsf{Kind}$, and bound variables $z \in V_0$ agree identically;
- for $\lambda z:A.\, q$ and $\Pi z:A.\, B$, since $\mathrm{FV}(A) \subseteq V_0$ contains no free variables from $\mathrm{FV}(l)$, both sides yield $\lambda z:\hat{\sigma}(A).\, \hat{\sigma}(q)$ (resp. $\Pi$);
- for a pattern leaf $f\, w_1 \dots w_n$ ($f \notin V_0$, $w_i \in V_0$ distinct, $n = \mathcal{A}(f)$):
  $$\|\hat{\sigma}(f\, w_1 \dots w_n)\| = \|a_f[\vec{w}/\vec{y}]\| = \|a_f\|[\vec{w}/\vec{y}] = (\underline{\lambda}\vec{y}.\, \|a_f\|)(\vec{w})\downarrow_\beta^\eta = \tilde{\sigma}(\|f\, w_1 \dots w_n\|_V)\downarrow_\beta^\eta;$$
- for all other applications $p\, q$, both sides apply the inductive results.
Injectivity of $\|\cdot\|$ yields (1).

Part (2) follows by structural induction on $r$ (using Def. 5.6: every free occurrence of $f \in \mathrm{FV}(r)$ is applied to exactly $n = \mathcal{A}(f)$ arguments):
- constants, sorts, and variables $z \notin \mathrm{FV}(l)$: $z\sigma = z = z_S(\tilde{\sigma})$;
- abstractions $\lambda z:A.\, q$ and products $\Pi z:A.\, B$ (with $z$ renamed away from $\mathrm{dom}(\sigma)$ and $\mathrm{FV}(\sigma)$): apply IH to $A$ and $q$ (resp. $B$);
- $f\, w_1 \dots w_n$ ($f \in \mathrm{FV}(l)$, $n = \mathcal{A}(f)$): by IH, $w_i\sigma \twoheadrightarrow_\beta (w_i)_S(\tilde{\sigma})$ for each $i = 1, \dots, n$. Therefore
  $$(f\, w_1 \dots w_n)\sigma = (\lambda y_1:T_1 \dots \lambda y_n:T_n.\, a_f)\, (w_1\sigma) \cdots (w_n\sigma)$$
  $$\twoheadrightarrow_\beta (\lambda y_1:T_1 \dots \lambda y_n:T_n.\, a_f)\, (w_1)_S(\tilde{\sigma}) \cdots (w_n)_S(\tilde{\sigma}) \to_\beta^n a_f[(w_1)_S(\tilde{\sigma})/y_1, \dots, (w_n)_S(\tilde{\sigma})/y_n] = (f\, w_1 \dots w_n)_S(\tilde{\sigma});$$
- all other applications $p\, q$: apply IH to $p$ and $q$.
Note that reducing the arguments $w_i\sigma$ first guarantees termination of this finite $\beta$-reduction even for untyped non-normalizing $a_f$, and each head $\beta$-step drops its annotation $T_i$, matching $r_S(\tilde{\sigma})$ syntactically (up to $\alpha$-equivalence). $\square$

### Corollary 1 (One-step simulation)
1. **(S-by-B)** If $a \to_S b$, then there exists $c$ such that $a \to_B c$ and $c \twoheadrightarrow_\beta b$. In particular, $\to_S \subseteq \to_{\beta B}^+$.
2. **(B-by-S)** If $a \to_B b$, then there exists $c$ such that $a \to_S c$ and $b \twoheadrightarrow_\beta c$.

*Proof.* Immediate from Lemma 1 (applied inside the surrounding context $a[\cdot]_p$). $\square$

### Lemma 2 ($\beta$-projection over $\to_S$)
If $a \to_S b$ and $a \twoheadrightarrow_\beta a'$, then there exists $b'$ such that $a' \twoheadrightarrow_{\beta S} b'$ and $b \twoheadrightarrow_\beta b'$.

*Proof.* Write $a = C[\hat{\sigma}(l)]$ and $b = C[r_S(\tilde{\sigma})]$ for some one-hole context $C[\bullet]$, rule $(l \hookrightarrow r) \in \Gamma$ with $l = c\, \vec{l}$ ($\beta$-normal, constant-headed), and $\tilde{\sigma}(f) = \underline{\lambda}\vec{y}.\, \|a_f\|$. Let $\bullet$ be a fresh constant symbol, and consider the term $a_\bullet := C[\bullet]$.

We track the $\beta$-reduction $a \twoheadrightarrow_\beta a'$ by induction on its length: because $l = c\, \vec{l}$ is **constant-headed** and **$\beta$-normal**, no pattern-variable leaf $f\, \vec{w}$ sits in function position of an outer application in $l$ (under both Saillard Def. 5.5 and Blanqui Def. 23), and domain annotations $A$ in $l$ are $\beta$-normal with $\mathrm{FV}(A) \subseteq V_0$. Therefore no $\beta$-redex can ever be created at the boundary between a hole $\bullet$ (holding a $\beta$-reduct of $\hat{\sigma}(l)$, which remains headed by $c$) and its surrounding context, nor at any non-leaf position of the pattern skeleton of $l$. Hence each $\beta$-step in $a \twoheadrightarrow_\beta a'$ is either:
- (i) at a position in the context $C'$ (outside all holes $\bullet$), which applies identically to $C'[\bullet, \dots, \bullet]$ (possibly erasing or duplicating some holes); or
- (ii) strictly inside some leaf occurrence $a_{f, i, j}$ (a $\beta$-reduct of $a_f$ with bound variables $\vec{y}$ renamed to the pattern's distinct bound variables $\vec{w}$, which are variables and therefore create no new $\beta$-redexes when substituted into $a_f$).

Consequently, at the end of $a \twoheadrightarrow_\beta a'$, we obtain a multi-hole context $C'[\bullet, \dots, \bullet]$ (with $K \ge 0$ pairwise disjoint holes) such that:
- $C[\bullet] \twoheadrightarrow_\beta C'[\bullet, \dots, \bullet]$, and
- $a' = C'[t_1, \dots, t_K]$, where each $t_i$ still matches the skeleton of $l$ with leaf occurrences $a_{f, i, j}$ (for $f \in \mathrm{FV}(l)$ and $j = 1, \dots, m_f$, the multiplicity of $f$ in $l$) satisfying $a_f \twoheadrightarrow_\beta a_{f, i, j}$ (modulo the renaming $\vec{y} \mapsto \vec{w}$).

For each $f \in \mathrm{FV}(l)$, the set $D_f := \{a_f\} \cup \{a_{f, i, j} \mid 1 \le i \le K,\; 1 \le j \le m_f\}$ is a finite set of $\beta$-reducts of $a_f$. By confluence of $\to_\beta$ ($\mathrm{CR}(\to_\beta)$), there exists a common $\beta$-reduct $d_f$ such that $u \twoheadrightarrow_\beta d_f$ for every $u \in D_f$. Define $\tilde{\tau}(f) := \underline{\lambda}\vec{y}.\, \|d_f\|$ and $r_d := r_S(\tilde{\tau})$, and set $b' := C'[r_d, \dots, r_d]$.

1. **$a' \twoheadrightarrow_{\beta S} b'$:** For each hole $i \in \{1, \dots, K\}$, reduce every leaf occurrence $a_{f, i, j} \twoheadrightarrow_\beta d_f$ (with $\vec{y} \mapsto \vec{w}$), yielding $t_i \twoheadrightarrow_\beta \hat{\tau}(l)$. Then apply $l \hookrightarrow r$ via $\to_S$ at each of the $K$ disjoint holes:
   $$a' = C'[t_1, \dots, t_K] \twoheadrightarrow_\beta C'[\hat{\tau}(l), \dots, \hat{\tau}(l)] \to_S^K C'[r_d, \dots, r_d] = b'.$$
2. **$b \twoheadrightarrow_\beta b'$:** Substituting $r_S(\tilde{\sigma})$ into $C[\bullet] \twoheadrightarrow_\beta C'[\bullet, \dots, \bullet]$ gives $b = C[r_S(\tilde{\sigma})] \twoheadrightarrow_\beta C'[r_S(\tilde{\sigma}), \dots, r_S(\tilde{\sigma})]$. Since $a_f \twoheadrightarrow_\beta d_f$ for every $f \in \mathrm{FV}(l)$, a straightforward structural induction on $r$ (using compatibility of $\twoheadrightarrow_\beta$ with capture-avoiding substitution) gives $r_S(\tilde{\sigma}) \twoheadrightarrow_\beta r_S(\tilde{\tau}) = r_d$. Hence $b \twoheadrightarrow_\beta C'[r_d, \dots, r_d] = b'$. $\square$

### Lemma 3 (Global $\beta$-lifting of $\twoheadrightarrow_{\beta B}$ into $\twoheadrightarrow_{\beta S}$)
For all terms $x, x_0, y$, if $x \twoheadrightarrow_\beta x_0$ and $x \twoheadrightarrow_{\beta B} y$, then there exists $y_0$ such that $x_0 \twoheadrightarrow_{\beta S} y_0$ and $y \twoheadrightarrow_\beta y_0$.

*Proof.* By induction on the number of steps $k$ in $x \twoheadrightarrow_{\beta B} y$.
- **$k = 0$:** $y = x$; take $y_0 := x_0$.
- **$k \ge 1$:** Write $x \to_{\beta B} z \twoheadrightarrow_{\beta B} y$ (with $k - 1$ steps in $z \twoheadrightarrow_{\beta B} y$).
  - If $x \to_\beta z$: by $\mathrm{CR}(\to_\beta)$, there exists $z_0$ with $x_0 \twoheadrightarrow_\beta z_0$ and $z \twoheadrightarrow_\beta z_0$. Applying IH to $z \twoheadrightarrow_\beta z_0$ and $z \twoheadrightarrow_{\beta B} y$ yields $y_0$ with $z_0 \twoheadrightarrow_{\beta S} y_0$ and $y \twoheadrightarrow_\beta y_0$; thus $x_0 \twoheadrightarrow_\beta z_0 \twoheadrightarrow_{\beta S} y_0$.
  - If $x \to_B z$: by Corollary 1(2), there exists $z_1$ with $x \to_S z_1$ and $z \twoheadrightarrow_\beta z_1$. By Lemma 2 applied to $x \to_S z_1$ and $x \twoheadrightarrow_\beta x_0$, there exists $z_0$ with $x_0 \twoheadrightarrow_{\beta S} z_0$ and $z_1 \twoheadrightarrow_\beta z_0$. Thus $z \twoheadrightarrow_\beta z_1 \twoheadrightarrow_\beta z_0$. Applying IH to $z \twoheadrightarrow_\beta z_0$ and $z \twoheadrightarrow_{\beta B} y$ yields $y_0$ with $z_0 \twoheadrightarrow_{\beta S} y_0$ and $y \twoheadrightarrow_\beta y_0$; hence $x_0 \twoheadrightarrow_{\beta S} z_0 \twoheadrightarrow_{\beta S} y_0$. $\square$

### Proof of Theorem 1
- **($\Leftarrow$) Assume $\mathrm{CR}(\to_{\beta B})$.** Let $s \twoheadrightarrow_{\beta S} t_1$ and $s \twoheadrightarrow_{\beta S} t_2$. By Corollary 1(1), $s \twoheadrightarrow_{\beta B} t_1$ and $s \twoheadrightarrow_{\beta B} t_2$. By $\mathrm{CR}(\to_{\beta B})$, there exists $w$ with $t_1 \twoheadrightarrow_{\beta B} w$ and $t_2 \twoheadrightarrow_{\beta B} w$. Applying Lemma 3 to $t_1 \twoheadrightarrow_\beta t_1, t_1 \twoheadrightarrow_{\beta B} w$ and to $t_2 \twoheadrightarrow_\beta t_2, t_2 \twoheadrightarrow_{\beta B} w$ yields $w_1, w_2$ with
  $$t_1 \twoheadrightarrow_{\beta S} w_1 \twoheadleftarrow_\beta w \twoheadrightarrow_\beta w_2 \twoheadleftarrow_{\beta S} t_2.$$
  By $\mathrm{CR}(\to_\beta)$, there exists $w^*$ with $w_1 \twoheadrightarrow_\beta w^*$ and $w_2 \twoheadrightarrow_\beta w^*$. Therefore $t_1 \twoheadrightarrow_{\beta S} w^* \twoheadleftarrow_{\beta S} t_2$, proving $\mathrm{CR}(\to_{\beta S})$.

- **($\Rightarrow$) Assume $\mathrm{CR}(\to_{\beta S})$.** Let $s \twoheadrightarrow_{\beta B} t_1$ and $s \twoheadrightarrow_{\beta B} t_2$. Applying Lemma 3 to $s \twoheadrightarrow_\beta s, s \twoheadrightarrow_{\beta B} t_1$ and to $s \twoheadrightarrow_\beta s, s \twoheadrightarrow_{\beta B} t_2$ yields $t'_1, t'_2$ with
  $$s \twoheadrightarrow_{\beta S} t'_1 \twoheadleftarrow_\beta t_1 \qquad \text{and} \qquad s \twoheadrightarrow_{\beta S} t'_2 \twoheadleftarrow_\beta t_2.$$
  By $\mathrm{CR}(\to_{\beta S})$, there exists $w$ with $t'_1 \twoheadrightarrow_{\beta S} w$ and $t'_2 \twoheadrightarrow_{\beta S} w$. By Corollary 1(1), $t'_1 \twoheadrightarrow_{\beta B} w$ and $t'_2 \twoheadrightarrow_{\beta B} w$. Prepending $t_1 \twoheadrightarrow_\beta t'_1$ and $t_2 \twoheadrightarrow_\beta t'_2$ gives $t_1 \twoheadrightarrow_{\beta B} w \twoheadleftarrow_{\beta B} t_2$, proving $\mathrm{CR}(\to_{\beta B})$. $\square$

---

## 3. Sharpness / Boundary Remark (Non-$\beta$-Normal LHS Patterns)

If the $\beta$-normality hypothesis on LHSs (from Blanqui Def. 23) is dropped and an HRS pattern (Saillard Def. 4.3) whose $\|\cdot\|^{-1}$ contains a body $\beta$-redex is fed verbatim into Blanqui's Def. 26 (without $\eta$) — note that $r_2$ below places $\lambda z:R.\, (\lambda y:R.\, y)\, z$ in function position, so it is a Def. 4.3 HRS pattern rather than a literal Def. 5.5 pattern — confluence equivalence **fails**.

Let $R : \mathsf{Type}$, $h : (R \to R) \to R$, $d : R$, and define the two-rule, left-linear, well-typed context:
$$\Gamma_{\mathrm{nonbn}} := \Bigl\{\; (r_1)\;\; h(\lambda x:R.\, f\, x) \hookrightarrow h(\lambda x:R.\, f\, x), \qquad (r_2)\;\; h\bigl(\lambda x:R.\, (\lambda z:R.\, (\lambda y:R.\, y)\, z)\, x\bigr) \hookrightarrow d \;\Bigr\}.$$
Write $W(M) := (\lambda z:R.\, M[z/x])\, x$ (for fresh $z$). Then:
- **$\mathrm{CR}(\to_{\beta S})$ is FALSE.** Put $t_0 := h(\lambda x:R.\, W(W(x)))$. Under $\to_{\beta S}$, $t_0 \to_S d$ (by $r_2$) and $t_0 \to_\beta^2 t_2 := h(\lambda x:R.\, x)$. The term $d$ is a $\to_{\beta S}$-normal form; on $t_2$, rule $r_2$ does not match, $\to_\beta$ does not apply, and $r_1$ yields only $t_2 \to_S t_2$ (since $(\tilde{\sigma}(\|r_1\|_\emptyset)\downarrow_\beta^\eta)^{\|\cdot\|^{-1}} = t_2$). Hence $d$ and $t_2$ have no common $\to_{\beta S}$-reduct.
- **$\mathrm{CR}(\to_{\beta B})$ is TRUE.** Under $\to_B$, rule $r_1$ sends $h(\lambda x:R.\, M) \to_B h(\lambda x:R.\, W(M))$ for every $M$ (with $\sigma(f) = \lambda z:R.\, M[z/x]$). Note that $h(\lambda x:R.\, W(M)) \to_\beta h(\lambda x:R.\, M)$, so $\to_{B, r_1} \subseteq \mathrel{\leftarrow_\beta}$. Meanwhile, define $\to_d$ as the compatible closure of $h(\lambda x:R.\, M) \to_d d$ whenever $M \twoheadrightarrow_\beta x$, and set $\to_{\beta d} := \to_\beta \cup \to_d$.
  1. Every $\to_d$-step is simulated by $\to_{\beta B}^+$:
     $$h(\lambda x:R.\, M) \twoheadrightarrow_\beta h(\lambda x:R.\, x) \to_{B, r_1} h(\lambda x:R.\, W(x)) \to_{B, r_1} h(\lambda x:R.\, W(W(x))) \to_{B, r_2} d.$$
  2. $\to_{B, r_1} \subseteq \mathrel{\leftarrow_\beta} \subseteq \mathrel{\equiv_{\beta d}}$, and $\to_{B, r_2} \subseteq \to_d$ (since $W(W(x)) \to_\beta^2 x$), so $\equiv_{\beta B} = \equiv_{\beta d}$.
  3. $\to_d$ and $\to_\beta$ are each confluent and commute:
     - $\to_d$ is diamond (up to reflexive closure) because replacing a subterm $s = h(\lambda u:R.\, N)$ of $M$ by the constant $d$ preserves $M \twoheadrightarrow_\beta x$ (tracking $s$ by a fresh marker $\bullet$: since $s$ is constant-headed and $x$ is a variable, $\bullet$ cannot survive into $x$ nor create a $\beta$-redex, so it is erased in $M \twoheadrightarrow_\beta x$, hence $M[d] \twoheadrightarrow_\beta x$ as well).
     - $\to_\beta$ and $\to_d$ commute: note that $R$ is a constant (so $\Rightarrow_\beta$ cannot alter $R$). If $h(\lambda x:R.\, M) \to_d d$ ($M \twoheadrightarrow_\beta x$) and $M \Rightarrow_\beta M'$, then by $\mathrm{CR}(\to_\beta)$ (and since $x$ is $\beta$-normal) $M' \twoheadrightarrow_\beta x$, so $h(\lambda x:R.\, M') \to_d d$; a $\Rightarrow_\beta$ step in $C[\bullet]$ above/disjoint from a $\to_d$-redex may duplicate or erase that redex, yielding $\mathrel{\Leftarrow_\beta} \circ \to_d \subseteq \twoheadrightarrow_d \circ \mathrel{\Leftarrow_\beta}$. By the Hindley–Rosen lemma, $\to_{\beta d}$ is confluent.
  4. For any $s \twoheadrightarrow_{\beta B} u_1$ and $s \twoheadrightarrow_{\beta B} u_2$, we have $u_1 \equiv_{\beta d} s \equiv_{\beta d} u_2$. By $\mathrm{CR}(\to_{\beta d})$, there exists $w$ with $u_1 \twoheadrightarrow_{\beta d} w \twoheadleftarrow_{\beta d} u_2$. By (1), $u_1 \twoheadrightarrow_{\beta B} w \twoheadleftarrow_{\beta B} u_2$.

*(Note: in $\Gamma_{\mathrm{nonbn}}$ on untyped terms, $\to_{B, r_1} \subseteq \mathrel{\leftarrow_\beta}$ holds unconditionally for arbitrary annotations $T$ on $\lambda z:T$ in $\sigma(f) = \lambda z:T.\, M[z/x]$, because $\beta$-reduction discards $T$; choosing $T = R$ is a valid untyped step in step (1) and is automatic in the simply-typed setting since $f : R \to R$.)*

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/saillard-1507.08055-beta-confluence-equiv/verify.py`.
It implements untyped $\lambda\Pi$-terms with exact de Bruijn $\alpha$-equality, $\to_\beta$, $\to_S$, and $\to_B$, and checks Lemma 1, Corollary 1, Lemma 2, and Lemma 3 exhaustively on concrete rule sets (including Saillard's `D`/`fMult` rule, non-left-linear rules, erasing rules, duplicating rules, arity-2 rules, and nested `Π` rules), plus verifies the $\Gamma_{\mathrm{nonbn}}$ boundary separation and strict AST purity.

---

## 5. Scope and Non-Claims

- Theorem 1 establishes confluence equivalence for rewriting modulo $\beta$ (without $\eta$) on global contexts $\Gamma$ satisfying Saillard Def. 5.6 with $\beta$-normal, constant-headed pattern LHSs (Blanqui Defs. 23 & 26).
- Section 3 ($\Gamma_{\mathrm{nonbn}}$) establishes the sharp boundary failure when non-$\beta$-normal LHS patterns are permitted verbatim in Blanqui's Def. 26 (without $\eta$).
- This proof does **not** address rewriting modulo $\beta\eta$, termination equivalence between the two definitions, external peer review, or formalization in Lean 4.
