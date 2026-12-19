# Independent Checker 2 Report (`c-chk-2`): `don-zantema-1812.04050-open2`

- **Date (UTC):** `2026-12-17T07:16Z`
- **Verdict:** **PASS** (verbatim primary-source alignment confirmed; independent exact-arithmetic verification passed 100% across `n = 6..200`, `w_n` for `n = 10..60`, and exact power-closure BFS for `n = 6..13`; 1 minor non-blocking slip in the L53 remark)
- **Independence attestation:** `targets/don-zantema-1812.04050-open2/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1812.04050v1` (`tools/.arxiv_cache/eprint/1812.04050/swc_arxiv.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1812.04050v1`)

Checked directly in `tools/.arxiv_cache/eprint/1812.04050/swc_arxiv.tex`:
- **§7 Open Problem 2 (`L1891–1896`):**
  > `For $n \geq 12$, does an automaton on $n$ states exist, different from ${\cal A}_n$, with switch count $\geq \left\lceil \frac{2}{3}n(n-2)-1\right\rceil$?`
- **Switch count (`L116–125`):** Length of word after collapsing consecutive equal symbols to a single symbol; equivalently shortest synchronizing word length in the power closure of the automaton.
- **Definition of `A_n` (`L1269–1280`):** Verified 0-indexed shift (`u = old - 1`) matches `PROOF.md` L19–27 identically for all `n = 6..200` (including both parities of `p` and all `n mod 3 ∈ {0, 1, 2}`).
- **Theorem `\ref{theoem:lowerbound}` (`L1299–1300`, table `L1292–1294`):** `sw(A_n) = ceil(2n(n-2)/3 - 1)` for all `n >= 3` (explicitly proved in §6 for `6 | n` with `"Other cases are very similar"`, properly disclosed in `PROOF.md` L9 & L156).
- **Alignment:** **EXACT MATCH (zero drift).** Answers Open Problem 2 **YES** for every `n >= 12` (in fact every `n >= 6`).

### Minor Non-Blocking Note in `PROOF.md`
- **L53 (parenthetical Remark):** States `a_A^3 = a_A` and `b_A^4 = b_A^2`. For odd `n` (e.g. `n = 7, 9`, `p = 3`), `a_A(n-1) = q = 2` while `a_A(n-2) = n-1` (since `n-2` is odd), so `a_A^3(n-2) = 1 != n-1 = a_A(n-2)` (`a_A^4 = a_A^2`, not `a_A^3 = a_A`). The actual Proposition 1 proof (L49–51, invariants `|fix(a)|+|fix(b)| = 1 vs 3` and `|{u : a(u)=b(u)}| = 1 vs 0`) is 100% unaffected and verified for all `n = 6..200`.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/don-zantema-1812.04050-open2/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/don-zantema-1812.04050-open2/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [NOTE] L53 remark mismatch at n=7 (p=3): aA3==aA:False bA4==bA2:True aD4==aD2:True aD2!=aD:True bD3==bD:True
  [NOTE] L53 remark mismatch at n=9 (p=3): aA3==aA:False bA4==bA2:True aD4==aD2:True aD2!=aD:True bD3==bD:True
  [OK] structure_and_duality (n=6..200): 195 sizes
  [OK] theorem1_and_wn: 225 random word duals, 51 closed-form w_n (n=10..60)
  [OK] exact_power_closure_bfs (n=6..13): 8 sizes (A_n and D_n)
  PASS
  ```

### Coverage Summary
- **`n = 6..200` (`195` sizes):** Exact agreement between `swc_arxiv.tex` `A_n` and `PROOF.md` `(x_A, y_A)`; Proposition 1 invariants (`1 vs 3`, `1 vs 0`); Lemma 1 (`H_n` simple spanning `n`-cycle); Lemma 2 (all 3 cases of edge-path duality for every `j ∈ Q_n` and both `(x_A, a_D)` and `(y_A, b_D)`).
- **Theorem 1 word-reversal duality (`225` random words across `n = 6..20`):** Verified `swc(w) == swc(dual(w))` and `∀ j ∉ img(t_D(w)), t_A(dual(w))(u_j) == t_A(dual(w))(v_j)`.
- **Closed-form `w_n` (`n = 10..60`, `51` sizes):** Verified `swc(w_n) == swc(dual(w_n)) == ceil(2n(n-2)/3 - 1)` (exact integer arithmetic) and that `w_n` synchronizes `D_n` and `dual(w_n)` synchronizes `A_n`.
- **Exact power-closure BFS (`n = 6..13`, `8` sizes):** Verified `sw(A_n) == sw(D_n) == ceil(2n(n-2)/3 - 1)` matching `swc_arxiv.tex` L1292–1294 (`15, 23, 31, 41, 53, 65, 79`) plus `n = 13` (`95`).
