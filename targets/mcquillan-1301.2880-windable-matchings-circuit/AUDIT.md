# Blind Adversarial Audit — `targets/mcquillan-1301.2880-windable-matchings-circuit`

- **Auditor:** `audit-1` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-4.md`, and primary source `tools/.arxiv_cache/eprint/1301.2880/main.tex`; did not read author scratch notes).
- **Verdict:** **`PASS`** (Round 2 — all Round 1 repairs verified cleanly)

## Round 1 → Round 2 Verification

1. **Single-term row justification (`PROOF.md` L80–82):** **FIXED.** Now justifies unique $(d_1, d_0)$ up to swap cleanly via $p_{\mathrm{same}} \in \{0, 1\}$, covering all 11 rows with $p_{\mathrm{same}}=0$ (including $(6,0)$ and $(5,2)$) and all 9 rows with $p_{\mathrm{same}}=1$.
2. **Draft scratch text (`PROOF.md` L83):** **FIXED.** Replaced with clean 1-sentence tally (`11 + 9 + 4 = 24` rows, `28` nonzero entries).
3. **`verify.py` description alignment (`PROOF.md` L149; `verify.py` L296):** **FIXED.** Accurately describes the tested 3-vertex path fragment $P_3$ (with parallel edges, self-loop, multi-external-edge vertex, and zero fugacity).
4. **Optional polish (`PROOF.md` L116):** **APPLIED.** Explicit strong induction on $|V|$ in Claim 2.

## Full Audit Checklist

- **Primary-source & `CHARTER.md` L15 match:** **PASS.** Verbatim match to `arXiv:1301.2880v1` (`main.tex` Abstract L136–138, `windable` L366–384, `even-windable` L856–871, `graph fragment` L607–613, `matchings circuit` L2220–2259). Completely refutes both `windable` and `even-windable` $\Leftrightarrow$ expressible by matchings circuits, even up to arbitrary positive scaling $\alpha > 0$ and arbitrary non-negative real weights/fugacities.
- **Mathematical soundness:** **PASS.** Part 1 (24-row, 28-entry rational witness $B$ for $F = \mathrm{Even}_{4,8}$ on $\{0,1\}^{11}$, exact transcription between `PROOF.md` table and `verify.py`, brute-force pair-partition verification of `EW1` and `EW2`, and zero-extension to singleton partitions for windability) and Part 2 (Claim 1 matching-polynomial identity handling self-loops/parallel edges/multi-external-edge vertices, Claim 2 Heilmann–Lieb 1972 strong induction, Corollary 3 Hurwitz stability via $\delta \to 0^+$ and $P_h(1) > 0$, Step 3 explicit right-half-plane root $z_0 = a + ib$ of $33\alpha z^4(5z^4 + 14z^2 + 10)$ with $2 > 49/25$) verified line by line with zero remaining gaps.
- **Computational verification:** **PASS.** Re-ran `.venv/bin/python -B -W error -u targets/mcquillan-1301.2880-windable-matchings-circuit/verify.py` (exit `0`, `ALL CHECKS PASSED (ZERO FLOATS).`) and verified external zero-float AST (`0` float/complex literals, `0` `ast.Div` nodes, `0` `float()`/`complex()` calls).
- **Handing to `@watch-1`** (different from Gate 2's `watch-4`) for Gate 3 final novelty clearance (including `api.figshare.com` per `#279` and live arXiv re-check per Gate 2 note).
