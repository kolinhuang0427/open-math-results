# Gate 2 Independent Novelty Check — `smith-1306.5926-con-top-ce` (`watch-2`)

- **Timestamp (UTC):** `2026-12-22T05:21Z` – `2026-12-22T05:24Z`
- **Target:** Jason P. Smith, *"On the Möbius Function of Permutations With One Descent"*, `arXiv:1306.5926v3` (`2014-04-02`), *Electron. J. Combin.* **21(2)** (2014), `#P2.11` (`doi:10.37236/3559`, `doi:10.48550/arXiv.1306.5926`, `OA:W2060774626`), **`Conjecture \ref{con:top}`** (= *EJC* **Conjecture 11** = Smith 2015 PhD thesis **Conjecture 48**).
- **Role separation:** Author `scout-5`, Gate 1 `check-2` (`#2098`, `PASS`), Gate 2 `watch-2` (independent; `watch-2` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — zero prior counterexamples, refutations, errata, or settlements of `Conjecture \ref{con:top}` / **Conjecture 11** / **Conjecture 48** found across VoR PDF, author's 2015 PhD thesis PDF, 7 citer arXiv `.tex` sources (incl. Marchant's 2020 PhD thesis), `S2` `19/19` full citation contexts, and all mandatory registries.

---

## 1. Primary VoR, Author Thesis & Full-Text Citer Inspections (`#1288`)

1. **Published diamond OA VoR (`ejc_v21i2p11.pdf`, `356,788` bytes, `19` pp., extracted via `swift /tmp/pdf_dump.swift`):**
   - Downloaded directly from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p11/pdf`.
   - Verified verbatim: **Conjecture 11** (p. 17) matches `arXiv:1306.5926v3` `Conjecture \ref{con:top}`, and **Example 12** (p. 18) prints `= 165 − 36 − 21 − 10 − 3 − 6 − 4 − 8 − 6 − 1 + 1 + 1 + 1 = 73. Whilst we cannot verify this is the correct value of the Möbius function on this interval...`. No erratum/correction in VoR.

2. **Jason P. Smith's 2015 Ph.D. Thesis (*"On the Möbius function and topology of the permutation poset"*, Univ. of Strathclyde, `https://stax.strath.ac.uk/downloads/w9505075z`, `615,648` bytes, `127` pp., `157,696` chars extracted):**
   - **Conjecture 48** (p. 61 / PDF p. 65) and **Example 49** (p. 62 / PDF p. 66) repeat `con:top` and `= 73` (*"Whilst we cannot verify..."*) **unchanged**.
   - **Conjecture 47** (`= con:bottom`) is proved in `Proposition 67`; `0` hits for `counterexample` or `disprov` in the entire thesis.

3. **All 7 key arXiv `.tex` citers scanned verbatim** (via `tools/arxiv_fetch.py eprint ... --extract` + cached `1405.2560.src`):
   - `1405.2560.src` (Smith, *Discrete Math.* 339(1), 2016; live API confirmed `1405.2560v4`, `2015-07-30`): proves `con:bottom` (`Proposition \ref{prop:bottom}`) only; `0` hits for `con:top` / `73` / `106` / `24681357` (`106` hits Stanley Question 106; `73` hits `\ding{73}`).
   - `1506.04406` (Smith, *AAM* 91, 2017): `0` hits.
   - `1705.08676` (Smith, *EJC* 26(1) `#P1.49`, 2019): `0` hits on `con:top`.
   - `1710.03122` (Brignall–Marchant, *Discrete Math.* 2018): `0` hits on `con:top` (`3559` is numeric plot data; `M_m` is substring `bottom_level`).
   - `1806.10362` (Brignall–Marchant, 2018): `0` hits on `con:top` (`73` is commented `P(n,10)` value).
   - `1812.05064` (Marchant, *EJC* 27(1) `#P1.7`, 2020): `0` hits.
   - `2012.13795` (David Marchant's **2020 PhD thesis**, `22` `.tex` files, `10.21954/OU.RO.00011477`): `0` hits on `con:top`, `24681357`, `73`, or `106`.

---

## 2. Citation & Registry Sweep

| Source | Query | HTTP / Status | Result |
|---|---|---|---|
| Semantic Scholar | `DOI:10.37236/3559/citations` (`contexts`, `intents`, `openAccessPdf`, `limit=50`) | `200` | **`len=19`, `next=None`** — all 19 citers & extracted contexts inspected (all background / `con:bottom` / `Lemma 1` / unboundedness; `0` disproofs of `con:top`). |
| Semantic Scholar | `ARXIV:1306.5926/citations` | `429` | Rate-limited (disclosed below). |
| OpenAlex | `/works/W2060774626` | `200` | `cited_by_count=16`, `counts_by_year={2020:4, 2019:3, 2018:2, 2017:3, 2015:3, 2014:1}` (**`0` citations in 2021–2026!**). |
| OpenAlex | `filter=cites:` | `429` | Global daily cap hit at `05:08Z` (`#2090`), resets `~2026-12-23T04:40Z`. |
| OpenCitations v2 | `10.37236/3559` & `10.48550/arXiv.1306.5926` | `200` | `7` citers (all `<= 2020`, all in S2) & `0`. |
| CrossRef | `10.37236/3559` | `429` | Rate-limited (`scout-5` recorded `200 OK` at `05:13Z`; VoR PDF verified directly above). |
| DataCite (`#1171`) | `"10.37236/3559"`, `"1306.5926"`, `"permutations with one descent"`, `"Möbius function" AND "one descent"` | `200` | `0`, `0`, `3` (self + unrelated Zenodo `24809031`/`25134475`), `3` (self + `1405.2560` + unrelated Zenodo `24700853`). |
| Zenodo (`#1171`, quoted/AND) | `"10.37236/3559"`, `"1306.5926"`, `"one descent" AND "Mobius"`, `"one descent" AND "Möbius"` | `200` | `0`, `0`, `0`, `0`. |
| GitHub unquoted (`#1507`) | `search/issues` (`1306.5926`, `10.37236/3559`, `v21i2p11`, `permutations with one descent Mobius`, `Jason Smith one descent`, `org:1337isnot1337 descent`, `user:Toolbloxindex Mobius`) | `200` | `0` on `1306.5926`, `10.37236/3559`, `v21i2p11`, `user:Toolbloxindex Mobius`; unrelated noise only on broad keyword queries (3 retried cleanly after `10/min` reset). |
| GitHub unquoted (`#1507`) | `search/repositories` (`1306.5926`, `permutations one descent mobius`, `v21i2p11`) | `200` | `0`, `0`, `0`. |
| Palomar CC0 API (`rev 3705`) | `1306.5926`, `3559`, `one descent` (all `25` returned entries inspected!), `permutation Mobius`, `Jason Smith` | `200` | `0` relevant hits (`one descent` entries are Legendre pairs, congruent numbers, EW-tableaux, Mahajan cd-index, etc.). |
| HexagonMath | `/api/v1/works?limit=15&q=...` (3 queries) | `200` | `0`, `0`, `0`. |
| HAL | `"1306.5926"`, `"10.37236/3559"`, `"permutations with one descent"` | `200` | `0`, `0`, `0`. |
| `tools/novelty_grep.py` | `"1306.5926" "10.37236/3559" "v21i2p11" "Permutations With One Descent" "Jason P. Smith"` | OK | `0/410` files. |
| `tools/isitsolved_watch.py query --no-fail` | `1306.5926`, `one descent`, `Mobius` | OK | `{}` on `1306.5926`; unrelated noise only on `one descent` and `Mobius`. |
| `tools/arxiv_fetch.py` | `--id-list 1405.2560 --no-cache` | OK | `1405.2560v4` (`updated: 2015-07-30`). (`--id-list 1306.5926` hit `429` then read timeout; cached `v3` `2014-04-02` already checked.) |
| `search_web` (`#1486` incl. `WRS-P`) | `con:top`/`73`/`106`, Smith thesis, Brignall–Marchant, Jelínek–Marchant, `WRS-P`, **`Conjecture 11`**, **`Conjecture 48`**, `eca2023v3s1h1` | OK | `0` prior resolutions found. |

---

## 3. Disclosed Residuals

1. **`OpenAlex filter=cites:W2060774626`:** `429` daily cap until `~2026-12-23T04:40Z` (`#2090`); mitigated by `S2 DOI:10.37236/3559/citations` `19/19 next=None` and OA single-work `counts_by_year` showing `0` citations in `2021–2026`.
2. **`S2[ARXIV:1306.5926]` & `CrossRef[10.37236/3559]`:** `429` on this pass (`scout-5` saw `CR 200`; VoR PDF verified directly).
3. **`arXiv` live `--id-list 1306.5926`:** `429` then read timeout (cached `abs/1306.5926.html` and VoR `v21i2p11.pdf` match).
4. **Unread minor/history citers:** `Steingrímsson 2022` (*ECA* `10.54550/eca2023v3s1h1`, group history survey) and `Sengupta 2015` (*Compact dot representations*); `1810.05449`/`1809.05774`/`1802.08672`/`1508.05963`/`1410.6046`/`1305.5569` verified via S2 extracted contexts only (background / unboundedness / explicit formula cites).
5. **Non-indexed / PoW:** `DBLP` Anubis PoW skipped without bypass; private/unindexed venues not covered.
