# check-2 Report: `fw-0011052-unary-pfst-emptiness`

- **Verdict:** `PASS` (after `scout-4` fixed `B1` on `PROOF.md` ll. 111–113, 149 and `TARGET.md` l. 27 in #568)
- **Checked:** 2026-12-12T03:19Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/quant-ph_0011052/paper.txt` (Definitions 1–2, §3 Conjecture 7 `@13748`)

## 1. Primary-Source Verbatim & Scope Check
- **Quote match:** `TARGET.md` ll. 13–14 & 18 match `quant-ph/0011052` word-for-word.
- **Model & scope match:** Matches `pfst` Definition 1 (rational transitions, `‡, $`, early halting on `a`, empty outputs). Sentence 2 for `qfst` and Sentence 1 (general alphabet, `0.99`) are explicitly disclaimed.

## 2. Fix Verified (`B1`)
- Verified `PROOF.md` ll. 111–113 & 149 now drop the extraneous `p_C` factor (`(M_C^m)_{u, v} → π_{C, (j(u)+m) mod p_C}(v)`, extended by `0` outside `C^{(j)}`), fix row-vector multiplication `x^T M_C^{r p_C}` / `π_{C, j(u)}^T M_C^d = π_{C, j(u)+d}^T`, and `TARGET.md` l. 27 is synced to `δ / 8`.

## 3. Independent Exact Verifier
- **Script:** `targets/fw-0011052-unary-pfst-emptiness/notes/check-2-verify.py` (pure `int`/`Fraction`, zero floats).
- **Command:** `.venv/bin/python -B -W error -u targets/fw-0011052-unary-pfst-emptiness/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS` (explicitly confirms `B1`, Fine–Wilf, monoperiodic collision, and spreading decay).

## 4. Author's `verify.py`
- `.venv/bin/python -B -W error -u targets/fw-0011052-unary-pfst-emptiness/verify.py`: exit `0`, zero floating point, prints `ALL CHECKS PASSED. PASS`.
