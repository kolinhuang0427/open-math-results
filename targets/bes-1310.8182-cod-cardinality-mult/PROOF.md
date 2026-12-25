# Proof: $(\mathbb{N}, +, \operatorname{cod}(R))$ FO-Defines $\times$ for Every Non-Recognizable Cardinality Relation $R$

**Source problem:** Alexis Bès, *Expansions of MSO by cardinality relations*, *Logical Methods in Computer Science* **9**(4:18):1–17, 2013 (`arXiv:1310.8182v2`, `doi:10.2168/LMCS-9(4:18)2013`, `MSOcard-rev-final301013.tex`, `\section{Open problems}`, paragraph 1).

---

## Theorem

Let $n \ge 1$ and let $R \subseteq \mathcal{F}^n$ be a cardinality relation (where $\mathcal{F}$ is the set of finite subsets of $\mathbb{N}$) such that $\operatorname{cod}(R)$ is not first-order definable in $(\mathbb{N}, +, V_2)$ — equivalently, $R$ is not $\mathrm{WMSO}$-definable in $(\mathbb{N}, <)$. Then multiplication $\times$ is first-order definable in $(\mathbb{N}, +, \operatorname{cod}(R))$. Consequently, $\mathrm{FO}(\mathbb{N}, +, \operatorname{cod}(R))$ is undecidable.

---

## Notation & Preliminaries

- For $x \in \mathbb{N}$, let $s_2(x)$ denote the number of $1$-bits in the binary expansion of $x$ (so $s_2(\operatorname{cod}(X)) = |X|$ for every $X \in \mathcal{F}$, and $s_2 : \mathbb{N} \to \mathbb{N}$ is surjective since $s_2(2^m - 1) = m$).
- Since $R \subseteq \mathcal{F}^n$ is a cardinality relation, there is a unique relation $I(R) \subseteq \mathbb{N}^n$ such that $(X_1, \dots, X_n) \in R \iff (|X_1|, \dots, |X_n|) \in I(R)$. Thus
  $$(x_1, \dots, x_n) \in \operatorname{cod}(R) \iff (s_2(x_1), \dots, s_2(x_n)) \in I(R).$$
- Let $\mathrm{Pow}_2 := \{2^i : i \in \mathbb{N}\}$ and $\mathrm{EqNonZeroBits}(x, y) \iff s_2(x) = s_2(y)$.
- In $(\mathbb{N}, +)$, the constants $0$ ($z + z = z$), $1$ (the unique $u$ with $u \neq 0 \land \forall v\,(v = 0 \lor \exists w\,(v = u + w))$), every fixed natural number $c \in \mathbb{N}$ (via $1 + \dots + 1$), the strict order $x < y$ ($\exists z\, (z \neq 0 \land x + z = y)$), truncated subtraction $x - y$ (for $y \le x$, the unique $z$ with $y + z = x$), and multiplication by any fixed constant $m \in \mathbb{N}$ (in particular $2y + 1 = y + y + 1$) are all FO-definable.
- Note that for all $y \in \mathbb{N}$, $s_2(2y + 1) = s_2(y) + 1$ (shifting bits left by $1$ and inserting a $1$ at bit $0$).
- Note the equivalence between "$\operatorname{cod}(R)$ is not FO-definable in $(\mathbb{N}, +, V_2)$" and "$R$ is not $\mathrm{WMSO}$-definable in $(\mathbb{N}, <)$" (stated in Remark~\ref{rem:FO} of Bès 2013, following Villemaire 1992 / Bruyère et al. 1994). The proof below uses only Theorem~\ref{thm:caract} $(1)\Leftrightarrow(2)$ of Bès 2013 (that $R$ is $\mathrm{WMSO}$-definable in $(\mathbb{N}, <)$ iff $I(R)$ is a recognizable subset of $\mathbb{N}^n$, i.e., a finite union of Cartesian products $E_1 \times \dots \times E_n$ of ultimately periodic subsets of $\mathbb{N}$). Every subsequent step — including defining $\mathrm{Pow}_2$, $\mathrm{EqNonZeroBits}$, $\mathrm{Bit}$, $V_2$, $\mathrm{Exp}$, $\mid$, and $\times$ — is completely self-contained.

---

## Step 1: A Non-Ultimately-Periodic Coordinate and a Non-Constant Slice

Say that a set $S \subseteq \mathbb{N}^n$ is *ultimately periodic in coordinate $i$* ($1 \le i \le n$) if there exist $a_i \in \mathbb{N}$ and $p_i \ge 1$ such that for all $(m_1, \dots, m_n) \in \mathbb{N}^n$ with $m_i \ge a_i$,
$$(m_1, \dots, m_i, \dots, m_n) \in S \iff (m_1, \dots, m_i + p_i, \dots, m_n) \in S.$$

**Lemma 1.** *If $S \subseteq \mathbb{N}^n$ is ultimately periodic in every coordinate $i \in \{1, \dots, n\}$, then $S$ is recognizable (a finite union of products $E_1 \times \dots \times E_n$ of ultimately periodic subsets of $\mathbb{N}$).*

*Proof.* By induction on $n \ge 1$. For $n = 1$, ultimate periodicity in coordinate $1$ is the definition itself. For $n \ge 2$, let $a := \max_{1 \le i \le n} a_i$ and $P := \mathrm{lcm}(p_1, \dots, p_n) \ge 1$. Cover $\mathbb{N}^n$ by the box $[a, \infty)^n$ and the finitely many hyperplanes $H_{i,c} := \{(m_1, \dots, m_n) \in \mathbb{N}^n : m_i = c\}$ for $1 \le i \le n$ and $0 \le c < a$.
- On $[a, \infty)^n$, since $p_i \mid P$ for each $i$, adding $P$ to any coordinate $m_i \ge a$ preserves membership in $S$. Hence $S \cap [a, \infty)^n$ is a finite union (over all tuples $(r_1, \dots, r_n) \in \{0, \dots, P - 1\}^n$ such that $(m_1, \dots, m_n) \in S$ for $m_i \ge a$ with $m_i \equiv r_i \pmod P$) of products $E_{r_1} \times \dots \times E_{r_n}$, where $E_r := \{m \in \mathbb{N} : m \ge a \land m \equiv r \pmod P\}$ is ultimately periodic.
- For each $i \in \{1, \dots, n\}$ and $0 \le c < a$, the $(n - 1)$-ary slice $S_{i,c} := \{(m_1, \dots, \widehat{m_i}, \dots, m_n) : (m_1, \dots, c, \dots, m_n) \in S\}$ is ultimately periodic in each of its $n - 1$ coordinates (with the same parameters $a_j, p_j$). By the induction hypothesis, $S_{i,c}$ is a finite union of products of ultimately periodic sets; inserting the singleton factor $\{c\}$ (which is ultimately periodic with threshold $c + 1$ and period $1$) at coordinate $i$ expresses $S \cap H_{i,c}$ as a finite union of products of ultimately periodic sets.

Taking the union over $[a, \infty)^n$ and all $H_{i,c}$ shows that $S$ is recognizable. $\square$

Since $R$ is not $\mathrm{WMSO}$-definable in $(\mathbb{N}, <)$, Theorem~\ref{thm:caract} implies that $I(R)$ is not recognizable. By Lemma 1, there exists a coordinate $i_0 \in \{1, \dots, n\}$ such that $I(R)$ is **not** ultimately periodic in coordinate $i_0$.

In particular, $I(R)$ is not ultimately periodic in coordinate $i_0$ with $(a_{i_0}, p_{i_0}) = (1, 1)$. Hence there exist fixed constants $c_j \in \mathbb{N}$ ($j \in \{1, \dots, n\} \setminus \{i_0\}$) such that the unary set
$$U := \{k \in \mathbb{N} : (c_1, \dots, c_{i_0 - 1}, k, c_{i_0 + 1}, \dots, c_n) \in I(R)\}$$
is **non-constant on $\{1, 2, 3, \dots\}$**. (If $n = 1$, simply $i_0 = 1$ and $U = I(R)$.) Choose an integer $M \ge 2$ such that $U \cap \{1, \dots, M\}$ is neither $\emptyset$ nor $\{1, \dots, M\}$.

Set $w_j := 2^{c_j} - 1 \in \mathbb{N}$ for each $j \neq i_0$ (so $s_2(w_j) = c_j$). Since each $w_j$ is a fixed constant, the unary predicate
$$\widehat{U}(x) \;\defiff\; \operatorname{cod}(R)(w_1, \dots, w_{i_0 - 1}, x, w_{i_0 + 1}, \dots, w_n)$$
is FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$ and satisfies $\widehat{U}(x) \iff s_2(x) \in U$ for all $x \in \mathbb{N}$.

---

## Step 2: Hamming Connectivity Lemma

**Lemma 2 (Hamming Connectivity Lemma).** *For every integer $b \ge 2$ and every integer $r \in \{1, \dots, 2^b - 1\}$, put $x := 2^b + r$, and let $G_x$ be the undirected graph on vertex set $\{1, \dots, b + 1\}$ whose edges are all pairs $\{s_2(x + y),\, s_2(y) + 1\}$ with $0 \le y < x$ such that $s_2(x + y), s_2(y) + 1 \in \{1, \dots, b + 1\}$. Then all vertices in $\{1, \dots, b\}$ lie in a single connected component of $G_x$.*

*Proof.* Write $O := \{i \in \{0, \dots, b - 1\} : \text{bit } i \text{ of } r \text{ is } 1\}$ and $Z := \{0, \dots, b - 1\} \setminus O$. Let $p := |O|$ and $z := |Z| = b - p$. Since $1 \le r \le 2^b - 1$, we have $1 \le p \le b$ and $0 \le z \le b - 1$. For any $j \in O$, write $z_j := |Z \cap \{0, \dots, j - 1\}| \le z$.

Any subset $Y \subseteq \{0, \dots, b - 1\}$ defines an integer $y := \sum_{i \in Y} 2^i$ satisfying $0 \le y \le 2^b - 1 < x$ and $s_2(y) = |Y|$. Write $u \leftrightarrow v$ to mean that $u$ and $v$ lie in the same connected component of $G_x$ (in particular, if $u = v$ it holds trivially, and if $u \neq v$ with $\{u, v\} \subseteq \{1, \dots, b + 1\}$ and $(u, v) = (s_2(x + y), s_2(y) + 1)$ then $\{u, v\}$ is an edge of $G_x$). Three explicit choices of $Y$ yield:

- **(F1)** For any $k \in \{0, \dots, z\}$, pick $Y \subseteq Z$ with $|Y| = k$. Since $x = 2^b + \sum_{i \in O} 2^i$ and $Y$ is disjoint from $O \cup \{b\}$, there are no carries in $x + y$, so $s_2(x + y) = 1 + p + k$ and $s_2(y) + 1 = 1 + k$. Both lie in $\{1, \dots, b + 1\}$ (as $1 + p + z = b + 1$). Thus:
  $$(1 + k) \leftrightarrow (1 + p + k) \qquad \text{for all } 0 \le k \le z.$$
  Equivalently, $u \leftrightarrow u + p$ whenever $u, u + p \in \{1, \dots, b + 1\}$.

- **(F2)** For any $j \in O$ and any $a \in \{0, \dots, z_j\}$, pick $U \subseteq Z \cap \{0, \dots, j - 1\}$ with $|U| = a$ and set $Y := (Z \setminus U) \cup \{j\}$. Then $s_2(y) + 1 = (z - a) + 1 + 1 = z + 2 - a$, and
  $$x + y = (2^{b+1} - 1) + 2^j - \sum_{i \in U} 2^i = 2^{b+1} + \sum_{i \in \{0, \dots, j - 1\} \setminus U} 2^i,$$
  so $s_2(x + y) = 1 + (j - a) = j + 1 - a$. Since $a \le z_j \le z \le b - 1$ and $z_j \le j$, we have $2 \le z + 2 - a \le b + 1$ and $1 \le j + 1 - a \le b$. Thus:
  $$(j + 1 - a) \leftrightarrow (z + 2 - a) \qquad \text{for all } j \in O,\; 0 \le a \le z_j.$$

- **(F3)** For any $j \in O$, any $q \in Z$ with $j < q < b$, and any $a \in \{0, \dots, z_j\}$, pick $U \subseteq Z \cap \{0, \dots, j - 1\}$ with $|U| = a$ and set $Y := (Z \setminus (\{q\} \cup U)) \cup \{j\}$. Since $q \notin U$, $s_2(y) + 1 = (z - 1 - a) + 1 + 1 = z + 1 - a$, and
  $$x + y = (2^{b+1} - 1) - 2^q + 2^j - \sum_{i \in U} 2^i = \sum_{i = q}^{b} 2^i + \sum_{i \in \{0, \dots, j - 1\} \setminus U} 2^i.$$
  Because $j < q$, the two sums occupy disjoint bit ranges, so $s_2(x + y) = (b + 1 - q) + (j - a) = b + 1 - q + j - a$. Since $q \le b - 1$ (from $q < b$), $q - j \ge 1$, $a \le z_j \le \min(j, z - 1)$ (as $q \in Z$ satisfies $q > j$), and $z \le b - 1$, we have $2 \le (b + 1 - q) + (j - a) = b + 1 - (q - j) - a \le b$ and $2 \le z + 1 - a \le b$, so both values lie in $\{2, \dots, b\}$. Thus:
  $$(b + 1 - q + j - a) \leftrightarrow (z + 1 - a) \qquad \text{for all } j \in O,\; q \in Z \text{ with } j < q < b,\; 0 \le a \le z_j.$$

We now show that $\{1, \dots, b\}$ lies in a single connected component of $G_x$ via three exhaustive cases.

- **Case 1: $z = 0$.** Then $O = \{0, \dots, b - 1\}$. Applying (F2) with $a = 0$ gives $j + 1 \leftrightarrow 2$ for every $j \in \{0, \dots, b - 1\}$, so all of $\{1, \dots, b\}$ lies in the component of $2$.

- **Case 2: $z \ge 1$ and there is no $j \in O$ with $j + 1 \in Z$.** Then $O = \{z, z + 1, \dots, b - 1\}$ and $Z = \{0, \dots, z - 1\}$. Applying (F2) with $a = 0$ connects every $j + 1 \in \{z + 1, \dots, b\}$ to $z + 2$, so the entire interval $\{z + 1, \dots, b\}$ of length $p$ lies in one component $K$. For any $u \in \{1, \dots, z\}$, choose $m := \lceil (z + 1 - u) / p \rceil \ge 1$. Then $z + 1 \le u + mp \le z + p = b$, and each intermediate step $u + (l - 1)p \le z \le z + 1$ ($1 \le l \le m$) is valid in (F1), connecting $u$ to $u + mp \in K$. Thus $\{1, \dots, b\} \subseteq K$.

- **Case 3: $z \ge 1$ and there exists $j \in O$ with $j + 1 \in Z$.** Let $j_0 := \max\{j \in O : j + 1 \in Z\}$, let $z_0 := z_{j_0} = |Z \cap \{0, \dots, j_0 - 1\}|$, and let $t \ge 1$ be maximal such that $\{j_0 + 1, \dots, j_0 + t\} \subseteq Z$. By maximality of $j_0$, every bit in $\{j_0 + t + 1, \dots, b - 1\}$ lies in $O$. Hence $Z \cap \{j_0 + 1, \dots, b - 1\} = \{j_0 + 1, \dots, j_0 + t\}$, and therefore $z = z_0 + t$.

  1. *Contiguous interval $I_0 := \{t, t + 1, \dots, z + 1\}$:* For every $a \in \{0, \dots, z_0\}$, (F3) with $(j_0, j_0 + 1, a)$ gives $(b - a) \leftrightarrow (z + 1 - a)$. Moreover, $z - a \ge z - z_0 = t \ge 1$ and $(z - a) + p = b - a \le b$, so (F1) gives $(z - a) \leftrightarrow (b - a)$. Hence $(z + 1 - a) \leftrightarrow (z - a)$ for every $a \in \{0, \dots, z_0\}$, putting all of $I_0 = \{t, t + 1, \dots, z + 1\}$ into a single component $K$.

  2. *Upper interval $\{p + 1, \dots, b\}$:* Applying (F3) with $j = j_0$, each $q \in \{j_0 + 1, \dots, j_0 + t\}$, and each $a \in \{0, \dots, z_0\}$ connects $b + 1 - (q - j_0) - a$ to $z + 1 - a \in I_0 \subseteq K$. As $q - j_0$ ranges over $\{1, \dots, t\}$ and $a$ ranges over $\{0, \dots, z_0\}$, the sum $(q - j_0) + a$ ranges over all of $\{1, \dots, t + z_0\} = \{1, \dots, z\}$. Thus $\{b + 1 - z, \dots, b\} = \{p + 1, \dots, b\} \subseteq K$.

  3. *Lower interval $\{1, \dots, z + 1\}$:* For every $u \in \{1, \dots, z\}$, we have $u + p \in \{p + 1, \dots, p + z\} = \{p + 1, \dots, b\} \subseteq K$, so (F1) yields $u \in K$. Since $z + 1 \in I_0 \subseteq K$, we obtain
     $$\{1, \dots, z + 1\} \cup \{p + 1, \dots, b\} \subseteq K.$$

  4. *Middle gap $\{z + 2, \dots, p\}$:* If $p \le z + 1$, then $\{1, \dots, z + 1\} \cup \{p + 1, \dots, b\} = \{1, \dots, b\}$ and we are done. Otherwise $z + 2 \le p \le b - 1$. We first verify that $z + 2 \in K$:
     - If $b - 1 \in O$: (F2) with $(b - 1, 0)$ gives $b \leftrightarrow z + 2$; since $b \in \{p + 1, \dots, b\} \subseteq K$, we have $z + 2 \in K$.
     - If $b - 1 \in Z$ and $z_0 \ge 1$: then $j_0 + t = b - 1$, so $j_0 + 1 = b - t = (p + z) - t = p + z_0 \in \{p + 1, \dots, b\} \subseteq K$; (F2) with $(j_0, 0)$ gives $j_0 + 1 \leftrightarrow z + 2$, so $z + 2 \in K$.
     - If $b - 1 \in Z$ and $z_0 = 0$: then $O = \{0, \dots, p - 1\}$, so $0 \in O$; (F2) with $(0, 0)$ gives $1 \leftrightarrow z + 2$; since $1 \in \{1, \dots, z + 1\} \subseteq K$, we have $z + 2 \in K$.

     Hence $\{1, \dots, z + 2\} \subseteq K$. Now take any $k \in \{z + 2, \dots, p\}$. Write $O = \{i_1 < i_2 < \dots < i_p\}$, and apply (F2) with $j := i_k \in O$ and $a := z_{i_k} \in \{0, \dots, z\}$. Since $i_k + 1 - z_{i_k} = 1 + |O \cap \{0, \dots, i_k - 1\}| = k$, we get $k \leftrightarrow z + 2 - z_{i_k}$. As $z + 2 - z_{i_k} \in \{2, \dots, z + 2\} \subseteq K$, it follows that $k \in K$.

  Therefore $\{1, \dots, b\} \subseteq K$. $\square$

---

## Step 3: FO Definition of $\mathrm{Pow}_2$ in $(\mathbb{N}, +, \operatorname{cod}(R))$

Consider the FO-formula in $(\mathbb{N}, +, \operatorname{cod}(R))$:
$$\Psi(x) \;\defiff\; x > 0 \;\land\; \forall y < x\,\bigl(\widehat{U}(x + y) \leftrightarrow \widehat{U}(2y + 1)\bigr).$$

- If $x = 2^i \in \mathrm{Pow}_2$, then for every $0 \le y < 2^i$ the binary expansions of $x$ and $y$ are disjoint, so $s_2(x + y) = 1 + s_2(y) = s_2(2y + 1)$, and thus $\Psi(x)$ holds.
- If $x \ge 2^M$ and $x \notin \mathrm{Pow}_2$, write $x = 2^b + r$ with $b \ge M$ and $1 \le r \le 2^b - 1$. If $\Psi(x)$ held, then for every edge $\{u, v\}$ of $G_x$ (coming from some $0 \le y < x$ with $\{u, v\} = \{s_2(x + y), s_2(y) + 1\}$), we would have $u \in U \iff v \in U$. By Lemma 2, all of $\{1, \dots, M\} \subseteq \{1, \dots, b\}$ lies in one connected component of $G_x$, forcing $U \cap \{1, \dots, M\}$ to be either $\emptyset$ or $\{1, \dots, M\}$ — contradicting the choice of $M$!

Hence the set of false positives $E_{\mathrm{fp}} := \{x \in \{1, \dots, 2^M - 1\} \setminus \mathrm{Pow}_2 : \Psi(x)\}$ is finite, and
$$\mathrm{Pow}_2(x) \;\defiff\; \Psi(x) \;\land\; \bigwedge_{c \in E_{\mathrm{fp}}} (x \neq c)$$
is an exact FO definition of $\mathrm{Pow}_2$ in $(\mathbb{N}, +, \operatorname{cod}(R))$.

---

## Step 4: FO Definition of $\mathrm{EqNonZeroBits}$ in $(\mathbb{N}, +, \operatorname{cod}(R))$

For the non-ultimately-periodic coordinate $i_0$ from Step 1, define the FO-formula $\mathrm{Eq}_{i_0}(x, y)$ in $(\mathbb{N}, +, \operatorname{cod}(R))$ by:
$$\forall z_1, \dots, z_{i_0 - 1}, z_{i_0 + 1}, \dots, z_n\;\forall p, q \in \mathrm{Pow}_2:\;\Bigl[(q \ge p \land p > x \land p > y) \implies \bigl(\operatorname{cod}(R)(\bar{z}[i_0 \mapsto x + q - p]) \leftrightarrow \operatorname{cod}(R)(\bar{z}[i_0 \mapsto y + q - p])\bigr)\Bigr],$$
where $\bar{z}[i_0 \mapsto t]$ denotes $(z_1, \dots, z_{i_0 - 1}, t, z_{i_0 + 1}, \dots, z_n)$. (When $n = 1$, there are no $z_j$ quantifiers.)

For any $x, y \in \mathbb{N}$ and any $p, q \in \mathrm{Pow}_2$ with $q \ge p > \max(x, y)$, write $p = 2^L$ and $q = 2^{L + k}$ ($k \in \mathbb{N}$). Then $q - p = \sum_{j = L}^{L + k - 1} 2^j$ has $k$ ones, all strictly above every $1$-bit of $x$ and $y$, so $s_2(x + q - p) = s_2(x) + k$ and $s_2(y + q - p) = s_2(y) + k$. Conversely, for any $x, y \in \mathbb{N}$ and any $k \in \mathbb{N}$, choosing $L$ with $2^L > \max(x, y)$ and setting $p = 2^L, q = 2^{L+k}$ achieves this shift. Since $s_2 : \mathbb{N} \to \mathbb{N}$ is surjective, $\mathrm{Eq}_{i_0}(x, y)$ holds iff
$$\forall k \in \mathbb{N}\;\forall (m_j)_{j \neq i_0} \in \mathbb{N}^{n-1}:\quad (m_1, \dots, s_2(x) + k, \dots, m_n) \in I(R) \iff (m_1, \dots, s_2(y) + k, \dots, m_n) \in I(R).$$
- If $s_2(x) = s_2(y)$, this holds trivially.
- If $\mathrm{Eq}_{i_0}(x, y)$ held with $s_2(x) \neq s_2(y)$ — say $a := s_2(x) < s_2(y) =: b$ — then for every $(m_1, \dots, m_n) \in \mathbb{N}^n$ with $m_{i_0} \ge a$, setting $k := m_{i_0} - a \ge 0$ gives
  $$(m_1, \dots, m_{i_0}, \dots, m_n) \in I(R) \iff (m_1, \dots, m_{i_0} + (b - a), \dots, m_n) \in I(R),$$
  so $I(R)$ would be ultimately periodic in coordinate $i_0$ (with threshold $a$ and period $b - a \ge 1$), contradicting Step 1!

Hence $\mathrm{Eq}_{i_0}(x, y) \iff s_2(x) = s_2(y) \iff \mathrm{EqNonZeroBits}(x, y)$.

---

## Step 5: FO Definitions of $\mathrm{Bit}$, $V_2$, $\mathrm{ExpPow2}$, and $\mathrm{Exp}$

Using only $+$, $\mathrm{Pow}_2$, and $\mathrm{EqNonZeroBits}$ (all FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$):

1. **Bit predicate $\mathrm{Bit}(p, x)$** ($p = 2^i$ and bit $i$ of $x$ is $1$):
   $$\mathrm{Bit}(p, x) \;\defiff\; p \in \mathrm{Pow}_2 \land p \le x \land \exists q \in \mathrm{Pow}_2\,\bigl(q > x \land \mathrm{EqNonZeroBits}(x,\, (x - p) + q)\bigr).$$
   *Check:* For $p = 2^i \le x$ and $q = 2^L > x$, $s_2((x - p) + q) = s_2(x - p) + 1$. If bit $i$ of $x$ is $1$, then $s_2(x - p) = s_2(x) - 1$, giving equality. If bit $i$ of $x$ is $0$, let $j > i$ be the least bit position $> i$ where bit $j$ of $x$ is $1$ (exists since $p \le x$); subtracting $2^i$ flips bit $j$ from $1$ to $0$ and flips bits $i, \dots, j - 1$ from $0$ to $1$, so $s_2(x - p) = s_2(x) + (j - i) - 1 \ge s_2(x)$, hence $s_2((x - p) + q) \ge s_2(x) + 1 > s_2(x)$.

   *(Remark: this immediately defines $V_2(x) = p \iff (x = 0 \land p = 0) \lor (x > 0 \land \mathrm{Bit}(p, x) \land \forall q \in \mathrm{Pow}_2\, (q < p \implies \neg\mathrm{Bit}(q, x)))$, so Remark~\ref{rem:FO}'s Proposition already yields $\times$. To keep this proof 100% self-contained without relying on Remark~\ref{rem:FO}'s unproved proposition, we define $\times$ directly below.)*

2. **Consecutive $1$-bits and bit-prefix:**
   $$\mathrm{Consec}(u, v, z) \;\defiff\; u, v \in \mathrm{Pow}_2 \land u < v \land \mathrm{Bit}(u, z) \land \mathrm{Bit}(v, z) \land \forall w \in \mathrm{Pow}_2\,\bigl((u < w \land w < v) \implies \neg\mathrm{Bit}(w, z)\bigr),$$
   $$r = \mathrm{prefix}(a, p) \;\defiff\; r \le a \land \forall q \in \mathrm{Pow}_2\,\bigl(\mathrm{Bit}(q, r) \iff (q \le p \land \mathrm{Bit}(q, a))\bigr).$$
   Note that for $u = 2^i < 2^j = v$, we have $v - u = \sum_{l=i}^{j-1} 2^l$, so $s_2(v - u) = j - i$.

3. **Double exponential on $\mathrm{Pow}_2$, $\mathrm{ExpPow2}(p, v)$** ($p = 2^r \in \mathrm{Pow}_2$ and $v = 2^p = 2^{2^r}$):
   $$\begin{aligned}
   \mathrm{ExpPow2}(p, v) \;\defiff\; p \in \mathrm{Pow}_2 \land v \in \mathrm{Pow}_2 \land \exists u \in \mathbb{N}\,\Bigl[&\neg\mathrm{Bit}(1, u) \land \mathrm{Bit}(2, u) \land \mathrm{Bit}(v, u) \\
   &\land \forall q \in \mathrm{Pow}_2\,(q > v \implies \neg\mathrm{Bit}(q, u)) \\
   &\land \forall q_1, q_2 \in \mathrm{Pow}_2\,\bigl(\mathrm{Consec}(q_1, q_2, u) \implies \mathrm{EqNonZeroBits}(q_2 - q_1,\, q_1 - 1)\bigr) \\
   &\land \mathrm{EqNonZeroBits}(u,\, 2p - 1)\Bigr].
   \end{aligned}$$
   *Check:* The first four conjuncts state that the $1$-bits of $u$ form an increasing sequence $2^{e_0} < 2^{e_1} < \dots < 2^{e_m}$ with $e_0 = 1$ and $2^{e_m} = v$. The fifth conjunct asserts $e_{l+1} - e_l = s_2(2^{e_{l+1}} - 2^{e_l}) = s_2(2^{e_l} - 1) = e_l$, i.e., $e_{l+1} = 2e_l$, so $e_l = 2^l$ for all $0 \le l \le m$ and $v = 2^{2^m}$. Writing $p = 2^r$, we have $s_2(2p - 1) = s_2(2^{r+1} - 1) = r + 1$, while $s_2(u) = m + 1$. Thus the last conjunct holds iff $m = r$, i.e., $v = 2^{2^r} = 2^p$. (Conversely, $u = \sum_{l=0}^r 2^{2^l}$ witnesses $\mathrm{ExpPow2}(2^r, 2^{2^r})$.)

4. **Exponential $\mathrm{Exp}(a, w)$** ($w = 2^a$ for all $a \in \mathbb{N}$):
   For $a = 0$, require $w = 1$. For $a > 0$, require $w \in \mathrm{Pow}_2$ and $\exists y \in \mathbb{N}$ such that:
   - $\mathrm{Bit}(w, y)$, $\forall q \in \mathrm{Pow}_2\, (q > w \implies \neg\mathrm{Bit}(q, y))$, and $\mathrm{EqNonZeroBits}(a, y)$ (so $a$ and $y$ have the same number $m := s_2(a) \ge 1$ of $1$-bits, say $p_1 < \dots < p_m$ for $a$ and $t_1 < \dots < t_m = w$ for $y$);
   - letting $p_1$ be the least $1$-bit of $a$ and $t_1$ be the least $1$-bit of $y$, $\mathrm{ExpPow2}(p_1, t_1)$ holds;
   - for every pair $(p', p)$ with $\mathrm{Consec}(p', p, a)$, if $t', t \in \mathrm{Pow}_2$ are the (unique) $1$-bits of $y$ satisfying $\mathrm{EqNonZeroBits}(\mathrm{prefix}(a, p'), \mathrm{prefix}(y, t'))$ and $\mathrm{EqNonZeroBits}(\mathrm{prefix}(a, p), \mathrm{prefix}(y, t))$, and $v$ satisfies $\mathrm{ExpPow2}(p, v)$, then $\mathrm{EqNonZeroBits}(t - t', v - 1)$.

   *Check:* As $t$ ranges over $t_1 < \dots < t_m$, $s_2(\mathrm{prefix}(y, t_k)) = k$ takes each value in $\{1, \dots, m\}$ exactly once, uniquely matching $t_k$ with $p_k$. By induction on $k = 1, \dots, m$: for $k = 1$, $t_1 = 2^{p_1}$; for $k \ge 2$, $\log_2 t_k - \log_2 t_{k-1} = s_2(t_k - t_{k-1}) = s_2(2^{p_k} - 1) = p_k$, so $\log_2 t_k = p_1 + \dots + p_k$. At $k = m$, $t_m = w$ gives $\log_2 w = p_1 + \dots + p_m = a$, i.e., $w = 2^a$. (Conversely, $y = \sum_{k=1}^m 2^{p_1 + \dots + p_k}$ witnesses $\mathrm{Exp}(a, 2^a)$.)

---

## Step 6: FO Definitions of Divisibility, Squaring, and Multiplication

1. **Divisibility $a \mid b$** (for $a, b \ge 1$):
   $$a \mid b \;\defiff\; \exists p_a, p_b, z \in \mathbb{N}\,\Bigl[\mathrm{Exp}(a, p_a) \land \mathrm{Exp}(b, p_b) \land \mathrm{Bit}(1, z) \land \mathrm{Bit}(p_b, z) \land \forall q \in \mathrm{Pow}_2\,(q > p_b \implies \neg\mathrm{Bit}(q, z)) \land \forall u, v \in \mathrm{Pow}_2\,\bigl(\mathrm{Consec}(u, v, z) \implies \mathrm{EqNonZeroBits}(v - u,\, p_a - 1)\bigr)\Bigr].$$
   *Check:* The $1$-bits of $z$ are $2^{e_0} < 2^{e_1} < \dots < 2^{e_k}$ with $e_0 = 0$, $e_k = b$, and $e_{l+1} - e_l = s_2(2^{e_{l+1}} - 2^{e_l}) = s_2(2^a - 1) = a$ for all $0 \le l < k$. Such a sequence exists iff $b = ka$ for some integer $k \ge 1$ (since $b \ge 1$), i.e., iff $a \mid b$.

2. **Least common multiple $\mathrm{lcm}(a, b) = L$** (for $a, b \ge 1$):
   $$\mathrm{Lcm}(a, b, L) \;\defiff\; L > 0 \land a \mid L \land b \mid L \land \forall m\,\bigl((0 < m \land m < L) \implies \neg(a \mid m \land b \mid m)\bigr).$$

3. **Squaring $y = x^2$:**
   $$\mathrm{Sq}(x, y) \;\defiff\; (x = 0 \land y = 0) \;\lor\; \bigl(x > 0 \land \mathrm{Lcm}(x, x + 1, y + x)\bigr).$$
   *Check:* For every integer $x \ge 1$, $\gcd(x, x + 1) = 1$, so $\mathrm{lcm}(x, x + 1) = x(x + 1) = x^2 + x$.

4. **Multiplication $c = a \cdot b$:**
   $$\mathrm{Mul}(a, b, c) \;\defiff\; \exists s_a, s_b, s_{ab} \in \mathbb{N}\,\bigl(\mathrm{Sq}(a, s_a) \land \mathrm{Sq}(b, s_b) \land \mathrm{Sq}(a + b, s_{ab}) \land c + c + s_a + s_b = s_{ab}\bigr).$$
   *Check:* Since $(a + b)^2 = a^2 + b^2 + 2ab$, the unique $c \in \mathbb{N}$ satisfying $2c + a^2 + b^2 = (a + b)^2$ is $c = a \cdot b$.

Therefore $\times$ is FO-definable in $(\mathbb{N}, +, \operatorname{cod}(R))$, and hence $\mathrm{FO}(\mathbb{N}, +, \operatorname{cod}(R))$ interprets standard first-order arithmetic $(\mathbb{N}, +, \times)$ and is undecidable. $\blacksquare$
