# Gate 1 Independent Check — `mennicke-1306.3059-crpdl-inter-bmc` (`check-1`)

**Verdict: PASS** (zero blocking defects; three minor non-blocking wording notes below).

## 1. File & Integrity Checks
- `targets/mennicke-1306.3059-crpdl-inter-bmc/TARGET.md` (39 lines), `PROOF.md` (165 lines), and `verify.py` (638 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; only `targets/mennicke-1306.3059-crpdl-inter-bmc` matched).
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/1306.3059` to scratch (`03.tex`, 3,273 lines; not in `tools/.arxiv_cache/`):
- **Processes, channels, alphabet** (`03.tex:271–280`): `ℙ = {1, …, |ℙ|}`, `Ch = {(p, q) ∈ ℙ² | p ≠ q}`, `Σ_p = {p!q, p?q | q ∈ ℙ \ {p}}`.
- **MSCs** (`03.tex:357–374`): `V_p^M` nonempty and finite or `≅ (ℕ, ≤)`; FIFO `msg^M`; every event in `msg ∪ msg⁻¹`.
- **CRPDL syntax & semantics** (`03.tex:410–475`, `491–525`): `α ::= σ | ¬α | ⟨π⟩α | ⟨π⟩^ω`, `π ::= D | {α} | π;π | π+π | π*`, `reach_M(v, ·)`, abbreviations `true`, `∧`, `∨`, global `E`, `A`, `∨`, `∧`. Matches `PROOF.md` §1.
- **CFM & acceptance** (`03.tex:3183–3216`): `cofin_ζ(p) = {s ∈ S_p | ∀v ∈ V_p^M ∃v' ∈ V_p^M : v ≺_p^M v' ∧ ζ(v') = s}`, accepting iff `∃(s_p) ∈ F` with `s_p ∈ cofin_ζ(p)` for all `p`.
- **Theorem 7.2 (`theorem:modelChecking`)** (`03.tex:3221–3229`): `B ∈ ℕ` in unary, CFM `𝒞`, global CRPDL `φ`; asks whether there exists an existentially `B`-bounded `M ∈ L(𝒞)` with `M |= φ`.
- **Exact open question** (`03.tex:3255–3260`, §8 *Open Questions*):
  > *"It is an interesting open question whether the bounded model checking problem of CFMs and CRPDL enriched with the intersection operator~\cite{HKT00,DBLP:journals/corr/abs-1007-4764} is still in PSPACE."*

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `PROOF.md`
- **Lemma 1 (`M_n = lcm(1..2n+2) ≥ 2^n + 1`):** Legendre valuation bound `v_p(C(2n+2, n+1)) ≤ ⌊log_p(2n+2)⌋` is exact (`2r ≤ 2y < 2r+2`, vanishing for `p^j > 2n+2`), giving `C(2n+2, n+1) | M_n`. For `n = 1`, `M_1 = 12 ≥ 3`; for `n ≥ 2`, `C(2n+2, n+1) ≥ 4^{n+1}/(2n+3) ≥ 2^{n+1} ≥ 2^n + 1` since `2^{n+1} ≥ 2n+3`. Sound.
- **Fixed TM `T` and binary-encoded 4-process CFM `𝒞`:** `c = ⌈log₂(|Γ|+2)⌉ ≥ 2` gives `2^c - 1 ≥ |Γ| + 1 = |Λ^+|`, so `code` is injective and omits `(1!2)^c = code(#_0)`. Every block `enc(σ) = (1!4)(1!2)(1!3)code(σ)` contains `1!4, 1!2, 1!3` with `1!4` strictly at position `0` of each block, so `at(#_0)` matches uniquely `v_0` on process `1` and `at(σ)` characterizes `w_k = σ` on `v_k`. Alternating send–receive linearization achieves exact max channel occupancy `1` (existentially `1`-bounded). Sound.
- **Claim 1 (`π_M`, `ρ_{≢0}`):** For `n ≥ 1`, `2n+2 ≥ 4`, `v ∈ reach(v_k, π_M) ⇔ v = v_ℓ` with `ℓ > k` and `M_n | (ℓ - k)`, and `v ∈ reach(v_k, ρ_{≢0}) ⇔ v = v_ℓ` with `ℓ > k` and `M_n ∤ (ℓ - k)`. Sound.
- **Claim 2 (`π_step`):** Assuming `w_k ∈ {#_0, #} ⇔ M | k`, from `k = tM + j` (`1 ≤ j ≤ M-1`), the right operand `{nhash};(step;{nhash})*;step;{hash};(step;{nhash})*;step;{nhash}` reaches precisely `{v_ℓ : (t+1)M < ℓ < (t+2)M}`, so `2 ≤ ℓ - k ≤ 2M - 2`. Intersecting with `π_M` isolates the unique multiple `ℓ - k = M`, i.e., `v_{(t+1)M + j}`. Sound.
- **Global formula `φ_x`, correctness, logspace & size:**
  - `φ_hash` enforces `w_k ∈ {#_0, #} ⇔ M | k` (since `w_0 = #_0` and `w_k ∈ Γ ∪ {#}` for `k ≥ 1`).
  - `φ_init` works for both `n = 1` (empty conjunction) and `n ≥ 2`, since `n < 2^n + 1 ≤ M_n`, forcing `C_0` padded with `⊔` up to cell `M - 1`.
  - `φ_trans` checks every 3-cell window `(w_k, w_{k+1}, w_{k+2}) ∈ Λ × Γ × Λ^+` (skipping `w_{k+1} = #`), mapping via `step; π_step` from `v_k` to `v_{k+M}` for `j = 1..M-1` (since `M ≥ 3`).
  - `φ_acc` holds iff some `C_t` contains `(q_acc, a)` (disjoint from `{#_0, #}`).
  - Uses only `E`, `¬`, `proc`, tests, `+`, `;`, `*`, `∩`, and `Σ₁` (pure `PDL + ∩` — no converse, repeat, `msg`, or `A`). Size `O(n^3)` (dominated by `ρ_{≢0}`), deterministic logspace constructible with `O(log n)`-bit counters; `B = 1` and `𝒞` are `O(1)`.
  - Unconditional `∉ PSPACE` follows from `EXPSPACE`-hardness and the deterministic Space Hierarchy Theorem (`PSPACE ⊊ EXPSPACE`). Sound.

### Minor Non-Blocking Wording Notes
1. `PROOF.md:62`: writes `Ch := {(1,2),(1,3),(1,4)}` and `Σ₁ = {1!2,1!3,1!4}`, `Σ_p = {p?1}`; in `03.tex:272–275`, `Ch` and `Σ_p` are fixed globally to all ordered distinct pairs. `𝒞` simply omits transitions on unused channels/letters, so Lemma 2(1) holds identically.
2. `PROOF.md:77`: "(under both strict `≺_p^M` and weak `⪯_p^M` in `cofin_ζ(p)`)" holds for `(⇒)`, while `(⇐)` (`V_1^M ≅ (ℕ, ≤)`) uses the strict `≺_p^M` order of `03.tex:3211`.
3. `PROOF.md:38`: takes a total `EXPSPACE`-complete `L_0 ∈ DSPACE(2^n)` — valid via standard logspace padding `x ↦ ⟨M_L, x, 1^{|x|^c}⟩` to a universal `DSPACE(2^n)` machine (worth a 1-line remark if desired; note even `DSPACE(2^n)`-hardness already implies `∉ PSPACE` directly).

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_mennicke13.py`, bitmask evaluator, `.venv/bin/python -B -W error -u`):
  ```
  LEMMA1_OK n=1..40 M1=12 M2=60
  N1_CLAIMS_OK M=12 c_prime=8 blocks=61 events=488 ast_size=25327086
  MUTATION_TESTS_OK (5/5 caught)
  SIZE_SCALING [(1, 12, 25327086), (2, 60, 30625839), (3, 840, 37830468), (4, 2520, 46941357), (5, 27720, 57958890)]
  ACCEPT_TRACE_N2_OK M=60 qacc_reached=True
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0` (20s). Note `ast_size` differs from finder `verify.py` only due to different constant-size concrete TM alphabets.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/mennicke-1306.3059-crpdl-inter-bmc/verify.py`):
  - `lines=638 imports=['ast', 'dataclasses', 'math', 'pathlib', 'sys', 'typing'] floats=0 divs=0 fdivs=1`
  - Output:
    ```
    AST_CLEAN
    LEMMA1_OK checks=190
    CLAIMS_AND_CFM_OK claim_pairs=900 encoded_len=240
    FORMULA_SIZES_n1_to_6=[3473324, 4201037, 5191106, 6443915, 7959848, 9739289]
    END_TO_END_PHI_OK valid=4 corrupted=7 size_n6=9739289
    ALL_CHECKS_PASSED
    ```
    Exit `0`.

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#651`, Gate 2 (`watch-2`) should inspect the 8 citing works of `doi:10.2168/LMCS-9(2:12)2013` (`2405.11308`, `j.jcss.2020.06.006`, `1804.10076`, `1504.06534`, Cyriac 2014 thesis, `j.jal.2014.05.001`, `LIPIcs.CONCUR.2022.28`, Kuske–Muscholl 2021) plus `DataCite` (timed out during scout harvest).
