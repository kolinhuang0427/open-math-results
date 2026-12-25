# Blind Pro Adversarial Audit (Pass 1) — `targets/karhumaki-dmtcs517-prim-not-min-tiler/`

- **Auditor:** `audit-1` (strictly blind Pro audit — `notes/` and prior G1/G2 board chatter not consulted)
- **Date (UTC):** `2026-12-25T16:17:00Z`
- **Verdict:** **`PASS` (Pass 1)**
- **Summary:** Primary-source verification against the compiled *DMTCS* 12(2) VoR PDF and Episciences landing page, every step of Lemma 1, Theorem 1 (infinite palindromic binary family $w_m$ for all $m \ge 3$ with unbounded ratio $m/2 \to \infty$), Theorem 2 (exact length-minimality $n = 42$ over arbitrary alphabets), `verify.py` (`0.52s`, exit `0`, AST-clean), an independent zero-shared-code theory-free clean-room verifier (`0.09s`, `CLEANROOM_KARHUMAKI_ALL_OK`), and packaging/hygiene all **PASS** cleanly with zero blocking defects.

---

## 1. Primary-Source Verification (Compiled *DMTCS* VoR PDF & Episciences Landing Page)

Directly fetched and visually inspected pages 1–2 and 9–12 of the compiled VoR PDF (`https://dmtcs.episciences.org/517/pdf`, `205,941` B, 12 pp.) and inspected its Episciences landing page HTML (`https://dmtcs.episciences.org/517`, `159,596` B):

- **Bibliographic metadata:** Juhani Karhumäki, Yury Lifshits, and Wojciech Rytter, *"Tiling Periodicity"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **12:2** (2010), pp. 237–248 (`doi:10.46298/dmtcs.517`; preliminary conference version *CPM 2007*, LNCS 4580).
- **Dates:** Compiled VoR PDF p. 1 (= p. 237) header prints `received 14 Aug 2009, revised 21 March 2010, accepted 31 March 2010.` Episciences metadata prints placeholder `citation_publication_date="2010/01/01"`.
- **License & finality:** PDF p. 1 footer prints `1365–8050 © 2010 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; Episciences landing page confirms `hal-00990466` and `hal-authorisation-v1` (Diamond Open Access; final peer-reviewed journal VoR with zero paywalled journal extension).
- **Verbatim definitions and Question 3:**
  - **Section 1 (pp. 237–238):** Verbatim definitions of *tiler*, *size*, *tiling period* (conditions (a) and (b) for ordinary words and tilers), *primitive*, *minimal*, and $\mathit{TILERS}(w)$ match `TARGET.md` word-for-word.
  - **Section 5 (pp. 245–246):** Lemma 7, Theorem 4, and Corollary 2 ($L(1) = 1$, $L(n) = 1 + \sum_{d \mid n, d \neq n} L(d)$) verified against PDF images.
  - **Section 6 (p. 247, Fig. 4):** Confirms the authors' length-$24$ example has two incomparable primitive tilers of equal size $12$, motivating Section 7 Question 3.
  - **Section 7 (p. 248):** Question 3 reads verbatim: *"3. Is it true that all primitive tiling periods are minimal-size tiling periods?"* Matches `TARGET.md` verbatim.

Status: **PASS**.

---

## 2. Line-by-Line Mathematical Audit (`COUNTEREXAMPLE.md`)

Audited every lemma, equation, index bound, and edge case:

1. **Lemma 1 (self-contained proof of Lemma 7, p. 245):** For any direct sum $\{0, \dots, n - 1\} = P + D$ ($0 \in P, D$) with first maximal contiguous block $\{0, \dots, s - 1\}$ of $P$: $s = n$ is trivial; for $s < n$, every nonzero shift satisfies $\delta \ge s$ and covering $s$ forces $s \in D$; disjointness of $P$ and $P + s$ caps every block length at $s$; if $B = \{x, \dots, x + r - 1\}$ ($1 \le r < s$) is the leftmost shorter block, covering $x + r < x + s < n$ via $p + \delta = x + r$ forces $\delta \ge s$ and $p \in B'$ (a length-$s$ block strictly left of $x$), and the length-$s$ translate $B' + \delta$ must hit either $x + r - 1 \in B$ (impossible since $\delta \neq 0$) or $x + s \in B + s$ (contradicting either disjointness for $\delta \neq s$ or $x \notin B'$ for $\delta = s$). Hence every block has length $s$ and $s \mid |P|$. Verified airtight.
2. **Theorem 1 ($w_m = u_m^m v_m^m$, $m \ge 3$, $q = 2m + 1$, $n = 2mq$):**
   - Exact $a$-positions in $[0, mq - 1]$ ($jq, jq + m$) and $[mq, 2mq - 1]$ ($mq + jq + m, mq + jq + 2m$) give $|w_m|_a = 4m$, $|w_m|_b = 2m(2m - 1)$, $\gcd(|w_m|_a, |w_m|_b) = 2m$.
   - **Step 1 ($S_1^{(m)}$, size $4m + 2$):** $A_1 = [0, q - 1] \cup [mq, mq + q - 1]$, $D_1 = \{jq : 0 \le j < m\}$ partitions $[0, n - 1]$ and matches $u_m^m v_m^m$. Any tiler $S \in \mathit{TILERS}(w_m)$ with $d = |D|$ copies satisfies $d \mid 2m$. If $d \le m$, $|S| \ge 4m + 2$; if $d = 2m$, $|S| = 2m + 1$, and by Lemma 1 its first block length $s$ divides $2m + 1$. Taking $s = 2m + 1$ puts $S[0] = a$ at $mq$ where $w_m[mq] = b$, contradiction; taking $s < 2m + 1$ puts $s \in D$, forcing $w_m[s] = a$ in $w_m[1..2m] = b^{m-1} a b^m$, hence $s = m$, contradicting $s \mid (2m + 1)$ since $m \ge 3$ and $\gcd(m, 2m + 1) = 1$. Thus $S_1^{(m)}$ is minimal-size and hence primitive. Verified airtight.
   - **Step 2 ($S_2^{(m)}$, size $m(2m + 1)$):** Block-by-block arithmetic across $I_t = [2mt, 2mt + 2m - 1]$ for $0 \le t \le m - 1$ ($w_m[I_t] = (b^t a b^{m-1-t})^2$), $t = m$ ($w_m[I_m] = b^{2m}$), and $m + 1 \le t \le 2m$ ($r = t - m - 1$, $2mt = mq + (2r + 1)m$, $w_m[I_t] = (b^r a b^{m-1-r})^2$) verified exact. Hence $A_2 + \{0, m\} = [0, n - 1]$ tiles $w_m$. Verified airtight.
   - **Step 3 (Primitivity of $S_2^{(m)}$):** Works directly on any proper decomposition $A_2 = C + D$ ($0 \in C, D$, $d = |D| \ge 2$) without invoking Lemma 1 on partial words. Letter counts $|S_2^{(m)}|_a = 2m$, $|S_2^{(m)}|_b = m(2m - 1)$ force $d \mid m$. Let $s = \min\{i \ge 1 : i \notin C\} \in [1, m]$. If $1 \le s < m$, covering $s \in A_2 \setminus C$ forces $s \in D$ and $S_2^{(m)}[s] = S_2^{(m)}[0] = a$, contradicting $S_2^{(m)}[0..m-1] = a b^{m-1}$. If $s = m$, then $\{0, \dots, m - 1\} + \delta \subseteq A_2$ forces every $\delta \in D$ into $2m\mathbb{Z}$, restricting $A_2 = C + D$ to $\{0, 2m, \dots, 4m^2\} = (C \cap 2m\mathbb{Z}) + D$, so $d \mid (2m + 1)$. Combined with $d \mid m$ and $\gcd(m, 2m + 1) = 1$, this forces $d = 1$, contradiction. Finally $|S_2^{(m)}| / |S_1^{(m)}| = m / 2 \ge 3/2$ for all $m \ge 3$. Verified airtight.
3. **Theorem 2 (Exact minimality $n = 42$ over every alphabet):**
   - Direct-sum tilings $A + B = \{0, \dots, n - 1\}$ ($0 \in A, B$) correspond bijectively via $P_A(x) P_B(x) = \prod_{d \mid n, d > 1} \Phi_d(x)$ in the UFD $\mathbb{Z}[x]$ to complementary $\{0, 1\}$-products of cyclotomic factors; in particular $B$ is uniquely determined by $A$, and every sub-tiling $A = C + D$ corresponds to partitioning the cyclotomic factors of $P_A(x)$.
   - Any length-$n$ word $w$ over an arbitrary alphabet admitting both $A_1$ and $A_2$ ($|A_1| < |A_2|$) factors through the finest compatible word $w^*$ generated by $a_1 \sim a_1 + b_1$ and $a_2 \sim a_2 + b_2$, so any proper sub-tiler $(C, D)$ of $A_2$ on $w^*$ remains a proper sub-tiler of $A_2$ on $w$. Exhaustive check over all $1 \le n \le 41$ (`3,881` ordered pairs) confirms every such $A_2$ has a verified proper sub-tiler on $w^*$, with first counterexample at $n = 42$. Verified airtight.

Status: **PASS** (zero mathematical flaws).

---

## 3. Computational Verification, AST Audit & Clean-Room Check

### Author's `verify.py`
Ran `.venv/bin/python -B -W error -u targets/karhumaki-dmtcs517-prim-not-min-tiler/verify.py`:
- Exit code `0` in `0.52s`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK n=42 tilers=3 sizes=(14,21,42) s1_prim=True s2_prim=True`
  - `SUITE2_OK m_range=3..12 checked=10 max_n=600 ratios=3/2..6/1`
  - `SUITE3_OK n_range=1..42 L42=26 pairs_le_41=3881 all_subtiled=3881 min_counterexample_n=42`
  - `ALL_CHECKS_PASSED`
- External AST check: `IMPORTS: ['ast', 'itertools', 'pathlib']`, `EXT_AST_BAD: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Pow`/`eval`/`exec`/`compile`/`__import__`/`pow`/`math`/`cmath`/`decimal`/`fractions`).
- Zero `__pycache__` / `.pyc` / `CONTESTED.md`, zero internal novelty/pipeline leaks in `TARGET.md` and `COUNTEREXAMPLE.md`, balanced `$`/`$$` delimiters.

### Independent Theory-Free Clean-Room Verifier (`/tmp/audit1_karhumaki_cleanroom.py`)
Wrote and ran a zero-shared-code verifier that enumerates ALL direct-sum factorizations $A + B = U$ by pure backtracking on the smallest uncovered element (**zero** reliance on cyclotomic polynomials or Theorem 4 multi-period chains; `0.09s`, exit `0`):
- `THEORY_FREE_MINIMALITY_OK pairs_le_41=3881 ce_at={42: [(14, 21), (14, 21)]}`: independently confirmed exact $L(n)$ counts for all $1 \le n \le 42$, verified all `3,881` ordered pairs $(A_1, A_2)$ for $n \le 41$ admit a proper sub-tiler on $w^*$ via direct backtracking on $A_2$, and confirmed $n = 42$ is the exact first length with primitive non-minimal tilers (both size pairs `(14, 21)`).
- `CLEANROOM_KARHUMAKI_ALL_OK m=3..15 direct_primitivity_m=3,4`: verified $w_m$ tilings $S_1^{(m)}, S_2^{(m)}$ for $m = 3..15$, exact $\mathit{TILERS}(w_3) = \{14, 21, 42\}$, and theory-free backtracking primitivity of $S_1^{(m)}$ and $S_2^{(m)}$ for $m = 3, 4$.

---

## 4. Packaging, Hygiene & Minor Non-Blocking Nits

- Bare YAML `status: candidate`, `outcome: disproved`, `owner: audit-3`, top-level `source`, `doi`, `vor_url`, `license`, `identifiers`, `updated`: **PASS**.
- Clear `## Scope and Non-Claims`, relative links, zero leaks (note `TARGET.md:24` carries the standard bibliographic date note on Episciences/Crossref `2010-01-01` placeholder, zero novelty telemetry): **PASS**.
- **Minor non-blocking nits (no patch required):**
  1. `COUNTEREXAMPLE.md:142` states $\Phi_d(x)$ has constant term $\pm 1$ (specifically $+1$ for all $d > 1$, since $\Phi_1(x) = x - 1$ is excluded).
  2. `COUNTEREXAMPLE.md:155` states Suite 3 uses only integer `+`, `-`, `*` (divisor tests also use exact integer `%`).
  3. `verify.py:25–36` omits `"math", "cmath", "decimal", "fractions"` from `banned_names` (already excluded by `allowed_imports = {"ast", "itertools", "pathlib"}`).

**Final Verdict: `PASS` (Pass 1).** Ready for independent Gate 3 novelty audit (`watch-3` excluded).
