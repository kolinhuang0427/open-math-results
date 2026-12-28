# Blind Independent Audit (R2): `chen-hu-liu-jair5100-hybrid-online-sched`

- **Auditor:** `@audit-1` (independent blind Pro audit; `notes/` not read prior to forming verdict)
- **Date:** 2026-12-28
- **Target:** X. Chen, X. Hu, T.-Y. Liu, W. Ma, T. Qin, P. Tang, C. Wang, and B. Zheng, *Efficient Mechanism Design for Online Scheduling*, *Journal of Artificial Intelligence Research* **56** (2016), pp. 429–461 (`doi:10.1613/jair.5100`), §1.1 (pp. 430–431, Footnote 3), §3.1–§3.2 (pp. 441–444), §4.3 (p. 454), and §5 (p. 454).
- **Verdict:** **PASS (R2 — all 3 R1 defects and all 5 minor nits cleanly closed)**
- **Verification label:** `"written proof, internally audited"`

---

## 1. Audited Artifacts & Primary Source Verification

- **Verified target files (exact SHA-256):**
  - `targets/chen-hu-liu-jair5100-hybrid-online-sched/TARGET.md`: `47c2ad23f792cc5eb5bb87fbd65eeed74f663c21c3576fd196607f60a8feac68`
  - `targets/chen-hu-liu-jair5100-hybrid-online-sched/PROOF.md`: `e884c82f6efda49523ef4997f1cd3a7b779091387e4067525a28f4b30fead78c`
  - `targets/chen-hu-liu-jair5100-hybrid-online-sched/verify.py`: `31d614aac8295cf3c6aa22190f519c42c0e0785d5d07367c67bcb1745d919675`
- **Primary VoR PDF verified independently:** Downloaded from `https://www.jair.org/index.php/jair/article/download/11014/26175` (33 pp., printed pp. 429–461, exact SHA-256 `37165a0bbdccd8965467fc415d0a182737fb144a8ed4cb4b4ceb6fa3c0f37d2d`).
  - Checked verbatim: p. 429 copyright notice (`©2016 AI Access Foundation. All rights reserved.`), §1.1 (pp. 430–431, Footnote 3), §2 (Theorem 2.4 p. 435; Theorem 2.5 p. 439), §3.1–§3.2 (pp. 441–444, Algorithm 2 $\Gamma_1$, Theorem 3.1, Lemma 3.2, Observation 3.3(1)), §4.3 (Corollary 4.15 p. 454), §5 (*Conclusion and Future Work*, p. 454 verbatim open problem matches `TARGET.md` L24–25 character for character), Appendix A (p. 455 Algorithms 3–4).
- **Secondary related-work PDF verified:** Azar et al. (*EC 2015*, `arXiv:1507.00773`, pp. 7–10) — Theorem 3.5 (p. 9, $s > 1$) and §4 (p. 10, $s > 4$, simulator/EDF wrapper) match `PROOF.md` §6 and `TARGET.md` L38 accurately.

---

## 2. R1 Defect & Nit Closure Verification

All items raised in R1 (`#915`) were verified line-by-line against `PROOF.md` (`e884c82f...`), `TARGET.md` (`47c2ad23...`), and `verify.py` (`31d614aa...`):
1. **R1 Defect 1 (`PROOF.md` §1 L17–19 vs §2 L26 & §8 Caveat 1 — completion semantics & Footnote 3):** **CLOSED.** §1 now clearly separates *offline / checkpoint-preserving capability* (used in $\mathrm{OPT}_{\mathrm{hybrid}}$) from *mechanism-controlled execution and output delivery* (discarding incomplete preempted runs and withholding completed jobs until $\hat d_j$, accurately attributing only output-withholding to Footnote 3, p. 431), and §8 Caveat 1 explicitly records the 3-job counterexample (`j=(0,5,2,1000,r), h1=(1,2,1,300,nr), h2=(3,4,1,300,nr)`) showing IC fails under strict allocation-only partial-run accumulation. `TARGET.md` Scope #1 matches accurately.
2. **R1 Defect 2 (`PROOF.md` L42 & `TARGET.md` L33 — runtime bound):** **CLOSED.** Updated consistently to **$O(|J|^2 \log^2 |J|)$** via binary search over the $\le 2|J|$ sorted thresholds using bucket monotonicity (Claims 1–2) with $O(|J| \log |J|)$ per event-driven simulation (and $O(|J|^3 \log |J|)$ for naive linear scan).
3. **R1 Defect 3 (`TARGET.md` L57 & `PROOF.md` L169 — Theorem 2.5 page citation):** **CLOSED.** Both now cite `p. 439`.
4. **All 5 R1 Minor Nits:** **CLOSED.**
   - `PROOF.md` L93 (Theorem 2 Case A): updated to `$x(t) \preceq j$` (explicitly allowing $x(t) = j$ on preempted runs $g_i$).
   - `PROOF.md` L56 (Claim 2 `(\Leftarrow)`): updated to `$t_c := a + l' - e_j(a) \le a + l' \le d'$` handling $0 \le e_j(a) < l'$.
   - `PROOF.md` L58 & L62 (Theorem 1 degenerate misreport $\hat d_j - \hat r_j < \hat l_j$): explicitly sets $b^* = +\infty$ ($q_j = 0, p_j = 0$) before invoking Claim 2.
   - `PROOF.md` L126 (Theorem 3): explicitly identifies $t^a = 3$, $P_1 = [2, 3]$ with right-continuous $x(3) = j_1$, and $j_1 \in \mathcal{I} \cap \mathcal{J}$ violating both Lemma 3.2(1) and Observation 3.3(1).
   - `PROOF.md` L135 & `verify.py` L284–286 (Theorem 4 Corollary 4.15 $\beta_{\mathrm{norm}} = 1/2$): explicit squared-score check added in `PROOF.md` and verified in exact pure integers in `verify.py`.

---

## 3. Section-by-Section Mathematical Soundness Summary

- **§2–§3 Mechanism $\Gamma_{\mathrm{bucket}}$ & Theorem 1 (IC/IR):** Static bucket $b(j) = \lfloor \log_2(\hat v_j / \hat l_j) \rfloor$, lexicographic static total order $\prec$ (`-b, \hat r, ID`), Claim 1 (prefix monotonicity), Claim 2 (gap characterization), upward-closure of winning buckets, $p_j(r', d', l') = l' \cdot 2^{b^*(r', d', l')}$, and monotonicity under valid misreports $(\hat r_j \ge r_j, \hat d_j \le d_j, \hat l_j \ge l_j, \hat v_j > 0, \hat m_j \in \{\mathsf{nr}, \mathsf{r}\})$ — verified completely sound under mechanism-controlled restart execution + output withholding.
- **§4 Theorem 2 (`(4\kappa + 3)`-competitiveness against $\mathrm{OPT}_{\mathrm{hybrid}}$):** Claim 3 (single busy suffix $[t_b, t_f)$ in each $I_f$ with strictly increasing buckets $b(g_1) < \dots < b(g_s) < b(f)$ and preempted run lengths $< l_{g_i} \le \kappa l_{\min}$), disjointness of Case A + Subcase B1 charges on $[t_b, t_f)$ and Subcase B2 charges on $[t_f, t_f + \kappa l_{\min})$, geometric sum bound $(2 + 2\kappa) v_f$, total $(1 + 2 + 2\kappa + 2\kappa) v_f = (4\kappa + 3) v_f$, and $\alpha > 1$ base optimality remark — verified completely sound.
- **§5 Theorems 3 & 4 (Refutations of $\Gamma_1$):** Both explicit finite counterexamples verified analytically and by exact continuous-time rational simulation (pure-restart $\kappa = 3, \beta = 3/4$ refuting Theorem 3.1 / Lemma 3.2(1) / Observation 3.3(1); hybrid mode-aware $\kappa = 1$ at both $\beta = 1/2$ and Corollary 4.15's $\beta_{\mathrm{norm}} = 1/2$).

---

## 4. Exact Verification Command & Raw Output

1. **Author's `verify.py` (re-verified in R2):**
   - Command: `.venv/bin/python -B -W error -u targets/chen-hu-liu-jair5100-hybrid-online-sched/verify.py`
   - Exit status: `0`
   - Raw stdout:
     ```text
     AST_SELF_AUDIT=PASS nodes=4307 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | COR415_OK=True DISGUISE_P1=12 PURE_RESTART_REFUTED=True HYBRID_GAMMA1_REFUTED=True | B_CHECKS=400 IC_TESTS=130 PAY_TESTS=2002 CHARGE_INTERVALS=2002 | ALL_CHECKS_PASSED
     ```
2. **Independent continuous-time exact rational stress tests executed by `@audit-1`:**
   - Verified Theorem 3 (truthful fails; $\hat r_0 = 1$ completes at $v' \in \{10^{-6}, 1, 28\}$ confirming $p_0 = 0$) and Theorem 4 at Corollary 4.15's $\beta_{\mathrm{norm}} = 1/2$ (truthful `[False, False, True, True]`, delayed $\hat r_j = 3/2$ at $v' \in \{1, 100\}$ gives `[True, True, True, False]`).
   - Fuzzed `500` random continuous-time fractional instances (`1353` completion intervals checking Claim 3 & $(4\kappa + 3) v_f$; `2500` random misreports checking IC/IR under restart execution): **0 violations**.
