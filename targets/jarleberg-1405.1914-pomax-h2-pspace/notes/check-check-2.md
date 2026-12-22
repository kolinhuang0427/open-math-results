# Gate 1 Independent Check — `jarleberg-1405.1914-pomax-h2-pspace`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T02:51:40Z`
- **Verdict:** **`PASS` (R1 — primary source, L15 scope, DOIs, Lemmas 1–4, clean-room, and `verify.py` are 100% SOUND; 1 tiny cosmetic bib nit noted)**

## 1. Primary-Source Statement & DOI Check
- **Source fetched:** `tools/arxiv_fetch.py abs 1405.1914` + extracted `tools/.arxiv_cache/eprint/1405.1914.src` (`pomax.tex`, 1,332 lines, `pomax.bbl`).
- **Metadata verified:** *Pomax games - a family of partizan games played on posets*, Erik Järleberg and Jonas Sjöstrand, `arXiv:1405.1914v1` (`math.CO`, `2014-05-08`, `Comments: 13 pages`, MSC `91A46, 68R05, 06A07`).
- **Verbatim quotes verified (`pomax.tex`):**
  - Pomax rules (`L109–113`), color convention (`L137–138`: White=Left/`+`, Black=Right/`-`), height (`L879`), `th:nphard` (`L881–884`), `th:pspacecomplete` (`L990–994`), `PSPACE` membership (`L985–988`), order gadget (`L1139–1145`), Open Problem 8.1 (`L1271–1280`): all exact matches with `TARGET.md` and `PROOF.md`.
- **CHARTER.md L15 compliance:** **FULL MATCH.** Proves deciding `P = 0` is `PSPACE`-complete (and computing outcome `{+,0,-}` / exact integer value are `PSPACE`-complete / `PSPACE`-hard in `PSPACE`) for height-at-most-2 pomax games, invariant under the arXiv vs *INTEGERS* 16 `#G2` Left/Right sign swap. Explicit non-claims properly scope out the other §8 open problems and Hashimoto's impartial two-level poset game (`arXiv:2610.19558v1`).
- **DOIs verified (6/6 HTTP `200`):**
  - `10.5281/zenodo.10630010` (DataCite): *Pomax Games -- A Family of Integer-valued Partizan Games Played on Posets*, Järleberg & Sjöstrand. **OK.** (Note: Zenodo registration year `2024`; VoR publication *INTEGERS* **16** `#G2`, `2016-02-29`.)
  - `10.1145/800125.804029` (CrossRef): Stockmeyer & Meyer, *STOC '73*, pp. 1–9 (`1973`). **OK.**
  - `10.4230/LIPIcs.ISAAC.2018.9` (DataCite): Rahman & Watson, *LIPIcs Vol. 123, ISAAC 2018*, pp. 9:1–9:12 (`2018`). **OK.**
  - `10.1145/3397478` (CrossRef): Rahman & Watson, *ACM TOCT* **12**(3):1–18 (`2020-06`). **OK.** *(Tiny cosmetic nit: `PROOF.md` L206 writes `Thomas W. Watson` instead of `Thomas Watson`.)*
  - `10.1016/0022-0000(78)90045-4` (CrossRef): Schaefer, *JCSS* **16**(2):185–225 (`1978-04`). **OK** (real JCSS ISSN `0022-0000`).
  - `10.1145/800113.803629` (CrossRef): Schaefer, *STOC '76*, pp. 41–49 (`1976`). **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Section 2 (`PSPACE` membership):** Play terminates in `≤ |P|` moves; DFS minimax uses `O(|P|^2)` space; `val(P) ∈ [-n_B, n_W] ⊆ [-|P|, |P|]` and binary search via `P + (-v)` finds exact integer value in `PSPACE`. **Airtight.**
- **Section 3 (Construction & height/size):** Preprocessing (dedup, tautologies, empty clause → `B > B`, `k=0` → `W > B` or `B > B`), `C = 8k + m + 1`, Level-2→Level-1-only edges ensure strict height `2` (`k ≥ 1`), vertex count `16k^2 + 2km + 18k + m - 6`, edge count `32k^2 + 4km + 24k - 10 + Σ|C_ℓ| ≤ 32k^2 + 6km + 24k - 10`. **Airtight.**
- **Lemma 1 (Anti-cheating):** Exact non-candy counts `8k - 4 + m` (Black) and `8k - 2` (White), both `≤ 8k + m - 2 < C = 8k + m + 1`; candy-drain uncovers zero opponent candies and leaves `C = 8k + m + 1` moves against at most `8k + m - 4` remaining opponent moves. **Airtight.**
- **Lemma 2 (White starts ⇒ Black wins):** Black touches zero odd assignment elements ⇒ zero White minimal elements uncovered ⇒ White can only play `x_{2j}=β` ⇒ Black replies with distinct `a_{2j-1}^β`. **Airtight.**
- **Lemma 3 (Black starts, `Φ` true ⇒ White wins):** Every boundary (`r=0`, `r=k`, `j=r+1`, `j=k-1`), clause non-uncovering check, and Subcase 1a/1b/Case 2/Case 3 transition checked for `(W1)–(W4)` and `d_B - d_W = 1[r ∈ E]`. **Airtight.**
- **Lemma 4 (Black starts, `Φ` false ⇒ Black wins):** Every boundary (`r=1`, `r=k`, unit clauses uncovered on Move 1 excluded from `d_W, d_B`), Subcase 1a/1b/1c, Case 2, Subcase 3a/3b, and Endgame balance `d_W = d_B` checked verbatim. **Airtight.**
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_jarleberg_1405.py` (self-AST-checked: zero float/complex/div/floordiv/pow/mod).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_jarleberg_1405.py` → exit `0`:
    `CLEANROOM_JARLEBERG_1405_PASS k1=16(9T/7F) k2=7 k3=2`
  - Verified strict height `2`, exact vertex/edge/non-candy counts, lossless exact minimax (with exact `C = 8k + m + 1`) on all `16/16` `k=1` CNFs (`9T/7F`), `7` `k=2` cases (incl. `eq14_eq23`, `xor13_2`, `empty_k2`, unit clauses), and `2` `k=3` 3-round order traps (`k3_true_chain`, `k3_false_peek45`), plus Conway value checks on `m=0` (`0`) and false `k=1` (`-1`).
- **Author `verify.py`:**
  - External AST audit: `EXTERNAL_AST_BAD: [('name', 'float', 72), ('name', 'complex', 72)]` (solely inside `audit_ast()`'s `isinstance` check; zero `/`, `//`, `**`, `%`, `Decimal`, `Fraction`).
  - Dominance shortcut at L360–363 (`fb > fw + tw` / `fw > fb + tb`) verified 100% exact for both starting players.
  - Run: `.venv/bin/python -B -W error -u targets/jarleberg-1405.1914-pomax-h2-pspace/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (`288` L2 + `820` L3/4 adversarial states, `0` failures).

## 3. Non-Blocking Cosmetic Note
- `PROOF.md` L206 writes `Thomas W. Watson` whereas CrossRef `10.1145/3397478` lists `Thomas Watson`.
