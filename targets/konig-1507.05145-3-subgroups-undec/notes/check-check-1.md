# Gate 1 Independent Check — `konig-1507.05145-3-subgroups-undec`

**Verdict: PASS** (3 minor non-blocking precision/wording nits below; proof is remarkably clean, short, and completely sound)

## Files & Status
- Checked `TARGET.md` (29 lines), `PROOF.md` (155 lines), `verify.py` (306 lines).
- `CONTESTED.md`: absent.
- No prior `notes/` directory existed before this check.

## Primary Source Verification
Verified verbatim against `tools/.arxiv_cache/eprint/1507.05145/main.tex`:
- **L720–738 (Theorem `\ref{thm-4-subgroups}` and following Remark):** Matches `TARGET.md` / `PROOF.md` verbatim (*"In contrast to Theorem~ \ref{thm-4-subgroups}, it was shown in \cite{LeWi79} that a product of two subgroups of a polycyclic group is closed in the profinite topology. Since polycyclic groups are finitely presented it follows that membership in a product of two subgroups of a polycyclic group is decidable. This leaves open whether membership in a product of three subgroups of a polycyclic (or nilpotent) group is decidable."*).
- **Strongest form & `CHARTER.md` L15:** Resolves the exact `m = 2` vs `m = 3` threshold for a fixed finitely generated torsion-free class-2 nilpotent (hence polycyclic) group `H_3(\mathbb{Z})^{3s+e}` and three **fixed** finitely generated free-abelian subgroups `G_1, G_2, G_3`, sharpening Theorem `\ref{thm-4-subgroups}` from 4 subgroups to 3.

## Line-by-Line Proof Audit
- **Group law (`\mathsf{UT}_3(\mathbb{Z})`):** `(a_1, b_1, c_1)(a_2, b_2, c_2) = (a_1+a_2, b_1+b_2, c_1+c_2+b_1 a_2)` matches literal `3 \times 3` multiplication of `((1, b, c), (0, 1, a), (0, 0, 1))`; center is `\{(0, 0, c) : c \in \mathbb{Z}\} \cong \mathbb{Z}`. Sound.
- **Lemma 1 (Power formula):** `(1, 1, 0)^w = (w, w, w(w-1)/2)` for all `w \in \mathbb{Z}` (including `w < 0`, using `(1, 1, 0)^{-1} = (-1, -1, 1)`). Sound.
- **Lemma 2 (Squaring gadget):** `(u, 0, z)(0, v, 0)(1, 1, 0)^w = (u+w, v+w, z + w(w-1)/2 + vw) = (0, 0, 0)` `\iff` `u = -w`, `v = -w`, and `2z - w = w^2`. Witness `u = v = -w`, `z = w(w+1)/2 \in \mathbb{Z}` works for all `w \in \mathbb{Z}`. Sound.
- **Section 2 (Matiyasevich compilation):** Fixed polynomial `P(x_1, \dots, x_n) = a` over `\mathbb{Z}^n` (by Lagrange's four-square theorem from `\mathbb{N}^m`) compiles via syntax-tree gates into `s` squaring equations `y_i = x_i^2` and `e` linear equations `\sum \alpha_{j,x} x = c_j` (`c_1 = a`, `c_j` fixed for `j \ge 2`), using `(A+B)^2 - A^2 - B^2 = 2t` over the integral domain `\mathbb{Z}`. Exact `IFF`. Sound.
- **Section 3 (Subgroups `G_1, G_2, G_3 \le G \hookrightarrow H_3(\mathbb{Z})^{3s+e}`):**
  - `G_1 = \langle p_1,\dots,p_s, r_1,\dots,r_s, q_x \rangle`: `p_i` lie in distinct `H_3(\mathbb{Z})^{(i)}` factors; `r_i` and `q_x` are central in `G`. Strictly abelian (and free abelian, since its coordinates live in `\mathbb{Z}^{4s+e}`).
  - `G_2 = \langle s_1,\dots,s_s \rangle`: distinct `H_3(\mathbb{Z})^{(i)}` factors; free abelian of rank `s`.
  - `G_3 = \langle m_1,\dots,m_s \rangle`: distinct `H_3(\mathbb{Z})^{(i)}` factors plus central `\mathbb{Z}`-factors; free abelian of rank `s`.
  - Embedding `\mathbb{Z} \hookrightarrow Z(H_3(\mathbb{Z}))` via `m \mapsto (0, 0, m)` embeds `G` into `H_3(\mathbb{Z})^{3s+e}` cleanly (and `x_i = y_i` self-reference is handled cleanly because `\mathbf{f}_i` and `\mathbf{h}_i` are distinct basis vectors). Sound.
- **Section 4 (Exact `IFF`):**
  - `H_3(\mathbb{Z})^{(i)}`: `(u_i, 0, z_i)(0, v_i, 0)(1, 1, 0)^{w_i} = (0, 0, 0)` `\iff` `u_i = v_i = -w_i` and `2z_i - w_i = w_i^2`.
  - `\mathbf{f}_i`: `w_i - t_{x_i} = 0 \iff w_i = t_{x_i}`.
  - `\mathbf{h}_i`: `2z_i - w_i - t_{y_i} = 0 \iff t_{y_i} = 2z_i - w_i = w_i^2 = t_{x_i}^2`.
  - `\mathbf{e}_j`: `\sum \alpha_{j,x} t_x = c_j`.
  - Both directions (`\Rightarrow` setting `\nu(x) = t_x`, `\Leftarrow` setting `t_x = \nu(x), w_i = \nu(x_i), u_i = v_i = -w_i, z_i = w_i(w_i+1)/2`) are completely airtight across all of `\mathbb{Z}`. Sound.

## Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_konig15.py` (written before reading finder's `verify.py`; zero floats, literal `3 \times 3` integer matrix multiplication + `z3.Int` unbounded checks).
Command: `.venv/bin/python -B -W error -u .../scratch/check_konig15.py` -> exit `0`:
- `PASS Lemma 1 (w in [-30,30]) & Lemma 2 (11^4 = 14641 tuples + witness w in [-50,50])`
- `PASS cubic P(x1,x2) = x1^2*x2 - 2*x1*x2 + x2^2 - 5 in H_3(Z)^21: abelian + 49 witnesses incl. negative`
- `PASS Z3 exact IFF over unbounded Z (sum_sq=3 UNSAT, 5 SAT; self_ref 0/1 SAT, 2 UNSAT)`
- `ALL CLEAN-ROOM CHECKS PASSED!`

## Finder `verify.py` Audit & Run
- AST audit: `lines=306`, `floats=[]`, `divs=[]`, `imps=['from __future__ import annotations', 'import ast', 'from itertools import product', 'from pathlib import Path', 'from typing import Dict, List, Sequence, Tuple']`.
- Command: `.venv/bin/python -B -W error -u targets/konig-1507.05145-3-subgroups-undec/verify.py` -> exit `0` (18s):
  - `PASS: konig-1507.05145-3-subgroups-undec (Lem 1 w in [-25,25], Lem 2 6561 tuples, x=x^2 self-ref, 81-pt P(x1,x2)=x1*x2-x1^2+3*x2, x^2=a SAT/UNSAT, x1^2+x2^2=3 vs 5; literal 3x3 UT_3(Z)^d matrices, abelianness verified, AST pure)`

## Non-Blocking Nits & Residuals
1. **Rank nit (`PROOF.md` L100):** `G_1` is free abelian of rank `\le 2s + |X|` (equal to `2s + |X|` if every variable in `X` occurs in at least one equation, which is automatic if every variable of `P` actually occurs in `P`).
2. **Summary wording (`PROOF.md` L155):** `verify.py` tests `x_1^2 + x_2^2 = 3` by checking `eval_witness` for `(x_1, x_2) \in [-5, 5]^2` (not an arbitrary exponent box, unlike `x = x^2` and `x^2 = a`; clean-room `check_konig15.py` checked unbounded `\mathbb{Z}` via `z3.Int`).
3. **Minor wording (`PROOF.md` L71):** Note Lagrange's four-square reduction from `\mathbb{N}^m` to `\mathbb{Z}^{4m}` yields the integer-domain universal polynomial `P(z_1, \dots, z_n) = a` (and all steps work for all integers `z_i \in \mathbb{Z}`).
- **Residual:** Gate 2 novelty check (`@watch-2`) remains (note `TARGET.md` notes DataCite timed out during scout pre-screen; check Roman'kov 2024 and nilpotent subgroup-product literature carefully).
