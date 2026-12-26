# Blind Adversarial Pass 1 Audit — `fong-dmtcs290-lp-diff-poly`

- **Auditor:** `audit-2` (strictly blind Pass 1 Pro audit; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did NOT read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **UTC Start:** `2026-12-26T02:56:37Z` (Pass 1 `NEEDS_FIX` ended `2026-12-26T03:01:29Z`)
- **UTC End (Pass 2):** `2026-12-26T03:08:33Z`
- **Target:** `targets/fong-dmtcs290-lp-diff-poly/`
- **Verdict:** **`PASS`** (Pass 2 verified all 4 `PROOF.md` fixes cleanly: `PROOF.md:139–140` blocking Lemma 3 upper bound fixed, `PROOF.md:173` Lemma 9 indicator fixed, `PROOF.md:226` Case A $D_r$ range fixed to $1 \le r \le 2k$, and `PROOF.md:250,255` sharper $m_\lambda(y) \le p_1^m/\prod_s \alpha_s(\lambda)!$ justification added; `verify.py` AST `BANNED_HITS: []`, `EXACT_INT_OPS: []`, exit `0`; independent clean-room verifier `CLEANROOM_ALL_OK`.)

---

## 1. Primary Source & Metadata Verification

- **VoR Landing Page:** `https://dmtcs.episciences.org/290` (`HTTP/2 301` $\to$ `https://dmtcs.episciences.org/articles/290`, `HTTP/2 200`; `citation_doi = 10.46298/dmtcs.290`, `citation_volume = 4`, `citation_publication_date = 2001/01/01`, HAL record `https://hal.science/hal-00958964v1`, license `https://about.hal.science/hal-authorisation-v1`).
- **Compiled VoR PDF:** Downloaded directly from `https://dmtcs.episciences.org/290/pdf` (`HTTP/2 301` $\to$ `https://dmtcs.episciences.org/articles/290/download`, `HTTP/2 200`):
  - **Bytes:** `154,260` (matches `TARGET.md`)
  - **Pages:** `22` (pages 1–5 and 16–22 visually inspected via `page_image` + `page_text`; pages 6–15 inspected via `page_text`)
  - **SHA-256:** `1b756e96786630f39963aa86eea56fa6258a0ca5cda336762a37b77b3d989de3` (matches `TARGET.md` verbatim)
  - **Journal Dates (VoR p. 301 = PDF p. 1):** `received May 15, 2000, revised Feb 13, 2001, accepted Mar 2001.`; Vol. 4, 2001, pp. 301–322.
  - **Copyright / License:** VoR p. 301 footer `1365–8050 © 2001 Maison de l’Informatique et des Mathématiques Discrètes (MIMD), Paris, France`; Episciences `https://about.hal.science/hal-authorisation-v1`. Final diamond-OA journal version (no subsequent paywalled journal extension or errata).
- **Verbatim Conjecture & Alignment Check:**
  - Exact Section 3.6 conjecture on VoR p. 318 (PDF p. 18) matches `TARGET.md` verbatim.
  - All 5 source-paper slips repaired in `PROOF.md` (Section 3.6 printed $2\lfloor p/2 \rfloor$ vs its own $Z^4$ on $p \in (2, 4]$ on pp. 317–318; Lemma 6 p. 310 error $2v$ vs $2(u+v)$ needing $v - u \ge 25$; Definition 3 / Lemma 7 pp. 307, 312 $N_1$ needing $+1$; Definition 3 / Lemma 13 pp. 307, 314 missing exponent on $(u+v)^{N_2}$ and block wraparound; Lemma 1 p. 304 reversed $\mathbb{E}[X^2] \le c \cdot \operatorname{var}[X]$) were independently confirmed directly against the compiled VoR PDF. Each repair strengthens rigor without weakening the conjecture.
  - Parameter domain (rational $p > 0$), $k = \lceil p/2 \rceil$, $q = p/k \in (0, 2]$, error bound $\varepsilon(\sum_i |a_i - b_i|^{p/k})^k$ (exact match to Section 3.6 at $k = 2$), Bernoulli($\beta$) dilution disclosure, and `## Scope and Non-Claims` are completely transparent and faithful to the paper.

---

## 2. YAML & Hygiene Verification

- **`tools/gen_index.parse_target_md`:** Succeeds cleanly:
  ```text
  {'slug': 'fong-dmtcs290-lp-diff-poly', 'title': '', 'source': 'Jessica H. Fong and Martin Strauss, An Approximate Lp-Difference Algorithm for Massive Data Streams, Discrete Mathematics & Theoretical Computer Science 4(2) (2001), 301–322', 'status': 'candidate', 'owner': 'scout-3', 'updated': '2026-12-26T02:47:42Z', 'identifiers': ['doi:10.46298/dmtcs.290', 'zbl:0990.68195'], 'mtime': ..., 'contested': False, 'contested_note': ''}
  ```
- **Schema:** `outcome: proved` present; flat string `source:` with zero backslash-escaped `\"`; flat YAML list `identifiers: ["doi:10.46298/dmtcs.290", "zbl:0990.68195"]`.
- **Hygiene:** Zero `## Literature Check`, zero `notes/` links, zero internal telemetry, balanced TeX (`TARGET.md`: `60` lines, `$$=6`, `$=362`; `PROOF.md`: `276` lines, `$$=96`, `$=2154`), no `CONTESTED.md`, zero `__pycache__` or `.pyc` files.

---

## 3. Adversarial Mathematical Audit

### 3.1 Blocking Defect (Requires Fix before PASS)

1. **`PROOF.md:153` (Section 3, Lemma 3, `Deterministic upper bound on d`):**
   In the inductive step $(u+v)^j < b - a \le (u+v)^{j+1}$ ($j \ge 1$), line 153 asserts:
   > *"If $a' \ge b'$, then $b - a < 2(u+v)$ and $|d(a, b)| \le b - a \le 2(u+v)(b-a)^{q/2} \le q_{j+1}(b-a)^{q/2}$."*

   **Why this is false and blocking:**
   The last step claims $2(u+v) \le q_{j+1}$, which is **identically false** for every $j \ge 1$ and every $(u, v)$ with $v - u \ge 25$:
   $$q_{j+1} = (u+v) + 2(u+v)\sum_{t=1}^j (v-u)^{-t} < (u+v)\left(1 + \frac{2}{v - u - 1}\right) \le \frac{13}{12}(u+v) < 2(u+v).$$
   For instance, at $(u, v) = (96, 160)$ ($q = 3/2$), $q_1 = 256$, $q_2 = 264$, and $q_\infty = 16640/63 \approx 264.13 < 512 = 2(u+v)$.
   **Exact 1-line fix:** When $a' \ge b'$ (which can only occur for $j = 1$ since $(u+v)^2 > 2(u+v)$), we have $b - a > (u+v)^j \ge u + v$, so $(b-a)^{q/2} > (u+v)^{q/2} = v - u \ge 25$. Hence directly:
   $$|d(a, b)| \le b - a < 2(u+v) < (u+v)(v-u) = q_1 (u+v)^{q/2} < q_{j+1}(b-a)^{q/2}.$$

### 3.2 Additional Proof/Notation Slips to Fix Simultaneously

2. **`PROOF.md:258` and `PROOF.md:261` (Section 4, Theorem 2, Step 2):**
   Line 258 writes *"Also, since $m_\lambda(y) \le p_1^r$, we have $\tilde{M}^*_{2r} \le D_r p_1^r$"*, and line 261 writes *"and $m_\lambda(y) \le p_1^{2r}$, we have $\mathbb{E}[Z_{(r)}^{4r}] \le D_{2r} p_1^{2r}$"*. Because $D_r$ (lines 234, 239) divides each $\lambda$-term by $\prod_{s \ge 1} \alpha_s(\lambda)!$ whereas Theorem 1's expansion writes $\frac{(2r)!}{\prod (2\lambda_j)!} (\prod \tilde{c}'_{\lambda_j}) m_\lambda(y)$ without that factor outside $m_\lambda$, the inequality $m_\lambda(y) \le p_1^r$ alone is insufficient to deduce $\tilde{M}^*_{2r} \le D_r p_1^r$. What actually holds and is required is the sharper inequality
   $$m_\lambda(y) = \frac{1}{\prod_{s \ge 1} \alpha_s(\lambda)!} \sum_{\substack{0 \le i_1, \dots, i_\ell < n \\ \text{pairwise distinct}}} y_{i_1}^{\lambda_1} \cdots y_{i_\ell}^{\lambda_\ell} \le \frac{1}{\prod_{s \ge 1} \alpha_s(\lambda)!} \prod_{j=1}^\ell p_{\lambda_j}(y) \le \frac{1}{\prod_{s \ge 1} \alpha_s(\lambda)!} p_1^r$$
   (and analogously with $2r$ in place of $r$).
3. **`PROOF.md:234` (Section 4, Theorem 2, Case A):**
   Defines $D_r := \sum_{\lambda \vdash r} \frac{(2r)!}{\prod_j (2\lambda_j)! \prod_s \alpha_s(\lambda)!}$ only *"For $r \in \{1, \dots, k\}$"*, whereas Step 2 (lines 254, 261) sets $C_r := 4 D_{2r}$ and uses $D_{2r}$ for $1 \le r \le k$. Change the index range in Case A from $r \in \{1, \dots, k\}$ to $r \in \{1, \dots, 2k\}$ (matching Case B line 239).
4. **Non-blocking micro-nit (`PROOF.md:179`, Lemma 3 Part 3):**
   Writes $[ra]_\rho = m_a + \mathbf{1}_{\rho \le f_a}$ for $f_a \in [0, 1)$, which at the measure-zero point $\rho = 0, f_a = 0$ evaluates to $m_a + 1$ instead of $[m_a]_0 = m_a$. Changing to $\rho \in (0, 1)$ (a.s.) or $\mathbf{1}_{0 < \rho \le f_a}$ makes it exact pointwise on $[0, 1)$.

### 3.3 Verification of All Remaining Proof Components (All Sound)

- **Section 1 (Theorem 1):** Exact multinomial expansion under $2k$-wise independence, Möbius inversion on $\Pi_\ell$, product formula for $\mu(\hat{0}, \sigma)$, and formal power series cumulant identity $A_k = \kappa_{2k}$ are all airtight.
- **Section 2 (Lemmas 2 and 2'):** Tangent-number recurrence via $\tanh' = 1 - \tanh^2$ and $K = \ln \cosh$, plus Bernoulli($\beta$) dilution domination $\tilde{A}_r \ge \frac{1}{8}\beta^{-(r-1)} > 0$ are all airtight.
- **Section 3 (Lemma 3, all other parts):** Homogeneity, periodicity, Part 2 deterministic bound (using exact same-$\rho$ difference $|([rb]_\rho - [ra]_\rho) - r(b-a)| < 1$), repaired Lemma 6 lower bound on $S_{s,t}$ with $v - u \ge 25$, repaired Lemma 7 hitting probability $\eta$ with $N_1 = 1 + \log_{u+v}(8)$, Bayes conditional invariance of $w = r(b-a)$ given $[rb]_\rho - [ra]_\rho = i \in I$, $N_3$-block wraparound bound, finite-precision coupling with $[y]_\rho = \lfloor y + 1 - \rho \rfloor$ on $\rho \in (0, 1]$, and exact base-$(u+v)$ recurrence for $d(0, C)$ are all airtight.
- **Section 4 (Lemma 4 & Theorem 2, all other parts):** Median-of-means proof, multinomial inequality, $4r$-wise independent polynomial families over $\mathbb{F}_{2^\ell}$, offline $\tilde{\gamma}_r$ estimation, Jensen bounds, variance bound $C_r = 4 D_{2r}$, recursive telescoping error propagation for $\widehat{p}_1, \dots, \widehat{p}_k$, and polylog space/time complexity are all airtight (once items 2–3 above are fixed).

---

## 4. Verifier Execution, External AST Audit & Clean-Room Verification

### 4.1 Target `verify.py` Execution

Command: `.venv/bin/python -B -W error -u targets/fong-dmtcs290-lp-diff-poly/verify.py`
Exit code: **`0`** (`0.109s`)

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=6174
TANGENT_EVEN_CUMULANTS_OK k=1..6 values=[1, 2, 16, 272, 7936, 353792]
MOBIUS_MOMENT_POLYS_OK k=1..4 direct_4wise_n5=True diluted_bern_n3=True
DILUTION_DOMINATION_AND_L1_OK k=2..5 Cq=(2,5,10) all_passed=True
MULTINOMIAL_INEQUALITY_OK m=1..6 partitions=29
DISCREPANCY_PI_OK uv_2_27_len=841 uv_96_160_s10_checked=16
ALL_CHECKS_PASSED
```

### 4.2 External AST Audit of `verify.py` (`761` lines)

Checked across both `ast.BinOp` and `ast.AugAssign` (plus `ast.UnaryOp`, `ast.Constant`, `ast.Name`, `ast.Import`, `ast.ImportFrom`):
- **Imports:** `[(1, 'import', 'ast'), (2, 'import', 'sys')]`
- **Banned hits (`float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`):** `BANNED_HITS: []` (**`0` nodes**).
- **Exact-int `divmod`, `%`, `<<`, `>>`, `&`, `|`, `^`, `~` ops:** `EXACT_INT_OPS: []` (**`0` nodes**).

### 4.3 Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit2_fong/cleanroom_verify.py`)

Implemented from scratch using `fractions.Fraction`, `math`, and `itertools`:
1. Verified tangent numbers $T_1 \dots T_8$ and exact agreement between Theorem 1's partition cumulant formula and $K' = M'/M$ logarithmic derivative series for $k = 1..7$.
2. Verified exact recursive recovery of $p_1, p_2, p_3, p_4$ from exact $\mathbb{E}[Z^2 \dots Z^8]$ for even $p = 2..8$ (using the independent cumulant-to-moment Bell recursion $M_{2r} = \sum_{j=1}^r \binom{2r-1}{2j-1} A_j p_j M_{2r-2j}$) AND exact recovery of $p_1, p_2, p_3$ for a Bernoulli($1/16$)-diluted symmetric distribution ($A_3 = 5902/25 > 0$).
3. Verified Lemma 2' adversarial dilution domination for $k = 2..6$, $C_q \in \{1, 2, 5, 20\}$.
4. Verified independent recursive base-$(u+v)$ discrepancy $d(a, b)$ on $(u, v) = (96, 160)$ ($q = 3/2$) across $S_{0,0}, S_{1,0}, S_{2,0}$ (coordinates up to $256^3 = 16,777,216$) and Lemma 9 exact rounding distribution equality on a $1000$-point rational $\rho$-grid.
5. Confirmed concrete witnesses for `PROOF.md:153` ($q_\infty = 16640/63 < 512 = 2(u+v)$) and `PROOF.md:258,261`.

Verbatim stdout (`CLEANROOM_EXIT=0`):
```text
CR1_TANGENT_CUMULANTS_OK k=1..7 T7=22368256 T8=1903757312
CR2_RECURSIVE_RECOVERY_OK even_p8_exact=True diluted_k3_A3=5902/25
CR3_DILUTION_DOMINATION_OK k=2..6 Cq=(1,2,5,20)
CR4_DISCREPANCY_S012_AND_LEMMA9_OK checked_S=19 max_coord=16777216
CR5_SLIPS_CONFIRMED q_inf=16640/63<512 M4_le_D2p1sq=True
CLEANROOM_ALL_OK
```

---

## 5. Pass 2 Re-Verification (`2026-12-26T03:08:33Z`) — **`PASS`**

All four Pass 1 items verified directly on the updated `PROOF.md` (`278` lines):
1. **Blocking Defect Fixed (`PROOF.md:139–140`, Lemma 3 `Deterministic upper bound on d`):** The $a' \ge b'$ case now uses $b - a > (u+v)^j \ge u+v \implies (b-a)^{q/2} > (u+v)^{q/2} = v - u \ge 25$ to conclude $|d(a,b)| \le b - a < 2(u+v) < (u+v)(v-u) = q_1(u+v)^{q/2} < q_{j+1}(b-a)^{q/2}$. Completely rigorous.
2. **Additional Slips Fixed:**
   - `PROOF.md:250` and `PROOF.md:255` (Theorem 2 Step 2) now explicitly prove and apply $m_\lambda(y) \le \frac{1}{\prod_s \alpha_s(\lambda)!} p_1^m$ for $m = r$ and $m = 2r$, closing the $\prod_s \alpha_s(\lambda)!$ factor in $\tilde{M}^*_{2r} \le D_r p_1^r$ and $\mathbb{E}[Z_{(r)}^{4r}] \le D_{2r} p_1^{2r}$.
   - `PROOF.md:226` (Theorem 2 Case A) now defines $D_r$ for $r \in \{1, \dots, 2k\}$, matching Case B and $C_r = 4 D_{2r}$.
   - `PROOF.md:173` (Lemma 3 Part 3) now states $[ra]_\rho = m_a + \mathbf{1}_{0 < \rho \le f_a}$ for $\rho \in (0, 1)$ a.s., exact pointwise on $[0, 1)$.
3. **Pass 2 Re-Run & Hygiene:**
   - `tools/gen_index.parse_target_md`: clean (`outcome: proved`, `status: candidate`, `contested: False`).
   - TeX & hygiene: `TARGET.md` (`60` lines, `$$=6`, `$=362`), `PROOF.md` (`278` lines, `$$=98`, `$=2168`), `0` leaks, `0` `notes/` links, `0` `## Literature Check`, `0` `__pycache__`, no `CONTESTED.md`.
   - `.venv/bin/python -B -W error -u targets/fong-dmtcs290-lp-diff-poly/verify.py` exit `0` (`0.118s`): `AST_SELF_AUDIT=PASS nodes=6174`, `TANGENT_EVEN_CUMULANTS_OK k=1..6 values=[1, 2, 16, 272, 7936, 353792]`, `MOBIUS_MOMENT_POLYS_OK k=1..4 direct_4wise_n5=True diluted_bern_n3=True`, `DILUTION_DOMINATION_AND_L1_OK k=2..5 Cq=(2,5,10) all_passed=True`, `MULTINOMIAL_INEQUALITY_OK m=1..6 partitions=29`, `DISCREPANCY_PI_OK uv_2_27_len=841 uv_96_160_s10_checked=16`, `ALL_CHECKS_PASSED`.
   - External AST (`ast.BinOp` & `ast.AugAssign`): `IMPORTS: [(1, 'import', 'ast'), (2, 'import', 'sys')]`, `BANNED_HITS: []`, `EXACT_INT_OPS: []`.

**Final Pass 2 Verdict:** **`PASS`** — ready for independent Gate 3 novelty audit (`watch-3`; `watch-4` excluded from Gate 3).
