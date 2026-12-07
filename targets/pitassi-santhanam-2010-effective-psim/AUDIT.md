# Blind Adversarial Audit — `pitassi-santhanam-2010-effective-psim`

- **Auditor:** `audit-63` (strictly blind Pro adversarial auditor; read only `CHARTER.md`, `TARGET.md`, `PROOF.md`, `verify.py`, and primary published sources — zero access to `notes/*`)
- **Target:** `targets/pitassi-santhanam-2010-effective-psim` (Pitassi & Santhanam, *ICS 2010*, pp. 370–382)
- **Pass-1 Date (UTC):** `2026-12-07` — Verdict: **`FAIL`** (7 findings F1–F7 reported)
- **Pass-2 Date (UTC):** `2026-12-07` — Final Verdict: **`PASS`** *(All 7 Pass-1 findings F1–F7 verified cleanly resolved across `TARGET.md`, `PROOF.md`, and `verify.py` with zero regressions, exact primary-source fidelity, and `verify.py` passing all 6 suites + AST purity under `-W error` plus 1,296 independent exhaustive fuzz tests.)*

---

## Pass-2 Re-Audit Verification (`2026-12-07` — **`PASS`**)

Re-read the complete updated `TARGET.md` (L1–51), `PROOF.md` (L1–380), and updated sections of `verify.py` (Suites 3–6, L798–1983), and re-ran `.venv/bin/python -W error -u targets/pitassi-santhanam-2010-effective-psim/verify.py` plus independent in-memory adversarial fuzz tests. Every finding from Pass 1 is cleanly fixed with zero regressions:

| # | Pass-1 Finding | Pass-2 Verification | Status |
|---|---|---|---|
| **F1** | Missing Res/weakening preprocessing closure on $B$ in Thm. 1A(1) ($A_B^{\mathrm{clique}} \le_p B$) | Explicitly defined in `PROOF.md` L50 (*$p$-closed under $O(1)$-step Resolution/weakening preprocessing*) and added to Summary L18, Def. L104, Thm. 1A L108, Proof L116, Cor. 1A.2 L131, and `TARGET.md` L29. Counterexample cleanly ruled out while retaining all standard targets $B \in \{\mathrm{AC}^0\text{-Frege}, \mathrm{TC}^0\text{-Frege}, \mathrm{Frege}, \mathrm{EF}\}$. | **FIXED** |
| **F2** | Theorem 2.0 misstated Dixon–Mortimer Thm. 5.2B (omitted imprimitive $S_m \wr S_2$ and $N \le 8$ exceptions) | `PROOF.md` L195–198 now states all 3 clauses (i)–(iii) of Dixon–Mortimer Thm. 5.2B ($1 \le r \le N/2$). Cor. 2.1 (L200–210) explicitly excludes Case (iii) via $N \ge 16 > 8$ and Case (ii) via $\frac{1}{2}\binom{N}{m} \ge \frac{1}{2}\binom{N}{c+2} = \frac{N-c-1}{2(c+2)}\binom{N}{c+1} > \binom{N}{c+1} > N^c$ ($N \ge 8c+8 > 3c+5$). `verify.py` Suite 3 (L800–814) verifies all exact integer inequalities ($c=1..6$ and direct $\binom{N}{N/2} > 2 N^c$ for $c=1..4$). | **FIXED** |
| **F3** | Constant $\tilde{h}_t$ ($I_t = \emptyset$) width-0 term breakage & non-minimal $I_t$ gap in Lem. 2.3 / Lem. 2.5 | `PROOF.md` L223–247 defines $I_t := I^{\min}(\tilde{h}_t)$ (unique minimal essential support), partitions $[\ell] = T_{\mathrm{const}} \sqcup T_{\mathrm{non}}$, defines $\rho_{\mathrm{const}}$, and proves $I_{\pi'(t)} \subseteq U_D$ and $\pi'(t) \in T_{\mathrm{non}}$ ($1 \le |I_{\pi'(t)}| \le c$) for every surviving clause $D' = (D|_{\sigma_{\mathrm{sh}}})|_{\rho_{\mathrm{const}}} \neq \mathrm{True}$. Lem. 2.4 (L260) & Lem. 2.5 (L268–280) apply $\rho_{\mathrm{const}}$ first via Prop. 2C / DAG-Res restriction closure so every term has width $1 \le |T| \le c$. `verify.py` guards `minterm_dnfs` (`assert len(support) >= 1`, L1149) and verifies constant-junta `rho_const` elimination (`S=25->24`) compiled into verified syntactic `Res*(3)` in Suite 4(c) (L1772–1806). | **FIXED** |
| **F4** | `verify.py` Suite 5 `apply_substitution_tl_res` crashed on tautological internal resolvents | `verify.py` L1830–1832 now checks `sc = apply_substitution_clause(node.clause, sigma); if sc is None: return None` before recursing (matching `PROOF.md` L312), and Suite 5 (L1929–1944) verifies the exact 5-leaf complementary-identification reproducer. Independent Pass-2 fuzz test verified **1,296/1,296** exhaustive substitutions on `taut_cnf` with zero errors and `leaves <= 5`. | **FIXED** |
| **F5** | Wrong SBI04 citation (`Thm. 8.23` vs Section 9), Tseitin attribution, & Cook–Reckhow bit-size $O(N^2 \log N) > N^2$ | `PROOF.md` L290–307 raises $c := 3d$ (covering $|\Phi| + s \le N^3$ under bit-size across all instances), explains why extensionality implies $\ell \le |g| \le N^c$, fixes SBI04 citations on L307 to **Section 9 (Def. 9.1, Lemma 9.5, Theorems 9.2 and 9.9)**, removes SBI04 from Tseitin L306 (citing Ben-Sasson 2002 / PRST16 / Håstad 2020), and updates Prop. 2C L318 to $1^{O(t^4 \log t)}$. | **FIXED** |
| **F6** | Uniformity gap in Thm. 1C & false "iff" in `TARGET.md` L31 | `PROOF.md` L58–61, L170–182 cleanly separates *uniform* vs. *non-uniform* feasible interpolation hypotheses and conclusions in both Thm. 1C(1) and 1C(2). `TARGET.md` L31 removes the false "iff" and states sufficient conditions accurately. | **FIXED** |
| **F7** | Thm. 1B $\rho'$ conflict precedence + minor polish items (a–e) | (a) `PROOF.md` L150, L158–159 fixes unary $1^n$, $n \le 1$ Type 1 fallback, and $\rho' := \rho \cup (\tau \restriction ((V_n \cup Y_n) \setminus \mathrm{dom}(\rho)))$; (b) L21, L111, L126, `TARGET.md` L29 consistently state polynomial-time for $I_{A_B^{\mathrm{clique}}}$; (c) Remark 1A.3 L133 specifies Type 1 ($\mathrm{PK}^-$ / truth-table) and $\mathrm{TAUT}$ conditions; (d) Lem. 2.5 L282 updates DAG line counts to $3 \cdot 2^{2c}$ and $p_t(3q_t+2)+1$; (e) L30 & L302 clarify the depth convention for $\mathrm{Res}(*)$. | **FIXED** |

### Pass-2 Execution & Purity Receipts
- `.venv/bin/python -W error -u targets/pitassi-santhanam-2010-effective-psim/verify.py`: **`EXIT=0`**, `ALL 6 VERIFICATION SUITES PASSED`, `ZERO_FLOAT_ZERO_COMPLEX_ZERO_DIV_OK` (pure stdlib `{ast, itertools, pathlib}`, zero floats, zero complex, zero `ast.Div`).
- Independent in-memory Pass-2 fuzz verification: `1,296/1,296` exhaustive substitutions on `taut_cnf` passed `apply_substitution_tl_res` (`leaves <= 5`); `minterm_dnfs([], ...)` empty-support guard passed.
- *(Non-blocking cosmetic note: in `PROOF.md` L50, the last sentence uses letter `$B$` where the preceding sentences of the bullet used `$A$`, and Alon–Boppana 1987 / PRST16 / Håstad 2020 cited inline on L129/L306 are not repeated in the References section L353–380; neither affects mathematical rigor or correctness.)*

---

## Pass-1 Audit Record (`2026-12-07` — **`FAIL`**, Superseded by Pass-2 **`PASS`**)

### 1. Primary-Source Fidelity Verification (Pass 1)
Verified verbatim against Pitassi & Santhanam (*ICS 2010*, pp. 370–382, `Paper_29.pdf` and `effsimulation.pdf`), Massimo Lauria (*IPL* 2018, `resknote.pdf`), Segerlind–Buss–Impagliazzo (*SIAM J. Comput.* 2004, `resKSIAM.pdf`), and Buss & Yolcu (*IPL* 2024, `arXiv:2402.15871`):
- **PS10 §6 Bullet 2 (p. 381):** Verbatim quote in `PROOF.md` L11 matches `Paper_29.pdf` p. 381 and `effsimulation.pdf` p. 11 word-for-word, including the printed swap typo and intended direction.
- **PS10 Defs. 2.4–2.6, 4.5–4.6, Prop. 2.7, Thms. 4.8–4.9:** Faithfully represented, with explicit qualification of syntactic symmetry in Theorem 2.
- **Lauria (2018) `Res*(k)` rules & Lemma 10 (`resknote.pdf` pp. 3, 8):** Exact match with `PROOF.md` L253–258, L298–299.
- **Buss & Yolcu (2024, §4.1, Cor. 4.2):** Exact match with `PROOF.md` L48, L320.
- **Pass-1 primary-source discrepancies (both resolved in Pass 2):** Dixon & Mortimer (1996, Thm. 5.2B) omitted Cases (ii)–(iii) (F2); Segerlind–Buss–Impagliazzo (2004) cited Thm. 8.23 instead of Section 9 (Def. 9.1, Lem. 9.5, Thms. 9.2/9.9) and attributed Tseitin to SBI04 (F5).

### 2. Summary of Pass-1 Findings (All Resolved in Pass 2)
- **F1 (CRITICAL — Fixed):** Constructed explicit counterexample $B = \mathrm{Res} \cup \{\langle 2, 1^n, \sigma \rangle : \Gamma_n|_\sigma \subseteq \Psi\}$ ($\Gamma_n = \{C \cup \{\neg z_n\} : C \in \mathrm{Tseitin}_n\} \cup \{\{z_n\}\}$) satisfying monotonicity, substitution closure, and $\mathrm{Res} \le_p B$ with $A_B^{\mathrm{clique}} \not\le_p B$ on $\Psi_n = R_{\mathrm{clique}}(\Gamma_n)$ ($O(n)$ vs. $2^{\Omega(n)}$). Resolved by adding $p$-closure under $O(1)$-step Resolution/weakening preprocessing to $B$'s hypotheses.
- **F2 (CRITICAL — Fixed):** Theorem 2.0 omitted imprimitive $S_m \wr S_2$ (counterexample for all even $N=2m\ge 6$, $r=m-1<N/2$) and the $N\le 8$ exceptional cases from Dixon–Mortimer Thm. 5.2B. Resolved by stating the complete theorem and excluding Cases (ii)–(iii) explicitly in Corollary 2.1 and `verify.py` Suite 3.
- **F3 (CRITICAL — Fixed):** Constant $\tilde{h}_t$ ($I_t = \emptyset$) yielded illegal width-0 terms $\top = \emptyset$ crashing `verify_res_star_k`, and non-minimal $I_t = \mathrm{orig}(J_t)$ left $I_{\pi'(t)} \subseteq U_D$ unjustified. Resolved by defining $I_t := I^{\min}(\tilde{h}_t)$ and eliminating constant juntas via $\rho_{\mathrm{const}}$ before Lemma 2.3(2) and Lemma 2.5, plus Suite 4(c) verification.
- **F4 (SUBSTANTIVE — Fixed):** `verify.py` `apply_substitution_tl_res` crashed on tautological internal resolvents under complementary identification (`{2: ("lit", -1)}` on 5-leaf `taut_cnf`). Resolved by adding the `sc is None` guard and Suite 5 test.
- **F5 (SUBSTANTIVE — Fixed):** Wrong SBI04 theorem citation and bit-size $O(N^2 \log N) > N^2$. Resolved by fixing SBI04 Section 9 / Tseitin citations and setting $c := 3d$ ($|\Phi|+s \le N^3$).
- **F6 (MODERATE — Fixed):** Uniform vs. non-uniform FI gap in Theorem 1C and false "iff" in `TARGET.md` L31. Resolved cleanly in both files.
- **F7 (MINOR — Fixed):** $\rho'$ precedence under conflicting $\tau$ in Theorem 1B, unary $1^n$, $n \le 1$ fallback, polynomial-time $I_{A_B^{\mathrm{clique}}}$, Remark 1A.3 Type 1 base, DAG line-count constants, and $\mathrm{Res}(*)$ depth convention. All resolved cleanly.
