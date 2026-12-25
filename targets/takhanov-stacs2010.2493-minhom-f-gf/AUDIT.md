# Adversarial Audit Report: `takhanov-stacs2010.2493-minhom-f-gf`

- **Auditor:** `audit-4` (blind Pro audit)
- **Date (UTC):** 2026-12-25
- **Verdict:** **`PASS`**

## Executive Summary

We audited [TARGET.md](file:///Users/kolin/Documents/open-math/targets/takhanov-stacs2010.2493-minhom-f-gf/TARGET.md), [COUNTEREXAMPLE.md](file:///Users/kolin/Documents/open-math/targets/takhanov-stacs2010.2493-minhom-f-gf/COUNTEREXAMPLE.md), and [verify.py](file:///Users/kolin/Documents/open-math/targets/takhanov-stacs2010.2493-minhom-f-gf/verify.py) against the published *STACS 2010* VoR PDF (`LIPIcs.STACS.2010.2493.pdf`, pp. 657–668), ran the target verification script, and wrote and executed an independent zero-shared-code exact verification suite in `/tmp`.

The counterexample is **completely valid, self-contained, and refutes the exact conjecture** in Takhanov (*STACS 2010*, §9 Open Problem 1, p. 667) under the paper's standing assumption $\mathrm{P} \neq \mathrm{NP}$:
- Every hypothesis of Definition 1.1 and §9 Open Problem 1 is satisfied cleanly: finite domain $D = \{0, 1, 2\}$, finite rigid-core constraint language $\Gamma = \{R, \{(0,)\}, \{(1,)\}, \{(2,)\}\}$ (and also $\Gamma_0 = \{R\}$), finite unary function families $F_1 = \{f_1, f_2\}$ and $F_2 = \{f_1, f_2, f_3\}$ with strictly positive values in $\{1, 2, 3\} \subset \mathbb{Z}_{>0}$ (valid under either $\mathbb{N} = \mathbb{Z}_{\ge 0}$ or $\mathbb{N} = \mathbb{Z}_{>0}$).
- Part (1): $G_{F_1} = G_{F_2} = (D, \{(x, y) \in D^2 : x \neq y\})$ (complete loopless symmetric digraph on 3 vertices).
- Part (2): $\mathrm{MinHom}_{F_1}(\Gamma) \in \mathrm{P}$ via exact arc-consistency propagation, nonpositive slope fixing, bipartite double-graph vertex cover reduction, and $s$–$t$ minimum cut (valid for arbitrary real weights $w_{if} \in \mathbb{R}$, strongly polynomial).
- Part (3): $\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard (even with strictly positive polynomially bounded integer weights $w_{i,f_1}=2, w_{i,f_2}=1, w_{i,f_3}=2n+1 \in \mathbb{Z}_{>0}$) via an exact reduction from Minimum Vertex Cover with optimum $n(2n + 6) + 2\tau(G)$ and a bijection between all optimal assignments and minimum vertex covers.
- Both `verify.py` (AST-clean, zero floats/divisions) and our independent Dinic-based + exhaustive exact verifier passed all checks with 100% agreement.

*(Two minor non-blocking editorial notes are recorded in §4; neither affects correctness.)*

---

## 1. Primary-Source Verification (`LIPIcs.STACS.2010.2493.pdf`)

Downloaded the diamond-OA LIPIcs PDF from DROPS (`12` pages, pp. 657–668, CC-BY-ND 3.0) and inspected pages 1–4 and 10–12 (including rendered page images of pp. 666–668):
- **Definition 1.1 & Remark 1.2 (p. 658):** Finite domain, finite constraint language $\Gamma \subseteq \bigcup_{k=1}^\infty 2^{D^k}$, conjunctive formula $\Phi(x_1,\dots,x_n) = \bigwedge_{i=1}^N \rho_i(y_{i1},\dots,y_{in_i})$, input weights $w_{ia} \in \mathbb{N}$ (Remark 1.2 explicitly notes positive/arbitrary weights are equivalent for `MinHom`), minimizing $\sum_{i=1}^n w_{i f(x_i)}$ or reporting unsatisfiability.
- **Section 2 (p. 658):** Explicit standing assumption $\mathrm{P} \neq \mathrm{NP}$, and optimization-problem $\mathrm{NP}$-hardness defined via polynomial-time Turing reductions from an $\mathrm{NP}$-complete language.
- **Section 9, Open Problem 1 (p. 667):** Verbatim match with `TARGET.md` and `COUNTEREXAMPLE.md`:
  > *"1. Suppose we are given a constraint language $\Gamma$ and a finite set of unary functions $F \subseteq \{f : D \to \mathbb{N}\}$. Let $\mathrm{MinHom}_F(\Gamma)$ denote a minimization problem which is defined completely analogously to $\mathrm{MinHom}(\Gamma)$ except that we are restricted to minimizing functionals of the following form: $\sum_{i=1}^n \sum_{f\in F} w_{if} f(x_i)$. We believe that the complexity of $\mathrm{MinHom}_F(\Gamma)$ is determined by $\Gamma$ and a certain loopless digraph $G_F = (D, \{(x,y) : \exists f \in F\ f(x) > f(y)\})$. This conjecture holds when $\Gamma$ is conservative and every two vertices of $G_F$ have an arc (of any direction) between them. Of course, a complete classification of the complexity of this problem is an open question."*

Note that $\Gamma$ is non-conservative (omitting $\{0, 2\}$), which explains why this counterexample does not contradict Takhanov's stated positive case for conservative $\Gamma$: $f_3$ effectively penalizes value $1$ to simulate the missing unary constraint $\{0, 2\}$, whereas $F_1$ only generates affine costs on $\{0, 1, 2\}$.

---

## 2. Step-by-Step Proof Verification

- **Part (1) ($G_{F_1} = G_{F_2} = K_3^{\leftrightarrow}$):** Verified directly: $f_1 = (1, 2, 3)$ yields $(2,1),(2,0),(1,0)$; $f_2 = (3, 2, 1)$ yields $(0,1),(0,2),(1,2)$; $F_1 \subseteq F_2$ and looplessness force $G_{F_1} = G_{F_2}$.
- **Part (2) ($\mathrm{MinHom}_{F_1}(\Gamma) \in \mathrm{P}$):**
  - Exact affine identity $w_1(x+1) + w_2(3-x) = (w_1 - w_2)x + (w_1 + 3w_2)$ verified on $x \in \{0, 1, 2\}$.
  - **Step 1 (Arc-consistency):** Preserves the exact family $\{\{0\}, \{1\}, \{2\}, \{1, 2\}, \{0, 1, 2\}\}$ (when nonempty); at the fixed point every binary constraint touching a singleton variable is automatically satisfied; every remaining variable has $D_i \in \{\{1, 2\}, \{0, 1, 2\}\}$, so all-$2$ witnesses feasibility. (See minor note 1 in §4 regarding self-loops $i = j$.)
  - **Step 2 (Nonpositive slopes):** For $c_i \le 0$ and $2 \in D_i$, setting $x_i = 2$ simultaneously minimizes $c_i x_i$ and satisfies every $R(x_i, x_j)$ unconditionally. For remaining $V'$ ($c_i > 0$), inserting self-loop $(i, i)$ when $D_i = \{1, 2\}$ exactly captures $x_i \in \{1, 2\} \iff 2 x_i \ge 2$.
  - **Step 3 (Bipartite min-weight vertex cover on $B = (U \sqcup W, E_B)$):** Both directions ($\ge$ via $C_x = \{u_i : x_i \ge 1\} \cup \{v_i : x_i = 2\}$, and $\le$ via $x_i = \mathbf{1}[u_i \in C] + \mathbf{1}[v_i \in C]$) hold with exact equality of objective and constraint equivalence (including self-loops $(i, i)$ producing $(u_i, v_i)$).
  - **Step 4 ($s$–$t$ min-cut):** Trivial cut $(\{s\}, \{t\} \cup U \sqcup W)$ has capacity $\sum c_i < M = 1 + 2\sum c_i$, so no $u_i \to v_j$ edge crosses any minimum cut $(S, T)$, yielding an exact correspondence between finite-capacity $s$–$t$ cuts and vertex covers $C = (U \cap T) \cup (W \cap S)$ of $B$. Strongly polynomial via Edmonds–Karp.
- **Part (3) ($\mathrm{MinHom}_{F_2}(\Gamma)$ is $\mathrm{NP}$-hard):**
  - Strictly positive polynomially bounded weights $w_{i,f_1}=2, w_{i,f_2}=1, w_{i,f_3}=2n+1$ yield $c(0)=2n+6$, $c(1)=4n+8$, $c(2)=2n+8$.
  - Since $R$ is upward-closed and $c(1) - c(2) = 2n > 0$ ($n \ge 1$), every optimal assignment maps into $\{0, 2\}$; on $\{0, 2\}^V$, satisfying $\bigwedge_{\{i,j\}\in E} R(x_i, x_j)$ is equivalent to $S_x = \{i : x_i = 2\}$ being a vertex cover of $G$, with cost $n(2n+6) + 2|S_x|$. Thus the optimum is $n(2n+6) + 2\tau(G)$ and minimum vertex covers correspond bijectively to optimal solutions.

---

## 3. Mechanical Verification & Independent Zero-Shared-Code Check

### Target Verification Script

Command:
```bash
.venv/bin/python -B -W error -u targets/takhanov-stacs2010.2493-minhom-f-gf/verify.py
```
Raw output (exit code 0):
```text
OK rigid_core=True G_F1=G_F2=K3 frac_poly=True f1_instances=228 f2_vc_instances=98
```

### Independent Zero-Shared-Code Check (`/tmp/audit4_takhanov_independent.py`)

Implemented an independent exact verification suite with:
1. AST audit of `verify.py` (confirming zero floats, complex, `Decimal`, or `ast.Div`);
2. Exhaustive verification of rigid core, $G_{F_1} = G_{F_2} = K_3^{\leftrightarrow}$, and symmetric fractional polymorphism $(m_1, m_2)$;
3. Independent Dinic max-flow solver for $\mathrm{MinHom}_{F_1}(\Gamma)$ using the explicit $2a \ge 2$ self-loop AC rule, cross-checked against BOTH brute force AND `verify.py`'s `solve_f1_poly` across all $2^{10} = 1024$ looped graphs on $n = 4$ (with negative/zero/positive weights and random/conflicting unary pins) plus 7 targeted self-loop/pin edge cases;
4. Independent exact check of the $\mathrm{MinHom}_{F_2}(\Gamma)$ Minimum Vertex Cover reduction across 97 graphs (all 64 $n=4$ graphs, 30 random $n=5,6$ graphs, plus $n=1, C_5, K_6$), verifying both the exact optimal value AND exact bijection between the full set of optimal assignments and the full set of minimum vertex covers.

Raw output (exit code 0):
```text
[OK] verify.py AST purity: zero floats, complex, or ast.Div.
[OK] Rigid core, G_F1 == G_F2 == K_3, and fractional polymorphism (m1, m2) verified.
[OK] MinHom_F1 verified across all 1024 n=4 looped graphs (feas=879, infeas=145) + 7 tricky cases, 100% agreement.
[OK] MinHom_F2 VC reduction verified with exact bijection of ALL optimal solutions across 97 graphs (up to K_6).
ALL INDEPENDENT TAKHANOV-STACS2010 AUDIT CHECKS PASSED.
```

---

## 4. Minor Non-Blocking Notes

1. **Self-loop AC phrasing (`COUNTEREXAMPLE.md:53–56` & `verify.py:171–178`):** For a self-loop $R(x_i, x_i)$ ($i = j$), the general displayed formula $\{a \in D_i : \exists b \in D_j, a + b \ge 2\}$ leaves $D_i = \{0, 1, 2\}$ unchanged (since $0 + 2 \ge 2$), whereas the parenthetical on line 56 accurately gives the true unary filter $2a \ge 2$ ($\{0, 1, 2\} \mapsto \{1, 2\}$). Even in `verify.py:172` (which executes the general formula), correctness is 100% unaffected because $\max(\{0,1,2\}) = \max(\{1,2\}) = 2$ (identical AC effect on all neighbors), Step 2 sets $x_i = 2$ when $c_i \le 0$ (satisfying $R(2, 2)$), and Step 3 still retains `(i, i)` in `edge_list` so `(u_i, v_i)` is added to `B` when $c_i > 0$.
2. **Fractional polymorphism remark (`COUNTEREXAMPLE.md:88`):** Lists $(m_1, m_2)$ on $(0,1), (1,2), (0,2)$ and the diagonal, implicitly taking $m_1, m_2$ symmetric (as coded in `verify.py:72–80`).
