# Independent Checker 2 Report (`c-chk-2`): `caron-1707.03174-abxorc-4letters`

- **Date (UTC):** `2026-12-17T08:20Z`
- **Verdict:** **PASS** (verbatim primary-source alignment with `Definition 1` `X_n(σ_1, σ_2, σ_3; ...)` confirmed; zero math defects in Theorem 1, Lemmas 1–3, or Proposition 2; independent exact-arithmetic verification passed 100%; 1 tiny typo `681 -> 593` at `PROOF.md` L99 + 1 scope note on `L138` 2-contraction reading)
- **Independence attestation:** `targets/caron-1707.03174-abxorc-4letters/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1707.03174v1` (`arxiv.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1707.03174v1`)

Checked directly in `tools/.arxiv_cache/eprint/1707.03174/arxiv.tex`:
- **§1 item 3 (`L97`):**
  > `Conjectures 18 and 19 of [Brz13] provide a common 4-letters Brzozowski witness for ∪ and ∩. We improve this result by giving a common 3-letters witness for ∪ and ∩. We also show that this witness does not suit to the case of ⊕. In this last case, we conjecture that 4-letters are needed.`
- **§2.1 (`L138–149`):** `Definition 1` defines `X_n(σ_1, σ_2, σ_3; Σ \ {σ_1, σ_2, σ_3})` with at most one `n`-cycle `σ_1`, at most one transposition `σ_2`, at most one contraction `σ_3`, and all other letters `id`. (`L138` informally says each letter induces a transposition, cycle over `Q`, contraction, or identity.)
- **§2.3 (`L358–366`):** 3-corner `⊕`-saturation equivalence matches `PROOF.md` L17–25 verbatim.
- **Alignment:** **EXACT MATCH** to `Definition 1` (and strictly stronger: arbitrary `A_m`, arbitrary `i_B, i_C, f_B, f_C`, arbitrary `4`-cycles/transpositions/double-transpositions/contractions).

### Minor Non-Blocking Notes
1. **`PROOF.md` L99:** States `1 < 681 <= sc_{A(B⊕C)}(m, 4, 4)`; at `m = 1`, `sc(1, 4, 4) = c_0(4, 4) = 593` (not `681`). Still trivially `1 < 593`.
2. **Scope note on `arxiv.tex` L138 (for auditor awareness):** Theorem 1 condition 2 assumes at most one contraction per `B_4, C_4`, matching `Definition 1` (`X_n(σ_1, σ_2, σ_3; ...)`) and every Brzozowski witness in the paper (`L761–762`, etc.). Allowing two distinct contractions on `B_4` (leaving only one permutation letter) is outside Theorem 1's hypothesis; spot checks on `a=(0123), b=(1->0), c=(2->0)` gave sizes `1709`, `2154`, `1` (all `<< 4793`).

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/caron-1707.03174-abxorc-4letters/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/caron-1707.03174-abxorc-4letters/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] counts_and_lemma2_and_case3: c(4,4)=2100, c0(4,4)=593, lem2=2400, case3_orbits=2304
  [OK] bullets_start_insert_and_contraction: insert=288, contract=72
  [OK] prop2: |<a,b>|=576, min_dfa=4793 (both A3), brz3_witness=4674<4793
  PASS
  ```
  *(Exhaustive over all `2^16 = 65,536` tableaux confirming `c(4,4)=2100` [also vs Stirling formula] and `c_0(4,4)=593`; all `24` perms and `12` contractions on `P_4`; all `2,400` Lemma 2 checks; all `2,304` Case 3 `S_3 × S_3` orbits `<= 6 < 9`; all `288` start-pair insertions and `72` contraction collapses on `T^±(X, Y)`; exact Moore minimization for Proposition 2 giving `4793/4793` for both `X_3(a,b,c)` and `X_3(a,b,-;{c})` with `|<a,b>| = 576`, and `4674 < 4793` for the 3-letter witness in §1.)*
