# Independent Pro R3 Audit — `chaplick-1607.06444-rho23-etr`

- **Auditor:** `@audit-3` (Pro R3 targeted + full-consistency sign-off audit on `auto`)
- **Date:** `2026-12-30`
- **Target:** `targets/chaplick-1607.06444-rho23-etr/` (`arXiv:1607.06444v4`, *WADS 2017* / *JGAA 2023*, Section `\ref{s:open}`, `arxiv-complexity.tex` L2555–2561)
- **Verdict:** **`R3 PASS`** (`0` blocking defects, `0` mathematical gaps; all R1 `B1`–`B4`, `M1`–`M5` and all R2 `R2-B1`, `R2-M1`–`R2-M3` completely closed)
- **Verification Label:** **`written proof, internally audited`** (supplemented by exact zero-float, zero-`ast.Div`, AST-audited computational verification)
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py
  ```

---

## 1. Audited Artifacts & Exact SHA-256 Fingerprints

| File | SHA-256 | Lines |
| :--- | :--- | ---: |
| [`TARGET.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/TARGET.md) | `9a6163f0f9ac5496d3fd4b227d41445deb8bb45b3f03e36510b8ea7fd12a2201` | 35 |
| [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md) | `604c1ccfa35d61033e4ec2e2aaf08cbdddf80caf394143c1a4dcf6258ccc490d` | 341 |
| [`notes/attack-1-verify.py`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py) | `6edc4612edf9ab23bcc8e942e70e70aedae544abdaa4199541239f11f73139f0` | 1393 |
| `tools/.arxiv_cache/eprint/1607.06444.src` | `b2516d19b16309bcafabc1362efad011499337ddfc53b243ffd900c84859b29a` | — |

---

## 2. Targeted R3 Closure Verification (`R2-B1` & `R2-M1`–`R2-M3`) — **ALL CLOSED**

1. **`R2-B1(a)` (`104 = 8 × 13` Multiplicity-$\le 2$ Pigeonhole — Kills `CE4`) — CLOSED:**
   - Section 4.1 ([L131](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L131)) partitions $\mathcal{S} = \bigsqcup_{r=1}^{104} \mathcal{S}^{(r)}$ into $8$ cells indexed by $(g_A, g_B, g_C) \in \{1, 2\}^3$ with $13$ vertex-disjoint copies per cell.
   - Section 4.4 ([L237](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L237)) and Lemma 5.1(2) ([L250, L258](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L250-L258)) correctly deduce from Theorem 4.1(4) ($|U_\alpha \cap \Pi| = 2$ for every private plane $\Pi \in I(L_\alpha)$, $|U_\alpha \cap P_{\alpha\beta}| = 0$ for shared planes) that each of the at most $2$ tainted planes $\{\Pi^*(w_\dagger), \Pi_{\mathrm{bad}}\}$ per book holds at most $2$ positive representatives, giving at most $2 \times 2 = 4$ tainted positive representatives per book.
   - Proposition 5.2 ([L261–L266](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L261-L266)) gives at most $4 + 4 + 4 = 12$ tainted copies inside the $13$-copy winning cell, unconditionally guaranteeing $13 - 12 = 1 \ge 1$ completely untainted copy $r^*$.

2. **`R2-B1(b)` (Multiplicity-$\le 2$ Non-Degeneracy of $c \neq d$, $w_y \neq h_y$, $s_r \neq 0$) — CLOSED:**
   - **3-way Book-$A$ collision ($c \neq d$, [L294](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L294)):** Checked directly that `a_1, a_2, a_3` are three distinct symbolic Book-$A$ variables (three distinct vertices of $U_A$). If $c = d$, then $a_1 = \frac{c}{1+c} = \frac{d}{1+d} = a_2$ and $a_3 = \frac{d}{1+c} = \frac{d}{1+d} = a_2$, forcing 3 distinct vertices $u_{A, a_1}^+, u_{A, a_2}^+, u_{A, a_3}^+ \in U_A$ into one private plane $A_*$, contradicting $|U_A \cap A_*| = 2$ (Theorem 4.1(4)). Hence $c = d^2 - 1$ and $b_1 = 1/d^2$ unconditionally ($d \notin \{0, \pm 1\}$ automatically since $c \neq 0$).
   - **4-way Book-$A$ collision ($w_y \neq h_y$ & $s_r \neq 0$, [L304](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L304)):** Checked directly that all wire addition and multiplication gates enforce the unscaled identities $(w_a - h_a) + (w_b - h_b) = (w_e - h_e)$ and $(w_a - h_a)(w_b - h_b) = (w_{\mathrm{one}} - h_{\mathrm{one}})(w_e - h_e)$ without dividing by $s_r$. In the output gate `mul_wire(W_y, W_y, W_Q)`, the four distinct symbolic ordered pairs $(w_y, h_y), (h_y, w_y), (w_y, w_y), (h_y, h_y)$ produce 4 pairwise distinct symbolic Book-$A$ variables $p_1, p_2, p_3, p_4$ (verified structurally in Suite 4 of `attack-1-verify.py`: `len(out_p_names) == 4`, with zero possible collapse via memoization). If $w_y = h_y$, all four equal $d^2 w_y (1 - w_y) \in \mathbb{R} \setminus \{0\}$ (nonzero since $d, w_y, b_{w_y} = 1 - w_y \neq 0$), forcing 4 distinct vertices of $U_A$ into one private plane $A_p$, contradicting $|U_A \cap A_p| = 2$. Hence $w_y \neq h_y$; then $s_r = w_{\mathrm{one}} - h_{\mathrm{one}} = 0$ would force $(w_y - h_y)^2 = 0 \implies w_y = h_y$, contradiction, so $s_r \neq 0$ and $y = (w_y - h_y)/s_r \neq 0$, yielding $Q(u) = y^2 > 0$.

3. **`R2-M1` ($M_{\max}$-Parameterized Band $E_s$ Geometry & Polynomial Reduction Size) — CLOSED:**
   - Section 7 Step 3 ([L325–L336](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L325-L336)) chooses dummy padding slopes in $(1/2, 2)$ and parameterizes every band $s \in \{1, 2, 3\}$ explicitly by $M_{\max} \ge 2$: $Y_1 = E_s$, $Z_1 = 100 M_{\max} E_s$, $Y_2 = 10^3 M_{\max}^2 E_s$, $Z_2 = Z_* = 2 \cdot 10^5 M_{\max}^3 E_s$, $Y_* = 2 Y_2$, Band-1 helper blocks at $\pm 10^6 M_{\max}^4 E_1$, $E_{s+1} = 10^7 M_{\max}^4 E_s$.
   - Independently verified all algebraic inequalities across every $M_{\max} \ge 2$: $Y_1 < Z_1 < Y_2$ (Band-2 helper nesting), $Z_1 Y_2 \neq Z_2 Y_1$, $u_{1*} \in (E_s, 2 E_s)$, $u_{2*} = 1.5 Y_2$, Group-1 $u \in [50 Y_*, 0.11 \cdot 10^6 M_{\max}^4 E_s]$, Group-2 $u \in [200 E_s, 0.21 Y_2]$ vs $w_1 w_2$ at $u_{12} < 1.6 E_s$, and $\ge 9\times$ inter-band separation.
   - **Polynomial-time reduction check:** $R^g$ and $E_1, E_2, E_3$ appear **only** in the real 3D witness coordinates of the YES direction (Proposition 7.1), where $s \in \{1, 2, 3\}$ is constant and coordinates live in $\mathbb{R}^3$; the reduction output $(G(\mathcal{S}), k)$ is purely combinatorial of strictly polynomial size $|V(G)| = O(k^{10})$, $|E(G)| = O(k^{11})$, $k = O(|P|)$.

4. **`R2-M2` & `R2-M3` — CLOSED:**
   - Section 4.2 ([L179](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L179)) accurately states $|V(G)| = O(k^{10})$ and $|E(G)| = O(k^{11})$.
   - Lemma 3.3(3) ([L101](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L101)) explicitly specifies *"crossing-free **matching** rungs"*.
   - Lemma 3.5(1) ([L129](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L129)) and Theorem 4.1 ([L217](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md#L217)) both include the explicit line-intersection proof that $P_{12} \in \mathcal{P}$ and $P_\alpha(\ell_0) \in \mathcal{P}$.

---

## 3. Verifier Re-Execution & External AST Audit — **PASS**

Command: `.venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/notes/attack-1-verify.py`
- **Exit code:** `0`, empty `stderr`, `OVERALL: PASS`:
  - Suite 1: AST & zero-float self-audit PASS.
  - Suite 2: Full Symmetric R3 3D YES embedding: `|V|=360, |E|=3252, k=18 planes, 5286126 edge-pairs verified (0 crossings); B1/B4 invariants: 38/38 Book-B matched to A, 22/22 Book-C matched to A&B`.
  - Suite 3: R3 regressions: `Interleaved-Comb 8/8 parallel/halfplane crossings forced; 4-level B0..B3, 104-copy (8x13) mult<=2 pigeonhole, 3-way/4-way collisions, & 4/4 M_max-parameterized Band E_s checks OK; Prop 6.2 interval S in (1595776258371/48828125000000, 5232638835744183/12207031250000000) subset (0,1)`.
  - Suite 4: Exact algebraic compiler: `|A|=9632, |B|=5108, |C|=10212 (100% pairwise distinct!), 5108 comp + 13468 mul gates verified + 4-key Wy p_cache & negative-param soundness OK`.
- **External AST Audit:** `EXT_AST: lines=1393 trailing_nl=True imports=['ast', 'sys'] from_imports=['fractions'] floats=[] binops=['Add', 'FloorDiv', 'Mod', 'Mult', 'Pow', 'Sub'] asserts=67`.

---

## 4. Final Ruling

**VERDICT: `R3 PASS`** (`0` blocking defects, `0` mathematical gaps).  
Every lemma, geometric locking step, multiplicity-$\le 2$ soundness argument, constant-free/sign-free algebraic reduction, and YES 3D crossing-free embedding in [`notes/attack-1-proof.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/attack-1-proof.md) is complete, rigorous, and faithful to `arXiv:1607.06444v4` (`arxiv-complexity.tex` L170–205, L2555–2561), proving that deciding $\rho^2_3(G) \le k$ is **$\exists\mathbb{R}$-complete**.  
**Label:** `"written proof, internally audited"`.
