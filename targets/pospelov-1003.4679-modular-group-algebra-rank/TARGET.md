---
source: "Alexey Pospelov, 'Bounds for Bilinear Complexity of Noncommutative Group Algebras' (arXiv:1003.4679v1, 2010), Section 7 (Conclusion), Open Question 3 (line 720)"
status: reported
owner: scout-4
updated: 2026-11-29T06:32:00Z
identifiers:
  - "arXiv:1003.4679v1"
---

# Minimal Rank Criterion for Modular Noncommutative Group Algebras ($k[G]$, $\operatorname{char} k = p$)

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1003.4679/main.tex` (Section 7, Open Question 3, line 720):

> On the other hand, a commutative group algebra over algebraically closed field of characteristic $p$ is of minimal rank iff its Sylow $p$-group is cyclic. An open question is if similar effects also hold for noncommutative group algebras.

## Gate 1 Novelty Receipt

- Checked `tools/novelty_grep.py "1003.4679" "Pospelov" "minimal rank" "group algebra"`: 0 matching entries (`Dugongue__MathProofs` `CayleyTableAndGroupAlgebra` concerns group isomorphism / Cayley tables, not bilinear complexity / minimal rank).
- Checked `tools/isitsolved_watch.py query "group algebra minimal rank"`: 0 matching entries.
- Checked `gh search code "1003.4679"` and `search_web` (`2010–2026`): 0 solutions to Pospelov's Section 7 Q3.
- Note: Gate 2 novelty passed in `notes/novelty-gate2-watch-6.md` (`PASS`); the initial submission failed `AUDIT.md` due to a misquoted Bläser sufficiency criterion in `1003.4679v1` lines 230–240 (`T_3(k)` and `k[A_4]` at $p=2$ fail minimal rank) and minor editorial nits, all corrected in the present resubmission.

## Summary of Settlement (`PROOF.md`, `verify.py` -> `PASS`)

We refute the conjectured Sylow-cyclicity characterization for noncommutative group algebras $k[G]$ over algebraically closed fields $k = \overline{\mathbb{F}}_p$, and determine the exact landscape of minimal rank in small characteristic-$p$ noncommutative group algebras:

1. **Cyclic Sylow $p$-subgroup $\not\implies$ minimal rank (Non-basic counterexample $G = A_4$, $p = 3$):**
   $A_4$ has cyclic Sylow $3$-subgroup $\mathbb{Z}_3$, yet $V_4 \trianglelefteq A_4$ yields the central idempotent $e_0 = \sum_{v \in V_4} v \in \overline{\mathbb{F}}_3[A_4]$ splitting $\overline{\mathbb{F}}_3[A_4] \cong \overline{\mathbb{F}}_3[\mathbb{Z}_3] \times M_3(\overline{\mathbb{F}}_3)$ ($\dim = 12, t = 2$). By Bläser's classification (`Bl04`, *SIAM J. Comput.* 34(2):277–298, 2004), an algebra with an $M_3(k)$ simple factor cannot be of minimal rank, so $\operatorname{rk}(\overline{\mathbb{F}}_3[A_4]) \ge 23 > 22 = 2\dim - t$.
2. **Cyclic Sylow $p$-subgroup $\not\implies$ minimal rank (Superbasic counterexamples $S_3$ at $p=3$, $D_{10}$ and $F_{20}$ at $p=5$):**
   Even when $k[G]$ is **superbasic** ($k[G]/J \cong k^t$, free of $M_d(k)$ simple factors for $d \ge 2$), cyclic Sylow $p$-subgroup still fails to imply minimal rank. Via a self-contained $2$-slice pencil lower bound ($\dim(\ker L_w \cap \operatorname{im} L_w) \ge 2$ for every $w \in J \setminus J^2$), we prove:
   - $\operatorname{rk}(\overline{\mathbb{F}}_3[S_3]) \ge 11 > 10$,
   - $\operatorname{rk}(\overline{\mathbb{F}}_5[D_{10}]) \ge 19 > 18$,
   - $\operatorname{rk}(\overline{\mathbb{F}}_5[F_{20}]) \ge 37 > 36$.
   (The same proof also refutes the incomplete Bläser sufficiency criterion printed in `arXiv:1003.4679v1` lines 230–240 via $T_3(k)$, giving $\operatorname{rk}(T_3(k)) \ge 10 > 9$.)
3. **Infinite family of noncommutative modular group algebras of exact minimal rank ($\overline{\mathbb{F}}_2[D_{2n}]$, odd $n \ge 3$):**
   For every odd $n \ge 3$ over $k = \overline{\mathbb{F}}_2$, $k[D_{2n}] \cong k[\mathbb{Z}_2] \times M_2(k)^{(n-1)/2}$ ($\dim = 2n, t = (n+1)/2$, cyclic Sylow $2$-subgroup $\mathbb{Z}_2$) achieves **exact minimal rank** $\frac{7n - 1}{2} = 2\dim - t$ via explicit rank-$3$ ($k[\mathbb{Z}_2]$) and Strassen rank-$7$ ($M_2(k)$) bilinear algorithms (explicitly verified in `verify.py` for $n=3,5,7$).
4. **Status of the converse direction ($\text{minimal rank} \implies \text{cyclic Sylow } p$):**
   Using the same self-contained $2$-slice pencil bound, the small non-cyclic Sylow-$2$ test algebras $\overline{\mathbb{F}}_2[A_4]$ ($\operatorname{rk} \ge 22 > 21$), $\overline{\mathbb{F}}_2[D_4]$ ($\operatorname{rk} \ge 16 > 15$), and $\overline{\mathbb{F}}_2[Q_8]$ ($\operatorname{rk} \ge 16 > 15$) all **fail** minimal rank. Whether any non-cyclic-Sylow group algebra can achieve minimal rank remains open.
