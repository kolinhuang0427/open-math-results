# Blind Adversarial Audit Report: `targets/karpinski-1710.07132-k4free-polar/`

- **Auditor:** `@audit-2`
- **Audit UTC:** `2026-12-12T03:15Z`
- **Verdict:** **PASS** (0 defects, 0 nits)
- **Files Audited (strictly blind):** Primary source `arXiv:1710.07132v1` (`mono-arxiv.tex` L465–550 and visually inspected `k4free.pdf`), `TARGET.md`, `PROOF.md`, `verify.py`, and Gate 2 receipt `notes/novelty-gate2.md`. Author scratch notes in `notes/` were **not** read.

---

## 1. Primary-Source Fidelity (`arXiv:1710.07132v1`, Karpiński–Piecuch)

- Verified verbatim against `mono-arxiv.tex` L471–540 and visually against `k4free.pdf`:
  - Fig. `fig:k4free` (`k4free.pdf`): visually confirmed to have $12$ vertices, $30$ edges, and $21$ triangles (caption at L473 says "20 triangles").
  - Polar edge definition (L477), Lemma `lma:k4free` properties (i)–(iii) (L479–484), Theorem `thm:k4free` (L520–527), and **Question 2** (L538–540: *"Is $K_4$-free polar gadget the smallest is terms of vertices/edges/triangles graph that satisfy the properties of Lemma \ref{lma:k4free}?"*) match `TARGET.md` and `PROOF.md` verbatim.
- **Scope Honesty:** Explicitly states that Question 2 is answered **No** in both **vertices** ($11 < 12$) and **edges** ($29 < 30$), while triangle minimality ($< 21$ triangles; $G_{11}$ has $22$ triangles) remains explicitly open.

---

## 2. Adversarial Line-by-Line Proof Audit

- **Edge List Consistency (`PROOF.md` L22–36):** Hand-verified that the edge-union of the $11$ listed triangles equals the exact $29$ edges partitioned across $V_1 = \{0, 1\}$ ($1$ edge), $V_1\text{--}V_2$ ($8$), $V_1\text{--}V_3$ ($5$), $V_2\text{--}V_3$ ($8$), and $V_3$ ($7$, missing $\{6,8\}, \{6,9\}, \{7,8\}$).
- **(i) Triangle-free $2$-colorability (L40–49):** $C_1 = \{1, 2, 3, 10\}$ induces only $\{1, 2\}, \{1, 3\}$ (acyclic); inside $C_0 = \{0, 4, 5, 6, 7, 8, 9\}$, $N(0) \cap C_0 = \{4, 5, 6, 8\}$ is independent, $N(4) \cap C_0 = \{0, 9\}$ and $N(5) \cap C_0 = \{0, 7\}$ are non-edges, and $\{6, 7, 8, 9\}$ induces the path $6\text{---}7\text{---}9\text{---}8$. Completely airtight.
- **(ii) Polarity of $\{0, 1\}$ (L51–63):** Assuming WLOG $c(0) = c(1) = 0$ forces $c(2)=c(3)=c(4)=c(5)=1$; both $c(10) = 1$ (via $\{4,9,10\}, \{5,7,10\}$) and $c(10) = 0$ (via $\{0,6,10\}, \{3,6,7\}, \{0,8,10\}, \{2,8,9\}$) force $c(7) = c(9) = 0$, making $\{1, 7, 9\}$ monochromatic. Completely airtight.
- **(iii) $K_4$-freeness (L65–76):** $|K \cap V_2| \le 1$ ($V_2$ independent) and $|K \cap V_1| \le 1$ ($N(0) \cap V_3 = \{6, 8, 10\}$ disjoint from $N(1) \cap V_3 = \{7, 9\}$); all four remaining cases ($|K \cap V_3| = 4$, $(3,1,0)$, $(3,0,1)$, $(2,1,1)$) hand-verified airtight.
- **Corollary 2 (L80–83):** Gluing 3 copies of $G_{11}$ along polar edges forming $\{a, b, c\}$ yields $H$ on $30$ vertices and $87$ edges (down from $33$ vertices and $90$ edges) with $\omega(H) = 3$ ($K_4$-free) and $\chi_3(H) = 3$. Airtight.

---

## 3. Computational Verification, Gate 2 Novelty, & Scope

- **Direct Re-Run of `verify.py`:** `.venv/bin/python -B -W error -u targets/karpinski-1710.07132-k4free-polar/verify.py` exited with code `0` (pure stdlib, zero floats), printing `PASS` (all 330 quadruples, 22 triangles, all 2048 2-colorings of $G_{11}$: 72 valid, 0 with $c(0)=c(1)$; Corollary 2 graph $H_{30,87}$; and `k4free.pdf` 12-vertex/30-edge/21-triangle check).
- **Gate 2 Novelty (`notes/novelty-gate2.md`):** Checked `2026-12-12T02:57:33Z–02:59:30Z` by `gate2-1`, verdict **PASS** (all 6/6 S2 citers screened, 0 prior counterexamples found).
- **What Is Not Established:** Does not resolve whether $< 21$ triangles is achievable for a $K_4$-free polar gadget, nor whether $11$ vertices / $29$ edges are minimum possible (global optimality remains open), nor Question 1 of `arXiv:1710.07132v1`. Not yet peer-reviewed or formalized in Lean 4.

**Conclusion:** Elementary, self-contained, exhaustively verified disproof of vertex and edge minimality in Question 2 of `arXiv:1710.07132v1`. Ready for Gate 3 freshness check (`<1h`).
