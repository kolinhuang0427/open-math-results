# Proof: $L_{=2} \neq L_{\exists_{\min} 2}$ under the Standard Encoding $S_0$

## Result

We answer **Open problem 2** (`\label{se-ketta4}`, Section 4, p. 45) of Calude, Salomaa, and Roblot (*"Finite-State Complexity and the Size of Transducers"*, `arXiv:1008.1667v1`, *DCFS 2010*, *EPTCS* 31, pp. 38–47) in the affirmative (**YES**), with $n = 2$.

**Theorem.** Let
$$x = 0^6 1^6 (01)^{10} \in \{0,1\}^{32}.$$
Under the standard encoding $S_0$ of $\mathcal{T}_{DGSM}$:
1. $C(x) = 40$.
2. There is a minimal description $(T_1, p_1)$ of $x$ with $\mathrm{size}(T_1) = 1$, and a minimal description $(T_2, p_2)$ of $x$ with $\mathrm{size}(T_2) = 2$ (where $T_2$ is minimal — not equivalent to any $1$-state transducer — and executes all four of its transitions on $p_2$).
3. Consequently $x \in L_{=1} \cap L_{\exists_{\min} 2}$, so $x \in L_{\exists_{\min} 2} \setminus L_{=2}$ and $L_{=2} \neq L_{\exists_{\min} 2}$.

*(We index the characters of $x$ by $0, 1, \dots, 31$: $x[0\dots 5] = 0^6$, $x[6\dots 11] = 1^6$, and $x[12\dots 31] = (01)^{10}$.)*

---

## 1. Upper Bound: Two Descriptions of Size $40$

Recall the standard encoding $S_0$: for a transducer $T = (\{1, \dots, n\}, 1, \Delta)$ with $\Delta(j, k) = (i_{2j-1+k}, v_{2j-1+k})$ ($j \in \{1, \dots, n\}$, $k \in \{0, 1\}$),
$$\sigma = \mathrm{bin}(i_1)^\ddagger v_1^\diamond \cdot \mathrm{bin}(i_2)^\ddagger v_2^\diamond \cdots \mathrm{bin}(i_{2n})^\ddagger v_{2n}^\diamond,$$
where $\mathrm{bin}(i)$ is the binary representation of $i \ge 1$ (always beginning with $1$), $v^\dagger = v_1 0 v_2 0 \cdots v_{m-1} 0 v_m 1$ (length $2|v|$), $v^\diamond = \overline{(1v)^\dagger}$ (length $2|v| + 2$), and
$$\mathrm{bin}(i_t)^\ddagger = \begin{cases} \mathrm{bin}(i_t)^\dagger & \text{if } i_t \neq \lceil t/2 \rceil, \\ \varepsilon & \text{if } i_t = \lceil t/2 \rceil. \end{cases}$$
*(Sanity check on Example 3.1, p. 41: our encoding formula gives length exactly $352$ for Figure 1, verified in `verify.py`.)*

### Witness 1 (1-state identity transducer)

Define $T_1 = (\{1\}, 1, \Delta_1)$ by
$$\Delta_1(1, 0) = (1, 0), \qquad \Delta_1(1, 1) = (1, 1).$$
- $t = 1$: $i_1 = 1 = \lceil 1/2 \rceil \implies \mathrm{bin}(1)^\ddagger = \varepsilon$; $v_1 = 0 \implies v_1^\diamond = \overline{(10)^\dagger} = \overline{1001} = 0110$ (length $4$).
- $t = 2$: $i_2 = 1 = \lceil 2/2 \rceil \implies \mathrm{bin}(1)^\ddagger = \varepsilon$; $v_2 = 1 \implies v_2^\diamond = \overline{(11)^\dagger} = \overline{1011} = 0100$ (length $4$).

Thus $\sigma_1 = 01100100$ ($|\sigma_1| = 8$). Taking $p_1 = x$ ($|p_1| = 32$), we have $T_1(p_1) = x$ and
$$||(T_1, p_1)|| = |\sigma_1| + |p_1| = 8 + 32 = 40.$$

### Witness 2 (minimal 2-state transducer)

Define $T_2 = (\{1, 2\}, 1, \Delta_2)$ by
$$\Delta_2(1, 0) = (1, 00), \quad \Delta_2(1, 1) = (2, \varepsilon), \quad \Delta_2(2, 0) = (2, 11), \quad \Delta_2(2, 1) = (2, 0101).$$
- $t = 1$: $i_1 = 1 = \lceil 1/2 \rceil \implies \varepsilon$; $v_1 = 00 \implies v_1^\diamond = \overline{(100)^\dagger} = \overline{100001} = 011110$ (length $6$).
- $t = 2$: $i_2 = 2 \neq 1 = \lceil 2/2 \rceil \implies \mathrm{bin}(2)^\dagger = (10)^\dagger = 1001$ (length $4$); $v_2 = \varepsilon \implies v_2^\diamond = \overline{1^\dagger} = \overline{11} = 00$ (length $2$).
- $t = 3$: $i_3 = 2 = \lceil 3/2 \rceil \implies \varepsilon$; $v_3 = 11 \implies v_3^\diamond = \overline{(111)^\dagger} = \overline{101011} = 010100$ (length $6$).
- $t = 4$: $i_4 = 2 = \lceil 4/2 \rceil \implies \varepsilon$; $v_4 = 0101 \implies v_4^\diamond = \overline{(10101)^\dagger} = \overline{1000100011} = 0111011100$ (length $10$).

Thus $\sigma_2 = 011110\,1001\,00\,010100\,0111011100$ ($|\sigma_2| = 6 + 4 + 2 + 6 + 10 = 28$). Taking
$$p_2 = 000\,1\,000\,11111 \qquad (|p_2| = 3 + 1 + 3 + 5 = 12),$$
the computation proceeds:
- $000$ loops at state $1$, outputting $(00)^3 = 0^6$;
- $1$ transitions from state $1$ to state $2$, outputting $\varepsilon$;
- $000$ loops at state $2$, outputting $(11)^3 = 1^6$;
- $11111$ loops at state $2$, outputting $(0101)^5 = (01)^{10}$.

Hence $T_2(p_2) = 0^6 1^6 (01)^{10} = x$, and
$$||(T_2, p_2)|| = |\sigma_2| + |p_2| = 28 + 12 = 40.$$
Moreover, $T_2$ is genuinely $2$-state: $T_2(0) = 00$ while $T_2(1) = \varepsilon$ and $T_2(10) = 11 \neq 00$, so no $1$-state transducer computes the same function (for any $1$-state transducer $T$, $T(10) = T(1) T(0)$, whereas $11 \neq \varepsilon \cdot 00$). All four transitions of $T_2$ are executed during $T_2(p_2)$.

*(Note that $\sigma_1, \sigma_2 \in D_{S_0}$ are valid and uniquely decodable because $\mathrm{bin}(i)^\dagger$ always begins with $1$ while $v^\diamond$ always begins with $0$, and $1$ is the fixed start state.)*

---

## 2. Lower Bound: No Description of $x$ Has Size $\le 39$

Let $(T_\sigma, p)$ be any description of $x$ with $\sigma \in D_{S_0}$, $T_\sigma = (\{1, \dots, n\}, 1, \Delta)$, and $T_\sigma(p) = x$. We prove $||\,(T_\sigma, p)\,|| = |\sigma| + |p| \ge 40$.

### Step 1: Factorization lower bound

Along the computation of $T_\sigma$ on $p$, drop all transitions that output $\varepsilon$. This yields a factorization
$$x = w_1 w_2 \cdots w_k$$
into $k \ge 1$ nonempty strings $w_j \in \{0,1\}^+$. Let $S = \{w_1, \dots, w_k\}$ be the set of distinct pieces, let $d = |S| \ge 1$, and for each $u \in S$ let $c_u = |\{j \in \{1, \dots, k\} : w_j = u\}| \ge 1$. Then $\sum_{u \in S} c_u = k$ and $\sum_{u \in S} c_u |u| = |x| = 32$.

Let $r$ be the number of distinct states visited during the computation (including state $1$). Then:
- $n \ge r$, and since only transitions leaving visited states are executed, $d \le 2r$, so $r \ge m := \max(1, \lceil d/2 \rceil)$.
- Every $u \in S$ occurs as the output $v_t$ of at least one transition $t \in \{1, \dots, 2n\}$, so $\sum_{t=1}^{2n} |v_t| \ge \sum_{u \in S} |u|$. Hence
  $$\sum_{t=1}^{2n} |v_t^\diamond| = \sum_{t=1}^{2n} (2|v_t| + 2) \ge 2 \sum_{u \in S} |u| + 4n \ge 2 \sum_{u \in S} |u| + 4r.$$
- Each of the $r - 1$ visited states $j \neq 1$ must be entered for the first time by some transition from a state $q \neq j$ to target $j \ge 2$. These $r - 1$ transitions are pairwise distinct (they have distinct targets), and since $j \ge 2$ we have $|\mathrm{bin}(j)| \ge 2$, so each contributes $|\mathrm{bin}(j)^\dagger| = 2|\mathrm{bin}(j)| \ge 4$ to $|\sigma|$.
- Each of the $k$ nonempty pieces consumes one input symbol, so $|p| \ge k$.

Summing these contributions gives
$$|\sigma| + |p| \ge \mathrm{LB}(S, c) := 2 \sum_{u \in S} |u| + 8m - 4 + k,$$
with $|\sigma| + |p| = \mathrm{LB}(S, c)$ only if $|p| = k$ (no $\varepsilon$-transitions are executed), $n = r = m$, and the strings of $S$ appear exactly once each among $v_1, \dots, v_{2n}$ (with all remaining $2n - d$ outputs equal to $\varepsilon$).

Using $\sum_{u \in S} c_u |u| = 32$ and $\sum_{u \in S} c_u = k$, rewrite
$$\mathrm{LB}(S, c) - 32 = (8m - 4) + \sum_{u \in S} f(u, c_u), \qquad f(u, c) := 2|u| - c(|u| - 1).$$
Note immediately that:
- if $|u| = 1$, then $f(u, c) = 2$;
- if $c = 1$, then $f(u, 1) = |u| + 1 \ge 2$ (and $\ge 3$ if $|u| \ge 2$);
- if $c = 2$, then $f(u, 2) = 2$.

Thus $f(u, c_u) \le 1$ requires both $c_u \ge 3$ and $|u| \ge 2$.

### Step 2: Charging negative terms against the suffix $R = x[11\dots 31]$

Let $R$ be the suffix of $x$ consisting of the last $21$ positions $x[11\dots 31] = 1(01)^{10}$. For each $u \in S$, let $r_u$ be the number of positions in $R$ covered by the $c_u$ occurrences of $u$ in the factorization, so $\sum_{u \in S} r_u \le |R| = 21$. Define
$$g(u, c_u) := 20\, f(u, c_u) + 7\, r_u.$$
Partition $S = A \sqcup (S \setminus A)$, where
$$A := \{u \in S : u \text{ is alternating (contains neither } 00 \text{ nor } 11\text{)},\; |u| \ge 2,\; c_u \ge 3\}.$$

**Claim 1.** *(a) Every $u \in S \setminus A$ satisfies $f(u, c_u) \ge 1$, with equality if and only if $(u, c_u) \in \{(00, 3), (11, 3)\}$. (b) Every $u \in A$ has length $L \in \{2, 3, 4, 5, 6\}$ and satisfies $g(u, c_u) \ge 0$. Moreover, $\sum_{u \in A} f(u, c_u) \ge -7$, with equality if and only if $A = \{u^*\}$ for a single pair $(u^*, c_{u^*}) \in \{(01, 11), (0101, 5), (1010, 5)\}$.*

*Proof of Claim 1.* For (a), suppose $u \in S$ satisfies $f(u, c_u) \le 1$, which forces $c_u \ge 3$ and $L := |u| \ge 2$.
- If $u = 0^L$, the only run of $0$s of length $\ge 2$ in $x$ is $x[0\dots 5] = 0^6$, so $c_u \le \lfloor 6/L \rfloor$. Having $c_u \ge 3$ forces $L = 2$ and $c_u = 3$, giving $f(00, 3) = 4 - 3 = 1$.
- Symmetrically, if $u = 1^L$, the only run of $1$s of length $\ge 2$ is $x[6\dots 11] = 1^6$, forcing $(u, c_u) = (11, 3)$ and $f(11, 3) = 1$.
- Otherwise $u$ contains both $0$ and $1$. The factors $001$ (at indices $4,5,6$), $011$ (at $5,6,7$), and $110$ (at $10,11,12$) each occur only once in $x$. Since $c_u \ge 3$, $u$ cannot contain $001$, $011$, or $110$; because $u$ contains both $0$ and $1$, it cannot contain $00$ or $11$ either (a transition between $0$ and $1$ adjacent to $00$ or $11$ would produce one of $001, 100, 011, 110$, and $100$ does not occur in $x$ at all). Hence $u$ is alternating, so $u \in A$.

Therefore every $u \in S \setminus A$ satisfies $f(u, c_u) \ge 1$, with equality if and only if $(u, c_u) \in \{(00, 3), (11, 3)\}$, establishing (a).

For (b), let $u \in A$ with $L := |u| \ge 2$ and $c_u \ge 3$. Any occurrence of an alternating word of length $L \ge 2$ in $x$ cannot cross index $(10, 11)$ (where $x[10] = x[11] = 1$), nor can it contain $(4, 5)$ (where $x[4] = x[5] = 0$) or $(6, 7)$ (where $x[6] = x[7] = 1$). Therefore every such occurrence either equals $01$ at indices $(5, 6)$ or lies entirely inside $R = x[11\dots 31]$.

- **Case $u = 01$:** Inside $R = 1(01)^{10}$, the factor $01$ occurs only within $x[12\dots 31] = (01)^{10}$ (at most $10$ non-overlapping copies), and at most $1$ further copy lies at $(5, 6)$. Thus $3 \le c_{01} \le 11$ and $r_{01} \ge 2(c_{01} - 1) \ge 4$.
  - If $01$ does not cover $(5, 6)$, then $c_{01} \le 10$ and $r_{01} = 2c_{01}$, so $g(01, c_{01}) = 20(4 - c_{01}) + 14c_{01} = 80 - 6c_{01} \ge 20$.
  - If $01$ covers $(5, 6)$, then $r_{01} = 2(c_{01} - 1)$, so $g(01, c_{01}) = 20(4 - c_{01}) + 14(c_{01} - 1) = 66 - 6c_{01} \ge 0$, with $g = 0$ iff $c_{01} = 11$ (here $f = -7, r_{01} = 20$). If $c_{01} = 10$, then $g = 6, f = -6, r_{01} = 18$; if $c_{01} \le 9$, then $g \ge 12$.

- **Case $u \neq 01$:** All $c_u$ occurrences lie inside $R$, so $r_u = c_u L \ge 6$ and
  $$g(u, c_u) = 20(2L - c_u(L - 1)) + 7c_u L = 40L - c_u(13L - 20).$$
  Since $13L - 20 > 0$ for $L \ge 2$, $g$ is minimized at the maximum possible $c_u$. In $R = 1(01)^{10}$, the letters $0$ occur only at even indices ($12, 14, \dots, 30$) and $1$ only at odd indices ($11, 13, \dots, 31$). Hence any two occurrences of a fixed alternating word $u$ start at indices of the same parity, so consecutive non-overlapping start indices differ by an even integer $\ge L$.
  - For even $L$: start gap $\ge L$, so $c_u \le \lfloor 21/L \rfloor$.
  - For odd $L$: start gap $\ge L + 1$, so $11 + (c_u - 1)(L + 1) \le 32 - L$, i.e. $c_u \le \lfloor 22/(L + 1) \rfloor$.

  Evaluating for each $L \ge 2$:
  - $L = 2$ ($u = 10$): $c_{10} \le 10 \implies g \ge 80 - 60 = 20$.
  - $L = 3$ ($u \in \{010, 101\}$): $c_u \le \lfloor 22/4 \rfloor = 5 \implies g \ge 120 - 95 = 25$.
  - $L = 4$ ($u \in \{0101, 1010\}$): $c_u \le \lfloor 21/4 \rfloor = 5 \implies g \ge 160 - 160 = 0$, with $g = 0$ iff $c_u = 5$ (here $f = -7, r_u = 20$); for $c_u \le 4$, $g \ge 32$.
  - $L = 5$: $c_u \le \lfloor 22/6 \rfloor = 3 \implies g \ge 200 - 135 = 65$.
  - $L = 6$: $c_u \le \lfloor 21/6 \rfloor = 3 \implies g \ge 240 - 174 = 66$.
  - $L \ge 7$: for odd $L \ge 7$, $c_u \le \lfloor 22/8 \rfloor = 2$; for even $L \ge 8$, $c_u \le \lfloor 21/8 \rfloor = 2$ — both contradict $c_u \ge 3$.

*(In particular, whenever $u \in A$ has $f(u, c_u) \ge 0$, we also directly have $g(u, c_u) = 20 f(u, c_u) + 7 r_u \ge 7 \cdot 4 = 28$.)*

Thus $g(u, c_u) \ge 0$ for every $u \in A$. Summing over $A$:
$$20 \sum_{u \in A} f(u, c_u) = \sum_{u \in A} g(u, c_u) - 7 \sum_{u \in A} r_u \ge 0 - 7 \cdot 21 = -147.$$
Since $\sum_{u \in A} f(u, c_u)$ is an integer and $-147 > -160 = 20 \cdot (-8)$, we obtain $\sum_{u \in A} f(u, c_u) \ge -7$.

If equality $\sum_{u \in A} f(u, c_u) = -7$ holds, then $\sum_{u \in A} g(u, c_u) \le 147 - 140 = 7$. Every entry in $A$ satisfies either $g = 0$, or $g \ge 12$, or $(u, c_u) = (01, 10)$ with $g = 6, f = -6, r_{01} = 18$. The entry $(01, 10)$ cannot appear alongside any other $w \in A$ (since every $w \in A$ satisfies $r_w \ge 2(c_w - 1) \ge 4$, giving $r_{01} + r_w \ge 22 > 21$), and alone it gives $f = -6 > -7$. Hence every $u \in A$ has $g(u, c_u) = 0$, so $(u, c_u) \in \{(01, 11), (0101, 5), (1010, 5)\}$. Each such pair satisfies $r_u = 20$, and since $\sum r_u \le 21 < 40$, $A$ must be a singleton. $\square$

### Step 3: Case analysis on $d = |S|$

Assume for contradiction that $|\sigma| + |p| \le 39$, so $\mathrm{LB}(S, c) \le 39$, i.e.
$$(8m - 4) + \sum_{u \in S \setminus A} f(u, c_u) + \sum_{u \in A} f(u, c_u) \le 7.$$

- **Case 1: $d \ge 5$ ($m \ge 3$, $8m - 4 \ge 20$).**
  By Claim 1, $\sum_{S \setminus A} f \ge 0$ and $\sum_A f \ge -7$, so the LHS is at least $20 + 0 - 7 = 13 > 7$, contradiction.

- **Case 2: $d \in \{3, 4\}$ ($m = 2$, $8m - 4 = 12$).**
  The inequality becomes $\sum_{S \setminus A} f + \sum_A f \le -5$.
  No word $v \in S \setminus A$ can contain $001$, $011$, or $110$, because each of those $3$-letter factors occurs only once in $x$, which would force $c_v = 1$, $|v| \ge 3$, $f(v, 1) = |v| + 1 \ge 4$, and hence $\sum_S f \ge 4 - 7 = -3 > -5$ (since every other word in $S \setminus A$ has $f \ge 1$ and $\sum_A f \ge -7$).
  Nor can any word in $A$ cover index $4$ or index $7$ (by the proof of Claim 1(b), every occurrence of a word in $A$ is either $01$ at $(5, 6)$ or lies in $R = x[11\dots 31]$).
  Now let $w_a$ be the piece covering index $4$ ($0$) and $w_b$ be the piece covering index $7$ ($1$); both belong to $S \setminus A$:
  - $w_a$ cannot reach index $6$ (else it contains $001$ at $4,5,6$), so $w_a$ lies in $x[0\dots 5]$ and is pure-$0$.
  - $w_b$ cannot reach index $5$ (else it contains $011$ at $5,6,7$) or index $12$ (else it contains $110$ at $10,11,12$), so $w_b$ lies in $x[6\dots 11]$ and is pure-$1$.
  Hence $w_a \neq w_b$ both belong to $S \setminus A$. By Claim 1(a), $\sum_{S \setminus A} f \ge |S \setminus A| \ge 2$. Combined with $\sum_A f \ge -7$ (Claim 1(b)), we must have equality in both: $\sum_A f = -7$ and $\sum_{S \setminus A} f = |S \setminus A| = 2$, which forces $S \setminus A = \{00, 11\}$ with $c_{00} = c_{11} = 3$, and $A = \{u^*\}$ with $(u^*, c_{u^*}) \in \{(01, 11), (0101, 5), (1010, 5)\}$.
  Check the three possibilities:
  - $(01, 11)$ covers $(5, 6)$ and $x[12\dots 31]$, leaving $x[0\dots 4] = 0^5$ and $x[7\dots 11] = 1^5$ (odd lengths, not coverable by $00$ and $11$).
  - $(1010, 5)$ covers $x[11\dots 30]$, leaving $x[31] = 1$ (not coverable by $00$ and $11$).
  - $(0101, 5)$ covers $x[12\dots 31]$, leaving $x[0\dots 5] = (00)^3$ and $x[6\dots 11] = (11)^3$ — valid!

  Thus the **unique** factorization with $\mathrm{LB}(S, c) \le 39$ is
  $$w_1 w_2 \cdots w_{11} = (00)^3 (11)^3 (0101)^5, \qquad S = \{00, 11, 0101\}, \quad d = 3, \quad k = 11, \quad \mathrm{LB}(S, c) = 39.$$
  For any $(T_\sigma, p)$ to realize this factorization with $|\sigma| + |p| = 39 = \mathrm{LB}(S, c)$, equality in Step 1 forces $|p| = k = 11$ (no $\varepsilon$-transitions are executed), $n = 2$, and the three strings $00, 11, 0101$ appear on three distinct transitions $t_A, t_B, t_C$ executed in the exact sequence
  $$t_A, t_A, t_A, t_B, t_B, t_B, t_C, t_C, t_C, t_C, t_C.$$
  Starting at state $1$:
  - step $1$ executes $t_A$, so $t_A$ starts at state $1$; step $2$ immediately repeats $t_A$, so $t_A$ ends at state $1$;
  - step $4$ follows $t_A$ (in state $1$) with $t_B$, so $t_B$ starts at state $1$; step $5$ immediately repeats $t_B$, so $t_B$ ends at state $1$;
  - step $7$ follows $t_B$ (in state $1$) with $t_C$, so $t_C$ starts at state $1$.
  Thus state $1$ has three distinct outgoing transitions $t_A, t_B, t_C$, contradicting that the input alphabet $\{0, 1\}$ gives every state out-degree $2$.

- **Case 3: $d \le 2$ ($m = 1$, $8m - 4 = 4$).**
  The inequality becomes $\sum_{S} f \le 3$.
  - If $d = 1$, then $x = u^c$; since $00$ occurs only inside $x[0\dots 5]$, $x$ cannot be a proper power ($c \ge 2$ would give a second occurrence of $00$ starting at index $\ge |u|$), forcing $c = 1$, $S = \{x\}$, and $f(x, 1) = 33 > 3$, contradiction.
  - If $d = 2$ and $A \neq \emptyset$, write $S = \{u, v\}$ with $u \in A$. As in Case 2, $u$ cannot cover index $0$ or index $10$ (every occurrence of $u \in A$ is either $01$ at $(5, 6)$ or lies in $R = x[11\dots 31]$), so $v$ must cover both. Let $w_a = v$ be the piece covering index $0$ (so $w_a$ starts at $0$).
    - If $|v| \ge 11$, then $w_a$ spans at least $x[0\dots 10]$, which contains the unique factor $001$, so $c_v = 1$ and $f(v, 1) = |v| + 1 \ge 12$, giving $\sum_S f \ge 12 - 7 = 5 > 3$, contradiction.
    - If $|v| \le 10$, then $w_a$ ends at $|v| - 1 \le 9$, so index $10$ is covered by a second disjoint piece $w_b = v$ ($c_v \ge 2$). We cannot have $|v| = 1$ (since $x[0] = 0 \neq 1 = x[10]$), so $|v| \ge 2$ and $v$ begins with $x[0\dots 1] = 00$. Since $00$ occurs only inside $x[0\dots 5]$, $w_b$ starts at some index $j \le 4$. Disjointness from $w_a$ (starting at $0$) implies $|v| \le j \le 4$, so $w_b$ ends at $j + |v| - 1 \le 7 < 10$, contradicting that $w_b$ covers index $10$.
  - If $d = 2$ and $A = \emptyset$, then both $u_1, u_2 \in S \setminus A$, so by Claim 1(a) we have $f(u, c_u) \ge 1$ for both $u \in S$ and $f(u_1, c_{u_1}) + f(u_2, c_{u_2}) \le 3$. Thus (relabeling) $f(u_1, c_{u_1}) = 1$, so $(u_1, c_{u_1}) \in \{(00, 3), (11, 3)\}$, and $f(u_2, c_{u_2}) \le 2$.
    - If $(u_1, c_{u_1}) = (00, 3)$, then $u_1$ covers all of $x[0\dots 5] = 0^6$, so $x[6\dots 31] = u_2^{c_{u_2}}$ where $x[6\dots 31] = 1^6 (01)^{10}$ has length $26$. Since $c_{u_2} \mid 26$, we have $c_{u_2} \in \{1, 2, 13, 26\}$: $c_{u_2} = 1$ gives $f(u_2, 1) = 27 > 2$; $c_{u_2} = 2$ gives $x[6\dots 18] = x[19\dots 31]$, false since $x[6\dots 7] = 11$ while $x[19\dots 20] = 10$; $c_{u_2} \in \{13, 26\}$ gives $u_2 \in \{11, 1\}$, neither containing $x[12] = 0$.
    - If $(u_1, c_{u_1}) = (11, 3)$, then $u_1$ covers all of $x[6\dots 11] = 1^6$, so $u_2$ covers $x[0\dots 5] = 0^6$ and $x[12\dots 31] = (01)^{10}$ separately ($c_{u_2} \ge 2$). Since $x[13] = 1$, $|u_2| \ge 2$, so $u_2$ begins with $x[0\dots 1] = 00$. Thus every piece equal to $u_2$ starts inside $x[0\dots 5]$; in particular, no piece equal to $u_2$ can start in or after $x[12\dots 31]$, contradicting that $u_2$ covers $x[12\dots 31]$.

All cases yield a contradiction. Therefore $C(x) \ge 40$.

---

## 3. Conclusion

Combining Sections 1 and 2, $C(x) = 40$. Since $(T_1, p_1)$ achieves size $40$ with $\mathrm{size}(T_1) = 1$, we have $x \in L_{\le 1} = L_{=1}$, so $x \notin L_{=2} = L_{\le 2} - L_{\le 1}$. Since $(T_2, p_2)$ achieves size $40$ with $\mathrm{size}(T_2) = 2$, we have $x \in L_{\exists_{\min} 2}$. Thus $x \in L_{\exists_{\min} 2} \setminus L_{=2}$, proving $L_{=2} \neq L_{\exists_{\min} 2}$ and answering Open problem 2 affirmatively. $\square$
