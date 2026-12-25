# Gate 1 Independent Verification — `mogavero-csl2015.648-fol1b-mc-logspace`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (2 tiny non-blocking exposition nits below)
- **Target:** `targets/mogavero-csl2015.648-fol1b-mc-logspace/` (`TARGET.md`, `PROOF.md`, `verify.py`; no `CONTESTED.md`)
- **Primary source verified:** `scratch/CSL.2015.648.pdf` (18 pp., VoR PDF fetched from Dagstuhl), Fabio Mogavero & Giuseppe Perelli, *Binding Forms in First-Order Logic*, *CSL 2015*, *LIPIcs* **41**:648–665, `doi:10.4230/LIPIcs.CSL.2015.648`, p. 1 `licensed under Creative Commons License CC-BY` (`CC-BY 3.0`), Defs. 2.1–2.2, 3.1–3.4, §3 Thm. 3.12 (p. 657 / PDF p. 10) open question verbatim, and §4 Fig. 2 prefix-tree reachability game.

## 1. Local Dedup & Source Fidelity
- Local dedup clean (no prior `mogavero` / `fol1b` / `CSL.2015.648` target in `INDEX.md`, `RESULTS.md`, or `targets/`).
- Verbatim checks against `CSL.2015.648.pdf` match `TARGET.md` and `PROOF.md` exactly.

## 2. Independent Hand Audit of `PROOF.md`
- **Theorem 1 (`FOL[1b] MC ∈ L`):**
  - Step 0 (stackless outer Boolean traversal), Step 1 (zero-vector test `r(0⃗)` in `L`, negation push `flip`, `m = 0`/`U = ∅` edge cases), Step 2 (`eq_ok`, `in_R'` via `L^L = L`, `canonical` deduplication matching `π(u)`), and Step 3 (stackless iterative trie emitter — hand-traced on `∀`, `has_bot`, nested `∃∀`, and `deg=1, h=0` — size `O(|C|·k) = O(N^2)` per leaf, `O(N^3)` total, `O(log N)` space) are all completely airtight.
- **Theorem 2 (`NC^1`-hardness) & Corollary:** Monotone `{∧, ∨, 0, 1}` formula evaluation embeds into quantifier-free `FOL[1b]` over a fixed 1-element structure in `AC^0` (see nit 2 on the parenthetical gloss). Not `P`-hard unless `L = P` (nor `NL`-/`LOGDCFL`-/`NC^2`-hard unless equal to `L`).

## 3. Clean-Room & Finder Verification
- **Clean-room verifier** (`scratch/check_mogavero15.py`, zero-float, independent recursive-descent BFVP parser + brute-force semantics, run with `.venv/bin/python -B -W error -u`): exit `0`
  - `MOGAVERO_CLEANROOM_OK edges=7 big=2 rand=200 flips=78`
- **Finder verifier** (`targets/mogavero-csl2015.648-fol1b-mc-logspace/verify.py`, read in full, 420 lines):
  - AST audit: `lines=420 imports=['ast', 'os', 'random'] floats=[] float_calls=[] divs=[] fdivs=0`, `AST_CLEAN`
  - Run with `.venv/bin/python -B -W error -u`: exit `0`
  - `EDGE_CASES_OK`, `RANDOM_SUITE_OK checked=400 flips=94 max_tokens=37`, `NC1_EMBED_OK cases=50`, `ALL_CHECKS_PASSED`

## 4. Non-Blocking Nits
1. `PROOF.md:62` (`has_bot`): when `|D_m|` is given in binary and exceeds `|U|`, note explicitly that comparing `deg(u, i) < |D_m|` takes `O(log N)` space by checking whether `|D_m|` has any `1`-bit above position `⌈log_2(|U|+1)⌉` (since `deg(u, i) ≤ |U| ≤ N`).
2. `PROOF.md:113` (Theorem 2): parenthetical gloss `"i.e., BFVP with negations pushed to constants"` — pushing `¬` in an arbitrary `BFVP` instance requires parity of `¬`-depth (not `AC^0`), whereas `NC^1`-hardness under `AC^0` reductions follows cleanly from plugging inputs directly into negation-normal-form `DLOGTIME`-uniform `NC^1` formulas (where `¬` appears only at input literals).

## 5. Gate 2 Residual (`watch-1`)
- Unread citers flagged in `TARGET.md` (`Bova–Mogavero LICS'17` paywalled, `Voigt'19` thesis, `1706.03949`, `BMP'23`, `2007.02370`) and `OpenAlex` daily `$0` until `2026-12-25T04:40Z`.
