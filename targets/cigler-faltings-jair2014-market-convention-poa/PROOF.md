# Proof: A Symmetric Equilibrium Convention Strictly Beating the Market Convention's Price of Anonymity

**Target:** [TARGET.md](TARGET.md) — Ludek Cigler and Boi Faltings, *Symmetric Subgame-Perfect Equilibria in Resource Allocation*, *Journal of Artificial Intelligence Research* **49**:323–361, 2014 (`doi:10.1613/jair.4166`, VoR-only).

**Verification script:** [verify.py](verify.py) (independently verified pure-integer exact rational verifier, `ast`/`signal`/`sys` only, `8,544` AST nodes, `798` lines, `31,595` bytes, SHA-256 `cf2049a06ec79c77025d0c95a841f328e8bf37ca37feaff914210d320eb2249a`, exit `0`, `OVERALL=PASS`).

## Main Result

We answer the **first question** of Section 6 (VoR p. 359) — *"whether there exist more efficient conventions than the market convention (i.e. conventions with smaller price of anonymity)"* — in the **affirmative (`YES`)**.

**Theorem.** *Consider the infinitely repeated homogeneous resource allocation game with $N = 3$ agents, $C = 1$ resource, discount factor $\delta \in (0, 1)$, collision cost $\gamma > 0$, and $K = 1$ public coordination signal (explicitly allowed by Definition 10, VoR p. 328). There exists an explicit uniform, permutation-equivariant symmetric equilibrium convention `RR3` with a symmetric subgame-perfect equilibrium implementation (satisfying Definitions 19, 21–22, 24, and 26, VoR pp. 331–335) such that at $(\delta, \gamma) = (1/2, 1/2)$,*
$$\mathrm{PoA}(\mathrm{RR3}) < \frac{50}{9} < 5.5556 < 9.7055 < \mathrm{PoA}(\mathrm{Market}),$$
*where `Market` is the paper's market convention for $N = 3, C = 1, K = 3$ (evaluated from first principles via the corrected Bellman equations). Numerically, `RR3` achieves a strictly smaller price of anonymity than `Market` at all 11 tested parameter pairs $(\delta, \gamma)$ spanning $\delta \in [0.1, 0.99]$ and $\gamma \in [0.1, 5.0]$.*

> **Scope and honesty disclosures.**
> - **Second sentence of Section 6 remains open:** Finding the *globally optimal* symmetric convention (and characterizing its price of anonymity across all $N, C, \delta, \gamma$) is not resolved here.
> - **Admissibility of $K = 1$ (Definition 10, VoR p. 328):** Definition 10 states verbatim: *"W.l.o.g., we always assume that repeated games are augmented, since in an ordinary repeated game, we can just assume that there is only one coordination signal."* Thus `RR3` with $K = 1$ (like the paper's egalitarian convention for $N = 2, C = 1$) belongs strictly to the paper's model.
> - **Ex-post fairness (Table 1, VoR p. 355):** Section 6 asks for conventions *"with smaller price of anonymity"* without imposing ex-post fairness; `RR3` is **uniform** (Definition 24) and **ex-ante symmetric**, but is **not** ex-post fair at the initial winning round $t_0$ (because $P_1$'s continuation value $w_3$ exceeds $P_2, P_3$'s value $l_3$). By contrast, `Market` is ex-post fair only after all $K = 3$ signals have been claimed (at the first win, the first winner likewise exceeds the losers). At $(\delta, \gamma) = (0.9, 0.5)$, delaying $P_1$'s return to round $t_0 + m_0$ (with $P_1$ taking rounds $t_0 + m_0 + 3j$, $j \ge 0$, while $P_2, P_3$ alternate `W, L, W, L, ...` on non-$P_1$ rounds after resolving) changes the winner–loser gap $W_1 - L_1$ from $+0.06648$ ($m_0 = 6$: $W_1 = 2.96104, L_1 = 2.89456$) to $-0.23969$ ($m_0 = 7$: $W_1 = 2.76493, L_1 = 3.00463$), indicating an ex-post-fair delayed variant likely exists, though we do not rely on or claim an unproved theorem for it here.
> - **Discount convention cancellation:** Definition 8 (VoR p. 328) multiplies round-$t$ payoffs by $\delta^t$ starting at $t = 1$, whereas Eqs. (13)–(17) (VoR pp. 342, 345–346) normalize the current round to $\delta^0 = 1$. Every payoff scales by the same constant factor $\delta$, which cancels identically in the price of anonymity ratio $R_G(\sigma) = E(\tau)/E(\sigma)$.
> - **Discrepancies in VoR Eq. (15) and Figure 4 (VoR pp. 343, 345–346):** We evaluate `Market` from first principles (Section 2). In the published PDF, Eq. (15) (p. 345) omits the discount factor $\delta$ on the continuation term $(n-1)p_n(1-p_n)^{n-2}E(n-1)$ and does not distinguish an unassigned agent's continuation value $E_{n-1}^u$ conditional on observing an unclaimed signal from the unclaimed-pool average $E_{n-1}^{\mathrm{avg}} = \frac{n-1}{N - \delta(N-n+1)} E_{n-1}^u$ (Eqs. (16)–(17), p. 346, likewise omit $\delta$ on the $n_w \ge 1$ continuation terms). Moreover, Figure 4 (p. 343, $N = 3, C = 1, K = 3, \gamma = 0.5$) plots $R \approx 1.82$ at $\delta = 0.1$, which is mathematically impossible for *any* symmetric strategy profile under Definition 16: for any round-$0$ access probability $p \in [0, 1]$, AM-GM bounds the single-winner probability by $3p(1-p)^2 = \frac{3}{2}(2p)(1-p)(1-p) \le \frac{4}{9}$ (ignoring collision costs entirely), and even assuming zero future collisions forever adds at most $\frac{\delta}{1-\delta} = \frac{1}{9}$, so $3 E_3 \le \frac{4}{9} + \frac{1}{9} = \frac{5}{9}$ whereas the optimum is $\frac{C}{1-\delta} = \frac{10}{9}$, forcing $R_G(\sigma) \ge 2.0 > 1.82$ (including collision costs, maximizing $3p(1-p)^2 - \frac{1}{2}(6p^2(1-p) + 3p^3)$ at $p = (2 - \sqrt{2})/3 \approx 0.19526$ yields round-$0$ social payoff $\le 0.27615$ and hence $R_G(\sigma) \ge 2.869 > 1.82$).

---

## 1. Model and Exact Definition of `RR3`

### 1.1 Game Setup (Definitions 8–10, 16, 18–26)

For $N = 3$ agents, $C = 1$ resource, discount factor $\delta \in (0, 1)$, and collision cost $\gamma > 0$:
- In each round $t \ge 0$, every agent simultaneously chooses either `A` (access) or `Y` (yield).
- If exactly one agent chooses `A`, she receives stage payoff $+1$ and the two agents choosing `Y` receive $0$ (this is a stage-game pure-strategy Nash equilibrium, PSNE).
- If two or three agents choose `A`, every agent choosing `A` collides and receives stage payoff $-\gamma$, while any agent choosing `Y` receives $0$.
- If all three agents choose `Y`, every agent receives $0$.
- Stage outcomes are publicly observable. With $K = 1$ public signal, the augmented repeated game coincides with the ordinary repeated game (Definition 10, VoR p. 328).
- The optimal asymmetric social discounted payoff (Eq. (13), VoR p. 342) is $E(\tau) = \frac{C}{1-\delta} = \frac{1}{1-\delta}$ (one agent accesses every round with zero collisions). For any symmetric equilibrium strategy profile $\sigma$ giving each agent ex-ante discounted payoff $E_3$, the price of anonymity (Definitions 16 and 18, VoR p. 330) is
  $$R_G(\sigma) = \frac{E(\tau)}{3 E_3} = \frac{1}{3(1 - \delta) E_3}.$$
- The unique symmetric stage-game mixed-strategy Nash equilibrium sets access probability $p_{\mathrm{NE}} = 1 - \sqrt{\gamma/(1+\gamma)}$ (Eq. (5), VoR p. 333). Since playing `Y` guarantees $0$ in the stage game, every agent's expected stage payoff in $p_{\mathrm{NE}}$ is exactly $0$ (check: $(1-p_{\mathrm{NE}})^2 \cdot 1 - (1 - (1-p_{\mathrm{NE}})^2)\gamma = \frac{\gamma}{1+\gamma} - \frac{\gamma}{1+\gamma} = 0$).

### 1.2 Specification of `RR3` ($N = 3, C = 1, K = 1$)

Let $(p_a^*, p_b^*) \in (0, 1)^2$ and $p_3^* \in (0, 1)$ be the equilibrium mixing probabilities specified below. Define the convention $\xi = \mathrm{RR3}$ and its implementation $\pi_\xi$ as follows:

1. **Initial phase ($\pi_\xi$, rounds $t \le t_0$):** All three agents independently play `A` with probability $p_3^*$ in each round until the first round $t_0$ in which exactly one agent accesses alone. Call that unique winner $P_1$, and call the two losers $P_2, P_3$.
2. **Post-$t_0$ convention $\xi(a)$ (rounds $t > t_0$):**
   - **$P_1$'s fixed schedule:** $P_1$ accesses deterministically on every round $t_0 + 3m$ ($m \ge 1$) and yields on all other rounds. Regardless of how $P_2, P_3$ proceed, $P_1$'s continuation payoff is:
     - at $t_0$: $w_3 := 1 + \frac{\delta^3}{1 - \delta^3} = \frac{1}{1 - \delta^3}$;
     - at any round $t_0 + 3m + 1$ (*phase $(a)$*, $m \ge 0$): $O_a := \frac{\delta^2}{1 - \delta^3}$;
     - at any round $t_0 + 3m + 2$ (*phase $(b)$*, $m \ge 0$): $O_b := \frac{\delta}{1 - \delta^3}$.
   - **Two-player resolution between $P_2$ and $P_3$:** On rounds not assigned to $P_1$, $P_2$ and $P_3$ play symmetrically: they mix with probability $p_a^*$ on every phase-$(a)$ round $t_0 + 3m + 1$ and with probability $p_b^*$ on every phase-$(b)$ round $t_0 + 3m + 2$, until the first round $t_1$ on which exactly one of $\{P_2, P_3\}$ accesses alone. Call that winner $W$ and the other player $L$. (If both play `A` or both play `Y`, the tie is publicly observed and resolution continues at the next unassigned round.)
   - **Collision-free period-6 cycle (rounds $t \ge t_1$):**
     - If $t_1$ is a phase-$(a)$ round ($t_1 = t_0 + 3m + 1$): starting at $t_1$, play the period-6 schedule $[W, L, P_1, L, W, P_1]$ (note $P_1$'s slots are at offsets $2, 5 \bmod 6$, i.e., $t_0 + 3(m+1), t_0 + 3(m+2)$, matching $P_1$'s fixed schedule). The discounted payoffs starting at $t_1$ are
       $$w_a = \frac{1 + \delta^4}{1 - \delta^6}, \qquad l_a = \frac{\delta + \delta^3}{1 - \delta^6}, \qquad O_a = \frac{\delta^2 + \delta^5}{1 - \delta^6} = \frac{\delta^2}{1 - \delta^3}.$$
     - If $t_1$ is a phase-$(b)$ round ($t_1 = t_0 + 3m + 2$): starting at $t_1$, play the period-6 schedule $[W, P_1, L, L, P_1, W]$ (note $P_1$'s slots are at offsets $1, 4 \bmod 6$, i.e., $t_0 + 3(m+1), t_0 + 3(m+2)$). The discounted payoffs starting at $t_1$ are
       $$w_b = \frac{1 + \delta^5}{1 - \delta^6}, \qquad l_b = \frac{\delta^2 + \delta^3}{1 - \delta^6}, \qquad O_b = \frac{\delta + \delta^4}{1 - \delta^6} = \frac{\delta}{1 - \delta^3}.$$
     (Verify conservation of social payoff: $w_a + l_a + O_a = \frac{1+\delta+\delta^2+\delta^3+\delta^4+\delta^5}{1-\delta^6} = \frac{1}{1-\delta} = w_b + l_b + O_b$.)
3. **Off-path punishment:** After any history in which one or more agents deviate from a prescribed pure action (`A` when assigned `Y`, or `Y` when assigned `A`), all three agents revert forever to the static symmetric mixed-strategy Nash equilibrium $p_{\mathrm{NE}}$, yielding continuation payoff $0$ to every agent. (Because $p_3^* \in (0, 1)$ before $t_0$ and $p_a^*, p_b^* \in (0, 1)$ during resolution, every non-prescribed-pure-action history in $\{Y, A\}^{3t}$ is unambiguously covered while preserving permutation-equivariance.)

### 1.3 Bellman Equations for `RR3`

Let $E_a, E_b$ denote the symmetric continuation payoffs of $P_2$ and $P_3$ at the start of an unresolved phase-$(a)$ and phase-$(b)$ round, respectively. Define
$$x := \delta E_b, \qquad y := \delta^2 E_a.$$
(After an unresolved phase-$(a)$ round, the next round is phase $(b)$, discounted by $\delta$. After an unresolved phase-$(b)$ round, $P_1$ takes the next round yielding $0$ to $P_2, P_3$, so the next unassigned round is phase $(a)$ two steps later, discounted by $\delta^2$.)

- **At an unresolved phase-$(a)$ round**, if the opponent plays `A` with probability $p_a$, the payoff of choosing `A` vs `Y` is:
  $$E_A^{(a)}(p_a) = (1 - p_a) w_a + p_a(-\gamma + x), \qquad E_Y^{(a)}(p_a) = p_a l_a + (1 - p_a) x.$$
  Equating $E_A^{(a)}(p_a) = E_Y^{(a)}(p_a)$ yields
  $$p_a(x) = \frac{w_a - x}{w_a + l_a + \gamma - 2x}, \qquad E_a = E_Y^{(a)}(p_a(x)) = \frac{w_a l_a + x(\gamma - x)}{w_a + l_a + \gamma - 2x} =: f_a(x).$$
- **At an unresolved phase-$(b)$ round**, identically with $(w_b, l_b, y)$:
  $$p_b(y) = \frac{w_b - y}{w_b + l_b + \gamma - 2y}, \qquad E_b = \frac{w_b l_b + y(\gamma - y)}{w_b + l_b + \gamma - 2y} =: f_b(y).$$
- **At an unresolved initial round ($n = 3, t \le t_0$)**, set $l_3 := \delta E_a$ (the continuation payoff of each loser $P_2, P_3$ at round $t_0 + 1$, which is phase $(a)$). If the other two agents each play `A` with probability $p$, then a focal agent playing `A` wins alone with probability $q := (1 - p)^2$ (getting $w_3$) and **collides** with at least one other agent with probability $1 - q$ (giving **zero** winners, hence stage payoff $-\gamma$ and continuation $\delta E_3$). A focal agent playing `Y` sees a unique winner among the other two agents with probability $r := 2p(1 - p)$ (getting $0 + l_3$) and sees either $0$ or $2$ accesses with probability $1 - r$ (getting $0 + \delta E_3$). Thus:
  $$E_A^{\mathrm{RR3}}(p) = \frac{q w_3 - (1 - q)\gamma}{1 - (1 - q)\delta}, \qquad E_Y^{\mathrm{RR3}}(p, l_3) = \frac{r l_3}{1 - (1 - r)\delta}, \qquad q = (1-p)^2,\; r = 2p(1-p).$$
  In a symmetric interior equilibrium $p_3^* \in (0, 1)$, we have $E_3^{\mathrm{RR3}} = E_A^{\mathrm{RR3}}(p_3^*) = E_Y^{\mathrm{RR3}}(p_3^*, l_3)$.

---

## 2. First-Principles Bellman Equations for `Market` ($N = 3, C = 1, K = 3$)

In the paper's `Market` convention (VoR pp. 345–346, correcting the omitted $\delta$ factors), there are $K = 3$ public signals, each eventually owned by a distinct agent. At each round, a uniformly random signal $k_t \in \{0, 1, 2\}$ is drawn. If $k_t$ is already owned by some agent, only its owner accesses (getting $+1$, others $0$). If $k_t$ is unclaimed and $n \in \{1, 2, 3\}$ agents still have no signal, those $n$ agents compete symmetrically on $k_t$:
- **After $n = 1$ (one unclaimed signal, one unassigned agent):** Each owner receives $1$ whenever her own signal is drawn (prob. $1/3$), giving
  $$w = 1 + \frac{\delta}{3(1 - \delta)}.$$
  The single unassigned agent waits until the last unclaimed signal is drawn (prob. $1/3$ per round), obtaining continuation value
  $$E_1^{\mathrm{avg}} = \frac{1}{3} w + \frac{2}{3} \delta E_1^{\mathrm{avg}} \implies E_1^{\mathrm{avg}} = \frac{w}{3 - 2\delta}.$$
- **With $n = 2$ unassigned agents and $2$ unclaimed signals:** With probability $1/3$ the already-owned signal is drawn (unassigned agents get $0$ and wait); with probability $2/3$ an unclaimed signal is drawn and the two unassigned agents mix with probability $p_2^*$. Let $E_2^{\mathrm{avg}}$ be an unassigned agent's continuation value *before* the signal is drawn, and let $E_2^u$ be her value *conditional* on an unclaimed signal being drawn. Then $E_2^{\mathrm{avg}} = \frac{2}{3} E_2^u + \frac{1}{3}\delta E_2^{\mathrm{avg}}$, so $E_2^{\mathrm{avg}} = \frac{2}{3 - \delta} E_2^u$. Letting $c_2 := \frac{2\delta}{3 - \delta}$ (so $\delta E_2^{\mathrm{avg}} = c_2 E_2^u$), an unassigned agent playing `A` vs `Y` at an unclaimed signal satisfies:
  $$E_A^{(2)}(p) = (1 - p)w + p(-\gamma + c_2 E_A^{(2)}(p)) \implies E_A^{(2)}(p) = \frac{(1 - p)w - p\gamma}{1 - p c_2},$$
  $$E_Y^{(2)}(p) = p \delta E_1^{\mathrm{avg}} + (1 - p) c_2 E_Y^{(2)}(p) \implies E_Y^{(2)}(p) = \frac{p \delta E_1^{\mathrm{avg}}}{1 - (1 - p) c_2}.$$
  At equilibrium $p_2^*$, $E_2^u = E_A^{(2)}(p_2^*) = E_Y^{(2)}(p_2^*)$ and $E_2^{\mathrm{avg}} = \frac{2}{3 - \delta} E_2^u$.
- **With $n = 3$ unassigned agents (all $3$ signals unclaimed):** Every round draws an unclaimed signal. Letting $q = (1 - p)^2$ and $r = 2p(1 - p)$, playing `A` vs `Y` gives:
  $$E_A^{(3)}(p) = \frac{q w - (1 - q)\gamma}{1 - (1 - q)\delta}, \qquad E_Y^{(3)}(p, E_2^{\mathrm{avg}}) = \frac{r \delta E_2^{\mathrm{avg}}}{1 - (1 - r)\delta}.$$
  At equilibrium $p_3^*$, $E_3^{\mathrm{Market}} = E_A^{(3)}(p_3^*) = E_Y^{(3)}(p_3^*, E_2^{\mathrm{avg}})$ and $\mathrm{PoA}(\mathrm{Market}) = \frac{1}{3(1-\delta) E_3^{\mathrm{Market}}}$.

---

## 3. Exact Rational Proof at $(\delta, \gamma) = (1/2, 1/2)$

Every inequality in this section uses exact rational arithmetic (no floating-point rounding).

### 3.1 Lower Bound: $\mathrm{PoA}(\mathrm{Market}) > 9.7055$

Substitute $\delta = \gamma = 1/2$:
$$w = 1 + \frac{1/2}{3(1/2)} = \frac{4}{3}, \qquad E_1^{\mathrm{avg}} = \frac{4/3}{3 - 1} = \frac{2}{3}, \qquad c_2 = \frac{1}{5/2} = \frac{2}{5}.$$

1. **Stage $n = 2$:**
   $$E_A^{(2)}(p) = \frac{\frac{4}{3}(1-p) - \frac{1}{2}p}{1 - \frac{2}{5}p}, \qquad E_Y^{(2)}(p) = \frac{\frac{1}{3}p}{1 - \frac{2}{5}(1-p)}.$$
   Direct differentiation gives:
   $$\frac{d E_A^{(2)}}{dp} = \frac{-\frac{65}{2}}{(5 - 2p)^2} < 0, \qquad \frac{d E_Y^{(2)}}{dp} = \frac{5}{(3 + 2p)^2} > 0 \qquad \forall p \in [0, 1].$$
   Since $E_A^{(2)}(0) = \frac{4}{3} > 0 = E_Y^{(2)}(0)$ and $E_A^{(2)}(1) = -\frac{5}{6} < \frac{1}{3} = E_Y^{(2)}(1)$, there is a unique equilibrium $p_2^* \in (0, 1)$. Evaluating at $p = \frac{626}{1000}$ and $p = \frac{627}{1000}$:
   $$E_A^{(2)}\!\left(\tfrac{626}{1000}\right) - E_Y^{(2)}\!\left(\tfrac{626}{1000}\right) > 0, \qquad E_A^{(2)}\!\left(\tfrac{627}{1000}\right) - E_Y^{(2)}\!\left(\tfrac{627}{1000}\right) < 0.$$
   Hence $p_2^* \in \bigl(\frac{626}{1000}, \frac{627}{1000}\bigr)$, and by strict decrease of $E_A^{(2)}$:
   $$E_2^{\mathrm{avg}} = \frac{2}{3 - 1/2} E_A^{(2)}(p_2^*) = \frac{4}{5} E_A^{(2)}(p_2^*) < \frac{4}{5} E_A^{(2)}\!\left(\tfrac{626}{1000}\right) = \frac{557}{2811}.$$

2. **Stage $n = 3$:** Observe that for any $w > 0, \gamma > 0, \delta \in (0, 1)$, the function
   $$g(q) := \frac{q w - (1 - q)\gamma}{1 - (1 - q)\delta} = \frac{q(w + \gamma) - \gamma}{(1 - \delta) + q\delta}$$
   has derivative $g'(q) = \frac{(w + \gamma)(1 - \delta) + \delta\gamma}{((1 - \delta) + q\delta)^2} > 0$ for all $q \in [0, 1]$. Since $q(p) = (1 - p)^2$ is strictly decreasing on $[0, 1]$, $E_A^{(3)}(p) = g((1-p)^2)$ is **strictly decreasing** on $[0, 1]$. Similarly, for any $L > 0$, $h(r; L) := \frac{r L}{(1 - \delta) + r\delta}$ has $\frac{\partial h}{\partial r} = \frac{L(1 - \delta)}{((1 - \delta) + r\delta)^2} > 0$ and $\frac{\partial h}{\partial L} > 0$. Since $r(p) = 2p(1 - p)$ is strictly increasing on $[0, 1/2]$, $E_Y^{(3)}(p, E_2^{\mathrm{avg}})$ is **strictly increasing** in $p \in [0, 1/2]$ and in $E_2^{\mathrm{avg}} > 0$.

   At $p = \frac{1}{2}$ ($q = \frac{1}{4}$), we have $E_A^{(3)}(1/2) = \frac{\frac{1}{4}\cdot\frac{4}{3} - \frac{3}{4}\cdot\frac{1}{2}}{1 - \frac{3}{8}} = -\frac{1}{15} < 0$, so for all $p \in [1/2, 1]$, $E_A^{(3)}(p) \le -\frac{1}{15} < 0 \le E_Y^{(3)}(p, E_2^{\mathrm{avg}})$. Thus any equilibrium satisfies $p_3^* \in (0, 1/2)$ (and is unique). At $p = \frac{455}{1000}$:
   $$E_A^{(3)}\!\left(\tfrac{455}{1000}\right) = \frac{10691}{155643} > \frac{5524883}{84102309} = E_Y^{(3)}\!\left(\tfrac{455}{1000}, \tfrac{557}{2811}\right) > E_Y^{(3)}\!\left(\tfrac{455}{1000}, E_2^{\mathrm{avg}}\right).$$
   If $p_3^* \le \frac{455}{1000}$, monotonicity would yield $E_Y^{(3)}(p_3^*, E_2^{\mathrm{avg}}) \le E_Y^{(3)}(0.455, E_2^{\mathrm{avg}}) < E_A^{(3)}(0.455) \le E_A^{(3)}(p_3^*)$, contradicting equilibrium. Hence $p_3^* > \frac{455}{1000}$, so
   $$E_3^{\mathrm{Market}} = E_A^{(3)}(p_3^*) < \frac{10691}{155643}, \qquad \mathrm{PoA}(\mathrm{Market}) = \frac{2}{3 E_3^{\mathrm{Market}}} > \frac{103762}{10691} > 9.7055.$$

### 3.2 Existence, Uniqueness, and Upper Bound: $\mathrm{PoA}(\mathrm{RR3}) < \frac{50}{9}$

Substitute $\delta = \gamma = 1/2$:
$$w_a = \frac{68}{63}, \qquad l_a = \frac{40}{63}, \qquad w_b = \frac{22}{21}, \qquad l_b = \frac{8}{21}, \qquad w_3 = \frac{8}{7}, \qquad O_a = \frac{2}{7}, \qquad O_b = \frac{4}{7}.$$

1. **Stage $n = 2$ (existence, uniqueness, no corner equilibria, and exact bracket):**
   First rule out corner equilibria: in any stationary symmetric equilibrium of phase $(a), (b)$ with values $(E_a, E_b) \ge (0, 0)$ (non-negative because always playing `Y` guarantees $\ge 0$), we have $E_a \le \max(l_a, \delta E_b)$ and $E_b \le \max(l_b, \delta^2 E_a)$ (if $p_a < 1$, then `Y` is a best response so $E_a = p_a l_a + (1 - p_a)\delta E_b \le \max(l_a, \delta E_b)$; if $p_a = 1$, then $E_a = -\gamma + \delta E_b < \delta E_b \le \max(l_a, \delta E_b)$; identically for $E_b$). If $E_a > l_a$, then $E_a \le \delta E_b \le \delta \max(l_b, \delta^2 E_a)$; since $\delta^3 = \frac{1}{8} < 1$, this forces $E_a \le \delta l_b = \frac{4}{21} < \frac{40}{63} = l_a$, a contradiction. Therefore $E_a \le \frac{40}{63}$, hence $y = \delta^2 E_a \le \frac{10}{63} < \frac{8}{21} = l_b$, which in turn forces $E_b \le \frac{8}{21}$ and $x = \delta E_b \le \frac{4}{21}$.

   On the box $(x, y) \in \bigl[0, \frac{4}{21}\bigr] \times \bigl[0, \frac{10}{63}\bigr]$:
   - Neither $p_a = 0$ (gives $E_A = w_a = \frac{68}{63} > \frac{4}{21} \ge x = E_Y$) nor $p_a = 1$ (gives $E_A = -\frac{1}{2} + x \le -\frac{13}{42} < \frac{40}{63} = l_a = E_Y$) can be an equilibrium; identically neither $p_b = 0$ ($w_b = \frac{22}{21} > \frac{10}{63} \ge y$) nor $p_b = 1$ ($-\frac{1}{2} + y \le -\frac{43}{126} < \frac{8}{21} = l_b = E_Y$) can be an equilibrium. Thus every symmetric stationary equilibrium is strictly interior: $(p_a, p_b) \in (0, 1)^2$, satisfying $(E_a, E_b) = (f_a(x), f_b(y))$ with $x = E_b/2, y = E_a/4$.
   - Checking $p_a(x), p_b(y) \in (0, 1)$ explicitly (which also establishes the self-mapping property on $\bigl[0, \frac{40}{63}\bigr] \times \bigl[0, \frac{8}{21}\bigr]$): writing $S = w + l + \gamma$, note $p_a'(x) = \frac{w_a - l_a - \gamma}{(S_a - 2x)^2} = \frac{-1/18}{(S_a - 2x)^2} < 0$, so $p_a(x)$ strictly decreases on $x \in \bigl[0, \frac{4}{21}\bigr]$ and satisfies
     $$\frac{16}{33} = p_a\!\left(\tfrac{4}{21}\right) \le p_a(x) \le p_a(0) = \frac{w_a}{S_a} = \frac{136}{279} < 1.$$
     Similarly $p_b'(y) = \frac{w_b - l_b - \gamma}{(S_b - 2y)^2} = \frac{1/6}{(S_b - 2y)^2} > 0$, so $p_b(y)$ strictly increases on $y \in \bigl[0, \frac{10}{63}\bigr]$ and satisfies
     $$\frac{44}{81} = p_b(0) \le p_b(y) \le p_b\!\left(\tfrac{10}{63}\right) < 1.$$
     Consequently, $f_a(x) = p_a(x) l_a + (1 - p_a(x)) x \in \bigl(0, \frac{40}{63}\bigr)$ and $f_b(y) = p_b(y) l_b + (1 - p_b(y)) y \in \bigl(0, \frac{8}{21}\bigr)$ as strict convex combinations, so $x = \frac{1}{2} f_b\bigl(\frac{1}{4} E_a\bigr) \in \bigl(0, \frac{4}{21}\bigr)$ for every $E_a \in \bigl[0, \frac{40}{63}\bigr]$.
   - Writing $f(x) = \frac{A + \gamma x - x^2}{S - 2x}$ where $A = w l$ and $S = w + l + \gamma$, its derivative is
     $$f'(x) = \frac{2x^2 - 2Sx + (\gamma S + 2A)}{(S - 2x)^2}.$$
     For $f_a$ ($S_a = \frac{31}{14}, A_a = \frac{2720}{3969}$), the cleared numerator is $31752 x^2 - 70308 x + 39337$, whose discriminant is $-52898832 < 0$ (positive leading coefficient), so $f_a'(x) > 0$ for all $x \in \mathbb{R}$.
     For $f_b$ ($S_b = \frac{27}{14}, A_b = \frac{176}{441}$), the cleared numerator is $3528 y^2 - 6804 y + 3109$, whose vertex lies at $y = \frac{S_b}{2} = \frac{27}{28} > \frac{10}{63}$ and whose value at $y = \frac{10}{63}$ is $\frac{19061}{9} > 2117 > 0$ (un-cleared: $\frac{389}{324} > 1.20$), so $f_b'(y) > 0$ for all $y \in \bigl[0, \frac{10}{63}\bigr]$.
   - Moreover, since $2x^2 - 2Sx \le 0$ on $[0, S]$, we have the elementary analytic upper bounds
     $$0 < f_a'(x) \le \frac{\gamma S_a + 2A_a}{(S_a - \frac{8}{21})^2} = \frac{39337}{53361} < 1, \qquad 0 < f_b'(y) \le \frac{\gamma S_b + 2A_b}{(S_b - \frac{20}{63})^2} = \frac{27981}{41209} < 1.$$
     Therefore the monotone self-map $T(E_a) := f_a\bigl(\frac{1}{2} f_b(\frac{1}{4} E_a)\bigr)$ is a strict contraction on $\bigl[0, \frac{40}{63}\bigr]$ with Lipschitz constant at most $\frac{1}{8} \cdot \frac{39337}{53361} \cdot \frac{27981}{41209} = \frac{122298733}{1954625288} < \frac{1}{15}$, proving by the Banach Fixed-Point Theorem that $(E_a^*, E_b^*)$ **exists and is unique** in $\bigl(0, \frac{40}{63}\bigr) \times \bigl(0, \frac{8}{21}\bigr)$, with $(p_a^*, p_b^*) \in \bigl[\frac{16}{33}, \frac{136}{279}\bigr] \times \bigl[\frac{44}{81}, p_b(\frac{10}{63})\bigr] \subset (0, 1)^2$.
   - Six monotone iterations $(E_a, E_b) \mapsto (f_a(E_b/2), f_b(E_a/4))$ from $(0, 0)$ yield $E_a^* > 0.37295 > \frac{37}{100}$ (and $E_b^* > 0.25085$). Conversely, $f_a\bigl(\frac{13}{100}\bigr) < \frac{38}{100}$ and $f_b\bigl(\frac{19}{200}\bigr) < \frac{26}{100}$, so $(E_a^*, E_b^*) \in \bigl[\frac{37}{100}, \frac{38}{100}\bigr] \times \bigl[0, \frac{26}{100}\bigr]$. Hence
     $$l_3 = \frac{E_a^*}{2} \in \left[\frac{37}{200},\; \frac{19}{100}\right].$$

2. **Stage $n = 3$ (corrected Bellman equation and exact bracket):**
   By the monotonicity established in Section 3.1 (applied with $w_3 = \frac{8}{7}$ and $l_3 \in \bigl[\frac{37}{200}, \frac{19}{100}\bigr]$), $E_A^{\mathrm{RR3}}(p)$ strictly decreases on $[0, 1]$, $E_Y^{\mathrm{RR3}}(p, l_3)$ strictly increases in $p \in [0, 1/2]$ and in $l_3 > 0$, and at $p = \frac{1}{2}$ we have $E_A^{\mathrm{RR3}}(1/2) = -\frac{1}{7} < 0 < \frac{37}{300} = E_Y^{\mathrm{RR3}}(1/2, 37/200)$. Hence the equilibrium $p_3^*$ is unique and lies in $(0, 1/2)$.

   Evaluating at the endpoints $p = \frac{40}{100}$ and $p = \frac{41}{100}$ with the worst-case values of $l_3 \in \bigl[\frac{37}{200}, \frac{19}{100}\bigr]$:
   $$E_A^{\mathrm{RR3}}\!\left(\tfrac{40}{100}\right) = \frac{16}{119} > \frac{114}{925} = E_Y^{\mathrm{RR3}}\!\left(\tfrac{40}{100}, \tfrac{19}{100}\right) \ge E_Y^{\mathrm{RR3}}\!\left(\tfrac{40}{100}, l_3\right),$$
   $$E_A^{\mathrm{RR3}}\!\left(\tfrac{41}{100}\right) = \frac{10063}{94367} < \frac{89503}{741900} = E_Y^{\mathrm{RR3}}\!\left(\tfrac{41}{100}, \tfrac{37}{200}\right) \le E_Y^{\mathrm{RR3}}\!\left(\tfrac{41}{100}, l_3\right).$$
   Therefore $p_3^* \in \bigl(\frac{40}{100}, \frac{41}{100}\bigr)$, and monotonicity of $E_Y^{\mathrm{RR3}}$ in both arguments gives
   $$E_3^{\mathrm{RR3}} = E_Y^{\mathrm{RR3}}(p_3^*, l_3) > E_Y^{\mathrm{RR3}}\!\left(\tfrac{40}{100}, \tfrac{37}{200}\right) = \frac{\frac{12}{25} \cdot \frac{37}{200}}{1 - \frac{13}{25} \cdot \frac{1}{2}} = \frac{3}{25}.$$
   Consequently,
   $$\mathrm{PoA}(\mathrm{RR3}) = \frac{2}{3 E_3^{\mathrm{RR3}}} < \frac{2/3}{3/25} = \frac{50}{9} < 5.5556 < 9.7055 < \mathrm{PoA}(\mathrm{Market}).$$

### 3.3 Full Verification of Definitions 19, 21–22, 24, and 26 at $(\delta, \gamma) = (1/2, 1/2)$

- **Convention (Definition 19, VoR p. 331):** $\xi(a)$ depends only on the unique winning agent $P_1$ at $t_0$ and treats $\{P_2, P_3\}$ identically, so it is manifestly permutation-equivariant.
- **Uniformity (Definition 24, VoR p. 334):** With $K = 1$, agent $P_1$ has count $c_1 = 1$ and agents $P_2, P_3$ have counts $c_2 = c_3 = 0$. By symmetry, $E_2(\xi(a)) = E_3(\xi(a)) = \delta E_a^* = l_3$.
- **Uniform equilibrium implementation (Definition 26, VoR p. 335):** Before $t_0$, all three agents share count $c = 0$ and mix identically with $p_3^*$; once a unique winner emerges at $t_0$, play switches permanently to $\xi(a)$.
- **Subgame-perfect equilibrium (Definitions 21–22, VoR p. 333) via the One-Shot Deviation Principle:** Every state falls into one of five cases (all continuation payoffs after any observable deviation by one or more agents from prescribed pure actions are $0$ from perpetual $p_{\mathrm{NE}}$):
  1. *Initial phase ($t \le t_0$):* All three mix with $p_3^* \in (0, 1)$, so both actions `A` and `Y` are in the support and achieve the equal payoff $E_3^{\mathrm{RR3}} > \frac{3}{25} > 0$.
  2. *Unresolved phase $(a)$ or $(b)$, acting player $P_2$ or $P_3$:* Both actions `A` and `Y` lie in the support of $p_a^*, p_b^* \in (0, 1)$ and achieve $E_a^* > 0$ or $E_b^* > 0$.
  3. *Unresolved phase $(a)$ or $(b)$, yielding player $P_1$:* On a phase-$(a)$ round, $P_2$ and $P_3$ each play `A` with probability $p_a^* \ge \frac{16}{33}$, so $1 - p_a^* \le \frac{17}{33}$. If $P_1$ deviates to `A`, she wins alone only with probability $(1 - p_a^*)^2$ (getting $+1$, then punishment $0$) and collides otherwise (getting $-\frac{1}{2}$, then $0$), for a total deviation payoff of
     $$\tfrac{3}{2}(1 - p_a^*)^2 - \tfrac{1}{2} \le \tfrac{3}{2}\!\left(\tfrac{17}{33}\right)^2 - \tfrac{1}{2} = -\frac{222}{2178} < 0 < \frac{2}{7} = O_a.$$
     On a phase-$(b)$ round, $p_b^* \ge \frac{44}{81}$, so $1 - p_b^* \le \frac{37}{81}$, and deviating to `A` yields at most
     $$\tfrac{3}{2}\!\left(\tfrac{37}{81}\right)^2 - \tfrac{1}{2} = -\frac{818}{4374} < 0 < \frac{4}{7} = O_b.$$
     Thus $P_1$ strictly prefers to yield on every unresolved phase-$(a)$ and phase-$(b)$ round.
  4. *$P_1$'s assigned turn ($t_0 + 3m$, $m \ge 1$) during resolution:* $P_1$ obtains $w_3 = \frac{8}{7} > 0$ vs deviating to `Y` which gives $0$; $P_2$ and $P_3$ obtain $\delta E_a^* > 0$ vs deviating to `A` (which collides with $P_1$) giving $-\frac{1}{2} < 0$.
  5. *Period-6 collision-free cycles and off-path punishment:* At every position of `[W, L, P_1, L, W, P_1]` and `[W, P_1, L, L, P_1, W]`, every player accesses again within at most $4$ rounds, so every player's on-path continuation payoff is strictly positive (minimum $\frac{\delta^4 + \delta^5}{1 - \delta^6} = \frac{2}{21} > 0$, attained by $W$ at offset $1$ of `[W, P_1, L, L, P_1, W]`). Deviating from an assigned `A` to `Y` gives $0$, and deviating from an assigned `Y` to `A` collides with the deterministically accessing owner and gives $-\frac{1}{2}$, both strictly worse. In the off-path perpetual $p_{\mathrm{NE}}$ subgame, $p_{\mathrm{NE}}$ is a stage-game Nash equilibrium repeated forever, hence an SPE.

Because $\delta < 1$ makes the discounted game continuous at infinity, the One-Shot Deviation Principle establishes that both $\xi(a)$ and $\pi_\xi$ are symmetric subgame-perfect equilibria. $\square$

---

## 4. Numerical Comparison Across $(\delta, \gamma)$

Using the corrected Bellman equations for both `RR3` and `Market` ($N = 3, C = 1$), `RR3` strictly outperforms `Market` at all 11 tested parameter pairs (and satisfies the $P_1$ phase-$(a)/(b)$ deviation check at every single point, including $(\delta, \gamma) = (0.9, 0.1)$ where $P_1$'s one-shot deviation payoff is $+0.1870 < 2.9889 = O_a$):

| $(\delta, \gamma)$ | $\mathrm{PoA}(\mathrm{RR3})$ | $p_3^{\mathrm{RR3}}$ | $\mathrm{PoA}(\mathrm{Market})$ | $p_2^{\mathrm{Market}}$ | $p_3^{\mathrm{Market}}$ |
|---|---|---|---|---|---|
| $(0.10, 0.5)$ | `113.71412` | `0.42109` | `416.04118` | `0.65917` | `0.42917` |
| $(0.30, 0.5)$ | `14.49708` | `0.41301` | `36.88427` | `0.64357` | `0.44270` |
| $(0.50, 0.5)$ | `5.49706` | `0.40474` | `10.23082` | `0.62689` | `0.45617` |
| $(0.70, 0.5)$ | `2.72944` | `0.40155` | `3.82561` | `0.60874` | `0.46800` |
| $(0.90, 0.1)$ | `1.35044` | `0.52977` | `1.52854` | `0.69961` | `0.61423` |
| $(0.90, 0.5)$ | `1.42264` | `0.40602` | `1.56905` | `0.58852` | `0.47532` |
| $(0.90, 1.0)$ | `1.51534` | `0.32909` | `1.64623` | `0.50000` | `0.38484` |
| $(0.90, 2.0)$ | `1.68744` | `0.25052` | `1.80484` | `0.39538` | `0.29032` |
| $(0.90, 5.0)$ | `2.15081` | `0.15939` | `2.25578` | `0.26026` | `0.18076` |
| $(0.95, 1.0)$ | `1.23549` | `0.33660` | `1.28573` | `0.50000` | `0.39209` |
| $(0.99, 1.0)$ | `1.04388` | `0.34296` | `1.05202` | `0.50000` | `0.39785` |

*Intuition:* Once $P_1$ claims a slot in `RR3`, $P_1$ immediately locks in a collision-free $1/3$ share and removes one player from competition on the remaining $2/3$ of rounds; moreover, once $P_2$ and $P_3$ resolve, the period-6 cycles immediately achieve full efficiency $1/(1-\delta)$ with zero wasted public-signal draws. By contrast, `Market`'s uniform random $K = 3$ signal keeps wasting rounds with probability $1/3$ (when $P_1$'s signal is drawn) during $n = 2$ resolution and with probability $2/3$ during $n = 1$ resolution, lowering $E_2^{\mathrm{avg}}$ and raising collision frequency at $n = 3$.
