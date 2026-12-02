# Proof: Every Largest $2$-Generated Transformation Monoid Occurs as a Trim DFA Transition Monoid

## 1. Definitions & Exact Equivalence Claim

Let $Q = \{1, 2, \dots, n\}$ ($n \ge 1$) and let $T_n := Q^Q$ be the full transformation monoid on $Q$, acting on the right by $q \cdot m := m(q)$ (equivalently $(m_1 \circ m_2)(q) = m_1(m_2(q))$ in `arXiv:1705.07150v2` `L95, L105`). A transformation monoid $M \le T_n$ is **$2$-generated** if $M = \langle a, b \rangle$ for some $a, b \in T_n$ (allowing $a = b$ for $n=1$ or $2$ distinct generators; for $n \ge 2$, any maximal $2$-generated monoid uses $2$ distinct generators).

We consider **both** standard notions of a **trim** deterministic finite automaton $\mathcal{D} = (Q, \{0, 1\}, \cdot, q_0, F)$ with transition monoid $M = \langle \overline{0}, \overline{1} \rangle$:
1. **Paper definition (`arXiv:1705.07150v2` `L62–63`, and Davies 2019 PhD thesis `Theorem 6.3.8` *"accessible DFA"*):** $\mathcal{D}$ is trim iff all states in $Q$ are **accessible** from $q_0$, i.e., $q_0 \cdot M = \{m(q_0) : m \in M\} = Q$.
2. **Classical Hopcroft–Ullman strict definition (`L41`):** $\mathcal{D}$ is **trim** iff it is **accessible** ($q_0 \cdot M = Q$) **and co-accessible** with respect to some proper non-empty accepting set $\emptyset \neq F \subsetneq Q$ (for $n \ge 2$), i.e., for every $q \in Q$ there exists $m \in M$ with $m(q) \in F$.

We prove that for **every** $n \ge 1$, every $2$-generated monoid $M \le T_n$ maximizing $|M|$ is the transition monoid of a trim DFA under **both** notions (1) and (2).

---

## 2. Non-Trim Structural Upper Bound

### Lemma 1 (Upper Bound for Non-Trim Monoids)
Let $n \ge 2$ and let $M \le T_n$ be any transformation monoid on $Q = \{1, \dots, n\}$. If $M$ fails **either** accessibility from every $q_0 \in Q$ **or** co-accessibility for every proper non-empty subset $\emptyset \neq F \subsetneq Q$, then
$$|M| \le (n - 1)^n.$$

**Proof.**
**Case 1 ($M$ is not accessible from any $q_0 \in Q$).**
For each $i \in Q$, let $R(i) := \{m(i) : m \in M\} \subseteq Q$. By assumption, $R(i) \neq Q$, so $|R(i)| \le n - 1$ for every $i \in Q$. Because a transformation $m \in M$ is uniquely determined by the tuple $(m(1), \dots, m(n)) \in \prod_{i=1}^n R(i)$,
$$|M| \le \prod_{i=1}^n |R(i)| \le (n - 1)^n.$$

**Case 2 ($M$ fails co-accessibility for every $\emptyset \neq F \subsetneq Q$).**
Define the directed reachability graph $G_M$ on vertex set $Q$ with an arc $i \to j$ iff there exists $m \in M$ with $m(i) = j$. Because $\mathrm{id}_Q \in M$ and $M$ is closed under composition, $G_M$ is reflexive and transitive. Decompose $G_M$ into strongly connected components (SCCs), and let $S_1, \dots, S_t \subseteq Q$ be its **sink SCCs** (SCCs with no outgoing arc to any other SCC). Since $Q$ is finite and $G_M$ is transitive, $t \ge 1$, the sets $S_1, \dots, S_t$ are pairwise disjoint and non-empty, each $S_j$ satisfies $m(S_j) \subseteq S_j$ for every $m \in M$, and every $q \in Q$ has a directed path in $G_M$ to at least one sink SCC $S_j$.

- If $t = 1$ and $S_1 \subsetneq Q$, setting $F := S_1$ ($\emptyset \neq F \subsetneq Q$) makes every $q \in Q$ reach $F$ in $G_M$, contradicting the failure of co-accessibility.
- If $t = 1$ and $S_1 = Q$, $G_M$ is strongly connected on $Q$; since $n \ge 2$, setting $F := \{1\}$ ($\emptyset \neq F \subsetneq Q$) makes every $q \in Q$ reach $1 \in F$, again a contradiction.

Thus $t \ge 2$. Let $a := |S_1| \ge 1$ and $b := |S_2| \ge 1$, so $a + b \le n$. Every $m \in M$ must map $S_1$ into $S_1$, $S_2$ into $S_2$, and $Q \setminus (S_1 \cup S_2)$ into $Q$, giving
$$|M| \le a^a \, b^b \, n^{n - a - b}.$$

We show $a^a b^b n^{n - a - b} \le (n - 1)^n$ for all integers $a, b \ge 1$ with $a + b \le n$ ($n \ge 2$). Consider $\phi(x) := x \ln(x / n)$ on integers $x \in \{1, \dots, n - 1\}$. For every integer $2 \le x \le n - 2$, using Bernoulli's inequality $(1 - \frac{1}{x^2})^{x-1} \ge 1 - \frac{x-1}{x^2}$:
$$\exp\bigl(\phi(x+1) - 2\phi(x) + \phi(x-1)\bigr) = \left(1 + \frac{1}{x}\right)^{x+1}\left(1 - \frac{1}{x}\right)^{x-1} = \left(1 - \frac{1}{x^2}\right)^{x-1}\left(1 + \frac{1}{x}\right)^2$$
$$\ge \left(1 - \frac{x-1}{x^2}\right)\left(1 + \frac{2}{x} + \frac{1}{x^2}\right) = 1 + \frac{x^3 + x + 1}{x^4} > 1.$$
Thus $\phi(x+1) - \phi(x) > \phi(x) - \phi(x-1)$ strictly for $2 \le x \le n - 2$: $\phi$ is strictly convex on integers $\{1, \dots, n - 1\}$. Consequently, fixing $a + b = s$ moves $(a, b)$ strictly upward in $\phi(a) + \phi(b)$ toward the boundary $\{1, s - 1\}$, and for $(1, s)$ ($1 \le s \le n - 1$), $\phi(1) + \phi(s)$ is maximized at either $s = 1$ or $s = n - 1$. Hence the maximum of $a^a b^b n^{n - a - b}$ over the triangle $\{a, b \ge 1, \, a + b \le n\}$ occurs at $(1, 1)$ or $(1, n - 1)$:
- At $(1, n - 1)$ (and $(n - 1, 1)$): $1^1 (n - 1)^{n - 1} \le (n - 1)^n$.
- At $(1, 1)$: $n^{n - 2} \le (n - 1)^n \iff \bigl(\frac{n}{n-1}\bigr)^n \le n^2$. For $n = 2$, $2^0 = 1 = 1^2$. For $n \ge 3$, by the binomial theorem with $\binom{k}{j} k^{-j} \le \frac{1}{j!} \le 2^{-(j-1)}$ ($j \ge 2$),
  $$\left(1 + \frac{1}{n-1}\right)^{n-1} = 1 + 1 + \sum_{j=2}^{n-1} \binom{n-1}{j}(n-1)^{-j} < 2 + \sum_{j=2}^{\infty} 2^{-(j-1)} = 3,$$
  so $\bigl(\frac{n}{n-1}\bigr)^n < 3 \cdot \frac{n}{n-1} \le \frac{9}{2} < 9 \le n^2$.

Therefore $|M| \le (n - 1)^n$ in both cases. $\square$

---

## 3. Small Cases ($1 \le n \le 6$)

### Lemma 2 ($2$-Generated Monoids Exceeding $(n - 1)^n$ for $1 \le n \le 6$)
For $n = 1$, $T_1 = \{\mathrm{id}_1\}$ has size $1$ and is the transition monoid of the $1$-state accessible DFA over $\{a, b\}$ with $\overline{a} = \overline{b} = \mathrm{id}_1$. For $2 \le n \le 6$, the explicit $2$-generated Holzer–König monoids $V_2^1, V_3^1, V_4^1, V_5^1, V_6^2$ (`arXiv:1705.07150v2` `L247–273`, with $\alpha_n = (1, 2, \dots, n)$ and $\beta_2=[1,1]$, $\beta_3=[1,1,3]$, $\beta_4=[1,1,4,3]$, $\beta_5=[1,1,4,5,3]$, $\beta_6=[1,4,1,5,6,2]$) satisfy:
$$|V_2^1| = 4 > 1^2 = 1, \quad |V_3^1| = 24 > 2^3 = 8, \quad |V_4^1| = 176 > 3^4 = 81,$$
$$|V_5^1| = 2110 > 4^5 = 1024, \quad |V_6^2| = 32262 > 5^6 = 15625.$$

**Proof.** Verified directly by exhaustive BFS closure in `verify.py` Suite 1 (`< 0.5s`, also matching `arXiv:1705.07150v2` Table 1 / Holzer–König 2004). *(Moreover, since each contains the $n$-cycle $\alpha_n$, each is strongly connected on $Q$, hence trim under both conventions.)* $\square$

---

## 4. Universal Lower Bound via $U_{\ell, m}$ for All $n \ge 7$

Following `arXiv:1705.07150v2` (`L218–226`) and Holzer–König (*Theoret. Comput. Sci.* **327**(3):319–347, 2004, Definition 5 & Theorem 8), for positive integers $\ell, m$ with $\ell + m = n$, let $L := \{1, \dots, \ell\}$, $R := \{\ell + 1, \dots, n\}$, and $\alpha := (1, \dots, \ell)(\ell + 1, \dots, n) \in S_n$. The monoid $U_{\ell, m} \le T_n$ consists of all powers $\alpha^i$ ($i \ge 0$) together with all transformations $\gamma : Q \to Q$ satisfying:
1. $\gamma(L) \cap \gamma(R) \neq \emptyset$, and
2. $R \not\subseteq \gamma(Q)$ (some element of $R$ is omitted from the image of $\gamma$).

By Holzer–König (2004, Theorem 8; cited in `arXiv:1705.07150v2` `L226`), whenever $1 < \ell < m$ and $\gcd(\ell, m) = 1$, **$U_{\ell, m}$ is $2$-generated**.

For every integer $n \ge 7$, define
$$\ell := \begin{cases} \dfrac{n - 1}{2}, & n \text{ odd}, \\[6pt] \dfrac{n}{2} - 1, & n \equiv 0 \pmod 4, \\[6pt] \dfrac{n}{2} - 2, & n \equiv 2 \pmod 4, \end{cases} \qquad m := n - \ell.$$
Check the conditions:
- If $n$ is odd ($n \ge 7$): $3 \le \ell = \frac{n-1}{2} < \frac{n+1}{2} = m$, and $\gcd(\ell, \ell + 1) = 1$.
- If $n \equiv 0 \pmod 4$ ($n \ge 8$): $\ell = 2r - 1 \ge 3$ and $m = 2r + 1 > \ell$, with $\gcd(2r - 1, 2r + 1) = 1$.
- If $n \equiv 2 \pmod 4$ ($n \ge 10$): $\ell = 2r - 1 \ge 3$ ($r = \frac{n-2}{4} \ge 2$) and $m = 2r + 3 > \ell$, with $\gcd(2r - 1, 2r + 3) \mid 4$ odd, hence $\gcd(\ell, m) = 1$.

In particular, for every $n \ge 7$ we have $2 \le \ell < m$, $\gcd(\ell, m) = 1$, and $m \ge 4$; and for every $n \ge 14$ we additionally have $\ell \ge 5$ and $m \ge \frac{n+1}{2} > \frac{n}{2}$.

### Lemma 3 ($|U_{\ell, m}| > (n - 1)^n$ for All $n \ge 7$)
With $(\ell, m)$ chosen above, $|U_{\ell, m}| > (n - 1)^n$ for every $n \ge 7$.

**Proof.**
By definition, every $\gamma \in Q^Q \setminus U_{\ell, m}$ belongs to $E_1 \cup E_2$, where
$$E_1 := \{\gamma \in Q^Q : \gamma(L) \cap \gamma(R) = \emptyset\}, \qquad E_2 := \{\gamma \in Q^Q : R \subseteq \gamma(Q)\}.$$
Thus $|U_{\ell, m}| \ge n^n - |E_1| - |E_2|$, and it suffices to prove $|E_1| + |E_2| + (n - 1)^n < n^n$.

1. **Upper bound on $|E_1|$:** Partition $E_1$ according to $r := |\gamma(L)| \in \{1, \dots, \ell\}$:
   - $r = 1$: $n$ choices for the constant value $\gamma(L) = \{c\}$, and $(n - 1)^m$ choices for $\gamma|_R : R \to Q \setminus \{c\}$, giving $n(n - 1)^m$.
   - $r = 2$: $\binom{n}{2}$ choices for the $2$-element image $S = \gamma(L)$, at most $2^\ell$ choices for $\gamma|_L : L \to S$, and $(n - 2)^m$ choices for $\gamma|_R : R \to Q \setminus S$, giving at most $\binom{n}{2} 2^\ell (n - 2)^m$.
   - $r \ge 3$ (vacuous if $\ell = 2$): at most $n^\ell$ choices for $\gamma|_L$, and at most $(n - 3)^m$ choices for $\gamma|_R$, giving at most $n^\ell (n - 3)^m$.
   Hence $|E_1| \le E_{1,\mathrm{ub}}(n, \ell, m) := n(n-1)^m + \binom{n}{2} 2^\ell (n-2)^m + \mathbf{1}[\ell \ge 3] n^\ell (n - 3)^m$.

2. **Upper bound on $|E_2|$:** Since $m \ge 4$, fix a $4$-element subset $R_4 = \{r_1, r_2, r_3, r_4\} \subseteq R$. Every $\gamma \in E_2$ satisfies $R_4 \subseteq \gamma(Q)$. For any $\gamma \in Q^Q$, let $X(\gamma) := |\{j \in \{1,2,3,4\} : r_j \notin \gamma(Q)\}| \in \{0, 1, 2, 3, 4\}$. Since $\sum_{j=0}^4 (-1)^j \binom{X}{j} = \mathbf{1}[X = 0]$ holds identically for $X \in \{0, 1, 2, 3, 4\}$ (evaluating $(1-1)^X$ when $X \ge 1$ and $1$ when $X = 0$), summing over $\gamma \in Q^Q$ yields the exact count
   $$|E_2| \le |\{\gamma \in Q^Q : R_4 \subseteq \gamma(Q)\}| = \sum_{j=0}^4 (-1)^j \binom{4}{j} (n - j)^n =: E_{2,\mathrm{ub}}(n).$$

- **Cases $7 \le n \le 13$:** Direct exact integer arithmetic (`verify.py` Suite 2) verifies $E_{1,\mathrm{ub}}(n, \ell, m) + E_{2,\mathrm{ub}}(n) + (n - 1)^n < n^n$ for every $n \in \{7, 8, 9, 10, 11, 12, 13\}$.

- **Universal analytic bound for all $n \ge 14$:** Assume $n \ge 14$, so $\ell \ge 5$ and $m > n/2$. Using $1 - x \le e^{-x}$ for all $x \in \mathbb{R}$:
  - $\dfrac{(n - 1)^n}{n^n} = \left(1 - \frac{1}{n}\right)^n \le e^{-1}$.
  - In $\dfrac{E_{1,\mathrm{ub}}}{n^n}$:
    - $\dfrac{n(n - 1)^m}{n^n} < n^{1 - \ell} \le n^{-4} < \dfrac{1}{14^2} = \dfrac{1}{196}$;
    - $\dfrac{\binom{n}{2} 2^\ell (n - 2)^m}{n^n} < \dfrac{n^2}{2}\left(\dfrac{2}{n}\right)^\ell \le \dfrac{n^2}{2}\left(\dfrac{2}{n}\right)^5 = \dfrac{16}{n^3} \le \dfrac{16}{14^3}$;
    - $\dfrac{n^\ell (n - 3)^m}{n^n} = \left(1 - \dfrac{3}{n}\right)^m \le e^{-3m/n} < e^{-3/2}$.
  - In $\dfrac{E_{2,\mathrm{ub}}}{n^n} = \sum_{j=0}^4 (-1)^j \binom{4}{j} \left(1 - \frac{j}{n}\right)^n$:
    - For positive terms $j \in \{0, 2, 4\}$, $(1 - j/n)^n \le e^{-j}$.
    - For negative terms $j \in \{1, 3\}$, use $\ln(1 - x) = -\sum_{t=1}^\infty \frac{x^t}{t} \ge -x - \frac{x^2}{2(1 - x)}$ ($0 < x < 1$); with $x = j/n$ ($n \ge 14$),
      $$n \ln\left(1 - \frac{j}{n}\right) \ge -j - \frac{j^2}{2(n - j)} \implies \left(1 - \frac{j}{n}\right)^n \ge e^{-j} \exp\!\left(-\frac{j^2}{2(n - j)}\right) \ge e^{-j}\left(1 - \frac{j^2}{2(n - j)}\right).$$
      For $n \ge 14$, $1 - \frac{1^2}{2(n-1)} \ge \frac{25}{26}$ and $1 - \frac{3^2}{2(n-3)} \ge \frac{13}{22}$, whence
      $$\frac{E_{2,\mathrm{ub}}}{n^n} \le 1 - 4 \cdot \frac{25}{26} e^{-1} + 6 e^{-2} - 4 \cdot \frac{13}{22} e^{-3} + e^{-4}.$$

  Using the exact alternating Taylor bounds $S_{2K+1}(-x) \le e^{-x} \le S_{2K}(-x)$ (`verify.py` Suite 3 verifies this entirely in exact integer cross-multiplied arithmetic),
  $$\frac{E_{1,\mathrm{ub}} + E_{2,\mathrm{ub}} + (n - 1)^n}{n^n} < 0.90 < 1 \qquad \forall n \ge 14.$$

Therefore $|U_{\ell, m}| > (n - 1)^n$ for every $n \ge 7$. $\square$

---

## 5. Main Theorem

### Theorem (Affirmative Resolution of `arXiv:1705.07150` Open Problem 3)
For every integer $n \ge 1$, **every** largest $2$-generated transformation monoid $M \le T_n$ occurs as the transition monoid of a trim $2$-letter $n$-state DFA (both in the accessible sense of `arXiv:1705.07150v2` `L63` and in the classical Hopcroft–Ullman accessible-and-co-accessible sense with $\emptyset \neq F \subsetneq Q$ for $n \ge 2$). Consequently, for all $k = n \ge 1$, the worst-case state complexity of binary DFAO reversal equals the exact size of the largest $2$-generated transformation monoid on $n$ elements.

**Proof.**
For $n = 1$, $T_1 = \{\mathrm{id}_1\}$ is unique and trim. For $n \ge 2$, let $M \le T_n$ be any $2$-generated transformation monoid maximizing $|M|$. By Lemmas 2 ($2 \le n \le 6$) and 3 ($n \ge 7$), there exists a $2$-generated transformation monoid on $Q$ of size strictly greater than $(n - 1)^n$; hence $|M| > (n - 1)^n$. By the contrapositive of Lemma 1, $M$ must be both accessible from some $q_0 \in Q$ and co-accessible for some $\emptyset \neq F \subsetneq Q$, so $M$ is realized as the transition monoid of a trim binary $n$-state DFA. $\square$
