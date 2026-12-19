# Independent Checker 2 Report (`c-chk-2`): `sinnamon-1805.03375-conj1`

- **Date (UTC):** `2026-12-17T06:40Z`
- **Verdict:** **PASS** (verbatim primary source alignment confirmed with zero semantic drift; independent exact-arithmetic verification of `D_4, D_5, D_6` passed 100%, including direct word-level suffix-convexity, minimality, properness, and exact semigroup/monoid size)
- **Independence attestation:** `targets/sinnamon-1805.03375-conj1/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1805.03375v2` (`tools/.arxiv_cache/eprint/1805.03375/cut_PSC_newpf.tex`) and `COUNTEREXAMPLE.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1805.03375v2`)

Checked directly in `tools/.arxiv_cache/eprint/1805.03375/cut_PSC_newpf.tex` (`12 May 2018`):

- **Conjecture 1 (`\label{conj:syntactic}`, L1300–1303):**
  > `For $n \ge 3$, the syntactic complexity of any proper suffix-convex language of complexity at most $n$ is at most $n(n-1)^{n-2} + (n-1)^2$.`
- **Suffix-convex (L207–208):** `A language $L$ is \emph{suffix-convex} if whenever $w$ and $uvw$ are in $L$, then $vw$ is also in $L$, for all $u, v, w \in \Sig^*$.`
- **Excluded subclasses & properness (L211, L216, L219, L223):**
  - Left ideal: non-empty and `L = \Sigma^* L`.
  - Suffix-closed: every suffix of every word in `L` is also in `L`.
  - Suffix-free: no word in `L` is a suffix of another word in `L`.
  - Proper: suffix-convex and belonging to none of the three subclasses above.
- **Complexity `\kappa(L)` (L233–236):** Every letter of `\Sigma` appears in a word of `L`; `\kappa(L)` is the number of states in a complete minimal DFA over `\Sigma` recognizing `L` (all states reachable from `q_0`, no two distinct states equivalent; L279–280).
- **Alphabet convention (L268, L1253):** `\Sigma` is any finite non-empty alphabet (Sinnamon's own witness in Definition `\ref{def:syntacticwitness}`, L1253, uses `|\Sigma| = 8`). Our counterexamples use `|\Sigma_4| = 7`, `|\Sigma_5| = 8`, `|\Sigma_6| = 8`.
- **Syntactic semigroup & complexity (L320–325):** `T_L = \Sigma^+ / \leftrightarrow_L`, isomorphic to the transition semigroup `T_{\mathcal{D}}` of a complete minimal DFA `\mathcal{D}` for `L` (induced by non-empty words in `\Sigma^+`). Note: for all three counterexamples `D_4, D_5, D_6`, the identity transformation lies in `T_{\mathcal{D}_n}` (`is_monoid=True`), so `|\Sigma^+ / \leftrightarrow_L| = |\Sigma^* / \leftrightarrow_L|`.
- **Triple system axioms & Conditions 1–2 (L380–397, L412–415):** Conditions `(A)`–`(D)`, Condition 1, Condition 2, and `prop:respectimpsc` match `COUNTEREXAMPLE.md` exactly.
- **Alignment:** **EXACT MATCH (zero quantifier/parameter/definition drift).** The conjecture quantifies universally over all proper suffix-convex languages of complexity `\le n` for each `n \ge 3`, so `D_4` alone (and `D_5, D_6` as well) strictly refutes it.

*(Minor note on table row `n=3`: in `COUNTEREXAMPLE.md` L11, `n=3` reports `|\Sigma|=6` and `|T_3|=10`; for `n=3`, `a` acts as the 1-cycle identity on `{2}` and `b, e` do not exist, so `{a, c, d, f, g, h}` indeed gives 6 letters and 10 transformations. This row is informational only and not part of the counterexample.)*

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/sinnamon-1805.03375-conj1/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/sinnamon-1805.03375-conj1/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast` in `check_self_ast_hygiene()`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] n=4: |Sigma|=7, kappa=4, dist_pairs=6, |T_D|=50 > bound=45 (+5), is_monoid=True, sc_pairs=10, |R_n|=33
  [OK] n=5: |Sigma|=8, kappa=5, dist_pairs=10, |T_D|=378 > bound=336 (+42), is_monoid=True, sc_pairs=13, |R_n|=52
  [OK] n=6: |Sigma|=8, kappa=6, dist_pairs=15, |T_D|=3892 > bound=3775 (+117), is_monoid=True, sc_pairs=16, |R_n|=75
  [OK] n=3 tie (10==10); n=7..25 family strictly below bound
  PASS
  ```

### Checks Performed for Each `n \in {4, 5, 6}`
1. **Completeness & alphabet usage:** Every `(q, sym)` maps into `Q_n`; for every `sym \in \Sigma_n`, `delta(0, sym + "hd") = 1 \in F`, so every letter appears in `L_n` (and `L_n \neq \emptyset`).
2. **Minimality (`\kappa(L_n) = n`):** All `n` states reachable from `0` via BFS; all `\binom{n}{2}` state pairs separated by explicit verified distinguishing words.
3. **Exact transition semigroup `T_{\mathcal{D}_n} = T_n^*`:** Exhaustive BFS closure from the generator transformations (without seeding `id`) equals the exact Type 1 `\sqcup` Type 2 `\sqcup` Type 3 set `T_n^*` of cardinality `3n^{n-2} + n - 2`, and contains `id` (`is_monoid=True`).
4. **Suffix-convexity (two independent checks):**
   - **Direct word-definition check (independent of triple systems):** Since all states are reachable from `0`, computed the exact reachable pair set `P = {(r \cdot t_v, 0 \cdot t_v) : r \in Q_n, t_v \in T_{\mathcal{D}_n} \cup \{\mathrm{id}\}}` and verified `\forall (p_1, p_2) \in P,\; \forall t_w \in T_{\mathcal{D}_n} \cup \{\mathrm{id}\},\; (0 t_w \in F \land p_1 t_w \in F) \implies p_2 t_w \in F`.
   - **Triple-system check:** Verified axioms `(A)`–`(D)` on `\mathcal{R}_n` and Conditions 1 & 2 for every `t \in T_{\mathcal{D}_n}`.
5. **Properness:** Verified explicit witnesses `("h", "gc")` (not left ideal: `"gc" \in L_n`, `"hgc" \notin L_n`), `("g", "")` (not suffix-closed: `"g" \in L_n`, `"" \notin L_n`), and `("g", "g")` (not suffix-free: `"g", "gg" \in L_n`).
6. **Inequality check:** `50 > 45` (`+5`), `378 > 336` (`+42`), `3892 > 3775` (`+117`). Also confirmed the remark that `3n^{n-2} + n - 2` ties at `n=3` (`10 == 10`) and lies strictly below `n(n-1)^{n-2} + (n-1)^2` for `n = 7..25`.
