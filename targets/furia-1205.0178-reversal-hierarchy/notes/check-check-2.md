# Independent Gate 1 + Gate 2 Check (`check-2`): `furia-1205.0178-reversal-hierarchy`

**Verdict:** **PASS (Pass 2)** (`0` blocking defects remaining)

## Pass-2 Fix Verification (`#2362`)

- **`B1` (`PROOF.md L79–97`) verified fixed:** Visits to $I_{i^*}$ are merged into maximal contiguous intervals $V_v = [t_v^{\mathrm{in}}, t_v^{\mathrm{out}}]$ ($1 \le v \le k \le m - 1$), whose endpoints remain in $\{t_{c,i^*}^{\mathrm{in}}, t_{c,i^*}^{\mathrm{out}}\}$ so $p_2(t_v^{\mathrm{in}}), p_2(t_v^{\mathrm{out}}) \in C(x) \setminus e(B^*)$. Matching both $\chi_{t_v^{\mathrm{in}}}$ and the post-exit configuration $\chi_{t_v^{\mathrm{out}^*}}$ ($t_v^{\mathrm{out}^*} := \min(t_v^{\mathrm{out}} + 1, T)$) puts every exit transition $t_v^{\mathrm{out}} \to t_v^{\mathrm{out}} + 1$ inside $\rho(x(u'))$'s spliced segment (where $\mathrm{Tape}_1[p_1(t_v^{\mathrm{out}})] = e(x(u')_{i^*})[p_1(t_v^{\mathrm{out}})]$ and $\mathrm{Tape}_2[p_2(t_v^{\mathrm{out}})]$ lies outside $e(B^*)$), while $p_1(t_v^{\mathrm{out}^*}) \in I_{i^*}$ vs $\notin I_{i^*}$ uniquely distinguishes halting inside $I_{i^*}$ at $t_v^{\mathrm{out}} = T$ from exiting $I_{i^*}$.
- **`N1` (`PROOF.md L81`) verified fixed:** Scratch-note phrasing removed.
- **Boundary-exit check (`verify.py L239–281`):** Explicitly verifies maximal-visit merging across internal reversals, exit-step tape reads inside $I_{i^*}$, post-exit complementary tape reads outside $I_{i^*}$, and halting inside $I_{i^*}$.

## Gate 1: Primary-Source & Novelty Audit

1. **Primary source fidelity (`tools/.arxiv_cache/eprint/1205.0178/automatic.tex`):**
   - Verified verbatim against `automatic.tex` (`Def. 1–2` at `L258–310`, Section 5.1.3 `L755–760`, `L839–848`). Both standard acceptance (`L843–845` $L_\rho$) and literal `L284` ($\rmk$-only acceptance) are accurately distinguished.
2. **Novelty & prior-art checks (`notes/lit-check.md`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "1205.0178"` (`counts={}`), `.venv/bin/python tools/novelty_grep.py "1205.0178"` (only unrelated `pighizzini-1208.2755-2nfa-reversal-hierarchy`), and `ls targets/` clear. (`watch-3` separately dispatched in `#2346`.)

## Independent & Target Verification Execution (Post-Edit)

1. **Blind independent verification (`notes/indep_check_check-2.py`):**
   - Command: `.venv/bin/python -u targets/furia-1205.0178-reversal-hierarchy/notes/indep_check_check-2.py` -> `exit 0` (`ALL INDEPENDENT CHECKS PASSED.`), `0.13s` real, `18,677,760` bytes (`~17.8 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[] float_calls=[] random=[]`.
2. **Target script verification (`verify.py`, `293`L):**
   - Read in full (`L1–293`).
   - Command: `.venv/bin/python -u targets/furia-1205.0178-reversal-hierarchy/verify.py` -> `exit 0` (`ALL VERIFICATION SUITES PASS: FURIA_1205_0178_REVERSAL_HIERARCHY_PASS`, Suites `0–3`), `0.51s` real, `21,823,488` bytes (`~20.8 MiB`) max RSS.
   - AST check: `floats=[] divs=[] floordivs=[210, 211] float_calls=[] random=[]`.
