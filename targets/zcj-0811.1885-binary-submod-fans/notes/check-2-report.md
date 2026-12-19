# Independent Check Report (`check-2`): `zcj-0811.1885-binary-submod-fans`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T03:30Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Steps 1–4 audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:0811.1885v1` (`zcj08arxiv.tex`) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md).

## 1. Primary-Source Fidelity Check (`arXiv:0811.1885v1`)

Fetched `arXiv:0811.1885` eprint via `tools/arxiv_fetch.py`, decompressed gzipped `zcj08arxiv.tex`, and inspected `def:upperfan` (L515–560), `ex:upperfanpoly` (L627–638), `Cone(Γ)` (L340–350), and Conjecture 20 (L1188–1190):
- **Verbatim match:** Conjecture 20 (`Γ_{sub,k} ∩ ⟨Γ_{sub,2}⟩ = Cone(Γ_{fans,k})`) and `def:upperfan` (incl. `F = ∅` giving `-2` and `|F| = 1` giving `-2 · 1_{x >= a}`) match [`TARGET.md`](../TARGET.md) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md) verbatim.
- **Proof audit:** Every step verified completely with zero defects:
  - Step 1: `g(x, y) = y(5 - x_1 - x_2 - x_3 - x_4 - 4x_5)` uses 1 auxiliary variable, finite integer weights, zero `∞` relations, all quadratic coefficients `<= 0` (`∈ Cone(Γ_{sub,2})`), and `min_{y ∈ {0,1}} g(x, y) = f^*_k(x)`.
  - Step 2: `⟨∧, ∨⟩` multimorphism preservation of submodularity (also checked directly on all `32^2 = 1,024` pairs).
  - Step 3: `λ̃(x) = 12 W(x_5, w) / C(4, w)` is integer-valued (`C(4, w) ∈ {1, 4, 6}` divides `12`), matches the per-point table verbatim, satisfies `⟨λ̃, 1⟩ = ⟨λ̃, x_i⟩ = 0` (`Mod_5`), `⟨λ̃, f^*⟩ = -12 < 0`, and `⟨λ̃, φ⟩ >= 0` on all `925` fans in `Γ_{fans,5}`.
  - Step 4: Restriction `Rψ(x_1..x_5) = ψ(x_1..x_5, 0..0)` preserves `f^*`, `Mod`, and maps every fan in `Γ_{fans,k}` into `Cone(Γ_{fans,5}) ∪ {0}` (all 8 subcases verified).

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats, exact `int`), enumerating **every** upper and lower fan directly from `Definition def:upperfan` via pairwise-disjoint nonempty subsets of `v` (no `S_4`-orbit reduction):
1. Verified `f^*(x) == min_y g(x, y)`, submodularity of `g` on all `64^2 = 4,096` pairs, and submodularity of `f^*` on all `32^2 = 1,024` pairs.
2. Verified `λ̃` table, `⟨λ̃, Mod_5⟩ = 0`, `⟨λ̃, f^*⟩ = -12`.
3. Enumerated all `463` upper + `463` lower = `925` distinct fans on `{0, 1}^5`: verified all `925` are submodular and satisfy `⟨λ̃, φ⟩ >= 0` (`85` tight).
4. Enumerated all `5,195` distinct fans on `{0, 1}^6` and verified all restrictions to `x_6 = 0` satisfy `⟨λ̃, Rφ⟩ >= 0`.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/zcj-0811.1885-binary-submod-fans/notes/check-2-verify.py
CHECK PASS: f* in Gamma_sub,5 cap <Gamma_sub,2> (1 aux var, finite weights); <lam, Mod_5>=0, <lam, f*>=-12, <lam, phi>>=0 on all 925 fans (k=5, 463 upper + 463 lower, 85 tight) and all 5195 restricted fans (k=6)
PASS
```

Exit code: `0` (4s; zero warnings).
