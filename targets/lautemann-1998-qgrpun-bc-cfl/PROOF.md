# Proof: $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$

**Target:** `targets/lautemann-1998-qgrpun-bc-cfl/`  
**Primary Source:** Clemens Lautemann, Pierre McKenzie, Thomas Schwentick, and Heribert Vollmer, *"The Descriptive Complexity Approach to LOGCFL"*, `arXiv:cs/9809114v1` (1998; *J. Comput. System Sci.* 62(4):629–652, 2001, DOI `10.1006/jcss.2000.1742`), Section 5 (`a.tex`, ll. 1880–1896).

---

## 1. Exact Problem Statement and Setup

In Section 5 of `arXiv:cs/9809114v1` (`a.tex`, ll. 1880–1896), Lautemann, McKenzie, Schwentick, and Vollmer pose the following open problem:

> *"We have trivially used $\mathrm{BC}(\mathrm{CFL})$ (in fact $\mathrm{posBC}(\mathrm{CFL})$ sufficed) to witness the separation between $\mathrm{QGrp}^{\mathrm{un}}\mathrm{FO}$ and $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$. But what is $\mathrm{BC}(\mathrm{CFL})$ exactly, and what techniques are available to prove that a language is not in $\mathrm{BC}(\mathrm{CFL})$? ... We have several good candidates for membership in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})\setminus\mathrm{BC}(\mathrm{CFL})$, but so far have been unable to prove these two classes different."*

We follow the exact definitions of `arXiv:cs/9809114v1` Section 2 (`a.tex`, ll. 332–335, 368–446, 495–515):

- **Strings and FO signature:** Nonempty words $w = w_1 \cdots w_n \in \Sigma^+$ ($n \ge 1$) over a linearly ordered finite alphabet $\Sigma = (a_1, \dots, a_s)$ are viewed as structures on domain $\{1, \dots, n\}$ with unary letter predicates $P_{a_1}, \dots, P_{a_s}$, built-in relations $\{=, <\}$, constants $\{\min, \max\}$, Boolean connectives $\{\land, \lor, \neg\}$, and first-order quantifiers $\{\exists, \forall\}$ (**without** the $\mathrm{BIT}$ predicate).
- **Groupoidal quantifiers (`a.tex`, Def. 2.1–2.3, ll. 399–446, 495–515):** For a finite groupoid $(G, \cdot)$ with linear order $G = (g_1, \dots, g_s)$ and accepting subset $S \subseteq G$, let $\mathcal{W}(S, G) \subseteq G^+$ denote the set of nonempty words over $G$ that evaluate to some element of $S$ under at least one full parenthesization. A **unary groupoidal quantifier** $Q_{\mathcal{W}(S, G)}^{\mathrm{un}}$ binds a single position variable $z$ using $s - 1$ formulas $[\phi_1(z), \dots, \phi_{s-1}(z)]$ (which may contain free parameters): on a word $w$ of length $n$, it emits the length-$n$ word $u = u_1 \cdots u_n \in G^n$ whose $t$-th symbol is $g_m$ for the least $m \in \{1, \dots, s-1\}$ with $w \models \phi_m(t)$ (or $g_s$ if none holds), and holds iff $u \in \mathcal{W}(S, G)$. The class $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ consists of all languages definable by sentences built from FO formulas and arbitrary nesting of unary groupoidal quantifiers (without $\mathrm{BIT}$).
- **Boolean closure of CFLs:** $\mathrm{CFL}$ denotes the class of $\varepsilon$-free context-free languages (`a.tex`, l. 332), and $\mathrm{BC}(\mathrm{CFL})$ denotes its closure under finite union, finite intersection, and complementation (relative to $\Sigma^+$, or equivalently $\Sigma^*$: our lower bound restricts exclusively to words of odd length $n = 2rb + 1 \ge 3$, so $\varepsilon$ plays no role under either convention). Since $\mathrm{CFL} = \mathrm{QGrp}^{\mathrm{un}}\mathrm{FO} \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (`a.tex`, Theorem `cfl`, cited at l. 1463) and $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ is closed under Boolean connectives, $\mathrm{BC}(\mathrm{CFL}) \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.

### Separating Language

Over the ordered alphabet $\Sigma = (0, 1, \$)$, define the **FIFO inner-product parity language**:
$$L_{\mathrm{xor}} := \left\{ x \$ y \in \{0, 1, \$\}^+ : |x| = |y| = m \ge 1,\; x, y \in \{0, 1\}^m,\; \sum_{i=1}^m x_i y_i \equiv 1 \pmod 2 \right\}.$$

### Main Theorem

**Theorem.** $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL})$. Consequently,
$$\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}),$$
unconditionally settling the open question of Lautemann, McKenzie, Schwentick, and Vollmer (`arXiv:cs/9809114v1`, Section 5, ll. 1880–1896).

---

## 2. Upper Bound: $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$

We construct an explicit sentence $\Phi_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (without $\mathrm{BIT}$) recognizing $L_{\mathrm{xor}}$ using two explicit finite groupoids: a $6$-element groupoid $G_1$ for matching offsets across $\$$, and the $2$-element group $G_2 = (\mathbb{Z}_2, +)$ for parity.

### 2.1. An Explicit 6-Element Groupoid $G_1$ for Padded $\{a^k b^k : k \ge 1\}$

Let $G_1 = (a, b, e, p, q, \bot)$ (in this linear order, so $s = 6$) with binary operation $\cdot$ defined by:
- $e \cdot x = x \cdot e = x$ for all $x \in G_1$ ($e$ is a two-sided identity);
- $a \cdot b = p$, $p \cdot b = q$, $a \cdot q = p$;
- all other products equal $\bot$ (in particular $\bot \cdot x = x \cdot \bot = \bot$ for $x \neq e$).

Equivalently, the full multiplication table of $G_1$ is:

| $\cdot$ | $a$ | $b$ | $e$ | $p$ | $q$ | $\bot$ |
|---|---|---|---|---|---|---|
| **$a$** | $\bot$ | $p$ | $a$ | $\bot$ | $p$ | $\bot$ |
| **$b$** | $\bot$ | $\bot$ | $b$ | $\bot$ | $\bot$ | $\bot$ |
| **$e$** | $a$ | $b$ | $e$ | $p$ | $q$ | $\bot$ |
| **$p$** | $\bot$ | $q$ | $p$ | $\bot$ | $\bot$ | $\bot$ |
| **$q$** | $\bot$ | $\bot$ | $q$ | $\bot$ | $\bot$ | $\bot$ |
| **$\bot$** | $\bot$ | $\bot$ | $\bot$ | $\bot$ | $\bot$ | $\bot$ |

For any nonempty word $w \in G_1^+$, let $\mathrm{val}(w) \subseteq G_1$ denote the set of all values obtainable by full parenthesizations of $w$: $\mathrm{val}(x) = \{x\}$ for $|w| = 1$, and $\mathrm{val}(w) = \bigcup_{w = w_1 w_2,\, |w_1|, |w_2| \ge 1} \{x \cdot y : x \in \mathrm{val}(w_1),\, y \in \mathrm{val}(w_2)\}$ for $|w| \ge 2$. Let $\pi_{\{a,b\}} : \{a, b, e\}^* \to \{a, b\}^*$ erase all occurrences of $e$.

**Lemma 1.** *For every nonempty word $w \in \{a, b, e\}^+$,*
$$w \in \mathcal{W}(\{p\}, G_1) \iff \pi_{\{a,b\}}(w) \in \{a^k b^k : k \ge 1\}.$$

*Proof.* First, we prove by strong induction on $|u| \ge 1$ that for every $u \in \{a, b\}^+$:
1. $e \notin \mathrm{val}(u)$,
2. $a \in \mathrm{val}(u) \iff u = a$,
3. $b \in \mathrm{val}(u) \iff u = b$,
4. $p \in \mathrm{val}(u) \iff u \in \{a^k b^k : k \ge 1\}$,
5. $q \in \mathrm{val}(u) \iff u \in \{a^k b^{k+1} : k \ge 1\}$.

*Base case ($|u| = 1$):* $\mathrm{val}(a) = \{a\}$ and $\mathrm{val}(b) = \{b\}$, satisfying (1)–(5).

*Inductive step ($|u| \ge 2$):* Every value in $\mathrm{val}(u)$ equals $x \cdot y$ for some split $u = u_1 u_2$ ($|u_1|, |u_2| \ge 1$) and $x \in \mathrm{val}(u_1)$, $y \in \mathrm{val}(u_2)$. By the inductive hypothesis, $e \notin \mathrm{val}(u_1) \cup \mathrm{val}(u_2)$. Inspecting the multiplication table with row and column $e$ excluded, the only products that are not $\bot$ are $a \cdot b = p$, $p \cdot b = q$, and $a \cdot q = p$. In particular:
- $e, a, b$ never appear as a product of two elements of $G_1 \setminus \{e\}$, establishing (1)–(3) for $|u| \ge 2$.
- $p \in \mathrm{val}(u)$ iff there is a split $u = u_1 u_2$ such that either ($a \in \mathrm{val}(u_1)$ and $b \in \mathrm{val}(u_2)$, i.e., $u = ab = a^1 b^1$) or ($a \in \mathrm{val}(u_1)$ and $q \in \mathrm{val}(u_2)$, i.e., $u_1 = a$ and $u_2 = a^k b^{k+1}$ for some $k \ge 1$, so $u = a^{k+1} b^{k+1}$). Thus $p \in \mathrm{val}(u) \iff u \in \{a^k b^k : k \ge 1\}$, proving (4).
- $q \in \mathrm{val}(u)$ iff there is a split $u = u_1 u_2$ with $p \in \mathrm{val}(u_1)$ and $b \in \mathrm{val}(u_2)$, i.e., $u_1 = a^k b^k$ ($k \ge 1$) and $u_2 = b$, i.e., $u = a^k b^{k+1}$ ($k \ge 1$), proving (5).

Second, we show by induction on $|w| \ge 1$ that for every $w \in \{a, b, e\}^+$: if $\pi_{\{a,b\}}(w) = \varepsilon$ (i.e., $w \in e^+$), then $\mathrm{val}(w) = \{e\}$; otherwise $\mathrm{val}(w) = \mathrm{val}(\pi_{\{a,b\}}(w))$.
- For $|w| = 1$, this is immediate.
- For $|w| \ge 2$, if $w \in e^+$ then every split gives $w_1, w_2 \in e^+$ and $e \cdot e = e$, so $\mathrm{val}(w) = \{e\}$. Suppose $u := \pi_{\{a,b\}}(w) \neq \varepsilon$.
  - ($\subseteq$) For any split $w = w_1 w_2$, let $u_i = \pi_{\{a,b\}}(w_i)$, so $u = u_1 u_2$. If $u_1 = \varepsilon$, then $\mathrm{val}(w_1) = \{e\}$ and $u_2 = u$, so $\mathrm{val}(w_1) \cdot \mathrm{val}(w_2) = \{e\} \cdot \mathrm{val}(u) = \mathrm{val}(u)$ (since $e$ is a two-sided identity). Similarly if $u_2 = \varepsilon$, we obtain $\mathrm{val}(u)$. If both $u_1, u_2 \neq \varepsilon$, then $\mathrm{val}(w_1) \cdot \mathrm{val}(w_2) = \mathrm{val}(u_1) \cdot \mathrm{val}(u_2) \subseteq \mathrm{val}(u)$. Hence $\mathrm{val}(w) \subseteq \mathrm{val}(u)$.
  - ($\supseteq$) If $|u| = 1$, then $w$ contains a single letter $x \in \{a, b\}$ and at least one $e$, so splitting immediately before or after $x$ yields $e \cdot x = x$ or $x \cdot e = x$, giving $\mathrm{val}(u) = \{x\} \subseteq \mathrm{val}(w)$. If $|u| \ge 2$, for any split $u = u_1 u_2$ ($|u_1|, |u_2| \ge 1$), choose a split $w = w_1 w_2$ with $\pi_{\{a,b\}}(w_1) = u_1$ and $\pi_{\{a,b\}}(w_2) = u_2$; by the inductive hypothesis, $\mathrm{val}(u_1) \cdot \mathrm{val}(u_2) = \mathrm{val}(w_1) \cdot \mathrm{val}(w_2) \subseteq \mathrm{val}(w)$. Hence $\mathrm{val}(u) \subseteq \mathrm{val}(w)$.

Since $p \neq e$, we conclude $p \in \mathrm{val}(w) \iff \pi_{\{a,b\}}(w) \in \{a^k b^k : k \ge 1\}$. $\square$

### 2.2. Defining $L_{\mathrm{xor}}$ in $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$

Use shorthand $(x \le y) \equiv (x < y \lor x = y)$ and $\mathrm{pred}(i_0, d) \equiv (i_0 < d) \land \neg \exists z \, (i_0 < z \land z < d)$.

1. **Offset-matching formula $\mathrm{same\_offset}(i, j, d)$:** Using $G_1 = (a, b, e, p, q, \bot)$ with $S_1 = \{p\}$ ($s - 1 = 5$ formulas), define
   $$\mathrm{same\_offset}(i, j, d) \equiv Q_{\mathcal{W}(\{p\}, G_1)}^{\mathrm{un}} z \, \bigl[\, (z \le i),\; (d < z \land z \le j),\; (z = z),\; \neg(z = z),\; \neg(z = z) \,\bigr].$$
   For any word $w$ of length $n$ and positions $1 \le i < d < j \le n$:
   - $\phi_1(z) \equiv (z \le i)$ holds on $\{1, \dots, i\}$, emitting $a^i$ ($i \ge 1$);
   - $\phi_2(z) \equiv (d < z \land z \le j)$ is disjoint from $\phi_1$ (since $i < d$) and holds on $\{d+1, \dots, j\}$, emitting $b^{j-d}$ ($j - d \ge 1$);
   - $\phi_3(z) \equiv (z = z)$ catches all remaining positions, emitting $e$ on $\{i+1, \dots, d\}$ and $\{j+1, \dots, n\}$; $\phi_4, \phi_5$ and the default $\bot$ are never emitted.
   Thus the emitted word is $a^i e^{d-i} b^{j-d} e^{n-j} \in \{a, b, e\}^n$, whose projection onto $\{a, b\}$ is $a^i b^{j-d}$. By Lemma 1, for $1 \le i < d < j \le n$,
   $$w \models \mathrm{same\_offset}(i, j, d) \iff i = j - d \iff i + d = j.$$
   *(Note: this is a self-contained explicit realization of addition in $\mathrm{QGrp}^{\mathrm{un}}\mathrm{FO}$, cf. `a.tex`, Theorem `addef`, ll. 1420–1430.)*

2. **Parity groupoid $G_2$:** Let $G_2 = (1, 0)$ (in this order, $s = 2$) with addition modulo $2$ and $S_2 = \{1\}$. Because $(\mathbb{Z}_2, +)$ is associative, every parenthesization of $u = u_1 \cdots u_n \in \{0, 1\}^+$ evaluates to $\sum_{t=1}^n u_t \bmod 2$; hence $u \in \mathcal{W}(\{1\}, G_2) \iff \sum_{t=1}^n u_t \equiv 1 \pmod 2$.

3. **Full sentence $\Phi_{\mathrm{xor}}$:** Over signature $\langle P_0, P_1, P_\$ \rangle$, define
   $$\begin{aligned}
   \psi_{\mathrm{fmt}}(d) &\equiv P_\$(d) \land \forall z \, \bigl(P_\$(z) \leftrightarrow z = d\bigr) \land \forall z \, \bigl(z = d \lor P_0(z) \lor P_1(z)\bigr), \\
   \psi_{\mathrm{match}}(i; d) &\equiv (i < d) \land P_1(i) \land \exists j \, \bigl(d < j \land P_1(j) \land \mathrm{same\_offset}(i, j, d)\bigr), \\
   \psi_{\mathrm{odd}}(d) &\equiv Q_{\mathcal{W}(\{1\}, G_2)}^{\mathrm{un}} i \, \bigl[\psi_{\mathrm{match}}(i; d)\bigr], \\
   \Phi_{\mathrm{xor}} &\equiv \exists d \, \Bigl(\psi_{\mathrm{fmt}}(d) \land (\min < d) \land (d < \max) \land \exists i_0 \, \bigl(\mathrm{pred}(i_0, d) \land \mathrm{same\_offset}(i_0, \max, d)\bigr) \land \psi_{\mathrm{odd}}(d)\Bigr).
   \end{aligned}$$

**Theorem 1 (Upper Bound).** *A nonempty word $w \in \{0, 1, \$\}^+$ satisfies $w \models \Phi_{\mathrm{xor}}$ if and only if $w \in L_{\mathrm{xor}}$. Hence $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.*

*Proof.* On $w = w_1 \cdots w_n$:
- $\psi_{\mathrm{fmt}}(d) \land (\min < d) \land (d < \max)$ holds iff $w = x \$ y$ with $x, y \in \{0, 1\}^+$, $|x| = d - 1 \ge 1$, $|y| = n - d \ge 1$, and $d$ is the unique position of $\$$.
- Under these conditions, $\mathrm{pred}(i_0, d)$ uniquely fixes $i_0 = d - 1$ with $1 \le i_0 < d < \max = n$, so $\mathrm{same\_offset}(i_0, \max, d)$ holds iff $(d - 1) + d = n$, i.e., $|x| = d - 1 = n - d = |y| =: m \ge 1$.
- For $w = x \$ y$ with $|x| = |y| = m = d - 1 \ge 1$, for each position $i \in \{1, \dots, n\}$:
  - if $i \ge d$, then $\psi_{\mathrm{match}}(i; d)$ is false (emits $0$);
  - if $1 \le i \le m$, the unique $j \in \{d+1, \dots, n\}$ with $i + d = j$ is $j = d + i$ (the $i$-th letter $y_i$ of $y$), so $\psi_{\mathrm{match}}(i; d)$ holds iff $x_i = 1$ and $y_i = 1$, i.e., $x_i y_i = 1$.
- Hence the length-$n$ word emitted by $Q_{\mathcal{W}(\{1\}, G_2)}^{\mathrm{un}} i \, [\psi_{\mathrm{match}}(i; d)]$ has bit sum $\sum_{i=1}^m x_i y_i$, so $\psi_{\mathrm{odd}}(d)$ holds iff $\sum_{i=1}^m x_i y_i \equiv 1 \pmod 2$.

Only unary groupoidal quantifiers and first-order operations without $\mathrm{BIT}$ are used, so $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$. $\square$

---

## 3. Lower Bound: $L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$

### 3.1. Block-Structured Domain $W_{r, b}$

Fix integers $r \ge 1$ and $b \ge 1$, and set $n := 2rb + 1$ and $d := rb + 1$. Consider the set of length-$n$ words
$$W_{r, b} := \left\{ w(u, v) := u_1 u_2 \cdots u_r \, \$ \, v_1 v_2 \cdots v_r : u_1, \dots, u_r, v_1, \dots, v_r \in \{0, 1\}^b \right\},$$
of cardinality $N := |W_{r, b}| = 2^{2rb}$. Partition $\{1, \dots, n\} \setminus \{d\}$ into $r$ left blocks and $r$ right blocks:
$$I_j := [(j-1)b + 1,\; jb], \qquad J_j := [d + (j-1)b + 1,\; d + jb] \qquad (j \in [r] := \{1, \dots, r\}),$$
so $u_j = w[I_j]$ and $v_j = w[J_j]$. Define the block-index maps
$$p(x) := \begin{cases} r + 1 & \text{if } x = d, \\ \text{unique } j \in [r] \text{ with } x \in I_j & \text{if } 1 \le x < d, \end{cases}
\qquad
q(y) := \begin{cases} 0 & \text{if } y = d, \\ \text{unique } j \in [r] \text{ with } y \in J_j & \text{if } d < y \le n. \end{cases}$$
Note that $p(x)$ is non-decreasing in $x \in [1, d]$ and $q(y)$ is non-decreasing in $y \in [d, n]$. On $W_{r, b}$, every word has $|x| = |y| = rb$, and its inner product mod $2$ splits across the $r$ blocks:
$$L_{\mathrm{xor}}(w(u, v)) = \left(\sum_{j=1}^r \langle u_j, v_j \rangle\right) \bmod 2, \qquad \langle u_j, v_j \rangle := \sum_{t=1}^b (u_j)_t (v_j)_t.$$

For any subset $E \subseteq W_{r, b}$, block index $j \in [r]$, and assignment $z_{-j} = ((u_\ell, v_\ell))_{\ell \in [r] \setminus \{j\}} \in (\{0,1\}^b \times \{0,1\}^b)^{r-1}$ to the other $r - 1$ block pairs, define the **slice**
$$E|_{z_{-j}} := \left\{ (u_j, v_j) \in \{0, 1\}^b \times \{0, 1\}^b : w(u_j, v_j; z_{-j}) \in E \right\}.$$
We say $E|_{z_{-j}}$ is a **combinatorial rectangle** if $E|_{z_{-j}} = A \times B$ for some subsets $A, B \subseteq \{0, 1\}^b$.

### 3.2. Planar Parse-Tree Separator Lemma

Every $\varepsilon$-free context-free language $L \subseteq \{0, 1, \$\}^+$ is generated by a grammar $\mathcal{G} = (V, \{0, 1, \$\}, R, S)$ in Chomsky Normal Form (CNF): every rule in $R$ has either the binary form $A \to B_1 B_2$ ($A, B_1, B_2 \in V$) or the terminal form $A \to \sigma$ ($A \in V, \sigma \in \{0, 1, \$\}$). (If $L = \emptyset$, take $V = \{S\}$, $R = \emptyset$, $|V| = 1$.)

**Lemma 2 (Planar Parse-Tree Separator Lemma).** *Let $\mathcal{G} = (V, \{0, 1, \$\}, R, S)$ be a CNF grammar, and let $r, b \ge 1$ with $n = 2rb + 1$. There exists a finite family $\mathcal{T}$ of descriptors with $|\mathcal{T}| \le 2 |V|^3 n^3$, and for each $\tau \in \mathcal{T}$ a subset $E_\tau \subseteq W_{r, b}$ and a "bad" block set $B(\tau) \subseteq [r]$ with $|B(\tau)| \le 3$, such that:*
1. *(Exact decomposition)* $L(\mathcal{G}) \cap W_{r, b} = \bigcup_{\tau \in \mathcal{T}} E_\tau$.
2. *(Slice rectangle property)* *For every $\tau \in \mathcal{T}$, every $j \in [r] \setminus B(\tau)$, and every assignment $z_{-j}$ to the other $r - 1$ block pairs, the slice $E_\tau|_{z_{-j}}$ is a combinatorial rectangle $A_\tau(z_{-j}) \times B_\tau(z_{-j}) \subseteq \{0, 1\}^b \times \{0, 1\}^b$.*

*Proof.* Define $\mathcal{T}$ to be the set of all tuples $\tau = (\mathrm{side}, a, c, e, A, B_1, B_2)$ with $\mathrm{side} \in \{\mathrm{L}, \mathrm{R}\}$, $(A \to B_1 B_2) \in R$, and integers $a, c, e \in \{1, \dots, n\}$ satisfying:
- If $\mathrm{side} = \mathrm{L}$: $1 \le a < c \le d < e \le n$ and $p(a) \le q(e) < p(c)$. Set
  $$\mathrm{left}(\tau) := [a, c - 1], \qquad \mathrm{right}(\tau) := [c, e], \qquad \mathrm{Out}(\tau) := [1, a - 1] \cup [e + 1, n],$$
  $$B(\tau) := \{p(a),\, p(c),\, q(e)\} \cap [r].$$
- If $\mathrm{side} = \mathrm{R}$: $1 \le a < d \le c < e \le n$ and $q(c) < p(a) \le q(e)$. Set
  $$\mathrm{left}(\tau) := [a, c], \qquad \mathrm{right}(\tau) := [c + 1, e], \qquad \mathrm{Out}(\tau) := [1, a - 1] \cup [e + 1, n],$$
  $$B(\tau) := \{q(c),\, p(a),\, q(e)\} \cap [r].$$

Clearly $|\mathcal{T}| \le 2 |V|^3 n^3$ and $|B(\tau)| \le 3$ for every $\tau \in \mathcal{T}$. For each $\tau \in \mathcal{T}$, define $E_\tau \subseteq W_{r, b}$ to be the set of words $w \in W_{r, b}$ satisfying all three derivability conditions:
$$\text{(i)}\; B_1 \Rightarrow_{\mathcal{G}}^* w[\mathrm{left}(\tau)], \qquad \text{(ii)}\; B_2 \Rightarrow_{\mathcal{G}}^* w[\mathrm{right}(\tau)], \qquad \text{(iii)}\; S \Rightarrow_{\mathcal{G}}^* w[1..a-1] \, A \, w[e+1..n],$$
where $w[1..0] = w[n+1..n] = \varepsilon$.

**Proof of (1): Exact decomposition.**
- *($\supseteq$):* For any $\tau \in \mathcal{T}$ and $w \in E_\tau$, since $\mathrm{left}(\tau)$ and $\mathrm{right}(\tau)$ partition $[a, e]$ contiguously and $(A \to B_1 B_2) \in R$, composing (iii), $A \to B_1 B_2$, (i), and (ii) gives
  $$S \Rightarrow_{\mathcal{G}}^* w[1..a-1] \, A \, w[e+1..n] \Rightarrow_{\mathcal{G}} w[1..a-1] \, B_1 B_2 \, w[e+1..n] \Rightarrow_{\mathcal{G}}^* w[1..a-1] \, w[\mathrm{left}(\tau)] \, w[\mathrm{right}(\tau)] \, w[e+1..n] = w.$$
  Hence $E_\tau \subseteq L(\mathcal{G}) \cap W_{r, b}$.
- *($\subseteq$):* Let $w \in L(\mathcal{G}) \cap W_{r, b}$, and fix a CNF parse tree $T$ for $w$: a full binary tree whose leaves $\lambda_1, \dots, \lambda_n$ are labeled by pre-terminal nonterminals $A_i$ with $(A_i \to w_i) \in R$ (spanning $[i, i]$), whose internal nodes $\nu$ are labeled by $A$ with left/right children labeled $B_1, B_2$ for some $(A \to B_1 B_2) \in R$, and whose root $\rho$ is labeled $S$ (spanning $[1, n]$). Each node $\nu$ has contiguous leaf span $[\ell(\nu), r(\nu)] \subseteq [1, n]$.

  Consider the path $\lambda_d = \nu_0, \nu_1, \dots, \nu_h = \rho$ from the $\$$-leaf $\lambda_d$ to the root $\rho$. For every $t \in \{0, \dots, h\}$, we have $1 \le \ell(\nu_t) \le d \le r(\nu_t) \le n$, so $p_t := p(\ell(\nu_t))$ and $q_t := q(r(\nu_t))$ are well-defined. As $t$ increases from $0$ to $h$, $\ell(\nu_t)$ is non-increasing (so $p_t$ decreases from $p_0 = p(d) = r + 1$ to $p_h = p(1) = 1$) and $r(\nu_t)$ is non-decreasing (so $q_t$ increases from $q_0 = q(d) = 0$ to $q_h = q(n) = r$). Since $p_0 = r + 1 > 0 = q_0$ and $p_h = 1 \le r = q_h$, there is a unique smallest index $t^* \in \{1, \dots, h\}$ such that $p_{t^*} \le q_{t^*}$; by minimality, $p_{t^*-1} > q_{t^*-1}$.

  Let $(A \to B_1 B_2) \in R$ be the rule applied at $\nu_{t^*}$. Because $\nu_{t^*-1}$ is one child of $\nu_{t^*}$, there are two cases:
  - **Case L ($\nu_{t^*-1}$ is the right child of $\nu_{t^*}$, with left sibling $\sigma_{t^*}$):** Then $r(\nu_{t^*}) = r(\nu_{t^*-1})$, so $q_{t^*} = q_{t^*-1}$. Hence $1 \le p_{t^*} \le q_{t^*-1} < p_{t^*-1} \le r + 1$. Since $p_{t^*} \le r$ and $q_{t^*-1} \ge 1$, setting $a := \ell(\nu_{t^*})$, $c := \ell(\nu_{t^*-1})$, $e := r(\nu_{t^*-1}) = r(\nu_{t^*})$ gives $1 \le a < c \le d < e \le n$ and $p(a) = p_{t^*} \le q_{t^*-1} = q(e) < p_{t^*-1} = p(c)$. Thus $\tau = (\mathrm{L}, a, c, e, A, B_1, B_2) \in \mathcal{T}$, with $\sigma_{t^*}$ spanning $[a, c-1] = \mathrm{left}(\tau)$ (labeled $B_1$) and $\nu_{t^*-1}$ spanning $[c, e] = \mathrm{right}(\tau)$ (labeled $B_2$).
  - **Case R ($\nu_{t^*-1}$ is the left child of $\nu_{t^*}$, with right sibling $\sigma_{t^*}$):** Then $\ell(\nu_{t^*}) = \ell(\nu_{t^*-1})$, so $p_{t^*} = p_{t^*-1}$. Hence $0 \le q_{t^*-1} < p_{t^*-1} \le q_{t^*} \le r$. Since $p_{t^*-1} \le r$ and $q_{t^*} \ge 1$, setting $a := \ell(\nu_{t^*-1}) = \ell(\nu_{t^*})$, $c := r(\nu_{t^*-1})$, $e := r(\nu_{t^*})$ gives $1 \le a < d \le c < e \le n$ and $q(c) = q_{t^*-1} < p_{t^*-1} = p(a) \le q_{t^*} = q(e)$. Thus $\tau = (\mathrm{R}, a, c, e, A, B_1, B_2) \in \mathcal{T}$, with $\nu_{t^*-1}$ spanning $[a, c] = \mathrm{left}(\tau)$ (labeled $B_1$) and $\sigma_{t^*}$ spanning $[c+1, e] = \mathrm{right}(\tau)$ (labeled $B_2$).

  In both cases, the two child subtrees of $\nu_{t^*}$ witness (i) and (ii), and replacing the subtree rooted at $\nu_{t^*}$ by the nonterminal $A$ witnesses (iii); therefore $w \in E_\tau$.

**Proof of (2): Slice rectangle property.** Fix $\tau \in \mathcal{T}$ and any $j \in [r] \setminus B(\tau)$. We claim that $I_j$ and $J_j$ are contained in **two strictly distinct regions** among the partition $\{\mathrm{left}(\tau), \mathrm{right}(\tau), \mathrm{Out}(\tau)\}$ of $\{1, \dots, n\}$.

- *Case $\mathrm{side} = \mathrm{L}$:* Here $1 \le p(a) \le q(e) < p(c) \le r + 1$, with $a \in I_{p(a)}$, $e \in J_{q(e)}$, and either $c = d$ (if $p(c) = r + 1$) or $c \in I_{p(c)}$ (if $p(c) \le r$). For $j \in [r] \setminus \{p(a), q(e), p(c)\}$:
  - Location of $I_j$:
    - $j < p(a) \implies \max(I_j) = jb \le (p(a)-1)b < a \implies I_j \subseteq [1, a-1] \subseteq \mathrm{Out}(\tau)$;
    - $p(a) < j < p(c) \implies \min(I_j) > p(a)b \ge a$ and $\max(I_j) < c$ (whether $p(c) \le r$ or $p(c) = r + 1$ so $c = d > rb$) $\implies I_j \subseteq [a, c-1] = \mathrm{left}(\tau)$;
    - $j > p(c) \implies p(c) \le r$, $\min(I_j) > p(c)b \ge c$, and $\max(I_j) < d < e \implies I_j \subseteq [c, e] = \mathrm{right}(\tau)$.
  - Location of $J_j$:
    - $j < q(e) \implies \min(J_j) > d \ge c$ and $\max(J_j) \le d + (q(e)-1)b < e \implies J_j \subseteq [c, e] = \mathrm{right}(\tau)$;
    - $j > q(e) \implies \min(J_j) > d + q(e)b \ge e \implies J_j \subseteq [e+1, n] \subseteq \mathrm{Out}(\tau)$.
  - Since $p(a) \le q(e) < p(c)$, the four exhaustive intervals for $j \in [r] \setminus B(\tau)$ give:
    1. $j < p(a)$ (hence $j < q(e)$): $I_j \subseteq \mathrm{Out}(\tau)$, $J_j \subseteq \mathrm{right}(\tau)$;
    2. $p(a) < j < q(e)$ (hence $j < p(c)$): $I_j \subseteq \mathrm{left}(\tau)$, $J_j \subseteq \mathrm{right}(\tau)$;
    3. $q(e) < j < p(c)$ (hence $j > p(a)$): $I_j \subseteq \mathrm{left}(\tau)$, $J_j \subseteq \mathrm{Out}(\tau)$;
    4. $j > p(c)$ (hence $j > q(e)$): $I_j \subseteq \mathrm{right}(\tau)$, $J_j \subseteq \mathrm{Out}(\tau)$.

- *Case $\mathrm{side} = \mathrm{R}$:* Here $0 \le q(c) < p(a) \le q(e) \le r$, with $a \in I_{p(a)}$, $e \in J_{q(e)}$, and either $c = d$ (if $q(c) = 0$) or $c \in J_{q(c)}$ (if $q(c) \ge 1$). For $j \in [r] \setminus \{q(c), p(a), q(e)\}$:
  - Location of $I_j$:
    - $j < p(a) \implies \max(I_j) < a \implies I_j \subseteq [1, a-1] \subseteq \mathrm{Out}(\tau)$;
    - $j > p(a) \implies \min(I_j) > p(a)b \ge a$ and $\max(I_j) < d \le c \implies I_j \subseteq [a, c] = \mathrm{left}(\tau)$.
  - Location of $J_j$:
    - $j < q(c) \implies q(c) \ge 1$, $\min(J_j) > d > a$, and $\max(J_j) \le d + (q(c)-1)b < c \implies J_j \subseteq [a, c] = \mathrm{left}(\tau)$;
    - $q(c) < j < q(e) \implies \min(J_j) > c$ (whether $q(c) = 0$ or $q(c) \ge 1$) and $\max(J_j) \le d + (q(e)-1)b < e \implies J_j \subseteq [c+1, e] = \mathrm{right}(\tau)$;
    - $j > q(e) \implies \min(J_j) > d + q(e)b \ge e \implies J_j \subseteq [e+1, n] \subseteq \mathrm{Out}(\tau)$.
  - Since $q(c) < p(a) \le q(e)$, the four exhaustive intervals for $j \in [r] \setminus B(\tau)$ give:
    1. $j < q(c)$ (hence $j < p(a)$): $I_j \subseteq \mathrm{Out}(\tau)$, $J_j \subseteq \mathrm{left}(\tau)$;
    2. $q(c) < j < p(a)$ (hence $j < q(e)$): $I_j \subseteq \mathrm{Out}(\tau)$, $J_j \subseteq \mathrm{right}(\tau)$;
    3. $p(a) < j < q(e)$ (hence $j > q(c)$): $I_j \subseteq \mathrm{left}(\tau)$, $J_j \subseteq \mathrm{right}(\tau)$;
    4. $j > q(e)$ (hence $j > p(a)$): $I_j \subseteq \mathrm{left}(\tau)$, $J_j \subseteq \mathrm{Out}(\tau)$.

In every case, $I_j$ and $J_j$ lie in distinct regions among $\{\mathrm{left}(\tau), \mathrm{right}(\tau), \mathrm{Out}(\tau)\}$. Because conditions (i), (ii), and (iii) depend solely on the restrictions of $w$ to $\mathrm{left}(\tau)$, $\mathrm{right}(\tau)$, and $\mathrm{Out}(\tau)$ respectively, once $z_{-j}$ is fixed, one condition depends only on $u_j$, a second condition depends only on $v_j$, and the third is constant (depends on neither $u_j$ nor $v_j$). Therefore the truth value of $w(u_j, v_j; z_{-j}) \in E_\tau$ factors as $\alpha(u_j) \cdot \beta(v_j)$ for Boolean predicates $\alpha, \beta : \{0, 1\}^b \to \{0, 1\}$, so $E_\tau|_{z_{-j}} = \{u_j : \alpha(u_j) = 1\} \times \{v_j : \beta(v_j) = 1\}$ is a combinatorial rectangle. $\square$

### 3.3. Lindsey's Lemma for Inner Product Modulo 2

**Lemma 3 (Lindsey's Lemma).** *For any integer $b \ge 1$ and any subsets $A, B \subseteq \{0, 1\}^b$,*
$$\left(\sum_{(x, y) \in A \times B} (-1)^{\langle x, y \rangle}\right)^2 \le 2^b |A|\, |B|.$$

*Proof.* Let $H_b \in \{-1, +1\}^{2^b \times 2^b}$ be the symmetric Walsh–Hadamard matrix with entries $(H_b)_{x, y} = (-1)^{\langle x, y \rangle}$ for $x, y \in \{0, 1\}^b$. For any $x, x' \in \{0, 1\}^b$,
$$(H_b^T H_b)_{x, x'} = \sum_{y \in \{0, 1\}^b} (-1)^{\langle x \oplus x', y \rangle} = \prod_{i=1}^b \bigl(1 + (-1)^{x_i \oplus x'_i}\bigr) = 2^b \delta_{x, x'},$$
so $H_b^T H_b = 2^b I_{2^b}$. For the indicator vectors $\mathbf{1}_A, \mathbf{1}_B \in \{0, 1\}^{2^b}$, we have $\|H_b \mathbf{1}_B\|_2^2 = \mathbf{1}_B^T H_b^T H_b \mathbf{1}_B = 2^b \|\mathbf{1}_B\|_2^2 = 2^b |B|$. By the Cauchy–Schwarz inequality on $\mathbb{R}^{2^b}$,
$$\left(\sum_{(x, y) \in A \times B} (-1)^{\langle x, y \rangle}\right)^2 = (\mathbf{1}_A^T H_b \mathbf{1}_B)^2 \le \|\mathbf{1}_A\|_2^2 \, \|H_b \mathbf{1}_B\|_2^2 = 2^b |A|\, |B|. \quad \square$$

### 3.4. Proof of the Lower Bound

**Theorem 2 (Lower Bound).** *$L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$.*

*Proof.* Suppose for contradiction that $L_{\mathrm{xor}} \in \mathrm{BC}(\mathrm{CFL})$. Then there exist an integer $k \ge 0$, context-free languages $L_1, \dots, L_k$, and a Boolean function $B : \{0, 1\}^k \to \{0, 1\}$ such that for every nonempty word $w \in \{0, 1, \$\}^+$,
$$L_{\mathrm{xor}}(w) = B\bigl(\mathbf{1}_{L_1}(w), \dots, \mathbf{1}_{L_k}(w)\bigr).$$
If $k = 0$, $B$ is constant, contradicting $0 \$ 0 \notin L_{\mathrm{xor}}$ and $1 \$ 1 \in L_{\mathrm{xor}}$. Hence $k \ge 1$.

For each $s \in [k]$, let $\mathcal{G}_s = (V_s, \{0, 1, \$\}, R_s, S_s)$ be a CNF grammar generating $L_s \cap \{0, 1, \$\}^+$, and set $V_{\max} := \max_{1 \le s \le k} |V_s| \ge 1$. Set
$$r := 3k + 1, \qquad C := 8 k V_{\max}^3 (6k + 3)^3, \qquad T := \max(6k + 2,\; 4 C^k), \qquad b := (6k + 2) T.$$
Let $n := 2rb + 1 = (6k + 2)b + 1$, $N := |W_{r, b}| = 2^{2rb}$, and $M := 2 V_{\max}^3 n^3$. For each $s \in [k]$, Lemma 2 yields a family $\mathcal{T}_s$ of size $|\mathcal{T}_s| \le 2 |V_s|^3 n^3 \le M$ such that $L_s \cap W_{r, b} = \bigcup_{\tau \in \mathcal{T}_s} E_\tau$, where each $E_\tau$ satisfies the slice rectangle property outside a bad set $B(\tau) \subseteq [r]$ with $|B(\tau)| \le 3$.

**Step 1: $k$-step elimination loop.** We iteratively construct subsets $S_0 \supseteq S_1 \supseteq \cdots \supseteq S_{t_{\mathrm{end}}}$ of $W_{r, b}$, decided language sets $\emptyset = D_0 \subsetneq D_1 \subsetneq \cdots \subsetneq D_{t_{\mathrm{end}}} \subseteq [k]$, and surviving "free" block sets $[r] = F_0 \supseteq F_1 \supseteq \cdots \supseteq F_{t_{\mathrm{end}}}$ maintaining the following invariants at every step $t \ge 0$:
- $|D_t| = t$, and $S_t \subseteq L_s$ for every $s \in D_t$;
- $|F_t| \ge 3(k - t) + 1$;
- $|S_t| \ge (4kM)^{-t} N > 0$;
- for every $j \in F_t$ and every $z_{-j}$, the slice $S_t|_{z_{-j}}$ is a combinatorial rectangle in $\{0, 1\}^b \times \{0, 1\}^b$.

Initialize $S_0 := W_{r, b}$, $D_0 := \emptyset$, $F_0 := [r]$; all four invariants hold trivially since $|F_0| = 3k + 1$ and $W_{r, b}|_{z_{-j}} = \{0, 1\}^b \times \{0, 1\}^b$.

At step $t \in \{0, \dots, k - 1\}$, let $U_t := [k] \setminus D_t$ ($|U_t| = k - t \ge 1$).
- **Case 1 (early termination):** For every $s \in U_t$, $|S_t \cap L_s| < \frac{1}{4k} |S_t|$. Terminate at $t_{\mathrm{end}} := t$ and set
  $$S := S_t, \qquad S^* := S_t \setminus \bigcup_{s \in U_t} L_s, \qquad F := F_t.$$
  By the union bound,
  $$|S^*| \ge |S| - \sum_{s \in U_t} |S \cap L_s| > |S| - |U_t| \cdot \frac{1}{4k} |S| \ge \left(1 - \frac{k}{4k}\right)|S| = \frac{3}{4}|S|.$$
  For every $w \in S^*$, we have $w \in L_s$ for all $s \in D_t$ and $w \notin L_s$ for all $s \in U_t = [k] \setminus D_t$, so the membership vector $(\mathbf{1}_{L_1}(w), \dots, \mathbf{1}_{L_k}(w))$ is constant on $S^*$. Hence $L_{\mathrm{xor}}(w)$ takes a single constant value $c_0 \in \{0, 1\}$ on $S^*$.
- **Case 2 (refinement):** There exists $s^* \in U_t$ such that $|S_t \cap L_{s^*}| \ge \frac{1}{4k} |S_t| > 0$. Since $S_t \subseteq W_{r, b}$ and $L_{s^*} \cap W_{r, b} = \bigcup_{\tau \in \mathcal{T}_{s^*}} E_\tau$ with $|\mathcal{T}_{s^*}| \le M$, we have $S_t \cap L_{s^*} = \bigcup_{\tau \in \mathcal{T}_{s^*}} (S_t \cap E_\tau)$ and $\mathcal{T}_{s^*} \neq \emptyset$. By averaging, there exists $\tau^* \in \mathcal{T}_{s^*}$ with
  $$|S_t \cap E_{\tau^*}| \ge \frac{|S_t \cap L_{s^*}|}{|\mathcal{T}_{s^*}|} \ge \frac{1}{4kM} |S_t|.$$
  Set $S_{t+1} := S_t \cap E_{\tau^*}$, $D_{t+1} := D_t \cup \{s^*\}$, and $F_{t+1} := F_t \setminus B(\tau^*)$. Then:
  - $S_{t+1} \subseteq E_{\tau^*} \subseteq L_{s^*}$ and $S_{t+1} \subseteq S_t \subseteq L_s$ for $s \in D_t$;
  - $|F_{t+1}| \ge |F_t| - |B(\tau^*)| \ge 3(k - t) + 1 - 3 = 3(k - (t + 1)) + 1$;
  - $|S_{t+1}| \ge (4kM)^{-(t+1)} N > 0$;
  - for every $j \in F_{t+1}$ and $z_{-j}$, both $S_t|_{z_{-j}}$ and $E_{\tau^*}|_{z_{-j}}$ are rectangles in $\{0, 1\}^b \times \{0, 1\}^b$, so their intersection $S_{t+1}|_{z_{-j}}$ is also a rectangle.

If Case 2 occurs for all $t = 0, \dots, k - 1$, we reach $t_{\mathrm{end}} = k$ with $D_k = [k]$, $S_k \subseteq \bigcap_{s=1}^k L_s$, $|F_k| \ge 1$, and $|S_k| \ge (4kM)^{-k} N$. Set $S := S^* := S_k$ and $F := F_k$; then $|S^*| = |S| \ge \frac{3}{4}|S|$ and $L_{\mathrm{xor}}$ is constant (say $c_0 \in \{0, 1\}$) on $S^*$.

In either termination mode, we obtain $S^* \subseteq S \subseteq W_{r, b}$, a constant $c_0 \in \{0, 1\}$, and an index $j^* \in F \subseteq [r]$ (since $|F| \ge 1$) such that:
1. $|S| \ge (4kM)^{-k} N > 0$,
2. $|S^*| \ge \frac{3}{4} |S|$,
3. $L_{\mathrm{xor}}(w) = c_0$ for all $w \in S^*$,
4. for every assignment $z \in Z := (\{0, 1\}^b \times \{0, 1\}^b)^{r-1}$ to the blocks $\ell \neq j^*$, the slice $R(z) := S|_z = A(z) \times B(z)$ is a combinatorial rectangle.

**Step 2: Correlation lower bound vs. Lindsey–Cauchy–Schwarz upper bound.** On $S^*$, $(-1)^{c_0 + L_{\mathrm{xor}}(w)} = +1$, while on $S \setminus S^*$, $(-1)^{c_0 + L_{\mathrm{xor}}(w)} \ge -1$. Hence
$$\sum_{w \in S} (-1)^{c_0 + L_{\mathrm{xor}}(w)} \ge |S^*| - (|S| - |S^*|) = 2|S^*| - |S| \ge \frac{1}{2}|S|.$$
Grouping by $z = ((u_\ell, v_\ell))_{\ell \neq j^*} \in Z$ and setting $\sigma(z) := (-1)^{c_0 + \sum_{\ell \neq j^*} \langle u_\ell, v_\ell \rangle} \in \{-1, +1\}$, we have $(-1)^{c_0 + L_{\mathrm{xor}}(w)} = \sigma(z) \cdot (-1)^{\langle u_{j^*}, v_{j^*} \rangle}$, so
$$\frac{1}{2}|S| \le \sum_{z \in Z} \sigma(z) \sum_{(x, y) \in A(z) \times B(z)} (-1)^{\langle x, y \rangle} \le \sum_{z \in Z} \left|\sum_{(x, y) \in A(z) \times B(z)} (-1)^{\langle x, y \rangle}\right|.$$
Squaring both sides and applying Cauchy–Schwarz across $Z$, followed by Lemma 3 (Lindsey's Lemma) on each rectangle $R(z) = A(z) \times B(z)$, gives
$$\frac{1}{4}|S|^2 \le |Z| \sum_{z \in Z} \left(\sum_{(x, y) \in A(z) \times B(z)} (-1)^{\langle x, y \rangle}\right)^2 \le |Z| \sum_{z \in Z} 2^b |A(z)|\,|B(z)| = 2^b |Z| \cdot |S|.$$
Dividing by $|S| > 0$ and substituting $|Z| = 2^{2(r-1)b} = N / 2^{2b}$ and $|S| \ge (4kM)^{-k} N$ yields
$$\frac{1}{4 (4kM)^k} N \le \frac{1}{4} |S| \le 2^b |Z| = \frac{N}{2^b}, \qquad \text{so} \qquad 2^b \le 4 (4kM)^k.$$

**Step 3: Pure-integer arithmetic contradiction.** Since $b \ge 1$, $n = (6k + 2)b + 1 \le (6k + 3)b$, so
$$4kM = 8 k V_{\max}^3 n^3 \le 8 k V_{\max}^3 (6k + 3)^3 b^3 = C b^3,$$
and therefore $4(4kM)^k \le 4 C^k b^{3k}$. Using the elementary inequality $2^m > m$ for every integer $m \ge 0$ (by induction: $2^0 = 1 > 0$, and $2^{m+1} = 2 \cdot 2^m \ge 2(m+1) > m+1$), our choice $T = \max(6k + 2, 4 C^k)$ and $b = (6k + 2)T = 2T + 3k \cdot (2T)$ satisfies:
- $2^{2T} = 2^T \cdot 2^T > (6k + 2) \cdot T = b$, and
- $2^{2T} > 2^T > T \ge 4 C^k$.

Consequently,
$$2^b = 2^{2T} \cdot (2^{2T})^{3k} > (4 C^k) \cdot b^{3k} \ge 4 (4kM)^k,$$
contradicting $2^b \le 4(4kM)^k$. Thus $L_{\mathrm{xor}} \notin \mathrm{BC}(\mathrm{CFL})$. $\square$

---

## 4. Corollary and Verification

**Corollary.** $\mathrm{BC}(\mathrm{CFL}) \subsetneq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$.

*Proof.* $\mathrm{BC}(\mathrm{CFL}) \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ because $\mathrm{CFL} = \mathrm{QGrp}^{\mathrm{un}}\mathrm{FO} \subseteq \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ (`a.tex`, Theorem `cfl`, cited at l. 1463) and $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ is closed under Boolean operations. Strictness follows from Theorems 1 and 2 via $L_{\mathrm{xor}} \in \mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}}) \setminus \mathrm{BC}(\mathrm{CFL})$. $\square$

### Independent Computational Verification

The standalone pure-stdlib, exact-arithmetic script `targets/lautemann-1998-qgrpun-bc-cfl/verify.py` verifies all finite/constructive components of the proof:
1. All five inductive characterizations of the $6$-element groupoid $G_1$ on $\{a, b\}^+$ ($|u| \le 10$) and Lemma 1 across all $9{,}840$ strings in $\{a, b, e\}^+$ ($|w| \le 8$).
2. Direct evaluation of the exact $\mathrm{FO}(\mathrm{QGrp}^{\mathrm{un}})$ sentence $\Phi_{\mathrm{xor}}$ (via CYK evaluation of $G_1$ and $G_2$) against $L_{\mathrm{xor}}$ on all $3{,}279$ strings in $\{0, 1, \$\}^+$ of length $\le 7$, all $256$ balanced words of length $9$ ($m = 4$), and malformed boundary words.
3. Exhaustive verification of the block-region separation in Lemma 2 across all valid descriptors for $r \in \{4, 5\}$, $b \in \{1, 2, 3\}$, plus exact verification of $L(\mathcal{G}) \cap W_{r, b} = \bigcup_{\tau \in \mathcal{T}} E_\tau$, $|\mathcal{T}| \le 2|V|^3 n^3$, and the slice rectangle property for three concrete CNF grammars (palindromes, equal Hamming weight, and an ambiguous union) on $W_{4,1}$ and $W_{2,2}$.
4. Exact integer verification of $H_b^T H_b = 2^b I_{2^b}$ ($b \le 5$), exhaustive squared Lindsey inequality over all pairs $(A, B)$ for $b \in \{1, 2, 3\}$ ($65{,}536$ pairs at $b = 3$) and sampled pairs for $b \in \{4, 5\}$, and the pure-integer threshold contradiction $2^b > 4(4kM)^k$.
