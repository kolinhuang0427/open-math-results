# Blind Cross-Model R1 Audit (`audit-3`, Pro `auto`)

- **Target:** `fotakis-krysta-ventre-jair11215-submod-payments`
- **Primary source:** D. Fotakis, P. Krysta, & C. Ventre, *The Power of Verification for Greedy Mechanism Design*, *JAIR* **62** (2018), pp. 459–488 (`doi:10.1613/jair.1.11215`), publisher VoR PDF fetched and read verbatim (all 30 pages; `398,323` bytes; SHA-256 `c4077a4a96182e413d611fab8a49fa638780cb066b81a62282c7d69c06bcf2f1`).
- **Audited inputs (blind; no other `notes/` files or prior board chatter read):**
  - `TARGET.md` (`10b843f524351b79ce2836947c5602e4c868425b62c7296380a9289dc6f3427e`)
  - `notes/scout-1-proof.md` (`339a53ed2249a85c684294d5fcbca11d8b0cb0357c61915067aeb572074ee1b5`)
  - `notes/scout-1-verify.py` (`08f79af7ea86f2b3efc310514baa84b3c9a96678fde6059d2dcd4bc1ebcac06d`)
- **Date:** `2026-12-29`

## Verdict: **`R1 FAIL (NEEDS_FIX)`**

- **L15 / Anti-Triviality & Primary-Source Model Fidelity (Core Result):** **PASS.** Theorem 1 and Corollary 2 Items 1–2 are **not** a degenerate or scope-cheating construction; they faithfully satisfy every requirement of *JAIR* 11215 §2.1, §4.2, §5, and §6 and genuinely refute the §6 search-hardness conjecture in the paper's binary-encoded explicit and succinct-circuit models (for integer, rational, and fixed-point domains with bit-length bound $L$).
- **Blocking Defect (`B1`):** `1` factually false complexity claim inside **Corollary 2 Item 3** (`notes/scout-1-proof.md:L121`), which claims `"binary floating-point valuations"` are in `FP` with $O(mL)$ bit-length by setting $L = p + E$ (when standard binary floating-point encodes the exponent $e$ in binary using $w = \lceil \log_2(2E+1) \rceil$ bits, so $E = \Theta(2^w)$ and $\log_2 K = \Theta(2^w)$ are **exponential** in true binary input length $L_{\text{float}} = p + w$).
- **Minor Defects (`N1–N4`):** `4` clean math/exposition/verifier nits (`N1`: vacuous `"(finite or infinite)"` in Theorem 1; `N2`: 1-bit off-by-one `(m+2)L` vs `(m+2)L + 1` on $D'$ in Cor 2 Item 2; `N3`: missing $\delta$ factor in the Theorem 8 check; `N4`: doc/code parameter mismatch `Q=6, C=60` vs actual `Q=5, C=30`, uniform-per-bid denominators, and missing Bellman–Ford $P_i \le \mathrm{SP}(b,0)$ check in `scout-1-verify.py`).
- **Pre-promotion status:** `TARGET.md` remains `status: screened` and no top-level `PROOF.md`/`verify.py` exist yet. Once `B1` and `N1–N4` are patched (surgical fix) and promoted, this is a clean `R2` PASS candidate.

---

## 1. Strict L15 & Primary-Source Model Fidelity Audit (*JAIR* 11215 Verbatim)

Every requirement and potential anti-triviality objection in `#3709` was audited against all 30 pages of the publisher VoR PDF:

| Requirement / Concern | Exact Primary-Source Citation (*JAIR* 11215) | Status under `scout-1`'s $P_i$ |
|---|---|---|
| **Utility sign convention** | Eq. (1), p. 465: $v_i(A_i(v_i, b_{-i})) - P_i(v_i, b_{-i}) \ge v_i(A_i(b)) - P_i(b)$. | **Exact match.** $P_i \le 0$ acts as a subsidy $+|P_i|$ added to utility; **overbidding** to inflate $|P_i|$ is blocked by strong verification (eq. (3), p. 466) because every evaluated subset $S_{<j}$ satisfies $S_{<j} \subseteq S_b = A_i(b, b_{-i})$, forcing $b(S_{<j}) \le a(S_{<j})$. |
| **Negative payments / NPT** | §5.1 p. 481: *"We note that this payment can be negative, i.e., we pay the bidders so that they do not underbid on their allocated set."* §5.1 p. 482 proves strictly negative payment ($\le -1$) is *necessary*; Thm 7 p. 484 ($P_i^\omega$) is everywhere $\le 0$. | **Exact match.** NPT is provably impossible with IR for Algorithm 2; negative payments are explicitly permitted and required by the paper. |
| **Individual rationality (IR) & $P_i = 0$ on $\emptyset$** | §5.1 p. 481 discusses voluntary participation (IR) and sets sink `0` (allocating $\emptyset$) to payment $0$. | **Exact match.** $P_i(b, b_{-i}) \le 0 \implies b(S) - P_i(b, b_{-i}) \ge b(S) \ge 0$ (IR); $S = \emptyset \implies S_{<j} = \emptyset, b(\emptyset) = 0, \mathbf{1}_{e_j \in \emptyset} = 0 \implies P_i = 0$. |
| **Dependence of $P_i$ on $b_i$ (not just $A_i(b)$ & $b_{-i}$)** | Eq. (1) p. 465, p. 467, §5.1 p. 481 ($\mathrm{SP}(b_i, 0)$); **Theorem 8 (p. 485)** proves outcome-only payments fail for $m \ge 3$. | **Exact match.** $P_i$ depends on $b_i$ only via the $m$ prefix values $b_i(S_{<j})$ and $S = A_i(b_i, b_{-i})$, escaping Theorem 8. |
| **Clique consistency** | §4.2 p. 479: every cycle in the declaration graph is a 0-weight clique of declarations with identical $S$ and identical $b(T)$ for all $T \subseteq S$, receiving the same payment. | **Exact match.** Since every $S_{<j} \subseteq S$, all declarations in a clique have identical $S$, identical $b(S_{<j})$, and hence identical $P_i$. |
| **Frugality / payment magnitude bound** | Frugality is discussed ONLY in §1.1 p. 462 and §3.2.2 (for *fixed-priority* single-minded Algorithm 1). §1.1 p. 463, §5 pp. 480–485, and §6 p. 486 impose **no** frugality or magnitude bound: §6 explicitly asks for *any feasible solution* to the declaration-graph LP in polynomial time. | **Exact match in `FP` bit complexity (with honest economic caveat).** Output binary bit-length is $O(mL)$ (polynomial in $m + L$), computed in $O(m^2 L^2)$ bit operations; numerical magnitude $|P_i| = O(K^m)$ is exponential in $m$, which does **not** violate `FP` or §6, and is transparently disclosed in `scout-1-proof.md` §5.2. |
| **Finite / $\delta$-separated domains vs. Thm 6 circuit model** | Abstract p. 459, Prop 1 p. 467, Thm 5 p. 478 restrict to **finite** domains. §5 p. 481 defines explicit binary domains and succinct query domains; **Theorem 6 (pp. 482–483)** uses Galperin–Wigderson binary circuits of size $\mathrm{poly}(k, |\varphi|)$ encoding $D_1$ with rational entries having denominator $\le O(2^k)$ (bit-length $L = O(k)$). | **Exact match for integer/rational/fixed-point binary encodings.** On Theorem 6's SAT domain ($L = O(k)$), $P_1(b_1, b_2)$ computes an exact feasible LP solution in $O(k^2)$ bit ops with **$0$ queries to the SAT circuit $\varphi$** (does not contradict Thm 6 because $P_1(b_1', b_2) = -K^2 \delta < 0$ whether $\varphi$ is SAT or UNSAT). |
| **Tie-breaking (IIA)** | §4.2 p. 478 assumes a *"fixed bid-independent tie-breaking rule"* and implicitly uses IIA in Thm 5's proof (pp. 478–479) and §5.1 p. 481 (`0` is a sink). | **Exact match (sharper than paper).** Clean-room Test 3 below proves a purely set-based (bid-independent) non-IIA rule $f(\{0,1,2\})=1, f(\{1,2\})=2$ breaks both Theorem 1 and *JAIR* 11215 p. 481's `"0 is a sink"` lemma; `scout-1` rightly makes IIA explicit. |

### Honest Model Boundaries (Must Remain Explicit in Final `PROOF.md`)
Theorem 1 / Corollary 2 (once `B1` is fixed) settle *JAIR* 11215 §6 in the paper's binary-encoded explicit and succinct-circuit models for integer, rational, and fixed-point domains of known bit-width $L$. They do **not** settle (in `FP`):
1. **Infinite continuous domains** ($\delta = 0$, e.g. $\mathcal{S}_m \cap [0, B]^{2^m}$ for $m \ge 3$; Thm 7 handles $m = 2$).
2. **Binary floating-point encodings** with binary-encoded $w$-bit exponents (where $E = \Theta(2^w)$ makes $\log_2 K = \Theta(2^w)$ exponential in input length — see `B1` below).
3. **Unbounded black-box domain oracles** where no bit-length bound $L$ (or $(B, \delta)$) on unqueried bids in $D_i$ is given.
4. **Frugal / $\mathrm{poly}(m, B)$-magnitude** payments (since $|P_i| = \Theta(K^m)$ is numerically exponential in $m$).

---

## 2. Line-by-Line Mathematical Verification

### Theorem 1 (`notes/scout-1-proof.md:L36–100`) — **MATHEMATICALLY AIRTIGHT** (modulo `N1`)
- **Definitions & rescaling (`L38–49`, `L67–72`):** $\tilde{B} = \lceil B/\delta \rceil \in \mathbb{Z}_{\ge 0}$, $K = 4\tilde{B} + 3 \ge 3$, $\tilde{x}(T) = x(T)/\delta \in [0, \tilde{B}]$ (note: integrality of $\tilde{x}(T)$ is never needed or assumed), $q_j(x) = 2\tilde{x}(S_{x,<j}) + \mathbf{1}_{e_j \in S_x} \in [0, 2\tilde{B}+1]$. Exact.
- **Part 2 (IR, `L53`):** All summands nonnegative $\implies P_i \le 0 \implies b(S) - P_i \ge b(S) \ge 0$. Exact.
- **Part 3 ($\emptyset$ & LP dominance, `L55–61`):** $S = \emptyset \implies P_i = 0$; telescoping $(\star)$ along any path $b = b^{(0)} \to_V \dots \to_V b^{(t)} = b_0$ to a declaration receiving $\emptyset$ proves $P_i(b, b_{-i}) \le \mathrm{SP}(b, 0)$. Exact.
- **Part 4 (Clique consistency, `L64`):** Valid. (Remark: the proof cites Theorem 5 pp. 478–479, which stated submodularity; inspecting pp. 478–479 confirms Theorem 5's cycle argument uses zero submodularity or monotonicity. Alternatively, Part 4 follows in two lines directly from Part 1's strict inequality $\tilde{P}_i(a) - \tilde{P}_i(b) \le 0$, strict whenever $S_a \neq S_b$ or some $a(S_{<j}) > b(S_{<j})$, summed around any cycle.)
- **Part 1 (Truthfulness, `L67–98`):**
  - Edge cases $m = 0$, $B = 0$ ($K = 3$), $n = 1$ ($S_a = S_b = U$), $A_r = \emptyset$ in Subcase 1b (impossible since $a(\emptyset) = 0 = b(\emptyset)$), and non-monotone normalized valuations in $[0, B]$: all checked and hold without exception.
  - **Case 0 ($S_a = S_b$):** $S_{a,<j} = S_{b,<j} \subseteq S_b \implies \tilde{a}(S_{a,<j}) \ge \tilde{b}(S_{b,<j}) \implies q_j(a) - q_j(b) \ge 0 \implies \tilde{P}_i(a) - \tilde{P}_i(b) \le 0 = \tilde{a}(S_a) - \tilde{a}(S_b)$. Exact.
  - **Case 1 ($S_a \neq S_b$, first differing good $e_r$):**
    - $j < r$: $q_j(a) - q_j(b) = 2(\tilde{a}(S_{a,<j}) - \tilde{b}(S_{b,<j})) \ge 0$.
    - $j = r$, **Subcase 1a ($e_r \in S_a \setminus S_b$):** $A_r = S_{b,<r} \subseteq S_b \implies q_r(a) - q_r(b) = 2(\tilde{a}(A_r) - \tilde{b}(A_r)) + 1 \ge 1$.
    - $j = r$, **Subcase 1b ($e_r \in S_b \setminus S_a$):** Induction on $t = 1, \dots, r-1$ using IIA tie-breaking shows all partial bundles of all bidders coincide right before step $r$. Deterministic bid-independent tie-breaking on the identical tie set $T_{-i} \cup \{i\}$ forces strict marginal inequality $a(A_r \cup \{e_r\}) - a(A_r) < b(A_r \cup \{e_r\}) - b(A_r)$. Since $A_r \cup \{e_r\} \subseteq S_b$, strong verification gives $a(A_r \cup \{e_r\}) \ge b(A_r \cup \{e_r\})$, forcing $a(A_r) > b(A_r)$. By $\delta$-separation, $\tilde{a}(A_r) - \tilde{b}(A_r) \ge 1$, so $q_r(a) - q_r(b) = 2(\tilde{a}(A_r) - \tilde{b}(A_r)) - 1 \ge 1$.
    - $j > r$: $q_j(b) - q_j(a) \le 2\tilde{B} + 1$.
    - Geometric bound (`L92–97`): With $t = m - r \ge 0$ and $K - 1 = 2(2\tilde{B}+1)$,
      $$2(\tilde{P}_i(a) - \tilde{P}_i(b)) \le -2 K^{t+1} + (K^{t+1} - K) = -K^{t+1} - K \le -2K = -8\tilde{B} - 6 < -2\tilde{B},$$
      so $\tilde{P}_i(a) - \tilde{P}_i(b) < -\tilde{B} \le -\tilde{a}(S_b) \le \tilde{a}(S_a) - \tilde{a}(S_b)$ (strict whenever $S_a \neq S_b$, including $t = 0$ and $\tilde{B} = 0$). Exact.

### Corollary 2 (`notes/scout-1-proof.md:L104–123`)
- **Query complexity (`L107–109`):** Algorithm 2 evaluates $b_i(S_{<j})$ and $b_i(S_{<j} \cup \{e_j\})$ at step $j$ (`JAIR 11215`, p. 478, line 3), so computing $P_i$ needs **$0$ domain queries** to $D_i$ and **$0$ extra value queries** beyond running Algorithm 2 once. Exact.
- **Item 1 (Integer valuations, `L111–113`):** $B = 2^L - 1$, $\delta = 1$, $K = 2^{L+2} - 1$. Horner recurrence verified exact for all $m \ge 0, L \ge 0$. Bound $|P| \le (K^{m+1}-K)/2 < K^{m+1} < 2^{(m+1)(L+2)}$ and schoolbook bit complexity $\sum_{j=1}^m O(j L^2) = O(m^2 L^2)$ verified exact.
- **Item 2 (Rational valuations, `L114–119`):** $0 \le p \le 2^L, 1 \le q \le 2^L$, $B = 2^L$, $\delta = 2^{-2L}$, $\tilde{B} = 2^{3L}$, $K = 2^{3L+2} + 3 < 2^{3L+3}$ (all $L \ge 0$). Horner recurrence $N_j/D_j = K (N_{j-1}/D_{j-1}) - (2^{2L+1} p_j/q_j + \mathbf{1}_{e_j \in S})$, $N'/D' = (K N_m)/(2^{2L} D_m) = P_i(b, b_{-i})$ verified algebraically exact. Numerator bound $|N'| = D |\tilde{P}_i(b)| \le 2^{mL} (K^{m+1}-K)/2 < 2^{mL} K^{m+1} < 2^{mL + (m+1)(3L+3)}$ and $O(m^2 L^2)$ bit complexity verified exact. **1-bit off-by-one on $D'$ (`N2`):** see below.
- **Item 3 (Fixed-point / binary floating-point, `L121`):** **FAILS (`B1`)** — see below.

---

## 3. Defects Found

### Blocking Defect

- **`B1` (`notes/scout-1-proof.md:L121`, Corollary 2 Item 3 — False `FP` claim for `"binary floating-point"`):**
  - **Verbatim text:** `3. Fixed-point / binary floating-point valuations s \cdot 2^e (0 \le s < 2^p, |e| \le E, L = p + E): Take B = 2^{p+E}, \delta = 2^{-E}, \tilde{B} = 2^{p+2E}, K = 2^{p+2E+2} + 3; same O(mL) bit-length and O(m^2 L^2) bit complexity.`
  - **Why this is false:** In standard binary floating-point encoding, the exponent $e$ with $|e| \le E$ is represented in **binary** using $w = \lceil \log_2(2E + 1) \rceil$ bits, so the true binary bit-length of a floating-point valuation is $L_{\text{float}} = p + w$ (not $p + E$). Consequently $E = \Theta(2^w)$ is **exponential** in $L_{\text{float}}$, making $\log_2 K = p + 2E + 2 = \Theta(p + 2^w)$ and the output bit-length $\Theta(m \cdot 2^w)$ **exponential** in the input bit-length (NOT in `FP`, and $P_i$ cannot be rounded back to $p$-bit floats without destroying truthfulness across its $\Theta(m \cdot 2^w)$-bit dynamic range).
  - **Required fix:** Restrict Corollary 2 Item 3 strictly to **fixed-point** valuations (e.g., $k \cdot 2^{-b}$ with $0 \le k < 2^{a+b}$, bit-length $L = a + b$, $B = 2^a$, $\delta = 2^{-b}$, $\tilde{B} = 2^L$, $K = 2^{L+2} + 3$; or explicitly unary-exponent $s \cdot 2^e$ with parameter $L = p + E$) and explicitly list **binary floating-point with binary-encoded exponents** in §5 as a representation *not* covered in `FP`.

### Minor Defects (Fix in Same R2 Patch)

- **`N1` (`notes/scout-1-proof.md:L38, L48` — Vacuous `"(finite or infinite)"` in Theorem 1):**
  - Every $\delta$-separated subset $D_i \subseteq [0, B]^{2^U}$ ($\delta > 0$) has at most $\lfloor B/\delta \rfloor + 1$ distinct values per coordinate (ordered distinct values $x_0 < \dots < x_k$ in $[0, B]$ satisfy $k\delta \le x_k - x_0 \le B$), hence $|D_i| \le (\lfloor B/\delta \rfloor + 1)^{2^m - 1} < \infty$. Thus no infinite $\delta$-separated domain exists in $[0, B]^{2^U}$; drop `"(finite or infinite)"` at `L38` (and the redundant `"When D_i is finite"` at `L48`).
- **`N2` (`notes/scout-1-proof.md:L118` — 1-bit off-by-one on $D'$):**
  - Claims $D' = 2^{2L} \prod_{j=1}^m q_j$ `"has bit-length at most (m+2)L"`. For $q_1 = \dots = q_m = 2^L$, $D' = 2^{(m+2)L}$ has exact binary bit-length **$(m+2)L + 1$** (verified for $L \in \{1,2,4,8\}, m \in \{1,2,3,5\}$). Change to `"at most (m+2)L + 1"` (or restrict $1 \le q < 2^L$).
- **`N3` (`notes/scout-1-proof.md:L128` — Missing $\delta$ factor in Theorem 8 sanity check):**
  - Writes `"-K^2 \cdot 2(c(\alpha) - d(\alpha)) term dominates the indicator flip +K^2"`. In unscaled $P_i$ units the indicator flip is $+K^2 \delta$ (for $\varepsilon = 1/10, \delta = 1/30$, $2(c(\alpha) - d(\alpha)) = 2/15 < 1$); write $+K^2 \delta$ (or use rescaled $\tilde{c}(\alpha) - \tilde{d}(\alpha)$).
- **`N4` (`notes/scout-1-proof.md:L155` vs. `notes/scout-1-verify.py:L514–592` — Verifier doc/coverage gaps):**
  - (a) `scout-1-proof.md:L155` states `Q = 6, C = lcm(1..6) = 60`, whereas `scout-1-verify.py:L514–565` actually uses `Q = 5`, denominators `{1, 2, 3, 5}`, `delta_inv = 25`, and `C = 30`.
  - (b) `scout-1-verify.py:L533` enforces `wd == cd` (uniform denominator across all subsets of a single bid), does not cross-check `p_lex_rat_horner` against a direct non-Horner rational sum, and does not explicitly test Part 3's Bellman–Ford dual-LP dominance $P_i(b, b_{-i}) \le \mathrm{SP}(b, 0)$.

---

## 4. Mechanical Verification & Clean-Room Pro Checks

### 4.1 Re-Execution & External AST Audit of `notes/scout-1-verify.py`
Command:
```text
.venv/bin/python -B -W error -u targets/fotakis-krysta-ventre-jair11215-submod-payments/notes/scout-1-verify.py
```
Verbatim stdout (exit `0`, empty stderr):
```text
AST_SELF_AUDIT=PASS nodes=5105 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] | ALG_CHECKS=279 | SEC51_E=3 THM6_E=44 THM8_CYC=-23_E=5 | EX_M2B3=20 EX_M3B1=8 EX_E=1601 | EDGE_CASE_E=139 | RAT_E=38 | ALL_CHECKS_PASSED
```
Independent external AST inspection: `615` lines, `39` `require()` calls (raises `SystemExit`, immune to `-O`), `imports=['ast', 'sys']`, `0` float/complex constants, `0` `/`, `//`, `%`, `**`, shifts, bitwise ops, or `assert` statements, trailing newline present.

### 4.2 Independent Clean-Room Pro Adversarial Suite (`fractions.Fraction` + Exact Bellman–Ford)
Executed independently in `.venv/bin/python -B -W error -u` (seed `20261229`):
```text
TEST1_MIXED_RAT_AND_BF_SP=PASS trials=40 edges=2356
TEST2_DELTA_ABLATION=PASS bad_gain=37/4 ok_margin=11
TEST3_SET_NON_IIA_ABLATION=PASS Sa=0 Sb=2 Pa=0 Pb=-27 cheat_gain=28
```
- **Test 1:** 40 random trials ($m \in \{2,3\}, n \in \{2,3\}, L = 4$, genuinely mixed denominators $q \in [1, 16]$ across subsets of each individual bid) verified exact equivalence between closed-form `Fraction` sum and Corollary 2 Item 2's Horner rational recurrence, truthfulness + strictness for $S_a \neq S_b$, zero negative cycles, and exact Bellman–Ford dual-LP dominance $P_i(b, b_{-i}) \le \mathrm{SP}(b, 0)$ across all `2,356` strong-verification edges.
- **Test 2 ($\delta$-separation necessity):** Submodular monotone $m=2, n=2$ instance $b_2 = (1/2, 15/8, 15/8)$, $a = (1, 11/4, 11/4)$, $b = (3/4, 11/4, 11/4)$, tie `[1, 0]` gives $S_a = \{e_0\}, S_b = \{e_0, e_1\}$, $a \to_V b$; invalid $\delta = 1$ breaks truthfulness (`cheat_gain = 37/4 > 0`), while valid $\delta = 1/4$ restores strict truthfulness (`ok_margin = 11 > 0`).
- **Test 3 (set-based non-IIA tie-breaking necessity):** Submodular monotone $m=2, n=3$ instance $b_1 = (5, 0, 5)$, $b_2 = (5, 5, 5)$, $a_0 = (5, 1, 6)$, $b_0 = (0, 1, 1)$ with purely set-based bid-independent tie-breaker $f(\{0,1,2\}) = 1, f(\{1,2\}) = 2$ gives $S_a = \emptyset, S_b = \{e_1\}$, $a_0 \to_V b_0$, breaking both Theorem 1 (`cheat_gain = 28`) and *JAIR* 11215 p. 481's `"0 is a sink"` lemma.
- **Cor 2 Item 2/3 exact bit-length check:** Confirmed `D'.bit_length() == (m+2)*L + 1` for $q_j = 2^L$ (`N2`) and exponential $\log_2 K = p + 2^w + 2$ for binary floating-point with $w$-bit exponents (`B1`).
