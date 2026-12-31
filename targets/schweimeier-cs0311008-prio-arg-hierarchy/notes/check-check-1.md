# Gate 1 Independent Check — `schweimeier-cs0311008-prio-arg-hierarchy`

**Verdict: PASS** (re-checked after `#359` fix to Theorem 2 & all 4 doc nits; zero blocking defects)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (32 lines), `PROOF.md` (166 lines), `verify.py` (396 lines), `notes/probe-scout-2-2026-12-23.md`.
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*0311008*` matches only this directory; `grep -n "0311008" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source: `tools/.arxiv_cache/eprint/cs_0311008/tplp.tex`.
- Checked `def:argument` (L320–349), `def:notionsofattack` (L406–440), `thm:subset-just` (L823–827), `thm:strong-nonstrong` (L839–846), `thm:sua-sud-just` (L939–943), and Section 8 open question (L2231–2234): verbatim match.
- `PROOF.md` L13 now clarifies `\mathrm{head}(A')` (vs. set-valued `\mathrm{conc}(A)` in `tplp.tex` L345) and explicitly documents that PS97's whole-argument-vs-subargument comparison (`A` vs. `B' \sqsubseteq B`) can violate (P2) when `B \prec A \prec B'`, whereas (P1)+(P2) hold for subargument-pair comparison, whole-argument comparison, and all flat programs (`P_1, P_2, P_3`).

## 3. Re-Check of `#358` Defect & All Fixes
- Previous FAIL defect (subargument-pair `\na{r}^{p+}` falsely claimed asymmetric at old `PROOF.md` L139–140, broken by 4-rule chained counterexample crashing old `verify.py` L115): **FIXED**.
  - `PROOF.md` L139–141 and `TARGET.md` L24 now define `\na{r}^{p+} = \{(A, B) \in \na{r} : A \succ B\}` (whole-argument strict preference for any asymmetric `\succ` on `\mathit{Args}_P`, or any asymmetric subrelation `\na{r}^{p+} \subseteq \na{r}`; coincides with rule priority on all flat programs) and explicitly cite the 4-rule chained counterexample.
  - `verify.py` `compute_attacks(..., strict_only=True)` (L105–108) updated to match; verified directly on the 4-rule chained counterexample (`atk['sd'] == atk['sap']`, `rp = [(1, 2), (3, 0)]`, exit `0`).
  - `verify.py` `verify_chained_stress_test()` now checks both `weak=1813` and `strict_only=1808` multi-premise prioritized ELPs across `last_link` and `weakest_link_elitist`.
  - All 3 remaining doc nits fixed: `TARGET.md` L16 (`224 strict inclusions (plus 27 reflexive = 251; 46 Hasse cover edges)`), `PROOF.md` L162 (`random.Random(2026)`, `381/381`), and `verify.py` L294 comment (`20 classes`).

## 4. Proof Audit & Independent Clean-Room Verification
- Lemma 1, Lemma 2, Proposition 1 (1)–(5) (note `d \setminus u^{-1} = su \cup (r^p \setminus u^{-1}) = sap`), Theorem 1 (27 classes, 46 Hasse covers, 224 strict pairs, 478 separations by `P_1, P_2, P_3`, 20-class 6-notion and 13-class 5-notion sub-hierarchies), and repaired Theorem 2 (24 classes, `\na{sd}^+ = \na{sa}^{p+}`) are all completely sound.
- Clean-room script `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_schweimeier03.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
  - `PASS Theorem 1: 27 classes, 46 Hasse covers, 224 strict pairs, 478/478 separated (383+92+3)`
  - `PASS Corollary: 20 classes on 6 classic notions, 13 classes on SS03's 5 notions`
  - `PASS Theorem 2 (24 classes + sd^+ == sa^{p+}) on 500 random abstract asymmetric r^{p+} frames`
  - `PASS Theorem 1 (27 classes) on 500 random abstract (P1)+(P2) frames (incl. non-flat)`

## 5. Finder `verify.py` Audit & Run (Post-Fix)
- AST audit: `lines=396 floats=[] divs=[] imps=['import random']`.
- Run: `.venv/bin/python -B -W error -u targets/schweimeier-cs0311008-prio-arg-hierarchy/verify.py` -> exit `0`:
  - `thm1_27_classes: PASS (classes=27, covers=46, le_pairs=224, separated=478/478 via 3 flat 5-rule ELPs; 6-notion=20, 5-notion=13)`
  - `thm2_24_classes: PASS (classes=24, le_pairs=171, separated=381/381, trials=1500)`
  - `chained_stress_test: PASS (weak=1813, strict_only=1808 multi-premise prioritized ELPs across last-link & weakest-link elitist)`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-3` (per `#356`); paywalled *TPLP* 2005 VoR (`10.1017/S1471068404002297`) noted in `TARGET.md`.
