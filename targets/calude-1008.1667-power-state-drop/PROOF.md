# Disproof of Conjecture 6.1 (*IJFCS* 2012 Conjecture 11)

## Result

We **disprove** **Conjecture 6.1** (Section 6, p. 46 of Calude, Salomaa, and Roblot, *"Finite-State Complexity and the Size of Transducers"*, `arXiv:1008.1667v1`, *DCFS 2010*, *EPTCS* 31, pp. 38–47; restated verbatim as **Conjecture 11**, p. 49 of *"State-Size Hierarchy for Finite-State Complexity"*, *IJFCS* 23(1):37–50, 2012):

> If $w \in L_{=m}$ ($m \ge 1$), then for any $k \ge 1$, $w^k \notin L_{\le m-1}$.

**Theorem.**
1. *(Universal collapse of powers to $1$ state.)* For **every** nonempty string $w \in \{0,1\}^+$ and $k = 2|w|$, every minimal description of $w^k$ under the standard encoding $S_0$ has state size $1$; hence $w^{2|w|} \in L_{=1} = L_{\le 1}$.
2. *(Refutation of Conjecture 6.1 / Conjecture 11.)* For **every** $m \ge 2$ with $L_{=m} \neq \emptyset$ (in particular, infinitely many $m \ge 2$ by Theorem 4.1 of `arXiv:1008.1667v1` / Theorem 5 of *IJFCS* 2012), any $w \in L_{=m}$ satisfies $w^{2|w|} \in L_{=1} \subseteq L_{\le m-1}$, refuting Conjecture 6.1 (Conjecture 11).
3. *(Explicit $m = 2$ counterexample.)* Setting $w = 0^6 1^6 (01)^{12} \in \{0,1\}^{36}$, we prove $w \notin L_{\le 1}$ (so $w \in L_{=m}$ for some $m \ge 2$; indeed $m = 2$ with $C(w) = 41$, checked in `verify.py`) and $w^{72} \in L_{=1} \subseteq L_{\le m-1}$.

---

## 1. Proof of Part 1: $w^{2|w|} \in L_{=1}$ for Every $w \in \{0,1\}^+$

Fix any $w \in \{0,1\}^+$ and let $\ell := |w| \ge 1$ and $k := 2\ell$.

### Upper bound (1-state transducer)

Define the $1$-state transducer $T_1 = (\{1\}, 1, \Delta_1)$ by
$$\Delta_1(1, 0) = (1, w), \qquad \Delta_1(1, 1) = (1, \varepsilon).$$
Both transitions are self-loops ($\mathrm{bin}(1)^\ddagger = \varepsilon$), so the standard encoding $\sigma_1 = w^\diamond \cdot \varepsilon^\diamond \in D_{S_0}$ has length
$$|\sigma_1| = (2\ell + 2) + 2 = 2\ell + 4.$$
Taking $p_1 = 0^{2\ell}$, we have $T_1(p_1) = w^{2\ell}$ and
$$C(w^{2\ell}) \le ||\,(T_1, p_1)\,|| = (2\ell + 4) + 2\ell = 4\ell + 4.$$

### Lower bound (every transducer with $\ge 2$ states)

Let $(T_\sigma, p)$ be any description of $w^{2\ell}$ with $\sigma \in D_{S_0}$, $T_\sigma = (\{1, \dots, n\}, 1, \Delta)$, $n \ge 2$, and $T_\sigma(p) = w^{2\ell}$. We show $(T_\sigma, p)$ is **not** minimal.

Let $r$ be the number of distinct states visited during the computation of $T_\sigma$ on $p$ (including the start state $1$).

- **Case $r = 1$:** Only state $1$ is visited during $T_\sigma(p)$. Define a $1$-state transducer $T' = (\{1\}, 1, \Delta')$ by setting, for each $b \in \{0, 1\}$, $\Delta'(1, b) = (1, v_{b+1})$ if the transition $(1, b)$ is executed in $T_\sigma(p)$ (in which case $\pi_1(\Delta(1, b)) = 1$ already), and $\Delta'(1, b) = (1, \varepsilon)$ otherwise. Then $T'(p) = T_\sigma(p) = w^{2\ell}$, while its standard encoding $\sigma'$ satisfies
  $$|\sigma'| = |v_1'^\diamond| + |v_2'^\diamond| \le |v_1^\diamond| + |v_2^\diamond| < \sum_{t=1}^{2n} |v_t^\diamond| \le |\sigma|$$
  (strict inequality holds because $n \ge 2$ implies there are at least $2$ additional output blocks $v_3^\diamond, v_4^\diamond$, each of length $2|v_t| + 2 \ge 2$). Thus $||(T', p)|| < ||(T_\sigma, p)||$, so $(T_\sigma, p)$ is not minimal.

- **Case $r \ge 2$:** Dropping all $\varepsilon$-outputs along the computation of $T_\sigma(p) = w^{2\ell}$ yields a factorization
  $$w^{2\ell} = y_1 y_2 \cdots y_M$$
  into $M \ge 1$ nonempty strings $y_j \in \{0,1\}^+$ (nonempty because $|w^{2\ell}| = 2\ell^2 \ge 2$). Let $S = \{y_1, \dots, y_M\}$ be the set of distinct pieces, and for each $u \in S$ let $c_u = |\{j \in \{1, \dots, M\} : y_j = u\}| \ge 1$. Then:
  $$\sum_{u \in S} c_u = M \le |p| \qquad \text{and} \qquad \sum_{u \in S} c_u |u| = |w^{2\ell}| = k\ell = 2\ell^2.$$
  For $|\sigma|$:
  - Every $u \in S$ appears as $v_t$ for at least one $t \in \{1, \dots, 2n\}$, so $\sum_{t=1}^{2n} |v_t| \ge \sum_{u \in S} |u|$. Since $n \ge 2$, the $2n \ge 4$ output blocks contribute
    $$\sum_{t=1}^{2n} |v_t^\diamond| = \sum_{t=1}^{2n} (2|v_t| + 2) \ge 4n + 2 \sum_{u \in S} |u| \ge 8 + 2 \sum_{u \in S} |u|.$$
  - Since $r \ge 2$, some state $j \in \{2, \dots, n\}$ is visited during $T_\sigma(p)$. The first transition entering $j$ starts at a state $q \neq j$ and targets $j \ge 2$, so $i_t = j \neq \lceil t/2 \rceil$ and $|\mathrm{bin}(j)| \ge 2$; hence this transition contributes $|\mathrm{bin}(j)^\dagger| = 2|\mathrm{bin}(j)| \ge 4$ to $|\sigma|$.

  Adding these contributions gives
  $$|\sigma| + |p| \ge 12 + \sum_{u \in S} (2|u| + c_u).$$
  For every $u \in S$, we have $(2|u| + c_u)^2 - 8 c_u |u| = (2|u| - c_u)^2 \ge 0$, so $(2|u| + c_u)^2 \ge 8 c_u |u|$. Since every term $2|u| + c_u$ is positive,
  $$\left(\sum_{u \in S} (2|u| + c_u)\right)^2 \ge \sum_{u \in S} (2|u| + c_u)^2 \ge \sum_{u \in S} 8 c_u |u| = 8 \cdot 2\ell^2 = 16\ell^2 = (4\ell)^2.$$
  Taking nonnegative square roots yields $\sum_{u \in S} (2|u| + c_u) \ge 4\ell$, and therefore
  $$|\sigma| + |p| \ge 12 + 4\ell > 4\ell + 4 \ge C(w^{2\ell}).$$
  Thus $(T_\sigma, p)$ is not minimal.

*(Remark on the CDMTCS-374 / *TCS* 2011 `i_t mod n` variant of $S_0$: the same argument holds verbatim, since any $i_t \ge 1$ with $i_t \equiv j \pmod n$ and $2 \le j \le n$ satisfies $i_t \ge j \ge 2$ and hence $|\mathrm{bin}(i_t)^\dagger| \ge 4$, and in Case $r = 1$ setting $i_1 = i_2 = 1$ gives $\mathrm{bin}(1)^\ddagger = \varepsilon$.)*

### Conclusion of Part 1

Because $C(w^{2\ell})$ is the infimum of a nonempty set of nonnegative integers (as noted in the paragraph preceding Proposition 3.1 of `arXiv:1008.1667v1`, p. 41 / `sh.tex` L521–530, and preceding Proposition 3 of *IJFCS* 2012, p. 42, "$\inf$" can be replaced by "$\min$"), $C(w^{2\ell})$ is attained by some description $(T_\sigma, p)$. By the lower bound above, no description with $\mathrm{size}(T_\sigma) \ge 2$ can be minimal, so $\mathrm{size}(T_\sigma) = 1$. Therefore $w^{2\ell} \in L_{\le 1} = L_{=1}$. $\square$

---

## 2. Proof of Part 2: Refutation of Conjecture 6.1 / Conjecture 11

By Theorem 4.1 of `arXiv:1008.1667v1` (p. 42; proof pp. 42–44; Theorem 5, p. 44 of *IJFCS* 2012), for every $n \ge 1$ there exists a string $x_n \notin L_{\le n}$. Since $C(x_n)$ is attained by some finite transducer (paragraph preceding Proposition 3.1, p. 41 / *IJFCS* 2012 p. 42), $x_n \in L_{=m}$ for some $m \ge n + 1 \ge 2$. (In fact, $L_{=m} \neq \emptyset$ for infinitely many $m \ge 2$, and for **every** such $m$ and every $w \in L_{=m}$, note $w \neq \varepsilon$ because $\varepsilon$ has a minimal $1$-state description: $\Delta(1,0) = \Delta(1,1) = (1, \varepsilon)$, $\sigma = 0000$, $p = \varepsilon$, cost $4$.)

For any such $w \in L_{=m}$ ($m \ge 2$), take $k = 2|w| \ge 2$. By Part 1, $w^k \in L_{=1} = L_{\le 1} \subseteq L_{\le m-1}$, directly contradicting Conjecture 6.1 (*IJFCS* 2012 Conjecture 11). $\square$

---

## 3. Explicit Concrete Counterexample ($m = 2$, $w = 0^6 1^6 (01)^{12}$, $k = 72$)

To make the refutation completely self-contained without invoking Theorem 4.1, let
$$w = 0^6 1^6 (01)^{12} \in \{0,1\}^{36},$$
indexed by $0, 1, \dots, 35$ ($w[0\dots 5] = 0^6$, $w[6\dots 11] = 1^6$, $w[12\dots 35] = (01)^{12}$).

### Upper bound on $C(w)$

Define the $2$-state transducer $T_2 = (\{1, 2\}, 1, \Delta_2)$ by
$$\Delta_2(1, 0) = (1, 00), \quad \Delta_2(1, 1) = (2, \varepsilon), \quad \Delta_2(2, 0) = (2, 11), \quad \Delta_2(2, 1) = (2, 0101).$$
Its standard encoding is $\sigma_2 = 011110\,1001\,00\,010100\,0111011100$ of length $6 + 4 + 2 + 6 + 10 = 28$. On input $p_2 = 000\,1\,000\,111111$ ($|p_2| = 13$), $T_2(p_2) = (00)^3 (11)^3 (0101)^6 = w$, so
$$C(w) \le ||\,(T_2, p_2)\,|| = 28 + 13 = 41.$$

### Proof that $w \notin L_{\le 1}$

Suppose for contradiction that $(T_\sigma, p)$ is a $1$-state description of $w$ with $|\sigma| + |p| \le 41$. Dropping $\varepsilon$-outputs yields a factorization $w = y_1 \cdots y_M$ into nonempty pieces with distinct-piece set $S$, multiplicities $c_u \ge 1$, $d := |S| \le 2$ (a $1$-state transducer has only $2$ transitions), $|\sigma| \ge 4 + 2\sum_{u \in S} |u|$, and $|p| \ge M = \sum_{u \in S} c_u$. Thus
$$41 \ge 4 + 2\sum_{u \in S} |u| + \sum_{u \in S} c_u = 4 + |w| + \sum_{u \in S} f(u, c_u) = 40 + \sum_{u \in S} f(u, c_u),$$
where $f(u, c) := 2|u| - c(|u| - 1)$, so $\sum_{u \in S} f(u, c_u) \le 1$.

Note that $f(u, c) = 2$ if $|u| = 1$ or $c = 2$, and $f(u, 1) = |u| + 1 \ge 2$; hence $f(u, c_u) \le 0$ requires both $c_u \ge 3$ and $|u| \ge 2$.

- **If $d = 1$:** since $00$ occurs only inside $w[0\dots 5]$, $w$ cannot be a proper power $u^c$ ($c \ge 2$), so $S = \{w\}$, $c_w = 1$, and $f(w, 1) = 37 > 1$, contradiction.
- **If $d = 2$:** write $S = \{u, v\}$. If both $f(u, c_u) \ge 1$ and $f(v, c_v) \ge 1$, then $f(u, c_u) + f(v, c_v) \ge 2 > 1$, contradiction. So WLOG $f(u, c_u) \le 0$, forcing $c_u \ge 3$ and $L := |u| \ge 2$.
  - If $u = 0^L$, the only $0$-run of length $\ge 2$ is $w[0\dots 5] = 0^6$, so $c_u \ge 3$ forces $(u, c_u) = (00, 3)$ and $f(00, 3) = 1 > 0$, contradiction.
  - Symmetrically, $u = 1^L$ forces $(u, c_u) = (11, 3)$ and $f(11, 3) = 1 > 0$, contradiction.
  - Hence $u$ contains both $0$ and $1$. The factors $001$ (at $4,5,6$), $011$ (at $5,6,7$), and $110$ (at $10,11,12$) each occur only once in $w$, and $100$ never occurs in $w$. Since $c_u \ge 3$, $u$ cannot contain $00$ or $11$, so $u$ is alternating of length $L \ge 2$.
  - Every occurrence of an alternating word of length $L \ge 2$ in $w$ either equals $01$ at $(5, 6)$ or lies entirely inside $R' := w[11\dots 35] = 1(01)^{12}$ (length $25$).
  - Bound $f(u, c_u)$ from below:
    - If $u = 01$: at most $1$ copy at $(5, 6)$ plus at most $\lfloor 24/2 \rfloor = 12$ copies in $w[12\dots 35] = (01)^{12}$, so $c_{01} \le 13$ and $f(01, c_{01}) = 4 - c_{01} \ge -9$.
    - If $u \neq 01$: all $c_u$ copies lie in $R' = 1(01)^{12}$, where $0$ occurs only at even indices ($12, 14, \dots, 34$) and $1$ only at odd indices ($11, 13, \dots, 35$). Consecutive non-overlapping occurrences start at indices of the same parity, so their start gap is at least $L$ (for even $L$, giving $c_u \le \lfloor 25/L \rfloor$) or at least $L + 1$ (for odd $L$, giving $11 + (c_u - 1)(L + 1) \le 36 - L$, i.e. $c_u \le \lfloor 26/(L+1) \rfloor$). Checking $L \ge 2$:
      - $L = 2$ ($u = 10$): $c \le 12 \implies f \ge 4 - 12 = -8$;
      - $L = 3$: $c \le \lfloor 26/4 \rfloor = 6 \implies f \ge 6 - 12 = -6$;
      - $L = 4$: $c \le \lfloor 25/4 \rfloor = 6 \implies f \ge 8 - 18 = -10$;
      - $L = 5$: $c \le \lfloor 26/6 \rfloor = 4 \implies f \ge 10 - 16 = -6$;
      - $L = 6$: $c \le \lfloor 25/6 \rfloor = 4 \implies f \ge 12 - 20 = -8$;
      - $L = 7$: $c \le \lfloor 26/8 \rfloor = 3 \implies f \ge 14 - 18 = -4$;
      - $L = 8$: $c \le \lfloor 25/8 \rfloor = 3 \implies f \ge 16 - 21 = -5$;
      - $L \ge 9$: odd $L \ge 9 \implies c \le \lfloor 26/10 \rfloor = 2$, even $L \ge 10 \implies c \le \lfloor 25/10 \rfloor = 2$, contradicting $c_u \ge 3$.
    Thus $f(u, c_u) \ge -10$ in all cases.
  - Because $u$ cannot cover index $0$ or index $10$, the other piece $v$ must cover both. Let $y_a = v$ be the piece covering index $0$ (starting at $0$):
    - If $|v| \ge 11$, then $y_a$ spans at least $w[0\dots 10]$, which contains the unique factor $001$; hence $c_v = 1$ and $f(v, 1) = |v| + 1 \ge 12$, giving $f(u, c_u) + f(v, c_v) \ge -10 + 12 = 2 > 1$, contradiction.
    - If $|v| \le 10$, then $y_a$ ends at $|v| - 1 \le 9$, so index $10$ is covered by a second disjoint piece $y_b = v$. Since $w[0] = 0 \neq 1 = w[10]$, we have $|v| \ge 2$, so $v$ begins with $w[0\dots 1] = 00$. Because $00$ occurs only inside $w[0\dots 5]$, $y_b$ starts at some index $j \le 4$; disjointness from $y_a$ forces $|v| \le j \le 4$, so $y_b$ ends at $j + |v| - 1 \le 7 < 10$, contradiction.

Hence $w \notin L_{\le 1}$, so $w \in L_{=m}$ for some $m \ge 2$ (in fact $m = 2$ and $C(w) = 41$, confirmed exhaustively in `verify.py`). Applying Part 1 with $k = 2|w| = 72$ yields $w^{72} \in L_{=1} = L_{\le 1} \subseteq L_{\le m-1}$, refuting Conjecture 6.1 (*IJFCS* 2012 Conjecture 11). $\square$
