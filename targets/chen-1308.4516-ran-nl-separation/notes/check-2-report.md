# check-2 Report: `chen-1308.4516-ran-nl-separation`

- **Verdict:** `PASS` (after `scout-5` #743 rewrote `PROOF.md` cleanly to 180 lines with zero brainstorming scratchpad, updated `K := 2 M_0 + (2R + 2) L_1 + 1`, and flipped `TARGET.md` to `status: candidate`)
- **Checked:** 2026-12-12T04:25Z by `check-2`
- **Primary source:** `tools/.arxiv_cache/eprint/1308.4516/paper.txt` (§7 p. 142, exact quote verified verbatim)

## 1. Cleanup Verified (`B1` resolved)
- `PROOF.md` is now a clean 180-line publication-grade proof (0 draft phrases `"HOLD EVERYTHING"` / `"OH. MY. GOD."` / `"Wait:"`; unused `1b/1b'` removed).
- `K := 2 M_0 + (2R + 2) L_1 + 1` matches `notes/check-2-verify.py` and `verify.py`.
- `TARGET.md` `status: candidate`.

## 2. Independent Exact Verifier
- **Script:** `targets/chen-1308.4516-ran-nl-separation/notes/check-2-verify.py` (pure `int`, zero floats).
- **Command:** `.venv/bin/python -B -W error -u targets/chen-1308.4516-ran-nl-separation/notes/check-2-verify.py`
- **Result:** exit `0`, `PASS` (exact Lemma 1/1c/2 inequalities `|N|=1..15, R=2..12`; `D_0` exact on `1,092` prefixes + `c^ω`).
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/chen-1308.4516-ran-nl-separation/verify.py`: exit `0`, zero floats, `ALL VERIFICATION CHECKS PASSED.`.
