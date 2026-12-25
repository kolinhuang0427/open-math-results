# Proof: Constant-Size List Approximation for Increasing Kolmogorov Complexity

## 1. Setup and Exact Theorem Statement

Fix a universal Turing machine $U$ defining plain Kolmogorov complexity
$$
C(x) := \min\{ |p| : p \in \{0,1\}^*,\; U(p) = x \}.
$$
Following Zimand (*STACS 2017*, LIPIcs Vol. 66, Art. 58, §1, p. 58:3; *Axioms* 2021, 10, 334, §1.1, p. 3), universality means that for every Turing machine $M$ there exist a computable translator $t$ and a constant $c_M \in \mathbb{N}$ such that $U(t(p)) = M(p)$ and $|t(p)| \le |p| + c_M$ for all $p \in \{0,1\}^*$. (Throughout, $\log_2$ denotes base-2 logarithm, $\{0,1\}^{\le k} := \bigcup_{j=0}^k \{0,1\}^j$, and $\binom{X}{d}$ denotes the family of $d$-element subsets of $X$.)

**Remark (relationship to *STACS 2017* and *Axioms 2021*).**
- *STACS 2017*, p. 58:2, Theorem 1 claimed list size $O(|x|^2)\,\mathrm{poly}(1/\delta)$ for $C(x) < |x|$; Theorem 2 proved list size $O(|x|)\,\mathrm{poly}(1/\delta)$ for $C(x) < |x| - \log|x| - \log\log|x|$ and asked: *"Further reducing the list size remains an interesting open question. We could not establish a lower bound, and, as far as we currently know, it is possible that even constant list size may be achievable."*
- *Axioms 2021*, p. 2, Remark 1 noted that *STACS 2017* Theorem 1 contained a bug and corrected its threshold to $C(x) < |x| - \log\log|x| - O_\delta(1)$ (list size $O(|x|^2)\,\mathrm{poly}(1/\delta)$), restating both open questions verbatim: *"Whether the bound $C(x) < |x| - \log\log|x| - O(1)$ can be improved remains open. Further reducing the list size is also an interesting open question. We could not establish a lower bound and, as far as we currently know, it is possible that even a constant list size may be achievable."*

We prove a single theorem answering **both** questions affirmatively with a strictly smaller list (a duplicate-free set of strings of length exactly $|x|$):

> **Theorem 1.** Let $U$ be a fixed universal Turing machine. There exist a constant $q_0 \in \mathbb{N}$ (depending only on $U$, explicitly $q_0 = 2c_U + 32$ for the fixed decoder machine $M$ defined in §4) and a computable function $f$ that takes as input $x \in \{0,1\}^*$ and a rational number $\delta > 0$ and outputs a finite **set** (duplicate-free list) $f(x,\delta) \subseteq \{0,1\}^{|x|}$ such that, for every $x \in \{0,1\}^*$ and every rational $\delta \in (0,1)$, setting $q := \max\!\bigl(q_0,\, \lceil \log_2(1/\delta) \rceil\bigr)$, $m := \lceil (q+7)/3 \rceil + 1$, $d := m \cdot 2^{2q}$, and $n_0(q) := 2q + 6 + \lceil \log_2 m \rceil$:
> 1. **Constant list size in $|x|$:** $|f(x,\delta)| = d$ whenever $|x| \ge n_0(q)$, and $|f(x,\delta)| = 2^{|x|} < 64d$ whenever $|x| < n_0(q)$. In particular, for all $x \in \{0,1\}^*$ and all rational $\delta \in (0,1)$,
>    $$
>    |f(x,\delta)| < 64d \le 64 \cdot \bigl(q_0 + 5 + \log_2(1/\delta)\bigr) \cdot \frac{2^{2q_0}}{\delta^2} = O_U\!\left(\frac{\log(2/\delta)}{\delta^2}\right),
>    $$
>    which is a constant independent of $|x|$ for every fixed $\delta > 0$. Moreover, $x \notin f(x,\delta)$ whenever $|x| \ge n_0(q)$.
> 2. **Constant-gap complexity threshold in $|x|$:** If $C(x) \le |x| - q - 6$ (in particular, if $C(x) < |x| - \log_2(1/\delta) - (q_0 + 6)$), then strictly more than a $(1-\delta)$ fraction of the elements $y \in f(x,\delta)$ satisfy $C(y) > C(x)$.
>
> (For $\delta \ge 1$, define $f(x,\delta) := \{x\}$ of size $1$, which satisfies the non-strict fraction bound $\ge 1 - \delta$ since $1 - \delta \le 0$; if strict $> 1 - \delta$ is also desired at $\delta = 1$, set $f(x,1) := f(x,1/2)$, which gives fraction $> 1/2 > 0$.)

**Scope note.** We do not claim to remove the remaining $\log_2(1/\delta) + O_U(1)$ gap all the way to $C(x) < |x|$, nor do we claim polynomial running time for computing $f(x,\delta)$.

---

## 2. Elementary Combinatorial Bounds

**Lemma 2 (purely rational factorial and binomial bounds).**
1. For every integer $j \ge 1$, $j! \ge 2^{j-1}$.
2. For every integer $b \ge 1$, $(1 + 1/b)^b < 3$.
3. For every integer $b \ge 1$, $b^b \le 3^b \cdot b!$.
4. For all integers $1 \le b \le a$, $\binom{a}{b} \le \bigl(3a/b\bigr)^b$.

*Proof.*
1. Base $j=1$: $1! = 1 = 2^0$. Induction step: for $j \ge 1$, $(j+1)! = (j+1)\,j! \ge 2 \cdot 2^{j-1} = 2^j$.
2. By the binomial theorem,
   $$
   \left(1 + \frac{1}{b}\right)^b
   = \sum_{j=0}^{b} \binom{b}{j} \frac{1}{b^j}
   = 1 + 1 + \sum_{j=2}^{b} \frac{1}{j!} \prod_{i=0}^{j-1} \frac{b-i}{b}
   \le 2 + \sum_{j=2}^{b} \frac{1}{j!}
   \le 2 + \sum_{j=2}^{b} \frac{1}{2^{j-1}}
   = 3 - \frac{1}{2^{b-1}} < 3,
   $$
   using part 1 (for $b=1$, the empty sum is $0$ and $(1+1)^1 = 2 < 3$).
3. Induction on $b$. Base $b=1$: $1^1 = 1 \le 3 = 3^1 \cdot 1!$. Step $b \to b+1$: using the induction hypothesis and part 2,
   $$
   (b+1)^{b+1} = (b+1) \cdot b^b \cdot \left(1 + \frac{1}{b}\right)^b
   \le (b+1) \cdot 3^b b! \cdot 3 = 3^{b+1} (b+1)!.
   $$
4. Using part 3,
   $$
   \binom{a}{b} = \frac{\prod_{i=0}^{b-1}(a-i)}{b!} \le \frac{a^b}{b!} \le \frac{a^b}{(b/3)^b} = \left(\frac{3a}{b}\right)^b. \qquad \square
   $$

---

## 3. One-Step Low-Overlap Directed Graphs

Fix integers $q \ge 1$ and $n \ge n_0(q)$, where
$$
m := \lceil (q+7)/3 \rceil + 1, \qquad
r := m \cdot 2^q, \qquad
d := m \cdot 2^{2q}, \qquad
n_0(q) := 2q + 6 + \lceil \log_2 m \rceil.
$$
Let $V := \{0,1\}^n$ and $V_{\mathrm{sz}} := |V| = 2^n$. Notice the exact relations:
- $m \ge \lceil 8/3 \rceil + 1 = 4 \ge 2$, and $3(m-1) = 3\lceil(q+7)/3\rceil \ge q+7$;
- $d = 2^q r$, so $2^{-q} d = r$ is an exact integer and $d/r = 2^q$;
- $V_{\mathrm{sz}} = 2^n \ge 2^{n_0(q)} = 2^{2q+6} \cdot 2^{\lceil \log_2 m \rceil} \ge 64 m \cdot 2^{2q} = 64d > d + 1$, so for every $u \in V$ the family $\mathcal{F}_u := \binom{V \setminus \{u\}}{d}$ is non-empty.

**Definition 3 (`(n, q)`-good graph).** A map $G : V \to \mathcal{P}(V)$ assigning to each $u \in V$ a set $G(u) \in \binom{V \setminus \{u\}}{d}$ is called **`(n, q)`-good** if for every subset $B \subseteq V$ with $1 \le |B| \le 2^{n-q-5}$,
$$
\bigl|\mathrm{BAD}_{G,q}(B)\bigr| \le \lfloor 2^{-q} |B| \rfloor,
\qquad\text{where}\qquad
\mathrm{BAD}_{G,q}(B) := \{ u \in B : |G(u) \cap B| \ge r \}.
$$

**Lemma 4 (Existence).** For every integer $q \ge 1$ and every integer $n \ge n_0(q)$, there exists an `(n, q)`-good map $G$.

*Proof.* Sample $G(u) \in \mathcal{F}_u = \binom{V \setminus \{u\}}{d}$ uniformly at random and mutually independently across all $u \in V$.

Fix an integer $K$ with $1 \le K \le 2^{n-q-5}$. Put $\alpha := V_{\mathrm{sz}} / K \ge 2^{q+5}$, and define $s := \lfloor K / 2^q \rfloor + 1$. Note:
- $1 \le s \le K$: for $K=1$, $\lfloor 1/2^q \rfloor = 0$ so $s = 1 = K$; for $K \ge 2$, $2^q \ge 2$ gives $\lfloor K/2^q \rfloor \le \lfloor K/2 \rfloor \le K - 1$, so $s \le K$.
- $2^q s > K$: writing $K = a \cdot 2^q + \rho$ with $0 \le \rho < 2^q$, we have $2^q s = 2^q(a+1) = K + (2^q - \rho) \ge K + 1 > K$. Multiplying by $m$ gives $rs = m \cdot 2^q s > mK$.
- $|\mathrm{BAD}_{G,q}(B)| > \lfloor 2^{-q} K \rfloor$ iff $|\mathrm{BAD}_{G,q}(B)| \ge s$ iff there exists $S \in \binom{B}{s}$ such that $|G(u) \cap B| \ge r$ for every $u \in S$.

Fix $B \in \binom{V}{K}$, $S \in \binom{B}{s}$, and $u \in S$. Since $u \notin G(u)$, we have $G(u) \cap B = G(u) \cap B'$ where $B' := B \setminus \{u\}$ has size $K' := K - 1$. We claim:
$$
\Pr\bigl[|G(u) \cap B| \ge r\bigr] \le \left(\frac{3 \cdot 2^q}{\alpha}\right)^r. \tag{1}
$$
If $K' < r$, the left-hand side of (1) is $0$ and (1) holds trivially. Assume $K' \ge r$. Every $A \in \mathcal{F}_u$ satisfying $|A \cap B'| \ge r$ contains at least one $r$-element subset $T \subseteq B'$, and the remaining $d - r$ elements of $A \setminus T$ form a subset of $(V \setminus \{u\}) \setminus T$ (of size $V_{\mathrm{sz}} - 1 - r$). By the union bound over $T \in \binom{B'}{r}$,
$$
\Pr\bigl[|G(u) \cap B'| \ge r\bigr]
\le \frac{\binom{K'}{r}\binom{V_{\mathrm{sz}}-1-r}{d-r}}{\binom{V_{\mathrm{sz}}-1}{d}}
= \binom{d}{r} \prod_{i=0}^{r-1} \frac{K' - i}{V_{\mathrm{sz}} - 1 - i}.
$$
(The equality holds because both sides equal $\frac{d!}{r!(d-r)!} \cdot \frac{K'!/(K'-r)!}{(V_{\mathrm{sz}}-1)!/(V_{\mathrm{sz}}-1-r)!}$, using $d \ge r$ and $V_{\mathrm{sz}} - 1 \ge d$.) For every $0 \le i \le r - 1$, the denominators satisfy $V_{\mathrm{sz}} - 1 - i \ge V_{\mathrm{sz}} - r \ge V_{\mathrm{sz}} - d > 0$, and since $K' - i = K - (i+1)$ and $K < V_{\mathrm{sz}}$,
$$
V_{\mathrm{sz}}\bigl(K - (i+1)\bigr) - K\bigl(V_{\mathrm{sz}} - (i+1)\bigr) = -(i+1)(V_{\mathrm{sz}} - K) < 0,
$$
so $\frac{K' - i}{V_{\mathrm{sz}} - 1 - i} < \frac{K}{V_{\mathrm{sz}}} = \frac{1}{\alpha}$. Applying Lemma 2(4) to $\binom{d}{r}$ gives $\binom{d}{r} \le (3d/r)^r = (3 \cdot 2^q)^r$, establishing (1).

Because the random sets $G(u)$ are mutually independent for $u \in S$ and $|S| = s$, (1) gives
$$
\Pr\bigl[\forall u \in S,\; |G(u) \cap B| \ge r\bigr] \le \left(\frac{3 \cdot 2^q}{\alpha}\right)^{rs}.
$$
Since $\alpha \ge 2^{q+5}$, we have
$$
0 < \frac{3 \cdot 2^q}{\alpha} \le \frac{3}{32} < \frac{1}{8} = 2^{-3} < 1. \tag{2}
$$
Because $rs > mK$ and the base in (2) lies in $(0,1)$, we obtain $(3 \cdot 2^q/\alpha)^{rs} \le (3 \cdot 2^q/\alpha)^{mK}$.

Next, $\binom{V_{\mathrm{sz}}}{K} \le (3 V_{\mathrm{sz}}/K)^K = (3\alpha)^K$ by Lemma 2(4), and $\binom{K}{s} \le \sum_{j=0}^K \binom{K}{j} = 2^K$, so the number of pairs $(B, S)$ with $B \in \binom{V}{K}$ and $S \in \binom{B}{s}$ is at most $(6\alpha)^K$. Taking the union bound over all such $(B, S)$, and using $m \ge 2$, (2), and $3(m-1) \ge q+7$,
$$
\begin{aligned}
\Pr\bigl[\exists B \in \tbinom{V}{K},\; |\mathrm{BAD}_{G,q}(B)| > \lfloor 2^{-q} K \rfloor\bigr]
&\le (6\alpha)^K \left(\frac{3 \cdot 2^q}{\alpha}\right)^{mK}
= \left[ 18 \cdot 2^q \cdot \left(\frac{3 \cdot 2^q}{\alpha}\right)^{m-1} \right]^K \\
&\le \bigl[ 32 \cdot 2^q \cdot 2^{-3(m-1)} \bigr]^K
= \bigl[ 2^{q + 5 - 3(m-1)} \bigr]^K
\le \bigl(2^{-2}\bigr)^K = \left(\frac{1}{4}\right)^K.
\end{aligned}
$$
Summing over all $K \in \{1, \dots, 2^{n-q-5}\}$,
$$
\Pr\bigl[G \text{ is not } (n,q)\text{-good}\bigr]
\le \sum_{K=1}^{2^{n-q-5}} \left(\frac{1}{4}\right)^K
< \sum_{K=1}^{\infty} \left(\frac{1}{4}\right)^K = \frac{1}{3} < 1.
$$
Hence at least one `(n, q)`-good map $G$ exists. $\square$

For each $q \ge 1$ and $n \ge n_0(q)$, let $G_{n,q}$ denote the lexicographically first `(n, q)`-good map (under any fixed canonical total ordering of the finite set of maps $V \to \mathcal{P}(V)$ with $|G(u)| = d$ and $u \notin G(u)$). Because Definition 3 quantifies over finitely many sets $B \subseteq \{0,1\}^n$ and Lemma 4 guarantees existence, $G_{n,q}$ is **computable** uniformly from $(n, q)$ by finite exhaustive search.

---

## 4. Prefix-Free Encoding and the Enumeration Machine $M$

Define a prefix-free encoding $\mathrm{enc} : \mathbb{N} \to \{0,1\}^+$ by writing the standard (leading-`1`) binary representation $b$ of $q + 1 \ge 1$, letting $L := |b| = \lfloor \log_2(q+1) \rfloor + 1 \ge 1$, and setting
$$
\mathrm{enc}(q) := 0^{L-1}\, 1\, b.
$$
Then $|\mathrm{enc}(q)| = (L-1) + 1 + L = 2L = 2\lfloor \log_2(q+1) \rfloor + 2$. Any string of the form $\mathrm{enc}(q) \cdot s$ is uniquely parsed into $(q, s)$ by counting the number $L-1$ of leading `0`s before the first `1`, reading the next $L$ bits $b$ to recover $q = \mathrm{int}(b) - 1$, and taking the remainder as $s$.

Define a fixed Turing machine $M$ (independent of $q_0$!) operating on input $p \in \{0,1\}^*$ as follows:
1. Parse $p = \mathrm{enc}(q) \cdot s$ (if parsing fails, $q = 0$, or $|s| = 0$, diverge).
2. Set $k := |s| - 1 + q \ge q$ and let $i \in \{0, 1, \dots, 2^{k+1-q} - 1\}$ be the integer with $(k+1-q)$-bit big-endian binary representation $s$.
3. Compute $m := \lceil (q+7)/3 \rceil + 1$, $r := m \cdot 2^q$, $n_0(q) := 2q + 6 + \lceil \log_2 m \rceil$, and $n_{\min} := \max(n_0(q),\, k + q + 6)$.
4. Dovetail simulations of $U(w)$ over all $w \in \{0,1\}^{\le k}$ (in stages $T = 1, 2, \dots$, run every $w \in \{0,1\}^{\le k}$ for $T$ steps). Maintain:
   - for each length $n' \ge n_{\min}$ encountered so far, the finite set $E_{n'}$ of halted outputs of length $n'$;
   - the cached `(n', q)`-good graph $G_{n',q}$ (computed once when $E_{n'}$ first becomes non-empty);
   - an initially empty list $L_{\mathrm{emit}}$ of emitted strings (without duplicates).
5. Whenever a newly halted simulation adds a string to $E_{n'}$ (with $n' \ge n_{\min}$), scan every $u \in E_{n'}$ not yet in $L_{\mathrm{emit}}$ (in lexicographical order); if $|G_{n',q}(u) \cap E_{n'}| \ge r$, append $u$ to $L_{\mathrm{emit}}$. As soon as $|L_{\mathrm{emit}}| = i + 1$, halt and output the $(i+1)$-th element of $L_{\mathrm{emit}}$ (0-indexed position $i$).

Note that $M$ depends only on the fixed universal machine $U$ (not on $q$, $k$, $x$, $\delta$, or $q_0$). By universality of $U$, there is a fixed constant $c_U \in \mathbb{N}$ and translator $t$ such that $U(t(p)) = M(p)$ and $|t(p)| \le |p| + c_U$ for all $p \in \{0,1\}^*$. Now fix
$$
q_0 := 2c_U + 32.
$$
(Zero circularity: $c_U$ is determined before $q_0$ is chosen.)

**Lemma 5 (Exactness and compression of $M$).** For any integers $q \ge q_0$ and $k \ge q$, define
$$
B_{n',k} := \{ u \in \{0,1\}^{n'} : C(u) \le k \},
\qquad
n_{\min} := \max(n_0(q),\, k + q + 6),
\qquad
D_{k,q} := \bigsqcup_{n' \ge n_{\min}} \mathrm{BAD}_{G_{n',q},q}(B_{n',k}).
$$
Then:
1. $D_{k,q}$ is finite and satisfies $|D_{k,q}| < 2^{k+1-q}$.
2. Every $u \in D_{k,q}$ satisfies $C(u) < k$.

*Proof.*
1. Put $B_k := \bigsqcup_{n' \ge n_{\min}} B_{n',k}$. Every $u \in B_k$ equals $U(w)$ for some $w \in \{0,1\}^{\le k}$. Since $U$ is deterministic and $|\{0,1\}^{\le k}| = \sum_{j=0}^k 2^j = 2^{k+1} - 1$, we have $|B_k| \le 2^{k+1} - 1$, so only finitely many lengths $n' \ge n_{\min}$ have $B_{n',k} \ne \emptyset$. For every such $n'$, we have $n' \ge n_0(q)$ (so $G_{n',q}$ exists by Lemma 4) and $n' \ge k + q + 6$, hence
   $$
   1 \le |B_{n',k}| \le 2^{k+1} - 1 < 2^{k+1} \le 2^{n'-q-5}.
   $$
   By Definition 3, $|\mathrm{BAD}_{G_{n',q},q}(B_{n',k})| \le \lfloor 2^{-q} |B_{n',k}| \rfloor \le 2^{-q} |B_{n',k}|$. Summing over all $n' \ge n_{\min}$ gives
   $$
   |D_{k,q}| \le 2^{-q} \sum_{n' \ge n_{\min}} |B_{n',k}| = 2^{-q} |B_k| \le 2^{-q}(2^{k+1} - 1) < 2^{k+1-q}.
   $$
2. In step 4–5 of $M$, for each length $n' \ge n_{\min}$ the set $E_{n'}$ grows monotonically inside the finite set $B_{n',k}$ and equals $B_{n',k}$ from some finite stage $T_{n'}$ onward (because $\{0,1\}^{\le k}$ is finite, so all halting computations in it finish by a finite stage). Because $|G_{n',q}(u) \cap E_{n'}|$ is non-decreasing in $E_{n'}$, a string $u \in \{0,1\}^{n'}$ satisfies $|G_{n',q}(u) \cap E_{n'}| \ge r$ at some stage if and only if $u \in B_{n',k}$ and $|G_{n',q}(u) \cap B_{n',k}| \ge r$, i.e., $u \in \mathrm{BAD}_{G_{n',q},q}(B_{n',k})$. Since duplicates are excluded, $L_{\mathrm{emit}}$ enumerates precisely $D_{k,q}$ without repetition.

   Let $u \in D_{k,q}$, and let $i \in \{0, \dots, |D_{k,q}| - 1\}$ be its 0-indexed position in $L_{\mathrm{emit}}$. By part 1, $i < 2^{k+1-q}$, so $i$ has a $(k+1-q)$-bit binary representation $s$ (with $|s| = k+1-q \ge 1$ since $k \ge q$). Setting $p := \mathrm{enc}(q) \cdot s$, machine $M$ halts and outputs $u$ on input $p$. Writing $L := \lfloor \log_2(q+1) \rfloor + 1$, we have
   $$
   C(u) \le |t(p)| \le |p| + c_U = 2L + (k + 1 - q) + c_U = k - (q - 2L - 1 - c_U).
   $$
   Since $q \ge q_0 = 2c_U + 32 \ge 32$, we have $q + 1 \ge 33 > 2^5$, so $L \ge 6$. We prove $2^{L-1} \ge 4L$ for all $L \ge 6$ by induction: base $L=6$ gives $32 \ge 24$; step $L \to L+1$ gives $2^L = 2 \cdot 2^{L-1} \ge 8L \ge 4(L+1)$ (as $4L \ge 4$). Since $q + 1 \ge 2^{L-1}$, it follows that $4L \le q + 1$, hence
   $$
   2(q - 2L - 1 - c_U) = 2q - 4L - 2 - 2c_U \ge 2q - (q+1) - 2 - 2c_U = q - 2c_U - 3 \ge 29 > 0.
   $$
   Therefore $C(u) \le k - 15 < k$. $\square$

---

## 5. Proof of Theorem 1

Define the computable function $f(x,\delta)$ for $x \in \{0,1\}^*$ (put $n := |x|$) and rational $\delta > 0$ as follows:
- If $\delta \ge 1$, output $\{x\}$.
- If $0 < \delta < 1$, write $\delta = a/b$ with integers $0 < a < b$, compute $q_\delta := \min\{ j \in \mathbb{N} : b \le a \cdot 2^j \} = \lceil \log_2(1/\delta) \rceil \ge 1$, set $q := \max(q_0, q_\delta)$, $m := \lceil (q+7)/3 \rceil + 1$, $r := m \cdot 2^q$, $d := m \cdot 2^{2q}$, and $n_0(q) := 2q + 6 + \lceil \log_2 m \rceil$.
  - **Case A ($n < n_0(q)$):** output the set $\{0,1\}^n$ (in lexicographical order).
  - **Case B ($n \ge n_0(q)$):** compute $G_{n,q}$ (the lexicographically first `(n, q)`-good map, by finite exhaustive search) and output the set $G_{n,q}(x)$ (in lexicographical order).

**Computability.** Every step is finite and effective: $q_0$ is a hardcoded constant; $q_\delta, q, m, r, d, n_0(q)$ are exact integer computations; in Case A, $\{0,1\}^n$ is finite; in Case B, $G_{n,q}$ exists by Lemma 4 and is found by testing finitely many maps against finitely many subsets $B \subseteq \{0,1\}^n$.

**Item 1 (length, distinctness, and constant size).** Assume $0 < \delta < 1$. In Case A, $f(x,\delta) = \{0,1\}^n$ consists of $2^n$ pairwise distinct strings of length $n$, and since $n \le n_0(q) - 1$,
$$
2^n \le 2^{n_0(q)-1} = 2^{2q + 5 + \lceil \log_2 m \rceil} < 2^{2q + 6} m = 64d.
$$
In Case B, $f(x,\delta) = G_{n,q}(x) \in \binom{\{0,1\}^n \setminus \{x\}}{d}$ consists of $d < 64d$ pairwise distinct strings of length $n$, and $x \notin f(x,\delta)$. Finally, since $q_\delta < \log_2(1/\delta) + 1$ and $q_0 \ge 32$, we have $2^q \le \max(2^{q_0}, 2/\delta) \le 2^{q_0}/\delta$ and
$$
m = \lceil (q+7)/3 \rceil + 1 \le \lceil (q_0 + q_\delta + 7)/3 \rceil + 1 \le q_0 + q_\delta + 4 < q_0 + 5 + \log_2(1/\delta),
$$
(using $\lceil (q_0+q_\delta+7)/3 \rceil \le q_0 + q_\delta + 3$, since $q_0 + q_\delta + 7 \le 3(q_0 + q_\delta + 3)$ holds for all $q_0, q_\delta \ge 0$). Hence
$$
|f(x,\delta)| < 64d = 64 m \cdot 2^{2q} < 64 \cdot \bigl(q_0 + 5 + \log_2(1/\delta)\bigr) \cdot \frac{2^{2q_0}}{\delta^2} = O_U\!\left(\frac{\log(2/\delta)}{\delta^2}\right).
$$

**Item 2 (complexity increase).** Assume $0 < \delta < 1$ and $C(x) = k \le n - q - 6$. Note $k \ge 0$, so $n \ge q + 6$, and $2^{-q} \le 2^{-q_\delta} \le \delta$. Also $|B_{n,k}| \le |\{0,1\}^{\le k}| = 2^{k+1} - 1 < 2^{k+1} \le 2^{n-q-5}$.
- **In Case A ($n < n_0(q)$):** we have $|B_{n,k}| < 2^{n-q-5} = 2^{-q-5} \cdot 2^n < 2^{-q} \cdot 2^n \le \delta \cdot 2^n$. Hence strictly more than $(1-\delta) \cdot 2^n = (1-\delta)|f(x,\delta)|$ strings $y \in \{0,1\}^n$ lie outside $B_{n,k}$, i.e., satisfy $C(y) > k = C(x)$.
- **In Case B ($n \ge n_0(q)$):** we have $x \in B_{n,k}$ and $1 \le |B_{n,k}| \le 2^{n-q-5}$, so Definition 3 gives $|\mathrm{BAD}_{G_{n,q},q}(B_{n,k})| \le \lfloor 2^{-q} |B_{n,k}| \rfloor$.
  - *Subcase $0 \le k < q$:* $|B_{n,k}| \le 2^{k+1} - 1 \le 2^q - 1 < 2^q$, so $\lfloor 2^{-q} |B_{n,k}| \rfloor = 0$ and $\mathrm{BAD}_{G_{n,q},q}(B_{n,k}) = \emptyset$. Thus $x \notin \mathrm{BAD}_{G_{n,q},q}(B_{n,k})$.
  - *Subcase $k \ge q$:* since $n \ge n_0(q)$ and $n \ge k + q + 6$, we have $n \ge n_{\min} = \max(n_0(q), k+q+6)$. If $x$ were in $\mathrm{BAD}_{G_{n,q},q}(B_{n,k})$, then $x \in D_{k,q}$, so Lemma 5(2) would give $C(x) < k$, contradicting $C(x) = k$. Thus $x \notin \mathrm{BAD}_{G_{n,q},q}(B_{n,k})$.

  In both subcases, $|G_{n,q}(x) \cap B_{n,k}| < r = 2^{-q} d \le \delta d$. Therefore strictly more than $d - \delta d = (1-\delta)d = (1-\delta)|f(x,\delta)|$ strings $y \in G_{n,q}(x) = f(x,\delta)$ satisfy $y \notin B_{n,k}$, i.e., $C(y) > k = C(x)$.

Finally, since $q = \max(q_0, q_\delta) < \max(q_0, \log_2(1/\delta) + 1) \le q_0 + \log_2(1/\delta)$ (as $q_0 \ge 1$ and $\log_2(1/\delta) > 0$), the hypothesis $C(x) < |x| - \log_2(1/\delta) - (q_0 + 6)$ implies $C(x) < |x| - q - 6$, hence $C(x) \le |x| - q - 6$. $\square$

---

## Appendix A: Verification of the *STACS 2017* Lemma 5(a) + Lemma 7 Bug

In *STACS 2017* (LIPIcs Vol. 66, Art. 58, pp. 58:5–58:6), Definition 4 requires that for every $k \in \{1, \dots, n\}$, $G_{n,k}$ is a $(k, \varepsilon)$ extractor, and in $G_{n,t}$ every right node with non-zero degree has degree at least $\Delta'$. To prove Theorem 1, Lemma 7 instantiates Lemma 5(a) with $t = n$, $\varepsilon = \delta^2$, $R_n = \{0,1\}^{n-a}$ ($a = -2\log n$), and right-degree lower bound $\Delta' = (1/\delta)\Delta = (2/\delta^3) D \cdot 2^a$. Letting $S \subseteq R_n$ be the set of right nodes with non-zero degree in $G_{n,n}$, double counting edges yields
$$
2^n D = \sum_{z \in S} \deg(z) \ge |S| \cdot \frac{2}{\delta^3} D \cdot 2^a
\implies \frac{|S|}{|R_n|} \le \frac{\delta^3}{2}.
$$
Applying Definition 4(1) at $k = n$ with $B = L = \{0,1\}^n$ ($|B| = 2^n$) and $A = S$ (so $|E_n(L,S)|/(|L|D) = 1$) gives
$$
1 - \frac{\delta^3}{2} \le \left| 1 - \frac{|S|}{|R_n|} \right| \le \varepsilon = \delta^2
\implies 2 \le 2\delta^2 + \delta^3,
$$
which is false for every $\delta \in (0, 1/2]$ (e.g., at $\delta = 1/2$, $2\delta^2 + \delta^3 = 5/8 < 2$). This confirms *Axioms 2021* Remark 1 acknowledging the bug in *STACS 2017* Theorem 1.
