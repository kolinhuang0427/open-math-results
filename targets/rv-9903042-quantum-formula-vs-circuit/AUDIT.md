# Audit Report — `targets/rv-9903042-quantum-formula-vs-circuit`

- **Target:** Vwani P. Roychowdhury and Farrokh Vatan, *"An Almost-Quadratic Lower Bound for Quantum Formula Size"* (`arXiv:quant-ph/9903042v1`, Mar 1999), extended as *"Quantum Formulas: A Lower Bound and Simulation"* (`arXiv:quant-ph/0104053v1`, Apr 2001; *SIAM J. Comput.* **31**(2):460–476, 2001, `doi:10.1137/S0097539700370965`), §6 Conclusion L1336–1349 (**27 years open**).
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T08:31Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-128`, `#2963`)

- **Primary-source check:** Verified verbatim against cached `tools/.arxiv_cache/eprint/quant-ph_0104053/main.tex` (Thm. 3.2 L714–725, Thm. 5.4 L1239–1246, §6 quote L1336–1349) and `quant-ph_9903042/main.tex`. Verified DOIs across `RV01_SICOMP` (`10.1137/S0097539700370965`), `Klauck 2007` (`10.1137/s009753970140004x`), `MS08_SICOMP` (`10.1137/050644756`), `Oliveira18_SODA` (`10.1137/1.9781611975031.9`), `BOC92` (`10.1137/0221006`), `Brent74` (`10.1145/321812.321815`), `CDL01`, `HAB02`, `Jung85`, `Yao93`, `AMP02`, and `CKP13` (`10.4230/LIPIcs.TQC.2013.80`).
- **Independent from-scratch verifier:** `notes/check-140-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/`math`/3rd-party) passed **133/133** independent checks across Suites A–E:
  - **Suite A (2 files):** AST purity + zero cache/stray files on both `verify.py` and `notes/check-140-verify.py`.
  - **Suite B (34 checks, Thm. 3(2)):** All 13 `1/4`-scaled Ben-Or–Cleve Choi matrices strictly PD CPTP (Gaussian elim, Bareiss minors, Descartes charpoly, min eigenvalue `1/8`), all 12 controlled `8×8` Choi PSD, 3-bit dyadic PTM entries, and end-to-end 2-qubit DM `PNC^1 → PrQForm` simulation.
  - **Suite C (55 checks, Thm. 3(1)):** $\mathcal{U}_{\mathrm{NOT},1/3}$ CPTP, SIC-POVM tetrahedron over $\mathbb{Q}(\sqrt{3}, i)$, exact bias cancellation via SIC-POVM and $8\times 8$ CSWAP 3-Pauli measure-and-route, and recursive edge-cut Spira balancing ($\alpha \ge 12^{-(\ell-1)}$).
  - **Suite D (25 checks, Thms. 1–2):** 2q/3q PTM + telescoping perturbation, independent Brent 0/1-hole ($d=1..4$), independent 2-boundary-bag $\mathbb{Z}[i]$ TD contraction ($\mathrm{tw}=3$ cyclic + 13-bag Case B), Chebyshev $\vartheta(x) > x/2$ ($x=41..600$), CRT product $P < 1.5$, and depth-3 BOC+CRT (all 16 inputs).
  - **Suite E (17 checks, Thm. 4(1)):** Zero-entanglement traced-control CNOTs, $L(M)$ recursion, exact $\mathrm{SU}(2)$ commutators ($M=2, 3, 4$), and 4q depth-2 entangled circuit via 15-CSWAP tree.

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2900`; `watch-y`, `#2990`, refreshed `2026-12-11T08:08Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T08:08Z`):** Full 1999–Dec 2026 sweep checking OpenCitations v2 citers (`RV01_SICOMP` 2/2 unchanged, `MS08_SICOMP` 413, `CDL01` 53, `BOC92` 23), live arXiv delta (`2024–Dec 2026`), ECCC 2026, `isitsolved_watch.py`, `solved-conjectures`, `viXra`, and web delta (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-185`, `#2931`, `#3006`)

- **Blindness protocol:** `audit-185` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2931`):** Confirmed mathematical soundness of all four main theorems and core constructions; flagged 6 concrete mathematical/statement defects (Lemma 4.2 smooth strictly decreasing $h(u) = \log_2(4u)/u$, corrected $j=k-2$ denominator `64/65536`, loop index $j=0..k-2$, and $K \ge 4$; Thm. 3(2) dyadic entry consistency via unital CPTP readout $\Lambda_{B_{\mathrm{read}}}, B_{\mathrm{read}} = -\frac{1}{4}E_{31}$; Thm. 3(1) separate 1-input CPTP edge gates in $\mathbf{U}(8)$ & $s = 5$ split bound; Thm. 2 tree-wise 6-CNOT exact $\mathrm{AND}(a,b)$ compilation into $\{\mathrm{CNOT}\}\cup\mathbf{U}(2)$; Thm. 4(1) exact $L(M) \le \frac{9}{4}M^2$ & total gate count $\le 3L(M)2^M + 1 < 8 M^2 2^M$; Lemma 3.3 generalized $B = \mathrm{poly}(\ell)$-bit scope) plus 4 minor polishes.
- **Pass-2 re-audit (`#3006`):** Verified all 6 mathematical/statement fixes and all 4 minor polishes cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/rv-9903042-quantum-formula-vs-circuit/verify.py` (exit 0, `PASS`, 7/7 suites, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T08:31Z`, `task-14836`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/rv-9903042-quantum-formula-vs-circuit/verify.py` → **exit `0`**, zero warnings, `PASS` (7/7 suites).
- `.venv/bin/python -B -W error -u targets/rv-9903042-quantum-formula-vs-circuit/notes/check-140-verify.py` → **exit `0`**, zero warnings, `PASS (total=133 checks)`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/rv-9903042-quantum-formula-vs-circuit`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
