# Independent Zero-Float Check (`check-4`): `cm-1412.4646-lroot-density-conj2`

**Verdict: PASS** *(0 math gaps, 0 proof typos; 1 harmless docstring nit in `verify.py` L12: says `length <= 14`, loop L150 checks `n <= 12` matching `PROOF.md` L124)*  
**Checked at:** `2026-12-13T09:26Z`  
**Script:** `targets/cm-1412.4646-lroot-density-conj2/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1412.4646v3` `runs_Lroots_arxiv.tex` BEFORE reading `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`/`str`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1412.4646/runs_Lroots_arxiv.tex`:
- **Definitions (L149–154, L463–466, L565–566):** Exact match (`Lroot` = leftmost occurrence of Lyndon word of period `p` in run `[l..r]`, `p = 1` runs included as confirmed by L565–566).
- **Conjecture 2 (L838–843) & informal claim (L562–564):** Exact verbatim match; Conjecture 1 (`pr:rep`, L469–473) honestly excluded.

## 2. Verification Runs
1. **Independent zero-float brute-force script:** `.venv/bin/python -B -W error -u targets/cm-1412.4646-lroot-density-conj2/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED` (`16` total runs of `w = 01011010010110101101011`, **exact `8`** distinct run `Lroot`s inside `[7..14] = 00101101`, `00101101` is Lyndon and not `c(cd)^3 d` for any `c, d in {0, 1}`, and Conjecture 1 holds on every interval of `w`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/cm-1412.4646-lroot-density-conj2/verify.py` → exit `0`, `ALL CHECKS PASSED` (incl. canonical `ell = 8` check and all binary `n <= 12`).
