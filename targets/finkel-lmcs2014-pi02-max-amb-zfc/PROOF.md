# A $\mathbf{\Pi}^0_2$ Recursive $\omega$-Language of Maximum Ambiguity in Every Model of `ZFC`

> **Disclaimer:** This proof is not externally peer-reviewed and not formalized in Lean 4. The accompanying script `verify.py` checks only finite combinatorial analogues and encoding sanity properties; the infinitary descriptive-set-theoretic proof below is **not** machine-checked.

This document answers **YES** to the open question posed by Olivier Finkel in *Ambiguity of $\omega$-Languages of Turing Machines*, *Logical Methods in Computer Science* **10**(3:12), 2014, pp. 1–18 (`doi:10.2168/lmcs-10(3:12)2014`), §5 (*Concluding remarks*), p. 16.

---

## 1. Definitions and Statement

Fix the binary alphabet $\Sigma = \{0, 1\}$ (identifiable with Finkel's $\Gamma = \{a, b\}$ by renaming $0 \leftrightarrow a$, $1 \leftrightarrow b$). Following Finkel (p. 6, Theorem 2.6; p. 13, Definition 4.8):
- An $\omega$-language $L \subseteq \Sigma^\omega$ is **recursive** iff it belongs to the lightface (effective) analytic class $\Sigma^1_1$, equivalently iff it is accepted by a nondeterministic Büchi Turing machine (under Type 1, Type 2, or Type 3 acceptance; Theorem 2.6, p. 6).
- $L \in \mathrm{Max\text{-}Amb}$ (**maximum degree of ambiguity**) iff for **every** Büchi Turing machine $(M, F)$ accepting $L$, the set of $\omega$-words $w \in \Sigma^\omega$ having $2^{\aleph_0}$ accepting runs by $(M, F)$ has cardinality $2^{\aleph_0}$.
- As in Theorem 4.11(2) (p. 15), Theorem 4.12 (p. 16), and §5 (p. 16), **$\mathbf{\Pi}^0_2$** denotes the **boldface** Borel class of $G_\delta$ subsets of Cantor space $\Sigma^\omega$. *(Remark: no **lightface** $\Pi^0_2$ set can belong to $\mathrm{Max\text{-}Amb}$ in any model of $\mathrm{ZFC}$, because lightface $\Pi^0_2 \subseteq \Delta^1_1$ consists exclusively of unambiguous recursive $\omega$-languages by Theorem 3.6, p. 9.)*

**Question (§5, p. 16).** *Does there exist, in every model of $\mathrm{ZFC}$, a recursive $\omega$-language $L$ belonging to the Borel class $\mathbf{\Pi}^0_2$ such that $L \in \mathrm{Max\text{-}Amb}$?*

**Theorem 1 (Answer: YES, via a single standard-finite Büchi Turing machine $T_{z_0}$).**
*Let $\mathrm{HYP} := \{w \in \{0, 1\}^\omega : \{w\} \in \Delta^1_1\} = \{w \in \{0, 1\}^\omega : w \in \Delta^1_1\}$ be the set of hyperarithmetical infinite binary words, and set*
$$L := \{0, 1\}^\omega \setminus \mathrm{HYP}.$$
*There is a single standard-finite nondeterministic Büchi Turing machine $T_{z_0}$ (index $z_0 \in \omega$) such that in **every** model $V$ of $\mathrm{ZFC}$ (including non-$\omega$-models, with all notions interpreted internally in $V$), $L(T_{z_0}) = (\{0, 1\}^\omega \setminus \mathrm{HYP})^V$ satisfies:*
1. *$L$ is a recursive ($\Sigma^1_1$) $\omega$-language;*
2. *$L \in \mathbf{\Pi}^0_2 \setminus \mathbf{\Sigma}^0_2$ (a strict co-countable $G_\delta$ set in $\{0, 1\}^\omega$);*
3. *$L \in \mathrm{Max\text{-}Amb}$ (without assuming $V = L$, $\mathrm{CH}$, $\omega_1^L < \omega_1$, or any large cardinal).*

---

## 2. Proof (in `ZFC`)

Fix a standard primitive recursive Cantor pairing bijection $\langle \cdot, \cdot \rangle : \mathbb{N}^2 \xrightarrow{\sim} \mathbb{N}$, writing $(h)_u(k) := h(\langle u, k \rangle)$ for $h \in \{0, 1\}^\omega$ and $u, k \in \mathbb{N}$. Recall that lightface $\Pi^1_1$ (respectively, $\Sigma^1_1$) is closed under finite conjunctions, finite disjunctions, $\forall n \in \mathbb{N}$, and $\exists n \in \mathbb{N}$ (using $\mathrm{AC}_\omega$ in $\mathrm{ZFC}$ to pack countably many sequences via $\langle \cdot, \cdot \rangle$: $\exists e\, \forall \alpha\, R(e, \alpha) \iff \forall \beta\, \exists e\, R(e, (\beta)_e)$).

For $w \in \{0, 1\}^\omega$, $\{w\} \in \Delta^1_1$ iff $w \in \Delta^1_1$ (i.e., $\{k \in \mathbb{N} : w(k) = 1\} \in \Delta^1_1$): if $\{w\} \in \Delta^1_1$ then $w(k) = 1 \iff \exists x\, (x \in \{w\} \wedge x(k) = 1) \iff \forall x\, (x \in \{w\} \to x(k) = 1)$; conversely, if $w \in \Delta^1_1$ then $x \in \{w\} \iff \forall k\, (x(k) = w(k))$, which is $\Delta^1_1$.

### Lemma 1 ($\mathrm{HYP}$ is lightface $\Pi^1_1$, and $L \in \Sigma^1_1$)
Let $\mathrm{LO}(a)$ be the arithmetical ($\Pi^0_2$) predicate asserting that Turing machine $a$ computes a total $\{0, 1\}$-valued function $\varphi_a$ defining a strict linear order $u <_a v \iff \varphi_a(\langle u, v \rangle) = 1$ on $\mathbb{N}$ (totality, irreflexivity, transitivity, and trichotomy). Define
$$\mathrm{WO}_{\mathrm{rec}} := \big\{a \in \mathbb{N} : \mathrm{LO}(a) \wedge \forall f \in \mathbb{N}^\mathbb{N}\, \exists n \in \mathbb{N}\, \neg(f(n+1) <_a f(n))\big\},$$
the set of indices of computable well-orderings of $\mathbb{N}$. Writing $\neg(f(n+1) <_a f(n)) \equiv \exists s\, \varphi_{a,s}(\langle f(n+1), f(n) \rangle)\!\downarrow = 0$ exhibits $\mathrm{WO}_{\mathrm{rec}}$ as strictly lightface $\Pi^1_1$.

For $a \in \mathbb{N}$ with $\mathrm{LO}(a)$ and $h \in \{0, 1\}^\omega$, define the jump-hierarchy predicate $\mathrm{JHier}(a, h)$ asserting that for every $u \in \mathbb{N}$,
$$(h)_u = (h_{<_a u})',$$
where $h_{<_a u}(m) = 1$ iff $m = \langle v, j \rangle$ with $v <_a u$ and $h(\langle v, j \rangle) = 1$. Explicitly, $\mathrm{JHier}(a, h)$ states $\forall u, k \in \mathbb{N}\, [h(\langle u, k \rangle) = 1 \iff \exists s\, T_1^{h_{<_a u}}(k, k, s)]$, where the finite oracle queries $m = \langle v, j \rangle$ issued during the $s$-step simulation $T_1$ are encoded by a finite binary transcript $\sigma \in 2^{<\omega}$ verified via finite-time evaluations $\varphi_{a, s'}(\langle v, u \rangle)\!\downarrow \in \{0, 1\}$ and $h(\langle v, j \rangle) \in \{0, 1\}$. Thus $\mathrm{JHier}(a, h)$ is arithmetical uniformly in $(a, h)$ (assuming $\mathrm{LO}(a)$).

For every $a \in \mathrm{WO}_{\mathrm{rec}}$, transfinite recursion and induction along $(\mathbb{N}, <_a)$ produce a **unique** $h_a \in \{0, 1\}^\omega$ satisfying $\mathrm{JHier}(a, h_a)$. By the Kleene–Spector characterization of hyperarithmetical sets (Kleene 1955, Spector 1955):
- Every $w \in \Delta^1_1$ satisfies $w \le_T H_c$ for some Kleene ordinal notation $c \in \mathcal{O}$ ($\|c\|_{\mathcal{O}} < \omega_1^{\mathrm{CK}}$). Because the predecessor relation on $\{d : d \le_{\mathcal{O}} c\}$ is c.e. and well-ordered (or embeds computably into a computable linear well-ordering $a \in \mathrm{WO}_{\mathrm{rec}}$ of order type $\max(\omega, \|c\|_{\mathcal{O}} + 1)$ — padding finite $\|c\|_{\mathcal{O}}$ with a top copy of $\omega$ and embedding fundamental sequences at limit notations), one has $H_c \le_T h_a$, hence $w \le_T h_a$.
- Conversely, for every $a \in \mathrm{WO}_{\mathrm{rec}}$, the jump hierarchy $h_a$ belongs to $\Delta^1_1$ (by transfinite induction on $\|a\| < \omega_1^{\mathrm{CK}}$), so $w \le_T h_a \implies w \in \Delta^1_1$.

Therefore, for every $w \in \{0, 1\}^\omega$,
$$w \in \mathrm{HYP} \;\iff\; \exists a \in \mathbb{N}\; Q(w, a), \qquad Q(w, a) :\iff a \in \mathrm{WO}_{\mathrm{rec}} \wedge \forall h \in \{0, 1\}^\omega\, (\mathrm{JHier}(a, h) \to w \le_T h).$$
Since $a \in \mathrm{WO}_{\mathrm{rec}}$ guarantees uniqueness of $h_a$, $\forall h\, (\mathrm{JHier}(a, h) \to w \le_T h) \iff w \le_T h_a$. As $w \le_T h$ is $\Sigma^0_3$ (hence arithmetical), $Q(w, a)$ is lightface $\Pi^1_1$. Closure of $\Pi^1_1$ under $\exists a \in \mathbb{N}$ shows that $\mathrm{HYP}$ is **lightface $\Pi^1_1$** (matching the $\Pi^1_1$ formula $\Theta_1(w)$ cited by Finkel, p. 14, from Harrington–Kechris–Louveau 1990). Hence its complement $L = \{0, 1\}^\omega \setminus \mathrm{HYP}$ is **lightface $\Sigma^1_1$**.

By Theorem 2.6 (p. 6; Staiger 1999), the fixed parameter-free $\Sigma^1_1$ formula $\neg \exists a\, Q(w, a)$ translates uniformly into a single standard-finite nondeterministic Büchi Turing machine $T_{z_0}$ ($z_0 \in \omega$) such that $L(T_{z_0}) = L$ holds in $\mathrm{ZFC}$, and hence in every model $V$ of $\mathrm{ZFC}$ (including non-$\omega$-models, since $z_0$ is a standard finite integer present in $\omega^V$). $\square$

### Lemma 2 ($L \notin \Delta^1_1$, i.e., $\mathrm{HYP} \notin \Sigma^1_1$)
Suppose for contradiction that $\mathrm{HYP}$ is lightface $\Sigma^1_1$. Write $\|a\| < \omega_1^{\mathrm{CK}}$ for the order type of $(\mathbb{N}, <_a)$ when $a \in \mathrm{WO}_{\mathrm{rec}}$. Whenever $a \in \mathrm{WO}_{\mathrm{rec}}$, for any $a' \in \mathbb{N}$:
- $[a' \in \mathrm{WO}_{\mathrm{rec}} \wedge \|a'\| \le \|a\|] \iff \mathrm{LO}(a') \wedge \exists f \in \mathbb{N}^\mathbb{N}\, \forall u, v\, (u <_{a'} v \to f(u) <_a f(v))$, which is **lightface $\Sigma^1_1$** (an order-preserving map into a well-ordering enforces well-foundedness and $\le$ order type; conversely any two well-orderings with $\|a'\| \le \|a\|$ admit an order-preserving embedding).
- $[a' \in \mathrm{WO}_{\mathrm{rec}} \wedge \|a'\| < \|a\|] \iff \mathrm{LO}(a') \wedge \exists b \in \mathbb{N}\, \exists f \in \mathbb{N}^\mathbb{N}\, \forall u, v\, (f(u) <_a b \wedge (u <_{a'} v \to f(u) <_a f(v)))$, also **lightface $\Sigma^1_1$**.

*(In both formulas, expand $u <_{a'} v$ and $<_a$ arithmetically using $\mathrm{LO}(a')$ and $\mathrm{LO}(a)$, preserving lightface $\Sigma^1_1$.)*

Define the two lightface $\Sigma^1_1$ relations:
$$(w, a') \le^\Sigma (w, a) :\iff \mathrm{LO}(a') \wedge \big[\exists f\, (\text{emb } {<_{a'}} \hookrightarrow {<_a})\big] \wedge \exists h\, (\mathrm{JHier}(a', h) \wedge w \le_T h),$$
$$(w, a') <^\Sigma (w, a) :\iff \mathrm{LO}(a') \wedge \big[\exists b, f\, (\text{emb } {<_{a'}} \hookrightarrow {<_a \upharpoonright b})\big] \wedge \exists h\, (\mathrm{JHier}(a', h) \wedge w \le_T h).$$
For every $a \in \mathrm{WO}_{\mathrm{rec}}$, uniqueness of $h_{a'}$ gives $(w, a') \le^\Sigma (w, a) \iff Q(w, a') \wedge \|a'\| \le \|a\|$, and $(w, a') <^\Sigma (w, a) \iff Q(w, a') \wedge \|a'\| < \|a\|$. Define the $\Pi^1_1$-uniformization (selecting the unique index minimizing $(\|a\|, a)$ lexicographically):
$$Q^*(w, a) :\iff Q(w, a) \;\wedge\; \forall a' \in \mathbb{N}\, \neg\big((w, a') <^\Sigma (w, a)\big) \;\wedge\; \forall a' < a\, \neg\big((w, a') \le^\Sigma (w, a)\big).$$
Then $Q^*$ is lightface $\Pi^1_1$, implies $Q$, and for every $w \in \mathrm{HYP}$ there is a **unique** $a \in \mathbb{N}$ such that $Q^*(w, a)$ holds.

Set
$$B := \big\{a \in \mathbb{N} : \exists w \in \{0, 1\}^\omega\; \big(w \in \mathrm{HYP} \;\wedge\; \forall a' \in \mathbb{N}\, (\neg Q^*(w, a') \vee a' = a)\big)\big\}.$$
Under the assumption $\mathrm{HYP} \in \Sigma^1_1$, $\neg Q^*$ is $\Sigma^1_1$ and $\Sigma^1_1$ is closed under $\forall a' \in \mathbb{N}$, so $B$ is **lightface $\Sigma^1_1$**.
- **$B \subseteq \mathrm{WO}_{\mathrm{rec}}$:** If $a \in B$ with witness $w \in \mathrm{HYP}$, the unique $a_0$ satisfying $Q^*(w, a_0)$ must equal $a$, so $Q(w, a)$ holds; thus $a \in \mathrm{WO}_{\mathrm{rec}}$ and $w \le_T h_a$.
- **$\forall w \in \mathrm{HYP}\; \exists a \in B\; (w \le_T h_a)$:** For any $w \in \mathrm{HYP}$, its unique $a_0$ with $Q^*(w, a_0)$ lies in $B$ and satisfies $w \le_T h_{a_0}$.

By $\Sigma^1_1$-boundedness on $\mathrm{WO}_{\mathrm{rec}}$, there exists $b \in \mathrm{WO}_{\mathrm{rec}}$ such that $\|a\| \le \|b\|$ for all $a \in B$: otherwise,
$$c \in \mathrm{WO}_{\mathrm{rec}} \;\iff\; \mathrm{LO}(c) \wedge \exists a \in B\; \exists f \in \mathbb{N}^\mathbb{N}\, \forall u, v\, (u <_c v \to f(u) <_a f(v))$$
would show $\mathrm{WO}_{\mathrm{rec}} \in \Sigma^1_1$, contradicting that $\mathrm{WO}_{\mathrm{rec}}$ is $\Pi^1_1$-complete (hence not $\Sigma^1_1$).

Fix such $b \in \mathrm{WO}_{\mathrm{rec}}$, and form $b^+ \in \mathrm{WO}_{\mathrm{rec}}$ of order type $\|b\| + 1$ by defining $u + 1 <_{b^+} v + 1 \iff u <_b v$ and placing $0$ as the unique top element ($u + 1 <_{b^+} 0$ for all $u \in \mathbb{N}$). Then $h_{b^+} \in \mathrm{HYP}$ and $(h_{b^+})_0 \equiv_T (h_b)'$, so $(h_b)' \le_T h_{b^+}$. Choose $a^* \in B$ with $h_{b^+} \le_T h_{a^*}$; then $\|a^*\| \le \|b\|$. Let $b_0$ be either all of $b$ (if $\|a^*\| = \|b\|$) or the proper computable initial segment $\{v \in \mathbb{N} : v <_b v_0\}$ of order type $\|a^*\|$ (if $\|a^*\| < \|b\|$). By Spector's Uniqueness Theorem (1955), $h_{a^*} \equiv_T h_{b_0}$, and reading the columns of $h_b$ indexed by $b_0$ yields $h_{b_0} \le_T h_b$. Hence $(h_b)' \le_T h_{b^+} \le_T h_{a^*} \le_T h_b$, contradicting the unsolvability of the halting problem relativized to $h_b$. Therefore $\mathrm{HYP} \notin \Sigma^1_1$, so $L = \{0, 1\}^\omega \setminus \mathrm{HYP} \notin \Delta^1_1$. $\square$

### Lemma 3 (Effective Perfect-Set Property for $\Delta^1_1$-Free $\Sigma^1_1$ Sets)
*Every nonempty lightface $\Sigma^1_1$ subset $D \subseteq \{0, 1\}^\omega \setminus \mathrm{HYP}$ has cardinality $2^{\aleph_0}$ (in $\mathrm{ZFC}$, without $\mathrm{CH}$).*

*Proof.* Write $s \prec x$ to mean that the finite sequence $s$ is a prefix of $x$ (i.e., $x \upharpoonright |s| = s$). Since $D$ is lightface $\Sigma^1_1$, there is a primitive recursive relation $R_0$ such that $x \in D \iff \exists y \in \mathbb{N}^\mathbb{N}\, \forall k\, R_0(x \upharpoonright k, y \upharpoonright k)$. Let $T := \{(s, t) \in \{0, 1\}^{<\omega} \times \mathbb{N}^{<\omega} : |s| = |t| \wedge \forall k \le |s|\, R_0(s \upharpoonright k, t \upharpoonright k)\}$ be the associated recursive downward-closed tree, so $D = \mathrm{PROJ}_{\{0, 1\}^\omega}([T])$.

For any $(s, t) \in \{0, 1\}^{<\omega} \times \mathbb{N}^{<\omega}$, set
$$D_{s, t} := \{x \in \{0, 1\}^\omega : \exists y \in \mathbb{N}^\mathbb{N}\, (s \prec x \wedge t \prec y \wedge (x, y) \in [T])\} \subseteq D.$$
Because $s, t$ are finite sequences (coded by natural numbers), $D_{s, t}$ is **lightface $\Sigma^1_1$**. If $D_{s, t} = \{x_0\}$ were a singleton, then $x_0(k) = 1 \iff \exists x\, (x \in D_{s, t} \wedge x(k) = 1) \iff \forall x\, (x \in D_{s, t} \to x(k) = 1)$, placing $x_0 \in \Delta^1_1 = \mathrm{HYP}$ and contradicting $D \cap \mathrm{HYP} = \emptyset$. Thus $D_{s, t} \neq \emptyset \implies |D_{s, t}| \ge 2$.

By recursion on $|\sigma|$ for $\sigma \in \{0, 1\}^{<\omega}$ (using $\mathrm{AC}$ / $\mathrm{DC}$ in $\mathrm{ZFC}$), choose pairs $(s_\sigma, t_\sigma) \in \{0, 1\}^{<\omega} \times \mathbb{N}^{<\omega}$ with $D_{s_\sigma, t_\sigma} \neq \emptyset$:
- Put $(s_\emptyset, t_\emptyset) := (\emptyset, \emptyset)$, so $D_{\emptyset, \emptyset} = D \neq \emptyset$.
- Given $(s_\sigma, t_\sigma)$ with $D_{s_\sigma, t_\sigma} \neq \emptyset$, choose distinct $x_0 \neq x_1 \in D_{s_\sigma, t_\sigma}$ with witnesses $y_0, y_1 \in \mathbb{N}^\mathbb{N}$ satisfying $s_\sigma \prec x_i$, $t_\sigma \prec y_i$, and $(x_i, y_i) \in [T]$. Let $j \ge |s_\sigma|$ be the least index where $x_0(j) \neq x_1(j)$, set $m := j + 1 > |s_\sigma|$, and define $s_{\sigma i} := x_i \upharpoonright m$ and $t_{\sigma i} := y_i \upharpoonright (|t_\sigma| + 1)$ for $i \in \{0, 1\}$. Then $s_{\sigma 0}, s_{\sigma 1}$ are incompatible strict extensions of $s_\sigma$, $t_{\sigma 0}, t_{\sigma 1}$ strictly extend $t_\sigma$, and $x_i \in D_{s_{\sigma i}, t_{\sigma i}} \neq \emptyset$.

For every $\alpha \in \{0, 1\}^\omega$, define $x_\alpha := \bigcup_{n \in \mathbb{N}} s_{\alpha \upharpoonright n} \in \{0, 1\}^\omega$ and $y_\alpha := \bigcup_{n \in \mathbb{N}} t_{\alpha \upharpoonright n} \in \mathbb{N}^\mathbb{N}$ (both total because $|s_{\alpha \upharpoonright n}|, |t_{\alpha \upharpoonright n}| \ge n$). For each $k \in \mathbb{N}$, picking $(x, y) \in [T]$ witnessing $D_{s_{\alpha \upharpoonright k}, t_{\alpha \upharpoonright k}} \neq \emptyset$ gives $(x_\alpha \upharpoonright k, y_\alpha \upharpoonright k) = (x \upharpoonright k, y \upharpoonright k) \in T$. Since $T$ is downward-closed, $(x_\alpha, y_\alpha) \in [T]$, so $x_\alpha \in D$. If $\alpha \neq \beta$, letting $n$ be least with $\alpha(n) \neq \beta(n)$ and $\sigma := \alpha \upharpoonright n$, incompatibility $s_{\sigma 0} \perp s_{\sigma 1}$ forces $x_\alpha \neq x_\beta$. Hence $\alpha \mapsto x_\alpha$ injects $\{0, 1\}^\omega$ into $D$, and Cantor–Schröder–Bernstein yields $|D| = 2^{\aleph_0}$. $\square$

### Proof of Theorem 1
Work inside an arbitrary model $V$ of $\mathrm{ZFC}$, and let $L := \{0, 1\}^\omega \setminus \mathrm{HYP} = L(T_{z_0})$.
1. **$L$ is recursive ($\Sigma^1_1$):** By Lemma 1.
2. **$L \in \mathbf{\Pi}^0_2 \setminus \mathbf{\Sigma}^0_2$:** Because $\mathrm{HYP}$ is the image of a subset of $\mathbb{N} \times \mathbb{N}$ (pairs $(a, m)$ with $a \in \mathrm{WO}_{\mathrm{rec}}$ and $\Phi_m^{h_a}$ total $\{0, 1\}$-valued), $\mathrm{HYP}$ is countable. Every singleton $\{x\}$ is closed ($\mathbf{\Pi}^0_1$) in the compact metric space $\{0, 1\}^\omega$, so $\mathrm{HYP} = \bigcup_{n \in \mathbb{N}} \{x_n\}$ is $\mathbf{\Sigma}^0_2$ ($F_\sigma$) and its complement $L = \bigcap_{n \in \mathbb{N}} (\{0, 1\}^\omega \setminus \{x_n\})$ is $G_\delta$, i.e., **boldface $\mathbf{\Pi}^0_2$**. Moreover, $\mathrm{HYP}$ is dense in $\{0, 1\}^\omega$ because every finite binary prefix $s \in \{0, 1\}^{<\omega}$ extends to the computable (hence hyperarithmetical) sequence $s 0^\omega \in \mathrm{HYP}$. Therefore every closed subset $F_n \subseteq L$ has empty interior, so $L \notin \mathbf{\Sigma}^0_2$ by the Baire Category Theorem.
3. **$L \in \mathrm{Max\text{-}Amb}$:** Let $(M, F)$ be **any** Büchi Turing machine in $V$ accepting $L$ (under Type 2 acceptance, and identically under Type 1 or Type 3 acceptance; Theorem 2.6, p. 6). Because $(M, F)$ is a finite machine (coded in $\omega^V$, with zero real parameters), the accepting-run relation
   $$R := \{(w, r) \in \{0, 1\}^\omega \times \{0, 1\}^\omega : r \text{ codes an accepting run of } (M, F) \text{ on } w\}$$
   (using Finkel's Proposition 3.3 encoding into the compact Polish space $\{0, 1\}^\omega$, p. 8) is lightface $\Pi^0_2$ (a fortiori $\Delta^0_3$ and $\Delta^1_1$), and $L = \mathrm{PROJ}_{\{0, 1\}^\omega}(R)$. Define
   $$D := \{w \in \{0, 1\}^\omega : R_w \text{ is uncountable}\}, \qquad R_w := \{r \in \{0, 1\}^\omega : (w, r) \in R\}.$$
   - Every $w \notin L$ satisfies $R_w = \emptyset$, so $D \subseteq L = \{0, 1\}^\omega \setminus \mathrm{HYP}$.
   - For every $w \in D$, $R_w$ is an uncountable $\Sigma^1_1(w)$ (hence analytic) subset of the Polish space $\{0, 1\}^\omega$, so $|R_w| = 2^{\aleph_0}$ by Suslin's Theorem (p. 10; pure $\mathrm{ZFC}$, no $\mathrm{CH}$).
   - As proved in Theorem 4.4 (p. 11, pure $\mathrm{ZFC}$), $D$ is a **lightface $\Sigma^1_1$** set.
   - By Lemma 2, $L \notin \Delta^1_1$; hence $D \neq \emptyset$ (by Theorem 4.3 / effective Lusin–Novikov, p. 11, `[Mos09, 4F.16 p. 195]`, if every section $R_w$ were countable then $L = \mathrm{PROJ}_{\{0, 1\}^\omega}(R)$ would be $\Delta^1_1$; equivalently, Theorem 4.4 gives $D$ infinite).
   - By Lemma 3 applied to the nonempty lightface $\Sigma^1_1$ set $D \subseteq \{0, 1\}^\omega \setminus \mathrm{HYP}$, $|D| = 2^{\aleph_0}$.

Thus $(M, F)$ has $2^{\aleph_0}$ accepting runs on each of $2^{\aleph_0}$ $\omega$-words. Since $(M, F)$ was arbitrary, $L \in \mathrm{Max\text{-}Amb}$ in every model of $\mathrm{ZFC}$. $\square$

---

## 3. Scope Limits

1. **Boldface vs. lightface $\mathbf{\Pi}^0_2$:** This settles Finkel's §5 p. 16 question in the exact boldface $\mathbf{\Pi}^0_2$ sense of Theorems 4.11(2) and 4.12. Lightface $\Pi^0_2$ is impossible in any model of $\mathrm{ZFC}$, since lightface $\Pi^0_2 \subseteq \Delta^1_1$ consists solely of unambiguous recursive $\omega$-languages (Theorem 3.6, p. 9).
2. **Restricted automata classes:** Theorem 4.12 (p. 16) obtained a **real-time $1$-counter Büchi automaton** $\mathcal{A}$ in $\mathrm{ZFC} + \omega_1^L < \omega_1$. Our $L = \{0, 1\}^\omega \setminus \mathrm{HYP}$ answers §5 verbatim for recursive $\omega$-languages (Büchi Turing machines); whether a **real-time $1$-counter** (or pushdown) Büchi automaton accepts a $\mathbf{\Pi}^0_2$ language in $\mathrm{Max\text{-}Amb}$ in every model of $\mathrm{ZFC}$ (in particular under $V = L$) remains open.

---

## 4. Finite-Analogue Sanity Verification (`verify.py`)

> Note: `verify.py` verifies finite combinatorial analogues and encoding sanity properties only; it does **not** mechanize the infinitary `ZFC` proof above.

Command: `/usr/bin/time -p .venv/bin/python -B -W error -u targets/finkel-lmcs2014-pi02-max-amb-zfc/verify.py` (exit `0`, `real 0.02`, `user 0.02`, `sys 0.00`):
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0 nodes=2057 | LMCS765_VERIFY_OK pairs=676 tree_leaves=16 closure=16/16 bplus=6 dense_prefs=31 winner=(2, 4) ALL_VERIFY_CHECKS_PASSED
```
Checks performed (pure integer, zero floats/division/modulo/pow/bitwise): (1) Cantor pairing bijection on $0 \le a, b \le 25$ and exact inverse on $0\dots350$, (2) height-4 Cantor-tree splitting ($16$ pairwise incompatible leaves), (3) finite diagonalization for $n = 1\dots6$, (4) finite $\Pi^1_1$ closure equivalence across all $16$ Boolean matrices, (5) finite $b^+$ order-extension check ($|b^+| = |b| + 1 = 6$), (6) density of eventually-$0$ sequences across all $31$ binary prefixes of length $\le 4$, (7) Finkel's interleaving projection $x \otimes x'$, and (8) lexicographic minimum tie-breaker $\min(\text{rank}, \text{idx})$.
