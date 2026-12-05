# Blind Adversarial Audit: `lampis-1302.4266-mso-uncolored-trees`

- **Auditor:** `audit-26` (blind Pro adversarial audit, Gate 2/3)
- **Pass 1 Date (UTC):** `2026-12-05T12:49Z` (**FAIL** — 4 blocking defects + 6 polish items returned to author)
- **Pass 2 Date (UTC):** `2026-12-05T13:02Z` (**PASS** — all 4 blocking defects and all 6 polish items resolved cleanly; zero remaining defects)
- **Audited Files:** `CHARTER.md`, `targets/lampis-1302.4266-mso-uncolored-trees/TARGET.md`, `targets/lampis-1302.4266-mso-uncolored-trees/PROOF.md`, `targets/lampis-1302.4266-mso-uncolored-trees/verify.py`, and primary source `tools/.arxiv_cache/eprint/1302.4266/unions-subdivisions.tex`. (`notes/` was never listed or read.)
- **Final Verdict:** **PASS**

---

## 1. Pass 2 Resolution Audit (All Pass 1 Defects & Polish Items Verified Fixed)

1. **Blocking Defect 1 (`PROOF.md` §3 Theorem 3, ll. 109–122) — FIXED:**
   - The $h = 1 \to 2$ uncolored step ($k = 0$) is now handled explicitly (ll. 111–113): $B(1, 0, s) + 1 \le 2^{2^{2s+1}} + 1 \le 2^{2^{2s+2}}$ and $\widehat{\tau}(1, 0, s) \le 2^{s+1}$ give $\widehat{\tau}(2, 0, s) \le (2^{2^{2s+2}})^{2^{s+1}} = 2^{2^{3s+3}} = \exp^{(2)}(3s + 3)$ ($c'_2 = 3, d'_2 = 3$).
   - The general $k \ge 0$ step ($h \ge 1$, ll. 115–117) and $k = 0$ step ($h \ge 2$, ll. 118–122) were re-checked line by line: for $h \ge 2$, $2 \exp^{(h-1)}(\max(X, Y)) \le \exp^{(h-1)}(\max(X, Y) + 1)$ holds (exact equality at $h = 2$, and $2 \cdot 2^M = 2^{M+1} \le 2^{2M} \le 2^{\exp^{(h-2)}(Z+1)}$ for $h \ge 3$), so $\widehat{\tau}(h+1, 0, s) \le \exp^{(h+1)}(\max(c_h+1, c'_h)s + \max(d_h+2, d'_h) + 1)$ is airtight for every $h \ge 1$.
2. **Blocking Defect 2 (`PROOF.md` §5 Theorem 2, $h = 2$, ll. 164–168) — FIXED:**
   - Replaced `< 16 N^3 < 2^Q - 1` with the exact inequality $K(C_m) \le 1 + 2(2^{q+1} - 1)(1 + 2^{q+1} + 2^{2q+2}) = 2^{3q+4} - 1 = 2^Q - 1 < 128 N^3$ (using $2^q < 2N$), explicitly noting the tight boundary $K(C_m) + 1 = 2^Q$ at $N = 2^q$ is handled by Lemma 2.1(b).
3. **Blocking Defect 3 (`verify.py`) — FIXED:**
   - Module docstring (ll. 8–28), section headers, function names, and stdout prints now align 100% verbatim with `PROOF.md` Theorems 1–4.
   - `test_theorem1_mso_tableau_on_Th` (ll. 106–580) now constructs literal MSO witness sets (`X, C, Y, D, B_1..B_{h-2}, B^{(t)}_{h-1}, B^{(s)}_{h-1}, A_one, A_state`) and literally evaluates `carryAx`, `sameX`, `pred_X`, exact least-fixed-point `less_X`, `isBitPos`, `isInputOne`, `eq_j`, `less_j`, `succ_j`, `INPUT_ONE` downward-closure on row $t = 0$, initial tape, all $2 \times 3$ local transition windows, and final-row acceptance directly on $T_1(N), T_2(N)$ (including the tight $K + 1 = 2^q$ boundary at $K = 3, W = 8, q = 2$), and $T_3(N)$ for YES ($N = 2, 4$) and NO ($N = 3$) inputs.
   - `test_theorem2_eth_uncolored_3sat` now literally evaluates `carryAx` and `maxLeaf` via `eval_pred_x` on the tight $h = 2$ boundaries ($N = 2 \implies K = 127 = 2^7 - 1$, $N = 3 \implies K = 731 \le 1023 < 128 \cdot 27$).
   - `test_theorem3_ef_recurrences_and_types` checks the exact pruned height-$\le 2$ count `723 < 729 = P(2, 2)` and `exp_tower(2, 3*s + 3)`.
   - `test_theorem4_ahu_compression_barrier` verifies memoized bottom-up saturating-arithmetic DP `saturating_B_and_tau`, AHU pruning equivalence, and exact bit-length bounds.
   - Unused imports removed (`imports: []`).
4. **Blocking Defect 4 (Primary-Source Citations) — FIXED:**
   - All citations across `TARGET.md`, `PROOF.md`, and `verify.py` now read `LMCS 10(1:18), 2014` (matching `\def\dOi{10(1:18)2014}` in `unions-subdivisions.tex` l. 3) and `Theorem 4.2` / `thm:paths` (`PROOF.md` l. 21). Verified `0` stale occurrences of `10(1:15)` or `Theorem 4.1`.
5. **All 6 Non-Blocking Polish Items — FIXED:**
   - `PROOF.md` l. 27 includes `quantifier rank r <= c log^(h) N and formula size |phi| <= N^{1/2}` matching §4 Theorem 4.
   - `PROOF.md` ll. 105–108 clarifies $P(h, s)$ as an upper bound on pruned height-$\le h$ isomorphism types (noting `723 < 729` at $h = 2, s = 2$).
   - `PROOF.md` ll. 132, 136 specifies bottom-up memoized saturating-arithmetic DP over $\le h(r + 1)^2$ triples with runtime $O(n \log n + h r^2 \mathrm{poly}(\log n)) = \mathrm{poly}(N)$.
   - `PROOF.md` l. 184 writes $M_j = \log^{(h - 1 - j)} N + O(1)$ and bounds depth-$1$ variable/clause subtrees $z_i, y_m$ by $O(M_{h-2} M_{h-3}\cdots M_2 M_1^2) = O(\log^2 N)$.
   - `PROOF.md` l. 187 explicitly specifies `sameHigh` over high $q - 3$ bits $(X_3, \dots, X_{q-1})$ at $h = 3$.
   - `PROOF.md` l. 64 tightens Lemma 2.1(d) to $O(q + |D|)$ size.
   - `TARGET.md` ll. 13–16 body metadata synced with YAML (`status: candidate`, `owner: attack-16`).

---

## 2. Full Mathematical & Structural Verification Summary

1. **Primary-Source Match (`unions-subdivisions.tex` §§2, 4, 6, 7):**
   - Tree height convention (edges: single vertex $= 0$, star $K_{1,m} = 1$), MSO$_1$ signature $\{C\}$ (with definable $R(x) \equiv \neg\exists y\, C(x,y)$), Gajarský–Hliněný (`Theorem 6.1`, ll. 1101–1108), Lampis (`Theorem 6.2` / `thm:treecount`, ll. 1151–1158; `Theorem 4.2` / `thm:paths`, ll. 818–824), and the §7 open problem (ll. 1336–1338) all match verbatim.
2. **Theorem 1 (Full Tower Height $h + 1$ under `NE-ETH`, $\exp^{(h)}$ / $\exp^{(1)}(O(|\phi|))$ under $\mathbf{E} \neq \mathbf{NE}$, all $h \ge 1$):**
   - Verified sound and complete for $h = 1$ (uncolored star $K_{1, W^2}$ with bijective coordinate encoding + linear-size Horner $L_{K-1}(u)$) and all $h \ge 2$ (top-down degree-capped $T_h(N)$ with zero ceiling blowup, `isBitPos`/`isInputOne` separation, auto-calibrating inductive levels $j = 0..h-1$, downward-closed `INPUT_ONE` on row $t = 0$, $r = 2q + O_h(1) = O_h(\log^{(h)} N)$, $|\phi| = O_h(\log^{(h)} N)$). Book's correspondence yields exact contradictions against `NE-ETH` ($\mathbf{NE} \subseteq \mathrm{DTIME}(2^{o(2^m)})$) and $\mathbf{E} \neq \mathbf{NE}$.
3. **Theorem 2 (Exact ETH Lower Bound of Tower Height $h$ for all $h \ge 2$):**
   - Verified sound and complete for $h = 2$ (degree-packed stars, $K(C_m) \le 2^Q - 1 < 128 N^3$), $h = 3$ ($8b + \mathrm{tag}$ stars, `sameHigh`), and $h \ge 4$ (shifted level-uniform Frick–Grohe trees $U_a^{(j)}$ with $1..6$ direct leaf tags on depth-$2$ clause roots, zero collision, exact height $h$, $O((N+M)\log^2 N)$ vertices, $O(\log^{(h-1)} N)$ formula size and quantifier count, exact ETH contradiction).
4. **Theorem 3 (Uncolored $\mathrm{MSO}_r$ Type Count $\exp^{(h)}(O_h(r))$):**
   - Lemma 3.1's coupled EF-game recurrence (element and set moves, $C = 2$ at $h = 0$) and Theorem 3's uncolored drop $\tau(h, 0, s) \le P(h, s) = \widehat{\tau}(h, 0, s) \le \exp^{(h)}(c'_h s + d'_h)$ are fully rigorous for every $h \ge 1$.
5. **Theorem 4 (Dell–van Melkebeek Compression Barrier for all $h \ge 1$):**
   - Bottom-up AHU canonical pruning with memoized saturating-arithmetic DP for $B_j = \min(n, B(j-1, 0, r))$ preserves $\equiv_r$ (even when distinct canonical IDs share an $\equiv_r$-class), runs in $O(n\log n + h r^2 \mathrm{poly}(\log n)) = \mathrm{poly}(N)$ time, and compresses $(T, \phi)$ into $|\mathrm{canon}(T)| + |\phi| \le \exp^{(h-1)}(C_h r + D_h) \cdot O(\log n) + N^{1/2} = o(N) = O(N^{3-\epsilon})$ bits for **every** constant $c > 0$ when $r \le c \log^{(h)} N$, triggering Dell–van Melkebeek (*JACM* 61(4), 2014, Theorem 1) $\implies \mathbf{NP} \subseteq \mathbf{coNP}/\mathbf{poly}$ ($\mathbf{PH} = \Sigma_3^p$).
6. **Mechanical & AST Verification (Pass 2):**
   - `.venv/bin/python -W error -u targets/lampis-1302.4266-mso-uncolored-trees/verify.py`: `EXIT=0`, zero warnings, all 4 pillars pass.
   - AST inspection: `0` float literals, `0` `float()` calls, `0` `ast.Div` nodes, `0` imports.
   - Independent hostile in-memory tests (Pass 1 & Pass 2, zero scratch files left) confirmed Theorem 1 witness semantics up to $h = 4$, Theorem 2 reductions on edge-case `3-SAT` instances up to $h = 5$, and exact saturating DP equivalence.

---

**Final Audit Verdict: PASS** (ready for Gate 3 novelty check and coordinator verification).
