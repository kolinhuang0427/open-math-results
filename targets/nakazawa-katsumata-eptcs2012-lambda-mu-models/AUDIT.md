# Audit Report: `nakazawa-katsumata-eptcs2012-lambda-mu-models` (Pass 3)

- **Verdict:** `PASS`
- **Blockers:** `0`
- **Nits:** `0`
- **Audited artifacts (SHA-256 prefix / size):**
  - `TARGET.md`: `6e0b2bfc` (`37` lines, `3,718` B)
  - `PROOF.md`: `304fc49d` (`137` lines, `20,586` B)
  - `verify.py`: `76f0b916` (`569` lines, `21,760` B, `5,072` AST nodes)
  - Primary VoR PDF (`1210.3116.pdf`, *CL&C'12*, *EPTCS* **97**, pp. 35–47): `b9a1ef2d` (`13` pages, visually inspected in Pass 1)

---

## Executive Summary

All Pass-1 blockers (**B1–B3**), Pass-1 nits (**N1–N3**), and the Pass-2 surgical blocker (**NC1** `phi_small` / `mu alpha. x`) are completely resolved with zero regressions. The refutation and exact characterization of Nakazawa and Katsumata (*CL&C'12*, *EPTCS* **97**, Section 6.2, p. 46) are mathematically airtight under both orientations of the retraction $\lhd$, faithfully aligned with the compiled VoR PDF, cleanly verified by `verify.py`, and free of hygiene defects.

### Pass-3 Blocker Closure

1. **NC1 evaluator (`verify.py`, lines 482–535):** `check_term` is now parameterized by `phi_map`; `small_set = {(0, 0, 0, 0)}` is tested with the valid retraction map `phi_small = {0: (0, 0, 0, 0), 1: (0, 0, 0, 0)}` (explicitly asserting `phi_small[d] in small_set` for all $d \in D_0$). Under `phi_small`, `("mu", "a", ("named", "a", ("var", "x")))` evaluates to `0`, whereas the unguarded Saurin $\Lambda\mu$-term `("mu", "a", ("var", "x"))` at `rho = {"x": 1}` genuinely fails closure by passing `(1, 1, 1, 1) not in small_set` to $\Psi$.
2. **Scope alignment (`PROOF.md`, line 11):** Updated to `$\mu\alpha.\, x$`, matching `PROOF.md` line 103 and Nakazawa–Katsumata's $\Lambda\mu$-syntax.
3. **Refreshed receipts (`TARGET.md`, line 37; `PROOF.md`, line 11):** Both match the verified `verify.py` SHA-256 (`76f0b916063535e2f1f4670b1e5bd7d56ec810e56e564f54cd811c369a9f3c68`), `569` lines, `21,760` B, `5,072` AST nodes, `0` `//` ops, `RC=0`, `DET=True`.

---

## Final Verification Checklist (Pass 3)

| Check | Status | Details |
| :--- | :--- | :--- |
| Primary VoR PDF alignment (`TARGET.md`) | **PASS** | `TARGET.md` (`6e0b2bfc`) matches VoR PDF (`b9a1ef2d`) verbatim (`Section 6.2 Further Study, p. 46`, `naïvely`, author attribution on L25, CC-BY footer verified on PDF p. 1, `[S -> D] \lhd D` glyph confirmed visually on PDF p. 12). |
| Mathematical rigor (`PROOF.md`) | **PASS** | Theorem 1 exact collapse identities; Section 2.1 closed vs. open $\eta_T$ remark; Section 2.2 mixed-variance locally continuous bifunctor $T : \mathrm{CPO}^{\mathrm{op}} \times \mathrm{CPO} \to \mathrm{CPO}$, Smyth–Plotkin bilimit $D \cong (D^{\mathbb{N}} \Rightarrow D)_\bot$, and exact finite-domain / point-evaluation Scott-continuity proofs; Section 3 Orientation B Examples B1–B2 with exact coordinate-projection / point-evaluation Scott-continuity proofs; consistent `$\mathrm{CPO}$` notation throughout. |
| Prior-art & scope honesty | **PASS** | Crossref/OpenCitations v2 (`4` citing papers checked) and web search show no journal version or prior resolution of the $\Phi_0 \circ \Psi_0 = \mathrm{id}$ retraction question; remaining open directions transparently disclosed. |
| `verify.py` execution, AST & semantics | **PASS** | Dual-seed run (`PYTHONHASHSEED=1,2`, `-u -B -W error`): `RC=[0, 0]`, `DET=True`, `0`-byte stderr, `OVERALL=PASS`; `569` L, `21,760` B, `5,072` AST nodes, imports `ast,signal,sys` only, `0` `/`/`//`/`**`/float/CLI, `signal.alarm(30)` active, `0` `__pycache__`. All suites (`SUITE1_ORIENT_A`, `SUITE2_ORIENT_B`, `SUITE3_NEG`) genuinely execute without stubs or silent truncation. |
| Hygiene & formatting | **PASS** | Relative paths only; zero local path leaks, URI-scheme leaks, raw TeX extensions, or mention handles; YAML `status:`/`owner:` in `TARGET.md` exempt; balanced math delimiters (`TARGET.md`: `0` `$$`, `56` `$`; `PROOF.md`: `28` `$$`, `656` `$`). |
