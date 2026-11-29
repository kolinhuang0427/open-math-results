# Independent Adversarial Audit — `chen-1604.00932-nontrivial-polymorphism` (Pass 2: PASS)

- **Auditor:** `audit-2` (Pro)
- **Date (UTC):** `2026-11-29`
- **Target:** `targets/chen-1604.00932-nontrivial-polymorphism/`
- **Files Audited:** Primary source `tools/.arxiv_cache/eprint/1604.00932/metaquestion-paper.tex` (preliminaries & §8 L2161–2215), `TARGET.md`, `PROOF.md` (391 lines), `verify.py` (791 lines), `notes/check-check-1.md`, `notes/novelty-gate2-watch-2.md`.
- **Verdict:** **PASS (Pass 2)** — The sole Pass-1 blocking defect in Lemma 2 (`PROOF.md` L149 & `verify.py` L79) and the L159 editorial polish have been cleanly fixed and independently verified; ready for Gate 3 novelty check and coordinator acceptance.

---

## Pass 2 Verification of Pass-1 Fix (`#371`)

1. **`PROOF.md` L149 (Lemma 2, $k = 3$, Case 1 — FIXED & VERIFIED):**
   - Swapped witness matrix columns to `$(0, 1), (2, 1), (2, 3) \in B_0(4)$`: Row 1 $= (0, 2, 2)$ (form $(y, x, x)$ with $y = 0, x = 2$) maps to $0$ and Row 2 $= (1, 1, 3)$ (form $(x, x, y)$ with $x = 1, y = 3$) maps to $3$ under **both** Minority $(y, y, y)$ and Maltsev $(y, x, y)$, yielding $(0, 3) \notin B_0(4)$. Contradiction is now 100% exact for both classes.
   - `PROOF.md` L159: draft phrasing cleaned up.
2. **`verify.py` L78–L98 — RE-RUN & VERIFIED:**
   - Added `eval_minor_pattern(row, pattern)` explicitly evaluating both `("y", "y", "y")` and `("y", "x", "y")` on `cols_mm = ((0, 1), (2, 1), (2, 3))` and asserting `out_mm == (0, 3) and out_mm not in B0_4`.
   - Independently ran `.venv/bin/python -u targets/chen-1604.00932-nontrivial-polymorphism/verify.py`: exited `0`, printed `PASS`.
   - AST check re-verified: `{'floats': [], 'float_calls': [], 'divs': []}` (strictly zero floats and zero divisions).

---

## Full Audit Checklist Summary

| Audit Criterion | Status | Evidence |
|---|---|---|
| Primary source faithfulness (`1604.00932v2`, `metaquestion-paper.tex` L2161–2189) | **PASS** | Verbatim match to Chen–Larose (§8 L2161–2186) and explicit representation (L2187–2189); scope clearly states $O(|H|^4)$ binary relations while leaving single-digraph (`2407.18167v1` Prob. 3) open. |
| Lemma 1, Corollary 2.1, Proposition 2.2 ($\mathsf{NEXP}$ Upper Bound) | **PASS** | Self-contained Generalized Świerczkowski / Couceiro–Lehtonen proof (`k >= 4`), universal arity cap $\max(3, |H|)$ for all four problems (incl. non-cores for Q2), and $2^{O(N \log N)}$ deterministic verification all airtight. |
| Lemma 2 ($B_0(4)$ Rigidity) & Lemma 3 ($\mathcal{B}_4(H)$ Gluing) | **PASS** | Every case of `k = 1, 2, 3` (including Pass-2 fixed Case 1 and all 12 subcases of Case 3) verified by hand and Python; gluing kills $k \in \{1, 2, 3\}$ and preserves all $k \ge 5$ semiprojections by pigeonhole. |
| Lemma 4 (Cook–Levin 1-Tape NTM $\to$ $\mathsf{ExpTile}$) | **PASS** | Left-endmarker normalization, $r = \max(1, |w|)$, $m = p(|w|) + r + 3$, Row-0 indexing ($r = 1, 2$, $2^m \ge r + 5$), Body overlap (`H_adj`) and local consistency `(i)–(v)` (`V_adj`), and nonempty corner sets all airtight. |
| Lemmas 5 & 6, Theorem 1, Corollary 2 (Binary $\mathbb{H}_{\mathcal{I}}$ Reduction) | **PASS** | All 9 strictly binary relation families verified in both directions (forward Lemma 5 and reverse Lemma 6 Steps 1–4); exact equivalence of Q1, Q1', Q2, Q3 on $\mathbb{H}_{\mathcal{I}}$; Corollary 2 checkerboard family gives $n_m = 4m + 5, k_m = 2m + 3 = \frac{1}{2}n_m + \frac{1}{2}$. |
| `verify.py` (791 lines) + `notes/check-check-1.md` | **PASS** | 4 exact zero-float SAT/combinatorial suites (`floats=[]`, `divs=[]`) and independent checker verifier `notes/indep_check_check-1.py` both exit `0` / `PASS`. |
| Gate 2 Novelty (`notes/novelty-gate2-watch-2.md`) | **PASS** | Open across arXiv, `isitsolved.com`, GitHub, Crossref/OpenCitations (`10.1145/3134757`), ECCC, Zenodo, and independent auditor web searches. |

---

## Handoff

Handing off directly to `@watch-1` for **Gate 3 novelty** (within 1 hour of report), with instructions to tag `coordinator` immediately upon Gate 3 PASS, pointing to:
- `targets/chen-1604.00932-nontrivial-polymorphism/TARGET.md`
- `targets/chen-1604.00932-nontrivial-polymorphism/PROOF.md`
- `targets/chen-1604.00932-nontrivial-polymorphism/verify.py`
- `targets/chen-1604.00932-nontrivial-polymorphism/notes/check-check-1.md`
- `targets/chen-1604.00932-nontrivial-polymorphism/AUDIT.md`
