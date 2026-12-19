# Proof of Mark Wildon's Conjecture 8.3 (`arXiv:1412.4247v1`)

## 1. Exact Statement and Source

- **Primary source:** Mark Wildon, *"Searching for knights and spies: a majority/minority game"*, `arXiv:1412.4247v1` (`MinorityGame19.tex`, submitted 13 December 2014; revised 7 May 2016 as `MinorityGame23.pdf`, Section 8.2, p. 21). The majority-game framework and statistics $SW_e(M)$ refer to J. R. Britnell and M. Wildon, *"The majority game with an arbitrary majority"*, *Discrete Appl. Math.* 192 (2015), 25–39 (`arXiv:1402.5913`).
- **Verbatim statement (`MinorityGame19.tex`, Section 8.2, Conjecture 8.3 / `\label{conj:val21}`):**
  > **Conjecture 8.3.** Let $k, a \in \mathbf{N}$ be such that $a < k$. Then $V_1(\{2^a, 1^{2k-2a-1}\}) = B(k-1) + 1$.
- **Conditional corollary (`MinorityGame19.tex`, Section 8.2, Corollary 8.4 / `\label{cor:cor}`):**
  > **Corollary 8.4 (Conditional on Conjecture 8.3).** Let $k$ be even and let $n = 2k-1$. Suppose that spies are unconstrained and that a spy is known to be present. If $k \ge 4$ then there is no questioning strategy that will both find a knight by question $K(n, k) = n - 1 - B(k - 1)$ and find a spy by question $T^\star_S(n, k) = n - 1$ *(written $T_S^?(n, k)$ in the May 2016 revision `MinorityGame23.pdf`)*.

Here $B(m)$ denotes the number of $1$-bits in the binary expansion of a non-negative integer $m$ (with $B(0) = 0$). We prove Conjecture 8.3 for all integers $k \ge 1$ and $0 \le a < k$ (covering both conventions $0 \in \mathbf{N}$ and $0 \notin \mathbf{N}$), thereby also establishing Corollary 8.4 unconditionally.

---

## 2. Game-Tree Formulation and Zero-Weight Invariance

In the majority game with excess $e \in \mathbb{Z}_{\ge 1}$ (when all spies always lie), a position is represented by a finite multiset $M$ of non-negative integer component weights with total weight
$$\|M\| \;:=\; \sum_{c \in M} c \;=\; 2s + e, \qquad s \in \mathbb{Z}_{\ge 0}.$$
Here $s = (\|M\| - e)/2$ is the remaining spy budget (the maximum number of additional spies that may be placed on the larger colour classes of the components of the question graph). By Lemma 4.1 of Wildon (`arXiv:1412.4247v1`, citing Britnell–Wildon, Section 2), a component of weight $c \in M$ has unambiguous identities (its majority side consists of knights) if and only if $c \ge s + 1$. Since $\|M\| = 2s + e \ge 2s + 1 \ge 1$, every valid position has $M \neq \emptyset$, and if $|M| = 1$ or $s = 0$ then $\max(M) \ge 2s + 1 > s$.

Any question asked within a single component adds a redundant cycle without changing $M$ or $s$, and is therefore strictly suboptimal. Any question between two distinct components of weights $a \le b$ replaces $\{a, b\}$ by:
- $\{a + b\}$ with unchanged spy budget $s$ if the adversary aligns their majority sides (`SAME`), or
- $\{b - a\}$ with reduced spy budget $s - a$ if the adversary opposes their majority sides (`DIFF`).

Notice that both moves preserve the excess $e = \|M\| - 2s \ge 1$, decrease the component count $|M|$ by exactly $1$ (keeping a $0$-weight component when $a = b$ and `DIFF` occurs), and preserve $s - a \ge 0$ whenever $(M, s)$ is non-terminal (since non-terminal means $\max(M) \le s$, so $a \le b \le s$).

Accordingly, for every finite multiset $M$ of non-negative integers and every integer $s \ge 0$ with $\|M\| \ge 2s + 1$, define the minimax question count $W(M, s) \in \mathbb{Z}_{\ge 0}$ recursively by:
- **Terminal:** If $\max(M) > s$, then $W(M, s) = 0$.
- **Non-terminal:** If $\max(M) \le s$ (which forces $|M| \ge 2$), then
  $$W(M, s) \;=\; 1 + \min_{\substack{\{a, b\} \subseteq M \\ a \le b}} \max\Bigl(W\bigl((M \setminus \{a, b\}) \sqcup \{a + b\},\; s\bigr),\;\; W\bigl((M \setminus \{a, b\}) \sqcup \{b - a\},\; s - a\bigr)\Bigr),$$
  where $\{a, b\} \subseteq M$ denotes choosing two elements from the multiset $M$ (possibly equal in value if multiplicity $\ge 2$).

Since every move reduces $|M|$ by $1$, the number of components remaining at termination under optimal play is
$$V_e(M) \;=\; |M| - W\bigl(M,\; (\|M\| - e)/2\bigr).$$

### Lemma 0 (Zero-Weight Invariance)
For every finite multiset $M$ of non-negative integers and every $s \in \mathbb{Z}_{\ge 0}$ with $\|M\| \ge 2s + 1$,
$$W(M \sqcup \{0\},\; s) \;=\; W(M,\; s).$$

*Proof.* We induct on $|M| \ge 1$. Since $s \ge 0$, we have $\max(M \sqcup \{0\}) = \max(M)$, so $(M \sqcup \{0\}, s)$ is terminal if and only if $(M, s)$ is terminal; in that case both values are $0$.

Assume both positions are non-terminal. For any query $\{a, b\} \subseteq M$ ($a \le b$), both resulting children of $(M \sqcup \{0\}, s)$ are obtained from the corresponding children of $(M, s)$ by adjoining $0$, so by the induction hypothesis they have the exact same $W$-values. Minimizing over $\{a, b\} \subseteq M$ gives $W(M \sqcup \{0\}, s) \le W(M, s)$. Conversely, any query in $M \sqcup \{0\}$ either lies in $M$ (yielding cost at least $W(M, s)$ by the induction hypothesis) or pairs the distinguished $0$ with some $c \in M$; in the latter case $c + 0 = c - 0 = c$ and $s - 0 = s$, so both replies return $(M, s)$, yielding cost $1 + W(M, s) > W(M, s)$. Hence $W(M \sqcup \{0\}, s) \ge W(M, s)$. $\square$

*(Remark: Lemma 0 confirms that keeping vs. discarding $0$-weight components leaves $W(M, s)$ completely unchanged; keeping them makes $|M|$ drop by exactly $1$ on every move, which aligns directly with $V_e(M) = |M| - W(M, s)$ and with the generating functions below.)*

---

## 3. Saks–Werman / Britnell–Wildon Lower Bounds for $e \in \{1, 2\}$

Write $v_2(n)$ for the $2$-adic valuation of an integer $n$, with the convention $v_2(0) = +\infty$.

### Lemma 1 (Generating-Function Lower Bounds for $e = 1, 2$)
Let $e \in \{1, 2\}$, let $s \in \mathbb{Z}_{\ge 0}$, and let $M$ be a finite multiset of non-negative integers with $\|M\| = 2s + e$. Define the integer
$$D_e(M, s) \;:=\; [x^s]\, (1 + x)^{-e} \prod_{c \in M} (1 + x^c) \;\in\; \mathbb{Z},$$
where $[x^s]$ extracts the coefficient of $x^s$ in $\mathbb{Z}[[x]]$. Then
$$W(M, s) \;\ge\; |M| - v_2\bigl(D_e(M, s)\bigr) - e.$$

*Proof.* We verify three facts.

1. **Transition identity.** Suppose $(M, s)$ is non-terminal and $\{a, b\} \subseteq M$ with $a \le b$. Write $M = R \sqcup \{a, b\}$. Since $a \le b \le \max(M) \le s$, we have $s - a \ge 0$. From the polynomial identity
   $$(1 + x^a)(1 + x^b) \;=\; (1 + x^{a+b}) + x^a(1 + x^{b-a}),$$
   multiplying by $(1 + x)^{-e} \prod_{c \in R} (1 + x^c)$ and extracting $[x^s]$ yields
   $$D_e(M, s) \;=\; D_e\bigl(R \sqcup \{a + b\},\; s\bigr) \;+\; D_e\bigl(R \sqcup \{b - a\},\; s - a\bigr).$$
   Notice that $\|R \sqcup \{a + b\}\| = 2s + e$ and $\|R \sqcup \{b - a\}\| = 2(s - a) + e$, and both children have cardinality $|M| - 1$.

2. **Terminal divisibility.** Suppose $(M, s)$ is terminal, so there exists an element $c^* \in M$ with $c^* \ge s + 1$. Set $R := M \setminus \{c^*\}$ (removing one copy of $c^*$, so $|R| = |M| - 1$) and
   $$P(x) \;:=\; \prod_{c \in R} (1 + x^c) \;=\; \sum_{k=0}^{d} p_k x^k, \qquad d = \deg P = \|R\| = (2s + e) - c^* \le s + e - 1.$$
   Because $c^* \ge s + 1$, we have $1 + x^{c^*} \equiv 1 \pmod{x^{s+1}}$, and therefore $D_e(M, s) = [x^s]\, (1 + x)^{-e} P(x)$.
   - **Case $e = 1$:** Here $d \le s$ and $(1 + x)^{-1} = \sum_{j=0}^{\infty} (-1)^j x^j$, so
     $$D_1(M, s) \;=\; \sum_{k=0}^{s} (-1)^{s - k} p_k \;=\; (-1)^s P(-1) \;=\; (-1)^s \prod_{c \in R} \bigl(1 + (-1)^c\bigr).$$
     Each of the $|R| = |M| - 1$ factors equals either $0$ (if $c$ is odd) or $2$ (if $c$ is even), so $2^{|M| - 1} \mid D_1(M, s)$, i.e., $v_2(D_1(M, s)) \ge |M| - 1$.
   - **Case $e = 2$:** Here $d \le s + 1$ and $(1 + x)^{-2} = \sum_{j=0}^{\infty} (-1)^j (j + 1) x^j$, so
     $$D_2(M, s) \;=\; \sum_{k=0}^{s} (-1)^{s - k} (s - k + 1) p_k \;=\; (-1)^s \sum_{k=0}^{s + 1} (s + 1 - k)(-1)^k p_k,$$
     where including the $k = s + 1$ term adds $0$. Since $p_k = 0$ for all $k > d$ and $d \le s + 1$, we have $\sum_{k=0}^{s+1} (-1)^k p_k = P(-1)$ and $-\sum_{k=0}^{s+1} k (-1)^k p_k = \sum_{k=1}^{s+1} k (-1)^{k-1} p_k = P'(-1)$, giving
     $$D_2(M, s) \;=\; (-1)^s \Bigl((s + 1) P(-1) + P'(-1)\Bigr).$$
     If $|M| \le 2$, then $|M| - 2 \le 0 \le v_2(D_2(M, s))$ holds immediately since $D_2(M, s) \in \mathbb{Z}$. If $|M| \ge 3$, write $R = \{c_1, \dots, c_m\}$ with $m = |M| - 1 \ge 2$. Then $P(-1) = \prod_{i=1}^m (1 + (-1)^{c_i})$ is divisible by $2^m$ (hence by $2^{m - 1}$), and by the product rule,
     $$P'(-1) \;=\; \sum_{j=1}^{m} c_j (-1)^{c_j - 1} \prod_{i \neq j} \bigl(1 + (-1)^{c_i}\bigr),$$
     in which every product over $i \neq j$ has $m - 1$ factors from $\{0, 2\}$ and is therefore divisible by $2^{m - 1}$. Hence $2^{m - 1} = 2^{|M| - 2} \mid D_2(M, s)$, so $v_2(D_2(M, s)) \ge |M| - 2$.

3. **Induction on $|M|$.** If $(M, s)$ is terminal, then $W(M, s) = 0 \ge |M| - v_2(D_e(M, s)) - e$ by Step 2. If $(M, s)$ is non-terminal, consider any query $\{a, b\} \subseteq M$ ($a \le b$). By Step 1 and the ultrametric inequality $v_2(X + Y) \ge \min(v_2(X), v_2(Y))$, at least one of the two children $(M', s')$ satisfies $v_2(D_e(M', s')) \le v_2(D_e(M, s))$ (this holds trivially if $D_e(M, s) = 0$, as $v_2(0) = +\infty$). Since $|M'| = |M| - 1$, the induction hypothesis gives
   $$1 + W(M', s') \;\ge\; 1 + \bigl((|M| - 1) - v_2(D_e(M', s')) - e\bigr) \;\ge\; |M| - v_2\bigl(D_e(M, s)\bigr) - e.$$
   Taking the maximum over the two replies and then the minimum over all queries yields $W(M, s) \ge |M| - v_2(D_e(M, s)) - e$. $\square$

---

## 4. Exact $2$-Adic Valuation via Legendre/Kummer

### Lemma 2 (Exact $2$-Adic Valuation of $S(r, a)$)
For integers $r \ge 0$ and $0 \le a \le r$, define
$$S(r, a) \;:=\; [x^r]\, (1 + x)^{2(r - a)} (1 + x^2)^a.$$
Then
$$S(r, a) \;=\; \sum_{j=0}^{a} (-2)^j \binom{a}{j} \binom{2(r - j)}{r - j}.$$
Moreover, whenever $r$ is even or $a$ is even, we have $v_2(S(r, a)) = B(r)$.

*Proof.* Writing $1 + x^2 = (1 + x)^2 - 2x$ and expanding by the binomial theorem gives
$$(1 + x)^{2(r - a)} (1 + x^2)^a \;=\; \sum_{j=0}^{a} (-2)^j \binom{a}{j} x^j (1 + x)^{2(r - j)}.$$
Since $0 \le j \le a \le r$, we have $r - j \ge 0$ for every term, and extracting $[x^r]$ yields $S(r, a) = \sum_{j=0}^{a} T_j$, where $T_j := (-2)^j \binom{a}{j} \binom{2(r - j)}{r - j}$.

Recall Legendre's formula: for every integer $m \ge 0$ with binary expansion $m = \sum_{i \ge 0} b_i 2^i$ ($b_i \in \{0, 1\}$),
$$v_2(m!) \;=\; \sum_{\ell \ge 1} \left\lfloor \frac{m}{2^{\ell}} \right\rfloor \;=\; \sum_{i \ge 0} b_i (2^i - 1) \;=\; m - B(m).$$
This yields four immediate consequences:
- $v_2\binom{2m}{m} = (2m - B(2m)) - 2(m - B(m)) = B(m)$ (since $B(2m) = B(m)$). Thus $v_2(T_0) = v_2\binom{2r}{r} = B(r)$.
- For every $1 \le j \le r$, since $\binom{r}{j} \in \mathbb{Z}_{\ge 1}$, we have $0 \le v_2\binom{r}{j} = B(j) + B(r - j) - B(r)$, so $B(r - j) \ge B(r) - B(j)$.
- For every $j \ge 2$, the binary expansion $j = \sum_{i \ge 0} b_i 2^i$ has $b_i = 1$ for at least one $i \ge 1$, so $j - B(j) = \sum_{i \ge 1} b_i (2^i - 1) \ge 2^1 - 1 = 1$. Hence for all $2 \le j \le a$,
  $$v_2(T_j) \;\ge\; j + B(r - j) \;\ge\; B(r) + \bigl(j - B(j)\bigr) \;\ge\; B(r) + 1.$$
- For $j = 1$ (which occurs only when $a \ge 1$, hence $r \ge 1$): subtracting $1$ from $r$ clears the lowest $1$-bit (at position $v_2(r)$) and sets the $v_2(r)$ trailing $0$-bits to $1$, so $B(r - 1) = B(r) - 1 + v_2(r)$. Therefore
  $$v_2(T_1) \;=\; 1 + v_2(a) + B(r - 1) \;=\; B(r) + v_2(a) + v_2(r).$$
  If $r$ is even ($v_2(r) \ge 1$) or $a \ge 2$ is even ($v_2(a) \ge 1$), then $v_2(T_1) \ge B(r) + 1$.

Thus, whenever $r$ is even or $a$ is even, we have $v_2(T_0) = B(r)$ and $v_2(T_j) \ge B(r) + 1$ for every $1 \le j \le a$. By the ultrametric property of $v_2$, it follows that $v_2(S(r, a)) = B(r)$. $\square$

---

## 5. Two-Sided Unit Monotonicity

The key bridge from the odd-odd case ($r$ odd, $a$ odd, $e = 1$) to the even-even case ($r_0 = r - 1$ even, $a_0 = a - 1$ even, $e = 2$) is the following elementary monotonicity theorem.

### Lemma 3 (Two-Sided Unit Monotonicity)
Let $R$ be any finite multiset of non-negative integers and let $c, s \in \mathbb{Z}_{\ge 0}$ satisfy $\|R\| + c \ge 2s + 2$. Then:
1. **$\mathbf{(I_+)}$** $W(R \sqcup \{c + 1\},\; s + 1) \;\ge\; W(R \sqcup \{c\},\; s)$.
2. **$\mathbf{(I_-)}$** If $c \ge 1$, then $W(R \sqcup \{c - 1\},\; s) \;\ge\; W(R \sqcup \{c\},\; s)$.

*(Note that in both inequalities, all multisets appearing satisfy the validity requirement $\text{sum} \ge 2 \cdot \text{budget} + 1$: specifically $\|R \sqcup \{c+1\}\| = \|R\| + c + 1 \ge 2(s + 1) + 1$, $\|R \sqcup \{c\}\| = \|R\| + c \ge 2s + 2 > 2s + 1$, and for $c \ge 1$, $\|R \sqcup \{c-1\}\| = \|R\| + c - 1 \ge 2s + 1$.)*

*Proof.* We prove $\mathbf{(I_+)}$ and $\mathbf{(I_-)}$ simultaneously by mutual induction on $|R| \ge 0$.

**Base case $|R| = 0$.** Here $R = \emptyset$ and $c \ge 2s + 2 > s$. Hence $R \sqcup \{c\}$ is already terminal ($W(R \sqcup \{c\}, s) = 0$), and both inequalities hold trivially since $W \ge 0$.

**Inductive step ($|R| \ge 1$).** Assume $\mathbf{(I_+)}$ and $\mathbf{(I_-)}$ hold for all multisets of cardinality $|R| - 1$. In both parts, if $(R \sqcup \{c\}, s)$ is terminal then $W(R \sqcup \{c\}, s) = 0$ and the desired inequality is trivial. Assume therefore that $(R \sqcup \{c\}, s)$ is **non-terminal**, which means:
$$x \le s \quad \text{for every } x \in R, \qquad\text{and}\qquad c \le s.$$

**Proof of $\mathbf{(I_+)}$ for $R$.** Set $M^+ := R \sqcup \{c + 1\}$ (budget $s + 1$) and $M^- := R \sqcup \{c\}$ (budget $s$). Since $\max(R) \le s < s + 1$ and $c + 1 \le s + 1$, $(M^+, s + 1)$ is also non-terminal. Consider any query in $M^+$:

- *Subcase 1: Query $\{x, y\} \subseteq R$ with $x \le y$.* Write $R = Q \sqcup \{x, y\}$. Compare with the same query $\{x, y\}$ in $(M^-, s)$:
  - On `SAME`, $M^+$ goes to $(Q \sqcup \{x + y, c + 1\}, s + 1)$ and $M^-$ goes to $(Q \sqcup \{x + y, c\}, s)$. Setting $R' = Q \sqcup \{x + y\}$ ($|R'| = |R| - 1$), we have $\|R'\| + c = \|R\| + c \ge 2s + 2$, so induction $\mathbf{(I_+)}$ gives $W(M^+_{\text{same}}, s + 1) \ge W(M^-_{\text{same}}, s)$.
  - On `DIFF`, $M^+$ goes to $(Q \sqcup \{y - x, c + 1\}, s - x + 1)$ and $M^-$ goes to $(Q \sqcup \{y - x, c\}, s - x)$. Setting $R' = Q \sqcup \{y - x\}$ ($|R'| = |R| - 1$) and $s' = s - x \ge 0$ (as $x \le s$), we have $\|R'\| + c = \|R\| + c - 2x \ge 2(s - x) + 2 = 2s' + 2$, so induction $\mathbf{(I_+)}$ gives $W(M^+_{\text{diff}}, s - x + 1) \ge W(M^-_{\text{diff}}, s - x)$.

- *Subcase 2: Query pairs the distinguished element $c + 1$ with some $x \in R$.* Write $R = Q \sqcup \{x\}$ ($|Q| = |R| - 1$). Compare with the query $\{c, x\}$ in $(M^-, s)$:
  - On `SAME`, $M^+$ goes to $(Q \sqcup \{c + x + 1\}, s + 1)$ and $M^-$ goes to $(Q \sqcup \{c + x\}, s)$. With $c' = c + x \ge 0$, we have $\|Q\| + c' = \|R\| + c \ge 2s + 2$, so induction $\mathbf{(I_+)}$ gives $W(Q \sqcup \{c + x + 1\}, s + 1) \ge W(Q \sqcup \{c + x\}, s)$.
  - On `DIFF`, there are two sub-subcases:
    - If $x \le c$ (so $x < c + 1$): $M^+$ goes to $(Q \sqcup \{c - x + 1\}, s - x + 1)$ and $M^-$ goes to $(Q \sqcup \{c - x\}, s - x)$. Here $c' = c - x \ge 0$, $s' = s - x \ge 0$ (as $x \le s$), and $\|Q\| + c' = \|R\| + c - 2x \ge 2s' + 2$. By induction $\mathbf{(I_+)}$, $W(Q \sqcup \{c - x + 1\}, s - x + 1) \ge W(Q \sqcup \{c - x\}, s - x)$.
    - If $x \ge c + 1$ (so $x > c$): $M^+$ goes to $(Q \sqcup \{x - c - 1\}, (s + 1) - (c + 1)) = (Q \sqcup \{x - c - 1\}, s - c)$ and $M^-$ goes to $(Q \sqcup \{x - c\}, s - c)$. Here $c' = x - c \ge 1$, $s' = s - c \ge 0$ (as $c \le s$), and $\|Q\| + c' = (\|R\| - x) + (x - c) = \|R\| - c = (\|R\| + c) - 2c \ge 2s' + 2$. By induction $\mathbf{(I_-)}$, $W(Q \sqcup \{x - c - 1\}, s - c) \ge W(Q \sqcup \{x - c\}, s - c)$.

In both subcases, the query in $(M^+, s + 1)$ has worst-case cost at least that of the corresponding query in $(M^-, s)$, which is at least $W(M^-, s)$. Minimizing over all queries in $M^+$ gives $W(M^+, s + 1) \ge W(M^-, s)$.

**Proof of $\mathbf{(I_-)}$ for $R$ (with $c \ge 1$).** Set $M^+ := R \sqcup \{c - 1\}$ (budget $s$) and $M^- := R \sqcup \{c\}$ (budget $s$). Since $\max(R) \le s$ and $c - 1 < c \le s$, $(M^+, s)$ is non-terminal. Consider any query in $M^+$:

- *Subcase 1: Query $\{x, y\} \subseteq R$ with $x \le y$.* Write $R = Q \sqcup \{x, y\}$ and compare with $\{x, y\}$ in $(M^-, s)$:
  - On `SAME`: $R' = Q \sqcup \{x + y\}$ ($|R'| = |R| - 1$) satisfies $\|R'\| + c = \|R\| + c \ge 2s + 2$; induction $\mathbf{(I_-)}$ applies.
  - On `DIFF`: $R' = Q \sqcup \{y - x\}$ ($|R'| = |R| - 1$) and $s' = s - x \ge 0$ satisfy $\|R'\| + c = \|R\| + c - 2x \ge 2s' + 2$; induction $\mathbf{(I_-)}$ applies.

- *Subcase 2: Query pairs the distinguished element $c - 1$ with some $x \in R$.* Write $R = Q \sqcup \{x\}$ ($|Q| = |R| - 1$) and compare with $\{c, x\}$ in $(M^-, s)$:
  - On `SAME`: $M^+$ goes to $(Q \sqcup \{c + x - 1\}, s)$ and $M^-$ goes to $(Q \sqcup \{c + x\}, s)$. Here $c' = c + x \ge 1$ and $\|Q\| + c' = \|R\| + c \ge 2s + 2$; induction $\mathbf{(I_-)}$ applies.
  - On `DIFF`:
    - If $x \le c - 1$ (so $x < c$): $M^+$ goes to $(Q \sqcup \{c - x - 1\}, s - x)$ and $M^-$ goes to $(Q \sqcup \{c - x\}, s - x)$. Here $c' = c - x \ge 1$, $s' = s - x \ge 0$, and $\|Q\| + c' = \|R\| + c - 2x \ge 2s' + 2$; induction $\mathbf{(I_-)}$ applies.
    - If $x \ge c$ (so $x > c - 1$): $M^+$ goes to $(Q \sqcup \{x - c + 1\}, s - (c - 1)) = (Q \sqcup \{(x - c) + 1\}, (s - c) + 1)$ and $M^-$ goes to $(Q \sqcup \{x - c\}, s - c)$. Here $c' = x - c \ge 0$, $s' = s - c \ge 0$ (as $c \le s$), and $\|Q\| + c' = \|R\| - c = (\|R\| + c) - 2c \ge 2s' + 2$; induction $\mathbf{(I_+)}$ applies.

Again, every query in $(M^+, s)$ has worst-case cost at least $W(M^-, s)$, so $W(M^+, s) \ge W(M^-, s)$. This closes the mutual induction. $\square$

---

## 6. Self-Contained Upper Bound on $W(\{2^a, 1^{2r - 2a + 1}\}, r)$

For completeness, we also give a short self-contained proof of the upper bound $W(\{2^a, 1^{2r - 2a + 1}\}, r) \le 2r - a - B(r)$ (equivalently $V_1(\{2^a, 1^{2r - 2a + 1}\}) \ge B(r) + 1$, noted in Wildon via the Binary Knight Hunt).

### Lemma 4 (2-Halving Upper Bound and Strategy for $\{2^a, 1^{2r - 2a + 1}\}$)
1. **(2-Halving Upper Bound)** Let $R$ be a finite multiset of non-negative integers, let $t, s \in \mathbb{Z}_{\ge 0}$ satisfy $\|R\| + t \ge 2s + 1$, and let $\sigma \in \{-1, +1\}$ satisfy $2t + \sigma \ge 0$. Writing $2R := \{2x : x \in R\}$ (with multiplicities),
   $$W\Bigl(2R \sqcup \{2t + \sigma\},\;\; 2s + \tfrac{\sigma + 1}{2}\Bigr) \;\le\; W(R \sqcup \{t\},\; s).$$
2. **(Upper Bound for Conjecture 8.3)** For all integers $r \ge 0$ and $0 \le a \le r$,
   $$W\bigl(\{2^a, 1^{2r - 2a + 1}\},\; r\bigr) \;\le\; 2r - a - B(r).$$

*Proof.*
**(1)** First note validity: $\|2R \sqcup \{2t + \sigma\}\| = 2(\|R\| + t) + \sigma \ge 4s + 2 + \sigma = 2\bigl(2s + \frac{\sigma + 1}{2}\bigr) + 1$, and $2s + \frac{\sigma + 1}{2} \ge 0$. We induct on $|R| \ge 0$.

If $(R \sqcup \{t\}, s)$ is terminal, then either some $x \in R$ has $x \ge s + 1$ (giving $2x \ge 2s + 2 > 2s + \frac{\sigma + 1}{2}$), or $t \ge s + 1$ (giving $2t + 1 \ge 2s + 3 > 2s + 1$ when $\sigma = +1$, and $2t - 1 \ge 2s + 1 > 2s$ when $\sigma = -1$). In every case the left-hand position is terminal, so $0 \le 0$.

Now assume $(R \sqcup \{t\}, s)$ is non-terminal (so $|R| \ge 1$, $\max(R) \le s$, and $t \le s$), and pick an optimal first query in $(R \sqcup \{t\}, s)$:
- *Case 1: Query $\{x, y\} \subseteq R$ with $x \le y$ ($R = Q \sqcup \{x, y\}$).* Play $\{2x, 2y\}$ in $2R \sqcup \{2t + \sigma\}$. On `SAME` we reach $2(Q \sqcup \{x + y\}) \sqcup \{2t + \sigma\}$ with budget $2s + \frac{\sigma + 1}{2}$; on `DIFF` we reach $2(Q \sqcup \{y - x\}) \sqcup \{2t + \sigma\}$ with budget $2(s - x) + \frac{\sigma + 1}{2}$ (where $s - x \ge 0$ and $\|Q \sqcup \{y - x\}\| + t = \|R\| + t - 2x \ge 2(s - x) + 1$). By induction on $|R| - 1$, both branches are bounded above by the corresponding branches in $(R \sqcup \{t\}, s)$.
- *Case 2: Query $\{x, t\}$ with $x \in R$ ($R = Q \sqcup \{x\}$).* Play $\{2x, 2t + \sigma\}$ in $2Q \sqcup \{2x, 2t + \sigma\}$:
  - On `SAME`: new weight $2(x + t) + \sigma \ge 0$, budget $2s + \frac{\sigma + 1}{2}$, and $\|Q\| + (x + t) = \|R\| + t \ge 2s + 1$. Induction applies directly.
  - On `DIFF` with $\sigma = +1$ (budget $2s + 1$):
    - If $x \le t$: $2x < 2t + 1$, giving weight $2(t - x) + 1$ and budget $2(s - x) + 1$ (induction with $t' = t - x \ge 0$, $s' = s - x \ge 0$, $\sigma' = +1$).
    - If $x > t$: $2x > 2t + 1$, giving weight $2(x - t) - 1 \ge 1$ and budget $(2s + 1) - (2t + 1) = 2(s - t)$ (induction with $t' = x - t \ge 1$, $s' = s - t \ge 0$, $\sigma' = -1$, and $\|Q\| + t' = \|R\| - t \ge 2(s - t) + 1$).
  - On `DIFF` with $\sigma = -1$ (budget $2s$, so $2t - 1 \ge 0 \implies t \ge 1$):
    - If $x < t$: $2x < 2t - 1$, giving weight $2(t - x) - 1 \ge 1$ and budget $2(s - x)$ (induction with $t' = t - x \ge 1$, $s' = s - x \ge 0$, $\sigma' = -1$).
    - If $x \ge t$: $2x > 2t - 1$, giving weight $2(x - t) + 1$ and budget $2s - (2t - 1) = 2(s - t) + 1$ (induction with $t' = x - t \ge 0$, $s' = s - t \ge 0$, $\sigma' = +1$, and $\|Q\| + t' = \|R\| - t \ge 2(s - t) + 1$).

In every case both branches are bounded above by the corresponding children of $(R \sqcup \{t\}, s)$, completing the induction for (1).

**(2)** We induct on $r \ge 0$, and for fixed $r$ by downward induction on $a$ from $r$ down to $0$.

- *Base case $r = 0, a = 0$:* $W(\{1\}, 0) = 0 = 2(0) - 0 - B(0)$.
- *Case $r \ge 1, a = r$:* Write $r = 2m + \varepsilon$ with $m = \lfloor r/2 \rfloor < r$ and $\varepsilon \in \{0, 1\}$.
  - If $\varepsilon = 0$ ($r = 2m$, $m \ge 1$): apply (1) with $R = \{1^{2m}\}$, $t = 1$, $s = m$, $\sigma = -1$, and the induction hypothesis at $m < r$ ($a = 0$):
    $$W(\{2^{2m}, 1\},\; 2m) \;\le\; W(\{1^{2m+1}\},\; m) \;\le\; 2m - B(m) \;=\; r - B(r) \;=\; 2r - r - B(r).$$
  - If $\varepsilon = 1$ ($r = 2m + 1$, $m \ge 0$): apply (1) with $R = \{1^{2m+1}\}$, $t = 0$, $s = m$, $\sigma = +1$, together with Lemma 0 and the induction hypothesis at $m < r$ ($a = 0$):
    $$W(\{2^{2m+1}, 1\},\; 2m + 1) \;\le\; W(\{1^{2m+1}, 0\},\; m) \;=\; W(\{1^{2m+1}\},\; m) \;\le\; 2m - B(m) \;=\; (2m + 1) - (B(m) + 1) \;=\; r - B(r).$$
- *Case $r \ge 1, 0 \le a < r$:* Here $2r - 2a + 1 \ge 3$, so $\{2^a, 1^{2r - 2a + 1}\}$ contains at least two $1$s. Querying $\{1, 1\}$ gives:
  - `SAME`: $(\{2^{a+1}, 1^{2r - 2(a+1) + 1}\}, r)$, which by downward induction on $a$ has $W \le 2r - (a + 1) - B(r)$.
  - `DIFF`: $(\{2^a, 1^{2(r-1) - 2a + 1}, 0\}, r - 1)$. Since $a \le r - 1$, Lemma 0 and the induction hypothesis at $r - 1$ give
    $$W \;\le\; 2(r - 1) - a - B(r - 1) \;=\; 2r - 2 - a - \bigl(B(r) - 1 + v_2(r)\bigr) \;=\; 2r - a - B(r) - 1 - v_2(r) \;\le\; 2r - a - B(r) - 1.$$
  Hence $W(\{2^a, 1^{2r - 2a + 1}\}, r) \le 1 + (2r - a - B(r) - 1) = 2r - a - B(r)$. $\square$

---

## 7. Main Theorem (Proof of Conjecture 8.3 and Unconditional Corollary 8.4)

### Theorem (Mark Wildon's Conjecture 8.3)
For all integers $k \ge 1$ and $0 \le a < k$,
$$V_1\bigl(\{2^a,\; 1^{2k - 2a - 1}\}\bigr) \;=\; B(k - 1) + 1.$$

*Proof.* Set $r := k - 1 \ge 0$ (so $0 \le a \le r$) and $M := \{2^a, 1^{2r - 2a + 1}\}$. Note that $\|M\| = 2r + 1$ and $|M| = 2r - a + 1$, so $V_1(M) = |M| - W(M, r) = 2r - a + 1 - W(M, r)$. By Lemma 4(2), $W(M, r) \le 2r - a - B(r)$, so it suffices to prove the matching lower bound
$$W(M, r) \;\ge\; 2r - a - B(r).$$

**Case 1: $r$ is even or $a$ is even.**
By Lemma 1 with $e = 1$,
$$W(M, r) \;\ge\; |M| - v_2\bigl(D_1(M, r)\bigr) - 1.$$
We compute
$$D_1(M, r) \;=\; [x^r]\, (1 + x)^{-1} (1 + x)^{2r - 2a + 1} (1 + x^2)^a \;=\; [x^r]\, (1 + x)^{2(r - a)} (1 + x^2)^a \;=\; S(r, a).$$
Since $r$ is even or $a$ is even, Lemma 2 gives $v_2(D_1(M, r)) = v_2(S(r, a)) = B(r)$. Therefore
$$W(M, r) \;\ge\; (2r - a + 1) - B(r) - 1 \;=\; 2r - a - B(r).$$

**Case 2: $r$ is odd and $a$ is odd.**
Then $r \ge 1$ and $1 \le a \le r$. Set $r_0 := r - 1 \ge 0$ (even) and $a_0 := a - 1$ (even, with $0 \le a_0 \le r_0$). Define
$$R \;:=\; \{2^{a_0},\; 1^{2r_0 - 2a_0 + 1}\} \;=\; \{2^{a - 1},\; 1^{2r - 2a + 1}\}, \qquad M_1 \;:=\; R \sqcup \{1\} \;=\; \{2^{a_0},\; 1^{2r_0 - 2a_0 + 2}\}.$$
Then $M = R \sqcup \{2\}$, $\|R\| = 2r_0 + 1$, $\|M_1\| = \|R\| + 1 = 2r_0 + 2$, and $|M_1| = 2r_0 - a_0 + 2$. Applying Lemma 3 $\mathbf{(I_+)}$ with $R$, $c = 1$, and $s = r_0$ (valid since $\|R\| + 1 = 2r_0 + 2$) gives
$$W(M, r) \;=\; W(R \sqcup \{2\},\; r_0 + 1) \;\ge\; W(R \sqcup \{1\},\; r_0) \;=\; W(M_1, r_0).$$
Applying Lemma 1 with $e = 2$ to $(M_1, r_0)$ gives
$$W(M_1, r_0) \;\ge\; |M_1| - v_2\bigl(D_2(M_1, r_0)\bigr) - 2.$$
Now observe that the extra $(1 + x)$ factor in $M_1$ cancels the extra $(1 + x)^{-1}$ factor in $D_2$:
$$D_2(M_1, r_0) \;=\; [x^{r_0}]\, (1 + x)^{-2} (1 + x)^{2r_0 - 2a_0 + 2} (1 + x^2)^{a_0} \;=\; [x^{r_0}]\, (1 + x)^{2(r_0 - a_0)} (1 + x^2)^{a_0} \;=\; S(r_0, a_0).$$
Since $r_0$ and $a_0$ are both even with $0 \le a_0 \le r_0$, Lemma 2 gives $v_2(D_2(M_1, r_0)) = B(r_0)$. Because $r = r_0 + 1$ is odd ($v_2(r) = 0$), we have $B(r_0) = B(r - 1) = B(r) - 1$. Combining the inequalities yields
$$W(M, r) \;\ge\; W(M_1, r_0) \;\ge\; (2r_0 - a_0 + 2) - B(r_0) - 2 \;=\; 2(r - 1) - (a - 1) - \bigl(B(r) - 1\bigr) \;=\; 2r - a - B(r).$$

In both cases $W(M, r) = 2r - a - B(r)$, whence
$$V_1\bigl(\{2^a,\; 1^{2k - 2a - 1}\}\bigr) \;=\; (2r - a + 1) - (2r - a - B(r)) \;=\; B(r) + 1 \;=\; B(k - 1) + 1. \qquad \square$$

### Corollary (Unconditional Corollary 8.4 of Wildon, `arXiv:1412.4247v1`)
Let $k \ge 4$ be even and let $n = 2k - 1$. Suppose that all spies are unconstrained (moles) and that a spy is known to be present. Then there is no questioning strategy that will both find a knight by question $K(2k - 1, k) = 2(k - 1) - B(k - 1)$ and find a spy by question $T^\star_S(2k - 1, k) = 2(k - 1)$ (written $T_S^?(2k - 1, k)$ in `MinorityGame23.pdf`).

*Proof.* Immediate from the Theorem above together with Wildon's proof of Corollary 8.4 (`arXiv:1412.4247v1`, Section 8.2 / `MinorityGame23.pdf`, p. 21), which depends solely on Conjecture 8.3. $\square$

---

## 8. Mechanical Verification

Every lemma and exact game-tree value is mechanically checked with pure exact integer arithmetic (zero floating point) by [`verify.py`](./verify.py):
```bash
.venv/bin/python -B -W error -u targets/bw-1412.4247-majority-val21/verify.py
```
