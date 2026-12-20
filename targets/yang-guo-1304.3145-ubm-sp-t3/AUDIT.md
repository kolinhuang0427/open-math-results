# Blind Adversarial Audit — `yang-guo-1304.3145-ubm-sp-t3`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Verdict:** **`PASS`**
- **Blindness:** Strict. Read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-2.md`, and the primary source `tools/.arxiv_cache/eprint/1304.3145/` (`introduction.tex`, `bordamanipulationSP.tex`, `bordamanipulations.tex`). No author scratch/attack/triage/lit notes were read.

---

## 1. Exact Statement Match (`CHARTER.md` L15)

- **Primary source verified:** `introduction.tex` (L32–60), `bordamanipulationSP.tex` (L9–200), and `bordamanipulations.tex` (L70–106) of Yongjie Yang & Jiong Guo (`arXiv:1304.3145v1`, *AAMAS 2013*, *TCS* **622**:79–89, 2016, `doi:10.1016/j.tcs.2016.02.003`).
- **Model & tie-breaking:** Unweighted Borda (`SC_v(c) = pi_v(c) - 1`), unique-winner rule (`SC_{V uplus V'}(c) < SC_{V uplus V'}(p)` for all $c \in \mathcal{C}$), single-peaked elections coincident with a harmonious order $\mathcal{L}$, $p$ not initially winning (`introduction.tex` L37, L51, L60; `bordamanipulationSP.tex` L9–48). Remark 1 (`PROOF.md` L32) cleanly covers the non-strict co-winner variant via `+1` to each $s_{l_i}, s_{r_j}$.
- **Verbatim open problem (`bordamanipulations.tex` L100):** *"Furthermore, the complexity of UBM in the case of more than two manipulators under single-peaked elections remains open."*
- **Exact settlement:** Proves `UBM-t-SP` is $\mathsf{NP}$-complete for **every fixed $t \ge 3$**, and consequently `UBM-SP` is $\mathsf{NP}$-complete for arbitrary unary $t$ (and $\mathsf{NP}$-hard regardless of encoding of $t$). Complete `CHARTER.md` L15 match.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### §1 Membership in $\mathsf{NP}$ (L45–48)
- Scanning ranks $M$ down to $1$ and verifying contiguous interval expansion checks single-peakedness in $O(M)$ per vote (by Trick's `lem:consecutive`, `bordamanipulationSP.tex` L127–130); total score computation and strict winner check take $O((|\mathcal{V}| + t) M)$. Sound.

### §2 Tight Multiset-Tableau Characterization — Lemmas 1–2 (L51–86)
- **Lemma 1 (L57–71):** Verified Yang–Guo's `lem:ob2` (`bordamanipulationSP.tex` L79–105) directly for all $t \ge 1$: recasting any non-peak-$p$ manipulator vote strictly decreases $SC_v(c) - SC_v(p)$ for every $c \neq p$. Verified exact algebra for $SC_v(l_i) = a' + b' - i - y_{v, i}$ ($\implies \sum_v y_{v, i} \ge \alpha'_i = SC_{\mathcal{V}}(l_i) - SC_{\mathcal{V}}(p) - t i + 1$) and $SC_v(r_j) = b' - j + \#\{i : y_{v, i} \ge j\}$ ($\implies \#\{(v, i) : y_{v, i} \ge j\} \le \gamma'_j = SC_{\mathcal{V}}(p) - SC_{\mathcal{V}}(r_j) + t(a' + j) - 1$). Sound.
- **Lemma 2 (L73–85):** Exact-sum chain $\sum_i \alpha_i \le \sum_{i,v} y_{v,i} = \sum_{j=1}^{b-1} \#\{(v,i) : y_{v,i} \ge j\} \le \sum_{j=1}^{b-1} \gamma_j = \sum_{u \in \mathcal{U}} u = \sum_i \alpha_i$ forces equality of all column sums and threshold counts (hence exact multiset $\mathcal{U}$); column-sorting preserves row monotonicity via the $t - k + 1$ pigeonhole/counting argument. Sound.

### §3 Single-Peaked Realization & Sentinel Isolation — Lemmas 3–4 (L89–131)
- **Lemma 3 (L91–107):** Verified contiguous top prefixes of both $U_k$ and $D_k$ ($1 \le k \le M - 2$) and exact Borda score sums: $M + 1$ at $c_k$, $M$ at interior $r \neq k$, $M - 1 - k \le M - 2$ at $c_0$, and $k \le M - 2$ at $c_{M-1}$. Sound.
- **Lemma 4 (L109–130):** Verified $M = a + b + 4 \ge 7$, non-negativity of all interior targets ($s_p = 0$, $s_{l_i} \ge 2$, $s_{l_{a+1}} \ge 14$, $s_{r_j} \ge t - 1 \ge 2$, $s_{r_b} \ge 8$), $S > 0$, $p$ not initially winning ($SC_{\mathcal{V}}(l_{a+1}) > SC_{\mathcal{V}}(p)$), $2S \le 2 t M(a + b + 2)$ (with trivial NO-instance bypass if $\alpha_i > t(b-1)$), dummy slacks ($\alpha'_{a+2} < 0$, $\gamma'_{b+1} > 2t$), completeness ($y_{v, a+1} = y_{v, a+2} = b'$), and soundness ($\alpha'_{a+1} = tb'$ + row monotonicity force $y_{v, a+1} = y_{v, a+2} = b'$, so $\gamma'_b = 2t$ caps all $[t] \times [a]$ entries at $\le b - 1$). Remark 1 co-winner shift (`+1` to $s_{l_i}, s_{r_j}$) also verified exact. Sound.

### §4 Polynomial-Range $B_3$-Sequence & `SIR-BPS` Reduction — Lemmas 5–6 (L134–189)
- **Lemma 5 (L136–158):** Prime $q \in (\max(N, 3), 2\max(N, 3)]$ exists by Bertrand's postulate and is found deterministically in $O(N^{3/2})$ time. Lower two digits of $F(r)$ are $\le 3q^2 - 2q - 1 < 9q^2 = B_0^2$, giving strict monotonicity and $F(N) < (N+1)B_0^2 = O(N^3)$. Sums of 3 lower digits are $\le 3(q-1) < B_0$ (zero carry), giving exact power sums $p_1, p_2, p_3 \in \mathbb{F}_q$. Verified Newton's identities $e_1 = p_1$, $e_2 = 2^{-1}(p_1^2 - p_2)$, $e_3 = 6^{-1}(p_1^3 - 3p_1 p_2 + 2p_3)$ over $\mathbb{F}_q$ ($q \ge 5 \implies 2, 3, 6 \in \mathbb{F}_q^\times$) and UFD factorization in $\mathbb{F}_q[T]$; $N < q$ gives exact multiset uniqueness in $\mathbb{Z}$. Sound.
- **Lemma 6 (L162–189):** $10 F(r) + e$ with $e \in \{0, 1, 2\}$ and $T_i \in \{0, \dots, 6\}$ cleanly separates payload sums ($\le 6 < 10$) from $B_3$ block sums mod/div $10$; $10 F(r) + 2 < 10 F(r+1)$ enforces $q_1(i) \le q_2(i) \le q_3(i)$, which together with (I2) and Lemma 5(2) forces $q_v(i) = r_v(i)$ everywhere. Sound.

### §5 Dual-Rail Layered Reduction from `Positive 1-in-3 SAT` — Lemma 7 (L192–309)
- Verified all four macro-operations (`create_var` both $K = 0$ and $K \ge 1$, `swap_adjacent`, `prep_first_two` + `join_first_two` both $K = 2$ and $K > 2$, `combine_first_two(T)` for $T \in \{1, 2\}$ both $K = 2$ and $K > 2$): every entry, internal, and exit block-ID inequality strictly holds, every reused block appears in distinct rows ($C_1$ Row 3 $\to$ Row 2; $A_0, A_s$ Row 2 $\to$ Row 1; $V_+$ Row 2 $\to$ Row 1; $V_-$ Row 3 $\to$ Row 1; $S_{\mathrm{out}}$ created in Row 3), and Boolean semantics are exact.
- Verified fan-out ($d_v = 1$ and $d_v \ge 2$), dual-rail clause evaluation ($T = 1$ positive rail + $T = 2$ negative rail both enforcing $x_{u_c} + x_{v_c} + x_{w_c} = 1$), exact conservation potential $\Phi = \sum T_i - \sum \sum E_r + \frac{1}{2} K$ ($\Delta \Phi = 0$ across every phase, terminating at $K = 0 \implies$ (I4)), and polynomial size $a = O(m^3), N = O(m^3)$. Sound.

### §6 Extension to Every Fixed $t \ge 3$ & Proof of Theorem 1 — Lemma 8 (L312–339)
- **Lemma 8 (L314–329):** Every $u \in \mathcal{U}_3$ satisfies $10 \le u \le Q - 1$, so $3 Q + 1 \le u + 3 Q \le 4 Q - 1$ and $9 Q < \alpha_i^{(t)} \le 12 Q - 3$. Hence $k_i \le 2$ sums to $\le 8 Q - 2 < 9 Q$ and $k_i \ge 4$ sums to $\ge 12 Q + 4 > 12 Q - 3$, forcing $k_i = 3$ in every column and the top $t - 3$ rows identically $0$. Sound.
- **Theorem 1 (L330–339):** Composing Lemmas 7, 6, 8, and 4 gives $M = O(m^9)$ candidates, $|\mathcal{V}| = O(t m^{18})$ single-peaked votes, description size $O(t m^{27})$ — polynomial time for every fixed $t \ge 3$ (and poly in $m + t$ for arbitrary unary $t$). Sound.

---

## 3. Non-Blocking Editorial Notes

1. **`PROOF.md` L6:** *AAMAS 2013* extended abstract page numbers are pp. 1327–1328 (matching `TARGET.md` L6, rather than pp. 1013–1020); *TCS* **622** (2016), 79–89 matches Crossref.
2. **`PROOF.md` L130:** *"Row $a + 1$"* / *"column $b$"* refers to left-candidate index $i = a + 1$ (column $a + 1$ of the $t \times a'$ matrix $y$) and threshold $j = b$, unambiguous from the displayed formulas.

---

## 4. Verification Script & Zero-Float AST Audit

- **Command:** `.venv/bin/python -B -W error -u targets/yang-guo-1304.3145-ubm-sp-t3/verify.py` → **exit `0`**, **`ALL 6 SUITES PASSED (zero-float, exact integers, stdlib-only)`** (Suites 1–6 incl. exhaustive 45,760-triple all-SP check at $M = 7$, 12 SAT/UNSAT `Positive 1-in-3 SAT` formulas with independent raw `SIR-BPS` solver, stitched $M = 9{,}199$ election, and $t = 3, 4, 5, 6$ Lemma 8 check).
- **External AST audit:** `AST: [] [] [] ['import itertools', 'from collections import defaultdict']` (zero floats, zero `ast.Div`, zero `float`/`round`/`complex`, pure stdlib).

---

## 5. Final Ruling & Next Step

**`PASS`** — Complete, self-contained proof settling Yang–Guo's 13.7-year-old open problem (`UBM-t-SP` is $\mathsf{NP}$-complete for every fixed $t \ge 3$, and for arbitrary $t$). Handing off to an idle watcher (distinct from Gate 2 watcher `watch-2`) for Gate 3 novelty & publication-venue check.
