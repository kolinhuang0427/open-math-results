# check-1 Report: `dutour-0805.2493-even-n-plus-2`

**Verdict: `PASS`**

## 1. Primary Source & Statement Fidelity

Checked verbatim against `tools/.arxiv_cache/eprint/0805.2493.src` (`PackingProbability.tex`, 1584 lines, plus `flte8_6.tex`) and `tools/.arxiv_cache/eprint/1410.0839.src` (`SmallReview.tex`):

- **Exact conjecture** (`PackingProbability.tex` §5 `\section{Properties of non-extensible cube packings}`, L1342–1345, unnumbered `\begin{conjecture}` — 6th `\newtheorem`-family environment in §5 after `5.1 ExtendibilityNM3`, `5.2 FirstStupidProposition`, `5.3 NumberParameters`, `5.4 Power2conjecture`, `5.5 MinimalNrParam`, hence **`[5.6]`**):
  > If $n$ is even then there exist non-extensible combinatorial torus cube packings with $n+2$ cubes and $\frac{n(n+1)}{2}$ parameters.
  Matches `TARGET.md` L20–23 and `PROOF.md` L3–7 verbatim.
- **Definitions verified verbatim:**
  - *Non-extensible* (`PackingProbability.tex` L97–98): maximal by inclusion with strictly fewer than $2^n$ cubes.
  - *Combinatorial torus cube packing, non-overlapping, $N(\mathcal{CP})$* (`PackingProbability.tex` L225–247): entries $z^i_j \in \{t, t+1\}$ with distinct parameters across coordinates; non-overlapping iff $\exists j$ with same parameter $t$ and $z^i_j \ne z^{i'}_j$ (i.e. $z^i_j \equiv z^{i'}_j + 1 \pmod 2$); $N(\mathcal{CP})$ = number of parameters.
- **Restatement verified verbatim** (`SmallReview.tex` L206): matches `TARGET.md` L32.
- **`CHARTER.md` L15:** Complete unconditional disproof (`FALSE`) for all even $n \ge 8$ (and vacuous at $n = 2$ since $n + 2 = 4 = 2^2$), showing the asserted packings exist only for $n \in \{4, 6\}$ (both positive witnesses from `0805.2493.src` verified explicitly).

## 2. Independent Zero-Float Verification (Written Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_dutour0805.py`
Command: `.venv/bin/python -B -W error -u .../check1_dutour0805.py`
AST check: `lines=282`, `floats=[]`, `divs_pows=[]`, `imports=[(2,['combinations','product'])]`. Exit status: `0`.

Checks passed:
- `PACKING n4_m6_N10` (`PackingProbability.tex` L1351–1358): valid, non-extensible, $m=6, n=4, N=10$, $s=[2,0,2,0]$, $\sum_T s_j = 4 \le 6$, Lemma 1 holds for all $q \le 3$, Lemmas 2 & 3 exact.
- `PACKING n6_m8_N21` (`flte8_6.tex` #1): valid, non-extensible, $m=8, n=6, N=21$, $s=[0,0,0,2,2,2]$, $\sum_T s_j = 6 \le 6$ (tight `K_4` 1-factor bound!), Lemma 1 holds for all $q \le 3$, Lemmas 2 & 3 exact.
- `PACKING n6_m8_N22` (`flte8_6.tex` #2): valid, non-extensible, $m=8, n=6, N=22$, $s=[0,0,0,0,0,4]$, $\sum_T s_j = 4 \le 6$ (tight `|T|=1` bound `(n+2)/2 = 4`!), Lemma 1 holds for all $q \le 3$, Lemmas 2 & 3 exact.
- `LEMMA 2 EXHAUSTIVE`: all `2,439` nonnegative column profiles $(a,b,w,c,u,z)$ for even $n \in \{4,6,8,10,12,14,16\}$ and $z \in \{0,1,2\}$ satisfy $m - 2r = s - w - u - 2z$, $b \equiv u \pmod 2$, $\le 0$ when $s \le 1$, and $\le s$ when $s \ge 2$.
- `LEMMA 3 EXHAUSTIVE`: brute-force over all cross-intersecting matchings of size $\ge 2$ on $m=6$ and $m=8$ confirms no matching of size $\ge 3$ cross-intersects any matching of size $\ge 2$, and for $F_1 = \{\{0,1\},\{2,3\}\}$ the only compatible matchings are the other two 1-factors of $K_4$ on $\{0,1,2,3\}$.
- `THEOREM ARITHMETIC`: $n=2$ vacuous ($2+2=4=2^2$), $n=4$ ($N \ge 9$, conj $10$), $n=6$ ($N \ge 21$, conj $21$), $n=8$ ($N \ge 37 > 36$), $n=10$ ($N \ge 57 > 55$), $n=12$ ($N \ge 81 > 78$), and all even $n=8..200$ strictly exceed $n(n+1)/2$.

Every step of Setup, Lemma 1 (incl. $R = \emptyset$, $O_j = \emptyset$, and distinctness of $w$), Lemma 2 (incl. unused parameters $z_j \ge 0$), Lemma 3 (Cases 1–3, injectivity using disjointness inside $\mathcal{F}_j$), and the final bound verified by hand; zero gaps.

## 3. Author `verify.py` Audit & Run

Command: `.venv/bin/python -B -W error -u targets/dutour-0805.2493-even-n-plus-2/verify.py`
AST audit: `lines=262`, `floats=[]`, `divs=[]`, `imports=[]`, `bad_names=[]`. Exit status: `0`.

Output: `Lemma 2 exhaustive column-type check OK (1587 tuples, even n=4..14)` / `Lemma 3 cross-intersecting matchings OK (K_4, K_5, K_6 exhaustive)` / `Arithmetic bound OK (even n=4..200): n=4: N>=9 vs 10, n=6: N>=21 vs 21, n=8: N>=37 vs 36, n=10: N>=57 vs 55, n=12: N>=81 vs 78, n=14: N>=108 vs 105, n=16: N>=140 vs 136` / `Known packings n=4 (N=10), n=6 #1 (N=21), n=6 #2 (N=22) verified non-extensible & tight` / `ALL CHECKS PASSED`.

## 4. Minor Non-Blocking Notes

1. `n = 0` is implicitly excluded as a trivial non-dimension (all cube packings have $n \ge 2$); `PROOF.md` handles $n = 2$ and all even $n \ge 8$, and `0805.2493.src` supplies $n = 4, 6$.
