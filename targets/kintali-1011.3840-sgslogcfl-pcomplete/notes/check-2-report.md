# Independent Check Report (`check-2`): `kintali-1011.3840-sgslogcfl-pcomplete`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T03:52Z`
- **Verdict:** **PASS** (primary-source fidelity PASS on `arXiv:1011.3840v1`; Lemmas 1–4, Theorem 1, Corollary 2, and Step 6 error diagnosis audited line-by-line; independent zero-float exact verifier PASS; 1 tiny non-blocking wording nit in Lemma 4's coset graph `K`)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1011.3840v1` (`arXiv-RealPaths.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1011.3840v1`)

Inspected `tools/.arxiv_cache/eprint/1011.3840v1.src` (`arXiv-RealPaths.tex`):
- **Verbatim match:** `defn:symgapreal` (L415–424), `SGUSTREAL` and `SGSLogCFL` boxes (L428–434), `cor:symmetric-square` (L677–679), `StandardHook` / `GapHook` defects (L733, L746–747), `thm:parallel-log2n` (L776–778), `thm:sgslogcfl-space-lognloglogn` (L837–839), and §8 Open Problems Bullets 1 & 5 (L853, L861) all match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Note on Rev. 2:** We inspected `arXiv:1011.3840v1` directly; `TR10-158` Rev. 2's `SGUSTREAL(POLY)` note was separately checked by `gate2-1` (`#194`).
- **Proof audit:** Every lemma and reduction verified sound:
  - Lemma 1: `(E0, P1, P2)` monochromatic equivalence relation coincides with `defn:symgapreal` (both directions checked, incl. `s = t` and edge symmetry); union-find membership in `P`.
  - Lemma 2 (`MCVP <=_L FGMP`): completeness induction exact; soundness partial-injection construction `σ_a` on `Ω` checked arc-by-arc for ALL gate types (`OR`, `AND` with `u∈T,v∈F`, `AND` with `u∈F` and any `v`): zero source or target collisions (`u < v` prevents `p_i`-source collision), every generator word fixes `0`, `0 · x_N = p_N ≠ 0`, and all words in `S ∪ {x_N}` are nonempty and freely reduced (lengths `1, 4, 13`).
  - Lemma 3 (`FGMP <=_L FGMP(F_2)`): `ψ(a_j) = a^j b a^{-j}` (`1 <= j <= r`) injective on reduced words, images reduced of length `>= 3`, logspace computable.
  - Lemma 4 (`FGMP(F_2) <=_L SGUSTREAL_{k=2, no-eps, bipartite}`): simple bipartite graph, `k = 2`, zero `ε`-edges, logspace; completeness via partial bijections `τ_a, τ_b` on `Q_{base}`; soundness via right-coset graph `K` (`(Hg, 0)` / `(Hg, a)` / `(Hg, b)`), checking `l_j = a^{-1}, b^{-1}` reversals verbatim.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats):
1. Lemma 1: closure `(E0, P1, P2)` matches direct `defn:symgapreal` pair closure on `60` random graphs (`k = 1..3`, `n = 2..8`).
2. Lemma 2 & Lemma 3: `120` random MCVP circuits (`N = 2..12`, `58` true with explicit subgroup-product completeness witness, `62` false with full `Sym(Ω)` collision-free partial-injection soundness check + `0·w = 0`); `200` random nonempty reduced words under `ψ` (`r = 1..6`).
3. Lemma 4 end-to-end: `24` random MCVP circuits (`N = 2..6`, `13` true, `11` false) compiled through `MCVP -> FGMP -> FGMP(F_2) -> SGUSTREAL_{k=2, no-eps, bipartite}` verifying simplicity, bipartiteness, zero `ε`-edges, `k = 2`, and `s ≡ t ⇔ val(N) == 1`; plus explicit `a ∈ H` edge case (`H = ⟨a^2, a^3⟩`).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/kintali-1011.3840-sgslogcfl-pcomplete/notes/check-2-verify.py
CHECK 1 PASS: Lemma 1 (E0,P1,P2 == defn:symgapreal) verified on 60 random graphs (k=1..3)
CHECK 2 PASS: Lemma 2 verified on 120 random MCVP circuits (true=58, false=62; zero Sym(Omega) collisions, all generators fix 0); Lemma 3 verified on 200 reduced words
CHECK 3 PASS: End-to-end MCVP -> SGUSTREAL_{k=2,no-eps,bipartite} matched on 24 circuits (true=13, false=11) + a-in-H edge cases (<a^2,a^3>)
PASS
```

Exit code: `0` (1s; zero warnings).

## 3. Minor Non-Blocking Nit

- [`PROOF.md`](../PROOF.md) L210–219: if `a ∈ H` (so `Hga = Hg`) or `b ∈ H`, `(Hg, 0)` and `(Hg, a)` have both a `push` and a `pop` edge between them; describing `K` as a symmetric `(push, pop)`-labeled multigraph (or directed relation `((x, y, push) ∈ E_K ⇔ (y, x, pop) ∈ E_K)`) handles that case verbatim with zero change to L232 determinism.
