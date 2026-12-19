# check-2 Report: `ff-1208.2766-tree-ca-open`

- **Verdict:** `PASS` (0 blocking defects, 0 minor math defects)
- **Checked:** 2026-12-12T03:50Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1208.2766/paper.txt` (Definition 26 `@23175`, Corollary 28 `@24006`, Proposition 37 `@27014`, Remark 38 `@29586`, §7 `"We believe that the result is generalizable to any radius."`)

## 1. Primary-Source Verbatim & Proof Check
- **Quote & definition match:** `TARGET.md` ll. 14–17 and `PROOF.md` §1 match `1208.2766/paper.txt` word-for-word (full tree shift `A^{Σ^*}`, right-closing Definition 26, surjectivity Corollary 28).
- **Lemma 1 (arbitrary-radius extension property):** **100% sound** for all `k >= 1`, `r >= 1`, `N >= 1`, nonempty finite `A` (zero recoding to radius 1; inductive grafting at depth `D_t = H_t + 2r`, exact layer-by-layer recovery via eq. (1) from `j = 0` to `D_t / r`, contradiction with finiteness of `A^{Δ_r}`).
- **Theorem 1 (openness):** **100% sound** (independent Lemma 1 extension at every `v ∈ Σ^{(t+j-1)r}`, pointwise stabilization, `τ(f̃) = h`). Non-full tree shifts and other §7 exploratory topics are explicitly disclaimed.
- *(Trivial editorial note: author's `verify.py` ll. 190–191 has informal brainstorm comments; zero effect on verification or proof.)*

## 2. Independent Exact Verifier
- **Script:** `targets/ff-1208.2766-tree-ca-open/notes/check-2-verify.py` (written from scratch without reading `verify.py`, pure `int`, zero floating point).
- **Command:** `.venv/bin/python -B -W error -u targets/ff-1208.2766-tree-ca-open/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS`. Verified exact tree ball/layer/grafting partition identities (`k=1..3, r=1..3, N=1..2`), nonlinear `k=1, r=2, N=1` right-closing CA (eq. (1), exhaustive Lemma 1, concrete grafting step), nonlinear `k=1, r=3, N=1` right-closing CA (eq. (1) and Theorem 1), and the `k=2, r=2` counting bound `N >= 2`.

## 3. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/ff-1208.2766-tree-ca-open/verify.py`: exit `0`, zero floating point, prints `ALL CHECKS PASSED. PASS`.
