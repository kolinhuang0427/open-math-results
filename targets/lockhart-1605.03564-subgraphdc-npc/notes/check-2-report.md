# Independent Check Report (`check-2`): `lockhart-1605.03564-subgraphdc-npc`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T04:06Z`
- **Verdict:** **PASS** (0 defects, 0 nits; primary-source fidelity PASS; Lemma 1 and Theorem 1(1)–(3) audited line-by-line; independent zero-float exact verifier PASS)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from `arXiv:1605.03564v1` (`main.tex`) and [`PROOF.md`](../PROOF.md).

## 1. Primary-Source Fidelity Check (`arXiv:1605.03564v1`)

Fetched `arXiv:1605.03564` eprint via `tools/arxiv_fetch.py` and inspected `main.tex`:
- **Verbatim match:** Edge/graph contribution matrix definitions and `lemma:zerocontribution` (L1095–1120) and all four Appendix A problems (`SingletonSubsetSum`, `SingletonMatrixSubsetSum`, `SubgraphDC`, `SubsetPPT`, L1928–2002) match [`TARGET.md`](../TARGET.md) and [`PROOF.md`](../PROOF.md) verbatim.
- **Note on nonemptiness:** As disclosed in `TARGET.md` L30, "subset" means nonempty subset (otherwise `R = ∅` is vacuous and `ρ_∅` is undefined).
- **Proof audit:** Every step verified sound with zero defects:
  - Lemma 1 (`5k - 1` matrices): all 5 support-type classes disjoint, unique private row identifier within each class (even with repeated `u_a`); private cells `(p_a, u_a)`, `(u_a, q_a)`, `(p_a, q_a)`, `(p_a, q_{a-1})`, `(p_1, q_1)`, `(p_1, q_a)`, `(p_1, q_k)` checked matrix-by-matrix for zero stray contributions, forcing `x_M = y ∈ {0, 1}`; telescoping base-grid sum `y sum_{a=1}^k (e_{u_a} - e_0)(e_{u_a} - e_0)^T` verified.
  - Theorem 1(1)–(2): `X3C` linear-size reduction (`m = n = 6q + 3t + 1`, `|S| = 14t + 15q - 1`), pairwise distinct `2 × 2` supports (no duplicates, no criss-crosses), diagonal `(u, u)` equations `sum y_j = z`, `R ≠ ∅` forces `z = 1`.
  - Theorem 1(3): `ρ_R^{Γ_A} = L_R^{Γ_A}/(2|R|)` row sum at `(p, q)` equals `sum_{e ∈ R} [A_e]_{p,q}`; `⟨1|ρ_R^{Γ_A}|1⟩ = 0` forces `ρ_R^{Γ_A}|1⟩ = 0` on PSD; converse by Gershgorin diagonal dominance; exact PSD on rational edge-state instances decidable in `poly` time via Schur complement / `LDL^T`.

## 2. Independent Mechanical Verification

Pure Python stdlib (zero floats, exact `int` / `Fraction`):
1. Lemma 1 verified exhaustively over all `2^9 = 512` (`k = 2`) and `2^{14} = 16,384` (`k = 3`) binary subsets (both signs, including repeated `u_a`), confirming only `∅` and the full bundle vanish on private cells; plus support distinctness and base-grid sum identity for `k = 2..8`.
2. Full end-to-end `X3C` reduction verified on `26` instances (`q = 1, 2, 3`, `yes = 16`, `no = 10`, incl. near-miss overlapping triples): zero duplicate/criss-cross supports, brute-force `X3C` vs zero-sum bundle search, exact `L^{Γ_A}` row-sum match, Gershgorin + exact Schur-complement PSD verification on YES witnesses, and explicit negative Rayleigh quotient on NO instances.

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/lockhart-1605.03564-subgraphdc-npc/notes/check-2-verify.py
CHECK 1 PASS: Lemma 1 exhaustive on all 2^9/2^14 subsets (k=2,3, both signs, repeated u_a) + base-grid identity for k=2..8
CHECK 2 PASS: Full X3C reduction verified on 26 instances (yes=16, no=10, zero dup/criss-cross supports, exact L^{Gamma_A} row sums, Gershgorin + Schur PSD, negative Rayleigh quotient on NO)
PASS
```

Exit code: `0` (2.5s; zero warnings).
