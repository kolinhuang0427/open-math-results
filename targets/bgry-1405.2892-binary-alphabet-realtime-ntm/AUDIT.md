# Blind Adversarial Audit — `targets/bgry-1405.2892-binary-alphabet-realtime-ntm`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1405.2892.src` [`EktB15T.tex`]; did not read `notes/scout-*`, `notes/triage-*`, `notes/attack-*`).
- **Verdict:** **`PASS`** (unconditional, complete, zero-gap proof matching `arXiv:1405.2892v2` Theorem 1 / `t:realtime-TM` L265–273 verbatim, verified line-by-line and computationally with zero floats).

---

## Audit Verification Summary

1. **Primary-source & `CHARTER.md` L15 match:** **PASS.** Verified directly against `tools/.arxiv_cache/eprint/1405.2892.src` (`EktB15T.tex`):
   - **Theorem 1 (`t:realtime-TM`, L265–269):** *"There exists a unary nonregular language accepted by a realtime nondeterministic Turing machine having a single worktape in weak $O(\log\log n)$ space."*
   - **Open question (L270–273):** *"In our construction, we use a working alphabet with more than $2$ symbols (except for the blank symbol) and so it is still open whether we can obtain the same result with a binary working alphabet."*
   - **Definitions checked verbatim:** Weak space (L404–405), realtime (L408–411: zero wait on input symbols strictly satisfied), worktape growing left with right endmarker $\dashv$, blank $\#$, and 6-track alphabet $\Gamma_0 = \{[b_1,\dots,b_6] : b_i \in \{0,1\}\}$ ($k = 64$, L584–590, L787–789), plus $1^0 \in \mathrm{AM}$ (L1084–1085).
   - **Scope transparency (`PROOF.md` L32):** Properly settles the existential Theorem 1 open question with $L' = \{1^{22m} : 1^m \in \mathrm{AM}\}$ over binary working alphabet $\{0, 1\}$ (plus blank $\#$, never touching $\dashv$), and honestly notes that keeping the exact unpadded language $\mathrm{AM}$ is outside the proved statement.

2. **Line-by-line mathematical soundness (`PROOF.md` §§1–3):** **100% SOUND.**
   - **Parameters (`PROOF.md` L17–18, L138):** $c = 2\lceil\lceil\log_2(2(k+1))\rceil/2\rceil \ge 2$ is the smallest even integer with $2^c \ge 2(k+1)$; for $k = 64$, $2(65) = 130 \in (2^6, 2^8] \implies c = 8$ and $B = 3c - 2 = 22$.
   - **Block-boundary invariant & transitions (§2.2–2.3, L52–108):** Verified Case A (`at_marker = 1`) and Case B (`at_marker = 0`) step-by-step across all phase indices $0, \dots, B - 1$, including $c = 2$ (empty Phase 2), writing `#` at cell $0$ (`enc(#, 1)` keeps block $0$ non-blank so `r = 1` is permanently preserved), writing `#` at cell $h \ge 1$ (`#^c` restores blank), bounces onto and off $\dashv$, `start_on_marker` true/false, $\delta(q, a) = \emptyset$ rejection, strict zero input/worktape stay moves, and strict non-negativity of head position ($\dashv$ never read, written, or touched).
   - **Claims (1)–(4) (§3, L114–138):**
     1. Exact language $L(M') = \{1^{Bm} : 1^m \in L\}$ (accepting states restricted to `phase = 0` and $q \in F$, rejecting all $B \nmid n$, exact at $m = 0$).
     2. Nonregularity preservation via $B$-stepped DFA $\delta_D(s, 1) = \hat\delta'(s, 1^B)$.
     3. Binary working alphabet $\{0, 1\}$ (+ blank $\#$, never touching $\dashv$), zero input/worktape stays.
     4. Space bounds verified under all three conventions: peak/ever non-blank cells $\le c(S_{\mathrm{nb}}(m) + 1)$, visited cells $\le c(V(m) + 1)$ (exact $[0, c(h_{\max}+1)-1]$ for $h_{\max} \ge 0$, $[0, c-1]$ for marker-only runs $V(m) = 0$, $0$ cells at $m = 0$), preserving $O(\log\log m) \mapsto O(\log\log n)$ (plus middle space and monotone strong space).

3. **Computational verification:**
   - `.venv/bin/python -B -W error -u targets/bgry-1405.2892-binary-alphabet-realtime-ntm/verify.py` exited `0`, printing `ALL VERIFICATION SUITES PASSED`; external AST check confirmed `[] [] []` (`0` float/complex literals, `0` `/` operators, `0` `float()`/`complex()` calls).
   - Independent strict adversarial tests compiled and verified the actual Corollary parameter $k = 64$ ($c = 8, B = 22$, `max_n = 88`), a marker-only $V(m) = 0$ machine, and cell-0 blank-overwrite bounce machines (`start_on_marker` both `True` and `False`) under the tighter `vis_b <= c * (vis_o + 1)` bound — **4/4 PASS**.

**Final Verdict: `PASS`** — Ready for Gate 3 independent pre-publication novelty check (watcher other than `watch-4`, which performed Gate 2).
