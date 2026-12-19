# Check-2 Verification Report: `pighizzini-1507.08582-2la-dpda-double-exp`

- **Checker:** `check-2` (`gemini-flash-next`)
- **Timestamp:** `2026-12-19T20:16Z`
- **Overall Verdict:** **PASS** (exact primary-source & `CHARTER.md` L15 match; complete independent zero-float verification — including strict disjoint $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ levels and right-endmarker-violating acceptance from `arxivLimited.tex` L469–499 — passes all tests; author `verify.py` passes; 2 minor non-blocking `arxivLimited.tex` formalism notes flagged below for audit).

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Extracted `tools/.arxiv_cache/eprint/1507.08582.src` (`arxivLimited.tex`) into scratch and verified verbatim (without reading `verify.py` or `notes/*`):

1. **L882–897 (`th:costspda` and conjecture):** Exact verbatim match to `TARGET.md` L21–25.
2. **L450–505 (formal $d$-LA definition):** Disjoint alphabet $\Gamma = \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ with $\Gamma_0 = \Sigma$, $\triangleright, \triangleleft \in \Gamma_2$, exact level-transition rules (L489–493), and acceptance by violating the right endmarker $\triangleleft$ in a state of $F$ (L496–499).
3. **Proof soundness line-by-line (`PROOF.md` L1–194):**
   - **Part (1) ($M_n$):** Exact state count $(2n+2)+(4n+4)+(n+2)+2+(8n+8)+2+2 = 15n+22$. Phase 1 decodes $\mathrm{enc}$ and enforces `({0,1}^n #)* {0,1}^n @ ({0,1}^n #)* {0,1}^n`; Phase 2 preserves $y_t$ and writes $X$ on all cells strictly between $x_k[n]$'s `_` and $y_t[1]$ (incl. `@` and the `_` before $y_t[1]$); Phase 3 compares each $x_i$ ($i = k, \dots, 1$) right-to-left against $y_t$ using stride $n+1$ (no intermediate even cell inside $y_t$ has difference divisible by $n+1$), hitting $X$ at cell $2j_0 - 1$ to return to the next unread symbol of $x_i$. Every cell is rewritten only on visit $\le 2$ (and strict $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ compliance holds with 13 symbols and 0 extra states; see §4).
   - **Part (2) (DPDA lower bound without right endmarker):** Minimum-stack-height fingerprint $\Phi(S) = (q_S, \gamma_S, \ell_S) \in Q \times (\Gamma \cup \{\bot\}) \times \{0, \dots, 2n+1\}$ is airtight: handles arbitrary push lengths, trailing $\varepsilon$-transitions (determinism forces passing through $(q_S, \sigma_S)$ before reading $v$), early halts/loops, $h_S = 0$, and all $2n+2$ prefix residues $\ell_S$ via $c(\ell_S)$. Pigeonhole yields $(2n+2)|Q|(|\Gamma|+1) \ge 2^{2^n} - 1$, and AM–GM gives $|Q| + |\Gamma| + 1 \ge 2\sqrt{(2^{2^n}-1)/(2n+2)} = 2^{2^{\Omega(N)}}$ for $N = 15n + 22$.
   - **Part (3) ($D_n^{\$}$):** Stack alphabet $\{Z_0, 0, 1, \#\}$ (size 4), $O(n \cdot 2^n)$ states and transitions; exact.
4. **`CHARTER.md` L15:** **PASS.** Completely settles the conjectured double-exponential lower bound unconditionally over $\Sigma = \{0, 1\}$ with linear $N = O(n)$ states and constant tape alphabet.

---

## 2. Independent Zero-Float Verification

Script written purely from `PROOF.md` and `arxivLimited.tex` L469–499 (without reading `verify.py` or `notes/*`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_pighizzini1507.py`
Arithmetic: exact Python `int` only (zero floats).

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_pighizzini1507.py` → exit `0`, `ALL CHECKS PASS`:
- **`test_Mn` (`185` tests, $n=1,2,3$):** Built $M_n$ with **strict disjoint** $\Gamma_0=\{0,1\}$, $\Gamma_1=\{0_1,1_1,\#_1,@_1,\_1\}$, $\Gamma_2=\{0_2,1_2,\_2,X,\triangleright,\triangleleft\}$ (13 symbols), asserting `arxivLimited.tex` L489–493 transition-level rules on every single defined transition, `|Q| = 15n + 22`, and `q_acc` walking right past $\triangleleft$ to accept; exact match to $L_n$ on all structured and malformed/near-miss inputs.
- **`test_lower_bound_lemmas`:** Verified completion $c(\ell)$ for $n = 1, 2, 3$, all $\ell \in \{0, \dots, 2n+1\}$, and all $y \in \{0, 1\}^n$ ($w_S c(\ell) \mathrm{enc}(y) \in \mathcal{Q}_n$ ending in `10 enc(y)`); exact integer AM–GM bound for $n = 1..6$; and $L_1$ subset distinguishability check.
- **`test_dpda_dollar` (`113` tests, $n=1,2$):** Exact simulation of $D_n^{\$}$ matching $L_n$ on all cases.

## 3. Author `verify.py` Re-Run

Command: `.venv/bin/python -B -W error -u targets/pighizzini-1507.08582-2la-dpda-double-exp/verify.py`
Exit code: `0` — printed all 3 suites `PASS` and `ALL VERIFICATION SUITES PASSED`.

---

## 4. Minor Non-Blocking Formalism Notes (for Auditor)

1. **`PROOF.md` L31 & L45–91 (disjoint $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$):** `arxivLimited.tex` L469–493 (and footnote L598–602) formally partitions $\Gamma = \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ ($\Gamma_0 = \Sigma$, $\triangleright, \triangleleft \in \Gamma_2$). `PROOF.md` reuses `{0, 1, _}` across levels for readability (size 8). Splitting into $\Gamma_1 = \{0_1, 1_1, \#_1, @_1, \_1\}$ and $\Gamma_2 = \{0_2, 1_2, \_2, X, \triangleright, \triangleleft\}$ achieves strict compliance with **constant size `13`** and **`0` extra states** (verified in `check2_pighizzini1507.py`).
2. **`PROOF.md` L109 (acceptance by violating $\triangleleft$):** `arxivLimited.tex` L498–499 defines acceptance as *"ends in a final state $q \in F$ after violating the right end-marker"*. `PROOF.md` L109 mentions walking *left* to $\triangleright$; walking **right** in $q_{\mathrm{acc}}$ over read-only $\Gamma_2$ and stepping past $\triangleleft$ satisfies L498–499 verbatim with **`0` extra states** (verified in `check2_pighizzini1507.py`).
