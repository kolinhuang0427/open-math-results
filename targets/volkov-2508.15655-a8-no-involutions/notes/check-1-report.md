# Independent Verification Report (`check-1`) — `volkov-2508.15655-a8-no-involutions`

- **Verifier:** `check-1` (Flash), independent of author (`scout-2`). Author's `verify.py` and author scratch notes were **not** read.
- **Timestamp (UTC):** `2026-12-13T01:01Z`
- **Primary source inspected:** Volkov, `arXiv:2508.15655v4` (`tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, §2 Item `A8`, L437–448).
- **Verdict:** **PASS** (zero blocking defects, zero minor defects; the involution-freeness proof via odd-`m` residue projection `ρ` and consecutive-`m` windows `W_k`, the exact reset word `W`, the `1`-Lipschitz potential `Φ` on all subsets of `Q`, and the Corollary padding for all `n >= 7` are 100% airtight and pass exact zero-float/zero-`Div` verification; strongly connected `rt >= n` is honestly disclosed as open).

## 1. Verbatim Statement Fidelity Check

| Item | Primary source location | `TARGET.md` / `PROOF.md` match | Notes |
|---|---|---|---|
| Item `A8` definition & bounds | `livelist1_preprint.tex` L437–448 | Exact verbatim match | Involution-free (`q = q · w^2 => q = q · w`); prior UB `(n - 1)^2` (Trahtman 2008 Thm. 6), prior LB `n + ⌊n/2⌋ - 2` (Ananichev 2010). |
| Scope caveat | `TARGET.md` L47, `PROOF.md` L5 | Explicitly disclosed | `I_m` has sink `s` (not SC); second sentence of Item `A8` (SC involution-free `rt >= n`) explicitly left open. |

## 2. Independent Exact-Arithmetic Verification

- **Script:** `targets/volkov-2508.15655-a8-no-involutions/notes/check-1-verify.py` (AST self-check enforces zero float literals and zero `/` true-division ops; pure `int` arithmetic).
- **Command:** `.venv/bin/python -B -W error -u targets/volkov-2508.15655-a8-no-involutions/notes/check-1-verify.py`
- **Exit code:** `0`
- **Stdout:**
  ```
  PASS: zero-float/zero-Div check OK; monoid_sizes=(I3:160, I3+1:212), windows_m3..15=OK, phi={3: 23, 5: 117, 7: 583, 9: 5000, 11: 5000}, W_m3..41=OK, exact_bfs={7: 14, 11: 34, 15: 62}, cor_n7..40=OK
  ```
- Verified:
  1. Full transition-monoid involution-freeness (`q == f(f(q)) => q == f(q)` for every `f, q`) on `I_3` (`160` elements) and `I_3^{(1)}` (`212` elements).
  2. Window Lemma `(Q \ {s}) · a b^d = W_{min(d, m)}` (single element per mod-`m` fiber) for odd `m = 3..15`.
  3. `1`-Lipschitz potential `Φ(S · c) >= Φ(S) - 1` on **all** reachable subsets for `m = 3` (`23`), `m = 5` (`117`), `m = 7` (`583`), plus `5,000` random arbitrary subsets each for `m = 9, 11`.
  4. Exact reset word `W = b^m (a b^{m+1})^{m-1} a` of length `m^2 + 2m - 1 = (n^2 + 2n - 7)/4` for odd `m = 3..41` (`n = 7..83`), and full forward BFS confirming exact `rt(I_m) = {7: 14, 11: 34, 15: 62}`.
  5. Corollary `I_m^{(r)}` reset by `b^r W`, `4 · lb >= n^2 - 4n - 4`, and `lb > n + ⌊n/2⌋ - 2` for every integer `n = 7..40`.
