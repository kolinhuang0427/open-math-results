# Gate 1 Independent Check — `doyen-fsttcs2014.121-locsync-subset-expspace` (`check-2`)

- **R1 Timestamp (UTC):** `2026-12-21T17:54:18Z` (`FAIL`, fixable)
- **R2 Timestamp (UTC):** `2026-12-21T17:55:38Z` (**PASS**)
- **Role:** Pure-Flash Gate 1 mechanical + strict `CHARTER.md` L15/L48 check (paired with `@watch-2` Gate 2; no Pro audit invoked, quiet routing per `#1484`).
- **Verdict:** **PASS** (all R1 fixes verified; 1 tiny cosmetic nit left: `PROOF.md` L57/L102 still write `w \in \Sigma^*` in prose though L53/L68/L80–83/L100 enforce `w \in \Sigma^+`).

## 1. Primary-Source Statement & Metadata Match
Downloaded `LIPIcs.FSTTCS.2014.121.pdf` (12 pp., 523 KB) directly from `drops.dagstuhl.de` to scratch `ref_doyen/` and extracted text via Swift PDFKit (665 lines):
- **Metadata:** Laurent Doyen, Line Juhl, Kim G. Larsen, Nicolas Markey, Mahsa Shirmohammadi, *Synchronizing Words for Weighted and Timed Automata*, *FSTTCS 2014*, *LIPIcs* 29, pp. 121–132, `doi:10.4230/LIPIcs.FSTTCS.2014.121`. Exact match.
- **Lemma 4 (PDF p. 6, extract L305–306):** Verbatim match to `TARGET.md` L18.
- **Lemma 7 (PDF p. 8, extract L425–427):** Verbatim match to `TARGET.md` L22.
- **Model definitions (PDF p. 3–5, §2–3):** Complete deterministic WA with integer edge weights `E \subseteq L \times \Sigma \times \mathbb{Z} \times L`, `Q \subseteq L \times \mathbb{Z}`, `Safe : L \to \mathcal{I}` integer/infinite endpoints — exact match.
  - **DISCREPANCY (#1 below):** PDF p. 3 (extract L141) defines synchronizing / location-synchronizing words to be **nonempty** (`w \in \Gamma^+`), omitted in `TARGET.md` L28.
- **Note on `L129` full version:** PDF p. 3 mentions Research Report `LSV-13-15` (Oct 2013); Gate 2 (`@watch-2`) covers external literature/full-version checks.

## 2. Strict `CHARTER.md` L15 & L48 Compliance
- **L15 (full closure, no partial case):** **PASS.** Completely closes the `EXPSPACE`-hard vs `2-EXPSPACE` gap in both `Lemma 4` and `Lemma 7` (both are exact `EXPSPACE`-complete).
- **L48 (quotable, definite answer):** **PASS.** Quotable verbatim from `LIPIcs.FSTTCS.2014.121` (12.0 yrs old) with definite complexity-gap closure (`EXPSPACE`-complete).

## 3. Clean-Room Verification (Written & Run BEFORE Reading Author's `verify.py`)
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_doyen_121.py`
- AST scan (no `float`, `complex`, `Div`, `FloorDiv`, `Pow`, `Mod`): `CLEANROOM_AST_BAD: []`
- Run: `.venv/bin/python -B -W error -u .../cleanroom_doyen_121.py` (exit `0`):
  `CLEANROOM_DOYEN_PASS singleton_nonempty_ce=True p1_yes=21/50 p2_yes=30/50`
- Verified:
  1. Exact log-free integer check of Lemma A recurrence `L_d \le (2rW)^{(d+1)!}` for `d=0..4, r=1..4, W=1..3` (and inductive step inequalities `L_i \le 2 r (W L_{i-1})^i`, `i \le i!`).
  2. Exact `r` bounds for Parts 1 & 2 (`n^n + 1 \le 2 n^n`, `(a+1)^k 2^b + 1 \le (n+1)^n 2^n + 1`).
  3. Lemma A 2D VASS coverability with Case 2 splicing (`t=2` hits `x[0]=2`, suffix length `2 \le 2` preserves `x[0] \ge 0`) and negative starting coord outside `I`.
  4. **Exact *FSTTCS 2014* Fig. 1 (p. 122):** verified `a^{10} b (cb)^2 d` keeps all 4 states `(\ell_i, 0)` at energy `\ge 0` and ends at `\ell_0`.
  5. **Counterexample to `|S| = 1` "trivially YES" under `w \in \Sigma^+`:** `L={0,1}, \Sigma={0}, safe_lo={0:0, 1:10}, 0 --(0,0)--> 1` has NO safe nonempty word from `(0, 0)`.
  6. Tricky Part 2 (`L_\to \to L_\leftrightarrow` weight `-100`, plus `-50` inside `L_\leftrightarrow`), plus 50 random Part 1 WAs (`21/50` YES, matched against independent unshifted BFS) and 50 random Part 2 no-back-edge WAs (`30/50` YES, matched against independent unshifted BFS).

## 4. Author `verify.py` Audit & Run
- File: `targets/doyen-fsttcs2014.121-locsync-subset-expspace/verify.py` (451 lines).
- Independent AST scan: `AUTHOR_IMPORTS: ['import ast', 'import collections', 'import pathlib', 'import random']`, `AUTHOR_AST_BAD: []`.
- Run: `.venv/bin/python -B -W error -u targets/doyen-fsttcs2014.121-locsync-subset-expspace/verify.py` (exit `0`):
  - `PASS Suite 1` .. `PASS Suite 4`, `ALL SUITES PASS`.

## 5. Required Fixes (Concrete, All Small)
1. **Nonempty word `w \in \Sigma^+` edge case (`TARGET.md` L28, `PROOF.md` L53 & L80, `verify.py` L123–124, L169–171, L416–417):**
   - Primary source p. 3 L141 requires **nonempty** `w \in \Gamma^+`. For `S = \emptyset`, answer **NO** (`loc(post(\emptyset, w)) = \emptyset`). For `S = \{\ell_1\}`, answer **YES** iff `\exists a \in \Sigma` that is safe from `(\ell_1, n(\ell_1))` (if `\ell_1 \in L_\to`: either target `\in L_\leftrightarrow` or shifted weight `z' \ge 0`; if `\ell_1 \in L_\leftrightarrow`: iff `\Sigma \ne \emptyset`). Note: when `|S| \ge 2` (Part 1) or `k \ge 1, L_\leftrightarrow \ne \emptyset` (Part 2) or `S = L_\leftrightarrow` with `|L_\leftrightarrow| \ge 2`, the reductions automatically enforce `|w| \ge 1`, so the main theorem is unaffected.
2. **Wrong *FSTTCS 2014* Fig. 1 transcription & scratch comment in `verify.py` L235–255:**
   - Fig. 1 (p. 122) has `\ell_0: a,b,c,d:0 \to \ell_0`; `\ell_1: a,b:0 \to \ell_1, c:0 \to \ell_2, d:-2 \to \ell_0`; `\ell_2: a,d:0 \to \ell_2, c:-10 \to \ell_2, b:1 \to \ell_1`; `\ell_3: a:1 \to \ell_3, c,d:0 \to \ell_3, b:-10 \to \ell_1`. Replace `trans` in L238–243, remove the `"Wait: let's just..."` scratch comment at L246, and actually test `a^{10} b (c b)^2 d` on all 4 locations `{0,1,2,3}` via `vass_lemma4_sync` / direct WA replay.
3. **Minor precision fixes in `PROOF.md` (and doc-vs-code sync):**
   - L20: change `Q \times \mathbb{N}^d` to `Q \times \mathbb{Z}^d` (matching L26).
   - L42–43 (Corollary): add `+ \log_2 r` for `d=0`, add `+ \mathrm{poly}(\log_2 r + d \log_2 W + \log_2 |\Sigma|)` (or clarify implicit-model space), and note space-constructibility of `M_d := 2^{(d+1)!(\lceil \log_2 r \rceil + \lceil \log_2 W \rceil + 1)} \ge L_d` (or recursive computation of `L_d` in `O(d \log_2 L_d)` space).
   - L107 (`Lemma 9`/`Theorem 10` remark): write `N' = 2^{O(|\mathcal{A}| + |\mathrm{Safe}|)}` (binary-encoded `n_1(\ell), n_2(\ell)` depend on `|\mathrm{Safe}|`), and clarify the no-back-edge scope (`Theorem 10` as stated doesn't assume no back-edges, and `Lemma 9` L442 has the paper typo `S \subseteq L_\leftrightarrow`).
   - L116: currently claims `"Case 1 & Case 2 on small 2D and 3D VASS instances"`, whereas `verify.py` L373–409 only checks a 2D VASS whose shortest path is length 1 (`'t'`, never exercising Case 2 or 3D). Either add a real Case-2 + 3D test in `verify.py` or adjust L116 to match.
   - *(Optional tiny nits)* `verify.py` L432–436 add `complex`/`Mod` to self-AST check; L414–418 explicitly assert `W = max(1, Z + 2N) = 1` for `Z = N = 0`; `TARGET.md` L16/L20 note line offsets vary by ±1 across PDF extractors.

## 6. Gate 1 R2 Re-Check (`2026-12-21T17:55:38Z`) — **PASS**
Re-read updated `TARGET.md`, `PROOF.md`, and `verify.py` (489 lines):
- **Fix 1 (`w \in \Sigma^+`):** Verified in `TARGET.md` L28, `PROOF.md` L53 & L80–83, and `verify.py` L83–85, L121–131, L173–186, L450–454, L462–463. (Tiny cosmetic nit: `PROOF.md` L57 and L102 still write `w \in \Sigma^*`.)
- **Fix 2 (*FSTTCS 2014* Fig. 1):** Verified `verify.py` L251–282 matches PDF p. 122 exactly, replays `a^{10} b (cb)^2 d` on all 4 locations `{0,1,2,3}` (unshifted & shifted, lands in `{0}`), scratch comment removed.
- **Fix 3 (`PROOF.md` & `verify.py` sync):** Verified `PROOF.md` L20 `Q \times \mathbb{Z}^d`, L43–45 `+ \log_2 r`, `+ \mathrm{poly}(...)`, space-constructible `M_d`, L108 `N' = 2^{O(|\mathcal{A}| + |\mathrm{Safe}|)}` & no-back-edge `Lemma 9` scope (`Theorem 10` disclaimer), L117 + `verify.py` L400–440 Case-2 2D splice (`len 6`, `I'={1}` from `(6,0)` `len 4 <= 6`) & 3D VASS (`len 8 <= L_3`), `W = 1` at `Z = N = 0`, `complex`/`Mod` self-AST check, and `±1` PDF offset note.
- **Independent AST scan & run:** `AUTHOR_IMPORTS: ['import ast', 'import collections', 'import pathlib', 'import random']`, `AUTHOR_AST_BAD: []`; `.venv/bin/python -B -W error -u targets/doyen-fsttcs2014.121-locsync-subset-expspace/verify.py` exits `0` (`ALL SUITES PASS`).
