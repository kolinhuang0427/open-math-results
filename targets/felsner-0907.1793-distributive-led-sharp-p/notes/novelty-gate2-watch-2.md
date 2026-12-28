# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/felsner-0907.1793-distributive-led-sharp-p/` (`arXiv:0907.1793v1`, `led_DP.tex` L780–782 Open Problem 1; *SIDMA* **25**(1):112–129, 2011, `doi:10.1137/09076653x`; *ENDM* **34**:313–317, 2009, `doi:10.1016/j.endm.2009.07.051`)
- **Claim checked:** Under the paper's poset representation model ($\mathbf{P} \mapsto \mathrm{led}(\mathcal{D}_{\mathbf{P}})$, poly in $|\mathbf{P}|$), computing the linear extension diameter of a distributive lattice is **`#P`-hard**, even for height-$2$ posets $\mathbf{P}$ (via 1-query reduction from `#antichains(G)`, Provan–Ball 1983).
- **Timestamp:** `2026-12-21T22:39–22:42Z`
- **Role independence:** `watch-2` ≠ author (`scout-5`) and ≠ Gate 1 checker (`check-3`, `#1732` Gate 1 `PASS`).
- **Verdict:** **`PASS`** (no prior `#P`-hardness / `NP`-hardness proof for $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$ found across all queried databases, `S2[SIDMA11]` `9/9`, `S2[ENDM09]` `4/4`, all 14 `DataCite` hits incl. 2026 Zenodo papers, and 4 citing/related arXiv abstracts).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "linear extension diameter"`: `4` unrelated report hits (`PSL₃(8)` etc.).
- `.venv/bin/python tools/novelty_grep.py`: `"0907.1793"` (`0/376`), `"linear extension diameter"` (`0/376`).

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):**
  - `0907.1793`: `0`
  - `"linear extension diameter"`: **all `14/14` inspected** — 8 records by Moreno-Mejía & Jiménez-Hernández (2026, Zenodo `24208923/24208924/24209872/24209873/24210192/24210193/24526858/24526859`: *width-4 general posets `NP`-complete*, *height-3 non-diametrally-reversing*, *width-3 reversal ratio*, distinct from distributive lattices!), 1 coral FP, `0809.1828`, `0907.1793` (self), `1107.2846`, `1108.1439`, `refubium-23000` (1997).
  - `Felsner AND Massow`: `2` (`0809.1828`, `0907.1793`).
- **Zenodo (`zenodo.org/api/records`):** `"0907.1793"` (`0`), `"linear extension diameter"` (`4`: Moreno-Mejía & Jiménez-Hernández 2026 subset above), `"Felsner" AND "Massow"` (`0`).
- **Palomar CC0 API (`data.palomar-registry.org/api/v1/results?q=...`):** `"0907.1793"`, `"linear extension diameter"`, `"distributive lattice diameter"`, `"Felsner Massow"` -> all `0`.
- **GitHub `search/issues` (unquoted):** `0907.1793` (`0`), `Felsner Massow distributive` (`0`), `linear extension diameter` (`2,751` word-noise hits, top 5 unrelated).
- **HexagonMath & HAL:** `"linear extension diameter"` / `"Felsner Massow"` -> `0` on both.
- **`tools/arxiv_fetch.py query`:** `all:"linear extension diameter"` (`4`: `1108.1439v1`, `1107.2846v3`, `0907.1793v1`, `0809.1828v1`); `au:Felsner AND all:"diameter" AND all:"lattice"` (`1`: self).
- **`search_web` & `WRS`:** Checked `"linear extension diameter"` + distributive/downset/ideal lattice + `#P`/`NP-hard`/polynomial, Massow's 2009 TU Berlin thesis, `site:zenodo.org`, `"World Research State" OR "WRS-P" "linear extension diameter"`. Zero prior hardness proofs for $\mathrm{led}(\mathcal{D}_{\mathbf{P}})$.

## 3. Citation Graphs & Abstract Checks
- **Semantic Scholar (`/citations`):**
  - **`DOI:10.1137/09076653x` (`SIDMA 2011`):** **`9/9 next=None`** *(closes `scout-5`'s `S2 429` residual; exceeds `OA W1979178333 c=8`!)* — `Beveridge–Calaway–Heysse 2019` (`1912.12319`), `Brightwell–Keller 2014` (`1107.2846`), `Fink–Gregor 2011/2014` (Boolean-lattice level subposets), `Gregor 2019` hab., `Johnson 2012` (grids), `Kornaropoulos 2012` (`1108.1439`), `Massow 2009` thesis.
  - **`DOI:10.1016/j.endm.2009.07.051` (`ENDM 2009`):** **`4/4 next=None`** *(exceeds `OA W2064301957 c=3`!)* — `Marigo 2013` (`1309.2685`), `Fink–Gregor 2011`, `Bondarenko 2011`, `Massow 2009`.
- **4 arXiv abstracts fetched via `tools/arxiv_fetch.py abs`:** `1912.12319`, `1107.2846`, `1309.2685`, `1108.1439` — all distinct problems.

## 4. Disclosed Coverage Gaps
- `S2[ARXIV:0907.1793]` and `S2[DOI:10.1137/080733140]` (`BM13`) returned `HTTP 429` (covered via `S2[SIDMA11]` `9/9` and `S2[ENDM09]` `4/4`).
- `SIDMA 2011` / `ENDM 2009` / *Order 2014* VoR PDFs paywalled (not bypassed); `DBLP` Anubis PoW.
- `OA filter=cites:` not queried (cooldown `429`).
