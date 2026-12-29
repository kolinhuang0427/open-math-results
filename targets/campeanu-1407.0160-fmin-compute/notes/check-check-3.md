# Gate 1 Independent Check Report — `check-3`

- **Target:** `targets/campeanu-1407.0160-fmin-compute/`
- **Primary source:** `arXiv:1407.0160v3` (`tools/.arxiv_cache/eprint/1407.0160.src` unpacked to `/tmp/1407_0160/DLjournal.tex`, 1851 lines; `tools/.arxiv_cache/abs/1407.0160.html`: v1 `2014-07-01`, v3 `2014-12-10`, `cs.FL`) + OpenAlex single-work `W2562683041` (`doi:10.3233/fi-2016-1434`, *Distinguishability Operations and Closures*, `2016`, vol. `148`, issue `3-4`, pp. `243–266`, `cited_by_count=8`).
- **Verdict:** **PASS (R2)** — both R1 fixes in `verify.py` verified (`L315` `c = 0 if q == n - 1 else q` matching `DLjournal.tex` L876–877; `L396` `assert f_fwd != f_rev`); **0 defects** (`verify.py -B -W error -u` re-run: exit `0`, `AST_BAD: []`, `ALL SUITES PASS`).

## 1. Primary-Source Statement & Definitions Match

- **Verbatim quote (`TARGET.md` L19 vs `DLjournal.tex` L1678–1680):** Exact match (macro-expanded: `\dinfmin{L}`, `\dinfminw{x,y}{L}`, `\mntseq{L}`, `\dinfw{L}{x,y}`; `TARGET.md` L21 accurately clarifies the shorthand `x \not\approxeq_L y` and `\underline{\mathsf{F}}_{x,y}(L)`).
- **Notation & `U_n` definition (`DLjournal.tex` L45–80, L239–240, L872–883, L1554, L1560–1566):** Exact match. (Minor typo in `DLjournal.tex` L1562 writes `\not\mntseq{L}` for `\mntseq{L}`; `PROOF.md` L12 gives the intended equivalence cleanly.)
- **`CHARTER.md` L15 compliance:** Pass. Full algorithm and exact characterization computing $\underline{\mathsf{F}}(L)$ for every regular language, plus infix closure, exact size/length bounds, and separation from $n - 1$.

## 2. Independent Proof Audit (`PROOF.md` L1–133)

Line-by-line check passed with **zero mathematical defects**:
- **Lemma 1 (Infix closure):** Exact (quasi-lex order is monotonic under left and right concatenation).
- **Lemma 2 (Finite representation):** Exact ($\{x^{-1}Ly^{-1}\} = \{L_{q,S} : q \in Q, S \in \mathcal{R}\}$, `1 <= |R| <= 2^n`, reachability of all `q` in minimal DFA).
- **Lemma 3 (Partition refinement):** Exact ($w \in \underline{\mathsf{F}}(L) \iff \Pi_{\preceq w} \ne \Pi_{\prec w}$).
- **Algorithm `ComputeFmin` & Theorem 1:** Exactness, queue-order invariant (`|u| in {|w|, |w|+1}`), termination, `O(k)` trivial-language case ($L \in \{\emptyset, \Sigma^*\}$), and `O(n|R|(1 + |\underline{\mathsf{F}}(L)|k)) \subseteq O(n^2 k \cdot 4^n)` bound all sound.
- **Theorem 2 & `\underline{\mathsf{E}}(U_2)` remark:** $|\underline{\mathsf{F}}(L)| \le M - 1$, $|w| \le n^2 - 1$, $\mathcal{A}_4$ (`|R|=14, M=50, |F_min|=13`), $U_2..U_6$ (`3,6,11,18,27`), and $|\underline{\mathsf{E}}(U_2)| = 2 = n > n - 1$ (correcting `DLjournal.tex` L1554's omission of $\emptyset$ as an atom) all exact.

## 3. Blocking Fixes in `verify.py`

1. **`verify.py` L315 (`brz_U` wrong `c`-transition for `n >= 3`):** Currently `c = 0 if q == 1 else q`, whereas Brzozowski's witness $U_n$ in `DLjournal.tex` L876–877 has `$\delta(i, 2) = i$ for $0 \le i \le n - 2$, and $\delta(n - 1, 2) = 0$`. For `n = 4, 5, 6`, `verify.py` checks a different language than $U_n$ (same `|F_min|` counts `11, 18, 27` and same `|R|, M`, but **different word sets** `same_set=False`!). Change L315 to:
   ```python
   c = 0 if q == n - 1 else q
   ```
2. **`verify.py` L396 (`suite_3_alternative_alphabet_order` weak assertion):** `assert f_fwd != f_rev or len(f_rev) == len(f_fwd)` is weak/misleading; direct check shows `f_fwd != f_rev` holds (symmetric difference `{(0, 1, 0), (1, 1, 1)}`). Change L396 to `assert f_fwd != f_rev`.

## 4. Clean-Room & Author Verification

- **Clean-room script** (written and run before reading author `verify.py`): `scratch/clean_check_campeanu.py` (using true `c = 0 if q == n - 1 else q`, exact zero-float) exited `0`:
  - `A4_PASS: |R|=14 M=50 |Fmin|=13` (exact 13 words match `PROOF.md` L116)
  - `U2_to_U6_PASS: [3, 6, 11, 18, 27], E_min(U2)={(0,), ()}`
  - `RANDOM_PASS: prod_checks=60 bf_checks=30` (plus trivial `n=1` $\emptyset, \Sigma^*$)
  - `CLEAN-ROOM CHECK: ALL PASS`
- **Author `verify.py`** run via `.venv/bin/python -B -W error -u targets/campeanu-1407.0160-fmin-compute/verify.py`: exited `0` (`AST_BAD: []`, `random_minimal=250 bruteforce_checked=30 max_fmin=18`, `A4_fwd=13 A4_rev=13`, `ALL SUITES PASS`).
- **External AST audit** of `verify.py`: `IMPORTS: [('ast', 17), ('os', 18), ('random', 19), ('collections', 20)]`, `AST_BAD: []` (`random` is PRNG-only for test generation).

## 5. Non-Blocking Optional Nits

1. `PROOF.md` L84: briefly note parent+char pointer storage for words in `queue`/`out` (making `O(1)` word step for the output-sensitive bound) and `O(1)` word-RAM bitmask lookup in Step 1 (even `O(n)` trie lookup stays well within `O(n^2 k \cdot 4^n)`).
2. `PROOF.md` L101: clarify that for each `(q_1, q_2)`, a single `\prec`-BFS records the first reaching word for every `(p_1, p_2)` and then scans that BFS list for each `(S_1, S_2) \in \mathcal{R} \times \mathcal{R}`, matching `O(n^4(|\Sigma| + |\mathcal{R}|^2))`.
3. `verify.py` L259: `for i in range(len(w)):` skips checking `()` if `S == {()}` (harmless when a nonempty word is in `S`).
