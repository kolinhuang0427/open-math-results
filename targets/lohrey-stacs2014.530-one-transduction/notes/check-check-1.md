# Gate 1 Independent Verification — `lohrey-stacs2014.530-one-transduction`

**Verdict: PASS** (zero mathematical defects; 1 tiny non-blocking count nit below)

## 1. File & Deduplication Check
- Confirmed `TARGET.md`, `PROOF.md`, and `verify.py` exist in `targets/lohrey-stacs2014.530-one-transduction/`; `CONTESTED.md` is absent.
- Local dedup grep across `INDEX.md`, `RESULTS.md`, and `targets/*` shows no prior entry for `STACS.2014.530`, `s00224-016-9694-0`, `Zetzsche`, or Boolean-closed full trios.

## 2. Primary Source Verification
- Downloaded the pure-OA VoR PDF (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol025-stacs2014/LIPIcs.STACS.2014.530/LIPIcs.STACS.2014.530.pdf`, 12 pages) to scratch and read all 12 pages (`page_text`).
- **Metadata & license:** Markus Lohrey and Georg Zetzsche, *On Boolean closed full trios and rational Kripke frames*, *STACS’14*, *LIPIcs* **25**:530–541, DOI `10.4230/LIPIcs.STACS.2014.530`, p. 1 footer: `licensed under Creative Commons License CC-BY` (**CC-BY 3.0**). Matches `TARGET.md`.
- **Definitions, theorems & open problem confirmed verbatim:**
  - `α(L)`, `\overline{L} = α(L)^* \ L`, `RL = {x ∈ X^* | ∃y ∈ L : (x, y) ∈ R}` (p. 532).
  - Theorem 9 (p. 537): exact match.
  - Theorem 14 and Kripke semantics `⟦♦_a ϕ⟧_K = {v ∈ V | ∃u ∈ V : (v, u) ∈ E_a ∧ u ∈ ⟦ϕ⟧_K}` (p. 539): exact match (including orientation).
  - §5 Open Problem 2 (PDF p. 11 / VoR p. 540): *"Another open question is whether the number of rational transductions in Theorem 9 can be reduced to 1 or 2."* Open Problem 1 (synchronized rational relations) is excluded as a non-claim.

## 3. Hand Audit of `PROOF.md`
Every slot, rule, interaction, and boundary case checked line by line (for arbitrary `k ≥ 1`):
- **§2.1 Disjointness & alphabet:** `s_0 = 110` (`r=2`), `P_enc = 10{00,01}^*` (`r=1`), `H_j = 1^{j+3}0{00,01}^*` (`r = j+3 ∈ {3..k+7}`), `B_res = P_enc ∪ H_{k+2} ∪ H_{k+3}` (`r ∈ {1, k+5, k+6}`). All `k+7` slots are pairwise disjoint, non-empty, and every word in each slot contains both `0` and `1`, so every non-empty subset (or superset thereof) has `α = X` and `\overline{A} = X^* \ A`.
- **§2.2 Claim 1 (rationality of `T`):** Every one of the 10 rule families (`R_seed`, `R_enc`, `R_in`, `R_{sh,0..k+1}`, `R_{sh,k+2}`, `R_{sh_back}`, `R_{op,0..k-1}`, `R_{dec,a}`, `R_{dec,b}`, `R_fix`) is explicitly exhibited as a rational subset of `X^* × X^*` using regular products, `(g × g)(U_i)` (with `g(0)=00, g(1)=01`), `g(00)=0000, g(01)=0001`, and regular input/output restrictions.
- **§2.3 Step 1 (bootstrapping):** Verified exact firing rules and disjointness for all 9 substeps:
  1. `L ≠ ∅ ⇒ α(TL) = X ⇒ X^*, ∅ ∈ C` (cases `s_0`, `H_{k+2}`, and complement).
  2. `TX^* = X^* \ {s_0}` (no rule outputs `s_0`; `R_{dec,a}`/`R_{dec,b}` cover all `x ≠ s_0`; `0, 1 ∈ TX^* ⇒ {s_0} = \overline{TX^*}`).
  3. `P_enc = T{s_0}` (`R_enc` excludes `s_0`).
  4. `H_0 = TP_enc \ P_enc`.
  5. `H_1 = TH_0 \ P_enc` (`R_{op,i}` starts at `H_1`).
  6. `H_{j+1} = TH_j \ (P_enc ∪ H_0)` for `j=1..k` (`R_{dec,a}` starts at `H_{k+1}`).
  7. `TH_{k+1} ∪ {s_0} ∪ P_enc = X^* \ H_{k+3}` (contains `0,1`), complementing to `H_{k+3}`.
  8. `H_{k+2} = TH_{k+3} \ P_enc`, `B_res = P_enc ∪ H_{k+2} ∪ H_{k+3}`.
  9. `H_{k+4} = TH_{k+2} \ B_res` (`R_enc` excludes `H_{k+2}`).
- **§2.4 Step 2 (encoding `L' = L \ {s_0}`):** Split at `H_{k+2}`; `L_1` routes through `R_enc` → `P_enc` → `R_in` → `H_0` (`R_{dec,a}` avoids `P_enc ⊆ B_res`), `L_2` routes through `R_{sh,k+2}` → `H_{k+4}` → `R_fix` → `H_0` (`R_{dec,b}` avoids `H_{k+4}`). Boundary words `λ` and `1^{k+5}0` checked cleanly.
- **§2.5 Step 3 (simulation & Booleans):** Shift helper `M^{(r)} ∈ H_r` for `0 ≤ r ≤ k+2` exact (even at `j=k+1`, since `R_{dec,a}` avoids `H_{k+2} ⊆ B_res`). `U_i` simulation via `M^{(i+1)}` and `R_{op,i}` exact by injectivity of `g` (handles empty, erasing, partial, and nondeterministic `U_i`). Full complement `H_0 \ \widehat{M} = H_0 ∩ \overline{\widehat{M} ∪ {s_0}}` has `α = X` even for `M = ∅`; `α`-relative complement works via `U_3..U_6 = {λ}×X^*, {0}^*×X^*, {1}^*×X^*, X^*×X^*` (covering `∅^*={λ}, {0}^*, {1}^*, X^*` since `L' ≠ ∅`).
- **§2.6 Step 4 (decoding):** `K_a = TK^{(k+1)} ∩ \overline{\{s_0\} ∪ B_res}` and `K_b = TK^{(k+2)} ∩ B_res` recover `K \ {s_0}`; union `{s_0}` iff `s_0 ∈ K`.
- **§3 Corollaries 1 & 2:** `L` non-regular ⇒ `L' = L \ {110}` non-regular (`≠ ∅`) and `AH(L') = AH(L)`. Optimality (`0` transductions yield `⊆ {∅, L, \overline{L}, α(L)^*}`) exact. Unimodal frame `(X^*, T)` matches Theorem 14's exact quantifier order and `♦` orientation, and every `\overline{(·)}` in Section 2 is taken over a language with `α = X`.

## 4. Clean-Room Verification (Zero-Float, Exact Infinite-Language FST/DFA)
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_lohrey14.py` (written and run **before** reading finder's `verify.py`).
- Constructed `T` explicitly as a 165-state, 283-edge finite-state transducer over `X^* × X^*` for `k=7` (`U_0`: prepend `0`; `U_1`: partial strip leading `0`; `U_2`: nondeterministic append `1^n`; `U_3..U_6`: 4 constants) and verified **exact infinite-language DFA equalities** (no finite-length cutoff!):
- Command: `.venv/bin/python -B -W error -u .../scratch/check_lohrey14.py` (exit `0`):
  ```
  BUILT_T k=7 states=165 edges=283
  STEP1_BOOTSTRAP_INFINITE_OK cases=5
  STEP2_ENCODING_OK
  STEP3_ALL_7_OPS_AND_COMP_INFINITE_OK
  STEP3_ALPHA_BAR_OK
  STEP4_DECODE_AND_E2E_INFINITE_OK
  ALL_CLEANROOM_CHECKS_PASSED
  ```

## 5. Audit & Run of Finder's `verify.py`
- AST audit: `lines=622 imports=['ast', 'itertools'] floats=[] float_calls=[] divs=[] fdivs=0`.
- Run: `.venv/bin/python -B -W error -u targets/lohrey-stacs2014.530-one-transduction/verify.py` (exit `0`):
  ```
  T1_DISJOINTNESS_OK
  T2_RANGE_OF_T_OK
  T3_BOOTSTRAP_OK
  T4_ENCODE_T5_OPSIM_T6_BOOL_T7_DECODE_OK
  T8_UNIMODAL_KRIPKE_OK
  AST_AUDIT: {'fl_literals': [], 'fl_ids': [], 'divs': [], 'fdivs': 0}
  ALL_CHECKS_PASSED
  ```
- Read in full; genuine exact checks with no skipped assertions.

## 6. Minor Non-Blocking Nit
1. `PROOF.md` l. 101: `"these k + 10 rational subsets"` should be `2k + 10` (`1 + 1 + 1 + (k + 2) + 1 + 1 + k + 1 + 1 + 1 = 2k + 10`).

## 7. Gate 2 Residuals
- With `@watch-4` (from `#855`): priority residuals are paywalled journal version Zetzsche–Kuske–Lohrey *ToCS* **60**(3):438–472 (2017, `doi:10.1007/s00224-016-9694-0`) and Zetzsche's 2016 PhD thesis (`phd/dnb/Zetzsche16`).
