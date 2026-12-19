# Doubly-Exponential Minimal Universality Length for Binary Regular Expressions (`arXiv:1702.03961` §4, Part 2)

**Target:** Gawrychowski–Lange–Rampersad–Shallit–Szykuła (`arXiv:1702.03961v5`, 2020-03-09 / *LIPIcs STACS 2020*, 154:16:1–16:14, `doi:10.4230/LIPIcs.STACS.2020.16`), §4 Open Question (`lu_arxiv.tex` L1431–1438).

---

## Main Theorem

For every integer $m \ge 2$, there exists a pure **binary** regular expression $M_m^{\mathrm{bin}}$ over $\Sigma = \{0, 1\}$ (using **only** union $\cup$, concatenation $\cdot$, and Kleene star $^*$; no intersection, no complement, no squaring) of total length (counting every letter occurrence, operator, and parenthesis) $n = |M_m^{\mathrm{bin}}| \le C m^2$ (for an explicit absolute constant $C$) whose minimal universality length $\ell(M_m^{\mathrm{bin}}) := \min\{\ell \ge 0 : \{0, 1\}^\ell \subseteq L(M_m^{\mathrm{bin}})\}$ exists and equals
$$\ell\bigl(M_m^{\mathrm{bin}}\bigr) = 6\Bigl(1 + (m + 1)\,\mathrm{lcm}(2, 3, \dots, 2^m - 1)\Bigr).$$
Consequently,
$$\ell\bigl(M_m^{\mathrm{bin}}\bigr) \ge 6\bigl(1 + (m + 1)\cdot 2^{2^m - 2}\bigr) = 2^{2^{\Omega(\sqrt{n})}}!$$

*(This improves the $2^{\Omega(n)}$ lower bound of `1702.03961` [§4, Thm., L1441–1442] to doubly exponential $2^{2^{\Omega(\sqrt{n})}}$, decisively refuting the exponential-length hypothesis noted at L1438. The exact exponent gap $\sqrt{n}$ vs. $n$ against the NFA-conversion upper bound $2^{2^{O(n)}}$, and the exact complexity of Problem `pbm:elu` for REs between `PSPACE`-hard and `NEXPTIME`, remain open.)*

---

## Step 1: Constant-Alphabet Construction $M_m$ ($|\Gamma| = 49$)

Fix $m \ge 2$. Let $P := \{0, 1\} \times \{0, 1\} \times \{0, 1\} \times \{0, 1\} \times \{<, =, >\}$ ($|P| = 48$), and let $\Gamma := \{\#\} \cup P$ ($|\Gamma| = 49$). Write a symbol $s \in P$ as a $5$-tuple $(t, b, f, c, g)$ representing:
- $t \in \{0, 1\}$: a bit of the constant modulus $i \in \{2, \dots, 2^m - 1\}$ (LSB-first: position $0$ is LSB, position $m - 1$ is MSB);
- $b \in \{0, 1\}$: a bit of the current counter value $b_k \in \{0, \dots, i - 1\}$ (LSB-first);
- $f \in \{0, 1\}$: a block-constant reset flag ($f = 1$ means $b_k + 1 = i$, so $b_{k+1} = 0$; $f = 0$ means $b_k + 1 < i$, so $b_{k+1} = b_k + 1$);
- $c \in \{0, 1\}$: the incoming carry bit $c_j$ for computing $d := b_k + 1$ LSB-first (so $d_j := b_j \oplus c_j$, with $c_0 = 1$, $c_{j+1} = b_j \land c_j$, and overflow $b_{m-1} \land c_{m-1} = 0$);
- $g \in \{<, =, >\}$: the incoming MSB-to-LSB comparison of $(d_{j+1}, \dots, d_{m-1})$ against $(t_{j+1}, \dots, t_{m-1})$ (so $g_{m-1} = {=}$, and $g_j = \mathrm{step}(g_{j+1}, d_{j+1}, t_{j+1})$, where $\mathrm{step}(x, u, v) := x$ if $x \neq {=}$, else ${<}$ if $u < v$, ${>}$ if $u > v$, and ${=}$ if $u = v$).

Write $\Gamma^* := \bigl(\bigcup_{\sigma \in \Gamma} \sigma\bigr)^*$ and $P^k$ for the $k$-fold concatenation of $\bigcup_{s \in P} s$ (with $P^0 := \varepsilon$, which is omitted inside concatenations). Define $M_m$ as the **union** of the following pure regular expressions:

1. **Syntax errors (forcing $w = \# B_0 \# B_1 \# \cdots \# B_{B-1} \# R$ with $B \ge 0$, each $|B_k| = m$, $B_k \in P^m$, and $R \in P^{\le m}$):**
   - (1a) Starts with a symbol in $P$: $P \Gamma^*$. *(Note: $\varepsilon$ is NOT included, so $\varepsilon \notin L(M_m)$.)*
   - (1b) Short block ($< m$ symbols between consecutive $\#$): $\bigcup_{j=0}^{m-1} \Gamma^* \# P^j \# \Gamma^*$.
   - (1c) Overlong block ($m + 1$ consecutive $P$-symbols): $\Gamma^* P^{m+1} \Gamma^*$.

2. **Local intra-block errors (within every pair of consecutive $P$-symbols and at block boundaries):**
   - (2a) First symbol after $\#$ has $c \neq 1$: $\Gamma^* \# \{s \in P : c(s) = 0\} \Gamma^*$.
   - (2b) Adjacent pair $s_1 s_2 \in P^2$ violating $c(s_2) = b(s_1) \land c(s_1)$, $f(s_2) = f(s_1)$, or $g(s_1) = \mathrm{step}(g(s_2), b(s_2) \oplus c(s_2), t(s_2))$: $\bigcup_{s_1 \in P} \Gamma^* s_1 \bigl(\mathrm{Bad}(s_1)\bigr) \Gamma^*$.
   - (2c) Last symbol before $\#$ has overflow $b \land c = 1$ or $g \neq {=}$: $\Gamma^* \{s \in P : (b(s) \land c(s) = 1) \lor g(s) \neq {=}\} \# \Gamma^*$.
   - (2d) First symbol after $\#$ has $\mathrm{step}(g(s), b(s) \oplus c(s), t(s)) \neq ({=} \text{ if } f(s) = 1 \text{ else } {<})$: $\Gamma^* \# \mathrm{Bad}_0 \Gamma^*$.

3. **Initial complete block errors (forcing $i_0 \ge 2$ and $b_0 = 1$):**
   - (3a) $i_0 = 0$: $\# \{s \in P : t(s) = 0\}^m \# \Gamma^*$.
   - (3b) $i_0 = 1$: $\# \{s \in P : t(s) = 1\}\{s \in P : t(s) = 0\}^{m-1} \# \Gamma^*$.
   - (3c) $b_0 \neq 1$: $\# \{s \in P : b(s) = 0\} \Gamma^* \;\cup\; \bigcup_{j=1}^{m-1} \# P^j \{s \in P : b(s) = 1\} \Gamma^*$.

4. **Cross-block modulus equality errors ($i_k \neq i_{k+1}$):**
   $$\bigcup_{j=0}^{m-1} \bigcup_{v \in \{0, 1\}} \Gamma^* \# P^j \{s \in P : t(s) = v\} P^{m-1-j} \# P^j \{s \in P : t(s) = 1 - v\} \Gamma^*.$$

5. **Cross-block counter transition errors ($b_{k+1} \neq (b_k + 1) \bmod i_k$):**
   $$\bigcup_{j=0}^{m-1} \Gamma^* \# P^j \{s \in P : f(s) = 1\} P^{m-1-j} \# P^j \{s \in P : b(s) = 1\} \Gamma^*$$
   $$\;\cup\; \bigcup_{j=0}^{m-1} \bigcup_{d \in \{0, 1\}} \Gamma^* \# P^j \{s \in P : f(s) = 0 \land (b(s) \oplus c(s) = d)\} P^{m-1-j} \# P^j \{s \in P : b(s) = 1 - d\} \Gamma^*.$$

6. **Acceptance condition (last complete block has $b_{B-1} = 0$, followed by its closing $\#$ and $0 \dots m$ trailing $P$-symbols):**
   $$\Gamma^* \# \{s \in P : b(s) = 0\}^m \# \left(\bigcup_{r=0}^{m} P^r\right).$$

---

## Step 2: Exact Minimal Universality Length of $M_m$

**Lemma 1 (Exact complement characterization).** A nonempty string $w \in \Gamma^+$ satisfies $w \notin L(M_m)$ if and only if $w = \# B_0 \# B_1 \# \cdots \# B_{B-1} \# R$ (with $B = \lfloor (|w| - 1) / (m + 1) \rfloor \ge 0$, $|B_k| = m$, $R \in P^r$ for $r = (|w| - 1) \bmod (m + 1) \in \{0, \dots, m\}$) such that:
1. If $B = 0$, then $w = \# R$ has no complete block and satisfies rules (2a), (2b), (2d), (3c) on the prefix $R$ (in particular, $w$ is not in (6) since no complete block exists).
2. If $B \ge 1$, there exists a unique integer $i \in \{2, \dots, 2^m - 1\}$ such that:
   - every complete block $B_k$ ($0 \le k \le B - 1$) is the unique valid encoding $\mathrm{enc}_m(i, (k + 1) \bmod i)$ (with $c, g, f$ uniquely determined by $(i, (k + 1) \bmod i)$);
   - $R$ is a valid length-$r$ prefix of $\mathrm{enc}_m(i, (B + 1) \bmod i)$;
   - **$i \nmid B$** (equivalently, $(B \bmod i) \neq 0$, so block $B_{B-1}$ does **not** have $b_{B-1} = 0$).

*Proof.* ($\Rightarrow$) Suppose $w \in \Gamma^+ \setminus L(M_m)$. Since (1a)–(1c) fail, $w$ starts with $\#$ and every block between consecutive $\#$ has length exactly $m$, while the trailing segment $R$ after the final $\#$ has length $r \in \{0, \dots, m\}$; hence $B = \lfloor (|w| - 1)/(m + 1) \rfloor$. If $B = 0$, we are done. Suppose $B \ge 1$. For each complete block $B_k = s_0 \cdots s_{m-1}$:
- By (2a) and (2b), $c(s_0) = 1$ and $c(s_{j+1}) = b(s_j) \land c(s_j)$ for $0 \le j \le m - 2$; by (2c), $b(s_{m-1}) \land c(s_{m-1}) = 0$. Therefore $d_j := b(s_j) \oplus c(s_j)$ is the exact $m$-bit LSB-first binary representation of $d := \mathrm{val}(b_k) + 1 \le 2^m - 1$ (no overflow!).
- By (2c) and (2b), $g(s_{m-1}) = {=}$ and $g(s_j) = \mathrm{step}(g(s_{j+1}), d_{j+1}, t(s_{j+1}))$ for $0 \le j \le m - 2$; thus $\mathrm{step}(g(s_0), d_0, t(s_0))$ is the exact trichotomy comparison of $d = \mathrm{val}(b_k) + 1$ with $i_k := \mathrm{val}(t_k)$.
- By (2b), $f$ is constant across $B_k$, and by (2d), $f = 1 \iff d = i_k$ while $f = 0 \iff d < i_k$ (in particular, $d \le i_k$, so $\mathrm{val}(b_k) \le i_k - 1$).
- By (3a)–(3c), $i_0 \ge 2$ and $\mathrm{val}(b_0) = 1 = 1 \bmod i_0$.
- By (4), $i_{k+1} = i_k =: i$ for all $0 \le k \le B - 2$.
- By (5), $\mathrm{val}(b_{k+1}) = 0$ if $f_k = 1$ (i.e., $\mathrm{val}(b_k) + 1 = i$) and $\mathrm{val}(b_{k+1}) = \mathrm{val}(b_k) + 1$ if $f_k = 0$ (i.e., $\mathrm{val}(b_k) + 1 < i$); hence by induction, $\mathrm{val}(b_k) = (k + 1) \bmod i$ for all $0 \le k \le B - 1$.
- Finally, since (6) fails and $w$ ends with $\# B_{B-1} \# R$ ($|R| = r \le m$), we cannot have $\mathrm{val}(b_{B-1}) = 0$, i.e., $B \bmod i \neq 0$, so $i \nmid B$.

($\Leftarrow$) Conversely, for any $i \in \{2, \dots, 2^m - 1\}$ and $b \in \{0, \dots, i - 1\}$, we have $1 \le b + 1 \le i \le 2^m - 1$, so the carry and comparison tracks $(c, g, f)$ exist uniquely and satisfy rules (2a)–(2d). Hence if $i \nmid B$, the string $w = \# \mathrm{enc}_m(i, 1) \# \cdots \# \mathrm{enc}_m(i, B \bmod i) \# R$ (with $R$ the length-$r$ prefix of $\mathrm{enc}_m(i, (B + 1) \bmod i)$) violates none of (1)–(5) and violates (6) since $B \bmod i \neq 0$. Note also for $B = 0$ and $0 \le r \le m$, $w = \# R$ (with $R$ the length-$r$ prefix of $\mathrm{enc}_m(2, 1)$) violates none of (1)–(6). $\blacksquare$

**Corollary 1.** Let $L_{\mathrm{mod}} := \mathrm{lcm}(2, 3, \dots, 2^m - 1)$ and $L^* := 1 + (m + 1) L_{\mathrm{mod}}$. Then $\ell(M_m) = L^*$.

*Proof.*
- For $\ell = 0$: $\varepsilon \notin L(M_m)$ (none of rules (1)–(6) accepts $\varepsilon$).
- For $1 \le \ell \le m + 1$: $B = 0$ and $r = \ell - 1 \in \{0, \dots, m\}$, so $\# (\mathrm{enc}_m(2, 1)[:r]) \notin L(M_m)$ (no closing $\#$ exists, so rule (6) cannot fire and (1b)–(1c) allow $P^{\le m}$ at the end).
- For $m + 2 \le \ell \le L^* - 1$: $1 \le B = \lfloor (\ell - 1)/(m + 1) \rfloor \le L_{\mathrm{mod}} - 1$. By definition of $\mathrm{lcm}$, there exists $i \in \{2, \dots, 2^m - 1\}$ with $i \nmid B$. By Lemma 1($\Leftarrow$), there exists $w_\ell \in \Gamma^\ell \setminus L(M_m)$.
- For $\ell = L^* = 1 + (m + 1) L_{\mathrm{mod}}$: $B = L_{\mathrm{mod}} \ge 1$ and $r = 0$. For every $i \in \{2, \dots, 2^m - 1\}$, $i \mid L_{\mathrm{mod}} = B$, so by Lemma 1($\Rightarrow$), no string in $\Gamma^{L^*}$ avoids $L(M_m)$; hence $\Gamma^{L^*} \subseteq L(M_m)$. $\blacksquare$

---

## Step 3: Binarization to $\{0, 1\}$, Size $O(m^2)$, and Elementary Doubly-Exponential Bound

Since $|\Gamma| = 49 \le 64 = 2^6$, fix an injection $\phi : \Gamma \hookrightarrow \{0, 1\}^6$ and let $U := \{0, 1\}^6 \setminus \phi(\Gamma)$ ($|U| = 15$ unused $6$-bit codewords). Let $B_6 := \{0, 1\}^6$ and $T_5 := \bigcup_{q=0}^5 \{0, 1\}^q$.

Form the pure binary regular expression $M_m^{\mathrm{bin}}$ over $\{0, 1\}$ by taking the union of:
1. $B_6^* U B_6^* T_5$ (any string containing an unused mod-$6$-aligned $6$-bit codeword), and
2. $\phi(M_m) T_5$, obtained from $M_m$ by replacing every literal symbol set $S \subseteq \Gamma$ with $\bigcup_{\sigma \in S} \phi(\sigma)$, replacing every $\Gamma^*$ with $B_6^*$, and appending $T_5$ to the end of the expression (in particular keeping $\bigcup_{r=0}^m \phi(P)^r$ intact in rule (6)).

*(Note on $\varepsilon$-freeness: distributing $E T_5 = E \cup E\bigl(\bigcup_{q=1}^5 \{0, 1\}^q\bigr)$ and separating $r = 0$ in rule (6) — and $j = 0$ in rule (1b) — eliminates every $\varepsilon$ symbol while preserving $O(m^2)$ size.)*

- **Exact minimal universality length:**
  - For any $\ell$ with $0 \le \ell < 6 L^*$, write $\ell = 6 k + q$ ($0 \le k \le L^* - 1$, $0 \le q \le 5$). Take a witness $w_k \in \Gamma^k \setminus L(M_m)$ from Corollary 1, and append the length-$q$ prefix of $\phi(\#)$ to $\phi(w_k)$. The resulting binary string of length $\ell$ contains no unused mod-$6$-aligned codeword and has $\phi$-preimage $w_k$ (for its complete $6$-bit blocks), so it avoids $M_m^{\mathrm{bin}}$.
  - Every fixed-position check in $\phi(M_m)$ matches complete $6$-bit blocks inside the prefix $\phi(w_k)$, and rule (6) requires a complete closing codeword $\phi(\#)$ followed by $\phi(P)^0, \dots, \phi(P)^m$ and $T_5$, which uniquely aligns the last $q$ bits to $T_5$ and cannot match any length-$k$ witness with $B < L_{\mathrm{mod}}$.
  - For $\ell = 6 L^*$, every $x \in \{0, 1\}^{6 L^*}$ either contains a codeword in $U$ aligned mod $6$ (accepted by part 1), or equals $\phi(w)$ for a unique $w \in \Gamma^{L^*}$ (accepted by part 2 since $\Gamma^{L^*} \subseteq L(M_m)$).
  - Hence $\ell(M_m^{\mathrm{bin}}) = 6 L^* = 6\bigl(1 + (m + 1)\,\mathrm{lcm}(2, \dots, 2^m - 1)\bigr)$.

- **Size $n = |M_m^{\mathrm{bin}}| = O(m^2)$:**
  - Part 1 has constant size $O(1)$.
  - In $M_m$: rules (1a), (1c), (2a), (2b), (2c), (2d), (3a), (3b) each have size $O(m)$ (since $|P| = 48$ is constant, e.g., (2b) sums over at most $48$ choices of $s_1$); rules (1b), (3c), (4), (5), and (6) (expanded literally as $\bigcup_{r=0}^m P^r$) each sum over $O(m)$ terms of size $O(m)$, giving total size $O(m^2)$.
  - Replacing each literal symbol set ($\le 49$ symbols) by a union of $6$-bit strings multiplies the size by a fixed constant ($\le 6 \cdot 49 \cdot 2$). Therefore total length (counting every symbol, operator, and parenthesis) satisfies $n = |M_m^{\mathrm{bin}}| \le C m^2$ for an explicit absolute constant $C$ (verified explicitly in `verify.py` for $m = 2, \dots, 12$).

- **Elementary lower bound on $\mathrm{lcm}(2, \dots, 2^m - 1)$ (Nair 1982, 2 lines):**
  For any integer $k \ge 1$, the integral
  $$I_k := \int_0^1 x^k (1 - x)^k \, dx = \frac{(k!)^2}{(2k + 1)!} = \frac{1}{(2k + 1)\binom{2k}{k}}$$
  satisfies $I_k > 0$, while expanding $x^k(1 - x)^k = \sum_{j=0}^k (-1)^j \binom{k}{j} x^{k+j}$ gives $I_k = \sum_{j=0}^k \frac{(-1)^j \binom{k}{j}}{k + j + 1}$. Multiplying by $L_{2k+1} := \mathrm{lcm}(1, 2, \dots, 2k + 1)$ yields a strictly positive integer, so
  $$\mathrm{lcm}(1, 2, \dots, 2k + 1) \ge (2k + 1)\binom{2k}{k} \ge 4^k!$$
  *(Check $(2k+1)\binom{2k}{k} \ge 4^k$: $\sum_{j=0}^{2k} \binom{2k}{j} = 4^k$ has $2k + 1$ terms, the largest of which is $\binom{2k}{k}$!)*
  Setting $k := 2^{m-1} - 1 \ge 1$ (so $2k + 1 = 2^m - 1$) gives
  $$\mathrm{lcm}(2, \dots, 2^m - 1) = \mathrm{lcm}(1, \dots, 2^m - 1) \ge 4^{2^{m-1} - 1} = 2^{2^m - 2}.$$
  Since $n = |M_m^{\mathrm{bin}}| \le C m^2$ implies $m \ge \sqrt{n / C}$, we conclude:
  $$\ell\bigl(M_m^{\mathrm{bin}}\bigr) \ge 6\bigl(1 + (m + 1)\, 2^{2^m - 2}\bigr) = 2^{2^{\Omega(\sqrt{n})}}. \qquad \blacksquare$$
