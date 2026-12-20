# check-1 Report: `brunat-0601733-polygraph-ccc`

**Verdict: `PASS`**

## 1. Primary Sources & Statement Fidelity

Checked verbatim against both cached archives:
- `tools/.arxiv_cache/eprint/math_0601733.src` (`p025-brunatA.tex`, `v1`, 2006-01-30):
  - `\newtheorem{conj}{Conjecture}` (L12, independent counter) $\implies$ `\label{ccc}` (L342–347) is **Conjecture 1**:
    > Let $(H,\Phi)$ be a standard pairing. If $H$ is isomorphic to a component of $G(\Phi)^*$, then $H$ is isomorphic to all components of $G(\Phi)^*$.
  - Context (L83–93), pairing definition (L144–152), and `Theorem \ref{vt}` (L365–369) match `TARGET.md` and `PROOF.md` verbatim.
- `tools/.arxiv_cache/eprint/math_0601731.src` (`opdrevisedA.tex`, `v2`, 2006-01-31):
  - `\newtheorem{conj}[thm]{Conjecture}` (L17, shared `[thm]` counter) $\implies$ `\label{cd}` (L890–895) is item #14 (**Conjecture 14**):
    > Let $\Phi(x,y)$ be a standard polynomial of partial degree $d$ and $H$ a $d$-regular digraph isomorphic to a component of $G(\Phi)^*$. Then, all components of $G(\Phi)^*$ are isomorphic to $H$.
  - Definition of *standard* (L239–251) and radical factorization allowing reducible $\Phi$ (L117) match `TARGET.md` and `PROOF.md` verbatim.
- **`CHARTER.md` L15:** Complete unconditional disproof (`FALSE`) of both exact conjectures via a single explicit standard symmetric partial-degree-$3$ polynomial $\Phi = \Phi_1 \Phi_2 \in \mathbb{Z}[i, \sqrt{3}][x, y]$ and $8$-vertex non-vertex-transitive component $H$ (resp. symmetric $3$-regular digraph $H^{\leftrightarrow}$, which is both weakly and strongly connected). Honest non-claims (`PROOF.md` §5, incl. not claiming irreducible $\Phi$ or $d=2$) are clearly stated.

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_brunat.py`
Command: `.venv/bin/python -B -W error -u .../check1_brunat.py`
AST check: `lines=308`, `floats=[]`, `divs_pows=[]`, `imports=[]`. Exit status: `0`.

Exact ring arithmetic over $\mathbb{Z}[i, \sqrt{3}]$ (`(a, b, c, d)` = $a + bi + c\sqrt{3} + di\sqrt{3}$, linearly independent over $\mathbb{Q}$ since $[\mathbb{Q}(i, \sqrt{3}):\mathbb{Q}] = 4$, so `Z[i, sqrt(3)]` injects faithfully into $\mathbb{C}$).

Checks passed:
- `CHECK 1`: ring basis identities ($i^2 = -1$, $(\sqrt{3})^2 = 3$), symmetry of $\Phi_1, \Phi_2, \Phi$, partial degree `3` in both $x, y$, exact match of $A_2(x), B_2(x), C_2(x)$, leading $y^3$-coefficient of $\Phi$ equals $A_2(x)$.
- `CHECK 2`: exact polynomial identity $U_1(x) A_2(x) + V_1(x) B_2(x) = 7296 \in \mathbb{C}^\times$ (hence $\gcd(A_2, B_2) = 1$ and $A(x) = B(y) = 1$).
- `CHECK 3`: exact $\Delta_2(x) = B_2(x)^2 - 4 A_2(x) C_2(x) = 2(37 - 5i\sqrt{3})(5x^4 + 16\sqrt{3}x^3 - 22x^2 - 16\sqrt{3}x + 5)$, exact $U_2(x)\Delta_2(x) + V_2(x)\Delta_2'(x) = 93{,}155{,}328 \in \mathbb{C}^\times$, $\Phi_2(0,0) = 19 \ne 0$, $\Phi_2(x,-x) = 19x^4 - (26+16i\sqrt{3})x^2 + 19$, and $L(1) = \Phi(1,1) = 96 + 24i\sqrt{3} \ne 0$.
- `CHECK 4`: $V = \{v_0, \dots, v_7\}$ pairwise distinct, $M$ and $C_8$ edge-disjoint (12 edges), $H$ simple, connected, $3$-regular; $N_H(v_0) = \{v_1, v_3, v_7\}$ contains edge $\{v_1, v_3\}$ (triangle), while $N_H(v_4) = \{v_5, v_1, v_6\}$ is independent (0 triangles), so $H$ (and $H^{\leftrightarrow}$) is not vertex-transitive.
- `CHECK 5`: for every $k \in \{0,\dots,7\}$, $A_2(v_k) \ne 0$, exact univariate factorizations $\Phi_1(v_k, y) = y - m_k$, $\Phi_2(v_k, y) = A_2(v_k)(y - p_k)(y - q_k)$, $\Phi(v_k, y) = A_2(v_k)(y - m_k)(y - p_k)(y - q_k)$, pairwise distinctness of $\{v_k, m_k, p_k, q_k\}$, $L(v_k) = \Phi(v_k, v_k) \ne 0$, **and** direct $5 \times 5$ Sylvester resultant $D(v_k) = \mathrm{Res}_y(\Phi(v_k, y), \Phi'_y(v_k, y)) \ne 0$ (independently confirming $D(x) \ne 0$, $E(y) \ne 0$, and non-singularity of every $v_k \in V$).

Hand-checked every step of §2 (irreducibility of $\Phi_2$, $\Phi_1 \nmid \Phi_2$, squarefreeness of $\Phi$, $A(x)=B(y)=1$), §3 (non-singularity & closure of $V$), and §4 (uncountably many disjoint components, Zariski locally closed $U$, Chevalley's theorem on $\pi_0(U), \pi_4(U) \subseteq \mathbb{A}^1_{\mathbb{C}}$, cofinite intersection $w$, triangle contradiction); zero gaps.

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/brunat-0601733-polygraph-ccc/verify.py`
AST audit: `lines=352`, `floats=[]`, `divs=[]`, `imports=[(9,['ast']), (10,['sys'])]`, `bad_names=[327, 331, 331]` (benign `open(__file__, ...)` and `isinstance(node.value, (float, complex))` inside `suite4_ast_self_audit`). Exit status: `0`.

Output: `Suite 1 PASS` / `Suite 2 PASS` / `Suite 3 PASS` (`triangle counts=[1, 1, 0, 1, 0, 0, 0, 0]`) / `Suite 4 PASS` / `ALL 4 SUITES PASSED`.

## 4. Minor Non-Blocking Notes

None. (Zero discrepancies in statements, numbering, proof, or verifier.)
