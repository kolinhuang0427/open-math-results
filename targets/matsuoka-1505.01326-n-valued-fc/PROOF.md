# Complete Proof: $n$-Valued Functional Completeness on the Linear $\lambda$-Calculus

## 1. Setup, Citations, and Subject Expansion

We work in the multiplicative intuitionistic linear $\lambda$-calculus (with `->`, `*`, pairs `(t, s)`, and `let val (x, y) = s in t`, modulo $=_{\beta\eta\mathrm{c}}$) and the notion of **poly-typability** from Satoshi Matsuoka, *"Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus"*, *EPTCS* **207**:1–22 (MSFP 2016, April 1, 2016, `doi:10.4204/EPTCS.207.1`, `arXiv:1505.01326v2`, `CC-BY` printed on p. 1 footer). We also cite Matsuoka's `arXiv:cs/0410030v12` (preprint of *"Weak Typed Böhm Theorem on IMLL"*, *Annals of Pure and Applied Logic* **145**(1):37–90, 2007, `doi:10.1016/j.apal.2006.06.001`); all specific definition/proposition/corollary numbers cited for Matsuoka (2007) refer to **`arXiv:cs/0410030v12`** (as the published *APAL* 2007 version renumbers propositions).

Let ${\tt A}$ be a quantifier-free IMLL / linear type having $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear $\lambda$-terms ${\tt s}_0, {\tt s}_1, \dots, {\tt s}_{n-1}$. Let ${\tt A}^{\otimes M}$ denote the right-associated $M$-fold tensor product ${\tt A} * ({\tt A} * \cdots * {\tt A})$ (with ${\tt A}^{\otimes 1} = {\tt A}$), and write $(t_1, \dots, t_M)$ and `let val (x_1, ..., x_M) = s in t` as syntactic sugar for nested pairs and nested `let val`.

Following *EPTCS* **207** Definition 4.1 (p. 8) and its $k$-ary generalization in Definition 6.1 (p. 15), a closed linear $\lambda$-term ${\tt t}$ is **poly-typable by ${\tt A}_1 \to \cdots \to {\tt A}_k \to {\tt B}$ w.r.t. a tuple family $\mathcal{I} \subseteq \mathrm{Closed}({\tt A}_1) \times \cdots \times \mathrm{Closed}({\tt A}_k)$** if:
1. *(Unapplied typability)* ${\tt t}$ is linearly typable ($\vdash {\tt t} : T$ for some linear type $T$, with principal type $\mathrm{PT}({\tt t})$); and
2. *(Applied typability)* for every $({\tt v}_1, \dots, {\tt v}_k) \in \mathcal{I}$, the unreduced application ${\tt t}\;{\tt v}_1 \cdots {\tt v}_k$ is linearly typable at ${\tt B}$ (equivalently, there is a substitution $\theta$ instantiating $\mathrm{PT}({\tt t})$ to $T_1 \to \cdots \to T_k \to {\tt B}$ and each $\mathrm{PT}({\tt v}_j)$ to $T_j$, where ${\tt v}_j : {\tt A}_j$).

A function $f : \{0, \dots, n - 1\}^k \to \{0, \dots, n - 1\}$ ($k \ge 0$) is **represented** by a closed linear $\lambda$-term ${\tt t}$ poly-typable by $\underbrace{{\tt A} \to \cdots \to {\tt A}}_{k} \to {\tt A}$ w.r.t. $\{({\tt s}_{i_1}, \dots, {\tt s}_{i_k})\}$ if ${\tt t}\;{\tt s}_{i_1} \cdots {\tt s}_{i_k} =_{\beta\eta\mathrm{c}} {\tt s}_{f(i_1, \dots, i_k)}$ for all $(i_1, \dots, i_k) \in \{0, \dots, n - 1\}^k$. (When $k = 0$, $f$ is represented directly by ${\tt s}_{f()} : {\tt A}$. For $n = 1$, the unique $k$-ary function is identically $0$, represented by the constant function returning ${\tt s}_0$ via *EPTCS* **207** Corollary 5.2, p. 9.)

---

**Lemma 0 (Exact Subject Expansion for Linear $\beta_1, \beta_2, \leftrightarrow_c$).**
In the multiplicative intuitionistic linear $\lambda$-calculus, every single $\beta_1$-step, $\beta_2$-step, and commutative conversion $\leftrightarrow_c$ preserves the exact set of derivable typing judgments $\Gamma \vdash t : C$ in **both** directions (and hence preserves the exact principal type $\mathrm{PT}(t)$ up to type-variable renaming).

*Proof.* Because every bound variable occurs **exactly once** (no weakening or contraction):
- **$\beta_1$-step** $(\mathtt{fn}\;x \Rightarrow t)\;s \leftrightarrow_{\beta_1} t[s/x]$: In any derivation of $\Gamma, \Delta \vdash t[s/x] : C$, the unique occurrence of $s$ receives some type $D$ using precisely context $\Delta$ ($\Delta \vdash s : D$). Replacing that subderivation by $x : D \vdash x : D$ gives $\Gamma, x : D \vdash t : C$, hence $\Gamma \vdash \mathtt{fn}\;x \Rightarrow t : D \to C$ and $\Gamma, \Delta \vdash (\mathtt{fn}\;x \Rightarrow t)\;s : C$. The converse is standard subject reduction.
- **$\beta_2$-step** $\mathtt{let\ val}\;(x, y) = (s_1, s_2)\;\mathtt{in}\;t \leftrightarrow_{\beta_2} t[s_1/x, s_2/y]$: The unique occurrences of $s_1, s_2$ receive types $D_1, D_2$ under disjoint contexts $\Delta_1, \Delta_2$, yielding $\Gamma, x : D_1, y : D_2 \vdash t : C$ and $\Delta_1, \Delta_2 \vdash (s_1, s_2) : D_1 * D_2$, hence $\Gamma, \Delta_1, \Delta_2 \vdash \mathtt{let\ val}\;(x, y) = (s_1, s_2)\;\mathtt{in}\;t : C$. The converse is subject reduction.
- **Commutative conversions $\leftrightarrow_c$** ($(\mathtt{let\ val}\;(x, y) = v\;\mathtt{in}\;b)\;a \leftrightarrow_c \mathtt{let\ val}\;(x, y) = v\;\mathtt{in}\;(b\;a)$ and nested $\mathtt{let\ val}$ associativity, plus pair commutations): each step rearranges the exact same subderivations for $v : D_1 * D_2$, $b$, and $a$ (or outer body) over disjoint linear contexts with identical root type $C$. $\square$

**Consequence (Pure $\beta_1\beta_2\mathrm{c}$ Bridge to Definition 4.1).**
Whenever a closed linear term $F$ and closed linear terms ${\tt v}_1, \dots, {\tt v}_k$ satisfy $F\;{\tt v}_1 \cdots {\tt v}_k \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}$ (with **zero** $\eta$-steps!) and $\vdash {\tt u} : {\tt C}$:
1. By Lemma 0, $\vdash F\;{\tt v}_1 \cdots {\tt v}_k : {\tt C}$ is derivable, and $\mathrm{PT}(F\;{\tt v}_1 \cdots {\tt v}_k) = \mathrm{PT}({\tt u})$ (up to renaming).
2. The left spine of the $k$ applications of $(\to\mathrm{E})$ in that derivation yields $\vdash F : T_1 \to \cdots \to T_k \to {\tt C}$ (with $\vdash {\tt v}_j : T_j$), automatically proving **unapplied typability** of $F$.
3. Principality of $\mathrm{PT}(F)$ and $\mathrm{PT}({\tt v}_1), \dots, \mathrm{PT}({\tt v}_k)$ (on pairwise disjoint fresh type variables) produces a single substitution $\theta$ satisfying both clauses of *EPTCS* **207** Definition 4.1 (p. 8) and its $k$-ary version (Definition 6.1, p. 15).

Notice that throughout the entire proof below, **zero $\eta$-steps** are ever needed during evaluation! Every base reduction is verified by pure $\beta_1, \beta_2, \leftrightarrow_c$-steps.

---

Recall the following results from *EPTCS* **207** (2016) and `arXiv:cs/0410030v12`:
- **Proposition 3.1 / Definition 3.2 / Proposition 3.2 (*EPTCS* **207**, pp. 5–6):** Every closed linear term of an order-$<4$ implicational type ${\tt A}_0$ (over a single atom `'p`, up to arbitrary permutation of its $n_0$ first-order `'p`-arguments and $m_0$ second-order `'p^{k_q} -> 'p`-arguments, $k_q \ge 1$) evaluates via $\beta_1$-reduction to a term in $\mathrm{SLT}$, and any two distinct terms $t_1, t_2 \in \mathrm{SLT}$ are separated by a pair $(\rho_1, \rho_2)$ where $\rho_1 : \mathrm{Var} \to \{0, 1\}$ and $\rho_2 : \mathrm{SVar} \to \mathrm{CP}$ (constant functions on $\{0, 1\}^{k_q}$ and positive projections). Note that even if a $\beta_1$-normal form $r_{\tt s}$ of type ${\tt A}_0$ is top-level $\eta_1$-short (e.g., $\mathtt{fn}\;g \Rightarrow g$ for $({\tt 'p} \to {\tt 'p}) \to {\tt 'p} \to {\tt 'p}$), applying $r_{\tt s}$ to all $n_0 + m_0$ arguments reduces by pure $\beta_1$-steps to the exact same tree as applying its $\eta$-long $\mathrm{SLT}$ form (since second-order variables only take atomic `'p` arguments, which cannot be $\eta$-short, and linearity leaves no missing outer lambdas except the tail $D_N = {\tt 'p}$ of a trailing unary parameter $D_{N-1} = {\tt 'p} \to {\tt 'p}$).
- **Lemma 5.1 / Corollary 5.1 (*EPTCS* **207**, pp. 8–9):** For any inhabited type ${\tt A}$, substituting a single atom `'p` for all type variables of ${\tt A}$ yields ${\tt A}'$ (`arXiv:cs/0410030v12`, Definition 1, p. 3). Applying ${\tt LDTr}_{{\tt A}'}$ to $x_0$ with ${\tt I}$ in all $n_0$ first-order slots and ${\tt u}_q\;x_1 \cdots x_{k_q} := x_1(\cdots(x_{k_q}\;{\tt I})\cdots)$ in all $m_0$ second-order slots (in ${\tt A}_0$'s argument order) defines the closed linear eraser ${\tt bx}_{{\tt A}}$. For *every* closed linear term ${\tt s}$ of type ${\tt A}$ (hence also of type ${\tt A}'$), ${\tt bx}_{{\tt A}}\;{\tt s} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$. (Note: $n_0 \ge 1$ for every inhabited order-$<4$ implicational type; and $m_0 = 0$ is handled cleanly too, e.g., when ${\tt B}_0 = {\tt 'p} \to {\tt 'p}$ gives ${\tt bx}_{{\tt B}}\;x_0 := {\tt LDTr}_{{\tt B}'}\;x_0$.) By Lemma 0, $\mathrm{PT}({\tt bx}_{{\tt A}}\;{\tt s}) = {\tt 'd} \to {\tt 'd}$ with a **fresh** type variable `'d` disjoint from all variables of other subterms!
- **Projections & constants (Lemma 5.1 / Corollary 5.1 / Lemma 5.2 / Corollary 5.2, *EPTCS* **207**, pp. 8–9):** For any inhabited ${\tt A}$, any $r \ge 1$, any $1 \le c \le r$, and any closed term ${\tt u} : {\tt B}$ (for inhabited ${\tt B}$):
  $${\tt proj}_c^{(r)}\;x_1 \cdots x_r := ({\tt bx}_{{\tt A}}\;x_1)(\cdots ({\tt bx}_{{\tt A}}\;x_{c-1})(({\tt bx}_{{\tt A}}\;x_{c+1})(\cdots ({\tt bx}_{{\tt A}}\;x_r)\;x_c))\cdots),$$
  $${\tt const}_{{\tt u}}^{(r)}\;x_1 \cdots x_r := ({\tt bx}_{{\tt A}}\;x_1)(\cdots ({\tt bx}_{{\tt A}}\;x_r)\;{\tt u})\cdots).$$
  For any closed terms $e_1, \dots, e_r$ whose principal types generalize ${\tt A}$, pure $\beta_1\beta_2\mathrm{c}$-reduction gives ${\tt proj}_c^{(r)}\;e_1 \cdots e_r \to_{\beta_1\beta_2\mathrm{c}}^* e_c$ (with exact principal type $\mathrm{PT}(e_c)$ by Lemma 0) and ${\tt const}_{{\tt u}}^{(r)}\;e_1 \cdots e_r \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}$ (with exact principal type $\mathrm{PT}({\tt u})$ by Lemma 0).
- **Direct 2-valued separator (Theorem 5.1 / Theorem 6.1, *EPTCS* **207**, pp. 10 & 15):** Given any two $=_{\beta\eta\mathrm{c}}$-distinct closed terms ${\tt s}_0, {\tt s}_1 : {\tt A}$ and any pair of closed terms ${\tt v}_0, {\tt v}_1$ such that some closed eraser ${\tt E}$ satisfies ${\tt E}\;{\tt v}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$ and ${\tt E}\;{\tt v}_1 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$, pick $(\rho_1, \rho_2)$ from Proposition 3.2 separating ${\tt LDTr}_{{\tt A}'}\;{\tt s}_0$ (output $b_0$) from ${\tt LDTr}_{{\tt A}'}\;{\tt s}_1$ (output $b_1 \neq b_0$), build projections and constants using ${\tt E}$ in place of ${\tt bx}_{{\tt A}}$, and set ${\tt sep}_{{\tt E}}({\tt v}_0, {\tt v}_1) := \mathtt{fn}\;x_0 \Rightarrow {\tt LDTr}_{{\tt A}'}\;x_0\;\vec{v}\;\vec{w}$ (with leaves ordered so $b_0 \mapsto {\tt v}_0$, $b_1 \mapsto {\tt v}_1$, and arguments ordered to match ${\tt A}_0$). Then ${\tt sep}_{{\tt E}}({\tt v}_0, {\tt v}_1)\;{\tt s}_b \to_{\beta_1\beta_2\mathrm{c}}^* {\tt v}_b$ by **pure $\beta_1, \beta_2, \leftrightarrow_c$** for $b \in \{0, 1\}$.
  In particular, for 2-valued Boolean gates over $\{{\tt s}_0, {\tt s}_1\}$:
  - ${\tt not}_2 := {\tt sep}_{{\tt bx}_{\tt A}}({\tt s}_1, {\tt s}_0)$;
  - ${\tt dup}_2 := {\tt sep}_{{\tt bx}_{{\tt A} * {\tt A}}}(({\tt s}_0, {\tt s}_0), ({\tt s}_1, {\tt s}_1))$, where ${\tt bx}_{{\tt A} * {\tt A}} := \mathtt{fn}\;p \Rightarrow \mathtt{let\ val}\;(x, y) = p\;\mathtt{in}\;({\tt bx}_{\tt A}\;x)\;({\tt bx}_{\tt A}\;y)$;
  - ${\tt and}_2 := \mathtt{fn}\;x\;y \Rightarrow ({\tt sep}_{{\tt bx}_{{\tt A},\mathrm{end}}}({\tt const}_{{\tt s}_0}^{(1)}, {\tt I})\;x)\;y$, where ${\tt bx}_{{\tt A},\mathrm{end}} := \mathtt{fn}\;f \Rightarrow {\tt bx}_{\tt A}\;(f\;{\tt s}_0)$ (notice ${\tt bx}_{{\tt A},\mathrm{end}}\;{\tt I} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$ and ${\tt bx}_{{\tt A},\mathrm{end}}\;{\tt const}_{{\tt s}_0}^{(1)} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt bx}_{\tt A}\;(({\tt bx}_{\tt A}\;{\tt s}_0)\;{\tt s}_0) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$!);
  - ${\tt or}_2 := \mathtt{fn}\;x\;y \Rightarrow {\tt not}_2\;({\tt and}_2\;({\tt not}_2\;x)\;({\tt not}_2\;y))$.
  All four reduce by pure $\beta_1, \beta_2, \leftrightarrow_c$-steps and produce exact principal types $\mathrm{PT}({\tt s}_b)$ (or $\mathrm{PT}({\tt s}_b) * \mathrm{PT}({\tt s}_b)$ for ${\tt dup}_2$) by Lemma 0 — reproducing the 2-valued functional completeness of Theorem 6.1 (*EPTCS* **207**, p. 15) with zero $\eta$-steps!

*(Note on multi-variable types: if ${\tt A}$ has multiple type variables, substituting a single atom `'p` produces ${\tt A}'$ to build ${\tt LDTr}_{{\tt A}'}$; every closed term ${\tt s}_k$ of ${\tt A}$ is also a closed term of ${\tt A}'$ with unchanged $=_{\beta\eta\mathrm{c}}$ classes, while Lemma 0 preserves the original multi-variable principal types $\mathrm{PT}({\tt s}_k)$ generalizing the original multi-variable ${\tt A}$!)*

---

## 2. Universal Injectivity of ${\tt LDTr\_A}$ and Boolean-Tuple Encoding

**Lemma 1 (Type-Only Universal Injectivity of ${\tt LDTr\_A}$).**
Let ${\tt A}$ be any quantifier-free IMLL / linear $\lambda$-calculus type, and let ${\tt A}'$ be obtained by substituting a single atom `'p` for all type variables of ${\tt A}$ (`arXiv:cs/0410030v12`, Definition 1, p. 3). There exists a single closed linear $\lambda$-term ${\tt LDTr}_{{\tt A}'}$ and an implicational type ${\tt A}_0$ of order $< 4$ (over `'p`, with $n_0$ first-order arguments and $m_0$ second-order arguments of arities $k_1, \dots, k_{m_0} \ge 1$ in some fixed argument order) such that:
1. For *every* closed linear $\lambda$-term ${\tt s}$ of type ${\tt A}$ (hence of type ${\tt A}'$), ${\tt LDTr}_{{\tt A}'}\;{\tt s}$ is a closed linear term of type ${\tt A}_0$ (whose $\beta_1\beta_2\mathrm{c}$-normal form yields a unique term in $\mathrm{SLT}$ under Proposition 3.1, *EPTCS* **207**, p. 5).
2. For *every* pair of closed linear $\lambda$-terms ${\tt s}, {\tt s}'$ of type ${\tt A}$, ${\tt s} \neq_{\beta\eta\mathrm{c}} {\tt s}' \implies {\tt LDTr}_{{\tt A}'}\;{\tt s} \neq_{\beta\eta\mathrm{c}} {\tt LDTr}_{{\tt A}'}\;{\tt s}'$.

*Proof.*
This follows directly from the construction of ${\tt LDTr}_{{\tt A}'}$ in Matsuoka (`arXiv:cs/0410030v12`):
- In Proposition 3 (pp. 17–19), the order-reducing context $C[]$ depends **solely** on the selection of a positive subformula occurrence of the formula ${\tt A}'$ (not on the specific nets $\Theta_1, \Theta_2$); it strictly decreases $\mu_\multimap(\Theta)$ (Lemma 3, p. 17) for *every* closed net $\Theta$ of conclusion ${\tt A}'$ and preserves inequality $C[\Theta_1] \neq C[\Theta_2]$ for *every* pair $\Theta_1 \neq \Theta_2$ of conclusion ${\tt A}'$ (both when the manipulated positive par-link is outside the differing region and when it contributes to the difference). Iterating yields a single context converting ${\tt A}'$ to an implicational formula of order $< 4$ (Corollary 1, pp. 19–20).
- For types with tensor connectives $\otimes$, Proposition 5 (p. 26) uses the same type-only mechanism to reduce ${\tt A}'$ to a simple third-order IMLL formula (Definition 15, p. 25), and Proposition 6 (p. 27) constructs a single context depending purely on that simple formula mapping all closed nets injectively to an order-$< 4$ implicational formula ${\tt A}_0$.
Translating the composed IMLL context to the linear $\lambda$-calculus yields ${\tt LDTr}_{{\tt A}'}$ satisfying (1) and (2) simultaneously for all closed terms of ${\tt A}$. $\square$

*(Remark: If ${\tt A}$ has $n \ge 2$ distinct closed terms, then $m_0 \ge 1$ automatically, since an order-$<4$ linear implicational type over `'p` with $m_0 = 0$ is either uninhabited or equal to ${\tt 'p} \to {\tt 'p}$, which has only one closed linear inhabitant $\mathtt{fn}\;x \Rightarrow x$. Also, the $n_0 + m_0$ arguments of ${\tt A}_0$ may appear in any fixed permutation, as in `LDTr_Pair` for `BHM * BHM`, EPTCS **207** Appendix C, p. 22.)*

---

**Lemma 2 (Single-Pass Boolean-Tuple Encoder).**
Let ${\tt A}$ be a linear type with $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear $\lambda$-terms ${\tt s}_0, \dots, {\tt s}_{n-1}$, and let $M := \binom{n}{2}$ (indexed by ordered pairs $p = (i, j)$ with $0 \le i < j < n$). Then there exist pairwise distinct binary tuples $\vec{b}_0, \dots, \vec{b}_{n-1} \in \{0, 1\}^M$ and a closed linear $\lambda$-term ${\tt enc}$ poly-typable by ${\tt A} \to {\tt A}^{\otimes M}$ w.r.t. ${\tt s}_0, \dots, {\tt s}_{n-1}$ such that for every $k \in \{0, \dots, n - 1\}$:
1. ${\tt enc}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}})$ (with zero $\eta$-steps), and
2. ${\tt enc}\;{\tt s}_k$ has exact principal type $\mathrm{PT}({\tt enc}\;{\tt s}_k) = \bigotimes_{p=1}^M \mathrm{PT}({\tt s}_{b_{k,p}})$ (with pairwise disjoint fresh type variables across the $M$ tensor components, each equal to $\mathrm{PT}({\tt s}_0)$ or $\mathrm{PT}({\tt s}_1)$ up to renaming, and hence generalizing the original multi-variable ${\tt A}$).

*Proof.*
Apply Lemma 1 to obtain ${\tt LDTr}_{{\tt A}'}$ and order-$<4$ implicational type ${\tt A}_0$ with $n_0$ first-order arguments ($x_1, \dots, x_{n_0}$) and $m_0$ second-order arguments ($G_1, \dots, G_{m_0}$ of arities $k_1, \dots, k_{m_0} \ge 1$). For notational convenience write the $n_0 + m_0$ arguments of ${\tt A}_0$ as $x_1, \dots, x_{n_0}, G_1, \dots, G_{m_0}$; in general place ${\tt V}_\ell, {\tt W}_q$ in whatever fixed argument order ${\tt A}_0$ uses. Let $t_k \in \mathrm{SLT}$ correspond to ${\tt LDTr}_{{\tt A}'}\;{\tt s}_k$ for $0 \le k < n$; by Lemma 1(2), $t_0, \dots, t_{n-1}$ are pairwise distinct.

For each pair $p = (i, j)$ with $0 \le i < j < n$, apply Proposition 3.2 (*EPTCS* **207**, p. 6) to obtain $(\rho_1^{(p)}, \rho_2^{(p)})$ such that
$$b_{i,p} := [\![t_i]\!]_{\langle \rho_1^{(p)}, \rho_2^{(p)} \rangle} \neq [\![t_j]\!]_{\langle \rho_1^{(p)}, \rho_2^{(p)} \rangle} =: b_{j,p},$$
and define $b_{k,p} := [\![t_k]\!]_{\langle \rho_1^{(p)}, \rho_2^{(p)} \rangle} \in \{0, 1\}$ for all $k \in \{0, \dots, n - 1\}$. The tuples $\vec{b}_k := (b_{k,1}, \dots, b_{k,M}) \in \{0, 1\}^M$ are pairwise distinct (since $b_{i,(i,j)} \neq b_{j,(i,j)}$).

Construct closed linear terms ${\tt V}_1, \dots, {\tt V}_{n_0}$ and ${\tt W}_1, \dots, {\tt W}_{m_0}$ as follows:
- For each $1 \le \ell \le n_0$, set
  $${\tt V}_\ell := \big({\tt s}_{\rho_1^{(1)}(x_\ell)},\; {\tt s}_{\rho_1^{(2)}(x_\ell)},\; \dots,\; {\tt s}_{\rho_1^{(M)}(x_\ell)}\big).$$
- For each $1 \le q \le m_0$ and each $1 \le p \le M$, define the closed linear term ${\tt w}_{q,p}$ of arity $k_q$ according to $\rho_2^{(p)}(G_q) \in \mathrm{CP}$:
  - if $\rho_2^{(p)}(G_q)$ is the $c$-th projection ($1 \le c \le k_q$), set ${\tt w}_{q,p} := {\tt proj}_c^{(k_q)}$ (built with ${\tt bx}_{\tt A}$);
  - if $\rho_2^{(p)}(G_q)$ is the constant function with value $b \in \{0, 1\}$, set ${\tt w}_{q,p} := {\tt const}_{{\tt s}_b}^{(k_q)}$ (built with ${\tt bx}_{\tt A}$).
  Pack these componentwise into the closed linear term
  $${\tt W}_q := \mathtt{fn}\;y_1 \cdots y_{k_q} \Rightarrow \mathtt{let\ val}\;(y_{1,1},\dots,y_{1,M}) = y_1\;\mathtt{in}\cdots \mathtt{let\ val}\;(y_{k_q,1},\dots,y_{k_q,M}) = y_{k_q}\;\mathtt{in}\;\big({\tt w}_{q,1}\;y_{1,1}\cdots y_{k_q,1},\;\dots,\;{\tt w}_{q,M}\;y_{1,M}\cdots y_{k_q,M}\big).$$
  Every bound variable $y_{r,p}$ occurs **exactly once** (in ${\tt w}_{q,p}$), so ${\tt W}_q$ is strictly linear.

Now define (permuting arguments to match ${\tt A}_0$'s order)
$${\tt enc} := \mathtt{fn}\;x_0 \Rightarrow {\tt LDTr}_{{\tt A}'}\;x_0\;{\tt V}_1 \cdots {\tt V}_{n_0}\;{\tt W}_1 \cdots {\tt W}_{m_0}.$$
Clearly ${\tt enc}$ is a closed linear $\lambda$-term. For any $k \in \{0, \dots, n - 1\}$, substituting $x_0 := {\tt s}_k$ and performing pure $\beta_1, \beta_2, \leftrightarrow_c$-steps reduces ${\tt LDTr}_{{\tt A}'}\;{\tt s}_k$ applied to ${\tt V}_1, \dots, {\tt V}_{n_0}, {\tt W}_1, \dots, {\tt W}_{m_0}$ to the $\mathrm{SLT}$ tree $t_k$ applied to the same arguments (as noted in Section 1, even a top-level $\eta_1$-short $\beta_1$-normal form reduces by pure $\beta_1$ to the same tree). Because each ${\tt V}_\ell$ and ${\tt W}_q$ acts strictly componentwise across the $M$ tensor coordinates (and each variable $x_\ell, G_q$ appears once in $t_k$), $\beta_2$- and $\leftrightarrow_c$-reductions decouple completely into $M$ independent terms $T_{k,1}, \dots, T_{k,M}$:
$${\tt enc}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* (T_{k,1}, \dots, T_{k,M}),$$
where for each subterm $e$ of $t_k$ and coordinate $p$, $T_{k,p}(x_\ell) = {\tt s}_{\rho_1^{(p)}(x_\ell)}$ and $T_{k,p}(G_q(e_1, \dots, e_{k_q})) = {\tt w}_{q,p}\;T_{k,p}(e_1) \cdots T_{k,p}(e_{k_q})$.

By structural induction on $e$, each $T_{k,p}(e) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt s}_{v_p(e)}$ (where $v_p(e) := [\![e]\!]_{\langle \rho_1^{(p)}, \rho_2^{(p)} \rangle} \in \{0, 1\}$):
- **Base case ($e = x_\ell$):** Immediate, since $T_{k,p}(x_\ell) = {\tt s}_{\rho_1^{(p)}(x_\ell)} = {\tt s}_{v_p(x_\ell)}$.
- **Inductive step ($e = G_q(e_1, \dots, e_{k_q})$):** By IH, each $T_{k,p}(e_r) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt s}_{v_p(e_r)}$ (a closed term of ${\tt A}$, hence of ${\tt A}'$). Every discarded child receives ${\tt bx}_{\tt A}\;{\tt s}_{v_p(e_r)} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$. Thus if ${\tt w}_{q,p} = {\tt proj}_c^{(k_q)}$, then $T_{k,p}(e) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt s}_{v_p(e_c)} = {\tt s}_{v_p(e)}$; if ${\tt w}_{q,p} = {\tt const}_{{\tt s}_b}^{(k_q)}$, then $T_{k,p}(e) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt s}_b = {\tt s}_{v_p(e)}$.

Therefore ${\tt enc}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}})$ (with **zero** $\eta$-steps!). Since the right-hand side is a tuple of $M$ independent closed linear terms, it is linearly typable with exact principal type $\bigotimes_{p=1}^M \mathrm{PT}({\tt s}_{b_{k,p}})$ (pairwise disjoint fresh type variables across coordinates, each generalizing the original multi-variable ${\tt A}$). By **Lemma 0** (and its Consequence), **unapplied** ${\tt enc}$ is automatically linearly typable (even when ${\tt LDTr}_{{\tt A}'}$ contains internal atomic pairings, such as the continuation atom paired with the conclusion atom in `LDTr_Pair` for `BHM * BHM`, *EPTCS* **207** Appendix C, p. 22), and ${\tt enc}\;{\tt s}_k$ has exact principal type $\bigotimes_{p=1}^M \mathrm{PT}({\tt s}_{b_{k,p}})$, proving both clauses of Definition 4.1 (*EPTCS* **207**, p. 8). $\square$

---

## 3. $n$-ary Strong Typed Böhm Theorem and $n$-Valued Functional Completeness

**Lemma 3 (Boolean-Tuple Decoder).**
Fix ${\tt s}_0, {\tt s}_1$ distinct closed terms of type ${\tt A}$, $M \ge 1$, any $n \ge 2$ pairwise distinct binary tuples $\vec{b}_0, \dots, \vec{b}_{n-1} \in \{0, 1\}^M$, any inhabited target type ${\tt B}$, and any closed linear terms ${\tt u}_0, \dots, {\tt u}_{n-1}$ of type ${\tt B}$. Then there exists a closed linear term ${\tt dec}$ poly-typable by ${\tt A}^{\otimes M} \to {\tt B}$ w.r.t. $\{({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}}) : 0 \le k < n\}$ such that for all $k \in \{0, \dots, n - 1\}$:
$${\tt dec}\;({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}}) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_k,$$
with exact principal type $\mathrm{PT}({\tt u}_k)$ (generalizing ${\tt B}$).

*Proof.*
First, using the pure-$\beta_1\beta_2\mathrm{c}$ 2-valued gates ${\tt not}_2, {\tt and}_2, {\tt dup}_2$ from Section 1 (matching Theorem 6.1 and Corollary 5.3, *EPTCS* **207**, pp. 10 & 15), construct a closed linear term ${\tt ind}$ computing the $n$-tuple of indicator bits $(e_0(\vec{z}), \dots, e_{n-1}(\vec{z}))$, where
$$e_i(z_1, \dots, z_M) := \begin{cases} 1 & \text{if } (z_1, \dots, z_M) = \vec{b}_i, \\ 0 & \text{otherwise.} \end{cases}$$
Explicitly, duplicate each input coordinate $z_p$ into $n$ copies via iterated ${\tt dup}_2$, and for each $i \in \{0, \dots, n - 1\}$ compute $e_i$ as an $M$-way conjunction (via ${\tt and}_2$) of literals ($z_{p,i}$ if $b_{i,p} = 1$, ${\tt not}_2\;z_{p,i}$ if $b_{i,p} = 0$). For every $k \in \{0, \dots, n - 1\}$, pure $\beta_1\beta_2\mathrm{c}$-reduction yields
$${\tt ind}\;({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}}) \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt s}_{\delta_{0,k}}, {\tt s}_{\delta_{1,k}}, \dots, {\tt s}_{\delta_{n-1,k}}),$$
where $\delta_{i,k} = 1$ if $i = k$ and $0$ otherwise.

Second, **do not** invoke Theorem 5.1 at output type ${\tt B} \to {\tt B}$ (in general, ${\tt const}_{{\tt u}_i}^{(1)}$ is *not* typable at ${\tt B} \to {\tt B}$ — for instance, *EPTCS* **207** Appendix B, p. 22 proves `BHM -> BHM` admits no constant function — and Theorem 5.2 only handles a $2$-element output set, whereas the accumulator below ranges over up to $n$ terms ${\tt u}_0, \dots, {\tt u}_{n-1}$). Instead, construct each selector ${\tt sel}_i$ **directly**:
1. Using the eraser ${\tt bx}_{\tt B}$ (from Lemma 5.1 on inhabited ${\tt B}$, via ${\tt B}'$ if ${\tt B}$ has multiple type variables) and the closed term ${\tt u}_0 : {\tt B}$, define the endomorphism eraser
   $${\tt bx}_{\mathrm{end}} := \mathtt{fn}\;f \Rightarrow {\tt bx}_{\tt B}\;(f\;{\tt u}_0).$$
2. Check directly (using pure $\beta_1, \beta_2, \leftrightarrow_c$-steps) that for every $i \in \{0, \dots, n - 1\}$:
   $${\tt bx}_{\mathrm{end}}\;{\tt I} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt bx}_{\tt B}\;{\tt u}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I},$$
   $${\tt bx}_{\mathrm{end}}\;{\tt const}_{{\tt u}_i}^{(1)} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt bx}_{\tt B}\;\big(({\tt bx}_{\tt B}\;{\tt u}_0)\;{\tt u}_i\big) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt bx}_{\tt B}\;{\tt u}_i \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I},$$
   where ${\tt const}_{{\tt u}_i}^{(1)} := \mathtt{fn}\;y \Rightarrow ({\tt bx}_{\tt B}\;y)\;{\tt u}_i$.
3. Build ${\tt sel}_i := {\tt sep}_{{\tt bx}_{\mathrm{end}}}({\tt I}, {\tt const}_{{\tt u}_i}^{(1)})$ directly from ${\tt LDTr}_{{\tt A}'}$, a separating pair $(\rho_1, \rho_2)$ from Proposition 3.2 (*EPTCS* **207**, p. 6), and projections/constants constructed using ${\tt bx}_{\mathrm{end}}$ (arguments ordered to match ${\tt A}_0$).

Then by pure $\beta_1, \beta_2, \leftrightarrow_c$-reduction, ${\tt sel}_i\;{\tt s}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$ and ${\tt sel}_i\;{\tt s}_1 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt const}_{{\tt u}_i}^{(1)}$. Consequently, for *every* closed linear term ${\tt v}$ of type ${\tt B}$:
$${\tt sel}_i\;{\tt s}_0\;{\tt v} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt v} \qquad \text{and} \qquad {\tt sel}_i\;{\tt s}_1\;{\tt v} \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt bx}_{\tt B}\;{\tt v})\;{\tt u}_i \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_i.$$
By Lemma 0, ${\tt sel}_i$ is **poly-typable by the uncurried type ${\tt A} \to {\tt B} \to {\tt B}$** w.r.t. $\{({\tt s}_b, {\tt v}) : b \in \{0, 1\},\, {\tt v} \in \mathrm{Closed}({\tt B})\}$ (and **not** claimed to be poly-typable by ${\tt A} \to ({\tt B} \to {\tt B})$!).

Now define
$${\tt dec} := \mathtt{fn}\;z \Rightarrow \mathtt{let\ val}\;(e_0, \dots, e_{n-1}) = {\tt ind}\;z\;\mathtt{in}\;({\tt sel}_0\;e_0)\big(({\tt sel}_1\;e_1)\big(\cdots (({\tt sel}_{n-1}\;e_{n-1})\;{\tt u}_0)\cdots\big)\big).$$
This term is closed and strictly linear (every $e_i$ occurs once, and every ${\tt sel}_i\;e_i$ is immediately applied to an accumulator of type ${\tt B}$). For any $k \in \{0, \dots, n - 1\}$, feeding $({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}})$ reduces $e_k$ to ${\tt s}_1$ and every $e_i$ ($i \neq k$) to ${\tt s}_0$, so iterating from the inside out:
- layers $i > k$ reduce ${\tt sel}_i\;{\tt s}_0\;{\tt u}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_0$;
- layer $i = k$ reduces ${\tt sel}_k\;{\tt s}_1\;{\tt u}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_k$;
- layers $i < k$ reduce ${\tt sel}_i\;{\tt s}_0\;{\tt u}_k \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_k$.

Thus ${\tt dec}\;({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}}) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_k$ by **pure $\beta_1, \beta_2, \leftrightarrow_c$-steps**. Since $\vdash {\tt u}_k : {\tt B}$ (with principal type $\mathrm{PT}({\tt u}_k)$), **Lemma 0** establishes both unapplied typability of ${\tt dec}$ and exact principal typing $\mathrm{PT}({\tt dec}\;({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}})) = \mathrm{PT}({\tt u}_k)$ (generalizing ${\tt B}$). $\square$

---

**Theorem 1 ($n$-ary Strong Typed Böhm Theorem).**
For any quantifier-free linear types ${\tt A}$ and ${\tt B}$, any $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms ${\tt s}_0, \dots, {\tt s}_{n-1}$ of type ${\tt A}$, and any closed linear terms ${\tt u}_0, \dots, {\tt u}_{n-1}$ of type ${\tt B}$, there exists a closed linear term ${\tt t}$ poly-typable by ${\tt A} \to {\tt B}$ w.r.t. ${\tt s}_0, \dots, {\tt s}_{n-1}$ such that
$${\tt t}\;{\tt s}_k =_{\beta\eta\mathrm{c}} {\tt u}_k \qquad \text{for all } k \in \{0, \dots, n - 1\}.$$

*Proof.*
Set ${\tt t} := \mathtt{fn}\;x \Rightarrow {\tt dec}\;({\tt enc}\;x)$ using Lemma 2 (`enc`) and Lemma 3 (`dec`). For every $k \in \{0, \dots, n - 1\}$, pure $\beta_1, \beta_2, \leftrightarrow_c$-reduction yields
$${\tt t}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* {\tt dec}\;({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}}) \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}_k.$$
Since ${\tt u}_k$ is closed and typable at ${\tt B}$, **Lemma 0** (and its Consequence) directly implies both unapplied typability of ${\tt t}$ and that ${\tt t}\;{\tt s}_k$ is well-typed at ${\tt B}$ with exact principal type $\mathrm{PT}({\tt u}_k)$ for every $k \in \{0, \dots, n - 1\}$. $\square$

**Corollary 1 ($n$-Valued Copy / Duplicate Function).**
For any $r \ge 1$, setting ${\tt B} := {\tt A}^{\otimes r}$ and ${\tt u}_k := ({\tt s}_k, \dots, {\tt s}_k)$ in Theorem 1 yields a closed linear term ${\tt Copy}_n^{(r)}$ poly-typable by ${\tt A} \to {\tt A}^{\otimes r}$ w.r.t. ${\tt s}_0, \dots, {\tt s}_{n-1}$ such that ${\tt Copy}_n^{(r)}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt s}_k, \dots, {\tt s}_k)$ for all $0 \le k < n$.

---

**Theorem 2 ($n$-Valued Functional Completeness).**
Let ${\tt A}$ be any quantifier-free linear type having $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms ${\tt s}_0, \dots, {\tt s}_{n-1}$. Then ${\tt A}$ is **$n$-valued functionally complete** with respect to ${\tt s}_0, \dots, {\tt s}_{n-1}$: for every arity $k \ge 0$ and every function $f : \{0, \dots, n - 1\}^k \to \{0, \dots, n - 1\}$, there exists a closed linear $\lambda$-term ${\tt t}_f$ poly-typable by $\underbrace{{\tt A} \to \cdots \to {\tt A}}_{k} \to {\tt A}$ w.r.t. ${\tt s}_0, \dots, {\tt s}_{n-1}$ such that
$${\tt t}_f\;{\tt s}_{i_1} \cdots {\tt s}_{i_k} =_{\beta\eta\mathrm{c}} {\tt s}_{f(i_1, \dots, i_k)} \qquad \text{for all } (i_1, \dots, i_k) \in \{0, \dots, n - 1\}^k.$$

*Proof.*
- If $k = 0$, take ${\tt t}_f := {\tt s}_{f()}$ (closed term of type ${\tt A}$).
- If $k \ge 1$, let ${\tt enc}$ and $\vec{b}_0, \dots, \vec{b}_{n-1} \in \{0, 1\}^M$ be from Lemma 2, and let ${\tt dec}_{\tt A}$ be from Lemma 3 with ${\tt B} = {\tt A}$ and ${\tt u}_j = {\tt s}_j$ ($0 \le j < n$).
  For each output bit $p \in \{1, \dots, M\}$, define the $(kM)$-ary Boolean function $g_p : \{0, 1\}^{kM} \to \{0, 1\}$ by
  $$g_p(\vec{z}_1, \dots, \vec{z}_k) := \begin{cases} b_{f(i_1,\dots,i_k),\, p} & \text{if } \vec{z}_j = \vec{b}_{i_j} \text{ for all } 1 \le j \le k, \\ 0 & \text{otherwise.} \end{cases}$$
  (This is well-defined because $\vec{b}_0, \dots, \vec{b}_{n-1}$ are pairwise distinct.) Using the pure-$\beta_1\beta_2\mathrm{c}$ 2-valued gates from Section 1 (`not_2`, `and_2`, `or_2`, `dup_2`, and `const_{s_0}^{(kM)}` when $g_p \equiv 0$, matching Theorem 6.1, *EPTCS* **207**, p. 15), represent each $g_p$ by a closed linear term ${\tt G}_p$ such that ${\tt G}_p\;{\tt s}_{a_1} \cdots {\tt s}_{a_{kM}} \to_{\beta_1\beta_2\mathrm{c}}^* {\tt s}_{g_p(a_1, \dots, a_{kM})}$ for all $\vec{a} \in \{0, 1\}^{kM}$.

  Define ${\tt t}_f$ to:
  1. apply ${\tt enc}$ to each argument $x_1, \dots, x_k$ and unpack the resulting $kM$ Boolean coordinates $(z_1, \dots, z_{kM})$;
  2. duplicate each coordinate $z_r$ into $M$ copies using iterated ${\tt dup}_2$ (2-valued copy w.r.t. ${\tt s}_0, {\tt s}_1$, matching Corollary 5.3, *EPTCS* **207**, p. 10);
  3. apply ${\tt G}_p$ to the $p$-th bundle of $kM$ copies for each $p = 1, \dots, M$, packing the outputs into an $M$-tuple $(y_1, \dots, y_M)$;
  4. apply ${\tt dec}_{\tt A}$ to $(y_1, \dots, y_M)$.

  Every variable is used exactly once (so ${\tt t}_f$ is strictly linear). On any input $({\tt s}_{i_1}, \dots, {\tt s}_{i_k})$, pure $\beta_1, \beta_2, \leftrightarrow_c$-reduction yields:
  - Step 1: $(\vec{z}_1, \dots, \vec{z}_k) \to_{\beta_1\beta_2\mathrm{c}}^* (({\tt s}_{b_{i_1,1}}, \dots, {\tt s}_{b_{i_1,M}}), \dots, ({\tt s}_{b_{i_k,1}}, \dots, {\tt s}_{b_{i_k,M}}))$ (Lemma 2);
  - Step 2: $M$ copies of the $kM$ Boolean terms (each in $\{{\tt s}_0, {\tt s}_1\}$);
  - Step 3: $({\tt s}_{b_{f(i_1,\dots,i_k), 1}}, \dots, {\tt s}_{b_{f(i_1,\dots,i_k), M}})$;
  - Step 4: ${\tt s}_{f(i_1, \dots, i_k)}$ (Lemma 3).

  Because $\vdash {\tt s}_{f(i_1, \dots, i_k)} : {\tt A}$ and zero $\eta$-steps were used, **Lemma 0** (and its Consequence) immediately establishes both unapplied typability of ${\tt t}_f$ and poly-typability of ${\tt t}_f$ by ${\tt A} \to \cdots \to {\tt A} \to {\tt A}$ w.r.t. $\{({\tt s}_{i_1}, \dots, {\tt s}_{i_k})\}$ (with exact principal type $\mathrm{PT}({\tt s}_{f(i_1, \dots, i_k)})$ on every input!).

  This non-recursive circuit composition ${\tt dec}_{\tt A} \circ \vec{\tt G} \circ {\tt enc}^{\otimes k}$ avoids any uniform-typing obstruction across the $k - 1$ remaining arguments and works uniformly for every $k \ge 1$ and $n \ge 2$. $\square$

---

## Scope and Non-Claims

- **Proved:** Poly-typable $n$-ary Strong Typed Böhm Theorem (Theorem 1, plus $n$-valued `Copy` Corollary 1) and poly-typable $n$-valued functional completeness (Theorem 2) for all $n \ge 2$, all arities $k \ge 0$, and every quantifier-free IMLL / linear $\lambda$-calculus type ${\tt A}$ possessing $n$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms (matching *EPTCS* **207** Definition 4.1, p. 8, and Definition 6.1, p. 15).
- **Not claimed:** Uniform (single-type) instantiation across all inputs, Girard–Reynolds polymorphic System F typing, or optimal encoding size / circuit efficiency.
- **Verification & formalization:** [verify.py](verify.py) performs exact finite verification on concrete types (`A_3` for $n = 3, 4$, and the non-implicational tensor type `BHM * BHM` via `LDTr_Pair` for $n = 4$, including confirmation that `const_{True}^{(1)}` is untypable at `BHM -> BHM`). This is an **internally audited written proof**, **not** formalized in Lean 4 and **not** external peer review.

---

## References
- S. Matsuoka, *"Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus"*, *EPTCS* **207**:1–22, April 1, 2016 (`doi:10.4204/EPTCS.207.1`, `arXiv:1505.01326v2`).
- S. Matsuoka, *"Weak Typed Böhm Theorem on IMLL"*, `arXiv:cs/0410030v12` (preprint of *Annals of Pure and Applied Logic* **145**(1):37–90, 2007, `doi:10.1016/j.apal.2006.06.001`).
