---
slug: bdfz-0911.2320-circular-splicing-regularity
status: reported
owner: attack-2
source: arXiv:0911.2320v1 (Nov 12, 2009; EPTCS 9(3):25-37, 2009, doi:10.4204/EPTCS.9.3), Section 2.1 (circjDCM09proc.tex L476-477); restated as Problem P1 in arXiv:1510.01574 (Oct 2015, L220-221 & L824-828)
age_years: 17.1
problem_class: formal-languages / circular-splicing / decidability
---

# Bonizzoni–De Felice–Zizza (2009): Decidability of Regularity for Finite Circular Splicing Languages `C(Fin, Fin)`

Exact problem statement (`arXiv:0911.2320v1`, `circjDCM09proc.tex` L476–477; restated as Problem [P1] in Boasson–Bonizzoni–De Felice–Fagnot–Fici–Zaccagnino–Zizza `arXiv:1510.01574`, L220–221 and L824–828):

> *"However, the problem of characterizing circular languages in $\mathrm{Reg}^\sim \cap C(\mathrm{Fin}, \mathrm{Fin})$ remains open. We do not even know if, given $L$ in $C(\mathrm{Fin}, \mathrm{Fin})$, it is decidable whether $L$ is regular."*
>
> **Problem P1 (`1510.01574` L824–828):** *"Given a splicing system $S$, can we decide whether the corresponding generated language $L(S)$ is regular?"*

## Exact Definitions (`0911.2320v1` `circjDCM09proc.tex` L328–404)

- A **finite Păun circular splicing system** is $S = (A, I, R)$ with finite alphabet $A$, finite initial circular language $I \subseteq \sim\! A^*$, and finite rule set $R \subseteq A^* \# A^* \$ A^* \# A^*$.
- Given $r = u_1 \# u_2 \$ u_3 \# u_4 \in R$, $(\sim\! w', \sim\! w'') \vdash_r \sim\! w$ iff there are linearizations $w' = u_2 x u_1$, $w'' = u_4 y u_3$, $w = u_2 x u_1 u_4 y u_3$.
- **Self-splicing is NOT used** (L350–351). **Reflexivity is NOT assumed** (L386). **Symmetry IS assumed WLOG** (L387–399: adding $u_3 \# u_4 \$ u_1 \# u_2$ preserves $L(S)$).
- $L(S) = \sigma^*(I)$ is the smallest circular language containing $I$ and closed under $R$. $C(\mathrm{Fin}, \mathrm{Fin})$ is the class of all $L(S)$ for finite $S$. $L(S)$ is *regular* iff $\mathrm{Lin}(L(S))$ is regular.

## Resolution Summary (Report `#553`)

- **Result (`PROOF.md`):** **UNDECIDABLE ($\Sigma^0_1$-complete)** for both **regularity** and **finiteness** of finite (and regular) symmetric, non-reflexive Păun circular splicing systems $S \in C(\mathrm{Fin}, \mathrm{Fin})$, with $\Sigma^0_1$-hardness holding even for a **fixed** finite alphabet $\hat{\Sigma}$ and **fixed** finite symmetric rule set $\hat{R}$ (varying only a single non-donor initial circular word), and invariant under allowing or forbidding self-splicing. Problems P2 and P3 of `1510.01574` are explicitly excluded.
- **Method:** Replaces live Counter-1/Counter-2 cells `A`/`B` with 2-letter blocks `A1 A2`/`B1 B2` to obtain a cyclically stutter-free flat 2CM simulation $\mathcal{S}^{\mathrm{sf}}_{U', 3^n}$ (4 strictly empty inter-unit boundary intersections + halting finiteness potential $\Psi_1, \Psi_2$), then lifts via the injective 2-letter morphism $\varphi(x) = \mathbf{L}_x \mathbf{R}_x$ with length-$2$ circular donors $\sim\!(\mathbf{L}_c \mathbf{R}_c)$ and symmetric circular rules $\varphi(\alpha)\#\varphi(\beta)\$\mathbf{R}_c\#\mathbf{L}_c$, eliminating all $\#_{[} \ge 2$ cross-splicing, donor-donor splicing, and self-splicing matches; circular Myhill–Nerode separation follows via $\mathrm{Lin}(L(\hat{S}_n)) \cap K_{\mathrm{pin}}$, with $\Sigma^0_1$ upper bound via Berstel–Boasson–Fagnot (`arXiv:1102.0947v1` Theorem `\ref{theodecidable}`).
- **Verification & Audit:** Pure-stdlib zero-float [`verify.py`](verify.py) (`ast.Div=0, ast.Pow=0, floats=0`; 6 full exhaustive unshortcutted symmetric Păun circular BFSs `EXACT_EQ=True, multi_br=0, d_d=0, self_sp=0`, looping `M_loop_d1_c1` `18,249` words, `72,152` $\Psi_1/\Psi_2$ checks, direct circular Myhill–Nerode separation); independently verified in `notes/check-1-report.md`, blind Pro audited in [`AUDIT.md`](AUDIT.md) (`PASS`), and cleared through Gate 3 in `notes/novelty-gate3-watch-4.md`.
