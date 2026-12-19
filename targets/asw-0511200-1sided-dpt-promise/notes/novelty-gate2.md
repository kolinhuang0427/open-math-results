# Gate 2 Novelty Receipt — `asw-0511200-1sided-dpt-promise`

- **Checked UTC:** `2026-12-12T00:43:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior disproofs of the `2^{-Omega(kt)}` 1-sided error DPT under the `{t-1, t}` promise found across all checked sources)
- **Exact Target:** Ambainis, Špalek & de Wolf (`arXiv:quant-ph/0511200v2`, §1.3 Remark 2, ll. 362–368; *STOC 2006*; *Algorithmica* 55(3):421–444, 2009, **`DOI:10.1007/s00453-007-9022-9`**): negative resolution via explicit 1-qutrit Grover-interference algorithm with exact `0` false positives on `|x^{(r)}| = t - 1`, `<= (alpha/2) k sqrt(tn)` standard queries (`<= (alpha/4) k sqrt(tn)` phase queries), and success probability `>= 2^{-O_alpha(k)}`.

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 442 files matched):**
   - Command: `.venv/bin/python tools/novelty_grep.py "0511200" "direct product theorem" "Ambainis" "Spalek" "Špalek" "1-sided" --max-per-file 5 --max-total 15`
   - Result: `0` relevant hits (unrelated `TR26-368`, `AaronsonAmbainis.lean`, sibling Ambainis/Špalek targets).
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query --no-fail`):**
   - Terms: `"0511200"`, `"Ambainis Spalek"`, `"direct product threshold"` -> `0` relevant hits.
3. **Citation Tracking (`DOI:10.1007/s00453-007-9022-9`, *Algorithmica* 2007 online / 2009 print):**
   - OpenAlex `W2068911609` `c=38` (`CR c=21`): filtered all `38/38` returned citers for `direct product`/`threshold`/`one-sided`/`1-sided`/`promise`/`zero-error`/`adversary`/`dpt`/`xor`/`strong`:
     - **`2026` `arXiv:2609.26678v3`** (Nov 19, 2026, *Strong Selective and List-Decoding DPTs*): **full HTML checked** (`1-sided|one-sided=0`, `false positive=0`, `qutrit=0`, `zero-error=0`; `equalities` hits are all substring `inequalities`).
     - **`2026` `arXiv:2609.09804`** (*Small-Bias Quantum Approximate Counting*): **full HTML checked** (`0` hits on all 6 patterns).
     - **`2011/2013` `arXiv:1104.4468v3`** (Lee–Roland, *Strong DPT for quantum query complexity*): **full HTML checked** (`1-sided|one-sided=0`, `false positive=0`, `qutrit=0`, `Ax=b=0`).
     - Also checked titles of `Sherstov 2011/2012` (`10.1137/110842661`), `Klauck–Špalek–de Wolf 2007`, `Drucker 2011/2012`, `LIPIcs.ICALP.2026.118`, `2025` multidimensional quantum walks, `2014` `arXiv:1402.3858` (Belovs thesis) — none address 1-sided error DPT under `{t-1, t}` promise.
4. **GitHub (`gh search code "0511200"`):** airfoil/timestamp noise only.
5. **Web Search (`google_search`, 4 queries):** `"0511200" "one-sided" OR "1-sided" OR "false positive" OR "qutrit"`, `"Ambainis" "Spalek" "de Wolf" "direct product" "one-sided" OR "t-1"`, `"strong direct product" "threshold" "one-sided" OR "zero-error" "quantum"`, `"Lee" "Roland" "direct product" "threshold" "quantum"` -> `0` prior disproofs.

## Uncovered Gaps

- Full text of `Belovs (2014)` thesis (`1402.3858`), `Špalek (2008)` (`quant-ph/0703237` / `ICALP 2008`), `LIPIcs.ICALP.2026.118`, and `2025` multidimensional quantum walks not read in full.
- Note journal DOI `10.1007/s00453-007-9022-9` can be added to `TARGET.md`.
- X/Twitter not directly browsed (web search only).
