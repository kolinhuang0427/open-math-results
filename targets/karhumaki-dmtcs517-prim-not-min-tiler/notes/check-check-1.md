# Gate 1 Independent Verification — `karhumaki-dmtcs517-prim-not-min-tiler`

**Verdict: `PASS`** (0 blocking defects; 2 trivial non-blocking nits)

## 1. Files, Dedup, and Hygiene

- Required files present: `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `notes/novelty-audit-3.md`.
- No `CONTESTED.md`; `find targets/karhumaki-dmtcs517-prim-not-min-tiler/ \( -name "__pycache__" -o -name "*.pyc" \)` returned empty.
- Local dedup clean across `INDEX.md`, `RESULTS.md`, and `targets/` (sole hit for this paper: `INDEX.md:1777`; `hromkovic-tr00-076` is a separate Karhumäki paper).
- Prose hygiene clean: bare `status: candidate`, `owner: audit-3`, top-level `source`/`outcome`/`doi`/`vor_url`/`license`/`identifiers`, `## Scope and Non-Claims`, relative links only, no `## Literature Check` section or telemetry/rate-limit leaks (`TARGET.md:24` mentions standard Crossref `issued: 2010-01-01` metadata only).

## 2. Primary Source Check

- Downloaded compiled VoR PDF (`https://dmtcs.episciences.org/517/pdf`, 12 pp., 205,941 bytes, HTTP 200) to `scratch/karhumaki10/paper.pdf`.
- Verified pages 1–12 via `page_text` and pages 1, 2, 12 via `page_image` (`high`):
  - Title, authors, venue (*DMTCS* **12:2**, 2010, pp. 237–248), header dates (`received 14 Aug 2009, revised 21 March 2010, accepted 31 March 2010`), and footer (`1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`) match `TARGET.md`. (Residual: Episciences HTML landing page not separately fetched this pass.)
  - Section 1 definitions (pp. 237–238: tiler, size, tiling period `(a)/(b)`, primitive, minimal, $\mathit{TILERS}(w)$) match `TARGET.md:29-37` verbatim.
  - Section 7, Question 3 (p. 248): *"3. Is it true that all primitive tiling periods are minimal-size tiling periods?"* matches `TARGET.md:41` and `COUNTEREXAMPLE.md:7` verbatim.
  - Checked `w_3` string: `("abbabbb" * 3) + ("bbbabba" * 3)` has length $42$ and matches `TARGET.md:49` and `COUNTEREXAMPLE.md:36` character-for-character.

## 3. Hand Audit of Proof & Counterexample

- **Lemma 1 (block-length lemma):** Self-contained proof is completely airtight (`s < n => s in D`, no block `>= s+1`, leftmost shorter block `B = {x..x+r-1}` gives `x+r < x+s < n`, cover `x+r = p+delta` with `delta >= s` puts `p` in a length-`s` block `B'` strictly left of `x`, and `B'+delta` either hits `x+r-1 in B` or `x+s in B+s`, contradicting disjointness or `B'` left of `x`).
- **Theorem 1 ($m \ge 3$, $q = 2m+1$, $n = 2mq$, $w_m = u_m^m v_m^m$):**
  - Palindromic (`v_m = u_m^R`); `|w_m|_a = 4m`, `|w_m|_b = 2m(2m-1)`, `gcd = 2m`.
  - **Step 1 ($S_1^{(m)}$, size $4m+2$, minimal & primitive):** $A_1 + D_1 = [0, n-1]$ direct sum, letters match $u_m$ and $v_m$. Any tiler with $d$ copies satisfies $d \mid 2m$; $d \le m$ gives size $\ge 4m+2$; $d = 2m$ gives size $q = 2m+1$, and by Lemma 1 its first block length $s \mid (2m+1)$ cannot be $2m+1$ ($w_m[mq] = b \neq a = w_m[0]$) nor $< 2m+1$ (unique $a$ in $w_m[1..2m]$ is at $s = m$, contradicting $\gcd(m, 2m+1) = 1$ for $m \ge 3$). Minimality implies primitivity.
  - **Step 2 ($S_2^{(m)}$, size $m(2m+1)$):** $I_t = [2mt, 2mt+2m-1]$ ($0 \le t \le 2m$), $A_2 = \biguplus_{t=0}^{2m} (2mt + \{0..m-1\})$, $D_2 = \{0, m\}$. Verified all three block regimes algebraically ($0 \le t \le m-1$: `a`-positions `{2mt+t, 2mt+t+m}`; $t = m$: `b^{2m}`; $m+1 \le t \le 2m$ with $r = t-m-1$: `2mt = mq+(2r+1)m`, `a`-positions `{2mt+r, 2mt+r+m}`). Every block has period $m$.
  - **Step 3 (primitivity of $S_2^{(m)}$):** $|S_2^{(m)}|_a = 2m$, $|S_2^{(m)}|_b = m(2m-1)$, so $d = |D| \mid \gcd(2m, m(2m-1)) = m$. First gap $s = \min\{i \ge 1 : i \notin C\} \in [1, m]$: if $1 \le s < m$, covering $s$ forces $s \in D$ and $S_2^{(m)}[s] = S_2^{(m)}[0] = a$, contradicting block $0 = ab^{m-1}$; if $s = m$, every translate $\{0..m-1\} + \delta \subseteq A_2$ forces $\delta \in 2m\mathbb{Z}$, restricting $A_2 = C + D$ to $\{0, 2m, \dots, 4m^2\} = (C \cap 2m\mathbb{Z}) + D$, so $d \mid (2m+1)$. Since $\gcd(m, 2m+1) = 1$, $d = 1$, contradicting $d \ge 2$. Size ratio $m/2 \ge 3/2 \to \infty$.
- **Theorem 2 (exact length-minimality $n = 42$ over arbitrary alphabets):**
  - Cyclotomic UFD argument over $\mathbb{Z}[x]$ is exact (`P_A(0) = P_B(0) = 1` fixes the sign uniquely since $\Phi_d(0) = 1$ for all $d > 1$; see Nit 1).
  - Reduction to the finest compatible word $w^*$ via union-find is exact: any proper sub-tiler $(C, D)$ of $A_2$ on $w^*$ transfers via letter identification $\phi$ to any word $w$ admitting both $(A_1, B_1)$ and $(A_2, B_2)$.
  - Exhaustive check for all $1 \le n \le 41$ (`3,881` ordered pairs with $|A_1| < |A_2|$) finds a valid proper sub-tiler in every case; first counterexample length is $n = 42$ (sizes `(14, 21)`).

## 4. Clean-Room & `verify.py` Audit

- **Clean-room script** (`scratch/check_karhumaki10.py`, written and run before reading `verify.py`): independent monic cyclotomic table and $\{0,1\}$-factorizations for $n = 1..42$ (matching Corollary 2's $L(n)$), union-find $w^*$ and cyclotomic sub-tiler witness check for all $3,881$ pairs across $1 \le n \le 41$ and at $n = 42$, explicit `TILERS(w_3) = {w_3, S_1, S_2}` + primitivity + brute-force $d = 3$ shift check on $S_2^{(3)}$, and infinite family checks for $m = 3..10$ ($n = 42..420$). Output (exit `0`):
  - `MINIMALITY_OK pairs_le_41=3881 ce_at_42=2 sizes=[(14, 21)]`
  - `WM_OK m=3..10` (`n=42..420`)
  - `CLEAN_ROOM_KARHUMAKI10_OK`
- **Finder `verify.py` (449 lines):** read in full; `greedy_complement`, `hierarchical_supports`, `has_multiperiod`, and DAG isolation checks for `(m, 2m)` are all sound and match `COUNTEREXAMPLE.md` Verification Summary verbatim (see Nit 2).
  - External AST audit: `IMPORTS: ['ast', 'itertools', 'pathlib']`; `EXT_AST_HITS` contains only integer `%` (`Mod` at lines `77, 110, 116, 154, 159, 162, 170, 209, 276, 345, 346, 351, 352, 363, 377, 393`) — zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`pow`/`round`/`divmod`/`eval`/`exec`/`compile`/`__import__`.
  - Execution (`.venv/bin/python -B -W error -u targets/karhumaki-dmtcs517-prim-not-min-tiler/verify.py`): exit `0`, printing `AST_SELF_AUDIT=PASS`, `SUITE1_OK n=42 tilers=3 sizes=(14,21,42) s1_prim=True s2_prim=True`, `SUITE2_OK m_range=3..12 checked=10 max_n=600 ratios=3/2..6/1`, `SUITE3_OK n_range=1..42 L42=26 pairs_le_41=3881 all_subtiled=3881 min_counterexample_n=42`, `ALL_CHECKS_PASSED`.

## 5. Minor Non-Blocking Nits

1. `COUNTEREXAMPLE.md:142`: states *"constant term $\pm 1$"* for $\Phi_d(x)$ ($d > 1$); strictly $\Phi_d(0) = 1$ for every $d > 1$ (harmless; the conclusion holds either way).
2. `COUNTEREXAMPLE.md:155`: says *"using only integer `+`, `-`, `*`"* for Suite 3's cyclotomic $\{0,1\}$-supports; accurate for `poly_mul`/`monic_poly_div`, though `verify.py` uses integer `%` for divisibility checks.
