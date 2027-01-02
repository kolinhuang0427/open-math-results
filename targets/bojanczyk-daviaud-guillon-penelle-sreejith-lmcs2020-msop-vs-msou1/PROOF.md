# Proof That $\mathsf{MSO}+\mathsf{P}$ Is Strictly More Expressive Than $\mathsf{MSO}+\mathsf{U}_1$ and $\mathsf{MSO}+\mathsf{U}$

**Target:** Section 4 open problem (p. `12:13`) of Mikołaj Bojańczyk, Laure Daviaud, Bruno Guillon, Vincent Penelle, and A. V. Sreejith, *Undecidability of a weak version of $\mathsf{MSO}+\mathsf{U}$*, *Logical Methods in Computer Science* **16**(1) (2020), pp. `12:1–12:15`, `doi:10.23638/LMCS-16(1:12)2020`.

**Verdict:** **No** ($\mathsf{MSO}+\mathsf{P}$ is strictly more expressive than $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, and $\mathsf{MSO}+\mathsf{U}$ on $\omega$-words).

---

## 1. Setup and Main Theorem

Fix the binary alphabet $\Sigma = \{a, b\}$. An $\omega$-word $w = w_0 w_1 w_2 \cdots \in \Sigma^\omega$ is viewed as a relational structure on domain $\mathbb{N} = \{0, 1, 2, \dots\}$ with the strict linear order $<$, the unary letter predicates $a(x)$ and $b(x)$ (partitioning $\mathbb{N}$), and optionally the successor relation $S(x, y)$ meaning $y = x + 1$. Note that $S(x, y)$ is first-order definable from $<$ by $x < y \wedge \neg\exists z\,(x < z \wedge z < y)$, and $\min(x)$ (i.e., $x = 0$) by $\neg\exists z\,(z < x)$.

We consider the combined logic $\mathcal{L} = \mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ over $\Sigma^\omega$, built from:
- atomic formulas $x = y$, $x < y$, $S(x, y)$, $a(x)$, $b(x)$, $x \in X$, $X \subseteq Y$, $X = Y$, $\mathsf{U}_1(X)$, and $\mathsf{U}_2(X, Y)$;
- Boolean connectives $\neg, \wedge, \vee$ (with $\to, \leftrightarrow$ as abbreviations);
- first-order quantifiers $\exists x, \forall x$ ranging over $\mathbb{N}$;
- monadic second-order quantifiers $\exists X, \forall X$ ranging over all subsets of $\mathbb{N}$;
- the unbounding quantifier $\mathsf{U}X\,\psi$, true iff for every $K \in \mathbb{N}$ there exists a finite set $X \subseteq \mathbb{N}$ with $|X| \ge K$ such that $\psi$ holds.

The semantics of $\mathsf{U}_1$ and $\mathsf{U}_2$ follow the paper verbatim (pp. `12:2`, `12:4`, `12:14`):
- $\mathsf{U}_1(X)$ holds iff for every $k \in \mathbb{N}$ there exist two consecutive elements $x < y$ of $X$ (meaning $x, y \in X$ and no $z \in X$ satisfies $x < z < y$) with $y - x \ge k$. In particular, $\mathsf{U}_1(X)$ is false whenever $X$ is finite.
- $\mathsf{U}_2(R, I)$ holds iff $R \cap I = \emptyset$, $R$ is infinite, and the sequence $\mathbf{f}_{R,I}$ whose $m$-th entry ($m \ge 1$) is the number of elements of $I$ strictly between the $m$-th and $(m+1)$-th elements of $R$ is unbounded.

Notice that any alternative shorthand such as $\mathsf{U}_1(\theta(x))$ (for a formula $\theta$ with one free first-order variable) is equivalent to $\exists X\,(\forall x\,(x \in X \leftrightarrow \theta(x)) \wedge \mathsf{U}_1(X))$ and hence lies inside $\mathcal{L}$; similarly $\mathsf{U}_2(\theta_1, \theta_2)$ and $\mathsf{U}$ over finite intervals lie inside $\mathcal{L}$.

Define the quantifier depth $\mathrm{qd}(\psi)$ recursively by: $\mathrm{qd}(\alpha) = 0$ for every atomic formula $\alpha$; $\mathrm{qd}(\neg \psi) = \mathrm{qd}(\psi)$; $\mathrm{qd}(\psi_1 \wedge \psi_2) = \mathrm{qd}(\psi_1 \vee \psi_2) = \max(\mathrm{qd}(\psi_1), \mathrm{qd}(\psi_2))$; and $\mathrm{qd}(Q v\,\psi) = 1 + \mathrm{qd}(\psi)$ for every quantifier $Q \in \{\exists, \forall, \mathsf{U}\}$ binding a first-order or second-order variable $v$.

Define the language
$$L_{\mathrm{UP}} = \{ w \in \{a, b\}^\omega \mid \{i \in \mathbb{N} : w_i = a\} \text{ is ultimately periodic} \}.$$
Recall that $X \subseteq \mathbb{N}$ is *ultimately periodic* if there exist $N_0 \in \mathbb{N}$ and a positive integer $P \ge 1$ such that for all $x \ge N_0$, $x \in X \iff x + P \in X$.

**Theorem 1.** The language $L_{\mathrm{UP}} \subseteq \{a, b\}^\omega$ is definable in $\mathsf{MSO}+\mathsf{P}$, and is **not** definable by any sentence of $\mathcal{L} = \mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ (hence not in $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, or $\mathsf{MSO}+\mathsf{U}$). Consequently, $\mathsf{MSO}+\mathsf{P}$ is strictly more expressive than $\mathsf{MSO}+\mathsf{U}_1$ (and than $\mathsf{MSO}+\mathsf{U}$) on $\omega$-words, and the quantifier $\mathsf{P}$ is not expressible in $\mathsf{MSO}+\mathsf{U}_1$.

*(Note: Since $\mathcal{L}$ directly contains $\mathsf{U}$, $\mathsf{U}_1$, and $\mathsf{U}_2$ simultaneously, non-definability of $L_{\mathrm{UP}}$ in $\mathsf{MSO}+\mathsf{U}$, $\mathsf{MSO}+\mathsf{U}_1$, and $\mathsf{MSO}+\mathsf{U}_2$ — and strictness over $\mathsf{MSO}+\mathsf{U}_1$ — do not depend on Theorem 1.3 or Lemma 2.2; strictness over $\mathsf{MSO}+\mathsf{U}$ and $\mathsf{MSO}+\mathsf{U}_2$ uses Theorem 1.3 and Lemma 2.2 as noted in Section 5.)*

---

## 2. Finite-Order $\mathsf{MSO}$ Periodicity (Lemma 1)

For finite nonempty words $u, v \in \Sigma^+$, viewed as finite relational structures over $\{<, a, b\}$ (with domain $\{0, \dots, |u|-1\}$ and $\{0, \dots, |v|-1\}$), together with optional tuples of distinguished elements $\vec{x} = (x_1, \dots, x_s)$ and extra unary predicates $\vec{X} = (X_1, \dots, X_t)$, define the $m$-round $\mathsf{MSO}$ Ehrenfeucht–Fraïssé equivalence $(u, \vec{x}, \vec{X}) \equiv^{\mathrm{MSO}}_m (v, \vec{y}, \vec{Y})$ recursively on $m \ge 0$:
- **$m = 0$:** For all $j, j' \in \{1, \dots, s\}$ and $\ell \in \{1, \dots, t\}$: $x_j = x_{j'} \iff y_j = y_{j'}$; $x_j < x_{j'} \iff y_j < y_{j'}$; $a(x_j) \iff a(y_j)$; $b(x_j) \iff b(y_j)$; and $x_j \in X_\ell \iff y_j \in Y_\ell$.
- **$m + 1$:** Both of the following hold:
  1. *(FO forth/back)* For every $x \in u$ there exists $y \in v$ with $(u, \vec{x}, x, \vec{X}) \equiv^{\mathrm{MSO}}_m (v, \vec{y}, y, \vec{Y})$, and symmetrically for every $y \in v$ there exists $x \in u$.
  2. *(SO forth/back)* For every $X \subseteq u$ there exists $Y \subseteq v$ with $(u, \vec{x}, \vec{X}, X) \equiv^{\mathrm{MSO}}_m (v, \vec{y}, \vec{Y}, Y)$, and symmetrically for every $Y \subseteq v$ there exists $X \subseteq u$.

It follows immediately by induction on $m$ that $\equiv^{\mathrm{MSO}}_m$ is an equivalence relation, that $\equiv^{\mathrm{MSO}}_{m+1}$ refines $\equiv^{\mathrm{MSO}}_m$, and that for any $m \ge 1$, $(u, \vec{x}, \vec{X}) \equiv^{\mathrm{MSO}}_m (v, \vec{y}, \vec{Y})$ preserves every $\mathsf{MSO}$ formula of quantifier depth at most $m$ over the parameters $(\vec{x}, \vec{X})$ (including derived depth-$1$ relations). In particular, for $m \ge 1$:
- $X_\ell = \emptyset \iff Y_\ell = \emptyset$ (via one FO move testing whether some element lies in $X_\ell$);
- $X_\ell \subseteq X_{\ell'} \iff Y_\ell \subseteq Y_{\ell'}$ (via one FO move testing whether some element lies in $X_\ell \setminus X_{\ell'}$);
- $X_\ell \cap X_{\ell'} = \emptyset \iff Y_\ell \cap Y_{\ell'} = \emptyset$ (via one FO move testing whether some element lies in $X_\ell \cap X_{\ell'}$);
- $x_j = \min(u) \iff y_j = \min(v)$ and $x_j = \max(u) \iff y_j = \max(v)$ (via one FO move testing for a strictly smaller or strictly larger element);
- $x_j = x_{j'} + 1 \iff y_j = y_{j'} + 1$ (since $x_j < x_{j'}$ or $x_j = x_{j'}$ is caught at $m = 0$, and if $x_{j'} < x_j$, one FO move tests whether some element $z$ satisfies $x_{j'} < z < x_j$).

**Lemma 1.** For every integer $m \ge 0$, there exist integers $p \ge 1$ and $q \ge 1$ such that $a b^p \equiv^{\mathrm{MSO}}_m a b^{p+q}$ (with $s = t = 0$).

*Proof.* We establish two elementary properties of $\equiv^{\mathrm{MSO}}_m$.

1. **Finite index.** Let $T(m, s, t)$ be an upper bound on the number of $\equiv^{\mathrm{MSO}}_m$-equivalence classes of structures $(u, \vec{x}, \vec{X})$ with $u \in \Sigma^+$, $|\vec{x}| = s$, and $|\vec{X}| = t$. Define recursively:
   $$T(0, s, t) = 2^{2s^2 + s(t+2)}, \qquad T(m+1, s, t) = 2^{T(m, s+1, t)} \cdot 2^{T(m, s, t+1)}.$$
   For $m = 0$, the class of $(u, \vec{x}, \vec{X})$ is completely determined by the truth values of the $s^2$ equalities $x_j = x_{j'}$, the $s^2$ strict inequalities $x_j < x_{j'}$, and the $s(t+2)$ unary memberships among $a, b, X_1, \dots, X_t$, so there are at most $T(0, s, t)$ classes. For $m + 1$, the class of $(u, \vec{x}, \vec{X})$ is completely determined by the set of $m$-round classes reachable via one FO extension $(u, \vec{x}, x, \vec{X})$ (a subset of at most $T(m, s+1, t)$ classes) together with the set of $m$-round classes reachable via one SO extension $(u, \vec{x}, \vec{X}, X)$ (a subset of at most $T(m, s, t+1)$ classes). Since the sets of reachable classes match iff both forth and back conditions hold, there are at most $T(m+1, s, t)$ classes. In particular, $T(m, 0, 0)$ is finite for every $m \ge 0$.

2. **Concatenation congruence.** For all $u, v, u', v' \in \Sigma^+$ and all $m \ge 0$, if $u \equiv^{\mathrm{MSO}}_m v$ and $u' \equiv^{\mathrm{MSO}}_m v'$ (even with disjoint tuples of distinguished elements $(\vec{x}_1, \vec{x}_2)$ in $u, u'$ matched to $(\vec{y}_1, \vec{y}_2)$ in $v, v'$, and restricted unary predicates $\vec{X} \cap u$ matched to $\vec{Y} \cap v$ and $\vec{X} \cap u'$ matched to $\vec{Y} \cap v'$), then
   $$(u u', \vec{x}_1 \vec{x}_2, \vec{X}) \equiv^{\mathrm{MSO}}_m (v v', \vec{y}_1 \vec{y}_2, \vec{Y}).$$
   We verify this by induction on $m$. For $m = 0$: equality and order between an element in the left factor and an element in the right factor are determined solely by factor membership (distinct, left $<$ right), while all atoms within the same factor and all unary atoms hold by hypothesis. For $m + 1$: on an FO move $x$ in $u u'$ (say in the left factor $u$; the right factor and the symmetric move in $v v'$ are identical), pick $y \in v$ via the $(m+1)$-round hypothesis on $(u, v)$, keeping the right factor unchanged (since $\equiv^{\mathrm{MSO}}_{m+1}$ refines $\equiv^{\mathrm{MSO}}_m$); on an SO move $X \subseteq u u'$, restrict to $X_1 = X \cap u$ and $X_2 = X \cap u'$, obtain responses $Y_1 \subseteq v$ and $Y_2 \subseteq v'$ independently via the $(m+1)$-round hypotheses on $(u, v)$ and $(u', v')$, and set $Y = Y_1 \cup Y_2$. In both cases the induction hypothesis at $m$ applies.

Applying (1) with $s = t = 0$ to the infinite sequence $b^1, b^2, b^3, \dots$ yields integers $1 \le p < p'$ with $b^p \equiv^{\mathrm{MSO}}_m b^{p'}$. Setting $q = p' - p \ge 1$ and applying (2) to $a \equiv^{\mathrm{MSO}}_m a$ and $b^p \equiv^{\mathrm{MSO}}_m b^{p+q}$ gives $a b^p \equiv^{\mathrm{MSO}}_m a b^{p+q}$. $\square$

---

## 3. Non-Ultimately-Periodic Witness Word (Lemma 2)

Fix integers $p \ge 1$ and $q \ge 1$, and let $S = \{k^2 : k \ge 1\}$. Define two $\omega$-words over $\{a, b\}$ as infinite concatenations of blocks $u_i, u'_i$ ($i \ge 1$):
$$w = u_1 u_2 u_3 \cdots, \quad u_i = a b^p; \qquad w' = u'_1 u'_2 u'_3 \cdots, \quad u'_i = a b^{p+q} \text{ if } i \in S, \;\text{ and }\; u'_i = a b^p \text{ if } i \notin S.$$
Let $I_i \subseteq \mathbb{N}$ (resp. $I'_i \subseteq \mathbb{N}$) be the contiguous interval of positions occupied by block $u_i$ in $w$ (resp. block $u'_i$ in $w'$), and write $a_{i-1} = \min(I'_i)$ for the starting index of $u'_i$ (so $a_0 = 0$, $a_i = a_{i-1} + |I'_i|$, and $|I'_i| = p + q + 1$ if $i \in S$ and $p + 1$ if $i \notin S$). Notice that the $a$-positions of $w$ are $\{m(p+1) : m \ge 0\}$ and the $a$-positions of $w'$ are $A(w') = \{a_0, a_1, a_2, \dots\}$.

**Lemma 2.** $w \in L_{\mathrm{UP}}$ and $w' \notin L_{\mathrm{UP}}$.

*Proof.* For $w$, we have $x \in A(w) \iff x + (p + 1) \in A(w)$ for all $x \ge 0$, so $A(w)$ is periodic with period $p + 1$ and $w \in L_{\mathrm{UP}}$.

Suppose for contradiction that $A(w')$ is ultimately periodic: there exist $N_0 \in \mathbb{N}$ and $P \ge 1$ such that for all $x \ge N_0$, $x \in A(w') \iff x + P \in A(w')$. Because $a_m \ge m$ for all $m \ge 0$ and $p + 1 \ge 2$, we can choose an integer $k \ge 1$ satisfying both
$$s := a_{k^2} \ge N_0 \qquad \text{and} \qquad 2k(p + 1) \ge P + p + q + 1.$$
For every integer $i$ with $k^2 + 1 \le i \le (k+1)^2 - 1$, we have $k^2 < i < (k+1)^2$, so $i \notin S$ and $|I'_i| = p + 1$, meaning $u'_i = a b^p$. There are exactly $(k+1)^2 - 1 - k^2 = 2k$ such blocks, occupying the interval $[s, y)$ where $y := a_{(k+1)^2 - 1} = s + 2k(p + 1)$.

Since $(k+1)^2 \in S$, block $u'_{(k+1)^2} = a b^{p+q}$ begins at position $y$. Hence $y \in A(w')$ and $y + j \notin A(w')$ for every $j \in \{1, 2, \dots, p + q\}$.

Now set $t = \lfloor (y - s) / P \rfloor$ and $z = y - tP$. Because $y - s = 2k(p + 1) \ge P + p + q + 1 > P$, we have $t \ge 1$ and $s \le z \le s + P - 1$. In particular, $z \ge s \ge N_0$, so repeated application of $P$-periodicity gives $z + j \in A(w') \iff y + j \in A(w')$ for all $j \ge 0$. Thus $z \in A(w')$ and $z + j \notin A(w')$ for every $j \in \{1, 2, \dots, p + q\}$.

On the other hand,
$$z + p + q \le (s + P - 1) + p + q = s + P + p + q - 1 < s + P + p + q + 1 \le s + 2k(p + 1) = y,$$
so all $p + q$ consecutive integers $z + 1, z + 2, \dots, z + p + q$ lie inside $[s, y)$. Since $q \ge 1$, we have $p + q \ge p + 1$, so among these consecutive integers there is some $m$ with $m \equiv s \pmod{p + 1}$. Because $w'[s \dots y - 1] = (a b^p)^{2k}$, every integer $m \in [s, y)$ with $m \equiv s \pmod{p + 1}$ belongs to $A(w')$, contradicting $m \notin A(w')$. $\square$

---

## 4. Indistinguishability in $\mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ (Lemma 3)

**Lemma 3.** Let $\varphi$ be any sentence of $\mathcal{L} = \mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ of quantifier depth $D = \mathrm{qd}(\varphi) \ge 0$. Choose $p, q \ge 1$ from Lemma 1 with $m = D + 1$, and form $w, w'$ as in Section 3. Then $w \models \varphi \iff w' \models \varphi$.

*Proof.* Note that every block satisfies $p + 1 = |I_i| \le |I'_i| \le p + q + 1$ for all $i \ge 1$, and write $L = p + 1$ and $L' = p + q + 1$.

For any $r \in \{0, \dots, D\}$, any $s, t \ge 0$, any element tuples $\vec{x} = (x_1, \dots, x_s)$ in $w$ and $\vec{x}' = (x'_1, \dots, x'_s)$ in $w'$, and any set tuples $\vec{X} = (X_1, \dots, X_t)$ on $w$ and $\vec{X}' = (X'_1, \dots, X'_t)$ on $w'$, define the invariant $\mathrm{Inv}_r(\vec{x}, \vec{X}; \vec{x}', \vec{X}')$ to be the conjunction of:
1. *(Block alignment)* For every $j \in \{1, \dots, s\}$ and every $i \ge 1$, $x_j \in I_i \iff x'_j \in I'_i$.
2. *(Blockwise $\mathsf{MSO}_{r+1}$ equivalence)* For every $i \ge 1$,
   $$(I_i, \vec{x}|_i, \vec{X}|_i) \equiv^{\mathrm{MSO}}_{r+1} (I'_i, \vec{x}'|_i, \vec{X}'|_i),$$
   where $\vec{x}|_i$ (resp. $\vec{x}'|_i$) lists those $x_j$ (resp. $x'_j$) lying in $I_i$ (resp. $I'_i$) — the same index subset by (1) — and $\vec{X}|_i = (X_1 \cap I_i, \dots, X_t \cap I_i)$ (resp. $\vec{X}'|_i = (X'_1 \cap I'_i, \dots, X'_t \cap I'_i)$).

*(Note: Because $r + 1 \ge 1$ for every $r \ge 0$, all depth-$1$ properties listed before Lemma 1 hold on every block.)*

We prove by structural induction on formulas $\psi(\vec{x}, \vec{X})$ of $\mathcal{L}$ that for every $r \ge \mathrm{qd}(\psi)$, $\mathrm{Inv}_r(\vec{x}, \vec{X}; \vec{x}', \vec{X}')$ implies
$$(w, \vec{x}, \vec{X}) \models \psi \iff (w', \vec{x}', \vec{X}') \models \psi.$$

### Key Block-Support Observation
Whenever $\mathrm{Inv}_r$ holds ($r + 1 \ge 1$), for every $\ell \in \{1, \dots, t\}$ and every $i \ge 1$, the depth-$1$ property $X_\ell \cap I_i = \emptyset \iff X'_\ell \cap I'_i = \emptyset$ holds. Therefore the active block index sets coincide identically:
$$B_\ell := \{i \ge 1 : X_\ell \cap I_i \neq \emptyset\} = \{i \ge 1 : X'_\ell \cap I'_i \neq \emptyset\}.$$
Since every block $I_i$ has size $L$ and every block $I'_i$ has size in $[L, L']$, each active block contributes between $1$ and $L$ elements to $X_\ell$ (and between $1$ and $L'$ elements to $X'_\ell$), while inactive blocks contribute $0$. Consequently:
- $X_\ell$ is finite $\iff B_\ell$ is finite $\iff X'_\ell$ is finite;
- whenever $B_\ell$ is finite,
  $$|B_\ell| \le |X_\ell| \le L |B_\ell| \qquad \text{and} \qquad |B_\ell| \le |X'_\ell| \le L' |B_\ell|. \tag{1}$$

### Case 1: Atomic Formulas ($\mathrm{qd}(\psi) = 0$)
- **$a(x_j)$, $b(x_j)$, $x_j \in X_\ell$:** Let $i$ be the unique index with $x_j \in I_i$; by (1), $x'_j \in I'_i$. Preserved by (2) at $m = 0$.
- **$x_j = x_{j'}$, $x_j < x_{j'}$:** Let $x_j \in I_i$ and $x_{j'} \in I_{i'}$ (so $x'_j \in I'_i$ and $x'_{j'} \in I'_{i'}$). If $i = i'$, preserved by (2) at $m = 0$. If $i \neq i'$, equality is false in both, and strict order holds in both iff $i < i'$.
- **$S(x_j, x_{j'})$ (i.e., $x_{j'} = x_j + 1$):** Let $x_j \in I_i$ and $x_{j'} \in I_{i'}$.
  - If $i = i'$: $x_{j'} = x_j + 1$ in $w$ iff $x_{j'} = x_j + 1$ in $I_i$, preserved by (2) since $r + 1 \ge 1$.
  - If $i' = i + 1$: $x_{j'} = x_j + 1$ in $w$ iff $x_j = \max(I_i)$ and $x_{j'} = \min(I_{i+1})$, both preserved by (2) since $r + 1 \ge 1$.
  - For all other pairs $(i, i')$: false in both $w$ and $w'$ (since blocks are nonempty contiguous intervals in increasing order).
- **$X_\ell \subseteq X_{\ell'}$, $X_\ell = X_{\ell'}$:** Hold globally iff $X_\ell \cap I_i \subseteq X_{\ell'} \cap I_i$ (resp. equal) for every $i \ge 1$; preserved blockwise by (2) since $r + 1 \ge 1$.
- **$\mathsf{U}_1(X_\ell)$:** If $B_\ell$ is finite, then both $X_\ell$ and $X'_\ell$ are finite, so $\mathsf{U}_1(X_\ell)$ is false in both $w$ and $w'$. Otherwise, enumerate the infinite set $B_\ell$ in strictly increasing order as $i_1 < i_2 < i_3 < \cdots$. Every pair of consecutive elements of $X_\ell$ (resp. $X'_\ell$) either:
  - lies within a single block $I_i$ (resp. $I'_i$), contributing distance at most $L - 1$ (resp. $L' - 1$), or
  - crosses between distinct active blocks, connecting $x = \max(X_\ell \cap I_{i_n})$ to $y = \min(X_\ell \cap I_{i_{n+1}})$ (resp. $x' = \max(X'_\ell \cap I'_{i_n})$ to $y' = \min(X'_\ell \cap I'_{i_{n+1}})$) for some $n \ge 1$.
  For each $n \ge 1$, the strict interval between $I_{i_n}$ and $I_{i_{n+1}}$ consists of $i_{n+1} - i_n - 1$ blocks (each of length in $[L, L']$), while the span from $\min(I_{i_n})$ to $\max(I_{i_{n+1}})$ covers $i_{n+1} - i_n + 1$ blocks. Hence the cross-block distances $d_n = y - x$ and $d'_n = y' - x'$ satisfy
  $$L(i_{n+1} - i_n - 1) + 1 \le d_n \le L(i_{n+1} - i_n + 1) - 1,$$
  $$L(i_{n+1} - i_n - 1) + 1 \le d'_n \le L'(i_{n+1} - i_n + 1) - 1. \tag{2}$$
  Since intra-block distances are uniformly bounded by $L' - 1$ and $L, L'$ are positive constants, $(d_n)_{n \ge 1}$ is unbounded iff $(i_{n+1} - i_n)_{n \ge 1}$ is unbounded iff $(d'_n)_{n \ge 1}$ is unbounded. Thus $w \models \mathsf{U}_1(X_\ell) \iff w' \models \mathsf{U}_1(X'_\ell)$.
- **$\mathsf{U}_2(X_\ell, X_{\ell'})$:** Disjointness $X_\ell \cap X_{\ell'} = \emptyset$ holds iff $(X_\ell \cap I_i) \cap (X_{\ell'} \cap I_i) = \emptyset$ for every $i \ge 1$, preserved blockwise by (2) since $r + 1 \ge 1$. By the block-support observation, $X_\ell$ is infinite iff $B_\ell$ is infinite iff $X'_\ell$ is infinite. Hence $\mathbf{f}_{X_\ell, X_{\ell'}}$ is defined on $w$ iff $\mathbf{f}_{X'_\ell, X'_{\ell'}}$ is defined on $w'$.
  When both are defined, enumerate $B_\ell = \{i_1 < i_2 < \cdots\}$. Every pair of consecutive elements of $X_\ell$ (resp. $X'_\ell$) either lies within one block — with at most $L$ (resp. $L'$) elements of $X_{\ell'}$ (resp. $X'_{\ell'}$) strictly between them — or connects $x = \max(X_\ell \cap I_{i_n})$ to $y = \min(X_\ell \cap I_{i_{n+1}})$ (resp. $x'$ to $y'$). Let $G_n$ (resp. $G'_n$) be the number of elements of $X_{\ell'}$ strictly between $x$ and $y$ (resp. elements of $X'_{\ell'}$ strictly between $x'$ and $y'$), and let
  $$M_n = |\{i \in \mathbb{N} : i_n < i < i_{n+1} \text{ and } i \in B_{\ell'}\}|,$$
  which is identical for $(X_{\ell'}, w)$ and $(X'_{\ell'}, w')$ because $B_{\ell'}$ agrees. Each block $i \in (i_n, i_{n+1})$ with $i \in B_{\ell'}$ contributes between $1$ and $L$ (resp. $1$ and $L'$) elements; each inactive block contributes $0$; and each of the two endpoint blocks $I_{i_n}, I_{i_{n+1}}$ contributes between $0$ and $L$ (resp. $0$ and $L'$) elements. (This holds equally when $i_{n+1} = i_n + 1$, where $M_n = 0$.) Therefore, for all $n \ge 1$,
  $$M_n \le G_n \le L(M_n + 2) \qquad \text{and} \qquad M_n \le G'_n \le L'(M_n + 2). \tag{3}$$
  Since intra-block counts are uniformly bounded by $L'$, we obtain: $\mathbf{f}_{X_\ell, X_{\ell'}}$ is unbounded $\iff (G_n)_{n \ge 1}$ is unbounded $\iff (M_n)_{n \ge 1}$ is unbounded $\iff (G'_n)_{n \ge 1}$ is unbounded $\iff \mathbf{f}_{X'_\ell, X'_{\ell'}}$ is unbounded. Thus $w \models \mathsf{U}_2(X_\ell, X_{\ell'}) \iff w' \models \mathsf{U}_2(X'_\ell, X'_{\ell'})$.

### Case 2: Boolean Connectives
For $\neg \psi_1$, $\psi_1 \wedge \psi_2$, and $\psi_1 \vee \psi_2$, $\mathrm{qd}(\psi_c) \le \mathrm{qd}(\psi) \le r$, so the claim follows immediately from the induction hypothesis at $r$.

### Case 3: First-Order Quantifiers ($\exists x_{s+1}\,\psi_1$, $\forall x_{s+1}\,\psi_1$)
It suffices to treat $\exists x_{s+1}\,\psi_1$, since $\forall$ is equivalent to $\neg\exists\neg$. Here $r \ge 1 + \mathrm{qd}(\psi_1)$, so $r - 1 \ge \mathrm{qd}(\psi_1)$ and $r + 1 = (r - 1) + 2 \ge 2$.
Suppose $(w, \vec{x}, x_{s+1}, \vec{X}) \models \psi_1$ for some $x_{s+1} \in \mathbb{N}$. Let $i$ be the unique block index with $x_{s+1} \in I_i$. By condition (2) of $\mathrm{Inv}_r$ at block $i$, the FO forth property yields $x'_{s+1} \in I'_i$ such that $(I_i, \vec{x}|_i, x_{s+1}, \vec{X}|_i) \equiv^{\mathrm{MSO}}_r (I'_i, \vec{x}'|_i, x'_{s+1}, \vec{X}'|_i)$. For all blocks $i' \neq i$, $\equiv^{\mathrm{MSO}}_{r+1}$ refines $\equiv^{\mathrm{MSO}}_r$. Thus $\mathrm{Inv}_{r-1}(\vec{x}, x_{s+1}, \vec{X}; \vec{x}', x'_{s+1}, \vec{X}')$ holds, and the induction hypothesis gives $(w', \vec{x}', x'_{s+1}, \vec{X}') \models \psi_1$. The converse direction follows symmetrically by the FO back property.

### Case 4: Second-Order Quantifiers ($\exists X_{t+1}\,\psi_1$, $\forall X_{t+1}\,\psi_1$)
Again it suffices to treat $\exists X_{t+1}\,\psi_1$, with $r - 1 \ge \mathrm{qd}(\psi_1)$.
Given any $X_{t+1} \subseteq \mathbb{N}$ with $(w, \vec{x}, \vec{X}, X_{t+1}) \models \psi_1$, for each block index $i \ge 1$ independently, apply the SO forth property of condition (2) of $\mathrm{Inv}_r$ to $X_{t+1} \cap I_i \subseteq I_i$ to choose a subset $X'_{t+1, i} \subseteq I'_i$ such that
$$(I_i, \vec{x}|_i, \vec{X}|_i, X_{t+1} \cap I_i) \equiv^{\mathrm{MSO}}_r (I'_i, \vec{x}'|_i, \vec{X}'|_i, X'_{t+1, i}).$$
Define $X'_{t+1} = \bigcup_{i \ge 1} X'_{t+1, i}$. Since the intervals $\{I'_i\}_{i \ge 1}$ partition $\mathbb{N}$, we have $X'_{t+1} \cap I'_i = X'_{t+1, i}$ for every $i \ge 1$, so $\mathrm{Inv}_{r-1}(\vec{x}, \vec{X}, X_{t+1}; \vec{x}', \vec{X}', X'_{t+1})$ holds. By the induction hypothesis, $(w', \vec{x}', \vec{X}', X'_{t+1}) \models \psi_1$. The converse follows symmetrically via the SO back property.

### Case 5: Unbounding Quantifier ($\mathsf{U} X_{t+1}\,\psi_1$)
Here $r - 1 \ge \mathrm{qd}(\psi_1) \ge 0$, so $(r - 1) + 1 = r \ge 1$.
Suppose $(w, \vec{x}, \vec{X}) \models \mathsf{U} X_{t+1}\,\psi_1$, and let $K \in \mathbb{N}$ be arbitrary. Choose a finite set $X_{t+1} \subseteq \mathbb{N}$ of size $|X_{t+1}| \ge L K$ such that $(w, \vec{x}, \vec{X}, X_{t+1}) \models \psi_1$. Construct $X'_{t+1} \subseteq \mathbb{N}$ block by block exactly as in Case 4, so $\mathrm{Inv}_{r-1}(\vec{x}, \vec{X}, X_{t+1}; \vec{x}', \vec{X}', X'_{t+1})$ holds. By the induction hypothesis, $(w', \vec{x}', \vec{X}', X'_{t+1}) \models \psi_1$. Moreover, since $r \ge 1$, the block-support observation applies to $X_{t+1}$ and $X'_{t+1}$: $X'_{t+1}$ shares the same active block set $B_{t+1}$ as $X_{t+1}$, so $X'_{t+1}$ is finite, and by (1),
$$|X'_{t+1}| \ge |B_{t+1}| \ge \frac{|X_{t+1}|}{L} \ge K.$$
Since $K$ was arbitrary, $(w', \vec{x}', \vec{X}') \models \mathsf{U} X_{t+1}\,\psi_1$.

Conversely, suppose $(w', \vec{x}', \vec{X}') \models \mathsf{U} X_{t+1}\,\psi_1$, and let $K \in \mathbb{N}$ be arbitrary. Pick a finite set $X'_{t+1} \subseteq \mathbb{N}$ with $|X'_{t+1}| \ge L' K$ and $(w', \vec{x}', \vec{X}', X'_{t+1}) \models \psi_1$. Applying the SO back property block by block yields $X_{t+1} \subseteq \mathbb{N}$ satisfying $\mathrm{Inv}_{r-1}$, hence $(w, \vec{x}, \vec{X}, X_{t+1}) \models \psi_1$, with $X_{t+1}$ finite and
$$|X_{t+1}| \ge |B_{t+1}| \ge \frac{|X'_{t+1}|}{L'} \ge K.$$
Thus $(w, \vec{x}, \vec{X}) \models \mathsf{U} X_{t+1}\,\psi_1$.

### Conclusion of Lemma 3
For the sentence $\varphi$ ($s = t = 0$, $r = D$), every block $i \in S$ satisfies $u_i = a b^p \equiv^{\mathrm{MSO}}_{D+1} a b^{p+q} = u'_i$ by Lemma 1, while every block $i \notin S$ satisfies $u_i = u'_i$ (isomorphic, hence $\equiv^{\mathrm{MSO}}_{D+1}$-equivalent). Thus $\mathrm{Inv}_D(\emptyset, \emptyset; \emptyset, \emptyset)$ holds, and the induction yields $w \models \varphi \iff w' \models \varphi$. $\square$

---

## 5. Proof of Theorem 1

By Example 4.1 of the paper (p. `12:12`), $L_{\mathrm{UP}}$ is defined in $\mathsf{MSO}+\mathsf{P}$ by the sentence
$$\exists X \;\bigl(\forall x\,(x \in X \leftrightarrow a(x))\bigr) \wedge \neg\bigl(\mathsf{P}Y\,(X \neq Y)\bigr).$$
(Check: $\neg(\mathsf{P}Y\,(X \neq Y))$ states that it is not true that every ultimately periodic set $Y$ differs from $X$, i.e., there exists an ultimately periodic set $Y$ with $X = Y$, i.e., $X$ is ultimately periodic.)

Suppose for contradiction that some sentence $\varphi$ of $\mathcal{L} = \mathsf{MSO}+\mathsf{U}+\mathsf{U}_1+\mathsf{U}_2$ defines $L_{\mathrm{UP}}$ over $\{a, b\}^\omega$. Let $D = \mathrm{qd}(\varphi)$, choose $p, q \ge 1$ from Lemma 1 with $m = D + 1$, and form $w, w'$ as in Section 3. By Lemma 3, $w \models \varphi \iff w' \models \varphi$, contradicting Lemma 2 ($w \in L_{\mathrm{UP}}$ and $w' \notin L_{\mathrm{UP}}$).

Since $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, and $\mathsf{MSO}+\mathsf{U}$ are all fragments of $\mathcal{L}$, $L_{\mathrm{UP}}$ is definable in none of them. Conversely, as already proved in the paper (Proof of Theorem 1.4, p. `12:13`), $\mathsf{U}_1(X)$ is definable in $\mathsf{MSO}+\mathsf{P}$, so every language definable in $\mathsf{MSO}+\mathsf{U}_1$ (and hence in $\mathsf{MSO}+\mathsf{U}$ and $\mathsf{MSO}+\mathsf{U}_2$, by Theorem 1.3 and Lemma 2.2) is definable in $\mathsf{MSO}+\mathsf{P}$. Therefore $\mathsf{MSO}+\mathsf{P}$ is strictly more expressive than $\mathsf{MSO}+\mathsf{U}_1$, $\mathsf{MSO}+\mathsf{U}_2$, and $\mathsf{MSO}+\mathsf{U}$ on $\omega$-words. $\square$

---

## 6. Sanity Check Against Theorem 4.2 and Scope / Limitations

- **Consistency with Theorem 4.2 (p. `12:13`):** Theorem 4.2 encodes a word $w = w_0 w_1 w_2 \cdots \in \Sigma^\omega$ as $w_f = w_0 \#^{n_1} w_1 \#^{n_2} \cdots$ with $n_j \to \infty$ and shows that $\mathsf{MSO}+\mathsf{P}$-definable languages are projections $\pi_\Sigma(L)$ of $\mathsf{MSO}+\mathsf{U}$-definable languages $L \subseteq \Sigma_\#^\omega$. Lemma 3 does not contradict Theorem 4.2 because the block lengths of $w_f$ and $w'_f$ grow unboundedly ($n_j \to \infty$), breaking the uniform constant upper bound $L' = p + q + 1$ used in inequalities (1), (2), and (3).
- **What is not established:**
  - The proof does not resolve whether $\mathsf{MSO}+\mathsf{P}$ is strictly stronger or equal in expressive power to other extensions mentioned in the paper (such as $\mathsf{MSO}+\text{probability}$ or $\mathsf{MSO}$ with quantification over purely periodic sets).
  - The proof concerns standard $\omega$-words over finite alphabets with $\mathbb{N}$-order and does not address infinite trees or richer arithmetic predicates (e.g., addition or multiplication).
- **Scope of literature review:** Prior-art checks verified the version-of-record paper and its known forward citations (including follow-ups through early 2026) and found no prior resolution of the Section 4 question; paywalled indices (such as MathSciNet) and uncrawled personal pages were not accessed.

## 7. Computational Verification

The accompanying script `verify.py` (pure integer arithmetic; standard-library `ast`, `signal`, `sys` only; `0` floor-division operators) deterministically checks:
1. Exact finite-index $\mathsf{MSO}_m$ Hintikka-type computations on unary words $b^n$ and $a b^n$ for $m \in \{0, 1, 2\}$ (exhibiting concrete equivalences $a b^1 \equiv^{\mathrm{MSO}}_1 a b^2$ and $a b^3 \equiv^{\mathrm{MSO}}_2 a b^4$, and checking the recursive upper-bound formula $T(m, s, t)$).
2. Explicit non-ultimate-periodicity witnesses $(k, s, y, t, z, m)$ from Lemma 2 across all $p \in [1, 4]$, $q \in [1, 3]$, $P \in [1, 20]$, $N_0 \in [0, 15]$, confirming $z \in [s, s + P - 1]$, $z + p + q < y$, $w'[m] = a$, and $w'[m + tP] = b$.
3. Block-to-position indexing, cross-boundary successor $S(x, y)$ preservation, active-block support bounds (1), $\mathsf{U}_1$ gap bounds (2), and $\mathsf{U}_2$ count bounds (3) on finite prefixes of $w$ and $w'$ across diverse subset patterns (including multi-element-per-block $X, X'$).
4. Non-tautological negative controls: an explicitly constructed `#^{n_j}`-padded word whose measured $(M_n, G'_n)$ violates (3), periodic index sets $S_{\mathrm{per}} = \{2k : k \ge 1\}$ yielding a strictly periodic word, degenerate $q = 0$ giving $w' = w$, and $\mathsf{MSO}_2$ genuinely distinguishing $a b^1$ from $a b^2$.
