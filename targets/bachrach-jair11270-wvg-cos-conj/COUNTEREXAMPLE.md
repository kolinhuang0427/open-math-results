# Counterexample to the Worst-Case Cost of Stability Conjecture for Superadditive Weighted Voting Games

**Target:** Y. Bachrach, E. Elkind, E. Malizia, R. Meir, D. Pasechnik, J. S. Rosenschein, J. Rothe, and M. Zuckerman, *Bounds on the Cost of Stabilizing a Cooperative Game*, *Journal of Artificial Intelligence Research* **63** (2018), 987–1023, §4.4 (p. 997, right after Theorem 10):
> "We conjecture that the worst-case cost of stability is obtained for weighted voting games where all players have identical weights, i.e., that the lower bound of $2 - \frac{2}{n+1}$ is tight."

**Verdict:** **FALSE** for every $n \ge 4$.
- For **$n = 4$**: $H_4 = [2, 1, 1, 1; 3]$ is a superadditive, no-veto, no-dummy weighted voting game with $\mathrm{CoS}^\times(H_4) = \frac{5}{3} > \frac{8}{5} = 2 - \frac{2}{4+1}$.
- For **every odd $n = 2m + 1 \ge 5$ ($m \ge 2$)**: the explicit non-dummy, no-veto superadditive weighted voting game $G_m$ below has strictly positive integer weights and exact multiplicative cost of stability
  $$\mathrm{CoS}^\times(G_m) = \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{n + 1},$$
  where $q_m = 3 \cdot 2^{m-1} - 1$. In particular, for $m = 2$ ($n = 5$), $G_2 = [3, 2, 2, 1, 1; 5]$ achieves $\mathrm{CoS}^\times(G_2) = \frac{9}{5} > \frac{5}{3} = 2 - \frac{2}{5+1}$.
- **Asymptotic refutation:** Since $q_m = 3 \cdot 2^{(n-3)/2} - 1$, the gap to the Theorem 10 upper bound $\mathrm{CoS}^\times(G) < 2$ shrinks **exponentially** in $n$: $2 - \mathrm{CoS}^\times(G_m) = \frac{1}{3 \cdot 2^{(n-3)/2} - 1} = \Theta(2^{-n/2})$, refuting even the weaker asymptotic reading $\sup \mathrm{CoS}^\times(G) = 2 - \frac{2}{n+1} + o(1/n)$.
- For **every even $n = 2m + 2 \ge 6$ ($m \ge 2$)**: appending a player of weight $1$ to $2G_m$ yields a superadditive, no-veto weighted voting game $G'_m$ with strictly positive integer weights and $\mathrm{CoS}^\times(G'_m) = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{n + 1}$ (and for $n = 6$ even without dummy players, $H_6 = [5, 3, 3, 2, 1, 1; 8]$ achieves $\mathrm{CoS}^\times(H_6) = \frac{15}{8} > \frac{12}{7} = 2 - \frac{2}{6+1}$).

*(Note: For $n = 2$, every superadditive WVG has a veto player so $\mathrm{CoS}^\times = 1$; for $n = 3$, up to game equivalence the unique non-veto superadditive WVG is $[1, 1, 1; 2]$ with $\mathrm{CoS}^\times = \frac{3}{2} = 2 - \frac{2}{3+1}$. For every $n \ge 4$, the conjecture fails.)*

---

## 1. Exact Definitions Checked (VoR §2 & §3.1, pp. 989–991)

- A **weighted voting game** $G = [w_1, \dots, w_n; q]$ consists of players $N = \{1, \dots, n\}$, weights $w = (w_1, \dots, w_n) \in (\mathbb{R}_+)^n$, and quota $q \in \mathbb{R}_+$ with $0 < q \le w(N) = \sum_{i \in N} w_i$. Coalition $S \subseteq N$ has characteristic value $v(S) = 1$ if $w(S) \ge q$ and $v(S) = 0$ otherwise.
- $G$ is **superadditive** iff $v(S \cup T) \ge v(S) + v(T)$ for all disjoint $S, T \subseteq N$. As noted in Theorem 10, a simple game is superadditive iff no two disjoint coalitions both win.
- A payoff vector $p = (p_1, \dots, p_n) \in \mathbb{R}^n$ is **stable** ($p \in S(G)$) iff $p(S) \ge v(S)$ for all $S \subseteq N$ (note: no sign restriction is assumed on $p_i$, though $v(\{i\}) = 0$ forces $p_i \ge 0$ whenever $w_i < q$).
- The **multiplicative cost of stability** is $\mathrm{CoS}^\times(G) = \inf\{p(N)/v(N) : p \in S(G)\} = \min\{p(N) : p \in S(G)\}$ (since $v(N) = 1$).

*(For our odd-$n$ family $G_m$ and for $H_4, H_6$, our dual lower bound uses exact equality $\sum_{S \ni i} y_S = 1$ for every player $i$, so it holds unconditionally for all $p \in \mathbb{R}^n$ regardless of whether nonnegativity of payoffs is imposed.)*

---

## 2. Main Counterexample Family ($n = 2m + 1$, all $m \ge 2$)

Fix any integer $m \ge 2$. Let $n = 2m + 1$ with player set
$$N_m = \{0, a_1, b_1, a_2, b_2, \dots, a_m, b_m\}.$$
Define strictly positive integer weights and quota by
$$w(0) = 2^m - 1, \qquad w(a_r) = w(b_r) = 2^{m-r} \quad (1 \le r \le m), \qquad q_m = 3 \cdot 2^{m-1} - 1.$$

**Lemma 1 (Validity, superadditivity, no veto, no dummy).**
For every $m \ge 2$:
1. Every weight $w(i)$ is a strictly positive integer, $0 < q_m < w(N_m)$, and
   $$w(N_m) = (2^m - 1) + 2 \sum_{r=1}^m 2^{m-r} = (2^m - 1) + 2(2^m - 1) = 3 \cdot 2^m - 3 = 2q_m - 1.$$
2. $G_m = [w; q_m]$ is **superadditive**: if $S, T \subseteq N_m$ are disjoint, then $w(S) + w(T) \le w(N_m) = 2q_m - 1 < 2q_m$, so at most one of $S, T$ wins.
3. $G_m$ has **no veto player**: $\max_{i \in N_m} w(i) = w(0) = 2^m - 1$, so for every $i \in N_m$,
   $$w(N_m \setminus \{i\}) \ge (3 \cdot 2^m - 3) - (2^m - 1) = 2^{m+1} - 2 = q_m + (2^{m-1} - 1) > q_m.$$
4. $G_m$ has **no dummy player**: every player $i \in N_m$ belongs to at least one coalition $S$ of exact weight $w(S) = q_m$ (constructed in Theorem 2 below); since $w(i) \ge 1$, $w(S \setminus \{i\}) = q_m - w(i) < q_m$, so $v(S) = 1 > 0 = v(S \setminus \{i\})$.

**Theorem 2 (Exact Cost of Stability of $G_m$).**
For every integer $m \ge 2$,
$$\mathrm{CoS}^\times(G_m) = \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3 \cdot 2^{m-1} - 1}.$$

*Proof.*
**Upper bound.** Define $p^* \in \mathbb{R}^{N_m}$ by $p^*_i = w(i)/q_m > 0$. For every winning coalition $S$, $p^*(S) = w(S)/q_m \ge 1 = v(S)$; for every losing coalition $S$, $p^*(S) = w(S)/q_m \ge 0 = v(S)$. Thus $p^* \in S(G_m)$, giving
$$\mathrm{CoS}^\times(G_m) \le p^*(N_m) = \frac{w(N_m)}{q_m} = \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3 \cdot 2^{m-1} - 1}.$$

**Lower bound.** We exhibit an explicit nonnegative exact-quota fractional cover $y$ with common integer denominator $D = 2^{m-2} q_m = 2^{m-2}(3 \cdot 2^{m-1} - 1)$, i.e. positive integers $\tilde{y}_S$ ($y_S = \tilde{y}_S / D$) supported on the following pairwise-distinct coalitions of $N_m$:
- $\mathcal{A}_1 = \{\{0, a_1\}, \{0, b_1\}\}$ (size $2$), each with $\tilde{y}_S = 2^{m-2}$;
- For each $r \in \{2, \dots, m\}$,
  $$\mathcal{A}_r = \bigl\{\{0, a_r, b_r\} \cup \{x_2, \dots, x_{r-1}\} : x_t \in \{a_t, b_t\} \text{ for } 2 \le t \le r - 1\bigr\}$$
  (size $2^{r-2}$; for $r = 2$, $\mathcal{A}_2 = \{\{0, a_2, b_2\}\}$), each with $\tilde{y}_S = 3 \cdot 2^{m-2}$;
- $\mathcal{B} = \bigl\{\{a_1, b_1\} \cup \{x_2, \dots, x_m\} : x_t \in \{a_t, b_t\} \text{ for } 2 \le t \le m\bigr\}$ (size $2^{m-1}$), each with $\tilde{y}_S = 3 \cdot 2^{m-2} - 1 > 0$.

1. **Pairwise distinctness.** Every $S \in \mathcal{B}$ omits $0$, while every $S \in \bigcup_{r=1}^m \mathcal{A}_r$ contains $0$. Coalitions in $\mathcal{A}_1$ meet $\{a_1, b_1\}$ and omit $\{a_r, b_r\}$ for $r \ge 2$; coalitions in $\mathcal{A}_r$ ($r \ge 2$) omit $\{a_1, b_1\}$ and have $\max\{t : S \cap \{a_t, b_t\} \ne \emptyset\} = r$. Within each subfamily, distinct choices of $(x_t)$ yield distinct sets. (Total support size: $2 + \sum_{r=2}^m 2^{r-2} + 2^{m-1} = 2 + (2^{m-1} - 1) + 2^{m-1} = 2^m + 1$.)

2. **Every support coalition has exact weight $q_m$ (hence wins).**
   - $S \in \mathcal{A}_1$: $w(S) = (2^m - 1) + 2^{m-1} = 3 \cdot 2^{m-1} - 1 = q_m$.
   - $S \in \mathcal{A}_r$ ($2 \le r \le m$):
     $$w(S) = (2^m - 1) + \sum_{t=2}^{r-1} 2^{m-t} + 2 \cdot 2^{m-r} = (2^m - 1) + (2^{m-1} - 2^{m-r+1}) + 2^{m-r+1} = 3 \cdot 2^{m-1} - 1 = q_m.$$
     (For $r = 2$, the empty sum equals $0 = 2^{m-1} - 2^{m-1}$.)
   - $S \in \mathcal{B}$:
     $$w(S) = 2 \cdot 2^{m-1} + \sum_{t=2}^m 2^{m-t} = 2^m + (2^{m-1} - 1) = 3 \cdot 2^{m-1} - 1 = q_m.$$

3. **Exact dual balance $\sum_{S \ni i} \tilde{y}_S = D$ for every player $i \in N_m$.**
   - $i = 0$: appears in all of $\mathcal{A}_1, \dots, \mathcal{A}_m$ and none of $\mathcal{B}$:
     $$2 \cdot 2^{m-2} + \sum_{r=2}^m 2^{r-2} \cdot 3 \cdot 2^{m-2} = 2^{m-2}\bigl(2 + 3(2^{m-1} - 1)\bigr) = 2^{m-2}(3 \cdot 2^{m-1} - 1) = D.$$
   - $i \in \{a_1, b_1\}$: appears in exactly $1$ set of $\mathcal{A}_1$, none of $\mathcal{A}_2, \dots, \mathcal{A}_m$, and all $2^{m-1}$ sets of $\mathcal{B}$:
     $$2^{m-2} + 2^{m-1}(3 \cdot 2^{m-2} - 1) = 2^{m-2} + 3 \cdot 2^{2m-3} - 2^{m-1} = 2^{m-2}(3 \cdot 2^{m-1} - 1) = D.$$
   - $i \in \{a_t, b_t\}$ ($2 \le t \le m$): appears in all $2^{t-2}$ sets of $\mathcal{A}_t$, in half ($2^{r-3}$) of the sets of $\mathcal{A}_r$ for each $r \in \{t+1, \dots, m\}$, and in half ($2^{m-2}$) of the sets of $\mathcal{B}$:
     $$\begin{aligned}
     \sum_{S \ni i} \tilde{y}_S
     &= 2^{t-2} \cdot 3 \cdot 2^{m-2} + \sum_{r=t+1}^m 2^{r-3} \cdot 3 \cdot 2^{m-2} + 2^{m-2}(3 \cdot 2^{m-2} - 1) \\
     &= 3 \cdot 2^{m-2}\bigl(2^{t-2} + (2^{m-2} - 2^{t-2})\bigr) + 3 \cdot 2^{2m-4} - 2^{m-2} \\
     &= 3 \cdot 2^{2m-4} + 3 \cdot 2^{2m-4} - 2^{m-2} = 2^{m-2}(3 \cdot 2^{m-1} - 1) = D.
     \end{aligned}$$
     (For $t = m$, the empty sum over $r$ equals $0 = 2^{m-2} - 2^{m-2}$.)

4. **Total dual weight.** Summing $\tilde{y}_S$ over all $S$ in the support yields
   $$\sum_S \tilde{y}_S = \underbrace{D}_{\text{over } \bigcup \mathcal{A}_r} + \underbrace{2^{m-1}(3 \cdot 2^{m-2} - 1)}_{\text{over } \mathcal{B}} = 2^{m-2} q_m + 2^{m-2}(q_m - 1) = 2^{m-2}(2q_m - 1).$$

Therefore, for **every** stable payoff vector $p \in S(G_m) \subseteq \mathbb{R}^{N_m}$,
$$D \cdot p(N_m) = \sum_{i \in N_m} p_i \sum_{S \ni i} \tilde{y}_S = \sum_S \tilde{y}_S \cdot p(S) \ge \sum_S \tilde{y}_S \cdot 1 = 2^{m-2}(2q_m - 1),$$
so $p(N_m) \ge \frac{2q_m - 1}{q_m} = 2 - \frac{1}{3 \cdot 2^{m-1} - 1}$. Combined with the upper bound, $\mathrm{CoS}^\times(G_m) = 2 - \frac{1}{3 \cdot 2^{m-1} - 1}$. $\square$

**Corollary 3 (Strict violation for all odd $n = 2m + 1 \ge 5$).**
$$\mathrm{CoS}^\times(G_m) = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{2m + 2} = 2 - \frac{1}{m + 1}$$
holds iff $3 \cdot 2^{m-1} - 1 > m + 1$, i.e., $3 \cdot 2^{m-1} > m + 2$. At $m = 2$, $6 > 4$; for $m \ge 2$, doubling the LHS gives $3 \cdot 2^m = 2(3 \cdot 2^{m-1}) > 2m + 4 > m + 3$. By induction, $3 \cdot 2^{m-1} > m + 2$ for all $m \ge 2$. Moreover, $2 - \mathrm{CoS}^\times(G_m) = \frac{1}{3 \cdot 2^{(n-3)/2} - 1} = \Theta(2^{-n/2})$. $\square$

---

## 3. Small Concrete Witnesses & Even $n \ge 4$

1. **$n = 4$ (non-dummy, no-veto):** $H_4 = [2, 1, 1, 1; 3]$, $w(N) = 5 < 6 = 2q$.
   - Upper bound: $p^* = (2/3, 1/3, 1/3, 1/3)$ gives $p^*(N) = 5/3$.
   - Lower bound (exact dual scaled by $3$): $\tilde{y}_{\{0,1\}} = \tilde{y}_{\{0,2\}} = \tilde{y}_{\{0,3\}} = 1$, $\tilde{y}_{\{1,2,3\}} = 2$; each player sum $= 3$, total $= 5$, so $\mathrm{CoS}^\times(H_4) = \frac{5}{3} > \frac{8}{5} = 2 - \frac{2}{4+1}$.
2. **$n = 5$ ($G_2$, smallest odd counterexample, non-dummy, no-veto):** $G_2 = [3, 2, 2, 1, 1; 5]$, $w(N) = 9 < 10 = 2q$.
   - Exact dual (scaled by $5$): $\tilde{y}_{\{0,1\}} = \tilde{y}_{\{0,2\}} = 1$, $\tilde{y}_{\{0,3,4\}} = 3$, $\tilde{y}_{\{1,2,3\}} = \tilde{y}_{\{1,2,4\}} = 2$; each player sum $= 5$, total $= 9$, so $\mathrm{CoS}^\times(G_2) = \frac{9}{5} > \frac{5}{3} = 2 - \frac{2}{5+1}$.
3. **$n = 6$ (non-dummy, no-veto):** $H_6 = [5, 3, 3, 2, 1, 1; 8]$, $w(N) = 15 < 16 = 2q$.
   - Exact dual (scaled by $8$): $\tilde{y}_{\{0,1\}} = \tilde{y}_{\{0,2\}} = 1$, $\tilde{y}_{\{0,3,4\}} = \tilde{y}_{\{0,3,5\}} = 3$, $\tilde{y}_{\{1,2,3\}} = 2$, $\tilde{y}_{\{1,2,4,5\}} = 5$; each player sum $= 8$, total $= 15$, so $\mathrm{CoS}^\times(H_6) = \frac{15}{8} > \frac{12}{7} = 2 - \frac{2}{6+1}$.
4. **All even $n = 2m + 2 \ge 6$ (strictly positive integer weights, no-veto):**
   Define $G'_m = [2w(0), 2w(a_1), 2w(b_1), \dots, 2w(a_m), 2w(b_m), 1; 2q_m]$, appending a dummy player $d$ of weight $1$ to $2G_m$. Then $w'(N'_m) = 2(2q_m - 1) + 1 = 4q_m - 1 < 4q_m = 2q'_m$ (superadditive, no veto since $w'(N'_m) - 2w(0) = 2^{m+2} - 3 > 3 \cdot 2^m - 2 = 2q_m$). Setting $p'_i = w(i)/q_m$ ($i \in N_m$) and $p'_d = 0$ is stable (if $2w(S) + \mathbf{1}_{d \in S'} \ge 2q_m$, parity forces $2w(S) \ge 2q_m$, i.e. $w(S) \ge q_m$), giving $p'(N'_m) = \frac{2q_m - 1}{q_m}$. Conversely, any $p \in S(G'_m)$ satisfies $p_d \ge v'(\{d\}) = 0$ and $p|_{N_m} \in S(G_m)$, so $p(N'_m) \ge \frac{2q_m - 1}{q_m}$. Thus $\mathrm{CoS}^\times(G'_m) = 2 - \frac{1}{3 \cdot 2^{m-1} - 1} > 2 - \frac{2}{2m + 3}$ (since $3 \cdot 2^m > 2m + 5$ for all $m \ge 2$). *(Player $d$ in $G'_m$ is a dummy; for $n = 4$, $n = 6$, and all odd $n = 2m + 1 \ge 5$, all players are non-dummy.)*

---

## 4. Exact Verification

Command:
```text
.venv/bin/python -B -W error -u targets/bachrach-jair11270-wvg-cos-conj/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=2049 imports=['ast', 'sys'] | H4=5/3 H6=15/8 | GM_M2_TO_6=[(5, '9/5', 'SUP=5'), (7, '21/11', 'SUP=9'), (9, '45/23', 'SUP=17'), (11, '93/47', 'SUP=33'), (13, '189/95', 'SUP=65')] | EVEN_PAD_N6_12_OK=True | ALL_CHECKS_PASSED
```

`verify.py` uses pure integer arithmetic (`imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=[]`, `fconsts=[]`, `open_calls=[13]`, `float`/`complex` at line `26` only; `check_ast()` omits explicit `pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__` checks, all independently confirmed absent). It exhaustively checks all $2^n$ coalitions for $H_4$ ($n=4$), $H_6$ ($n=6$), and $G_m$ ($m=2,3,4$, i.e., $n=5,7,9$), checks the exact dual identities and strict inequalities for $G_m$ up to $m=6$ ($n=13$), and checks the even-padding parameter identities symbolically for $n = 6, 8, 10, 12$ (exhaustive $2^{n'}$ verification for $n' = 6, 8, 10$ was performed separately in clean-room testing).

---

## 5. Scope and Non-Claims

- This disproves the §4.4 conjecture (p. 997) of Bachrach et al. (*JAIR* **63**, 2018) for every $n \ge 4$ (and asymptotically, since $2 - \mathrm{CoS}^\times(G_m) = \Theta(2^{-n/2})$).
- It does **not** determine the exact maximum $\sup\{\mathrm{CoS}^\times(G) : G \text{ superadditive } n\text{-player WVG}\}$ for general $n$ (Theorem 10 proves $\mathrm{CoS}^\times(G) < 2$ for every superadditive WVG), nor does it construct non-dummy even-$n$ witnesses for $n \ge 8$ (only $n = 4, 6$ non-dummy and all odd $n \ge 5$ non-dummy; all even $n \ge 6$ with one dummy player of weight $1$).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4.
