# Adversarial Audit Report: `weihrauch-1306.4078-wct3-not-ct0`

**Verdict: `PASS` (Pass-2 Re-Audit)**

**Summary:** All three Pass-1 VoR-citation, exposition, and AST-purity defects across [TARGET.md](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/TARGET.md), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/COUNTEREXAMPLE.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/weihrauch-1306.4078-wct3-not-ct0/verify.py) have been completely and cleanly resolved (`CHECK 1 [AST]: viols = []`, `CHECK 2 [Hygiene]: 0 hits`). The discrete, non-empty-base computable topological space $\mathbf{X} = (\mathbb{N}, \mathcal{P}(\mathbb{N}), \beta, \nu)$ cleanly refutes Weihrauch's open implication $\mathrm{WCT}_3 \Longrightarrow \mathrm{CT}_3\ (\mathrm{SCT}_2, \mathrm{CT}_2, \mathrm{CT}_0, \mathrm{WCT}_0)$ (*LMCS* **9**(3:5):1–24, 2013, Section 5, p. 13, pure-OA journal VoR) for $\mathrm{CT}_0, \mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$ (and the $\theta$-output variant $t_0^\theta$, as well as all equivalent spaces), while satisfying $\mathrm{WCT}_3, \mathrm{D}, \mathrm{NE}, \mathrm{T}_4, \mathrm{Ur}$ (and prudently making no formal claim on $\mathrm{WCT}_0$). Both `verify.py` (360 lines, 0 AST violations, exit `0`) and the independent zero-shared-code checker (`/tmp/independent_weihrauch_audit.py`, exit `0`) pass completely. Ready for independent Gate 3 novelty audit (`watch-4`).

---

## 1. Primary-Source VoR Verification

Checked directly across all 24 pages of the compiled *LMCS* **9**(3:5):1–24 (Aug. 20, 2013) VoR PDF (`/tmp/weihrauch_lmcs2013.pdf`, resolved from `doi:10.2168/LMCS-9(3:5)2013` $\to$ `https://lmcs.episciences.org/1192/pdf`):

- **Publication & License:** Klaus Weihrauch, *"Computably regular topological spaces"*, *Logical Methods in Computer Science*, Vol. **9**(3:5)2013, pp. 1–24 (submitted May 19, 2011; published Aug. 20, 2013), `doi:10.2168/LMCS-9(3:5)2013`, `https://lmcs.episciences.org/1192`, pure-OA journal VoR (no paywalled journal extension), licensed under **`Creative Commons Attribution-NoDerivs License`** (`CC-BY-ND 2.0`, p. 24; `© K. Weihrauch`, p. 1).
- **Exact Open Problem Statement (Section 5, p. 13, immediately below Figure 1 *"Logical relations between the computable separation axioms"*):** Matches `TARGET.md` verbatim, including `[12]` (Weihrauch, *J. UCS* 16(18):2733–2753, 2010).
- **All Cited VoR Coordinates Verified Exact:** Section 2 pp. 2–3 ($\iota$, computable topological spaces, `[5, 14]`, $\delta$, $\theta$), Section 3 Definition 3.2 p. 4 ($\mathrm{CT}_2, \mathrm{WCT}_3$, etc.), Example 3.3(3) p. 5 ($\mathrm{CT}_0$), Example 3.3(4) p. 5 (discrete $\implies \mathrm{WCT}_3$), Section 3 pp. 5–6 & Lemma 3.4 p. 6 (equivalence of spaces), Section 4 p. 6 & Theorem 4.1(1),(2),(5) p. 6, and Theorem 4.4 p. 9 (`NE`).
- **Hygiene:** `0` hygiene hits across `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; bare `- **status:** candidate` preserved.

---

## 2. Core Mathematical Audit & Pass-2 Resolutions (100% Verified)

1. **Counterexample & Proof (`COUNTEREXAMPLE.md`):**
   - Regular, recursive domain $\mathrm{dom}(\nu) = L(0^* 1(\varepsilon + 0 + 00 + 1 0^* 1(\varepsilon + 0)))$ with uniquely decodable pairwise disjoint codewords; $|\nu(w)| \in \{1, 2\}$ ($\mathrm{NE}$) and every singleton in $\beta$ ($\mathrm{D}, \mathrm{T}_0$–$\mathrm{T}_4, \mathrm{Ur}$); exhaustive symmetric r.e. intersection set $S$ (9 decidable clauses + $\Sigma^0_1$ clause $(a_n, b_n, c_n) \iff n \in K$); $\mathrm{WCT}_3$ via Theorem 4.1(2) / Example 3.3(4); Wrapping Lemma + uniformly computable duplicate-free $\delta$-names $p_n, q_n$; halting-problem reduction refuting $\mathrm{CT}_0$, all eight stronger axioms via $\mathrm{CT}_2 \Longrightarrow \mathrm{CT}_0$ and Theorem 4.1(1),(5), and $t_0^\theta$.
2. **Pass-2 Resolution of Pass-1 Defects:**
   - **VoR Citations & Macro Hygiene (RESOLVED):** Stripped all raw `.tex` filenames (including `1306.4078v1.tex` and `body.tex`), raw internal labels (`fig3`, `t6`, `e8(c)`, `l5`), raw BibTeX keys (`[Wei10]`, `[GWX07a, XG09]`), and custom `\dom`/`\range` macros across `TARGET.md` and `COUNTEREXAMPLE.md`; added explicit VoR URL `https://lmcs.episciences.org/1192` and `CC-BY-ND 2.0` (p. 24).
   - **Remark 1 Equivalence Invariance (RESOLVED):** `COUNTEREXAMPLE.md` L191 now distinguishes Lemma 3.4 (p. 6) for the eight Definition 3.2 axioms from direct invariance of $t_0^\theta$ ($\delta \equiv \widetilde{\delta}, \theta \equiv \widetilde{\theta}$, Section 3 p. 6) and $\mathrm{CT}_0$ ($\widetilde{\nu} \le \widetilde{\theta}$ via $u \mapsto \iota(u)1^\omega$).
   - **AST Purity in `verify.py` (RESOLVED):** Removed literal `float` identifier on L212, statically checked `float`/`complex`/`Decimal`/`Fraction`/`ast.Div`/`ast.FloorDiv`/`eval`/`exec`, and updated L1 docstring to *LMCS* `9(3:5):1–24` (2013). External AST audit confirms `viols = []` (360 lines).

---

## 3. Pass-2 Verification Runs

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/weihrauch-1306.4078-wct3-not-ct0/verify.py
[PASS] 1. Encoding/decoding bijectivity, disjointness, and exhaustive binary check (len <= 9)
[PASS] 2. Wrapping function iota non-overlap & injectivity check
[PASS] 3. NE, D, all 10 S-clauses (14175 ordered pairs), p_n/q_n, and sep/theta-decider checks
[PASS] 4. Finite-prefix indistinguishability between t(n)=None and t(n)>s_read
[PASS] 5. AST purity: {'consts': [], 'divs': [], 'names': []}
ALL CHECKS PASSED
```
(Exit code `0`, 360 lines, `viols = []`.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_weihrauch_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_weihrauch_audit.py
CHECK 1 [AST]: viols = [] lines = 360
CHECK 2 [Hygiene]:
CHECK 3 [Regular dom(nu) bijection up to len 11]: ALL PASS (valid=111)
CHECK 4 [Brute-force Wrapping Lemma incl. 1-padding]: ALL PASS
CHECK 5 [Independent nu, S (8112 pairs), delta-names, K-decider]: ALL PASS
```
(Exit code `0`.)
