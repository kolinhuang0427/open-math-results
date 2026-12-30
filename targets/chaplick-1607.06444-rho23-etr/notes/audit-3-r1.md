# Independent Blind Pro R1 Audit — `chaplick-1607.06444-rho23-etr`

- **Auditor:** `@audit-3` (blind Pro R1 audit on `auto`; strictly blind to Gate 2/3 and all other `notes/` files)
- **Date:** `2026-12-30`
- **Target:** `targets/chaplick-1607.06444-rho23-etr/`
- **Verdict:** **`R1 FAIL`** (**4 blocking defects**, including **3 mechanically verified exact-rational 3D crossing-free counterexamples** falsifying Lemma 3.4, Theorem 4.1(3), Lemma 5.1(1)–(2), and Proposition 5.3, plus **5 minor proof errors**)
- **Primary Source Verified:** `arXiv:1607.06444v4` (`tools/.arxiv_cache/eprint/1607.06444.src`, sha256 `b2516d19b16309bcafabc1362efad011499337ddfc53b243ffd900c84859b29a`, `arxiv-complexity.tex` L121–205, L2555–2561)

---

## 1. Audited Artifacts & Exact SHA-256 Fingerprints

| File | SHA-256 | Role |
| :--- | :--- | :--- |
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/TARGET.md) | `9a6163f0f9ac5496d3fd4b227d41445deb8bb45b3f03e36510b8ea7fd12a2201` | Target statement |
| [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md) | `2d403c074d7c9dc4d609e95ea05f3541bf8acef71239daea1e9b6dd76496898f` | Candidate proof (374 lines) |
| [`notes/attack-1-verify.py`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py) | `28f29321b8f248a7ba730ea74db7762608028ea07d5242b9c97d914860308b9c` | Candidate verifier (1313 lines) |
| `tools/.arxiv_cache/eprint/1607.06444.src` | `b2516d19b16309bcafabc1362efad011499337ddfc53b243ffd900c84859b29a` | Primary source (`arxiv-complexity.tex`) |

---

## 2. Executive Summary

- **Primary-source fidelity (`arXiv:1607.06444v4`):** **PASS.** Exact match to `arxiv-complexity.tex` L170–205 and L2555–2561 (simple graph, straight-line crossing-free 3D drawing contained in union of $k$ planes; open problem whether deciding $\rho^2_3(G) \le k$ is $\exists\mathbb{R}$-hard).
- **Section 6 (Algebraic Compiler from `STRICT-INEQ`) & Section 7 (YES Direction 3D Embedding):** **Substantively SOUND** (modulo minor numerical/exposition slips `M4`–`M5`). The constant-free, sign-free reduction to complement + multiplication systems (Free-$d_r$ gadget, $F_r$, `AddEq`, $P_r$, `MulEq`, Proposition 6.2) is algebraically valid over $\mathbb{R} \setminus \{0\}$, and the graph $G(\mathcal{S})$ and budget $k$ have genuine polynomial size $O(k^4)$ (exponential spacing $R^g$ only enters the real YES coordinates, which is valid for $\exists\mathbb{R}$-hardness).
- **Sections 3.2, 4.3, and 5 (Soundness / Geometric Locking):** **FAIL — BROKEN BY 4 INDEPENDENT BLOCKING DEFECTS (`B1`–`B4`).**
  - **`B1` (FATAL — Counterexample `CE1`):** Gate spine blocks $S_{A,g}, S_{B,g}, S_{C,g}$ are disconnected from $U_A, U_B, U_C$, so nothing forces them onto $L_A, L_B, L_C$. **Directly falsifies Theorem 4.1(3) and Proposition 5.3** via an exact-rational 3D crossing-free drawing (`|V|=250, |E|=2222, k=18`, `2,467,531` edge pairs, `0` crossings) with **no plane $D_0$** (`|I(L_C)| = c + 1`) and **unsatisfied complement and joint gates**.
  - **`B2` (FATAL — Counterexample `CE2`):** Lemma 3.4 (Alternating 3-Block Double-Ladder) assumes monotone order along $L_1$ and ignores off-line vertices permitted by Lemma 3.1(1). **Directly falsifies Lemma 3.4(2), (3), (4)(a), (4)(b)** via an exact-rational 3D crossing-free drawing (`|V|=99, |E|=538, k=10`, `144,453` edge pairs, `0` crossings, scaling to arbitrary $M_{\mathrm{block}}$) with **$L_1 \parallel L_2$**, **$0$ vertices of $S_2$ in open half-plane $H$**, and an extra fin vertex **$u_1^* \in U_1 \cap H$ connected to all of $S_1$**.
  - **`B3` (BLOCKING — Systemic Zero-Off-Line Fallacy, illustrated by `CE3`):** Theorem 4.1(5), Lemma 5.1(1), and Lemma 5.2(1) repeatedly assume $S_A^{\mathrm{vis}}, S_B^{\mathrm{vis}}, S_C^{\mathrm{vis}}$ have **zero** off-line vertices (whereas Lemma 3.1(1) allows up to $B_0 < k^3 + k^2$, and an off-$L_B$ vertex on $L_C = P_{AC} \cap C_1 \cap P_{BC}$ can connect crossing-free to **all** of $U_B$). Thus $O \in S_C$, $S_A \subset L_A^+$, $S_B \subset L_B^+$, opposite half-planes in Lemma 5.1(1), and closed-ring/dual-halfplane containment in Lemma 5.2(1) are all **unproved**.
  - **`B4` (BLOCKING — Circular Heavy-Line Uniqueness in Theorem 4.1(1)):** Theorem 4.1(1) invokes Lemma 3.4(1) to rule out $L_A$ as a heavy line of $S_B^{\mathrm{vis}}$ (and $L_A, L_B$ for $S_C^{\mathrm{vis}}$) *before* proving uniqueness; without uniqueness, $S_B^{\mathrm{vis}}$ can place its $L_{A \to B}$ blocks on $L_2 \neq L_A$ and a non-$L_{A \to B}$ block (e.g., $S_{B, C, 0}$) on $L_A^-$, collapsing the counting contradiction.

---

## 3. Detailed Blocking Defects (`B1`–`B4`)

### Blocking Defect `B1` (FATAL): Unconstrained Gate-Spine Blocks $S_{A, g}, S_{B, g}, S_{C, g}$ Falsify Theorem 4.1(3) and Proposition 5.3

- **Location:** [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L148-L152) (Section 4.2(2)), [L206–L215](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L206-L215) (Theorem 4.1), [L270–L281](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L270-L281) (Proposition 5.3).
- **Exact Flaw:**
  Section 4.2(2) explicitly restricts $U_A, U_B, U_C$ to $S_\alpha^{\mathrm{vis}} := S_\alpha \setminus \bigcup_{g=1}^{G_{\mathrm{tot}}} S_{\alpha, g}$, leaving every gate spine block $S_{A, g}, S_{B, g}, S_{C, g}$ with **zero edges to $U_A, U_B, U_C$** (only its path edges inside $S_\alpha$ and the single ladder $T_g \leftrightarrow S_{\alpha, g}$). This exclusion is forced in the YES embedding because connecting $u_{A, i}^+$ to $S_{A, g}$ would violate Lemma 3.2 in $A_i$.
  Consequently, Lemma 3.1(1) **never** applies to $S_{A, g}, S_{B, g}, S_{C, g}$, and nothing forces any vertex of $S_{A, g}, S_{B, g}, S_{C, g}$ to lie on $L_A, L_B, L_C$. Yet Theorem 4.1 (L208–209) claims:
  > *"By the ladders to $S_A, S_B, S_C$, $\ell_0 \notin \{L_A, L_B, L_C\}$ and $\ell_0$ lies in a unique plane $P_\alpha(\ell_0) \in I(L_\alpha)$ for each $\alpha \in \{A, B, C\}$ (with at least $7 k^3 \ge 5$ active rungs to $L_\alpha$ inside $P_\alpha(\ell_0)$)."*
  And Proposition 5.3 (L271, L278) repeats the exact same invalid deduction for every multiplication, pure complement, and joint gate.
- **Concrete Mechanically Verified Counterexample (`CE1`):**
  Construct the exact Section 4.2 graph $G(\mathcal{S})$ with the same counts as `attack-1-verify.py` (`4` private Book-$A$, `4` private Book-$B$, `6` private Book-$C$ planes, $a=6, b=6, c=8$, $k = a+b+c-2 = 18$, `|V| = 250`, `|E| = 2222`; every block scales identically to $M_{\mathrm{block}} = 10 k^3$ and cascading $c \ge 20, b \ge c+10, a \ge b+c+5$):
  1. **Drop $D_0$ completely** and replace it by an extra Book-$C$ plane $C_{\mathrm{extra}} = \{y = -x\} \in I(L_C)$. Then $|\mathcal{P}| = 18 = k$, $|I(L_A)| = a$, $|I(L_B)| = b$, $|I(L_C)| = c + 1$, and **no plane lies outside $I(L_A) \cup I(L_B) \cup I(L_C)$**.
  2. Set slopes $a = (\frac{1}{2}, 10, 4, 2)$, $b = (\frac{1}{2}, 10, 3, 6)$, $c = (\frac{1}{2}, \frac{3}{4}, \frac{7}{4}, 2, 3, \frac{4}{5})$, with 2 honest mult gates $(3,3,4)$ and $(2,2,1)$, plus 1 **joint comp+mult gate** $g_2 = (0, 0, 0)$ and 1 **pure complement gate** $g_3 = (0, 0; 0)$ where **$\tilde{a}_0 + \tilde{b}_0 = 2 + 2 = 4 \neq 1$** AND **$\tilde{a}_0 = 2 \neq 1 = \tilde{b}_0 c_0$**.
  3. Notice that all three fins $u_{A, 0}^+ \in P_{BC}$, $u_{B, 0}^+ \in P_{AC}$, and $u_{C, 0}^+ \in C_0$ lie in planes of $I(L_C)$! Place $T_{g_2}, T_{g_3}$ directly on **$L_C^-$** at $z = -10^{34}, -10^{38}$ (below $S_C$), place their private fins $v_{g, D1}, v_{g, D2}$ on opposite sides of $C_5 \setminus L_C$ (and $v_{g_3, C}$ in $C_0$) at $z \approx -10^{34}, -10^{38}$, and detour the unconstrained gate blocks off $L_A, L_B, L_C$:
     - $S_{A, g}$ onto $P_{AB} \cap H^+_{C_{\mathrm{extra}}} = \{x > 0, y = -x, z = 0\}$ inside the empty triangle $\Delta(u_{A, AB}^-, v_{\mathrm{prev}}, v_{\mathrm{next}})$ of $P_{AB}$ (rungs to $T_g \subset L_C^-$ lie in $H^+_{C_{\mathrm{extra}}}$);
     - $S_{B, g}$ onto $B_2 \cap H^-_{C_2}$ inside the empty triangle $\Delta(u_{B, 2}^-, v^B_{\mathrm{prev}}, v^B_{\mathrm{next}})$ of $B_2$ and outside the fan of $u_{C, 2}^-$ in $H^-_{C_2}$ (rungs to $T_g$ lie in $H^-_{C_2}$);
     - $S_{C, g}$ into the empty half-plane $H^-_{C_{\mathrm{extra}}}$ (rungs to $T_g$ lie in $H^-_{C_{\mathrm{extra}}}$).
  4. **Exact 3D Verification Result:**
     `[VERIFIED CE1_Thm4.1_Prop5.3_NO_D0] |V|=250, |E|=2222, k=18, pairs=2467531, crossings=0`
     (100% plane containment, 0 crossings across all $2{,}467{,}531$ edge pairs). This unconditionally falsifies **Theorem 4.1(3)** and **Proposition 5.3**.
- **Repair hint (for author):** Each gate spine block $S_{A, g}$ must be locked to $L_A$ without colliding with $u_{A, i}^+$ in the YES drawing (e.g., connect $S_{A, g}$ to $U_A \setminus \{u_{A, i}^+\}$, $S_{B, g}$ to $U_B \setminus \{u_{B, j}^+\}$, and $S_{C, g}$ to $U_C \setminus \{u_{C, l}^+\}$ / $U_C \setminus \{u_{C, l_g}^+\}$, then carefully verify heavy-line uniqueness and crossing-free YES visibility in all other planes $A_{i'}, B_{j'}, C_{l'}$).

---

### Blocking Defect `B2` (FATAL): Lemma 3.4 (Alternating 3-Block Double-Ladder Lemma) Is False Under Off-Line Jumps

- **Location:** [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L110-L128) (Lemma 3.4); cascades into Theorem 4.1(2),(4),(5), Lemma 5.1, and Lemma 5.2.
- **Exact Flaw:**
  Lemma 3.1(1) only guarantees that at most $B_0 < k^3 + k^2$ vertices of $S_1$ fail to lie on $L_1$ — it does **not** force $S_1 \subset L_1$. Yet Lemma 3.4's proof (L121–127) assumes *"Orient $L_1$ along the path $S_1$ (so $A^{(1)} < A^{(2)} < A^{(3)}$)..."*, treating $S_1 \cap L_1$ as monotone along $L_1$. With only **two** off-$L_1$ vertices ($A^{(2)}_0$ and $A^{(3)}_0$, out of arbitrarily large $3 M_{\mathrm{block}}$ vertices), $S_1$ can jump off $L_1$, reverse direction along $L_1$ on $A^{(2)}$, and jump back for $A^{(3)}$, realizing all three alternating blocks (`inc / dec / inc`) as parallel vertical rungs between **parallel lines $L_1 \parallel L_2$**!
- **Concrete Mechanically Verified Counterexample (`CE2`):**
  Let $L_1 = \{(0, 0, z)\}$, $L_2 = \{(0, 10, z)\}$, $L_B = \{(10, 0, z)\}$ be three mutually parallel vertical lines ($k = 10$ planes: $P_{12} = \{x = 0\}$, $P_{AB} = \{y = 0\}$, $P_{BC} = \{x + y = 10\}$, $B_1 = \{x - y = 10\}$, $D_0 = \{z = -10000\}$, $A_1, A_2, A_3 \in I(L_1)$, $C_1, C_2 \in I(L_2)$). Take $M = 15$ (works identically for arbitrary $M$, e.g. $M = 10 k^3$):
  - $S_2$ lies 100% straight along $L_2$ in $H' = \{y > 0\}$ of $P_{12} \setminus L_1$ ($B^{(2)} < B^{(1)} < B^{(3)}$).
  - $S_1$ lies on $L_1$ except for **2** jump vertices on $L_{\mathrm{jump}} = B_1 \cap D_0$: $A^{(2)}_0 = (10, 0, -10000) \in P_{AB} \cap P_{BC} \cap B_1 \cap D_0$ and $A^{(3)}_0 = (-20, -30, -10000) \in A_3 \cap C_1 \cap B_1 \cap D_0$, allowing $A^{(2)}_{1..M-1}$ to run in reversed $z$-order directly opposite $B^{(2)}_{M-2..0}$.
  - All 5 vertices of $U_1$ lie in $B_1 \cup D_0$ (seeing $A^{(2)}_0, A^{(3)}_0$ cleanly!), including **`u1_star_H = (0, -10, 50000)`** strictly inside the empty half-plane $H = \{y < 0\}$ of $P_{12} \setminus L_1$, connected to **all** $3 M$ vertices of $S_1$.
  - $L_1$ is the unique heavy line of $S_1$ ($3 M - 2 \gg k + 3$ vertices; no other line has $\ge 3$), $L_2$ is the unique heavy line of $S_2$ ($3 M$ vertices), and all hypotheses of Lemma 3.4 hold, yet **$L_1 \parallel L_2$** (no finite $O_{12}$), **$0$ vertices of $S_2$ lie in $H$**, and **$H$-capacity of $P_{12}$ is $\ge 1$**.
  - **Exact 3D Verification Result:**
    `[VERIFIED CE2_Lem3.4_PARALLEL_L1_L2_H_CAP_GT_0] |V|=99, |E|=538, k=10, pairs=144453, crossings=0`.
- **Repair hint (for author):** Replacing the 3-block ladder with $\ge 2 B_0 + 5 = \Theta(k^3)$ alternating blocks (each of size $\ge 5$ or appropriate size) forces by pigeonhole at least 3 consecutive blocks with **zero** off-$L_1$ and **zero** off-$L_2$ vertices.

---

### Blocking Defect `B3` (BLOCKING): Systemic "Zero-Off-Line" Fallacy Breaks Theorem 4.1(5), Lemma 5.1(1), and Lemma 5.2(1)

- **Location:** Lemma 3.4(4) ([L127–L128](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L127-L128)), Theorem 4.1(5) ([L215–L218](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L215-L218)), Lemma 5.1(1) ([L235–L240](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L235-L240)), Lemma 5.2(1) ([L251–L260](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L251-L260)).
- **Exact Flaw:**
  Even when $L_A, L_B, L_C$ are concurrent at finite $O$, Lemma 3.1(1) still allows up to $B_0$ vertices of $S_\alpha^{\mathrm{vis}}$ to leave $L_\alpha$. Critically, an off-$L_B$ vertex **can** legitimately connect to *every* vertex of $U_B$: placing all $u_{B, j}^+ \in B_j \cap P_{AC}$, all $u_{B, j}^- \in B_j \cap C_1$, and $u_{B, AB}^- \in P_{AB} \cap C_1$ puts **every** point of $L_C = P_{AC} \cap C_1 \cap P_{BC}$ in planes covering all of $U_B$ (and in $P_{BC} \in I(L_B)$ to reach $S_B \subset L_B$, and in $P_{AC} \in I(L_A)$ to reach $S_A \subset L_A$!). Consequently, four load-bearing steps are unproved:
  1. **Lemma 3.4(4) & Theorem 4.1(5):** $S_C$ can hop *around* $O$ using an off-$L_C$ vertex, so $O \in S_C$ does not follow; similarly $S_A, S_B$ can hop *over* $O$ onto $L_A^-, L_B^-$ without containing $O$.
  2. **Lemma 5.1(1) (Triangle enclosure & non-collinearity):** The proof assumes $[b_1, b_2] \subset S_B$ lies on $L_B$ with $b_* \in S_{B, A, 2}^{(1)} \cap L_B$ geometrically between $b_1$ and $b_2$, and later assumes $w_{A, 0} w_{A, 2}$ crosses $O \in S_C$. Both fail under off-line jumps.
     - **Verified Illustration (`CE3`):** Using 2 off-$L_B$ jump vertices on $L_C$ (connected to all $2b - 3$ fins of $U_B$ via $P_{AC} \cup C_1$, with $S_A$ outer rungs and $S_C$ crossing $O$), `CE3` places **both** $w_{A, 0} = (0, 60, 60)$ and $w_{A, 2} = (0, 30, 30)$ in the **same** open half-plane $z > 0$ of $P_{BC} \setminus L_B$ **and both on $D_0 \cap P_{BC}$**, enabling **all** $a - 2$ representatives $u_{A, i}^+$ to escape into $A_i \cap D_0$ (strictly outside $P_{BC}$!):
       `[VERIFIED CE3_Lem5.1_BOTH_wA_ON_D0_ALL_uA_ESCAPED] |V|=58, |E|=225, k=10, pairs=25200, crossings=0`.
       *(Precision note: `CE3` places $S_{B, A, 2}^{(1)} \cap L_B$ on $L_B^-$, which in the full graph $G(\mathcal{S})$ would conflict with $u_{A, AB}^- \in H^-_{AB, A}$ via Theorem 4.1(5) — whose own proof is broken by the exact same off-line jump fallacy; even with $S_B \cap L_B \subset L_B^+$, Lemma 5.1(1)'s geometric-betweenness and $O \in S_C$ deductions remain unproved.)*
  3. **Lemma 5.2(1) ($P_{AB}$ Ring):** The proof assumes $S_{C, t}^+$ and $S_{C, t}^-$ lie in opposite half-planes of $P_{AC} \setminus L_A$ (fails if $S_C$ jumps back across $O$) and assumes the subpath $a_0 \xrightarrow{S_A} a_3$ lies strictly on $L_A$ enclosing $S_{A, C, 1}, S_{A, C, 2}, S_{A, C, *}$ inside $(a_0, a_3)$ (fails if $S_A$ jumps off $L_A$ between $S_{A, C, 0}$ and $S_{A, C, 3}$).

---

### Blocking Defect `B4` (BLOCKING): Circular Heavy-Line Uniqueness Proof in Theorem 4.1(1)

- **Location:** [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L193-L196) (Theorem 4.1(1)).
- **Exact Flaw:**
  After proving $L_A$ is the unique heavy line of $S_A^{\mathrm{vis}}$, the proof states:
  > *"By Lemma 3.4(1) applied to $L_{A \to C}$ and $L_{B \to C}$ (and the same collinearity argument on the inner $L_{A \to B}$ ladder), no heavy line of $S_B^{\mathrm{vis}}$ can equal $L_A$, and no heavy line of $S_C^{\mathrm{vis}}$ can equal $L_A$ or $L_B$."*
  This is **circular**: Lemma 3.4(1) requires knowing that $S_B^{\mathrm{vis}}$ (resp. $S_C^{\mathrm{vis}}$) *already* has a unique heavy line, which is what Theorem 4.1(1) is trying to prove!
  Without uniqueness, $S_B^{\mathrm{vis}}$ can have **two** heavy lines $\{L_1, L_2\}$ with $L_1 = L_A$ and $L_2 \neq L_A$: put all $L_{A \to B}$ ladder blocks of $S_B^{\mathrm{vis}}$ on $L_2 \neq L_A$ (zero collinearity contradiction on $L_{A \to B}$!), and put a non-$L_{A \to B}$ block such as $S_{B, C, 0}$ ($2 M_{\mathrm{block}} \gg k + 3$ vertices, zero edges to $S_A$) on $L_A^-$ (disjoint from $S_A^{\mathrm{vis}} \subset L_A^+$, so $U_B$ fins in $I(L_A)$ do not collide with $U_A$ fins!). Then $|I(L_A) \cup I(L_1) \cup I(L_2)| = |I(L_A) \cup I(L_2)| \ge (a - 1) + (b - 1) - 1 = a + b - 3 < k$, producing **no contradiction**. Identical gap for $S_C^{\mathrm{vis}}$ placing a non-ladder block on $L_A^-$ or $L_B^-$.

---

## 4. Minor / Non-Blocking Proof Errors (`M1`–`M5`)

1. **`M1` (Lemma 3.1(2)(b) arithmetic error & $k=1$ edge case, [L77, L85](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L77-L85)):**
   Line 85 asserts $|S \cap L| \ge k + 3 > 2k$, which is **false for every $k \ge 3$**! Fix: since any plane not containing $L$ meets $L$ in $\le 1$ point, $|S \cap L| \ge k + 3 > k$ already forces some plane $P \in \mathcal{P}$ to contain $\ge 2$ edges $u s_1, u s_2$, which uniquely determines $P = \mathrm{span}(u, s_1, s_2) = \mathrm{span}(u, L) \in I(L)$. Also line 77 should read "at most $B_0$" and "$B_0 < k^3 + k^2$ for $k \ge 2$" (at $k = 1$, $B_0 = 2 = k^3 + k^2$).
2. **`M2` (Lemma 3.2 false monotonicity step, [L103–L104](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L103-L104)):**
   Line 104 asserts $b_1, \dots, b_5$ appear in monotone order along $L_2 \cap H$. False when $O_{12} = L_1 \cap L_2$ lies between $a_1$ and $a_5$: e.g., $a_1 = (-2, 0) \to b_1 = (0, 2)$, $a_2 = (-1, 0) \to b_2 = (0, 1)$, $a_3 = (1, 0) \to b_3 = (0, 3)$, $a_4 = (2, 0) \to b_4 = (0, 4)$, $a_5 = (3, 0) \to b_5 = (0, 5)$ is crossing-free with non-monotone $b_2 < b_1 < b_3 < b_4 < b_5$ and non-convex $(a_2, b_2, b_4, a_4)$. The lemma statement remains true (handle the two open rays of $L_1 \setminus \{O_{12}\}$ and $a_3 = O_{12}$ explicitly, or state with 7 rungs).
3. **`M3` (Lemma 3.4(1) collinearity count, [L117](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L117)):**
   If $L_1 = L_2$, up to $B_0$ off-line vertices split $S_1 \cap L_1$ and $S_2 \cap L_1$ into $\le B_0 + 1$ intervals each, allowing up to $2 B_0 + 1$ (not $1$) crossing-free collinear rungs — still $< 7 k^3$, so the contradiction still works once stated accurately.
4. **`M4` (Proposition 6.2 inaccurate intermediate numerical bounds, [L331–L333](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L331-L333)):**
   On the stated box $d_r \in (1.12, 1.22)$, $h_t \in (0.25, 0.28)$, $\mathrm{pad}, s_1, s_2 \in (0.05, 0.08)$, $x_0, y_0 \in (0.05, 0.12)$, the intermediate sums $L_1, L_2, R_1, R_2 = P + P' - s_i$ reach $2(0.328) - 0.05 = 0.606 > 0.53$, $a_1$ reaches $0.60 > 0.55$, and $b_1$ reaches $0.666 > 0.55$. Direct check confirms $S = F_r(a_1, b_1) > 0$ and $a_{\mathrm{loc}} \in (0, 1)$ still hold across the box (tightening $d_r \in (1.12, 1.18)$ yields wide margins), so only the reported intermediate intervals need correction.
5. **`M5` (Section 7 Step 6 omitted free parameter, [L374](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L374)):**
   Include the Group-2 height $y_{\mathrm{grp}2} \approx 10 M_{\max} X_2$ among the open-interval free parameters so Group-2 $u_{C, l}^+$ edges vary continuously against $D_0$ micro-stars along $C_l \cap D_0$.

---

## 5. Verifier Re-Execution & External AST Audit

Command: `.venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py`
- **Exit code:** `0`, `OVERALL: PASS` (`|V|=250, |E|=2222, k=18`, `2,467,531` edge pairs, `0` crossings; 4-copy algebraic compiler `|A|=9632, |B|=5108, |C|=10212` verified).
- **External AST check:** `lines=1313 trailing_nl=True imports=['ast', 'sys'] from_imports=['fractions'] floats=[] binops=['Add', 'FloorDiv', 'Mod', 'Mult', 'Pow', 'Sub'] asserts=32`.
- **Coverage gap:** `attack-1-verify.py` only tests the YES embedding, the algebraic compiler, and simple arithmetic inequalities; it does **not** test soundness against off-line spine jumps or unconstrained gate blocks (precisely where `CE1`, `CE2`, `CE3` break the proof).

---

## 6. Final Ruling

**VERDICT: `R1 FAIL`** — Return to `@attack-1` to repair blocking defects **`B1`–`B4`** (and minor proof slips **`M1`–`M5`**). Note that the core Section 6 algebraic compiler (`STRICT-INEQ` $\to$ constant-free, sign-free comp+mul system) and Section 7 YES embedding architecture are solid and worth preserving if the geometric locking lemmas (`B1`–`B4`) can be rigorously repaired.
