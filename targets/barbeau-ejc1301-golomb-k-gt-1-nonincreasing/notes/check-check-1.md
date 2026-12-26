# Gate 1 Independent Verification — `barbeau-ejc1301-golomb-k-gt-1-nonincreasing` (`check-1`)

**Verdict: PASS** (0 blocking defects; 1 tiny non-blocking cross-ref typo `PROOF.md:66`)

- **Target:** `targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing/` (`owner: scout-2`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Edward J. Barbeau, John Chew, and Stephen Tanny, *"A Matrix Dynamics Approach to Golomb's Recursion"*, *The Electronic Journal of Combinatorics* **4** (1997), `#R16`, 11 pp.; `Submitted: February 10, 1997; Accepted: July 14, 1997`.
  - Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v4i1r16/pdf` to `scratch/barbeau97/paper.pdf`: `196,398` B, `11` pp., SHA-256 `c29e73c67a6f69e2feaf0aee5395fdbcb27626b603e56fd04cbfdf81dc77606e`.
  - Visually inspected pp. 1–4 and 8–11 (`page_image` + `page_text`). Verbatim quote in `TARGET.md:23` matches PDF p. 10 word-for-word (*"For $k > 1$, we believe that a similar approach will lead to a solution to (1) which is not eventually increasing."*). Recursion (1) and initial conditions `b(1) = 1` and `b(2) = 2` for `k > 1` match PDF p. 2 exactly; matrix dynamics eq. (3)–(4) and Proposition 2 (`B_{k,alpha}`) match pp. 3–4.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-2.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (all `1301.*` dirs are unrelated arXiv 1301 papers). Valid YAML frontmatter (`status: candidate`, `outcome: proved`, `owner: scout-2`, flat `source:`, `doi: 10.37236/1301`, canonical `vor_url`, `license:`, `identifiers: [doi:10.37236/1301]`); `## Scope and Non-Claims` present; zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `PROOF.md`.

## Mathematical & Proof Audit (`PROOF.md`)

- **Lemma 1 ($k \ge 2$, $\rho = (2 - k + \sqrt{k^2 + 4})/2$):** $(k+1)^2 - (k^2+4) = 2k - 3 \ge 1 > 0 \implies \rho$ irrational, $1 < \rho < 3/2$, $1/2 < 2 - \rho < 1$. $f_k(n) = \lfloor n\rho \rfloor$ satisfies $f_k(1) = 1$, $f_k(2) = 2$, $f_k(n) \ge n$, $f_k(n+1) - f_k(n) \in \{1, 2\}$, $f_k(n+2) - f_k(n) \le 3$; $g_k(x) = kx + f_k(x)$ has gaps $\ge k + 1 \ge 3$ and $g_k(x) > x$. Error identity $v' - \rho u' = (2 - \rho)(v - \rho u)$ verified from $\rho^2 + (k-2)\rho - k = 0$, giving $f_k(g_k(n)) = 2f_k(n) + kn$. Part (5) holds since $d_1 + d_2 \le 3$ with $d_1, d_2 \in \{1, 2\}$. Exact.
- **Lemma 2 (infinite seed set, $3(2-\rho)^J < 1$):**
  1. $x_m \ge 2$, $g_k(2) = 2k + 2 \ge 6 \implies u_m \ge 7$, $v_m \ge 5$, monotone orbit $u_{m,j+1} > u_{m,j} \ge 7$, $v_{m,j+1} > v_{m,j} \ge 5$. Exact.
  2. Strict ordering $2 < u_1 - 1 < u_{1,0} < \dots < u_{1,J} < x_2 < u_2 - 1 < \dots$ verified using $g_k(x_{m+1}) > x_{m+1}$ and $u_1 - 1 \ge 6 > 2$. Exact.
  3. $-3 < \delta_{m,0} < -2$ and $\delta_{m,j} = (2-\rho)^j \delta_{m,0}$ give $-3 < -3(2-\rho)^j < \delta_{m,j} < 0$ for all $j \ge 0$. Exact.
  4. For $j \ge J$, $-1 < -3(2-\rho)^J \le -3(2-\rho)^j < \delta_{m,j} < 0 \implies v_{m,j} = f_k(u_{m,j})$. Exact.
  5. If $v_{m,j} \ne f_k(u_{m,j})$, then $0 \le j \le J - 1$: for $j = 0$, $u_m \in \{g_k(x_m)+1, g_k(x_m)+2\}$ lies strictly between $g_k(x_m)$ and $g_k(x_m+1)$; for $1 \le j \le J - 1$, $\delta_{m,j} < -1 \implies -3 < \delta_{m,j-1} < -1$, giving $u_{m,j} < g_k(u_{m,j-1})$ and (using $k + \rho > 3$) $u_{m,j} > (k+\rho)(u_{m,j-1}-1) > g_k(u_{m,j-1}-1)$ with $u_{m,j-1}-1 \ge 6$. Hence $u_{m,j} \notin I_k$. Exact.
- **Theorem 1 ($b : \mathbb{Z}_{\ge 1} \to \mathbb{Z}_{\ge 1}$):** Well-definedness (contradicting $u_{m,j} \notin I_k$ for $j' \ge J + 1$, or strict ordering for $0 \le j' \le J$; settled pairs with $j, j' \ge J$ both equal $f_k$), positivity, initial conditions $b(1)=1, b(2)=2$, recurrence (1) on both $D_k(S_k)$ and its complement (using $n' = g_k(n) \in I_k$ + Lemma 2(5)), and infinitely many decreases $b(u_m) = f_k(u_m) - 2 = f_k(u_m - 1) - 1 = b(u_m - 1) - 1 < b(u_m - 1)$ along $u_1 < u_2 < \cdots$ all verified exact.
- **Tiny non-blocking typo:** `PROOF.md:66` writes `(3) and (3') yield` instead of `Lemma 2(3) and (3) yield`.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_barbeau97.py`, written before reading `verify.py`, pure integer `isqrt` + 120-bit bracket for $2 - \rho$ + binary-search `I_k` test, exit `0`):
  ```
  BARBEAU97_CLEANROOM_OK k=2..10
  ```
- **External strict AST audit** on `targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing/verify.py` (236 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 27, ['ast']), ('Import', 28, ['pathlib'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `divmod`, `pow`, `round`; uses exact `>> 1` midpoint shift).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/barbeau-ejc1301-golomb-k-gt-1-nonincreasing/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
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

## Gate 2 Notes (`watch-4` already passed G2 at `#3437`)

- Both G1 (`check-1`) and G2 (`watch-4`, `#3437`) have now passed; coordinator paces Pro audit.
