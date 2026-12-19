# check-2 Report: `aaronson-0806.0450-finite-qma1-tradeoff`

- **Verdict:** `PASS`
- **Checked:** 2026-12-12T00:59Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/0806.0450/qma1.tex` (`arXiv:0806.0450v3`, Lemma `\ref{vlem}` l. 338, Thm. `\ref{osep}` l. 385, §5 Open Problem 1 ll. 623–629)
- **External theorem checked:** `tools/.arxiv_cache/eprint/1806.01838/BlockHam.tex` (Gilyén–Su–Low–Wiebe 2019 `arXiv:1806.01838v4`, Theorem `\ref{thm:basicCharacterisation}` ll. 313–326 and Theorem `\ref{thm:cleverSOS}` ll. 426–432, incl. `Q̃ ≡ 0` explicitly allowed on l. 431).

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` l. 22 matches `qma1.tex` ll. 623–629 word-for-word (and Open Problem 2 on ll. 631–632 is clearly separated).
- **Full settlement:** `PROOF.md` resolves all 3 questions in Open Problem 1:
  1. Unconditional lower bound `T · 2^Q >= |S| / 2` for all finite `S ⊂ (0, 2π)` (even with `U^{±1}`, `c-U^{±1}`, adaptive measurements, arbitrary gates, any soundness `a(0) < 1`; sharp at `S = {π/2, 3π/2}`).
  2. Matching classical-witness upper bound `T_c(S, Q) <= 2 ⌈|S|/2^Q⌉ < 4|S|/2^Q` (for `2^Q < |S|`, soundness `0`) and `T_c = 1` (for `2^Q >= |S|`, soundness `<= 1/2`), for all `S ⊂ [π/4, 3π/4]` (incl. `[1, 2]`), using only uncontrolled forward `U(θ)`.
  3. Optimal tradeoff `T · 2^Q = Θ(|S|)` (constant factor `< 8`) and no asymptotic quantum-witness advantage over classical witnesses of comparable size.
- **Note:** Gate-basis caveat (exact continuous phase rotations `e^{i φ̃_k Z}` and `e^{i φ̃_k Z⊗Z}`) is transparently stated on `PROOF.md` l. 40; Remark 1 extends to any fixed `δ ∈ (0, π/2)`, `S ⊂ [δ, π - δ]`.

## 2. Independent Exact Verifier
- **Script:** `targets/aaronson-0806.0450-finite-qma1-tradeoff/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `sympy` + `fractions.Fraction`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/aaronson-0806.0450-finite-qma1-tradeoff/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified:
  - Part 1 determinant multiplicity `g(z) = z^{2TN} det(I_N - Ẽ(z))` on `T=1, Q=0` (`S = {π/2, 3π/2}`, sharp) and non-diagonal `T=1, Q=1` controlled-`U(θ)` verifier (`deg <= 4TN`, `g(1) > 0`, `g(z_0) = g'(z_0) = 0`).
  - Part 2 conjugation `e^{-iπ/4 Z} U(θ) e^{iπ/4 Z} = W(cos θ)`, `p(x)` bounds (`M = 1..4`), and explicit 2-qubit real-part LCU circuit `C_A(θ)` with exact QSP phases for `S = {π/2}` (`p(x) = x^2`) and `S = {arccos(1/√3)}` (`p(x) = (3x^2 - 1)/2`).
  - Remark 1 Chebyshev filter (exact `sin δ = 3/5, cos δ = 4/5, K = 3`, `|p(x)| <= 1` on `[-1, 1]`) and Remark 2 `||U(θ) - I||_op = 2|sin(θ/2)|`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/aaronson-0806.0450-finite-qma1-tradeoff/verify.py`: exit `0`, zero floating point, prints `ALL VERIFICATIONS PASSED.`.
