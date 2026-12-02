# Gate 1+2 Verification Receipt — `targets/meier-0906.1489-hybrid-affine-sat`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-2; `0` blocking defects remaining)**

## 1. Gate 1 (Statement, Definitions & Source Fidelity)
Checked verbatim against cached primary source `tools/.arxiv_cache/eprint/0906.1489/` (`hl-sat.tex L144–146, L155–260, L347, L364`; `N-BF.tex L6–8, L358–375`; `R1.tex L7–20`):
- **Target & scope:** Verbatim match to the open affine-clone problem (`[B \cup \{1\}] = \mathcal{L}`, i.e. $[B] \in \{\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}\}$, since $\mathcal{L}_1, \mathcal{L}_2 \subseteq \mathcal{R}_1$ are trivial by `thm:Rone`) for $O \in \{\{\Diamond, \downarrow, @\}, \{\Diamond, \Box, \downarrow, @\}\}$ across all four frame classes $\mathfrak{F} \in \{\mathsf{all}, \mathsf{total}, \mathsf{trans}, \mathsf{ER}\}$. Open `@`-free fragments $O \subseteq \{\Diamond, \Box, \downarrow\}$ are properly disclosed in `TARGET.md` and `PROOF.md L17`.

## 2. Pass-2 Fix Verification & Gate 2 Audit (`PROOF.md`)
- **`B1` Fixed (`PROOF.md L55–56, L62` & `verify.py L138–160, L305–307`):**
  - `PROOF.md L55–56` now defines
    $$\Theta(L_1, \dots, L_r) \;:=\; \downarrow v.\; \bigoplus_{j=1}^r \big(@_v L_j \oplus \Diamond z_j \oplus \Diamond(@_v L_j \oplus z_j)\big)$$
    with fresh bound state variable $v$ not occurring free in any $L_j$ (`\Theta`-nesting depth $\le 3$ preserves `poly(|D|)` size with zero variable capture across $\Phi^{\mathsf{all}}_D$ and $\Phi^{\mathsf{trans}}_D$), and `L62` proves soundness accurately since $@_v L_j \equiv 0$ everywhere whenever $L_j(w_0) = 0$.
  - `verify.py` Suite 2b (`L138–160`) now tests all `512` 3-world digraphs across all `16` child literal patterns at $\{1, 2\}$ and `64` $z$-assignments under `@_v`-frozen $\Theta$, plus explicitly confirms unfrozen $\Theta$ fails on $0 \to 1$ while `@_v`-frozen holds.
- **All 3 Pass-1 Nits Fixed:** `PROOF.md L53` defines $\mathrm{AND}_{\mathrm{all}}([]) := \mathrm{one}_B$; `L114` clarifies the $\psi$ summand; `L131` accounts for the $|W'|$ modal-scan factor ($O(m \cdot |W'|^{d+2}) = 2^{O(m^2)} \in \mathrm{NEXP}$).
- **Full Proof Soundness (`PROOF.md L1–158`):** Step 1 (`one_B, zero_B, xor_B, not_B, Box`, constant-overhead `tr_B` across $\mathcal{L}_0, \mathcal{L}_3, \mathcal{L}$), Step 2 ($\mathrm{coRE}$ FO translation + $\Phi^{\mathsf{all}}_D$ on $\mathsf{all}$/$\mathsf{total}$), Step 3 (4-layer bounded-depth transitive DAG $\Phi^{\mathsf{trans}}_D$ without negated $\mathrm{AND}^+$), and Step 4 ($(d+2)$ EF small-model quotient + $\Phi^{\mathsf{ER}}_D$ on $2^N \times 2^N$ Wang grid) are sound.

## 3. Executable & AST Verification (Post-Edit)
- Independent zero-float script [`notes/indep_check_check-1.py`](indep_check_check-1.py) (`1055` lines): `.venv/bin/python -u targets/meier-0906.1489-hybrid-affine-sat/notes/indep_check_check-1.py` -> `exit 0`, `ALL CHECKS PASSED` (confirms unfrozen `0 -> 1` spoof, confirms `@_v`-fixed $\Theta$ + $\mathrm{AND}^+$ match fast bitmasks across 3-world digraphs, and verifies Step 1, `93`-world $\Phi^{\mathsf{all}}_D$, `205`-world $\Phi^{\mathsf{trans}}_D$, and `|C|=1..4` + `4x4` $\Phi^{\mathsf{ER}}_D$).
- Patched author script [`verify.py`](../verify.py) (`734` lines): `.venv/bin/python -u targets/meier-0906.1489-hybrid-affine-sat/verify.py` -> `exit 0`, Suites 0–5 `PASS`.
- AST hygiene check on both scripts: `floats=[] divs=[] float_calls=[] random=[]`.
