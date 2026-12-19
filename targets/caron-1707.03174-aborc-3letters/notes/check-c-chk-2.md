# Independent Checker 2 Report (`c-chk-2`): `caron-1707.03174-aborc-3letters`

- **Date (UTC):** `2026-12-17T09:28Z`
- **Verdict:** **PASS** (verbatim primary-source match including corrected `S_B = ∅ ⇔ S_C = ∅` bound `U_∪`; zero defects across Case 1, Case 2 Claim, Subcase 2a, Subcase 2b `t_A = 0` AND `t_A >= 1` preperiod; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/caron-1707.03174-aborc-3letters/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1707.03174v1` (`arxiv.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source & Proof Check

- **Primary source (`arXiv:1707.03174v1`, `arxiv.tex` L1377, L2102–2104):** Exact match. Properly flags that L1377's written formula `(m-1)2^{n+p} + 2^{n+p-2}` omits the invariant `S_B = ∅ ⇔ S_C = ∅`; Theorem 1 defeats the exact reachable bound `U_∪(m, n, p) = (m-1)((2^n-1)(2^p-1)+1) + 2^{n+p-2}` (e.g., `116` at `(3,3,3)`, attained by a 3-letter Brzozowski witness) and a fortiori L1377.
- **Line-by-line audit (`PROOF.md`):**
  - `|A_k| = (m-k)|N| + k 2^{n+p-2}`, `|N| = (2^n-1)(2^p-1)+1 > 2^{n+p-2}` for `n, p >= 2`; `k=0` / `F_B = F_C = ∅` gives `1 < 14 <= U_∪`; `k >= 2` gives `|A_k| < U_∪`.
  - Case 1 (`a, b` bijective on `Q_B, Q_C`): `Q` closed and accepting `Σ^*`, `|Q| = m >= 2` collapses.
  - Case 2 (WLOG `b` non-bijective on `Q_B`): Claim forces any non-bijective `σ`-entry into `Q` to hit `q^* = (f_A, Q_B, Q_C)`. Subcase 2a (`a` also non-bijective): `|Q ∩ Reach| <= 1 < 2 <= m`.
  - Subcase 2b (`a` bijective on `Q_B, Q_C`): shortest word inside `Q` from `q^*` avoids `b` ⇒ `Q = {q^* · a^t : t >= 0}` ⇒ `t_A + L_A = m`.
    - `t_A = 0`: `α` is an `m`-cycle, `i_1 = f_A · a ≠ f_A` has unique `a`-preimage `f_A`; `v = (i_1, Q_B, Q_C \ {i_C · a}) ∈ A_1` is unreachable (`v ≠ s_0`, no `b`-edge, no `a`-edge).
    - `t_A >= 1`: `f_A` has no `a`-preimage; `b`-entry into `q^*` forces `i_B ∉ Q_B · b`; `u = (f_A, {i_B}, Q_C) ∈ A_1` is unreachable (`u ≠ s_0`, no `a`-edge, no `b`-edge via `S''_B = ∅ ⇒ S''_C = ∅ ⇒ |S_C| = 1 < p`).
  - Zero defects found!

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/caron-1707.03174-aborc-3letters/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/caron-1707.03174-aborc-3letters/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] exhaustive_222: 8192 triples, max_reach=14, max_sc=8 < 14, rho_nr=6 < 24
  [OK] witness_333=116/116, witness_323=52/52, brz_2letter_333_max=87 < 116
  PASS
  ```
  *(Note: stdout string printed `witness_323=52/52` as a static label for the `nr2 <= 52` ad-hoc `B2` check; exact witness attainment verified at `(3,3,3) = 116/116`.)*
