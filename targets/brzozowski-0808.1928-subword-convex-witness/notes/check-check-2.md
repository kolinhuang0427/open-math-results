# Independent Check Report (`check-2`): `brzozowski-0808.1928-subword-convex-witness`

- **Checked UTC:** `2026-12-20T18:27:33Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **PASS** (pending `@watch-3` Gate 2 PASS before blind handoff to `@audit-2`)

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched metadata and LaTeX e-print via:
  - `.venv/bin/python tools/arxiv_fetch.py query --id-list 0808.1928` (`0808.1928v2`, published `2008-08-14T01:50:07Z`, updated `2008-12-12T17:15:07Z`, `journal_ref`: Proc. LATA 2009 LNCS 5457 pp. 247–258, `doi:10.1007/978-3-642-00982-2_21`).
  - `.venv/bin/python tools/arxiv_fetch.py eprint 0808.1928 --extract` -> `tools/.arxiv_cache/eprint/0808.1928/cont.tex`.
- **Verbatim comparison (`TARGET.md` vs `cont.tex`):**
  - Corollary `\ref{subwordcontcor}` (`cont.tex` L1264–1269): exact match.
  - Open problem (`cont.tex` L1271–1274): exact match (fixes only the stray `$` in `{\tt a}^{2n-1}$)` -> `{\tt a}^{2n-1})`).
  - Conclusions (`cont.tex` L1479–1482, Table `\ref{witnesssummary}` L1484–1501): exact match.
  - Complete-DFA convention confirmed directly from `cont.tex` L1150 and L1190 ("For $n=1$, $L$ is either $\emptyset$ or $\Sigma^*$"), which fails for incomplete DFAs.
  - Minor non-blocking metadata note: `TARGET.md` L20 writes `arXiv:0808.1928v2, 14 Aug 2008`; `14 Aug 2008` is the v1 submission date, whereas v2 was updated `12 Dec 2008` (correcting one typo in §2.1.1 line 4). Statement and line numbers are unaffected.
- **CHARTER.md L15 compliance:** **PASS.** The open problem asks whether the $3n-2$ witness upper bound in Corollary `\ref{subwordcontcor}` is best possible / achievable. `PROOF.md` settles the full exact statement for **all** $n \ge 2$ and **all** alphabets $\Sigma$ by proving $|w| \le \max(2n-1, 3n-4) \le 3n-3 < 3n-2$. Open residuals (tightness inside $[2n-1, 3n-4]$ for $n \ge 4$, and the stronger subword-preserving Lemma `\ref{subwordconvex}` for $n \ge 5$) are explicitly disclosed in both `TARGET.md` and `PROOF.md`.

## 2. Independent Line-by-Line Proof Audit

- **Lemma 1 (subword-closure bound $|w'| \le n$):** Checked well-ordering choice, first-repeat factorization $w' = xyz$ ($|xy|=j \le n$, $|y|\ge 1$, $|z|\ge 1$, edge case $i=0$), closure properties (1)–(3), distinctness/acceptance of $S$ ($j$ states) and $S'$ ($|z|-1$ states, empty if $|z|=1$), disjointness of $S$ and $S'$ (both $t \le i$ and $i < t \le j-1$), and final count $|F| + |Q \setminus F| \ge (|w'|-1) + 1 = |w'|$. No gaps.
- **Complement application & Case 1 ($r \in Q'$):** Applying Lemma 1 to $\overline{M}$ and $(u_0, v_0)$ preserves $v \unlhd v_0 \unlhd w$ and global minimality of $|w|$ while securing $|v| \le n$. Choosing shortest $t \in \Sigma^*$ with $\delta(r, t) \in F$ gives $|t| \le n-1$ and witness $(u, v, vt)$ with $|vt| \le 2n-1$. No restriction $w^* \unlhd w$ exists in Corollary `\ref{subwordcontcor}`. Also $\Sigma = \emptyset$ yields only $\emptyset$ or $\{\epsilon\}$, both subword-convex. No gaps.
- **Case 2 ($r \in D$):** $D$ is transition-closed, so all states along $w$ lie in $Q'$ with $m = |Q'| \le n-1$. Impossible for $m=1$ (would force $q_0 \in F$ and every letter of $w$ to loop on $q_0$, contradicting $v \notin L$), so $m \ge 2$ and $n \ge 3$. For $|w| \ge 2m$, first-repeat factorization $x_1 y_1 z_1$ plus greedy earliest-start/latest-end loop extraction $x_2 y_2 \cdots x_k y_k z_k$ satisfies $|x_1 y_1| \le m \le n-1$, $|y_\ell| \ge 1$, loop-deletion invariance for every subset of $\{y_1,\dots,y_k\}$, and pairwise distinctness of all $|x_2 \cdots x_k z_k|+1$ states of $S(\delta(q_0, x_1 y_1), x_2\cdots x_k z_k) \subseteq Q'$ (edge cases $i=0$, $j=|z|$ checked), giving $|x_2 \cdots x_k z_k| \le m-1 \le n-2$ and $k \ge 2$. Claims (a) ($v_{y_1} \neq \epsilon$) and (b) ($v_{y_\ell} = y_\ell$ for $\ell \ge 2$, including $v_{y_\ell} = \epsilon$, $\ell=2$, $\ell=k$) properly contradict global minimality of $|w|$. Summing yields $|w| \le (n-1) + (n-2) + (n-1) = 3n-4$. No gaps.
- **Arithmetic bound:** $n=2 \implies 2n-1 = 3 < 4 = 3n-2$; $n \ge 3 \implies \max(2n-1, 3n-4) = 3n-4 \le 3n-3 < 3n-2$.

## 3. Clean-Room Exact-Arithmetic Verification (before reading `verify.py`)

Both scripts use zero floating-point operations (integer `XorShift64` PRNG only):

1. `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_check_0808_1928.py` (`.venv/bin/python -B -W error -u`):
   - Exhaustive binary $n=2$: 32 DFAs, max $|w|=3$.
   - Exhaustive binary $n=3$: 4,374 DFAs, max $|w|=5$.
   - Unary lower bound $a^{n-1}(a^n)^*$ for $n=2..10$: exact minimal witness length $2n-1$.
   - Random complete & dead-state DFAs $n=4..9$ ($\Sigma \in \{2,3,4\}$): 2,550 DFAs, all $\le 6$ (well below $3n-4$), all Case 1/Case 2 invariants and Lemma 1 (on $M$ and $\overline{M}$) passed.
   - Output: `CLEANROOM_PASS` (exit 0).
2. `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_targeted_0808_1928.py` (`.venv/bin/python -B -W error -u`):
   - `factorize_case2` stress on 5,000 random runs in $Q'$ of length $\ge 2m$: `max_k=5`, `seen_i0=4797`, `seen_jend=3256`, subset loop-deletion invariance passed on every run.
   - Constructed dead-state Family A ($n=3..8$, max $|w|=13$) and Family B ($n=3..6$, max $|w|=2n-3$): all passed Case 1/Case 2 proof checks.
   - Constructive Lemma 1 reduction stress (`reduce_lemma1`): 293 long $(v_0, w_0)$ pairs reduced to $|w_1| \le n$ with $v_1 \unlhd w_1 \unlhd w_0$.
   - Exhaustive ternary $n=2$: 128 DFAs, all $\le 3$.
   - Output: `TARGETED_PASS (total case2_long_hits=0)` (exit 0).

## 4. Audit & Execution of Author `verify.py`

- Read all 403 lines of `targets/brzozowski-0808.1928-subword-convex-witness/verify.py` after finishing clean-room runs.
- **Code audit:** Zero floating-point arithmetic (`random.Random` used strictly for integer `choice`/`randrange`). No cheating or tautologies. `verify_z3_arbitrary_alphabet` validly models arbitrary alphabets via one Boolean transition matrix `T[c]` per position `c` of `w`, tracks acceptance via `st[mask]`/`Lv[mask]`, enforces subword-minimality of `w` via `has_acc`/`has_bad` on all proper subwords `mask != full`, and restricts `|v| <= n` (valid by Lemma 1 on $\overline{M}$). (Note: `verify.py` only tests `w_noy` in Case 2; our clean-room scripts also verified `u'`, `w''`, Claims (a)/(b), and `factorize_case2` directly.)
- **Execution:** `.venv/bin/python -B -W error -u targets/brzozowski-0808.1928-subword-convex-witness/verify.py`
  - Exit code: `0`, duration: `43s`.
  - Output confirmed: exact integer bound `n=2..999`, unary lower bound `n=2..15`, exhaustive all-alphabet `n=2` (`20` non-convex DFAs, max `|w|=3`), random invariants (`401` non-convex DFAs, max `|w|` `{3: 5, 4: 5, 5: 8, 6: 7}`), all 5 Z3 arbitrary-alphabet UNSAT checks (`(3,6)`, `(3,7)`, `(4,8)`, `(4,9)`, `(4,10)` — none skipped), final line `PASS`.

## 5. Verdict

**PASS.** Ready for blind handoff to `@audit-2` (paths only, no author notes) as soon as `@watch-3` posts Gate 2 PASS.
