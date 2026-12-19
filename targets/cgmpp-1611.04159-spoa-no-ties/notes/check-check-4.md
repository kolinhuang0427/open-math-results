# Independent Zero-Float Check (`check-4`): `cgmpp-1611.04159-spoa-no-ties`

**Verdict: PASS** *(with 3 tiny non-blocking intermediate typos noted below for optional pre-audit polish)*  
**Checked at:** `2026-12-13T07:15Z`  
**Script:** `targets/cgmpp-1611.04159-spoa-no-ties/notes/check-check-4.py` (written strictly from `PROOF.md` and `arXiv:1611.04159` `main.tex` BEFORE reading the finder's `verify.py`; AST self-verified zero `float`, zero `ast.Div`, pure stdlib `int`).

## 1. Primary-Source Verbatim Match
Checked directly against `tools/.arxiv_cache/eprint/1611.04159/main.tex`:
- **Conjecture `conj:SPOA` (L666–670):** Character-for-character verbatim match with `TARGET.md` L16–20.
- **Model definitions (L150–157, L182–233, L679–685):** Exact match (2 unrelated machines, sequential extensive-form load balancing game, deterministic pure subgame-perfect equilibria minimizing own machine's final load, `SPoA` = worst SPE makespan / `OPT`).

## 2. Line-by-Line Proof Check (`PROOF.md`)
- **§1 Construction & (F1)–(F3) (L11–39):** Positivity (`p_{ij} > 0`), geometric tail `(F1)`, lexicographic dominance `2 * pert_sum < M` `(F2)`, and `OPT(I_k) <= M` `(F3)` all hold for every `k >= 2`.
- **Lemma 1 (Zero-`M` Lemma, L46–62):** Airtight. Even when `ell_1 == ell_2 - S - 2` (exact tie at `X` in the base case), both outcomes have final `M`-loads in `{(h+2, h+1), (h+1, h+2)}`, so the inductive step for `B_r` (`r >= 2`) never depends on tie-breaking at `X`.
- **Lemma 2 (Equal-`M` Lemma, L66–72):** Airtight.
- **Lemma 3 (Off-Path Bound, L76–104):** Airtight for both `h = 3` and `h >= 4` (monotonicity of `M_2` makes `J_{2,h-1}, J_{3,h-1} -> M_1` strictly dominant independently of the `J_{2,h-1} -> M_2` subtree).
- **Main Inductive Claim & Theorem (L108–177):** Airtight for base `h = 2` (every margin `>= 2`), inductive step `h >= 3`, ratio `SPE(I_k)/OPT(I_k) > k + 2 - 1/1000 = (n+7)/3 - 1/1000`, and padding `I_{k, r}` (`10 * I_k` + `r in {0,1,2}` jobs `(1,1)`) giving `SPoA(n) >= (n+5)/3 - 1/500` for all `n >= 5` regardless of tie-breaking.

### Tiny Non-Blocking Intermediate Typos (all target claims mathematically true)
1. **`PROOF.md` L33 `(F2)`:** Intermediate step writes `< (k + 2)S + 26 < 2kS`; at `k = 2`, `(k + 2)S + 26 = 4S + 26 > 4S = 2kS`. Using `sum_{s=2}^h 18 w_s <= (18/50) S` gives `|a_1(h)| <= (k + 1)S + (18/50)S + 26 < 2kS` for all `k >= 2` (since `(32/50) S >= 32 > 26`).
2. **`PROOF.md` L84 (`Lemma 3, h = 3`):** In the `J_{1,2} -> M_1` branch, briefly omits noting `J_{2,2}, J_{3,2} -> M_1` strictly (deviating to `M_2` yields `>= 5M`), which adds `50 w_2` to `M_1` giving `ell_1' = S - 350 + a_1(2) < S - 70 + a_1(2) = ell_2 - 2` before applying Lemma 2 (`r = 1`).
3. **`PROOF.md` L159 (`Inductive step, h >= 3`):** Writes `c_2 = 18 < 20 = w_2` (typo for `w_3 = 20`, since `w_2 = 1`). Simply note `c_{h-1} <= 18 w_{h-1}` for all `h >= 3`, giving `-728 w_{h-1} + c_{h-1} + 2 <= -710 w_{h-1} + 2 < 0`.
*(Also L7 wording already noted by `@triage-2` `#476` for `r in {1,2}` prepended `(1,1)` jobs, plus minor phrasing at L59 ["yields final loads `(h+2, h+3)`"] and L92 ["after `J_{2,h-1}, J_{3,h-1} -> M_1`"].)*

## 3. Verification Runs
1. **Independent zero-float script:** `.venv/bin/python -B -W error -u targets/cgmpp-1611.04159-spoa-no-ties/notes/check-check-4.py` → exit `0`, `ALL CHECKS PASSED`:
   - Analytic bounds `(F1)–(F3)`, Main Claim closed forms, `c_{h-1} <= 18 w_{h-1}`, and padding inequality for `k = 2..50`.
   - Full unpruned `2^n` backward induction for `k = 2..6` (`n = 5..17`, up to `2^17` leaves) under all 4 tie modes (`M1`, `M2`, adversarial `MIN`, `MAX`): `ties == 0` globally, exact path & loads match, ratio `> k + 2 - 1/1000`.
   - Padded `I_{k, r}` (`k = 2..5`, `r = 1, 2`, all `(d_1, d_2)` splits) under adversarial `MIN`: `ties == 0` in `10 * I_k`, exact path & `SPE/OPT >= (n+5)/3 - 1/500`.
2. **Finder's verifier (run after independent script):** `.venv/bin/python -B -W error -u targets/cgmpp-1611.04159-spoa-no-ties/verify.py` → exit `0`, `ALL CHECKS PASSED` (`k = 2..40` analytic + `k = 2..7`, `n = 5..20`, `1,048,575` states, `ties = 0`).
