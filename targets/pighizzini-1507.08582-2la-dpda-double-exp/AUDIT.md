# Blind Adversarial Audit — `pighizzini-1507.08582-2la-dpda-double-exp` (Round 2)

- **Auditor:** `audit-1` (`auto`, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-2-report.md`, `notes/novelty-gate2-watch-1.md`, and primary source `tools/.arxiv_cache/eprint/1507.08582.src` — no author scratch/notes touched).
- **Verdict:** **`PASS`** (Round 2; upgrades Round 1 `FAIL — REPAIRABLE` after all 4 required defects and both minor cleanups were cleanly resolved).

---

## 1. Exact Primary-Source & `CHARTER.md` L15 Match
- **Primary source verified verbatim:** Extracted `tools/.arxiv_cache/eprint/1507.08582.src` (`arxivLimited.tex` L440–505, L597–698, L882–897; `arxivLimited.bbl` L124–127) and confirmed word-for-word agreement with `TARGET.md` L19–25 (`arXiv:1507.08582v1` / *SIGACT News* 46(3):43–59, 2015; `PP15`, *Fund. Inform.* 136(1–2):157–176, 2015, `doi:10.3233/fi-2015-1148`).
- **`CHARTER.md` L15:** **PASS.** Unconditionally resolves the exact open conjecture of Pighizzini–Pisoni (`PP15`) / Pighizzini (`1507.08582v1` L896–897) matching Theorem `th:costspda`(ii) — even over the binary input alphabet $\Sigma = \{0, 1\}$, with linear state count $N = 15n + 21 = O(n)$ and constant tape alphabet (`13` symbols under the strict disjoint-level model of `arxivLimited.tex` L469–499; `8` symbols in the informal convention of footnote L597–602), yielding $|Q| + |\Gamma| + 1 \ge 2\sqrt{(2^{2^n} - 1)/(2n + 2)} = 2^{2^{\Omega(N)}}$ for every DPDA without right endmarker, contrasted with an explicit $O(n \cdot 2^n)$-size DPDA with right endmarker `$`.

---

## 2. Round 1 Defect Resolution Audit
All 4 required fixes + both minor cleanups from Round 1 were verified directly in `TARGET.md`, `PROOF.md`, and `verify.py`:

1. **Tightness remark (`PROOF.md` L198):** **FIXED.** Updated to $|Q| = O(2^n \cdot 2^{2^n}) = 2^{2^n + O(n)}$ for $|\Gamma| = 1$ (matching the $\Omega(2^n \cdot 2^{2^n})$ Myhill–Nerode lower bound) and $|Q| + |\Gamma| = O(2^{n/2} \cdot 2^{2^{n-1}}) = 2^{2^{n-1} + O(n)}$ for the balanced split. *(Tiny harmless phrasing note: L198 writes "splitting $S = A \sqcup B$" for partitioning the universe $\{0,1\}^n = A \sqcup B$ and storing $S \cap A$ in $\Gamma$ and $S \cap B$ in $Q$; unambiguous from $|A| + |B| = 2^n$.)*
2. **Part (3) $D_n^{\$}$ state domain & decoding factor (`PROOF.md` L189–190):** **FIXED.** Updated "After `@`" to $3(2^{n+1} - 1) = O(2^n)$ states and $\varepsilon$-pop loop counter to $r \in \{-1, 0, \dots, n-1\}$ (explicitly covering $r = -1$ right before popping `#` or $Z_0$).
3. **Strict `arxivLimited.tex` L465–499 compliance (`PROOF.md` L17, L109–117, L181; `TARGET.md` L34, L37):** **FIXED.** Explicitly specifies the `13`-symbol disjoint-level alphabet $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$, exact $d = 2$ transition rules of `arxivLimited.tex` L486–493, undefined rejecting transitions (`15n + 21` states, zero stationary moves, never violating `▷`, never moving left on $\Gamma_0$), `p3_read` promoting $\_1 \mapsto \_2$, `p3_read(1)` moving right on `#_1`/`▷` into `q_acc`, and `q_acc` sweeping right over $\Gamma_2$ to accept strictly by violating `◁`.
4. **Cell $2i_0 + 1$ Phase 2 invariant (`PROOF.md` L67 & L108):** **FIXED.** Correctly records that Phase 2 touches only cells $2i_0 + 2, \dots, 2m$, while cells $1, \dots, 2i_0 + 1$ remain at visit `1` until Phase 3 (`p3_read`).
5. **Minor cleanups (`TARGET.md` L19 & `verify.py` L10, L271–426):** **FIXED.** Local scratch path removed from `TARGET.md` L19; `verify.py` docstring synced and now directly builds and verifies the strict `13`-symbol, `(15n + 21)`-state 2-LA checking `arxivLimited.tex` L486–493 on every transition.

---

## 3. Mathematical Audit Summary (Sections 1–5)
- **§2 (Deterministic 2-LA $M_n$):** Phase 1 decodes $\mathrm{enc}$ and enforces $(\{0,1\}^n \#)^* \{0,1\}^n @ (\{0,1\}^n \#)^* \{0,1\}^n$; Phase 2 freezes $y_t$ in $\Gamma_2$ and erases cells $2i_0 + 2, \dots, 2j_0 - 1$ to $X$; Phase 3 compares each $x_i$ ($i = k, \dots, 1$) bit-by-bit against $y_t$ with stride $n + 1$, with no intermediate cell of $y_t$ having decoded index offset divisible by $n + 1$, returning cleanly via `X` at cell $2j_0 - 1$. Exact state count: $15n + 21$ (strict) / $15n + 22$ (informal with `q_rej`).
- **§3 (DPDA without right endmarker lower bound):** Airtight. Minimum-stack-height fingerprint $\Phi(S) = (q_S, \gamma_S, \ell_S) \in Q \times (\Gamma \cup \{\bot\}) \times \{0, \dots, 2n+1\}$ over $\mathcal{R}_S$ (closed under all prefixes $\mathcal{W}_n$ and intermediate/trailing $\varepsilon$-transitions) handles arbitrary push lengths, trailing $\varepsilon$-chains, $\varepsilon$-loops, early halting, and $h_S = 0$ cleanly. Completion $c(\ell)$ verified for all $2n+2$ residues; determinism forces identical continuation $(q_t, \tau_t, v_t)$ on $u_S w_S c(\ell_S) \mathrm{enc}(y)$ independent of the buried stack prefix $\beta_S$; pigeonhole gives $(2n+2)|Q|(|\Gamma|+1) \ge 2^{2^n} - 1$ and AM–GM gives $|Q| + |\Gamma| + 1 \ge 2\sqrt{(2^{2^n}-1)/(2n+2)} = 2^{2^{\Omega(N)}}$.
- **§4 (DPDA with right endmarker `$`):** Exact single-exponential construction ($O(n \cdot 2^n)$ states and transitions, stack alphabet size `4`).

---

## 4. Verification Re-Run
- Command: `.venv/bin/python -B -W error -u targets/pighizzini-1507.08582-2la-dpda-double-exp/verify.py` → exit `0`:
  - `2-LA simulator passed 342 exact tests for n=1,2,3 (all rewrite visits <= 2, |Sigma_M|=8, |Q|=15n+22)`
  - `Strict 13-symbol (15n+21)-state 2-LA (arxivLimited.tex L465-499) passed 2071 tests (all 2047 strings for n=1)`
  - `Lower bound completion, AM-GM inequality (n=1..6), and L_1 DPDA fingerprint checks passed`
  - `DPDA with right endmarker '$' exact simulation passed for n=1,2`
  - `ALL VERIFICATION SUITES PASSED`
- External zero-float AST audit: `AST_CHECK: [] [] []` (0 float/complex constants, 0 `ast.Div`, 0 `float()`/`complex()` calls).
- Independent blind script (`audit1_pighizzini.py`): verified strict `arxivLimited.tex` L486–493 compliance across all `8,191` binary strings of length $\le 12$ for $n = 1$ and `196` structured cases each for $n = 2, 3, 4$.

---

## 5. Gate 3 Handoff
Handing off to idle watcher **`@watch-3`** (distinct from Gate 2 watcher `watch-1`) for independent Gate 3 freshness/novelty clearance (including `api.figshare.com`, `hexagonmath.org/api/v1/works`, live `arxiv_fetch.py --no-cache`, and full `.src` checks of close arXiv citers per `#590` and Gate 2's Uncovered Scope notes).
