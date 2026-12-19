# check-1 Report: `say-yakaryilmaz-1105.0165-l1-complement`

**Verdict:** `PASS` (Gate 2 PASS #419; ready for blind Pro audit)

## 1. Primary-Source Verbatim & Scope Check
- **Primary source inspected:** `tools/.arxiv_cache/eprint/1105.0165/QFA_Counter_-_Say_Yakaryilmaz_-_2011_-_Arxiv.tex` (`arXiv:1105.0165v2`, `latin-1`).
- **Verbatim match:**
  - Definitions of $L_{a,1}, L_{a,2}, L_{a,3}, L_{b,1}, L_{b,2}, L_{b,3}, L_1$ (Fig. 1), *simple* `rt1CA` ($D_c : Q \times \tilde{\Sigma} \to \{-1, 0, +1\}$), counter sign $\Theta = \{0, \pm\}$, and Open Problem 1 (*"Is the complement of $L_1$ context-free?"*): exact match with `TARGET.md` and `PROOF.md`.
  - Note: all four constructed machines only ever test $\theta = 0$ vs. $\theta \ne 0$, so they work identically under both $\Theta = \{0, \pm\}$ and $\Theta = \{-, 0, +\}$.
- **Scope check (`CHARTER.md` L15):** Complete affirmative resolution (`YES`) of Open Problem 1, plus explicit 18-state simple `rtP1CA` recognizing $L_1$ with negative one-sided error bound $3/4$ (breaking the proposed BFK01 fix). Error $1/4$, $L_2$'s `rtP1CA` status, and the 3 Conclusion open problems are explicitly disclaimed. Not partial progress.

## 2. Independent Exact-Arithmetic Verification
- Script: `notes/check-1-verify.py` (written from scratch directly from `QFA_Counter_-_Say_Yakaryilmaz_-_2011_-_Arxiv.tex` and `PROOF.md` without reading `verify.py`; strictly zero float and zero true division — pure `int` and `fractions.Fraction`).
- Command: `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1105.0165-l1-complement/notes/check-1-verify.py` → exit `0`, `PASS`.
- Coverage:
  - Exhaustive check on all $299{,}593$ strings of length $0 \dots 6$ ($196$ in $L_1$): exact 4-term decomposition $\overline{L_1} = L_{a,3} \cup L_{b,3} \cup C_1 \cup C_2$, exact match of all 4 simple `rtD1CA`s, nonnegative-stack `DPDA` simulation on all length $\le 4$ strings, and `rtP1CA` probability $= 1$ on $L_1$, $\le 3/4$ on $\overline{L_1}$.
  - 4 tight exact-$3/4$ witnesses (`0a34b`, `01a3b`, `01a34b`, `0a23b5`) and 7 targeted edge cases (`a3b5`, `0a2b`, etc.) verified on both `rtD1CA` and `DPDA`.

## 3. Author Verifier & Packaging Check
- Top-level `PROOF.md` and `verify.py` are both present.
- `.venv/bin/python -B -W error -u targets/say-yakaryilmaz-1105.0165-l1-complement/verify.py` → exit `0`, `PASS` (`DIVS: []`, `KW: []`).

## 4. Minor Polish Note for Blind Auditor
- `PROOF.md` l. 74 has a minor inline `"wait —"` draft remark when introducing $\mathsf{acc}_a, \mathsf{rej}_a$ (purely editorial; the transition table on ll. 76–82 is exact).
