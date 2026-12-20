# `check-2` Verification Report — `sun-0805.1277-sdr-inverse` (Round 2)

**Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (2008-05-09; *Linear Algebra Appl.* **429**(8–9):1954–1961, 2008, `doi:10.1016/j.laa.2008.05.027`), Section 2, **Conjecture 2.6** (L320–323).

**Verdict:** **`PASS`** (0 blocking defects, 0 minor defects; all Round 1 literal typos repaired and re-verified).

## 1. Primary Source & Statement Fidelity (`PASS`)

Extracted `tools/.arxiv_cache/eprint/0805.1277.src` via `gzip -dc` to `paper.tex` (`672` lines, `25,767` bytes).

- **Shared `[theorem]` counter:** `\newtheorem{theorem}{Theorem}[section]` at L13 shared by `proposition`, `corollary`, `definition`, `conjecture`, `remark`, `note`, `lemma`, `fact`, `example`, `axiom`, `property`, `question` (L14–25). Counting Section 2 (`\section{The basic properties of $SDR$-matrices}`, L197–561): `Lemma 2.1` (L233), `Lemma 2.2` (L247), `Lemma 2.3` (L253), `Example 2.4` (L260), `Theorem 2.5` (L278, `\label{theo 0}`), **`Conjecture 2.6`** (L320–323, unlabelled), `Theorem 2.7` (L325), `Corollary 2.8` (L363), `Remark 2.9` (L370), `Theorem 2.10` (L389, `\label{theo 2}`), `Remark 2.11` (L432–450), `Definition 2.12` (L463), `Theorem 2.13` (L477), `Corollary 2.14` (L516), **`Conjecture 2.15`** (L523–526, unlabelled), `Remark 2.16` (L529–557). Matches `TARGET.md` and `PROOF.md`.
- **Verbatim match:**
  - `Definition 1.1` (L100–111, `\label{defi 1.1}`) matches `TARGET.md` L14–16 and `PROOF.md` §1 (`G_1, G_2, H_1, H_2`).
  - `SDR_m` and `SDR_\infty` (L159–161) and `3 \le m \le \infty` (L193) match.
  - `Conjecture 2.6` (L320–323) matches `TARGET.md` L22–24 verbatim.
- **Zero-entry allowance & `CHARTER.md` L15:** Confirmed in primary source. `Definition 1.1` and `Conjecture 2.6` impose no nonvanishing assumption; `Lemma 2.1` (L204–206, L236) and `Theorem 2.10` (L389–393) explicitly state `A_{n,k} \neq 0`; `Remark 2.11` (L432–450), `Remark 2.16` (L529–557), and Section 3 (L599–601) explicitly treat zero-containing matrices (`\binom{(n+k)/2}{(n-k)/2}` and its inverse) as elements of `SDR_3`. Both $\mathscr{M}$ and $\mathscr{A} = M_5 \oplus \mathscr{P}$ are genuine unit lower-triangular invertible integer matrices settling `Conjecture 2.6` completely for every $m \in \{3, 4, \dots\} \cup \{\infty\}$, and the witness $(2,0,2,0)$ uses $6$ nonzero entries strictly below the main diagonal ($0 \le v < u \le 4$), giving $1 \neq 2$ (which also holds in every nonzero commutative ring, including characteristic $2$ where $1 \neq 0$).
- **Theorem 1 & Theorem 2 logic check:** Verified every step of §1–§4, including `G_1, G_2, H_1, H_2` disjointness, step-`2` AP in `{0, 1, 3}`, Case 1 (`k >= 5, n >= k+p`), Case 2 (`min(n,k) <= 4`) subcases (`r <= p-2`, `r = p-1`, `r >= 1`, `r = 0`), and `MB = BM = I`. Note in §3 Case 2 L75/L85, for `p >= 6`, `n = 5 - p < 0` already contradicts `n >= 0` as well as `5 - p < 4`.
- **Section 5 Proposition & Section 6 Non-Claims:** `Q_{r,c}`, `\alpha_d` constancy, telescoping, `b_m = \prod_{j=1}^{m-1} \alpha_j^{m-j}` (`b_0 = b_1 = 1`), and `Theorem 2.5` application all check out. `Conjecture 2.15` (L523–526) non-claim at `j = 2`, `(p, r, n, k) = (2, 0, 1, 0)` matches `0 \neq -1`.

## 2. Independent Zero-Float Verification (`PASS`)

Wrote `check2_sun0805.py` independently from `paper.tex` + `PROOF.md` (before reading `verify.py`) using pure integer arithmetic.

- **Independent script:** `.venv/bin/python -B -W error -u .../scratch/check2_sun0805.py` → exit `0`:
  `PASS: checked_sdr=12635, nonzero_A_min=15, size=41, witness=(1,2)/(2,1), conj215=(0,-1)`
  - Verified `M_5` matches `PROOF.md` L27 (25/25 entries).
  - Verified `MB = BM = I` and `A A^{-1} = A^{-1} A = I` on `41×41` (`0 <= u, v <= 40`), and every lower-triangular entry of `B` lies in `{-2, -1, 1, 2}`.
  - Verified `Definition 1.1` for `M` (all `0 = 0`) and `A` (`LHS = RHS`, Case 2 all `0 = 0`, `k >= 5, n >= k+p` all strictly positive, min `15` nonzero instances per `(p, r)`) across `p = 2..8`, all `0 <= r <= p-1`, `n, k = -2..16` (`12,635` checks).
  - Verified witness `(2, 0, 2, 0)` gives `G_1 = [(2,0)], G_2 = [(4,1),(3,2)]`, `H_1 = [(4,2)], H_2 = [(2,1),(3,0)]` (all `0 <= v < u <= 4`), `(LHS, RHS) = (1, 2)` and `(2, 1)` at `(2, 1, 2, 0)`.
  - Verified paper's `Remark 2.11` matrix `\binom{(n+k)/2}{(n-k)/2}` is in `SDR_3` (`n, k < 15`) and fails `SDR_4` (`n, k < 10`).
  - Verified §5 Proposition identity and full `(a_k, b_{n-k}, c_n)` telescoping reconstruction via cross-multiplied exact integer pairs on a nontrivial nowhere-zero matrix (`b = [1,2,5,17,71,353,2111,14773,118181]`), and confirmed the divisor discrepancy at `PROOF.md` L129 (`d_claimed == d_true * X_{n+1,k+1}` with `X_{n+1,k+1} != 1`).
  - Verified §6 `Conjecture 2.15` note: `M_{[2]}` and `A_{[2]}` give `(0, -1)` at `(2, 0, 1, 0)`.
- **Author script:** `.venv/bin/python -B -W error -u targets/sun-0805.1277-sdr-inverse/verify.py` → exit `0` (`ALL 3 SUITES PASSED`).
- **External AST audit:**
  - `check2_sun0805.py`: `bad= []` (zero floats, `Div`, `Pow`, `pow`, or banned imports).
  - `verify.py`: zero floats, `Div`, `Pow`, or `pow`; imports `math` (L10, used solely for `math.comb`/`math.factorial`) and `fractions.Fraction` (L176, exact rational arithmetic via `Fraction(num, den)`).

## 3. Round 2 Verification of Repairs (`PASS`)

All 4 Round 1 items verified resolved in place:
1. `PROOF.md` L101: corrected to `M_{3,0}` never multiplied with a nonzero entry of column `v` since `B_{0,v} = 0`.
2. `PROOF.md` L129: corrected divisor to `X_{n,k} X_{n,k+1} X_{n+1,k+2} ≠ 0`, rewriting `X_{n+2,k+1}/X_{n,k+1} = (X_{n+1,k+1}/X_{n,k+1}) · (X_{n+2,k+1}/X_{n+1,k+1})` to obtain `Q_{n,k} Q_{n+1,k+2} = Q_{n,k+1} Q_{n+1,k+1}`.
3. `PROOF.md` L141: updated to `"exact integer and rational (`Fraction`) arithmetic, zero floats"`.
4. `verify.py` L102: comment updated to `ALL 0 <= n, k <= 16 - p`. Re-ran `.venv/bin/python -B -W error -u targets/sun-0805.1277-sdr-inverse/verify.py` → exit `0` (`ALL 3 SUITES PASSED`).
