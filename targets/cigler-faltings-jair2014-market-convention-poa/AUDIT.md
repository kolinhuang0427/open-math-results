# Blind Adversarial Audit: Cigler & Faltings (JAIR 2014) — Market Convention Price of Anonymity

- **Target directory:** `targets/cigler-faltings-jair2014-market-convention-poa/`
- **Files audited:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py), and the compiled published Version of Record PDF (`jair4166.pdf`, JAIR Vol. 49, pp. 323–361, 2014, SHA-256 `5b82748490ae0eb980ead63c8d3c235f8b819722cddee8feec9c928e5354090e`).
- **Verdict:** **`PASS`** (Pass 2: **0 blockers**, **0 nits**; all 5 Pass-1 blockers and 3 Pass-1 nits resolved and verified).

## Pass-2 Addendum — Verdict: `PASS` (0 Blockers, 0 Nits)

Re-audited [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py) against the compiled VoR PDF (`jair4166.pdf`, SHA-256 `5b82748490ae0eb980ead63c8d3c235f8b819722cddee8feec9c928e5354090e`) and all Pass-1 findings. Every Pass-1 blocker (B1–B5) and nit (N1–N3) has been cleanly resolved with zero regressions:

- **B1 resolved ([PROOF.md](PROOF.md) L111, L114; [verify.py](verify.py) L458–L466):** L111 now correctly splits $p_a < 1$ (`Y` best response $\implies E_a = p_a l_a + (1-p_a)\delta E_b \le \max(l_a, \delta E_b)$) vs $p_a = 1$ ($E_a = -\gamma + \delta E_b < \delta E_b \le \max(l_a, \delta E_b)$), identically for $E_b$. L114 and [verify.py](verify.py) L458–L466 now compare $E_A(1) = -\frac{1}{2} + x \le -\frac{13}{42}$ against $l_a = \frac{40}{63} = E_Y(1)$ and $-\frac{1}{2} + y \le -\frac{43}{126}$ against $l_b = \frac{8}{21} = E_Y(1)$.
- **B2 resolved ([PROOF.md](PROOF.md) L20):** Corrected delayed-$P_1$ return from `$t_0 + 3m_0$` to `$t_0 + m_0$` (specifying $P_1$ takes $t_0 + m_0 + 3j$, $j \ge 0$, while $P_2, P_3$ alternate `W, L, W, L, ...` on non-$P_1$ rounds), matching $+0.06648$ ($m_0 = 6$: $W_1 = 2.96104, L_1 = 2.89456$) and $-0.23969$ ($m_0 = 7$: $W_1 = 2.76493, L_1 = 3.00463$).
- **B3 resolved ([PROOF.md](PROOF.md) L22):** Replaced `"the owner's continuation value"` with `"an unassigned agent's continuation value $E_{n-1}^u$ conditional on observing an unclaimed signal"`.
- **B4 resolved ([PROOF.md](PROOF.md) L52, L157):** Off-path punishment now explicitly covers any history in which one or more agents deviate from a prescribed pure action (closing simultaneous multi-player off-path subgames across all histories in $\{Y, A\}^{3t}$ while preserving permutation-equivariance).
- **B5 resolved ([TARGET.md](TARGET.md) L34–L41):** Replaced stale pre-solve TODO with the completed 2015–2026 literature receipt, removed `## Initial Tractability Note`, added a concise `## Resolution Status` summary distinguishing Question 1 (`YES` via `RR3`) from global optimality (still open), and synced the updated [verify.py](verify.py) metadata.
- **N1–N3 resolved:**
  - **N1 ([PROOF.md](PROOF.md) L115–L128):** Moved $p_a(x), p_b(y) \in (0, 1)$ bounds ahead of the derivative/contraction proof and proved the strict convex-combination self-mapping $T([0, \frac{40}{63}]) \subset (0, \frac{40}{63})$ before invoking the Banach Fixed-Point Theorem.
  - **N2 ([verify.py](verify.py) L759–L777):** `NC4` now directly toggles $\delta$ on the $E(n-1)$ transition term (`e1_avg`) inside `mkt_ey2`, matching the actual VoR Eq. (15) omission, and verifies both `ey_nodelta_626 > ey_true_626` and the resulting shift in $p_2^*$ and $E_2$.
  - **N3 ([verify.py](verify.py) L236–L279, L387–L399; [TARGET.md](TARGET.md) L20):** Added exact rational `assert_f_strictly_inc(w, l, gamma, x_hi)` (verifying $S - 2x_{\max} > 0$ and positivity of the convex quadratic numerator $2x^2 - 2Sx + (\gamma S + 2A)$ at $x^* = \min(x_{\max}, S/2)$) inside `solve_rr3_bracket` for all 11 rows; updated single-crossing comments on `bisect_root_dec` / `solve_mkt_bracket`; removed redundant `VoR-only` repetition on [TARGET.md](TARGET.md) L20.
- **Pass-2 mechanized verification & hygiene:**
  - [verify.py](verify.py): SHA-256 `cf2049a06ec79c77025d0c95a841f328e8bf37ca37feaff914210d320eb2249a`, `798` lines, `31,595` bytes, `8,544` AST nodes — exact match with [TARGET.md](TARGET.md) L41 and [PROOF.md](PROOF.md) L5.
  - Executed `.venv/bin/python -u -B -W error targets/cigler-faltings-jair2014-market-convention-poa/verify.py` twice with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: exit `0`, empty `stderr` (0 bytes), byte-identical `stdout`, `OVERALL=PASS`.
  - Independent AST & purity audit: `8,544` nodes, imports strictly `{ast, signal, sys}`, zero `ImportFrom`, zero `/`, `**`, `float`, `complex`, `pow`, `eval`, `exec`, `compile`, or `sys.argv`; `signal.alarm(30)` active; self-AST audit present; zero internal leaks across [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py); balanced `$`/`$$` (`TARGET.md`: `0` `$$`, `18` `$`; `PROOF.md`: `68` `$$`, `944` `$`); zero `__pycache__` or `.pyc` files.

---

## Pass-1 Report (Historical — Resolved Above)

### Executive Summary (Pass 1)

The core mathematical construction (`RR3`) and its main result — answering the first question of Section 6 of Cigler & Faltings (JAIR 2014, VoR p. 359) affirmatively by proving $\mathrm{PoA}(\mathrm{RR3}) < \frac{50}{9} < 5.5556 < 9.7055 < \mathrm{PoA}(\mathrm{Market})$ at $(N, C, \delta, \gamma) = (3, 1, 1/2, 1/2)$ — are **mathematically sound** and independently verified from first principles. Our independent forensic check also confirmed [PROOF.md](PROOF.md)'s critique of VoR Eq. (15) and Figure 4: solving Cigler & Faltings' literal (uncorrected) Eqs. (14)–(15) with $E(1) = w$ reproduces Figure 4 (`1.827` at $\delta = 0.1$, `1.532` at $\delta = 0.5$, `1.127` at $\delta = 0.9$ for $N=3$; `3.085`, `2.247`, `1.267` for $N=4$) and Figure 5 (`1.127`, `1.199`, `1.327`, `1.663`) to three significant digits, while violating the universal symmetric lower bound $\mathrm{PoA} \ge 2.869$ at $\delta = 0.1$ (and even $\ge 1.567 > 1.532$ at $\delta = 0.5$).

However, the submission requires **5 localized revisions** before acceptance:
1. Inverted logic and wrong $E_Y$ formulas in the corner-equilibrium exclusion step ([PROOF.md](PROOF.md) §3.2, lines 111 & 114, echoed in [verify.py](verify.py) lines 440 & 442).
2. Factual formula mismatch (`t_0 + 3m_0` vs `t_0 + m_0`) in the delayed-$P_1$ side remark ([PROOF.md](PROOF.md), line 20).
3. Factual misnomer (`"the owner's continuation value"`) in the VoR Eq. (15) discrepancy disclosure ([PROOF.md](PROOF.md), line 22).
4. Incomplete off-path SPE definition for simultaneous multi-player deviations ([PROOF.md](PROOF.md) §1.2 line 52 & §3.3 line 156).
5. Stale pre-solve TODO / `Initial Tractability Note` and missing resolution summary in [TARGET.md](TARGET.md) (lines 34–44).

---

## Blockers (Must Fix)

### Blocker 1 — Wrong corner-equilibrium logic and $E_Y(1)$ formula ([PROOF.md](PROOF.md) L111, L114; [verify.py](verify.py) L440, L442)
- **Location:** [PROOF.md](PROOF.md) Section 3.2, lines 111 and 114; [verify.py](verify.py) lines 440 and 442.
- **Finding:**
  1. Line 111 writes: *"we have $E_a \le \max(l_a, \delta E_b)$ and $E_b \le \max(l_b, \delta^2 E_a)$ (since `Y` is a best response whenever $p_a > 0$, and $p_a = 0$ would yield $E_A = w_a > \delta E_b$ unless $E_b \ge 2 w_a$, impossible since $E_b \le \frac{1}{1-\delta} = 2 < 2 w_a = \frac{136}{63}$!)."*
     - The support condition is **backwards**: `Y` is played with positive probability (hence a best response) whenever **$p_a < 1$** (including $p_a = 0$), **not** whenever $p_a > 0$. At $p_a = 1$, `Y` has weight $0$ and need not be a best response; instead, $p_a = 1$ gives $E_a = E_A^{(a)}(1) = -\gamma + \delta E_b < \delta E_b \le \max(l_a, \delta E_b)$ directly.
  2. Line 114 writes: *"nor $p_a = 1$ (gives $E_A = -\frac{1}{2} + x < x = E_Y$) can be an equilibrium; identically ... nor $p_b = 1$ ($-\frac{1}{2} + y < y$) can be an equilibrium."*
     - From §1.3, $E_Y^{(a)}(p_a) = p_a l_a + (1 - p_a) x$, so at $p_a = 1$ we have **$E_Y^{(a)}(1) = l_a = \frac{40}{63}$**, **not** $x$. Likewise at $p_b = 1$, **$E_Y^{(b)}(1) = l_b = \frac{8}{21}$**, **not** $y$. The inequalities still hold even more strongly: $E_A^{(a)}(1) = -\frac{1}{2} + x \le -\frac{13}{42} < \frac{40}{63} = l_a = E_Y^{(a)}(1)$ and $E_A^{(b)}(1) = -\frac{1}{2} + y \le -\frac{43}{126} < \frac{8}{21} = l_b = E_Y^{(b)}(1)$.
  3. [verify.py](verify.py) lines 440 and 442 mirror this mistake by asserting `r_lt(r_add(rq(-1, 2), rq(4, 21)), rq(4, 21))` and `r_lt(r_add(rq(-1, 2), rq(10, 63)), rq(10, 63))` (comparing $E_A(1)$ to $x_{\max}, y_{\max}$ instead of $l_a, l_b$).
- **Minimal fix:**
  - In [PROOF.md](PROOF.md) L111, replace the parenthetical with: *"(if $p_a < 1$, then `Y` is a best response so $E_a = p_a l_a + (1 - p_a)\delta E_b \le \max(l_a, \delta E_b)$; if $p_a = 1$, then $E_a = -\gamma + \delta E_b < \delta E_b \le \max(l_a, \delta E_b)$; identically for $E_b$)."*
  - In [PROOF.md](PROOF.md) L114, replace `-\frac{1}{2} + x < x = E_Y` with `-\frac{1}{2} + x \le -\frac{13}{42} < \frac{40}{63} = l_a = E_Y` and `-\frac{1}{2} + y < y` with `-\frac{1}{2} + y \le -\frac{43}{126} < \frac{8}{21} = l_b = E_Y`.
  - In [verify.py](verify.py) L440 & L442, assert comparison against `l_a` and `l_b` (and re-sync SHA-256 / AST node count in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md)).

### Blocker 2 — Factual formula error (`t_0 + 3m_0` vs `t_0 + m_0`) in delayed-$P_1$ remark ([PROOF.md](PROOF.md) L20)
- **Location:** [PROOF.md](PROOF.md), Scope and honesty disclosures, line 20.
- **Finding:** Line 20 states: *"At $(\delta, \gamma) = (0.9, 0.5)$, delaying $P_1$'s return to round $t_0 + 3m_0$ changes the winner–loser gap $W_1 - L_1$ from $+0.06648$ ($m_0 = 6$) to $-0.23969$ ($m_0 = 7$)..."*
  - Under delay $t_0 + 3m_0$, $m_0 = 6$ puts $P_1$'s return at $t_0 + 18$, giving $W_1 = 1 + \frac{0.9^{18}}{1 - 0.9^3} \approx 1.55385$, far below $L_1$ (gap $< -2.1$, not $+0.06648$).
  - Independent computation shows that the exact values $+0.06648$ ($m_0 = 6$) and $-0.23969$ ($m_0 = 7$) correspond to delaying $P_1$'s return to round **$t_0 + m_0$** (with $P_1$ taking rounds $t_0 + m_0 + 3j$, $j \ge 0$, and $P_2, P_3$ alternating `W, L, W, L, ...` on non-$P_1$ rounds after resolving):
    - $m_0 = 6$: $W_1 = 1 + \frac{0.9^6}{1 - 0.9^3} = 2.96104$, $L_1 = 2.89456$, $W_1 - L_1 = +0.06648$.
    - $m_0 = 7$: $W_1 = 1 + \frac{0.9^7}{1 - 0.9^3} = 2.76493$, $L_1 = 3.00463$, $W_1 - L_1 = -0.23969$.
- **Minimal fix:** Correct `$t_0 + 3m_0$` to `$t_0 + m_0$` (stating explicitly that $P_1$ resumes on $t_0 + m_0 + 3j$, $j \ge 0$, while $P_2, P_3$ alternate on non-$P_1$ rounds), or remove the unverified numerical parenthetical entirely.

### Blocker 3 — Factual misnomer (`"the owner's continuation value"`) in Eq. (15) disclosure ([PROOF.md](PROOF.md) L22)
- **Location:** [PROOF.md](PROOF.md), Scope and honesty disclosures, line 22.
- **Finding:** Line 22 states that VoR Eq. (15) *"does not distinguish **the owner's continuation value** $E_{n-1}^u$ from the unclaimed-pool average $E_{n-1}^{\mathrm{avg}} = \frac{n-1}{N - \delta(N-n+1)} E_{n-1}^u$"*.
  - $E_{n-1}^u$ is **not** an owner's continuation value (an owner who already claimed a signal gets $\frac{1}{N(1-\delta)}$ per period independent of $n$). As [PROOF.md](PROOF.md) §2 line 78 itself defines it, $E_{n-1}^u$ is an **unassigned agent's (loser's) continuation value conditional on observing an unclaimed signal**.
- **Minimal fix:** Replace `"the owner's continuation value $E_{n-1}^u$"` with `"an unassigned agent's continuation value $E_{n-1}^u$ conditional on observing an unclaimed signal"`.

### Blocker 4 — Incomplete off-path SPE specification after multi-player deviations ([PROOF.md](PROOF.md) L52, L156)
- **Location:** [PROOF.md](PROOF.md) §1.2 line 52 and §3.3 line 156.
- **Finding:** Line 52 specifies off-path punishment only *"After any publicly observable **unilateral** deviation from a prescribed pure action (`A` when assigned `Y`, or `Y` when assigned `A`)"*. Under Definitions 15 and 21 (VoR pp. 329, 333), an equilibrium convention $\xi(a)$ must be a subgame-perfect equilibrium across **all** histories $h^t$, including off-path histories reached after simultaneous **multi-player** deviations from prescribed pure actions (e.g., both $P_2$ and $P_3$ playing `A` on $P_1$'s assigned turn $t_0 + 3m$, or two players deviating simultaneously in a period-6 cycle). Restricting item 3 to *"unilateral"* deviations leaves those off-path subgames technically unspecified.
- **Minimal fix:** Change line 52 to *"After any history in which one or more agents deviate from a prescribed pure action (`A` when assigned `Y`, or `Y` when assigned `A`), all three agents revert forever to the static symmetric mixed-strategy Nash equilibrium $p_{\mathrm{NE}}$, yielding continuation payoff $0$ to every agent."* Update line 156 similarly (*"after any observable deviation by one or more agents"*). Note that before $t_0$ every action vector in $\{Y, A\}^3$ lies on-path since $p_3^* \in (0, 1)$, so every history in $\{Y, A\}^{3t}$ is then unambiguously covered while preserving permutation-equivariance.

### Blocker 5 — Stale pre-solve text and incomplete Resolution Status in [TARGET.md](TARGET.md) (L34–L44)
- **Location:** [TARGET.md](TARGET.md) lines 34, 36–39, and 42–44.
- **Finding:**
  1. Line 34 retains an unfinished pre-solve TODO: *"Follow-up checks should cover Cigler-Faltings papers and symmetric repeated resource-allocation / anonymous coordination papers 2015-2026."*
  2. Lines 36–39 retain the stale pre-solve `## Initial Tractability Note` (`HIGH_SIGNAL`, *"For small $(N, C) = (3, 1)$ ... is fast and exact!"*).
  3. Lines 42–44 (`## Resolution Status`) omit a concise summary of what was proved (that Question 1 of Section 6 is answered `YES` via `RR3` beating `Market` at $(\delta, \gamma) = (1/2, 1/2)$ with $\mathrm{PoA}(\mathrm{RR3}) < 50/9 < 9.7055 < \mathrm{PoA}(\mathrm{Market})$, while global optimality remains open).
- **Minimal fix:** Replace the stale TODO on line 34 with the completed 2015–2026 prior-art check result (no preempting convention found in Cigler's EPFL PhD thesis No. 5599 or citing literature), remove `## Initial Tractability Note`, and add a 2–3 line resolution summary under `## Resolution Status` (updating the SHA-256 and AST node count if [verify.py](verify.py) is touched).

---

## Non-Blocking Nits

1. **Self-mapping step before Banach contraction ([PROOF.md](PROOF.md) §3.2 L121):** Before invoking the strict contraction of $T(E_a) = f_a(\frac{1}{2} f_b(\frac{1}{4} E_a))$ on $[0, \frac{40}{63}]$ to deduce *existence* as well as uniqueness, moving the $p_a(x), p_b(y) \in (0, 1)$ check (currently lines 125–128) ahead of line 121 makes the self-mapping property immediate, since $f_a(x) = p_a(x) l_a + (1 - p_a(x)) x \in (0, \frac{40}{63})$ and $f_b(y) = p_b(y) l_b + (1 - p_b(y)) y \in (0, \frac{8}{21})$ as strict convex combinations (so $x = \frac{1}{2} f_b(\frac{1}{4} E_a) \in (0, \frac{4}{21})$ stays inside the derivative-bounded domain).
2. **Negative control `NC4` alignment ([verify.py](verify.py) L734–L740):** The comment reads `NC4: Omitting delta from Market Eq. (15) continuation alters E_2^avg materially`, but the code removes $\delta$ from `c2` inside `mkt_ea2` (whereas VoR Eqs. (14)–(15) *do* include $\delta$ in $c_n = \frac{\delta n}{N - \delta(N-n)}$, and instead omit $\delta$ on the $E(n-1)$ transition term in `mkt_ey2`). Aligning `NC4` to toggle $\delta$ on `e1_avg` inside `mkt_ey2` would match the actual VoR Eq. (15) bug.
3. **Suite 5 monotonicity / single-crossing remarks ([verify.py](verify.py) L254–L386) & redundant phrasing ([TARGET.md](TARGET.md) L20):** At $(\delta, \gamma) = (0.9, 0.1)$, both $p_3^{\mathrm{RR3}} \approx 0.52977$ and $p_3^{\mathrm{Market}} \approx 0.61423$ exceed $1/2$, where $E_A^{(3)}(p) - E_Y^{(3)}(p, L)$ is non-monotone near $p = 1$ (turning upward above $p \approx 0.9$ while staying strictly negative with a unique sign change on $(0, 1)$, as independently verified); noting single-crossing (rather than `bisect_root_dec`) and asserting $f_a' > 0, f_b' > 0$ on all 11 rows (independently verified: $\min f_a' \ge +0.3908$, $\min f_b' \ge +0.3401$) would harden Suite 5. Also [TARGET.md](TARGET.md) line 20 repeats `VoR-only` three times in one sentence.

---

## Verification Checklist

### 1. Primary-Source Alignment (against compiled VoR PDF `jair4166.pdf`)
- **Title, authors, venue, DOI:** `Symmetric Subgame-Perfect Equilibria in Resource Allocation`, `Ludek Cigler` and `Boi Faltings` (exact spelling/order on VoR p. 1), *Journal of Artificial Intelligence Research* 49 (2014) 323–361 (`Submitted 08/13; published 02/14`, `2014-02-26`), `doi:10.1613/jair.4166`. **Exact match.**
- **VoR PDF SHA-256:** `5b82748490ae0eb980ead63c8d3c235f8b819722cddee8feec9c928e5354090e` (39 pages = VoR pp. 323–361). **Exact match.**
- **License (VoR p. 1):** `©2014 AI Access Foundation. All rights reserved.` **Matches [TARGET.md](TARGET.md) L11.**
- **Verbatim quotes ([TARGET.md](TARGET.md) L26–L28):** Checked word-for-word against VoR p. 356 (PDF p. 34, §4.4) and VoR p. 359 (PDF p. 37, §6). **100% verbatim match.**
- **Internal paper citations:** Verified Definitions 8 & 10 (p. 328), 15 (p. 329), 16 & 18 (p. 330), 19 (pp. 331–332), 20 (p. 332), 21–23 & Eq. (5) (p. 333), 24 (p. 334), 26 (pp. 334–335), Eq. (13) (p. 342), Fig. 4 (p. 343), Fig. 5 & §4.2 (p. 344), Eqs. (14)–(15) (p. 345), Eqs. (16)–(17) (p. 346), Table 1 & §4.4 (pp. 355–356), §6 (p. 359). **All exact.**
- **Prior-art preemption check (0 OpenAlex credits):** Checked web literature for Cigler & Faltings (AAAI 2012, JAIR 2013, JAIR 2014), Cigler's EPFL PhD thesis (*Multi-Agent Learning for Resource Allocation Problems*, Thesis No. 5599), Bhaskar (2000), Kuzmics et al. (2010), Balan et al. (2011), and 2015–2026 citations (`OCv2=1`, `CR=1`). No prior publication resolves Question 1 of Section 6 or constructs a convention beating `Market`.

### 2. Mathematical & Computational Audit Summary
- **Model admissibility:** Definition 10 (VoR p. 328) explicitly includes $K = 1$; Definition 19 (VoR p. 332) explicitly allows a convention $\xi(a)$ to map a stage-game PSNE to *any* permutation-equivariant repeated-game strategy profile (including mixed resolution phases); Definition 24 (uniformity) and Definition 26 (uniform implementation) are satisfied by `RR3` and $\pi_\xi$.
- **Exact rational arithmetic (§3.1–§3.3):** Independently re-derived and verified every rational identity, derivative, discriminant (`-52898832`), cleared and un-cleared polynomial (`19061/9`, `389/324`), Lipschitz contraction constant (`122298733/1954625288 < 1/15`), monotone brackets (`l_3 in [37/200, 19/100]`, `p_3* in (40/100, 41/100)`, `E_3^{RR3} > 3/25`, `PoA(RR3) < 50/9`), Market lower bound (`E_2^{avg} < 557/2811`, `E_3^{Market} < 10691/155643`, `PoA(Market) > 103762/10691 > 9.7055`), $P_1$ phase-$(a)/(b)$ deviation bounds (`-222/2178`, `-818/4374`), and all 36 period-6 cycle continuation payoffs (minimum `2/21` at cycle `(b)`, player `W`, offset `1`).
- **Numerical table (§4) & Figure 4 critique:** Independently verified all 55 printed table entries across all 11 $(\delta, \gamma)$ pairs to exact 5-decimal rounding (0 mismatches), verified $f_a' > 0, f_b' > 0$, unique $(0,1)$ equilibrium roots for both `RR3` and `Market`, and $P_1$'s deviation check at every row (including `dev_a = +0.1870 < 2.9889 = O_a` at `(0.9, 0.1)`). Verified Figure 4 AM-GM bound ($\ge 2.0$) and collision bound ($p^* = (2-\sqrt{2})/3 \approx 0.19526$, $s(p^*) \le 0.27615$, $R \ge 2.869$).

### 3. Mechanized Verification & Hygiene
- **SHA-256 & AST count of [verify.py](verify.py):** `80f9761d9c00b626748bcff5e50f6992b1967f807e1eecb1e227d3fed80fd988`, `8,204` AST nodes — matches [TARGET.md](TARGET.md) L44 and [PROOF.md](PROOF.md) L5.
- **Reproducibility:** Ran `.venv/bin/python -u -B -W error targets/cigler-faltings-jair2014-market-convention-poa/verify.py` twice with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: exit `0`, empty `stderr`, byte-identical `stdout`, `OVERALL=PASS`.
- **Purity & hygiene:** Independent AST scan confirmed imports strictly `{ast, signal, sys}`, zero `ImportFrom`, zero `/`, `**`, `float`, `complex`, `pow`, `eval`, `exec`, `compile`, or `sys.argv`; `signal.alarm(30)` active; self-AST audit present; zero internal agent/pipeline leaks in [PROOF.md](PROOF.md) and [verify.py](verify.py); balanced `$`/`$$` in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md); zero `__pycache__` or `.pyc` files.
