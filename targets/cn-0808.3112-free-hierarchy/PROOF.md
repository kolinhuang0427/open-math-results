# Complete Resolution of All Three Generator-Count Freeness Hierarchy Problems in Cassaigne–Nicolas (`arXiv:0808.3112v4`)

## Definitions (Cassaigne–Nicolas, `Freeness.tex` L226–234, L1842–1853, L1912–1917)

Let $S$ be a semigroup with a **recursive underlying set** (and in our constructions, also a **computable** associative multiplication). A finite subset $X \subseteq S$ is called a **code** if the canonical semigroup morphism $\sigma_X : X^+ \to S$ (mapping a nonempty formal word $x_1 \cdots x_s$ over $X$ to the product $x_1 \cdots x_s$ in $S$) is injective; equivalently, no two distinct nonempty sequences over $X$ yield the same element of $S$. (In particular, a singleton $\{x\}$ is a code iff $x$ is non-torsion, i.e., $x^a \ne x^b$ for all distinct $a, b \in \mathbb{Z}_{\ge 1}$.)

- `FREE[S]`: given a finite subset $X \subseteq S$, decide whether $X$ is a code.
- `FREE(k)[S]` (for integer $k \ge 1$): given a $k$-element subset $X \subseteq S$, decide whether $X$ is a code.

We resolve all three open problems in Section 4 of Cassaigne–Nicolas (`arXiv:0808.3112v4`, *RAIRO – Theoretical Informatics and Applications* 46(3):355–399, 2012):
1. **Open Problem 1 (`Freeness.tex` L1842–1847):** **YES** (Theorem 2).
2. **Open Problem 2 (`Freeness.tex` L1849–1853):** **NO** — in fact $K = \mathbb{Z}_{\ge 1}$, so $|K| = \infty$ (Corollary 1b).
3. **Open Problem 3 (`open:pathos-nbgene`, `Freeness.tex` L1912–1917):** **YES** — in fact for **every** $k \ge 3$ (Corollary 1a; $k = 2$ is impossible by Cassaigne–Nicolas `coro:nb-gene(i)`).

---

## Lemma 1 (Modular Kraft–McMillan Incompleteness)

*Let $m \ge 2$ and let $\Sigma_m = \{a_1, \dots, a_m\}$ be an $m$-letter alphabet. Let $Y \subseteq \Sigma_m^+$ be a finite code (in the free semigroup $\Sigma_m^+$) such that $|Y| \not\equiv 1 \pmod{m - 1}$. Then there exists a nonempty word $z \in \Sigma_m^+$ that is not a factor of any word in $Y^+$ (i.e., $Y^+ \cap \Sigma_m^* z \Sigma_m^* = \emptyset$).*

### Proof

Set $\mu(Y) := \sum_{y \in Y} m^{-|y|}$ and $M := \max_{y \in Y} |y|$.

**Step 1 ($\mu(Y) \le 1$, Kraft–McMillan).** For every integer $r \ge 1$, because $Y$ is a code in $\Sigma_m^+$, distinct $r$-tuples $(y_1, \dots, y_r) \in Y^r$ concatenate to distinct words in $\Sigma_m^+$ of length at most $r M$. Grouping by total length $\ell$ yields
$$\mu(Y)^r = \sum_{(y_1, \dots, y_r) \in Y^r} m^{-|y_1 \cdots y_r|} \le \sum_{\ell = 1}^{r M} \bigl|\Sigma_m^\ell\bigr| \cdot m^{-\ell} = r M.$$
Taking $r$-th roots and letting $r \to \infty$ gives $\mu(Y) \le 1$.

**Step 2 ($\mu(Y) < 1$).** Suppose for contradiction that $\mu(Y) = 1$. Multiplying by $m^M$ gives
$$\sum_{y \in Y} m^{M - |y|} = m^M.$$
Since $M - |y| \ge 0$ and $m \equiv 1 \pmod{m - 1}$, reducing both sides modulo $m - 1$ yields $|Y| \equiv 1 \pmod{m - 1}$, contradicting the hypothesis. Hence $\mu(Y) < 1$.

**Step 3 (Existence of a missing factor $z$).** For each $\ell \ge 0$, let $c_\ell := m^{-\ell} |Y^* \cap \Sigma_m^\ell|$. Because $Y$ is a code, every word in $Y^*$ has a unique factorization in $Y^r$ for some $r \ge 0$, so
$$\sum_{\ell = 0}^{\infty} c_\ell = \sum_{r = 0}^{\infty} \sum_{(y_1, \dots, y_r) \in Y^r} m^{-|y_1 \cdots y_r|} = \sum_{r = 0}^{\infty} \mu(Y)^r = \frac{1}{1 - \mu(Y)} < \infty.$$
Let $F(Y)$ be the finite set of all factors of individual words $y \in Y$, let $S_{\mathrm{suf}}$ be the finite set of all proper suffixes of words in $Y$ (including $\varepsilon$), and let $P_{\mathrm{pre}}$ be the finite set of all proper prefixes of words in $Y$ (including $\varepsilon$). For each $t \ge 1$, let $S_t := \{w \in \Sigma_m^t : w \text{ is a factor of some word in } Y^+\}$.

Consider any $w \in S_t$, occurring as a factor of $y_1 \cdots y_s \in Y^+$ ($y_i \in Y$). Either:
- $w$ lies entirely within a single factor $y_i$, so $w \in F(Y)$; or
- $w$ crosses at least one boundary between consecutive factors $y_i, y_{i+1}$, in which case $w = s' u p'$ for some $s' \in S_{\mathrm{suf}}$, some $u \in Y^*$ (possibly empty), and some $p' \in P_{\mathrm{pre}}$, with $|s'| + |u| + |p'| = t$.

Therefore, for every $t \ge 1$,
$$m^{-t} |S_t| \le m^{-t} |F(Y) \cap \Sigma_m^t| + \sum_{s' \in S_{\mathrm{suf}}} \sum_{p' \in P_{\mathrm{pre}}} m^{-|s'| - |p'|} \cdot c_{t - |s'| - |p'|}$$
(taking $c_\ell := 0$ for $\ell < 0$). Summing over all $t \ge 1$ gives
$$\sum_{t = 1}^{\infty} m^{-t} |S_t| \le \sum_{w \in F(Y)} m^{-|w|} + \Bigl(\sum_{s' \in S_{\mathrm{suf}}} m^{-|s'|}\Bigr)\Bigl(\sum_{p' \in P_{\mathrm{pre}}} m^{-|p'|}\Bigr)\frac{1}{1 - \mu(Y)} < \infty.$$
Consequently, $\lim_{t \to \infty} m^{-t} |S_t| = 0$. In particular, there exists $t \ge 1$ with $|S_t| < m^t = |\Sigma_m^t|$, so some word $z \in \Sigma_m^t$ is not a factor of any word in $Y^+$. $\square$

---

## Construction of the Quotient Semigroups $T_{m, w}$

Fix a universal Turing machine $M$ over input alphabet $\{0, 1\}$, and let $f : \{0, 1\}^* \to \mathbb{Z}_{\ge 1} \cup \{\infty\}$ be its running time ($f(w) = n$ if $M$ halts on input $w$ in exactly $n$ steps; $f(w) = \infty$ if $M$ does not halt on $w$; assuming w.l.o.g. $f(w) \ge 1$ for all $w$). Then:
- the halting set $\{w \in \{0, 1\}^* : f(w) < \infty\}$ is **undecidable** (and its complement $\{w : f(w) = \infty\}$ is undecidable);
- the relation $f(w) = n$ is **computable** in $(w, n) \in \{0, 1\}^* \times \mathbb{Z}_{\ge 1}$ (by simulating $M$ on $w$ for $n$ steps).

For each integer $m \ge 2$ and each integer $n \ge 1$, let $B_{m, n} \in \Sigma_m^+$ be the concatenation, in lexicographic order, of all $m^n$ words in $\Sigma_m^n$. Note two immediate properties:
- **(P1)** $|B_{m, n}| = n \cdot m^n > n$ (since $m^n \ge 2^n \ge 2$).
- **(P2)** Every word $z \in \Sigma_m^+$ with $|z| \le n$ is a factor of $B_{m, n}$ (since $z a_1^{n - |z|} \in \Sigma_m^n$ is a factor of $B_{m, n}$).

For each $m \ge 2$ and $w \in \{0, 1\}^*$, define a binary relation $\equiv_{m, w}$ on $\Sigma_m^+$ by:
$$x \equiv_{m, w} y \iff \bigl(x = y\bigr) \;\lor\; \bigl(f(w) < \infty \;\land\; |x| = |y| \;\land\; B_{m, f(w)} \text{ is a factor of both } x \text{ and } y\bigr).$$

**Claim 1.** *$\equiv_{m, w}$ is a two-sided congruence on $\Sigma_m^+$ preserving word length, and the quotient semigroup $T_{m, w} := \Sigma_m^+ / {\equiv_{m, w}}$ has a recursive underlying set and a computable associative binary operation (uniformly in $(m, w)$).*

*Proof.* Reflexivity, symmetry, and transitivity are immediate (for each length $\ell$, all words in $\Sigma_m^\ell$ containing $B_{m, f(w)}$ form a single class, and all other words are singleton classes). If $x \equiv_{m, w} y$ with $x \ne y$ and $u \in \Sigma_m^+$, then $|xu| = |yu|$ and $|ux| = |uy|$, and since $B_{m, f(w)}$ is a factor of $x$ and $y$, it is also a factor of $xu, yu, ux, uy$; hence $xu \equiv_{m, w} yu$ and $ux \equiv_{m, w} uy$. Thus $\equiv_{m, w}$ is a length-preserving two-sided congruence, so $T_{m, w}$ is a semigroup (with a well-defined length $|[x]| := |x| \in \mathbb{Z}_{\ge 1}$ satisfying $|uv| = |u| + |v|$).

Encode elements of $T_{m, w}$ as tagged objects of two disjoint types:
- `("W", x)` for $x \in \Sigma_m^+$ such that $\neg\bigl(f(w) < |x| \land B_{m, f(w)} \text{ is a factor of } x\bigr)$;
- `("B", ℓ)` for $\ell \in \mathbb{Z}_{\ge 1}$ such that $f(w) < \ell$ and $\ell \ge |B_{m, f(w)}|$.

Because (P1) implies that $f(w) = n \ge |x| \implies |B_{m, n}| > n \ge |x|$ (so $B_{m, n}$ cannot be a factor of $x$), both membership tests are decided uniformly in $(m, w)$ by simulating $M$ on $w$ for $|x| - 1$ (resp. $\ell - 1$) steps and, if it halts at some $n$, constructing $B_{m, n}$ and checking factor containment (resp. $\ell \ge |B_{m, n}|$). These tags are in bijection with the $\equiv_{m, w}$-classes (every $\ell \ge |B_{m, f(w)}|$ is realized by $B_{m, f(w)} a_1^{\ell - |B_{m, f(w)}|}$). The canonical projection $\pi_{m, w} : \Sigma_m^+ \to T_{m, w}$ (sending $x$ to `("B", |x|)` if $M$ halts on $w$ in $n < |x|$ steps and $B_{m, n}$ is a factor of $x$, and to `("W", x)` otherwise) is uniformly computable, and the induced multiplication on $T_{m, w}$ is uniformly computable:
- `("B", ℓ_1) · ("B", ℓ_2) = ("B", ℓ_1 + ℓ_2)`,
- `("B", ℓ_1) · ("W", y) = ("B", ℓ_1 + |y|)`,
- `("W", x) · ("B", ℓ_2) = ("B", |x| + ℓ_2)`,
- `("W", x) · ("W", y) = π_{m, w}(x y)`. $\square$

*(Remark: For every $w \in \{0, 1\}^*$ and every letter $a_i \in \Sigma_m$, since $|a_i| = 1 \le f(w)$, the element `("W", a_i)` always belongs to $T_{m, w}$, and these $m$ elements are pairwise distinct.)*

For any indexed family of pairs $\{(m_w, w)\}_{w \in \{0, 1\}^*}$ with $m_w \ge 2$ computable from $w$, define the $0$-direct union
$$S := \{0\} \;\cup\; \bigsqcup_{w \in \{0, 1\}^*} \bigl(\{w\} \times T_{m_w, w}\bigr),$$
with multiplication $0 \cdot s = s \cdot 0 = 0$, $(w, u) \cdot (w, v) = (w, u \cdot v)$, and $(w, u) \cdot (w', v) = 0$ for $w \ne w'$. By Claim 1, $S$ is a semigroup (associativity holds because any triple product with $0$ or two distinct $w$-tags equals $0$ under both parenthesizations, and all-same-$w$ products inherit associativity from $T_{m_w, w}$) with a recursive underlying set and a computable binary operation.

---

## Lemma 2 (Component Decision Lemma)

*For any $m \ge 2$, any $w \in \{0, 1\}^*$, and any finite subset $Y \subseteq T_{m, w}$ of size $k = |Y|$:*
1. *If $k = 1$, then $Y$ is a code in $T_{m, w}$.*
2. *If $k \ge 2$ and some element of $Y$ has tag `"B"`, then $Y$ is not a code in $T_{m, w}$.*
3. *If $k \ge 2$, every element of $Y$ has tag `"W"` (say $Y = \{(\text{``W''}, y_1), \dots, (\text{``W''}, y_k)\}$ with $Y_0 := \{y_1, \dots, y_k\} \subseteq \Sigma_m^+$ of size $k$), and $k \not\equiv 1 \pmod{m - 1}$, then whether $Y$ is a code in $T_{m, w}$ is decidable uniformly in $(m, w, Y)$.*
4. *For any $Y$ as in (3) (even without the congruence condition), if $f(w)$ is given as input (in $\mathbb{Z}_{\ge 1} \cup \{\infty\}$), then whether $Y$ is a code in $T_{m, w}$ is decidable uniformly in $(m, f(w), Y)$.*

### Proof

1. If $Y = \{u\}$, then for any $a < b$ in $\mathbb{Z}_{\ge 1}$, $|u^a| = a|u| < b|u| = |u^b|$, so $u^a \ne u^b$ by length preservation (Claim 1). Hence $Y$ is a code.
2. Suppose $u_1 = (\text{``B''}, \ell_1) \in Y$ and $u_2 \in Y \setminus \{u_1\}$ has length $\ell_2$. Then $u_1 u_2 = (\text{``B''}, \ell_1 + \ell_2) = u_2 u_1$, two distinct length-$2$ factorizations over $Y$.
3. First decide whether $Y_0$ is a code in $\Sigma_m^+$ using the Sardinas–Patterson algorithm.
   - If $Y_0$ is **not** a code in $\Sigma_m^+$, two distinct nonempty sequences over $Y_0$ have the same product in $\Sigma_m^+$, and applying the homomorphism $\pi_{m, w}$ gives the same collision in $T_{m, w}$; output **NO**.
   - Otherwise $Y_0$ **is** a code in $\Sigma_m^+$ with $|Y_0| = k \not\equiv 1 \pmod{m - 1}$. Construct an NFA $N_{Y_0}$ accepting the regular language $Y_0^+$ (e.g., with $1 + \sum_{y \in Y_0} |y|$ states) and, for any candidate word $z \in \Sigma_m^+$, a $(|z| + 1)$-state DFA $D_z$ accepting $\Sigma_m^* z \Sigma_m^*$; then $Y_0^+ \cap \Sigma_m^* z \Sigma_m^* = \emptyset$ is decidable by product-graph reachability. Enumerate $z \in \Sigma_m^+$ in length-lexicographic order until finding the first $z$ not occurring as a factor of $Y_0^+$. By Lemma 1, this search terminates!
     Now simulate $M$ on $w$ for $|z| - 1$ steps:
     - **Case A ($M$ does not halt on $w$ within $|z| - 1$ steps):** Then either $f(w) = \infty$ (so $\pi_{m, w}$ is the identity), or $f(w) \ge |z|$, in which case by (P2) the word $z$ is a factor of $B_{m, f(w)}$. Since $z$ is not a factor of any word in $Y_0^+$, neither is $B_{m, f(w)}$, so $\pi_{m, w}$ is injective on $Y_0^+$. Because $Y_0$ is a code in $\Sigma_m^+$, $Y$ is a code in $T_{m, w}$; output **YES**.
     - **Case B ($M$ halts on $w$ in $n \le |z| - 1$ steps):** We now know $n = f(w)$ exactly. Construct $B_{m, n}$ and test whether $Y_0^+ \cap \Sigma_m^* B_{m, n} \Sigma_m^* = \emptyset$ by product-graph reachability.
       - If empty, then $\pi_{m, w}$ is injective on $Y_0^+$, so $Y$ is a code in $T_{m, w}$; output **YES**.
       - If nonempty, pick a word $v = y_{i_1} \cdots y_{i_s} \in Y_0^+$ containing $B_{m, n}$ as a factor. Then $v y_1 y_2$ and $v y_2 y_1$ are two words in $Y_0^+$ of equal length $|v| + |y_1| + |y_2|$ both containing $B_{m, n}$ as a factor, so $\pi_{m, w}(v y_1 y_2) = (\text{``B''}, |v| + |y_1| + |y_2|) = \pi_{m, w}(v y_2 y_1)$. Since $y_1 \ne y_2$ (as $k \ge 2$), the factorizations $(y_{i_1}, \dots, y_{i_s}, y_1, y_2)$ and $(y_{i_1}, \dots, y_{i_s}, y_2, y_1)$ are distinct. Hence $Y$ is not a code in $T_{m, w}$; output **NO**.
4. Same as (3), except skip searching for $z$: run Sardinas–Patterson on $Y_0$; if $Y_0$ is a code and $f(w) = \infty$, output **YES**; if $Y_0$ is a code and $f(w) = n < \infty$, execute Case B directly. $\square$

*(Note also that for any $0$-direct union $S = \{0\} \cup \bigsqcup_w (\{w\} \times T_{m_w, w})$ and any finite subset $X \subseteq S$: if $0 \in X$, then $X$ is not a code since $0^2 = 0^3$; if $X$ contains elements $(w, u)$ and $(w', v)$ with $w \ne w'$, then $X$ is not a code since $(w, u)(w', v) = 0 = (w', v)(w, u)$. Thus $X$ can be a code only if $X \subseteq \{w\} \times T_{m_w, w}$ for a single $w$, where being a code in $S$ is equivalent to being a code in $T_{m_w, w}$.)*

---

## Theorem 1 (Arithmetic-Progression Dichotomy for $S_m$)

*For each integer $m \ge 3$, define $S_m := \{0\} \cup \bigsqcup_{w \in \{0, 1\}^*} (\{w\} \times T_{m, w})$ (constant $m_w := m$). Then $S_m$ is a semigroup with a recursive underlying set and a computable binary operation such that, for every integer $k \ge 1$:*
$$\mathrm{Free}(k)[S_m] \text{ is decidable} \iff \bigl(k = 1 \;\lor\; k \not\equiv 1 \pmod{m - 1}\bigr).$$

### Proof

- **Decidable side ($k = 1$ or $k \not\equiv 1 \pmod{m - 1}$):** Given a $k$-element subset $X \subseteq S_m$, check that $0 \notin X$ and all elements of $X$ share the same tag $w$ (else output **NO**), then apply Lemma 2(1)–(3) to the projected $k$-element subset $Y \subseteq T_{m, w}$.

- **Undecidable side ($k \ge m$ and $k \equiv 1 \pmod{m - 1}$):** Write $k = 1 + d(m - 1)$ with $d \in \mathbb{Z}_{\ge 1}$. For each $w \in \{0, 1\}^*$, consider the subset
  $$X_{m, d, w} := \{w\} \times \pi_{m, w}\bigl(C_d(a_1, \{a_2, \dots, a_m\})\bigr) \subseteq S_m,$$
  where $C_d(a_1, \Sigma) = \{a_1^d\} \cup \bigcup_{i=0}^{d-1} a_1^i \Sigma$ is the gadget of Cassaigne–Nicolas (`def:gadget-nbgene`).
  - Since every word in $C_d(a_1, \{a_2, \dots, a_m\})$ contains at most one letter from $\{a_2, \dots, a_m\}$, whereas $B_{m, n}$ contains both $a_2$ and $a_3$ (as $m \ge 3$ and $n \ge 1$), no word in $C_d(a_1, \{a_2, \dots, a_m\})$ contains $B_{m, n}$ as a factor! Hence $\pi_{m, w}$ acts as `("W", ·)` injectively on $C_d(a_1, \{a_2, \dots, a_m\})$, so $|X_{m, d, w}| = d(m - 1) + 1 = k$ for **every** $w \in \{0, 1\}^*$ (by Cassaigne–Nicolas `lem:Cd-a-sigma(i)`), and $X_{m, d, w}$ is computable from $w$.
  - If $f(w) = \infty$, then $T_{m, w} \cong \Sigma_m^+$, and $C_d(a_1, \{a_2, \dots, a_m\})$ is a prefix code in $\Sigma_m^+$ (`lem:Cd-a-sigma(ii)`), so $X_{m, d, w}$ is a code in $S_m$.
  - If $f(w) = n < \infty$, then by `lem:Cd-a-sigma(iii)` every nonempty word over $\Sigma_m$ not ending in $a_1$ lies in $C_d(a_1, \{a_2, \dots, a_m\})^+$. In particular, both $B_{m, n} a_2$ and $B_{m, n} a_3$ lie in $C_d(a_1, \{a_2, \dots, a_m\})^+$, are distinct (since $a_2 \ne a_3$), have equal length $|B_{m, n}| + 1$, and contain $B_{m, n}$ as a factor. Therefore $\pi_{m, w}(B_{m, n} a_2) = (\text{``B''}, |B_{m, n}| + 1) = \pi_{m, w}(B_{m, n} a_3)$, so $X_{m, d, w}$ is **not** a code in $S_m$.

  Hence $w \mapsto X_{m, d, w}$ is a many-one reduction from the undecidable set $\{w : f(w) = \infty\}$ to `FREE(k)[S_m]`. $\square$

### Corollaries (Open Problems 2 and 3)

- **Corollary 1a (Answers Open Problem 3, `open:pathos-nbgene`, L1912–1917: YES for every $k \ge 3$).**
  For every integer $k \ge 3$, take $S := S_k$. Then $k \equiv 1 \pmod{k - 1}$ with $k \ge k$, so `FREE(k)[S_k]` is **undecidable**, while $k + 1 \equiv 2 \not\equiv 1 \pmod{k - 1}$ (as $k - 1 \ge 2$), so `FREE(k + 1)[S_k]` is **decidable**. (For $k = 2$, no such semigroup exists with computable operation, by `coro:nb-gene(i)`.)

- **Corollary 1b (Answers Open Problem 2, L1849–1853: NO, $|K| = \infty$, in fact $K = \mathbb{Z}_{\ge 1}$).**
  For every integer $k \ge 2$, take $S_k' := S_{k+1}$. Since $k \ge 2$ and $k \equiv 0 \not\equiv 1 \pmod{k}$, Theorem 1 shows `FREE(k)[S_{k+1}]` is **decidable**; since $k + 1 \equiv 1 \pmod{k}$ and $k + 1 \ge k + 1$, `FREE(k + 1)[S_{k+1}]` is **undecidable**. Thus $k \in K$ for every $k \ge 2$. Together with $1 \in K$ (Cassaigne–Nicolas, `Freeness.tex` L1855), we obtain $K = \mathbb{Z}_{\ge 1}$, so $K$ is infinite. $\square$

---

## Theorem 2 (Answers Open Problem 1, L1842–1847: YES)

*Define $S_\infty := \{0\} \cup \bigsqcup_{w \in \{0, 1\}^*} (\{w\} \times T_{|w| + 2, w})$ (setting $m_w := |w| + 2$). Then $S_\infty$ is a semigroup with a recursive underlying set and a computable binary operation such that `FREE[S_∞]` is undecidable and `FREE(k)[S_∞]` is decidable for every integer $k \ge 1$.*

### Proof

**1. `FREE[S_∞]` is undecidable.**
Given $w \in \{0, 1\}^*$, let $m := |w| + 2$ and output the $m$-element subset $X_w := \{(w, (\text{``W''}, a_i)) : 1 \le i \le m\} \subseteq S_\infty$ (valid and pairwise distinct by the Remark after Claim 1). If $f(w) = \infty$, then $T_{m, w} \cong \Sigma_m^+$ and $X_w$ is a code. If $f(w) = n < \infty$, then $B_{m, n} a_1$ and $B_{m, n} a_2$ are distinct equal-length words over $\Sigma_m$ containing $B_{m, n}$ (since $m \ge 2$), so $\pi_{m, w}(B_{m, n} a_1) = (\text{``B''}, |B_{m, n}| + 1) = \pi_{m, w}(B_{m, n} a_2)$, and $X_w$ is not a code. Thus $w \mapsto X_w$ many-one reduces $\{w : f(w) = \infty\}$ to `FREE[S_∞]`.

**2. `FREE(k)[S_∞]` is decidable for every fixed integer $k \ge 1$.**
Fix $k \ge 1$. Since the set $W_k := \{w \in \{0, 1\}^* : |w| \le k - 2\}$ is **finite** (empty when $k = 1$; of size $2^{k-1} - 1$ when $k \ge 2$), there exists a fixed finite lookup table $F_k : W_k \to \mathbb{Z}_{\ge 1} \cup \{\infty\}$ recording the true value $F_k(w) = f(w)$ for every $w \in W_k$. A Turing machine $D_k$ deciding `FREE(k)[S_∞]` has $F_k$ hardcoded and acts on a $k$-element subset $X \subseteq S_\infty$ as follows:
1. If $0 \in X$ or $X$ contains elements with two distinct tags $w \ne w'$, output **NO**.
2. Otherwise $X = \{w\} \times Y$ for a single $w \in \{0, 1\}^*$ and a $k$-element subset $Y \subseteq T_{m, w}$, where $m := |w| + 2$.
3. If $k = 1$, output **YES** (Lemma 2(1)).
4. If $k \ge 2$ and some element of $Y$ has tag `"B"`, output **NO** (Lemma 2(2)).
5. If $w \in W_k$ (i.e., $m \le k$), look up $f(w) = F_k(w)$ and run Lemma 2(4) to decide whether $Y$ is a code in $T_{m, w}$.
6. If $w \notin W_k$ (i.e., $m > k$), then $1 \le k - 1 < m - 1$, so $k \not\equiv 1 \pmod{m - 1}$. Run Lemma 2(3) to decide whether $Y$ is a code in $T_{m, w}$.

Every step terminates and is exact by Lemma 2. (Note that non-uniformity across $k$ is unavoidable for *any* such semigroup $S_\infty$: a procedure deciding `FREE(k)[S_∞]` uniformly in $k$ would immediately decide `FREE[S_∞]`.) $\square$
