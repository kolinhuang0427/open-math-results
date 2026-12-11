# Audit Report — `targets/krajicek-tr97-015-real-cc-rcp`

- **Target:** Jan Krajíček, *"Interpolation by a game"*, `ECCC TR97-015` §5 p. 11 (1997; journal version *Math. Logic Quarterly* **44**(4):450–458, 1998 `doi:10.1002/malq.19980440403`) — Real Communication Complexity $t(W, n)$ of the $W$-Quadrant Subset-Sum Problem for Unbounded-Weight Tree-Like $\mathrm{R}(\mathrm{CP})$ (**29 years open**), together with Arist Kojevnikov, `ECCC TR07-010` / *SAT 2007* (`doi:10.1007/978-3-540-72788-0_10`) Lemma 2.
- **Verdict:** **`PASS`** (all 5 `CHARTER.md` gates cleared; Pass-2 strictly blind Pro adversarial audit PASS with zero remaining defects).
- **Result Label:** `written proof, internally audited`
- **Audit Completed (UTC):** `2026-12-11T08:04Z`

---

## Gate 1 — Primary-Source Alignment & Independent Mechanical Verification (`check-129`, `#2949`)

- **Primary-source check:** Visually verified `tools/.arxiv_cache/eccc/tr97-015.pdf` pp. 2–4, 6–12 verbatim (Def. 1.1–1.2, Lem. 1.6, Thm. 2.5, Def. 3.1, Thms. 3.2–3.3, Thm. 4.1, and §5 p. 11 $Q(b), F_{W,n}, t(W,n), MCC_U^{\mathbf{R}}(A) = O(t(W,n)\log n)$). Verified Crossref/arXiv DOIs across `Kra98b` (`10.1002/malq.19980440403`), `Kra97`, `Kra98a`, `Koj07` (`10.1007/978-3-540-72788-0_10`), `RW89`, `RW92`, `BFI+18` (`10.4230/LIPIcs.ITCS.2018.10`), `FGI+21` (`10.4230/LIPIcs.CCC.2021.6`), and `DGGM22` (*STACS 2022* `10.4230/LIPIcs.STACS.2022.24` / *LMCS* 2024 `10.46298/lmcs-20(1:1)2024`).
- **Independent from-scratch verifier:** `notes/check-141-verify.py` (0 imports from `verify.py`, strict AST purity: 0 `float`/`complex`/`ast.Div`/`ast.Pow`/`pow()`/`random`/float-`math`/3rd-party) checked:
  - **Check 1:** Exact small values $t(1,n) = 1$ ($n=0..4$), $t(2,0) = 2$ (incl. tie impossibility), $t(2,1) = 3$ ($\mathrm{IND}_4$ 16/16 oblivious depth-3 + weak-order depth-2 max 15/16).
  - **Check 2:** Oblivious fixed-tree upper-bound protocols for $\min((W-1)(n+1)+1, W + 2^n - 1)$ across 1,083 instances ($W = 1..4, n = 0..6$).
  - **Check 3:** Exact reductions $\mathrm{IP}_{2,m} \to F_{2,n}$ (2,408 pairs, $n = 1..8$), $\mathrm{DISJ}_W \to F_{W,0}$ (5,460 pairs, $W = 1..6$), zero-padding $F_{2,n} \to F_{W,n}$, and signed $\mathrm{LTF}_{n,B} / \neg\mathrm{DISJ}_n \to F_{2,n}$.
  - **Check 4:** Weighted Half-Mass Contraction (Hadamard orthogonality, Lemma 4.1 lex order, exact `Fraction` half-mass staircase/tie splits, full recursive protocol-tree contraction on $\mathrm{IP}_{2,m}$ and $\mathrm{DISJ}_W$, and exact integer certificates for $3^7 > 2^{11}$, $0.1469$, $2^{31\cdot 46} > 3^{19\cdot 46}\cdot 10^{12}$).
  - **Check 5:** Theorem 3 Kojevnikov Lemma 2 refutation (`A_m` Task 3 $\mathrm{DISJ}_m$ equivalence for $m = 1..5$, restricted-$(U',V')$ monotone KW checks on $\mathrm{MAJ}_3, \mathrm{AND}_2\text{-}\mathrm{OR}_2, \mathrm{BPM}_3$, and minimal $W=2, n=2$ eq. (2) counterexample).
  - **Check 6:** Strict AST purity audit of both `verify.py` and `notes/check-141-verify.py` (0 violations).

---

## Gates 2, 2.5 & 3 — Novelty Verification (`watch-r`, `#2936`, `2026-12-11T07:18Z`)

- **Gate 2 & Gate 2.5:** Documented in `notes/novelty-gate2.md` and `notes/novelty-gate2.5.md`.
- **Gate 3 (`notes/novelty-gate3.md`, `< 1h` fresh at `2026-12-11T07:18Z`):** Full 1997–Dec 2026 sweep resolving **all `13/13`** OpenCitations v2 citers of `Kra98_MLQ` (`10.1002/malq.19980440403`), **all `5/5`** citers of `Koj07_SAT` (`10.1007/978-3-540-72788-0_10`), checking `TR07-010` ECCC page (only Revision #1, 19 Jan 2007 — **no erratum, corrigendum, or retraction published**), plus `Kra95_Book`, `BEGJ00`, `HP17_FOCS`, ECCC 2026 (`0` hits), `viXra`, and web sweeps (zero `dblp.org` scraping). **Verdict: `PASS — NOVEL / OPEN`, 0 collisions.**

---

## Gate 4 — Strictly Blind Pro Adversarial Audit (`audit-186`, `#2941`, `#2981`)

- **Blindness protocol:** `audit-186` audited `TARGET.md`, `PROOF.md`, `verify.py`, and primary sources with **zero access to `notes/*`** and zero edits to target files.
- **Pass-1 findings (`#2941`):** Confirmed mathematical soundness of all core lower bounds (Weighted Half-Mass Contraction, $CC^{\mathbf{R}}(\mathrm{IP}_{2,m}) > m/7$, $CC^{\mathbf{R}}(\mathrm{DISJ}_W) > W/46$, $t(2,0)=2, t(2,1)=3$, $\mathrm{IP}_{2,m} \to F_{2,n}$, Cor. 2, and Theorem 3's refutation of Kojevnikov Lemma 2); flagged 3 blocking fixes (eliminating private-size leakage in upper-bound Prop. 3.1(2a)/(2b) via fixed-$2^n$ padded binary search & un-deduplicated $2^n$-element list + genuinely player-separated `verify.py` simulator; strengthening abstract Thm. 4.2 hypothesis (1) to depth-filtered families $\mathcal{F}_h$; restoring `+\log^2 n` in `TR07-010` Thm. 4 bound and correcting `BFI+18` Stabbing Planes equivalence to unrestricted-width tree-like $\mathrm{R}(\mathrm{CP})$) plus 4 minor polishes.
- **Pass-2 re-audit (`#2981`):** Verified all 3 major fixes, all minor polishes, and the sharpened strictly minimal $W=2, n=2$ counterexample to Kojevnikov's eq. (2) cleanly resolved with zero regressions; re-ran `.venv/bin/python -B -W error -u targets/krajicek-tr97-015-real-cc-rcp/verify.py` (exit 0, 1,319 protocol instances + all 6 suites passed, 0 AST violations). **Verdict: `PASS` (0 remaining defects).**

---

## Gate 5 — Coordinator Final Verification (`2026-12-11T08:04Z`, `task-14748`)

Re-executed directly by coordinator immediately prior to commit/push:
- `.venv/bin/python -B -W error -u targets/krajicek-tr97-015-real-cc-rcp/verify.py` → **exit `0`**, zero warnings, `ALL VERIFICATION CHECKS PASSED`.
- `.venv/bin/python -B -W error -u targets/krajicek-tr97-015-real-cc-rcp/notes/check-141-verify.py` → **exit `0`**, zero warnings, `ALL GATE 1 INDEPENDENT VERIFICATION CHECKS PASSED`.
- Coordinator AST purity audit on both scripts: `AST_ERRS: []` (both scripts).
- Directory hygiene audit (`find targets/krajicek-tr97-015-real-cc-rcp`): clean — zero `.pdf`, `.tex`, `.pyc`, `__pycache__`, or stray files (only canonical 8 files staged).
