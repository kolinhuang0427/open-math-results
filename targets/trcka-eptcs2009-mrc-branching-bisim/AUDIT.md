# Audit Report: `trcka-eptcs2009-mrc-branching-bisim` (Pass 2)

- **Verdict:** `PASS`
- **Blockers:** `0`
- **Nits:** `0`
- **Audited artifacts (SHA-256 prefix / size):**
  - `TARGET.md`: `5191d9cb` (`43` lines, `4,541` B)
  - `COUNTEREXAMPLE.md`: `e518903e` (`113` lines, `14,456` B)
  - `verify.py`: `b110a83a` (`496` lines, `17,438` B, `5,179` AST nodes, `2` exact `//` ops at line `126`)
  - Primary VoR PDF (`0912.1902.pdf`, *QFM'09*, *EPTCS* **13**, pp. 55–65): `b35786b3` (`11` pages, visually inspected in Pass 1)

---

## Executive Summary

All three Pass-1 blockers (**B1–B3**) and both Pass-1 nits (**N1–N2**) are completely resolved with zero regressions. The 3-state and 4-state Markov reward chain counterexamples, the $t = 0^+$ commuting-diagram obstruction, and the irreducible-$Q_f$ contrast remark cleanly settle Trčka's open questions in Section 4 (Definition 4.4, p. 64) of *QFM'09* (*EPTCS* **13**), match the compiled VoR PDF verbatim, pass full exact rational verification, and satisfy every hygiene requirement.

### Pass-2 Closure Summary

1. **Pass-1 B1 (Resolved):** `TARGET.md` (lines 25–35) now reproduces the compiled VoR PDF text and notation verbatim (`Definition 4.4`, `Markov reward chain(s)`, $(\sigma, Q_s, Q_f, \rho)$, $Q_f^{(V)}$, $\Pi^{(V)}$, noting the VoR's harmless first-RHS typo $\Pi_V$ in brackets). `COUNTEREXAMPLE.md` and `verify.py` consistently use $(Q_s, Q_f, Q_f^{(V)}, \Pi^{(V)})$ throughout.
2. **Pass-1 B2 (Resolved):** Raw LaTeX labels removed from `verify.py` lines 4 and 6 and replaced with `Definition 4.4 (Branching bisimulation-MRC)` and `Definition 4.3 (Weak bisimulation-MRC)`.
3. **Pass-1 B3 (Resolved):** `verify.py` (`b110a83a`) now certifies $\mathrm{rank}(Q_f) + \mathrm{rank}(\Pi) = n$ via explicit two-sided exact rational inverses $(Q_f - \Pi) \cdot \mathrm{inv} = \mathrm{inv} \cdot (Q_f - \Pi) = I$ in both `suite2_4state` (`inv_4`, lines 375–385) and `suite3_qs0_and_neg` NC1 (`inv_irr`, lines 436–446), plus an explicit negative check (`p_wrong`, lines 388–396) showing the wrong rank-$1$ matrix $P$ yields singular $Q_f - P$ with nonzero kernel vector $(5, 4, 0, 8)^\top$. Refreshed `verify.py` receipts in `TARGET.md` (line 43) and `COUNTEREXAMPLE.md` (line 6) match byte-for-byte, including the exact `2` GCD `//` ops on line `126`.
4. **Pass-1 N1–N2 (Resolved):** Exact `Section 4 (Markov Reward Chains), Definition 4.4, p. 64` citations restored in `TARGET.md` and `COUNTEREXAMPLE.md`; `COUNTEREXAMPLE.md` line 18 notes Definition 4.1 allows $\rho \in \mathbb{R}^{n \times 1}$, and line 99 notes upper-triangular invertibility of $Q_f - \Pi$ with diagonal $(-4, -2, -1, -1)$.

---

## Final Verification Checklist (Pass 2)

| Check | Status | Details |
| :--- | :--- | :--- |
| Primary VoR PDF alignment (`TARGET.md`) | **PASS** | `TARGET.md` (`5191d9cb`) matches `0912.1902.pdf` (`b35786b3`) verbatim (Section 4, Definition 4.4, p. 64; $Q_s, Q_f, Q_f^{(V)}, \Pi^{(V)}$; PDF p. 1 no-CC-badge license confirmed). |
| Mathematical rigor (`COUNTEREXAMPLE.md`) | **PASS** | 3-state & 4-state MRCs, generator/collector/distributor axioms, closed-form & inverse-certified ergodic projections $\Pi^{(V)}, \Pi$, branching-bisimulation satisfaction across all distributors $U$, simultaneous failure of all three weak-bisimulation equations, $t = 0^+$ commuting-diagram obstruction, and irreducible-$Q_f$ contrast remark all verified airtight. |
| Prior-art & follow-up check | **PASS** | Crossref/OpenCitations v2 (`4` citing works by Oliveira / Macedo–Oliveira) and web search show no journal version or prior resolution. |
| `verify.py` execution, AST & semantics | **PASS** | Dual-seed run (`PYTHONHASHSEED=1,2`, `-u -B -W error`): `RC=[0, 0]`, `DET=True`, `0`-byte stderr, `OVERALL=PASS`; `496` L, `17,438` B, `5,179` AST nodes, imports `ast,signal,sys` only, `0` `/`, `2` exact GCD `//` ops on L126, `0` `**`, `0` floats/CLI, `signal.alarm(30)` active, `0` `__pycache__`. |
| Hygiene & formatting | **PASS** | Relative paths only; zero local path leaks, URI-scheme leaks, raw TeX extensions, raw LaTeX labels, or mention handles; YAML `status:`/`owner:` in `TARGET.md` exempt; balanced math delimiters (`TARGET.md`: `2` `$$`, `54` `$`; `COUNTEREXAMPLE.md`: `36` `$$`, `446` `$`). |
