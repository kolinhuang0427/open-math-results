# Blind Pro R1 Audit: `orourke-cs0212050-3manifolds-boxes`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/orourke-cs0212050-3manifolds-boxes/`
- **Verdict:** **`R1 PASS`** (`0` blocking flaws; `4` minor non-blocking polish nits `N1`–`N4`, with `N1` recommended for 1-sentence polish before final `PROOF.md`)
- **Label:** `written proof, internally audited` *(not external peer review; not Lean 4)*
- **Blindness:** Audited strictly against primary arXiv LaTeX sources (`arXiv:cs/0212050v2` `open.tex` L207–222; `arXiv:cs/0110059` `Euler.tex` L113–155), `TARGET.md`, `notes/attack-3-proof.md`, and `notes/attack-3-verify.py`. Did not inspect any `watch-*`, scout, or other author brainstorming notes.

## 1. Audited Artifact SHA-256 Receipts

| File | SHA-256 |
|---|---|
| [TARGET.md](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/TARGET.md) | `b033f49cf49350705b271691db7e4f1e094dfe6bfe52a131e6fe66228132ef2f` |
| [notes/attack-3-proof.md](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-proof.md) | `5ec7a1c6f7224851ed7eee2de92474112b258c4e0e5712704503aa47b2a12fcb` |
| [notes/attack-3-verify.py](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py) | `29fe5e6971a6a77c3cb6d0a00fc46a6640dabe89549f1ff59f6e501f5ced7249` |

## 2. Primary-Source Statement & Model Fidelity

- **Primary source checked:** Downloaded and inspected `arXiv:cs/0212050v2` (`open.tex` L207–222, J. O'Rourke, *"$3$-Manifolds Built of Boxes"*, CCCG 2002) and companion paper `arXiv:cs/0110059` (`Euler.tex` L113–155, M. Donoso & J. O'Rourke, *"Nonorthogonal Polyhedra Built from Rectangles"*).
- **Exact match:** `TARGET.md` and `notes/attack-3-proof.md` reproduce O'Rourke's open problem verbatim (`open.tex` L214–222). The polyhedral-manifold model in Section 1 of `notes/attack-3-proof.md` (finite embedded face-to-face polyhedral cell complex whose $3$-cells are closed rectangular boxes, permitting coplanar facets, with every $2$-face shared by two boxes and every vertex link $\Sigma_x \cong \mathbb{S}^2$) matches Donoso–O'Rourke's exact polyhedral definition (`Euler.tex` L113–118, L152–155) one dimension higher.
- **Strength of result:** The Main Theorem proves the affirmative answer for **every** closed polyhedral $3$-manifold $M \subset \mathbb{R}^4$ built of rectangular boxes (arbitrary global $3$-manifold topology, in particular $M \cong \mathbb{S}^3$), since the extreme vertex link $\Sigma_{v^*} \cong \mathbb{S}^2$ always has genus $0$. The equivalence with global orthogonality per connected component follows immediately because removing the codimension-$2$ $1$-skeleton leaves each connected $3$-manifold component connected, so its dual facet graph is connected and propagates a single orthonormal frame of $\mathbb{R}^4$ across all green $2$-faces.

## 3. Section-by-Section Independent Audit

### Section 2 (`Theorems 2.1–2.3`)
- **Theorem 2.1(1)–(2) (Extreme red link $G_r(v^*) \subset H_-$, simplicity, $\delta(G_r) \ge 5$):** Verified line by line. Choosing generic $\lambda \in S^3$ distinguishing all vertices of $M$ ensures $v^*$ is a corner of every incident red $2$-face, placing every red $\frac{\pi}{2}$-arc strictly inside the open hemisphere $H_- = \{x \cdot \lambda < 0\}$. Simplicity follows from orthogonality ($u \perp w$) and embeddedness of $|M|$. The red edge-link argument in $S_u^2$ cleanly rules out $\deg_{G_r}(u) \in \{1, 2, 3, 4\}$ because consecutive red vertices along $P_e$ lie in the same octahedron and in $H_-$ (so no antipodal pairs occur, forcing $w_i \perp w_{i+1}$).
- **Theorem 2.1(3) ($2$-connectivity and $3/4$-cycle faces in $16$-cells $\mathcal{O}_f \cap H_-$):** Removing finitely many vertices from any open connected component $f$ of $\Sigma_{v^*} \setminus G_r(v^*)$ leaves $f$ connected across green edges, so all octants of $f$ belong to a single rotated $16$-cell $\mathcal{O}_f$, forcing $|\partial f \cap V(G_r)| \le 4$ with pairwise orthogonal boundary vertices. Connectedness is airtight. For $2$-connectivity, the leaf-block contradiction is mathematically valid, with one minor wording nit **`N1`** (see Section 5) when $\ge 3$ blocks meet at a cut-vertex $x$ across multiple faces of the leaf block $B_1$.
- **Theorem 2.2 (No adjacent $4$-cycle faces; $k_v = 2 q_v \le d_v$):** Verified. Two $4$-cycles sharing $(v, u)$ place two closed $\frac{\pi}{2}$-arcs inside the open semicircle $I = \{v, u\}^\perp \cap S^3 \cap H_- \cong (0, \pi)$, which must overlap in a nontrivial arc (violating embeddedness) or coincide (forcing identical $16$-cells and making $(v, u)$ green). Works verbatim for arbitrary multi-octant green hats.
- **Theorem 2.3 (Global orientation consistency & exact $4$-cycle edge table):** Independently verified all $4 \times 4$ determinant signs and permutation parities on **both** edges $(v, u_0)$ and $(v, u_1)$ of a $4$-cycle face $f = (v, u_0, w_0, u_1)$. Crucially, defining $\sigma_v(y) = x \cdot z$ and $\tau_v(y) = \det_4(v, x, y, z)$ purely from consecutive vertices of $C_v = \partial \mathrm{star}_{G_r}(v)$ makes the construction completely immune to multi-octant green hats, while $\mathcal{O}_{f_{k-1}} \neq \mathcal{O}_{f_k}$ still guarantees $\sigma_v(u_k) \neq 0$ and $\tau_v(u_k) \neq 0$ at every red edge.

### Section 3 (`Lemmas 3.1–3.8`)
- **Lemmas 3.1–3.2 (Local forbidden adjacent pairs):** Verified algebraically; neither requires global simplicity of $C_v$.
- **Lemma 3.3 (Gnomonic projection, Sign Automaton, Hopf–Umlaufsatz $\#\mathrm{ref} = m + W - 1$, Angle Closure):** Verified algebraically and cross-checked on concrete 3D spherical $\frac{\pi}{2}$-arc polygons. Note also that for *any* pole $p_* \in U(P)$, the entire simple closed curve $P$ lies strictly in $\{x \cdot p_* > 0\}$, so the unique component $R$ of $S^2 \setminus P$ with area $< 2\pi$ automatically lies strictly in $\{x \cdot p_* > 0\}$, ensuring the gnomonic image is a simple CCW planar polygon. Minor statement nit **`N2`**: $L \ge 5$ is used in the proof of $m \ge 1$ (always satisfied since $L = d_v + q_v \ge 5$).
- **Lemmas 3.4–3.7 (Sign-Flip Angle Lemma, Radius/Angle Bounds, No `(2,1,2)`/`(3,4,3)`, Girard + Even-Cosine + Odd-Radius):** Verified every sign, determinant, and trigonometric identity both symbolically and numerically. In particular, in Lemma 3.6, $p_0 \cdot p_3 = s_1 \sin\beta > 0$ guarantees $[p_0, p_1]$ and $[p_3, p_4]$ are always disjoint edges even for small $L$.
- **Lemma 3.8 (Unique simple $5$-gon `(1, 2, 2, 1, 4)`):** Verified all four sign-count cases ($0, 4, 2\text{-nonadj}, 2\text{-adj}$ negative cosines) and exact turn-sign evaluations, confirming area $< 2\pi$ on `(1, 2, 2, 1, 4)`.

### Section 4 (`Propositions 4.1–4.3` & Euler Contradiction)
- **Euler identity (4.1):** Exact ($\sum (2 d_v - 12 + q_v) = -24$).
- **Proposition 4.1 (Triangle nonnegativity & $\mathrm{swap}$-invariance of $W$):** Verified by hand across all $e_3$ cases and by exhaustive enumeration of all $8^3 = 512$ directed triples ($44$ canonical valid triangles, $0$ negative, $30$ tight $= 0$).
- **Proposition 4.2 (Reduction to simple $C_v$ with $d_v + q_v \le 7$):**
  - Step 1 ($d_v + 2 q_v \ge 12$, all $q_v \ge 3$): Exact.
  - Step 2 ($q_v = 2, d_v \le 7$): Pure-combinatorial gap bounds (gap-1 $= 0$, gap-2 $\le 2$, gap-3 $\le 2$) clear $(7, 2)$ and $(6, 2)(1, 3)$ unconditionally; edge non-repetition ($\delta \ge 5$ + Theorem 2.2) and orthogonal-semicircle vertex non-repetition prove simplicity of $(5, 2)$ and $(6, 2)(2, 2)$ across every index case.
  - Step 3 ($q_v = 1, d_v \le 9$): Pinching at $w_0 = u_j$ forces $\ell_1, \ell_2 \ge 5 \implies d_v \ge 9$ (so $d_v \in \{5, 6, 7, 8\}$ are simple); on pinched $(9, 1)$, $L_1 = (u_5, u_1, u_2, u_3, u_4)$ has all non-rectilinear angles and shares exact local triples at $u_2, u_3, u_4$ with $C_v$, so Lemma 3.8 gives two pure $3$-edge corners $(u_2, u_3), (u_3, u_4)$ of weight $W \le 0$, yielding $\sum W \le 6 < 7$.
  - Step 4 (Sign-automaton run bound): Claims A, B, C verified cleanly, collapsing all simple violators to $d_v + q_v \le 7$, i.e. $\{(5,0),(6,0),(7,0),(5,1),(6,1),(5,2)\}$.
- **Proposition 4.3 (Finite case elimination):**
  - Independently reproduced all **18** canonical dihedral pre-LP candidates using a separate unpruned `itertools.product` enumerator without the verifier's redundant `R+/R-` extension (`N3`): exact match (`(5,0): 4`, `(6,0): 2`, `(7,0): 0`, `(5,1): 7`, `(6,1): 5`, `(5,2): 0`).
  - Symbolically verified all **14/14** linear Farkas contradictions directly from Table Part A of `notes/attack-3-proof.md`.
  - Independently verified all **4** trigonometric contradictions (`S1`–`S4`) step by step, checking exact angle ranges, monotonicity of $\cos$ on $(0, \frac{\pi}{2})$, odd-$L$ radius exponents at $w_5$ (`S3`) and $w_3$ (`S4`), and the trigonometric identity $\cos\alpha_4 \cos(\alpha_5 - \delta) - \cos\alpha_5 \cos(\alpha_4 - \delta) = \sin(\alpha_5 - \alpha_4)\sin\delta > 0$.

## 4. Verification Execution & Independent Cross-Checks

1. **Author verifier executed verbatim:**
   ```bash
   .venv/bin/python -B -W error -u targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py
   ```
   Exit code `0` (`<1s`):
   ```text
   [PASS] AST self-audit: imports={ast,sys}, ops={Add,Sub,Mult}, zero floats, zero assert.
   [PASS] Test 1: All geometric, determinant, and trigonometric identities verified.
   [PASS] Test 2: All 512 directed triples -> 44 canonical valid triangles; sum W(c) >= 0 on 44/44 (0 negative, 30 tight=0); W swap-invariant.
   [PASS] Test 3: Pure-combinatorial W-bounds verified: gap-1 max=0, gap-2 max=2, gap-3 max=2 => (6,2)(1,3) <= 2, (7,2)(2,3) <= 4; pinched (9,1) <= 6 < 7.
     Case q=0, d=5: 4 pre-LP canonical patterns
     Case q=0, d=6: 2 pre-LP canonical patterns
     Case q=1, d=5: 7 pre-LP canonical patterns
     Case q=1, d=6: 5 pre-LP canonical patterns
   [PASS] Test 4: Exhaustive 14-case audit -> 18 pre-LP patterns total (0 outside d<=6, q<=1); 14/14 Farkas-certified over Z; exactly 4 trig cases {S1,S2,S3,S4}.
   [PASS] Test 5: Exact radius-exponent identities for S1..S4 and collapse pairs [(5,0),(5,1),(5,2),(6,0),(6,1),(7,0)] verified.
   ALL CHECKS PASSED (EXIT 0).
   ```
2. **Independent unpruned enumerator + Part A symbolic verifier:** Reproduced all `18` pre-LP patterns across all $6$ pairs $d_v + q_v \le 7$ from scratch (using only Theorem 2.3(3), Lemmas 3.1, 3.2, 3.3, 3.6, and 3.7(1)) and symbolically checked all `14/14` rows of Table Part A (`exit 0`).
3. **Independent 3D spherical-polygon fuzzing (`10,000` trials, $L \in \{5, 6, 7\}$):** Constructed concrete simple spherical $\frac{\pi}{2}$-arc polygons in $S^2 \cap H_+$, verifying gnomonic sign conventions, Sign Automaton, Hopf–Umlaufsatz $\#\mathrm{ref} = m + W - 1$, angle closure $\sum s_k \alpha_k = (p - m - 2W)\pi$, Sign-Flip Lemma, Lemma 3.5(1)–(2), Lemma 3.6, Lemma 3.7(2)–(3), Lemma 3.8 (`(1,2,2,1,4)`), and $\sum W \le 2L - 12$ on every sampled polygon (`exit 0`).

## 5. Minor Non-Blocking Polish Nits (`N1`–`N4`)

- **`N1` (Recommended 1-sentence polish before `PROOF.md` — Theorem 2.1(3), `attack-3-proof.md` L55–57):** If $G_r(v^*)$ has a cut-vertex $x$ joining $\ge 3$ blocks embedded across *multiple* faces of a leaf block $B_1$, then $G_2 \setminus \{x\}$ (where $G_2 := G_r \setminus (B_1 \setminus \{x\})$) is disconnected and need not lie in a single face $U$ of $B_1$ (and $x$ should be introduced as the cut-vertex of a leaf block $B_1$). **1-sentence fix:** pick a leaf block $B_1$ attached at its cut-vertex $x$, choose *any* face $U$ of $B_1$ intersecting $G_r \setminus B_1$, and define $H_2 := (G_r \cap U) \cup \{x\}$; then $H_2$ is connected with $\deg_{H_2}(y) \ge 5$ for all $y \in H_2 \setminus \{x\}$, $B_1 \setminus \{x\}$ lies in a unique face $W$ of $H_2$ with $|\partial W \cap V(H_2)| \ge 3$, and $f := U \cap W$ is a single connected face of $G_r$ with $\partial f = \partial U \cup \partial W$ and $|\partial f \cap V(G_r)| = |\partial U| + |\partial W \cap V(H_2)| - 1 \ge 5 > 4$.
- **`N2` (Lemma 3.3 header, `attack-3-proof.md` L125–133 & L156):** Add the hypothesis $L \ge 5$ to Lemma 3.3's statement so that $m \ge 1$ in Lemma 3.3(3) follows without relying on the parenthetical "(impossible for $L \ge 5$)" in the proof. (Always holds at every application since $L = d_v + q_v \ge 5$.)
- **`N3` (`attack-3-verify.py` L566–569, L631–634):** The DFS filter forbids `(a, 1, c)` for `a, c in ("2", "R+")` and `(a, 4, c)` for `a, c in ("3", "R-")`, slightly broader than Lemma 3.6's `(2, 1, 2)` / `(3, 4, 3)`. Completely harmless and redundant under Theorem 2.3(3) (confirmed by independent unpruned enumeration).
- **`N4` (Case count wording, `attack-3-proof.md` L314 & `attack-3-verify.py` L849):** There are $15$ pairs $(d_v, q_v)$ with $d_v \ge 5, 2 q_v \le d_v, d_v + 2 q_v \le 11$; `verify_exhaustive_and_farkas()` runs $15$ DFS subcases covering $14$ of those pairs (`(6, 2)` split into `(2, 2)` and `(1, 3)`), while the $15$th pair `(7, 2)` is cleared unconditionally in Test 3. All $6$ pairs needed by Proposition 4.2 Step 4 ($d_v + q_v \le 7$) are covered.

## 6. Final Verdict

**`R1 PASS`** (`written proof, internally audited`, `0` blocking flaws, `4` minor polish nits `N1`–`N4`). Verification command:
```bash
.venv/bin/python -B -W error -u targets/orourke-cs0212050-3manifolds-boxes/notes/attack-3-verify.py
```
