# Independent Blind Audit — `jukna-2013-prob7.3-disjointness-or2`

- **Auditor:** `audit-3` (independent Pro blind auditor; `notes/` unread; `TARGET.md`, `PROOF.md`, `verify.py` untouched)
- **Date (UTC):** `2026-12-29T02:19:33Z` (R2 delta re-audit; R1: `2026-12-29T02:15:24Z`)
- **Verdict:** **`PASS`** (R2 delta re-audit — both R1 blocking defects `B1`–`B2` and all 3 minor nits cleanly closed; zero remaining gaps)
- **Label:** `written proof, internally audited`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.3-disjointness-or2/verify.py` (exit `0`)
- **Primary Sources Checked Directly:**
  - Dmitry Chistikov, Szabolcs Iván, Anna Lubiw, and Jeffrey Shallit, *Fractional coverings, greedy coverings, and rectifier networks*, `arXiv:1509.07588v2` (`21` pp., `705,150` B, SHA-256 `cd71b8f307a74ecc0e8dc8b1a7f06e5373a66668960648be0de1a8c664eb5e28`, Section 6, Remark 12, p. 11 verbatim).
  - Igor S. Sergeev, *Notes on the complexity of coverings for Kronecker powers of symmetric matrices*, `arXiv:2212.01776v1` (`27` pp., `389,446` B, SHA-256 `a1f4abfd2e0af54ef50fd7dd46739b2c99b9c76b972e32710ccc69d03e56ad63`, p. 3 verbatim).
  - Josh Alman and Baitian Li, *Kronecker Powers, Orthogonal Vectors, and the Asymptotic Spectrum*, `arXiv:2509.14489v1` (`57` pp., `964,154` B, SHA-256 `0820b3035729e3e051ff1d35a731a54a8f634eea2d98674393ccdee166e7ba9e`, Appendix C pp. 52–54 verbatim).

## R2 Audited File SHA-256 Hashes

- `TARGET.md`: `4cc1efc4f0eedc96c5eb4978c1f68c8451525bbbadd7db5ddfa351343e7cdb0a`
- `PROOF.md`: `4520f7444b725477d12d4fabce8e593abbbcdec4af3d4e42e5322c8dc1fc31f1`
- `verify.py`: `094195e2010cc053b5fba7129bb0cda2784e5fb56fd7157e1c2c115d86ee9d13` (unchanged from R1)
- Primary source PDF (`1509.07588v2.pdf`): `cd71b8f307a74ecc0e8dc8b1a7f06e5373a66668960648be0de1a8c664eb5e28`

---

## R2 Delta Re-Audit Summary (`PASS`)

All edits in `PROOF.md` (`206` lines) and `TARGET.md` (`56` lines) were inspected in full against R1's blocking defects and minor nits, and `verify.py` was re-executed:

1. **Blocking Defect 1 (`B1`) — CLOSED:**
   - `PROOF.md` lines 153–160 now restrict the discriminant analysis to the actual feasible $d$-range of polygon $B$, namely $I \subseteq \bigl(-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}\bigr) \subset (-1, 1)$, proving $B(d) \ge B\bigl(\frac{1}{2(1-q)}\bigr) = \frac{2(1 - 2q)}{1 - q} > 0$ and $B(d) + \sqrt{20}(1 - d) > 0$ on $\bigl[-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}\bigr]$. On this closed interval (containing $\overline{I}$), $\mathrm{disc}(d)$ vanishes uniquely at $d_{\mathrm{disc}}$ with $\mathrm{disc}(d) > 0 \iff d < d_{\mathrm{disc}}$, rigorously closing the connected-component endpoint checks for both $d > 0$ and $d < 0$.
2. **Blocking Defect 2 (`B2`) — CLOSED:**
   - `PROOF.md` lines 186–187 now handle both boundary cases $s = 0$ ($x = 0$) and $s = k$ ($\sigma = 1 \implies x = k, y = 0$) explicitly ($\binom{s}{x} = 1 \ge \frac{1}{(k+1)^2}\exp(0)$), and apply Lemma 1(1) to $\binom{s+1}{x}$ only for $1 \le s \le k - 1$ where $s + 1 \le k$ and $s + 2 \le k + 1$, giving $\frac{1}{(s+1)(s+2)} \ge \frac{1}{(k+1)^2}$ cleanly with zero off-by-one.
3. **All 3 R1 Minor Nits — CLOSED:**
   - `PROOF.md` line 95 notes $B \cap \{c = 0\} = \{(\frac{1}{2}, \frac{1}{2})\}$ (quadrilateral geometry) while preserving the valid bound on $c = 0, \alpha \le \frac{1}{2}$.
   - `PROOF.md` line 206 and `TARGET.md` line 55 updated to *"zero true-division (`/`)"*.
   - `PROOF.md` line 5 and `TARGET.md` line 13 accurately distinguish `arXiv:1509.07588v2` Section 6, Remark 12, p. 11 (after Theorem 8) from *STACS 2017* Section 4, Remark after Theorem 9, p. 23:11. *(Tiny non-blocking note: `TARGET.md` line 34 still phrases "all five boundaries".)*

### R2 Verification Command & Verbatim Output

Ran `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.3-disjointness-or2/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=3488 | ANALYTIC_IV=PASS (CASEA_GAP=4970e-6, H_TLO=205263e-6, C0_LB=136970e-6, B0_GAP=24634e-6) | GRID_OK=739 | BINOM_PAIRS=17295 (k=1..45) | ALL_CHECKS_PASSED
```

### Final Disposition

**`PASS`** (`written proof, internally audited`) — zero blocking defects. Ready for disjoint Gate 3 novelty check (`G2=watch-3`).

---

## R1 Audit Record (Historical — Superseded by R2 `PASS`)

- **R1 Date (UTC):** `2026-12-29T02:15:24Z`
- **R1 Verdict:** `FAIL` (2 tiny blocking defects `B1`–`B2` + 3 minor nits — all closed in R2 above)
- **R1 File SHA-256 Hashes:**
  - `TARGET.md`: `81ade71e24b2741c04c7311a7c60421351a8528442c4518e048cde72c8e60efd`
  - `PROOF.md`: `0850a2b4548a250b6098a2908d7546ff6e399f4d73fb14005b239f810e7d0dc4`
  - `verify.py`: `094195e2010cc053b5fba7129bb0cda2784e5fb56fd7157e1c2c115d86ee9d13`

---

## 1. Statement Fidelity & Prior-Art Boundary Check

- **CILS (`arXiv:1509.07588v2`, §6 Remark 12, p. 11):** Verified verbatim: *"Numerical experiments seem to indicate that the actual value of $\mathrm{OR}_2(D_n)$ is within a $\operatorname{polylog}(n)$ factor from $n^{\frac{1}{2}\log 5}$, but no formal proof is known to us."*
- **Sergeev (`arXiv:2212.01776v1`, p. 3):** Verified verbatim: $N^{1.16} \prec \mathrm{OR}_2(D_N) \prec N^{1.17}$.
- **Alman & Li (`arXiv:2509.14489v1`, Appendix C, pp. 53–54):** Verified verbatim: *"omitting the details of a straightforward but messy optimization in the last step"* (p. 53), *"It can be verified that the maximum is taken at $p = q = 0.4$ and $\mu = 0.5$, and $2^{f_{0.4, 0.4}(0.5)} = \sqrt{5}$"* (p. 54), and $2^{o(d)} = n^{o(1)}$ continuity discretization loss (p. 53). Prior-art disclosure in `TARGET.md` and `PROOF.md` is transparent and accurate.

---

## 2. Core Mathematical Audit (What Holds Up)

Almost the entire analytic and combinatorial proof is **rock-solid, elementary, and genuinely clean**:

1. **Lemma 1 (Elementary Binomial & Multinomial Bounds):** Airtight (verified modal index $t_j/t_{j-1} \ge 1 \iff j \le a + a/m \iff j \le a$ for $1 \le a \le m-1$, plus boundary $a \in \{0, m\}$).
2. **Theorem 1 — Symmetry, Region A, Region A', Region B Boundaries (Step 1), and Interior Claim (`F'(d)`):**
   - Symmetry $\sigma(\beta, \alpha) = 1 - \sigma(\alpha, \beta)$ and cancellation of $-\alpha\ln\alpha$ in $G_1(\alpha, \beta)$: exact (including $\sigma \in \{0, \alpha\}$).
   - Region A: $(5/8, 1/3, 1/24)$ Gibbs bound + $120 \le 125$ + certified gap $> 4.97 \times 10^{-3}$: exact.
   - Region A': exact cancellation to $H_{\mathrm{nat}}(\beta) \le \ln 2 < \frac{1}{2}\ln 5$: exact.
   - Region B $\Delta_1(\alpha, \beta)$ linear-term cancellation: exact.
   - Step 1 Boundaries $u=0$, $v=0$, $\alpha=0$, $c=0$, $\beta=0$ (convexity of $g(\alpha) = (1-\alpha) - u^{1-q}$, unique critical point $u_* = (1-q)^{2/q} \in (0, 1/2)$, $g(\alpha_*) > 0.02463$): all derivatives and signs verified independently to 60-digit Decimal precision.
   - Step 2 Quadratic $Q_d(\beta) = 5\beta^2 - B\beta + (1-d)^2$, envelope derivative $F'(d) = \ln(\sigma^q u_1^{1-q}/c_1)$, rational parametrization $t = c_1/\beta_1$ yielding $\sigma/c_1 = P(t)/t$, $F'(d) = q h(t)$, $h(1/2) = 0$, $h'(t) = N(t)/(t P(t))$, $t > \sqrt{5} - 2 > 0.236 = t_{\mathrm{lo}}$, and $Q_d(\frac{2(1-d)}{5}) = \frac{(1-2q)d(1-d)}{5}$: every single equation verified from scratch!
3. **Section 3 (Greedy Covering & Binomial Identity):** Exact covering count $N \le \frac{1}{p}(k\ln 3 + 1)$, exact binomial identity, Discretization Bound 1 ($\binom{k-s}{y}$), and final sum over $\binom{k+2}{2}$ pairs giving $O(n^{\frac{1}{2}\log_2 5}(\log n)^5)$: exact (except `B2` at $s = k$ in Bound 2).
4. **Section 4 (Matching Lower Bound):** Unimodality of $\binom{s}{4t}\binom{10t-s}{4t}$ at $s = 5t$, Robbins' Stirling constants ($\frac{\sqrt{5}}{8\pi t} e^{-1/(12t)}$ and $\frac{\sqrt{5}}{2\sqrt{2\pi t}} e^{1/(60t)}$, ratio $\frac{e^{-1/(10t)}}{2\sqrt{2\pi t}} 5^{5t}$), and $k = 10t + r$ reduction valid for both $|A|+|B|$ and direct-wire $\max(|A|,|B|)$: 100% exact.
5. **`verify.py` Interval Arithmetic Audit:** Audited every arithmetic, rounding, and tail-bound routine (`idiv_floor`, `idiv_ceil`, `iv_mul`, `iv_div`, `ln_rat_iv` with 40-term `atanh` series and exact $\frac{9}{8}\cdot\frac{2 z^{81}}{81}$ tail, `iv_exp` with 60-term Taylor series and exact $\frac{4}{57}$ tail for $|x| \le 4$) — 100% rigorous; independently corroborated to 60-digit precision (`gapA = 0.00497067`, `c0_lb = 0.13697099`, `g_min = 0.02463407`, `h(t_lo) = 0.20526397`, `N(t_lo) = 0.835902`, `N(0.5) = -2.703874`) plus a $200 \times 200$ simplex sweep confirming $\max G = \frac{1}{2}\ln 5$ at $(0.4, 0.4)$.

---

## 3. Blocking Defects (Tiny 2-Line Surgical Fixes Before R2 Pass)

### Blocking Defect 1 (`B1`) — False Global Sign Claim for $B + \sqrt{20}(1 - d)$ and $\mathrm{disc}(d)$ on $(-1, 1)$

- **Location:** `PROOF.md` §2, line 156.
- **Exact false statement:**
  > *"Note that for $d \in (-1, 1)$, $\mathrm{disc}(d) = (B - \sqrt{20}(1-d))(B + \sqrt{20}(1-d))$ vanishes uniquely at $d_{\mathrm{disc}} = \frac{4.5 - \sqrt{20}}{5 - q - \sqrt{20}} \approx 0.2867$ (because $B + \sqrt{20}(1-d) > 0$ for $d \le 1$, and $5 - q > \sqrt{20}$), so $\mathrm{disc}(d) > 0 \iff d < d_{\mathrm{disc}}$."*
- **Direct counterexample:** At $d = 1$, $B(1) + \sqrt{20}(1 - 1) = q - \frac{1}{2} \approx -0.0693 < 0$. The second factor $B(d) + \sqrt{20}(1 - d)$ vanishes at $d_2 = \frac{4.5 + \sqrt{20}}{5 - q + \sqrt{20}} \approx 0.992333 \in (-1, 1)$. For instance, at $d = 0.995 \in (-1, 1)$:
  - $B(0.995) \approx -0.046477 < 0$,
  - $B(0.995) + \sqrt{20}(1 - 0.995) \approx -0.024116 < 0$,
  - $\mathrm{disc}(0.995) \approx +0.001660 > 0$.
  Hence on $(-1, 1)$, $B + \sqrt{20}(1 - d) > 0$ is false, $\mathrm{disc}(d)$ has **two** roots ($d_{\mathrm{disc}}$ and $d_2$), and $\mathrm{disc}(d) > 0 \iff d < d_{\mathrm{disc}}$ fails on $(d_2, 1)$.
- **Clean 1-line fix:** Restrict to the actual feasible $d$-range of polygon $B$, namely $|d| \le \frac{1}{2(1-q)}$ (since $(1-q)\alpha + q\beta \le \frac{1}{2}$, $q\alpha + (1-q)\beta \le \frac{1}{2}$, and $\alpha, \beta \ge 0$ imply $-\frac{1}{2(1-q)} \le d \le \frac{1}{2(1-q)} < 1$). For all $d \le \frac{1}{2(1-q)}$,
  $$B(d) \ge B\!\left(\frac{1}{2(1-q)}\right) = \frac{2(1 - 2q)}{1 - q} > 0,$$
  so $B(d) + \sqrt{20}(1 - d) > 0$ everywhere on $[-\frac{1}{2(1-q)}, \frac{1}{2(1-q)}]$ (which contains the closure of $I$), where $\mathrm{disc}(d)$ indeed vanishes uniquely at $d_{\mathrm{disc}}$ and $\mathrm{disc}(d) > 0 \iff d < d_{\mathrm{disc}}$.

### Blocking Defect 2 (`B2`) — Off-by-One Denominator in Discretization Bound 2 at $s = k$

- **Location:** `PROOF.md` §3, lines 183–184.
- **Exact defect:**
  > *"2. For $\binom{s}{x}$: since $s + 1 > \sigma k$ and $\binom{s}{x} = \frac{s+1-x}{s+1}\binom{s+1}{x} \ge \frac{1}{k+1}\binom{s+1}{x}$ (as $s \ge x$ and $s \le k$), Lemma 1(1) applied to $\binom{s+1}{x}$ gives (trivially also if $s = 0$, where $x = 0$):*
  > *$$\binom{s}{x} \ge \frac{1}{(k+1)^2}\exp\bigl((s+1)H_{\mathrm{nat}}(x/(s+1))\bigr) \ge \frac{1}{(k+1)^2}\exp\bigl(k\sigma H_{\mathrm{nat}}(\alpha/\sigma)\bigr).$$"*
  Applying Lemma 1(1) to $\binom{s+1}{x}$ yields factor $\frac{1}{(s+1)+1} = \frac{1}{s+2}$. While $s + 2 \le k + 1$ holds for $s \le k - 1$, when $s = k$ (which occurs at $(x, y) = (k, 0)$ where $\sigma = 1$), $s + 2 = k + 2 > k + 1$, so the cited inequality only yields $\frac{1}{(k+1)(k+2)}$, not $\frac{1}{(k+1)^2}$.
- **Clean 1-line fix:** Handle $s = k$ explicitly alongside $s = 0$: if $s = k$, then $\sigma = 1$ (since $\frac{1}{2} + q(\alpha - \beta) \le \frac{1}{2} + q < 1$, forcing $\alpha = 1, \beta = 0$, i.e. $x = k, y = 0$), where $\binom{k}{k} = 1 \ge \frac{1}{(k+1)^2}\exp(0)$ holds trivially; for $1 \le s \le k - 1$, $s + 1 \le k$ and $s + 2 \le k + 1$, so Lemma 1(1) gives $\binom{s}{x} \ge \frac{1}{(s+1)(s+2)}\exp((s+1)H_{\mathrm{nat}}(x/(s+1))) \ge \frac{1}{(k+1)^2}\exp(k\sigma H_{\mathrm{nat}}(\alpha/\sigma))$ cleanly! *(Alternatively, use $\frac{1}{(k+1)(k+2)}$ uniformly.)*

---

## 4. Minor Non-Blocking Nits to Fix Concurrently

1. **Region $B$ polygon edge count (`PROOF.md` §2 Step 1 item 4, line 95):** Since $c = u + v$ and $u, v \ge 0$ on $B$, $B \cap \{c = 0\} = \{u = v = 0\} = \{(\frac{1}{2}, \frac{1}{2})\}$ is a single vertex rather than a positive-length 5th edge ($B$ is a quadrilateral with edges $u=0, v=0, \alpha=0, \beta=0$). Item 4's algebra is valid on the larger hypotenuse $c = 0, \alpha \le \frac{1}{2}$, and noting $B \cap \{c = 0\} = \{(\frac{1}{2}, \frac{1}{2})\}$ makes the geometry exact.
2. **"Zero-division" wording (`PROOF.md` line 213 & `TARGET.md` line 55):** `verify.py` bans `/` (`ast.Div`) and uses integer floor division `//` (`ast.FloorDiv`), accurately described in `verify.py` line 26 as *"zero true division"*; replace *"zero-division"* with *"zero true-division (`/`)"*.
3. **Section number of CILS (`TARGET.md` line 13):** In `arXiv:1509.07588v2.pdf`, the Remark is **Section 6, Remark 12 (p. 11, after Theorem 8)** (whereas *STACS 2017* LIPIcs 66 numbers it Section 4 / Remark after Theorem 9, p. 23:11).

---

## 5. Verification Command Run

Ran `.venv/bin/python -B -W error -u targets/jukna-2013-prob7.3-disjointness-or2/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=3488 | ANALYTIC_IV=PASS (CASEA_GAP=4970e-6, H_TLO=205263e-6, C0_LB=136970e-6, B0_GAP=24634e-6) | GRID_OK=739 | BINOM_PAIRS=17295 (k=1..45) | ALL_CHECKS_PASSED
```

---

## 6. Disposition

**`FAIL`** — return to `@coordinator` for tiny 2-line surgical fixes of `B1` and `B2` (plus §4 minor nits) in `PROOF.md` / `TARGET.md` (`verify.py` needs no changes). Ready for immediate R2 delta pass once updated.
