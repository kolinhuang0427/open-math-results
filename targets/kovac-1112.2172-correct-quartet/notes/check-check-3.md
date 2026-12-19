# Independent Zero-Float Dual, Prop. 6 & Raw Mixed-Model CP-SAT Verification (`check-3`)

**Target:** `targets/kovac-1112.2172-correct-quartet/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos; `#1363`/`#1364` journal DOI fix `10.1089/cmb.2013.0004` already applied!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **Untruncated `origin/main:RESULTS.md` & `ls targets/`:** `0` collisions (`1112.2172`, `kovac`, `quartet`, `breakpoint distance`).
- **Verbatim match (`tools/.arxiv_cache/eprint/1112.2172/phylo.tex` L154–157 & `prelims.tex` L1–68):** Exact match for both circular (`|pi cap sigma|`) and mixed (`|pi cap sigma| + (1/2)|T(pi) cap T(sigma)|`) multichromosomal breakpoint models and open question (*"It remains an open problem whether computing the correct quartet (without reconstructing the ancestors) is hard."*).
- **Scope exclusions (`TARGET.md` L32, `PROOF.md` L21):** Honestly excludes unichromosomal/multilinear models and non-promise tie-breaking.

## 2. Independent Zero-Float & Raw Mixed-Model CP-SAT Verification (`notes/check-check-3.py`)

Written strictly from `1112.2172v2` and `PROOF.md` **before** reading or running `verify.py`. Pure Python stdlib `int` + `ortools` CP-SAT (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/kovac-1112.2172-correct-quartet/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Tables 1, 2, 3 pure-integer weak LP duals (`(D1)–(D4)` on `4 * K_4`, `B = 19`):**
  - Table 1 (`T_2`): `ub2 = 1112 == 40*24 + 8*19`, AND explicit closed-form perfect matching `(alpha_1*, alpha_2*)` achieves `1112 == 1112`!
  - Table 2 (`T_3`): `ub3 = 1074 == 40*24 + 6*19`!
  - Table 3 (`PAD4` under `T_1`): `ub_p = 6`!
- **Prop. 6 exhaustive check:** All **`32/32`** `(twist, pu1, pv1, pu2, pv2)` configurations satisfy `best_A >= cur` and `best_A == (7 if same-rail else 6)`.
- **Zero-shortcut raw mixed-model CP-SAT (`2 * S_mixed` over ALL `binom(|V|, 2)` edges + ALL `|V|` telomeres):**
  - `PAD4`: `2*S = (12, 16, 12)` (`S = (6, 8, 6)`).
  - `K_2` (`B = 0`, `28` verts): `2*S = (84, 80, 77)` (`T_1` wins!).
  - `K_2` (`B = 2`, `36` verts): `2*S = (108, 112, 101)` (`T_2` wins!).

## 3. Line-by-Line Audit of `PROOF.md`

- **L41–62 (Lemma 1 vertex-potential weak duality):** Sound (`(D1)–(D4)` handle non-`Pi` edges, telomeres, and `1/2`-per-endpoint component cross-edges).
- **L68–102 (Construction & validity):** Sound (`|V| = 120m + 8K - 4`, four perfect matchings, `O(m)` time).
- **L110–167 (Tables 1–3 & Lemma 2):** Sound (`S_circ(T_2) = S_mixed(T_2) = 40m' + 8B`, `S_mixed(T_3) <= 40m' + 6B`, `PAD4 <= 6` under `T_1`).
- **L173–187 (Lemma 3 decoupling):** Sound (parity pairing of `C` & `D_1, D_2` loses at most `1/2`).
- **L189–265 (Lemma 4 Props. 1–6 & Lemma 5):** Sound (checked all 6 local transformations including termination, distinctness, and exact overlap scoring; `L223` `dz not in alpha_1` preserves score `5 -> >= 5`, `L220/L223` drop unsupported common edges strictly; `S_circ(V_main, T_1) = 41m' + MaxCut(G')`).
- **L271–286 (Theorem 1 strict separation):** Sound (`YES: T_1 - T_2 >= +2`; `NO: T_2 - T_1 >= +3/2` mixed, `>= +2` circular; `T_1, T_2 > T_3` always).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/kovac-1112.2172-correct-quartet/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (Stage 0 AST purity, Stages 1–2 `12/12` `4*G` YES/NO instances, Stage 3 `32/32` Prop. 6, Stage 4 exact mixed-model CP-SAT on `K_2, C_3, K_4, C_5, PAD4` + padded `K_2` flip).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
