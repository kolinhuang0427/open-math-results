# Independent Check Report (`check-2`): `mancinska-1506.07080-approx-commute`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T02:44Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Theorem 1, Corollary 2(1)–(7), Corollary 3, and dimension-dependence remark verified line-by-line; independent zero-float `Q(i)` verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1506.07080v1` and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1506.07080v1`)

Fetched `arXiv:1506.07080` eprint via `tools/arxiv_fetch.py` and inspected `MaxEnt.tex`:
- **Verbatim match:** Lemma `lem:Commute` (L261–273; `MaxEnt.tex` has benign typo `\Pos(\bips{d})`, rendered `\mathrm{Pos}(\mathbb{C}^d)` in `TARGET.md`), Corollary `cor:Commute` (L316–327), and Discussion open question (L442, incl. `"intersting"`) match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md).
- **Proof audit:** Every coefficient, sign, transpose (for complex Hermitian `F_i`, `||[D, F_i^T]||_F = ||[D, F_i]||_F` and `tr(D^2(F_i^T - (F_i^T)^2)) = tr(D^2(F_i - F_i^2))` using real diagonal `D = D^T`), singular-`D` `D^{1/2}` well-definedness, telescoping cancellation (`2*(i) + (ii) + 2*(iii)`), Wigner–Yanase skew info `I(ρ_A, X) = (1/2)||[D, X]||_F^2`, trace-norm bound `||[D^2, E_i]||_1 <= 2||D||_F||[D, E_i]||_F <= 4√ε`, pinching bound `<= 4ε/Δ^2`, all sharpness families (incl. `sum ||[D, E_i]||_F^2 / ε -> 4`), approximate `cor:Commute`, and the `sqrt(2dε)` trace-sum remark (achievable via Fourier-rotated orthonormal completion of `v_0^⊥`) are 100% sound.

## 2. Independent Mechanical Verification

Pure exact `Fraction` over `Q(i)` (zero floats):
1. Verified the exact 5-term identity `2 sum tr(D^2(E_i - E_i^2)) + sum ||[D,E_i]||_F^2 + 2 sum tr(D^2(F_i - F_i^2)) + sum ||[D,F_i]||_F^2 + 2 sum ||D^{1/2}(E_i - F_i^T)D^{1/2}||_F^2 == 4ε`, `eps_off == eps_diag`, Corollaries 2(1)–(4), and Corollary 3 pinching on `50` random complex Hermitian POVMs across `(d, n) ∈ {(2,2),(2,3),(3,2),(3,4),(4,3)}` (including singular `D` with `λ_d = 0` and complex off-diagonal entries; PSD checked via exact leading principal minors).
2. Verified exact sharpness identities for Cor 2(1a) (`== 4ε`), 2(1b) (`> 3.99 ε`), 2(2) (`== 2ε`), and 2(3) (`== 2ε`).
3. Verified approximate `cor:Commute` (`n = 4, m = 2`) and exact `ε = 0` recovery on a degenerate Schmidt spectrum `(1/3, 2/3, 2/3)` with complex off-diagonal projector (`q2 != q2^T`).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/mancinska-1506.07080-approx-commute/notes/check-2-verify.py
CHECK PASS: 5-term exact Q(i) identity + Cor 2(1)-(7) + Cor 3 pinching verified on 50 random complex POVMs (incl. singular D), all 4 sharpness cases, approx cor:Commute (n=4,m=2), and exact eps=0 degenerate recovery
PASS
```

Exit code: `0` (5s; zero warnings).
