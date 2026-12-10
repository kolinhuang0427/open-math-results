# Exact Asymptotics and Refutation of Bauwens' Open Question on $K(C(x) \mid x, K(x))$

## Problem Statement and Main Result

In Bruno Bauwens, *"Relating and contrasting plain and prefix Kolmogorov complexity"*, `arXiv:1311.2092v2 [cs.CC]` (v1: 8 Nov 2013; v2: 7 May 2014; published in *Theory of Computing Systems*, **58**(3):482–501, April 2016, online 18 June 2015, `DOI:10.1007/s00224-015-9636-2`), Section 4, Remark `\ref{remark:openQuestion}` (`cccContrastingRelating.tex`, lines 686–702), Bauwens poses two open questions relating plain Kolmogorov complexity $C(x)$ and prefix-free Kolmogorov complexity $K(x)$:

1. **Question 1:** Is $K\big(C(x) \mid x, K(x)\big) \le O(1)$ for all binary strings $x \in \{0, 1\}^*$?
2. **Question 2:** Is the inequality
   $$K(x) \le K\big(C(x)\big) + K\big(x \mid C(x), K(C(x))\big) + O(1)$$
   an equality (up to $O(1)$) for all $x \in \{0, 1\}^*$?

*(Bibliographic note: `TARGET.md` originally inherited a spurious conference citation `CCC 2014, pp. 241–247`; Crossref verification confirms that `DOI:10.1109/CCC.2014.32` (CCC 2014, pp. 241–247) is Bauwens and Zimand's separate paper `arXiv:1311.7278`, whereas `arXiv:1311.2092` is the manuscript of *Theory of Computing Systems* **58**(3):482–501, `DOI:10.1007/s00224-015-9636-2`.)*

We resolve **both** open questions in the **negative** for every choice of optimal plain and prefix-free machines, and establish the **exact** asymptotic worst-case growth rate of $K(C(x) \mid x, K(x))$ up to second-order iterated logarithmic terms.

Let $\log$ denote the base-$2$ logarithm, and let $\log^{(k)}$ denote its $k$-fold iterate ($\log^{(1)} t = \log_2 t$, $\log^{(k+1)} t = \log_2(\log^{(k)} t)$).

---

### Main Theorem

Let $U_C : \{0, 1\}^* \rightharpoonup \{0, 1\}^*$ be **any** optimal plain Turing machine and let $U_K(\cdot \mid \cdot) : \{0, 1\}^* \times \{0, 1\}^* \rightharpoonup \{0, 1\}^*$ be **any** optimal conditional prefix-free Turing machine, with unconditional prefix-free complexity $K(y) := K_{U_K}(y \mid \varepsilon)$ (or defined via any separately fixed optimal unconditional prefix-free machine, as all optimal machines agree up to an additive constant). Fix any standard computable bijections $\mathbb{N} \leftrightarrow \{0, 1\}^*$ and $\{0, 1\}^* \times \{0, 1\}^* \leftrightarrow \{0, 1\}^*$. Then there exist constants $c_-, c_+ > 0$ (depending only on $U_C, U_K$ and the fixed encodings) such that:

1. **(Refutation of Question 1 / Sharp Lower Bound):** For every sufficiently large integer $\ell$, there exists a binary string $x \in \{0, 1\}^*$ of length $2^{2^\ell} < |x| < 2^{2^\ell + 1} + \ell + 1$ such that
   $$K\big(C(x) \mid x, K(x)\big) \;\ge\; \log^{(3)} |x| - 2\log^{(4)} |x| - c_-.$$
   In particular, $\sup_{x \in \{0, 1\}^*} K(C(x) \mid x, K(x)) = +\infty$, answering Question 1 in the **negative**.

2. **(Refutation of Question 2 / Exact Chain-Rule Equivalence):** For every $x \in \{0, 1\}^*$,
   $$K\big(C(x)\big) + K\big(x \mid C(x), K(C(x))\big) - K(x) \;=\; K\big(C(x) \mid x, K(x)\big) + O(1).$$
   Hence, for the infinitely many strings $x$ of Part 1,
   $$K\big(C(x)\big) + K\big(x \mid C(x), K(C(x))\big) - K(x) \;\ge\; \log^{(3)} |x| - 2\log^{(4)} |x| - O(1),$$
   answering Question 2 in the **negative**.

3. **(Sharp Matching Upper Bound):** For every binary string $x \in \{0, 1\}^*$ with $|x| \ge 16$,
   $$K\big(C(x) \mid x, K(x)\big) \;\le\; \log^{(3)} |x| + 2\log^{(4)} |x| + c_+.$$
   Combining Parts 1 and 3, for all sufficiently large $N$,
   $$\max_{|x| \le N} K\big(C(x) \mid x, K(x)\big) \;=\; \log^{(3)} N + O\big(\log^{(4)} N\big).$$

---

### Proof Overview

Why does the naive one-level attack fail, and what achieves the exact $\log^{(3)} |x|$ threshold?

- **Why $K(K(x))$ cannot be hidden from $(x, K(x))$:** By the **Enumeration Index Lemma** (Lemma 5.1), enumerating $S_m = \{y : K(y) \le m\}$ for $m = K(x)$ and reading the index $i$ of $x$ determines $K(m) = m - \lfloor \log_2 i \rfloor + O(1)$, so $K(K(K(x)) \mid x, K(x)) = O(1)$ for *every* string $x$. Combining this with Solovay's formula pins $C(x)$ down to an interval of width $O(\log^{(2)} |x|)$ around $m - K(m)$, yielding the matching upper bound $\log^{(3)} |x| + 2\log^{(4)} |x| + O(1)$ (Part 3).
- **How to hide $C(x)$ from $(x, K(x))$:** Although $(x, K(x))$ always knows $K(K(x))$, it does **not** necessarily know the *conditional* complexity-of-complexity $h := K(K(n) \mid n)$ for a substring length $n$. In Section 3, we design a **two-level finite Gács game** $G_\ell$ (combining an outer prefix game for $K(n)$ with a nested conditional prefix game for $K(a \mid n)$) to construct, for every $\ell \ge 12$, an integer $n \in [2^{2^\ell}, 2^{2^\ell + 1})$ such that $a := K(n)$ and $h := K(a \mid n)$ satisfy
  $$K(h \mid n, a) \;\ge\; \log_2 \ell - O(1).$$
  The game simulates $U_K$ with explicit, parameter-free rules (no recursion theorem or unknown constants inside the strategy), and strict monotonicity of both outer and inner request lengths keeps all Kraft sums strictly below $1$.
- **Converting $(n, a, h)$ into the witness string $x$:** In Section 4, we choose $r \in \{0, 1\}^n$ incompressible given $(n, a, h, K(h \mid n, a))$ and set $x := \mathrm{bin}_{\ell+1}(a)\, r$. Then:
  - $x \leftrightarrow (n, a, r)$ is a computable bijection (from $|x| = n + \ell + 1$),
  - $K(x) = n + a + O(1)$ (leaking only $O(1)$ bits beyond $(n, a, r)$, so $K(h \mid x, K(x)) \ge \log_2 \ell - O(1)$),
  - $K(x \mid n) = n + h + O(1)$, whence Levin's identity gives $C(x) = n + h + O(\log \ell)$.
  Therefore $C(x) - n$ recovers $h$ up to $O(\log \ell)$, forcing $K(C(x) \mid x, K(x)) \ge \log_2 \ell - 2\log_2\log_2 \ell - O(1) = \log^{(3)} |x| - 2\log^{(4)} |x| - O(1)$!

---

## 1. Preliminaries, Conventions, and Machine-Independence

### 1.1 Optimal Plain and Prefix-Free Machines

We adopt the minimal, fully machine-independent definitions (requiring only *optimality*, never *universality-by-adjunction* or one-way input tapes; cf. Bauwens–Kozachinskiy–Shen `arXiv:2506.16180`):

- A **plain decompressor** is any partial computable function $D : \{0, 1\}^* \rightharpoonup \{0, 1\}^*$, with $C_D(x) := \min \{|p| : D(p) = x\}$ ($\min \emptyset = \infty$). A plain decompressor $U_C$ is **optimal** if for every partial computable $D$ there exists a constant $c_D$ such that $C_{U_C}(x) \le C_D(x) + c_D$ for all $x \in \{0, 1\}^*$. We write $C(x) := C_{U_C}(x)$.
- A **conditional prefix-free decompressor** is a partial computable function $D : \{0, 1\}^* \times \{0, 1\}^* \rightharpoonup \{0, 1\}^*$ such that for every fixed condition $y \in \{0, 1\}^*$, the set $\mathrm{dom}(D(\cdot \mid y)) := \{p \in \{0, 1\}^* : D(p \mid y) \text{ halts}\}$ is **prefix-free** (no string in the set is a proper prefix of another). Its complexity is $K_D(x \mid y) := \min \{|p| : D(p \mid y) = x\}$. Such a $U_K$ is **optimal** if for every conditional prefix-free decompressor $D$ there exists $c_D$ such that $K_{U_K}(x \mid y) \le K_D(x \mid y) + c_D$ for all $x, y \in \{0, 1\}^*$. We write $K(x \mid y) := K_{U_K}(x \mid y)$ and $K(x) := K(x \mid \varepsilon)$ (if a separate optimal unconditional prefix-free machine is fixed, it differs from $K_{U_K}(\cdot \mid \varepsilon)$ by $O(1)$, and all claims below are invariant under $O(1)$ shifts).

All integers $n \in \mathbb{N}$ (and signed integers $z \in \mathbb{Z}$) and finite tuples of strings/integers are identified with binary strings via fixed computable bijections (e.g., standard binary or unary $0^n$, and prefix-framed pairing); any two computable bijections alter $C$ and $K$ by at most $O(1)$. For any prefix-free set $S \subseteq \{0, 1\}^*$, Kraft's inequality gives $\sum_{p \in S} 2^{-|p|} \le 1$, and hence
$$\sum_{x \in \{0, 1\}^*} 2^{-K(x \mid y)} \;\le\; 1 \qquad \text{for every } y \in \{0, 1\}^*.$$

### 1.2 Standard Prefix-Free Codes for $\mathbb{Z}$

For integers $v \ge 1$ with binary representation $b(v) \in \{0, 1\}^{\lfloor \log_2 v \rfloor + 1}$ (leading bit `1`):
- **Elias gamma code:** $\gamma(v) := 0^{|b(v)| - 1} b(v)$, prefix-free of length $2\lfloor \log_2 v \rfloor + 1$.
- **Elias delta code:** $\delta(v) := \gamma(|b(v)|) \, b(v)[2..]$, prefix-free of length $\lfloor \log_2 v \rfloor + 2\lfloor \log_2(\lfloor \log_2 v \rfloor + 1) \rfloor + 1$.

For signed integers $z \in \mathbb{Z}$, prepending a sign bit (`1` if $z < 0$, `0` if $z \ge 0$) to $\gamma(|z| + 1)$ or $\delta(|z| + 1)$ gives prefix-free codes $E_{\mathbb{Z}}^\gamma, E_{\mathbb{Z}}^\delta : \mathbb{Z} \to \{0, 1\}^*$ satisfying $\sum_{z \in \mathbb{Z}} 2^{-|E_{\mathbb{Z}}^\gamma(z)|} \le 1$, $\sum_{z \in \mathbb{Z}} 2^{-|E_{\mathbb{Z}}^\delta(z)|} \le 1$, and:
$$|E_{\mathbb{Z}}^\gamma(z)| \;=\; 2\lfloor \log_2(|z| + 1) \rfloor + 2, \qquad |E_{\mathbb{Z}}^\delta(z)| \;=\; \lfloor \log_2(|z| + 1) \rfloor + 2\lfloor \log_2(\lfloor \log_2(|z| + 1) \rfloor + 1) \rfloor + 2.$$
Hence $K(z) \le |E_{\mathbb{Z}}^\gamma(z)| + O(1)$ and $K(z) \le |E_{\mathbb{Z}}^\delta(z)| + O(1)$ for all $z \in \mathbb{Z}$.

### 1.3 Classical Building Blocks (Machine-Independent)

We use three standard foundational theorems (see Levin 1974; Gács 1974; Li–Vitányi 2019; Shen–Uspensky–Vereshchagin 2017), each valid for *every* optimal conditional prefix-free machine $U_K$:

1. **Kraft–Chaitin Theorem (Unconditional and Uniformly Conditional):** If $R(y) = \{(z_1, \ell_1), (z_2, \ell_2), \dots\} \subseteq \{0, 1\}^* \times \mathbb{N}$ is a (finite or infinite) request list that is computably enumerable uniformly in $y \in \{0, 1\}^*$ and satisfies $\sum_i 2^{-\ell_i} \le 1$ for every $y$, then there exists a conditional prefix-free decompressor $V(\cdot \mid \cdot)$ such that for every $y$ and every $(z_i, \ell_i) \in R(y)$, there is a codeword $p_i \in \{0, 1\}^{\ell_i}$ with $V(p_i \mid y) = z_i$ (and hence $K(z_i \mid y) \le \ell_i + c_V$).
2. **Conditional Coding Theorem (Levin 1974):** If $P : \{0, 1\}^* \times \{0, 1\}^* \to [0, 1]$ is lower semicomputable and satisfies $\sum_{z} P(z \mid y) \le 1$ for all $y$, then there exists a constant $c_P$ (depending only on $P$ and $U_K$) such that for all $z, y$ with $P(z \mid y) > 0$,
   $$K(z \mid y) \;\le\; \lceil -\log_2 P(z \mid y) \rceil + c_P \;\le\; -\log_2 P(z \mid y) + c_P + 1.$$
   *(Proof sketch from Kraft–Chaitin: whenever a rational lower approximation to $P(z \mid y)$ strictly exceeds $2^{-k}$ for an integer $k \ge 1$, emit the request $(z, k + 1)$ into $R(y)$; for each $z$ with $P(z \mid y) > 0$, every crossed $k$ satisfies $k \ge \lceil -\log_2 P(z \mid y) \rceil$, so the sum of $2^{-(k+1)}$ over all crossed thresholds is at most $\sum_{j \ge 0} 2^{-(\lceil -\log_2 P(z \mid y) \rceil + 1 + j)} = 2^{-\lceil -\log_2 P(z \mid y) \rceil} \le P(z \mid y)$, giving total Kraft sum $\le \sum_z P(z \mid y) \le 1$, while the smallest crossed $k \ge 1$ is at most $\lceil -\log_2 P(z \mid y) \rceil + 1$, giving code length $\le \lceil -\log_2 P(z \mid y) \rceil + 2$.)*
3. **Conditional Symmetry of Information (Levin 1974; Gács 1974):** There is a constant $c_{\mathrm{SoI}}$ (depending only on $U_K$) such that for all $u, v, w \in \{0, 1\}^*$,
   $$\big|\, K(u, v \mid w) - \big(K(u \mid w) + K(v \mid u, K(u \mid w), w)\big) \,\big| \;\le\; c_{\mathrm{SoI}}.$$

We also give a completely self-contained proof of Levin's plain-to-prefix relation and difference continuity, as we need their exact form in Section 4 and Section 5.

### Lemma 1.1 (Levin's Identity and Conditional Continuity)

For any optimal plain machine $U_C$ and optimal conditional prefix-free machine $U_K$:
1. $C(x) = K(x \mid C(x)) + O(1)$ for all $x \in \{0, 1\}^*$.
2. $|K(x \mid j) - K(x \mid j')| \le K(j - j') + O(1)$ for all $x \in \{0, 1\}^*$ and all $j, j' \in \mathbb{N}$.

*Proof.*
For (2), define for $y \in \{0, 1\}^*$ and $j \in \mathbb{N}$ the lower-semicomputable function
$$P_{\mathrm{diff}}(y \mid j) \;:=\; \sum_{\substack{d \in \mathbb{Z} \\ j + d \ge 0}} 2^{-K(d) - K(y \mid j + d)}.$$
For every $j \in \mathbb{N}$,
$$\sum_{y \in \{0, 1\}^*} P_{\mathrm{diff}}(y \mid j) \;=\; \sum_{\substack{d \in \mathbb{Z} \\ j + d \ge 0}} 2^{-K(d)} \sum_{y \in \{0, 1\}^*} 2^{-K(y \mid j + d)} \;\le\; \sum_{d \in \mathbb{Z}} 2^{-K(d)} \;\le\; 1.$$
By the Conditional Coding Theorem, $K(x \mid j) \le -\log_2 P_{\mathrm{diff}}(x \mid j) + O(1) \le K(j' - j) + K(x \mid j') + O(1)$ (taking the single term $d = j' - j$). Swapping $j$ and $j'$ and noting $K(j - j') = K(j' - j) + O(1)$ yields (2).

For (1), we prove both inequalities:
- **Upper bound $K(x \mid C(x)) \le C(x) + O(1)$:** Define the conditional decompressor $D(p \mid j) := U_C(p)$ if $|p| = j$, and undefined otherwise. For every fixed $j$, $\mathrm{dom}(D(\cdot \mid j)) \subseteq \{0, 1\}^j$ is prefix-free. Choosing $j = C(x)$ and $p$ to be a shortest $U_C$-program for $x$ gives $K(x \mid C(x)) \le K_D(x \mid C(x)) + c_D \le C(x) + c_D$.
- **Lower bound $C(x) \le K(x \mid C(x)) + O(1)$:** For each $j \in \mathbb{N}$, let $S_j^{\mathrm{cond}} := \{y \in \{0, 1\}^* : K(y \mid j) \le j\}$. Because $\sum_y 2^{-K(y \mid j)} \le 1$, each $y \in S_j^{\mathrm{cond}}$ contributes at least $2^{-j}$, so $|S_j^{\mathrm{cond}}| \le 2^j$. Since $S_j^{\mathrm{cond}}$ is computably enumerable uniformly in $j$, define a plain decompressor $W_{\mathrm{plain}}$ that on input $q \in \{0, 1\}^j$ interprets $q$ as an index $i \in \{0, \dots, 2^j - 1\}$ and outputs the $(i+1)$-th distinct element enumerated into $S_j^{\mathrm{cond}}$. Thus $K(y \mid j) \le j \implies C_{W_{\mathrm{plain}}}(y) \le j \implies C(y) \le j + c_0$ for a constant $c_0 \ge 0$ depending only on $U_C, U_K$.
  Now fix any $x \in \{0, 1\}^*$. If $C(x) \le c_0$, then $K(x \mid C(x)) \ge 0 \ge C(x) - c_0$. Otherwise, set $j_0 := C(x) - c_0 - 1 \ge 0$. We must have $K(x \mid j_0) > j_0$, for otherwise $C(x) \le j_0 + c_0 = C(x) - 1$, a contradiction. Since $C(x) - j_0 = c_0 + 1$ is a fixed constant, part (2) gives $K(x \mid C(x)) \ge K(x \mid j_0) - K(c_0 + 1) - O(1) > j_0 - O(1) = C(x) - O(1)$. $\square$

---

## 2. Exact Equivalence of Bauwens' Two Open Questions

### Proposition 2.1

For every $x \in \{0, 1\}^*$,
$$K\big(C(x)\big) + K\big(x \mid C(x), K(C(x))\big) - K(x) \;=\; K\big(C(x) \mid x, K(x)\big) + O(1).$$

*Proof.* Apply unconditional Symmetry of Information ($w = \varepsilon$) twice to the pair $(x, C(x))$:
1. $K(x, C(x)) = K(x) + K(C(x) \mid x, K(x)) + O(1)$.
2. $K(C(x), x) = K(C(x)) + K(x \mid C(x), K(C(x))) + O(1)$.

Since $(u, v) \mapsto (v, u)$ is a computable bijection, $K(x, C(x)) = K(C(x), x) + O(1)$. Equating the right-hand sides and subtracting $K(x)$ yields the claimed identity. $\square$

In particular, since $K(C(x) \mid x, K(x)) \ge 0$, the inequality $K(x) \le K(C(x)) + K(x \mid C(x), K(C(x))) + O(1)$ always holds, and it is an equality up to $O(1)$ if and only if $K(C(x) \mid x, K(x)) = O(1)$. Thus Part 1 of the Main Theorem immediately implies Part 2.

---

## 3. The Two-Level Finite Gács Game

As we will prove in Section 5 (Lemma 5.1), $K(K(K(x)) \mid x, K(x)) = O(1)$ holds for *all* strings $x$. Consequently, one cannot defeat $K(C(x) \mid x, K(x)) = O(1)$ merely by making $K(K(n))$ hard to predict from $n$. Instead, we construct integers $n$ whose *conditional* complexity-of-complexity $h = K(K(n) \mid n)$ is itself hard to predict given $(n, K(n))$.

### Theorem 3.1 (Two-Level Gács Theorem)

For every optimal conditional prefix-free machine $U_K$, there exist constants $C_1, C_4, C_6 \ge 0$ (depending only on $U_K$) such that for every integer $\ell \ge 12$, there exists an integer $n \in [2^{2^\ell}, 2^{2^\ell + 1} - 1]$ such that, writing $a := K(n)$ and $h := K(a \mid n)$:
1. $2^{\ell - 1} + 1 \le a \le 2^\ell - 2 + C_1$,
2. $\lfloor \ell / 2 \rfloor - C_4 \le h \le \ell - 3 + C_4$,
3. $K(h \mid n, a) \ge \lfloor \log_2(\lceil \ell / 2 \rceil - 2) \rfloor - C_6 = \log_2 \ell - O(1)$.

### 3.1 Specification of the Game $G_\ell$

Fix an arbitrary optimal conditional prefix-free machine $U_K$. For each integer $\ell \ge 12$, define the following finite parameters (depending *only* on $\ell$, with **no** unknown machine constants):
- $L := 2^\ell$,
- Outer column range: $\mathcal{N}_\ell := \{2^L, 2^L + 1, \dots, 2^{L + 1} - 1\}$ ($|\mathcal{N}_\ell| = 2^L$),
- Inner column range: $\mathcal{A}_\ell := \{a_{\min}, \dots, a_{\max}\}$ where $a_{\min} := 2^{\ell - 1} + 1$ and $a_{\max} := 2^\ell - 2$ ($A := |\mathcal{A}_\ell| = 2^{\ell - 1} - 2$),
- Inner row range: $\mathcal{H}_\ell := \{h_{\min}, \dots, h_{\max}\}$ where $h_{\min} := \lfloor \ell / 2 \rfloor$ and $h_{\max} := \ell - 3$ ($H := |\mathcal{H}_\ell| = \lceil \ell / 2 \rceil - 2 \ge 4$),
- Blackening threshold: $b := \lfloor \log_2 H \rfloor \ge 2$.

Note that the outer ranges $\mathcal{N}_\ell$ are **pairwise disjoint** across all $\ell \ge 12$, because $2^{2^{\ell+1}} = (2^{2^\ell})^2 > 2^{2^\ell + 1}$ for $\ell \ge 1$.

For any stage $t \in \mathbb{N}$ and strings $y, z$, define the total computable $t$-step approximation
$$K_t(y \mid z) \;:=\; \min\big(\,\{|p| \le L : U_K(p \mid z) \text{ halts in at most } t \text{ steps with output } y\} \cup \{\infty\}\,\big),$$
and $K_t(y) := K_t(y \mid \varepsilon)$. Clearly $K_t(y \mid z)$ is non-increasing in $t$, and because all thresholds $a \le L - 2$, $h \le \ell - 3 < L$, and $b < \ell < L$ lie strictly below $L$, for any $y, z$ and any threshold $\tau \le L$ we have:
$$\exists t \ge 0,\; K_t(y \mid z) < \tau \quad \Longleftrightarrow \quad K(y \mid z) < \tau.$$

We now run all games $G_\ell$ ($\ell \ge 12$) independently and computably in parallel, emitting two request lists:
- A global outer request list $R_1 \subseteq \mathbb{N} \times \mathbb{N}$ (for an unconditional prefix-free machine $V_1$),
- For each $n \in \mathcal{N}_\ell$, an inner request list $R_2(n) \subseteq \mathbb{N} \times \mathbb{N}$ (for a conditional prefix-free machine $V_2(\cdot \mid n)$).

**Computable Strategy for $G_\ell$:**
- **Stage $t = 0$ (Initialization):** Set $n_0 := 2^L$, $a_0 := a_{\max}$, and
  $$h_0 \;:=\; \max\{h' \in \mathcal{H}_\ell : K_0(h' \mid n_0, a_0) \ge b\}.$$
  Emit outer request $(n_0, a_0 + 1)$ to $R_1$ and inner request $(a_0, h_0 + 1)$ to $R_2(n_0)$.
- **Stage $t \to t + 1$ (Transition from current state $(n, a, h)$):** Check the following conditions in strict priority order:
  1. **(Outer kill)** If $K_t(n) < a$: abandon outer column $n$. Set $n' := n + 1$, $a' := a_{\max}$, and $h' := \max\{r \in \mathcal{H}_\ell : K_t(r \mid n', a') \ge b\}$. Emit outer request $(n', a' + 1)$ to $R_1$ and inner request $(a', h' + 1)$ to $R_2(n')$.
  2. **(Inner kill)** Else if $K_t(a \mid n) < h$: abandon inner column $a$ (staying in outer column $n$). Set $n' := n$, $a' := a - 1$, and $h' := \max\{r \in \mathcal{H}_\ell : K_t(r \mid n, a') \ge b\}$. Emit outer request $(n, a' + 1)$ to $R_1$ and inner request $(a', h' + 1)$ to $R_2(n)$.
  3. **(Blackening)** Else if $K_t(h \mid n, a) < b$: stay in $(n, a)$ (**do not** emit any outer request to $R_1$). Set $n' := n$, $a' := a$, and $h' := \max\{r \in \mathcal{H}_\ell : K_t(r \mid n, a) \ge b\}$. Emit inner request $(a, h' + 1)$ to $R_2(n)$.
  4. **(Wait)** Otherwise: keep $(n', a', h') := (n, a, h)$ and emit no requests.

### 3.2 Proof of Termination, Non-Exhaustion, and Kraft Bounds

### Lemma 3.2 (Well-Definedness, Non-Exhaustion, and Stabilization)

For every $\ell \ge 12$, the strategy for $G_\ell$ never exhausts $\mathcal{H}_\ell$, $\mathcal{A}_\ell$, or $\mathcal{N}_\ell$, makes strictly decreasing moves in $h$ (within each $(n, a)$) and $a$ (within each $n$), and stabilizes after finitely many stages at a final state $(n^*, a^*, h^*) \in \mathcal{N}_\ell \times \mathcal{A}_\ell \times \mathcal{H}_\ell$.

*Proof.*
1. **Non-exhaustion and strict decrease of $h$:** For any fixed $(n, a)$ and any stage $t$, every integer $r$ with $K_t(r \mid n, a) < b$ satisfies $K_t(r \mid n, a) \le b - 1$, contributing at least $2^{-(b-1)}$ to $\sum_r 2^{-K_t(r \mid n, a)} \le 1$. Therefore
   $$\big|\{r \in \mathcal{H}_\ell : K_t(r \mid n, a) < b\}\big| \;\le\; 2^{b - 1} \;\le\; \frac{H}{2} \;<\; H = |\mathcal{H}_\ell|,$$
   because $b = \lfloor \log_2 H \rfloor$ implies $2^b \le H$ and $H \ge 4$. Hence the set $\{r \in \mathcal{H}_\ell : K_t(r \mid n, a) \ge b\}$ is **always nonempty**, so $h'$ is always well-defined. Moreover, when $G_\ell$ enters a pair $(n, a)$ at stage $t_0$ with row $h_{t_0}$, every $r \in (h_{t_0}, h_{\max}]$ already satisfies $K_{t_0}(r \mid n, a) < b$; since $K_t$ is non-increasing in $t$, this invariant persists for all $t \ge t_0$. When Case 3 fires at stage $t$, we additionally have $K_t(h \mid n, a) < b$, so every $r \in [h, h_{\max}]$ satisfies $K_t(r \mid n, a) < b$, forcing $h' < h$ strictly.
2. **Non-exhaustion of $a$ in each outer column $n$:** Whenever Case 2 fires in outer column $n$ from inner column $a$, we have $K_t(a \mid n) < h \le h_{\max} = \ell - 3$, so $K(a \mid n) \le K_t(a \mid n) \le \ell - 4$. Since $a$ strictly decreases by $1$ on every Case 2 transition in column $n$, all abandoned inner columns in column $n$ are distinct. Because $\sum_{a} 2^{-K(a \mid n)} \le 1$, the number of Case 2 transitions in column $n$ is at most $2^{\ell - 4}$. For all $\ell \ge 12$ (indeed for all $\ell \ge 5$),
   $$2^{\ell - 4} \;<\; 2^{\ell - 1} - 3 \;=\; a_{\max} - a_{\min},$$
   so $a$ always remains in $\mathcal{A}_\ell = [a_{\min}, a_{\max}]$.
3. **Non-exhaustion of $n$ in $G_\ell$:** Whenever Case 1 fires from outer column $n$, we have $K_t(n) < a \le a_{\max} = L - 2$, so $K(n) \le L - 3$. Since $n$ strictly increases by $1$ on every Case 1 transition, all abandoned outer columns are distinct, and $\sum_n 2^{-K(n)} \le 1$ limits the number of Case 1 transitions to at most $2^{L - 3} < 2^L - 1$ (since $L = 2^\ell \ge 4096$). Thus $n$ always remains in $\mathcal{N}_\ell$.
4. **Finite stabilization:** On every transition of Cases 1, 2, or 3, the triple $(n, -a, -h)$ strictly increases lexicographically within the finite set $\mathcal{N}_\ell \times (-\mathcal{A}_\ell) \times (-\mathcal{H}_\ell)$. Therefore only finitely many transitions occur, and $(n, a, h)$ stabilizes at some final triple $(n^*, a^*, h^*)$. $\square$

### Lemma 3.3 (Exact Kraft Bounds for $V_1$ and $V_2$)

1. For every $n \in \mathbb{N}$, the inner request list $R_2(n)$ satisfies $\sum_{(a, \lambda) \in R_2(n)} 2^{-\lambda} < 1$.
2. Globally across all $\ell \ge 12$, the outer request list $R_1$ satisfies $\sum_{(n, \lambda) \in R_1} 2^{-\lambda} < 1$.

*Proof.*
**(1) Inner Kraft sum for a fixed $n$:** If $n \notin \bigcup_{\ell \ge 12} \mathcal{N}_\ell$, then $R_2(n) = \emptyset$. Otherwise, $n$ belongs to a unique $\mathcal{N}_\ell$ ($\ell \ge 12$). For each inner column $a$ visited in outer column $n$, the emitted request lengths for $a$ in $R_2(n)$ are strictly decreasing integers $h_1 + 1 > h_2 + 1 > \dots > h_r + 1$ (by Lemma 3.2), whose geometric weight sum satisfies
$$\sum_{j=1}^r 2^{-(h_j + 1)} \;<\; 2 \cdot 2^{-(h_r + 1)} \;=\; 2^{-h_r}.$$
- If inner column $a$ was abandoned via Case 2 at its final row $h_r$, then $K(a \mid n) \le K_t(a \mid n) \le h_r - 1$, so $2^{-h_r} = \frac{1}{2} \cdot 2^{-(h_r - 1)} \le \frac{1}{2} \cdot 2^{-K(a \mid n)}$. Since Case 2 visits distinct $a$, summing over all abandoned inner columns in $n$ gives at most $\frac{1}{2} \sum_{a} 2^{-K(a \mid n)} \le \frac{1}{2}$.
- At most one inner column $a_{\mathrm{last}}$ visited in $n$ is never abandoned via Case 2 (either $n$ itself was abandoned via Case 1 while in $a_{\mathrm{last}}$, or $a_{\mathrm{last}} = a^*$ is the final winning column). Its last row satisfies $h_r \ge h_{\min} = \lfloor \ell / 2 \rfloor \ge 6$ (since $\ell \ge 12$), contributing strictly less than $2^{-h_{\min}} \le 2^{-6} = \frac{1}{64}$.

Hence $\sum_{(a, \lambda) \in R_2(n)} 2^{-\lambda} < \frac{1}{2} + \frac{1}{64} = \frac{33}{64} < 1$.

**(2) Global outer Kraft sum across all $\ell \ge 12$:** For each outer column $n \in \mathcal{N}_\ell$ visited by $G_\ell$, an outer request $(n, a + 1)$ is emitted *only* upon first entering each inner column $a$ (Cases 1 and 2, never Case 3). Since $a$ strictly decreases in column $n$, the emitted request lengths for $n$ are strictly decreasing integers $a_1 + 1 > a_2 + 1 > \dots > a_s + 1$, with weight sum
$$\sum_{j=1}^s 2^{-(a_j + 1)} \;<\; 2 \cdot 2^{-(a_s + 1)} \;=\; 2^{-a_s}.$$
- If outer column $n$ was abandoned via Case 1 at its final inner column $a_s$, then $K(n) \le a_s - 1$, so $2^{-a_s} \le \frac{1}{2} \cdot 2^{-K(n)}$. Because the sets $\mathcal{N}_\ell$ ($\ell \ge 12$) are pairwise disjoint, every abandoned outer column $n$ across all $\ell \ge 12$ is distinct, and summing over all abandoned outer columns yields at most $\frac{1}{2} \sum_{n \in \mathbb{N}} 2^{-K(n)} \le \frac{1}{2}$.
- For each $\ell \ge 12$, there is exactly one surviving outer column $n^*_\ell \in \mathcal{N}_\ell$, whose final inner column satisfies $a_s = a^*_\ell \ge a_{\min} = 2^{\ell - 1} + 1$, contributing strictly less than $2^{-(2^{\ell - 1} + 1)}$. Summing over all $\ell \ge 12$ gives
  $$\sum_{\ell = 12}^{\infty} 2^{-(2^{\ell - 1} + 1)} \;<\; 2 \cdot 2^{-(2^{11} + 1)} \;=\; 2^{-2048} \;<\; \frac{1}{2}.$$

Hence $\sum_{(n, \lambda) \in R_1} 2^{-\lambda} < \frac{1}{2} + 2^{-2048} < 1$. $\square$

### 3.3 Proof of Theorem 3.1 (Transfer from $(a^*, h^*)$ to True $(a, h)$)

By Lemma 3.3 and the Kraft–Chaitin Theorem, $R_1$ defines a computable prefix-free decompressor $V_1$ and $\{R_2(n)\}_{n \in \mathbb{N}}$ uniformly defines a computable conditional prefix-free decompressor $V_2(\cdot \mid \cdot)$. By optimality of $U_K$, there exist fixed constants $c_{V_1}, c_{V_2}$ (depending only on $U_K$, independent of $\ell$) such that $K(n) \le K_{V_1}(n) + c_{V_1}$ and $K(a \mid n) \le K_{V_2}(a \mid n) + c_{V_2}$ for all $n, a$. Set $C_1 := 1 + \max(0, c_{V_1})$ and $C_2 := 1 + \max(0, c_{V_2})$.

Fix any $\ell \ge 12$, and let $(n^*, a^*, h^*)$ be the final stabilized state of $G_\ell$ from Lemma 3.2. Because Cases 1, 2, and 3 never fire after stabilization, while requests $(n^*, a^* + 1) \in R_1$ and $(a^*, h^* + 1) \in R_2(n^*)$ were emitted, we obtain:
1. $a^* \le K(n^*) \le a^* + C_1$,
2. $h^* \le K(a^* \mid n^*) \le h^* + C_2$,
3. $K(h^* \mid n^*, a^*) \ge b = \lfloor \log_2(\lceil \ell / 2 \rceil - 2) \rfloor$.

Now set $n := n^*$, $a := K(n)$, and $h := K(a \mid n)$.

- **Bound on $a$:** From (1) and $a^* \in [2^{\ell - 1} + 1, 2^\ell - 2]$, we get $2^{\ell - 1} + 1 \le a \le 2^\ell - 2 + C_1$, proving Part 1 of Theorem 3.1.
- **Bound on $|h - h^*|$:** Define the lower-semicomputable conditional semimeasure
  $$Q_0(y \mid n') \;:=\; \frac{1}{2C_1 + 1} \sum_{\delta = -C_1}^{C_1} 2^{-K(y - \delta \mid n')}.$$
  For every $n'$, $\sum_{y \in \mathbb{Z}} Q_0(y \mid n') = \frac{1}{2C_1 + 1} \sum_{\delta = -C_1}^{C_1} \sum_y 2^{-K(y - \delta \mid n')} \le 1$. By the Conditional Coding Theorem, there is a constant $C_3$ (depending only on $U_K$ and $C_1$) such that for all $n', y$ and all $\delta \in [-C_1, C_1]$, $K(y \mid n') \le K(y - \delta \mid n') + C_3$. Since $a - a^* \in [0, C_1]$, this yields $|K(a \mid n) - K(a^* \mid n)| \le C_3$, and combining with (2) gives
  $$|h - h^*| \;\le\; |K(a \mid n) - K(a^* \mid n)| + |K(a^* \mid n) - h^*| \;\le\; C_3 + C_2 \;=:\; C_4.$$
  Since $h^* \in [\lfloor \ell / 2 \rfloor, \ell - 3]$, this proves Part 2 of Theorem 3.1.
- **Lower bound on $K(h \mid n, a)$:** Define the lower-semicomputable conditional semimeasure
  $$Q_1(y \mid n', a') \;:=\; \frac{1}{(C_1 + 1)(2C_4 + 1)} \sum_{\delta_1 = 0}^{C_1} \sum_{\delta_2 = -C_4}^{C_4} 2^{-K(y - \delta_2 \mid n',\, a' + \delta_1)}.$$
  For every $(n', a')$, $\sum_{y \in \mathbb{Z}} Q_1(y \mid n', a') \le 1$. Taking $(n', a', y) = (n, a^*, h^*)$ and selecting the single term $\delta_1 = a - a^* \in [0, C_1]$ and $\delta_2 = h^* - h \in [-C_4, C_4]$ gives
  $$Q_1(h^* \mid n, a^*) \;\ge\; \frac{1}{(C_1 + 1)(2C_4 + 1)} \cdot 2^{-K(h \mid n, a)}.$$
  By the Conditional Coding Theorem, there is a constant $C_6$ (depending only on $U_K, C_1, C_4$, independent of $\ell$) such that
  $$K(h^* \mid n, a^*) \;\le\; K(h \mid n, a) + C_6.$$
  Combining with (3) gives $K(h \mid n, a) \ge \lfloor \log_2(\lceil \ell / 2 \rceil - 2) \rfloor - C_6$, proving Part 3 and completing the proof of Theorem 3.1. $\square$

---

## 4. Witness Construction and Proof of the Lower Bound (Main Theorem Parts 1 & 2)

Let $C_1, C_4, C_6$ be the constants from Theorem 3.1. Fix any sufficiently large integer $\ell$ (the exact explicit threshold $\ell \ge \ell_0$ is specified below; in particular $\ell \ge \max(12, \lceil \log_2(C_1 + 2) \rceil)$), and let $n \in [2^{2^\ell}, 2^{2^\ell + 1} - 1]$, $a = K(n)$, and $h = K(a \mid n)$ be given by Theorem 3.1.

Because $2^\ell > C_1$, we have
$$0 \;<\; 2^{\ell - 1} + 1 \;\le\; a \;\le\; 2^\ell - 2 + C_1 \;<\; 2^{\ell + 1}.$$
Hence $a$ has a unique zero-padded $(\ell + 1)$-bit binary representation $\mathrm{bin}_{\ell + 1}(a) \in \{0, 1\}^{\ell + 1}$.

### Step 4.1: Selecting an Independent Suffix $r \in \{0, 1\}^n$

Set $z := (n, a, h, K(h \mid n, a))$. Because $\sum_{r \in \{0, 1\}^n} 2^{-K(r \mid z)} \le 1$ and $|\{0, 1\}^n| = 2^n$, there exists at least one string $r \in \{0, 1\}^n$ such that
$$K\big(r \mid n, a, h, K(h \mid n, a)\big) \;\ge\; n.$$
Fix such a string $r$.

- **Conditional complexity of $r$:** Consider the conditional prefix-free decompressor $M_{\mathrm{copy}}(p \mid n', \text{aux}) := p$ if $|p| = n'$, and undefined otherwise (prefix-free for every fixed $n'$). By optimality of $U_K$, $K(r \mid n, a) \le n + c_{\mathrm{copy}}$ and $K(r \mid n, a, h) \le n + c_{\mathrm{copy}}$. On the other hand, adding auxiliary inputs can only decrease complexity up to $O(1)$:
  $$n \;\le\; K\big(r \mid n, a, h, K(h \mid n, a)\big) \;\le\; K(r \mid n, a, h) + O(1) \;\le\; K(r \mid n, a) + O(1).$$
  Thus both $K(r \mid n, a) = n + O(1)$ and $K(r \mid n, a, h) = n + O(1)$.
- **Independence of $h$ from $r$ given $(n, a)$:** Apply Conditional Symmetry of Information (with background condition $(n, a)$) to the pair $(h, r)$ in both orders:
  $$K(h \mid n, a) + K\big(r \mid n, a, h, K(h \mid n, a)\big) \;=\; K(h, r \mid n, a) + O(1) \;=\; K(r \mid n, a) + K\big(h \mid n, a, r, K(r \mid n, a)\big) + O(1).$$
  The left-hand side is at least $K(h \mid n, a) + n$. On the right-hand side, $K(r \mid n, a) \le n + c_{\mathrm{copy}}$ and $K(h \mid n, a, r, K(r \mid n, a)) \le K(h \mid n, a, r) + O(1)$. Canceling $n$ and applying Theorem 3.1(3) yields
  $$K(h \mid n, a, r) \;\ge\; K(h \mid n, a) - O(1) \;\ge\; \log_2 \ell - O(1). \tag{4.1}$$

### Step 4.2: The Witness String $x$ and Computable Bijection

Define the witness string
$$x \;:=\; \mathrm{bin}_{\ell + 1}(a)\, r \;\in\; \{0, 1\}^{n + \ell + 1}.$$
Define the computable function $f(k) := k + \lfloor \log_2 \lfloor \log_2 k \rfloor \rfloor + 1$ for integers $k \ge 4$. Since $k \mapsto k$ strictly increases by $1$ and $k \mapsto \lfloor \log_2 \lfloor \log_2 k \rfloor \rfloor$ is non-decreasing, $f$ is strictly increasing and hence computably invertible on its range. Because $2^{2^\ell} \le n < 2^{2^\ell + 1}$, we have $\lfloor \log_2 n \rfloor = 2^\ell$, hence $\lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor = \ell$, and therefore
$$|x| \;=\; n + \ell + 1 \;=\; f(n).$$
Thus from $x$ alone, an algorithm computes $|x|$, recovers $n = f^{-1}(|x|)$ and $\ell = \lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor$, splits $x$ into its first $\ell + 1$ bits (recovering $a$) and its last $n$ bits (recovering $r$). Conversely, from $(n, a, r)$ with $n \ge 4$ and $0 \le a < 2^{\lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor + 1}$, an algorithm computes $x$. Hence $x \leftrightarrow (n, a, r)$ is a computable bijection on its domain, implying
$$K(x) = K(n, a, r) + O(1) \qquad \text{and} \qquad K(x \mid n) = K(a, r \mid n) + O(1).$$

### Step 4.3: Exact Prefix Complexity $K(x)$

Applying Symmetry of Information to the pair $(n, (a, r))$ and recalling that $a = K(n)$ is computable from $(n, K(n))$, we obtain:
$$K(x) \;=\; K(n, a, r) + O(1) \;=\; K(n) + K\big(a, r \mid n, K(n)\big) + O(1) \;=\; a + K(r \mid n, a) + O(1) \;=\; n + a + O(1).$$
Let $c_6 \ge 0$ be a constant (depending only on $U_K$) such that
$$\big|\, K(x) - (n + a) \,\big| \;\le\; c_6. \tag{4.2}$$

### Step 4.4: Plain Complexity $C(x)$ Recovers $h$

Applying Conditional Symmetry of Information (with condition $n$) to $(a, r)$ and recalling $h = K(a \mid n)$ and $K(r \mid n, a, h) = n + O(1)$:
$$K(x \mid n) \;=\; K(a, r \mid n) + O(1) \;=\; K(a \mid n) + K\big(r \mid n, a, K(a \mid n)\big) + O(1) \;=\; h + n + O(1).$$
Set $c := C(x)$. By Lemma 1.1(1)–(2) and the Elias gamma bound $K(z) \le 2\lfloor \log_2(|z| + 1) \rfloor + O(1) \le 2\lceil \log_2(|z| + 2) \rceil + O(1)$, there is a constant $c_A \ge 0$ (depending only on $U_C, U_K$) such that
$$\big|\, c - (n + h) \,\big| \;\le\; \big| K(x \mid c) - K(x \mid n) \big| + O(1) \;\le\; 2\lceil \log_2(|c - n| + 2) \rceil + c_A. \tag{4.3}$$

We first rule out $c < n$ for large $\ell$. For every integer $u \ge 1$, letting $k := \lceil \log_2(u + 2) \rceil \ge 2$, we have $u + 2 > 2^{k - 1}$, i.e., $u \ge 2^{k - 1} - 1$, and therefore
$$u - 2\lceil \log_2(u + 2) \rceil \;\ge\; 2^{k - 1} - 2k - 1 \;\ge\; -3$$
(indeed, $2^{k - 1} - 2k - 1$ equals $-3, -3, -1, 5$ for $k = 2, 3, 4, 5$, and strictly increases with $k$ for $k \ge 4$ since $2^k - 2(k + 1) - (2^{k-1} - 2k) = 2^{k-1} - 2 > 0$; the minimum $-3$ is attained at $u = 1$ and $u = 3$). If $c < n$, setting $u := n - c \ge 1$ in (4.3) gives
$$u + h \;=\; (n + h) - c \;\le\; 2\lceil \log_2(u + 2) \rceil + c_A \implies h \;\le\; c_A + 3.$$
By Theorem 3.1(2), $h \ge \lfloor \ell / 2 \rfloor - C_4$. Therefore, taking $\ell \ge \ell_0 := \max\big(12,\, \lceil \log_2(C_1 + 2) \rceil,\, 2(C_4 + c_A + 4)\big)$ makes $c < n$ **impossible**, forcing $c \ge n$.

On the other hand, using the identity plain machine $I(y) = y$, we have $c = C(x) \le |x| + c_I = n + \ell + 1 + c_I$, so $0 \le c - n \le \ell + 1 + c_I$. Substituting this into (4.3) yields a constant $c_5 \ge 0$ (depending only on $U_C, U_K$) such that
$$\big|\, (C(x) - n) - h \,\big| \;\le\; 2\log_2 \ell + c_5. \tag{4.4}$$

### Step 4.5: Conditional Semimeasure Reduction and Final Lower Bound

For any valid triple $(n', a', r')$ (meaning $n' \ge 4$ and $0 \le a' < 2^{\lfloor \log_2 \lfloor \log_2 n' \rfloor \rfloor + 1}$), let $x(n', a', r') := \mathrm{bin}_{\lfloor \log_2 \lfloor \log_2 n' \rfloor \rfloor + 1}(a')\, r'$. Define the lower-semicomputable function $Q(h' \mid n', a', r')$ for $h' \in \mathbb{Z}$ by
$$Q(h' \mid n', a', r') \;:=\; \sum_{\delta' \in \mathbb{Z}} \sum_{\eta' \in \mathbb{Z}} 2^{-|E_{\mathbb{Z}}^\gamma(\delta')| - |E_{\mathbb{Z}}^\gamma(\eta')|} \cdot 2^{-K\big(n' + h' - \eta' \;\big|\; x(n', a', r'),\, n' + a' + \delta'\big)}$$
(taking the inner term to be $0$ whenever $n' + h' - \eta' < 0$ or $n' + a' + \delta' < 0$, and $Q = 0$ on invalid triples). For every $(n', a', r')$,
$$\sum_{h' \in \mathbb{Z}} Q(h' \mid n', a', r') \;\le\; \sum_{\delta' \in \mathbb{Z}} 2^{-|E_{\mathbb{Z}}^\gamma(\delta')|} \sum_{\eta' \in \mathbb{Z}} 2^{-|E_{\mathbb{Z}}^\gamma(\eta')|} \underbrace{\sum_{h' \in \mathbb{Z}} 2^{-K(n' + h' - \eta' \mid x(n', a', r'),\, n' + a' + \delta')}}_{\le 1} \;\le\; 1.$$

Evaluate $Q$ at $(n', a', r', h') = (n, a, r, h)$ and retain the single term with
$$\delta' := K(x) - (n + a), \qquad \eta' := h - (C(x) - n),$$
for which $n + h - \eta' = C(x)$ and $n + a + \delta' = K(x)$. By (4.2) and (4.4), $|\delta'| \le c_6$ and $|\eta'| \le 2\log_2 \ell + c_5$, so:
- $|E_{\mathbb{Z}}^\gamma(\delta')| \le 2\lfloor \log_2(c_6 + 1) \rfloor + 2 = O(1)$,
- $|E_{\mathbb{Z}}^\gamma(\eta')| \le 2\lfloor \log_2(2\log_2 \ell + c_5 + 1) \rfloor + 2 = 2\log_2\log_2 \ell + O(1)$.

Hence the Conditional Coding Theorem yields
$$K(h \mid n, a, r) \;\le\; -\log_2 Q(h \mid n, a, r) + O(1) \;\le\; K\big(C(x) \mid x, K(x)\big) + 2\log_2\log_2 \ell + O(1).$$
Combining this with (4.1) gives
$$K\big(C(x) \mid x, K(x)\big) \;\ge\; \log_2 \ell - 2\log_2\log_2 \ell - O(1). \tag{4.5}$$
*(Remark: replacing $E_{\mathbb{Z}}^\gamma(\eta')$ with $E_{\mathbb{Z}}^\delta(\eta')$ tightens the second-order term in (4.5) to $-\log_2\log_2 \ell - 2\log_2\log_2\log_2 \ell - O(1)$.)*

### Step 4.6: Expressing $\ell$ in Terms of $|x|$

For every $\ell \ge 12$, since $n \in [2^{2^\ell}, 2^{2^\ell + 1} - 1]$ and $\ell + 1 < 2^{2^\ell + 1}$, we have
$$2^{2^\ell} \;<\; |x| = n + \ell + 1 \;<\; 2^{2^\ell + 1} + \ell + 1 \;<\; 2^{2^\ell + 2} \;<\; 2^{2^{\ell + 1}}.$$
Taking $\log_2$ twice gives $\ell < \log^{(2)} |x| < \ell + 1$, so $\log^{(3)} |x| - 1 < \log_2 \ell < \log^{(3)} |x|$ and $\log_2\log_2 \ell < \log^{(4)} |x|$. Substituting into (4.5) yields a constant $c_- > 0$ (depending only on $U_C, U_K$) such that for every $\ell \ge \ell_0$,
$$K\big(C(x) \mid x, K(x)\big) \;\ge\; \log^{(3)} |x| - 2\log^{(4)} |x| - c_-.$$
This proves Part 1 of the Main Theorem, and Part 2 follows immediately from Proposition 2.1. $\square$

---

## 5. The Enumeration Index Lemma and Matching Upper Bound (Main Theorem Part 3)

We now prove that the $\log^{(3)} |x|$ lower bound of Section 4 is asymptotically optimal.

### Lemma 5.1 (Enumeration Index Lemma: $K(K(K(x)) \mid x, K(x)) = O(1)$)

For every optimal prefix-free machine $U_K$, there exist constants $d_0, d_5 \ge 0$ (depending only on $U_K$) and a **partial computable** function $r(x, m)$ (halting whenever $K(x) \le m$) such that for **every** string $x \in \{0, 1\}^*$, setting $m := K(x)$:
$$-(d_0 + 1) \;\le\; m - K(m) - r(x, m) \;\le\; d_5.$$
In particular, $K\big(K(K(x)) \mid x, K(x)\big) = O(1)$ for all $x \in \{0, 1\}^*$.

*Proof.*
For each $m \in \mathbb{N}$, let $S_m := \{y \in \{0, 1\}^* : K(y) \le m\}$, computably enumerated uniformly in $m$ without repetitions (by dovetailing $U_K$ on all programs of length $\le m$); write $y_{m, 1}, y_{m, 2}, \dots, y_{m, |S_m|}$ for the elements of $S_m$ in enumeration order.

1. **Upper bound on $|S_m|$:** Define the lower-semicomputable function $q(m) := \frac{1}{2} |S_m| \cdot 2^{-m}$. By Fubini's theorem for non-negative sums,
   $$\sum_{m = 0}^{\infty} q(m) \;=\; \frac{1}{2} \sum_{m = 0}^{\infty} \sum_{\substack{y \in \{0, 1\}^* \\ K(y) \le m}} 2^{-m} \;=\; \frac{1}{2} \sum_{y \in \{0, 1\}^*} \sum_{m = K(y)}^{\infty} 2^{-m} \;=\; \frac{1}{2} \sum_{y \in \{0, 1\}^*} 2 \cdot 2^{-K(y)} \;=\; \sum_{y \in \{0, 1\}^*} 2^{-K(y)} \;\le\; 1.$$
   By the Coding Theorem, there exists a constant $d_0 \ge 0$ such that $q(m) \le 2^{d_0} \cdot 2^{-K(m)}$ for all $m \in \mathbb{N}$, i.e.,
   $$|S_m| \;\le\; 2^{m - K(m) + d_0 + 1}. \tag{5.1}$$

2. **Lower bound on the enumeration index of $x$ (no early appearance):** Define the partial computable function $i(x, m)$ by enumerating $S_m$ until $x$ appears and returning the unique index $i \in \{1, \dots, |S_m|\}$ with $y_{m, i} = x$ (halting iff $x \in S_m$, i.e., $K(x) \le m$, and diverging when $K(x) > m$), and set the partial computable function $r(x, m) := \lfloor \log_2 i(x, m) \rfloor \ge 0$. For $m = K(x)$ we have $x \in S_m$, so $i(x, m)$ and $r(x, m)$ halt; set
   $$\Delta \;:=\; m - K(m) - r(x, m) \;\in\; \mathbb{Z}.$$
   Since $2^{r(x, m)} \le i(x, m) \le |S_m|$, (5.1) immediately gives $\Delta \ge -(d_0 + 1)$.

   To upper-bound $\Delta$ (even if $x$ appears arbitrarily early in $S_m$), define the lower-semicomputable function $P : \{0, 1\}^* \to [0, 1]$ by
   $$P(y) \;:=\; \sum_{m' = 0}^{\infty} \sum_{r' = 0}^{\infty} \sum_{i' = 2^{r'}}^{2^{r' + 1} - 1} \mathbf{1}\big[i' \le |S_{m'}| \text{ and } y = y_{m', i'}\big] \cdot 2^{-K(m', r') - r'}.$$
   For each fixed $(m', r')$, the inner index $i'$ ranges over $2^{r'}$ values, each contributing weight $2^{-K(m', r') - r'}$, so
   $$\sum_{y \in \{0, 1\}^*} P(y) \;\le\; \sum_{m' = 0}^{\infty} \sum_{r' = 0}^{\infty} 2^{r'} \cdot 2^{-K(m', r') - r'} \;=\; \sum_{m', r' \ge 0} 2^{-K(m', r')} \;\le\; 1.$$
   Evaluating $P(x)$ at the single term $(m', r', i') = (m, r(x, m), i(x, m))$ gives $P(x) \ge 2^{-K(m, r(x, m)) - r(x, m)}$. By the Coding Theorem, there is a constant $d_1 \ge 0$ such that
   $$m \;=\; K(x) \;\le\; K\big(m, r(x, m)\big) + r(x, m) + d_1.$$
   By Symmetry of Information, $K(m, r(x, m)) \le K(m) + K(r(x, m) \mid m, K(m)) + d_2$. Because $r(x, m) = m - K(m) - \Delta$ is computable from $(m, K(m))$ and $\Delta$, we have $K(r(x, m) \mid m, K(m)) \le K(\Delta) + d_3$. Combining these inequalities yields
   $$m \;\le\; K(m) + K(\Delta) + r(x, m) + d_1 + d_2 + d_3 \implies \Delta \;\le\; K(\Delta) + d_1 + d_2 + d_3.$$
   By the Elias gamma bound $K(\Delta) \le 2\lfloor \log_2(|\Delta| + 1) \rfloor + d_4$, we obtain for $\Delta \ge 1$ that $\Delta - 2\lfloor \log_2(\Delta + 1) \rfloor \le d_1 + d_2 + d_3 + d_4$. Since $\Delta - 2\lfloor \log_2(\Delta + 1) \rfloor \to +\infty$ as $\Delta \to +\infty$, there exists a fixed constant $d_5 \ge 0$ (depending only on $U_K$) such that $\Delta \le d_5$ for **every** $x \in \{0, 1\}^*$.

3. **Conclusion:** For every $x \in \{0, 1\}^*$ and $m = K(x)$, $K(m) = m - r(x, m) - \Delta$ lies in the constant-width interval $[m - r(x, m) - d_5, \, m - r(x, m) + d_0 + 1]$ of size $d_0 + d_5 + 2$, which is partial-computable from $(x, m)$ (halting whenever $K(x) \le m$, and in particular at $m = K(x)$). Hence $K(K(K(x)) \mid x, K(x)) \le \lceil \log_2(d_0 + d_5 + 2) \rceil + O(1) = O(1)$. $\square$

### Lemma 5.2 (One-Sided Sharp Solovay Bound)

For every $x \in \{0, 1\}^*$, setting $m := K(x)$ and $j := m - K(m)$:
$$-O(1) \;\le\; C(x) - (m - K(m)) \;\le\; K(K(m)) + 2\log_2\big(K(K(m)) + 2\big) + O(1).$$

*Proof.*
First suppose $j = m - K(m) < 0$. Then $m < K(m) \le 2\lfloor \log_2(m + 1)\rfloor + O(1)$, which forces $m = O(1)$ (hence $0 \le C(x) \le m + O(1) = O(1)$ and $-O(1) \le j < 0$), so both inequalities $-O(1) \le C(x) - j \le K(K(m)) + 2\log_2(K(K(m)) + 2) + O(1)$ hold trivially. Assume henceforth that $j \in \mathbb{N}$ ($j \ge 0$).

By Symmetry of Information applied to $(m, x)$ (with $K(x, m) = K(x) + O(1) = m + O(1)$):
$$m \;=\; K(m) + K(x \mid m, K(m)) + O(1) \implies K(x \mid m, K(m)) \;=\; j + O(1).$$
- **Lower bound on $C(x) - j$:** Since $j = m - K(m) \in \mathbb{N}$ is computable from $(m, K(m))$, $K(x \mid m, K(m)) \le K(x \mid j) + O(1)$, so $j \le K(x \mid j) + O(1)$. By Lemma 1.1(1)–(2) (applied to $C(x), j \in \mathbb{N}$), $K(x \mid j) \le K(x \mid C(x)) + K(C(x) - j) + O(1) = C(x) + K(C(x) - j) + O(1)$. If $j > C(x)$, then $u := j - C(x) \ge 1$ satisfies $u \le 2\lfloor \log_2(u + 1) \rfloor + O(1)$, forcing $u = O(1)$. Hence $C(x) - j \ge -O(1)$.
- **Upper bound on $C(x) - j$:** For $j' \in \mathbb{N}$, define the conditional semimeasure $P_1(y \mid j') := \sum_{k \ge 0} 2^{-K(k) - K(y \mid j' + k, k)}$ (here $j' + k \in \mathbb{N}$ for every $k \ge 0$, and $\sum_y P_1(y \mid j') \le \sum_{k \ge 0} 2^{-K(k)} \le 1$). Selecting $k = K(m) \ge 0$ at $j' = j \in \mathbb{N}$ gives $j + k = m$ and hence, by the Conditional Coding Theorem,
  $$K(x \mid j) \;\le\; K(K(m)) + K(x \mid m, K(m)) + O(1) \;=\; j + K(K(m)) + O(1).$$
  By Lemma 1.1(1)–(2),
  $$C(x) \;=\; K(x \mid C(x)) + O(1) \;\le\; K(x \mid j) + K(C(x) - j) + O(1) \;\le\; j + K(K(m)) + 2\lfloor \log_2(|C(x) - j| + 1) \rfloor + O(1).$$
  Write $g := \max(0, C(x) - j)$ and $B := K(K(m)) \ge 0$. Then $g \le B + 2\log_2(g + 2) + c_S$ for a constant $c_S$. Because $(g + 2)^4 \le 2^{g + 8}$ for all integers $g \ge 0$ (verified directly for $0 \le g \le 4$, and for $g \ge 4$ by induction since $(g + 3)^4 / (g + 2)^4 \le (7/6)^4 = 2401/1296 < 2$), taking $\frac{1}{2}\log_2$ gives $2\log_2(g + 2) \le \frac{g}{2} + 4$ for all $g \ge 0$. Thus $g \le 2B + 2c_S + 8$, and substituting back into $2\log_2(g + 2)$ yields
  $$C(x) - j \;\le\; B + 2\log_2(2B + 2c_S + 10) + c_S \;=\; K(K(m)) + 2\log_2\big(K(K(m)) + 2\big) + O(1). \quad \square$$

### Proof of Main Theorem Part 3

Let $x \in \{0, 1\}^*$ have length $N := |x| \ge 16$, and let $m := K(x)$.
1. Since $K(x) \le N + K(N) + O(1) \le N + 2\log_2 N + O(1)$, we have
   - $K(m) \le |E_{\mathbb{Z}}^\delta(m)| + O(1) \le \log_2 N + O(\log^{(2)} N)$,
   - $K(K(m)) \le |E_{\mathbb{Z}}^\delta(K(m))| + O(1) \le \log^{(2)} N + 2\log^{(3)} N + O(1)$.
2. Given $(x, m)$ with $m = K(x)$, evaluate the partial-computable function $r := r(x, m)$ from Lemma 5.1 (which halts because $x \in S_m$). Set $u := C(x) - r \in \mathbb{Z}$. Combining Lemma 5.1 ($m - K(m) - r = \Delta \in [-(d_0 + 1), d_5]$) with Lemma 5.2 yields
   $$-O(1) \;\le\; u \;=\; \big(C(x) - (m - K(m))\big) + \Delta \;\le\; \log^{(2)} N + 4\log^{(3)} N + O(1).$$
3. Define the conditional prefix-free decompressor $M_{\mathrm{ub}}(p \mid x, m)$ that decodes $u \in \mathbb{Z}$ from the prefix-free code $p = E_{\mathbb{Z}}^\delta(u)$, runs the partial-computable enumeration of $S_m$ until $x$ appears to compute $r(x, m)$, and outputs $r(x, m) + u \in \mathbb{N}$ if $r(x, m) + u \ge 0$ (diverging safely whenever $x \notin S_m$ or $r(x, m) + u < 0$, so $\mathrm{dom}(M_{\mathrm{ub}}(\cdot \mid x, m)) \subseteq \mathrm{Im}(E_{\mathbb{Z}}^\delta)$ is prefix-free for every $(x, m) \in \{0, 1\}^* \times \mathbb{N}$). At $m = K(x)$ we have $x \in S_m$, so for $u = C(x) - r(x, m)$ we have $r(x, m) + u = C(x) \ge 0$ and $M_{\mathrm{ub}}(E_{\mathbb{Z}}^\delta(u) \mid x, m) = C(x)$, with code length
   $$|E_{\mathbb{Z}}^\delta(u)| \;=\; \lfloor \log_2(|u| + 1) \rfloor + 2\lfloor \log_2(\lfloor \log_2(|u| + 1) \rfloor + 1) \rfloor + 2 \;\le\; \log^{(3)} N + 2\log^{(4)} N + O(1)$$
   (using $\log_2(\log^{(2)} N + 4\log^{(3)} N + c) \le \log^{(3)} N + O(1)$ for all $N \ge 16$).
   By optimality of $U_K$, $K(C(x) \mid x, K(x)) \le \log^{(3)} |x| + 2\log^{(4)} |x| + c_+$ for a constant $c_+$ depending only on $U_C, U_K$.

Finally, for any sufficiently large $N$, choosing $\ell := \lfloor \log_2 \log_2 N \rfloor - 2$ gives $2^{2^\ell + 1} + \ell + 1 \le 2^{\frac{1}{4}\log_2 N + 1} + \log^{(2)} N \le N$, so Part 1 produces a witness $x$ with $|x| \le N$ and $K(C(x) \mid x, K(x)) \ge \log_2 \ell - 2\log_2\log_2 \ell - O(1) = \log^{(3)} N - 2\log^{(4)} N - O(1)$. Together with Part 3, this establishes
$$\max_{|x| \le N} K\big(C(x) \mid x, K(x)\big) \;=\; \log^{(3)} N + O\big(\log^{(4)} N\big). \quad \square$$

---

## 6. Relation to Bauwens' 2010 PhD Thesis (Lemma 3.3.5)

In his 2010 PhD thesis (*Computability in statistical hypotheses testing, and characterizations of independence and directed influences in time series using Kolmogorov complexity*, Ghent University, May 2010, `hdl.handle.net/1854/LU-1107852`, Lemma 3.3.5, pp. 3-25–3-26), Bauwens sketched a proof claiming $K(C(x) \mid x, K(x)) \le^+ O(\mathrm{slog}\, x) = O(\log^* |x|)$ via the iteration $k_1 = K(x)$, $k_{i+1} = K(x \mid k_i^*)$. Our Main Theorem Part 1 proves $K(C(x) \mid x, K(x)) \ge \log^{(3)} |x| - 2\log^{(4)} |x| - O(1) \gg \log^* |x|$ infinitely often, **refuting** that $O(\log^* |x|)$ upper bound as well. Indeed, Bauwens himself did not retain that claim in `arXiv:1311.2092` (2013/2014), where Lemma 3.3.5's two gaps are visible:
1. It assumed $C(x) =^+ K(x \mid C(x)^*)$, which was subsequently disproved by Bauwens–Shen (*JSL* 2014) and Bauwens (`arXiv:1311.2092`, Theorem 3), where $x = B(n)$ satisfies $C(x) = n + O(1)$ yet $K(x \mid C(x)^*) = n - \log^{(2)} n + O(1)$.
2. Its inductive step claimed $(x, k_i, K(x, k_i)) \to^+ (k_{i+1}, K(x, k_{i+1}))$; however, for $i = 2$ with $k_2 = k_1 - K(k_1)$ and $M = K(x, k_2) = k_1 + O(1)$, enumerating $\{y : K(y, k_2) \le M\}$ determines $K(M, k_2) = K(k_1, K(k_1)) = K(k_1)$, not $K(k_2)$.

---

## 7. Exact Finite Verification (`verify.py`)

The companion script `verify.py` (pure Python standard library, exact `int`/`Fraction` arithmetic, zero floating-point operations or true division) independently verifies all finite combinatorial, game-theoretic, coding-theoretic, and Kraft-inequality steps of this proof:
- **Suite 0:** AST self-audit confirming zero `float`/`complex` literals, zero `ast.Div` (`/`), zero `ast.Pow` (`**`) / `pow()`, zero `random`/float `math`/third-party imports.
- **Suite 1:** Exact parameter and non-exhaustion margin verification for $G_\ell$ across $\ell \in [12, 80]$ ($2^{b-1} \le H/2 < H$, $2^{\ell-4} < A$, $2^{L-3} < 2^L$, disjointness of $\mathcal{N}_\ell$, exact inner Kraft sum $< \frac{33}{64} < 1$, exact outer Kraft sum $< \frac{1}{2} + 2^{-2048} < 1$), plus exact integer verification of the iterated-logarithm conversion between $\ell$ and $|x|$ for $\ell \in [4, 11]$.
- **Suite 2:** Full adversarial simulation of the Two-Level Gács Game against 7 distinct adaptive Black strategies (including non-largest-row pre-blackening, delayed attacks, inner-first, outer-first, and worst-case Kraft-maximizing adversaries) on scaled finite boards, coupled with an explicit online Kraft–Chaitin binary-tree codeword allocator verifying prefix-freeness and exact Kraft sums $< 1$ for $V_1$ and every $V_2(\cdot \mid n)$, plus all 5 winning invariants.
- **Suite 3:** Exact bijection $f(n) = n + \lfloor \log_2 \lfloor \log_2 n \rfloor \rfloor + 1$ and witness round-trip $x = \mathrm{bin}_{\ell+1}(a)\, r \leftrightarrow (n, a, r)$; prefix-freeness, exact decoding, exact Kraft sums $< 1$, and exact length formulas for $E_{\mathbb{Z}}^\gamma$ and $E_{\mathbb{Z}}^\delta$; exact `Fraction` semimeasure sums $\le 1$ for $Q_0, Q_1, P_{\mathrm{diff}}, Q$.
- **Suite 4:** Exact verification of $u - 2\lceil \log_2(u+2) \rceil \ge -3$ for all $u \ge 1$; finite verification of Lemma 1.1 ($|S_j^{\mathrm{cond}}| \le 2^j$), the pigeonhole existence of $r$ with $K(r \mid z) \ge n$, and the Enumeration Index Lemma identities $\sum_m \frac{1}{2} |S_m| 2^{-m} = \sum_y 2^{-K(y)} \le 1$ and $\sum_y P(y) \le 1$.

---

## References

1. **B. Bauwens**, *Relating and contrasting plain and prefix Kolmogorov complexity*, `arXiv:1311.2092v2 [cs.CC]` (v1: 8 Nov 2013; v2: 7 May 2014); journal version: *Theory of Computing Systems*, **58**(3):482–501, April 2016 (published online 18 June 2015), `DOI:10.1007/s00224-015-9636-2`.
2. **B. Bauwens**, *Computability in statistical hypotheses testing, and characterizations of independence and directed influences in time series using Kolmogorov complexity*, PhD thesis, Ghent University, May 2010 (`hdl.handle.net/1854/LU-1107852`).
3. **B. Bauwens and A. Shen**, *Complexity of complexity and strings with maximal plain and prefix Kolmogorov complexity*, *The Journal of Symbolic Logic*, **79**(2):620–632, June 2014, `DOI:10.1017/jsl.2014.15` (`arXiv:1202.6668v2`; preliminary version in *ICALP 2012*, LNCS 7391, pp. 100–108, `DOI:10.1007/978-3-642-31594-7_9`).
4. **B. Bauwens, A. Kozachinskiy, and A. Shen**, *All Kolmogorov complexity functions are optimal, but are some more optimal?*, `arXiv:2506.16180v1` (19 June 2025).
5. **P. Gács**, *On the symmetry of algorithmic information*, *Soviet Mathematics Doklady*, **15**(5):1477–1480, 1974 (Russian original: *Dokl. Akad. Nauk SSSR*, **218**(6):1265–1267, 1974).
6. **L. A. Levin**, *Laws of information conservation (nongrowth) and aspects of the foundation of probability theory*, *Problems of Information Transmission*, **10**(3):206–210, 1974 (Russian original: *Problemy Peredachi Informatsii*, **10**(3):30–35, 1974).
7. **R. M. Solovay**, *Draft of a paper (or series of papers) on Chaitin's work*, unpublished manuscript, IBM Thomas J. Watson Research Center, May 1975.
8. **M. Li and P. M. B. Vitányi**, *An Introduction to Kolmogorov Complexity and Its Applications*, 4th edition, Springer, 2019.
9. **A. Shen, V. A. Uspensky, and N. Vereshchagin**, *Kolmogorov Complexity and Algorithmic Randomness*, Mathematical Surveys and Monographs, Vol. 220, American Mathematical Society, 2017.
