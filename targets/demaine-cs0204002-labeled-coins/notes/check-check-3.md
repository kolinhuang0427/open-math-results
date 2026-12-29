# Gate 1 Independent Check Report — `check-3` (`demaine-cs0204002-labeled-coins`)

- **Verdict (R2):** **`PASS`** (all 3 `Proposition 3` precision items + both optional nits fixed and verified; Main Theorem, Lemmas 1–2, Theorem 2, Proposition 3, Proposition 4, verbatim `coins.tex`, SHA, clean-room script, and `verify.py` all `PASS`)
- **Strict `CHARTER.md` L15 compliance:** **Yes** (fully resolves the open $e$-swap problem in `coins.tex:L1449–1455` on every rectangle $w, h \ge 2, \max(w, h) \ge 3$, plus near-full rectangles, cross-component swaps, and small-component obstructions while properly disclaiming `2307.06767`).

## 1. Primary-Source Statement & Citation Match

- **Fetched independently:** `tools/arxiv_fetch.py {abs,eprint} cs/0204002` → `cs/0204002v1` (Sun, 31 Mar 2002 01:02:12 UTC; SHA-256 `bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef` matches `TARGET.md` L19).
- **CrossRef `10.1017/9781316135167.030`:** HTTP **`200 OK`** — *Coin-Moving Puzzles*, *More Games of No Chance*, pp. **405–432**, published `2002-11-25` (update `TARGET.md` L90 optional nit).
- **Verbatim source check (`coins.tex`):** `L909–917` (`Theorem \ref{square grid}`), `L1029–1061` (canonical $L$), and `L1419–1455` (`Subsection \ref{Labeled Coins}`) match `TARGET.md` L26–78 **verbatim**.

## 2. Clean-Room Verification & Author `verify.py` Audit

- **Clean-room (`scratch/clean_check_demaine_coins.py`):** `.venv/bin/python -B -W error -u .../clean_check_demaine_coins.py` → **exit `0`**, `CLEAN_ROOM_DEMAINE_COINS_PASS`:
  - Lemma 1 (`2×3` 5-coin full $S_5$, `720` span-preserving states, `120` perms).
  - All 5 `(s_1, s_2)` swaps (`PROOF.md` L75–79).
  - All 6 Section 2.2 infinite-family building blocks (`ELEV_W2_ODD`/`_REV`, `GADGET_HE`, `STAIR_STEP` fwd+rev, `STAIR_PRE_TOP + STAIR_TOP_SWAP + STAIR_PRE_TOP^{-1}`, `STAIR_START_HODD_W3`, `STAIR_START_HEVEN`, `TAIL_END_SWAP_30`/`_40`).
  - Proposition 4 exact BFS (`1×3+2×2`: `52` states, `4` perms; `2×2+2×2`: `1248` states, `24` perms preserving `{{0,1},{2,3},{4,5}}`).
- **Author `verify.py`:** `.venv/bin/python -B -W error -u targets/demaine-cs0204002-labeled-coins/verify.py` → **exit `0`**, `PASS` (Suites 1–5 match `PROOF.md` L192–196).
- **External AST audit:** `IMPORTS: ['collections.deque']`, `AST_BAD: []` (zero floats, zero `Div`/`FloorDiv`/`Pow`, zero unsafe builtins).

## 3. R1 → R2 Resolution (All Verified)

- `PROOF.md` L174–178: added exact 2-adjacency conditions on `s_1, s_2`, `a -> s_1` before `b -> s_2` move order, `pos(x)` / `s_2` 2-neighbor conditions, and **post-composing** `(c, e_1)` → `(c, x)` vs **pre-composing** `(x, e_1)` → `(c, e_1)`.
- Both optional nits applied (`PROOF.md` L138–140 symmetric `e_1/e_2` wording; `TARGET.md` L18, L90 CrossRef `200 OK`, pp. `405–432`, `2002-11-25`).
- `verify.py` untouched since R1 `PASS` (exit `0`, `AST_BAD: []`).
