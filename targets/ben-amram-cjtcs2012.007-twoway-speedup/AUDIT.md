# Adversarial Audit Report (Pass 1) — `ben-amram-cjtcs2012.007-twoway-speedup`

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, and the compiled *CJTCS* VoR PDF)
- **Verdict:** **`NEEDS_FIX`**
- **Summary:** Both the core $\frac{6}{5}n$ upper-bound machine architecture (Sections 3–4) and the $\frac{6}{5}n$ signature-injectivity lower bound (Section 5) are mathematically sound and genuinely settle the two-way-input linear-speedup question (Open Problem 1) asymptotically. However, **two concrete mathematical defects** require correction before `PASS`:
  1. **(Blocking) Provably false small-$n$ bound in Theorem 1(1), Corollary, Phase 0, `TARGET.md`, and `verify.py`:** Under the stated `2-2T1-DM` model (all heads start on $\vdash$ at cell $0$; running time = transitions executed until entering `accept`/`reject`, explicitly invoked in Section 5 Claim 1), *every* deterministic `2-2T1-DM` deciding $L'_k$ requires **at least $n + 2$ transitions** on $x = 1^n$ (and $\ge 2$ on $x = \varepsilon$). This directly falsifies Theorem 1(1)'s bound of $(1+\varepsilon)\frac{6}{5}n$ for $n \ge 5$ (and $n + 1$ for $n \le 4$) as well as the Corollary's $1.32n$ bound for $n \in \{5, 6\}$ (and all $n \in \{5, 6, 7, 8, 9\}$ for small $\varepsilon$). `verify.py` missed this because `finish()` inspects `RIGHT_MARK` / the target bit and returns without charging a halting transition.
  2. **(Blocking) Gaps in the malformed-exit transition bounds in Section 4 (Phases 1a, 1b, 2a–4):** Mid-block truncation in Phase 1a executes $M + 1$ decrements (including the edge case $M + 1 = q_1$, outside Lemma 2's $M < q_1$ hypothesis), and Phase 1b's stated cost $q_1(k+1) + 6q_1 + O(p^2 + k)$ would exceed $\frac{6}{5}n$ on an early malformed exit in Phase 1b unless stated in terms of the actual blocks $M_2$ read before rejection (and likewise for Phases 2a–4).

---

## 1. Primary Source & VoR Verification

Fetched `https://cjtcs.cs.uchicago.edu/articles/2012/7/cj12-07.pdf` (`HTTP 200`):
- **File size:** `267,760` bytes (exact match to `TARGET.md`).
- **SHA-256:** `552eb0dc28b4fdfed3a04cb0c209c96d738bb6677e76fcd6124a9fc8c3df5a8d` (exact match to `TARGET.md`).
- **Length & venue:** *Chicago Journal of Theoretical Computer Science* **2012**, Article 07, pages 1–24 (`doi:10.4086/cjtcs.2012.007`).
- **Dates & license (visual check of p. 1):** `Received: October 11, 2011; revised: October 1st, 2012; published: October 16, 2012.`; `Licensed under a Creative Commons Attribution License` (CC BY 3.0). *(Minor discrepancy: `TARGET.md` line 21 also lists "August 20" as a revision date, which does not appear on p. 1 of the compiled VoR PDF.)*
- **Theorem 2.1 (p. 6) & Section 4, Open Problem 1 (p. 20):** Both verbatim quotes in `TARGET.md` match the compiled VoR PDF word-for-word.
- **Machine model check (p. 6):** Alphabet $\{0, 1\}$ with `0` doubling as blank; two semi-infinite work tapes with left beginning-of-tape mark (as in Papadimitriou `[27]`, where moves are `{L, R, S}`); input tape has both beginning-of-tape mark AND explicit end marker (`the input tape also has and [sic] end marker`). Therefore trailing `0`s in $i$ are unambiguously delimited by $\dashv$ on the input tape, and `0`-as-blank affects only the two work tapes.
- **Faithfulness to Open Problem 1:** Open Problem 1 asks whether Theorem 2.1 (*"There is a family of languages $\{L_k \mid k > 0\}$ such that..."* ruling out linear speedup) still holds when the input tape is two-way. Using the prefixed binary family $\{L'_k\}$ settles the failure of linear speedup for binary `2-2T1-DM`s with matching $(1 \pm \varepsilon)\frac{6}{5}n$ bounds, and `Scope and Non-Claims` accurately notes that the optimal leading constant for the unprefixed family $L_k$ on a `2-2T1-DM` is not claimed.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1. Lower Bound (Section 5) — **SOUND (PASS)**
- $L_{\mathrm{pre}} = (p + 1) + (k + 1)Q + 2 = n - p + 1$ matches the 1-indexed cell of the first bit of $i$ in $x(w, i) = 1^p 0 c_k(w) 0 i$.
- **Claim 1:** Because the input head starts at cell $0$ and moves at most $1$ cell per transition, it cannot access any bit of $i$ before first entering cell $L_{\mathrm{pre}}$ at some step $t_0(w)$ independent of $i$. Moreover, it cannot halt on transition $t_0(w)$ itself (which depends only on cell $L_{\mathrm{pre}} - 1$, independent of $i$) for $w \notin \{0^m, 1^m\}$, so $L_{\mathrm{pre}} \le t_0(w) \le T - 1$ and $D = \max_{w \notin \{0^m, 1^m\}} (T - t_0(w)) \ge 1$.
- **Claim 2 (Injectivity of $\sigma$):** In $\le D$ remaining transitions from $t_0(w)$, input cells read have index $\ge L_{\mathrm{pre}} - (D - 1) \ge L_{\mathrm{pre}} - D$ (cells $\ge L_{\mathrm{pre}}$ are $i \dashv$, identical for $w$ and $w'$; cells in $[L_{\mathrm{pre}} - D, L_{\mathrm{pre}} - 1]$ match via $u(w) = u(w')$; and hitting $\vdash$ at cell $0$ depends only on $L_{\mathrm{pre}}$, independent of $w$). On each work tape $s \in \{2, 3\}$, relative offsets visited lie in $[-(D-1), D-1] \subseteq [-D, D]$, and $\delta_s(w) = \min(h_s(w), D + 1)$ completely determines whether and at which offset $\vdash$ is encountered (if $h_s \ge D + 1$, the head stays at cell $\ge 2$ on all $D$ transitions). Thus two-way early inspection or revisiting of $c_k(w)$ cannot break injectivity.
- **Counting & asymptotics:** $2^m - 2 \le |Q_M|(D + 2)^2 \cdot 2^{5D + 2}$ is exact; taking $w^*$ minimizing $t_0(w)$ gives $T = t_0(w^*) + D \ge L_{\mathrm{pre}} + D$; for $D \ge m$, $T \ge 2m > \frac{6}{5}n$ for large $p$; for $D < m$, $T(n) \ge \frac{6}{5}m - \frac{2\log_2(m+2) + \log_2|Q_M| + 3}{5}$ and $(1 - \varepsilon)(1 + 1/k) < 1$ holds strictly for all $k \ge \lceil 16 / \varepsilon \rceil$ and $\varepsilon > 0$.

### 2.2. Auxiliary Number-Theoretic Lemmas (Section 3) — **SOUND (PASS)**
- **Lemma 1 (Streaming division by $5k$):** Exact induction; since $5k$ is odd and $> 1$, $5k \nmid 2^p$, so $1 \le \mathrm{rem}_p \le 5k - 1$, $Q = 5q_1 + r_0$ with $r_0 \in \{1, \dots, 5\}$, and $r_{\mathrm{pad}} = (-2^p) \bmod k \in \{1, \dots, k-1\}$.
- **Lemma 2 (Borrow-depth and amortized decrement bound):** Exact; $5kv + r \equiv 0 \pmod{2^j}$ with $1 \le r < 5k$ and $2^j \ge 5k(M+1)$ forces $5kv + r \ge 5k(M+1) \implies v > M$. Amortized bound $\sum_{t=0}^{j_{\max}-1} (2t+1)(M/2^t + 1) \le 6M + j_{\max}^2$ (and the tighter $3M + j_{\max}^2$ remark) verified analytically and computationally in clean-room tests.

### 2.3. Upper Bound (Section 4) — **TWO BLOCKING DEFECTS + MINOR POLISH**

#### Blocking Defect 1: False Small-$n$ Bound (`n >= 5` and `<= n + 1` for `n <= 4`)
- **Where:** `PROOF.md` Theorem 1(1) (line 45), Corollary (line 48: *"at most $1.32n$ (for all $n \ge 5$)"*), Section 4 Phase 0 / hardcoded DFA (lines 80, 84, 85, 160), and `TARGET.md` (line 36).
- **Exact counterexample:** Take $x = 1^n \notin L'_k$ versus $x' = 1^n 0 c_k(1^{2^n}) 0 0^n \in L'_k$ (for any $n \ge 1$). Cells $0, 1, \dots, n$ of both tapes are identically $\vdash 1^n$. Under the Section 1 model (all heads initially scan cell $0$ ($\vdash$); running time is the total number of transitions executed until entering `accept`/`reject` — the exact convention invoked in Section 5 Claim 1), after $t$ transitions the input head has only ever read cells $0, \dots, t - 1$. Therefore, reading cell $n + 1$ ($\dashv$ vs `0`) and transitioning into `accept`/`reject` requires **at least $n + 2$ transitions** on $x = 1^n$ (and at least $2 = n + 2$ transitions on $x = \varepsilon$, $n = 0$).
  - For $n \in \{0, 1, 2, 3, 4\}$: mandatory $\ge n + 2 > n + 1$, refuting *"at most $n + 1$ transitions on $n \le 4$"*.
  - For $\varepsilon = 1/10$ (the Corollary's explicit $1.32n$ claim for all $n \ge 5$): at $n = 5$, mandatory $\ge 7 > 6.6 = 1.32 \cdot 5$; at $n = 6$, mandatory $\ge 8 > 7.92 = 1.32 \cdot 6$.
  - For any $\varepsilon \in (0, 1/27)$ (e.g. $\varepsilon = 1/100$): mandatory $n + 2 > (1+\varepsilon)\frac{6}{5}n$ for all $n \in \{5, 6, 7, 8, 9\}$.
- **Why `verify.py` did not catch this:** `run_2_2t1_dm()` in `verify.py` (line 425 `finish()`) returns directly after peeking `lr1() == RIGHT_MARK` (or reading the final bit in Phase 4) without executing a halting transition via `tm.step(...)`, undercounting every execution by $1$ transition (returning `6` on $1^5$ and `1` on $\varepsilon$, instead of `7` and `2`).
- **Required fix:**
  1. Change the small-$n$ threshold in Theorem 1(1), Corollary, Section 4, and `TARGET.md` to **at most $(1 + \varepsilon)\cdot \frac{6}{5}n$ transitions for all $n \ge 10$ (and at most $n + 2$ transitions for $n \le 9$)**, since $n + 2 \le \frac{6}{5}n < (1 + \varepsilon)\frac{6}{5}n$ holds for all $n \ge 10$ and all $\varepsilon > 0$. (Also clarify that the hardcoded DFA for $p \le p_0$ takes at most $\min(n, n(p, k)) + 2 \le n + 2$ transitions.)
  2. Charge the real halting transition (`tm.step(0, None, 0, None, 0)`) inside `finish()` in `verify.py`, and add an explicit check verifying `steps <= n + 2` for $n \le 9$ (including $1^n$, $\varepsilon$, and $p \le p_0$).

#### Blocking Defect 2: Malformed-Exit Transition Bounds in Section 4 (Phases 1a, 1b, 2a–4)
- **Phase 1a mid-block truncation (`PROOF.md` lines 99–103):**
  - If an input contains $M$ complete blocks followed by a valid `1` separator for block $M + 1$ and then $\dashv$ mid-block (e.g., $x = 1^p 0 (1 0^k)^M 1$), Step 2 executes the **$(M + 1)$-st decrement** before Step 3 detects $\dashv$.
  - When $M + 1 < q_1$, Lemma 2 must be applied to $M' = M + 1$ decrements, yielding $j'_{\max} = \lceil \log_2(5k(M + 2)) \rceil \le \lceil \log_2(5n + 10k) \rceil$ and decrement cost $\le 6(M + 1) + (j'_{\max})^2$ (not $6M + j_{\max}^2$).
  - When $M + 1 = q_1$ (i.e., $M = q_1 - 1$ complete blocks + truncated $q_1$-th block), $M' = q_1$ lies outside Lemma 2's hypothesis $M < q_1$: the proof should explicitly note that the first $q_1 - 1$ decrements satisfy Lemma 2 and the $q_1$-th decrement ($1 \to 0$) stops immediately at bit $0$ in $1$ transition.
- **Phase 1b malformed exit (`PROOF.md` line 117) and Phases 2a–4 malformed exits:**
  - Line 117 states *"Cost (valid or malformed exit): at most $q_1(k+1) + 6q_1 + O(p^2 + k)$ transitions."* If a malformed input rejects after only $M_2 < q_1$ blocks of Phase 1b (when $n$ can be as small as $p + 1 + q_1(k+1) + M_2(k+1) + 1$), bounding Phase 1b by $q_1(k+1)$ instead of $M_2(k+1)$ would give a total of $\approx 2q_1(k+1) \approx 2n > \frac{6}{5}n$.
  - State explicitly that a malformed exit after $M_2$ blocks in Phase 1b costs at most $M_2(k+1) + 6(M_2 + 1) + O(p^2 + k)$ (giving total $\le (1 + \frac{6}{k+1})n + O(\log^2 n + k)$ across Phases 0–1b), and similarly that any malformed exit in Phases 2a, 2b, 3, or Phase 4 Step 1 after reading $L \le n$ bits of $c_k(w)$ satisfies $n \ge 2q_1(k+1) \implies 12q_1 \le \frac{6}{k+1}n$, yielding total time $\le L + 12q_1 + O(p^2 + k) \le (1 + \frac{6}{k+1})n + O(\log^2 n + k) < (1 + \varepsilon)\frac{6}{5}n$.

#### Verified Soundness of Remaining Upper-Bound Mechanics
- **Unambiguous $0^{k+1}$ delimiters & Manchester scratchpads:** Verified across all boundaries of Gap 2 ($G_2 = 1^{p+1} 0 (10)^{16(p+1)} 1$) and Gap 3 ($G_3 = 1 (01)^{16(p+1)} 0 1^{p+1}$) during and after writing `00 S_b 00 S_q1 00` and `00 T_i 00`: maximum consecutive `0` run anywhere inside $G_2$ or $G_3$ is `4` (`1^{p+1} 0 00 01...`, `...10 00 01...`, `...10 00 0 1^{p+1}`), strictly less than $k + 1 \ge 6$. Scratchpad widths ($4p + 6$ on Tape 2, $2p + 4$ on Tape 3) fit strictly inside $32(p + 1)$ cells; $Q = 5q_1 + r_0 < 2^p$ and $\mathrm{block\_idx} \le Q - 1 < 2^p$ never overflow $p$ bits.
- **Delayed FIFO & flush:** Verified algebraically and computationally for all trailing-zero counts $s \in \{0, \dots, k\}$ in Phase 3 (and $s = 0$ in Phase 2a).
- **Phase 4 Manchester decrement & total cost:** Verified exact decrement cost $10t + 6$ per decrement stopping at pair $t$, exact sum $\sum_{t=0}^{p-1}(10t + 6)(d/2^{t+1} + 1) \le 16d + 5p^2 + p$, and total valid-input cost $|c_k(w)| + q_1(k + 29) + O(p^2 + k) \le (\frac{6}{5} + \frac{9}{k})n + O(\log^2 n + k) < (1+\varepsilon)\frac{6}{5}n$ for $k \ge \lceil 16/\varepsilon \rceil$ and $n > p_0$.

#### Minor Non-Blocking Polish Items
1. **Phase 2a trailing-zero remark (`PROOF.md` line 121):** Scanning Part 1b right-to-left always encounters the leading `1` separator of block $q_1 + 1$ immediately before Gap 2's right $0^{k+1}$, so $s = 0$ always in Phase 2a; arbitrary $s \in \{0, \dots, k\}$ occurs in **Phase 3** when scanning Part 1a left-to-right into Gap 2's left $0^{k+1}$. Clarify this in the text (the identical algorithm handles all $s \in \{0, \dots, k\}$).
2. **Stray formatting artifact (`PROOF.md` line 156):** Remove the stray `- ` mid-paragraph in `...and rejects). - In Phase 4...`.
3. **`TARGET.md` line 21 VoR date:** Align with VoR PDF p. 1 (`Received: October 11, 2011; revised: October 1st, 2012; published: October 16, 2012.`).

---

## 3. Computational & Independent Verification

- **Repo verifier:** Ran `.venv/bin/python -B -W error -u targets/ben-amram-cjtcs2012.007-twoway-speedup/verify.py` -> exit `0` (`ALL_CHECKS_PASSED`: `AST_SELF_AUDIT=PASS nodes=10521`, `BORROW_LEMMA_OK decrements=4001`, `TM_SIMULATION_OK valid=949 malformed=25`, `LB_SIGNATURE_OK distinct=254 D=7`, `ASYMPTOTIC_ALGEBRA_OK cases=7`).
- **Independent AST audit of `verify.py`:** Imports are only `ast`, `pathlib`, `sys`; `BinOp` uses only `Add`, `Mult`, `Sub`; `AugAssign` uses only `Add` (`nodes += 1` at line 60); `UnaryOp` uses only `Not`, `USub`; zero floats, zero complex/`Decimal`/`Fraction`, zero division/modulo/power/shift/bitwise ops, zero banned built-ins. Zero `__pycache__` directories under target folder.
- **Independent zero-shared-code checks (`/tmp/audit4_benamram_clean.py`):**
  - Confirmed the unconditional $n + 2$ lower bound on $x = 1^n$ vs $1^n 0 c_k(1^{2^n}) 0 0^n$ breaks Theorem 1(1) for $n \in \{0, \dots, 9\}$ and the Corollary's $1.32n$ bound for $n \in \{5, 6\}$, and confirmed `run_2_2t1_dm` omits the final halting transition (`steps = 6` on $1^5$, `1` on $\varepsilon$).
  - Independently verified Lemma 2 (including the tighter $3M + j_{\max}^2$ remark) for $k \in \{5, 7, 17, 33\}$, $p \in [4, 14]$.
  - Stress-tested `run_2_2t1_dm` on every trailing-zero count $s \in \{0, \dots, k\}$ at the ends of Parts 1a and 1b, trailing-zero indices $i \in \{0^p, 10^{p-1}, 0^{p-1}1, \dots\}$, $p = 5, k = 5$ ($q_1 = 1$), and mid-block truncations $1^p 0 (10^k)^M 1$: all outputs were exact (`True`/`False` matched $L'_k$).

---

## 4. Hygiene Audit (`TARGET.md` & `PROOF.md`)

- `parse_target_md(Path("targets/ben-amram-cjtcs2012.007-twoway-speedup/TARGET.md"))` succeeded cleanly (`slug`, `identifiers`, `status`, `owner`, `source`, `title`, `updated` parsed without error).
- `$` / `$$` parity: `TARGET.md` (`$$=2`, `$=124`, both even); `PROOF.md` (`$$=36`, `$=1214`, both even).
- Zero `file://`, `notes/`, `## Literature Check`, or API/rate-limit telemetry strings (`HTTP`, `429`, `OpenAlex`, `Semantic Scholar`, `zbMATH`, `OCv2`) remain in either `TARGET.md` or `PROOF.md`.

---

# Adversarial Audit Report (Pass 2) — `ben-amram-cjtcs2012.007-twoway-speedup`

- **Auditor:** `audit-4` (`auto` / Gemini Pro Next, blind re-audit — did not read `notes/`)
- **Verdict:** **`PASS`**

## Verification of Pass 1 Fixes

1. **Blocking Defect 1 (Small-$n$ threshold & halting transition) — RESOLVED:**
   - `PROOF.md` (Theorem 1(1), Corollary, Section 4 Phase 0 and Total Upper Bound) and `TARGET.md` now state the exact bound **at most $(1 + \varepsilon)\cdot \frac{6}{5}n$ transitions for all $n \ge 10$ (and at most $n + 2$ transitions for $n \le 9$)**, with the hardcoded $p \le p_0$ DFA bounded by $\min(n, n(p, k)) + 2 \le n + 2$, and $n + 2 \le \frac{6}{5}n < (1+\varepsilon)\frac{6}{5}n$ verified for all $n \ge 10$ and $\varepsilon > 0$.
   - `verify.py` (`finish()`, lines 390–394) now charges the real halting transition via `tm.step(0, None, 0, None, 0)` and explicitly asserts `steps <= n + 2` across all $p \in \{1, 2, 3, 4\}$ and all small lengths $n \in \{0, \dots, 9\}$ (`0^n`, `1^n`, `1 0^{n-1}`). Independent clean-room check confirmed `steps == 2` on `[]`, `7` on `1^5`, `11` on `1^9`, and `12` on `1^{10}`.
2. **Blocking Defect 2 (§4 malformed-exit bounds) — RESOLVED:**
   - Phase 1a (`PROOF.md` lines 98–104) now explicitly separates Step 1 exits ($M$ decrements) from Step 3 mid-block exits ($M + 1 < q_1$ via Lemma 2 on $M' = M + 1$, and $M + 1 = q_1$ where the $q_1$-th decrement $1 \to 0$ takes $1$ transition), bounding total time by $(1 + \frac{6}{k+1})n + (\lceil \log_2(5n + 10k) \rceil)^2 + k + 11 < (1 + \varepsilon)\frac{6}{5}n$.
   - Phase 1b (`PROOF.md` lines 121–125) now bounds malformed exits after $M_2$ blocks by $M_2(k+1) + 6(M_2 + 1) + O(p^2 + k)$, giving total time $\le (1 + \frac{6}{k+1})n + O(\log^2 n + k) < (1 + \varepsilon)\frac{6}{5}n$.
   - Total Upper Bound (`PROOF.md` lines 163–166) now explicitly bounds malformed exits in Phases 2a, Gap 3, 2b, 3, and Phase 4 Step 1 after reading $L \le n + 1$ cells using $n \ge p + 1 + 2q_1(k+1) \implies 12q_1 \le \frac{6}{k+1}n$, yielding total time $\le L + 12q_1 + O(p^2 + k) \le (1 + \frac{6}{k+1})n + O(\log^2 n + k) < (1 + \varepsilon)\frac{6}{5}n$.
3. **Minor polishes — RESOLVED:**
   - `odd k >= max(5, ceil(16 / eps))` and `6/(k+1) < 3*eps/8 < 6*eps/5` verified; Phase 0 cost updated to $p + 3$; Gap 2 inner zero-run corrected to $\le 1$; Phase 2a ($s = 0$) vs. Phase 3 ($s \in \{0, \dots, k\}$) clarified; stray `- ` removed; `TARGET.md` VoR revision date aligned verbatim with p. 1 of the compiled *CJTCS* VoR PDF (`submitted October 11, 2011; revised October 1, 2012; published October 16, 2012`).

## Re-Run Verification & Hygiene Receipts

- `.venv/bin/python -B -W error -u targets/ben-amram-cjtcs2012.007-twoway-speedup/verify.py`: exit `0`, `AST_SELF_AUDIT=PASS nodes=10642`, `BORROW_LEMMA_OK decrements=4001`, `TM_SIMULATION_OK valid=1039 malformed=25`, `LB_SIGNATURE_OK distinct=254 D=7`, `ASYMPTOTIC_ALGEBRA_OK cases=7`, `ALL_CHECKS_PASSED`.
- Independent AST audit of `verify.py`: imports `['ast', 'pathlib', 'sys']`, `BinOp` strictly `['Add', 'Mult', 'Sub']`, `AugAssign` strictly `['Add']`, `UnaryOp` strictly `['Not', 'USub']`, zero floats/complex/`Decimal`/`Fraction`/banned ops or names. Zero `__pycache__` directories.
- Hygiene: `parse_target_md` clean (`updated: 2026-12-26T06:33:00Z`), balanced delimiters (`TARGET.md`: `$$=2`, `$=128`; `PROOF.md`: `$$=40`, `$=1314`), zero `file://`/`notes/`/`## Literature Check`/API telemetry leaks.
- **Final Verdict:** **`PASS`** (zero remaining mathematical gaps, overclaims, or hygiene defects).
