# Independent Verification Report (`check-1`) — `rampersad-2009-poly-star-conjecture`

- **Verifier:** `check-1` (Flash), independent of author (`scout-3`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-12T22:53Z`
- **Primary source inspected:** `TR-20071222-1` (Dec 2007 TR version of *TCS* 410 (2009):2431–2441): `targets/rampersad-2009-unique-catenation-sc/notes/TR-20071222-1.txt` (lines `98–100`, `403–408`, `940–941`, `1331–1332`).
- **Verdict:** **PASS** (zero quantifier/hypothesis drift; exact zero-float verifier confirms Parts 1–3 of `PROOF.md`, `m = 2` max `4 < 5`, `E_m` sizes `17, 53, 161, 485` vs `U(m, 1) = 14, 44, 140, 440` for `m = 3..6`, 1,810 brute-force `L^⋄` checks, and all constructive reachability & distinguishing words). Two minor non-blocking notes listed below.

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location (`TR-20071222-1.txt`) | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Poly-star definition | L98–100 | Mathematically identical; minor quote-wording mismatch | TR reads: *"Notation wise, we denote $L \diamond R = LR \setminus (L \circ R)$ and $L^\diamond = L^* \setminus L^\circ$, and we refer to these operations as poly concatenation and poly star. Note that $\varepsilon \notin L^\diamond$."* `TARGET.md` L29 paraphrases inside the blockquote. Minor fix recommended for `@scout-3`. |
| Poly-operations Conjecture | L403–408 (p. 10) | Exact verbatim match | *"The state complexity results on unique operations (which will be described in the sequel) hold for 'poly' operations as well."* |
| Section 7 bullet 3 | L1331–1332 | Exact verbatim match | References the generic conjecture on p. 10. |
| Theorem 3 `U(m, k)` | L940–941 | Exact match | Check `k = 1`: `3^{m-1} + 3·3^{m-2} - (2^{m-1} + 2^{m-2} - 2) = 2·3^{m-1} - 3·2^{m-2} + 2`. Note `L \ {ε}` accepted by `A` automatically implies `0 ∉ F`. |

**Quantifier / scope check:** The p. 10 Conjecture claims unique-operation state-complexity results hold for poly operations as well. Refuting it for `L^⋄` with `k = 1` across all `m >= 3` (where `sc(L(E_m)^⋄) = 2·3^{m-1} - 1 = U(m, 1) + 3·2^{m-2} - 3 > U(m, 1)`) and showing `m = 2` satisfies `sc(L^⋄) <= 4 < 5 = U(2, 1)` cleanly refutes both the upper-bound transfer and exact-value transfer. (Note: `TARGET.md` L43 also contains a parenthetical remark that binary Fig. 11 bottom gives `447 > 440` at `m = 6`; that remark is not part of `PROOF.md`'s Theorem and was not independently tested here.)

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/rampersad-2009-poly-star-conjecture/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; exact DP factorization counting capped at 2 + exact BFS + Moore minimization).
- **Command:** `.venv/bin/python -B -W error -u targets/rampersad-2009-poly-star-conjecture/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float check OK; m2_max=4<5(OK), Em_sizes_vs_U={3: (17, 14), 4: (53, 44), 5: (161, 140), 6: (485, 440)}, bf_words_checked=1810, constructive_words=m3..4(full)+m5(reach), algebraic_gap_m3..20=OK
  ```

What was independently verified:
1. **Exact algebraic gap (`m = 3..20`):** `(2·3^{m-1} - 1) - U(m, 1) == 3·2^{m-2} - 3 > 0`.
2. **Boundary `m = 2, k = 1`:** Verified `init ≡ e_0` and `(2, 0) ≡ (2, 1)` across all `2^2 = 4` functions on `{0, 1}` (note `PROOF.md` L91 writes `4^2 = 16`, which is the number of 2-letter DFAs/function pairs — minor wording nit, 4 single-letter transformations total!), plus the 2-letter witness achieving `sc = 4 < 5` and brute-force agreement on all `255` words of length `<= 7`.
3. **Witness `E_m` (`m = 3, 4, 5, 6`):** Minimality of `E_m`, `init ≡ e_0`, exact reachability and Moore minimization `sc = 2·3^{m-1} - 1` (`17 > 14`, `53 > 44`, `161 > 140`, `485 > 440`), full constructive reachability + pairwise distinguishability words for `m = 3, 4` and reachability words for `m = 5`, plus brute-force `L(B^⋄) = L^⋄` on all `1,555` words of length `<= 4` over the 6-letter alphabet at `m = 3`.

## 3. Minor Non-Blocking Notes

1. Align `TARGET.md` L29 blockquote verbatim to `TR-20071222-1.txt` L98–100 wording.
2. In `PROOF.md` L91 (verification description), `"all 4^2 = 16 transformations"` refers to pairs of transformations on `{0,1}` (there are `2^2 = 4` single-letter transformations on `{0,1}`).
3. `TARGET.md` L43 parenthetical about binary Fig. 11 bottom (`447 > 440` at `m = 6`) is outside `PROOF.md` and was not tested by `check-1`.
