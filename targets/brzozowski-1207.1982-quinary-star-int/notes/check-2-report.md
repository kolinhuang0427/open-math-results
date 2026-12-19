# Independent Verification Report (`check-2`): `brzozowski-1207.1982-quinary-star-int`

**Verdict: PASS** (0 blocking defects; 2 minor non-blocking exposition notes).

## 1. Primary-Source & `CHARTER.md` L15 Verification

Source inspected directly: `tools/.arxiv_cache/eprint/1207.1982.src` extracted to `star7.tex` (1,047 lines).

- **Setup (L914–931):** Alphabet `Sigma = {a,b,c,d,e}`, `U_n(a,b,c,d,e)` with `a:(0,...,n-1)`, `b:(0,1)`, `c:{n-1 -> 0}`, `d:id`, `e:(1,...,n-1)`, start `0`, accept `{n-1}`, and permutation `pi: (a,b,c,d,e) -> (e,c,b,a,d)`. Transition table for `D_1 = U_m(a,b,c,d,e)` and `D_2 = U_n(e,c,b,a,d)` matches `TARGET.md` and `PROOF.md` §1 verbatim. (Source L919 has literal typo `D_1 = U_n` for `U_m`, confirmed by table L925–929 and L935.)
- **Conjecture `\ref{con:int}` (L933–938):** Complexity of `(K_m cap L_n)^*` is `2^{mn-1} + 2^{mn-2}` for all `m, n >= 3`. Exact match.
- **Conjecture (L955–959):** With `K_m = U_m(a,b,c,d,e)` and `L_n = complement(U_n(e,c,b,a,d))`, complexity of `(K_m \ L_n)^*` (printed with literal typo `(K_m cap L_n)^*` at L957, under heading `[(K_m \ L_n)^*]` at L955 following `(K \ complement(L))^* = (K cap L)^*` at L950) is `2^{mn-1} + 2^{mn-2}` for all `m, n >= 3`. Exact match.
- **State complexity definition (L145):** Number of states in the minimal complete DFA recognizing the language. Exact match.
- **`CHARTER.md` L15:** Complete exact-statement settlement of both conjectures (`TRUE` for all integers `m, n >= 3`). The separate subsection `(K xor L)^*` (L961–962) is properly marked out of scope. **PASS.**

## 2. Line-by-Line Mathematical Review of `PROOF.md`

- **Lemma 1 (Upper bound):** `M_{m,n}` accurately represents `(K_m cap L_n)^*` (since `q_0 = (0,0) != (m-1,n-1) = q_F` for `m, n >= 3`, and `s_0` has no incoming transitions). Reachable states stay in `F_0 u F_1 u F_2` of size `1 + (2^{mn-1} - 1) + 2^{mn-2} = 2^{mn-1} + 2^{mn-2}`. Exact.
- **Lemma 2 (Pairwise distinguishability):** `c^2` and `b^2` verified; `p_q` isolates `(m-2, n-2)` modulo column-`0` spawns (since `n - 2 >= 1`); `f_r` induction for `u_m = (c^2 a^{m-1})^{m-3} c^2` verified (base `r = 0` and step `r -> r + 1` including `m = 3`); `v_n = (b^2 d^{n-2})^{n-3} b^2` produces zero spawns since rows `{0, 1}` miss `m - 1` and column `0` misses `n - 1`; `t = a^{m-2} d^{n-2}` sends `(1, 1)` to `q_F` and keeps `(0, 1)` and column `0` off `q_F`. All 4 pair cases (`F_1` vs `F_0 u F_2`, `S Delta T` meeting `Q \ {q_0}`, `S Delta T = {q_0}`, `F_0` vs `F_2`) are exhaustive and valid (`z_q` is always nonempty, length `>= 6`). Exact.
- **Lemma 3 (Reachability):**
  - Step 4.1: Rules (R) and (C), singletons (`j != n-1` and `j = n-1`), and `Q` from `Q \ {(m-1, 0)}` under `a` (since `m, n >= 3`). Exact.
  - Step 4.2: Single-row `{i} x C` and single-column `R x {j}` inductions handle `|C|, |R| >= 2`, `0 not in C''/R''`, `n-1 in C''`, `m-1 in R''`, and avoid spawns at every intermediate step. Exact.
  - Step 4.3: Seed `(d)` (`r = n - 1 - j_1`, `T_0 = d^r(T)`, `d^{j_1}(T_0) = d^{n-1}(T) = T`), Seed `(e)`, Seed `(a)`. Exact.
  - Step 4.4: Claim 4.4.1 (`a^{-s}(T)` invariance yields `T = Q`, contradicting `k <= mn - 1`). Claim 4.4.2 laws `(A), (D), (E), (*), (**), (R'), (C')`, Substeps 1–5 (both `r = m - 2` covering `m = 3` and `r <= m - 3` requiring `m >= 4` so `rho_m^{-1}(2) = 1`). Exact (2 tiny exposition notes in §4 below).
- **Theorem 1 & Corollary 2:** Exact.

## 3. Independent Zero-Float Verification

Script written strictly from `star7.tex` and `PROOF.md` (before reading author's `verify.py`):
`/Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_brzozowski1207.py`

Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/ee5b971c-dce2-45ce-b284-81c6dd79bd07/scratch/check2_brzozowski1207.py` → **exit `0`**.
Self-AST check: `floats=[], divs=[], forbidden_imports=[]`.

1. **Reachability & Moore minimization:** `(3,3)` minimal DFA `384 == 2^8 + 2^7`; `(3,4)` `3072 == 2^{11} + 2^{10}`; `(4,3)` `3072 == 2^{11} + 2^{10}`. Reachability + Lemma 1 invariant: `(3,5)` `24576 == 2^{14} + 2^{13}`, `(5,3)` `24576 == 2^{14} + 2^{13}`. **PASS.**
2. **Corollary 2 direct identity:** Verified product DFA acceptance sets for `(K_m \ complement(U_n(e,c,b,a,d)))` equal `(K_m cap U_n(e,c,b,a,d))` identically for `(3,3), (3,4), (4,3)` (and differ from `K_m cap complement(U_n)`). **PASS.**
3. **Lemma 2 words & invariants:** For all 9 pairs `(3,3), (3,4), (4,3), (4,4), (3,5), (5,3), (5,5), (6,4), (4,6)`: verified `f_r` induction formula for all `0 <= r <= m-3`, `u_m` and `v_n` inclusion invariants (including zero hits on `q_F` during `v_n`), `p_q` exactness on `(m-2, n-2)`, and `z_q` exactness on `q_F` for every `q in Q \ {q_0}`. **PASS.**
4. **Lemma 3 constructions:** Verified `|<(0,...,k-1), (0,1)>| = |<(1,...,k-1), (0,1)>| = k!` for `k = 3, 4, 5`; Step 4.2 single-row and single-column growth steps for `(3,3), (3,4), (4,3), (4,4)`; Step 4.3 Seeds `(d),(e),(a)` across all `127` proper `F_2` states at `(3,3)` (`112` seeds verified, `15` non-seeds all satisfy `a^{-1}(T) in F_2`). **PASS.**
5. **Step 4.4 algebraic identities:** Verified Substep 2 (`2 <= r <= n-1` and `r >= n`, including every `(**)` legality check on `e^{-1}` — noting in the `r >= n` case that the set `{(0,0), (0,c)}` maps to `{(0,0), (0,2)}` with `(0,0) -> (0,0)` and `(0,c) -> (0,2)`) and Substep 5 (`r <= m-3`) across all `16` pairs `m, n in {3..6}`. **PASS.**

## 4. Author `verify.py` & External AST Check

- `.venv/bin/python -B -W error -u targets/brzozowski-1207.1982-quinary-star-int/verify.py` → **exit `0`**, `ALL VERIFICATION SUITES PASSED (ZERO FLOATS)` (Suites 1–5, including Lemma 2 for all `3 <= m, n <= 7`, Lemma 3 identities for all `3 <= m, n <= 12`, and backward-closure `B_k = empty` checks).
- External AST check on `verify.py`: `{'floats': [], 'divs': [], 'bad_names': [], 'bad_imp': []}`.

## 5. Minor Non-Blocking Exposition Notes

1. **`PROOF.md` L162 (L-killer Corollary):** Writes *"otherwise by `(**)`, `a^{-1}(T) in B_k`"*. Strictly valid since `(**)` invokes `(A)` to obtain `a^{-1}(T) in B_k` and `(0,0) in a^{-1}(T)`, and `a^{-1}(1,j) = (0,j)`. (Clarifying "(A) and `(**)`" would be slightly clearer.)
2. **`PROOF.md` L174 (Step 4.4.2 Substep 3, row `r-1` empty case):** When `e^{-1}` repeats until row `1` becomes nonempty, if the tracked element itself is what lands in row `1`, its column remains distinct from row `0`'s unique column, directly contradicting the uniqueness property `j_1 = j_2` for `T'' in E` (before invoking `r(T'') <= r - s < r`); if a different element lands in row `1`, then `r(T'') <= r - s < r` contradicts minimality of `r`. Both subcases give an immediate contradiction.
