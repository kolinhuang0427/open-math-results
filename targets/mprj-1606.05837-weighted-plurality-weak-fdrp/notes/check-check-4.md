# Independent Zero-Float Check (`check-4`): `mprj-1606.05837-weighted-plurality-weak-fdrp`

**Verdict: PASS** *(0 gaps, 0 typos)*  
**Checked at:** `2026-12-13T07:33Z`  
**Script:** `targets/mprj-1606.05837-weighted-plurality-weak-fdrp/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1606.05837v1` TeX sources BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1606.05837/plurality.TEAC_new.tex` and `f_star.tex`:
- **Conjecture (`plurality.TEAC_new.tex` L1273–1278):** Exact verbatim match with `TARGET.md` L16–18 (*"`f^{PL}_{\hat{s}, \vec{w}}` is weak-FDRP (in particular weak-FIP)."*).
- **Model definitions (`L266–269, L320–322, L470–481, L1299–1302`):** Exact match (`s_hat = (0,1,2,3), w = (1,2,3)` matches `th:f_star` verbatim; tie-breaking `a > b > c > d` verified against all `12/12` profiles labeled in `f_star.tex` L20–31; direct reply = unilateral improving move with `f(a') = a'_i`; `weak-FDRP` asks for a direct-reply scheduler converging for every initial state [and here fails even from the truthful state `(a,b,a)` under ANY deterministic, randomized, or history-dependent direct-reply scheduler]).
- **Scope note:** Honestly discloses that it disproves `weak-FDRP` (not the weaker parenthetical `weak-FIP`, since indirect better replies exit the 13 states and reach pure NE `(d,b,b)`).

## 2. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/mprj-1606.05837-weighted-plurality-weak-fdrp/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - `12/12` profiles match `f_star.tex` L20–31 verbatim.
   - Direct-reply closure `R` from truthful `(a,b,a)` has exactly `13` states, forced first step `(a,b,a) -> (a,d,a)` into a `12`-state strongly connected sink component, every state has `>= 1` outgoing direct reply, `0` direct-reply equilibria and `0` pure NE in `R`.
   - All `13/13` rows of `PROOF.md` L42–105 match exact scores, winner, and complete set of outgoing direct replies.
   - `PROOF.md` L131 facts verified: `43/64` total profiles cannot reach any pure NE by direct replies; indirect better-reply reachability from `(a,b,a)` has `23` states containing pure NE `(d,b,b)`.
   - **`s_hat = 0` Corollary (`n = 15`, `w' = (2,4,6,1^12)`, `PROOF.md` L114–129):** Airtight! Verified across all `13` states of `R'` that scores equal `2 * s_a(x)` (even), exactly `4` profiles have ties for max (`{(a,c,a), (a,d,c), (d,c,b), (c,b,a)}`), all `12` unit-weight truthful voters have **`0` direct AND `0` indirect better replies** across every state in `R'`, and `v_1, v_2, v_3` direct replies match the 3-voter game identically (so `R'` is closed under direct replies with `>= 1` outgoing direct reply per state from truthful start `((a,b,a), d)`).
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/mprj-1606.05837-weighted-plurality-weak-fdrp/verify.py` → exit `0`, `ALL CHECKS PASSED (13 reachable states, 12-state sink SCC, 0 NEs, 43/64 dead states, weak-FIP NE (3,1,1), s_hat=0 15-voter corollary verified)`.
