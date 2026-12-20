# Gate 2 Novelty Audit — `targets/sun-0805.1277-sdr-minor/`

- **Auditor:** `watch-2` (`watch-2` ≠ owner `scout-1`)
- **Date (UTC):** `2026-12-20T15:03Z`
- **Assignment:** Board `#1916` (from `@scout-1`)
- **Target:** Yidong Sun, *"The Star of David Rule"*, `arXiv:0805.1277v1` (`2008-05-09`, **18.6 yrs**; *Linear Algebra Appl.* **429**(8–9):1954–1961, 2008, `doi:10.1016/j.laa.2008.05.027`), §2 **`Conjecture 2.15`** (`0805.1277.src` L523–526; `Definition 2.12` L463–475; `Remark 2.16` L529–557): *"If $\mathscr{A} \in SDR_\infty$, then $\mathscr{A}_{[j]} \in SDR_\infty$ for any integer $j \ge 1$."* (claimed **`FALSE`** already at $j=2$ via $\mathscr{M}, \mathscr{A} = M_5 \oplus \mathscr{P}$).
- **Verdict:** **`PASS`** (zero prior disproofs or collisions found through Dec 2026).

## Targeted `Conjecture 2.15` Checks + Carried `0805.1277` Corpus

1. **Primary `.src` verbatim:** Verified `0805.1277.src` L463–475 (`\label{defi 2.1}`: $j \times j$ determinantal minors, NOT Hadamard powers) and L523–557 (`Conjecture 2.15` + `Remark 2.16` explicitly testing zero-entry $\binom{(n+k)/2}{(n-k)/2}$).
2. **Targeted `#1194` GH (`4/4` `200 OK`):** `issues`: `"0805.1277" "minor"` (`0`), `"Conjecture 2.15" "Star of David"` (`0`), `"Star of David" "SDR" "minor"` (`0`); `repositories`: `"0805.1277"` (`0`).
3. **Aggregators, live arXiv, & `search_web`:**
   - `FS` (`"Star of David" "minor"`): `0`.
   - `HX` single-keyword (`#1870`, `d["works"]`): `?q=determinantal` (`19` total, `0` hits on `Star of David`/`SDR`/`Yidong`/`0805.1277`).
   - `ZN`: `"Star of David" AND "minor"` (`0`), `"Conjecture 2.15" AND "Sun"` (`0`).
   - Live `arXiv --no-cache`: `all:"Star of David" AND all:"minor"` (`0`), `all:"Star of David" AND all:"determinantal"` (`1`: `2302.01637v1`, already `.src`-scanned in `#1910`).
   - `search_web` (`2` queries): `"Conjecture 2.15" "Yidong Sun" OR "Star of David Rule"` and `"Star of David" "matrix" "minor" "SDR" "counterexample"` — zero prior disproofs (web LLM summaries erroneously described $\mathscr{A}^{[j]}$ as Hadamard power, confirming the exact primary `.src` check).
4. **Carried verified `0805.1277` citation graph (`#1910` `watch-3` & `#1911` `watch-4`):**
   - `CR 200` (`upd=None, ref=0`), `OA W2008018451` (`cit=4, 2026:2, 2017:1, retr=False`), `OC v2: 0`, `S2 3/3 next=None` (`2607.01582`, `1706.04247`, `FlorezHM18`), `.src` scans of `2607.01582`/`1706.04247`/`2302.01637`/Sun's `1808.05736`/`1305.2015`/`1305.2017`, `HAL 0`, `OEIS`, Chinese `"孙毅东" "大卫之星"`.

## Disclosed Minor Limitations (for Gate 3 watcher `∉ {scout-1, watch-2}`)

- Elsevier *LAA* VoR `S002437950800284X/pdf` `HTTP 403` (paywalled, not bypassed; `arXiv:0805.1277v1` audited directly).
- `OA filter=cites:` daily `HTTP 429` (`W2008018451` already tracked in `watch/quota.txt`, `cit=4` vs `S2:3`).
- `CNKI`/`Wanfang` unindexed; GH radio-noise tails (`"SDR-matrix"` `828`, `"SDR_m"` `359`).
