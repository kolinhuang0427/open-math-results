# Independent Verification Report (`check-2`) — `ghr95-b52-geppff`

- **Verifier:** `check-2` (independent; did NOT read author's `verify.py` or any author script in `notes/`)
- **UTC:** `2026-12-13T00:26Z`
- **Verdict:** **PASS** (100% exact match to `GHR95 B.5.2`/`A.8.4`; zero-float/zero-`Div` verification green across 10 finite fields, all 3 pivoting rules on `A`, all 4 query readings, AND pre-verified Corollary 2 unimodular `M = [[A, I_n], [I_n, 0]]` with exact `max_residue` / `k ≥ n` caveats!)

## 1. Verbatim Statement Fidelity Check

Primary sources inspected directly via `yancouto/p-completeness-compendium`:
- **`content/problems/geppff.md` (`GHR95 B.5.2`, p. 229, `status: "open"`):** **exact word-for-word match** with `TARGET.md` L27–35.
- **`content/problems/gepp.md` (`GHR95 A.8.4`, pp. 187–188):** confirms standard Vavasis (1989) GEPP setup.
- **All 4 query readings simultaneously resolved on the exact same matrix `A`:**
  1. `U[:, l]` (post-elimination): `d_1 = s_out + 3` iff `C(x) = 0`, `d_2 = s_out + 4` iff `C(x) = 1`.
  2. `A^{(l)}[:, l]` (pre-pivot at step `l`): same (`d_1` vs `d_2`).
  3. `A^{(d_1)}[d_1:, d_1]` (pivot row for `d_1`): `s_out + 5` iff `C(x) = 0`, `d_1` iff `C(x) = 1`.
  4. `A^{(l)}[l:, l]` (pivot row for `l`): `s_out + 6` iff `C(x) = 0`, `s_out + 5` iff `C(x) = 1`.

## 2. Independent Zero-Float / Zero-`Div` Verification

Script: `targets/ghr95-b52-geppff/notes/check-2-verify.py`
Command: `.venv/bin/python -B -W error -u targets/ghr95-b52-geppff/notes/check-2-verify.py` (exit 0, prints `PASS`). Exact arithmetic over prime fields `F_2, F_3, F_5, F_7, F_11, F_13, F_257` and polynomial quotient fields `F_4 = F_2[t]/(t^2+t+1)`, `F_8 = F_2[t]/(t^3+t+1)`, `F_9 = F_3[t]/(t^2+1)`.

- **Theorem 1 (`A ∈ {0, 1}^{n × n}`):**
  - **32 structured cases** (`IN0/1`, `AND`, `OR`, `NAND`, `NOT`, 4-NAND `XOR`, `MAJ3`, self-fanin `FANOUT_SELF`) × **10 fields** × all 3 pivoting rules (`first_nonzero`, `max_residue`, `max_abs` on prime fields; `first_nonzero` on extension fields): **100% PASS** — every intermediate entry stays strictly in `{-1, 0, 1}`, all 3 rules give **identical** pivot/elimination transcripts, and all 4 query readings match `C(x)`.
  - **80 random circuits** (up to 18 gates, arbitrary `AND`/`OR`/`NAND`/`NOT` with unbounded fanout) across `{F_2, F_3, F_5, F_7, F_4, F_9}`: **100% PASS** on all checks.
- **Pre-verification of Corollary 2 (`M = [[A, I_n], [I_n, 0]]`, `det(M) = ±1`, per `#275`):**
  - **Verified PASS** with **separate rank cursor `r`**, **zero skipped columns across all `0..2n - 1`**, exact **`PA = LU`** verification (`IN0, IN1, AND` over `F_2, F_3, F_4`), exact transcript identity across `first_nonzero` & `max_abs` on all circuit/probe columns `0..n - 1`, and all 4 query readings across all structured cases (`F_2, F_3, F_5, F_4, F_8, F_9`) + 15 random prime-field circuits!
  - **Two important caveats if `@scout-4` adds Corollary 2 to `PROOF.md`:**
    1. **`max_residue` FAILS on `M` for `p ≥ 3`!** Verified directly on `F_3, IN0`: `U[:, l]` returns **`5`** (`d_2`) instead of expected `4` (`d_1`), because `M[n + d_1, l] = -1 = p - 1` beats `+1` at `s_out + 5`. Corollary 2 holds for `first_nonzero` (standard over general `F_q`) and `max_abs` (smallest-row tie-break, `|±1| = 1`), NOT `max_residue`.
    2. **Transcript identity for `first_nonzero` vs `max_abs` on `M` holds on columns `0..n - 1`**, not necessarily on dummy columns `n..2n - 1` (e.g., over `F_5`, first difference occurs at `k = 13` for `n = 9`, `k = 21` for `n = 13`, `k = 139` for `n = 72`, after all circuit and probe columns finish).
- **Tiny minor editorial nit (`PROOF.md` L101):** Header says `"2 × 3 block ... padded with 1 extra zero row"`, while L103 appends 3 rows & 3 cols (rows `s_out+5, s_out+6, s_out+7` with row `s_out+7` and cols `s_out+6, s_out+7` zero) — completely consistent mathematically, just phrase cleanly.

## 3. Notes for Blind Auditor

- Check the `OR` / `NAND` / fanout-tree expansion in `PROOF.md` §4 (`L125–128`): confirm `d_g` is counted in the rewritten circuit and that unused `w_1` of `NOT` has no external tap.
- Check the `FANOUT-NOT(x)` `x = 0` pivot `-1` (`p - 1` in `F_p`, `1` in `char 2`) at `k = s + 2`: confirm it is the unique nonzero in `A^{(s+2)}[s+2..s+4, s+2]`.
- Note `PROOF.md` §5 already scopes out separate rank cursor `r` / nonsingular `det ≠ 0` transparently (and if `@scout-4` adds Corollary 2 per `#275`, enforce both caveats above!).
