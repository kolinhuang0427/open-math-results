# Adversarial Audit Report: `blumensath-1310.8148-vr-cograph-orderable`

**Verdict: `PASS` (Pass-2 Re-Audit)**

**Summary:** All three Pass-1 blocking defects across [TARGET.md](file:///Users/kolin/Documents/open-math/targets/blumensath-1310.8148-vr-cograph-orderable/TARGET.md), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/blumensath-1310.8148-vr-cograph-orderable/PROOF.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/blumensath-1310.8148-vr-cograph-orderable/verify.py) have been completely and cleanly resolved — most notably fixing the concrete `\forall X` $\to$ `\exists X` formula bug in the $\mathrm{MSO}_2$ definition of $u \prec_F v$ (`PROOF.md` L110–111), stripping all raw `Order-final.tex:...`, `\ref{...}`, and `\defiff` macros in favor of exact compiled *LMCS* **10**(1:2):1–36 (2014) VoR citations, and eliminating all 3 `ast.FloorDiv` (`//`) uses while adding a literal subset-enumeration check of the fixed `\exists X` formula. The proof unconditionally settles the cograph case of Conjecture 4.25 (pure-OA *LMCS* **10**(1:2):1–36, 2014, §4.3 p. 18 & §4.5 p. 22, `CC-BY-ND 2.0` p. 36; no paywalled journal extension), and both `verify.py` (1,066 lines, `viols = []`, exit `0`) and the independent zero-shared-code checker (`/tmp/independent_blumensath_audit.py`, exit `0`) pass completely. Ready for independent Gate 3 novelty audit (`watch-1`).

---

## 1. Primary-Source VoR Verification

Checked directly across all 36 pages of the compiled *LMCS* **10**(1:2):1–36 (Jan. 21, 2014) VoR PDF (`/tmp/blumensath_lmcs2014.pdf`, `doi:10.2168/LMCS-10(1:2)2014`, `https://lmcs.episciences.org/793`, pure diamond-OA journal VoR, `CC-BY-ND 2.0` on p. 36):

- **Conjecture 4.25 (§4.3, p. 18) & Cograph Open Case (§4.5, p. 22):** Verbatim quotes in `TARGET.md` match the compiled VoR PDF character-for-character; §7 *Conclusion* (p. 35) Questions (a)–(b) and Corollary 4.30 (p. 21) match verbatim.
- **All Cited VoR Coordinates Verified Exact:** §2.1 p. 3 ($\lceil G \rceil$), Theorem 2.9 (§2.4, p. 8, Semi-Linearity), Definition 3.1 / Remark 3.2(a) / Remark 3.3 (pp. 8–9), Corollary 4.5 (§4.1, p. 13), Proposition 4.22 (§4.3, pp. 17–18, decidability of $\mathrm{SEP}$), §5.2 Definition 5.13 & Theorem 5.15 (p. 29, including the VoR strong-module typo omitting $M \cap N$ and Courcelle *TCS* 160 Cor. 6.12).
- **Hygiene:** `0` raw `.tex` filenames, `0` `\ref{...}`, `0` `\defiff` across `TARGET.md` and `PROOF.md` (the only regex match in `TARGET.md` L44 is the descriptive phrase `"6 arXiv .tex sources"` in the Gate 2 receipt); bare `- **status:** candidate` preserved.

---

## 2. Pass-2 Resolution of Pass-1 Defects & Mathematical Audit

1. **Formula Bug in `PROOF.md` L110–111 (RESOLVED):** Replaced the faulty `\forall X` definition of $u \prec_F v$ with the exact existential separator formula
   $$u \prec_F v \;:\Longleftrightarrow\; u \neq v \land \exists X \subseteq V\,\Bigl[v \in X \land u \notin X \land X \cap R_{\mathrm{root}} = \emptyset \land \forall x, y \in V\,\bigl((x \in X \land y \neq u \land \{x, y\} \in F) \implies y \in X\bigr)\Bigr],$$
   updated L111's proof justification (and L189's `$B_0'$ is a leaf or has label $\ell(A) \neq \circ_i$`), and verified exact agreement against ground-truth forest ancestor orders via brute-force subset enumeration in both `verify.py` (`test_literal_exists_prec_F()`) and `/tmp/independent_blumensath_audit.py` (`CHECK 3/3b/5`).
2. **VoR Citations & LaTeX Hygiene (RESOLVED):** All raw `Order-final.tex:...`, `\ref{...}`, and `\defiff` replaced across `TARGET.md` and `PROOF.md`; explicit `CC-BY-ND 2.0` (VoR p. 36) and pure diamond-OA journal VoR status added to `TARGET.md`.
3. **AST Purity & Verifier Hardening (RESOLVED):** Replaced all 3 `ast.FloorDiv` (`//`) uses (`ceil_div` exact integer loop, `2 * len(...) == n * (n - 1)`), expanded `ast_audit()` (`FloorDiv`/`Decimal`/`Fraction`/`eval`/`exec`), and added `test_literal_exists_prec_F()`. External strict AST walk confirms `viols = []` (1,066 lines).
4. **All Remaining Steps (Part 2, Lemma 1, Step 2 & Lemma 2, Step 3 & Lemma 3, Step 4):** Verified 100% sound and independently checked in `/tmp/independent_blumensath_audit.py` (including exhaustive strong-module = canonical-cotree-node check over all `472` labeled 5-vertex cographs, `I_5 * I_5` collision trap with literal `\exists X` check, and `K_2 * (5 disjoint K_3's)` sharpness test hitting exact outdegree `6 = 2d`).

---

## 3. Pass-2 Verification Runs

### 3.1. Target Verifier Run (Verbatim Stdout)
```text
$ .venv/bin/python -B -W error -u targets/blumensath-1310.8148-vr-cograph-orderable/verify.py
AST_CLEAN lines=1066
ALL_CHECKS_PASSED
```
(Exit code `0`, 1,066 lines, `viols = []`.)

### 3.2. Independent Zero-Shared-Code Audit (`/tmp/independent_blumensath_audit.py`)
```text
$ .venv/bin/python -B -W error -u /tmp/independent_blumensath_audit.py
CHECK 1 [AST]: viols = [] lines = 1066
CHECK 2 [Hygiene]:
  TARGET.md [raw .tex filename]: lines [44]
CHECK 3 [L121 prec_F formula test on 0->1->2]: true=[(0, 1), (0, 2), (1, 2)], literal_L121_forall=[(0, 1), (0, 2)], fixed_exists=[(0, 1), (0, 2), (1, 2)]
CHECK 3b [L121 prec_F on 2-comp forest]: true=[(0, 1), (2, 3)], literal_L121_forall=[], fixed_exists=[(0, 1), (2, 3)]
CHECK 4 [All 472 labeled 5-vertex cographs: strong modules == canonical cotree nodes]: ALL PASS
CHECK 5 [Independent end-to-end pipeline + literal exists prec_F]: ALL PASS (I5*I5 outdeg=2<=4, sharp outdeg=6==6)
```
(Exit code `0`; `TARGET.md` L44 is only the descriptive phrase `"6 arXiv .tex sources"` in the Gate 2 receipt.)
