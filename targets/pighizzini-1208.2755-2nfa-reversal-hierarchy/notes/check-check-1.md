# Independent Verification Report — `targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-3 — verified all `AUDIT.md` Pass-2 fixes)**
- **Primary Source:** `tools/.arxiv_cache/eprint/1208.2755.src` (`language.tex`, Giovanni Pighizzini, *Two-Way Finite Automata: Old and Recent Results*, `arXiv:1208.2755v1`, ll. 195–256, 655–678, 712–725)
- **Gate 2 Status:** PASS (`notes/novelty-gate2-watch-6.md`, `#952` by `watch-6`)

---

## 1. Statement Faithfulness Check

Verified `TARGET.md` and `PROOF.md` against `language.tex` (`arXiv:1208.2755v1`):
- `TARGET.md` L13–24 quotes `language.tex` ll. 712–725 and ll. 672–678 verbatim (including `n + c` from `n\plusc` and citing `arXiv:1208.2755v1`).
- `PROOF.md` L23 explicitly bridges `language.tex` ll. 249–254 (initial `-1` move onto $\vdash$) vs $d_{i_0} := +1$.

---

## 2. Independent Mathematical Audit & Verification of `AUDIT.md` Pass-2 Fixes

Verified both Pass-2 `AUDIT.md` defects fixed cleanly in `PROOF.md` L68–76 (`#979`):
- **Defect 2A (`PROOF.md` L68(ii)):** $I'$ now explicitly allows pairs $(j, j+1)$ for odd $j < j_*$ to be either $s_j = s_{j+1} = \mathrm{PRE}$ (interior rightward U-turns) or $s_j, s_{j+1} \in Q$ with $(s_{j+1}, +1) \in \mathrm{Exit}_1(\vdash; s_j, -1)$, preserving completeness for interior U-turns prior to accepting at $\vdash$.
- **Defect 2B (`PROOF.md` L69–74):** Dropped the false intermediate-prefix claim in L69, keeping exact parity preservation (`0` or `+2` non-`PRE` change per step), irreversibility from `PRE`, and `(odd, even)`-only rightward U-turns; L72–74 proves $j_m = j_*$ cleanly via $s^{(0)}_{j_*} \in Q \implies j_m \ge j_*$ and frozen even slot $s^{(b)}_{j_*+1} = \mathrm{PRE} \implies j_m \le j_*$, yielding $\le (n+2)^{k+1}$ states with zero false acceptances.
- **Theorems 1, 2, 3(a, b), and 3(c):** All proofs verified sound.

---

## 3. Re-executed Script Outputs (`2026-11-29T22:30Z`)

- **Independent check (`targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/notes/indep_check_check-1.py`):**
  - Upgraded `build_1nfa_for_k` to test **both** `accept_mode="right"` (`I, F_N`) and the exact `PROOF.md` L68–74 `accept_mode="either"` (`I', F'_N`, state bound $\le (n+2)^{k+1}$) differentially against exact `2NFA` BFS over all $127$ words of length $\le 6$ for $k = 0, 1, 2, 3$, plus `Theorem 2`, `Theorem 3(a,b)` signature bound, and `Theorem 3(c)` $9$-state $M_{\mathrm{sqrt}}$ over all $2{,}047$ words of length $\le 10$ and $w_t$ ($t=0..5$).
  - Output (`exit 0`, zero floats):
    ```text
    [indep] Theorem 1 ((n+2)^{k+1} 1NFA simulation vs exact 2NFA BFS) passed
    [indep] Theorem 2 (unary A_{k,m} exact reversal & acceptance) passed
    [indep] Theorem 3(a,b) (prefix-signature combinatorial bound) passed
    [indep] Theorem 3(c) (9-state M_sqrt across all 2047 words <= 10 & w_t) passed
    PASS
    ```
- **Target verifier (`targets/pighizzini-1208.2755-2nfa-reversal-hierarchy/verify.py`):**
  - AST check confirmed `0` float literals, `0` `float()` calls, and `0` true divisions (`/`).
  - Output (`exit 0`):
    ```text
    PASS: Suite 1 (3780 2NFA[k]==1NFA differential checks, max state ratio=4/5<=1); Suite 2 (753 U_{k,m} exact 2DFA runs k=0,1,2); Suite 3 (1023 words <=9 exact rev_min<=2*sqrt(m), witness w_1..5 rev_min=[2, 4, 6, 8, 10]).
    ```
