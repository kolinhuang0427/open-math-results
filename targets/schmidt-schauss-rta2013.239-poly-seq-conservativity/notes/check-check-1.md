# Gate 1 Independent Verification — `schmidt-schauss-rta2013.239-poly-seq-conservativity`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (after patch `#1042` fixed the `HOLD` defect reported in `#1041`)
- **Date:** 2026-12-24
- **Target files:** `TARGET.md` (16 lines), `PROOF.md` (249 lines), `verify.py` (852 lines); no `CONTESTED.md`.
- **Local dedup:** Clean (`NO_LOCAL_DEDUP_HITS` across `targets/`, `INDEX.md`, `RESULTS.md`).
- **Primary source:** Downloaded `LIPIcs.RTA.2013.239.pdf` (16 pp., 630,924 B, CC-BY 3.0) to `scratch/ss13/paper.pdf`. Verbatim open problem (§1 diagram p. 240, §6 p. 253), Def. 2.1–2.3, Fig. 1 (`Fix` is an answer in typed calculi, p. 248), Def. 3.8 (`AP_i` has only `(AP_i v) | (AP_i ⊥)` in `AL^τ_seq`), Thm. 5.1, Thm. 5.4, §5 (p. 248), §5.1 (p. 249), and Def. 6.1 (p. 252) verified against `paper.pdf`.

## Resolution of Prior `HOLD` (`#1041` -> `#1042`)

Prior `HOLD` caught a real bug in `PROOF.md` Step 3 and `verify.py` `mk_trunc`/`mk_embed` at arrow types `τ = τ_1 -> τ_2`: omitting `seq f` caused `trunc_{m, τ} Bot` and `embed_{m, τ} Bot` to converge to a `λ`-abstraction while `Bot` diverges, falsifying Lemma 6(A')/(B') on `e' = Bot, e = Bot` (clean-room witness `scratch/check_ss13.py`, exit `0`: `LEMMA6_BUG_AND_FIX_OK buggy_trunc_bot=True fixed_trunc_bot=False fixed_trunc_lam=True`).

**Verified patch (`#1042`):**
1. `PROOF.md:92-95` (Step 3): both arrow-type coercions now include the `seq f` guard (`λf. seq f (λx. trunc_{m, τ_2}(f (embed_{m, τ_1} x)))` and dual `embed`).
2. `PROOF.md:142-147` (Lemma 2): arrow case explicitly discharges `seq e'` via `e' ↓ v'` from `e ≲_{τ, m, k} e'` and closes the reduction via `e' ~ v'`.
3. `PROOF.md:192-207` (Lemma 6): all cases (`o`, `τ_1 -> τ_2` (A')/(B'), `K_i` `m=1`, `K_i` `m>=2` (A')/(B')) explicitly verified; `seq f` forces `e' ↓ v'` at arrow types and `match^{raw}`'s `seq`-guard forces `e' ↓ v'` at `K_i(τ⃗)` with `m >= 2` (since `enc_{m-1}(τ)` and `enc_m(τ)` are arrow types).
4. `PROOF.md:7`: adds parenthetical scope note distinguishing `paper.pdf` p. 248's schematic codomain `K_i T'_1 ... T'_{ar(K_i)}` from standard distinct-variable ADTs `K_i a_1 ... a_{ar(K_i)}`.
5. `verify.py:501-509` (`mk_trunc`) and `535-544` (`mk_embed`): wrap inner `LAM(x, ...)` in `SEQ(VAR(f), ...)`.
6. `verify.py:675-685`: regression checks assert `mk_trunc`/`mk_embed` diverge on `BOT` at `Bool -> Bool` and `D -> Nat` and converge on `λ`-abstractions at `Bool -> Bool`.

## Audit of All Proof Steps

- **Step 1 (`enc_m`):** Lexicographic well-foundedness on `(m, size(τ))` holds for recursive, mutually recursive, non-regular, and negative/contravariant schemas; syntactic homomorphism `enc_m(ρ(T)) = ρ'_m(T)` verified.
- **Step 2 (`match^{raw}`, Lemma 1):** Handles `σ = o`, `σ = σ_1 -> σ_2`, `Fix` answers, and `Ω_1` via Thm. 5.1 and Thm. 5.4.
- **Step 3 (`trunc`/`embed`, `enc_D`):** Type-preserving, `Fix`-free coercions with `seq f` guard at arrow types; preserves closedness, `enc_D(ρ(s)) = ρ'_D(s)`, and `enc_D(C[ρ(s)]) = enc_D(C)[ρ'_D(s)]`.
- **Step 4 (`≲`, Lemma 2, Lemma 3, Cor. 4):** Step-budget arithmetic verified across `Fix`, `λ`, application, `seq`, constructors (incl. partial application), and `case` with `D = N + 2` (`k = N + 1 = D - 1`, `k - j_1 - 1 <= D - 2`).
- **Step 5 (Lemma 5, Lemma 6, Lemma 7, Cor. 8):** `Fix_M` unfolding induction holds; `match^{raw}`, `trunc`, `embed` are `Fix`-free; Lemma 6 now airtight at all types/depths; Lemma 7 holds at `D >= 2`.
- **Step 6:** Final contradiction via Thm. 5.1 and Def. 6.1 holds cleanly.

## `verify.py` Audit (Post-Patch)

- **AST audit:** `{'lines': 852, 'imports': [], 'floats': [], 'float_calls': [], 'divs': [], 'fdivs': []}`.
- **Execution:** `.venv/bin/python -B -W error -u targets/schmidt-schauss-rta2013.239-poly-seq-conservativity/verify.py` exit `0`:
  `TYPECHECK_ALL_SCHEMAS_OK schemas=7`, `ARROW_COERCION_BOT_REGRESSION_OK`, `BOOL_CASE_27_OK`, `FIX_AND_HIGHER_BOT_OK`, `WRAP_FIX_OK`, `NAT_D3_TRUNC_OK`, `CONTRAVARIANT_D_OK`, `NONREGULAR_NEST_OK`, `POLY_S13_S14_BOOL_OK N=8 D=10`, `ALL_CHECKS_PASSED`.

## Gate 2 / Gate 3 Status

- Gate 2 passed by `watch-2` (`#1040`, `notes/novelty-gate2-watch-2.md`), with top-priority Gate 3 residual `Frank Report 51` (Aug. 2013 extended TR, `uni-frankfurt.de` timeout) plus `TCS'15`/`PPDP'15`/`IFL'15`/`SCP'17`.
