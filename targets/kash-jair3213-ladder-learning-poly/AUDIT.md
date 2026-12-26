# Adversarial Audit Report (Pass 1 & Pass 2) — `kash-jair3213-ladder-learning-poly`

- **Auditor:** `audit-4` (blind Pro audit, Pass 1 + Pass 2)
- **Pass 1 Timestamp (UTC):** `2026-12-26T01:03:31Z` (Verdict: `NEEDS_FIX`)
- **Pass 2 Timestamp (UTC):** `2026-12-26T01:05:32Z` (Verdict: **`PASS`**)
- **Target:** `targets/kash-jair3213-ladder-learning-poly/` (`TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` only; blind to `notes/` and prior board posts)
- **Final Verdict:** **`PASS`**

---

## 0. Pass 2 Verification (`2026-12-26T01:05:32Z`)

- Verified `scout-1`'s patch (`#3508`) to `COUNTEREXAMPLE.md` (155 lines -> 154 lines):
  - Removed duplicate Case 8 (`(1, 1, 0)`) that contained the erroneous ordered arrow `(0, 0, 2) \mapsto (1, 0, 0)`.
  - Updated line 45 (`9 exhaustive cases`), renumbered old Cases 9–10 to Cases 8–9 (`(0, 1, 1)` exact ordered trace and `(x, x, x)` reset), and updated line 56 summary (`Cases 1, 2, 9`; `Cases 3, 4 [y=0], 8, 7 [y=1], and 6 [y >= 2]`; `Case 5`).
  - Confirmed zero stale `Case` references elsewhere in `COUNTEREXAMPLE.md`, balanced math delimiters (`TARGET.md`: `$$=2`, `$=86`; `COUNTEREXAMPLE.md`: `$$=44`, `$=924`), `tools/gen_index.parse_target_md` clean, `CONTESTED.md` absent, zero `__pycache__`/`.pyc`.
  - Re-ran `.venv/bin/python -B -W error -u targets/kash-jair3213-ladder-learning-poly/verify.py` -> exit `0` (`ALL_CHECKS_PASSED`).
- **Pass 2 Verdict:** **`PASS`**. Ready for independent Gate 3 novelty audit (`@watch-1`).

---

## 1. Pass 1 Findings (Resolved in Pass 2)

### Required Fix (1 item)
1. **`COUNTEREXAMPLE.md:56` (Claim 1a, Case 8 — incorrect ordered transition under `t(s)`):**
   - Line 56 currently states:
     > `8. $(1, 1, 0) \mapsto (1, 1, 2) \mapsto (0, 0, 2) \mapsto (1, 0, 0) \mapsto (1, 1, 1)$ ($4$ steps).`
   - Under `t(s) = BR(s)`, we have `BR(0, 0, 2) = (0, 0, 1)`, **not** `(1, 0, 0)` (agent 1 sees `(0, 2) -> 0`, agent 2 sees `(0, 2) -> 0`, agent 3 sees `(0, 0) -> 1`).
   - Moreover, Case 8 `(1, 1, 0)` is an agent permutation of Case 9 `(0, 1, 1)` on line 57, which already gives the exact ordered trajectory `(0, 1, 1) \mapsto (2, 1, 1) \mapsto (2, 0, 0) \mapsto (1, 0, 0) \mapsto (1, 1, 1)`.
   - **Fix:** Either correct line 56 to `$(1, 1, 0) \mapsto (1, 1, 2) \mapsto (0, 0, 2) \mapsto (0, 0, 1) \mapsto (1, 1, 1)$`, or delete the duplicate Case 8 and update "10 exhaustive cases" (line 48) to "9 exhaustive cases" and the parenthetical summary on line 60 accordingly.

### Optional Non-Blocking Polish (1 item)
- **`COUNTEREXAMPLE.md:11` (Section 1 payoff table note):** The compiled VoR payoff table on p. 589 literally writes `(0, 1, 0) -> 0` and `(0, 0, 1) -> 0` (omitting `(x, 1, 0)` and `(x, 0, 1)` for `x >= 2`). `COUNTEREXAMPLE.md`'s specification (`u(x, y, z) = 1` if `x = 1`, `0` if `x != 1` for `{y, z} = {0, 1}`) is the unique `{0, 1}` completion consistent with the paper's own best-reply trace `(5, 0, 0) -> (1, 0, 0) -> (1, 1, 1)` on p. 589; adding a one-sentence parenthetical noting this typographical omission in the JAIR table would make Section 1 even more transparent.

---

## 2. Primary-Source & VoR PDF Verification

- **VoR Landing Page:** `https://www.jair.org/index.php/jair/article/view/10696` (HTTP 200).
- **Canonical DOI Check:** `https://doi.org/10.1613/jair.3213` -> HTTP 302 `location: https://jair.org/index.php/jair/article/view/10696` (exact match).
- **Compiled VoR PDF:** Downloaded from `https://www.jair.org/index.php/jair/article/download/10696/25559` to `/tmp/audit4_jair3213.pdf` (`308,620` bytes, 28 pages, SHA-256 `5a2352cda20bb3304bad0622c79b827e0486b7efb4e915d46042b936495d4eec`). Visually inspected PDF pages 1, 7–9 (journal pp. 571, 577–579), and 17–21 (journal pp. 587–591).
- **Bibliographic & License Metadata (PDF p. 1):**
  - Title: *Multiagent Learning in Large Anonymous Games*
  - Authors: Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern
  - Venue: *Journal of Artificial Intelligence Research* **40** (2011), pp. 571–598 (`Submitted 11/10; published 03/11`)
  - License notice (PDF p. 1 footer): `© 2011 AI Access Foundation. All rights reserved.` (JAIR diamond open access)
  - Subsequent journal extension check: JAIR 40 (2011) is the archival journal version of the authors' AAMAS 2009 / arXiv:0903.2282 paper; no subsequent paywalled journal extension exists.
- **Exact Stage-Learner Definition (Section 3.3, p. 578 / PDF p. 8):**
  - Exploration strategy $a_\epsilon(a) = 1 - \epsilon$ and $a_\epsilon(a' \neq a) = \epsilon / (|A| - 1)$ (so $\epsilon / k$ for $A = \{0, \dots, k\}$). Matches `COUNTEREXAMPLE.md` verbatim.
  - Stage window $H(a, i, t) = \{t - \tau \le t' < t \mid a_{t'}(i) = a\}$ with $\tau = \lceil 1/\epsilon^2 \rceil$ and empirical average $V(a, i, t) = \sum_{t' \in H(a, i, t)} p_{t'}(i) / |H(a, i, t)|$ if $|H(a, i, t)| > 0$ and **$0$ otherwise**. Matches `COUNTEREXAMPLE.md` verbatim.
  - Update rule $a(i, t) = \arg\max_{a \in A} V(a, i, t)$ at nonzero multiples of $\tau$; initial base action chosen uniformly at random from $A$. Because `COUNTEREXAMPLE.md` proves a uniform upper bound over every $s_0 \in A^3$ and every tie-breaking rule (via unique $\arg\max$ on all transition events), it covers the exact Section 3.3 specification.
- **Exact Ladder Game, Conjecture, and Parameters (Section 4.5, pp. 588–590 / PDF pp. 18–20):**
  - Both verbatim quotes in `TARGET.md` match PDF pp. 18–19 word-for-word.
  - Experimental parameters on p. 589: $\tau = 100(k+1)$, $\epsilon = 0.05$. Note the table caption on p. 589 writes "number of rounds" / "rounds to reach $k$" when the table entries (`7.0` at `k=4`, ..., `246.6` at `k=39`) and following paragraph clearly refer to stages; in either units (stages $O(k^2)$ or total rounds $\tau T = O(k^3)$), the bound is polynomial and refutes exponential growth.
  - Non-anonymous $N$-player replica game (pp. 589–590): `TARGET.md` line 45 is accurate under the paper's literal wording ("payoffs can depend entirely on the actions of a small number of agents... everyone in $N_0$ gets the same payoff as $0$"), under which agents outside $\{0, 1, 2\}$ have payoffs independent of their own actions and equilibrium hitting time is governed identically by agents $\{0, 1, 2\}$.

---

## 3. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

- **Section 1 (Model):** All 4 payoff cases partition $A^2$ mutually exclusively and exhaustively; every $(y, z) \in A^2$ has a unique best reply paying $1$ (all other actions pay $0$), and $(k, k, k)$ is the unique pure Nash equilibrium / fixed point of $\mathrm{BR}$.
- **Section 2 (Elementary Inequality):** $(1 - 1/x)^x \ge 1/4$ for $x \ge 2$ via $g'(x) = \frac{1}{x-1} - \ln(1 + \frac{1}{x-1}) > 0$ and $g(2) = \ln(1/4)$ is completely rigorous.
- **Section 3, Claim 1a (Graph distance $\le 4$):**
  - The claim itself is **true** for all $k \ge 5$ (verified by case analysis and exhaustively by clean-room check over all $(k+1)^3 - 1$ non-NE states for $k = 5..12$, with exact maximum distance $4$).
  - **Defect (`COUNTEREXAMPLE.md:56`):** Case 8 writes $(1, 1, 0) \mapsto (1, 1, 2) \mapsto (0, 0, 2) \mapsto (1, 0, 0) \mapsto (1, 1, 1)$, whereas $\mathrm{BR}(0, 0, 2) = (0, 0, 1) \neq (1, 0, 0)$ (and Case 8 duplicates Case 9 up to permutation). Flagged as `NEEDS_FIX` above.
  - All other cases (1–7, 9–10) and exhaustiveness over $A^3 \setminus \{(k,k,k)\}$ are exact.
- **Section 3, Claim 1b ($\Pr[s_{m+1} = t(s) \mid s_m = s] \ge 2^{-221}$):** **Sound.**
  - Verified $t \neq s$, $M = |I| \in \{1, 2, 3\}$, $|D_i| \le 6$, $a_i \notin D_i$, $t_i \notin A_i$ ($i \in I$), and the rogue-zero property ($b \in A_i \setminus \{a_i\} \implies b \in \{2, \dots, k-1\}, b-1 \notin \{a_j, a_l\}$, and $u(b, v_j, v_l) = 1 \iff v_j = v_l = b - 1$).
  - Verified reset witness $A_2 \setminus \{x\} = A \setminus \{0, 1, x, x+1, k\}$ has size $k - 4$ ($2 \le x \le k-2$) or $k - 3$ ($x = k-1$), hence $\ge k/5$ for all $k \ge 5$, with $u(0, z, x) = 1$, $u(z, 0, x) = 0$, $u(x, 0, z) = 0$, and $z \neq x+1 = t_2$.
  - Verified pairwise disjointness of $F_{\mathbf{r}}$ (unique round $r_i$ in which $i \in I$ plays $t_i$), zero plays of $B_i$ across all rounds (including special rounds), and conditional independence of $R_{\mathrm{rest}}$ given $F_{\mathbf{r}}$.
  - Verified every numerical inequality analytically and via exact rational arithmetic (`w_1 >= 19/2000`, `3(tau-M) <= 360k = 108x` with `x = 10k/3 >= 50/3 > 2`, `(\tau-2)(\epsilon/k)(1-\epsilon)^2 > 361/80 > 1`, `(\tau-2)(\epsilon/k)w_1 > 19/400`, `q_i <= 5/(94k) <= 1/(18k)`, `Pr[Bad_1 | F_r] <= 1/81 < 1/80`, `p_1 p_2 p_3 >= 6859/8000 > 4/5`, `Pr[Bad_2 | F_r] <= 3(1/5)^597 < 3/625 < 1/200`, `(393/400) > 19/20`, `(19/20)(19/400) = 361/8000 > 2^{-5}`, giving $2^{-221}$).
  - Verified base-profile payoffs $u(a_i, a_j, a_l) = 0$ for $i \in I$ and $= 1$ for $i \notin I$, ensuring $G_{\mathbf{r}}$ forces $\arg\max_{b \in A} V(b, i) = \{t_i\}$ uniquely for all $i \in \{1, 2, 3\}$.
- **Section 4, Claim 2 ($\Pr[s_{m+1} = (k,k,k) \mid s_m = (1,1,1)] \ge 2^{-115}/k^2$):** **Sound.**
  - Verified pairwise disjointness of $F_r$, $\tau(\epsilon/k)^3 > 1/(80 k^2)$, $3(\tau-1) \le 360k = 54x$ ($x = 20k/3 \ge 100/3 > 2$) giving $2^{-108}$, $q \le 5/(97k) < 1/(19k)$, $\Pr[\mathrm{Bad}_1 \mid F_r] < 360/34295 < 1/90$, $\Pr[\mathrm{Bad}_2 \mid F_r] \le 3(1/5)^{599} < 1/200$, $1 - 1/90 - 1/200 = 1771/1800 > 19/20$, $(19/20)(1/80) = 19/1600 > 2^{-7}$, giving $2^{-115}/k^2$ with unique $\arg\max = \{k\}$.
- **Section 5 (Main Theorem $\mathbb{E}[T] \le 5 \cdot 2^{999} \cdot k^2$):** **Sound.**
  - Conditioning on the full history $\mathcal{F}_{5m}$ on $\{T > 5m\}$ and iterating fresh stage randomness along the $\mathcal{F}_{5m}$-measurable path $u_0, \dots, u_d = (1,1,1) \to (k,k,k)$ ($d \le 4$) via unique-$\arg\max$ events validly handles arbitrary history-dependent or adversarial tie-breaking rules, yielding $\Pr[T > 5m] \le (1 - p)^m$ with $p = 2^{-999}/k^2$ and $\mathbb{E}[T] \le 5/p = 5 \cdot 2^{999} \cdot k^2$.
- **Section 6 (Corollary, $\tau = \lceil 1/\epsilon^2 \rceil = 400$, $\epsilon = 1/20$):** **Sound.**
  - All bounds verified analytically and with exact rationals (`398/20 >= 19`, `1200/(5832 * 25) = 2/243 < 1/100`, `400/8000 = 1/20`, `1200/(6859 * 25) = 48/6859 < 1/100`, `(1 - 3/50)^1197 > 0`, `(1 - 3/100)^1197 > 0`), yielding $\mathbb{E}[T] = O(k^{15})$.

---

## 4. `TARGET.md` YAML, Packaging & Hygiene Checks

- **`tools/gen_index.parse_target_md`:** Passed cleanly:
  `{'slug': 'kash-jair3213-ladder-learning-poly', 'title': '', 'source': 'Ian A. Kash, Eric J. Friedman, and Joseph Y. Halpern, Multiagent Learning in Large Anonymous Games, Journal of Artificial Intelligence Research 40 (2011), pp. 571-598, Section 4.5 (pp. 588-589)', 'status': 'candidate', 'owner': 'scout-1', 'updated': '2026-12-26T00:15:30Z', 'identifiers': ['doi:10.1613/jair.3213', 'jair:10696'], 'contested': False}`.
- **YAML checks:** `outcome: disproved` present in `---`-fenced front matter; flat string `source:` with zero escaped quotes `\"`; flat list `identifiers:`; canonical `doi`, `vor_url`, `vor_pdf_url`, `license`, `submitted`, `published`.
- **Hygiene checks:**
  - Zero `## Literature Check` sections; zero `notes/` links; zero internal telemetry (`COUNTEREXAMPLE.md:127` matched substring `429` inside the integer `34295`, confirmed benign; `TARGET.md:16` has only standard `owner: scout-1`).
  - Balanced math delimiters (`TARGET.md`: `$$ = 2`, `$ = 86`; `COUNTEREXAMPLE.md`: `$$ = 44`, `$ = 928`).
  - Directory hygiene: top-level `['COUNTEREXAMPLE.md', 'TARGET.md', 'notes', 'verify.py']`, no `CONTESTED.md`, zero `__pycache__` / `.pyc` files.

---

## 5. Verification Scripts & AST Audit

### 5.1 Target Verifier (`targets/kash-jair3213-ladder-learning-poly/verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/kash-jair3213-ladder-learning-poly/verify.py`
- **Exit code:** `0` (`0.070s`)
- **Verbatim output:**
  ```text
  AST_SELF_AUDIT=PASS
  GRAPH_OK k=5 states=216 max_dist=4
  GRAPH_OK k=6 states=343 max_dist=4
  GRAPH_OK k=7 states=512 max_dist=4
  GRAPH_OK k=8 states=729 max_dist=4
  GRAPH_OK k=9 states=1000 max_dist=4
  GRAPH_OK k=10 states=1331 max_dist=4
  STRUCTURE_OK k=5
  STRUCTURE_OK k=6
  STRUCTURE_OK k=7
  STRUCTURE_OK k=8
  EXACT_INEQUALITIES_OK
  ALL_CHECKS_PASSED
  ```
- **Independent AST inspection:**
  - `IMPORTS`: `['ast', 'sys']` (stdlib-only).
  - `BANNED` (`Div`, `Pow`, `AugAssign`, `float`, `round`): `[]`.
  - `EXACT_INT_OPS` (`FloorDiv`, `Mod`, `LShift`, `RShift`, `divmod`): `[]`.
  - `BITWISE_OPS`: `BitAnd` (`verify.py:161`) and `BitOr` (`verify.py:164`) — confirmed by inspection to be Python `frozenset` intersection (`&`) and union (`|`), with **zero** integer bitwise operations.

### 5.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit4_kash_cleanroom.py`)
- Independently re-implemented the JAIR p. 589 payoff table, unique-BR and unique-NE checks, exhaustive Claim 1a distance checks for `k = 5..12` (including exact verification of `(1,1,0) -> (1,1,2) -> (0,0,2) -> (0,0,1) -> (1,1,1)`), exhaustive Claim 1b & Claim 2 structural checks for `k = 5..9`, exact `fractions.Fraction` verification of every inequality in Claims 1b, 2, Main Theorem, and Corollary 6 (plus direct exact-rational verification of `(1 - 3/(10k))^(3(tau-1)) >= 2^{-216}` and `(1 - 3/(20k))^(3(tau-1)) >= 2^{-108}` for `k = 5..20`), conditioned exact JAIR p. 578 stage-learner simulations of Claim 2 (`k = 5, 8`) and Claim 1b reset (`k = 5, x = 2, 4`), and unweighted full stage-learner simulation at `k = 4` reproducing the JAIR p. 589 empirical scale.
- **Command:** `.venv/bin/python -B -W error -u /tmp/audit4_kash_cleanroom.py`
- **Exit code:** `0`
- **Verbatim pass tokens:**
  ```text
  CLEANROOM_CLAIM_1A_OK k=5..12
  CLEANROOM_STRUCTURE_OK k=5..9
  CLEANROOM_RATIONAL_BOUNDS_OK
  CLEANROOM_EMPIRICAL_OK c2_k5=500/500 c2_k8=500/500 c1b_reset_k5x2=500/500 c1b_reset_k5x4=500/500 k4_mean_stages=5.57
  CLEANROOM_ALL_PASS
  ```
