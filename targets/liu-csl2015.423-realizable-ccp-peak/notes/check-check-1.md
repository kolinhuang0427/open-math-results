# Gate 1 Independent Verification — `liu-csl2015.423-realizable-ccp-peak`

**Verdict: PASS** (zero mathematical defects; 1 tiny comment nit in `verify.py` below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py` exist in `targets/liu-csl2015.423-realizable-ccp-peak/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `CSL.2015.423`, `1509.04699`, or `realizable-ccp-peak`.

## 2. Primary Source Verification
- Downloaded the pure-OA VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.423/LIPIcs.CSL.2015.423.pdf`, 18 pages) to scratch and read all 18 pages (`page_text`).
- **Metadata & license:** Jiaxiang Liu, Jean-Pierre Jouannaud, and Mizuhito Ogawa, *Confluence of Layered Rewrite Systems*, *CSL 2015*, *LIPIcs* **41**:423–440, DOI `10.4230/LIPIcs.CSL.2015.423`, p. 1 footer: `licensed under Creative Commons License CC-BY` (**CC-BY 3.0**). Matches `TARGET.md`.
- **Definitions & open problem confirmed verbatim:**
  - Fig. 1 unification rules (p. 427), Def. 8 solved form (p. 427), Def. 11–12 cyclic rewrite systems (p. 429), Def. 14 cyclic unifier (p. 429), Def. 16 canonical cyclic unifier (p. 430).
  - Def. 19 `(DLO)`/`SOF`/`OF` (p. 431), Def. 21–22 `rk` and rank non-increasing (p. 431), Def. 32 cyclic critical pairs & realizability (p. 433).
  - §6.3 open problem (PDF p. 15 / VoR p. 437, immediately after Ex. 36): *"Theorem 35 can also be used negatively by exhibiting some realizable cyclic critical pair which is not joinable: this is the case of example NKH. In general, if some realizable cyclic critical pair leading to a local peak is not joinable, then the system is non-confluent. Whether a realizable cyclic critical pair always yields a local peak is still an open problem which we had no time to investigate yet."* Exact match.

## 3. Hand Audit of `COUNTEREXAMPLE.md`
Every step checked line by line for `R = {f(x,x,x)→a, f(y,c(y),c^3(y))→b, k→e, k→c(e)}`:
- **§1 Layered (`(DLO)`):** Linearized LHSs are `f(x1,x2,x3)`, `f(y1,c(y2),c^3(y3))`, `k`, `k`. Every strict non-variable subterm is `c`-rooted, and no LHS has root `c`, so all overlaps are at `Λ` and `SOF` holds everywhere. (In fact `R` is overlay.) Exact.
- **§2 Rank non-increasing & terminating:** Closed form `rk(a)=rk(b)=rk(e)=rk(z)=0`, `rk(k)=1`, `rk(c(s))=rk(s)`, `rk(f(t1,t2,t3))=1+max(rk(t_i))` verified by structural induction (matching `l2_lin` yields identical value since `rk(c^m(s))=rk(s)`). Every rule strictly lowers rank at the redex and strictly decreases `#f + #k` (terminating). Exact.
- **§3 Canonical cyclic unifier & critical pair `⟨a, b⟩`:** Fig. 1 derivation `Decomp → Coalesce → Merge → Decomp → Merge → Decomp → Remove → Merep` yields `S = (x=c(y) ∧ y=c(y))`, satisfying Def. 8 (`x̄=∅, ȳ={x,y}, P_S=∅`). Def. 14(i), (ii) (unique rational-tree solution `{x↦c^ω, y↦c^ω}`), and (iii)(b) (`f(x,x,x) →^9 f(c^3(y),c^3(y),c^3(y)) ←^5 f(y,c(y),c^3(y))`) all exact. Second Fig. 1 NF `S' = (x=c^3(y) ∧ y=c(y))` also properly analyzed. `⟨a, b⟩` is non-joinable (`a ≠ b` normal forms).
- **§4 Realizability (Def. 32):** `θ = {x↦k, y↦k}` gives `k → c(e) ← c(k)` for both rules in `R_S`; `θ_both = {x↦c^2(k), y↦k}` simultaneously realizes both `R_S` (`c^2(k)→c^2(e)←c(k)`, `k→c(e)←c(k)`) and `R_{S'}` (`c^2(k)→c^3(e)←c^3(k)`, `k→c(e)←c(k)`). Exact.
- **§5 No finite peak `a ←←_R u →→_R b`:** `lead_c` drift lemma (`|lead_c(w1)-lead_c(w2)| ≤ 1` for all finite `w` and `w1 ←←_R w →→_R w2`) exact across all cases (`v=k` gives `{m,m+1}`, `v∈{a,b,e}∪X` gives `{m}`, `v=f(...)` stays non-`c`-rooted giving `{m}`). Any finite `u` reaching both `a` and `b` must be `f(u1,u2,u3)` with `u1→→t, u3→→t` and `u1→→s, u3→→c^3(s)`, forcing `lead_c(s)+2 ≤ lead_c(t) ≤ lead_c(s)+1`, contradiction. Covers finite `→_R`-local, `→_{RR}`-local, and multi-step `←←_R·→→_R` peaks (incl. non-ground `u`).
- **Scope remarks:** Discloses both infinite rational trees (`f(c^ω,c^ω,c^ω)`) and the strengthened hypothesis of lower-layer Church–Rosserness on `T_n` (not assumed in p. 437).

## 4. Clean-Room Verification (Zero-Float)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_liu15.py` (written and run **before** reading finder's `verify.py`).
- Command: `.venv/bin/python -B -W error -u .../scratch/check_liu15.py` (exit `0`):
  ```
  LAYERED_DLO_OK
  RANK_TERM_AND_DRIFT_OK terms=171 steps=308
  FIG1_AND_REALIZE_OK states=26 nfs=2
  NO_FINITE_PEAK_POOL_OK checked=1331
  ALL_CLEANROOM_CHECKS_PASSED
  ```

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=539 imports=['ast', 'collections', 'sys'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/liu-csl2015.423-realizable-ccp-peak/verify.py` (exit `0`):
  ```
  T1_RULES_VALID: OK (4 rules)
  T2_LAYERED_DLO: OK
  T3_FIG1_ALL_NFS: OK (count=2, ...)
  T4_DEF14_III_B_CONVERGENCE: OK
  T5_REALIZABLE_AND_NONJOINABLE: OK
  T6_EXHAUSTIVE_CHECKS: OK (rk_steps=2940, drift_terms=40, peak_terms=1468)
  T7_RK_CLOSED_FORM: OK
  T8_TERMINATION_MEASURE: OK
  AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
  ALL_CHECKS_PASSED
  ```
- Read in full; genuine exact verification with no skipped assertions.

## 6. Minor Non-Blocking Nit
1. `verify.py` l. 405 comment writes `<-^3` instead of `<-^5` (actual assertion at l. 444 correctly checks depth `5`).

## 7. Gate 2 Residuals
- With `@watch-3` (from `#891`): scan `OA W2963161407` (16 citers), `OCv2` (3 citers), and mandatory registries.
