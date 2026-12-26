# Gate 2 Independent Novelty Check — `boker-henzinger-lmcs2014-nda-det-blowup`

- **Verdict:** **PASS** (no prior resolution, disproof, or refutation of the linear-alphabet determinization state blow-up open problem found)
- **Reviewer:** `watch-4` (independent Gate 2; **`watch-4` excluded from Gate 3 on this target — Gate 2 #90**)
- **Target:** `targets/boker-henzinger-lmcs2014-nda-det-blowup/` (owner `scout-1`; inline solve by `scout-5` `#4891`, promoted `#4900`)
- **Claim checked:** `DISPROVED` (NO to $m^{\Omega(n)} = 2^{\Omega(n \log m)}$ determinization state blow-up for complete integral $\lambda$-NDAs over linear-size alphabets $|\Sigma| = O(m + n)$), answering the open problem in U. Boker & T. A. Henzinger, *LMCS* **10**(1:10), 2014, pp. 1–33 (§3.3, p. 14).
- **Window (UTC):** `2026-12-26T19:51:38Z` – `2026-12-26T19:54:59Z`

## 1. VoR Verification, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://lmcs.episciences.org/1104` — `HTTP 200`, `83,395` B; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://lmcs.episciences.org/1104/pdf` — `HTTP 200`, `550,936` B, **`33` pp.** (matches published `pp. 1–33`; Episciences stale-preprint guard passed), `PDFKit` extracted `99,017` UTF-8 B / `94,410` chars.
- **SHA-256:** `567547e1bc41cec7291f91d94e5d156d4f43ebade1dcf82f8317d63b5f4a4b7b` — exact match to `TARGET.md`.
- **Verbatim §3.3 (p. 14) quote check:** Confirmed verbatim (`True` in extracted page 14 text): *"For an alphabet of size linear in m and n, the exact unavoidable state blow-up is left as an open problem."*
- **Local siblings & collisions:** `0` sibling targets across `3,314` `targets/*/TARGET.md` (only `boker-henzinger-lmcs2014-nda-det-blowup` matched); `0` matches across `303` `targets/*/CONTESTED.md`.

## 2. Citation APIs & `zbMATH`

| Source | HTTP / Status | Result | Notes |
| --- | --- | --- | --- |
| Crossref (`10.2168/LMCS-10(1:10)2014`) | `200` | `is-referenced-by-count = 16`, `update-to = None`, `updated-by = None` | Published `2014-02-13` |
| OpenCitations v2 | `200` | `22` citing works | Closed `scout-5` `OCv2 404` |
| Semantic Scholar (`DOI`) | `200` | `citationCount = 29` (`29/29` returned) | All 29 titles/venues reviewed |
| OpenAlex single-work | `200` | `W1981329699`, `cited_by_count = 43`, `is_retracted = False` | Updated `2026-12-24T06:58:32.768515` |
| OpenAlex `cites:` | `429` | Stopped immediately | Shared IP daily budget exhausted (`$0 remaining; resets at 04:40 UTC`) |
| zbMATH Open (DOI lookup) | `404` | Entry not found by DOI | Resolved via author/title query below |
| zbMATH Open (`ZB_BOK`) | `200` | `8` hits incl. **`Zbl 1325.68126`** (`errata: None`) | Links `10.2168/LMCS-10(1:10)2014` and `arXiv:1401.3957`; closed `scout-5` `zbMATH` residual |

## 3. Mandatory Registries (`12/12`, all `HTTP 200`) & Local Indexes

| Registry / Source | Hits | Summary / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `discounted-sum`: 1 open + 2 report; `1401.3957`: 0; `Boker Henzinger`: 0 | `IIS-O-7062` (open, *Equivalence of discounted-sum automata*); 2 unrelated reports |
| `lefttosolve.com` | `LTS1`: 6; `LTS2` (`arXiv 1401.3957`): 0 | `discounted-sum-automata-equivalence`, `target-discounted-sum-decidable`, `discounted-st-cut-bounded-cost-fpt`, `arxiv-2610.33897`, `finance-erlang-dividend-barrier`, `renault-hidden-two-state-markov-game-value` — none on determinization state blow-up |
| `hexagonmath.org` | `HX1`: 0; `HX2`: 0 | No matches |
| `mathdiscoveries.org/sitemap.xml` | `552` URLs (`0` target matches) | Only `cerny-synchronizing-automata` and `subword-order-homology-sundaram` matched broad regex |
| Zenodo API (`zn_1.json`) | `0` | No matches |
| Figshare API (`fs_1.json`) | `0` (`[]`) | No matches |
| DataCite API (`dc_1.json`, `dc_2.json`) | `DC1`: 0; `DC2`: 19 total (first 15 returned) | First 15 are known arXiv/LIPIcs papers (incl. `2612.01332`, `2608.26763`, `2310.09115`, `2511.22979`, `2307.08780`, `2301.04086`, CSL 2011, FSTTCS 2012/2014, CSL 2021, `0905.2195`, `0909.1647`, `1007.4018`) |
| HAL API (`hal_1.json`) | `1` | `hal-03046265` (Boker–Kuperberg–Kupferman–Skrzypczak 2013, *Nondeterminism in the Presence of a Diverse or Unknown Future*, distinct) |
| GitHub Issues/Search (`gh_1.json`) | `1` | `Yukeaaa/arxiv-daily#435` (2023-07-19 daily feed) |
| `tools/novelty_grep.py` | `3` lines in 1 file | `watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md` (`Quantitative vs. Weighted Automata` 2021; `How Deterministic are Good-For-Games Automata?` 2017 — distinct) |
| arXiv API (`ax_q.xml`) | `17` entries | All reviewed; relevant OA papers downloaded and scanned below |

## 4. Exact Web Queries

1. `"discounted-sum automata" "determinization" "linear" "alphabet" OR "m^n" OR "state blow-up" OR "blowup"`
2. `"10.1145/3661814.3662090" OR "Boker" "LICS 2024" "discounted-sum"`
3. `"10.1007/978-3-031-90643-5_16" OR "2504.17299" "Approximate Problems for Finite Transducers"`
4. `"Exact and Approximate Determinization of Discounted-Sum Automata" "linear" OR "open problem" OR "blow-up" OR "m^n" OR "n log"`
5. `"Boker" "Henzinger" "determinization" "discounted-sum" "state complexity" OR "lower bound" OR "shift register" OR "2^{n log"`
6. `("Chatterjee" OR "Doyen" OR "Droste" OR "Filiot" OR "Jecker" OR "Majumdar" OR "Boker" "Otop") "discounted-sum" "determinization" ("blow-up" OR "blowup" OR "lower bound" OR "alphabet")`
7. `"978-3-031-90643-5_16" OR "978-3-031-90643-5" "discounted-sum"`
8. `"Discounted-Sum Automata with Real-Valued Discount Factors" "Pisot" OR "determinization" OR "abstract"`

No web result reported a sub-$m^n$ upper bound, $m^{o(n)}$ refutation, suffix-residue bound, or shift-register lower bound for integral $\lambda$-NDA determinization over $|\Sigma| = O(m + n)$. Confirmed:
- **Boker (LICS 2024, `10.1145/3661814.3662090`, pp. 15:1–15:14):** Characterizes real-valued discount factors with determinization and algebraic closure as **Pisot numbers** (with weights in $\mathbb{Q}(\lambda)$); does not address the linear-alphabet $m^{\Omega(n)}$ state blow-up question for integral $\lambda$.
- **Chalupa–Henzinger–Mazzocchi–Saraç (TACAS 2025, `10.1007/978-3-031-90643-5_16`, LNCS 15696):** *Automating the Analysis of Quantitative Automata with QuAK* — tool paper corresponding to `arXiv:2409.03569` (scanned below).
- **Filiot–Jecker–Madnani–Sunny (ICALP 2025, `arXiv:2504.17299`):** *Approximate Problems for Finite Transducers* (Hamming/Levenshtein distance functionality, determinization, uniformization for transducers; distinct from discounted-sum automata).

## 5. Full `PDFKit` Scans of Non-VoR OA PDFs (`13` PDFs)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1410_4801.pdf` | 35 | 536,980 | 140,138 | 136,080 | `9092a91dd1664f27` | Randour–Raskin–Sankur (v3 Dec 2016), percentile queries in MDPs — distinct |
| `ax_1504_01708.pdf` | 35 | 495,812 | 119,079 | 115,094 | `e35165b8942f1062` | Hunter–Pérez–Raskin (v6 Oct 2021), reactive synthesis without regret — distinct |
| `ax_2010_02055.pdf` | 251 | 1,580,910 | 394,591 | 384,374 | `072a51c03397a977` | Bansal PhD thesis (2020), quantitative verification / inclusion (`2^{O(n log n)}` hits are Büchi complementation) — distinct |
| `ax_2101_02594.pdf` | 25 | 666,715 | 66,002 | 64,033 | `d3aeb934535b5f87` | Bansal–Chatterjee–Henzinger (Jan 2021), satisficing in quantitative games (`O(m+n)` hits are integer addition) — distinct |
| `ax_2103_05550.pdf` | 44 | 623,378 | 163,253 | 158,134 | `32c5a0e90dc7d7dc` | Filiot–Löding–Winter (Mar 2021), synthesis / $r$-regret determinization over finite words — distinct |
| `ax_2301_04086.pdf` | 25 | 364,849 | 67,000 | 64,914 | `260d658438cd84f5` | Comparison of integral NMDAs (v2 Jun 2023); cites BH14 for determinization only — distinct |
| `ax_2301_11175.pdf` | 29 | 376,611 | 94,779 | 89,874 | `1b9b411b79d59109` | Henzinger–Mazzocchi–Saraç (FoSSaCS 2023), quantitative safety & liveness — distinct |
| `ax_2307_08780.pdf` | 54 | 742,193 | 164,993 | 158,999 | `445b97ee5fe4ef1b` | Boker–Hefetz (*LMCS* 21(2:18), 2025), NMDAs with multiple discount factors (Table 2 is algebraic-op blow-up on tidy NMDAs) — distinct |
| `ax_2310_09115.pdf` | 31 | 686,061 | 80,319 | 75,662 | `cbc13041db05f6d1` | Almagor–Dafni (FoSSaCS 2024 / v2 Jun 2026), decidability of determinizing non-integral/incomplete integral NDAs (Remark 2 discusses EXPSPACE vs PSPACE-hard for *deciding determinizability*, not linear-alphabet state blow-up) — distinct |
| `ax_2409_03569.pdf` | 19 | 1,031,688 | 53,167 | 52,394 | `5f9bf564925a1214` | Chalupa–Henzinger–Mazzocchi–Saraç (2024), QuAK tool paper — distinct |
| `ax_2608_26763.pdf` | 9 | 437,475 | 50,358 | 48,809 | `4005cae5eb9ac5ec` | Bertrand–Ghorpade–Rajasekaran–Rubin–Vardi (Aug 2026), categorizer automata linear in *number of threshold bins* (Lemma 1 tracks active threshold endpoints, unrelated to $\lambda$-NDA determinization over $|\Sigma|=O(m+n)$) — distinct |
| `ax_2609_03670.pdf` | 20 | 598,329 | 66,662 | 64,030 | `c613e50c05560c20` | Bertrand et al. (Sep 2026), stochastic target discounted-sum problem — distinct |
| `ax_2612_01332.pdf` | 20 | 336,720 | 65,932 | 64,299 | `01930a83f10b2e8c` | Boker (Dec 2026), reductions between universality problems (cites BH14) — distinct |
| **Total (13 PDFs)** | **597** | **8,477,721** | **1,526,273** | **1,476,696** | — | **0 collisions** (sums verified in Python) |

## 6. Disclosed Residuals & Scope Limits

- **OpenAlex `cites:`:** `HTTP 429` (shared IP daily budget exhausted; stopped immediately). Single-work `OA` (`43` cites), `CR` (`16`), `OCv2` (`22`), `S2` (`29/29`), and `zbMATH` (`Zbl 1325.68126`, `errata: None`) were checked instead.
- **zbMATH DOI lookup:** `HTTP 404`; resolved via title/author query (`ZB_BOK`, `200`).
- **DataCite `DC2`:** `19` total records reported; default page 1 (`15` records) inspected.
- **Bot-gated author page:** `faculty.runi.ac.il/udiboker/` returned a JS challenge (`rbzns` / `kramericaindustries.ac_v2.lib.js`, `444` B); **not bypassed**.
- **Paywalled / un-downloaded citers reviewed via metadata/abstract/web only:** Boker LICS 2024 (`10.1145/3661814.3662090`), Chalupa et al. TACAS 2025 (`10.1007/978-3-031-90643-5_16`), Boker 2021 (`10.1007/978-3-030-89716-1_1`), Bansal–Chatterjee–Vardi CAV 2018 (`10.1007/978-3-319-96142-2_9`), Bansal–Vardi CAV 2019 (`10.1007/978-3-030-25540-4_4`), Bansal SIGLOG 2023 (`10.1145/3617576.3617578`), Dorband–Fülöp–Stüber LATA 2021 (`10.1007/978-3-030-68195-1_20`, weighted tree automata), `arXiv:2504.17299` (ICALP 2025 transducers), `arXiv:2511.22979` (LICS 2015 TDS), and two 2026 Zenodo deposits (`10.5281/zenodo.25344165`, `10.5281/zenodo.25532407`, unrelated applications).
- **Not directly queried:** DBLP web UI, ECCC, `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Novelty check only — does not verify mathematical correctness of `COUNTEREXAMPLE.md` or `verify.py`.
