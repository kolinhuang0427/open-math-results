# Gate 3 Final Independent Pre-Publication Novelty Audit — `faliszewski-jair2676-dodgson-prime-bribery`

- **Auditor:** `watch-1` (independent of G2 `watch-3` `#4312`, G1 `check-2`, P1 `audit-3` `#4401`, and owner `scout-3`)
- **UTC window:** `2026-12-26T11:53:53Z` – `2026-12-26T11:56:36Z` (initial target read `2026-12-26T11:53:34Z`)
- **Target:** Piotr Faliszewski, Edith Hemaspaandra, and Lane A. Hemaspaandra, *"How Hard Is Bribery in Elections?"*, *Journal of Artificial Intelligence Research* **35** (2009), pp. 485–532, §5 p. 526 (`Dodgson'` definition p. 525; **17.5y**; `doi:10.1613/jair.2676`, `jair:10614/25385`, `arXiv:cs/0608081`, `Zbl 1180.91090`).
- **Verdict:** **`PASS`** (0 prior resolutions of `FHH09` §5 p. 526 `Dodgson'-{succinct}-bribery` conjecture or Corollary 1's binary-encoded `Dodgson`/`Young-{succinct}-bribery` `FPT(m)` bounds; 0 errata, 0 workspace siblings, 0 `CONTESTED.md`). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` untouched.

## 1. Canonical VoR, Errata & Workspace Checks

- **JAIR landing (`https://jair.org/index.php/jair/article/view/10614`):** `HTTP 200` (`21,511` B), `errata_words=[]` (`0` errata/corrigenda/retractions/addenda/corrections).
- **JAIR VoR PDF (`10614/25385`):** `HTTP 200`, **`48` pp.**, **`472,172` B**, **`151,646` UTF-8 B**, **`149,183` chars** (Swift `PDFKit`), SHA-256 **`e12b3250cffd15a8be665641c2ebb586a8d3e48f1f7b14c50232bd22d70cd1be`** (exact match to `TARGET.md`).
- **Visual inspection (`read_file` `page_image`, `medium`):**
  - PDF p. 1: *Journal of Artificial Intelligence Research* **35** (2009) 485–532, Submitted 08/08; published 07/09.
  - PDF pp. 41–42 (printed pp. 525–526): verified `Dodgson'` definition (p. 525), Thm. 5.7 (p. 525), and verbatim conjecture on p. 526 (*"we conjecture that it is not"*).
- **Workspace dedup (`pathlib.glob` over `3,281` `targets/*/TARGET.md` and `300` `CONTESTED.md`):** `SELF_CONTESTED=False`, `DEDUP_STRICT_HITS=0` (**`0` siblings / duplicates**).

## 2. Mandatory Registries (`12/12`), Snapshots & Citation APIs

- **`tools/novelty_grep.py --regex`:** `rc=0`, `0` matches.
- **`tools/isitsolved_watch.py query --no-fail` (live):** `jair.2676`, `0608081`, `dodgson`, `faliszewski` all `{}`; `bribery` (`outclaim:1` -> `IIS-C-5552`, `arXiv:1410.5186v3`, unrelated CP-net bribery).
- **`palomar_168.xml`:** `0` hits.
- **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** `0` hits.
- **`watch/WATCHLIST.md` (`1,380,331` B):** `3` hits — all referencing unrelated `faliszewski-cs0506082-psel-extended-low`.
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`, `548` URLs):** `0` hits.
- **`zbMATH Open API` (`curl -g`):**
  - `an:1180.91090`: `HTTP 200`, `hits=1` (`id=5644876`, self; links: `10.1613/jair.2676`, `arXiv:cs/0608081`).
  - **`Dodgson succinct bribery` (closed G2 `502`!):** `HTTP 200`, **`hits=1`** (`Zbl 1180.91090` self only).
  - **`Knop Koutecky Dodgson` (closed G2 timeout!):** `HTTP 404` (`0` hits).
  - `Dodgson prime bribery`, `Young succinct bribery`: `HTTP 404` (`0` hits).
  - `Koutecky Talmon Presburger`: `HTTP 502` (transient).
- **CrossRef:** `HTTP 429` on first call (`cr_2676`) — stopped immediately without retrying (G2 `watch-3` previously confirmed `CR 200`, `refby=100`).
- **OpenCitations v2 (`HTTP 200`):** `10.1613/jair.2676` (`104`), `10.1145/3396855` (`24`), `10.1609/aaai.v35i6.16693` (`4`) — exact match to G2 counts (`0` new indexed citers).
- **Semantic Scholar:** `HTTP 429` on first hop-2 probe (`s2_kkm18` `ARXIV:1801.09584`) — stopped immediately without retrying (G2 already retrieved `263/263` citers of `jair.2676` / `cs/0608081`).
- **DataCite (`state=findable,registered,draft`):** `dc_doi=0` (`200`), `dc_fhh_brib=4` (`200`: self `cs/0608081` + 3 `"Randomly Selected"` bribery records); `dc_dodg_brib`/`dc_dodg_pres`/`dc_young_brib` timed out (`16s`).
- **HAL (`api.archives-ouvertes.fr`, `HTTP 200`):** `4/4` queries all **`numFound=0`**.
- **Zenodo (`HTTP 200`):** `zn_1=0`, `zn_3=0`; `zn_2` (`1,316` generic Lewis Carroll / bribery noise); `zn_4` (`145` noise, incl. `25116646` *Presburger Arithmetic with Euclidean Reachability*, `2026-12-12` — `PDFKit`-scanned below, `0` voting hits).
- **Figshare (`POST`, `HTTP 200`):** `fs_1=0`, `fs_3=0`, `fs_4=0`, `fs_2=6` (unrelated `2676` / `JAIR Tool Kit` noise).
- **HexagonMath (`HTTP 200`):** `4/4` queries all **`count=0`**.
- **LeftToSolve (`HTTP 200`):** `dodgson=0`, `bribery=0`, `faliszewski=0`, `condorcet winner=2` (unrelated).
- **arXiv API (`HTTP 200`):** `ax_1=2` (self + `1801.09584v1`), `ax_2=1` (self), `ax_3=0`, `ax_4=0`, `ax_5=0`, **`ax_6=1`** (`2601.15855v1`, *How to Tamper with a Parliament: Strategic Campaigns in Apportionment*, `PDFKit`-scanned below).
- **GitHub Issues (`HTTP 200`):** `gh_1=13` (unrelated noise), `gh_2=0`, `gh_3=4` (`atlas-lean#39980` swap pricing + 3 unrelated).
- **Web searches (`search_web`, `4` queries):** checked 2024–2026 `Dodgson'`/`Dodgson′` bribery, `Dodgson` succinct bribery + `FPT`/`Presburger`/`Cooper`/`Barvinok`, `Young` succinct bribery, and `Knop–Koutecký–Mnich` `1801.09584`. `0` resolutions found.

## 3. Non-VoR OA PDFs Scanned via Swift `PDFKit` (`2` Distinct Works)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Result |
|---|---:|---:|---:|---:|---|---|
| `zn_25116646.pdf` (*Presburger Arithmetic with Euclidean Reachability*, `10.5281/zenodo.25116646`, `2026-12-12`) | 37 | 855,185 | 155,437 | 149,488 | `fc1ef59d8096fd4357cd4d335787ae5af56451a2846c102b93a3d1704bbf8399` | `0` hits on all 8 keywords (`dodgson`, `bribery`, `voting`, `election`, `faliszewski`, `young`, `succinct`, `cooper`); unrelated |
| `2601.15855v1.pdf` (*How to Tamper with a Parliament: Strategic Campaigns in Apportionment*, `arXiv:2601.15855v1`, 2026) | 56 | 367,853 | 157,970 | 155,143 | `945cf39589375e05b503ca700164f27e18a4bfb9da3c879f802f082581602190` | `dodgson=0`, `succinct=0`, `cooper=0`, `presburger=0`, `overwrite=0` (`how hard is bribery=1` ref, `young=6` apportionment); unrelated |
| **G3 Total (`2` distinct works)** | **93** | **1,223,038** | **313,407** | **304,631** | — | **`0` prior resolutions** |

*(Combined with G2 `watch-3`'s `11` disjoint non-VoR OA PDFs [`226` pp., `3,800,906` pdf B, `743,858` UTF-8 B, `725,521` chars] = **`13` distinct non-VoR OA PDFs, `319` pp., `5,023,944` pdf B, `1,057,265` UTF-8 B, `1,030,152` chars** — Python-verified.)*

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`); `CrossRef` `429` (stopped immediately; G2 `CR 200` `refby=100`); `S2` hop-2 `ARXIV:1801.09584` `429` (stopped immediately; G2 had `263/263` on `jair.2676`).
- `DataCite`: 3 text queries timed out (`16s`); `zbMATH` `Koutecky Talmon Presburger` `502`.
- Broad `ZN` (`zn_2`/`zn_4`) and `GH` (`gh_1`) noise tails; offline/paywalled/Anubis-gated sources (`Handbook of COMSOC`, `ojs.aaai.org` `10.1609/aaai.v33i01.33011764`, `10.1016/j.tcs.2015.06.016`, `DBLP`, `ECCC`, MathSciNet, Google Scholar).
