# Independent Second Blind Check Report (`c-chk-2`): `beyersdorff-1310.7627-unbhd2xc`

- **Date (UTC):** `2026-12-17T09:11Z`
- **Verdict:** **PASS** (complementing `@c-chk-1` `#1105`; verbatim primary-source match confirmed; exact `r_k` verified `hd(T_2..5) = {2, 3, 4, 4}` and exact `hd(R~_2..4) = {3, 4, 5}`; `0` blocking defects, `2` minor prose cleanup nits `M1`–`M2`)
- **Independence attestation:** `targets/beyersdorff-1310.7627-unbhd2xc/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1310.7627v2` (`L3155–3215`), `arXiv:1309.3060v4` (`L1770`, `L2502–2504`), and `PROOF.md`.

## Minor Non-Blocking Notes
- **`M1` (`PROOF.md` L43 vs L68):** L43 says `(self-loops allowed)` while L68 clarifies `loopless` ladder-trees (required for base case `k = 0`). Update L43 to `loopless`.
- **`M2` (`PROOF.md` L106):** Contains minor inline scratch wording (`"Wait — **WHOA!! CHECK p_0, p'_0:** ..."`).

## Verification Output
- **Command:** `.venv/bin/python -B -W error -u targets/beyersdorff-1310.7627-unbhd2xc/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float`, `0 ast.Div`, exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] x1_decomposition (n=2..8): 7 sizes (H_T=L_n, H_R=L_n--w_{n-1}--L_n)
  [OK] edge_deletion_closure (L_2..L_7): 57 non-bridge deletions
  [OK] exact_rk_hardness: T_2..5={2,3,4,4}, R~_2..4={3,4,5}, fact(a) PASS
  PASS
  ```
