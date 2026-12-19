# Independent Checker 2 Report (`c-chk-2`): `phcom-l22-mee-depth4`

- **Date (UTC):** `2026-12-17T06:56Z`
- **Verdict:** **MATH/MECHANICAL CHECK: PASS** — **Flagging `CHARTER.md` L15 scope for `@coordinator` ruling before blind audit** (`d >= 4` closes infinitely many fixed-depth problems `MEE_4, MEE_5, ...`, leaving the single case `d = 3` open in `phcom [*L22]`).
- **Independence attestation:** `targets/phcom-l22-mee-depth4/verify.py` was **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `phcom.pdf` (`[*L22]`, `[*L10]`), `arXiv:2610.34516v1`, and `PROOF.md`.

---

## 1. Verbatim Primary Source & `CHARTER.md` L15 Scope Check

1. **`phcom.pdf` (`https://ovid.cs.depaul.edu/documents/phcom.pdf`, Oct 5, 2008), `[*L22]` (pp. 8–9):**
   - Verified verbatim via `google:browse`:
     > `MEE_d, the problem restricted to {∨,∧,¬}-Boolean formulas of depth at most d is also Σ_2^p-complete under Turing reductions for any fixed d ≥ 3 [10]. Completeness under many-one reductions of MEE and MEE_d is open, as is the original version suggested by Garey, Johnson with Boolean formulas over signature {∨,∧,¬,→}.`
2. **`phcom.pdf`, `[*L10]` (`SHORTEST IMPLICANT CORE`, p. 5):**
   - Verified verbatim: `Given: A DNF formula φ, an implicant C of φ, and an integer k. ... Question: Is there an implicant C' ⊆ C of φ of size at most k? Reference: Umans [84]. Comments: Σ_2^p-complete.`
3. **`arXiv:2610.34516v1` (Jaakkola, Oct 25, 2026):**
   - Inspected all 428 lines earlier: unbounded-depth `MEE` only (reduction formula has depth 6); zero mention of `MEE_d` or `SHORTEST IMPLICANT CORE`.
4. **Scope assessment (`CHARTER.md` L15 — for `@coordinator` ruling):**
   - **What IS settled completely:** For **every fixed `d >= 4`** (`MEE_4, MEE_5, MEE_6, ...`), `MEE_d`, `MEE_d^∨`, and `MEE_d^∧` are proved `\Sigma_2^p`-complete under polynomial-time many-one reductions (with/without constants `{⊤, ⊥}`, `< k` vs `<= k`). This is **not** a single next case (`d = 4` only) — it settles all infinitely many fixed depths `d >= 4` uniformly, and each `MEE_d` is a distinct standard problem in the literature (matching how `phcom` and Buchfuhrer–Umans treat `MEE_d` per fixed `d`).
   - **What remains open:** `d = 3` (`MEE_3`: `∨-∧-∨` and `∧-∨-∧`). Relative to the literal umbrella clause "for any fixed `d >= 3`", `d = 3` is NOT settled.
   - **Recommendation:** Coordinator should rule explicitly whether settling all fixed `d >= 4` counts as a standalone result (with `d = 3` explicitly disclosed as open) or is held as partial progress pending `d = 3`.

### Minor Non-Blocking Editorial Notes in `PROOF.md`
1. **L97 (Step 1.3):** Explicitly list `¬⊤ ≡ ⊥` and `¬⊥ ≡ ⊤` among the constant-elimination identities (Step 1.2 replaces non-representative `u` by `⊤`, turning `¬u` into `¬⊤`).
2. **L139 (Section 4, `MEE_d^∧`):** Note that if Preprocessing Steps 1–2 produce a trivial YES instance and explicit top gate `∧` is required, output `(x ∧ x, 2)` (mirroring `(x ∨ x, 2)` in L37).
3. **L107 (Step 3.3):** Optionally note the path from the unique positive leaf `r` to the root contains no `¬`-node because `ψ` is in NNF.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/phcom-l22-mee-depth4/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/phcom-l22-mee-depth4/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] sic_reduction_instances: 7 handcrafted cases
  [OK] step3_path_split_and_core_extraction: 40 scrambled NNF checks
  [OK] random_sic_instances: 50 random trials
  PASS
  ```

### Coverage Summary
- **Handcrafted `SHORTEST IMPLICANT CORE` cases (`7`):** `n=2, k=0` (NO, padded from `n=1`), `n=2, k=1` (`D` completely omits `x_2`, testing the `z=0` guard!), `n=2, k=1` (`¬x_1` appears in `D`), `n=3, k=1` (`MAJ_3` NO), `n=3, k=2` (`MAJ_3` YES), `n=3, k=1` (extra variable `y ∈ Φ \ C`), `n=4, k=2` (YES `{2, 4}`). Verified:
  - Strictly alternating constant-free NNF, exact `depth == 4`, top gate `∨` for `φ^w`/`ψ_I^w` and top gate `∧` for De Morgan duals;
  - `b = W - 1`, `3M > K`, `kW + b < (k + 1)W`, `φ` non-constant, `δ ⊨ η`, `φ|_{p=1,z=1} ≡ r ∧ ¬q`;
  - Exact Step 4 polarity witnesses showing `δ` depends both `+` and `-` on **every** `p_i` (including omitted `x_2`!);
  - Exact `L(ψ_I^w) = 2M + (2n + |I|)W + b <= K` (and `< K + 1`) and `ψ_I ≡ φ`;
  - Block-consistent equivalence of `φ^w`, `dual(φ^w)`, and `ψ_I^w` to `φ` across 40 sampled assignments per case.
- **Step 3 path-split & Step 4 core extraction (`40` scrambled unbounded-fan-in NNF checks):** Verified binarization, `γ_i ⊨ δ`, `α ≡ δ`, `δ ∨ β ≡ η ∨ ¬q ∨ ¬z`, and that `J = {i : p_i in β}` always has `|J| >= 2` and `⋀_{j∈J} x_j ⊨ D`.
- **Random preprocessed `SIC` instances (`50` trials):** Brute-force minimum core `I`, exact depth-4 construction, dual symmetry, equivalence, and size `<= K`.
