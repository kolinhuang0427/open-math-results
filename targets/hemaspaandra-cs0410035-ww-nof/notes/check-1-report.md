# check-1 Report: `hemaspaandra-cs0410035-ww-nof`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/pdf/cs_0410035v1.pdf` (extracted via macOS `PDFKit`, 20 pages):

- **Exact problem statements:**
  - §1 (p. 2): *"An even more challenging (and as yet unsolved) task is to find an overhead-free algorithm for the innocent-looking language $\{ww \mid w \in \{0, 1\}^*\}$."*
  - §4 (p. 17): *"Our candidate for a context-sensitive language that is not in $\mathrm{NOF}$ is $L := \{ww \mid w \in \{0, 1\}^*\}$."*
  Matches `TARGET.md` L15–19 and `PROOF.md` L4–5 verbatim.
- **Model & definitions** (§1 p. 2, §2 Def. 2.1 p. 5): one-tape deterministic TM over input alphabet $\Sigma = \{0, 1\}$, initialized with $x \in \Sigma^*$ bordered by unwritable endmarkers $\vdash, \dashv$, writing only symbols in $\Sigma$ on cells initially occupied by $x$, never moving past $\vdash, \dashv$. $\mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{DOF} \subseteq \mathrm{NOF}$. Matches `PROOF.md` L13–17 verbatim.
- **`CHARTER.md` L15:** Complete unconditional settlement — $L = \{ww \mid w \in \{0,1\}^*\} \in \mathrm{DOF}_{\mathrm{poly}} \subseteq \mathrm{NOF}$ in $O(n^3)$ steps (and Remark extends to arbitrary finite alphabets $\Sigma$). Explicit non-claims (`PROOF.md` L195) are appropriate.

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_hemaspaandra_ww.py`
Command: `.venv/bin/python -B -W error -u .../check1_hemaspaandra_ww.py`
AST check: `lines=823`, `floats=[]`, `divs_pows=[]`, `imports=[(7,['product'])]`. Exit status: `0`.

Implemented all Phase 0, Case 1 (Lemma 3), two-chamber block $F = 1\,0^G\,1\,0^L\,1$ primitives (Lemma 4: `ShiftRight`, `ShiftLeft`, `DeleteRight`, `InsertRight`, `PeekLeft`, `CompareRightZeroRun`), Level-2 helpers, and Main Case Steps 1–4 (Lemmas 5–7) directly from `PROOF.md` prose via single-cell head moves on an `OverheadFreeTape` enforcing binary-only writes and unwritable endmarkers (zero tape indexing or unbounded registers).

Checks passed:
- `SMALL EXHAUSTIVE n=0..12`: all `8,191` binary strings (alternating start head at cell `0` and `⊢`).
- `LENGTH 18`: all `512` YES-instances + `2,560` 1-bit flips (`max_steps=3863 < 5832 = 18^3`).
- `ADVERSARIAL & CASE 1/MAIN CASE (up to n=84)`: `151` strings × `2` start positions (`302` runs), covering `R = 2m-1` ($z=\varepsilon$), `R = m-1` ($u=v=\varepsilon$), `R = 6` ($L = 1$), $t = 1..4$ copies of `0^R` per half, wrap-around `0^R` crossing index $n-1 \to 0$, odd $c \ge 3$ with $u \ne v$, `Case 1` (no `0^6`) on $n=18..60$, odd lengths, `0^{2m}`, `1^{2m}`, and 80 seeded pseudo-random long strings.

Every lemma and edge case in `PROOF.md` (Lemmas 1–7, Theorem 1, Corollary 1, and the arbitrary-alphabet Remark) was also audited line-by-line by hand; zero logical gaps found. (Subtle check confirmed: in Lemma 4.6, `1_R` at $+t = +L$ is erased to `0` and stepping right starts counting at $+L+1$, measuring $\min(s-L, 9)$; walking left returns cleanly to `1_M` even when capped at `9`. In Lemma 3, $m=9$ executes 0 shifts in the comparison loop and checks $x[0..7]=x[9..16]$ initially plus $x[8]=x[17]$ at the end. In Lemma 6, `G` stays in $\{0,1,2,3\}$ and `FindPrevZeroRunLeft`'s precondition holds on every call.)

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/hemaspaandra-cs0410035-ww-nof/verify.py`
AST audit: `lines=1380`, `floats=[]`, `divs=[]`, `imports=[(43,['random'])]` (seeded at L1255 for test generation only), `bad_names=[]`. Exit status: `0`.

Read all `1,380` lines of `verify.py`:
- `delta(state, sym)` is strictly pure and stateless, returning `(next_state, write_sym, move)`.
- `assert_in_finite_Q(state)` runs at every step, enforcing explicit finite bounds (`|Q| <= 321,014,226`, independent of `n`; `L1_PL_4` fits `LEFT=-1, RIGHT=-2, 0, 1` inside `-2 <= aux <= 9`).
- `run_overhead_free_tm` strictly enforces binary-only writes on cells `0..n-1`, unwritable endmarkers, and head bounds `[-1, n]`.
- Output: `Suite 1 PASS` (`8191` strings `n=0..12` + LEFT-start), `Suite 2 PASS` (`2560` runs at `n=18`, `max_steps=4039`), `Suite 3 PASS` (`96 YES + 202 NO` up to `n=84`, `max steps/n^3 = 3928/5832 <= 10`), `ALL SUITES PASSED!`.

## 4. Minor Non-Blocking Notes

1. `verify.py` uses stationary transitions (`move = 0`) in addition to `{-1, +1}`; these are standard and trivially eliminable (at most $2\times$ state/step overhead) by replacing each stay with a bounce step.
2. `verify.py` L43 imports stdlib `random` solely to build Suite 3 test inputs (seeded deterministically with `20261220`).
3. Existing `__pycache__/` directory is present inside `targets/hemaspaandra-cs0410035-ww-nof/` (untouched by `check-1`; ran with `-B`).
