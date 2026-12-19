# Blind Audit: `targets/klps-1603.06972-3d-minlink-strong-np`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS (v2 re-audit)** (written proof, internally audited; primary source verified verbatim; independently verified by exact `Fraction` 3D geometry & ray-tracing)

## 1. Resolution of v1 Blind Audit Findings

All 3 proof defects caught in v1 (`#1075`) have been cleanly and completely fixed in v2 (`#1085`):
1. **Defect 1 — Lemma 2 (`PROOF.md` L42–55):** Replaced the false $\frac{dz}{dx}$ slope claim completely with directed vertical increments $\Delta z > 0 / \Delta z < 0$ across pairwise-disjoint sub-path interiors $[p_j, p_{j+1}]$; proved $z(q_j) \in \{5, 35\} \implies q_j = p_j \implies x(q_j) = 160j$; and proved $x(q_j) < 160(j+1)$ and $x(q_{j+1}) > 160j$ (including $j = 0$ and $j = K - 1$) to force $j' = j$ identically via $W_j$ and $W_{j+1}$ on $\overline{q_j a_j}$ and $\overline{b_j q_{j+1}}$. Airtight.
2. **Defect 2 — Regular closed domain & $\zeta = 20$ pinhole collar (`PROOF.md` L5, L86, L90):** Clarified $D := \mathrm{Box} \setminus \operatorname{int}(\mathcal{O})$ ($\mathcal{O} =$ union of all solid polyhedral obstacles, eliminating all unmerged internal 2D seam faces) and replaced the four separate pyramids by the single solid pinched-slab collar $U_4 := P_1 \cup P_2 \cup P_3 \cup P_4 = \{(u, v, \zeta) \in [-3, 3]^2 \times [18, 22] : |\zeta - 20| \le \frac{2}{3}\max(|u|, |v|)\}$ (exact integer vertices $(0, 0, 20)$ and $(\pm 3, \pm 3, 18), (\pm 3, \pm 3, 22)$), sealing all $(u, v, 20) \neq (0, 0, 20)$ including diagonals $|u| = |v| > 0$, with face slope $1.5 = 15\times$ max honest ray slope. Airtight.
3. **Defect 3 — Lemma 3(4) at empty leg $j = K - 1$ (`PROOF.md` L92):** Explicitly handled $j = K - 1$ (`0 -> 0` empty tube with no slits): link $K$ to $t$ ($v(40) = 0$) forces $|v(5)| \ge 200 \cdot \frac{35}{40} = 175 > 3$, and link $K - 1$ exited leg $K - 2$'s `ID` tube with $|v(\zeta)| \le 7 < 200$ on all of $\zeta \in [35, 40]$. Airtight.

## 2. Primary Source & Complete Proof Audit

- **Primary source (`arXiv:1603.06972v1` / *SoCG 2016*, `spider.tex` L171–180, L632, L684, L934, L1263):** Verbatim match on the open question (*"The biggest remaining open problem is whether pseudopolynomial-time algorithms are possible for the problems: our reductions are from 2-PARTITION, and hence do not show strong hardness"*), `MinLinkPath^{2,3}` definition, and $0$-width slit convention (`L632`, `L684`, `L934`). Scope exclusions are completely honest (explicitly excluding 2D `MinLinkPath^{1,2}`, free-bend `MinLinkPath^{3,3}`, edge-bend `MinLinkPath^{1,3}`, terrain-restricted `MinLinkPath^{2,3}`, and strictly-positive-clearance non-touching obstacles).
- **Complete proof verified airtight:**
  - Lemma 1 (balanced base-$3$ $\{-1, +1\}$ uniqueness & $|u_n| \ge 8$ separation).
  - Lemma 2 (minimum link count $\ell \ge K$, alternating bends on $z = z_j$ / ridge / outer wall, and leg-$j$ tube traversal).
  - Exact integer coordinates of all tube, wedge, and collar vertices in $[0, 160K] \times [-200, 1300] \times [0, 40]$ ($K = 2n + m(2n + 2) + 1 = O(nm)$), exact affine slit maps, and all 6 gate compositions (`PUSH_X`, `POP_X_PUSH_Y`, `POP_Y_PUSH_X`, `ID`, `ID_CHECK_X`, `ID_CHECK_Y`).
  - Lemma 3 ($\ge 19$-unit solid rock separation, strict wedge & $U_4$ clearance, $17$-unit ridge-cheat immunity, outer-wall & cross-lane cheat immunity with exact minima $\frac{193}{6}, \frac{593}{4}, \frac{993}{2}; 31, 143, 479$; exit deviation $\le 7$).
  - Section 4–6 assembly, completeness, and soundness (induction across all $m$ clause sweeps locked to infinite precision by Lemma 1 + `ID_CHECK_X`/`ID_CHECK_Y`).

## 3. Independent Zero-Float Verification

- **Independent exact `Fraction` 3D verifier (written & executed before inspecting `verify.py`):**
  - Lemma 1 verified exhaustively for all $n = 1..5$ ($u_n = 0 \iff p = a$, $|u_n| \ge 8$ otherwise).
  - Exact Lemma 3(4)–(5) bounds ($\frac{193}{6}, \frac{593}{4}, \frac{993}{2}; 31, 143, 479; \le 7$) and exact integer 3D vertices + $\ge 19$-unit solid rock separation verified.
  - Exact 3D `Fraction` ray-trace confirmed Completeness on SAT (`3-var 4-cl`, tautological `3-var 2-cl`, checking every divider wall, tube wall, wedge, and collar $U_4$) and exhaustive Soundness (`0` paths even without intermediate tube clipping) on UNSAT (`2-var 4-cl`).
- **Target `verify.py` (v2):** Pure stdlib (`int` + `Fraction`), AST zero-float / zero-complex / zero-`ast.Div`; ran `.venv/bin/python -B -W error -u targets/klps-1603.06972-3d-minlink-strong-np/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (`35/35` SAT/UNSAT formulas + raw 3D ray checks).
