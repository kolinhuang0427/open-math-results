# Proof that $\mathcal{Z}_{\mathrm{mc}}$ Does Not Have $\mathrm{EHomDef}(\mathrm{MSO})$ (arXiv:1306.0814)

We prove the conjecture stated in the Introduction of Claudia Carapelle, Alexander Kartzow, and Markus Lohrey, *Satisfiability of $\mathrm{CTL}^*$ with constraints* (`arXiv:1306.0814`, *CONCUR 2013*; extended journal version *JCSS* 82(5):826–855, 2016):

> **Definition (`EHomDef`).** Let $\mathcal{A}$ be an $\mathcal{S}$-structure and $\mathcal{L}$ a logic. Then $\mathcal{A}$ has $\mathrm{EHomDef}(\mathcal{L})$ if there is a computable function mapping each finite subsignature $\sigma \subseteq \mathcal{S}$ to an $\mathcal{L}$-sentence $\varphi_\sigma$ over $\sigma$ such that for every countable $\sigma$-structure $\mathcal{B}$,
> $$\mathcal{B} \to \mathcal{A} \iff \mathcal{B} \models \varphi_\sigma.$$
>
> **Conjecture (`arXiv:1306.0814`, Section 1).** $\mathcal{Z}_{\mathrm{mc}} = (\mathbb{Z}, <, =, (=_a)_{a \in \mathbb{Z}}, (\equiv_{a,b})_{0 \le a < b})$ does **not** have the property $\mathrm{EHomDef}(\mathrm{MSO})$.

In fact, we prove a strictly stronger statement: for the single-symbol finite subsignature $\sigma := \{<\}$ (and likewise for any finite subsignature $\sigma$ containing $<$, interpreting $=$ as identity and every unary predicate $=_a$ and $\equiv_{a,b}$ as $\emptyset$), there is **no** $\mathrm{MSO}(\sigma)$-sentence $\varphi$ at all (computable or not) such that $\mathcal{B} \to \mathcal{Z}_{\mathrm{mc}} \iff \mathcal{B} \models \varphi$ for every countable $\sigma$-structure $\mathcal{B}$.

*(Remark on syntax: we take standard $\mathrm{MSO}$ with built-in equality $=$, element variables $x_1, x_2, \dots$, unary set variables $X_1, X_2, \dots$, membership $x_i \in X_j$, and the relation symbols of the signature, with no extra built-in predicates. Every formula is inductively built from atomic formulas using $\neg, \vee, \wedge, \exists x, \exists X$ with quantifier rank $\mathrm{qr}$ counting nested first- and second-order quantifiers in the usual way.)*

---

## 1. Finite Number of Rank-$r$ MSO Hintikka Types

Fix the finite relational signature $\tau := \{E_{\mathrm{succ}}, \mathrm{first}, \mathrm{last}\}$, where $E_{\mathrm{succ}}$ is binary and $\mathrm{first}, \mathrm{last}$ are unary.

For a $\tau$-structure $\mathcal{M} = (M, E_{\mathrm{succ}}, \mathrm{first}, \mathrm{last})$, a tuple of elements $\bar{c} = (c_1, \dots, c_s) \in M^s$, and a tuple of subsets $\bar{U} = (U_1, \dots, U_t) \in \mathcal{P}(M)^t$ ($s, t \ge 0$), define the **rank-$r$ Hintikka type** $\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U})$ recursively on $r \ge 0$:

- **Rank $r = 0$:** $\mathrm{tp}_0(\mathcal{M}, \bar{c}, \bar{U})$ is the complete atomic type of $(\bar{c}, \bar{U})$ over $\tau$ — i.e., the Boolean table recording:
  - whether $c_i = c_j$ for all $1 \le i, j \le s$,
  - whether $(c_i, c_j) \in E_{\mathrm{succ}}$ for all $1 \le i, j \le s$,
  - whether $c_i \in \mathrm{first}$ and whether $c_i \in \mathrm{last}$ for all $1 \le i \le s$,
  - whether $c_i \in U_j$ for all $1 \le i \le s$ and $1 \le j \le t$.
- **Rank $r + 1$:** $\mathrm{tp}_{r+1}(\mathcal{M}, \bar{c}, \bar{U}) := \bigl(\mathrm{tp}_0(\mathcal{M}, \bar{c}, \bar{U}),\ \mathcal{E}_{r+1},\ \mathcal{S}_{r+1}\bigr)$, where
  $$\mathcal{E}_{r+1} := \{\mathrm{tp}_r(\mathcal{M}, \bar{c} \cdot c, \bar{U}) : c \in M\}, \qquad \mathcal{S}_{r+1} := \{\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U} \cdot U) : U \subseteq M\}.$$

*(Here $\bar{c} \cdot c$ denotes appending $c$ to $\bar{c}$, and $\bar{U} \cdot U$ appending $U$ to $\bar{U}$.)*

**Lemma 1 (Finiteness and monotonicity of Hintikka types).**
1. For every $r, s, t \ge 0$, the set $T(r, s, t)$ of all possible values of $\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U})$ (over all $\tau$-structures $\mathcal{M}$, $\bar{c} \in M^s$, $\bar{U} \in \mathcal{P}(M)^t$) is finite, with $|T(r, s, t)| \le H(r, s, t)$, where
   $$H(0, s, t) := 2^{2s^2 + 2s + st}, \qquad H(r+1, s, t) := H(0, s, t) \cdot 2^{H(r, s+1, t) + H(r, s, t+1)}.$$
2. If $\mathrm{tp}_{r+1}(\mathcal{M}, \bar{c}, \bar{U}) = \mathrm{tp}_{r+1}(\mathcal{N}, \bar{d}, \bar{W})$, then $\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U}) = \mathrm{tp}_r(\mathcal{N}, \bar{d}, \bar{W})$.

*Proof.*
(1) At $r = 0$, the Boolean table has at most $s^2 + s^2 + 2s + st = 2s^2 + 2s + st$ bits, giving $|T(0, s, t)| \le H(0, s, t)$. Assuming the bound at rank $r$, a value in $T(r+1, s, t)$ is a triple consisting of an element of $T(0, s, t)$, a subset of $T(r, s+1, t)$, and a subset of $T(r, s, t+1)$, giving $|T(r+1, s, t)| \le H(0, s, t) \cdot 2^{H(r, s+1, t)} \cdot 2^{H(r, s, t+1)} = H(r+1, s, t)$.

(2) Induction on $r$. For $r = 0$, $\mathrm{tp}_0$ is explicitly the first coordinate of $\mathrm{tp}_1$. For $r \ge 1$, suppose $\mathrm{tp}_{r+1}(\mathcal{M}, \bar{c}, \bar{U}) = \mathrm{tp}_{r+1}(\mathcal{N}, \bar{d}, \bar{W})$. Then their $\mathrm{tp}_0$ coordinates agree. Moreover, for any $c \in M$, $\mathrm{tp}_r(\mathcal{M}, \bar{c} \cdot c, \bar{U}) \in \mathcal{E}_{r+1}(\mathcal{M}, \bar{c}, \bar{U}) = \mathcal{E}_{r+1}(\mathcal{N}, \bar{d}, \bar{W})$, so there is $d \in N$ with $\mathrm{tp}_r(\mathcal{M}, \bar{c} \cdot c, \bar{U}) = \mathrm{tp}_r(\mathcal{N}, \bar{d} \cdot d, \bar{W})$; by the induction hypothesis, $\mathrm{tp}_{r-1}(\mathcal{M}, \bar{c} \cdot c, \bar{U}) = \mathrm{tp}_{r-1}(\mathcal{N}, \bar{d} \cdot d, \bar{W})$. The symmetric inclusion and the exact same argument for set extensions $\mathcal{S}_{r+1}, \mathcal{S}_r$ show $\mathrm{tp}_r(\mathcal{M}, \bar{c}, \bar{U}) = \mathrm{tp}_r(\mathcal{N}, \bar{d}, \bar{W})$. $\square$

---

## 2. Two Countable $\{<\}$-Structures Separated by Homomorphism to $(\mathbb{Z}, <)$

Fix any integer $r \ge 0$. For each integer $n \ge 2$, define the finite $\tau$-structure
$$P_n := \bigl(\{1, \dots, n\},\ E_{\mathrm{succ}}^{(n)},\ \{1\},\ \{n\}\bigr), \qquad E_{\mathrm{succ}}^{(n)} := \{(t, t + 1) : 1 \le t < n\}.$$
Note that because $n \ge 2$, the unique element $1 \in \mathrm{first}(P_n)$ and the unique element $n \in \mathrm{last}(P_n)$ are distinct.

By Lemma 1(1), the set of values $\{\mathrm{tp}_r(P_n, (), ()) : n \ge 2\} \subseteq T(r, 0, 0)$ is finite. By the infinite pigeonhole principle, there exists an infinite strictly increasing sequence of integers
$$2 \le m_1 < m_2 < m_3 < \cdots$$
such that
$$\mathrm{tp}_r(P_{m_j}, (), ()) = \mathrm{tp}_r(P_{m_1}, (), ()) \qquad \text{for all } j \ge 1.$$

Fix two distinct pole vertices $a, b$, and for each $j \ge 1$ let $P_{m_1}^{(j)}$ be a fresh copy of $P_{m_1}$ and $Q_j$ be a fresh copy of $P_{m_j}$ (all pairwise disjoint and disjoint from $\{a, b\}$). Define two countable $\sigma$-structures ($\sigma = \{<\}$):

- **$\mathcal{G}_{\mathrm{bdd}} = (V_{\mathrm{bdd}}, E_{<,\mathrm{bdd}})$:**
  $$V_{\mathrm{bdd}} := \{a, b\} \sqcup \bigsqcup_{j=1}^\infty V(P_{m_1}^{(j)}),$$
  $$E_{<,\mathrm{bdd}} := \bigsqcup_{j=1}^\infty \Bigl( E_{\mathrm{succ}}(P_{m_1}^{(j)}) \cup \bigl\{(a, \mathrm{first}(P_{m_1}^{(j)})),\ (\mathrm{last}(P_{m_1}^{(j)}), b)\bigr\} \Bigr).$$

- **$\mathcal{G}_{\mathrm{unb}} = (V_{\mathrm{unb}}, E_{<,\mathrm{unb}})$:**
  $$V_{\mathrm{unb}} := \{a, b\} \sqcup \bigsqcup_{j=1}^\infty V(Q_j),$$
  $$E_{<,\mathrm{unb}} := \bigsqcup_{j=1}^\infty \Bigl( E_{\mathrm{succ}}(Q_j) \cup \bigl\{(a, \mathrm{first}(Q_j)),\ (\mathrm{last}(Q_j), b)\bigr\} \Bigr).$$

(If $\sigma$ also includes $=$ and any finite collections of predicates $=_c$ and $\equiv_{c,d}$, interpret $I(=)$ as the identity relation and every $I(=_c)$ and $I(\equiv_{c,d})$ as $\emptyset$ in both structures.)

**Lemma 2 (Homomorphism separation).** Both $\mathcal{G}_{\mathrm{bdd}}$ and $\mathcal{G}_{\mathrm{unb}}$ are countably infinite, and:
1. $\mathcal{G}_{\mathrm{bdd}} \to \mathcal{Z}_{\mathrm{mc}}$.
2. $\mathcal{G}_{\mathrm{unb}} \not\to \mathcal{Z}_{\mathrm{mc}}$.

*Proof.* Countability is immediate since each vertex set is $\{a, b\}$ union a countable disjoint union of finite sets.
1. Define $h : V_{\mathrm{bdd}} \to \mathbb{Z}$ by $h(a) := 0$, $h(b) := m_1 + 1$, and $h(v_{j,t}) := t$ for the $t$-th vertex ($1 \le t \le m_1$) of $P_{m_1}^{(j)}$. Every edge $(u, v) \in E_{<,\mathrm{bdd}}$ satisfies $h(u) < h(v)$: $(0, 1)$, $(t, t+1)$ for $1 \le t < m_1$, and $(m_1, m_1 + 1)$. (If $=$ is in $\sigma$, $h$ preserves identity trivially; empty unary predicates are preserved vacuously.)
2. Suppose $h : V_{\mathrm{unb}} \to \mathbb{Z}$ were a homomorphism. For every $j \ge 1$, the directed path $a \to w_{j,1} \to w_{j,2} \to \cdots \to w_{j,m_j} \to b$ in $\mathcal{G}_{\mathrm{unb}}$ yields the strict chain of integers
   $$h(a) < h(w_{j,1}) < h(w_{j,2}) < \cdots < h(w_{j,m_j}) < h(b),$$
   so $h(b) - h(a) \ge m_j + 1$. Since $m_1 < m_2 < \cdots$ is unbounded, no integer $h(b) - h(a)$ satisfies this for all $j \ge 1$, a contradiction. $\square$

---

## 3. Rank-$r$ MSO Indistinguishability

For two $\sigma$-structures $\mathcal{G}, \mathcal{H}$, tuples $\bar{c} = (c_1, \dots, c_s) \in V(\mathcal{G})^s$, $\bar{d} = (d_1, \dots, d_s) \in V(\mathcal{H})^s$, and set tuples $\bar{X} = (X_1, \dots, X_t) \in \mathcal{P}(V(\mathcal{G}))^t$, $\bar{Y} = (Y_1, \dots, Y_t) \in \mathcal{P}(V(\mathcal{H}))^t$, define the $k$-round MSO Ehrenfeucht–Fraïssé winning predicate $\mathrm{Win}_k(\mathcal{G}, \bar{c}, \bar{X};\, \mathcal{H}, \bar{d}, \bar{Y})$ recursively on $k \ge 0$:

- **$k = 0$:** For all $1 \le i, i' \le s$ and $1 \le \ell \le t$: (i) $c_i = c_{i'} \iff d_i = d_{i'}$, (ii) $(c_i, c_{i'}) \in E_<^{\mathcal{G}} \iff (d_i, d_{i'}) \in E_<^{\mathcal{H}}$, and (iii) $c_i \in X_\ell \iff d_i \in Y_\ell$ (plus empty unary predicates trivially match if included in $\sigma$).
- **$k + 1$:** All four move conditions hold:
  1. $\forall c \in V(\mathcal{G})\ \exists d \in V(\mathcal{H}): \mathrm{Win}_k(\mathcal{G}, \bar{c} \cdot c, \bar{X};\, \mathcal{H}, \bar{d} \cdot d, \bar{Y})$;
  2. $\forall d \in V(\mathcal{H})\ \exists c \in V(\mathcal{G}): \mathrm{Win}_k(\mathcal{G}, \bar{c} \cdot c, \bar{X};\, \mathcal{H}, \bar{d} \cdot d, \bar{Y})$;
  3. $\forall X \subseteq V(\mathcal{G})\ \exists Y \subseteq V(\mathcal{H}): \mathrm{Win}_k(\mathcal{G}, \bar{c}, \bar{X} \cdot X;\, \mathcal{H}, \bar{d}, \bar{Y} \cdot Y)$;
  4. $\forall Y \subseteq V(\mathcal{H})\ \exists X \subseteq V(\mathcal{G}): \mathrm{Win}_k(\mathcal{G}, \bar{c}, \bar{X} \cdot X;\, \mathcal{H}, \bar{d}, \bar{Y} \cdot Y)$.

**Lemma 3 (Soundness for MSO formulas).** If $\mathrm{Win}_k(\mathcal{G}, \bar{c}, \bar{X};\, \mathcal{H}, \bar{d}, \bar{Y})$ holds, then for every $\mathrm{MSO}(\sigma)$-formula $\psi(x_1, \dots, x_s, X_1, \dots, X_t)$ of quantifier rank $\mathrm{qr}(\psi) \le k$,
$$\mathcal{G} \models \psi(\bar{c}, \bar{X}) \iff \mathcal{H} \models \psi(\bar{d}, \bar{Y}).$$

*Proof.* Immediate induction on the structure of $\psi$ (with $k$ matching $\mathrm{qr}(\psi)$): the base case of atomic formulas is the definition of $\mathrm{Win}_0$; Boolean connectives $\neg, \vee, \wedge$ preserve equivalence; for $\psi = \exists x_{s+1}\,\chi$ with $\mathrm{qr}(\chi) \le k - 1$, conditions (1)–(2) and the induction hypothesis give equivalence; for $\psi = \exists X_{t+1}\,\chi$ with $\mathrm{qr}(\chi) \le k - 1$, conditions (3)–(4) and the induction hypothesis give equivalence. $\square$

**Proposition 4.** $\mathrm{Win}_r(\mathcal{G}_{\mathrm{bdd}}, (), ();\, \mathcal{G}_{\mathrm{unb}}, (), ())$ holds.

*Proof.* We prove the stronger claim: for every $k \in \{0, \dots, r\}$, every $s, t \ge 0$, every $\bar{c} = (c_1, \dots, c_s) \in V_{\mathrm{bdd}}^s$, $\bar{d} = (d_1, \dots, d_s) \in V_{\mathrm{unb}}^s$, $\bar{X} = (X_1, \dots, X_t) \in \mathcal{P}(V_{\mathrm{bdd}})^t$, and $\bar{Y} = (Y_1, \dots, Y_t) \in \mathcal{P}(V_{\mathrm{unb}})^t$, if the invariant $I(k)$ holds, then $\mathrm{Win}_k(\mathcal{G}_{\mathrm{bdd}}, \bar{c}, \bar{X};\, \mathcal{G}_{\mathrm{unb}}, \bar{d}, \bar{Y})$ holds.

Here $I(k)$ consists of three conditions:
1. For every $1 \le i \le s$: ($c_i = a \iff d_i = a$), ($c_i = b \iff d_i = b$), and for every $j \ge 1$, ($c_i \in V(P_{m_1}^{(j)}) \iff d_i \in V(Q_j)$).
2. For every $1 \le \ell \le t$: ($a \in X_\ell \iff a \in Y_\ell$) and ($b \in X_\ell \iff b \in Y_\ell$).
3. For every $j \ge 1$, letting $i_1 < \cdots < i_{s_j}$ be the indices with $c_{i_q} \in V(P_{m_1}^{(j)})$ (equivalently $d_{i_q} \in V(Q_j)$ by (1)),
   $$\mathrm{tp}_k\bigl(P_{m_1}^{(j)},\, (c_{i_1}, \dots, c_{i_{s_j}}),\, (X_\ell \cap V(P_{m_1}^{(j)}))_{\ell=1}^t\bigr) = \mathrm{tp}_k\bigl(Q_j,\, (d_{i_1}, \dots, d_{i_{s_j}}),\, (Y_\ell \cap V(Q_j))_{\ell=1}^t\bigr).$$

We prove $I(k) \implies \mathrm{Win}_k$ by induction on $k = 0, 1, \dots, r$.

- **Base case $k = 0$:** Assume $I(0)$. Fix any $1 \le i, i' \le s$ and $1 \le \ell \le t$.
  - *Equality:* If $c_i \in \{a, b\}$, then $I(0)(1)$ forces $c_i = c_{i'} \iff d_i = d_{i'}$. If $c_i \in V(P_{m_1}^{(j)})$ and $c_{i'} \in V(P_{m_1}^{(j')})$ with $j \neq j'$, then $d_i \in V(Q_j)$ and $d_{i'} \in V(Q_{j'})$ with $j \neq j'$, so both $c_i = c_{i'}$ and $d_i = d_{i'}$ are false. If both lie in component $j$, then $I(0)(3)$ says their rank-$0$ types agree, so $c_i = c_{i'} \iff d_i = d_{i'}$.
  - *Membership:* If $c_i = a$ (resp. $b$), then $d_i = a$ (resp. $b$), and $I(0)(2)$ gives $c_i \in X_\ell \iff d_i \in Y_\ell$. If $c_i \in V(P_{m_1}^{(j)})$, then $d_i \in V(Q_j)$, and $I(0)(3)$ gives $c_i \in X_\ell \cap V(P_{m_1}^{(j)}) \iff d_i \in Y_\ell \cap V(Q_j)$.
  - *Edge $E_<$:* By definition of $E_{<,\mathrm{bdd}}$ and $E_{<,\mathrm{unb}}$, a pair $(u, v)$ is an edge in $\mathcal{G}_{\mathrm{bdd}}$ (resp. $\mathcal{G}_{\mathrm{unb}}$) precisely in one of three mutually exclusive cases:
    - $u = a$ and $v \in \mathrm{first}(P_{m_1}^{(j)})$ (resp. $v \in \mathrm{first}(Q_j)$) for some $j \ge 1$;
    - $u \in \mathrm{last}(P_{m_1}^{(j)})$ (resp. $u \in \mathrm{last}(Q_j)$) for some $j \ge 1$ and $v = b$;
    - $u, v$ belong to the same component $j$ and $(u, v) \in E_{\mathrm{succ}}$.

    By $I(0)(1)$, $(c_i, c_{i'})$ and $(d_i, d_{i'})$ fall into the exact same case (or both into none, e.g., $(a, b)$, $(b, a)$, $(a, a)$, $(b, b)$, $(v, a)$, $(b, v)$, or cross-component pairs). Within each of the three cases, $I(0)(3)$ preserves $\mathrm{first}$, $\mathrm{last}$, and $E_{\mathrm{succ}}$, so $(c_i, c_{i'}) \in E_{<,\mathrm{bdd}} \iff (d_i, d_{i'}) \in E_{<,\mathrm{unb}}$.

  Thus $\mathrm{Win}_0$ holds.

- **Inductive step ($k \to k + 1$):** Assume $I(k + 1)$. We verify the four move conditions:
  1. Given $c \in V_{\mathrm{bdd}}$:
     - If $c = a$, set $d := a$; if $c = b$, set $d := b$. Conditions (1)–(2) hold, and for every $j \ge 1$ the component tuples are unchanged so their rank-$k$ types agree by Lemma 1(2). Thus $I(k)$ holds.
     - If $c \in V(P_{m_1}^{(j_0)})$ for a unique $j_0 \ge 1$, then by $I(k+1)(3)$ at component $j_0$, the element-extension sets $\mathcal{E}_{k+1}$ of the two $j_0$-th components are equal, so there exists $d \in V(Q_{j_0})$ matching the rank-$k$ type of component $j_0$ after appending $c$ and $d$. For all $j \neq j_0$, the component tuples are unchanged, so their rank-$k$ types agree by Lemma 1(2). Thus $I(k)$ holds.
  2. Given $d \in V_{\mathrm{unb}}$: completely symmetric to (1).
  3. Given $X \subseteq V_{\mathrm{bdd}}$: define $Y \subseteq V_{\mathrm{unb}}$ by setting $a \in Y \iff a \in X$, $b \in Y \iff b \in X$, and for each $j \ge 1$ choosing $Y^{(j)} \subseteq V(Q_j)$ such that the rank-$k$ type of component $j$ matches after appending $X \cap V(P_{m_1}^{(j)})$ and $Y^{(j)}$ (such $Y^{(j)}$ exists because the set-extension sets $\mathcal{S}_{k+1}$ agree by $I(k+1)(3)$; moreover, taking the lexicographically least such subset of $V(Q_j) = \{1, \dots, m_j\}$ makes the choice canonical without using the Axiom of Choice). Setting $Y := (Y \cap \{a, b\}) \sqcup \bigsqcup_{j=1}^\infty Y^{(j)}$ satisfies $I(k)$.
  4. Given $Y \subseteq V_{\mathrm{unb}}$: completely symmetric to (3) (choosing the lexicographically least matching subset of $V(P_{m_1}^{(j)}) = \{1, \dots, m_1\}$ on each component $j$).

  By the induction hypothesis, $\mathrm{Win}_k$ holds in every case, so $\mathrm{Win}_{k+1}$ holds.

Finally, for $k = r$ and empty tuples ($s = t = 0$), $I(r)(1)$–$(2)$ hold vacuously and $I(r)(3)$ holds by the choice of sequence $\mathrm{tp}_r(P_{m_1}, (), ()) = \mathrm{tp}_r(P_{m_j}, (), ())$ for all $j \ge 1$. Hence $\mathrm{Win}_r(\mathcal{G}_{\mathrm{bdd}}, (), ();\, \mathcal{G}_{\mathrm{unb}}, (), ())$ holds. $\square$

---

## 4. Conclusion

Suppose for contradiction that $\mathcal{Z}_{\mathrm{mc}}$ has $\mathrm{EHomDef}(\mathrm{MSO})$. Taking the finite subsignature $\sigma := \{<\}$ (or any finite subsignature of $\mathcal{Z}_{\mathrm{mc}}$ containing $<$), there exists an $\mathrm{MSO}(\sigma)$-sentence $\varphi$, of some quantifier rank $r \ge 0$, such that $\mathcal{B} \to \mathcal{Z}_{\mathrm{mc}} \iff \mathcal{B} \models \varphi$ for every countable $\sigma$-structure $\mathcal{B}$.

Applying Sections 2–3 to this $r$ yields two countable $\sigma$-structures $\mathcal{G}_{\mathrm{bdd}}$ and $\mathcal{G}_{\mathrm{unb}}$ such that:
- $\mathcal{G}_{\mathrm{bdd}} \to \mathcal{Z}_{\mathrm{mc}}$ and $\mathcal{G}_{\mathrm{unb}} \not\to \mathcal{Z}_{\mathrm{mc}}$ (Lemma 2), hence $\mathcal{G}_{\mathrm{bdd}} \models \varphi$ and $\mathcal{G}_{\mathrm{unb}} \not\models \varphi$;
- $\mathrm{Win}_r(\mathcal{G}_{\mathrm{bdd}}, (), ();\, \mathcal{G}_{\mathrm{unb}}, (), ())$ holds (Proposition 4), hence $\mathcal{G}_{\mathrm{bdd}} \models \varphi \iff \mathcal{G}_{\mathrm{unb}} \models \varphi$ (Lemma 3).

Contradiction. Therefore $\mathcal{Z}_{\mathrm{mc}}$ does **not** have $\mathrm{EHomDef}(\mathrm{MSO})$. $\blacksquare$
