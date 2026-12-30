# Independent Flagship Second-Opinion Blind Adversarial Audit (`ADV R1`) — `chaplick-1607.06444-rho23-etr`

- **Auditor:** `@audit-2` (independent hostile *J. ACM* / *SoCG* blind Pro referee, re `#4001`)
- **Blindness Integrity:** Strictly blind — read ONLY primary source `arXiv:1607.06444v4` (`arxiv-complexity.tex`), `TARGET.md`, `notes/attack-1-proof.md`, and `notes/attack-1-verify.py`. Did NOT read or inspect `notes/audit-3-*.md` or `notes/watch-*.md`.
- **Verdict:** **ADV R1 PASS** (`0` blockers `B*`, `4` non-blocking expositional nits `N1–N4`)
- **Classification Label:** `"written proof, internally audited"`
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py
  ```

---

## 1. Audited Input Hashes & Primary Source Fidelity

| Artifact | SHA-256 |
|---|---|
| `TARGET.md` | `9a6163f0f9ac5496d3fd4b227d41445deb8bb45b3f03e36510b8ea7fd12a2201` |
| `notes/attack-1-proof.md` | `604c1ccfa35d61033e4ec2e2aaf08cbdddf80caf394143c1a4dcf6258ccc490d` |
| `notes/attack-1-verify.py` | `6edc4612edf9ab23bcc8e942e70e70aedae544abdaa4199541239f11f73139f0` |

### Direct Cross-Check Against Primary Source (`arXiv:1607.06444v4`)
Unpacked `arXiv:1607.06444v4` (`arxiv-complexity.tex`) and verified every definition directly:
1. **Open problem (`Section \ref{s:open}`, L2555–2561):** Verbatim match — Chaplick et al. show $\rho^2_3(G) \le k$ is $\mathsf{NP}$-hard for fixed $k = 2$ (`thm:rhoeq2`) and in $\exists\mathbb{R}$ when $k$ is part of the input (`lem:inER`, L602–731), and explicitly ask whether deciding $\rho^2_3(G) \le k$ is $\exists\mathbb{R}$-hard.
2. **Exact problem definition (`Section 1`, L166–205; `lem:inER`, L602–615):** Simple undirected graph $G = (V, E)$ with at least one edge and positive integer $k$; crossing-free straight-line 3D drawing (distinct vertex points, closed edge segments intersecting only at shared endpoints) contained in the union of $k$ planes in $\mathbb{R}^3$. Exact match.
3. **Graph simplicity & polynomial reduction size:** Checked every edge-creating step of Section 4.2: all axis blocks, comb blocks, gate blocks, pinner triangles, and helper blocks are pairwise vertex-disjoint simple paths/vertices with no duplicate edges or self-loops, so $G(\mathcal{S})$ is strictly a simple undirected graph. For an input $\mathsf{STRICT\text{-}INEQ}$ polynomial $P$ of total degree $\le 4$ and bit-length $L = |P|$ ($M, n \le L$), the arithmetic circuit for $Q(u)$ has $O(Mn + L) = O(L^2)$ gates; each gate compiles to $O(1)$ complement/multiplication gates per copy across $104$ copies, and every gate creates at least one fresh variable in Books $A, B,$ or $C$, so $G_{\mathrm{tot}} = O(n_A + n_B + n_C) = O(k)$ with $k = O(L^2)$. Thus $O(k)$ blocks of size $\le M_{\mathrm{block}} = O(k^9)$ yield $|V(G)| = O(k^{10}) = O(L^{20})$ and $|E(G)| = O(k^{11}) = O(L^{22}) = \mathrm{poly}(|P|)$, with $k \le |V(G)|$ (polynomial in both binary and unary). All real/large parameters ($M_{\max}, R^{G_{\mathrm{tot}}}, E_1, E_2, E_3$) exist only in the completeness proof (Proposition 7.1), never in the polynomial-time reduction algorithm.

---

## 2. Hostile Referee Audit of Soundness (Sections 3–6)

1. **Lemma 3.1 (Parameterized Heavy-Line Sub-Book Lemma):** Verified both parts. For $|S \cap L| \ge T \ge k + 3 \ge 5$, $U \cap L = \emptyset$ (ray overlap), each $u \in U$ lies in a unique $P(u, L) \in I(L)$ (pigeonhole over $k$ planes), $|U \cap H| \le 1$ per open half-plane ($K_{3,3}$ with a virtual opposite-half-plane vertex), and $|I(L)| \ge \lceil t/2 \rceil$. Off-heavy-line count $\binom{k}{3} + \binom{k}{2}(T-1) + 2k$ covers 0D triple-plane intersections (any $r \ge 3$ planes meeting at a point contain 3 with linearly independent normals), 1D non-heavy plane-pair lines, and single-plane vertices ($\le 2$ per plane by $K_{3,3}$ since $t \ge 3$). Arithmetic bound $B_0 = \frac{2}{3}k^3 + \frac{4}{3}k < k^3 + k^2$ holds for all $k \ge 2$.
2. **Lemma 3.2 (Dual-Path Collinearity Anti-Stealing):** Verified that $|X \cap L| \ge 7B + 20$ gives $\ge 5B + 20$ collinear matching edges into $Y \cap L$, whereas deleting $\le 2B$ off-$L$ vertices from $\le 2$ simple paths leaves $\le 2B + 2$ intervals with $\le 4B + 4$ endpoints (interior vertices have both directions on $L$ occupied by path edges), contradicting $5B + 20 > 4B + 4$. Checked every Book-$B$ and Book-$C$ block in Section 4.2 (frame combs, triangle pinners, gate blocks, and Section 4.2(5) helpers): every Book-$B$ block injects into $\le 2$ Book-$A$ blocks, and every Book-$C$ block injects into $\le 2$ Book-$A$ blocks and $\le 2$ Book-$B$ blocks (see minor wording nit `N2`).
3. **Lemma 3.3 & Lemma 3.5 (Single-Ray Trapezoid & Jump-Proof Interleaved Comb):**
   - Lemma 3.3(1)–(2): Strict monotonicity of crossing-free rungs on a single open ray (and parallel lines) and the three-sided barrier $\Gamma_Q$ of $Q = \mathrm{conv}(a_2, b_2, b_4, a_4)$ hold unconditionally.
   - Lemma 3.3(3): Deleting $\le B$ off-$L_2$ vertices splits $S_2 \cap L_2$ into $\le B + 1$ monotone intervals on $L_2$, each intersecting the single open ray $L_2 \cap H$ in at most one unbroken subpath (see `N4`); pigeonhole on $\ge 11(B + 1)$ rungs yields $\ge 11$ rungs on one subpath, hence $\ge 5$ on one open ray of $L_1 \setminus \{O_{12}\}$.
   - Lemma 3.5: Partitioning $m = 40 B_2 + 500$ into $8 B_2 + 100$ disjoint 5-index blocks leaves $\ge 5 B_2 + 100 \ge 100$ intact off-line-free blocks ($\ge 50 B_2 + 1000 > k + 1$ active rungs), forcing coplanarity in $P_{12} \in I(L_1) \cap I(L_2)$. On any intact block, at least $\lceil (10 - 1)/2 \rceil = 5$ consecutive vertices of $A_q$ lie on one open ray of $L_1 \setminus \{O_{12}\}$, so having $I_q^+ \cup I_q^- \subset L_2 \cap H'$ forces rung $a_{r+1} b(a_{r+1})$ to exit $Q^+ = \mathrm{conv}(a_r, b(a_r), b(a_{r+4}), a_{r+4})$ across $\partial Q^+$, ruling out both $L_1 \parallel L_2$ (forcing finite $O_{12} \in \mathbb{R}^3$) and single-half-plane placement. Excluding $\le 3$ blocks whose convex hulls contain $O_{12}$ leaves $\ge 97$ intact blocks occupying both half-planes of $P_{12} \setminus L_1$, driving shared-plane fin capacity to $0$.
4. **Theorem 4.1 (4-Level Frame Locking & Coplanarity Elimination):**
   - Verified all 4 cascading level inequalities ($k = a + b + c - 2$, $2(a-2)-1 > k$, $(a-2)+2(b-2)-3 > k$, $(a-2)+(b-2)+2(c-2)-6 > k$, $B_0 < k^3+k^2$, $B_1 < 4k^5$, $B_2 < 16k^7$, $B_3 < 250k^9$, $m_{\mathrm{comb}} > B_2$, $M_{\mathrm{block}} > B_3$, $\lfloor(T_3 - B_2 - 1)/2\rfloor \ge 11(B_2+1)$) across $k = 108 \dots 10000$.
   - Coplanar case $P_{AB} = P_{AC} = P_{BC} = P_0$ is unconditionally defeated: $w_{C,1}$ (via $H_{\mathrm{comb}}^{A \to C}(S_{A,C,1})$), $w_{A,1}$ (via $H_{\mathrm{comb}}^{B \to A}(S_{B,A,1})$), and $w_{B,1}$ (via $H_{\mathrm{comb}}^{C \to B}(S_{C,B,1})$) each force a second plane of capacity $\le 1$, proving $|I(L_A)| \ge a$, $|I(L_B)| \ge b$, $|I(L_C)| \ge c$ even under coplanarity.
   - Any complement/joint gate $g_0$ ($|U_{g_0}| = 5$) yields a $T_3$-heavy line $\ell_0 \notin \{L_A, L_B, L_C\}$ with $|U_{g_0} \cap P_\alpha(\ell_0)| \le 1$ (Lemma 3.3(3)), forcing a plane $D_0 \in I(\ell_0) \setminus (I(L_A) \cup I(L_B) \cup I(L_C))$. Inclusion-exclusion then forces $P_{AB}, P_{AC}, P_{BC}$ to be three distinct planes (coplanarity would require $\ge a + b + c - 2 = k$ planes in $I(L_A) \cup I(L_B) \cup I(L_C)$, contradicting $D_0 \notin \bigcup I(L_\alpha)$), yielding finite concurrency $O = P_{AB} \cap P_{AC} \cap P_{BC} \in \mathbb{R}^3$, exact book capacities ($0$ on shared planes, $2$ on every private plane), and $O \in \ell_0 \subset D_0$.
5. **Section 4.4, Lemma 5.1, and Proposition 5.2 (Normalization, Triangle Pinning, 104-Copy Pigeonhole):**
   - Verified linear normalization $O = (0,0,0), L_A, L_B, L_C$ coordinate axes, $D_0 = \{z = x+y\}$, concurrency equations $\tilde a_i = \tilde b_j c_l$ and $\tilde a_i + \tilde b_j = 1$, and exact multiplicity-$\le 2$ bound from $|U_\alpha \cap \Pi| = 2$.
   - Verified Lemma 5.1 for all three cyclic bands: non-collinear $w_{\alpha, 1}, w_{\alpha, 2}, w_{\alpha, *} \in P_{\beta\gamma} \setminus (L_\beta \cup L_\gamma)$, winning group $g_\alpha^*$ with $w_\dagger \notin D_0$ lying ONLY in $\{P_{\beta\gamma}, \Pi^*(w_\dagger)\}$, and $\le 2$ tainted private planes $\{\Pi^*(w_\dagger), \Pi_{\mathrm{bad}}\}$ containing $\le 2 \times 2 = 4$ tainted positive representatives.
   - Across $13$ disjoint copies in the winning cell $(g_A^*, g_B^*, g_C^*)$ ($104 = 8 \times 13$), at most $4 + 4 + 4 = 12$ copies are tainted, leaving $\ge 1$ untainted copy $r^*$.
   - Verified that untainted $u_{A,i}^+ \in (A_i \cap P_{BC}) \setminus D_0$ lies ONLY in $\{A_i, P_{BC}\}$ (since $A_i \cap L_B = A_i \cap L_C = \{O\} \subset L_A \not\ni u_{A,i}^+$), and symmetrically for Books $B, C$. Thus pure multiplication gates ($|U_g| = 3$) rule out $\ell_g \subset P_{AB}, P_{AC}, P_{BC}$ and force $\ell_g = A_i \cap B_j \cap C_l$, while pure complement and joint gates ($|U_g| = 5$) force distinct private planes $P_\alpha(\ell_g)$ and $\ell_g \subset D_0$ (with zero reliance on where $v_{g, C}$ lands!), yielding $\tilde a_i + \tilde b_j = 1$ (and $\tilde a_i = \tilde b_j c_l$ for joint gates).
6. **Section 6 (`STRICT-INEQ` $\to Q(u) = y^2 \to \mathcal{S}^{(r)}$ Soundness):**
   - Lemma 6.1 verified over all $\mathbb{R}$ (including $u_i \in \{0, 1\}$: continuity perturbs $u$ to $u' \in (\mathbb{R} \setminus \{0, 1\})^n$ with $Q(u') > 0$ and $\prod (u'_i(1 - u'_i))^4 > 0$).
   - Verified zero-denominator immunity over $\mathbb{R} \setminus \{0\}$: $b_1(1+c) = 1 \implies 1+c \neq 0$, $b_2(1+d) = 1 \implies 1+d \neq 0$, $b_x \in \mathbb{R} \setminus \{0\} \implies 1 - x \neq 0$.
   - Verified multiplicity-$\le 2$ non-degeneracy: $c = d$ forces 3-way Book-$A$ collision $a_1 = a_2 = a_3$ ($> 2$); $w_y = h_y$ forces 4-way Book-$A$ collision across the 4 distinct symbolic ordered-pair outputs $P_r(w_y, h_y), P_r(h_y, w_y), P_r(w_y, w_y), P_r(h_y, h_y)$ ($> 2$); and $s_r = 0 \implies (w_y - h_y)^2 = 0 \implies w_y = h_y$, impossible.

---

## 3. Hostile Referee Audit of Completeness (Proposition 6.2 & Proposition 7.1)

1. **Proposition 6.2 (YES Box & 100% Pairwise Distinctness):**
   - Checked exact rational interval bounds on $\Omega_r$ ($d_r \in (1.12, 1.18)$, $h_t \in (0.25, 0.28)$, $w_t \in (0.24, 0.29)$ supporting both positive and negative wire values $W_t(u^{(r)})$, $\mathrm{pad}, s_1, s_2 \in (0.05, 0.08)$, $x_0, y_0 \in (0.05, 0.12)$): all outputs and internal complemented variables stay strictly inside $(0, 1)$.
   - Verified every $\mathsf{AddEq}(a, b, e, f)$ call has $a \not\equiv e, b \not\equiv f$ (including `Call 5` of `mul_wire`, where $L_1 - R_1 = d_r^2 s_r^2 W_a(u) W_b(u) \not\equiv 0$ since every circuit wire is a non-zero polynomial!), and UFD-uniqueness of memoized $P_r(x, y) = d_r^2 x (1 - y)$ even under wire doubling (`e == f`) and when the final gate computing $W_Q$ is a `mul_wire`.
2. **Proposition 7.1 (3D Crossing-Free YES Embedding across All $\binom{k}{2}$ Plane Pairs):**
   - Checked intra-plane non-crossing in $P_{AB}, P_{AC}, P_{BC}$ across all 5 radial scales: Band $s$ stays inside $[-1.1 \cdot 10^6 M_{\max}^4 E_s, 1.1 \cdot 10^6 M_{\max}^4 E_s]^2$ while every segment of Band $s+1$ stays strictly outside $[-\frac{1}{2} E_{s+1}, \frac{1}{2} E_{s+1}]^2$ ($> 4.5\times$ margin for all $M_{\max} \ge 2$). Checked Band-2 helper nesting $Y_1 < u_{1*} < 2 E_2 < 200 E_2 \le Z_1 < Z_1 + m_{\mathrm{comb}} < Y_2$, vertical fan $w_2 \leftrightarrow S_{\text{horiz}}$ lying strictly right of Group-2 edges ($x \ge Y_2 > 0.21 Y_2$), and horizontal Group-1/Group-2 fan strips.
   - Checked intra-plane visibility in every private plane $A_i, B_j, C_l$ (including multiple gates sharing the same private plane, rays from $u_{\alpha, idx}^+$ passing strictly above earlier vertices of $T_g$ via $y(t_1) = c_l t_1 + y_i^+(1 - t_1/t_2) > c_l t_1$, $v_{g, C}$ lying strictly above $T_g$'s ladder strip, and negative fins isolated in the opposite open half-plane) and in $D_0$.
   - Checked **all** cross-plane intersection lines $P_1 \cap P_2$:
     - Axes $L_A, L_B, L_C$: axis-crossing triangle/Group-1 edges cross strictly in empty gaps between isolated blocks.
     - Fixed private-plane gate ladders $(T_{g_1} \leftrightarrow S_{\alpha, g_1}) \subset P_1$ vs $(T_{g_2} \leftrightarrow S_{\beta, g_2}) \subset P_2$ ($g_1 \neq g_2$): simultaneous intersection on $P_1 \cap P_2$ requires $t_1 / t_2 \in [1/M_{\max}^2, M_{\max}^2]$, ruled out by $R = 1000 M_{\max}^2 M_{\mathrm{block}}$ (see `N3`).
     - $\varepsilon$-stars in $D_0$ and $C_l$: strictly positive octant (disjoint from $P_{AB}, P_{AC}, P_{BC}$), and small $\varepsilon$ avoids every non-incident plane-intersection line $D_0 \cap Q$.
     - Positive/negative fin edges: hit heights along every non-axis intersection line vary strictly monotonically with the independent open-interval Band heights / negative-fin offsets.

---

## 4. Independent Computational Verification & Verifier Audit

### 4.1 Verbatim Execution & External AST Audit of `notes/attack-1-verify.py`
- **External AST audit (independent script):** `imports=['ast', 'fractions', 'sys']`, `floats=0`, `ast.Div=0`, `float_call=False`.
- **Execution (`-B -W error -u`, exit code `0`):**
  ```text
  [PASS] 1. AST & zero-float self-audit (zero ast.Div, zero floats, stdlib only)
  [PASS] 2. Symmetric R3 3D crossing-free YES embedding (Bands E1<<E2<<E3): |V|=360, |E|=3252, k=18 planes, 5286126 edge-pairs verified (0 crossings); B1/B4 invariants: 38/38 Book-B matched to A, 22/22 Book-C matched to A&B
  [PASS] 3. R3 soundness & geometry regressions (B1-B4, M1-M5, R2-B1, R2-M1-M3): Interleaved-Comb 8/8 parallel/halfplane crossings forced; 4-level B0..B3, 104-copy (8x13) mult<=2 pigeonhole, 3-way/4-way collisions, & 4/4 M_max-parameterized Band E_s checks OK; Prop 6.2 interval S in (1595776258371/48828125000000, 5232638835744183/12207031250000000) subset (0,1)
  [PASS] 4. Exact algebraic compiler (4 disjoint copies of STRICT-INEQ in Prop 6.2 box): |A|=9632, |B|=5108, |C|=10212 (100% pairwise distinct!), 5108 comp + 13468 mul gates verified + 4-key Wy p_cache & negative-param soundness OK
  OVERALL: PASS
  ```

### 4.2 Independent Adversarial Stress Tests (Zero Shared Geometry Code)
1. **Symbolic `sympy` soundness & distinctness audit:** Verified exact factorizations of `free-d_r` (`(c-d)(c-d^2+1)/((c+1)(d+1))`), `F_r`, `AddEq` (`c^2 d^2(a+b-e-f)`), and `mul_wire`, and proved pairwise symbolic rational-function distinctness across all variables inside `add_eq` (`|A|=22, |B|=11, |C|=24`, `0` collisions) AND in the adversarial wire-doubling case `e == f == w1` (`0` collisions).
2. **Extreme-$k$ cascading bounds check ($k = 108 \dots 10000$):** Verified all 4-level inequalities (`B0..B3`, `T1..T3`, `m_comb`, `M_block`, Level-3 half-plane counts).
3. **Adversarial negative-monomial + final-`mul_wire` compiler test ($P(x_1) = -6 x_1 > 0$, negating via $W_{-1} = W_1 - W_2$ and creating $W_Q$ via `mul_wire`):** Verified across 2 copies (`|A|=2344, |B|=1250, |C|=2494`, `0` collisions, all values strictly in $(0, 1)$ / $> 0$).
4. **Independent adversarial 3D exact-integer stress test:** Constructed a fresh 3D embedding directly from Section 7's exact $M_{\max}$-parameterized formulas with large slope spread $M_{\max} = 9$ (slopes $1/8 \dots 9$) and **multiple gates simultaneously sharing $A_0$, $B_0$, and $C_0$** (`both(0,0,0), mult(0,1,1), mult(1,0,2), mult(2,2,0), comp(3,3,3)`): $|V| = 368, |E| = 3110, k = 16$ planes, **4,834,495 edge pairs** exhaustively checked in exact scaled integer arithmetic — **0 crossings, 0 touches, 100% plane containment**.

---

## 5. Findings Summary

### Blockers (`B*`)
**None (`0` blockers).** Every geometric, combinatorial, and algebraic link in the $\exists\mathbb{R}$-completeness proof of $\rho^2_3(G) \le k$ is sound and withstands full adversarial scrutiny.

### Non-Blocking Expositional Nits (`N*`)
- **`N1` (Section 6.1 negation without a zero wire):** When the leading/sole monomial of $P$ has $c_1 < 0$, negating $|c_1|$ while maintaining $W_t(u) \not\equiv 0$ for every wire uses $W_2 = W_1 + W_1$, $W_{-1} = W_1 - W_2$, and $W_{c_1} = W_{-1} \cdot W_{|c_1|}$ (avoiding $0 - |c_1|$). Worth one parenthetical sentence in Section 6.1.
- **`N2` (Lemma 3.2 statement wording):** Lemma 3.2 says *"a 1-to-1 matching $M$ between $X$ and $Y$"*, whereas comb-branch applications (e.g., $V_2^+$ of size $m_{\mathrm{comb}}$ into $V_1$ of size $2 m_{\mathrm{comb}}$) use an *injective* matching $X \hookrightarrow Y^{(1)} \sqcup Y^{(2)}$ (with $X \cap Y = \emptyset$). The proof works verbatim for any injective matching; stating *"vertex-disjoint ... injective matching from $X$ into $Y$"* makes the statement exact.
- **`N3` (Section 7(5) explicit note on fixed cross-plane gate ladders & $\varepsilon$-star radii):** Pairs of gate ladders $(T_{g_1} \leftrightarrow S_{\alpha, g_1}) \subset P_1$ and $(T_{g_2} \leftrightarrow S_{\beta, g_2}) \subset P_2$ ($g_1 \neq g_2$) are independent of the Band/negative-fin/$\varepsilon$ parameters, and are already separated on $P_1 \cap P_2$ by $R = 1000 M_{\max}^2 M_{\mathrm{block}}$ (since intersection requires $t_1/t_2 \in [1/M_{\max}^2, M_{\max}^2]$); likewise $\varepsilon$-stars simply pick $\varepsilon$ smaller than half the minimum distance from $T_g$ to non-incident intersection lines $D_0 \cap Q$. Making this 2-line distinction explicit in Section 7(5) sharpens the presentation.
- **`N4` (Lemma 3.3(3) half-line subpath count):** In Lemma 3.3(3)'s proof, note explicitly in one phrase that each of the $\le B + 1$ unbroken straight-line subpaths of $S_2 \cap L_2$ is strictly monotone along $L_2$, hence intersects the single open ray $L_2 \cap H$ in at most one unbroken subpath.
