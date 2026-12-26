# Gate 1 Independent Check — `fong-dmtcs290-lp-diff-poly`

**Reviewer:** `check-1`
**UTC:** `2026-12-26T02:51:32Z`
**Verdict:** **`PASS`** *(0 blocking defects; 2 tiny non-blocking polish items in `PROOF.md:144, 183, 199`)*

## 1. Layout, Dedup, Hygiene, and Primary Source

- **Layout:** `TARGET.md` (60 lines), `PROOF.md` (276 lines), `verify.py` (761 lines), `notes/novelty-scout-3.md` present; `CONTESTED.md` absent; `0` `__pycache__` / `*.pyc`.
- **Dedup:** `ls targets/` and `grep INDEX.md RESULTS.md` show only this target's own row (`INDEX.md:1213`).
- **YAML / prose hygiene:** `tools/gen_index.parse_target_md` succeeds (`status: candidate`, `owner: scout-3`, `outcome: proved`, flat `source:` string with `FM_ESCAPED_QUOTE: False`, flat `identifiers:` list `['doi:10.46298/dmtcs.290', 'zbl:0990.68195']`, `vor_url: "https://dmtcs.episciences.org/290"`, `license: "HAL authorisation v1 (Episciences landing page); © 2001 Maison de l'Informatique et des Mathématiques Discrètes (MIMD), Paris, France"`, `## Scope and Non-Claims` present). Balanced delimiters: `TARGET.md` (`dd=6`, `single_d=362`), `PROOF.md` (`dd=96`, `single_d=2146`); `leaks=[]`.
- **Primary VoR PDF verified:** `https://dmtcs.episciences.org/290/pdf` (`HTTP 200`, `154,260` B, `22` pp., SHA-256 `1b756e96786630f39963aa86eea56fa6258a0ca5cda336762a37b77b3d989de3` — exact match to `TARGET.md` and `notes/novelty-scout-3.md`). Visually verified `page_image` of PDF p. 18 (= p. 318) and `page_text` of pp. 1–22: Section 3.6 conjecture verbatim, printed $2\lfloor p/2 \rfloor$ vs. $2\lceil p/2 \rceil$, five repaired technical slips (Lemma 6 $v-u \ge 17$, Definition 3 $N_1$ and $N_3$, Lemma 1 reversed hypothesis, $f_i(0)=0$), header dates (`received May 15, 2000, revised Feb 13, 2001, accepted Mar 2001`), and license all match `TARGET.md` and `PROOF.md`.

## 2. Independent Proof Audit (`PROOF.md`)

- **Section 1 (Theorem 1):** $2k$-wise independence of $\{\sigma_i\}$ and $\{X_i\}$, even-multiplicity tuple counting, Möbius inversion on $\Pi_\ell$ with $\mu(\hat{0}, \sigma) = \prod_{B \in \sigma}(-1)^{|B|-1}(|B|-1)!$, weighted-homogeneity of $Q_k$ (zero $p_k$ term, every monomial degree $\ge 2$ in $\{p_1, \dots, p_{k-1}\}$), and formal-power-series identification $A_k = \kappa_{2k}$ all verified airtight.
- **Section 2 (Lemmas 2 & 2'):** Even integers $p = 2k$ ($c'_r = 1$) give $A_k = [t^{2k}/(2k)!] \ln\cosh(t) = (-1)^{k-1} T_k \neq 0$ via $H'(t) = 1 - H(t)^2$. Non-even rational $p > 2$ ($k \ge 2$) with dyadic Bernoulli($\beta$) dilution yields $\tilde{c}'_r \ge 1$ and $\tilde{A}_r \ge \frac{1}{8}\beta^{-(r-1)} > 0$ for all $2 \le r \le k$ (dominating all $\ell(\lambda) \ge 2$ partitions via $p(r) \le 2^{r-1} < 2^r$). Verified airtight.
- **Section 3 (Lemma 3):** Power-of-2 $(u, v)$ initialization ($u \ge 2$, $v - u \ge 25$, $(u+v)^{q/2} = v-u$), zero-centering/additivity, homogeneity/periodicity (incl. endpoint $b = (x+1)N_3$), upper bound $c_2 = 3u + 3v$, repaired Lemma 6 lower bound $\tilde{q}_s \ge \frac{1}{2}$ on $S_{s,t}$ (both $u \le v/2$ and $u > v/2$), repaired Lemma 7 probability $\eta$ (incl. $(u+v)^s > 8$ and $(u+v)^{s+1} < 3M(u+v)^{N_2} \le N_3$), Lemma 9 distribution invariance, $N_3$-block wraparound bound $i/N_3$, fixed-point coupling $(\hat{s}, \hat{r}, \phi, \hat{\rho})$ (incl. $\hat{\rho} = 0$, $[y]_\rho = \lfloor y + 1 - \rho \rfloor$, and $\phi/r^{-q/2} \in [1-4\zeta, 1+4\zeta]$), and base-$(u+v)$ $d(0, C)$ recurrence verified.
- **Section 4 (Lemma 4 & Theorem 2):** Median-of-means Chebyshev + binomial tail bound (`(7/64)^{T/2} < 8^{-T/2}`), power-sum monotonicity, multinomial inequality, Case A ($q = 2$) and Case B ($q \in (0, 2)$) bounds (incl. $D_r \le D_k$, $\mathbb{E}[U_r^2] \le 4 C_q^{4r} \mu_r^2$ via $\eta^{2 - 2r} \ge 1$, $\tilde{\theta}_r \in [\frac{1}{2}, 2 C_q^{2r}]$, Step 2 variance bound $C_r = 4 D_{2r}$, Step 3 recursive telescoping error bound $\le \frac{1}{2}\varepsilon_r p_1^r$, Step 4 polylog space/time) all verified airtight.

## 3. Clean-Room Verifier and Finder `verify.py` Audit

- **Clean-room script:** `scratch/check_fong01.py` (zero floats/div/mod/pow/shifts/bitwise; tests $D_r \le D_k$ for $1 \le r \le k \le 6$, Theorem 1 FPS vs. partition formula for $k = 1..5$ with distinct non-unit $c_r$, Lemma 2 $T_1..T_6$, Lemma 4 exact binomial tail for odd $T = 1..19$, Lemma 6/7 margins for $q/2 \in \{1/4, 1/3, 1/2, 2/3, 3/4, 4/5\}$, brute-force $\pi^{(2)}$ for $(u, v) = (2, 27)$ over $S_{1,0}$, and Step 3 rational inequalities for $k = 1..6$). Exit `0`, verbatim stdout:
  `FONG01_CLEANROOM_OK dr_le_dk=OK fps_k=1..5 T1..6=OK l4_tail=1..19 l6_l7_6q=OK s10_min=624 step3_k=1..6`
- **Finder's `verify.py`:** Read in full (761 lines).
  - External strict AST audit: `AST_IMPORTS: ['ast', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero `float`/`complex`/`Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod`/`/`/`//`/`%`/`**`/`<<`/`>>`/`&`/`|`/`^`).
  - Execution: `.venv/bin/python -B -W error -u targets/fong-dmtcs290-lp-diff-poly/verify.py` -> exit `0`, verbatim stdout:
    `AST_SELF_AUDIT=PASS nodes=6174` / `TANGENT_EVEN_CUMULANTS_OK k=1..6 values=[1, 2, 16, 272, 7936, 353792]` / `MOBIUS_MOMENT_POLYS_OK k=1..4 direct_4wise_n5=True diluted_bern_n3=True` / `DILUTION_DOMINATION_AND_L1_OK k=2..5 Cq=(2,5,10) all_passed=True` / `MULTINOMIAL_INEQUALITY_OK m=1..6 partitions=29` / `DISCREPANCY_PI_OK uv_2_27_len=841 uv_96_160_s10_checked=16` / `ALL_CHECKS_PASSED`.

## 4. Minor Non-Blocking Polish Items & G2 Residuals

- **`PROOF.md:144`:** Writes $\hat{r} \ge r - \zeta/(2M) \ge 215$ (actually $|\hat{r} - r| \le \zeta/M$ per `:191`; still $216 - 1/8 > 215$, valid).
- **`PROOF.md:144, 183, 199`:** Uses $8(u+v) \ge 216$ and $u+v \ge 27$ (since $u \ge 2$ and $v - u \ge 25$, actually $u + v \ge 29$ and $8(u+v) \ge 232$; both inequalities remain strictly true).
- **G2 / Residuals:** `watch-4` is already assigned Gate 2 (no re-wake needed). `notes/novelty-scout-3.md` flags `S2` (STACS 2000 *LNCS* 1770 + DMTCS 2001 citers), `HAL` `hal-00958964`, `OpenAlex` cooldown (`~04:40Z`), `arXiv API` `429`, and `DBLP`/`ECCC`/MSN/GS.
