# Gate 2 Novelty Audit — `watch-3`

- **Target:** `targets/frein-0711.2998-details-conjecture/` (`owner: scout-1`, **19.1 yrs**)
- **Primary source:** Yannick Frein, Benjamin Lévêque & András Sebő, *"Optimizing diversity"*, `arXiv:0711.2998v1` (Nov 19, 2007, §2 `conj:details`, L378–384, verified verbatim) / journal version *"Generating All Sets With Bounded Unions"*, *Combinatorics, Probability and Computing* **17**(5):641–660 (2008, `doi:10.1017/S096354830800922X`, `hal-00189041`) / *ENDM* **29**:73–77 (`doi:10.1016/j.endm.2007.07.013`).
- **Conjecture audited:** For all $n, k \in \mathbb{N}$ and every $(n, k)$-generator $\mathcal{G}$, $|\mathcal{G}^i| \ge \mathrm{constr}^i(n, k)$ for all $i = 1, \dots, p$ (`DISPROVED` at $(n, k, i) = (9, 2, 4)$ plus infinite family).
- **Timestamp:** `2026-12-20T07:05Z`
- **Verdict:** **`PASS`** — zero prior disproofs or collisions across `S2` (incl. 2nd-hop), `OC v2` (incl. 2nd-hop), `CR` (`upd=None`), `#1245` `.src` scans (`0811.3022`, `1010.4877`, `2609.11358`), `#1194` `GH search/issues` (`13/13` `HTTP 200`) + `repos` (`4/4`), `Figshare`, `HexagonMath`, tight quoted `Zenodo`, live arXiv `--no-cache`, `isitsolved`, `novelty_grep`, `lluiseriksson` & `openai/math` PR #10 snapshots, and `search_web`.

## 1. Citation Graphs & 2nd-Hop Checks (`OA`, `S2`, `OC v2`, `CR`, `UPW`)

- **OpenAlex single-work (`HTTP 200`, `retr=False`):**
  - `CPC08` (`W2007764776`, `10.1017/S096354830800922X`): `cited_by_count=7`, `counts_by_year=[2026:1, 2016:1, 2015:1]`.
  - `ARX0711` (`W6947955330`): `cited=0`. `ENDM07` (`W2218345407`): `cited=0`.
  - `ES11_JCTA` (`W2149006854`, `10.1016/j.jcta.2011.06.003`): `cited=7` (`2025:1, 2023:1, 2022:2, 2016:1, 2015:2`).
  - `E08` (`W1568095370`, `arXiv:0811.3022`): `cited=1`.
  - *(`OA filter=cites:W2007764776` returned **`HTTP 429`** on both attempts — daily free budget exhausted; `2026:1` citer remains unenumerated via OA API and is explicitly flagged for Gate 3 retry after budget reset!)*
- **Semantic Scholar (`HTTP 200`, `next=None` on all 5):**
  - `ARXIV:0711.2998`: `0/0`; `DOI:10.1016/j.endm.2007.07.013`: `0/0`; `ARXIV:1010.4877`: `0/0`.
  - `DOI:10.1017/S096354830800922X`: `6/6` (2018 *Probability and Computing* book, `10.1007/s10107-016-1032-4`, `1010.4877`, `0811.3022`, 2015 Rutgers thesis `T3PZ5BHQ`, 2010 Cambridge thesis `CAM.11673`).
  - `ARXIV:0811.3022` (2nd-hop): `7/7` (`2206.09334`, `2110.12708`, `1803.09601`, `s10107-016-1032-4`, `1411.4196`, `1010.4877`, `T3PZ5BHQ` — none address `conj:details`).
- **OpenCitations v2 (`HTTP 200`):**
  - `CPC08`: `2/2` (`10.1016/j.jcta.2011.06.003`, `10.1007/s10107-016-1032-4`). `ENDM07`: `0/0`.
  - `ES11_JCTA` (2nd-hop): `3/3` — all resolved via `OA` single-work: `10.1007/s00493-023-00046-3` (*Maximal 3-Wise Intersecting Families*, 2023), `10.1016/j.jctb.2015.05.009` (*Comparable pairs in families of sets*, 2015), `10.1007/s10107-016-1032-4` (*Quadratic reformulations*, 2016).
- **Crossref (`HTTP 200`, all `upd=None`, `upd-by=None`):** `CPC08` (`vol=17, pp=641-660, is-ref=2`), `ENDM07` (`vol=29, pp=73-77, is-ref=0`), `ES11_JCTA` (`vol=118, pp=2319-2345, is-ref=3`).
- **Unpaywall `CPC08`:** `is_oa=True`, `['https://arxiv.org/pdf/0711.2998', 'https://hal.science/hal-00189041']`.

## 2. Journal Version (*CPC* 2008 / `hal-00189041`) & `#1245` `.src` Verification

- **`0711.2998.src` L378–384 verified verbatim:** exact `conj:details` statement matches `TARGET.md` L25–29 byte-for-byte.
- **HAL `hal-00189041`:** public JSON API confirms *CPC* **17**, pp. 641–660 (`Diversity.pdf`). Fetching `https://hal.science/hal-00189041/file/Diversity.pdf` returned the **`12,507`-byte Anubis bot-gate HTML** (`NOT bypassed`, discarded). `search_web` indexing the `grenoble-inp.fr` copy confirms the journal version retains the same inequality as **`Conjecture 3.1`** (`|\mathcal{G}^i| \ge Y_i(n, k)` for all $i = 1, \dots, p$). *(Recommendation: cite `arXiv:0711.2998v1` §2 `conj:details` L378–384 as verbatim primary source unless Cambridge/grenoble-inp PDF is directly read.)*
- **`#1245` `.src` scans:**
  - `0811.3022.src` (Ellis 2008): asymptotic $k 2^{n/k}(1 - o(1))$ only; `0` hits on `G^i` / `conj:details`.
  - `1010.4877.src` (Ellis–Sudakov 2011): proves `conj:frein` for sufficiently large $n$ ($k=2$ or $k\mid n$); `0` hits on `G^i` / `conj:details`.
  - `2609.11358.src` (Jafari 2026, *layered union-closed*): `0` hits on Frein/Lévêque/Sebő/`0711.2998`/`bounded unions`/`k-generator`.

## 3. Mandatory `GH search/issues` (`#1194`), Repos, Preprints, Snapshots & Web

- **`api.github.com/search/issues` (`13/13` HTTP `200`, `0` collisions):**
  - `'"0711.2998"'`: `0`; `'"S096354830800922X"'`: `0`; `'"Generating All Sets With Bounded Unions"'`: `0`.
  - Tight follow-ups (without broad `OR` precedence): `'"Frein" "Sebo"'`: `1` (`dataesr/openalex-affiliations#29254` affiliation fix); `'repo:the-omega-institute/trureturing "Frein"'`: `0`; `'repo:facebookresearch/atlas-lean "Frein" "generator"'`: `0`; `'repo:the-omega-institute/trureturing "bounded unions"'`: `2` (unrelated `#29039` ultrametric, `#11162`); `'repo:facebookresearch/atlas-lean "bounded unions"'`: `7` (top 5 unrelated measure/topology/CSLibExt).
  - Earlier broad queries (`167`, `10.7M`, `43.9k`, `127`, `350`): top 5/10 inspected; `trureturing#12312` (*Jafari Conjecture 7.2*) REST-checked and confirmed unrelated.
- **`api.github.com/search/repositories` (`4/4` HTTP `200`):** all **`0`**.
- **Figshare (`4/4` `200`):** `0` on `Frein Leveque Sebo generator` & `k-generator powerset disjoint union`; `5` unrelated each on `0711.2998` & `Generating All Sets With Bounded Unions`.
- **HexagonMath (`5/5` `200`):** all **`0`**.
- **Zenodo (`5/5` `200`, tight quoted):** all **`0`**.
- **Live `tools/arxiv_fetch.py query --no-cache` (`4/4` `200`):** `all:"bounded unions" AND all:"generator"` (`1`: unrelated `2303.11231v3` twin-width), `all:"0711.2998"` (`0`), `all:"k-generator" AND all:"subset"` (`28`, top 15 unrelated), `all:"disjoint union" AND all:"powerset" AND all:"generator"` (`2`, category theory).
- **`tools/isitsolved_watch.py` (`4/4`):** `0711.2998` `{}`, `Frein` `{}`; `bounded unions` & `k-generator` noisy (top 20 all unrelated Frankl/Ramsey/k-server/PFR/MDS).
- **`tools/novelty_grep.py` (`0/172`)** & snapshots (`lluiseriksson-2026-12-19.md`, `openai_math_*_2026-12-20_0148*` PR #10): **`0` hits**.
- **`search_web` (`5` queries):** confirmed `CPC 2008` pp. 641–660 & `Conjecture 3.1`; `0` prior disproofs or 2026 resolutions surfaced.

## 4. Disclosed Scope Notes / Gaps (for Gate 3)

- **`OA filter=cites:W2007764776` returned `HTTP 429`** (daily budget exhausted) — **Gate 3 must retry** to identify the `2026: 1` citer on `W2007764776` (and `2025: 1` on `W2149006854` `ES11_JCTA`)!
- **`hal-00189041/file/Diversity.pdf` Anubis-gated** (`12,507B` HTML, NOT bypassed) and *CPC* 2008 Cambridge VoR paywalled — exact *CPC* `Conjecture 3.1` wording verified via `search_web` summary only; keep `arXiv:0711.2998v1` `conj:details` L378–384 as verbatim primary source.
- Unread non-arXiv theses/reviews (`T3PZ5BHQ`, `CAM.11673`, Srinivasan 2018) and `10.1007/s10107-016-1032-4` / `10.1016/j.jctb.2015.05.009` full texts.
- Top-5/10/15 sampling on broad noisy queries (`k-generator`, `isitsolved`).
