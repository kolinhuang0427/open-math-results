# Proof: Depth-Free Formula Energy Lower Bound $\mathrm{fEC}(f) = \Omega(\sqrt{L(f)})$ and $\Theta(\sqrt{L(f)\log L(f)})$ Tightness

**Target:** `targets/dinesh-1808.07199-formula-energy` — Krishnamoorthy Dinesh, Samir Otiv, and Jayalal Sarma, *"New Bounds for Energy Complexity of Boolean Functions"*, `arXiv:1808.07199v2` (COCOON 2018; revised 12 Sep 2020; *Theor. Comput. Sci.* 2020, `doi:10.1016/j.tcs.2020.09.003`), Section 7 ("Discussion and Questions", `paper-final.tex` line 1399) and Section 1 (lines 344–346).

---

## 1. Definitions and Scope

Fix the standard De Morgan Boolean basis $\mathcal{B} = \{\wedge_2, \vee_2, \neg\}$ over Boolean variables $x_1, \dots, x_n$ (optionally also allowing constant leaves $0, 1$; every proof below handles both conventions explicitly).

A **formula** $F$ over $\mathcal{B}$ is a rooted ordered tree in which:
- every leaf is labeled by a variable $x_i$ (or, if constants are permitted, by $0$ or $1$);
- every internal node labeled by $\neg$ has exactly $1$ child;
- every internal node labeled by $\wedge_2$ or $\vee_2$ has exactly $2$ children.

Following `arXiv:1808.07199v2` (Abstract, line 163; Proposition 2.3 `energy:negs`, line 535; Section 5, line 1119):
- Every $\wedge_2$-, $\vee_2$-, and $\neg$-node is a **gate** (in particular, a negation gate applied to an input variable, $\neg x_i$, **is** counted as a gate). Variable and constant leaves are excluded from the energy count.
- $L(F)$ is the number of leaves of $F$.
- $G(F)$ is the total number of gates ($\wedge_2$, $\vee_2$, $\neg$) of $F$.
- $\mathrm{negs}(F)$ is the number of $\neg$-gates of $F$.
- For an input $a \in \{0, 1\}^n$, $\mathrm{EC}(F, a)$ is the number of gates of $F$ that evaluate to $1$ on $a$.
- $\mathrm{EC}(F) := \max_{a \in \{0, 1\}^n} \mathrm{EC}(F, a)$.
- For a Boolean function $f : \{0, 1\}^n \to \{0, 1\}$, $L(f) := \min_F L(F)$ and $\mathrm{fEC}(f) := \min_F \mathrm{EC}(F)$, both taken over all formulas $F$ over $\mathcal{B}$ computing $f$.

*(Remark on general upper bounds: §5 line 1119 states $\mathrm{fEC}(F) \le 2L(F) - 1$ for formulas with negations only at leaves, since a formula with $L(F)$ leaves has $L(F) - 1$ binary gates and at most $L(F)$ leaf negations; §1 line 344 states $\mathrm{fEC}(F) \le L(F) - 1$, omitting leaf/internal negations. Our refutation of $\mathrm{fEC}(f) = \Theta(L(f))$ holds under both bounds because $\mathrm{fEC}(f_r) / L(f_r) \le 2 / 2^r \to 0$.)*

*(Explicit scope disclosure: this proof uses the exact basis convention of `arXiv:1808.07199v2` in which leaf negations $\neg x_i$ are counted as gates. It does **not** address the separate variant where negated literals $\bar{x}_i$ are supplied as free inputs outside the energy count.)*

---

## 2. Main Results

**Theorem 1 (Answer to Open Problem 2: YES).**
For every Boolean function $f : \{0, 1\}^n \to \{0, 1\}$ (whether or not constant leaves $0, 1$ are permitted in $\mathcal{B}$, with $n \ge 1$ when constants are disallowed):
$$L(f) \le 5\,\mathrm{fEC}(f)^2 + 1.$$
Moreover, for every $f$ with $\mathrm{fEC}(f) \ge 1$ (in particular, every $f$ with $L(f) \ge 2$, as well as negated variables $\neg x_i$), we have the sharper bound
$$L(f) \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f) < 5\,\mathrm{fEC}(f)^2,$$
and therefore $\mathrm{fEC}(f) > \sqrt{L(f)/5} = \Omega\!\left(\sqrt{L(f)}\right)$, completely removing the $-\mathrm{depth}(F)$ term of Theorem `energy:formula` in `arXiv:1808.07199v2`.

**Theorem 2 (Tightness up to $\sqrt{\log L}$ and Refutation of $\mathrm{fEC}(f) = \Theta(L(f))$).**
For every integer $r \ge 1$, put $k := 2^r$ and $m := kr$, and define $f_r : \{0, 1\}^{r + km} \to \{0, 1\}$ on variables $x = (x_0, \dots, x_{r-1})$ and $y = (y_{i,q})_{i \in \{0,1\}^r,\, 0 \le q < m}$ by
$$f_r(x, y) := \bigvee_{i \in \{0,1\}^r} \left(\Big(\bigwedge_{j=0}^{r-1} x_j^{i_j}\Big) \wedge \bigwedge_{q=0}^{m-1} y_{i,q}\right),$$
where $x_j^1 := x_j$ and $x_j^0 := \neg x_j$. Then:
1. $L(f_r) \ge k^2 r + r$ (every input variable is essential).
2. The formula $F_r$ computing $f_r$ with each branch parenthesized left-to-right starting from $x_0^{i_0}$ and the $k$ branches combined by a balanced binary $\vee$-tree of depth $r$ has exact leaf count $L(F_r) = k^2 r + kr$ and exact energy
   $$\mathrm{EC}(F_r) = \frac{3}{2}kr + \frac{k}{2} + r - 1.$$
   Consequently, $\mathrm{fEC}(f_r) \le \mathrm{EC}(F_r) = O\!\left(\sqrt{L(f_r) \log L(f_r)}\right)$, showing Theorem 1 is tight up to a $\sqrt{\log L(f)}$ factor and refuting the linear conjecture $\mathrm{fEC}(f) = \Theta(L(f))$ ($\mathrm{fEC}(f_r)/L(f_r) \le 2/k \to 0$).

---

## 3. Proof of Theorem 1

### Normalization (Reduced Formulas)

Call a formula $F$ over $\mathcal{B}$ **reduced** if:
1. $F$ contains no constant leaves ($0$ or $1$);
2. $F$ contains no double negation (no $\neg$-gate whose child is also a $\neg$-gate);
3. no subformula of $F$ computes a constant function ($0$ or $1$).

Note that every subformula of a reduced formula is again reduced.

**Lemma 0 (Reduction for Non-Constant Functions).**
Let $f : \{0, 1\}^n \to \{0, 1\}$ be non-constant. Among all formulas over $\mathcal{B}$ computing $f$, let $F$ minimize the triple $(\mathrm{EC}(F),\, L(F),\, G(F))$ lexicographically. Then $F$ is reduced.

*Proof.*
- **No double negations:** If $F$ contains a subformula $\neg(\neg H)$, replacing it by $H$ preserves the function computed by $F$ and $L(F)$, decreases $G(F)$ by $2$, and cannot increase $\mathrm{EC}(F, a)$ for any $a \in \{0, 1\}^n$ (it deletes two gates and leaves the value of every remaining gate unchanged on every input). This contradicts minimality.
- **No constant subformulas (and hence no constant leaves):** Suppose for contradiction that some subformula of $F$ computes a constant function ($0$ or $1$). Let $H$ be an inclusion-maximal such subformula, computing constant $b \in \{0, 1\}$. Since $f$ is non-constant, $H \neq F$, so $H$ has a parent gate $p$.
  - $p$ cannot be a $\neg$-gate, because then the subformula rooted at $p$ would compute $\bar{b}$, contradicting maximality of $H$.
  - If $p$ is an $\wedge_2$-gate with children $H$ and $K$ (in either order), then $b$ cannot be $0$ (else $p$ would compute $0$, contradicting maximality of $H$). Thus $b = 1$, so $p$ computes the same function as $K$. Replacing the subformula rooted at $p$ by $K$ preserves $f$, introduces no new constant leaves, strictly reduces $L(F)$ (by $L(H) \ge 1$), and cannot increase $\mathrm{EC}(F, a)$ for any $a$ (it removes $p$ and all gates of $H$, leaving all other gate values unchanged). This contradicts minimality.
  - Symmetrically, if $p$ is an $\vee_2$-gate with children $H$ and $K$ (in either order), maximality forces $b = 0$, and replacing the subformula rooted at $p$ by $K$ preserves $f$, introduces no constant leaves, strictly reduces $L(F)$ by $L(H) \ge 1$, and cannot increase $\mathrm{EC}(F, a)$ for any $a$. Contradiction.

This argument works identically whether or not constant leaves $0, 1$ are permitted in $\mathcal{B}$. $\square$

### Lemma 1 (Negation Count Bound)

For every reduced formula $F$,
$$\mathrm{negs}(F) \le \mathrm{EC}(F, 0^n) \le \mathrm{EC}(F).$$

*Proof.*
For each $\neg$-gate $g$ of $F$, let $h_g$ be its unique child. Since $F$ is reduced, $h_g$ is neither a constant leaf nor a $\neg$-gate. Define a subset $S(g)$ of gates of $F$ by:
- $S(g) := \{g\}$ if $h_g$ is a variable leaf $x_i$;
- $S(g) := \{g, h_g\}$ if $h_g$ is an $\wedge_2$- or $\vee_2$-gate.

On the all-zeros input $0^n$: if $h_g = x_i$ then $g$ outputs $\neg 0 = 1$; if $h_g$ is a binary gate then $g$ outputs $\neg h_g(0^n)$, so exactly one gate in $\{g, h_g\}$ outputs $1$. Thus every $S(g)$ contains exactly one gate outputting $1$ on $0^n$.

Moreover, the sets $S(g)$ are pairwise disjoint for distinct $\neg$-gates $g_1 \neq g_2$: we cannot have $g_1 = h_{g_2}$ (no double negations), nor $h_{g_1} = h_{g_2}$ (since $F$ is a tree, every node has at most one parent). Summing over all $\neg$-gates gives $\mathrm{negs}(F) \le \mathrm{EC}(F, 0^n) \le \mathrm{EC}(F)$. $\square$

### Lemma 2 (Depth-Free Monotone Context Bound)

Let $F$ be a reduced formula with $e := \mathrm{EC}(F)$, and let $F_1$ be a proper subformula of $F$ containing all $\neg$-gates of $F$. Let $F_2$ be the formula obtained from $F$ by replacing the subformula $F_1$ with a fresh variable leaf $z$. Then
$$L(F_2) - 1 \le 2e.$$

*Proof.*
Because $F_1$ contains all $\neg$-gates of $F$ and $F$ is reduced, $F_2$ contains only $\wedge_2$- and $\vee_2$-gates, and every leaf of $F_2$ other than $z$ is a variable in $\{x_1, \dots, x_n\}$. As a full binary tree with $L(F_2)$ leaves, $F_2$ has exactly $L(F_2) - 1$ internal gates, corresponding to distinct gates of $F$ outside $F_1$.

Let $P = (g_0, g_1, \dots, g_d)$ ($d \ge 1$) be the unique path in $F$ from $g_0 := F_1$ (identified with the leaf $z$ of $F_2$) up to the root $g_d$ of $F$. For each $j \in \{1, \dots, d\}$, let $u_j$ be the sibling of $g_{j-1}$ (the other child of $g_j$).

Consider the all-ones input $1^n$. Every gate of $F_2$ not on $P$, as well as every $u_j$ ($1 \le j \le d$, whether a gate or a variable leaf), is the root of a nonempty $\{\wedge_2, \vee_2\}$-formula on variables in $\{x_1, \dots, x_n\}$, so it evaluates to $1$ on $1^n$ in $F$.

- **Case 1: $F_1(1^n) = 1$.** By induction on $j = 1, \dots, d$, since $g_{j-1}(1^n) = 1$ and $u_j(1^n) = 1$, every $g_j$ evaluates to $1$ on $1^n$ in $F$. Hence all $L(F_2) - 1$ gates of $F_2$ output $1$ in $F(1^n)$, so $L(F_2) - 1 \le \mathrm{EC}(F, 1^n) \le e \le 2e$.

- **Case 2: $F_1(1^n) = 0$.** Let $r \in \{0, 1, \dots, d\}$ be the largest integer such that $g_1, \dots, g_r$ are all $\wedge_2$-gates (with $r = 0$ if $g_1$ is an $\vee_2$-gate).
  - If $r < d$, then $g_{r+1}$ is an $\vee_2$-gate with child $u_{r+1}$ satisfying $u_{r+1}(1^n) = 1$, so $g_{r+1}(1^n) = 1$. By induction on $j = r+2, \dots, d$, both children $g_{j-1}$ and $u_j$ evaluate to $1$ on $1^n$, so $g_j(1^n) = 1$ whether $g_j$ is $\wedge_2$ or $\vee_2$.
  - Therefore, every gate of $F_2$ outside $\{g_1, \dots, g_r\}$ outputs $1$ in $F(1^n)$, giving
    $$(L(F_2) - 1) - r \le \mathrm{EC}(F, 1^n) \le e.$$
  - If $r = 0$, this yields $L(F_2) - 1 \le e \le 2e$.
  - If $r \ge 1$, because $F$ is reduced, the subformula rooted at $g_r$ does not compute the constant $0$ function; hence there exists an input $a \in \{0, 1\}^n$ such that $g_r(a) = 1$. Since each of $g_1, \dots, g_r$ is an $\wedge_2$-gate and $g_{j-1}$ is a child of $g_j$, descending from $j = r$ to $j = 1$ forces $g_1(a) = g_2(a) = \dots = g_r(a) = 1$. Because $g_1, \dots, g_r$ are $r$ distinct gates of $F$, we obtain $r \le \mathrm{EC}(F, a) \le e$.
  - Combining the two inequalities yields $L(F_2) - 1 \le e + r \le 2e$. $\square$

### Main Inductive Bound

**Proposition 1.**
For every reduced formula $F$ with $t := \mathrm{negs}(F)$ and $e := \mathrm{EC}(F)$,
$$L(F) \le \begin{cases} e + 1 & \text{if } t = 0, \\ (5e + 1)t - 2e & \text{if } t \ge 1. \end{cases}$$

*Proof.*
We proceed by strong induction on $t = \mathrm{negs}(F)$ simultaneously over all reduced formulas $F$ (and all $e \ge \mathrm{EC}(F)$ — i.e., we prove the stated bound for every integer $e \ge \mathrm{EC}(F)$ so the same $e$ can be reused on subformulas!).

- **Base case ($t = 0$):** $F$ is a nonempty $\{\wedge_2, \vee_2\}$-formula over $\{x_1, \dots, x_n\}$ with $L(F) - 1$ gates. On input $1^n$, every gate of $F$ evaluates to $1$, so $L(F) - 1 = \mathrm{EC}(F, 1^n) \le \mathrm{EC}(F) \le e$, hence $L(F) \le e + 1$.

- **Inductive step ($t \ge 1$):** Assume the bound holds for all reduced formulas $E$ with $\mathrm{negs}(E) < t$ and all integers $e \ge \mathrm{EC}(E)$. Let $F$ be a reduced formula with $\mathrm{negs}(F) = t$ and let $e \ge \mathrm{EC}(F)$. Let $F_1$ be the unique minimal subformula of $F$ containing all $t$ negation gates of $F$ (equivalently, the subformula rooted at the lowest common ancestor of all $\neg$-gates of $F$). Then $F_1$ is reduced, $\mathrm{negs}(F_1) = t$, and $\mathrm{EC}(F_1) \le \mathrm{EC}(F) \le e$.

  We first claim that
  $$L(F_1) \le (5e + 1)t - 4e.$$
  - *Subcase 1: The root of $F_1$ is a $\neg$-gate.* Write $F_1 = \neg E$. Then $E$ is reduced with $\mathrm{negs}(E) = t - 1$, $\mathrm{EC}(E) \le \mathrm{EC}(F_1) \le e$, and $L(F_1) = L(E)$.
    - If $t = 1$, then $\mathrm{negs}(E) = 0$, so by the base case,
      $$L(F_1) = L(E) \le e + 1 = (5e + 1)\cdot 1 - 4e.$$
    - If $t \ge 2$, then $1 \le \mathrm{negs}(E) = t - 1 < t$, so by the inductive hypothesis,
      $$L(F_1) = L(E) \le (5e + 1)(t - 1) - 2e = (5e + 1)t - 7e - 1 \le (5e + 1)t - 4e.$$
  - *Subcase 2: The root of $F_1$ is an $\wedge_2$- or $\vee_2$-gate.* Write $F_1 = E_1 \circ E_2$ ($\circ \in \{\wedge_2, \vee_2\}$). By minimality of $F_1$, neither $E_1$ nor $E_2$ contains all $t$ negation gates of $F_1$. Writing $t_1 := \mathrm{negs}(E_1)$ and $t_2 := \mathrm{negs}(E_2)$, we have $t_1 + t_2 = t$ and $t_1, t_2 < t$, hence $1 \le t_1, t_2 < t$. Both $E_1$ and $E_2$ are reduced with $\mathrm{EC}(E_i) \le \mathrm{EC}(F_1) \le e$. Applying the inductive hypothesis to $E_1$ and $E_2$ yields
    $$L(F_1) = L(E_1) + L(E_2) \le \big((5e + 1)t_1 - 2e\big) + \big((5e + 1)t_2 - 2e\big) = (5e + 1)t - 4e.$$

  This proves $L(F_1) \le (5e + 1)t - 4e$ in both subcases. Now:
  - If $F_1 = F$, then $L(F) = L(F_1) \le (5e + 1)t - 4e \le (5e + 1)t - 2e$ (since $e \ge 0$).
  - If $F_1$ is a proper subformula of $F$, let $F_2$ be obtained from $F$ by replacing $F_1$ with a fresh leaf $z$. Since $L(F_2) = L(F) - L(F_1) + 1$, Lemma 2 gives
    $$L(F) = L(F_1) + (L(F_2) - 1) \le \big((5e + 1)t - 4e\big) + 2e = (5e + 1)t - 2e.$$
  This completes the induction. $\square$

### Completion of the Proof of Theorem 1

Let $f : \{0, 1\}^n \to \{0, 1\}$ be any Boolean function.
- **If $f$ is constant ($0$ or $1$):**
  - If constant leaves are permitted in $\mathcal{B}$, then $L(f) = 1$ and $\mathrm{fEC}(f) = 0$, so $L(f) = 1 \le 5 \cdot 0^2 + 1$.
  - If constant leaves are not permitted in $\mathcal{B}$ (requiring $n \ge 1$), then no single variable leaf is constant, so $L(f) \ge 2$. In fact $L(f) = 2$ (realized by $x_1 \wedge \neg x_1$ for $0$ and $x_1 \vee \neg x_1$ for $1$), and any formula computing $f$ without constant leaves must contain at least one $\neg$-gate (a nonempty $\{\wedge_2, \vee_2\}$-formula evaluates to $0$ on $0^n$ and $1$ on $1^n$, hence is non-constant). Taking a double-negation-free minimum-energy formula $F$ for $f$, Lemma 1's proof applies verbatim (no double negations and no constant leaves suffices!), giving $\mathrm{fEC}(f) = \mathrm{EC}(F) \ge \mathrm{negs}(F) \ge 1$. Thus $L(f) = 2 \le 4 = 5 \cdot 1^2 - 1 \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f)$.
- **If $f$ is non-constant:** By Lemma 0, choose a reduced formula $F$ computing $f$ with $\mathrm{EC}(F) = e := \mathrm{fEC}(f)$. Let $t := \mathrm{negs}(F)$. By Lemma 1, $t \le e$.
  - If $t \ge 1$, then $e \ge t \ge 1$, and Proposition 1 yields
    $$L(f) \le L(F) \le (5e + 1)t - 2e \le (5e + 1)e - 2e = 5e^2 - e.$$
  - If $t = 0$, Proposition 1 yields $L(f) \le L(F) \le e + 1$. If $e = 0$, then $L(f) = 1 = 5e^2 + 1$. If $e \ge 1$, then $5e^2 - 2e - 1 = e(5e - 2) - 1 \ge 2 > 0$, so $L(f) \le e + 1 < 5e^2 - e$.

In every case, $L(f) \le 5\,\mathrm{fEC}(f)^2 + 1$, and whenever $L(f) \ge 2$ we have $\mathrm{fEC}(f) \ge 1$ and $L(f) \le 5\,\mathrm{fEC}(f)^2 - \mathrm{fEC}(f) < 5\,\mathrm{fEC}(f)^2$, hence $\mathrm{fEC}(f) > \sqrt{L(f)/5}$. $\square$

---

## 4. Proof of Theorem 2 ($\mathrm{MUX}_{2^r}$ with Left-Skewed Conjunction Chains)

Fix an integer $r \ge 1$, and set $k := 2^r$ and $m := kr$. Identify $[k] = \{0, \dots, k-1\}$ with $\{0, 1\}^r$ via binary expansion $i = (i_0, \dots, i_{r-1})_2$ (with $i_0$ the most significant bit, or any fixed bit ordering). Define $f_r : \{0, 1\}^{r + km} \to \{0, 1\}$ on variables $x = (x_0, \dots, x_{r-1})$ and $y = (y_{i,q})_{i \in \{0,1\}^r,\, 0 \le q < m}$ by
$$f_r(x, y) := \bigvee_{i \in \{0,1\}^r} \Big(d_i(x) \wedge \bigwedge_{q=0}^{m-1} y_{i,q}\Big), \qquad d_i(x) := \bigwedge_{j=0}^{r-1} x_j^{i_j},$$
where $x_j^1 := x_j$ and $x_j^0 := \neg x_j$.

### Lower Bound on $L(f_r)$

Every variable of $f_r$ is essential:
- For any $i \in \{0, 1\}^r$ and $0 \le q < m$, set $x = i$ and set all $y_{i', q'} = 1$ for $(i', q') \neq (i, q)$. Then $d_i(x) = 1$ and $d_{i'}(x) = 0$ for $i' \neq i$, so $f_r(x, y) = y_{i,q}$.
- For any $0 \le j < r$, set $x_{j'} = 0$ for all $j' \neq j$, set $y_{0^r, q} = 1$ for all $q$, and set $y_{i', q} = 0$ for all $i' \neq 0^r$ and all $q$. Then $f_r(x, y) = 1$ when $x_j = 0$ and $f_r(x, y) = 0$ when $x_j = 1$.

Any formula computing $f_r$ must have at least one leaf labeled by each essential variable, so
$$L(f_r) \ge km + r = k^2 r + r.$$

### Exact Energy of $F_r$

Construct the formula $F_r$ as follows:
- For each $i \in \{0, 1\}^r$, form the branch formula $B_i$ as a completely left-skewed conjunction chain:
  $$B_i := \Big(\cdots\big((\cdots(x_0^{i_0} \wedge x_1^{i_1}) \wedge \cdots \wedge x_{r-1}^{i_{r-1}}) \wedge y_{i,0}\big) \wedge \cdots \wedge y_{i,m-1}\Big).$$
  The first $r - 1$ binary gates form the prefix $d_i(x)$ (zero gates if $r = 1$), and the remaining $m$ binary gates are the **data $\wedge$-gates** incorporating $y_{i,0}, \dots, y_{i,m-1}$.
- Combine the $k = 2^r$ branch outputs $B_i$ using a complete balanced binary tree of $\vee_2$-gates of depth $r$ (containing $k - 1$ $\vee_2$-gates).

Clearly $F_r$ computes $f_r$ and has $L(F_r) = k(r + m) = k^2 r + kr$ leaves.

Since every variable $y_{i,q}$ appears only positively with no $\neg$-gate above it, setting $y_{i,q} = 1$ for all $i, q$ monotonically maximizes the output of every gate in $F_r$ for every fixed $x \in \{0, 1\}^r$. Thus
$$\mathrm{EC}(F_r) = \max_{x \in \{0,1\}^r} \mathrm{EC}(F_r, (x, 1^{km})).$$

Fix any $x \in \{0, 1\}^r$ and set $y = 1^{km}$. Count the gates of $F_r$ outputting $1$:
1. **Negation gates:** Each variable $x_j$ ($0 \le j < r$) appears negated in exactly those branches $i$ with $i_j = 0$, i.e., in exactly $k/2$ branches. Such a gate $\neg x_j$ outputs $1$ iff $x_j = 0$. Letting $\mathrm{wt}_0(x) := |\{j \in \{0,\dots,r-1\} : x_j = 0\}|$, the $\neg$-gates contribute exactly $\mathrm{wt}_0(x) \cdot (k/2)$ ones.
2. **Prefix $\wedge$-gates (inside $d_i$):** For each $s \in \{1, \dots, r - 1\}$, the $s$-th $\wedge$-gate in $d_i$ computes $\bigwedge_{j=0}^s x_j^{i_j}$, which equals $1$ iff $(i_0, \dots, i_s) = (x_0, \dots, x_s)$. Exactly $2^{r - 1 - s} = k / 2^{s+1}$ indices $i \in \{0, 1\}^r$ satisfy this. Summing over $s = 1, \dots, r - 1$ gives
   $$\sum_{s=1}^{r-1} \frac{k}{2^{s+1}} = \frac{k}{2} - 1$$
   ones (which also equals $0 = 2/2 - 1$ when $r = 1$).
3. **Data $\wedge$-gates:** Because $y = 1^{km}$, every data $\wedge$-gate in branch $B_i$ outputs $d_i(x)$. This equals $1$ for the unique index $i = x$ and $0$ for all $i \neq x$, contributing exactly $m = kr$ ones.
4. **Top balanced $\vee$-tree:** The $k$ leaves feeding the $\vee$-tree evaluate to $B_i(x, 1^{km}) = d_i(x)$, which is $1$ at the unique leaf $i = x$ and $0$ elsewhere. An $\vee$-gate in this tree outputs $1$ iff it is an ancestor of leaf $x$; there are exactly $r$ such gates (the depth of the balanced tree).

Summing (1)–(4) gives, for every $x \in \{0, 1\}^r$,
$$\mathrm{EC}(F_r, (x, 1^{km})) = \mathrm{wt}_0(x)\cdot\frac{k}{2} + \Big(\frac{k}{2} - 1\Big) + m + r.$$
This is uniquely maximized at $x = 0^r$ (where $\mathrm{wt}_0(x) = r$), yielding the exact value
$$\mathrm{EC}(F_r) = \frac{rk}{2} + \frac{k}{2} - 1 + kr + r = \frac{3}{2}kr + \frac{k}{2} + r - 1.$$

Finally, since $L(f_r) \ge k^2 r + r > k^2 r$ and $r = \log_2 k \le \log_2 L(f_r)$, we have
$$\mathrm{fEC}(f_r)^2 \le \mathrm{EC}(F_r)^2 \le (3kr)^2 = 9 k^2 r^2 < 9\,L(f_r)\log_2 L(f_r)$$
(check $r \ge 1$: $\frac{3}{2}kr + \frac{k}{2} + r - 1 \le 3kr$ since $\frac{k}{2} + r - 1 \le \frac{k}{2} + \frac{kr}{2} \le kr < \frac{3}{2}kr$ for $k = 2^r \ge 2$!). Hence
$$\mathrm{fEC}(f_r) \le 3\sqrt{L(f_r)\log_2 L(f_r)} = O\!\left(\sqrt{L(f_r)\log L(f_r)}\right),$$
and $\mathrm{fEC}(f_r) / L(f_r) \le \frac{3kr}{k^2 r} = \frac{3}{k} = 3 \cdot 2^{-r} \to 0$ (in fact $\le 2/k$ for all $r \ge 1$). This refutes $\mathrm{fEC}(f) = \Theta(L(f))$ and shows Theorem 1 is tight up to a $\sqrt{\log L(f)}$ factor. $\square$
