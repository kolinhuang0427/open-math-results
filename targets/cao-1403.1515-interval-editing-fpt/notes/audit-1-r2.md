# Targeted Line-by-Line R2 Re-Audit: `cao-1403.1515-interval-editing-fpt`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`R2 PASS`** (0 blocking defects; 0 open nits; all R1/ADV findings `B1/A2`, `B2/A1`, `A3/N1`, `A4`, `A5/N2`, `N3`, `N4` cleanly and rigorously closed with zero regressions)
- **Verification Label:** `written proof, internally audited`

---

## 1. Audited R2 Artifacts & SHA-256 Receipts

| Artifact | Path | SHA-256 |
|---|---|---|
| Target spec (untouched) | `targets/cao-1403.1515-interval-editing-fpt/TARGET.md` | `a786c257addbe9fd3f9178384d14383fe6ea76a64ec77f388998991f9e29bbfe` |
| Revised proof (R2) | `targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-proof.md` | `2795b045708008bbb2d12494bdea3edeb1050c341ca72c91e2f85ec5415019ad` |
| Revised verifier (R2) | `targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py` | `7c89c85ae0f9b09e8cebc972bbf5d6e4fb21949e0b03ad94b86c071ddaabec54` |
| Prior R1 report | `targets/cao-1403.1515-interval-editing-fpt/notes/audit-1-r1.md` | `39ca26ac4c17b91c2c5945829d6b4c7d4ee888185832a7f705d0a03737415770` |

Blindness honored: no `audit-3-*` or `watch-*` files were read.

---

## 2. Line-by-Line Verification of Every R1/ADV Closure

1. **`B1 / A2` (Fact 2.1(3) L67–72, Step 2.3 L356, Runtime L380) — CLOSED:**
   - Verified the self-contained split-graph AT classification proof line by line: in a prime non-complete chordal graph with $Q - SI(Q) = C$ a single clique, $SI(Q)$ is independent (two adjacent simplicial vertices would share identical closed neighborhoods, violating primality), no vertex of $C$ can belong to an AT (removing $N_Q[c] \supseteq C$ leaves an independent subset of $SI(Q)$), so any AT $\{x, y, z\}$ lies in $SI(Q)$ with $N_Q(a) \setminus N_Q(b) = P_a \sqcup Q_{ac} \neq \emptyset$ for all ordered distinct pairs. The 3-way partition on the number of nonempty private neighbor sets $P_x, P_y, P_z$ yields `net` (all 3 nonempty, 6 modules), `rising sun` (exact match to Cao's `rising-sun.pdf` when 2 are nonempty, 7 modules), or `sun` (at most 1 nonempty, 6 modules), exhausting all non-interval prime split graphs.
   - Step 2.3 branches on $\le \binom{7}{2} = 21 \le 36 \le B(k)$ pairs; greedy deletion runs in $O(n^3)$ (or $O(n^4)$ via AT enumeration in $SI(Q)$). Regression 1 in `attack-1-verify.py` verifies `rising sun`, true `whipping top`, and blown-up `rising sun` ($N = 11, \mathrm{opt} = 2$) against exact B&B.

2. **`B2 / A1` (Fact 2.1(4) L73–82, Fact 2.2(1) L85, Theorem 3B Step 1 *(iii)* L264) — CLOSED:**
   - Confirmed against `5.decomp.tex` L1001–1014 that `lem:olive-ring-decomposition` decides placement into $\mathcal{C}$ vs. $SP(Q)$ independently per $s \in SI(Q)$ against the initial hole/path decomposition of $Q - SI(Q)$ (new bag insertions preserve every $K_\ell \cap K_{\ell+1}$ and $Q$ prime excludes duplicate neighborhoods), so $SP(Q)$ and $\mathcal{C}$ are order-independent.
   - Confirmed that for any normal Helly circular-arc model of $Q - SP(Q)$, the intersection $I_{\mathcal{C}}(s) = \bigcap_{v \in N_Q(s)} I_{\mathcal{C}}(v)$ is a nonempty proper contiguous circular arc whose circular bag-span $\mathrm{span}_{\mathcal{C}}(s) = ((\mathrm{right}(s) - \mathrm{left}(s)) \bmod |\mathcal{C}|) + 1$ is computable in $O(\deg_Q(s))$ time (for each $v \in N_Q(s)$, intersecting $I_{\mathcal{C}}(v)$ with $I_{\mathcal{C}}(v_0)$ yields a single sub-interval of $I_{\mathcal{C}}(v_0)$ by normality, linearizing intersection in $O(1)$ per neighbor).
   - Choosing $s \in SP(Q)$ minimizing $\mathrm{span}_{\mathcal{C}}(s)$ strictly forbids any $s' \in SP(Q) \setminus \{s\}$ with $I_{\mathcal{C}}(s') \subsetneq I_{\mathcal{C}}(s)$ on both caterpillar paths and non-chordal olive-ring cycles (including wrap-around arcs), restoring Cao's `lem:find-minimal-caw` (including `(C1)`), Theorem 3B Step 1 *(iii)*, and Zero Leakage Claim (1)–(2) unconditionally. Regression 2 verifies the 16v, 18v, and 30-bag wrap-around cases.

3. **`A3 / N1` (Theorem 3B Step 4 Rule 4, L315–325) — CLOSED:**
   - Verified exact rational ordering on both sides:
     - Left ($\phi_L : [\ell_L + \tfrac{1}{2}, \ell_{\mathrm{use}} - \tfrac{1}{4}] \to [\pi_L, \xi - 2\epsilon]$, $\ell_{\mathrm{use}} \ge \ell_L + 1$): $\ell_L + \tfrac{12}{24} < \ell_{\mathrm{use}} - \tfrac{8}{24} < \ell_{\mathrm{use}} - \tfrac{7}{24} < \ell_{\mathrm{use}} - \tfrac{6}{24}$.
     - Right ($\phi_R : [\ell_{\mathrm{use}} + \tfrac{1}{4}, \ell_R - \tfrac{1}{2}] \to [\xi + 2\epsilon, \pi_R]$, $\ell_{\mathrm{use}} \le \ell_R - 1$): $\ell_{\mathrm{use}} + \tfrac{6}{24} < \ell_{\mathrm{use}} + \tfrac{7}{24} < \ell_{\mathrm{use}} + \tfrac{8}{24} < \ell_R - \tfrac{12}{24}$.
   - Checked all 7 module classes against $\rho_i = \phi_L(\ell_{\mathrm{use}} - \tfrac{7}{24})$ ($M_i \in X_{\mathrm{use}}$) and $\phi_R(\ell_{\mathrm{use}} + \tfrac{7}{24})$ ($M_i \in Y_{\mathrm{use}}$): every surviving neighbor in $K_{\ell_{\mathrm{use}}} \cap (X_{\mathrm{use}} \cup Z_{\mathrm{use}})$ (resp. $Y_{\mathrm{use}} \cup Z_{\mathrm{use}}$) strictly contains $\rho_i$, while every non-neighbor and cut neighbor is strictly disjoint. Regression 3 verifies both left and right symmetric $\ddagger_d$ instances (exact cost `10` vs. buggy `14`).

4. **`A4` (Algorithm & `attack-1-verify.py` L2093–2268) — CLOSED:**
   - `fpt_interval_editing` now executes Step 3 ($SP(Q) \neq \emptyset$ with minimum $\mathrm{span}_{\mathcal{C}}(s)$) strictly before Step 4.2, and Step 4.2 computes exact maximal cliques `max_clique_on_edge` for $K_a, K_b$ matching Theorem 2'. Regression 4 verifies both 76-vertex long-hole olive rings ($g = 26$ with $\dagger_3$, $g = 25$ with $\dagger_4$; $k = 1 \to$ `None`, $k = 2 \to$ valid mixed `1 del + 1 add = 2` interval editing).

5. **`A5 / N2` (Theorem 3B Step 2 L277–281, Step 3 L289–299, Step 4 L326–329) — CLOSED:**
   - Single-vertex witnesses $u'_0 \in u_0 \subseteq D(b_{p+4}) \subseteq B_{t_L}^L$ and $v'_0 \in v_0 \subseteq D(b_{q-4}) \subseteq B_{t_R}^R$ handle non-clique simplicial $u_0, v_0$ cleanly.
   - All 11 strict inequalities in the 12-term chain $r^*_{b_{p+2}} < r^*_{b_{p+3}} < \ell^*_{u'_0} < \pi_L < r^*_{u'_0} < \ell^*_s < r^*_s < \ell^*_{v'_0} < \pi_R < r^*_{v'_0} < \ell^*_{b_{q-3}} < \ell^*_{b_{q-2}}$ verified exact, deriving $[\pi_L, \pi_R] \subset (r^*_{b_{p+2}}, \ell^*_{b_{q-2}}) \subseteq I^*_v$ for all $v \in N_G(s)$ directly from Step 2.

6. **`N3` (Theorem 3B Step 4 Subcase 2b, L333–337) — CLOSED:**
   - Now uses the exact subpaths $b_{p+4} - \dots - b_{14k+11} \subseteq V_{\mathrm{in}} \cap P_L \subseteq R_0$ ($b_{p+4} \in S_L$ never in $Y^*$, $b_{14k+11}$ strictly right of $\ell^*$) and $b_{d-14k-10} - \dots - b_{q-4} \subseteq V_{\mathrm{in}} \cap P_R \subseteq R_0$ ($b_{q-4} \in S_R$ never in $X^*$, $b_{d-14k-10}$ strictly left of $\ell^*$).

7. **`N4` (`attack-1-verify.py` L2423–2430) — CLOSED:**
   - True 7-vertex minimal `whipping top` matching `whipping-top.pdf` installed, and strict minimality asserted for all 7 $\mathcal{F}_{LI}$ obstructions.

---

## 3. Verifier Execution Receipt

Command:
```sh
.venv/bin/python -B -W error -u targets/cao-1403.1515-interval-editing-fpt/notes/attack-1-verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=28100 | REC_VS_LB=307 | THM1A_CLIQUE_MODS=25 | LEM1BP_COND_MODS=106 | THM2P_NHCAG_MODELS=40 BB=6 | THM3A_IDENTITY_AND_MINCUT=388 | THM3B_CAW_MIXED=8<add=10<del=104 RAND=100 | PI_SPLICE=13<=15(W=7) | E2E_FPT_VS_BB=88 | AUDIT_REG=5 | ALL_CHECKS_PASSED
```
