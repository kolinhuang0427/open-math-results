# An $\Omega(n \log n)$ Lower Bound for Synchronizing Decoders of Finite Maximal Binary Prefix Codes (`arXiv:2508.15655v4` Item B4)

**Primary source:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; August 2025 update to Item B4), §2 **Item B4** (lines 566–582), citing Biskup and Plandowski (2009b) ($2n - 5$ for even $n$, $2n - 7$ for odd $n$, $|\Sigma| = 2$) and Berlinkov and Szykuła (2016, Cor. 17: $O(n \log^3 n)$ upper bound).

---

## Theorem

For every integer $p \ge 2$ and every integer $m \ge 1$ with $m \equiv 1 \pmod p$, put $L := m + p - 1$ (so $L \equiv 0 \pmod p$ and $L \ge p$). There exists a finite maximal binary prefix code $X_{p, m} \subseteq \{a, b\}^+$ whose decoder $\mathcal{D}_{p, m}$ has exactly
$$n = 2^{p+1} + m - 3$$
states, is strongly connected and synchronizing, and satisfies
$$p L \;\le\; \mathrm{rt}(\mathcal{D}_{p, m}) \;\le\; p L + (p - 1)(p + 1).$$

### Corollary ($\Omega(n \log n)$ lower bound)
Choosing $m := p \cdot 2^p + 1$ for each integer $p \ge 2$ (note $m \equiv 1 \pmod p$, $n = (p + 2) 2^p - 2$) gives an explicit infinite family of binary finite maximal prefix code decoders with
$$\mathrm{rt}(\mathcal{D}_{p, m}) \;\ge\; p(p \cdot 2^p + p) \;=\; (1 - o(1))\, n \log_2 n.$$
Indeed, $p \cdot 2^p / n = \frac{p \cdot 2^p}{(p + 2) 2^p - 2} > \frac{p}{p + 2} = 1 - O(1/p)$, and $\log_2 n < \log_2\bigl((p + 2) 2^p\bigr) = p + \log_2(p + 2)$, so
$$\frac{\mathrm{rt}(\mathcal{D}_{p, m})}{n \log_2 n} \;\ge\; \frac{p}{p + 2} \cdot \frac{p}{p + \log_2(p + 2)} \;\longrightarrow\; 1 \qquad (p \to \infty).$$

*(Note: Setting $m := p \cdot 2^{2p} + 1$ gives $p = (\frac{1}{2} - o(1)) \log_2 n$ and the same $\Omega(n \log n)$ order; setting $m := p \cdot 2^p + 1$ achieves the sharper leading constant $1$ in $(1 - o(1)) n \log_2 n$. In fact, any $m = p \cdot \lceil 2^p f(p) \rceil + 1$ with $f(p) \to \infty$ slowly, e.g. $f(p) = p$, gives $p = \log_2 n - O(\log \log n)$ and $\frac{\mathrm{rt}}{n \log_2 n} = 1 - O(\frac{\log \log n}{\log n})$; with $m = p \cdot 2^p + 1$ we already get $\frac{\mathrm{rt}}{n \log_2 n} \to 1$ cleanly!)*

---

## 1. Construction of $X_{p, m}$ and $\mathcal{D}_{p, m}$

Fix integers $p \ge 2$ and $m \ge 1$ with $m \equiv 1 \pmod p$, and set $L := m + p - 1 \equiv 0 \pmod p$. Define $X_{p, m} \subseteq \{a, b\}^+$ to be the union of three sets:
1. $\{a^p\}$ (one word of length $p$),
2. $Y_p := \{w \in \{a, b\}^{p+1} : w \text{ has neither } a^p \text{ nor } b a^{p-1} \text{ as a prefix}\}$ ($2^{p+1} - 4$ words of length $p + 1$), and
3. $Z_{p, m} := \{b a^{p - 1 + j} b : 0 \le j \le m - 1\} \cup \{b a^L\}$ (one word of length $p + 1 + j$ for each $0 \le j \le m - 1$, plus $b a^L$ of length $L + 1 = p + m$).

*(Example for $p = 2, m = 3$: $n = 2^3 + 3 - 3 = 8$, $L = 4$, $Y_2 = \{aba, abb, bba, bbb\}$ excludes $\{aaa, aab, baa, bab\}$, and $Z_{2,3} = \{bab, baab, baaab, baaaa\}$ partitions the cone $ba\{a,b\}^\omega$; total $1 + 4 + 4 = 9$ codewords and $8$ proper prefixes.)*

### Lemma 1 (Prefix-free, maximal, state count, and strong connectivity)
$X_{p, m}$ is a finite maximal binary prefix code, and its decoder $\mathcal{D}_{p, m} = (Q, \{a, b\})$ has $n = 2^{p+1} + m - 3$ states and is strongly connected.

**Proof.**
The three parts cover disjoint prefix cones of $\{a, b\}^\omega$:
- $a^p$ covers the cone $a^p \{a, b\}^\omega$ (measure $2^{-p}$);
- $Z_{p, m}$ partitions the cone $b a^{p-1} \{a, b\}^\omega$ (since for every $\omega$-word $b a^{p-1} y$, either $y$ contains a $b$ at index $j \le m - 1$, matching the unique word $b a^{p-1+j} b$, or $y$ starts with $a^m$, matching $b a^{p-1+m} = b a^L$; total measure $2^{-p}$);
- $Y_p$ partitions the remaining length-$(p+1)$ cones (measure $(2^{p+1} - 4) 2^{-(p+1)} = 1 - 2^{-(p-1)}$).

Notice $a^p$ and $b a^{p-1}$ are distinct prefixes of length $p$ (since $p \ge 2$, the first letter is $a$ vs $b$). Thus no word of $X_{p, m}$ is a proper prefix of another, and every infinite word over $\{a, b\}$ has a prefix in $X_{p, m}$, so $X_{p, m}$ is a finite maximal binary prefix code.

Its proper prefixes $Q$ partition into three pairwise disjoint sets:
- $C := \{a^i : 0 \le i \le p - 1\}$ ($p$ states, including $\varepsilon = a^0$),
- $Q_{\mathrm{spine}} := \{b a^j : 0 \le j \le L - 1\}$ ($L = m + p - 1$ states, starting at $b = b a^0$; let $Q_{\mathrm{tail}} := \{b a^j : p - 1 \le j \le L - 1\}$), and
- $Q_{\mathrm{top}}' := Q \setminus (C \cup Q_{\mathrm{spine}})$, consisting of all words in $\{a, b\}^*$ that contain at least one $b$, have length $2 \le |q| \le p$, and are not of the form $b a^j$.

Counting by length: there are $2^p - 1$ words of length $\le p - 1$, $2^p - 1$ words of length $p$ (all except $a^p$), and $L - p = m - 1$ words of length $\ge p + 1$ (namely $b a^p, \dots, b a^{L-1}$). Thus
$$|Q| = (2^p - 1) + (2^p - 1) + (m - 1) = 2^{p+1} + m - 3.$$
Finally, $\mathcal{D}_{p, m}$ is strongly connected: every $q \in Q$ is reachable from $\varepsilon$ by reading $q$ itself, and every $q \in Q$ can reach $\varepsilon$ by appending $a^{p + 1 - |q|}$ (if $q \in Q_{\mathrm{top}}'$, or $a^{p - i}$ if $q = a^i \in C$) or $a^{L - j}$ (if $q = b a^j \in Q_{\mathrm{spine}}$). $\square$

---

## 2. Exact Transition Table and Synchronization (Upper Bound)

Direct check from the definition of $X_{p, m}$ gives the complete transition table of $\mathcal{D}_{p, m}$:
- **Action of $a$:**
  - $a^i \cdot a = a^{i+1}$ for $0 \le i \le p - 2$, and $a^{p-1} \cdot a = \varepsilon$ (since $a^p \in X_{p, m}$).
  - $b a^j \cdot a = b a^{j+1}$ for $0 \le j \le L - 2$, and $b a^{L-1} \cdot a = \varepsilon$ (since $b a^L \in X_{p, m}$).
  - For $q \in Q_{\mathrm{top}}'$: $q \cdot a = qa \in Q_{\mathrm{top}}'$ if $|q| \le p - 1$, and $q \cdot a = \varepsilon$ if $|q| = p$ (since $qa \in Y_p$).
- **Action of $b$:**
  - $a^0 \cdot b = \varepsilon \cdot b = b \in Q_{\mathrm{spine}}$; and for $1 \le i \le p - 1$, $a^i \cdot b = a^i b \in Q_{\mathrm{top}}'$ (length $i + 1 \le p$, starts with $a$ and contains $b$).
  - For $b a^j \in Q_{\mathrm{spine}}$: if $0 \le j \le p - 2$, then $b a^j \cdot b = b a^j b \in Q_{\mathrm{top}}'$ (length $j + 2 \le p$, contains two $b$'s); if $p - 1 \le j \le L - 1$ (i.e. $q \in Q_{\mathrm{tail}}$), then $b a^j \cdot b = \varepsilon$ (since $b a^j b \in Z_{p, m}$).
  - For $q \in Q_{\mathrm{top}}'$: $q \cdot b = qb \in Q_{\mathrm{top}}'$ if $|q| \le p - 1$, and $q \cdot b = \varepsilon$ if $|q| = p$ (since $qb \in Y_p$).

### Proposition 1 (Upper Bound and Synchronization)
The word $W := a^L (b a^{p-1} b a^L)^{p-1}$ resets $Q$ to $\{\varepsilon\}$, so $\mathcal{D}_{p, m}$ is synchronizing and
$$\mathrm{rt}(\mathcal{D}_{p, m}) \;\le\; L + (p - 1)(L + p + 1) \;=\; p L + (p - 1)(p + 1).$$

**Proof.**
First, every state $q \in Q$ satisfies $q \cdot a^L \in C$:
- $C$ is closed under $a$;
- for $b a^j \in Q_{\mathrm{spine}}$ ($0 \le j \le L - 1$), $a^{L - j}$ sends $b a^j \mapsto \varepsilon \in C$, and the remaining $j \ge 0$ letters $a$ stay in $C$;
- for $q \in Q_{\mathrm{top}}'$ ($2 \le |q| \le p$), $a^{p + 1 - |q|}$ sends $q \mapsto \varepsilon \in C$, and since $p + 1 - |q| \le p - 1 < L$, the remaining letters $a$ stay in $C$.

Next, let $v := b a^{p-1} b a^L$ (length $L + p + 1$). Using $L \equiv 0 \pmod p$, we compute $a^j \cdot v$ for every $j \in \{0, 1, \dots, p - 1\}$:
- $j = 0$: $\varepsilon \xrightarrow{b} b \xrightarrow{a^{p-1}} b a^{p-1} \xrightarrow{b} \varepsilon \xrightarrow{a^L} \varepsilon = a^0$ (since $b a^{p-1} b \in Z_{p, m}$).
- $j = 1$: $a \xrightarrow{b} ab \xrightarrow{a^{p-1}} \varepsilon \xrightarrow{b} b \xrightarrow{a^L} \varepsilon = a^0$ (since $|ab| = 2$, so $a^{p-1}$ sends $ab \mapsto \varepsilon$, and $b a^L \in Z_{p, m}$).
- $2 \le j \le p - 1$: $a^j \xrightarrow{b} a^j b$ (length $j + 1 \le p$). Applying $a^{p-1}$ first takes $p - j$ steps to reach $\varepsilon$ (since $a^j b a^{p-j} \in Y_p$ has length $p + 1$, and $1 \le p - j \le p - 2 < p - 1$), then takes the remaining $(p - 1) - (p - j) = j - 1 \in [1, p - 2]$ steps along $C$ to reach $a^{j-1}$. Next $b$ sends $a^{j-1} \mapsto a^{j-1} b \in Q_{\mathrm{top}}'$ (length $j \le p - 1$). Finally, $a^L$ takes $p + 1 - j \le p - 1 < L$ steps to reach $\varepsilon$, then $L - (p + 1 - j) = (L - p) + (j - 1) \equiv j - 1 \pmod p$ steps along $C$ to reach $a^{j-1}$!

Thus $v$ maps $a^0 \mapsto a^0$, $a^1 \mapsto a^0$, and $a^j \mapsto a^{j-1}$ for $2 \le j \le p - 1$. By induction, $C \cdot v^t = \{a^0, \dots, a^{p - 1 - t}\}$ for $0 \le t \le p - 1$, so $Q \cdot a^L v^{p-1} = C \cdot v^{p-1} = \{a^0\} = \{\varepsilon\}$. $\square$

---

## 3. Proof of the Lower Bound $\mathrm{rt}(\mathcal{D}_{p, m}) \ge p L$

Define the residue map $\tau : Q \to \mathbb{Z}_p$ by
$$\tau(a^i) := i \bmod p \;\;(a^i \in C), \qquad \tau(b a^j) := j \bmod p \;\;(b a^j \in Q_{\mathrm{spine}}), \qquad \tau(q) := (|q| - 1) \bmod p \;\;(q \in Q_{\mathrm{top}}').$$
*(Notice that on $b a^j$ with $0 \le j \le p - 1$, $|b a^j| - 1 = j$ agrees with the second formula.)*

From the transition table in §2 and $L \equiv 0 \pmod p$, we immediately read off:
- **(R1)** For **every** $q \in Q$, $\tau(q \cdot a) \equiv \tau(q) + 1 \pmod p$; moreover, $q \cdot a \in Q_{\mathrm{spine}} \iff q = b a^j$ with $0 \le j \le L - 2$.
- **(R2)** For $b$:
  - If $q = a^i \in C$: $q \cdot b = a^i b$ has $\tau(q \cdot b) = \tau(q)$, with $a^0 b = b \in Q_{\mathrm{spine}}$ and $a^i b \in Q_{\mathrm{top}}'$ for $1 \le i \le p - 1$.
  - If $q \in Q_{\mathrm{top}}' \cup \{b a^j : 0 \le j \le p - 2\}$: $q \cdot b \notin Q_{\mathrm{spine}}$ (it is $qb \in Q_{\mathrm{top}}'$ if $|q| \le p - 1$, or $\varepsilon \in C$ if $|q| = p$), and $\tau(q \cdot b) \equiv \tau(q) + 1 \pmod p$.
  - If $q \in Q_{\mathrm{tail}} = \{b a^j : p - 1 \le j \le L - 1\}$: $q \cdot b = \varepsilon \in C$, with $\tau(q \cdot b) = 0$.

For every non-empty subset $S \subseteq Q$, define
$$\alpha(S) := \max\bigl(1,\, \bigl|\tau(S \setminus Q_{\mathrm{spine}})\bigr|\bigr), \qquad \beta(S) := \max\bigl(\{0\} \cup \{L - j : b a^j \in S \cap Q_{\mathrm{spine}}\}\bigr),$$
and the potential
$$F(S) := \bigl(\alpha(S) - 1\bigr) L + \beta(S).$$

Clearly:
- $F(Q) = (p - 1) L + L = p L$ (since $C \subseteq Q \setminus Q_{\mathrm{spine}}$ gives $\alpha(Q) = p$, and $b = b a^0 \in Q \cap Q_{\mathrm{spine}}$ gives $\beta(Q) = L$).
- $F(\{s\}) \ge 0$ for every singleton $\{s\} \subseteq Q$ (since $\alpha(\{s\}) = 1$ and $\beta(\{s\}) \ge 0$).

### Lemma 2 ($1$-Lipschitzness of $F$ on all reachable subsets)
Let $w \in \{a, b\}^*$ be any word such that $S := Q \cdot w$ satisfies $|S| \ge 2$. Then:
$$F(S \cdot a) \;\ge\; F(S) - 1 \qquad\text{and}\qquad F(S \cdot b) \;\ge\; F(S).$$

**Proof.**
**(a) Reading $a$:** By (R1), $a$ maps $S \setminus Q_{\mathrm{spine}}$ into $(S \cdot a) \setminus Q_{\mathrm{spine}}$ and shifts $\tau$ bijectively by $+1 \pmod p$, so $|\tau((S \cdot a) \setminus Q_{\mathrm{spine}})| \ge |\tau(S \setminus Q_{\mathrm{spine}})|$, hence $\alpha(S \cdot a) \ge \alpha(S)$. For $\beta$:
- If $\beta(S) = 0$, then $\beta(S \cdot a) = 0 = \beta(S)$.
- If $\beta(S) = L - j \ge 2$ (so $b a^j \in S$ with $0 \le j \le L - 2$), then $b a^{j+1} \in (S \cdot a) \cap Q_{\mathrm{spine}}$, giving $\beta(S \cdot a) \ge L - (j + 1) = \beta(S) - 1$.
- If $\beta(S) = 1$, then $\beta(S \cdot a) \ge 0 = \beta(S) - 1$.

In all three cases, $F(S \cdot a) \ge F(S) - 1$.

**(b) Reading $b$:** Write $w = u a^r$ uniquely with $r \ge 0$ and either $u = \varepsilon$ or $u$ ending in $b$. Note that since $|S| \ge 2$, we always have $\alpha(S \cdot b) \ge 1$. We analyze four exhaustive cases:

- **Case 1: $u = \varepsilon$ ($w = a^r$).**
  Since $C \subseteq Q$ is $a$-invariant, $C \subseteq S$, so $\alpha(S) = p$ and $F(S) = (p - 1) L + \beta(S)$. Moreover, by (R2), $S \cdot b \supseteq C \cdot b = \{b, a b, \dots, a^{p-1} b\}$, so $b \in S \cdot b$ gives $\beta(S \cdot b) = L$ and $\{a b, \dots, a^{p-1} b\} \subseteq (S \cdot b) \setminus Q_{\mathrm{spine}}$ gives $\alpha(S \cdot b) \ge p - 1$.
  - If $r \ge L$: $S = C$, so $\beta(S) = 0$, and $F(S \cdot b) \ge (p - 2) L + L = (p - 1) L = F(S)$.
  - If $0 \le r \le L - 1$: since $b a^{L - 1 - r} \in Q$, we have $b a^{L-1} = (b a^{L - 1 - r}) \cdot a^r \in S$. Because $L \ge p$, we have $L - 1 \ge p - 1$, so $b a^{L-1} \in Q_{\mathrm{tail}}$ and hence $\varepsilon = b a^{L-1} \cdot b \in (S \cdot b) \setminus Q_{\mathrm{spine}}$ ($\tau(\varepsilon) = 0$). Together with $\{a b, \dots, a^{p-1} b\}$ (residues $1, \dots, p - 1$), this gives $\alpha(S \cdot b) = p$, so $F(S \cdot b) = (p - 1) L + L \ge (p - 1) L + \beta(S) = F(S)$.

- **Case 2: $u$ ends in $b$, and $r = 0$ ($S = Q \cdot u$).**
  For every $q \in Q$, $q \cdot b$ is either $\varepsilon$ or a word ending in $b$. Thus $S \cap C \subseteq \{\varepsilon\}$, $S \cap Q_{\mathrm{spine}} \subseteq \{b\}$, and every $q \in S \cap Q_{\mathrm{top}}'$ has $2 \le |q| \le p$, so $A := \tau(S \cap Q_{\mathrm{top}}') \subseteq \{1, 2, \dots, p - 1\}$ and $\tau(S \setminus Q_{\mathrm{spine}}) = (\{\varepsilon\} \cap S)\text{-term} \cup A$, where $0 \notin A$. Under $b$, (R2) maps $S \cap Q_{\mathrm{top}}'$ onto residues $A + 1 := \{(t + 1) \bmod p : t \in A\} \subseteq \{2, \dots, p - 1, 0\}$ inside $(S \cdot b) \setminus Q_{\mathrm{spine}}$ (note $1 \notin A + 1$ since $0 \notin A$!).
  - **Subcase 2a: $b \notin S$.** Then $\beta(S) = 0$.
    - If $\varepsilon \in S$: $b = \varepsilon \cdot b \in S \cdot b$ gives $\beta(S \cdot b) = L$, while $|\tau((S \cdot b) \setminus Q_{\mathrm{spine}})| \ge |A + 1| = |A| = \alpha(S) - 1$ (note $|S| \ge 2$ and $b \notin S$ force $A \ne \emptyset$, so $\alpha(S) = |A| + 1 \ge 2$). Thus $F(S \cdot b) \ge (\alpha(S) - 2) L + L = (\alpha(S) - 1) L = F(S)$.
    - If $\varepsilon \notin S$: $\alpha(S \cdot b) = \max(1, |A + 1|) = \max(1, |A|) = \alpha(S)$ and $\beta(S \cdot b) = 0$, so $F(S \cdot b) = F(S)$.
  - **Subcase 2b: $b \in S$.** Then $\beta(S) = L$, and $b \cdot b = bb \in (S \cdot b) \cap Q_{\mathrm{top}}'$ supplies residue $1 \notin A + 1$ inside $(S \cdot b) \setminus Q_{\mathrm{spine}}$! Hence $\tau((S \cdot b) \setminus Q_{\mathrm{spine}}) = \{1\} \cup (A + 1)$, which has cardinality $|A| + 1$ (since $1 \notin A + 1$).
    - If $\varepsilon \in S$: $\beta(S \cdot b) = L$, and $\tau(S \setminus Q_{\mathrm{spine}}) = \{0\} \cup A$ also has cardinality $|A| + 1$, so $\alpha(S \cdot b) = \alpha(S)$ and $F(S \cdot b) = F(S)$.
    - If $\varepsilon \notin S$: since $|S| \ge 2$ and $b \in S, \varepsilon \notin S$, we have $S \cap Q_{\mathrm{top}}' \ne \emptyset$, so $|A| \ge 1$. Thus $\alpha(S) = |A|$, $\alpha(S \cdot b) = |A| + 1$, $\beta(S \cdot b) = 0$, and $F(S \cdot b) = |A| L = (|A| - 1) L + L = F(S)$.

- **Case 3: $u$ ends in $b$, and $1 \le r \le L - 1$ ($S = T \cdot a^r$, where $T := Q \cdot u$).**
  As in Case 2, every $x \in T$ is either $\varepsilon$ or ends in $b$; in particular $T \cap C \subseteq \{\varepsilon\}$ and $T \cap Q_{\mathrm{spine}} \subseteq \{b\}$. By (R1), applying $a^r$ yields:
  1. $S \cap Q_{\mathrm{spine}} \subseteq \{b a^r\}$ (with $b a^r \in S \iff b \in T$, so $\beta(S) = L - r$ if $b \in T$ and $\beta(S) = 0$ if $b \notin T$).
  2. Set $r' := \min(r, p - 1)$. Then $A_0 := \tau(S \cap C) \subseteq \{0, 1, \dots, r'\}$ (indeed, if $1 \le r \le p - 1$, then $x = \varepsilon$ moves to $a^r$, and any $x \in T \cap Q_{\mathrm{top}}'$ wrapping to $\varepsilon$ at some step $t \in \{1, \dots, r\}$ moves to $a^{r - t}$ with $0 \le r - t \le r - 1$).
  3. Any $q \in S \cap Q_{\mathrm{top}}'$ equals $x a^r$ for some $x \in T \cap Q_{\mathrm{top}}'$ with $|x| + r \le p$. Since $|x| \ge 2$, this is impossible when $r \ge p - 1$ (so $A_1 := \tau(S \cap Q_{\mathrm{top}}') = \emptyset$ for $r \ge p - 1$!), and when $1 \le r \le p - 2$ it forces $r + 2 \le |q| \le p$, hence $A_1 \subseteq \{r + 1, \dots, p - 1\}$.

  In all subcases $A_0$ and $A_1$ are disjoint, so $\tau(S \setminus Q_{\mathrm{spine}}) = A_0 \sqcup A_1$. Note that since $|S| \ge 2$ and $|S \cap Q_{\mathrm{spine}}| \le 1$, we always have $A_0 \sqcup A_1 \ne \emptyset$, so $\alpha(S) = |A_0| + |A_1| \ge 1$.

  Now apply $b$ and examine the residues in $(S \cdot b) \setminus Q_{\mathrm{spine}}$ using (R2):
  - $S \cap C$ contributes $A_0 \setminus \{0\} \subseteq \{1, \dots, r'\}$ (and $\varepsilon \in S$, i.e. $0 \in A_0$, maps to $b \in S \cdot b$, setting $\beta(S \cdot b) = L$).
  - $S \cap Q_{\mathrm{top}}'$ contributes $A_1 + 1 := \{(t + 1) \bmod p : t \in A_1\} \subseteq \{r + 2, \dots, p - 1, 0\}$ (empty if $r \ge p - 1$).
  - If $b \in T$, then $b a^r \in S$ contributes the singleton residue $\{\rho\}$, where $\rho := r + 1$ if $1 \le r \le p - 2$ (since $b a^r \cdot b = b a^r b \in Q_{\mathrm{top}}'$ has $\tau = r + 1$), and $\rho := 0$ if $p - 1 \le r \le L - 1$ (since $b a^r \in Q_{\mathrm{tail}}$ gives $b a^r \cdot b = \varepsilon \in C$ with $\tau = 0$).

  Crucially, the three sets $\{1, \dots, r'\}$, $\{\rho\}$, and $\{r + 2, \dots, p - 1, 0\}$ (empty when $r \ge p - 1$) are **pairwise disjoint** in $\mathbb{Z}_p$! Therefore:
  - **If $b \notin T$:** $\beta(S) = 0$.
    - If $0 \in A_0$: $\beta(S \cdot b) = L$ and $|\tau((S \cdot b) \setminus Q_{\mathrm{spine}})| = (|A_0| - 1) + |A_1| = \alpha(S) - 1$, so $\alpha(S \cdot b) \ge \alpha(S) - 1$ and $F(S \cdot b) \ge (\alpha(S) - 2) L + L = (\alpha(S) - 1) L = F(S)$.
    - If $0 \notin A_0$: $\alpha(S \cdot b) = |A_0| + |A_1| = \alpha(S)$ and $\beta(S \cdot b) = 0$, so $F(S \cdot b) = F(S)$.
  - **If $b \in T$:** $\beta(S) = L - r$ (so $F(S) = (\alpha(S) - 1) L + (L - r) < \alpha(S) L$).
    - If $0 \in A_0$: $\beta(S \cdot b) = L$ and $|\tau((S \cdot b) \setminus Q_{\mathrm{spine}})| = (|A_0| - 1) + |A_1| + 1 = \alpha(S)$, so $F(S \cdot b) = (\alpha(S) - 1) L + L > F(S)$.
    - If $0 \notin A_0$: $\beta(S \cdot b) = 0$ and $|\tau((S \cdot b) \setminus Q_{\mathrm{spine}})| = |A_0| + |A_1| + 1 = \alpha(S) + 1$, so $F(S \cdot b) = \alpha(S) L > F(S)$.

- **Case 4: $u$ ends in $b$, and $r \ge L$ ($S = T \cdot a^r$).**
  As in Proposition 1, $S \subseteq C$, so $S \cap Q_{\mathrm{spine}} = S \cap Q_{\mathrm{top}}' = \emptyset$, $\beta(S) = 0$, and $\alpha(S) = |S| \ge 2$.
  - If $\varepsilon \in S$: $b \in S \cdot b$ gives $\beta(S \cdot b) = L$, and $\{a^i b : a^i \in S \setminus \{\varepsilon\}\} \subseteq (S \cdot b) \setminus Q_{\mathrm{spine}}$ gives $\alpha(S \cdot b) = |S| - 1$, so $F(S \cdot b) = (|S| - 2) L + L = (|S| - 1) L = F(S)$.
  - If $\varepsilon \notin S$: $S \cdot b = \{a^i b : a^i \in S\} \subseteq Q_{\mathrm{top}}'$ gives $\alpha(S \cdot b) = |S| = \alpha(S)$ and $\beta(S \cdot b) = 0$, so $F(S \cdot b) = F(S)$.

In all four cases $F(S \cdot b) \ge F(S)$. $\square$

### Completing the Proof of the Theorem
Let $w = c_1 c_2 \cdots c_T$ be any shortest reset word of $\mathcal{D}_{p, m}$, and write $S_t := Q \cdot c_1 \cdots c_t$. Then $|S_t| \ge 2$ for all $0 \le t \le T - 1$ and $|S_T| = 1$. By Lemma 2, $F(S_{t+1}) \ge F(S_t) - 1$ for every $0 \le t \le T - 1$, so
$$0 \;\le\; F(S_T) \;\ge\; F(S_0) - T \;=\; F(Q) - T \;=\; p L - T,$$
whence $T \ge p L$. Combined with Proposition 1, this completes the proof. $\square$

---

## 4. Verification

Run `.venv/bin/python -B -W error -u targets/volkov-2508.15655-b4-prefix-code/verify.py` (pure Python stdlib, exact integer/rational arithmetic, zero floats). It checks:
1. Exact Kraft sum $= 1$, disjoint prefix-freeness, exact state count $n = 2^{p+1} + m - 3$, strong connectivity, and exact transition table for all $(p, m)$ tested.
2. Proposition 1: explicit reset word $W = a^L (b a^{p-1} b a^L)^{p-1}$ resets $Q$ to $\{\varepsilon\}$ and has length $p L + (p - 1)(p + 1)$ for $p = 2 \dots 8$ (with $m = p \cdot 2^p + 1$, up to $n = 2{,}558$ states).
3. Lemma 2: exact verification of (R1)–(R2), $F(Q) = p L$, $F(\{s\}) \ge 0$, $F(S \cdot a) \ge F(S) - 1$, and $F(S \cdot b) \ge F(S)$ across **all** reachable non-singleton subsets $S = Q \cdot w$ for $(p, m) \in \{(2,3),(2,5),(2,7),(3,4),(3,7),(3,10),(3,13),(4,5),(4,9),(4,13),(5,6),(5,11),(5,16)\}$.
4. Exact full-$Q$ BFS confirming $p L \le \mathrm{rt}(\mathcal{D}_{p, m}) \le p L + (p - 1)(p + 1)$ and strictly beating $2n - 5$ at $(p,m) = (3,10),(3,13),(3,16),(4,17),(4,21),(4,25),(5,26)$ (e.g. $p=4, m=25$: $n=54$, $\mathrm{rt}=126 > 103$; $p=5, m=26$: $n=87$, $\mathrm{rt}=170 > 169$).
5. Exact rational check of the asymptotic bound $\mathrm{rt}/(n \log_2 n) \to 1$ for $m = p \cdot 2^p + 1$, $p = 2 \dots 40$.
