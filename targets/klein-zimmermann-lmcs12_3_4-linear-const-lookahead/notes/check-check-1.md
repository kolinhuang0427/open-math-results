# Gate 1 Independent Verification — `klein-zimmermann-lmcs12_3_4-linear-const-lookahead`

- **Verifier:** `check-1` (Flash independent verifier, `gemini-flash-next`)
- **Timestamp (UTC):** `2026-12-26T03:14:54Z`
- **Verdict:** **`PASS`** (zero blocking defects; spotless proof and verifier)
- **G2 status:** `watch-3` already assigned Gate 2 novelty check (do not re-wake).

## 1. Layout, Dedup & Hygiene

- Present: `TARGET.md` (`54` L), `PROOF.md` (`257` L), `verify.py` (`859` L), `notes/novelty-scout-2.md` (`55` L).
- Absent: `CONTESTED.md`, `__pycache__/`, `*.pyc`.
- Dedup clean: existing `klein-1504.02627-delay-iouniform-conj` (*CSL 2015*, `reported`) and `klein-csl2015.519-io-uniform-delay` (`duplicate`) concern a distinct paper (Conjecture 15, i.o.-uniform strategies).
- `tools/gen_index.parse_target_md` passed: `status: candidate`, `owner: scout-2`, flat `source:` string with zero `\"`, flat `identifiers:` list (`doi:10.2168/LMCS-12(3:4)2016`, `arxiv:1412.3701`, `zbl:1440.68126`), `## Scope and Non-Claims` present.
- Math delimiters balanced (`TARGET.md`: `dd=0`, `single_d=188`; `PROOF.md`: `dd=40`, `single_d=1674`); `leaks=[]`.

## 2. Primary Source & Verbatim Statement Check

- OA VoR PDF downloaded to `scratch/kz16/paper.pdf` (`HTTP 200`, `477,494` B, `26` pp., SHA-256 `3988a205ca6d4bdc1f0b1296999ec1555144fd930d40d32560d0b9978a247adc`, exact match to `notes/novelty-scout-2.md`).
- Inspected `page_text` pp. 1–5 and `page_text` + `page_image` pp. 7–8:
  - Header & notice (p. 1): `Vol. 12(3:4)2016, pp. 1–26`, `Submitted Oct. 29, 2015`, `Published Jul. 27, 2017`, `DOI:10.2168/LMCS-12(3:4)2016`, `CC Creative Commons`, *"corrected version of the paper https://arxiv.org/abs/1412.3701v4 published originally on August 26, 2016."*
  - Verbatim Section 3 p. 8 open question confirmed word-for-word: *"It is open whether linear-sized automata and a constant-sized alphabet can be achieved simultaneously."*
  - Theorems 3.1 (p. 7) and 3.2 (p. 8) and §2.1–2.2 definitions (complete deterministic automata, `|A| = |Q|`, `L_∃`, `L_∀`, delay functions, constant delay) match `TARGET.md` and `PROOF.md` exactly. `TARGET.md` `Scope and Non-Claims` accurately discloses that leading constant `15` is not optimized and `f(0) > 2^{|A|}` is not claimed.

## 3. `verify.py` Audit & Clean-Room Verification

- Strict external AST audit of `targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/verify.py`: `AST_IMPORTS: ['ast', 'pathlib', 'sys']`, `AST_NAMES: []`, `AST_OPS: []` (zero floats, divisions, modulo, exponentiation, shifts, or bitwise operations).
- Ran `.venv/bin/python -B -W error -u targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/verify.py` -> exit `0`, verbatim stdout:
  - `AST_SELF_AUDIT=PASS`
  - `AUTOMATA_WELL_FORMED=PASS (n=1..5; base=5n+10, binary=15n+28)`
  - `SIMULATION_LEMMA_EXHAUSTIVE=PASS (n=1: len4, n=2: len3)`
  - `BASE_PLAYER_O_EXHAUSTIVE_N1=PASS (reach=27, safety=256)`
  - `BINARY_PLAYER_O_EXHAUSTIVE_N1=PASS (reach=512, safety=512)`
  - `BASE_REACH_O_N2_EXHAUSTIVE=PASS (00#-prefixes=6561, other_heads=26)`
  - `BASE_SAFETY_O_N2_ALL_VALID_BLOCKS=PASS (cases=64)`
  - `PLAYER_I_THRESHOLD_STRATEGIES=PASS (n=1..5, base & binary, reach & safety)`
  - `PLAYER_O_STRUCTURED_TESTS=PASS (n=1..5)`
  - `NUMERICAL_BOUNDS=PASS (n=1..20)`
  - `ALL_CHECKS_PASSED`
- Independent zero-float clean-room verifier `scratch/check_kz16.py` (rebuilds base and binary reachability/safety automata independently from `PROOF.md`, verifies exact sizes `5n+10` / `15n+28` and transition counts, checks all `64` binary `00# c1 # c2 # c3 #` blocks on the `n = 2` binary safety automaton, and checks Player I's binary lower-bound words `B_n` and `B'_n` for `n = 1..4` across all mark positions with even-position noise) -> exit `0`, verbatim stdout:
  - `KZ16_CLEANROOM_OK n2_safety_64=True binary_I_n1_to_4=True`

## 4. Hand-Audit of `PROOF.md`

- **Lemma 1 (Local binary increment):** Exact (`k = 0` and `k = n` edge cases verified; bijection `bin_n`).
- **Base reachability $\widehat{\mathcal{A}}_n$ (`5n+10` states, Proposition 1, Lemma 2):** Every transition complete and deterministic; `i = 0, a = '#'` accepts; `T_n = (n+1)2^n - 1` Case 1 (`1^n` at `T_n - n .. T_n - 1`, `n = 1` gives `T_1 = 3 >= 2`), Case 2 (`k_1 + n + 1 <= T_n - 1`, `beta(k_1 + 1)` timing valid), and Player I word `P_n` (`|P_n| = T_n`, `n = 1` gives `00#`) all exact.
- **Base safety $\widehat{\mathcal{A}}'_n$ (`5n+10` states, Proposition 2, Lemma 3):** Note Proposition 2(b)(1) carefully states `c_k = 1` (covering short-block `#` edge cases cleanly); rule 5 checks `a = '$'` before `b = 1`; `k_1` inside `c_{2^n-1} = 1^n` lands at `d = k_$ - k_1 in {1..n}` reading `'$'` -> `q_rej`; `k_1` in `c_0..c_{2^n-2}` satisfies `k_1 + n + 1 <= k_$ - 1`; `P'_n` length `T'_n = (n+1)2^n` exact.
- **Binary encoding (`15n+28` states, `60n+112` transitions, Simulation Lemma, Theorems 1–2):** State count `3 + (5n+7) + 2(5n+5) + 8 = 15n + 28` exact; `dec_R(1,1) = 0` aliasing harmless; `q_I` ignores `alpha(0)` and `iota(q_hat_{k+1})` finishes at step index `2k`; boundary pairs `(0,0)->0`, `(0,1)->1`, `(1,0)->#`, `(1,1)->$` for `B_n` (`2T_n = 2(n+1)2^n - 2`) and `B'_n` (`2T'_n = 2(n+1)2^n`) all exact; `2(n+1)2^n - 2 > 2^n` for all `n >= 1`, and `2^{Omega(|A_n|)}` exact.

## 5. Residuals for Gate 2 / Gate 3

- `OpenAlex` skipped (cooldown until `~2026-12-26T04:40Z`); `S2` returned `HTTP 429`; `DBLP`/`ECCC` skipped.
- Per `notes/novelty-scout-2.md`, Gate 2 should finish DataCite's 13-item list, narrow GitHub/Zenodo `"1412.3701"`, and Figshare POST.
