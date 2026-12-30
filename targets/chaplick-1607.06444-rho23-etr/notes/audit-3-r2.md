# Independent Adversarial Pro R2 Audit — `chaplick-1607.06444-rho23-etr`

- **Auditor:** `@audit-3` (Pro R2 adversarial audit on `auto`)
- **Date:** `2026-12-30`
- **Target:** `targets/chaplick-1607.06444-rho23-etr/` (`arXiv:1607.06444v4`, *WADS 2017* / *JGAA 2023*)
- **Verdict:** **`R2 FAIL` (1 surgical blocking defect `R2-B1`, verified by exact-rational 3D counterexample `CE4`, + 3 minor fixes `R2-M1`–`R2-M3`)**
- **R1 Defect Closure Status:** **ALL FOUR R1 blocking defects (`B1`–`B4`) and ALL FIVE R1 minor errors (`M1`–`M5`) are 100% CLOSED!** The new symmetric jump-proof 3-Book $+ D_0$ architecture (4-level non-circular hierarchy + Interleaved Combs + isolated-block triangles + gate-block locking) is genuinely airtight — ONLY one last subtle multiplicity-2 soundness bug (`R2-B1`) and minor parameterization/exposition slips (`R2-M1`–`R2-M3`) remain before an unconditional PASS.

---

## 1. Audited Artifacts & Exact SHA-256 Fingerprints

| File | SHA-256 | Lines |
| :--- | :--- | ---: |
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/TARGET.md) | `9a6163f0f9ac5496d3fd4b227d41445deb8bb45b3f03e36510b8ea7fd12a2201` | 35 |
| [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md) | `1f87bd561485045eb8f4934b57a4abc7a5e045ec2f85d1fd8b02c4f952deae30` | 338 |
| [`notes/attack-1-verify.py`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py) | `ea501eede765847ff1011d904765878f717a38fd72d7c574f95cfb7938cc262e` | 1258 |

---

## 2. Verification of R1 Closures (`B1`–`B4`, `M1`–`M5`) — **ALL CLOSED**

1. **`B1/CE1` (Unconstrained Gate Blocks) — CLOSED:** Every gate block $S_{\alpha, g}$ now connects to $U_\alpha \setminus \{u_{\alpha, idx_\alpha}^+\}$ (size $2 m_\alpha - 5$) and has all three pairwise 1-to-1 ladders $S_{A,g} \leftrightarrow S_{B,g} \leftrightarrow S_{C,g}$. Levels 0–2 of Theorem 4.1(1) unconditionally lock every $S_{A,g}, S_{B,g}, S_{C,g}$ onto $L_A, L_B, L_C$ (with $\le B_0, B_1, B_2$ off-line vertices), and $T_3 = 25 B_2 + 50$ forces $\ell_g \notin \{L_A, L_B, L_C\}$ with $\ge 12 B_2 + 25 > 11(B_2 + 1)$ active matching rungs in one open half-plane of $P_\alpha(\ell_g) \setminus \ell_g$ (Lemma 3.3(3)). Private-plane visibility of $u_{\alpha, idx}^+$ to $S_{\alpha, g'}$ ($g' \neq g$) in Section 7 was independently verified for both $g' < g$ and $g' > g$ across $A_i, B_j, C_l$.
2. **`B2/CE2` (Alternating Ladder Parallel Escape) — CLOSED:** The Jump-Proof Interleaved Comb $H_{\mathrm{comb}}(m_{\mathrm{comb}})$ ($m_{\mathrm{comb}} = 40 B_2 + 500$, zero edges across $O$) deletes at most $3 B_2$ off-line blocks and $\le 3$ blocks cut by $O_{12}$, leaving $\ge 5 B_2 + 97 \ge 97$ uncut 100%-intact 5-index blocks. Every intact block rules out same-halfplane placement (including $L_1 \parallel L_2$) by convex quadrilateral enclosure, forcing finite $O_{12} \in \mathbb{R}^3$ and zero fin capacity on $P_{12}$ (Lemma 3.5).
3. **`B3/CE3` (Zero-Off-Line Fallacy in Frame & Pinning) — CLOSED:** Zero rings, zero path-betweenness, and zero $O \in S_C$ assumptions remain. Coplanarity $P_{AB} = P_{AC} = P_{BC} = P_0$ is killed cleanly by $w_{C,1}, w_{A,1}, w_{B,1}$ on comb bases ($2(|I|-2)+1 \ge 2 m_\alpha - 4 \implies |I| \ge m_\alpha$ unconditionally), and Lemma 5.1(1) locks every isolated-block triangle $(w_{\alpha,1}, w_{\alpha,2}, w_{\alpha,*})$ directly into $P_{\beta\gamma} \setminus (L_\beta \cup L_\gamma)$ using only Interleaved Combs and Book-$\gamma$ blocks.
4. **`B4` (Circular Heavy-Line Uniqueness) — CLOSED:** The 4-level hierarchy ($T_0 = k+3$, $T_1 = 7B_0+20$, $T_2 = 7B_1+20$, $T_3 = 25B_2+50$) combined with Dual-Path Collinearity (Lemma 3.2, $5B+20 > 4B+4$) and complete anti-collinearity matching closure (Section 4.2(5)) proves uniqueness strictly inductively without circularity (Bonferroni lower bounds for $2, 3, 4$ lines verified exact).
5. **`M1`–`M5` — ALL CLOSED:** Lemma 3.1(2)(b) fixed ($k+3 > k$); Lemma 3.3 single-ray monotonicity fixed; dual-path collinearity exact; Proposition 6.2 box tightened to $d_r \in (1.12, 1.18)$ and mechanically certified in exact `Fraction` interval arithmetic (`S in (0.0326, 0.4287) subset (0,1)`); Section 7 Step 5 includes all six Group-1/Group-2 heights as open-interval free parameters.

---

## 3. New Blocking Defect Caught in R2 (`R2-B1`, Verified by `CE4`)

### Blocking Defect `R2-B1` (BLOCKING — Two-Per-Plane Multiplicity Bug Breaks `56 = 8 × 7` Pigeonhole AND Section 6.2 Distinctness!)

- **Locations:**
  - [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L131-L133) (Section 4.1: `56 = 8 × 7` copies, `7` per cell),
  - [L237](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L237) (Section 4.4: *"pairwise distinct within each book by Theorem 4.1(4)"*),
  - [L259–L264](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L259-L264) (Proposition 5.2: *"at most $2 + 2 + 2 = 6$ planes across all three books in this cell are tainted, so at least one copy $r^*$ has zero tainted planes"* and *"with distinct variables in each book taking distinct nonzero real values"*),
  - [L295, L300, L305](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L295-L305) (Section 6.2: *"since $C_c \neq C_d$, $c = d^2 - 1$"*, *"$s_r := w_{\mathrm{one}} - h_{\mathrm{one}} \neq 0$"*, *"since $A_{w_y} \neq A_{h_y}$, $y := W_y \neq 0$"*).

- **Root Cause:**
  Theorem 4.1(4) proves ONLY that each of the $m_\alpha - 2$ private planes $\Pi \in I(L_\alpha)$ contains **two** vertices of $U_\alpha$ (one in $H^+_\Pi$ and one in $H^-_\Pi$). Crucially, the $m_\alpha - 2$ negative fins $\{u_{\alpha, idx}^-\}$ are completely interchangeable twins in $G(\mathcal{S})$ (having zero edges to pinners or gates — only to all Book-$\alpha$ axis blocks). **Nothing in $G(\mathcal{S})$ pairs $u_{\alpha, idx}^+$ with $u_{\alpha, idx}^-$ or prevents TWO distinct positive representatives $u_{\alpha, i_1}^+, u_{\alpha, i_2}^+$ ($i_1 \neq i_2$) from occupying the two opposite open half-planes $H^+_\Pi, H^-_\Pi$ of the SAME private plane $\Pi$** (while two negative fins occupy the freed plane)!

  This breaks **two** load-bearing steps of the R2 proof:

  1. **Part (a) — Breaks Proposition 5.2's `56 = 8 × 7` Pigeonhole (`12 > 7`, Verified by `CE4`):**
     Lemma 5.1(2) bounds the number of tainted **planes** per book by $2$ ($\Pi^*(w_\dagger)$ and $\Pi_{\mathrm{bad}} = \mathrm{span}(L_\alpha, D_0 \cap P_{\beta\gamma})$). Because each tainted plane has **two** open half-planes, it can contain **TWO** positive representatives $u_{\alpha, i_1}^+, u_{\alpha, i_2}^+$ from **two different copies** in the same winning cell! Thus the $\le 2$ tainted planes per book can taint up to **$2 \times 2 = 4$ copies per book**, i.e., up to **$4 + 4 + 4 = 12$ copies** in the winning cell $(g_A^*, g_B^*, g_C^*)$ — exceeding the cell size of $7$ ($7 - 12 = -5 < 1$)!
     - **Mechanically Verified Exact-Rational 3D Demonstration (`CE4`):** With $w_{A, 2} \in D_0 \cap P_{BC}$, $w_{A, *} \in \Pi_{\mathrm{star}} \cap P_{BC}$, and $w_{A, 1}$ below $z = y$, **four** distinct Group-1 positive representatives `uA_pos_0..3` (from 4 different copies in the same winning cell!) sit inside only **two** tainted planes ($\Pi_{\mathrm{bad}} = \{z = y\}$ and $\Pi_{\mathrm{star}} = \{z = -500y\}$), **all four lying in $D_0$** (enabling all four copies to cheat a gate via $D_0$), while the 4 twin negative fins sit 2-per-plane in two other Book-$A$ planes:
       `[VERIFIED CE4_Prop5.2_4_TAINTED_COPIES_IN_2_PLANES_ALL_IN_D0] |V|=15, |E|=46, k=8, pairs=1035, crossings=0`.

  2. **Part (b) — Breaks Unjustified Distinctness Claims in Section 4.4, Proposition 5.2, and Section 6.2:**
     Because up to **two** positive representatives in Book $\alpha$ can share one private plane, Theorem 4.1(4) only implies **multiplicity $\le 2$** (at most $2$ distinct symbolic variables in the same book can take the same real value), **not** strict pairwise distinctness! Consequently, Section 6.2's three appeals to strict distinctness — $C_c \neq C_d$ (L295), $w_{\mathrm{one}} \neq h_{\mathrm{one}}$ (L300), and $A_{w_y} \neq A_{h_y}$ (L305) — are **unproved as written**.

- **Exact Surgical Fix (No Redesign Needed — Verified Sound!):**
  1. **Fix Part (a):** Increase the number of copies per cell from $7$ to **$13$** (total **$104 = 8 \times 13$** disjoint copies; $13 - (4 + 4 + 4) = 1 \ge 1$ completely untainted copy $r^*$ guaranteed!). Update Lemma 5.1(2) / Proposition 5.2 to count at most $2$ tainted planes $\implies$ at most $4$ tainted positive representatives per book $\implies$ at most $12$ tainted copies per cell.
  2. **Fix Part (b):** Replace the false "pairwise distinct" claim in Section 4.4 / Proposition 5.2 with the exact consequence of Theorem 4.1(4): **every private plane contains at most $2$ positive representatives, so at most $2$ distinct symbolic variables in the same book can take the same real value**. Then prove all three Section 6.2 non-equalities rigorously from multiplicity $\le 2$:
     - **$c \neq d$ in Free-$d_r$ gadget:** If $c = d$, then $a_1 = \frac{c}{1+c} = \frac{d}{1+d} = a_2$ and $a_3 = b_1 d = \frac{d}{1+c} = \frac{d}{1+d} = a_1 = a_2$, forcing **3** distinct Book-$A$ vertices $u_{A, a_1}^+, u_{A, a_2}^+, u_{A, a_3}^+ \in U_A$ into the same private plane $A_*$, contradicting $|U_A \cap A_*| \le 2$! Hence $c \neq d$, so $c = d^2 - 1$ and $b_1 = 1/d^2$ unconditionally.
     - **$w_y \neq h_y$ and $s_r = w_{\mathrm{one}} - h_{\mathrm{one}} \neq 0$:** In the output positivity gate `mul_wire(W_y, W_y, W_Q)`, the four distinct symbolic ordered pairs $(w_y, h_y), (h_y, w_y), (w_y, w_y), (h_y, h_y)$ produce **4 distinct symbolic Book-$A$ variables** (4 distinct vertices in $U_A$). If $w_y = h_y$, all four take the identical nonzero value $d^2 w_y (1 - w_y)$, forcing **4** distinct vertices of $U_A$ into the same private plane $A_p$, contradicting $|U_A \cap A_p| \le 2$! Thus $w_y \neq h_y$ unconditionally. And if $w_{\mathrm{one}} = h_{\mathrm{one}}$ (i.e. $s_r = 0$), `mul_wire(W_y, W_y, W_Q)` enforces $(w_y - h_y)^2 = (w_{\mathrm{one}} - h_{\mathrm{one}})(w_Q - h_Q) = 0 \implies w_y = h_y$, contradiction! Hence $s_r \neq 0$ and $y := (w_y - h_y)/s_r \neq 0$, giving $Q(u) = y^2 > 0$ unconditionally.

---

## 4. Minor Issues to Fix in the Same R3 Pass (`R2-M1`–`R2-M3`)

1. **`R2-M1` (Section 7 Step 3 hard-coded $M_{\max} \le 10$ constants, [L331–L342](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L331-L342)):**
   Section 7 Step 3 hard-codes $1000, 10^5, 10^8, 10^{13}$ and claims Group-1 horizontal coord $\ge 50 \cdot 10^5 E_s$ and Group-2 coord $\in [200 E_s, 21000 E_s]$, which assume $M_{\max} \le 10$ (matching only the toy slopes in `attack-1-verify.py`). Even on Proposition 6.2's certified box, $1 / S_{\min} \approx 30.6 > 10$ (giving Group-1 min $\approx 16.3 \cdot 10^5 E_s$ and Group-2 range $[65 E_s, 64260 E_s]$), and arbitrary dummy padding slopes could break triangle containment or band separation entirely!
   - **Fix:** Parameterize Band $s$ explicitly by $M_{\max}$ (e.g., $w_1 = (E_s, 100 M_{\max} E_s)$, $w_2 = (10^3 M_{\max}^2 E_s, 10^5 M_{\max}^3 E_s)$, $w_* = (2 \cdot 10^3 M_{\max}^2 E_s, -10^5 M_{\max}^3 E_s)$, $z_{\mathrm{g}1} \in (0.50 Z_2, 0.55 Z_2)$, $z_{\mathrm{g}2} \in (200 M_{\max} E_s, 210 M_{\max} E_s)$, Band-1 helper blocks at $10^6 M_{\max}^4 E_1$, and $E_{s+1} = 10^7 M_{\max}^4 E_s$), and explicitly choose dummy padding slopes in $(1/2, 2)$.
2. **`R2-M2` (Section 4.2 edge-count exponent, [L179](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L179)):**
   With $O(k)$ blocks of size $O(k^9)$, $|V(G)| = O(k^{10})$, and connecting each spine vertex to $|U_\alpha| = \Theta(k)$ fins gives $|E(G)| = O(k^{11})$ (still cleanly polynomial, not $O(k^{10})$).
3. **`R2-M3` (Minor wording polish in Lemmas 3.3(3) & 3.5(1)):**
   - In Lemma 3.3(3) ([L101](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L101)), explicitly specify *"at least $11(B + 1)$ crossing-free matching rungs"* (so all $L_1$- and $L_2$-endpoints are distinct).
   - In Lemma 3.5(1) ([L129](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L129)) and Theorem 4.1 ([L217](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L217)), add the 1-sentence justification for $P_{12} \in \mathcal{P}$ (each plane $Q \neq P_{12}$ meets $P_{12}$ in a single line, which holds at most $1$ active matching rung not meeting $O_{12}$, so $> k + 1$ active matching rungs force $P_{12} \in \mathcal{P}$).

---

## 5. Verifier Re-Execution & External AST Audit

Command: `.venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py`
- **Exit code:** `0`, `OVERALL: PASS`:
  - Suite 2: `|V|=360, |E|=3252, k=18 planes, 5286126 edge-pairs verified (0 crossings); B1/B4 invariants: 38/38 Book-B matched to A, 22/22 Book-C matched to A&B`.
  - Suite 3: `Interleaved-Comb 8/8 parallel/halfplane crossings forced; 4-level B0..B3 & 56-copy bounds OK; Prop 6.2 interval S in (1595776258371/48828125000000, 5232638835744183/12207031250000000) subset (0,1)`.
  - Suite 4: `|A|=9632, |B|=5108, |C|=10212 (100% pairwise distinct!), 5108 comp + 13468 mul gates verified + negative-param soundness OK`.
- **External AST check:** `lines=1258 trailing_nl=True imports=['ast', 'sys'] from_imports=['fractions'] floats=[] binops=['Add', 'FloorDiv', 'Mod', 'Mult', 'Pow', 'Sub'] asserts=47`.
- **Note for R3 verifier update:** Update the pigeonhole check from `8 * 7 == 56` (`7 - 6 >= 1`) to `8 * 13 == 104` (`13 - 12 >= 1`), and verify the $M_{\max}$-parameterized Band $E_s$ inequalities in Suite 3 (including for $M_{\max} = 35$).

---

## 6. Final Ruling

**VERDICT: `R2 FAIL` (1 surgical blocking defect `R2-B1` + 3 minor fixes `R2-M1`–`R2-M3`).**  
All four R1 blocking defects (`B1`–`B4`) and all five minor defects (`M1`–`M5`) are genuinely closed! Once `@attack-1` applies the clean surgical fix for `R2-B1` (`104 = 8 × 13` copies + multiplicity-$\le 2$ soundness proof for $c \neq d$, $w_y \neq h_y$, $s_r \neq 0$) and fixes `R2-M1`–`R2-M3`, no further gaps remain in the entire proof.
