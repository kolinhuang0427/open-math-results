# Proof: Testing Solution Uniqueness Is $\Pi^1_1$-Complete

## Theorem

Let $\mathrm{UNIQ}_{\mathcal{M}}$ denote the decision problem: given a finite system $E$ of equations over model $\mathcal{M}$ with ultimately periodic constants, does $E$ have **exactly one** solution?

Then $\mathrm{UNIQ}_{\mathcal{M}}$ is **$\Pi^1_1$-complete** (under computable many-one reducibility) for all three models in Table 1 of Jeż and Okhotin (`arXiv:1001.2932v2`, §6, `JezArtur.tex`, L1305–1319; published journal VoR: *Theory of Computing Systems* 51(2):196–228, 2012, `doi:10.1007/s00224-011-9352-5`, §6 Table 1, p. 227):

1. $\mathcal{M}_1$: over $2^{\mathbb{N}}$, with operations $\{+, \dotminus, \cup\}$ and ultimately periodic constants (and also with **singleton constants only**, as in Theorem 2 of both `arXiv:1001.2932v2` and *TOCS* 2012);
2. $\mathcal{M}_2$: over $2^{\mathbb{Z}}$, with operations $\{+, \cup\}$ and ultimately periodic constants (and also with singleton constants plus $\{\mathbb{N}, -\mathbb{N}\}$, as in Theorem 2 of *TOCS* 2012);
3. $\mathcal{M}_3$: over $2^{\mathbb{Z}}$, with operation $\{+\}$ and ultimately periodic constants.

This settles the open problem stated after Theorem 5 (`\label{solution_uniqueness_delta_1_2_proposition}`, `L1331–1342`) of `arXiv:1001.2932v2` (closing all three $\Pi^1_1 \leqslant \cdot \leqslant \Delta^1_2$ gaps in Table 1) and the open problem in §6 Proposition 7 (p. 226), Table 1 (p. 227, `in` $\Delta^1_2$), and §7 (p. 227) of the published *TOCS* 2012 VoR. In particular, the direct answer to *TOCS* 2012 §7 (*"is it $\Sigma^1_1$-hard or $\Pi^1_1$-hard?"*) is: **$\Pi^1_1$-complete — hence $\Pi^1_1$-hard and not $\Sigma^1_1$-hard** (as $\Pi^1_1 \neq \Sigma^1_1$).

*(Remark 1 below shows that the $\Pi^1_1$ upper bound remains valid even when $\cap$, $-$, and set complementation are added with arbitrary nesting depth.)*

---

## Key Insight

The naive formula
$$\mathrm{UNIQ}(e) \;\equiv\; \bigl(\exists X \subseteq \mathbb{N}\; \mathrm{Sol}(e, X)\bigr) \;\wedge\; \bigl(\forall X, Y \subseteq \mathbb{N}\; (\mathrm{Sol}(e, X) \wedge \mathrm{Sol}(e, Y) \to X = Y)\bigr)$$
places $\mathrm{UNIQ}$ in $\Sigma^1_1 \wedge \Pi^1_1 \subseteq \Delta^1_2$. However, whenever a system has a **unique** solution $X_0$, that solution is definable both in $\Sigma^1_1$ and in $\Pi^1_1$, hence is necessarily **hyperarithmetical** ($X_0 \in \Delta^1_1$). Replacing the unrestricted quantifier $\exists X \subseteq \mathbb{N}$ by $\exists X \in \Delta^1_1$ leaves the truth value of $\mathrm{UNIQ}(e)$ unchanged, and by the **Spector–Gandy theorem** (proved completely self-containedly below from Kleene's characterization $\Delta^1_1 = \mathrm{HYP}$), an existential quantifier over $\Delta^1_1$ applied to an arithmetical predicate yields a **$\Pi^1_1$** predicate. Thus $\mathrm{UNIQ}_{\mathcal{M}} \in \Pi^1_1$.

---

## Part 1: Uniform Arithmetical Formalization of $\mathrm{Sol}(e, X)$

### 1.1. Finite coding of ultimately periodic constants and tuples of sets

Let $\mathrm{pair}(a, b) := \frac{(a+b)(a+b+1)}{2} + b$ be the standard computable bijection $\mathbb{N}^2 \to \mathbb{N}$, and let $\zeta : \mathbb{Z} \to \mathbb{N}$ be the computable bijection defined by $\zeta(z) = 2z$ for $z \ge 0$ and $\zeta(z) = -2z - 1$ for $z < 0$.

Per `arXiv:1001.2932v2` §2 (`L307–310`), a set $C \subseteq \mathbb{Z}$ is *ultimately periodic* if there exist integers $d \ge 0$ and $p \ge 1$ such that
$$z \in C \iff z + p \in C \qquad \text{for all } z \in \mathbb{Z} \text{ with } |z| \ge d.$$
Such a set is uniquely determined by a finite triple $(d, p, F)$ where $F = C \cap [-d, d + p - 1]$ (uniquely *given* $(d, p)$; syntactic validity of a triple requires $-d \in F \iff -d + p \in F$ whenever $d \ge 1$):
- If $z \in [-d, d + p - 1]$, then $z \in C \iff z \in F$.
- If $z \ge d + p$, let $k = \lfloor (z - d)/p \rfloor \ge 1$. Then $z' := z - kp \in [d, d + p - 1]$, and for each $1 \le t \le k$ we have $z - tp \ge z' \ge d$, so $|z - tp| \ge d$; applying the periodicity condition $k$ times gives $z \in C \iff z' \in F$.
- If $z < -d$, let $k = \lceil (-d - z)/p \rceil \ge 1$. Then $z' := z + kp \in [-d, -d + p - 1] \subseteq [-d, d + p - 1]$, and for each $0 \le t < k$ we have $z + tp \le z' - p \le -d - 1 < -d$, so $|z + tp| > d$; applying the periodicity condition $k$ times gives $z \in C \iff z' \in F$.

(For $C \subseteq \mathbb{N}$, take $F = C \cap [0, d + p - 1]$ and omit the $z < -d$ branch.) Clearly membership $z \in C$ is a primitive recursive (in particular computable) relation in $((d, p, F), z)$.

A finite system $E$ of $m \ge 0$ equations $\varphi_i(X_1, \ldots, X_n) = \psi_i(X_1, \ldots, X_n)$ ($1 \le i \le m$) in $n \ge 0$ unknowns is encoded as a natural number $e \in \mathbb{N}$ specifying $n = n(e)$, $m = m(e)$, the finite constant triples, and the syntax trees of $\varphi_1, \psi_1, \ldots, \varphi_m, \psi_m$.

Encode an $n$-tuple $(X_1, \ldots, X_n)$ of subsets of $\mathbb{Z}$ as a single set $X \subseteq \mathbb{N}$ via
$$z \in X_j \iff \mathrm{pair}(j - 1, \zeta(z)) \in X \qquad (1 \le j \le n),$$
with the padding constraint $\mathrm{Pad}(e, X) :\equiv \forall a \ge n(e)\; \forall b \in \mathbb{N}\; (\mathrm{pair}(a, b) \notin X)$. (For $\mathcal{M}_1$, replace $\zeta(z)$ by $z \in \mathbb{N}$.) Because $\mathrm{pair}$ and $\zeta$ are bijections, this defines an exact bijection between $n$-tuples $(X_1, \ldots, X_n)$ and subsets $X \subseteq \mathbb{N}$ satisfying $\mathrm{Pad}(e, X)$.

### 1.2. $\mathrm{Sol}_{\mathcal{M}}(e, X)$ is uniformly $\Pi^0_2(X)$

For each of $\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_3$, every term $t$ is built solely from unknowns $X_j$, ultimately periodic constants $C$, and monotone existential operations $\cup, +, \dotminus$. Define a *membership derivation tree* $w$ for $(t, z)$ (coded as a natural number) inductively:
- **Variable leaf:** $t = X_j$, verified by $\mathrm{pair}(j - 1, \zeta(z)) \in X$ (or $\mathrm{pair}(j - 1, z) \in X$ in $\mathcal{M}_1$).
- **Constant leaf:** $t = C = (d, p, F)$, verified by the computable test $z \in C$.
- **Union node:** $t = t_1 \cup t_2$, with one child deriving $(t_1, z)$ or one child deriving $(t_2, z)$.
- **Addition node:** $t = t_1 + t_2$, with two children deriving $(t_1, u)$ and $(t_2, v)$ for some $u, v \in \mathbb{Z}$ (or $\mathbb{N}$ in $\mathcal{M}_1$) satisfying $u + v = z$.
- **Truncated subtraction node ($\mathcal{M}_1$ only):** $t = t_1 \dotminus t_2$ ($z \in \mathbb{N}$), with two children deriving $(t_1, u)$ and $(t_2, v)$ for some $u, v \in \mathbb{N}$ satisfying $u \ge z$ and $u - v = z$.

By structural induction on $t$, $z \in t(X_1, \ldots, X_n)$ holds if and only if there exists a valid derivation tree $w \in \mathbb{N}$ for $(t, z)$. Note that an empty constant ($\emptyset$) admits no valid leaf, so derivations involving $\emptyset$ automatically fail. Since verifying a finite tree $w$ requires only finitely many computable checks and finitely many membership queries to $X$, the relation $\mathrm{ValidTree}_{\mathcal{M}}(e, t, z, w, X)$ is primitive recursive in $X$ (uniformly in $e$), and hence
$$\mathrm{Mem}_{\mathcal{M}}(e, t, z, X) :\equiv \exists w \in \mathbb{N}\; \mathrm{ValidTree}_{\mathcal{M}}(e, t, z, w, X)$$
is $\Sigma^0_1(X)$ uniformly in $e$.

Now define
$$\mathrm{Sol}_{\mathcal{M}}(e, X) :\equiv \mathrm{Pad}(e, X) \;\wedge\; \forall i \in \{1, \ldots, m(e)\}\; \forall z\; \bigl(\mathrm{Mem}_{\mathcal{M}}(e, \varphi_i, z, X) \leftrightarrow \mathrm{Mem}_{\mathcal{M}}(e, \psi_i, z, X)\bigr),$$
with $z$ ranging over $\mathbb{N}$ for $\mathcal{M}_1$ and over $\mathbb{Z}$ (via $\zeta^{-1}$) for $\mathcal{M}_2, \mathcal{M}_3$. Because each implication $\exists w_1\, R_1(w_1) \to \exists w_2\, R_2(w_2)$ is equivalent to $\forall w_1\, \exists w_2\, (R_1(w_1) \to R_2(w_2))$ (which is $\Pi^0_2(X)$), and $\Pi^0_2(X)$ is closed under finite conjunctions and universal number quantifiers, $\mathrm{Sol}_{\mathcal{M}}(e, X)$ is **$\Pi^0_2(X)$ uniformly in $e$**. Moreover, if $X$ is replaced by a total $\{0, 1\}$-valued oracle computation $\Phi_i^{A}$ (i.e., writing $\Phi_i^A(q)\!\downarrow = 1$ for $q \in X$ and $\Phi_i^A(q)\!\downarrow = 0$ for $q \notin X$), every atomic query becomes $\Sigma^0_1(A)$ (and $\neg(q \in X)$ becomes $\Sigma^0_1(A)$ as well!), so $\mathrm{ValidTree}_{\mathcal{M}}(e, t, z, w, \Phi_i^A)$ is $\Sigma^0_1(A)$ and $\mathrm{Sol}_{\mathcal{M}}(e, \Phi_i^A)$ remains **arithmetical (in fact $\Pi^0_2(A)$) uniformly in $(e, i)$** whenever $\Phi_i^A$ is total with range $\subseteq \{0, 1\}$.

*(Check edge cases $n = 0$ or $m = 0$: if $n = 0$, $\mathrm{Pad}$ forces $X = \emptyset$, corresponding to the unique empty tuple $()$, and if $m = 0$ the empty conjunction holds so $\mathrm{UNIQ}(e)$ is true; if $n \ge 1$ and $m = 0$, at least $\emptyset$ and $\{0\}$ yield distinct tuples, so $\mathrm{UNIQ}(e)$ is false. All edge cases match.)*

---

## Part 2: Upper Bound ($\mathrm{UNIQ}_{\mathcal{M}} \in \Pi^1_1$)

### Lemma 1 (Reduction to hyperarithmetical existence)

For every system code $e \in \mathbb{N}$ of model $\mathcal{M} \in \{\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_3\}$,
$$\mathrm{UNIQ}_{\mathcal{M}}(e) \iff \underbrace{\bigl(\exists X \in \Delta^1_1\; \mathrm{Sol}_{\mathcal{M}}(e, X)\bigr)}_{(\mathrm{I})} \;\wedge\; \underbrace{\bigl(\forall X, Y \subseteq \mathbb{N}\; (\mathrm{Sol}_{\mathcal{M}}(e, X) \wedge \mathrm{Sol}_{\mathcal{M}}(e, Y) \to X = Y)\bigr)}_{(\mathrm{II})}.$$

**Proof.** $(\Leftarrow)$ Immediate since $\Delta^1_1 \subseteq 2^{\mathbb{N}}$, so (I) gives existence and (II) gives uniqueness.

$(\Rightarrow)$ Suppose $\mathrm{UNIQ}_{\mathcal{M}}(e)$ holds. Then (II) holds, and there is a unique $X_0 \subseteq \mathbb{N}$ satisfying $\mathrm{Sol}_{\mathcal{M}}(e, X_0)$. For every $q \in \mathbb{N}$:
- $q \in X_0 \iff \exists X \subseteq \mathbb{N}\; (\mathrm{Sol}_{\mathcal{M}}(e, X) \wedge q \in X)$, which is $\Sigma^1_1$ since $\mathrm{Sol}_{\mathcal{M}}$ is arithmetical;
- $q \in X_0 \iff \forall X \subseteq \mathbb{N}\; (\mathrm{Sol}_{\mathcal{M}}(e, X) \to q \in X)$, which is $\Pi^1_1$ since $\mathrm{Sol}_{\mathcal{M}}$ is arithmetical.

Hence $X_0 \in \Sigma^1_1 \cap \Pi^1_1 = \Delta^1_1$, establishing (I). $\square$

### Lemma 2 (Formula (II) is $\Pi^1_1$)

Since $\mathrm{Sol}_{\mathcal{M}}(e, X)$ and $\mathrm{Sol}_{\mathcal{M}}(e, Y)$ are arithmetical ($\Pi^0_2$) and $X = Y \equiv \forall q\,(q \in X \leftrightarrow q \in Y)$ is $\Pi^0_1(X, Y)$, the matrix $\mathrm{Sol}_{\mathcal{M}}(e, X) \wedge \mathrm{Sol}_{\mathcal{M}}(e, Y) \to X = Y$ is arithmetical (in fact $\Sigma^0_3$). Merging $\forall X, Y$ into a single quantifier $\forall Z \subseteq \mathbb{N}$ via $X = \{q : 2q \in Z\}$ and $Y = \{q : 2q+1 \in Z\}$ shows that (II) is $\Pi^1_1$. $\square$

### Lemma 3 (Formula (I) is $\Pi^1_1$, via Spector–Gandy)

For completeness, we give a self-contained proof of the needed direction of the Spector–Gandy theorem (Spector 1960; Gandy 1960) from Kleene's theorem $\Delta^1_1 = \mathrm{HYP}$.

Recall Kleene's system of ordinal notations $(\mathcal{O}, <_{\mathcal{O}})$ and the hyperarithmetical hierarchy $\{H_a : a \in \mathcal{O}\}$:
- $1 \in \mathcal{O}$, with $H_1 = \emptyset$ and no $<_{\mathcal{O}}$-predecessors.
- If $b \in \mathcal{O}$, then $2^b \in \mathcal{O}$, with $c <_{\mathcal{O}} 2^b \iff (c <_{\mathcal{O}} b \vee c = b)$, and $H_{2^b} = (H_b)'$ (the Turing jump of $H_b$).
- If $\varphi_d$ is a total computable function with $\varphi_d(k) \in \mathcal{O}$ and $\varphi_d(k) <_{\mathcal{O}} \varphi_d(k+1)$ for all $k \in \mathbb{N}$, then $3 \cdot 5^d \in \mathcal{O}$, with $c <_{\mathcal{O}} 3 \cdot 5^d \iff \exists k\,(c <_{\mathcal{O}} \varphi_d(k))$, and $H_{3\cdot 5^d} = \{\mathrm{pair}(k, q) : q \in H_{\varphi_d(k)}\}$.

By Kleene's theorem (e.g., Rogers §16.7 Thm. XXX, Sacks Ch. I §3), a set $X \subseteq \mathbb{N}$ belongs to $\Delta^1_1$ if and only if $X \le_T H_a$ for some $a \in \mathcal{O}$.

Define $\prec_{\mathrm{r.e.}}$ to be the smallest binary relation on $\mathbb{N}$ satisfying:
1. $b \prec_{\mathrm{r.e.}} 2^b$ for every $b \ge 1$;
2. $\varphi_d(k) \prec_{\mathrm{r.e.}} 3 \cdot 5^d$ whenever $d, k \in \mathbb{N}$ and $\varphi_d(k)\!\downarrow$;
3. if $c \prec_{\mathrm{r.e.}} b$ and $b \prec_{\mathrm{r.e.}} a$, then $c \prec_{\mathrm{r.e.}} a$.

Clearly $\prec_{\mathrm{r.e.}}$ is $\Sigma^0_1$ (membership is witnessed by a finite derivation tree).

**Claim 3a.** For every $a \in \mathcal{O}$, $\{b : b \prec_{\mathrm{r.e.}} a\} = \{b : b <_{\mathcal{O}} a\}$.

*Proof.* By transfinite induction on $|a|_{\mathcal{O}}$ (noting that the three forms $1$, $2^b$ with $b \ge 1$, and $3 \cdot 5^d$ with $d \ge 0$ are pairwise disjoint and determine $b, d$ uniquely).
- If $a = 1$: no rule derives $b \prec_{\mathrm{r.e.}} 1$, matching $\{b : b <_{\mathcal{O}} 1\} = \emptyset$.
- If $a = 2^b$ ($b \in \mathcal{O}$): by rules (1)–(3), $c \prec_{\mathrm{r.e.}} 2^b \iff (c = b \vee c \prec_{\mathrm{r.e.}} b)$, which by IH equals $c = b \vee c <_{\mathcal{O}} b \iff c <_{\mathcal{O}} 2^b$.
- If $a = 3 \cdot 5^d \in \mathcal{O}$: every $\varphi_d(k)$ converges, belongs to $\mathcal{O}$ with $|\varphi_d(k)|_{\mathcal{O}} < |a|_{\mathcal{O}}$, and satisfies $\varphi_d(k) <_{\mathcal{O}} \varphi_d(k+1)$. By rules (2)–(3) and IH, $c \prec_{\mathrm{r.e.}} a \iff \exists k\,(c = \varphi_d(k) \vee c <_{\mathcal{O}} \varphi_d(k)) \iff \exists k\,(c <_{\mathcal{O}} \varphi_d(k)) \iff c <_{\mathcal{O}} a$ (since $c = \varphi_d(k) \implies c <_{\mathcal{O}} \varphi_d(k+1)$). $\square$

**Claim 3b.** The set $\mathcal{O}$ is $\Pi^1_1$.

*Proof.* Let $D_a := \{b : b = a \vee b \prec_{\mathrm{r.e.}} a\}$. We claim $a \in \mathcal{O}$ if and only if both:
- (O1) $\forall b \in D_a\; \bigl[b = 1 \;\vee\; (\exists c \ge 1\; b = 2^c) \;\vee\; (\exists d\; (b = 3\cdot 5^d \wedge \forall k\; (\varphi_d(k)\!\downarrow \wedge \varphi_d(k) \prec_{\mathrm{r.e.}} \varphi_d(k+1))))\bigr]$;
- (O2) $\forall f \in \mathbb{N}^{\mathbb{N}}\; \neg\bigl(f(0) = a \wedge \forall k\; (f(k+1) \prec_{\mathrm{r.e.}} f(k))\bigr)$.

$(\Rightarrow)$ If $a \in \mathcal{O}$, Claim 3a gives $D_a = \{a\} \cup \{b : b <_{\mathcal{O}} a\} \subseteq \mathcal{O}$, so (O1) holds (using $<_{\mathcal{O}} \subseteq \prec_{\mathrm{r.e.}}$ on $\mathcal{O}$), and (O2) holds because ordinals $|f(k)|_{\mathcal{O}}$ cannot descend strictly infinitely often.

$(\Leftarrow)$ Assume (O1) and (O2). Then $(D_a, \prec_{\mathrm{r.e.}})$ is well-founded: if some nonempty $S \subseteq D_a$ had no $\prec_{\mathrm{r.e.}}$-minimal element, pick $b_0 \in S$ and recursively pick $b_{k+1} \in S$ with $b_{k+1} \prec_{\mathrm{r.e.}} b_k$; prepending $a$ (if $b_0 \neq a$, since $b_0 \prec_{\mathrm{r.e.}} a$) contradicts (O2). By well-founded induction along $\prec_{\mathrm{r.e.}}$ on $D_a$, every $b \in D_a$ lies in $\mathcal{O}$:
- $b = 1 \in \mathcal{O}$;
- $b = 2^c$ ($c \ge 1$): by rule (1), $c \prec_{\mathrm{r.e.}} b$, so $c \in D_a$ by transitivity (3); by IH, $c \in \mathcal{O}$, so $b = 2^c \in \mathcal{O}$;
- $b = 3 \cdot 5^d$: by (O1), $\varphi_d(k)\!\downarrow$ and $\varphi_d(k) \prec_{\mathrm{r.e.}} \varphi_d(k+1)$ for all $k$. By rule (2) and transitivity (3), $\varphi_d(k) \in D_a$ for all $k$, so by IH $\varphi_d(k) \in \mathcal{O}$ for all $k$. Applying Claim 3a to each $\varphi_d(k+1) \in \mathcal{O}$ upgrades $\varphi_d(k) \prec_{\mathrm{r.e.}} \varphi_d(k+1)$ to $\varphi_d(k) <_{\mathcal{O}} \varphi_d(k+1)$ for all $k$. Hence $b = 3 \cdot 5^d \in \mathcal{O}$.

In particular, $a \in D_a \subseteq \mathcal{O}$. Since $b \in D_a$ is $\Sigma^0_1$, (O1) is arithmetical ($\Pi^0_2$) and (O2) is $\Pi^1_1$ (noting $\mathbb{N}^{\mathbb{N}}$ quantifiers pull to the front cleanly). Thus $\mathcal{O} \in \Pi^1_1$. $\square$

**Claim 3c.** For $H \subseteq \mathbb{N}$, write $H^{[b]} := \{q \in \mathbb{N} : \mathrm{pair}(b, q) \in H\}$, and define the jump-hierarchy predicate
$$\mathrm{JH}(a, H) :\equiv \forall b \in D_a\; \mathrm{JumpEq}(b, H),$$
where $\mathrm{JumpEq}(b, H)$ states:
- if $b = 1$: $\forall q\; (q \notin H^{[1]})$;
- if $b = 2^c$ ($c \ge 1$): $\forall q\; (q \in H^{[b]} \leftrightarrow q \in (H^{[c]})')$ (i.e., $\exists s\; \Phi_{q, s}^{H^{[c]}}(q)\!\downarrow$);
- if $b = 3 \cdot 5^d$: $\forall k, q\; \bigl(\mathrm{pair}(k, q) \in H^{[b]} \leftrightarrow (\varphi_d(k)\!\downarrow \wedge q \in H^{[\varphi_d(k)]})\bigr)$.

Then $\mathrm{JH}(a, H)$ is arithmetical ($\Pi^0_2(H)$), and for every $a \in \mathcal{O}$:
1. There exists $H \subseteq \mathbb{N}$ satisfying $\mathrm{JH}(a, H)$ (namely $H = \{\mathrm{pair}(b, q) : b \in D_a,\; q \in H_b\}$);
2. Every $H \subseteq \mathbb{N}$ satisfying $\mathrm{JH}(a, H)$ obeys $H^{[b]} = H_b$ for all $b \in D_a$ (in particular $H^{[a]} = H_a$).

*Proof.* Arithmeticality: each clause of $\mathrm{JumpEq}(b, H)$ is a $\Pi^0_2(H)$ sentence (biconditional of $\Delta^0_1(H)$ and $\Sigma^0_1(H)$ inside $\forall$), and $b \in D_a$ is $\Sigma^0_1$, so $\mathrm{JH}(a, H)$ is $\Pi^0_2(H)$. Property (1) is immediate from the definition of $H_b$ and Claim 3a. Property (2) follows by transfinite induction on $|b|_{\mathcal{O}}$ for $b \in D_a$ (using Claim 3a so all predecessors $c$ and $\varphi_d(k)$ lie in $D_a$ with strictly smaller ordinal). $\square$

**Proof of Lemma 3.** Let $\mathrm{Tot}(i, A) :\equiv \forall q \in \mathbb{N}\; \exists v \in \{0, 1\}\; (\Phi_i^A(q)\!\downarrow = v)$, which is $\Pi^0_2(A)$. Consider the formula
$$\Psi(e) :\equiv \exists a \in \mathbb{N}\; \exists i \in \mathbb{N}\; \Bigl[ a \in \mathcal{O} \;\wedge\; \forall H \subseteq \mathbb{N}\; \bigl(\mathrm{JH}(a, H) \to (\mathrm{Tot}(i, H^{[a]}) \wedge \mathrm{Sol}_{\mathcal{M}}(e, \Phi_i^{H^{[a]}}))\bigr) \Bigr].$$

- *Equivalence with (I):* If (I) holds via $X \in \Delta^1_1$, then by Kleene's theorem $X \le_T H_a$ for some $a \in \mathcal{O}$, so some oracle machine $\Phi_i^{H_a}$ computes $\chi_X : \mathbb{N} \to \{0, 1\}$. For every $H \subseteq \mathbb{N}$ with $\mathrm{JH}(a, H)$, Claim 3c(2) gives $H^{[a]} = H_a$, so $\mathrm{Tot}(i, H^{[a]})$ and $\mathrm{Sol}_{\mathcal{M}}(e, \Phi_i^{H^{[a]}})$ hold; thus $\Psi(e)$ holds. Conversely, if $\Psi(e)$ holds via $a, i \in \mathbb{N}$, then $a \in \mathcal{O}$, so Claim 3c(1) provides $H$ with $\mathrm{JH}(a, H)$ and $H^{[a]} = H_a$. Instantiating $\forall H$ gives that $\Phi_i^{H_a}$ is the total characteristic function of a set $X \subseteq \mathbb{N}$ satisfying $\mathrm{Sol}_{\mathcal{M}}(e, X)$; since $X \le_T H_a$ with $a \in \mathcal{O}$, we have $X \in \Delta^1_1$, so (I) holds.
- *$\Pi^1_1$ complexity:* Both $a \in \mathcal{O}$ (Claim 3b) and $\forall H \subseteq \mathbb{N}\; (\mathrm{JH}(a, H) \to \mathrm{Tot}(i, H^{[a]}) \wedge \mathrm{Sol}_{\mathcal{M}}(e, \Phi_i^{H^{[a]}}))$ (matrix arithmetical in $H$ by Claim 3c and §1.2) are $\Pi^1_1$. Writing these as $\forall f \in \mathbb{N}^{\mathbb{N}}\; A_1(a, f)$ and $\forall g \in \mathbb{N}^{\mathbb{N}}\; A_2(e, a, i, g)$ (identifying subsets $H \subseteq \mathbb{N}$ with characteristic functions in $\{0, 1\}^{\mathbb{N}} \subseteq \mathbb{N}^{\mathbb{N}}$ via the $\Pi^0_1(g)$ guard $\forall k\,(g(k) \le 1) \to \cdots$), their conjunction equals $\forall \gamma \in \mathbb{N}^{\mathbb{N}}\; B(e, a, i, \gamma)$ where $\gamma$ interleaves $f(k) = \gamma(2k)$ and $g(k) = \gamma(2k+1)$ and $B$ is arithmetical. Finally, pulling $\exists a, i$ past $\forall \gamma$ via $\gamma^{a,i}(k) := \gamma(\mathrm{pair}(\mathrm{pair}(a, i), k))$ gives
  $$\Psi(e) \iff \forall \gamma \in \mathbb{N}^{\mathbb{N}}\; \exists a \in \mathbb{N}\; \exists i \in \mathbb{N}\; B(e, a, i, \gamma^{a, i}).$$
  *(Verification: if $a_0, i_0$ work for all $f$, then for any $\gamma$ the slice $\gamma^{a_0, i_0}$ satisfies $B$; conversely, if for every $(a, i)$ some $f_{a, i}$ falsifies $B(e, a, i, f_{a, i})$, then defining $\gamma(\mathrm{pair}(\mathrm{pair}(a, i), k)) := f_{a, i}(k)$ falsifies $B(e, a, i, \gamma^{a, i})$ for all $a, i$.)*
  Since $\exists a, i\; B(e, a, i, \gamma^{a, i})$ is arithmetical, $\Psi(e)$ is $\Pi^1_1$. $\square$

Combining Lemmas 1, 2, and 3 (using closure of $\Pi^1_1$ under conjunction via interleaving), **$\mathrm{UNIQ}_{\mathcal{M}} \in \Pi^1_1$** for all $\mathcal{M} \in \{\mathcal{M}_1, \mathcal{M}_2, \mathcal{M}_3\}$.

---

## Part 3: Lower Bound ($\mathrm{UNIQ}_{\mathcal{M}}$ is $\Pi^1_1$-Hard for All Three Models)

While `arXiv:1001.2932v2` (Theorem 5 `\label{solution_uniqueness_delta_1_2_proposition}` and Table 1) states without proof that $\mathrm{UNIQ}_{\mathcal{M}}$ is $\Pi^1_1$-hard, the published 33-page *TOCS* 2012 VoR (`doi:10.1007/s00224-011-9352-5`) **drops** that claim (Proposition 7 p. 226 and Table 1 p. 227 state only `in` $\Delta^1_2$, and §7 p. 227 explicitly asks whether it is $\Sigma^1_1$-hard or $\Pi^1_1$-hard). We therefore give explicit, exact solution-count-preserving reductions from the complement of solution existence ($\overline{\mathrm{EXIST}_{\mathcal{M}}}$), which is $\Pi^1_1$-complete by Theorem 4 (`\label{solution_existence_sigma_1_1_theorem}` in `arXiv:1001.2932v2`; *TOCS* 2012 pp. 225–226). For the singleton-constant variant of $\mathcal{M}_1$ (as in Theorem 2 of both versions), note that *TOCS* 2012 Theorem 4 builds $X \subseteq Y$, $\{1\} \subseteq X$, $X = E(\mathrm{Remove}_1(X))$ over $2^{\mathbb{N}}$ on top of a unique-solution system for $Y = L(M) \in \Sigma^0_1$; replacing every recursive constant by a fresh variable pinned by a Proposition 1 unique-solution subsystem and every $Z \cap R$ by a Lemma 3.3 subsystem (pp. 201–202, whose solution set is $\{(X = S, Y = S \cap R, Y' = S \cap \overline{R}, Z_i = S_i)\}_{S \subseteq \mathbb{N}}$, hence strictly solution-count-preserving) converts this construction via Lemma 3(1) into a system over $2^{\mathbb{N}}$ with $\{+, \dotminus, \cup\}$ and **singleton constants only**. (Over $2^{\mathbb{Z}}$ with $\{+, \cup\}$, Lemma 3(2) yields the corresponding $\Sigma^1_1$-hardness of $\mathrm{EXIST}_{\mathcal{M}_2}$ using singleton constants plus $\{\mathbb{N}, -\mathbb{N}\}$, and hence also with all ultimately periodic constants.)

### 3.1. $\mathcal{M}_1$ ($2^{\mathbb{N}}, \{+, \dotminus, \cup\}$) and $\mathcal{M}_2$ ($2^{\mathbb{Z}}, \{+, \cup\}$)

Let $U = \mathbb{N}$ for $\mathcal{M}_1$ and $U = \mathbb{Z}$ for $\mathcal{M}_2$ (note $U$ and $\{0\}$ are ultimately periodic constants). Given a system $E = \{\varphi_i(X_1, \ldots, X_n) = \psi_i(X_1, \ldots, X_n)\}_{i=1}^m$ over $2^U$ with ultimately periodic constants, introduce one fresh unknown $B \subseteq U$ and construct $E'$ over unknowns $(B, X_1, \ldots, X_n)$ as follows:
1. Add the equation $B \cup \{0\} = \{0\}$.
2. For each $j = 1, \ldots, n$, add the equation $X_j \cup (B + U) = B + U$.
3. For each $i = 1, \ldots, m$, add the equation $\widehat{\varphi}_i = \widehat{\psi}_i$, obtained from $\varphi_i = \psi_i$ by replacing every constant leaf $C$ by the expression $C + B$.

This transformation is clearly computable. We show that $|\mathrm{Sol}(E')| = 1 + |\mathrm{Sol}(E)|$:
- Equation (1) holds if and only if $B \in \{\emptyset, \{0\}\}$.
- **Case $B = \emptyset$:** Then $B + U = \emptyset$, so equation (2) becomes $X_j \cup \emptyset = \emptyset$, forcing $X_j = \emptyset$ for all $1 \le j \le n$. Every constant leaf $C + \emptyset$ evaluates to $\emptyset$. Since $\emptyset \cup \emptyset = \emptyset + \emptyset = \emptyset \dotminus \emptyset = \emptyset$, structural induction gives $\widehat{\varphi}_i = \emptyset = \widehat{\psi}_i$ for all $i$. Thus $(\emptyset, \emptyset, \ldots, \emptyset)$ is the unique solution of $E'$ with $B = \emptyset$.
- **Case $B = \{0\}$:** Then $B + U = U$, so equation (2) becomes $X_j \cup U = U$, which holds for every $X_j \subseteq U$. Every constant leaf $C + \{0\}$ evaluates to $C$, so $\widehat{\varphi}_i = \varphi_i$ and $\widehat{\psi}_i = \psi_i$. Thus the solutions of $E'$ with $B = \{0\}$ are precisely $\{(\{0\}, X_1, \ldots, X_n) : (X_1, \ldots, X_n) \in \mathrm{Sol}(E)\}$.

*Singleton-constant variant:* To use **only singleton constants**, introduce one additional fresh unknown $W \subseteq U$ constrained by $W = \{0\} \cup (W + \{1\})$ over $2^{\mathbb{N}}$ (uniquely forcing $W = \mathbb{N}$ by induction on $k \in \mathbb{N}$), or $W = \{0\} \cup (W + \{1\}) \cup (W + \{-1\})$ over $2^{\mathbb{Z}}$ (uniquely forcing $W = \mathbb{Z}$ by induction on $|k|$), and replace $B + U$ in (2) by $B + W$. Since $W$ is independent of $B$ and uniquely forced to $U$ in both cases ($B = \emptyset$ gives unique solution $(\emptyset, U, \emptyset, \ldots, \emptyset)$; $B = \{0\}$ gives $\{(\{0\}, U, X_1, \ldots, X_n) : (X_1, \ldots, X_n) \in \mathrm{Sol}(E)\}$), we still have $|\mathrm{Sol}(E')| = 1 + |\mathrm{Sol}(E)|$ using only singleton constants (namely $\{0\}, \{1\}$, plus $\{-1\}$ over $2^{\mathbb{Z}}$, and the constants of $E$).

Therefore, $E'$ has a unique solution if and only if $\mathrm{Sol}(E) = \emptyset$, i.e., $E \in \overline{\mathrm{EXIST}_{\mathcal{M}}}$. Hence $\mathrm{UNIQ}_{\mathcal{M}_1}$ is $\Pi^1_1$-hard under both ultimately periodic constants and singleton constants only, and $\mathrm{UNIQ}_{\mathcal{M}_2}$ is $\Pi^1_1$-hard under both ultimately periodic constants and singleton constants plus $\{\mathbb{N}, -\mathbb{N}\}$.

### 3.2. $\mathcal{M}_3$ ($2^{\mathbb{Z}}, \{+\}$)

We reduce $\mathrm{UNIQ}_{\mathcal{M}_2}$ to $\mathrm{UNIQ}_{\mathcal{M}_3}$ preserving the exact cardinality of the solution set, using Jeż–Okhotin's encoding $\sigma : 2^{\mathbb{Z}} \to 2^{\mathbb{Z}}$ (`arXiv:1001.2932v2`, Section 5, Lemmas 10–11, verified completely below):
$$\tau_i(S) := \{16n + i : n \in S\}, \qquad \sigma(\widehat{S}) := \{0\} \cup \tau_6(\mathbb{Z}) \cup \tau_8(\mathbb{Z}) \cup \tau_9(\mathbb{Z}) \cup \tau_{12}(\mathbb{Z}) \cup \tau_{13}(\widehat{S}).$$
Note that $\sigma$ is injective ($\widehat{S} = \{n \in \mathbb{Z} : 16n + 13 \in \sigma(\widehat{S})\}$). Moreover, if $C \subseteq \mathbb{Z}$ is ultimately periodic with parameters $(d, p)$ ($d \ge 0, p \ge 1$), then $\sigma(C)$ is ultimately periodic with parameters $(d', p') := (16(d + p + 1),\; 16p)$: for any $z \in \mathbb{Z}$ with $|z| \ge d'$, both $z \neq 0$ and $|z + 16p| \ge 16(d + 1) > 0$ (so $z + 16p \neq 0$), $z$ and $z + 16p$ agree modulo $16$, and if $z = 16n + 13$ then $|16n| \ge 16(d + p + 1) - 13 > 16d$, so $|n| \ge d$ and hence $n \in C \iff n + p \in C$, giving $z \in \sigma(C) \iff z + 16p \in \sigma(C)$.

Given an $\mathcal{M}_2$-system $E$ over unknowns $X_1, \ldots, X_n$:
1. **Decompose:** Introduce one fresh variable $T_s$ for each subexpression $s$ of $E$ (reusing $X_j$ for variable leaves), obtaining equations of the forms $T = C$ (constant), $T = U + V$, $T = U \cup V$, and top-level equalities $T_{\varphi_i} = T_{\psi_i}$ (allowing repeated variables). Every solution of $E$ extends uniquely to the auxiliary variables, so the solution count is unchanged. Let $Y_1, \ldots, Y_N$ be all variables of the decomposed system.
2. **Encode:** Replace each $Y_r$ by a variable $\widetilde{Y}_r$ and emit the following $\mathcal{M}_3$-equations (with ultimately periodic constants):
   - For each $r = 1, \ldots, N$, emit (Lemma 10):
     $$\widetilde{Y}_r + \{0, 4, 11\} = \bigcup_{i \in \{0, 1, 3, 4, 6, 7, 8, 9, 10, 12, 13\}} \tau_i(\mathbb{Z}) \cup \{11\}.$$
     *(RHS is ultimately periodic with $(d, p) = (12, 16)$.)*
     This holds iff $\widetilde{Y}_r = \sigma(Y_r)$ for a unique $Y_r \subseteq \mathbb{Z}$. *(Proof: $(\Leftarrow)$ $\{6, 8, 9, 12\} + \{0, 4, 11\} \equiv \{0, 1, 3, 4, 6, 7, 8, 9, 10, 12, 13\} \pmod{16}$, $\{0\} + \{0, 4, 11\} = \{0, 4, 11\}$, and $\{13\} + \{0, 4, 11\} \equiv \{1, 8, 13\} \pmod{16}$. $(\Rightarrow)$ Let $R$ be the RHS. Any residue $t \notin \{0, 6, 8, 9, 12, 13\} \pmod{16}$ has some $s \in \{0, 4, 11\}$ with $(t + s) \bmod 16 \notin \{0, 1, 3, 4, 6, 7, 8, 9, 10, 12, 13\}$ (even $t = 7$ has $7 + 11 \equiv 2 \pmod{16}$), so cannot occur in $\widetilde{Y}_r$. For $t = 0$, $16k \in \widetilde{Y}_r \implies 16k + 11 \in R \implies k = 0$. Finally, for all $k \in \mathbb{Z}$: $16k + 6 \in R$ is only hit by $(16k+6) + 0$, $16k + 3 \in R$ only by $(16(k-1)+8) + 11$, $16k + 9 \in R$ only by $(16k+9) + 0$, $16k + 7 \in R$ only by $(16(k-1)+12) + 11$, and $11 \in R$ only by $0 + 11$, forcing $\tau_6(\mathbb{Z}) \cup \tau_8(\mathbb{Z}) \cup \tau_9(\mathbb{Z}) \cup \tau_{12}(\mathbb{Z}) \cup \{0\} \subseteq \widetilde{Y}_r$.)*
   - For each $Y_a = C$, emit $\widetilde{Y}_a = \sigma(C)$.
   - For each $Y_a = Y_b + Y_c$, emit (Lemma 11):
     $$\widetilde{Y}_b + \widetilde{Y}_c + \{0, 1\} = \widetilde{Y}_a + \sigma(\{0\}) + \{0, 1\}.$$
     *(Every track $t \not\equiv 11 \pmod{16}$ is completely covered on both sides by $(\{6,8,9,12\}+\{6,8,9,12\}+\{0,1\}) \cup (\{0\}+\{6,8,9,12\}+\{0,1\})$; track $11$ is hit solely by $(16y+13)+(16z+13)+1 = 16(y+z+1)+11$, so $16k+11$ lies in the LHS iff $k-1 \in Y_b + Y_c$ and in the RHS iff $k-1 \in Y_a + \{0\} = Y_a$.)*
   - For each $Y_a = Y_b \cup Y_c$, emit (Lemma 11):
     $$\widetilde{Y}_b + \widetilde{Y}_c + \{0, 2\} = \widetilde{Y}_a + \widetilde{Y}_a + \{0, 2\}.$$
     *(Every track $t \not\equiv 13 \pmod{16}$ is completely covered on both sides by $(\{6,8,9,12\}+\{6,8,9,12\}+\{0,2\}) \cup (\{0\}+\{6,8,9,12\}+\{0,2\})$; track $13$ is hit solely by $0 + (16y+13) + 0$ and $(16z+13) + 0 + 0$, so $16k+13$ lies in the LHS iff $k \in Y_b \cup Y_c$ and in the RHS iff $k \in Y_a \cup Y_a = Y_a$.)*
   - For each $Y_a = Y_b$, emit $\widetilde{Y}_a = \widetilde{Y}_b$.

*(Note that even when $Y_a, Y_b$, or $Y_c$ is $\emptyset$, $\sigma(\emptyset)$ still contains $\{0\} \cup \tau_6(\mathbb{Z}) \cup \tau_8(\mathbb{Z}) \cup \tau_9(\mathbb{Z}) \cup \tau_{12}(\mathbb{Z})$, so all 15 fixed tracks remain completely covered.)*

By injectivity of $\sigma$, $(Y_1, \ldots, Y_N) \mapsto (\sigma(Y_1), \ldots, \sigma(Y_N))$ is an exact bijection between solutions of the decomposed $\mathcal{M}_2$-system and solutions of the constructed $\mathcal{M}_3$-system $\widetilde{E}$. Therefore $\widetilde{E} \in \mathrm{UNIQ}_{\mathcal{M}_3} \iff E \in \mathrm{UNIQ}_{\mathcal{M}_2}$, proving $\mathrm{UNIQ}_{\mathcal{M}_3}$ is $\Pi^1_1$-hard.

Combining Parts 2 and 3, **$\mathrm{UNIQ}_{\mathcal{M}_1}$, $\mathrm{UNIQ}_{\mathcal{M}_2}$, and $\mathrm{UNIQ}_{\mathcal{M}_3}$ are all $\Pi^1_1$-complete**. $\blacksquare$

---

## Remark 1: Arbitrary Boolean and Arithmetical Operations

The $\Pi^1_1$ upper bound extends to any family of equations over $2^{\mathbb{Z}}$ or $2^{\mathbb{N}}$ with computable (in particular, ultimately periodic) constants and any subset of $\{+, -, \dotminus, \cup, \cap, \overline{\phantom{X}}\}$, even with unbounded nesting of complementation $\overline{\phantom{X}}$ and intersection $\cap$. Indeed, introduce a truth-table variable $T_s$ for every subexpression $s$ of $E$ and let $\mathrm{EvalTable}(e, X, T)$ express the local inductive equation at every node $s$ and every $z$ (a $\Pi^0_2(X, T)$ predicate uniformly in $e$). For each $X$, there is a unique $T$ satisfying $\mathrm{EvalTable}(e, X, T)$. Setting $P(e, X, T) :\equiv \mathrm{EvalTable}(e, X, T) \wedge \mathrm{EqsHold}(e, T)$ (uniformly $\Pi^0_2(X, T)$), a unique solution $X_0$ yields a unique pair $(X_0, T_0)$ satisfying $P$, so $(X_0, T_0) \in \Delta^1_1$, and
$$\mathrm{UNIQ}(e) \iff \bigl(\exists (X, T) \in \Delta^1_1\; P(e, X, T)\bigr) \;\wedge\; \bigl(\forall X, T, Y, S\; (P(e, X, T) \wedge P(e, Y, S) \to X = Y)\bigr),$$
which is $\Pi^1_1$ by the exact same argument as Lemmas 2–3.

## References

1. A. Jeż and A. Okhotin, *"On equations over sets of integers"*, `arXiv:1001.2932v2` (2010); *STACS 2010*, pp. 477–488; journal version: *Theory of Computing Systems* 51(2):196–228 (2012), `doi:10.1007/s00224-011-9352-5`.
2. H. Rogers, Jr., *Theory of Recursive Functions and Effective Computability*, McGraw-Hill (1967), §§11.7, 16.7.
3. G. E. Sacks, *Higher Recursion Theory*, Springer (1990), Ch. I §§1–3, Ch. II §2.
4. C. Spector, *"Hyperarithmetical quantifiers"*, *Fundamenta Mathematicae* 48 (1960), 313–320; R. O. Gandy, *"Proof of Mostowski's conjecture"*, *Bull. Acad. Polon. Sci.* 8 (1960), 571–575.
