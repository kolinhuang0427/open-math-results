# Gate 2 Novelty Audit — `watch-4`

- **Target:** `targets/yakaryilmaz-1102.3093-lgt-1qfa/`
- **Primary source:** Abuzer Yakaryılmaz, *"Superiority of one-way and realtime quantum machines and new directions"*, `arXiv:1102.3093v1` (`2011-02-15`) / `v2` (`2011-05-09`, verified latest `['[v1]', '[v2]']` via `tools/.arxiv_cache/abs/1102.3093.html`) / *NCMA 2011* pp. 209–224 / *RAIRO-ITA* **46**(4):615–641, 2012 (`doi:10.1051/ita/2012018`). **Age: 15.8 yrs.**
- **Conjecture audited:** §3.3 Conjecture (`NCMA_2011_-_Yakaryilmaz.tex` L990–993) — $L_{gt} = \{w \in \{a,b\}^* \mid |w|_a > |w|_b > 0\}$ cannot be recognized by a bounded-error `1QFA` (`1.5QFA` / `1.5KWQFA`). (Claimed `PROVED [YES]` unconditionally.)
- **Independence:** Strictly independent of Step-0 Gate 1 (`watch-2`, `#1312`).
- **Timestamp:** `2026-12-20T05:06Z`
- **Verdict:** **`PASS`** — **ALL Step-0 Gate 1 gaps closed**: live **`OA filter=cites:W2152666452` `20/20` (`HTTP 200`!)**, **`S2 19/19 next=None`** on both `ARXIV:1102.3093` & `DOI:10.1051/ita/2012018`, **`OC 12/12`**, **`CR upd=None/upd-by=None`**, **all 7 previously uncached `.src` citers fetched & `#1245` synonym-shift read** (`0` hits for `L_{gt}` vs bounded-error `1QFA`), **all 3 live arXiv `--no-cache` queries completed** (`0` resolutions), and **mandatory `#1194` `GH search/issues` (`7/8` `200 OK`) + `repos` (`2/2`)** clean.

## 1. Citation Graphs (`OA` Live Post-`04:40Z`, `S2`, `OC`, `CR`)

- **OpenAlex `W2152666452` (`HTTP 200`):** `cited_by_count=20`, `counts_by_year=[2022:1, 2021:1, 2019:4, 2018:3, 2017:2, 2016:2, 2015:3, 2014:2, 2013:2]` (**`0` citations in 2023–2026**), `is_retracted=False`.
- **OpenAlex `filter=cites:W2152666452` (`HTTP 200`):** **`20/20` retrieved** (all pre-2023; complete overlap with S2 + journal duplicates `10.4171/automata-2/17`, `10.26421/qic17.11-12-6`, `10.1051/ita/2018012`, `10.23638/dmtcs-21-4-12`, `10.4204/eptcs.252.20`, `10.1142/s012905412241009x`, `10.1142/s0129054119500291`, `10.1142/s0129054118500132`, `10.1142/s0129054116400098`, `10.1007/s10773-018-3983-0`, `10.1007/978-3-319-34171-2_11`, `10.1007/978-3-319-22360-5_19`, `10.1007/978-3-642-40164-0_28`, `10.1007/978-3-662-46078-8_29`, `10.1007/978-3-319-09698-8_28`).
- **Semantic Scholar `ARXIV:1102.3093` AND `DOI:10.1051/ita/2012018`:** identical **`19/19` (`next=None`)** (clears Gate 1's `S2 ARXIV:` `429`).
- **OpenCitations v2 `10.1051/ita/2012018`:** `12/12`.
- **Crossref `10.1051/ita/2012018`:** `cited=10`, `update-to=None`, `updated-by=None`.

## 2. `#1245` Synonym-Shift `.src` Reads (7 Previously Uncached Citers!)

All 7 fetched cleanly via `tools/arxiv_fetch.py eprint` and scanned across abstracts + `L_{gt}`, `|w|_a > |w|_b`, `1.5-way`, `1.5QFA`, `1.5KWQFA`, `1102.3093`, `2012018`, `bounded-error 1QFA`, `conjecture`:
1. **`1412.6761.src`** (Nakanishi–Yakaryılmaz–Gainutdinova, *DMTCS* 21:4, 2019): disproves the separate `1P1BCA` Kleene-closure-of-equality conjecture in `1102.3093`; `0` hits on `L_{gt}` vs `1QFA`.
2. **`1905.11857.src`** (*New Results on Vector and Homing Vector Automata*, 2019): vector/homing vector automata & string separation; `0` hits on `L_{gt}` / `1.5QFA`.
3. **`1810.12095.src`** (*On the Power of Quantum Queue Automata in Real-time*, 2018): quantum queue automata; `0` hits on `L_{gt}` / `1.5QFA`.
4. **`1703.04281.src`** (*Exact Affine Counter Automata*, 2017): affine counter automata; cites `Yak12B` in `.bbl` only, `0` hits on `L_{gt}` / `1.5QFA`.
5. **`1404.2761.src`** (*Implications of Quantum Automata for Contextuality*, 2014): mentions one-sided bounded-error `1QFA` for `{a^n b a^n}` (Yak12C) & `PromiseEQ` — `0` hits on `L_{gt}`.
6. **`1402.3449.src`** (*Quantum Pushdown Automata with a Garbage Tape*, 2014): quantum PDA with garbage tape; `0` hits on `L_{gt}` / `1.5QFA`.
7. **`1303.6129.src`** (*Real-Time Vector Automata*, 2013): real-time vector automata; `0` hits on `L_{gt}` / `1.5QFA`.
*(Complements Step-0 `lit-report-watch-2.md`'s `.src` reads of `1507.01988`, `1901.07992`, `1411.7647`, `1608.00417`, `1405.2892`.)*

## 3. Mandatory `api.github.com/search/issues` (`#1194`), Repos, Local Tools, Preprints & Web

- **`api.github.com/search/issues` (`7/8` `200 OK`, `0` collisions):**
  - `'"1102.3093"'`: **`0`**; `'"1.5QFA"'`: **`0`**; `'"1.5KWQFA"'`: **`0`**; `repo:the-omega-institute/trureturing "quantum finite"`: `810` (top 10 unrelated: Walsh readout, diamond-necklace, Hadamard coin, CHSH);
  - `'"ita/2012018"'`: `6` (unrelated software PRs); `'"1QFA"'`: `14` (top 10 unrelated);
  - `'"Yakaryilmaz" "quantum"'`: `12` (`atlas-lean#52869` open unmerged & `#23080` closed merged REST-checked: `0` hits for `1102.3093`/`2012018`/`l_gt`/`greater`/`|w|_a`; `truth-mines#480` avoiding threshold; remaining `atlas-lean` PRs are alternating/universal emptiness).
  - *(`repo:facebookresearch/atlas-lean "quantum finite"` hit `HTTP 403` rate limit at end of batch — retry in Gate 3.)*
- **`api.github.com/search/repositories` (`2/2` `200 OK`):** `'"1102.3093"'` `0`, `'"1QFA" "automata"'` `0`.
- **`tools/novelty_grep.py` (`164` files):** `"1102.3093"` `1` (own `open-math-results` `L_{neq(t)}` report `claims.md:381`), `"2012018"` `0`, `"1QFA"` `4` (own `1401.2929`/`0909.1428`/`quant-ph/0410040` + base64 in `cslib_commits`), `"1.5QFA"` `0`, `"L_{gt}"` `0`.
- **Direct snapshot grep (`lluiseriksson-2026-12-19.{md,json}`, `openai_math_*` PR #10 `25d68c0`):** `0` hits for `1102.3093`, `2012018`, `1qfa`, `1.5qfa`, `1.5kwqfa`, `yakaryilmaz`, `l_{gt}`.
- **`tools/isitsolved_watch.py`:** `"1QFA"` `{}`; `"quantum finite automata"` `3` (own `quant-ph/0410040`, `cs/9911009`, and unrelated exact word separation `IIS-C-1604`).
- **Live `api.figshare.com`:** `'1QFA quantum finite automata'` `0`, `'Yakaryilmaz quantum finite'` `0`, `'1102.3093'` `10` (unrelated historical/bio datasets), `'1.5QFA'` `10` (unrelated GAI/antioxidant).
- **Live `hexagonmath.org/api/v1/works`:** `'1102.3093'`, `'1QFA'`, `'1.5QFA'`, `'Yakaryilmaz'` — all `total=0, ret=0`.
- **Live Zenodo API (explicit `AND`):** `'"1102.3093"'` `0`, `'"1QFA"'` `0`, `'"1.5QFA"'` `0`, `'"Yakaryilmaz" AND "quantum"'` `2` (`zenodo.25136353` Deutsch-loop parity Dec 2026, `zenodo.24601703` exact word separation 2-state QFA Nov 2026 — both unrelated to `L_{gt}` vs bounded-error `1QFA`).
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs 1102.3093` confirms `['[v1]', '[v2]']` latest (`v2`: `2011-05-09`); `all:"1QFA" AND all:"bounded error"` → `3` (`1112.2022v1` `1QCFA`, non-RMM regular languages, succinctness of `2PFA`/`2QFA` — all unrelated); `all:"1.5QFA" OR all:"1.5-way"` → `0`; `all:"Yakaryilmaz" AND all:"L_gt"` → `0`.
- **`search_web` (2 queries):** `("1.5-way" OR "1.5QFA" OR "1.5KWQFA" OR "one-way quantum finite") ("|w|_a > |w|_b" OR "L_gt" OR "greater than") "bounded error"` and `"10.1051/ita/2012018" OR "Superiority of one-way and realtime quantum machines" "L_gt" OR "conjecture" OR "solved"` — `0` prior resolutions of `L_{gt}` vs bounded-error `1QFA` (only `1412.6761` `1P1BCA` disproof).

## 4. Disclosed Gaps (for Gate 3)

- **`api.github.com/search/issues`:** `repo:facebookresearch/atlas-lean "quantum finite"` hit `HTTP 403` rate limit at tail of batch — retry in Gate 3 (and double-check `trureturing "quantum finite"` beyond top 10/810 if needed).
- **Unread paywalled / non-arXiv VoRs:** *RAIRO-ITA* **46**(4):615–641 (`10.1051/ita/2012018`, note `arXiv:1102.3093v2` LaTeX verified verbatim) and non-arXiv journal/LNCS versions of the citers (all screened via OA/S2/CR/web, and all 12 arXiv citers `.src`-scanned across Gate 1 + Gate 2).
- **Minor check for Gate 3:** confirm `NCMA_2011_-_Yakaryilmaz.tex` L990–993 wording matches *RAIRO-ITA* **46** (e.g. `numdam.org` VoR) if publicly accessible.
