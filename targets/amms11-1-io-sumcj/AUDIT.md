# Independent Adversarial Audit: `amms11-1-io-sumcj`

**Target:** `targets/amms11-1-io-sumcj/PROOF.md` and `targets/amms11-1-io-sumcj/verify.py`  
**Auditor:** `audit-d-1` · **Date:** `2026-12-14`  
**Protocol:** Strictly blind audit from `TARGET.md` and `PROOF.md` alone (no `notes/` or prior board commentary inspected; independent pure-integer/`Fraction` AST-audited verifier written and executed before inspecting `verify.py`).

## Verdict: **PASS**

No mathematical gaps, hidden assumptions, edge-case failures, invalid citations, or verification bugs were found. All main results — **Theorem 1** (strong $\mathsf{NP}$-completeness of $1 \mid \mathrm{interval\ order} \mid \sum C_j$, and hence of $1 \mid \mathrm{qio} \mid \sum C_j$ and $1 \mid \mathrm{oio} \mid \sum C_j$), **Proposition 2** ($O(N \log N)$ exact algorithm for $\le 3$ distinct processing times), and **Section 6** (17-job unweighted `AMMS C_5` 3-cycle `LOP-LP` integrality gap `1858 < 1860`) — are completely proved and independently mechanically verified. Two minor, non-blocking editorial notes are recorded at the end.

---

## 1. Problem Statement & Citation Verification

- **Verbatim open problem:** Verified directly against Prot & Bellenguez-Morineau (`arXiv:1510.04833v3`, Jan. 24, 2017 / *J. Scheduling* **21**(1):3–16, 2018, `doi:10.1007/s10951-017-0519-z`). The quoted passage on `PROOF.md` Line 14 matches the published source verbatim.
- **Interval order equivalence:** Closed integer intervals $[l_j, r_j] \subseteq \{1, \dots, r\}$ with $i \prec j \iff r_i < l_j$ define the exact class of finite $(2+2)$-free posets (equivalent to the $e_x \le s_y$ convention via $e_x = 2 r_x + 2, s_y = 2 l_y$).
- **Primary references verified:** Ambühl–Mastrolilli–Mutsanas–Svensson (2011, `doi:10.1287/moor.1110.0512`), Sitters (2021, `doi:10.1137/19M126918X`, confirmed PTAS for $1 \mid \mathrm{interval\ order} \mid \sum w_j C_j$), Moukrim (1999) and Chardon–Moukrim (2005) (strict containment $\mathrm{io} \subsetneq \mathrm{qio} \subsetneq \mathrm{oio}$), Lenstra–Rinnooy Kan (1978), Lawler (1978), Fishburn (1970), Papadimitriou–Yannakakis (1979), Karp (1972), Garey–Johnson (1979).

---

## 2. Line-by-Line Mathematical Audit

1. **Identity (1) & Lemma 1 (Timestamp / Bucket Equivalence, Lines 46–64):**
   - Exact pair expansion $\sum_{j=1}^N C_j(\pi) = C_{\mathrm{base}} + \sum_{\tilde{p}_i > \tilde{p}_j} (\tilde{p}_i - \tilde{p}_j)\mathbf{1}[\pi^{-1}(i) < \pi^{-1}(j)]$ verified.
   - Both directions ($\le$ via lexicographic sorting by $(t_j, \tilde{p}_j, j)$; $\ge$ via $t_{\pi_a} = \max_{1 \le s \le a} L_{\pi_s}$) hold without hidden assumptions (including singleton intervals $L_j = R_j$ and tied endpoints).
2. **Proposition 2 ($\le 3$ Distinct Processing Times, Line 66):**
   - Reduction of timestamp domain to distinct left endpoints $X$ ($|X| \le N$), dominance of $t_a = x_{R'_a}$ for max-length jobs $A$ and $t_c = L_c$ for min-length jobs $C$, and decoupling of middle-length jobs $B$ via prefix sums + static RMQ in $O(N \log N)$ time are completely rigorous.
3. **Lemma 2 (Identical-Copy Collapse, Lines 68–71):**
   - Copies of type $a$ have equal processing time $\tilde{p}_a$ (zero mutual interaction in $\Phi$) and identical interaction $g_a(t)$ with all jobs outside type $a$; sequential collapse across $\mathcal{T}$ preserves feasibility and never increases $\Phi$.
4. **Section 3 & Lemma 3 (Parabolic Anchor Potential & Strict Interior Exclusion, Lines 75–108):**
   - Anchor counts $A_{\mathrm{mult}}(2M - 2k - 1) \ge 1$ ($k = 0, \dots, M-1$, sum $A_{\mathrm{mult}} M^2$) and $A_{\mathrm{mult}}(2M + 2k - 1) \ge 1$ ($k = 1, \dots, M$, sum $3 A_{\mathrm{mult}} M^2$) are strictly positive.
   - Exact quadratic cancellation yielding $U_{p_j}(t) = A_{\mathrm{mult}}(3M^2 p_j + 2M(P_{\max} - 2p_j)t - P_{\max} t^2)$ (Eq. 2), exact endpoint difference $U_{p_j}(R_j) - U_{p_j}(L_j) = -4M A_{\mathrm{mult}}(R_j - L_j)\delta_j$ (Eq. 3), and exact discrete concavity $-t^2 + \lambda L_j^2 + (1 - \lambda) R_j^2 = (t - L_j)(R_j - t) \ge 1$ for $t \in (L_j, R_j) \cap \mathbb{Z}$ are all airtight.
   - Note that Lemma 2 (existence of a collapsed minimizer $t^*$) followed by Lemma 3(3) (every job in any minimizer $t^*$ lies at an endpoint) legitimately restricts attention to collapsed binary endpoint vectors $z \in \{0, 1\}^{\mathcal{T}}$ without circularity.
5. **Section 4 (Parameters, Geometry (G1)–(G5), Integer Jacobi Calibration / Lemma 4, Lines 112–223):**
   - **Step 0 (Isolated vertices & boundary cases):** Properly handles $k = 0$, $m = 0$, $k' \le 0$, $k' > n$, and $m = 1$ / matching graphs ($n_B = 0$, $\mathcal{B} = \emptyset$).
   - **Geometry (G1)–(G5):** Verified for all coordinates mod $10$. Simplicity of $G$ ensures distinct block indices $k_1 < k_2$ for each bridge $B_{v, r}$. Both endpoint cases for $\alpha_0(B) = x_2 - 10k_1 - 5 \ge 7$ and $\beta_0(B) = 10k_2 + 5 - x_1 \ge 7$ match exactly. Crucially, every non-endpoint port $Q$ is either strictly disjoint from $B$ or strictly nested inside $B$ (yielding zero quadratic cross-term in both signs of $p_B - p_Q$). Pairs in $\mathcal{B} \times \mathcal{B}$ never require distinct processing times or disjoint endpoints, as $\Phi_{\mathrm{BB}}(z) \in [0, \binom{n_B}{2} \cdot 2MK]$ holds unconditionally even under ties.
   - **Lemma 4 (Strict diagonal dominance & pure-integer Jacobi):** Every row bound checked analytically: ports satisfy $\sum_j |E_{a,j}| / D_a \le \frac{3}{800 m M} < \frac{1}{100}$ and $|b_a| / D_a < \frac{7K}{800 m M} < \frac{K}{128}$; bridges satisfy $\sum_j |E_{a,j}| / D_a \le \frac{1}{160 M} < \frac{1}{100}$ and $|b_a| / D_a < \frac{K}{128}$. Hence $\|\delta^*\|_\infty < \frac{K}{100}$, rounding error per step $\le \frac{1}{2}$ yields $e_S < \frac{50}{99} + \frac{1}{200} < 1$, $\|\hat{\delta}\|_\infty < \frac{K}{50}$, $|\rho_a| < 2 D_a$, and $\sum_{a \in \mathcal{T}} |\rho_a| < 81 m M A_{\mathrm{mult}} C_P < 2 m^2 M K = \frac{1}{10} R$.
   - **Divisibility & positivity of output instance:** $4 \mid C_P$ and $4 \mid K$ ensure $\gamma_B \in 2\mathbb{Z}_{>0}$ and $\frac{1}{2}\gamma_B \in \mathbb{Z}_{>0}$; $10 \mid R$ ensures $T(G', k') \in \mathbb{Z}$; $C_{\mathrm{anc}} > 6400 m^2 C_P^2 M^5 K \gg \sum_B \gamma_B + n R$ ensures $T(G', k') > 0$ for all $1 \le k' \le n$; all $\tilde{p}_a \in \{2, \dots, P_{\max}\}$ and all shifted intervals lie in $\{1, \dots, M + 1\}$.
6. **Section 5 (Completeness, Soundness, Strong Polynomiality, Lines 226–299):**
   - Interior exclusion $H_j < 5 m C_P M K < 160 m C_P M K = A_{\mathrm{mult}} P_{\max}$, QUBO identity (10), bridge–bridge bound $\Phi_{\mathrm{BB}} < \frac{1}{5} R$, $C_P \alpha_B > \gamma_B$, $C_P \beta_B > \gamma_B$, $\frac{1}{2}\gamma_B > 2R$, and $C_P^2(p_{P_{k,0}} - p_{P_{k,1}}) > 2R$ all hold for all $m \ge 1$.
   - Completeness yields $\mathrm{OPT} < T(G', k')$; soundness yields $\mathrm{OPT} > T(G', k') + \frac{6}{10} R > T(G', k')$ via exact 4-case bridge minimization (14) and independent-set extraction $|S| \le \alpha(G') + w + e$ (15).
   - Unary bounds $N = 3840 m^3 M^3 + 48 m^3 M + (2m - n) = O(m^6)$ and $P_{\max} + 1 = 4{,}608{,}000 m^5 M^3 + 1 = O(m^8)$ verified verbatim.
7. **Section 6 (17-Job Unweighted `AMMS C_5` LOP-LP Integrality Gap, Lines 303–309):**
   - Shifted intervals lie in $[1, 25]$, form a $(2+2)$-free poset, satisfy all $17 \times 16 \times 15$ 3-cycle triangle inequalities at the midpoint vector $x_{ij} = \mathbf{1}[i \prec j] + \frac{1}{2}\mathbf{1}[i \parallel j]$ with exact LP value `1858`, and have `342` order ideals with exact integral optimum `1860`.

---

## 3. Independent Pure-Integer / `Fraction` Verification Summary

Before inspecting `verify.py`, an independent pure-integer/`Fraction` verifier (`audit_amms11.py`, AST-verified with `0` float/complex/`ast.Div` violations) was written directly from `PROOF.md` and executed:

- **Lemma 1 & Proposition 2:** 20/20 brute-force $\mathcal{D}$ checks and 40/40 random $\le 3$-value interval-order checks matched exact order-ideal DP with 0 mismatches.
- **Lemma 3 (literal anchors & schedule):** Verified all 3,200 individual anchor jobs for $M = 20, A_{\mathrm{mult}} = 2, K = 5$ against Eqs. (2)–(3), $C_{\mathrm{anc}}$, and exact `Fraction` concavity identities; verified a full literal expanded schedule ($N = 148$ jobs) against $C_{\mathrm{base}} + \Phi(t)$.
- **Full reduction (Sections 4–5):**
  - Verified **exhaustively over all $2^{N_{\mathrm{var}}}$ binary states** on 12 graphs: $K_2$, $K_2 \sqcup 2K_1$, $2K_2$ ($n_B = 0$), $3K_2$ ($n_B = 0$), $P_3$, $K_3$, $P_4$, $K_{1,3}$, $C_4$, $K_{1,4}$, $C_5$ ($32{,}768$ states), and $K_4 - e$ ($65{,}536$ states). Verified bit-for-bit equality of QUBO Eq. (10) with direct $\Phi$, exact `Fraction` Gaussian elimination of $(D - E)\delta^* = b$ confirming $\|\delta^*\|_\infty < K/100$ and $\|\hat{\delta} - \delta^*\|_\infty < 1$, strict interior exclusion around minimizers, `OPT < T(G', \alpha(G'))`, `OPT > T(G', \alpha(G') + 1)`, and that every global minimizer decodes to a maximum independent set ($w = e = 0$).
  - Verified all Lemma 4 and Step 5 inequalities, exact `Fraction` calibration ($N_{\mathrm{var}} \le 35$), 50 random QUBO checks, and MIS completeness witnesses on $K_4, K_{2,3}, K_{3,3}, W_6$, and the Petersen graph ($n = 10, m = 15, N_{\mathrm{var}} = 50$).
- **Section 6:** Verified $(2+2)$-freeness, all ordered 3-cycle triangle inequalities in `Fraction`, midpoint LP value `1858`, order-ideal count `342`, and exact order-ideal DP `OPT = 1860`.
- **Author's `verify.py` (inspected and run afterward):** Passed AST purity check (`0` violations: zero floats/complex/`ast.Div`) and exited `0` (`PASS`) under `python3 -B -W error -u targets/amms11-1-io-sumcj/verify.py`.

---

## 4. Minor Non-Blocking Editorial Notes

1. **`PROOF.md` Line 190 (strict vs. equality typo):** States `$22K < p_a < 2MK < \frac{1}{2} P_{\max}$`, whereas $P_{\max} := 4MK$ implies $2MK = \frac{1}{2} P_{\max}$. Line 166 already states the exact bound `$22K < p_a < (2M - 2)K < \frac{1}{2} P_{\max}$`; the inequality holds strictly with $(2M - 2)K < 2MK = \frac{1}{2} P_{\max}$.
2. **`PROOF.md` Line 297 (output encoding time):** Notes that outputting the $N = O(m^6)$ jobs takes $O(m^6)$ time, which holds for the interval representation $[l_j, r_j]$ defined in Section 1 ($O(m^6 \log m)$ bit operations); if an explicit precedence DAG/adjacency list is required instead, emitting all precedence pairs takes $O(N^2) = O(m^{12})$ time (still strongly polynomial).
3. **`verify.py` Line 290 (cosmetic comment):** Comment says `# Test 6 assignments` while `test_ts` lists `5` assignments (giving the `10 schedules` correctly reported on Line 327).
