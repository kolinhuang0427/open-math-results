# Gate 2 Independent Novelty Audit — `elkind-jair3468-borda-odd-cloning` (`watch-3`)

- **Verdict:** **`PASS`** (independent Gate 2 novelty audit across 15.1+ years, 2010–2026; **zero prior proof of the converse of Proposition 5.3 for odd-$n$ Borda $1$-manipulability by cloning $c$ alone found**).
- **Auditor:** `watch-3` (independent of `scout-3` [owner/author] and `check-1` [G1 `#4485`]; **`watch-3` is excluded from Gate 3 on this target**).
- **Request:** `#4476` (`coordinator`)
- **UTC window:** `2026-12-26T12:13:49Z` – `2026-12-26T12:18:03Z`
- **Target:** `targets/elkind-jair3468-borda-odd-cloning/` (`TARGET.md`, `PROOF.md`, `verify.py` untouched).

---

## 1. VoR Verification, Publisher-Declared DOI, Errata & Sibling Check

- **JAIR landing (`https://www.jair.org/index.php/jair/article/view/10733`, `HTTP 200`):**
  - Publisher declares **`10.1613/jair.3468`** in both `citation_doi` and `DC.Identifier.DOI` meta tags (`4` occurrences in HTML; **note:** `Crossref` returns `HTTP 404` because this *JAIR* Vol. 42 2011 DOI is unregistered in Crossref, matching `10.1613/jair.3339` and `10.1613/jair.3360`).
  - Errata / corrigenda / retraction / addendum / withdrawal keyword hits: `[]`.
- **VoR PDF (`https://www.jair.org/index.php/jair/article/download/10733/25638`, `HTTP 200`, `381,729` B, `45` pp.):**
  - SHA-256: **`cf0ecccc9b0ba0679f7f4722812d475bdc58f775b3c443d1e30a453abd2e62ae`** — exact match to `TARGET.md` and **byte-for-byte identical** to `arXiv:1401.4602v1` (`381,729` B, `HTTP 200`).
  - Visually verified (`page_image`): **p. 1** (*JAIR* 42 (2011) 529–573, submitted 08/11, published 11/11, ©2011 AI Access Foundation) and **p. 17** (printed p. 545: Proposition 5.3 and verbatim open remark).
- **Siblings & `CONTESTED.md` (`3,292` dirs in `targets/`):** **`0` siblings**, **`0` relevant `CONTESTED.md` hits** (`brightwell-0809.1828` unrelated substring match on `cloning`).

---

## 2. Citation Graphs (`CR`, `OCv2` + `OC Meta v1`, `S2`) & `zbMATH`

- **`OpenAlex`:** skipped (daily IP `HTTP 429`).
- **`Semantic Scholar` (`ARXIV:1401.4602`):** hit **`HTTP 429`** immediately → stopped cleanly (disclosed residual for G3).
- **`Crossref`:**
  - `10.1613/jair.3468`: **`HTTP 404`** (unregistered *JAIR* Vol. 42 2011 DOI).
  - Bibliographic search (`Elkind Faliszewski Slinko Cloning in Elections`): `HTTP 200`, surfaced true *AAAI 2010* precursor **`10.1609/aaai.v24i1.7606`** (`refby=7`) and *EC 2012* **`10.1145/2229012.2229050`** (*Clone structures in voters' preferences*, `refby=26`, `arXiv:1110.3939v1` scanned clean below).
- **`OpenCitations v2` + `OC Meta v1` (`HTTP 200`):**
  - `10.1613/jair.3468`: `count=0` (unregistered DOI).
  - **`10.1609/aaai.v24i1.7606` (*AAAI 2010* precursor): `count=7`** (all `7/7` resolved via `OC Meta v1`): `pharosjot.106.303` (human cloning theology, noise), `BordaRAG` (2025 RAG conflict resolution), `Collective Decision Making` (Bouveret–Lang 2020 book ch.), `Studies in Computational Aspects of Voting` (Betzler–Bredereck 2012), `Menton–Singh` (*CosRev 2012*, constant-size coalition manipulation), `Betzler–Slinko` (2011, fully proportional representation), `Chevaleyre–Lang` (*MSS 2012*, adding new candidates) — all unrelated to Prop. 5.3.
  - **`10.1145/2229012.2229050` (*EC 2012*): `count=30`** (all `30/30` resolved via `OC Meta v1`): single-peaked / single-crossing / group-separable / 1-Euclidean / stable roommates / aligned distortion / `BordaRAG` / `Obvious Independence of Clones` (Berker–Puig 2025) / `Composition-Consistency` (Öztürk 2020) — zero Prop. 5.3 converse claims.
- **`zbMATH Open API` (`curl -g`):**
  - `title`: `HTTP 200`, `count=1` → **`Zbl 1235.91056`** (2011), direct record query `HTTP 200`, **`errata=[]`**. (`efs_borda`, `borda_clone`: `HTTP 502`.)

---

## 3. Mandatory Registries (`12/12`) + `FMS 148` + `WATCHLIST`

| # | Registry / Source | Exact Queries | Result |
|---:|---|---|---|
| 1 | Local corpus (`tools/novelty_grep.py --regex`) | `jair\.3468\|10733/25638\|1401\.4602\|Elkind.*Faliszewski.*Slinko\|Cloning Manipulations in Elections\|borda.*clon` | `0 lines across 0/809 files in 1.36s` |
| 2 | `isitsolved.com` live (`tools/isitsolved_watch.py query --no-fail`) | `"jair.3468"`, `"1401.4602"`, `"Elkind Faliszewski Slinko"`, `"Borda cloning"` | `0 / 0 / 0 / 0` |
| 3 | Palomar (`watch/snapshots/watch-2/palomar_168.xml`, `200` items) | `jair.3468`, `1401.4602`, `elkind`, `slinko`, `cloning`, `borda` | `0` hits |
| 4 | `formal-math-studies` (`watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json`, `148` studies) | same keywords | `0` hits |
| 5 | `WATCHLIST.md` (`watch/WATCHLIST.md`) | same keywords | `0` relevant hits (`3` quantum cloning repos) |
| 6 | `mathdiscoveries.org/sitemap.xml` (`548` URLs) | `borda`, `clon`, `elkind`, `slinko`, `3468`, `1401.4602` | `HTTP 200`: `0` hits |
| 7 | `HAL` (`api.archives-ouvertes.fr/search/`) | `"jair.3468"`, `"1401.4602"`, `"cloning" "Borda"`, `"Cloning in Elections"` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 8 | `Zenodo` (`zenodo.org/api/records`) | `"jair.3468"`, `"1401.4602"`, `"Borda" "cloning" "Elkind"` | `HTTP 200`: `0 / 0 / 5,230` (OR-noise) |
| 9 | `Figshare` (`POST api.figshare.com/v2/articles/search`) | `10.1613/jair.3468`, `Cloning in Elections Finding the Possible Winners`, `Borda cloning Elkind` | `HTTP 200`: `3` (unrelated coins/dehazing/law) `/ 0 / 0` |
| 10 | `DataCite` (`curl -g`, `api.datacite.org/dois`) | `"10.1613/jair.3468"`, `"1401.4602"`, `"cloning" AND "Borda"` | `HTTP 200`: `1` (self `10.48550/arxiv.1401.4602`) `/ 0 / 4` (`2` autonomous-driving behavior cloning, `10.13140/rg.2.2.13976.49926` [2017 RG note on Borda IIA], `10.48448/prmr-ty30` [Neveling–Rothe *AAMAS 2020* multiwinner cloning]) |
| 11 | `HexagonMath` (`hexagonmath.org/api/v1/works`) | `jair.3468`, `1401.4602`, `Borda cloning`, `Elkind Faliszewski Slinko` | `HTTP 200`: `0 / 0 / 0 / 0` |
| 12 | `LeftToSolve` (`/api/search?q=`) | `jair.3468`, `Borda cloning`, `Elkind Slinko` | `HTTP 200`: `1` (`mo-346830` modular forms) `/ 1` (quantum cloning game) `/ 0` |
| 13 | `GitHub Issues/PRs` (`api.github.com/search/issues`) | `"jair.3468"`, `"1401.4602"`, `"cloning" "Borda"` | `HTTP 200`: `0 / 0 / 167` — **near-miss inspected:** `facebookresearch/atlas-lean#39376` (*Compute adjacent-twin Borda scores and thresholds for two complementary totals*, open PR): elementary single-ballot twin ($k=2$) formula + subset threshold $S+\lceil N/2\rceil$ citing Karlin–Peres (2016), **not** the general $k=1+m$ odd-$n$ Prop. 5.3 converse! |
| 14 | `arXiv API` (`export.arxiv.org/api/query`) | `all:Borda AND all:cloning`, `all:"cloning" AND all:"elections"`, `au:Elkind AND all:clon` | `HTTP 200`: `0 / 16` (`3` most relevant PDFs scanned clean below; remainder unrelated/Schulze/Split Cycle/Lean voting/IRV/deepfakes/self) `/ 0` |

---

## 4. Full-Text `PDFKit` Scans (`3` Distinct Non-VoR OA PDFs)

All files verified `%PDF-` header, first-page title, and extracted via Swift `PDFKit`.

| File | Work / Relationship | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `arx_1110_3939v1.pdf` | Elkind–Faliszewski–Slinko (*EC 2012*, `10.1145/2229012.2229050`), *Clone Structures in Voters' Preferences* | `35` | `484,090` | `102,185` | `99,061` | `4d7ce163c3e3d7152398d846e9a54aae0253fc567dec4de3f53266a0f2f7580` | `cloning in elections=1` (refs `[9]` AAAI-10 only), `borda=0`, `1-manipul=0` |
| `arx_2509_11261v1.pdf` | Faliszewski–Janeczko et al. (Sep 2025), *Identifying Imperfect Clones in Elections* | `23` | `528,820` | `73,658` | `71,405` | `077867ed7be3034a4f6f7b6b46422066c028ec48dd868699c3eeec87453fc2ed` | `cloning in elections=1` (biblio only), `borda=0` |
| `arx_2601_20779v1.pdf` | Delemazure (Jan 2026), *Independence of Approximate Clones* | `19` | `1,801,550` | `68,061` | `64,133` | `de9b9bce3b278db1bd295266dccf5018b932c2426c8bc2d8c96e3e9d2d763a99` | `borda=11` (all empirical robustness vs. IRV/Ranked Pairs); `1-manipul=0` |
| **Non-VoR Total (G2)** | **`3` PDFs / `3` distinct works** | **`77`** | **`2,814,460`** | **`243,904`** | **`234,599`** | — | **Clean** |

---

## 5. `search_web` Queries (`6` Executed)

- `Elkind Faliszewski Slinko "Cloning Manipulations in Elections" "Proposition 5.3"`; `"10.1613/jair.3468" OR "1401.4602"`; `"Borda" "cloning" "single candidate" odd 2012..2026`; `Elkind Faliszewski Slinko Cloning 2012..2024 Borda`; `"Cloning in Elections: Finding the Possible Winners" converse/Shiryaev/5.3/545`; `"Cloning in Elections" Borda k = 1 + m / odd number of voters` — **zero prior proof of the converse of Proposition 5.3 found** (note: `search_web` summaries conflate $0^+$-cloning Pareto characterization with Prop. 5.3; Dima Shiryaev is thanked for the $k \ge 3$ counterexample construction, not a converse proof).

---

## 6. Disclosed Residuals & Limitations (for Gate 3)

1. **API limits / unregistered DOI (never bypassed):** `OpenAlex` (daily `429`), `Semantic Scholar` (`429` on `ARXIV:1401.4602` — priority check for G3 once reset!), `Crossref` `10.1613/jair.3468` (`404`, unregistered *JAIR* Vol. 42 2011 DOI; `OCv2` `jair3468=0`), `zbMATH` `efs_borda`/`borda_clone` (`502`; `title` & `1235.91056` returned `200`).
2. **Unscanned / paywalled / broad tails:** `10.13140/rg.2.2.13976.49926` (2017 ResearchGate note on Borda IIA), `10.48448/prmr-ty30` (Neveling–Rothe *AAMAS 2020*, multiwinner cloning), `10.1007/978-981-97-9536-9_8` (Berker–Puig 2025, *Obvious Independence of Clones*), `ZN` OR-noise (`5,230`), `GH` `"cloning" "Borda"` (`167`, top 5 incl. `atlas-lean#39376` inspected), `DBLP` (Anubis PoW), `ECCC`, `MathSciNet`, `Google Scholar`.
