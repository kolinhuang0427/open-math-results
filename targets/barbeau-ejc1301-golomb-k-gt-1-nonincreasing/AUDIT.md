# Adversarial Audit Report (Pass 2): `barbeau-ejc1301-golomb-k-gt-1-nonincreasing`

- **Auditor:** `audit-3` (blind Pro `auto` audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts about this target were not consulted)
- **Pass-1 timestamp (UTC):** `2026-12-26T00:39:01Z` (`NEEDS_FIX` — statement-level `<` vs `\le` typo in `PROOF.md` Lemma 2(3))
- **Pass-2 timestamp (UTC):** `2026-12-26T00:42:42Z` (`PASS`)
- **Target directory:** `targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing/`
- **Files audited:** `TARGET.md`, `PROOF.md`, `verify.py` (none edited by auditor)
- **Primary source verified:** Edward J. Barbeau, John Chew, and Stephen Tanny, *A Matrix Dynamics Approach to Golomb's Recursion*, *The Electronic Journal of Combinatorics* **4** (1997), `#R16`, 11 pp.; compiled VoR PDF (`196,398` bytes, `11` pages, SHA-256 `c29e73c67a6f69e2feaf0aee5395fdbcb27626b603e56fd04cbfdf81dc77606e`), OJS landing page (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16`), DOI redirect (`https://doi.org/10.37236/1301`), and Crossref API (`https://api.crossref.org/works/10.37236/1301`).
- **Verdict:** **`PASS`**

---

## 1. Pass-2 Verification of Fixes

Both the Pass-1 blocking defect and the optional polish item (`#3460`) were cleanly fixed in `#3463` and independently re-verified:

1. **`PROOF.md` line 59 (Lemma 2(3)):** Updated to
   $$-3 \le -3(2 - \rho)^j < \delta_{m, j} < 0 \qquad \text{for all } m \ge 1,\ j \ge 0,$$
   resolving the false strict inequality `-3 < -3` at $j = 0$ and matching the proof on line 68 (`$-3 \le -3(2 - \rho)^j < \delta_{m, j} < 0$, with strict left inequality $-3 < \delta_{m, j}$ in all cases`).
2. **`verify.py` lines 22–23 docstring:** Synced to `for all n in [1..2000] for k = 2..5 (and n in [1..1000] for k = 6..8)`, matching `main()` (lines 227–230).

---

## 2. Primary-Source Metadata, License, and Verbatim Statement Verification

1. **Bibliographic metadata & license:**
   - Authors: `Edward J. Barbeau`, `John Chew`, and `Stephen Tanny` (Department of Mathematics, University of Toronto).
   - Title: *A Matrix Dynamics Approach to Golomb's Recursion*.
   - Venue / Pages / Dates: *The Electronic Journal of Combinatorics* **4** (1997), `#R16`, 11 pp. (verified from compiled PDF pp. 1–11; PDF p. 1 dates: `Submitted: February 10, 1997; Accepted: July 14, 1997`; Crossref/OJS `published: 1997-07-14`). Exact match with `TARGET.md`.
   - DOI & `vor_url`: `doi:10.37236/1301` (`HTTP/2 302` → `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v4i1r16`), matching `TARGET.md` `vor_url` verbatim. Direct PDF at `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r16/pdf`.
   - License & paywall check: Diamond-OA journal VoR under pre-2018 *E-JC* publication release agreement (zero paywalled journal extension).
2. **Verbatim problem statement, initial conditions, and definitions:**
   - PDF p. 2 (Section 1):
     `b(b(n) + kn) = 2b(n) + kn` `(1)` with initial conditions `b(1) = 1 and b(2) = 3 for k = 1 and b(2) = 2 for k > 1`, where $k$ is a fixed positive integer parameter and $n \in \mathbb{Z}_{\ge 1}$. Exact match with `TARGET.md`.
   - PDF p. 10 (immediately after Proposition 4):
     > For $k > 1$, we believe that a similar approach will lead to a solution to (1) which is not eventually increasing.
     Character-for-character match with `TARGET.md` line 23.
   - **Default Beatty function & scope check:** On pp. 2, 4, and 5 the paper establishes that $B_{k,\alpha}(n) = \lfloor n\rho + \alpha \rfloor$ solves (1) for every $0 \le \alpha \le 1$, including Fraenkel's solution $B_{k,0}(n) = \lfloor n\rho \rfloor$ and $B_k = B_{k,1/2}(n) = \lfloor n\rho + 0.5 \rfloor$. Section 3 (p. 6, eq. (6)) uses $B_k$ as default for $k=1$, whereas for $k = 2, 3$ we verified $B_2(2) = \lfloor 2\sqrt{2} + 0.5 \rfloor = 3 \neq 2$ and $B_3(2) = \lfloor \sqrt{13} - 0.5 \rfloor = 3 \neq 2$. Using $f_k = B_{k,0}$ yields $b(1) = 1$ and $b(2) = 2$ for every $k \ge 2$ and solves the p. 10 question verbatim; `TARGET.md` explicitly discloses this choice and disclaims $B_{k,1/2}$ for $k = 2, 3$ as well as the Section 4 generalizations (p. 10).

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Every lemma, step, quantifier, and edge case in `PROOF.md` is **mathematically airtight**:

1. **Lemma 1:** For $k \ge 2$, $(k+1)^2 - (k^2+4) = 2k - 3 \ge 1 > 0$, so $k^2 < k^2 + 4 < (k+1)^2$, giving irrationality of $\rho = \frac{2 - k + \sqrt{k^2+4}}{2}$, $1 < \rho < \frac{3}{2}$, and $\frac{1}{2} < 2 - \rho < 1$. Hence $f_k(1) = 1$, $f_k(2) = 2$, $f_k(n) \ge n$, $f_k(n+1) - f_k(n) \in \{1, 2\}$, $f_k(n+2) - f_k(n) \le 3$, and $g_k(x+1) - g_k(x) \ge k + 1 \ge 3$ with $g_k(x) > x$. Equation (2), $v' - \rho u' = (2 - \rho)(v - \rho u)$, follows identically from $\rho^2 + (k-2)\rho - k = 0$ and immediately implies $f_k(g_k(n)) = 2f_k(n) + kn$. For any $w \ge 2$, $d_1 + d_2 \le 3$ with $d_1, d_2 \in \{1, 2\}$ forces $\min(d_1, d_2) = 1$, giving $u \in \{w, w+1\}$ with $f_k(u) - f_k(u-1) = 1$. **Valid.**
2. **Construction and Lemma 2:**
   - Because $0 < 2 - \rho < 1$, a finite $J \ge 1$ with $3(2 - \rho)^J < 1$ exists for every fixed $k \ge 2$.
   - Lemma 2(1)–(2): Induction yields $x_m \ge 2$, $g_k(x_m) \ge 2k+2 \ge 6$, $u_m \ge 7$, $v_m \ge 5$, strict orbit growth $u_{m,j+1} > u_{m,j}$ and $v_{m,j+1} > v_{m,j}$, and the strict chain $2 < u_1 - 1 < u_{1,0} < \dots < u_{1,J} < x_2 < u_2 - 1 < u_{2,0} < \dots$ (using $x_{m+1} < g_k(x_{m+1}) = w_{m+1} - 1 \le u_{m+1} - 1$). **Valid.**
   - Lemma 2(3): Line 59 and proof on line 68 establish $-3 \le -3(2-\rho)^j < \delta_{m,j} < 0$ (with strict $-3 < \delta_{m,j}$ for all $j \ge 0$, including $j = 0$). **Valid.**
   - Lemma 2(4): For $j \ge J$, $-1 < -3(2-\rho)^J \le -3(2-\rho)^j < \delta_{m,j} < 0$ forces $v_{m,j} = \lfloor \rho u_{m,j} \rfloor = f_k(u_{m,j})$. **Valid.**
   - Lemma 2(5): If $v_{m,j} \neq f_k(u_{m,j})$, then $0 \le j \le J - 1$. At $j = 0$, $g_k(x_m) < u_m \le g_k(x_m) + 2 < g_k(x_m + 1)$ gives $u_m \notin I_k$. At $1 \le j \le J - 1$, $\delta_{m,j} < -1$ implies $-3 < \delta_{m,j-1} < -1$; since $k + \rho > 3$ for all $k \ge 2$, both $u_{m,j} < k u_{m,j-1} + f_k(u_{m,j-1}) = g_k(u_{m,j-1})$ and $u_{m,j} > (k+\rho)(u_{m,j-1} - 1) > g_k(u_{m,j-1} - 1)$ hold (with $u_{m,j-1} - 1 \ge 6 \ge 1$), forcing $u_{m,j} \notin I_k$. **Valid.**
3. **Theorem 1:**
   - *Well-definedness:* Any putative conflict $(u_{m,j}, v_{m,j})$ vs $(u_{m',j'}, v_{m',j'})$ with $u_{m,j} = u_{m',j'}$ and $v_{m,j} \neq v_{m',j'}$ forces (WLOG) $v_{m,j} \neq f_k(u_{m,j})$, so $0 \le j \le J - 1$ and $u_{m,j} \notin I_k$. If $0 \le j' \le J$, strict ordering in Lemma 2(2) forces $(m,j) = (m',j')$; if $j' \ge J+1$, Lemma 2(4) forces $u_{m',j'} = g_k(u_{m',j'-1}) \in I_k$, contradiction. **Valid.**
   - *Initial conditions, recurrence (1), infinitely many decreases:* Every $u_{m,j} \ge 7 > 2$ gives $b(1)=1$, $b(2)=2$. Both branches of (1) (in $D_k(S_k)$ vs not in $D_k(S_k)$, using Lemma 2(5) on $n' = g_k(n) \in I_k$) are exhaustive and exact. For every $m \ge 1$, $u_m - 1$ avoids $\{u_{m',j} : 0 \le j \le J\}$ by Lemma 2(2) and agrees with $f_k$ on any $j \ge J+1$ by Lemma 2(4), so $b(u_m - 1) = f_k(u_m - 1)$, while $b(u_m) = f_k(u_m) - 2 = b(u_m - 1) - 1 < b(u_m - 1)$ along $7 \le u_1 < u_2 < \cdots$. **Valid.**

---

## 4. Verification Script, AST, Hygiene, and Clean-Room Checks (Pass 2 Re-Run)

1. **Author `verify.py` execution (`236` lines):**
   Command: `.venv/bin/python -B -W error -u targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing/verify.py` (exit `0`):
   ```text
   AST_SELF_AUDIT=PASS
   LEMMA1_OK k=2..8 n=1..200
   K_OK k=2 J=3 seeds=3 u1=7 u2=816 rec_n=2000
   K_OK k=3 J=4 seeds=3 u1=9 u2=12164 rec_n=2000
   K_OK k=4 J=5 seeds=3 u1=11 u2=214726 rec_n=2000
   K_OK k=5 J=6 seeds=3 u1=13 u2=4377549 rec_n=2000
   K_OK k=6 J=7 seeds=2 u1=15 u2=101207288 rec_n=1000
   K_OK k=7 J=8 seeds=2 u1=17 u2=2616125470 rec_n=1000
   K_OK k=8 J=9 seeds=2 u1=19 u2=74756382218 rec_n=1000
   ALL_CHECKS=PASS
   ```
2. **External AST audit of `verify.py`:**
   - Imports: `['ast', 'pathlib']` only (`import_froms: []`).
   - Exact-integer operators reported explicitly: `ast.RShift` (`>> 1`) on 2 lines only — line `62` (`mid = lo + ((hi - lo + 1) >> 1)` in `f_beatty`) and line `84` (`mid = lo + ((hi - lo) >> 1)` in `in_image_gk`).
   - Zero `Div`, `FloorDiv`, `Mod`, `Pow`, `LShift`, `divmod`, `pow`, `round`, `float`, `complex`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`, or float/complex literals.
3. **YAML front matter (`tools/gen_index.parse_target_md`) and hygiene:**
   - `parse_target_md` cleanly parses all `HEADER_KEYS`: `slug='barbeau-ejc1301-golomb-k-gt-1-nonincreasing'`, `status='candidate'`, `owner='scout-2'`, `updated='2026-12-26T00:13:40Z'`, `identifiers=['doi:10.37236/1301']`, flat `source:` with zero `\"`, `outcome: proved` present in YAML, `contested=False`, no `CONTESTED.md`.
   - `TARGET.md`: `$$=2` (even), `$=164` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `PROOF.md`: `$$=28` (even), `$=536` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `__pycache__` count: `0`.
4. **Independent zero-shared-code clean-room verification (`/tmp/audit3_barbeau_cleanroom.py`):**
   Executed `.venv/bin/python -B -W error -u /tmp/audit3_barbeau_cleanroom.py` (exit `0`), using `math.isqrt`, exact algebraic tracking in $\mathbb{Z}[\sqrt{k^2+4}]$, and an 80-digit `Decimal` cross-check of $J_k$ for $k = 2..20$, verifying Lemma 1 ($k = 2..15$, $n = 1..500$), full orbit/well-definedness/sandwich/drop/recurrence checks for $k = 2..12$ (including post-settlement tails up to $J_k + 4$, all $n \le 5000$ for $k = 2..6$ and $n \le 2000$ for $k = 7..12$, plus direct recurrence checks at every orbit node and seed neighborhood):
   ```text
   CR_LEMMA1_EXT=PASS k=2..15 n=1..500
   CR_J_EXACT_DEC80=PASS k=2..20 J_2=3 J_10=11 J_20=22
   CR_CONSTRUCTIONS=PASS ks=2..12 count=11
   CR_BARBEAU_ALL=PASS
   ```

---

## 5. Verdict

**`PASS`** — Pass-1 defect and docstring polish resolved; primary-source *E-JC* VoR PDF, canonical `vor_url`, diamond-OA license, initial conditions, and verbatim p. 10 conjecture are verified; the full proof for all $k \ge 2$ in `PROOF.md` is airtight; `verify.py` and the independent clean-room verifier both pass; and `TARGET.md` passes all `gen_index` and hygiene checks. Ready for independent Gate 3 novelty audit (`watch-1`; `watch-4` excluded).
