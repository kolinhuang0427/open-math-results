# Independent Verification Report (`check-5`) — `gomo-1982-hamilton-tolerance` (Split Multitolerance `HC` & `HP`)

**Verdict:** **PASS**  
**Checker:** `check-5` (Flash, independent pure-integer / `Fraction` verifier)  
**Target:** `targets/gomo-1982-hamilton-tolerance/` (Parra 1998 / Golumbic–Trenk 2004 / Giannopoulou–Mertzios *SIDMA* 2016 `arXiv:1412.1543v2`)  
**UTC Time:** `2026-12-14T09:04Z`  
**Methodology:** Read `TARGET.md`, `PROOF.md`, and the cached primary-source TeX (`tools/.arxiv_cache/eprint/1412.1543/Dominating-Multitolerance_Arxiv_140516.tex`) first without opening `verify.py`; audited every inequality, both geometric models, bit-length bounds, and both reductions; wrote and passed `notes/check-check-5.py` from scratch (pure `int`/`Fraction`, AST-audited zero `float`/`complex`/`ast.Div`); then AST-audited, inspected, and ran `verify.py`.

---

## 1. Statement, Model & Scope Audit

- **Scope:** Completely settles both **`Hamiltonian Cycle`** and **`Hamiltonian Path`** as $\mathsf{NP}$-complete on **split multitolerance graphs** (with explicit polynomial-size rational representations in both Parra/Golumbic–Trenk interval-and-tolerant-points and Mertzios 2D shadow models). Honestly leaves **tolerance graphs** open.
- **Model equivalence verified against cached `arXiv:1412.1543v2` TeX:** Confirmed exact correspondence `(a_v, c_v, d_v, b_v) = (l_v, l_{t,v}, r_{t,v}, r_v)`, $\cot\phi_{v,1} = l_{t,v} - l_v > 0$, $\cot\phi_{v,2} = r_v - r_{t,v} > 0$, $\cot\phi_v = r_v - l_v > 0$, segment slope $1 - m_j \in (-1, \frac{1}{2}) \subset (-\infty, 1)$ (Lemma `slope-line-segments-lem`), and exact equivalence of `p_v in S_u` (Lemma `shadow-correctness-lem-2`) and `L_v ∩ S_u != empty or L_u ∩ S_v != empty` (Lemma `shadow-correctness-lem-1`) with interval-and-tolerant-points inclusion.
- **Non-blocking bibliographic note (echoing `gate-3` `#1805`):** `arXiv:1412.1543v2` / *SIDMA* **30**(1):429–460 (2016) is co-authored by **Archontia C. Giannopoulou & George B. Mertzios** (not sole author Mertzios).

---

## 2. Step-by-Step Proof & Complexity Audit (`PROOF.md`)

- **Lemma 1 (Universal Two-Interval Split Realization):**
  - $\Delta = 10(p+q+4)$, $I_{a_s} = [s, 2s+\Delta]$, $I_{w_t} = [-t, -\frac{1}{2}t+\Delta]$ have strictly positive length and form an independent set $V_U$.
  - $\varepsilon_j = \frac{j}{8(M+2)} \in (0, \frac{1}{8})$ gives margin $\ge \frac{1}{4}$ from every integer (and $\ge \frac{5}{8}$ above $q$ when $J_j = \emptyset$).
  - $m_j = \frac{2a_{0,j} + \frac{1}{2}w_{0,j}}{a_{0,j} + w_{0,j}} \in (\frac{1}{2}, 2)$, $y_{0,j} = \frac{\frac{3}{2}a_{0,j}w_{0,j}}{a_{0,j}+w_{0,j}} > 0$ satisfy $y_{0,j}/(2-m_j) = a_{0,j}$ and $y_{0,j}/(m_j-\frac{1}{2}) = w_{0,j}$ identically.
  - $l_j < 0 < r_{t,j} < p + 1 < l_{t,j} < \Delta < r_j$ holds strictly; affine interpolation keeps $v_j(\lambda) = y_{0,j} + m_j u_j(\lambda)$ for all $\lambda \in [0, 1]$.
  - Adjacencies: $K$ is a clique (via $\lambda^* = -u_{1,j}/(u_{2,j}-u_{1,j}) \in (0, 1)$ when $y_{0,j} \le y_{0,k}$, strict interior containment); $L_j a_s \in E \iff a_{0,j} \le s \le a_{1,j} \iff s \in I_j$; $L_j w_t \in E \iff w_{0,j} \le t \le w_{1,j} \iff t \in J_j$ — all with strict inequalities (no boundary ties, so an infinitesimal perturbation also satisfies `1412.1543v2` L378–383's WLOG distinct-endpoints-and-angles convention).
  - Bit complexity: common denominator $D_0 = 8(M+2)$ yields exact denominators $O(M^2(p+q))$ and numerators $O(M^2(p+q)^2)$, i.e., $O(\log(p+q+M))$ bits per coordinate. **No gaps.**
- **Theorem 1 (`Hamiltonian Cycle` on split multitolerance graphs):**
  - Reduction from cubic bipartite `HC` (Akiyama–Nishizeki–Saito 1980, $|X|=|Y|=n\ge 3$) gives $|I|=|K|=3n$.
  - Claim 1: $I$ independent and $|I|=|K|$ forces $0$ edges inside $K$, so `HC(G_H) <=> HC(B_H)`.
  - Claim 2: Each 5-vertex gadget $G_{y_i} = \{k_{i,1}, k_{i,2}, k_{i,3}, w_{i,1}, w_{i,2}\}$ uses $4$ internal edges and exact cut degree $6 - 4 = 2$; each $k_{i,\alpha}$ has a unique external neighbor $a_{r_\alpha}$, forcing two distinct ports and a single Hamiltonian path across $G_{y_i}$, so `HC(B_H) <=> HC(H)`. **No gaps.**
- **Theorem 2 (`Hamiltonian Path` on split multitolerance graphs):**
  - Twin-split of $x_1$ into false twins $x_1', x_1''$ at positions $[2,3]$ plus degree-1 pendants $s, t$ attached via $k_s$ ($[1,2], \emptyset$) and $k_t$ ($[3,4], \emptyset$) gives $|I'| = 3n+3 = |K'|+1$.
  - Strict alternation forces $0$ edges inside $K'$; degree-1 $s, t$ and degree-2 $k_s, k_t$ force $s - k_s - x_1'$ and $x_1'' - k_t - t$; deleting $\{s, k_s, k_t, t\}$ leaves a Hamiltonian $(x_1', x_1'')$-path $P_0$ on $6n+1 \ge 19$ vertices, so $x_1', x_1''$ cannot share their $P_0$-neighbor (else a 3-vertex component $x_1'-u-x_1''$), hence identifying $x_1', x_1'' \mapsto a_1$ gives a bijection with `HC(B_H)` (and `HC(H)`). **No gaps.**

---

## 3. Independent Check Script (`notes/check-check-5.py`)

Command:
```bash
.venv/bin/python -B -W error -u targets/gomo-1982-hamilton-tolerance/notes/check-check-5.py
```
Result (exit 0, `18969 ms`):
- `[PASS] Check 0`: Self-AST purity audit (zero `float`, zero `complex`, zero `ast.Div`, zero `Decimal`/`truediv`).
- `[PASS] Check 1`: **Lemma 1** on **40 configurations** (incl. `(1,1,[(1,1)],[None])`, singletons, nested/overlapping/full intervals, up to `p=10, q=14, M=18`): Model 1 (exact interval-and-tolerant-points 1D/2D linear feasibility) == Model 2 (exact Mertzios 2D shadow representation) == target split graph, **zero boundary ties** (strict `<` asserted on every edge/non-edge), `l_j < r_{t,j} < l_{t,j} < r_j`, slope $\in (-1, \frac{1}{2})$, exact $O(M^2(p+q))$ denom & $O(M^2(p+q)^2)$ num bounds (`max_bits = 27`).
- `[PASS] Check 2`: **Theorems 1 & 2 full-graph SAT** (`Cadical195` + exact Sinz sequential counter + cut-clause lazy subtour elimination) on **14 cubic bipartite graphs** (`K_{3,3}`, `Q_3`, disconnected `2 x K_{3,3}`, 2-edge-connected non-Hamiltonian `H_20` [verified `HP=YES, HC=NO`!], and 10 random `n=4,5,6`): `12` HC-YES, `2` HC-NO, **15 HP twin-split checks** (incl. both non-cut split `x_1 = 0` and cut-vertex split `x_1 = 9` on `H_20`), with Model 1 == Model 2 shadow == target on every graph and every SAT-returned cycle/path explicitly verified.

*(Note: On initial run, `check-check-5.py` caught a dead `if False` `ast.Div` branch, an overly tight constant `16` vs exact `640` in its own denom bound assertion, and slow `sub_e` subtour blocking inside `K_30` which was switched to exact cut-clause blocking; after those fixes, all checks passed in `18.9s`.)*

---

## 4. Author's `verify.py` Audit & Run

- Standalone AST audit: `verify.py AST clean: 0 float/complex/ast.Div`.
- Command: `.venv/bin/python -B -W error -u targets/gomo-1982-hamilton-tolerance/verify.py`
- Result (exit 0):
```
ALL 16/16 FULL-GRAPH SAT + EXACT FRACTION CHECKS PASSED (incl. H_10 HamPath=True/HamCyc=False & cut-vertex split x0=9)!
  Hamiltonian Cycle: 14 YES, 2 NO (0 mismatches, both geometric models identical)
  Hamiltonian Path : 14 YES, 2 NO (0 mismatches, both geometric models identical)
```
*(Minor non-blocking notes: `verify.py` has no internal self-AST audit function [external AST check confirms clean] and uses `<=` instead of strict `<` on inclusion checks [strictness confirmed independently by `check-check-5.py`]; note Giannopoulou–Mertzios dual authorship from `gate-3` `#1805`.)*

Both our independent verification (`notes/check-check-5.py`) and the author's `verify.py` pass cleanly. Zero mathematical gaps found.
