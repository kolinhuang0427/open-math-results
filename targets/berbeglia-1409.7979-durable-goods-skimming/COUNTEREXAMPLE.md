# Refutation of the Non-Skimming Conjecture in Finite-Horizon Durable Goods Monopoly

## 1. Problem Statement & Main Refutation Results

In the complete-information, undiscounted finite-horizon durable goods monopoly model of Berbeglia, Sloan, and Vetta (*"The effect of a finite time horizon in the durable good monopoly problem with atomic consumers"*, `arXiv:1409.7979v3`, §2, `durable_goods_paper_TE_FINAL_VERSION.tex`, lines 299–336; published as *"The finite horizon, undiscounted, durable goods monopoly problem with finitely many consumers"*, *Journal of Mathematical Economics* **82**:171–183, May 2019, `doi:10.1016/j.jmateco.2018.11.002`; note: verified directly against the `arXiv:1409.7979v3` LaTeX source, as the paywalled *JME* 2019 VoR PDF was not directly read), a single seller (duropolist) with marginal cost $c = 0$ faces $N$ atomic consumers with valuations $v_1 \ge v_2 \ge \dots \ge v_N \ge 0$ over $T$ periods. In each period $t \in \{1, \dots, T\}$, the seller announces a price $\mu_t \in \mathbb{R}_{\ge 0}$, and remaining consumers simultaneously decide whether to buy (receiving utility $v_i - \mu_t$ and exiting the game) or wait (receiving utility $0$ if they never buy).

For any nonempty set of consumers $S$, write its static monopoly revenue as
$$\Pi^M(S) \;=\; \max_{v \in S} |\{x \in S : x \ge v\}| \cdot v, \qquad \mathrm{SMP}(S) \;=\; \arg\max_{v \in S} |\{x \in S : x \ge v\}| \cdot v.$$
For sorted valuations $V = (v_1, \dots, v_N)$, let $p_i \in \mathrm{SMP}(\{v_i, \dots, v_N\})$ and $\Pi^M = \Pi^M(V)$.

For pure subgame perfect Nash equilibria (SPNEs) satisfying the **skimming property** (whenever a consumer of value $v$ buys at $\mu_t$ given the prior price history, every remaining consumer of value $w > v$ also buys), Berbeglia–Sloan–Vetta prove (`Lemma \ref{thm:up-prices}`, line 1080; `Theorem \ref{thm:main}`, line 1065):
$$\Pi^M \;\le\; \Pi^D \;\le\; \sum_{i=1}^N p_i \;\le\; \Pi^M + p_1 \;\le\; 2\Pi^M.$$
In Section 5 (`Theorem \ref{lemma:2Skim}`, line 1457), they prove that for **$T = 2$**, every non-skimming SPNE admits a corresponding skimming SPNE at the same prices earning the same revenue. Immediately afterward (Section 5, line 1611), they conjecture:

> *"We conjecture that our two-periods result extends to the $T$-periods case, and therefore our bounds would apply not just to skimming-property satisfying equilibria, but to all sub-game perfect Nash equilibria."*

And in Section 6 (line 1620), they emphasize the factor-$2$ profit bound for non-skimming equilibria:

> *"Whether the duropolist profits are approximately equal to the static monopoly profits (and never more than twice that) under non-skimming equilibria for games with an arbitrary number of time periods is a question we believe very worthy of study."*

### Summary of Results

We **completely refute** the conjectured $T \ge 3$ non-skimming extensions of `Theorem \ref{lemma:2Skim}`, `Lemma \ref{thm:up-prices}`, and `Theorem \ref{thm:main}` (both the Section 5 Conjecture at line 1611 and the Section 6 Open Question at line 1620). The published $T = 2$ theorem (`Theorem \ref{lemma:2Skim}`) and skimming-equilibrium bounds (`Lemma \ref{thm:up-prices}`, `Theorem \ref{thm:main}`) remain valid; it is specifically their conjectured extension to general (non-skimming) SPNEs for $T \ge 3$ that fails decisively. All counterexamples use **strictly distinct positive integer valuations** and **pure (history-dependent) SPNEs**, verified over the entire extensive-form game tree and all continuous prices $p \in \mathbb{R}_{\ge 0}$ in `verify.py`:

| Result | $T$ | $N$ | Concrete Instance $V$ (distinct integers) | SMP-Tie-Free? | Skimming / Static Bounds | Non-Skimming SPNE Revenue | Conjectured $T \ge 3$ Extension Refuted |
|---|---|---|---|---|---|---|---|
| **Thm 1A** | $3$ | $4$ | $(14, 8, 6, 4)$ | No | $\Pi^M = 18,\; \max\text{skim} = \sum p_i = 20$ | **$22 > 20$** (prices $6, 6, 4$) | $T \ge 3$ extension of `Theorem \ref{lemma:2Skim}` & `Lemma \ref{thm:up-prices}` ($\Pi^D \le \sum p_i$) |
| **Thm 1B** | $3$ | $4$ | $(14, 12, 10, 6)$ | No | $\Pi^M = 30,\; \max\text{skim} = \sum p_i = 32$ | **$34 > 32$** (**strictly dec.** $10 > 9 > 6$) | Same, with strictly decreasing equilibrium prices |
| **Thm 2** | $3$ | $5$ (+ family $F_3$) | $(400, 260, 102, 101, 100)$ *(and literal $F_3(3) = (36, 23, 11, 10, 9)$)* | No | $\Pi^M = 520,\; p_1 = 260,\; \Pi^M + p_1 = 780,\; \sum p_i = 660$ | **$820 > 780$**; family $\frac{\Pi^D}{\Pi^M+p_1} \to \mathbf{\frac{4}{3}}$ | $T \ge 3$ non-skimming extension of additive bound $\Pi^D \le \Pi^M + p_1$ |
| **Thm 3A** | $4$ | $6$ (+ family $F_{4a}$) | $(580, 280, 190, 72, 71, 70)$ *(and literal $F_{4a}(3) = (73, 36, 24, 11, 10, 9)$)* | No | $\Pi^M = 580,\; 2\Pi^M = 1160,\; \sum p_i = 1050$ | **$1170 > 1160$**; family $\frac{\Pi^D}{\Pi^M} \to \mathbf{\frac{13}{6}}$ | **$T \ge 4$ non-skimming extension of factor-$2$ bound $\Pi^D \le 2\Pi^M$ & §6** |
| **Thm 3B** | $4$ | $7$ (+ family $F_{4b}$) | $(105, 40, 27, 26, 12, 11, 10)$ *(and literal $F_{4b}(3) = (93, 36, 24, 23, 11, 10, 9)$)* | No | $\Pi^M = 105,\; 2\Pi^M = 210,\; \sum p_i = 197$ | **$213 > 210$**; family $\frac{\Pi^D}{\Pi^M} \to \mathbf{\frac{9}{4} = 2.25}$ | **Stronger refutation of $\Pi^D \le 2\Pi^M$ ($\to 2.25 > 2$)** |
| **Thm 4** | $4$ | $6$ | $(87, 55, 37, 36, 25, 12)$ | **YES (all $63$ subsets)** | $\Pi^M = 144,\; \max\text{skim SPNE} = 148$ | **$159 > 148$** (prices $36, 36, 25, 12$) | **$T \ge 4$ extension of `Theorem \ref{lemma:2Skim}` with ZERO SMP ties anywhere** |

### Economic Mechanism & Scope Remarks

In a skimming SPNE, `Lemma \ref{lem_bound_price}` (line 1097) bounds every consumer $i$'s pre-terminal payment by her suffix static monopoly price $p_i$, because if $i$ is the lowest-valued consumer buying in period $t$, refusing to buy leaves $\{i, i+1, \dots, N\}$. In a **non-skimming** SPNE, a high-valuation consumer $H$ waits while a lower-valuation consumer $u < H$ buys first at price $u > p_{\mathrm{rank}(u)}$. Two forces sustain this:
1. **Inflated unilateral-deviation threat for $u$:** Because $H$ stays in the market, if $u$ refuses to buy, the residual market contains both $H$ and $u$, keeping the residual static monopoly price at $u$ (far above $p_{\mathrm{rank}(u)}$) and deterring $u$ from delaying.
2. **History-dependent continuation selection on $E = V \setminus \{u\}$:** Although Section 2 explicitly allows arbitrary history-dependent SPNEs (and Section 5 line 1611 conjectures the bounds for *"all sub-game perfect Nash equilibria"*), none of the equilibria below is strong-Markov. Each relies on a proper subgame admitting two distinct continuation SPNE prices—either from an exact static-monopoly tie on a proper subset (as permitted in the model and used in Berbeglia–Sloan–Vetta's own §4.1 tightness example, lines 1396–1416) or, in Theorem 4, from a $T = 2$ dynamic-program tie on a proper subset while every nonempty subset has a strictly unique static monopoly price. Whether counterexamples also exist for **all-horizon tie-free (generic)** valuation vectors in an open subset of $\mathbb{R}^N_{>0}$ remains open (see Section 6 for the exact perturbation sensitivity of Theorem 4).

---

## 2. Preliminaries & Auxiliary Lemmas

### 2.1. Section 3 Strong-Markov Fallback SPNEs (`SM_high`, `SM_low`)

For any finite set $V$ of strictly distinct valuations and horizon $T \ge 1$, Section 3 of Berbeglia–Sloan–Vetta (`eq:characterization_prices`, lines 834–838) constructs a strong-Markov skimming SPNE on every nonempty subset $S \subseteq V$ and remaining horizon $\tau \in \{1, \dots, T\}$:
- At $\tau = 1$, buyers buy iff $p \le v_i$, and the seller posts $\mu(S, 1) \in \mathrm{SMP}(S)$, breaking ties consistently to $\max \mathrm{SMP}(S)$ (`SM_high`) or $\min \mathrm{SMP}(S)$ (`SM_low`).
- At $\tau \ge 2$, sorting $S = (s_1 > \dots > s_m)$, the threat price of $s_i$ is $\tau_i(S, \tau) = \mu(S[i:], \tau - 1)$ (where $S[i:] = (s_i, \dots, s_m)$), buyers buy iff $p \le \tau_i(S, \tau)$, and the seller posts the realizable cutoff price $\mu(S, \tau) = \tau_k(S, \tau)$ (with $k = m$ or $\tau_{k+1} < \tau_k$) maximizing $k \cdot \tau_k + \Pi_{\mathrm{SM}}(S[k+1:], \tau - 1)$, breaking ties consistently to the highest price (`SM_high`) or lowest price (`SM_low`).

**Validity of `SM_high` for all $k \ge 3$:** Breaking both static-monopoly and DP ties consistently in favor of the highest price preserves all four Appendix 1 monotonicity lemmas of `arXiv:1409.7979v3`:
- `Lemma \ref{subgame_price_sequence}` ($p_1 \ge p_2$): for strictly distinct valuations, the Appendix 1 proof (`L1633–1641`) yields $a \le b$ regardless of tie-breaking.
- `Lemma \ref{lem:threatmono}` ($\tau_i \ge \tau_j$ for $i \le j$): in Appendix 1 (`L1643–1668`), if $p(j^*(k, t+1)) > p(l)$ and $i < k$, the term $(k - i)(p(j^*) - p(l))$ is strictly positive, so $j^*(k, t+1)$ strictly beats every lower-price cutoff $l$, and breaking equal-revenue ties to the highest price preserves $\tau_i \ge \tau_k$.
- `Lemma \ref{lem:monotone}` and `Lemma \ref{lem:EqPriceDec}`: raising the top valuation only strengthens (weakly) selling to the top consumer relative to selling to $\ge 2$ consumers, so breaking equal-revenue ties to the highest price preserves price monotonicity in the top valuation and non-increasing prices along the equilibrium path, making `SM_high` a valid SPNE on every subset $(S, \tau)$ for every $k \ge 3$.

Moreover, in every concrete instance below, `verify.py` exhaustively verifies that both `SM_high` and `SM_low` are exact SPNEs at all $2^N - 1$ nonempty subsets $S \subseteq V$, all $\tau \in \{1, \dots, T\}$, and all continuous prices $p \in \mathbb{R}_{\ge 0}$. Consequently, whenever a custom period-$t$ profile specifies a non-skimming response at one price $p = \mu^*$ and falls back to `SM_high` at every $p \ne \mu^*$ (and after any unspecified buyer deviation), subgame perfection at all $p \ne \mu^*$ holds automatically, and seller optimality against $p \ne \mu^*$ requires only that on-path revenue be at least $\Pi_{\mathrm{SM}}(S, \tau) \le \sum_i p_i(S)$.

### 2.2. Intermediate-Price Bound for Perturbed Low-Buyer Tiers

In Theorems 2, 3A, and 3B we perturb $k$ identical low buyers of value $d$ into the strictly distinct set $L = (d + k - 1, d + k - 2, \dots, d + 1, d)$. Whenever $A$ is a set of $a \in \{0, 1, 2, 3, 4\}$ consumers all strictly exceeding $d + k - 1$, and $d > a + k - 1$ (which holds for $d = k^2$ and every $k \ge 3$, since $k^2 - k - 3 \ge 3 > 0$, as well as for the scaled concrete instances), every intermediate low price $d + j$ ($1 \le j \le k - 1$) sells to $a + k - j$ buyers and earns
$$(a + k - j)(d + j) \;=\; (a + k)d - j(d - a - k + j) \;<\; (a + k)d.$$
Hence no price in $\{d + 1, \dots, d + k - 1\}$ ever attains $\Pi^M(A \cup L)$; only prices in $A \cup \{d\}$ can be static monopoly prices of $A \cup L$.

### 2.3. Lemma 1 (Revenue Uniqueness for SMP-Tie-Free Two-Period Games)

Call a set $S$ of distinct positive valuations **SMP-tie-free** if $|\mathrm{SMP}(U)| = 1$ for every nonempty $U \subseteq S$, and write $\mathrm{smp}(U)$ for its unique static monopoly price.

> **Lemma 1.** *Let $S = (s_1 > \dots > s_m)$ be SMP-tie-free and $T = 2$. Then every pure $T = 2$ SPNE on $S$ (skimming or non-skimming, Markovian or history-dependent) yields the exact same seller revenue*
> $$\Pi_2^*(S) \;=\; \max_{1 \le k \le m} \bigl(k \cdot \mathrm{smp}(S[k:]) + \Pi^M(S[k+1:])\bigr) \qquad (\Pi^M(\emptyset) := 0).$$

**Proof.** Let $\sigma$ be any pure $T = 2$ SPNE on $S$ earning revenue $R$.

1. **Upper bound ($R \le \Pi_2^*(S)$):** By `Theorem \ref{lemma:2Skim}` (line 1457), there exists a skimming buyer-equilibrium profile at the same Period-1 and Period-2 prices earning the same revenue $R$, with Period-1 buyers $\{s_1, \dots, s_k\}$ ($0 \le k \le m$).
   - If $k = 0$: Period 2 earns $\Pi^M(S) = j^* s_{j^*}$ where $s_{j^*} = \mathrm{smp}(S)$. Since selling to $\{s_2, \dots, s_{j^*}\}$ at price $s_{j^*}$ is feasible in $S[2:]$, we have $\Pi^M(S[2:]) \ge (j^* - 1) s_{j^*}$, hence $R = j^* s_{j^*} \le \mathrm{smp}(S) + \Pi^M(S[2:]) \le \Pi_2^*(S)$.
   - If $k \ge 1$: because $s_k$ buys in Period 1 and deviating leaves $S[k:]$ with unique Period-2 price $\mathrm{smp}(S[k:]) \le s_k$, buyer $s_k$'s incentive compatibility forces $\mu_1 \le \mathrm{smp}(S[k:])$. Thus $R = k\mu_1 + \Pi^M(S[k+1:]) \le k \cdot \mathrm{smp}(S[k:]) + \Pi^M(S[k+1:]) \le \Pi_2^*(S)$.

2. **Lower bound ($R \ge \Pi_2^*(S)$):** Suppose for contradiction $R < \Pi_2^*(S)$. Choose $k^* \in \{1, \dots, m\}$ achieving $\Pi_2^*(S) = k^* p^* + c^* q^*$, where $p^* = \mathrm{smp}(S[k^*:])$, $q^* = \mathrm{smp}(S[k^*+1:])$ (or $0$ if $k^* = m$), and $c^* = |\{v \in S[k^*+1:] : v \ge q^*\}|$. By `Lemma \ref{subgame_price_sequence}`, $p^* \ge q^*$.

   Choose $\varepsilon > 0$ strictly smaller than $\min\bigl(\frac{\Pi_2^*(S) - R}{m},\; \min\{p^* - r : r \in \{\mathrm{smp}(U) : \emptyset \ne U \subseteq S\} \cup \{0\},\; r < p^*\}\bigr)$, and consider the seller deviating in Period 1 to $p = p^* - \varepsilon$. Let $B \subseteq S$ be the buyer Nash equilibrium response under $\sigma$ at $p$, and set $E = S \setminus B$.

   - **Claim: $|B| \ge k^*$.** First, if $E \ne \emptyset$, then $\mathrm{smp}(E) \le p < p^*$; otherwise $w = \max(E) \ge \mathrm{smp}(E) > p$ would strictly gain by buying at $p$ ($w - p > w - \mathrm{smp}(E) \ge 0$). Second, suppose for contradiction $|B| < k^*$, so $|E| \ge m - k^* + 1 = |S[k^*:]|$. Take any $v \in E$ with $v < p^*$, and set
     $$E_+ := \{z \in E : z \ge p^*\},\quad E_{\mathrm{mid}} := \{z \in E : v \le z < p^*\},\quad A_{p^*} := \{z \in S[k^*:] : z \ge p^*\},\quad A_v := \{z \in S[k^*:] : z \ge v\}.$$
     Since every element of $S \setminus S[k^*:] = \{s_1, \dots, s_{k^*-1}\}$ exceeds $s_{k^*} \ge p^*$, we have $\{z \in E : z < p^*\} \subseteq \{z \in S[k^*:] : z < p^*\}$ and $E_{\mathrm{mid}} \subseteq A_v \setminus A_{p^*}$. Therefore
     $$|E_+| \;=\; |E| - |\{z \in E : z < p^*\}| \;\ge\; |S[k^*:]| - |\{z \in S[k^*:] : z < p^*\}| \;=\; |A_{p^*}| \;\ge\; 1,$$
     and $|E_{\mathrm{mid}}| \le |A_v| - |A_{p^*}|$. Let $p' := \min(E_+) \ge p^*$. Because $p^* = \mathrm{smp}(S[k^*:])$ is unique and $v < p^*$ (with $v \in S[k^*:]$), we have $|A_{p^*}| p^* > |A_v| v$. Hence
     $$|E_+|\,p' \;\ge\; |E_+|\,p^* \;=\; |A_{p^*}|\,p^* + (|E_+| - |A_{p^*}|)\,p^* \;>\; |A_v|\,v + (|E_+| - |A_{p^*}|)\,v \;\ge\; (|E_+| + |E_{\mathrm{mid}}|)\,v \;=\; |\{z \in E : z \ge v\}|\,v.$$
     Thus no $v \in E$ with $v < p^*$ can maximize static monopoly revenue on $E$, so $\mathrm{smp}(E) \ge p^*$, contradicting $\mathrm{smp}(E) \le p < p^*$. Therefore $|B| \ge k^*$.

   - **Seller revenue at $p = p^* - \varepsilon$:** Let $r = |B| \ge k^*$ and $C = \{v \in S[k^*+1:] : v \ge q^*\}$ ($|C| = c^*$). Every element of $S[:k^*] \cup C$ is $\ge q^*$, and $|S[:k^*] \cup C| = k^* + c^*$.
     - If $r \le k^* + c^*$, then $|E \cap (S[:k^*] \cup C)| \ge k^* + c^* - r$, so $\Pi^M(E) \ge (k^* + c^* - r) q^*$ and
       $$r(p^* - \varepsilon) + \Pi^M(E) \;\ge\; r p^* + (k^* + c^* - r) q^* - r\varepsilon \;=\; k^* p^* + c^* q^* + (r - k^*)(p^* - q^*) - r\varepsilon \;\ge\; \Pi_2^*(S) - m\varepsilon \;>\; R.$$
     - If $r > k^* + c^*$, then since $p^* \ge q^*$, $r(p^* - \varepsilon) \ge (k^* + c^*) p^* - m\varepsilon \ge k^* p^* + c^* q^* - m\varepsilon = \Pi_2^*(S) - m\varepsilon > R$.

   Either way the seller profitably deviates to $p = p^* - \varepsilon$, contradiction. Hence $R = \Pi_2^*(S)$. $\square$

---

## 3. Theorem 1: Refuting the $T = 3$ Extension of `Theorem \ref{lemma:2Skim}` & `Lemma \ref{thm:up-prices}` ($N = 4$)

> **Theorem 1A.** *For $T = 3$ and $V = (14, 8, 6, 4)$, $\Pi^M = 18$ ($\mathrm{SMP}(V) = \{6\}$ unique), every skimming SPNE earns at most $\sum_{i=1}^4 p_i = 20$ (maximum skimming SPNE revenue $= 20$), yet there exists a pure non-skimming $T = 3$ SPNE earning **$22 > 20$**.*

**Proof.** Let $E_1 = (14, 8, 4)$, $E_2 = (8, 4)$, $E_3 = (8, 6, 4)$. Note $\mathrm{SMP}(E_2) = \{4, 8\}$ ($1 \cdot 8 = 2 \cdot 4 = 8$) and $\mathrm{SMP}(E_3) = \{4, 6\}$ ($2 \cdot 6 = 3 \cdot 4 = 12$). Under `max SMP`, $(p_1, p_2, p_3, p_4) = (6, 6, 4, 4)$, so $\sum p_i = 20$; by `Lemma \ref{thm:up-prices}`, every skimming SPNE earns at most $20$.

Define the strategy profile by the following modes (any unspecified subgame uses `SM_high`):
1. **Final-period tie-breaks ($\tau = 1$):** `T1_high` on $E_2$ posts $8$; `T1_low` on $E_2$ posts $4$; `T1_low` on $E_3$ posts $4$.
2. **Mode `NS2_E1` on $(E_1, 2)$ (rev $= 16$):** Seller posts $\mu_2 = 6$.
   - $p = 6$: $B = \{14, 8\}$ buys ($12$), leaving $(4)$ at $4$ (total $16$). Deviating by $14$ leaves $(14, 4)$ ($\mathrm{smp} = 14 > 6$); deviating by $8$ leaves $E_2$ in `T1_high` ($8 > 6$); buyer $4$ waits to pay $4 < 6$.
   - $p \in (4, 8] \setminus \{6\}$: $B = \{14\}$ buys, leaving $E_2$ in `T1_low` ($4 < p$). Deviating by $14$ leaves $E_1$ (unique $\mathrm{smp} = 8 \ge p$); buyers $8, 4$ wait to pay $4 < p$; seller earns $p + 8 \le 16$.
   - $p > 8$: $B = \emptyset$, leaving $E_1$ (unique $\mathrm{smp} = 8 < p$), seller earns $16$.
   - $p \le 4$: $B = E_1$, seller earns $3p \le 12 < 16$ (any $u$ deviating leaves $(u)$ at $u \ge 4 \ge p$).
3. **Mode `PUN2_V` on $(V, 2)$ (rev $= 18$, buyer $6$ pays $6$):** Seller posts $\mu = 7$.
   - $p > 6$: $B = \emptyset$, leaving $V$ (unique $\mathrm{smp} = 6 < p$, rev $18$, buyer $6$ gets utility $0$).
   - $p \in (4, 6]$: $B = \{14\}$ buys, leaving $E_3$ in `T1_low` ($4 < p$); deviating by $14$ leaves $V$ ($\mathrm{smp} = 6 \ge p$); seller earns $p + 12 \le 18$.
   - $p \le 4$: $B = V$, seller earns $4p \le 16 < 18$.
4. **Root `ROOT` on $(V, 3)$ (rev $= 22$):** Seller posts $\mu_1 = 6$.
   - $p = 6$: $B = \{6\}$ buys ($6$), leaving $E_1$ in `NS2_E1` ($16$), total revenue **$22$**. Buyers $14, 8$ wait to pay $6$ (indifferent); buyer $4$ pays $4 < 6$; buyer $6$ deviating enters `PUN2_V` (utility $0$).
   - $p \ne 6$: `SM_high` on $(V, 3)$ yields seller revenue $\le 20 < 22$. $\square$

> **Theorem 1B (Strictly Decreasing Prices).** *For $T = 3$ and $V = (14, 12, 10, 6)$, $\Pi^M = 30$, $\sum_{i=1}^4 p_i = 32 = \max\text{skim SPNE}$, and there exists a pure non-skimming SPNE with **strictly decreasing equilibrium prices** $(\mu_1, \mu_2, \mu_3) = (10, 9, 6)$ earning **$34 > 32$**.*

**Proof.** Let $E_1 = (14, 12, 6)$ and $E_2 = (12, 6)$ ($\mathrm{SMP}(E_2) = \{6, 12\}$).
- Period 1 ($\mu_1 = 10$): $B_1 = \{10\}$ buys ($10$), leaving $E_1$ in mode `NS2_E1`; off-path $p \ne 10$ uses `SM_high` (rev $\le 32 < 34$). Buyers $14, 12$ strictly prefer waiting to pay $\mu_2 = 9 < 10$; buyer $6$ pays $6$. If buyer $10$ deviates, $(V, 2)$ enters the optimal non-skimming $T = 2$ SPNE `NS2_V`: at $p = 10$, $B = \{14, 10\}$ buys ($20$) leaving $E_2$ in `T1_low` ($6 < 10$, rev $12$), total rev $= 32 = \Pi_2^*(V)$ (off-path $p \ne 10$ uses `SM_high`, rev $\le 32$), giving buyer $10$ utility $0$.
- Period 2 on $(E_1, 2)$ (`NS2_E1`, $\mu_2 = 9$, rev $= 24$): at $p = 9$, $B_2 = \{14, 12\}$ buys ($18$), leaving $(6)$ at $6$; deviating by $12$ enters $E_2$ in `T1_high` ($12 > 9$). At $p \in (6, 12] \setminus \{9\}$, $B = \{14\}$ leaves $E_2$ in `T1_low` ($6 < p$, rev $p + 12 \le 24$); at $p > 12$, $B = \emptyset$ ($\mathrm{smp}(E_1) = 12$, rev $24$); at $p \le 6$, $B = E_1$ (rev $3p \le 18$). Total revenue $= 10 + 18 + 6 = 34 > 32$. $\square$

---

## 4. Theorem 2: Refuting the $T = 3$ Extension of the Additive Bound $\Pi^D \le \Pi^M + p_1$ ($N \ge 5$)

> **Theorem 2.** *For every integer $k \ge 3$, let $d = k^2$, $H = (k+1)d$, $u = \lfloor \frac{k+2}{2} d \rfloor + 1$, and define the $N = k + 2$ strictly distinct valuations*
> $$V_k^{(3)} \;=\; \bigl(H,\; u,\; d+k-1,\; d+k-2,\; \dots,\; d+1,\; d\bigr).$$
> *Then at $T = 3$:*
> 1. *$\mathrm{SMP}(V_k^{(3)}) = \{u\}$ is unique, $\Pi^M = 2u$, $p_1 = u$, $\Pi^M + p_1 = 3u$, and $\sum_{i=1}^N p_i = u + H$.*
> 2. *There is an explicit pure non-skimming $T = 3$ SPNE on $V_k^{(3)}$ earning*
> $$\Pi^D_{\mathrm{NS}} \;=\; 2u + kd \;>\; 3u \;=\; \Pi^M + p_1 \;>\; u + H \;=\; \sum_{i=1}^N p_i,$$
> *with $\lim_{k \to \infty} \Pi^D_{\mathrm{NS}} / (\Pi^M + p_1) = \mathbf{4/3}$ and $\lim_{k \to \infty} \Pi^D_{\mathrm{NS}} / \Pi^M = 2$.*
> *At literal $k = 3$ ($d = 9$), $V_3^{(3)} = (36, 23, 11, 10, 9)$ earns **$73 > 69 = \Pi^M + p_1 > 59 = \sum p_i$**; using the same construction with round scaling ($k = 3, d = 100, u = 260$), $V = (400, 260, 102, 101, 100)$ earns **$820 > 780 = \Pi^M + p_1 > 660 = \sum p_i$**.*

**Proof.** Let $L = (d+k-1, \dots, d)$ and $E_2 = (H, L)$. By §2.2 ($d = k^2 > a + k - 1$ for $a \le 2$), no intermediate price in $\{d+1, \dots, d+k-1\}$ attains $\Pi^M$ on $L$, $E_2$, $(u, L)$, or $V_k^{(3)}$. Checking remaining prices:
- On $L$: $\mathrm{SMP}(L) = \{d\}$ (unique, rev $kd$).
- On $E_2 = (H, L)$: $1 \cdot H = (k+1)d$, so $\mathrm{SMP}(E_2) = \{d, H\}$ is an exact two-way tie with $\Pi^M(E_2) = H$.
- Since $k \ge 3$, $d < \frac{k+2}{2}d < u < (k+1)d = H$, so $2u > (k+2)d > H$. Thus $\mathrm{SMP}(V_k^{(3)}) = \{u\}$ (unique, $\Pi^M = 2u$), and $\mathrm{SMP}((u, L)) = \{d\}$ (unique, rev $(k+1)d = H > u$). Hence $(p_1, p_2, \dots, p_{k+2}) = (u, d, \dots, d)$ and $\sum p_i = u + H$.

**Complete $T = 3$ Strategy Profile (`NS3_E1` on $V_k^{(3)}$):**
1. **Final-period tie-breaks on $(E_2, 1)$:** `T1_high` posts $H$; `T1_low` posts $d$.
2. **Mode `NS2_E2` on $(E_2, 2)$ (rev $= u + kd$):** Seller posts $\mu_2 = u$.
   - $p = u$: $B = \{H\}$ buys ($u$), leaving $L$ (`SM_high`, price $d$, rev $kd$), total revenue $u + kd > (k+1)d = H$. Deviating by $H$ leaves $E_2$ in `T1_high` ($H > u$); buyers in $L$ pay $d < u$.
   - $p > d, p \ne u$: $B = \emptyset$, leaving $E_2$ in `T1_low` ($d < p$, rev $H < u + kd$); every buyer strictly prefers waiting.
   - $p \le d$: $B = E_2$, seller earns $(k+1)p \le H < u + kd$.
3. **Deviation punishment `NS2_dev` on $(V_k^{(3)}, 2)$ (rev $= u + H = \Pi_2^*(V_k^{(3)})$, buyer $u$ pays $u$):**
   - $p = u$: $B = \{u\}$ buys ($u$), leaving $E_2$ in `T1_low` ($d < u$, rev $H$), total $u + H$. Buyer $u$ deviating leaves $V_k^{(3)}$ (unique $\mathrm{smp} = u$); buyers $H$ and $L$ wait to pay $d < u$.
   - $p \ne u$: `SM_high` on $(V_k^{(3)}, 2)$. Notice $\Pi_2^*(V_k^{(3)}) = u + H$: selling to $0$ earns $2u < u + H$; selling to $\{H\}$ at $u$ earns $u + \Pi^M((u, L)) = u + H$; selling to $\ge 2$ sells at $d$ and earns $\le (k+2)d < u + H$.
4. **Root `NS3_E1` on $(V_k^{(3)}, 3)$ (rev $= 2u + kd$):** Seller posts $\mu_1 = u$.
   - $p = u$: $B = \{u\}$ buys ($u$), leaving $E_2$ in `NS2_E2` ($u + kd$), total revenue $2u + kd$. Buyer $H$ waits to pay $u$ (indifferent); $L$ pays $d < u$; buyer $u$ deviating enters `NS2_dev` (utility $0$).
   - $p \ne u$: `SM_high` on $(V_k^{(3)}, 3)$ (§2.1) yields seller revenue $\le \sum p_i = u + H < 2u + kd$.

Finally, $2u + kd - 3u = kd - \lfloor \frac{k+2}{2}d \rfloor - 1 \ge \frac{k-2}{2}d - 1 > 0$ for all $k \ge 3$ ($d = k^2 \ge 9$), and $\frac{2u + kd}{3u} \to \frac{1 + 1}{3/2} = \frac{4}{3}$ while $\frac{2u + kd}{2u} \to 2$. $\square$

---

## 5. Theorem 3: Refuting the $T = 4$ Extension of the Factor-2 Bound $\Pi^D \le 2\Pi^M$ & §6 Open Question

Nesting the $T = 3$ non-skimming engine of Theorem 2 beneath a single top consumer $W = \Pi^M(V)$ breaks even the factor-$2$ bound $\Pi^D \le 2\Pi^M$ (Section 6, line 1620) at $T = 4$.

### 5.1. Theorem 3A (Minimal $N = 6$ Counterexample and Asymptotic Ratio $13/6 > 2$)

> **Theorem 3A.** *For every integer $k \ge 3$, let $d = k^2$, $H = (k+1)d$, $u = \lfloor \frac{2H}{3} \rfloor$, $W = 2H + 1$, and define the $N = k + 3$ strictly distinct valuations*
> $$V_k^{(4a)} \;=\; \bigl(W,\; H,\; u,\; d+k-1,\; \dots,\; d+1,\; d\bigr).$$
> *Then at $T = 4$, $\mathrm{SMP}(V_k^{(4a)}) = \{W\}$ is unique ($\Pi^M = p_1 = W$, $2\Pi^M = 2W$), every skimming SPNE earns at most $\sum p_i = W + u + H$, yet there exists an explicit pure non-skimming $T = 4$ SPNE earning*
> $$\Pi^D_{\mathrm{NS}} \;=\; W + 2u + kd \;>\; 2W \;=\; 2\Pi^M, \qquad \lim_{k \to \infty} \frac{\Pi^D_{\mathrm{NS}}}{\Pi^M} \;=\; \frac{13}{6} \;>\; 2.$$
> *At literal $k = 3$ ($d = 9$), $V_3^{(4a)} = (73, 36, 24, 11, 10, 9)$ earns **$148 > 146 = 2\Pi^M > 133 = \sum p_i$**; with round scaling ($k = 3, d = 70, H = 280, u = 190, W = 580$), $V = (580, 280, 190, 72, 71, 70)$ earns **$1170 > 1160 = 2\Pi^M > 1050 = \sum p_i$**.*

**Proof.** Let $L = (d+k-1, \dots, d)$, $E_1 = (H, u, L)$, and $E_2 = (H, L)$. By §2.2 ($a \le 3$), no intermediate price in $\{d+1, \dots, d+k-1\}$ maximizes static monopoly revenue on $V_k^{(4a)}$, $E_1$, $E_2$, $(u, L)$, or $L$. Checking the remaining prices:
- On $V_k^{(4a)}$: $1 \cdot W = 2H + 1 > \max\bigl(2H,\; 3u,\; (k+3)d\bigr)$ (since $3u \le 2H$ and $(k+3)d = H + 2d < 2H$). Thus $\mathrm{SMP}(V_k^{(4a)}) = \{W\}$ is unique ($\Pi^M = W$).
- On $E_1$: since $k \ge 3$ and $d = k^2 \ge 9$, $2u \ge \frac{4H - 4}{3} = (k+2)d + \frac{(k-2)d - 4}{3} > (k+2)d > H$ and $u < H$, so $\mathrm{SMP}(E_1) = \{u\}$ (unique, rev $2u$), $\mathrm{SMP}(E_2) = \{d, H\}$, and $\mathrm{SMP}((u, L)) = \{d\}$ (rev $H$). Hence $\sum p_i(E_1) = u + H$ and $\sum p_i(V_k^{(4a)}) = W + u + H$.

**Complete $T = 4$ Strategy Profile on $V_k^{(4a)}$:**
- **Period 1 ($\mu_1 = W$):** At $p = W$, $B_1 = \{W\}$ buys ($W$), leaving $(E_1, 3)$ in mode `NS3_E1` of Theorem 2 (which requires only $d < \frac{k+2}{2}d < u < H$), earning total revenue $W + 2u + kd$. Waiting buyers pay $\le u < W$.
- **Deviation of buyer $W$:** Enters $(V_k^{(4a)}, 3)$ in `SM_high` (§2.1). At $\tau = 1$, $\mu(V_k^{(4a)}, 1) = W$. At $\tau = 2$, selling to $\{W\}$ at $W$ earns $W + 2u$, strictly beating selling to $\{W, H\}$ at $u$ ($2u + H < W + 2u$ as $W > H$) or to $\ge 3$ buyers at $d$ ($\le (k+3)d < W + 2u$), so $\mu(V_k^{(4a)}, 2) = W$. At $\tau = 3$, selling to $\{W\}$ at $W$ earns $W + \Pi_{\mathrm{SM}}(E_1, 2) = W + u + H$, strictly beating selling to $\{W, H\}$ at $\mu(E_1, 2) = u$ ($2u + H < W + u + H$ as $W > u$) or to $\ge 3$ buyers at $d$ ($\le (k+3)d < W + u + H$), so $\mu(V_k^{(4a)}, 3) = W$ and buyer $W$ receives utility $0$.
- **Seller deviation ($p \ne W$):** `SM_high` on $(V_k^{(4a)}, 4)$ earns $\le \sum p_i = W + u + H < W + 2u + kd$.

Finally, $\Pi^D_{\mathrm{NS}} - 2\Pi^M = 2u + kd - (2H + 1) = 2u - H - d - 1 \ge \frac{(k-2)d - 7}{3} > 0$ for all $k \ge 3$ ($d = k^2 \ge 9$), and $\Pi^D_{\mathrm{NS}} / \Pi^M \to \frac{2 + 4/3 + 1}{2} = \frac{13}{6}$. $\square$

### 5.2. Theorem 3B (Stronger $N = 7$ Counterexample and Asymptotic Ratio $9/4 = 2.25 > 2$)

> **Theorem 3B.** *For every integer $k \ge 3$, let $d = k^2$, $H = (k+1)d$, $u_2 = \lfloor \frac{k+2}{2} d \rfloor + 1$, $u_1 = u_2 + 1$, $W = \max(2H, 4u_2) + 1$, and define the $N = k + 4$ strictly distinct valuations*
> $$V_k^{(4b)} \;=\; \bigl(W,\; H,\; u_1,\; u_2,\; d+k-1,\; \dots,\; d+1,\; d\bigr).$$
> *Then at $T = 4$, $\mathrm{SMP}(V_k^{(4b)}) = \{W\}$ is unique ($\Pi^M = W$, $2\Pi^M = 2W$), every skimming SPNE earns at most $\sum p_i = W + 2u_2 + H$, yet there exists an explicit pure non-skimming $T = 4$ SPNE earning*
> $$\Pi^D_{\mathrm{NS}} \;=\; W + 3u_2 + kd \;>\; 2W \;=\; 2\Pi^M, \qquad \lim_{k \to \infty} \frac{\Pi^D_{\mathrm{NS}}}{\Pi^M} \;=\; \frac{9}{4} \;=\; 2.25 \;>\; 2.$$
> *At literal $k = 3$ ($d = 9$), $V_3^{(4b)} = (93, 36, 24, 23, 11, 10, 9)$ earns **$189 > 186 = 2\Pi^M > 175 = \sum p_i$**; with round scaling ($k = 3, d = 10, H = 40, u_2 = 26, u_1 = 27, W = 105$), $V = (105, 40, 27, 26, 12, 11, 10)$ earns **$213 > 210 = 2\Pi^M > 197 = \sum p_i$**.*

**Proof.** Let $L = (d+k-1, \dots, d)$, $E_1 = (H, u_1, u_2, L)$, and $E_2 = (H, L)$. By §2.2 ($a \le 4$, $d = k^2 > k + 3$ for all $k \ge 3$), no intermediate price $d + j$ ($1 \le j \le k - 1$) maximizes static monopoly revenue on any subset of the form $A \cup L$. Checking remaining prices:
- Since $4u_2 \ge 2(k+2)d + 2 > 2(k+1)d = 2H$, we have $W = 4u_2 + 1$. Since $u_2 > 2$ and $k \ge 3$, $W > \max\bigl(2H,\; 3u_1,\; 4u_2,\; (k+4)d\bigr)$ (noting $3u_1 = 3u_2 + 3 < 4u_2 + 1$ and $(k+4)d < 2(k+1)d = 2H < W$). Hence $\mathrm{SMP}(V_k^{(4b)}) = \{W\}$ is unique ($\Pi^M = W$).
- On $E_1$: $3u_2 > \max\bigl(H,\; 2u_1,\; (k+3)d\bigr)$, because $3u_2 > \frac{3}{2}(k+2)d = (k+3)d + \frac{k}{2}d > (k+3)d > H$ and $3u_2 - 2u_1 = u_2 - 2 > 0$. Hence $\mathrm{SMP}(E_1) = \{u_2\}$ is unique (rev $3u_2$).
- On $(u_1, u_2, L)$: $2u_2 > (k+2)d$ and $2u_2 > u_1$ (as $u_2 > 1$), so $\mathrm{SMP}((u_1, u_2, L)) = \{u_2\}$ is unique (rev $2u_2$).
- On $(u_2, L)$: $(k+1)d = H > u_2$, so $\mathrm{SMP}((u_2, L)) = \{d\}$ is unique (rev $H$).
- Therefore $\sum p_i(E_1) = 2u_2 + H$ and $\sum p_i(V_k^{(4b)}) = W + 2u_2 + H$.

**Complete $T = 4$ Strategy Profile on $V_k^{(4b)}$:**
- **Period 1 ($\mu_1 = W$):** $B_1 = \{W\}$ buys ($W$), leaving $(E_1, 3)$. Off-path $p \ne W$ uses `SM_high` (rev $\le W + 2u_2 + H < W + 3u_2 + kd$). If $W$ deviates, $(V_k^{(4b)}, 3)$ plays `SM_high`: at $\tau = 2$, selling to $\{W\}$ at $W$ earns $W + 3u_2 > \max\bigl(4u_2,\; 3u_2 + H,\; (k+4)d\bigr)$, so $\mu(V_k^{(4b)}, 2) = W$; at $\tau = 3$, selling to $\{W\}$ at $W$ earns $W + 2u_2 + H > \max\bigl(3u_2 + H,\; (k+4)d\bigr)$, so $\mu(V_k^{(4b)}, 3) = W$ and buyer $W$ gets utility $0$.
- **Period 2 on $(E_1, 3)$ ($\mu_2 = u_2$):** $B_2 = \{u_1, u_2\}$ both buy ($2u_2$), leaving $(E_2, 2)$ in mode `NS2_E2` (from Theorem 2, rev $u_2 + kd$), for revenue $3u_2 + kd > 2u_2 + H = \sum p_i(E_1)$ on $E_1$.
  - If $u_1$ unilaterally deviates (while $u_2$ buys), $(H, u_1, L)$ at $\tau = 2$ enters `NS2_dev_0` ($B = \{u_1\}$ at $u_1$ leaving $E_2$ in `T1_low`, rev $u_1 + H = \Pi_2^*((H, u_1, L))$), giving $u_1$ utility $0 < 1 = u_1 - u_2$.
  - If $u_2$ unilaterally deviates (while $u_1$ buys), $(H, u_2, L)$ at $\tau = 2$ enters `NS2_dev_1` ($B = \{u_2\}$ at $u_2$, rev $u_2 + H = \Pi_2^*((H, u_2, L))$), giving $u_2$ utility $0$.
  - $H$ waits to pay $u_2$ in Period 3; $L$ waits to pay $d < u_2$ in Period 4.
  - Off-path $p \ne u_2$ on $E_1$: `SM_high` earns $\le \sum p_i(E_1) = 2u_2 + H < 3u_2 + kd$.
- **Periods 3–4 on $E_2$ and $L$:** Identical to Theorem 2 (`NS2_E2` at $\mu_3 = u_2$, then $L$ at $\mu_4 = d$).

Finally, $\Pi^D_{\mathrm{NS}} - 2\Pi^M = 3u_2 + kd - (4u_2 + 1) = kd - \lfloor \frac{k+2}{2}d \rfloor - 2 \ge \frac{k-2}{2}d - 2 > 0$ for all $k \ge 3$ ($d = k^2 \ge 9$), and as $k \to \infty$, $u_2/H \to 1/2$, $W/H \to 2$, giving $\Pi^D_{\mathrm{NS}} / \Pi^M \to \frac{2 + 3/2 + 1}{2} = \frac{9}{4}$. $\square$

---

## 6. Theorem 4: Refuting the $T = 4$ Extension of `Theorem \ref{lemma:2Skim}` with ZERO SMP Ties Anywhere

> **Theorem 4 (100% SMP-Tie-Free Counterexample).** *Consider $T = 4$ and $V = (87, 55, 37, 36, 25, 12)$.*
> 1. *Every one of the $2^6 - 1 = 63$ nonempty subsets $U \subseteq V$ has a strictly unique static monopoly price ($|\mathrm{SMP}(U)| = 1$).*
> 2. *Every pure skimming $T = 4$ SPNE on $V$ (Markovian or history-dependent) earns at most **$148$**.*
> 3. *There exists an explicit pure non-skimming $T = 4$ SPNE on $V$ earning **$159 > 148$**.*

**Proof.**
1. **SMP-tie-freeness:** Verified exhaustively over all $63$ nonempty subsets of $V$ in `verify.py`. The suffix static monopoly prices are $(p_1, \dots, p_6) = (36, 36, 25, 25, 25, 12)$.

2. **Upper bound $148$ on all skimming $T = 4$ SPNEs:** Set $V_1 = (55, 37, 36, 25, 12)$ and $V_2 = (37, 36, 25, 12)$.
   - Since $V_1$ is SMP-tie-free, **Lemma 1** shows every $T = 2$ SPNE on $V_1$ earns $\Pi_2^*(V_1) = 112$. Exhaustive check over all $32$ subsets $B \subseteq V_1$ (testing $|B| \cdot \mathrm{hi} + \Pi^M(V_1 \setminus B) \ge 112$ in `verify.py`) confirms that $B = \{55, 37, 36, 25\}$ at price $25$ leaving $(12)$ at $12$ ($4 \cdot 25 + 12 = 112$; note $\Pi^M(V_1) = 108$) is the **unique** $T = 2$ SPNE outcome on $V_1$. Thus **consumer $55$ pays $25$ in every $T = 2$ SPNE on $V_1$**.
   - On $V_2$, $\Pi^M(V_2) = 75$ and $\sum_{i=3}^6 p_i = 87$, so by `Lemma \ref{thm:up-prices}`, every skimming SPNE on $V_2$ earns at most $87$ (and $75$ in $1$ period).
   - Hence in any skimming $T = 3$ SPNE on $V_1$, consumer $55$ pays at most $25$ (if $55$ buys alone in Period 1 of $V_1$, deviating enters $(V_1, 2)$ where $55$ pays $25$; if $55$ buys with any $j \in V_2$, `Lemma \ref{lem_bound_price}` bounds the price by $p_j \le 25$; if nobody buys in Period 1, $(V_1, 2)$ earns $112$). Combining with $V_2$'s bound $87$, every skimming $T = 3$ SPNE on $V_1$ earns at most $25 + 87 = 112$.
   - Now let $\sigma$ be any skimming $T = 4$ SPNE on $V$, and let $t \in \{1, 2, 3, 4\}$ be the first period with a sale, with prefix $B_t = \{v_1, \dots, v_j\}$ buying:
     - $t = 4$: revenue is $\Pi^M(V) = 144 < 148$.
     - $j = 1$ ($t \le 3$): by `Lemma \ref{lem_bound_price}`, $\mu_t \le p_1 = 36$, and $V_1$ with $4 - t \le 3$ periods earns at most $\max(108, 112, 112) = 112$, total $\le 36 + 112 = \mathbf{148}$.
     - $j = 2$ ($B_t = \{87, 55\}$): if $t \in \{1, 2\}$, buyer $55$ deviating enters $(V_1, 4 - t)$ ($2$ or $3$ periods) where $55$ pays $\le 25$, giving revenue $\le 2 \cdot 25 + 87 = 137 < 148$; if $t = 3$, $\mu_3 \le p_2 = 36$ leaves $(V_2, 1)$ ($\Pi^M(V_2) = 75$), giving revenue $\le 2 \cdot 36 + 75 = 147 < 148$.
     - $j \ge 3$ ($t \le 3$): by `Lemma \ref{lem_bound_price}`, $\mu_t \le p_j \le 25$, so revenue $\le 5 \cdot 25 + 12 = 137 < 148$.

3. **Explicit pure non-skimming $T = 4$ SPNE earning $159 > 148$:**
   Let $R = (87, 55, 37, 25, 12)$ and $R_{\mathrm{sub}} = (55, 37, 25, 12)$. Although $R$ is 100% SMP-tie-free, $R$ has a **$T = 2$ dynamic-program tie** with two distinct optimal $T = 2$ SPNEs earning $112$:
   - `SM_high` on $(R, 2)$: $B = \{87\}$ buys at $37$ ($= \mathrm{smp}(R)$), leaving $R_{\mathrm{sub}}$ ($\mathrm{smp} = 25$, rev $75$), total $112$ (**$87$ pays $37$**).
   - `SM_low` on $(R, 2)$: $B = \{87, 55, 37, 25\}$ buys at $25$, leaving $(12)$ at $12$, total $112$ (**every buyer pays $\le 25$**).
   On $(R_{\mathrm{sub}}, 2)$, `SM_high` sells to $\{55, 37, 25\}$ at $25$ and $(12)$ at $12$ (rev $87$, all pay $\le 25$).

   The complete $T = 4$ strategy profile is:
   - **Mode `NS3_R` on $(R, 3)$ (rev $= 123$):** Seller posts $\mu_2 = 36$.
     - $p = 36$: $B = \{87\}$ buys ($36$), leaving $(R_{\mathrm{sub}}, 2)$ in `SM_high` ($87$, all pay $\le 25 < 36$), total $123$. Deviating by $87$ enters $(R, 2)$ in `SM_high` ($87$ pays $37 > 36$).
     - $p > 25, p \ne 36$: $B = \emptyset$, entering $(R, 2)$ in `SM_low` (all pay $\le 25 < p$, rev $112 < 123$).
     - $12 < p \le 25$: $B = \{87, 55, 37, 25\}$ buys, leaving $(12)$ in `SM_high` (rev $4p + 12 \le 112 < 123$; any $u \in B$ deviating leaves $(u, 12)$ with $\mathrm{smp} = u \ge 25 \ge p$; $12$ pays $12 < p$).
     - $p \le 12$: $B = R$, rev $5p \le 60 < 123$.
   - **Mode `NS2_V` on $(V, 2)$ (rev $= 147 = \Pi_2^*(V)$, buyer $36$ pays $36$):** At $p = 36$, $B = \{87, 36\}$ buys ($72$), leaving $R_{\mathrm{sub}}$ ($\mathrm{smp} = 25$, rev $75$), total $147$; deviating by $87$ leaves $R$ ($\mathrm{smp} = 37 > 36$), deviating by $36$ leaves $V_1$ ($\mathrm{smp} = 36$). Off-path $p \ne 36$ uses `SM_high` (rev $\le 147$).
   - **Mode `NS3_V` on $(V, 3)$ (rev $= 148 = \Pi_{\mathrm{SM}}(V, 3)$, buyer $36$ pays $36$):** At $p = 36$, $B = \{36\}$ buys ($36$), leaving $(R, 2)$ in `SM_low` (rev $112$, all pay $\le 25 < 36$), total $148$; deviating by $36$ enters `NS2_V` (utility $0$). Off-path $p \ne 36$ uses `SM_high` (rev $\le 148$).
   - **Root `ROOT` on $(V, 4)$ (rev $= 159$):** Seller posts $\mu_1 = 36$. At $p = 36$, $B = \{36\}$ buys ($36$), leaving $(R, 3)$ in `NS3_R` ($123$), total **$159 > 148$**. Buyer $87$ waits to pay $36$ (indifferent); $55, 37, 25, 12$ pay $\le 25 < 36$; buyer $36$ deviating enters `NS3_V` (utility $0$). Off-path $p \ne 36$ uses `SM_high` on $(V, 4)$ (rev $\le 148 < 159$). $\square$

**Remark on perturbation sensitivity of Theorem 4:** While `CE4` satisfies every assumption of Berbeglia–Sloan–Vetta's model and eliminates all static-monopoly ties, it relies on the $T = 2$ dynamic-program tie on $R = (87, 55, 37, 25, 12)$ (`SM_high`: $37 + 75 = 112$ vs. `SM_low`: $4 \cdot 25 + 12 = 112$). Perturbing $37 \mapsto 37 \pm \varepsilon$ breaks this $T = 2$ tie (`1121` vs. `1120` on scaled $(870, 550, 371, 250, 120)$, killing `SM_low` by Lemma 1; `1119` vs. `1120` on $(870, 550, 369, 250, 120)$, killing `SM_high` by Lemma 1), so this specific construction does not survive generic perturbations that eliminate ties at every horizon $\tau \ge 1$. Whether counterexamples also exist for strictly all-horizon-tie-free (generic) valuations in an open ball of $\mathbb{R}^N_{>0}$ remains open.

---

## 7. Computational Verification

All 12 concrete instances (`CE1A`, `CE1B`, `CE2`, literal `F3(3)`, `F3(4)`, `CE3A`, literal `F4a(3)`, `F4a(4)`, `CE3B`, literal `F4b(3)`, `F4b(4)`, and `CE4` including its $370 \pm 1$ perturbation check) and all closed-form inequalities of the three infinite families ($k \in \{3, 4, 5, 10, 25, 50, 100, 500\}$) are deterministically verified by [`verify.py`](./verify.py) under exact integer / `fractions.Fraction` arithmetic (AST self-checked for zero floats and zero `/` operators; passes `.venv/bin/python -B -W error -u targets/berbeglia-1409.7979-durable-goods-skimming/verify.py` with exit code `0`).
