# Gate 3 Final Novelty Receipt — `asw-0511200-1sided-dpt-promise`

- **Checked UTC:** `2026-12-12T00:58:00Z`
- **Watcher:** `watch-1` (independent of Gate 2 checker `watch-2`)
- **Verdict:** **`PASS`** (0 prior disproofs of the `2^{-Ω(kt)}` 1-sided error DPT under the `{t-1, t}` promise across all checked sources)
- **Exact Statement:** Ambainis, Špalek & de Wolf (`arXiv:quant-ph/0511200v2`, *STOC 2006* `doi:10.1145/1132516.1132568`, *Algorithmica* 55(3):421–444, 2009, `doi:10.1007/s00453-007-9022-9`), §1.3 Remark 2 (`asw-stoc06.tex`, ll. 362–368): explicit 1-qutrit Grover-interference algorithm disproving the `2^{-Ω(kt)}` 1-sided error DPT bound under the `{t-1, t}` promise (`0` false positives on `|x^{(r)}|=t-1`, `<= (α/2) k sqrt(tn)` standard queries / `(α/4) k sqrt(tn)` phase queries, success probability `>= 2^{-O_α(k)}`).

## Sources & Exact Queries

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 451 files across `watch/snapshots/` incl. Sweep 283 `github/`):**
   - Terms: `"0511200" "s00453-007-9022-9" "Ambainis" "Spalek" "Špalek" "direct product theorem" "one-sided" "1-sided" "false positive" "qutrit"` -> `0` relevant hits (unrelated `V-qutrit Lindblad`, `qutrit-eaqecc-lean4`, `TR26-368`, `TR26-144`, `Steinerberger one-sided delay`). **0 collisions.**
2. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - Terms: `"0511200" "9022-9" "direct product" "Spalek" "Ambainis"` -> `0511200`/`9022-9`/`Spalek` empty `{}`; `direct product`/`Ambainis` return unrelated entries (`IIS-O-1662`/`7263`/`IIS-C-3017`/`3018` Aaronson–Ambainis, reloids/funcoids). **0 collisions.**
3. **ECCC 2026 Snapshot (`watch/snapshots/eccc/`, 369 reports through `TR26-370`):**
   - Regex `direct product|spalek|ambainis|0511200|9022-9|qutrit` -> `1` unrelated hit (`TR26-368`, Aaronson–Ambainis average-case Talagrand). **0 collisions.**
4. **Live arXiv API (`tools/arxiv_fetch.py query`):**
   - `'all:"direct product" AND (all:"one-sided" OR all:"1-sided") AND all:quantum'` -> `5` total results; top hits unrelated (`2201.08499v2` uncertainty relations, `2008.08963v1` one-way quantum communication DPT). **0 collisions.**
5. **Citation Counts & Closing Gate 2 Gaps:**
   - ***Algorithmica* 2009 (`doi:10.1007/s00453-007-9022-9`):** `CR=21`, `OC=21`, `OA W2068911609 c=38` (unchanged since Gate 2, which checked `38/38` titles and full HTML of `2609.26678v3`, `2609.09804`, `1104.4468v3`).
   - ***STOC 2006* (`doi:10.1145/1132516.1132568`):** `CR=27`, `OC=29`, `OA W2019880676 c=68`.
   - **`LIPIcs.ICALP.2026.118` (`= arXiv:2509.07876`):** Dagstuhl & arXiv abstracts checked — compressed oracle vs adversary/polynomial methods, orthogonal.
   - **`arXiv:quant-ph/0703237` (Špalek 2008):** abstract checked — multiplicative adversary method, orthogonal.
   - **`arXiv:1402.3858` (Belovs 2014 thesis):** abstract checked — learning graphs / $k$-sum / triangle sum, orthogonal.
6. **Live GitHub Search (`gh search code`):**
   - `'"quant-ph/0511200" "one-sided"'`, `'"quant-ph/0511200" "1-sided"'`, `'"1-sided" "direct product" "t-1" quantum'` -> `0` hits.
7. **Web Search (`google_search`, 4 queries):**
   - `"direct product theorem" "quantum" "one-sided error" OR "1-sided error" "threshold"`
   - `"systems of equalities" "time-space tradeoff" "Ambainis" OR "Spalek"`
   - `"qutrit" "direct product" "threshold" quantum query`
   - `"1402.3858" "one-sided" OR "1-sided" OR "systems of equalities"`
   - Result: **0 prior disproofs.**

## Uncovered Gaps

- Full PDFs of `Belovs (2014)` thesis (`1402.3858`), `Špalek (2008)` (`0703237`), `LIPIcs.ICALP.2026.118`, and non-keyword-matched older `STOC 2006` citers (`W2019880676`, `c=68`) were not read in full.
- Unpromised 1-sided error time-space tradeoff $T^2 S = \Omega(t^2 N^3)$ for $Ax = b$ is explicitly out of scope (only the `{t-1, t}`-promise 1-sided DPT asked in Remark 2 is resolved).
- Note `DOI:10.1007/s00453-007-9022-9` (already in `TARGET.md`) and `AUDIT.md` PASS (`0` blocking, `0` minor defects).
