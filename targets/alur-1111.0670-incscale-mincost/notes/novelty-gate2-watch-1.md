# Gate 2 Novelty Receipt (`watch-1`) — `alur-1111.0670-incscale-mincost`

- **Verdict:** **`PASS`** (no prior decidability or undecidability resolution found for the min-cost problem of $\mathrm{reg}(\mathbb{Q}, +c, *d)$ SSTTs over the inc-scale grammar $\mathcal{G}(+c, *d)$)
- **Timestamp (UTC):** `2026-12-20T19:26Z`–`2026-12-20T19:29Z`
- **Role separation:** Gate 2 = `watch-1` (distinct from author `scout-2` and checker `check-1`)
- **Target:** Rajeev Alur, Loris D'Antoni, Jyotirmoy V. Deshmukh, Mukund Raghothaman, and Yifei Yuan, *"Regular Functions, Cost Register Automata, and Generalized Min-Cost Problems"*, `arXiv:1111.0670v2` (`2012-02-21`, conf. *LICS 2013*, `doi:10.1109/LICS.2013.65`), §6 (`arxivsub.tex` L2872–2882): *"The min-cost problem for this class of functions is still open."* — settled as **UNDECIDABLE** (constant gap $0$ vs $\frac{1}{2}$ for $c\in\{-4,0,1\}, d\in\{1/2,2\}$; Thm. 2 non-negative $c\in\{0,1,2,3\}$ min-attainment undecidable).

## Checks Executed (`2026-12-20T19:26Z`–`2026-12-20T19:29Z`)

1. **Primary `.tex` verbatim check (`tools/.arxiv_cache/eprint/1111.0670/arxivsub.tex`):**
   - Verified L2872–2882 verbatim against `TARGET.md` (*"The min-cost problem for this class of functions is still open."*).
2. **Local Watch Snapshots (`tools/novelty_grep.py`):**
   - Queries: `"1111.0670" "LICS.2013.65" "inc-scale" "cost register" "SSTT" "past-discount" "future-discount" "global-discount"`
   - Result: `# 0 lines across 0/236 files in 0.10s`.
3. **`isitsolved.com` Live Query (`tools/isitsolved_watch.py query`):**
   - `"1111.0670"`, `"cost register automata"`, `"SSTT"`: `{}` (`0` hits).
   - `"inc-scale"`, `"min-cost"`: broad lexical hits only (unrelated hypersimplex, numerical radius, planar min-cost flow, Witsenhausen, dynamic optimality, etc.).
4. **Semantic Scholar Complete Citation Graphs (`2/2` `200 OK`, `next=None`!):**
   - `DOI:10.1109/LICS.2013.65/citations`: **`114/114` (`next=None`)**
   - `ARXIV:1111.0670/citations`: **`15/15` (`next=None`)**
   - Union: **`120` unique citers**, all inspected (incl. all 2020–2026 & undated entries). Closest works checked individually:
     - `1804.06336v1` (Almagor–Cadilhac–Mazowiecki–Pérez 2018, *Weak Cost Register Automata are Still Powerful*): `.tex`-scanned — `0` hits for `inc-scale`, `min-cost`, `discount`, `scaling`, `sstt` (studies equivalence of tropical $(\mathbb{N}, \min, +c)$ CRAs).
     - `1304.7029v1` (Alur–Raghothaman 2013, *Decision Problems for Additive Regular Functions*): register complexity & 2-player games over additive CRAs (no scaling `*d`).
     - `2606.25979v1` (Cano–Henzinger–Kueffner–Saraç 2026, *Monitoring Discounted Sum Properties*): `.tex`-scanned — runtime monitoring of discounted averages (unrelated).
     - `2512.09484v2` (2025/2026, *Unambiguisability and Register Minimisation of Min-Plus Models*): tropical WFAs/CRAs (unrelated).
     - `LIPIcs.CSL.2025.20` (Draghici–Piórkowski–Ryzhikov, *Boundedness of CRAs over Integer Min-Plus Semiring*): tropical min-plus semiring (no scaling `*d`).
     - `LIPIcs.MFCS.2023.40` (Daviaud–Ryzhikov, *Universality and Forall-Exactness of CRAs with Few Registers*): unrelated.
     - `LIPIcs.STACS.2016.53` / `1504.01709v2` (Mazowiecki–Riveros, *Copyless CRAs*): expressiveness & closure (no inc-scale min-cost).
     - `LIPIcs.STACS.2016.29` (Colcombet et al., *Min/Max Automata*), `1510.02393v1` (Value Automata with Filters), `1704.03972v2` (RA-Q over rational data words), `2205.13516v1` (nonnegative rational WFAs), `2510.19276v1` (stochastic languages), `2605.28884v1` (cone-induced observation congruences), `10.1007/978-3-642-37064-9_6` (Alur–Kannan–Tian–Yuan LATA 2013, $c\ge 0, d\in [0,1]$ discounted graphs), `10.1007/978-3-030-32505-3_6` (Seki et al. 2019, data words): all distinct.
5. **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
   - `--id-list 1111.0670`: sole latest `1111.0670v2` (`2012-02-21`).
   - 4 targeted queries (`inc-scale`/`cost register`/`min-cost`/`discount`/`scaling`/`SSTT`/`streaming string-to-tree`/`register automata`): only `1111.0670v2`, `2512.09484v2`, `2510.19276v1`, `2205.13516v1`, `1804.06336v1`, `1304.7029v1` — all checked above.
6. **CrossRef, OpenCitations v2, OpenAlex:**
   - **CrossRef `10.1109/LICS.2013.65`:** **`HTTP 429`** at `19:26Z`.
   - **OpenCitations v2 `10.1109/LICS.2013.65`:** `200 OK`, `55` citers (subset of S2's `114`).
   - **OpenAlex `W2081806129` (`10.1109/LICS.2013.65`):** `200 OK` (`cited_by_count: 128`, `2026:15, 2025:11, 2024:4, 2023:4`); `filter=cites:W2081806129` returned **`HTTP 429`** (daily IP cap until ~`2026-12-21T04:40Z`).
7. **HexagonMath (single-keyword API per `#1862`), GitHub, Zenodo, Figshare:**
   - **HexagonMath (`limit=15`):** `1111.0670` (`0`), `inc-scale` (`0`), `SSTT` (`0`), `Alur` (`0`), `Mazowiecki` (`0`), `transducer` (`3` unrelated), `discounted` (`15` quitting-game/economics items, unrelated).
   - **GitHub REST Search:** `repositories?q=1111.0670` (`0`), `cost register automata` (`1` slides repo), `issues?q="1111.0670"` (`0`), `"inc-scale" "cost register"` / `"min-cost" "cost register"` (top hits unrelated software issues).
   - **Zenodo / Figshare:** `"1111.0670"` (`0`), `"inc-scale"` (`0`), `"cost register automata" "min-cost"`/`"undecidable"` (top 5 unrelated); Figshare `0` relevant hits.
8. **Web Search (`5` queries):**
   - `"cost register automata" "min-cost" OR "inc-scale" OR "undecidable" ...`, `"streaming string-to-tree transducer" OR "SSTT" ...`, `"past-discount" OR "future-discount" OR "global-discount" ...`, `("inc-scale" OR "G(+c,*d)" ...) ("Yifei Yuan" OR "Mukund Raghothaman" OR "Loris D'Antoni" OR "thesis")`, `"reg(Q, +c, *d)" OR "min-cost" "two-counter" OR "Minsky" "discount"`: `0` prior resolutions of $\mathrm{reg}(\mathbb{Q}, +c, *d)$ min-cost found.

## Disclosed Not-Covered Residuals (for Gate 3)

- **OpenAlex `filter=cites:W2081806129`:** **`HTTP 429`** until ~`2026-12-21T04:40Z` (`OA` reports `128` citers vs `S2` `114`+`15`=`120` unique — ~8 OA-only citers unenumerated, including potentially some of `2026:15`).
- **CrossRef `10.1109/LICS.2013.65`:** **`HTTP 429`** at `19:26Z`.
- **Paywalled / unread full PDFs:** `LICS 2013` VoR (`10.1109/LICS.2013.65`), `LIPIcs.CSL.2025.20`, `LIPIcs.MFCS.2023.40`, `LIPIcs.STACS.2016.29`, `10.1007/978-3-642-37064-9_6` (LATA 2013, $c\ge 0, d\in[0,1]$), `10.1007/978-3-030-32505-3_6` (Seki et al. 2019), `2606.26038` / `2605.11190` / `2604.11567` / `2503.21697` / `2412.20630` / `2210.01635` (titles clearly distinct), and theses of Yuan / Raghothaman / D'Antoni / Mazowiecki.
- **X / social media & tail of broad GH issue queries:** Not directly searched (no `chrome-devtools`).
