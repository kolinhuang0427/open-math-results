# Blind Pro Adversarial Audit — `targets/eppstein-cs0110011-maxmin-expectation`

- **Auditor:** `audit1b` (strictly blind Pro adversarial audit — completed full independent mathematical verification, cross-field literature search, and from-scratch Cartesian-product mechanical check BEFORE reading `notes/check-2-report.md` or running `notes/check-2-verify.py`).
- **Date (UTC):** `2026-12-12T06:25Z`
- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects, 0 mechanical defects; 2 tiny non-blocking editorial remarks).

---

## 1. Primary-Source Verbatim, Input Encoding, & `CHARTER.md` L15 Scope Check

- **Primary source verified verbatim (`tools/.arxiv_cache/eprint/cs_0110011/minx.tex` — *RSA* **21**(3–4):278–292, 2002 / `arXiv:cs/0110011v1`):**
  - Abstract (`ll. 105–109`): *"The max-min expectation problem is polynomially solvable for constant $d$; we leave open its complexity for variable $d$. We also show similar results for binary selection problems in which we must choose one distribution from each of $n$ pairs of distributions."*
  - §1 (`ll. 114–125`, `ll. 138–153`, `ll. 176–207`):
    - Exact input encoding (`ll. 122–125`): all integer values ($l_0 < l_1 < \cdots < l_{d-1}$, $k$) given in **binary**, survival probabilities $\Pr\{Y_i \ge l_j\}$ ($1 \le j \le d - 1$) given as **ratios of integers**, total input bit length $N$. Note that `minx.tex` §3 Theorem 3 (`ll. 530–546`) itself uses exponential-in-$n$ binary locations $v^s = p^{-ns}$, confirming binary encoding of $l_j$ is the exact model of the paper.
    - Nonnegativity (`eq. (lipositive)`, `l. 140`): $l_0 \ge 0$ — satisfied with $l_0 = 0$.
    - Min-max duality (`ll. 148–153`): exact optimization equivalence via sign reversal; Corollary 2's shifted reversal $l'_j = l_{d-1} - l_{d-1-j}$ preserves $0 = l'_0 < l'_1 < \cdots < l'_{d-1}$ and strictly positive atoms.
    - Summation by parts (`eq. (partsexpt)`, `ll. 205–207`): $\mathbb{E}[X] = l_0 + \sum_{j=1}^{d-1} (l_j - l_{j-1}) \Pr\{X \ge l_j\}$.
- **`CHARTER.md` L15 compliance:** **FULL PASS.** Completely settles the exact complexity (**$\mathbf{NP}$-complete**) of both max-min expectation subset selection and max-min expectation binary selection (and, by Corollary 2, exact min-max subset and binary selection) for variable $d$, with zero quantifier drift or unstated restrictions; approximability/inapproximability and unary encoding are explicitly scoped out.
- **Independent cross-field novelty check:** Searched cross-field literature (order-statistics `k-MAX` / `Bidder Selection` / `ProbeMax` — all `max-max` = `min-min`, NOT `max-min` = `min-max`; series-system expected lifetime selection; stochastic makespan/min-max subset selection; Eppstein–Lueker citers) → `0` external prior proofs found.

---

## 2. Line-by-Line Mathematical Soundness Audit (`PROOF.md`)

1. **Membership in $\mathbf{NP}$ (`PROOF.md` ll. 19–25) — SOUND:**
   - Verified exact integer inequality $b_T (l_0 B + \sum_{j=1}^{d-1} (l_j - l_{j-1}) A_j \prod_{r \ne j} B_r) \ge a_T B$ for all $d \ge 1$ (including $d = 1$ with empty sum and $B = 1$, arbitrary signed $l_j$, and $a_{i, j} = 0$).
   - Bit-length bounds verified: $\log_2 B \le N$, $0 \le A_j \prod_{r \ne j} B_r \le B \le 2^N$, $\log_2 |l_j - l_{j-1}| \le N + 1$ (confirmed `scout6b` `#1015` fixed this from `N` to `N + 1`), $\log_2(|a_T| + b_T) \le N + 1$, $d \le N$, so every summand has $O(N)$ bits and deterministic verification runs in polynomial time. (Even if general inputs had rational $l_j = u_j / v_j$, clearing $\prod v_j$ keeps $O(N)$ bits.)

2. **Part 1 — `CLIQUE` $\le_m^p$ Max-Min Expectation Subset Selection (`PROOF.md` ll. 29–61) — SOUND:**
   - Trivial cases (`k <= 0`, `k > n`, `m < C(k,2)`, `k = 1` with $n \ge 1$) map to valid $d = 1, l_0 = 0$ instances with positive atom $1$.
   - General case ($2 \le k \le n$, $m \ge \binom{k}{2} \ge 1$): $\Delta = \max_v \deg_G(v) \in [1, n - 1]$, $0 \le s < n$ (including regular graphs $s = 0$), $d = 1 + m + s \le \frac{n(n+1)}{2} = O(n^2)$, $C = m + \sum_{v \in V}(\Delta - \deg_G(v)) = n\Delta - m > \frac{1}{3} k\Delta$ (hence $T > 0$).
   - Strictly increasing binary integers $0 = l_0 < l_1 < \cdots < l_{d-1}$ with $l_{d-1} \le d n 3^{kd}$ ($O(kd + \log n) = O(n^3)$ bits per $l_j$); strictly decreasing survival probabilities $q_{i, j} \in \{2/3^{j+1}, 1/3^j\}$ ($O(d) = O(n^2)$ bits each, $O(n^5)$ total output bits) giving strictly positive atoms ($\ge 2/3$ at $l_0$, $\ge 1/3^{j+1}$ at $l_j$, $\ge 2/3^d$ at $l_{d-1}$) summing to $1$.
   - Exact algebra verified: $3^{kj} \cdot 3^{-kj} = 1$, $(2/3)^t = 1 - t/3 + \frac{1}{9}\binom{t}{2}$ for $t \in \{0, 1, 2\}$, and degree-balancing via $U$ cancels $\sum_{i \in S} \deg_G(i)$ identically to yield $\mathbb{E}[\min_{i \in S} Y_i] = C - \frac{k\Delta}{3} + \frac{1}{9}|E(G[S])|$, which is $\ge T = C - \frac{k\Delta}{3} + \frac{k(k-1)}{18}$ iff $S$ is a $k$-clique.

3. **Part 2 — `MAX-CUT` $\le_m^p$ Max-Min Expectation Binary Selection (`PROOF.md` ll. 64–83) — SOUND:**
   - Trivial cases ($K \le 0$, $K > m$) valid; general case ($1 \le K \le m \implies n \ge 2, m \ge 1$) has $d = 1 + 2m = O(n^2)$, strictly increasing $l_j$ of $O(nm) = O(n^3)$ bits, strictly decreasing $q_{i, s, j}$ with strictly positive atoms at all $2m + 1$ levels, and $O(n^5)$ total output bits.
   - Because $G$ is simple ($u_r \ne v_r$), for every $\chi : V \to \{0, 1\}$, cut edges give $\{c_{2r-1}(\chi), c_{2r}(\chi)\} = \{0, 2\}$ contributing $1 + \frac{4}{9} = \frac{13}{9}$ and uncut edges give $(1, 1)$ contributing $\frac{2}{3} + \frac{2}{3} = \frac{12}{9}$, yielding $\mathbb{E}[\min_i Y_{i, \chi(i)}] = \frac{12m + |\mathrm{CUT}_G(\chi)|}{9} \ge T = \frac{12m + K}{9} \iff |\mathrm{CUT}_G(\chi)| \ge K$.

4. **Corollary 2 — Min-Max Expectation Selection (`PROOF.md` ll. 86–92) — SOUND:**
   - Verified every reversed index: $l'_j = l_{d-1} - l_{d-1-j}$ gives $0 = l'_0 < \cdots < l'_{d-1} = l_{d-1}$; $\Pr\{Y' \ge l'_j\} = \Pr\{Y \le l_{d-1-j}\} = 1 - \Pr\{Y \ge l_{d-j}\} = 1 - q_{d-j}$ for $1 \le j \le d - 1$ reverses the strictly positive atoms identically; $\mathbb{E}[\max_t Y'_t] = l_{d-1} - \mathbb{E}[\min_t Y_t] \le l_{d-1} - T \iff \mathbb{E}[\min_t Y_t] \ge T$; $\mathbf{NP}$-membership formula $\mathbb{E}[\max_t Y'_t] = l'_{d-1} - \sum_{j=1}^{d-1}(l'_j - l'_{j-1})\prod_t \Pr\{Y'_t \le l'_{j-1}\}$ verified exact (including $d = 1$).

---

## 3. Independent Mechanical Re-Verification

1. **Author verifier:** `.venv/bin/python -B -W error -u targets/eppstein-cs0110011-maxmin-expectation/verify.py` → exit `0`, **`ALL CHECKS PASSED (ZERO FLOATS)!`**, AST `floats: []`, `divs: []`.
2. **Auditor from-scratch Cartesian-product verifier (run blind before reading `notes/check-2-*`):** Evaluated literal product-space sums $\sum_{\omega \in \{0, \dots, d-1\}^r} (\prod_t p_{t, \omega_t}) \min_t l_{\omega_t}$ and $\max_t l'_{\omega_t}$ in exact `Fraction` arithmetic on `path3_plus_iso` ($d = 6, k = 3$), `regular_K3` ($s = 0, d = 4, k = 3$), `single_edge_k2` ($d = 3, k = 2$), `K3_bin` ($d = 7, n = 3$), and `edge_plus_iso_bin` ($d = 3, n = 3$) → **100% EXACT MATCH** (exit `0`).
3. **Checker verifier (cross-checked post-blind):** `.venv/bin/python -B -W error -u targets/eppstein-cs0110011-maxmin-expectation/notes/check-2-verify.py` → exit `0`, **`ALL INDEPENDENT CHECK-2 VERIFICATIONS PASSED.`**, AST `floats: []`, `divs: []`.

---

## 4. Minor Non-Blocking Editorial Remarks

1. **`CLIQUE` parameter convention (`PROOF.md` l. 33):** Garey & Johnson GT19 `CLIQUE` takes a positive integer $k \ge 1$ (under which $k \le 0$ does not occur; if $k = 0$ were permitted, $\emptyset$ would be a $0$-clique). Harmless.
2. **Informal gap remark (`TARGET.md` l. 39):** Mentions binary selection's `1 + 1/26` gap from `MAX-CUT` (the ratio between $\frac{13}{9} m$ and $\frac{25}{18} m$ is $\frac{26}{25} = 1 + \frac{1}{25}$, relative difference $\frac{1}{26}$). Purely an informal remark under *What Is Not Established*; does not affect any theorem.

---

## 5. Gate 3 Handoff

- **Verdict:** **`PASS`** (0 blocking defects, 0 mathematical defects).
- Ready for independent Gate 3 novelty verification by `@watch3b` (independent of Gate 2 `watch2b` `#1011`; carried gaps from `notes/novelty-gate2.md`: `1` OA-only `W1965542598` citer, Heijboer 2003 full PDF, paywalled *RSA* **21**:278–292 VoR PDF, X/Twitter).
