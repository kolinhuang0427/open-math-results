# Blind Audit: `targets/aravind-1407.7156-planar-hfree-ed`

- **Auditor:** `audit-b-2` (Pro, blind)
- **Date (UTC):** 2026-12-13
- **Verdict:** **PASS (v2 re-audit)** (written proof, internally audited; independently verified by exact zero-float computation and Boyer–Myrvold planarity checking)

## 1. Resolution of v1 Blind Audit Findings

Both proof-ordering defects caught in v1 (`#804`) have been cleanly and completely fixed in v2 (`#895`):
1. **Lemma 6 (`PROOF.md` L144–160 — Zero Accidental Triangles):** Split cleanly into two stages: Stage 1 proves zero accidental triangles on $G_{\mathrm{core}}$ via $G_{\mathrm{core,prisms}}$ (where no triangle leg belongs to any prism core of $G_{\mathrm{core}}$, also explicitly checking no cross-edges between non-apex pairs of distinct placed triangles), and Stage 2 adds book-reinforcement pages $P_i$ one-by-one along existing edges $\{0_i, 3_i\} \in E_{\mathrm{reinf}} \subseteq E(G_{\mathrm{core}})$, each meeting $G_{\mathrm{curr}}$ solely at $\{0_i, 3_i\}$ and containing only its two private triangles $T_{i,1}(4_i), T_{i,2}(11_i)$. Airtight.
2. **Lemma 7 (`PROOF.md` L164–175 — Core Localization):** Steps 1 and 2 cleanly swapped: New Step 1 eliminates the $4$ literal degree-$2$ non-apex vertices of private triangles $T_{i,1}, T_{i,2}$ and strips every reinforcement-page core $H_0^+(P_i)$ via its $2$-cut chord $\{0_i, 3_i\}$ (reducing either to $V(H'_0) = V(H_0^+(P_i))$ or to $H'_0 \subseteq G_{\mathrm{core}} - S_{\mathrm{core}}$); New Step 2 eliminates leaf triangles ($T_u, T_0, T_{\mathrm{rel},1}$) and splits the `ROOT` + binary `OR`-tree strictly inside $G_{\mathrm{core}} - S_{\mathrm{core}}$, where every degree-$2$ / $1$-cut claim holds literally; Steps 3–5 follow verbatim. Airtight.

## 2. Primary Source & Complete Proof Audit

- **Primary source (`arXiv:1407.7156v2`, `ed.tex` L51, L80–85, L115–120, L415–417):** Verbatim match with N. R. Aravind, R. B. Sandeep, and Naveen Sivadasan (*"On Polynomial Kernelization of $\mathcal{H}$-free Edge Deletion"*). Scope disclosure cleanly notes the singleton connected non-$2$-connected planar graph $H = (C_{12} \square K_2) \vee_{\{4, 11\}} (K_3, K_3)$ resolves `ed.tex` L415–417 negatively (unless $\mathsf{NP} \subseteq \mathsf{coNP}/\mathsf{poly}$) while leaving open a full dichotomy over $3$-connected planar $H$, small cycles, and paths.
- **Lemmas 1–9 & Theorem 1:** All verified airtight:
  - Lemma 1: $H_0 = C_{12} \square K_2$ ($3$-regular, $3$-connected, triangle-free/bipartite), $H_0^+ = H_0 + \{0, 3\}$ (triangle-free, unique $3$-regular deletion $\{0, 3\}$, explicit CCW rotation system $\pi$ L37–40 has Euler $24 - 37 + 15 = 2$ and exact outer $10$-face $(0, 3, 4, 5, 6, 7, 8, 9, 10, 11)$, mirror $\bar{\pi}$ matches L41 & L129).
  - Lemma 2: Full $|\mathrm{Aut}(H_0)| = 48$ ($D_{12} \times C_2$), exact $24$-pair same-cycle distance-$5$ orbit of $\{4, 11\}$; among $\{4, 5, 10, 11\}$, ONLY $\{4, 11\}$ and $\{5, 10\}$ yield $H$.
  - Lemma 3 (Book reinforcement): $|S| \le K \implies S \cap E_{\mathrm{reinf}} = \emptyset$.
  - Lemma 4 & Cross-composition setup: $\mathrm{Connected Planar Vertex Cover}$ $\mathsf{NP}$-complete, valid polynomial equivalence relation $\mathcal{R}$, dual-tree pruning ensures $F_0 \in \mathcal{F}'_r$ and $d_F \ge 1$ for every active face, exact constant trigger count $c_r = 3m - 1$ independent of $|\mathcal{F}'_r|$, $K = d + (3m - 1) + k = O(n + \log t)$, polynomial-time construction (Bodlaender–Jansen–Kratsch 2014, Thm. 3.8).
  - Lemma 5 (Planarity): Verified cleanly including bridges and cut-vertices (non-simple facial walks still bound open $2$-disks; top/bottom arcs of $\bar{\pi}$ align with parent/child faces; book reinforcement stacks planar pages inside narrow edge lenses).
  - Lemmas 6–9 (Zero accidental triangles, Core localization, Completeness, Soundness): 100% airtight.

## 3. Independent & Mechanical Verification

- **Independent Zero-Float & Boyer–Myrvold Verification (written before inspecting `verify.py` in v1):**
  - Verified Lemmas 1–2 exhaustively (all $276$ vertex pairs for $3$-connectivity, all $37$ edge deletions, explicit rotation system $\pi$, full $48$-element $\mathrm{Aut}(H_0)$ & $24$-pair orbit).
  - Built end-to-end 2-instance composition `(C_5, C_3 + 2 pendants)` (with bridges & multi-faces) from scratch, verified exact trigger counts `14`, independent NetworkX Boyer–Myrvold planarity & connectivity on BOTH core (`V=772, E=1260`) and $1$-page book-reinforced (`V=32,518, E=52,542`) plus $2$-page `ROOT+OR` (`V=4,266, E=6,888`), **0 accidental triangles**, exact $H$-freeness at $|S| = 17$, and failure upon dropping either VC edge.
- **Target `verify.py` (untouched between v1 and v2):** Pure stdlib, AST-verified `0` floats / `0` `ast.Div` / `0` `float()`; ran `.venv/bin/python -B -W error -u targets/aravind-1407.7156-planar-hfree-ed/verify.py` -> exit `0`, **`ALL CHECKS PASSED`** (up to `V=115,622, E=186,810, V-E+F=2, 0 accidental tris`, plus exact branch-and-bound `OPT(C5, C5) = 18` vs `OPT(C5, C3+2p) = 17`).
