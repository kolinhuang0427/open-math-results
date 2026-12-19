# check-2 Report: `aaronson-drucker-1101.5355-qfa-rational`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T01:35Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1101.5355/qcoin13.tex` (`arXiv:1101.5355v1`, §`\ref{qfasec}` ll. 444–466, footnote ll. 1053–1057, §`\ref{OPEN}` Problem (3) ll. 1610–1614)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 22 matches `qcoin13.tex` ll. 1610–1614 word-for-word.
- **Model match:** `PROOF.md` ll. 10–18 matches `qcoin13.tex` ll. 444–466 (two CPTP superoperators `E_0, E_1` incorporating projective measurement `{|Accept><Accept|, I - |Accept><Accept|}`, non-halting allowed, `a_M(p) = lim_{t->∞} <Accept|E_p^t(ρ_0)|Accept>`).
- **Prior context (`Keane & O'Brien 1994`):** Properly cited and contrasted in both `TARGET.md` l. 48 and `PROOF.md` l. 100 (rules out interior zeros/ones for *a.s.-halting* machines; Theorem 1 covers halting + non-halting incl. countable-state machines, and Theorem 2 genuinely extends the interior-`1` obstruction to *non-halting* finite-state QFAs, sharp against both the 3-state non-halting PFA at `{0, 1}` and the infinite-state 1D random walk). Strictly-interior `0 < a(p) < 1` variant explicitly disclaimed as open.
- **Minor detail note:** `PROOF.md` l. 75 picks `c := Tr(τ) / λ_min^+(S)` and writes `c > 0` (trivially `c = 1` when `τ = 0`).

## 2. Independent Exact Verifier
- **Script:** `targets/aaronson-drucker-1101.5355-qfa-rational/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `sympy` + `fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/aaronson-drucker-1101.5355-qfa-rational/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified `(2p-1)^2`, `4p(1-p)`, sharpness 3-state non-halting PFA, 1D random walk recurrence, Theorem 1 unitary `H_work` check, and Theorem 2 non-commuting CPTP operator domination & dual halting-loss identity.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/aaronson-drucker-1101.5355-qfa-rational/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATIONS PASSED.`.
