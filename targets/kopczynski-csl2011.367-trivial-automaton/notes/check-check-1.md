# Gate 1 Independent Verification: `kopczynski-csl2011.367-trivial-automaton`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (zero blocking defects; 2 tiny non-blocking wording/bound nits at `PROOF.md:62, 85`)
- **Date:** 2026-12-23
- **Primary Source:** *LIPIcs* CSL 2011, Vol. 12, pp. 367–380 (`scratch/src_kopczynski11/paper.pdf`, 14 pp.), `doi:10.4230/LIPIcs.CSL.2011.367`, E. Kopczyński, *Trees in trees: is the incomplete information about a tree consistent?* (`Creative Commons License NC-ND` on PDF p. 1).

## 1. File & Hygiene Checks
- `targets/kopczynski-csl2011.367-trivial-automaton/TARGET.md`, `PROOF.md`, and `verify.py` exist; `CONTESTED.md` is absent.
- Prior local dedup: zero hits in `INDEX.md`, `RESULTS.md`, and `targets/*csl2011.367*`.

## 2. Verbatim Primary Source Alignment
Verified against `LIPIcs.CSL.2011.367.pdf` (`page_text`, pp. 1–14):
- **Binary trees, inner subtrees, disjointness, automata (pp. 369–370):** finite prefix-closed `tau subset {0, 1}^*` (not required to be full binary); `U` inner subtree at offset `w`; disjoint iff `w_i dom(U_i)` pairwise disjoint. Trivial automaton `(|Sigma|=1, |Q|=1, |delta|=1)` accepts all finite binary trees over `{a}`.
- **Pattern & Definition 4.1 / Problem 4.2 (p. 374):** exact match (`T(eps) in C(p_0)`, each child `p` matched by inner subtree `U_p` at `w_p in L(p_0, p) \ {eps}`, pairwise disjoint `w_p dom(U_p)`).
- **Proposition 6.2 & Open Question (pp. 378–379):** *"Without assumption that L is fixed, Problem 2 is NP complete, even for a very simple (fixed) automaton (|Sigma|=1, |Q|=2, |delta|=2), and incomplete tree descriptions of depth 2 (i.e., consisting just of a root and its direct subpatterns)."* Immediately followed by: *"We don't know whether the problem is already NP complete for a trivial automaton."* (And the next paragraph distinguishes the injective `[4]` word case, which is NP-complete via 3-CNF.) Verbatim match.

## 3. Hand Audit of `PROOF.md`
- **Theorem 1 (Depth 2 in `PTIME`, `PROOF.md:16–56`):**
  - **Claim 1.1:** `(->)` `eps in dom(U_i)` implies `w_i in w_i dom(U_i)`, so pairwise disjointness implies pairwise distinct `w_i in L'_i`. `(<-)` prefix closure of `{eps} cup {w_i}` labeled `a` gives a matching tree with singleton `U_i = {(eps, a)}`. Trivial edge cases (`C(p) = empty`, `n = 0`) handled. Sound.
  - **Claim 1.2:** For an `eps`-free NFA with `s >= 1` states, a shortest word `w in L' \ S` has `|w| <= K + s` (pigeonhole on `q_0, ..., q_s` removes a cycle of length `1 <= r_2 - r_1 <= s`, giving `K < |w'| < |w|`, so `w' in L' \ S`). Induction yields `|w_{t+1}| <= (t+1)s <= ns`. Sound.
  - **Algorithm & Steps 3–4:** Intersect with 2-state `{0,1}^+` DFA (`s'_i <= 2 s_i`); complement-trie DFA `D(T_i)` has `<= 2 + n^2 s'_i` states; product BFS extracts up to `n` shortest distinct words in `L'_i` in `poly(n, s_i)`. Bipartite matching on `({1..n}, cup T_i)` is exact by pigeonhole exchange on a distinct tuple maximizing `|{i : w_i in T_i}|`. Sound.
- **Theorem 2 (Depth 3 `NP`-complete, `PROOF.md:58–112`):**
  - **Membership in `NP`:** Certificate `w_p in L(q, p) \ {eps}` for each edge; minimal subtree domains `S_p = cup_{r in V(P[p])} {u : v_p <= u <= v_r}` are necessary (by prefix closure of `dom(U_p)`) and sufficient (construct `tau` as prefix closure of `{v_p}` and `dom(U_p) = {t : v_p t in S_p}`). Pairwise sibling disjointness `S_p cap S_{p'} = empty` reduces to prefix checks `v_p <= v_{p'} <= v_r` in polynomial time.
    - *(Tiny non-blocking nit at `PROOF.md:62`: write "Kleene-star-free regular expressions (using only union, concatenation, and letters)" rather than "star-free", since standard star-free regexes include complement and can represent infinite languages.)*
  - **`NP`-hardness (`3-SAT -> Problem 4.2`, depth 3):** `L(p_0, v_i) = {0^i 1 0, 0^i 1 1}`, `L(v_i, v_{i,j}) = {0^j 1}`, `L(p_0, c_j) = {w_j(lit)}` with `w_j(x_i) = 0^i 1 1 0^j 1` and `w_j(~x_i) = 0^i 1 0 0^j 1`. Every edge language is finite of size `<= 3`, all words nonempty.
    - Variable–variable disjointness holds because `{0^i 1}` is prefix-free.
    - Clause–clause disjointness holds because the suffix after the first `1` and next bit uniquely recovers `0^j 1`.
    - Variable–clause intersection occurs iff `i' = i` and `b = b_i` (then `w_{c_j} = w_{v_i} 0^j 1 in w_{v_i} D_m`).
    - Encoding `b_i = 0 <=> tau(x_i) = True` gives exact `IFF` (including tautology clauses, duplicate literals, and empty clauses).
    - *(Tiny non-blocking nit at `PROOF.md:85`: the `km` edges `L(v_i, v_{i,j}) = {0^j 1}` have total length `Theta(km^2)`, so total encoding size is `O(km^2 + k^2 + m^2) = O((k + m)^3)` rather than `O((k + m)^2)`. Still polynomial time.)*
  - Scope remark properly avoids claiming an unproved `NP` upper bound for arbitrary cyclic NFAs at unbounded depth. Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room script (`scratch/check_kopczynski11.py`, zero floats, written and run before reading `verify.py`):**
  ```
  THEOREM1_OK targeted=9 random=40
  THEOREM2_OK edge=5 random=30
  ALL_CLEANROOM_CHECKS_PASSED
  CLEANROOM_EXIT=0
  ```
- **Finder `verify.py` AST audit & runtime (`.venv/bin/python -B -W error -u targets/kopczynski-csl2011.367-trivial-automaton/verify.py`):**
  ```
  lines=528 imports=['ast', 'collections', 'itertools', 'os'] floats=0 divs=0 fdivs=0
  CLAIM12_CYCLIC_OK: [4, 9, 14, 19]
  DEPTH2_EDGE_CASES_OK: ['1', '0', '00']
  DEPTH2_RANDOM_OK: total=25 yes=18 no=7
  DEPTH3_CASE_OK empty_clause_unsat: False
  DEPTH3_CASE_OK tautology_clause_sat: True
  DEPTH3_CASE_OK dup_literal_sat: True
  DEPTH3_CASE_OK dup_literal_unsat: False
  DEPTH3_CASE_OK 3var_all8_unsat: False
  DEPTH3_CASE_OK 3var_7clauses_sat: True
  DEPTH3_RANDOM_OK: total=30 sat=28 unsat=2
  AST_AUDIT: {'floats': [], 'float_ids': [], 'divs': [], 'fdivs': 0}
  ALL_CHECKS_PASSED
  FINDER_EXIT=0
  ```

## 5. Gate 2 Residuals
- Gate 2 pending with `watch-4` (`#805`). Check post-2011 literature citing `CSL.2011.367` / Kopczyński / Barceló–Libkin–Poggi–Sirangelo (`JACM 2010`) for any depth-2 `PTIME` or depth-3 `NP`-completeness result on trivial tree automata.
