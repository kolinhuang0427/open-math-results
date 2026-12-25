# Proof: Complete Classification of Strictly $\lambda_{\mathcal{R}}$-Definable Functions

We prove the conjecture of Fer-Jan de Vries (*FSCD 2016*, LIPIcs Vol. 52, Article 18, Section 7, p. 18:14) by giving an exact classification of all strictly $\lambda_{\mathcal{R}}$-definable partial functions $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ for every arity $p \ge 1$.

## 1. Definitions (from `LIPIcs.FSCD.2016.18`)

We work in the untyped $\lambda$-calculus $\Lambda$ with ordinary $\beta$-reduction $\to_\beta$ (and reflexive-transitive closure $\twoheadrightarrow_\beta$), identifying $\alpha$-equivalent terms.

1. **Barendregt numerals (Definition 9, p. 18:5):** $\ulcorner 0 \urcorner \equiv I \equiv \lambda x.x$ and $\ulcorner n + 1 \urcorner \equiv [\mathsf{F}, \ulcorner n \urcorner] \equiv \lambda z.z(\lambda xy.y)\ulcorner n \urcorner$. Every numeral $\ulcorner n \urcorner$ is a closed $\beta$-normal form (in fact an abstraction), and $\ulcorner n \urcorner \neq_\alpha \ulcorner m \urcorner$ for $n \neq m$.
2. **Rootactive terms ($\mathcal{R}$; Footnotes 2 & 7, pp. 18:2, 18:7):** A term $M \in \Lambda$ is *rootactive* ($M \in \mathcal{R}$) if for every $N \in \Lambda$ with $M \twoheadrightarrow_\beta N$, there exists a root $\beta$-redex $R = (\lambda u.P)Q$ such that $N \twoheadrightarrow_\beta R$.
   (Footnote 7 confirms that "redex" means a **root** $\beta$-redex, noting explicitly that $\lambda x.\Omega, \lambda x.\Omega x, \Theta K \notin \mathcal{R}$.)
3. **Standard non-rootactive test term:** Let $\Omega \equiv (\lambda w.ww)(\lambda w.ww)$.
4. **Head reduction ($\to_h$):** Every term $M \in \Lambda$ is either:
   - a *head normal form (hnf)* $\lambda y_1 \dots \lambda y_k.\, z\, M_1 \cdots M_r$ ($k, r \ge 0$, $z$ a variable), or
   - of the unique form $\lambda y_1 \dots \lambda y_k.\, (\lambda v.P)\, Q\, M_1 \cdots M_r$ ($k, r \ge 0$), where $(\lambda v.P)Q$ is the *head redex*, and one head reduction step writes $M \to_h \lambda y_1 \dots \lambda y_k.\, P[v := Q]\, M_1 \cdots M_r$.
   We write $\twoheadrightarrow_h$ for the reflexive-transitive closure of $\to_h$.
5. **Strict $\lambda_{\mathcal{U}}$-definability (Definition 10, p. 18:6):** For $\mathcal{U} \subseteq \Lambda$, a partial function $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ is *strictly $\lambda_{\mathcal{U}}$-definable* if there exists $F \in \Lambda$ such that for all $\vec{n} = (n_1, \dots, n_p) \in \mathbb{N}^p$:
   - (1) $F\ulcorner n_1 \urcorner \cdots \ulcorner n_p \urcorner \twoheadrightarrow_\beta \ulcorner m \urcorner$ if $\varphi(\vec{n}) = m$,
   - (2) $F\ulcorner n_1 \urcorner \cdots \ulcorner n_p \urcorner \in \mathcal{U}$ if $\varphi(\vec{n}) \uparrow$,
   - (3) $F N_1 \cdots N_p \in \mathcal{U}$ for all $(N_1, \dots, N_p) \in \Lambda^p$ with at least one $N_i \in \mathcal{U}$.

## 2. Auxiliary Lemmas

**Lemma 1 (Basic properties of $\mathcal{R}$ and $\Omega$).**
1. $\Omega \in \mathcal{R}$, and if $\Omega \twoheadrightarrow_\beta T$ then $T \equiv_\alpha \Omega$.
2. No abstraction $\lambda y.P$ lies in $\mathcal{R}$.
3. No neutral term $z\, M_1 \cdots M_r$ ($z$ a variable, $r \ge 0$) lies in $\mathcal{R}$.
4. For every $r \ge 1$ and all terms $A_1, \dots, A_r \in \Lambda$, the term $\Omega\, A_1 \cdots A_r$ does **not** lie in $\mathcal{R}$.

*Proof.*
1. The proper subterms of $\Omega = (\lambda w.ww)(\lambda w.ww)$ are $\lambda w.ww$, $ww$, and $w$, none of which contains a $\beta$-redex. Hence the unique $\beta$-redex in $\Omega$ is $\Omega$ itself, which contracts to $(ww)[w := \lambda w.ww] \equiv_\alpha \Omega$. By induction on reduction length, every $\beta$-reduct of $\Omega$ is $\alpha$-equivalent to $\Omega$, which is itself a root $\beta$-redex; thus $\Omega \in \mathcal{R}$.
2. Every $\beta$-reduct of $\lambda y.P$ is of the form $\lambda y.P'$, which is not a root $\beta$-redex.
3. Every $\beta$-reduct of $z\, M_1 \cdots M_r$ is of the form $z\, M_1' \cdots M_r'$, which is not a root $\beta$-redex.
4. Define $\mathcal{S}_\Omega := \{\Omega'\, A_1 \cdots A_r : r \ge 1,\, \Omega' \equiv_\alpha \Omega,\, A_1, \dots, A_r \in \Lambda\}$. For any $T = \Omega'\, A_1 \cdots A_r \in \mathcal{S}_\Omega$, the outermost application is $(\Omega'\, A_1 \cdots A_{r-1})\, A_r$. Since $r \ge 1$, the left child is either $\Omega'$ (an application) or $\Omega'\, A_1 \cdots A_{r-1}$ (an application), never an abstraction; similarly no intermediate prefix $\Omega'\, A_1 \cdots A_j$ ($1 \le j \le r$) is a $\beta$-redex. Thus $T$ is not a root $\beta$-redex, and any single $\beta$-step $T \to_\beta T'$ contracts either inside $\Omega'$ (yielding $\Omega'' \equiv_\alpha \Omega$ by part 1) or inside some $A_j$ (yielding $A_j'$), so $T' \in \mathcal{S}_\Omega$. By induction on reduction length, no $\beta$-reduct of $T$ is a root $\beta$-redex, so $T \notin \mathcal{R}$. $\square$

**Lemma 2 (Closed substitution preserves head reduction).**
Let $M, M' \in \Lambda$, let $x_1, \dots, x_p$ be distinct variables, and let $\sigma := [x_1 := N_1, \dots, x_p := N_p]$ be a simultaneous substitution of **closed** terms $N_1, \dots, N_p \in \Lambda^0$. If $M \to_h M'$, then $\sigma(M) \to_h \sigma(M')$.

*Proof.* Write $M = \lambda y_1 \dots \lambda y_k.\, (\lambda v.P)\, Q\, M_1 \cdots M_r$ with $M' = \lambda y_1 \dots \lambda y_k.\, P[v := Q]\, M_1 \cdots M_r$. By $\alpha$-conversion, assume $y_1, \dots, y_k, v$ are disjoint from $\{x_1, \dots, x_p\}$. Since every $N_i$ is closed, substitution avoids capture trivially and commutes with $[v := Q]$:
$$\sigma(M) = \lambda y_1 \dots \lambda y_k.\, (\lambda v.\sigma(P))\, \sigma(Q)\, \sigma(M_1) \cdots \sigma(M_r) \to_h \lambda y_1 \dots \lambda y_k.\, \sigma(P)[v := \sigma(Q)]\, \sigma(M_1) \cdots \sigma(M_r) = \sigma(M').$$
$\square$

*Corollary.* If $M \twoheadrightarrow_h H$, then $\sigma(M) \twoheadrightarrow_h \sigma(H)$. If $M$ has an infinite head reduction sequence $M = M_0 \to_h M_1 \to_h M_2 \to_h \dots$, then $\sigma(M)$ also has an infinite head reduction sequence $\sigma(M_0) \to_h \sigma(M_1) \to_h \sigma(M_2) \to_h \dots$, and therefore (by the Head Normalization Theorem, Barendregt Thm. 8.3.11) $\sigma(M)$ has no head normal form and in particular cannot $\beta$-reduce to any $\beta$-normal form.

## 3. Main Theorem

**Theorem.** Let $p \ge 1$. A partial function $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-definable if and only if:
- $p = 1$ and $\varphi \in \{\emptyset, \mathrm{id}_{\mathbb{N}}\}$, or
- $p \ge 2$ and $\varphi = \emptyset$.

*Proof.*

### Sufficiency ($\Leftarrow$)

1. **$\varphi = \emptyset$ (any $p \ge 1$):** Take $F := \lambda x_1 \dots \lambda x_p.\, \Omega$. For any $N_1, \dots, N_p \in \Lambda$ (whether numerals or terms containing some element of $\mathcal{R}$), every $\beta$-reduct of $F N_1 \cdots N_p$ is either of the form $(\lambda x_j \dots \lambda x_p.\, \Omega)\, N_j' \cdots N_p'$ for some $1 \le j \le p$ (which $\beta$-reduces in $p - j + 1$ head steps to a term $\Omega' \equiv_\alpha \Omega$, a root $\beta$-redex) or $\Omega'$ with $\Omega' \equiv_\alpha \Omega$ (already a root $\beta$-redex, by Lemma 1(1)). Hence $F N_1 \cdots N_p \in \mathcal{R}$ for all $\vec{N} \in \Lambda^p$, verifying clauses (2) and (3) of Definition 10 (clause (1) is vacuous).

2. **$\varphi = \mathrm{id}_{\mathbb{N}}$ ($p = 1$):** Take $F := \lambda x.x$. For every $n \in \mathbb{N}$, $F \ulcorner n \urcorner \to_\beta \ulcorner n \urcorner$, verifying clause (1) (clause (2) is vacuous). For any $U \in \mathcal{R}$, every $\beta$-reduct of $(\lambda x.x) U$ is either $(\lambda x.x) U'$ (already a root $\beta$-redex) or $U'$ with $U \twoheadrightarrow_\beta U'$ (which $\beta$-reduces to a root $\beta$-redex since $U \in \mathcal{R}$). Hence $F U \in \mathcal{R}$, verifying clause (3).

### Necessity ($\Rightarrow$)

Suppose $F \in \Lambda$ strictly $\lambda_{\mathcal{R}}$-defines $\varphi : \mathbb{N}^p \rightharpoonup \mathbb{N}$ ($p \ge 1$). (Note that $F$ need not even be closed.) Choose pairwise distinct variables $x_1, \dots, x_p \notin \mathrm{FV}(F)$, and consider the head reduction sequence starting from $M := F\, x_1 \cdots x_p$.

**Case 1: $M$ has no head normal form.**
Then $M$ has an infinite head reduction sequence. For every $\vec{n} = (n_1, \dots, n_p) \in \mathbb{N}^p$, applying $\sigma_{\vec{n}} := [x_1 := \ulcorner n_1 \urcorner, \dots, x_p := \ulcorner n_p \urcorner]$ yields an infinite head reduction sequence from $F \ulcorner n_1 \urcorner \cdots \ulcorner n_p \urcorner$ by Lemma 2 (Corollary). Since every numeral $\ulcorner m \urcorner$ is a $\beta$-normal form (hence a head normal form), $F \ulcorner n_1 \urcorner \cdots \ulcorner n_p \urcorner$ cannot $\beta$-reduce to any $\ulcorner m \urcorner$. By Definition 10(1), $\varphi(\vec{n}) \uparrow$ for all $\vec{n} \in \mathbb{N}^p$, so $\varphi = \emptyset$.

**Case 2: $M$ has a head normal form.**
Then $M \twoheadrightarrow_h H = \lambda y_1 \dots \lambda y_k.\, z\, M_1 \cdots M_r$ for some $k, r \ge 0$ and variable $z$. By $\alpha$-conversion, assume $y_1, \dots, y_k \notin \{x_1, \dots, x_p\}$. Consider the closed substitution $\sigma_\Omega := [x_1 := \Omega, \dots, x_p := \Omega]$. By Lemma 1(1), $\Omega \in \mathcal{R}$, so Definition 10(3) requires $F\, \Omega \cdots \Omega \in \mathcal{R}$. By Lemma 2,
$$F\, \Omega \cdots \Omega \twoheadrightarrow_h \sigma_\Omega(H) = \lambda y_1 \dots \lambda y_k.\, \sigma_\Omega(z)\, \sigma_\Omega(M_1) \cdots \sigma_\Omega(M_r).$$
Since $\mathcal{R}$ is closed under $\beta$-reduction directly from its definition (every reduct of $\sigma_\Omega(H)$ is a reduct of $F\,\Omega\cdots\Omega$), we must have $\sigma_\Omega(H) \in \mathcal{R}$.

We inspect all possibilities for $(k, z, r)$:
- **Subcase 2a ($k \ge 1$):** $\sigma_\Omega(H)$ is an abstraction, contradicting Lemma 1(2).
- **Subcase 2b ($k = 0$ and $z \notin \{x_1, \dots, x_p\}$):** $\sigma_\Omega(z) = z$, so $\sigma_\Omega(H) = z\, \sigma_\Omega(M_1) \cdots \sigma_\Omega(M_r)$ is neutral, contradicting Lemma 1(3).
- **Subcase 2c ($k = 0$, $z = x_i$ for some $i \in \{1, \dots, p\}$, and $r \ge 1$):** $\sigma_\Omega(z) = \Omega$, so $\sigma_\Omega(H) = \Omega\, \sigma_\Omega(M_1) \cdots \sigma_\Omega(M_r)$ with $r \ge 1$, contradicting Lemma 1(4).
- **Subcase 2d ($k = 0$, $z = x_i$ for some $i \in \{1, \dots, p\}$, and $r = 0$):** Here $F\, x_1 \cdots x_p \twoheadrightarrow_h x_i$.
  - **If $p \ge 2$:** Pick $j \in \{1, \dots, p\} \setminus \{i\}$, and let $\tau$ substitute $x_i := \ulcorner 0 \urcorner$ and $x_\ell := \Omega$ for all $\ell \neq i$ (in particular $x_j := \Omega \in \mathcal{R}$). By Lemma 2, $F\, \tau(x_1) \cdots \tau(x_p) \twoheadrightarrow_h \ulcorner 0 \urcorner$. Since $\ulcorner 0 \urcorner = \lambda u.u$ is an abstraction, Lemma 1(2) gives $\ulcorner 0 \urcorner \notin \mathcal{R}$, so $F\, \tau(x_1) \cdots \tau(x_p) \notin \mathcal{R}$, contradicting Definition 10(3).
  - **If $p = 1$:** Here $i = 1$ and $F\, x_1 \twoheadrightarrow_h x_1$. For every $n \in \mathbb{N}$, Lemma 2 gives $F\, \ulcorner n \urcorner \twoheadrightarrow_h \ulcorner n \urcorner$. Since $\ulcorner n \urcorner$ is an abstraction (hence $\ulcorner n \urcorner \notin \mathcal{R}$ by Lemma 1(2)), so $F\, \ulcorner n \urcorner \notin \mathcal{R}$ (as $\mathcal{R}$ is closed under $\beta$-reduction), Definition 10(2) forbids $\varphi(n) \uparrow$; thus $\varphi(n) = m$ for some $m \in \mathbb{N}$, so $F\, \ulcorner n \urcorner \twoheadrightarrow_\beta \ulcorner m \urcorner$. Since both $\ulcorner n \urcorner$ and $\ulcorner m \urcorner$ are $\beta$-normal forms, the Church–Rosser theorem yields $\ulcorner n \urcorner \equiv_\alpha \ulcorner m \urcorner$, hence $m = n$. Therefore $\varphi = \mathrm{id}_{\mathbb{N}}$.

In every possible case, either $\varphi = \emptyset$, or ($p = 1$ and $\varphi = \mathrm{id}_{\mathbb{N}}$). $\square$

*(Robustness remark: By the Church–Rosser theorem, $\mathcal{R}$ is closed under full $\beta$-conversion $=_\beta$, so the classification is invariant under reading Definition 10(2)–(3) as $\in \mathcal{R}$, $\twoheadrightarrow_\beta U \in \mathcal{R}$, or $=_\beta U \in \mathcal{R}$, and holds for any numeral system consisting of pairwise distinct closed $\beta$-normal forms.)*

## 4. Corollary (Resolution of the Conjecture on p. 18:14)

Since the class of partial recursive functions contains, for every $p \ge 1$, functions outside $\{\emptyset, \mathrm{id}_{\mathbb{N}}\}$ (for example the unary constant-zero function $Z(n) = 0$, the successor $S^+(n) = n + 1$, and all $p$-ary projections $U_i^p$ for $p \ge 2$), the set $\mathcal{R}$ of rootactive terms cannot be used to strictly $\lambda_{\mathcal{R}}$-define the partial recursive functions (even for arity $p = 1$). This proves de Vries's conjecture on p. 18:14.

*(Remark on $p = 0$: For $p = 0$, Definition 10(3) is vacuous, so every constant $m \in \mathbb{N}$ is strictly $\lambda_{\mathcal{R}}$-defined by $\ulcorner m \urcorner$ and $\emptyset$ by $\Omega$.)*

## 5. Scope and Non-Claims

- This settles the **strict** $\lambda_{\mathcal{R}}$-definability conjecture of *FSCD 2016*, Section 7, p. 18:14, completely for all arities $p \ge 1$ (and remarks on $p = 0$).
- It does **not** address the separate question in *FSCD 2016*, Section 1, pp. 18:2–3 regarding **non-strict** $\lambda_{\mathcal{R}}$-definability in the Berarducci model.
- It does **not** claim Lean 4 formalization or external peer review; `verify.py` validates finite $\lambda$-term reductions and head-reduction lifting.
