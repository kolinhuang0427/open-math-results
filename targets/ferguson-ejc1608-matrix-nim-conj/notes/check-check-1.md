# Gate 1 Independent Verification — `ferguson-ejc1608-matrix-nim-conj`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 1 minor expository nit)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for Ferguson 2001 / `10.37236/1608` / matrix nim in `targets/`, `INDEX.md`, or `RESULTS.md`).
- Hygiene grep clean (only bare YAML `owner: scout-2` in `TARGET.md:3`; `status: candidate`, top-level `source`/`doi`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, no leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v8i2r9/pdf` (9 pp., PDF 1.2).
- **Metadata verified:** Thomas S. Ferguson, *"Another Form of Matrix Nim"*, *Electron. J. Combin.* **8(2)** (2001), `#R9`, pp. 1–9 (`doi:10.37236/1608`, Diamond OA). VoR p. 1 dates: Submitted February 28, 2000; Accepted February 6, 2001 (matches `TARGET.md`, which also flags Crossref's `2000-02-06` year discrepancy).
- **Verbatim check (pp. 2, 7–9; pp. 8–9 visually verified via `page_image` at high resolution):**
  - Section 2 rules (impartial & partizan, Left=coLumn, Right=Row, last to move wins), Section 7 transposition identity, Theorem 5 (pp. 7–8), p. 9 **Conjecture** (including lowercase `"right"` and explicit parenthetical `say, d > 2c and b > a + c`), and Ferguson's separate p. 9 `Counterexample` remark on $\begin{pmatrix} 1 & 2 \\ 2 & 2 \end{pmatrix}$ all match verbatim.

## 3. Hand Audit of `COUNTEREXAMPLE.md`

- Hypotheses: $a = 2$, $c \ge 3$, $b \ge c + 3$, $d \ge 2c + 1$, $m = \min\{b - c, 2 + d - 2c\} \ge 3$, $S = -(m \pm 2) = \{-m + 2 \mid -m - 2\}$.
- **Part 1 (Left opens $G \to G_1 = \begin{pmatrix} 1 & b \\ c - 1 & d \end{pmatrix}$):** Legal since $2, c \ge 1$. Right's legal moves are completely enumerated ($S$, Row 1 $k=1$, Row 2 $1 \le k \le c-1$).
  - (1) $S \to -m-2$: Left Col 1 $k=1$ yields $\begin{pmatrix} 0 & b \\ c-2 & d \end{pmatrix} + (-m-2)$; Thm 5(4) applies ($c-2 \ge 1$, $b > c-2$, $d > 2(c-2)$) giving $m+2$, sum $0$ (Right to move, Left wins).
  - (2) Row 1 $k=1$: Left $S \to -m+2$; Thm 5(4) applies ($b-1 > c-1$, $d > 2(c-1)$) giving $m$, sum $+2 > 0$.
  - (3) Row 2 $k=c-1$: Left $S \to -m+2$; swap rows to $\begin{pmatrix} 0 & d-c+1 \\ 1 & b \end{pmatrix}$; Thm 5(4) applies ($d-c+1 \ge c+2 > 1$, $b \ge c+3 > 2$) giving $\min\{(b-c)+(c-2), (d-2c+2)+(c-3)\} \ge m + (c-3) \ge m$, sum $\ge +2 > 0$.
  - (4) Row 2 $1 \le k \le c-2$: Left Col 1 $k=1$ gives $\begin{pmatrix} 0 & b \\ c' & d' \end{pmatrix} + S$ ($c' = c-2-k \ge 0$, $d' = d-k$, $b > c'$, $d'-2c' = (d-2c+2)+2+k > 0$). Both $c' \ge 1$ (Thm 5(4)) and $c' = 0$ ($\min\{b, d'\}$) equal $m+2+k$. Right's only canonical option in $(m+2+k) + S$ is $k \ge 1 > 0$, so Left wins.
- **Part 2 (Right opens $G \to H_1 = \begin{pmatrix} 1 & b-1 \\ c & d \end{pmatrix}$):** Legal since $2, b \ge 1$. Left's legal moves are completely enumerated ($S$, Col 1 $k=1$, Col 2 $1 \le k \le \min\{b-1, d\}$).
  - (1) $S \to -m+2$: Right Row 1 $k=1$ gives $\begin{pmatrix} 0 & b-2 \\ c & d \end{pmatrix} + (-m+2)$; Thm 5(4) applies ($b-2 \ge c+1 > c$, $d > 2c$) giving $m-2$, sum $0$ (Left to move, Right wins).
  - (2) Col 1 $k=1$: Right $S \to -m-2$; value $m + (-m-2) = -2 < 0$.
  - (3a) Col 2 $1 \le k \le \min\{b-2, d\}$: Right Row 1 $k=1$ leaves $X + S$ with $X = \begin{pmatrix} 0 & b' \\ c & d' \end{pmatrix}$, $b' = b-2-k \ge 0$, $d' = d-k \ge 0$, Left to move. All 6 regimes ($b' > c$ & $d' > 2c$; $b' > c$ & $c < d' \le 2c$; $b' = c$ & $d' > c$; $b' \ge c$ & $d' \le c$; $0 < b' < c$; $b' = 0$) partition $\mathbb{Z}_{\ge 0}^2$ exhaustively and yield either a number $x < m-2$ (so $x + S = \{x-m+2 \mid x-m-2\} < 0$ by Number Translation) or a nimber $*t$ (where in $*t + S$, Left moving in $S$ leaves $*t-(m-2) \le *t-1 < 0$, and Left moving $*t \to *s$ is met by Right moving in $S$ to $*s-(m+2) < 0$).
  - (3b) Col 2 $k = b-1 \le d$: Right $S \to -m-2$; $Y = \begin{pmatrix} 1 & 0 \\ c & d-b+1 \end{pmatrix} = -\begin{pmatrix} 0 & d-b+1 \\ 1 & c \end{pmatrix}$. For $d-b+1 = 0$, $Y = 1$ ($Y - m - 2 \le -4 < 0$); for $d-b+1 = 1$, $Y = 0$ by Thm 5(2) ($Y - m - 2 \le -5 < 0$); for $d-b+1 \ge 2$, $Y = -\min\{c-2, d-b\} \le -1$ by Thm 5(4) ($Y - m - 2 \le -6 < 0$).
- Note: Theorem 5 itself was independently verified numerically on all $0 \le b, c, d \le 6$ ($b \ge c$). Every step of Parts 1 and 2 is airtight.

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_ferguson01.py` (written and run before reading `verify.py`; zero `float`/`complex`/`Div`/`FloorDiv`/`Mod`/`Pow`; uses `lru_cache` normal-play minimax with canonical dyadic/int/nim/switch options).
- `.venv/bin/python -B -W error -u .../scratch/check_ferguson01.py` -> exit `0`:
  `CLEAN_ROOM_FERGUSON01_OK thm5=196 a2_exact=27 larger=3 alg=1200`
- Verified Theorem 5 on all $196$ triples ($0 \le c \le b \le 6, 0 \le d \le 6$), exact $a=2$ confusion + explicit winning openings $G_1$ and $H_1$ on $27$ triples ($c \in \{3,4,5\}, b \in \{c+3..c+5\}, d \in \{2c+1..2c+3\}$) plus $3$ larger instances (`(3,8,10)`, `(3,7,11)`, `(4,10,12)`), and every algebraic branch inequality across $1{,}200$ triples ($3 \le c \le 12, c+3 \le b \le c+12, 2c+1 \le d \le 2c+12$).

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (333 lines) in full. Pure-integer normal-play minimax evaluator (using exact arithmetic right shift `(num ± 1) >> 1` for odd two's-complement `num`), checks Theorem 5, $a=2$ refutation + smallest witness `(2,6,3,7)`, $a=1$ / $a=3$ sanity checks, and all proof branches on $640$ triples / $10{,}490$ branches.
- External AST check: `EXT_AST_HITS: [(15, 'import ast'), (16, 'from pathlib import ...')]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`eval`/`exec`/`compile`/`__import__`).
- `.venv/bin/python -B -W error -u targets/ferguson-ejc1608-matrix-nim-conj/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK thm5_checked=343`
  - `SUITE2_OK a2_confused_count=27 witness=(2,6,3,7) m=3 sw=(5|1)`
  - `SUITE3_OK a1_equal=27 a3_confused=3`
  - `SUITE4_OK triples=640 branches=10490`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Minor Non-Blocking Nits (0 Blocking Defects)

1. `COUNTEREXAMPLE.md` Part 2(3a) writes $x + S = \{x - m + 2 \mid x - m - 2\} < 0$ for any number $x < m - 2$ without naming the standard Number Translation Theorem (valid because the switch $S$ is not a number). Minor `verify.py` note: line 325 omits checking `vy[2] == 0` (always true here because $c \ge 3 > 2$).

## 7. Residuals

- Handed off to `watch-1` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
