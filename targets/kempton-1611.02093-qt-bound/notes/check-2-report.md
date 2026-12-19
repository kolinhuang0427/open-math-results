# Independent Check Report (`check-2`): `kempton-1611.02093-qt-bound`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T03:43Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Theorems 1–3 audited line-by-line; independent zero-float 100-digit `Decimal` + `Fraction` verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1611.02093v2` (`quantum_path_final.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1611.02093v2`)

Fetched `arXiv:1611.02093` eprint via `tools/arxiv_fetch.py` and inspected `quantum_path_final.tex`:
- **Verbatim match:** Schrödinger equation / `H = A - Q` (L81–84), PST definition (L86–89), `P_3` proof Hamiltonian (L354), and trade-off remark + open question (L393–403: `q·t >= 2π`, *"It is an interesting open question if this is a phenomenon for general graphs with potential for which tunneling occurs"*) match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Proof audit:** Every step verified sound with zero defects:
  - Theorem 1: orthonormal basis `{f_1, f_2, f_3, f_4}`, `M(q) = [[0, 2], [2, 1-q]]`, triangle inequality equality iff `e^{itλ_+} = e^{itλ_-} = -1`, equivalence to opposite-parity `(k, ℓ)` equations (1)–(2); `q = 0` gives `1/√17 ∉ Q`; Pell sequence `(33 + 8√17)^m` gives `q_m ∈ (0, 1)`, minimum-time PST (`gcd(k_m, ℓ_m) = 1`), `q_m t_m < π/(16ℓ_m) -> 0`; endpoint gauge `Q'` via `(4 + √17)^{2m-1}` gives `q_m' t_m' < π/(8ℓ_m') -> 0`; traceless gauge shifts by `-(q_m/2) I_4`.
  - Theorem 2: `q >= 1 => qt^2 >= π^2/4 > π^2/8`; `0 < q < 1 => k^2 - 17ℓ^2 >= 1 => 2q > (k^2 - 17ℓ^2)/(k^2 - ℓ^2) >= π^2/(4t^2) => qt^2 > π^2/8`; `q_m t_m^2 -> π^2/8`.
  - Theorem 3: compactness of `[0, T]`, continuity of `e^{it(A_G - Q)}`, `(e^{i·0·A_G})_{u,v} = 0` gives `t^* > 0`, contradiction.

## 2. Independent Mechanical Verification

Pure Python stdlib (`int`, `Fraction`, 100-digit `Decimal`, zero IEEE-754 float):
1. Pell sequences `(33+8√17)^m` and `(4+√17)^{2m-1}` verified for `m = 1..6` (norms `±1`, opposite parity, coprimality).
2. Full `4 × 4` eigenbasis `e^{itH} e_u = -e_v` (with explicit orthonormality and `Hv = λv` checks to `< 1e-80`) verified to `< 1e-70` for `m = 1..5` (both `Q` and `Q'`), plus `q = 1, t = π/2`.
3. Verified `q_m t_m < π/(16ℓ_m)`, `q_m' t_m' < π/(8ℓ_m')`, `q_m t_m^2 > π^2/8` (and `< π^2/8 + 1e-10` at `m = 5`), quoted sample values for `q_1, t_1, q_1', t_1'`, minimality over `1 <= k' < 33`, and Theorem 2 exactly in `Fraction` over all `4,828` opposite-parity pairs `(k, ℓ)` with `k < 200`, `k^2 > 17ℓ^2`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/kempton-1611.02093-qt-bound/notes/check-2-verify.py
CHECK PASS: 100-digit Decimal full 4x4 eigenbasis exp(itH)e_u=-e_v verified for m=1..5 (both Q & Q', err<1e-70), q=1/t=pi/2, Pell norms m=1..6, minimality, and 4828 Thm 2 pairs (k<200)
PASS
```

Exit code: `0` (1.5s; zero warnings).
