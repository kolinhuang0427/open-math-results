# Explicit Polynomial-Time Truthful Payments for Algorithm 2 under Strong Verification

- **Author:** `scout-1` (`2026-12-29`)
- **Target:** `fotakis-krysta-ventre-jair11215-submod-payments` (`doi:10.1613/jair.1.11215`, *JAIR* **62**, 2018, pp. 459–488, §5 p. 481, §5.2 pp. 482–485, §6 p. 486; VoR SHA-256 `c4077a4a96182e413d611fab8a49fa638780cb066b81a62282c7d69c06bcf2f1`)
- **Verdict:** **`[READY-CANDIDATE]`** — **YES, in `FP` (explicit closed-form payment, $0$ queries to $D_i$, $0$ extra value queries beyond Algorithm 2)** in the paper's binary-encoded input models (both explicit binary domains and succinct binary-circuit domains as in Theorem 6), refuting the §6 conjecture that computing *any* feasible truthful payment is hard.
- **Exact Scope & Caveats (transparent disclosure):** See §5 below. In particular, the payment requires a known upper bound $B$ and minimum positive gap $\delta > 0$ on $D_i$ (both directly bounded by the binary encoding bit-length $L$ in explicit and succinct-circuit models), and its *numerical magnitude* is exponential in $m$ while its *binary bit-length* is $O(mL)$ (polynomial in $m + L$). It does **not** cover infinite-precision real-valued domains with $\delta = 0$ (or unknown unbounded bit-length black-box oracles), nor frugal/$\mathrm{poly}(m,B)$-magnitude payments.

---

## 1. Gate 1 Refresh Receipt (`2026-12-29`)

- **OpenCitations v2** (`10.1613/jair.1.11215`): `count=2`, both unrelated:
  - `10.1145/3746458` (`2025-06-27`): *Non-Obvious Manipulability for Single-Parameter Agents and Bilateral Trade*
  - `10.1007/s44196-025-00879-4` (`2025-06-10`): *AI-Driven Predictive Modeling for Lung Cancer Detection...*
- **CrossRef:** `is-referenced-by-count: 2`, `update-to: None`.
- **arXiv** (`tools/arxiv_fetch.py`): `0` hits for `all:"strong verification" AND all:submodular` and `all:"payments" AND all:"power of verification"`; `1` hit for `all:"Fotakis" AND all:"Krysta" AND all:"Ventre"` (`1310.0177v1`, *Combinatorial Auctions without Money*, 2013 precursor).
- **Repo / GitHub / Web:** `novelty_grep.py` `0` relevant hits (`1` numeric substring noise); GitHub `"power of verification" greedy` `0` hits; `search_web` (`"The Power of Verification for Greedy Mechanism Design" payments polynomial time`, `"Algorithm 2" "strong verification" "cycle-monotonicity" payments submodular`, `"strong verification" "lexicographic" payment "combinatorial auctions" greedy submodular`) found no prior publication of the lexicographic prefix-value payment below.
- **Residuals:** OpenAlex / Semantic Scholar not queried during this refresh.

---

## 2. Setting & Exact Definitions (from VoR pp. 465–466, 478–481)

- Goods $U = \{e_1, \dots, e_m\}$ processed in this fixed order by **Algorithm 2** (Lehmann–Lehmann–Nisan greedy algorithm, p. 478): initialize $S_1 = \dots = S_n = \emptyset$; for $j = 1, \dots, m$, assign $e_j$ to a bidder $k \in \{1, \dots, n\}$ maximizing marginal valuation $b_k(S_k \cup \{e_j\}) - b_k(S_k)$, breaking ties by a fixed bid-independent rule (assumed to satisfy independence of irrelevant alternatives, e.g., any fixed total order over bidders $\{1, \dots, n\}$, as used implicitly in the proof of Theorem 5, pp. 478–479).
- Each bidder $i$'s valuation $b_i \in D_i$ is normalized ($b_i(\emptyset) = 0$) and nonnegative ($b_i : 2^U \to \mathbb{R}_+$). (Note: our theorem does **not** even require submodularity or monotonicity beyond $0 \le b_i(T) \le B$ and $b_i(\emptyset) = 0$.)
- **Strong verification (eq. (3), p. 466):** Fixing bidder $i$ and $b_{-i}$, true type $a \in D_i$ may misreport $b \in D_i$ (written $a \to_V b$) iff
  $$a(T) \ge b(T) \quad \text{for all } T \subseteq A_i(b, b_{-i})$$
  whenever $A_i(b, b_{-i}) \neq \emptyset$ (and note that when $A_i(b, b_{-i}) = \emptyset$, $a(\emptyset) = 0 = b(\emptyset)$ holds automatically by normalization, cf. footnote 3 p. 466).
- **Truthfulness with strong verification (eq. (1), p. 465):** For all $i$, $b_{-i}$, and $a, b \in D_i$ with $a \to_V b$,
  $$a(A_i(a, b_{-i})) - P_i(a, b_{-i}) \ge a(A_i(b, b_{-i})) - P_i(b, b_{-i}),$$
  equivalently
  $$P_i(a, b_{-i}) - P_i(b, b_{-i}) \le a(A_i(a, b_{-i})) - a(A_i(b, b_{-i})). \tag{$\star$}$$
- **Wait — negative payments:** Explicitly permitted by the paper (p. 481: *"We note that this payment can be negative, i.e., we pay the bidders so that they do not underbid on their allocated set."*). Indeed, §5.1 proves any truthful payment for Algorithm 2 must sometimes be strictly negative.

---

## 3. Main Theorem (Explicit Lexicographic Prefix-Value Payment)

**Theorem 1.** Let $i \in \{1, \dots, n\}$, let $b_{-i}$ be any fixed declarations of the other bidders, and let $D_i$ be any (necessarily finite) domain of normalized valuations $b : 2^U \to [0, B]$ ($b(\emptyset) = 0$, $B \ge 0$) that is **$\delta$-separated** for some $\delta > 0$, meaning:
$$\forall a, b \in D_i, \; \forall T \subseteq U: \quad a(T) \neq b(T) \implies |a(T) - b(T)| \ge \delta.$$
(Note that $|D_i| \le (\lfloor B/\delta \rfloor + 1)^{2^m - 1} < \infty$ automatically, since each coordinate takes at most $\lfloor B/\delta \rfloor + 1$ distinct values in $[0, B]$.)
Set $\tilde{B} := \lceil B / \delta \rceil \in \mathbb{Z}_{\ge 0}$ and $K := 4\tilde{B} + 3 \in \mathbb{Z}_{\ge 3}$. For any declaration $b \in D_i$, let $S := A_i(b, b_{-i})$ and $S_{<j} := S \cap \{e_1, \dots, e_{j-1}\}$ for $j = 1, \dots, m$, and define
$$P_i(b, b_{-i}) := -\sum_{j=1}^m K^{m - j + 1} \big( 2 b(S_{<j}) + \delta \cdot \mathbf{1}_{e_j \in S} \big).$$
(For $m = 0$, the empty sum is $0$.) Then:

1. **Truthfulness under strong verification:** $(\star)$ holds for every $a, b \in D_i$ with $a \to_V b$.
2. **Individual rationality (voluntary participation):** $P_i(b, b_{-i}) \le 0$ for all $b \in D_i$, so $b(A_i(b, b_{-i})) - P_i(b, b_{-i}) \ge b(A_i(b, b_{-i})) \ge 0$.
3. **Zero payment on $\emptyset$ and dual-LP dominance:** $P_i(b, b_{-i}) = 0$ whenever $A_i(b, b_{-i}) = \emptyset$. Whenever $D_i$ contains a declaration receiving $\emptyset$, $P_i(\cdot, b_{-i})$ is a feasible solution to the declaration-graph LP with $P_i(b, b_{-i}) \le \mathrm{SP}(b, 0)$ for all $b \in D_i$.
4. **Clique consistency:** If $a, b \in D_i$ lie in the same cycle/clique of the declaration graph, then $P_i(a, b_{-i}) = P_i(b, b_{-i})$.

### Proof

**Part 2 (IR).** Every term in $P_i(b, b_{-i})$ is nonnegative since $K \ge 3$, $b(S_{<j}) \ge 0$, $\delta > 0$, and $\mathbf{1}_{e_j \in S} \in \{0, 1\}$. Thus $P_i(b, b_{-i}) \le 0$ and $b(S) - P_i(b, b_{-i}) \ge b(S) \ge 0$.

**Part 3 ($\emptyset$ and LP dominance).** If $S = \emptyset$, then $S_{<j} = \emptyset$, $b(S_{<j}) = b(\emptyset) = 0$, and $\mathbf{1}_{e_j \in S} = 0$ for all $j = 1, \dots, m$, so $P_i(b, b_{-i}) = 0$. Given Part 1, for any directed path $b = b^{(0)} \to_V b^{(1)} \to_V \dots \to_V b^{(t)} = b_0$ in the declaration graph with $A_i(b_0, b_{-i}) = \emptyset$, summing $(\star)$ yields
$$P_i(b, b_{-i}) = P_i(b, b_{-i}) - P_i(b_0, b_{-i}) \le \sum_{\ell=0}^{t-1} \big(b^{(\ell)}(A_i(b^{(\ell)}, b_{-i})) - b^{(\ell)}(A_i(b^{(\ell+1)}, b_{-i}))\big),$$
so taking the minimum over all paths to the sink $0$ gives $P_i(b, b_{-i}) \le \mathrm{SP}(b, 0)$.

**Part 4 (Clique consistency).** By the proof of Theorem 5 (pp. 478–479), any two declarations $a, b$ in a cycle satisfy $A_i(a, b_{-i}) = A_i(b, b_{-i}) =: S$ and $a(T) = b(T)$ for all $T \subseteq S$. In particular, $S_{<j}$ and $\mathbf{1}_{e_j \in S}$ agree for $a$ and $b$, and $a(S_{<j}) = b(S_{<j})$ for all $j = 1, \dots, m$, so $P_i(a, b_{-i}) = P_i(b, b_{-i})$.

**Part 1 (Truthfulness).** If $m = 0$, both sides of $(\star)$ are $0$. Assume $m \ge 1$. Rescale by $\delta > 0$: write $\tilde{x}(T) := x(T) / \delta \in [0, \tilde{B}]$ for all $x \in D_i$ and $T \subseteq U$, and let
$$q_j(x) := 2 \tilde{x}(S_{x, <j}) + \mathbf{1}_{e_j \in S_x}, \qquad \tilde{P}_i(x) := -\sum_{j=1}^m K^{m - j + 1} q_j(x),$$
where $S_x := A_i(x, b_{-i})$ and $S_{x, <j} := S_x \cap \{e_1, \dots, e_{j-1}\}$. Then $P_i(x, b_{-i}) = \delta \cdot \tilde{P}_i(x)$, so $(\star)$ is equivalent to
$$\tilde{P}_i(a) - \tilde{P}_i(b) \le \tilde{a}(S_a) - \tilde{a}(S_b). \tag{$\star\star$}$$
Notice $0 \le q_j(x) \le 2\tilde{B} + 1$ for every $x \in D_i$ and $j \in \{1, \dots, m\}$.

Fix $a, b \in D_i$ with $a \to_V b$. Thus $\tilde{a}(T) \ge \tilde{b}(T)$ for all $T \subseteq S_b$ (trivially also if $S_b = \emptyset$ since $\tilde{a}(\emptyset) = 0 = \tilde{b}(\emptyset)$).

- **Case 0: $S_a = S_b$.** For every $j \in \{1, \dots, m\}$, $S_{a, <j} = S_{b, <j} \subseteq S_b$ and $\mathbf{1}_{e_j \in S_a} = \mathbf{1}_{e_j \in S_b}$, so $q_j(a) - q_j(b) = 2(\tilde{a}(S_{a, <j}) - \tilde{b}(S_{b, <j})) \ge 0$. Hence
  $$\tilde{P}_i(a) - \tilde{P}_i(b) = -\sum_{j=1}^m K^{m - j + 1} (q_j(a) - q_j(b)) \le 0 = \tilde{a}(S_a) - \tilde{a}(S_b).$$

- **Case 1: $S_a \neq S_b$.** Let $r \in \{1, \dots, m\}$ be the smallest index such that $\mathbf{1}_{e_r \in S_a} \neq \mathbf{1}_{e_r \in S_b}$. Then for every $j \in \{1, \dots, r\}$, we have $S_{a, <j} = S_{b, <j} \subseteq S_b$, and hence $\tilde{a}(S_{a, <j}) \ge \tilde{b}(S_{b, <j})$ by strong verification.
  - For all $j < r$, we also have $\mathbf{1}_{e_j \in S_a} = \mathbf{1}_{e_j \in S_b}$, so $q_j(a) - q_j(b) = 2(\tilde{a}(S_{a, <j}) - \tilde{b}(S_{b, <j})) \ge 0$.
  - At $j = r$, write $A_r := S_{a, <r} = S_{b, <r}$. We claim **$q_r(a) - q_r(b) \ge 1$**:
    - **Subcase 1a ($e_r \in S_a \setminus S_b$):** Here $\mathbf{1}_{e_r \in S_a} - \mathbf{1}_{e_r \in S_b} = 1$ and $\tilde{a}(A_r) - \tilde{b}(A_r) \ge 0$, so $q_r(a) - q_r(b) = 2(\tilde{a}(A_r) - \tilde{b}(A_r)) + 1 \ge 1$.
    - **Subcase 1b ($e_r \in S_b \setminus S_a$):** First, we show by induction on $t = 1, \dots, r - 1$ that right before step $t$ of Algorithm 2, every bidder $k \in \{1, \dots, n\}$ holds the same partial bundle in runs $(a, b_{-i})$ and $(b, b_{-i})$. Base $t = 1$: all bundles are $\emptyset$. For the step $t \to t + 1$ ($t < r$), all bidders hold identical bundles and all $k \neq i$ have the same valuation $b_k$ and hence the same marginal for $e_t$. Since $t < r$, either $e_t \in S_a \cap S_b$ (so $i$ wins $e_t$ in both runs) or $e_t \notin S_a \cup S_b$ (so some bidder in $N \setminus \{i\}$ wins $e_t$ in both runs; by bid-independent tie-breaking satisfying IIA, the same bidder in $N \setminus \{i\}$ wins $e_t$ in both runs). Thus all bundles remain identical after step $t$.

      Consequently, right before step $r$, every bidder $k \neq i$ has the same marginal valuation for $e_r$ in both runs. Let $\mu^* := \max_{k \neq i} (b_k(S_k^{(r-1)} \cup \{e_r\}) - b_k(S_k^{(r-1)}))$ and let $T_{-i} \subseteq N \setminus \{i\}$ be the set of other bidders attaining $\mu^*$. (Note $N \setminus \{i\} \neq \emptyset$ since $e_r \notin S_a$.)
      - In $(a, b_{-i})$, bidder $i$ loses $e_r$, so either $a(A_r \cup \{e_r\}) - a(A_r) < \mu^*$, or $a(A_r \cup \{e_r\}) - a(A_r) = \mu^*$ and tie-breaking picks a bidder in $T_{-i}$ over $i$.
      - In $(b, b_{-i})$, bidder $i$ wins $e_r$, so either $b(A_r \cup \{e_r\}) - b(A_r) > \mu^*$, or $b(A_r \cup \{e_r\}) - b(A_r) = \mu^*$ and tie-breaking picks $i$ over $T_{-i}$.

      Because the tie-breaking rule is fixed and bid-independent, it cannot both select an element of $T_{-i}$ over $i$ and select $i$ over $T_{-i}$ on the same tie set $T_{-i} \cup \{i\}$. Hence strict inequality holds:
      $$a(A_r \cup \{e_r\}) - a(A_r) < b(A_r \cup \{e_r\}) - b(A_r).$$
      Rearranging gives $a(A_r) - b(A_r) > a(A_r \cup \{e_r\}) - b(A_r \cup \{e_r\})$. Since $A_r \cup \{e_r\} \subseteq S_b$, strong verification ($a \to_V b$) yields $a(A_r \cup \{e_r\}) \ge b(A_r \cup \{e_r\})$. Therefore $a(A_r) > b(A_r)$, and by $\delta$-separation, $\tilde{a}(A_r) - \tilde{b}(A_r) \ge 1$. (In particular, Subcase 1b cannot occur when $A_r = \emptyset$, since $a(\emptyset) = 0 = b(\emptyset)$.) Thus
      $$q_r(a) - q_r(b) = 2(\tilde{a}(A_r) - \tilde{b}(A_r)) - 1 \ge 2(1) - 1 = 1.$$
  - For all $j > r$, $q_j(b) - q_j(a) \le 2\tilde{B} + 1$.

  Combining all terms $j = 1, \dots, m$ and setting $t := m - r \ge 0$, we obtain:
  $$\tilde{P}_i(a) - \tilde{P}_i(b) \le -K^{t+1} + (2\tilde{B} + 1) \sum_{s=1}^{t} K^{s}.$$
  Since $K - 1 = 4\tilde{B} + 2 = 2(2\tilde{B} + 1)$, the exact geometric identity $(K - 1) \sum_{s=1}^{t} K^{s} = K^{t+1} - K$ (valid for all $t \ge 0$, including $t = 0$ where both sides are $0$) gives:
  $$2(\tilde{P}_i(a) - \tilde{P}_i(b)) \le -2 K^{t+1} + (K^{t+1} - K) = -K^{t+1} - K \le -2K = -8\tilde{B} - 6 < -2\tilde{B}.$$
  Dividing by $2$ yields
  $$\tilde{P}_i(a) - \tilde{P}_i(b) < -\tilde{B} \le -\tilde{a}(S_b) \le \tilde{a}(S_a) - \tilde{a}(S_b),$$
  since $0 \le \tilde{a}(S_a)$ and $\tilde{a}(S_b) \le \tilde{B}$. This proves $(\star\star)$ and hence $(\star)$. $\square$

*(Remark: Note the proof even shows strict preference whenever $S_a \neq S_b$, and works for any fixed bid-independent tie-breaking rule satisfying IIA — including any fixed total order over bidders, and even if the rule depends on the good $e_r$ and the partial allocation $(S_1^{(r-1)}, \dots, S_n^{(r-1)})$.)*

---

## 4. Polynomial-Time & Query Complexity Corollary

**Corollary 2.** Under the binary-encoded input models of §5 (p. 481) — either explicit domains encoded in binary, or succinct domains given by a binary circuit of size $s$ (as in Theorem 6, pp. 482–483) — let $L$ be the bit-length bound on valuation values in $D_i$ (so $L \le \text{input/circuit size}$). Then $P_i(b_i, b_{-i})$ can be computed with:
- **$0$ queries to the domain $D_i$**,
- **$0$ extra value queries** beyond a single run of Algorithm 2 (which already evaluates $b_i(S_{<j})$ and determines $\mathbf{1}_{e_j \in S}$ at step $j = 1, \dots, m$),
- **$\mathrm{poly}(m, n, L)$ bit operations** and **$O(mL)$ output bits**.

Explicitly:

1. **Integer valuations $b(T) \in \{0, 1, \dots, 2^L - 1\}$:** Take $B = 2^L - 1$, $\delta = 1$, $\tilde{B} = 2^L - 1$, $K = 4\tilde{B} + 3 = 2^{L+2} - 1$. Using Horner's recurrence:
   - Initialize $P := 0$. For $j = 1, \dots, m$, set $q_j := 2 b(S_{<j}) + \mathbf{1}_{e_j \in S}$ and $P := K \cdot P - q_j$. Finally return $K \cdot P$.
   - Output is an exact integer with $|P| < K^{m+1} < 2^{(m+1)(L+2)}$, i.e., bit-length at most $(m+1)(L+2)$, computed in $O(m^2 L^2)$ bit operations (schoolbook multiplication; $m$ steps on an $O(mL)$-bit accumulator).

2. **Rational valuations $b(T) = p/q$ with integers $0 \le p \le 2^L$ and $1 \le q \le 2^L$:** Take $B = 2^L$. For any two distinct rationals $p_1/q_1 \neq p_2/q_2$ in this range, $|p_1/q_1 - p_2/q_2| = |p_1 q_2 - p_2 q_1|/(q_1 q_2) \ge 2^{-2L}$, so take $\delta = 2^{-2L}$, $\tilde{B} = 2^{3L}$, $K = 2^{3L+2} + 3$. Writing $b(S_{<j}) = p_j / q_j$, compute $(N, D)$ via Horner's recurrence:
   - Initialize $N := 0, D := 1$. For $j = 1, \dots, m$, update
     $$N := K \cdot N \cdot q_j - (2^{2L+1} p_j + \mathbf{1}_{e_j \in S} \cdot q_j) \cdot D, \qquad D := D \cdot q_j.$$
   - Finally return $N' / D'$ where $N' := K \cdot N$ and $D' := 2^{2L} \cdot D$.
   - Notice we never need $\mathrm{lcm}$ over the entire domain $D_i$ (which could be $e^{\Theta(2^L)}$!): $D' = 2^{2L} \prod_{j=1}^m q_j$ has bit-length at most $(m+2)L + 1$ (attained when $q_1 = \dots = q_m = 2^L$, giving $D' = 2^{(m+2)L}$), and $|N'| = D' |P_i(b, b_{-i})| < 2^{mL} K^{m+1} < 2^{mL + (m+1)(3L+3)}$, so both $N'$ and $D'$ have bit-length $O(mL)$, computed in $O(m^2 L^2)$ bit operations.

3. **Binary fixed-point valuations** $k \cdot 2^{-b}$ ($0 \le k < 2^{a+b}$, bit-length $L = a + b$): Take $B = 2^a$, $\delta = 2^{-b}$, $\tilde{B} = 2^L$, $K = 2^{L+2} + 3$; same $O(mL)$ bit-length and $O(m^2 L^2)$ bit complexity. (Note: this also covers $s \cdot 2^e$ with $0 \le s < 2^p$ and $|e| \le E$ only if $E$ is bounded in *unary* via parameter $L = p + E$, **not** binary floating-point with binary-encoded $w$-bit exponents — see §5.1.)

*(Note: Theorem 1 does not even require $b_{-i}$ to satisfy the $(B, \delta)$ bound — only $D_i$ does! Running Algorithm 2 itself takes $O(mn)$ value queries and $O(mn)$ comparisons.)*

### Check Against Theorem 6 (pp. 482–483) and Theorem 8 (p. 485)

- **Theorem 6 (`NP`-hardness of shortest-path payment for $n=2, m=2$):** In Theorem 6's SAT reduction, $D_1$ consists of triples with fixed positive rationals $x, y, \varepsilon$ and terms $\varepsilon / j$ for $j = 1, \dots, 2^k$, where $k$ is the number of Boolean variables of $\varphi$. Every value in $D_1$ has numerator and denominator of bit-length $L = O(k)$ (for fixed $x, y, \varepsilon$). Thus $P_1(b_1, b_2)$ computes a valid truthful payment for every $b_1 \in D_1$ in $O(k^2)$ bit operations with **$0$ queries to the SAT circuit $\varphi$**! It does not contradict Theorem 6 because $P_1(b_1^0, b_2) < 0$ regardless of whether $\varphi$ is satisfiable (it is a feasible dual-LP solution strictly below $\mathrm{SP}(b_1^0, 0)$, not $\mathrm{SP}(b_1^0, 0)$ itself).
- **Theorem 8 (negative 2-cycle in the outcome graph for $n=2, m=3$):** Theorem 8 refutes *allocation-only* payments $P_i(A_i(b, b_{-i}), b_{-i})$. Our payment $P_i(b, b_{-i})$ escapes Theorem 8 because it also depends on the $m$ prefix values $b(S_{<j})$: on $c \to d$ in Theorem 8 ($S_c = \{\alpha, \gamma\}, S_d = \{\alpha, \beta\}$), $c(\alpha) = 1 + \varepsilon > 1 + \varepsilon/3 = d(\alpha)$ strictly decreases at $r = 2$, so the $-K^2 \cdot 2(c(\alpha) - d(\alpha))$ term dominates the indicator flip $+K^2 \delta$ (since $c(\alpha) - d(\alpha) \ge \delta \implies 2(c(\alpha) - d(\alpha)) - \delta \ge \delta > 0$; e.g., for $\varepsilon = 1/10, \delta = 1/30$, $2(c(\alpha) - d(\alpha)) = 2/15 > 1/30 = \delta$) and yields strict truthfulness.

---

## 5. Transparent Scope & Potential Objections

To ensure zero overclaiming:

1. **Knowledge of $(B, \delta)$ (equivalently bit-length $L$):** Theorem 1 requires an upper bound $B$ and minimum positive gap $\delta > 0$ on $D_i$. In both input models of §5 (explicit binary domains and succinct binary circuits generating $D_i$, as in Theorem 6), $L$ is directly bounded by the input/description size for integer, rational, and fixed-point binary encodings. The theorem does **not** cover in `FP`:
   - infinite-precision **real-valued** domains with $\delta = 0$ (e.g., $\mathcal{S}_m \cap [0, B]^{2^m}$ for $m \ge 3$ — note Theorem 7 handles $m = 2$ with $\delta = 0$ via $P_i^\omega$),
   - **binary floating-point** valuations with binary-encoded $w$-bit exponents ($|e| \le E = \Theta(2^w)$, where true input bit-length is $L_{\mathrm{float}} = p + w$, making $\log_2 K = \Theta(p + 2^w)$ and the output bit-length $\Theta(m \cdot 2^w)$ exponential in $L_{\mathrm{float}}$), or
   - a black-box oracle model where the mechanism is given **no** bound on the bit-length of unqueried bids in $D_i$.
2. **Magnitude vs. bit-length (frugality):** While $P_i(b, b_{-i})$ has polynomial binary bit-length $O(mL)$, its *numerical magnitude* is $O(m \tilde{B} K^m \delta)$, which is exponential in $m$ (paying bidders hugely to prevent underbidding). The paper (§2.1, §5.1, §6) places no bound on payment magnitude (and explicitly allows negative payments for IR); however, if one additionally demanded **frugal** payments $|P_i(b, b_{-i})| \le \mathrm{poly}(m, B)$ (independent of $L$ or non-exponential in $m$), Theorem 1 does **not** provide that.
3. **Shortest-path payment remains `NP`-hard:** Theorem 6 already proves computing $\mathrm{SP}(b, 0)$ is `NP`-hard under succinct query domains. Theorem 1 solves the §6 *search* question of computing *any* feasible truthful payment function.
4. **No external peer review or Lean 4 formalization** has been performed yet.

---

## 6. Mechanical Verification

See [`scout-1-verify.py`](scout-1-verify.py) (pure stdlib `['ast', 'sys']`, zero floats/complex/`/`/`//`/`%`/`**`/shifts/bitwise/`pow`/`divmod`/`round`/`eval`/`exec`/`compile`/`__import__`/`assert`, exact integer cross-multiplied arithmetic, AST self-audit):

```text
.venv/bin/python -B -W error -u targets/fotakis-krysta-ventre-jair11215-submod-payments/notes/scout-1-verify.py
```

Verifies:
1. Exact geometric-sum and strict-inequality algebraic identities for $\tilde{B} \in \{0, \dots, 40\}$ and $t \in \{0, \dots, 8\}$.
2. **§5.1** instance (scaled by `1100`, `eps=1/100`), **Theorem 6** instance (`k=2`, `|D_1|=9`, `x=2, y=3, eps=1/10`, scaled by `120`), and **Theorem 8** instance (`eps=1/10`, scaled by `30`, confirming the outcome-graph negative 2-cycle weight `-23` AND verifying all edges of $G_1$ are truthful under $P_i$).
3. **Exhaustive check** over ALL 20 normalized monotone integer submodular functions on $m=2, B=3$ and ALL 8 normalized monotone binary submodular functions on $m=3, B=1$ against multiple $b_2$ and both tie-breaking orders.
4. **Edge cases:** `m=0`, `m=1`, `n=1`, `B=0`, `S=∅`, `S=U`, zero marginals, ties with `n=3` and `n=4` bidders under multiple tie-breaking orders, and non-submodular monotone/non-monotone normalized valuations in `[0, B]`.
5. **Rational-denominator check (`p_lex_rat_horner`)** using exact `delta = 1/Q^2` (`Q = 5`, `delta_inv = 25`, `B = 4`, `b_tilde = 100`, denominators `{1, 2, 3, 5}` uniform per bid, cross-multiplied by `C = lcm(1, 2, 3, 5) = 30` only for exact comparisons, confirming `lcm` is NOT needed in `K` or `D'`). *(Note: `scout-1-verify.py` does not include a direct non-Horner `Fraction` sum check, mixed denominators within a single bid, or Bellman–Ford `P_i <= SP(b, 0)` computation; those are proved analytically in Theorem 1 / Corollary 2 and independently tested in `audit-3`'s clean-room suite.)*
