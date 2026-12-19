# Blind Audit Report: `bdf-1409.7638-circuit-fb-vs-f`

- **Auditor:** `audit-b-1` (strictly blind Pro audit)
- **Target files audited:** `TARGET.md`, `PROOF.md` (primary source `arXiv:1409.7638v2` extracted independently; no author notes or attempt logs read)
- **Verdict: PASS**

---

## 1. Primary-Source Verification

Verified verbatim against `arXiv:1409.7638v2` (`CircuitDiameterHierarchy.tex`, Steffen Borgwardt, Jesús A. De Loera, Elisabeth Finhold, *"Edges vs Circuits: a Hierarchy of Diameters in Polyhedra"*, *Advances in Geometry* 16(4):511–530, 2016):

1. **Exact Definitions (`CircuitDiameterHierarchy.tex` L131–158, L225–251):**
   - Circuits $\mathcal{C}(A, B)$: primitive integer vectors $g \in \ker(A) \setminus \{0\}$ with support-minimal $B g$ (equivalently, normalized 1D intersections of defining hyperplanes).
   - Circuit walk $v^{(1)} = y^{(0)}, \dots, y^{(k)} = v^{(2)}$ with $y^{(i+1)} - y^{(i)} = \alpha_i g^{(i)}$ ($\alpha_i > 0$ arbitrary real — **no** maximality requirement `m` for `f`, `fb`, `fr`, `fbr`, `fs`).
   - Exact properties `f` (feasible), `b` (non-backwards, no opposite pair $g, -g$), `r` (non-repetitive), `s` (sign-compatible with respect to $B$ and $v^{(2)} - v^{(1)}$).
   - Exact strict hierarchy separation criterion (`Theorem 1`, L249–251, and `Lemma ex: with repeated is stronger`, L1868–1914): existence of a polyhedron $P$ and a pair of vertices $(v^{(1)}, v^{(2)})$ whose two circuit distances strictly differ.
2. **Exact Conjecture (`CircuitDiameterHierarchy.tex` L545 & Lemma `ex: 5dim` L2033–2063):**
   - *"In contrast we only know $\mathcal{CD}_{fb} \geq \mathcal{CD}_{f}$ and $\mathcal{CD}_{fbr} \geq \mathcal{CD}_{fr}$ when the non-backwards restriction is dropped. These are the only weak inequalities in the hierarchy, and we conjecture that these are strict as well. In Lemma~\ref{ex: 5dim}, we explain why a polytope proving this conjecture has to be of dimension five or higher."*
3. **Scope Honesty:** `TARGET.md` L23 and `PROOF.md` §6 honestly disclose that $n = 6$ leaves open whether a $5$-dimensional polytope separates $\mathrm{CD}_{fb} > \mathrm{CD}_f$, and that the proof separates on a vertex pair $(v^{(1)}, v^{(2)})$ (matching Theorem 1 and all separation lemmas of `1409.7638v2`) without computing global polytope diameter over all vertex pairs of $P$.

---

## 2. Line-by-Line Mathematical Audit

| Section / Lines | Claim | Audit Status & Verification |
|---|---|---|
| §2 Proposition 1 (`L55–92`) | $P = \{x \in \mathbb{R}^6 : Bx \le d\}$ is bounded, full-dimensional ($\dim P = 6$), all 18 facets are strictly irredundant (minimal H-representation), and $v^{(1)}, v^{(2)}$ are vertices | **PASS.** $x^\circ = (15,20,15,15,10,10)$ strictly satisfies all 18 facets; every one of the 18 explicit witnesses $w^{(0)}, \dots, w^{(17)}$ strictly violates facet $i$ and strictly satisfies all $j \neq i$; both $v^{(1)} = (0,0,0,0,0,0)$ and $v^{(2)} = (20,30,30,30,30,30)$ lie in $P$ with rank-$6$ tight-facet matrices. Using a strictly irredundant minimal H-representation makes $\mathcal{C}(B)$ canonical and intrinsic to $P$. |
| §3 Proposition 2 & Cor. 2.1 (`L96–149`) | Exact classification of all 88 undirected (176 directed) circuits, $(x_3, x_4)$-factorization, monotonicity invariants ($g_5, g_6 \le g_1, g_1+g_2 \ge 0$ for $g_1 > 0$), and $|F_1| = 11$, $|F_2| = 29$ | **PASS.** The 18 rows span 12 undirected normal directions; $x_3$ appears only in $\{e_3, e_1+e_3\}$ and $x_4$ only in $\{e_4, e_1+e_4\}$, forcing $g_3, g_4 \in \{0, -g_1\}$ for all $g \neq \pm e_3, \pm e_4$. Enumeration of the 8 circuits with $g_1 = 0$ and $20 \times 4 = 80$ circuits with $g_1 > 0$ is complete, primitive, and support-minimal. All monotonicity invariants and Corollary 2.1 counts ($11$ at $v^{(1)}$, $29$ into $v^{(2)}$) match exactly. |
| §4 Proposition 3 (`L154–194`) | $\mathrm{CD}_f \le \mathrm{CD}_{fr} \le 4$, $\mathrm{CD}_{fb} \le \mathrm{CD}_{fbr} \le 5$, $\mathrm{CD}_{fs} = 6$, $\mathrm{CD} = 3$ | **PASS.** Verified the 4-step feasible non-repetitive backwards walk ($g^{(3)} = -g^{(0)} = -e_1$), the 5-step feasible non-backwards non-repetitive walk, exact $\mathrm{CD}_{fs} = 6$ (6 linearly independent sign-compatible circuits with unique strictly positive weights $(30, 30, \frac{10}{9}, \frac{10}{9}, \frac{10}{9}, \frac{20}{9})$), and exact $\mathrm{CD} = 3$ (no 1- or 2-step unrestricted walk). |
| §5.1 Sublemmas 4.1–4.3 (`L212–280`) | Structural 4D reduction $P_{\mathrm{red}}$ ruling out $c_{34} \ge 2$ and $c_{34} = 1$ by hand, and exact subset-sum obstruction on the 6 walks with $N_- \ge 30$ | **PASS.** Checked every case of Sublemma 4.1 (all 9 applicable 4D first steps) and Sublemma 4.2 (all 6 applicable $g_1 > 0$ first steps reaching $x_1^{(1)} \in [30, 31]$; exact $11$ feasible 3-step walks in $P_{\mathrm{red}}$ all satisfy $N_- = 10$), plus exact feasibility and subset-sum bounds for all 4 families (6 walks incl. $x_5 \leftrightarrow x_6$ symmetry) in Sublemma 4.3 (including $t \in [\frac{10}{9}, \frac{11}{9}]$ for Walk 2). |
| §5.2 Proposition 4 Direct 6D Certification (`L283–302`) | Exhaustive zero-float proof that no feasible walk of length $\le 3$ (any) and no feasible non-backwards walk of length $4$ exists in $P$ | **PASS.** The partition via $W = \operatorname{span}\{c_0, c_3, \Delta v\}^\perp$ into Case I (anti-parallel $\pi_W(c_1), \pi_W(c_2)$) and Case II ($\pi_W(c_1) = \pi_W(c_2) = 0$) is mathematically 100% exhaustive over all $11 \times 176 \times 176 \times 29$ 4-tuples with $\alpha_j > 0$. Combined with Proposition 3 and Lemma `ex: 5dim` (and direct $k \le 3$ exhaustion), this proves $\mathrm{CD} = 3 < \mathrm{CD}_f = \mathrm{CD}_{fr} = 4 < \mathrm{CD}_{fb} = \mathrm{CD}_{fbr} = 5 < \mathrm{CD}_{fs} = 6$. |

---

## 3. Independent Exact Zero-Float Verification (Pre-`verify.py`)

Before inspecting `verify.py`, we wrote and executed `scratch/independent_check_bdf1409.py` under `.venv/bin/python -B -W error -u` (AST-verified strictly zero float constants and zero `ast.Div` nodes — pure `int` and `fractions.Fraction`):

- **Exit code:** `0` (`ALL INDEPENDENT ZERO-FLOAT CHECKS PASSED.`).
- **Proposition 1:** Verified interior point $x^\circ$, all 18 explicit facet irredundancy witnesses $w^{(i)}$, and rank-$6$ tight-facet matrices at $v^{(1)}, v^{(2)}$.
- **Proposition 2 & Cor. 2.1:** Independently enumerated all 1D kernels of all $\binom{12}{5} = 792$ 5-subsets of $\mathcal{N}$, directly verified support-minimality of $B g$ for all **88 undirected / 176 directed** circuits, verified monotonicity invariants, and confirmed $|F_1| = 11, |F_2| = 29$.
- **Proposition 3:** Independently verified the 4-step `fr` walk, 5-step `fbr` walk, exact $\mathrm{CD}_{fs} = 6$, and exact $\mathrm{CD} = 3$ (exhaustively testing all $\binom{176}{2}$ pairs of directed circuits).
- **Proposition 4 (Direct 6D Exhaustion):**
  - Length $\le 3$ (all walks, including backwards): all `1,730` orthogonal triples certified strictly infeasible (`CD_f = CD_fr = 4`).
  - Length $4$ (all non-backwards walks in $\mathbb{R}^6$, allowing repetitive walks): all **`116,448` Case-I** pairs (exact integer $3\times 3$ Cramer + exact general `Fraction` RREF & Fourier–Motzkin fallback when rank $< 3$) and all **`2,344` Case-II** pairs (general multi-dimensional `Fraction` RREF + exact Fourier–Motzkin) certified strictly infeasible (`CD_fb = CD_fbr = 5`).
- **4D $P_{\mathrm{red}}$ Sublemmas:** Independently verified Sublemma 4.1 (`0` feasible 2-step walks), Sublemma 4.2 (`11` feasible 3-step walks, all with $N_- = 10$), and exact feasibility of all 4 families in Sublemma 4.3.

---

## 4. Mechanical `verify.py` Run

After completing the blind audit and independent check, we inspected and ran:
```
.venv/bin/python -B -W error -u targets/bdf-1409.7638-circuit-fb-vs-f/verify.py
```
- **Result:** Exit code `0`, `ALL CHECKS PASSED` (AST-verified `0` float constants; all 5 `/` operators are exact `Fraction / Fraction` divisions; passes all 5 stages matching our independent counts `116,448` Case-I and `2,344` Case-II identically).

---

## 5. Verdict

**Verdict: PASS.** The proof and exact zero-float rational certification are completely airtight (zero flaws, zero typos), unconditionally resolving the remaining open conjecture of Borgwardt–De Loera–Finhold (`arXiv:1409.7638v2` / *Advances in Geometry* 2016, L545) by establishing both $\mathrm{CD}_{fb} > \mathrm{CD}_f$ and $\mathrm{CD}_{fbr} > \mathrm{CD}_{fr}$ on an explicit 6-dimensional 18-facet polytope (achieving the full strict chain $\mathrm{CD} = 3 < \mathrm{CD}_f = \mathrm{CD}_{fr} = 4 < \mathrm{CD}_{fb} = \mathrm{CD}_{fbr} = 5 < \mathrm{CD}_{fs} = 6$).
