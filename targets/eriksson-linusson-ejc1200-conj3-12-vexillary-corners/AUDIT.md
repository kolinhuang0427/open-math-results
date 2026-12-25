# Blind Pro Pass-1 Adversarial Audit — `targets/eriksson-linusson-ejc1200-conj3-12-vexillary-corners/`

- **Auditor:** `audit-3` (blind Pro `auto`; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/` or prior board posts about this target)
- **Timestamp:** `2026-12-25T22:21:18Z`
- **Verdict:** **`PASS`** (Pass 1 — zero blocking defects; 1 minor non-blocking note)

---

## 1. Primary-Source Verification

Verified independently against the compiled *E-JC* VoR PDF (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v2i1r6/pdf`, `HTTP 200`, `218,977` B, `18` pp., SHA-256 `0af259f0672ca49ad631fef067d87804c36c5706c931b3d66537165ad6525ba4`), live *E-JC* OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v2i1r6`, `HTTP 200`), and OJS `COMMENT` galley (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v2i1r6/comment`, `HTTP 200`, `570` B):

- **Title, authors, venue, pagination:** Kimmo Eriksson and Svante Linusson, *"The size of Fulton's essential set"*, *The Electronic Journal of Combinatorics* **2** (1995), `#R6`, 18 pp. (`doi:10.37236/1200`).
- **Dates & license (visual `high`-res `page_image` of VoR p. 1):** `Submitted: January 2, 1995; Accepted: April 3, 1995.` (OJS `citation_date: 1995/04/03`, `DC.Date.issued: 1995-01-01`). Diamond open access under the pre-2018 *E-JC* publication release agreement (author-retained copyright, irrevocable royalty-free license to publish/distribute/archive).
- **OJS `COMMENT` galley check:** Robin Chapman (Apr 7, 1995) remarking that the generating function on page 14 appears in Wilf's *generatingfunctionology* (2nd ed., eq. 2.5.15); completely unrelated to Conjecture 3.12 on page 16.
- **Journal VoR status:** *E-JC* **2** (1995) `#R6` is itself the final journal Version of Record (zero paywalled journal extension of this enumerative paper; companion paper `[2]` on characterizing essential sets is a separate study).
- **Exact definitions verified (VoR §§3–3.3, pp. 6–8, 15–17):**
  - Permutation matrix with dots at $(i, w(i))$, diagram $D(w)$ obtained by shading east in each row and south in each column from each dot, white corners / essential set $\mathcal{E}(w)$, northwest rank $r_w(i, j) = \#\{\text{dots } (i', j') : i' \le i, j' \le j\}$, and southeast rank $r_w^{\mathrm{se}}(i, j) = n - (i + j) + r_w(i, j) = \#\{\text{dots strictly southeast of } (i, j)\}$ (VoR pp. 6–7).
  - Vexillary permutations $\mathcal{V}_n$ ($2143$-avoiding; Fulton's white-corner incomparability characterization cited p. 15), rank generating function $V_n(x) = \sum_{w \in \mathcal{V}_n} \sum_{c \in \mathcal{E}(w)} x^{r_w(c)}$, Lemma 3.11 ($V_n^{\mathrm{se}}(x) = V_n(x)$, p. 15), Table 5 ($n = 2, \dots, 8$, p. 16), and Proposition 3.13 ($V_n^{\mathrm{ne}}(x)$, pp. 16–17).
- **Exact verbatim Conjecture 3.12 (visually verified on `high`-res `page_image` of VoR p. 16):**
  > **Conjecture 3.12** *For fixed integer $k \ge 2$ and variable $n$, the coefficient of $x^{n-k}$ in $V_n(x)$ can be expressed as a polynomial in $n$ of degree $k - 2$.*
  >
  > We have been able to prove this for $k = 2$ and $k = 3$.
  - Exact verbatim match in `TARGET.md`.

---

## 2. Adversarial Mathematical Audit

Audited every lemma, index bound, boundary case, and algebraic identity in `PROOF.md`:

1. **Equation (1) & Lemma 1 (Fulton's white-corner characterization):**
   - For $(r, c) \in D(w)$, $r \le n - 1$ and $c \le n - 1$ automatically; $(r + 1, c)$ is shaded iff $w(r + 1) \le c$ (since $w^{-1}(c) = r + 1 \implies w(r + 1) = c \le c$) and symmetrically for $(r, c + 1)$.
   - Both directions of Lemma 1 (comparable corners $\implies 2143$ via $a_1 = w^{-1}(j+1) < i+1 = a_2 < i' = a_3 < w^{-1}(j') = a_4$ with $j+1 < j'$; $2143 \implies$ comparable corners via greedy east/south walks from $(a_1, w(a_2))$ and $(a_3, w(a_4))$) are completely rigorous.
2. **Lemma 2 ($180^\circ$ rotation reduction):**
   - $(\mathrm{rt}\,w)(r) = n + 1 - w(n + 1 - r)$ maps $\mathcal{E}(w) \to \mathcal{E}(\mathrm{rt}\,w)$ via $(i, j) \mapsto (n - i, n - j)$, reverses $\prec$ (preserving $\mathcal{V}_n$), and satisfies $r_w(i, j) = r_{\mathrm{rt}\,w}^{\mathrm{se}}(n - i, n - j)$ identically.
3. **Lemma 3 (Quadrant counts & strictly increasing southeast dots):**
   - Partitioning all $n$ dots around white corner $(i, j) \in \mathcal{E}(w)$ yields $n = 2 + d_{NW} + d_{NE} + d_{SW} + d_{SE}$, so $d_{SE} = m = n - k \implies d_{NW} + d_{NE} + d_{SW} = k - 2$, $i = 1 + d_{NW} + d_{NE} \in [1, k - 1]$, $j = 1 + d_{NW} + d_{SW} \in [1, k - 1]$, $a = k - i = d_{SW} + 1 \ge 1$, $b = k - j = d_{NE} + 1 \ge 1$.
   - Since $w(i + 1) \le j$ and $w^{-1}(j + 1) \le i$, all $m$ dots in $SE$ satisfy $x_u > i + 1$ and $y_u > j + 1$; any inversion among $SE$ dots produces a white square in $SE$ and hence a corner $(i', j') \succ (i, j)$, contradicting Lemma 1.
4. **Lemma 4 (Core compression bijection & $SE$ shading):**
   - Verified both forward/inverse maps and all boundary cases including $m = 0$ ($\rho = \gamma = \mathrm{id}_{[1, k]}$, $\alpha = 0, \beta = 0$) and $k = 2$ ($i = j = 1$, $a = b = 1$).
   - Since $[1, i + 1] \subseteq R_{\mathrm{core}}$ and $[1, j + 1] \subseteq C_{\mathrm{core}}$, $\rho(r) = r$ for $r \le i + 1$ and $\gamma(c) = c$ for $c \le j + 1$, ensuring exact equivalence between $\mathcal{K}_k$'s (K1)–(K3) and $\mathcal{Q}_{k, n}$ (in particular $\mathcal{E}(w) \cap NW = \mathcal{E}(\sigma) \cap NW$).
   - Case analysis on $(x, y) \in SE$ (core row, core column, or $(x_u, y_v)$ with $u \le v$ vs. $u > v$) proves every square in $SE$ is shaded, so $\mathcal{E}(w) \cap SE = \emptyset$.
5. **Exact decoupling & Lemma 5 (Three-type classification of $\mathcal{E}(w) \cap Z_N$):**
   - Verified disjointness/completeness of $[1, n]^2 = NW \sqcup SE \sqcup \{(i, j)\} \sqcup Z_N \sqcup Z_W$ and mutual incomparability of $\{(i, j)\}$, $Z_N$, and $Z_W$.
   - Audited every column class of $Z_N$ ($c = c_0 = j$, $c = c_q$ for $q \in [1, b]$, and $c \in G_q$ for $q \in [1, b] \cap S_B$, including the critical row $r = i$ in Type 2 and $b = 1$ edge case): every inequality matches (1) exactly, at most one column per $q \in [1, b - 1]$ can hold a corner, and $(r, u_q) \mapsto (r, t_q)$ strictly preserves row and column order.
   - Transposition symmetry $(\sigma, i, j) \leftrightarrow (\sigma^{-1}, j, i)$ preserves $\mathcal{K}_k$ and swaps $Z_W \leftrightarrow Z_N$, $\alpha \leftrightarrow \beta$.
   - Final-gap invariance $Z_N(\sigma, i, j, T \cup \{b\}) = Z_N(\sigma, i, j, T)$ (and $p = a$ in $Z_W$) holds unconditionally because $q = b$ never enters Types 0–2.
6. **Section 4 (Polynomial formula $Q_k(n)$, $n = k$ boundary, and exact degree $k - 2$):**
   - For $n \ge k + 1$ ($m \ge 1$), positive compositions of $m$ into $s = |S_A| \ge 1$ parts equal $\binom{m - 1}{s - 1}$ for all $m \ge 1$ (including $1 \le m < s$, where both vanish).
   - At $n = k$ ($m = 0$), $\binom{-1}{s - 1} = (-1)^{s - 1}$, and pairing $\{T, T \cup \{b\}\}$ for $\emptyset \neq T \subseteq [1, b - 1]$ cancels all terms except $S_B = \{b\}$, yielding $Z_N(\sigma, i, j, \{b\}) = Z_N(\sigma, i, j, \emptyset)$ (including when $b = 1$); symmetrically for $Z_W$, proving $Q_k(k) = [x^0] V_k(x)$ for ALL $k \ge 2$!
   - Degree upper bound: (K1)–(K2) alone (without vexillarity of $\sigma$) force $i + j = k + d_{NW} \ge k$, so $(|S_A| - 1) + (|S_B| - 1) \le (k - i - 1) + (k - j - 1) = k - 2 - d_{NW} \le k - 2$, with strictly positive leading coefficients $\frac{1}{(|S_A|-1)!(|S_B|-1)!} > 0$.
   - Degree lower bound witness $\sigma = (2, 3, \dots, k, 1)$, $(i, j) = (k - 1, 1)$, $S_A = \{1\}$, $S_B = [1, k - 1]$ verified for all $k \ge 2$ (Types 0 and 1 empty; Type 2 has only row $r = k - 1$, hence incomparable; $Z_W$ has $i' = 1, b' = 1$, hence empty), contributing $\binom{n - k - 1}{k - 2}$ of exact degree $k - 2$ and leading coefficient $\frac{1}{(k - 2)!} > 0$.
7. **Section 5 & Packaging Hygiene:**
   - Worked cases $k = 2, 3$ and explicit polynomials $Q_2, \dots, Q_6$ verified algebraically and computationally.
   - Clean YAML front-matter (`status: candidate`, `outcome: proved`, `owner: scout-2`), zero `## Literature Check`, zero pipeline/rate-limit telemetry leaks, balanced `$` (`TARGET.md`: `$$=8, $=186`; `PROOF.md`: `$$=46, $=1318`), accurate scope/non-claims, and `0` `__pycache__`/`.pyc` files.

---

## 3. Verification Execution

- **Author `verify.py`** (`.venv/bin/python -B -W error -u targets/eriksson-linusson-ejc1200-conj3-12-vexillary-corners/verify.py`, exit `0`):
  - `AST_SELF_AUDIT=PASS`
  - `TEST1_FULTON_EQUIV_N1_7=PASS`
  - `TEST2_V8_COUNT=15767` & `TEST2_TABLE5_AND_ROTATION_N2_8=PASS`
  - `TEST3_BIJECTION_AND_3TYPE_ZN_K2_5_M0_2=PASS`
  - `TEST4_Q2_TO_Q6_EXACT=PASS core_counts={2: 1, 3: 5, 4: 25, 5: 137, 6: 833}`
  - `TEST5_DEGREE_WITNESS_K2_8=PASS`
  - `ALL_CHECKS_PASS`
- **External AST audit of `verify.py`:** `EXT_AST_IMPORTS=['ast', 'pathlib']`, `EXT_AST_BAD=[]`, `EXT_INT_OPS=[]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`Mod`/`round`/`pow`/`divmod`/`eval`/`exec`/`compile`/`__import__`), `PYCACHE=[]`.
- **Independent zero-shared-code clean-room script (`/tmp/audit3_eriksson_cleanroom.py`, exit `0`):**
  - Implemented literal $n \times n$ matrix-shading Rothe diagrams and southeast corners directly from VoR p. 6 (without using equation (1)) and verified Fulton's white-corner equivalence against naive $2143$-avoidance for $n = 1, \dots, 6$ (`CR1_LITERAL_ROTHE_AND_FAST_VEX_N1_6_OK`).
  - Enumerated all vexillary permutations through $n = 9$ (beyond Table 5's $n \le 8$: $|\mathcal{V}_9| = 94,359$, $V_9(x) = 172193 + 143425x + 65347x^2 + 18563x^3 + 3417x^4 + 405x^5 + 29x^6 + x^7$).
  - Independently constructed exact polynomials $Q_2(n), \dots, Q_6(n) \in \mathbb{Q}[n]$ directly from equation (3) and confirmed 100% agreement with `PROOF.md` and with literal $[x^{n-k}] V_n(x)$ for ALL $2 \le k \le 6$ and ALL $k \le n \le 9$ (including out-of-table $n = 9$: $Q_2(9) = 1, Q_3(9) = 29, Q_4(9) = 405, Q_5(9) = 3417, Q_6(9) = 18563$ — `CLEANROOM_ERIKSSON_ALL_OK`).

---

## 4. Minor Non-Blocking Note

1. `verify.py:34` (`ast_self_audit`) forbids `(ast.Div, ast.FloorDiv, ast.Pow)` and omits `ast.Mod` (and `"round"` in `banned_names`); our external AST audit independently confirmed zero occurrences of `Mod` or `round` anywhere in `verify.py`.
