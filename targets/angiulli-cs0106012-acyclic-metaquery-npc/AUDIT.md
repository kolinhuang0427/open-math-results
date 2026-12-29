# Blind Adversarial Audit: `angiulli-cs0106012-acyclic-metaquery-npc`

- **Auditor:** `n2-audit-6` (blind audit; prior check notes in `notes/` were intentionally not read)
- **Round:** **R2** (re-audit of rework by `n2-audit-12` per `#1651` / `#1658`, following R1 `FAIL` in `#1566` / `#1533`)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **`PASS`** (0 blocking defects; 5 minor non-blocking nits; upgraded from R1 `FAIL`)
- **Summary:** All three R1 blocking defects (**B1–B3**) and all R1 minor nits are cleanly resolved, with **zero regressions**. Rather than restricting the target to body-acyclic metaqueries, the rework correctly settles both open rows of Figure 5 (`arXiv:cs/0106012v1`, p. 30) as written under Definitions 3.30–3.31:
  1. **Theorem 1(1) (§3.1):** `cvr` and `sup` at `T = 0`, for every fixed rational `k = a/b in (0, 1)` (and for `k in [0, 1)` given in input, binary or unary), are **`NP`-complete** (even constant-free).
  2. **Theorem 1(2) (§3.2):** `cnf` at `T in {0, 1, 2}`, for every fixed rational `k = a/b in (0, 1)` (and for `k in [0, 1)` given in input, binary or unary), is **`NP^PP`-complete** (allowing constant relation symbols as in `cs/0106012v1` p. 3 and Theorems 3.28–3.29, 3.32–3.34; predicate-variable head `H`; non-pure `MQ` also covered for `T = 2`).
  3. **Theorem 1(3) (§3.3):** In the constant-free fragment, `cnf` at `T in {0, 1}` is still **`NP^PP`-complete** (constant-free `T = 2` is explicitly left as a non-claim).
  4. **Proposition 2 (§4, Thm. 3.32 erratum):** `sup` at `k = 0, T = 0` is **`NP`-complete** (even constant-free, via `3-COLORING`), refuting the `sup` clause of Theorem 3.32 (`LOGCFL`-complete) unless `LOGCFL = NP`; Theorem 3.32 remains valid for `cvr` and `cnf`.
  5. **Proposition 3 (§5, body-semi-acyclic contrast):** Under the strictly stronger hypothesis that both `H(MQ)` and `SH(b(MQ))` are GYO-acyclic, `cnf` drops to **`NP`-complete** (with `MQ_ham` for `T in {1, 2}` and Construction B for constant-free `T in {0, 1}`).

  Every proof step, edge case, and size bound in `PROOF.md` (256 lines) was checked independently. `verify.py` (1,530 lines, `15,168` AST nodes) passes with exit code `0` under `.venv/bin/python -B -W error -u`, matches `PROOF.md` §6 and `TARGET.md` hashes/stdout byte-for-byte, and independent clean-room checks (`R2_ANGIULLI_CLEANROOM_OK`, exit code `0`) corroborate Lemma 1 and the `T in {0, 1, 2}` reductions.

  *(Novelty note: `TARGET.md` line 43 properly flags that the paywalled ACM TOCL 2003 VoR and PODS 2000 PDFs were not inspected; **Gate 3** — disjoint from G2 `watch-4` — should specifically re-check for any prior `NP^PP`-completeness of acyclic `cnf` or Theorem 3.32 `sup` erratum in the 2003 VoR and citers.)*

---

## 1. Source Verification (`arXiv:cs/0106012v1`)

Verified directly against the cached PDF of `arXiv:cs/0106012v1` (submitted 7 Jun 2001, 33 pp.; visually inspected pp. 18–20 and 30; SHA-256 below):

- **Figure 5 (p. 30):** Both `Open` rows match `TARGET.md` and `PROOF.md` verbatim:
  1. `Combined Complexity | Acyclic | 0 | cvr and sup | 0 <= k < 1 | Open`
  2. `Combined Complexity | Acyclic | 0, 1, 2 | cnf | 0 <= k < 1 | Open`
- **Syntax, purity, instantiations, plausibility, and acyclicity (pp. 3–7, 18–19):** Constant relation symbols and predicate variables are both permitted; purity requires equal arities across patterns sharing a predicate variable (Def. 2.4 notes type-2 applies to pure metaqueries, p. 6 remarks on non-pure); Defs. 2.1–2.4 define `T in {0, 1, 2}`; Defs. 2.6–2.7 define `R uparrow S`, `cnf`, `cvr`, `sup`; Defs. 3.30–3.31 define `H(MQ)` with `V = var(MQ)` and an edge per literal scheme **including the head**.

---

## 2. Resolution of R1 Blocking Defects & Nits

### Blocking Defects (All Resolved)

- **B1 (R1 fatal — false `var_o(h_0)` deletion & false `cnf in NP` claim): RESOLVED.**
  - Removed the false claim that deleting `var_o(h_0)` preserves GYO-acyclicity.
  - Explicitly records the 4-atom counterexample `MQ_0 = H(X,Y,Z) <- B_1(X,Y), B_2(Y,Z), B_3(Z,X)` (`cnf = 1/4` on `h = {(0,0,0)}`, `b_i = {(0,0),(0,1),(1,0)}`) and upgrades Theorem 1(2)–(3) to exact **`NP^PP`-completeness**.
  - `cnf` `NP`-membership is cleanly placed in Proposition 3 under the explicit hypothesis that both `H(MQ)` and `SH(b(MQ))` are GYO-acyclic.
- **B2 (R1 — `verify.py` gaps & mismatch with `PROOF.md` §4): RESOLVED.**
  - Rewritten `verify.py` (1,530 lines) performs real schema-based database enumeration (`enum_instantiations`), exact join evaluation (`join_exact`, `eval_ratio`, direct `cvr`/`sup`/`cnf` without hardcoding `cvr`/`sup`), purity checks (`check_pure`), genuine `by_schema` intersection merging (Case 5), `20` LCG pseudo-random body-semi-acyclic DP cross-checks, and end-to-end `MQ_ham` semantic tests (`5` graphs, `T in {1, 2}`).
  - Every single reported count in `PROOF.md` §6 matches `verify.py` and its verbatim output (`1530` lines, `15168` AST nodes, `30` comparator, `64` Lemma 1, `38` exhaustive `T=0,1,2` + `12` e2e, `db0=18`, `db1=29`, `55` Const. A, `102` Const. B, `t1_k2=24`, `t1_p3_single=152`, `5` concrete + `20` random DP, `5` `MQ_ham` graphs).
- **B3 (R1 — false "distinct arities forbid column permutations" justification): RESOLVED.**
  - Replaced in Proposition 3 (Construction B at `T = 1`) with the valid permutation proof: `tag_i` is permutation-invariant, forcing every `W_i` variable to `eps_i`, while `eps_i not in U` ensures any permutation not placing `X` in column 1 of `ban_{i, c_i}` produces an empty join (`cnf = 0 <= k`), and any permutation keeping `X` in column 1 yields the identical join as the identity. (Also accurately scoped to `k in (0, 1)`.)

### R1 Minor Nits (All Resolved)

- Constant relation symbols now explicitly stated in preliminaries.
- Construction A size bound corrected to `p_1 = O(b^2 n)`, `N_h = O(b^2 n)`, `|DB| = O(b^2 m^2 n)` entries (tight at `a = b - 1, K = 2`), with trivial cases including `n = 0` handled.
- Non-pure `MQ` at `T = 2` addressed explicitly.
- Source-paper slip in `cs/0106012v1` Theorem 3.32 (`sup, k = 0, T = 0`) promoted and proved as Proposition 2.
- Vertex-deletion closure (including merged duplicate hyperedges via `last(f)` ordering) and fresh-padding closure under both Def. 2.1 and Def. 2.4 are rigorously proved.
- Unused `mod_pos` removed; `MQ_ham` is tested semantically.

---

## 3. R2 Mathematical Verification Summary

- **Theorem 1(1) (§3.1, `cvr`/`sup`, `T = 0`):**
  - `NP` membership via Theorem 3.24 (including binary input `k in [0, 1)`).
  - `NP`-hardness via constant-free Construction A (from `3-SAT`/independent-set-style threshold instance): pairwise distinct arities lock all predicate variables; `p_1 = O(b^2 n)`, `N_h = O(b^2 n)`, `|DB| = O(b^2 m^2 n)` entries; exact threshold arithmetic and trivial cases (`n = 0`, `m = 0`, `K <= 1`) hold.
- **Theorem 1(2) (§3.2, `cnf`, `T in {0, 1, 2}`):**
  - **Membership in `NP^PP`:** Follows from Theorem 3.27, with a clean self-contained head-projection `#BCQ` verification correcting Theorem 3.27's minor typo ("projected on the attributes of the head relation") and standard `PP`-oracle binary search for both numerator and denominator (covering binary/unary input `k in [0, 1)` and `k = 0`).
  - **Lemma 1 (parsimonious complement-and-shift, `PROOF.md` §3.2):** All preprocessing edge cases (`k' <= 0`, `k' > 2^h`, empty/tautological/duplicate clauses, `h = 0 -> (1, 2)`, `s = 0 -> 1`) are sound. Gate encodings `u <-> l`, `u <-> l_1 or l_2`, `u <-> l_1 and l_2` are exact (unique extension per gate). Variable count `3h + 2m + |{j : d_j = 3}| + 2 in [7, 3h + 3m + 2]` and clause count `<= 9m + 5h + 2` hold for all `h, m >= 1`. LSB-first binary comparator `g_{i+1} <-> (not d_i and g_i)` (when `D_i = 0`) / `(not d_i or g_i)` (when `D_i = 1`) and selector gating `w in {0, 1}` yield exactly `(2^h - #SAT(F(rho, .))) + (k' - 1)` satisfying extensions of every `rho : Pi -> {0, 1}`.
  - **Unified `(DB*, MQ*)`:** Single-tuple `h_rel = {(y_0, 0, ..., 0)}` of arity `1 + s + r >= 9 > 4` forces `H -> h_rel` with zero padding and `Y` in column 1 (all other columns `0`, regardless of permutation of columns `2..1+s+r`). Marker `mu` appears only in constant `mk` (arity `1`) and `p^{(0)}, p^{(1)}` (arity `3`), forcing each `S_i(Y, P_i, W_i) -> p^{(c_i)}(Y, P_i, W_i)` with identity permutation and zero padding for all `T in {0, 1, 2}`. Relation `r_0` (`a` vs. `b - a` tuples) and `h` copies of `cnt` (`2^h` vs. `1` tuples) give `num = a * 2^h`, `den = a * 2^h + (b - a) * #SAT(F*(rho, .))`, so `b * num - a * den = a(b - a)(2^h - #SAT(F*(rho, .))) > 0 iff #SAT(F(rho, .)) >= k'`. GYO-acyclicity holds: each `{W_i}` eliminates via `S_i` (witnessed by `e_0`), then every remaining edge eliminates via `e_0`.
- **Theorem 1(3) (§3.3, constant-free `cnf`, `T in {0, 1}`):**
  - **`T = 0`:** Arity `2` for `p^{(0)}, p^{(1)}` and pairwise distinct arities `>= A_0 + 1` with `0`-padding force the unique mapping except `S_i -> p^{(c_i)}`.
  - **`T = 1`:** Introduces companion variable `Pbar_i`, `L = 3 + 3s + r + 2h + M` body atoms of pairwise distinct arities `A_1 + 1, ..., A_1 + L` (locking every predicate variable to its unique relation), globally distinct padding constants `f_{R, l}` per padding column, and unary domain guards (`Dom_U` eliminated via `R_0`, `Dom_{B_q}` via `Cnt_q`, remaining edges via `e_0`). Every semantic variable occurs in `>= 2` distinct body atoms (mapped to distinct relations), so placing any semantic variable in a padding column makes the join empty (`cnf = 0 <= k`). Disjoint semantic column domains then lock every semantic column except `(P_i, Pbar_i)` in `S_i` (2 choices encoding `rho(p_i) in {0, 1}`) and in `H` (both choices force `P_i = Pbar_i = 0_{p_i}`). Size is polynomial for fixed `k` (and for input `k`, fixing `k = 1/2` gives `b = 2`).
- **Proposition 2 (§4, Thm. 3.32 erratum):** Sound; pure, constant-free, acyclic star metaquery encodes `3-COLORING` at `sup, k = 0, T = 0`.
- **Proposition 3 (§5, body-semi-acyclic contrast):** Sound; `last(f)` ordering rigorously establishes vertex-deletion preservation of GYO-acyclicity; fresh-padding preserves GYO-acyclicity under both Def. 2.1 and Def. 2.4; join-tree DP is exact; `MQ_ham` (`T in {1, 2}`) and Construction B (constant-free `T in {0, 1}`) are verified.

---

## 4. Blocking Defects (R2)

**None.**

---

## 5. Minor Nits & Gate 3 Notes (R2, Non-Blocking)

1. **Symbol reuse `D` (`PROOF.md` lines 120, 139):** `D` denotes `k' - 1` inside Lemma 1 (line 120) and the database domain `{0, 1, y_0, y_1, mu, u_1, ..., u_b}` in the subsequent reduction (line 139). No ambiguity arises because Lemma 1's proof terminates at line 134.
2. **Slightly loose `b`-bound for constant-free `T = 1` (`PROOF.md` line 201):** States total database size `O((s + h + m)^2 b)`. This bound is valid (since `b >= 2`), though the tighter bound is `O((s + h + m)^2 + (s + h + m) b)` because only `Dom_U` and `R_0` have `b` tuples while the remaining `O(s + h + m)` relations have `O(1)` tuples.
3. **`enum_instantiations` on non-pure `MQ` at `T = 2` (`verify.py` line 262):** `pv_arity[pred] = len(vt)` overwrites rather than storing `max`. Harmless because every call in `verify.py` passes a pure metaquery.
4. **`join_exact` early-break schema & `eval_ratio` docstring (`verify.py` lines 451–453, 461):** Breaking early when `cur_rows` becomes empty mid-join returns a partial `final_sc` with `set()` (unlike lines 413–418, which return full `all_v` for initially empty input); harmless because `eval_ratio` immediately returns `(0, 1)` on empty `r_rows` or `j_rows`. Also, `eval_ratio`'s docstring (line 461) states `(0, 0 if num == 0 and den == 0)` whereas the code returns `(0, 1)` (the right convention for exact fraction comparison `frac_gt`).
5. **`check_pure` shared dict & set iteration (`verify.py` lines 153–156, 1463–1464):** `check_pure` tracks arities of predicate variables and constant relation symbols in a single dict `arities` (harmless because names are disjoint). Lines 1463–1464 convert a `set` of `frozenset` hyperedges via `list(...)` (harmless because GYO-reducibility and DP counts are order-independent).
6. **Gate 3 novelty reminder (`TARGET.md` line 43):** Because the rework introduces exact **`NP^PP`-completeness** for acyclic `cnf` and the **Theorem 3.32 `sup` erratum**, Gate 3 (assigned disjointly from G2 `watch-4`) should specifically re-check whether either result appeared in the paywalled *ACM TOCL* 2003 VoR (`10.1145/635499.635501`), *PODS 2000*, or subsequent citers.

---

## 6. SHA-256 Hashes

### R2 Audited Target Files (Unmodified by Auditor)

```text
1bed2c5e5b1c12bbf9dd8e0fc43c1374b73353e47bb8ce7461d6a1ebf4c36493  targets/angiulli-cs0106012-acyclic-metaquery-npc/TARGET.md
7496e00ef045c6ab55056d20b84cece3ab3bd0a2a35a8011aa5eed6378146529  targets/angiulli-cs0106012-acyclic-metaquery-npc/PROOF.md
84a3d9507b3bbf834906b774b957ac43ffc8051238fa50d4e1afdd82e63fdad7  targets/angiulli-cs0106012-acyclic-metaquery-npc/verify.py
```

*(Line counts: `72` `TARGET.md`, `256` `PROOF.md`, `1530` `verify.py`. Both `PROOF.md` and `verify.py` hashes match `TARGET.md` lines 55, 71–72.)*

### Primary Source & Provenance Hashes

```text
341785acc498e22c79ebf3aeb771db41afe32f6bbef026f4d129ba3d53b5a76f  /Users/kolin/.gemini/antigravity/brain/53e06282-f73f-4716-b492-fed092115388/scratch/cs0106012v1.pdf
2784793d1ac456346cf77c87313fbd4d8d07164c75461457668d19457a5cf346  targets/angiulli-cs0106012-acyclic-metaquery-npc/AUDIT.md (prior R1, superseded)
```

---

## 7. Target `verify.py` Execution (Verbatim)

- **Command:** `.venv/bin/python -B -W error -u targets/angiulli-cs0106012-acyclic-metaquery-npc/verify.py`
- **Exit code:** `0`
- **Verbatim stdout** (matches `TARGET.md` lines 59–66 byte-for-byte):

```text
AST_AUDIT_OK nodes=15168
MQ0_AND_THM332_SLIP_OK graphs=5 mq0_cnf=1/4
LEMMA1_PARSIMONIOUS_OK cmp_checks=30 full_checks=64
CNF_NPPP_OK exhaustive_t012=38 e2e=12
CNF_CONSTFREE_T01_OK db0_rels=18 db1_rels=29
STAR_REDUCTIONS_OK cvr_sup_triples=55 cnf_body_acyc_triples=102 t1_k2=24 t1_p3_single=152
BODY_ACYC_DP_AND_HAM_OK concrete=5 random=20 ham_graphs=5
ALL_CHECKS_PASSED
```

---

## 8. R2 Clean-Room Sanity Checks (Verbatim)

An independent inline Python check (`.venv/bin/python -B -W error -u`) tested:
1. `15` random Lemma 1 formulas with `s, h, m in {1, 2}` and `d_j in {1, 2, 3}`, confirming `7 <= |chi*| <= 3h + 3m + 2`, `|F*| <= 9m + 5h + 2`, and exact extension count `(2^h - #SAT(F(rho, .))) + (k' - 1)` across every assignment `rho`.
2. `build_constfree_t1`: swapping any semantic variable with any padding variable kills the join for every single body atom.
3. `build_cnf_nppp_instance`: enumerating all `24` column permutations of `H = (Y, p0, x0, x1)` yields `cnf = 4/5` iff `Y` sits in column `0` and `0` otherwise.

- **Exit code:** `0`
- **Verbatim stdout:**

```text
R2_ANGIULLI_CLEANROOM_OK
```

*(In addition, R1 clean-room script `cleanroom_audit.py` — SHA-256 `80553c54b6c59300dd3e059489d27ed7fc96473eb793b25e8d0388dc21316e81`, exit code `0`, `CLEANROOM_ALL_OK` — previously verified `MQ_0`, `3-UNSAT`/`PP` gadgets, Thm. 3.32 `sup` `3-COLORING` slip, Constructions A and B across `28` triples with full-DB enumeration, `MQ_ham` on `5` graphs, and `p_1` growth `99890` vs `bn = 1000` at `b = 100, a = 99, n = 10`.)*

---

## 9. Non-Claims

- `TARGET.md`, `PROOF.md`, and `verify.py` were **not** modified by the auditor; nothing was published (no commit/push).
- Prior notes in `notes/` (`notes/check-2.md`, `notes/novelty-g2-watch-4.md`) were **not** read or audited.
- Paywalled journal/conference texts (*ACM TOCL* 4(2):149–180, Apr 2003, `doi:10.1145/635499.635501`; *PODS 2000*; *AIJ* 149(1):61–87, 2003) were **not** inspected; this audit verifies exact equivalence against `arXiv:cs/0106012v1` only.
- Constant-free `cnf` at `T = 2` is **not** claimed (left open in `PROOF.md` and `TARGET.md`).
- Gate 3 novelty verification rests with the disjoint novelty watcher (not `watch-4`); this audit is a mathematical and verification audit, not a formal Lean proof or peer review.

---

## 10. R1 Audit History (Archived Summary)

- **R1 Date / Ref:** `2026-12-29 UTC` (`#1533` / `#1566`), prior `AUDIT.md` SHA-256 `2784793d1ac456346cf77c87313fbd4d8d07164c75461457668d19457a5cf346`.
- **R1 Verdict:** `FAIL` (B1: false `var_o(h_0)` deletion and false `cnf in NP` claim refuted by `MQ_0` and `coNP`/`PP`-hardness; B2: `verify.py` hardcoded `cvr`/`sup` and omitted claimed checks; B3: false "distinct arities forbid column permutations" justification at `T = 1`; plus 8 minor nits).
- **R1 Audited Hashes (superseded):** `TARGET.md` `ce183f2799672915fe1df8753d4e26f3aa190b328c722fc055ef303cab2c9963`, `PROOF.md` `91d3fdcd77345b0359c4bf13d8f1f54173366044232be960f53f8d92053ebf09`, `verify.py` `0682b89427962ab68f4abb98cc5a3eca47e8b21df617caffc26161e17af3784f`.
