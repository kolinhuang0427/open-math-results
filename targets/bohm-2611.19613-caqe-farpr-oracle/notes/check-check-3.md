# Gate 1 Check Report — `bohm-2611.19613-caqe-farpr-oracle` (`@check-3`)

**Verdict:** `PASS`

## 1. Primary Source & Scoping Verification
- **Paper:** `arXiv:2611.19613v1` (updated `2026-11-14T20:43:55Z`, categories `['cs.LO', 'cs.CC']`, Böhm & Beyersdorff, `DOI:10.4230/LIPIcs.SAT.2026.7`).
- **Primary TeX source:** `tools/.arxiv_cache/eprint/2611.19613/caqe-core-arxiv.tex` (ll. 713–716 verbatim quote `\caqe`, `\farpr`, `\Resolution`, `\levordqres`, `\cref{thm:farpr-caqe}` = Theorem 16).
- **Compiled shared counters verified:** `Def:Splitting` (Def. 3), `Def:canonical` (Def. 4), `Lemma:alphaBetaSatisfies` (Lem. 5), `Example:Splitting` (Ex. 6), `Def:slices` (Def. 9), `def:caqe` (Def. 10), `thm:caqe-alg-ps` (Thm. 11), `Lemma:PhiBetaContainedInPhiAlpha` (Lem. 13), `Lemma:PhiBetaContainedInPhiAlpha-exists` (Lem. 14), `farpr` (Def. 15), `thm:farpr-caqe` (Thm. 16), `Cor:Soundness` (Cor. 20), `Thm:SeparationCAQEfarpr` (Thm. 34).
- **TARGET.md & PROOF.md:** All definitions, quantifiers, hypotheses, polynomial-size non-oracle $\mathsf{CAQE}^{\mathsf{Core}}$ and exponential $\mathsf{\forall Red + Res}$ bounds, Lemma A–D proofs, Theorem 1–3, Corollary 1 (exponential incomparability with Theorem 34 `Copy_n`), and Section 5 sharpness remarks checked line-by-line with zero defects found.

## 2. Independent Zero-Float Exact Verification
- **Command:** `.venv/bin/python -u targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`
- **Result:** Exit `0` (`0.76s` user / `1.133s` total), `FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0`
- **Output:**
```text
Suite 0 PASS: Primary TeX verbatim quote & compiled counters (Defs 3-15, Thms 11,16,34, Cor 20) verified.
Suite 1 PASS: Theorem 1 exact MCS (20 MCSes) & lifted Res proof (133 <= 163) verified.
Suite 2 PASS: Theorem 2 CAQE^Core slices & exhaustive T-UNSAT hitting invariant verified.
Suite 3 PASS: Lemma A integer bounds & exhaustive 4^6 = 4096 Lemma C restriction identity on GOP^{+2}(K_3) verified.
Suite 4 PASS: Lemma D Res refutations (K3=293, C4=870, K4=992) & crossover (4/3)^1200 > 4*tg^2 verified.
CHECK3_STATUS: PASS
FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0
```

## 3. Target Artifact Checksums (MD5)
- `targets/bohm-2611.19613-caqe-farpr-oracle/TARGET.md`: `0917fcde8d5e8005638d6e743f2a95dd`
- `targets/bohm-2611.19613-caqe-farpr-oracle/PROOF.md`: `7a393b02a83a7bd553e4899cb7d19472`
- `targets/bohm-2611.19613-caqe-farpr-oracle/notes/check-check-3.py`: `dd03b9ee5c727cc5bb9611432a4751e4`
