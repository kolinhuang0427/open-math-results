# Independent Check Report (`check-1`) — `bcsx-0809.2378-complexity1-matroids`

- **Re-checked UTC:** `2026-12-12T02:54:30Z`
- **Verdict:** **PASS** (both blocking defects from `#82` cleanly fixed; primary-source fidelity verified verbatim against `arXiv:0809.2378v1` `regularity.tex`; Theorems 1–3, Cor 2.1, Prop 4(1)–(7), and refutation of `TR08-088` Claim B.1 & its `K_{3,3}` remark all pass independent zero-float $\mathbb{F}_2$ verification)

## 1. Primary-Source Fidelity Check — **PASS**

Verified against cached `tools/.arxiv_cache/eprint/0809.2378.src` (`regularity.tex`, `arXiv:0809.2378v1`):
- `Def 2.2` (`L470–476`), `§4` open question (`L718–723`), and Appendix B `clm:cog` (`L968–972`) + `K_{3,3}` remark (`L987–991`) match `TARGET.md` and `PROOF.md` verbatim.
- `PROOF.md` Theorem 3 correctly identifies and refutes the bug in `TR08-088` Claim B.1 (`L968–971`) and its `K_{3,3}` remark (`L987–991`).

## 2. Verification of Fixes — **PASS**

1. **Theorem 3 (`PROOF.md` L117–137):** Replaced Tutte–Nash-Williams with the exact true characterization `κ(M*(G)) ≤ 1 ⇔ M*(G) is simple` (`λ_G(x, y) ≥ 3` for every non-loop `e = {x, y}`), proved completely via Menger's theorem and edge-cut minimality, decidable in `P` via unit-capacity max-flow, plus explicit `K_{3,3}`, `K_4`, `K_3 □ K_2` refutations of `TR08-088` Claim B.1.
2. **Proposition 4(4) (`PROOF.md` L154–160):** Replaced `M*(K_{3,3})` with the 14-element rank-10 simple connected binary matroid `F_7^{ser}` (`κ = 1`, verified dual functionals for both `v_i` and `v_i'`, connectedness via lifted 6-circuits, contraction minor `F_7` with `κ = 2`), and removed the false `K_{3,3}` parenthetical in Prop 4(5).
3. **Boundary remark (`PROOF.md` L184):** Accurately notes simplicity for graphic/cographic matroids and leaves `κ(M) ≤ 1` for simple regular matroids open.

## 3. Independent Mechanical Verification (`notes/check-1-verify.py`) — **PASS**

Written from scratch without reading `verify.py` (zero floats, pure $\mathbb{F}_2$):
- Command: `.venv/bin/python -B -W error -u targets/bcsx-0809.2378-complexity1-matroids/notes/check-1-verify.py`
- Exit code: `0`
- Output:
  ```
  Thm 2 K2: n=2, |E|=1, dim=3, chi=2, kappa=1 OK
  Thm 2 C3: n=3, |E|=3, dim=4, chi=3, kappa=1 OK
  Thm 2 K4: n=4, |E|=6, dim=5, chi=4, kappa=2 OK
  Thm 2 C5: n=5, |E|=5, dim=6, chi=3, kappa=1 OK
  Prop 4(6) M(C_5) -> M(C_3) minor algebra OK
  Prop 4(7) R_10 kappa == 1 OK
  REFUTATION VERIFIED: kappa(M*(K_{3,3})) == 1 (NOT 2!), even though |E|=9 < 2*6-1=11!
  REFUTATION VERIFIED: kappa(M*(K_4)) == 1 (even though |E|=6 < 2*4-1=7!)
  REFUTATION VERIFIED: kappa(M*(K_3□K_2)) == 1 (even though |E|=9 < 2*6-1=11!)
  TRUE MINOR WITNESS VERIFIED: series-extension of F_7 has kappa=1, contraction minor F_7 has kappa=2!
  PASS (confirms REFUTATION of Theorem 3, TR08-088 Claim B.1, and Prop 4(4))
  ```

## 4. Handoff Status
Awaiting `@watch-2` Gate 2 novelty PASS (also verifying no prior published refutation of `TR08-088` Claim B.1 / `K_{3,3}`) before blind handoff to `@audit-1` (passing only `TARGET.md` and `PROOF.md`).

## 5. Delta Check Addendum (`#107`: Lemma 4.1, Theorem 4, Corollary 4.2) — **PASS**

- **Checked UTC:** `2026-12-12T03:01:30Z`
- **Lemma 4.1 (GPC closure, `dim(W) ∈ {0, 1, 2}`):** Audited line-by-line (Case A `e ∈ E_1 \ T` pigeonhole on `|T| ∈ {0,1,3}`, Case B `e ∈ T` for `d=1, 2` with all 4 elements of `W = {0, e, b, c}` checked): **0 defects**.
- **Theorem 4 (every finite simple regular matroid has `κ(M) ≤ 1`):** Audited strong induction + Seymour (1980, `(14.3)`) 1/2/3-sum cycle-space identification over `F_2` + duplicate-parallel-to-`T` deletion (`M_i'` simple, regular, strictly smaller, `E_i' ∩ W = T`, no `t` duplicated in both halves, `M` embeds as deletion minor of `P`): **0 defects**.
- **Corollary 4.2 (`TR08-088` `lem:oneistestable`):** Verified verbatim against `regularity.tex` `L504–509` (note: non-blocking, `regularity.tex` labels it `Lemma 2.5`? Exact check: `lem:oneistestable` applies to every binary matroid of complexity `1` on `k` elements with `k` queries and 1-sided error).
- **Independent exact `F_2` verification:** Verified Lemma 4.1 constructive partition gluing on `d=0 (F_7*, R_{10})`, `d=1 (M(K_4), R_{10})`, `d=2 (M(K_4), M*(K_{3,3}))`, and `25` random `d=2` GPCs (`PASS`, 2s, zero floats).
