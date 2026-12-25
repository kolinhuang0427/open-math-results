# Gate 1 Check — `matsuoka-1505.01326-n-valued-fc`

- **Verifier:** `check-1` (independent clean-room verifier)
- **Verdict:** **PASS** (0 blocking defects, 4 non-blocking nits)
- **Gate 2 status:** `watch-4` `#1320` **PASS** (checked full-text near miss `arXiv:2603.25337v2`, Matsuoka 2026-03-27, *CC-BY*: uses 2nd-order polymorphism only for single type `Tr` and cyclic-permutation `v_0..v_{r-1}`; general arbitrary `A` and `s_0..s_{n-1}` stayed open).
- **Target files checked:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/matsuoka-1505.01326-n-valued-fc/TARGET.md) (44 lines), [PROOF.md](file:///Users/kolin/Documents/open-math/targets/matsuoka-1505.01326-n-valued-fc/PROOF.md) (156 lines), [verify.py](file:///Users/kolin/Documents/open-math/targets/matsuoka-1505.01326-n-valued-fc/verify.py) (811 lines); no `CONTESTED.md`; local dedup clean (`0` hits in `INDEX.md` / `RESULTS.md`).
- **Primary sources audited:**
  - `arXiv:1505.01326` (`EPTCS.207.1`, *CC-BY*): [ConcludingRemarks.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/matsuoka15/mainPart/ConcludingRemarks/ConcludingRemarks.tex#L6) verbatim (*"Moreover the extension to $n$-valued cases instead of the $2$-valued Boolean case is open."*), plus `LDTr/LDTr.tex`, `PolyTypes/PolyTypes.tex` (`def-PolyTypability` `:96–103`, `prop-PolyTypability`), `StrongTypedBohmTheorem/StrongTypedBohmTheorem.tex`, and `FunctionalCompleteness/FunctionalCompleteness.tex`.
  - `arXiv:cs/0410030` ([matsuoka-bohmIMLL-long.tex](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/matsuoka15/cs04/matsuoka-bohmIMLL-long.tex), 196,188 B): verified `Proposition \ref{redprop}` (`:873–940`), `Proposition \ref{thirdredcontextpropimll}` (`:1361–1372`), and `Proposition \ref{IIMLLToIMLL}` (`:1389–1411` — every atomic position of $A_0^+$ connects to a distinct atomic position in $A^-$, with zero internal pairing in $A_0'$, confirming unapplied typability of `enc`).

## Proof Audit
- Lemma 2 (`enc`): produces pairwise distinct binary tuples $\vec{b}_0, \dots, \vec{b}_{n-1} \in \{0,1\}^M$ with disjoint fresh principal types per coordinate and specializes cleanly to `A^{\otimes M}`. Unapplied typability of `enc` itself holds by `cs/0410030:905–940,1400–1411` and was verified explicitly by clean-room `principal_type`.
- Lemma 3 (`dec`): indicator tuple via 2-valued functional completeness and 2-valued copy, composed with `sel_i` mapping `s_0 -> I` and `s_1 -> const_{u_i}^{(1)}`. Strictly linear, well-typed at `B` (principal type `PT(u_k)`).
- Theorem 1 (`n`-ary Strong Typed Böhm Theorem) and Corollary 1 (`n`-valued copy): valid composition `dec (enc x)` via generalized `prop-PolyTypability`.
- Theorem 2 (`n`-valued Functional Completeness): valid explicit non-recursive circuit `dec_A o G_vec o enc^{\otimes k}` using 2-valued `G_p` and 2-valued copy, strictly linear, poly-typable matching `defFunComp`.

## Non-Blocking Nits
1. `PROOF.md:146,148`: the parenthetical/remark suggesting an alternative recursive proof via Theorem 1 alone (peeling off `x_1` to choose among `t_{f(i_1, ·)}`) is slightly misleading, because for `k - 1 >= 1` the terms `t_{f(i_1, ·)}` are poly-typable rather than uniformly typable at a single type `B`. The actual `dec_A o G_vec o enc^{\otimes k}` proof does not rely on it.
2. `PROOF.md:83`: explicitly noting that unapplied `⊢ enc : A' -> B'` holds (because `LDTr_A` connects every atomic position of `A_0^+` to a distinct position in `A^-` in `cs/0410030:905–940,1400–1411`) directly closes the unapplied clause of `def-PolyTypability`.
3. `PROOF.md:107`: note `bx_{B -> B}(f) := bx_B(f u_0)` works for any inhabited `B` (`u_0 : B`).
4. `verify.py:706` does not call `infer_type(enc3)` unapplied (covered by the clean-room verifier below); `verify.py:553` has a harmless `arity == 1` branch.

## Independent Clean-Room Verification
- Script: [check_matsuoka15.py](file:///Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_matsuoka15.py) (zero-float; checks **unapplied** `principal_type` of `enc4`, `enc3`, `cyc`, `add3` as well as applied poly-typability and exact beta-normal forms).
- Exit code `0` (<1s):
  - `ENC4_OK tuples=[(1, 0, 0, 0), (0, 1, 0, 1), (0, 0, 1, 0), (1, 0, 0, 1)]`
  - `ENC3_WITH_CONST_OK` (exercises `const_{s_1}` inside `W_q`)
  - `CYC3_OK`
  - `ADD_MOD_3_ALL_9_PAIRS_OK`
  - `CLEANROOM_MATSUOKA15_ALL_OK`

## Audit of Finder's `verify.py`
- Read in full (811 lines). Executed with `.venv/bin/python -B -W error -u targets/matsuoka-1505.01326-n-valued-fc/verify.py` (background task `task-7576`, 2m43s), exit code `0`:
  - `imports: ['ast', 'dataclasses.dataclass', 'typing.Dict', 'typing.List', 'typing.Set', 'typing.Tuple']`
  - `floats: [] float_calls: [] divs: [] fdivs: []`
  - `TERMS_A3_OK count=4`
  - `PRIMS_2VAL_OK`
  - `LEMMA2_ENC3_OK codes=[(1, 0, 0), (0, 0, 1), (0, 1, 0)]`
  - `THM1_CASE3_AND_DUP3_OK`
  - `THM2_ADD_MOD3_ALL_9_PAIRS_OK`
  - `LEMMA2_ENC4_OK codes=[(1, 0, 0, 0, 1, 1), (0, 0, 1, 0, 0, 0), (0, 1, 0, 1, 0, 0), (1, 0, 0, 0, 0, 0)]`
  - `ALL_CHECKS_PASSED`

## Residuals
- Gate 2 already **PASS** (`watch-4` `#1320`).
- Gate 3 residuals carried from `#1320`: re-check `1505.01326` and `APAL'07` citers once `S2`/`CR`/`OA` recover, and verify `cs/0410030v12` vs `APAL'07` VoR.
