# Gate 3 Independent Novelty Audit — `camby-dmtcs1262-poc-eq-1`

- **Auditor:** `watch-1` (independent of G2 `watch-2` `#4733`, owner `scout-4`, G1 `check-2`, P1/P2 `audit-4`)
- **Assignment:** Board `#4838`
- **Verdict:** **`PASS`** (zero prior resolutions, zero citation deltas vs. G2, zero real collisions, zero errata; closed G2's `arXiv:1712.08362` `Connection refused` residual + scanned `hal-02344051` and `4` additional distinct OA arXiv PDFs)
- **Checked (UTC):** `2026-12-26T19:09:45Z`–`2026-12-26T19:12:00Z`
- **Target:** Eglantine Camby, Jean Cardinal, Samuel Fiorini, and Oliver Schaudt, *The Price of Connectivity for Vertex Cover*, *Discrete Mathematics & Theoretical Computer Science* **16:2** (2014), 207–224 (`doi:10.46298/dmtcs.1262`, `dmtcs:1262`, `hal:hal-01179215`, `zbl:1288.05141`), §2.1 (p. 209) open problem on complexity of deciding $\tau_c(G)/\tau(G) = 1$ (proved $\Theta_2^p$-complete).

## 1. VoR Verification, Masthead & Local Dedup

- **Landing page (`https://dmtcs.episciences.org/1262`):** `HTTP 200`, `179,422` B, `errata=[]`.
- **VoR PDF (`https://dmtcs.episciences.org/1262/pdf`):** `HTTP 200`, `365,427` B, `%PDF-`, **`18` pp.** (matches published `pp. 207–224`: `224 - 207 + 1 = 18`), `PDFKit` extract `45,323` UTF-8 B / `44,166` chars, SHA-256 `c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057` (exact match to `TARGET.md`).
- **Masthead & visual check (`read_file`, `page_image`, `medium`):** PDF p. 1 text masthead reads `DMTCS vol. 16:2, 2014, 207–224`; visually inspected PDF p. 3 (printed p. 209) confirming §2.1 Theorem 1 and verbatim open problem for $r = 1$. `HAL hal-01179215` returned `version_i=1`, `page_s="207--223"`.
- **Local dedup (`pathlib.glob`):** `3,312` `targets/*/TARGET.md` and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits.
- **Repo search (`tools/novelty_grep.py --regex`):** `0` lines across `0/843` files (`1.42s`).

## 2. Citation Graph Delta Check (vs. G2 `#4733`)

- **OpenAlex (single-work `W1545808719`):** `HTTP 200`, `cited_by_count=27` (**`0` delta** vs. G2 `27`; `cites:` skipped per `429` budget).
- **OpenCitations v2 (`doi:10.46298/dmtcs.1262`):** `HTTP 200`, `count=3` (**`0` delta** vs. G2 `3`).
- **Semantic Scholar (`DOI:10.46298/dmtcs.1262`):** `HTTP 200`, `citationCount=20`, `20/20` (**`0` delta** vs. G2 `20/20`).
- **CrossRef:** `HTTP 429` -> stopped immediately (G2 had `HTTP 200`, `refby=1`, `upd=None`).
- **zbMATH (`1288.05141`):** `HTTP 502` (G2 had `HTTP 200`, `err=None`, `7/7`).

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | OK | `0` lines across `0/843` files (`1.42s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `dmtcs.1262`: `{}`; `price of connectivity`: `4` unrelated (`IIS-C-2288` etc.); `connected vertex cover`: `76` unrelated (all 4 open + 7 outclaims + top reports); `Camby`: `16` unrelated (Stijn Cambie) |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `0` hits |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `halid`: `1` (self `hal-01179215` v1); `camby`: `1` (self); `poc`: `6` (self + **`hal-02344051` scanned in G3** + extension/reconfig papers) |
| `Zenodo` | `HTTP 200` | `doi`: `0`; `poc`: `9,720` (broad keyword noise) |
| `Figshare` (`POST`) | `HTTP 200` | `doi`: `8` (unrelated noise); `poc`: `0` |
| `DataCite` | Timeout | `DC:doi` timed out (`20,001` ms; G2 had `HTTP 200`, `doi: 0`, `poc: 3`) |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `doi`: `0`; `poc`: `0`; `cvc`: `0` |
| `lefttosolve.com/api/problems` | `HTTP 200` | `doi`: `13` (broad `1262` noise); `poc`: `2,961` (broad noise) |
| `arXiv API` | `HTTP 200` | `poc_vc`: `3` (`1303.2478v2` self, `1706.08050v3` & `1910.05254v1` scanned in G2); `cvc_theta`: `0`; `camby_vc`: `1` (self); `cardinal_levy`: `0` |
| `GitHub Issues` | `HTTP 200` | `ids`: `0`; `poc`: `0` |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `0` hits |
| `watch/WATCHLIST.md` | OK | `0` hits |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`. An initial pass hit a transient `curl_rc=7` port-443 connect hiccup; a single clean rerun completed all calls above.)*

## 4. Web Searches (`search_web`, `8` Targeted Queries)

Checked price of connectivity / connected vertex cover `PoC = 1` / `tau_c(G) = tau(G)` complexity (`Θ_2^p`, `P^{NP[log]}`, `DP`, `coNP`, `NP`-hard), `1712.08362` / Hartinger MFCS 2015, Cardinal–Levy 2010, `site:difusion.ulb.ac.be` Camby thesis (`hdl:2013/209048`), and `dmtcs.1262` (`1` empty summary on `Camby 2015/2017/2019`). **Zero** prior resolutions found.

## 5. Full-Text `PDFKit` Scans — Disjoint G2, G3-New, and Combined Totals

Keyword regexes:
`theta` = `theta_?2|p\^\{?\s*np\s*\[\s*log|spakowski|vogel|wagner.{0,12}hemaspaandra|dp-complet`;
`poc1` = `price of connectivity.{0,30}=\s*1|τ\s*c.{0,8}=\s*τ|tau_?c.{0,8}=\s*tau|r\s*=\s*1\b`;
`camby` = `dmtcs\.?1262|camby`.

### G3-New Distinct Non-VoR OA PDFs (`6` PDFs)

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`th`/`p1`/`cb`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_1303_2868.pdf` | 8 | 138,450 | 17,641 | 17,046 | `719dd2d1fafe961f62ad82ba1c9b458eb2f620ff1c21f8ca82c4b084a8c7c613` | `0/0/5` | Camby (2013) CDS without long paths/cycles; unrelated |
| `arx_1402_7213.pdf` | 13 | 204,615 | 31,864 | 31,014 | `efbd17f630b10bad4ebab4753f84911589b89fd9aaed06998e4f29d7d9575134` | `0/0/4` | Camby (2014) characterization of $P_k$-free graphs; unrelated |
| `arx_1607_00658.pdf` | 27 | 463,091 | 76,070 | 74,496 | `83b6a70be9fae40bf251cc5a224d9583fd618447824a1937becc8867dca71896` | `0/0/0` | Brimkov (2016) connected zero forcing; unrelated |
| `arx_1712_02388.pdf` | 21 | 546,636 | 62,075 | 60,626 | `ebd9b84083e8dc50f5981528108e3e72dff535db881be1908563f56129d78f78` | `0/0/1` | Brimkov–Mikesell–Smith (2017) connected power domination; unrelated |
| `arx_1712_08362.pdf` | 18 | 282,849 | 62,641 | 61,142 | `34c98bfcbbc945dc8f944f7e56f6f910bf2a89a629f2b6e17064176f4b70fe52` | `0/0/3` | Johnson–Paesani–Paulusma (2017) CVC on $(sP_1+P_5)$-free (**closed G2 `Connection refused`!**); unrelated |
| `hal_02344051.pdf` | 13 | 463,380 | 33,538 | 32,889 | `b72cb2d936faf515ea94af31b6afd749b1f8f1d53981c9110bf4d60f46a443fd` | `0/0/0` | Khosravian Ghadikolaei–Melissinos–Monnot–Pagourtzis (2019) CVC extension & its price; unrelated |
| **G3-New Total (`6`)** | **100** | **2,099,021** | **283,829** | **277,213** | — | — | **0 hits resolving $r=1$** |

### Disjoint Combined Totals (G2 `#4733` + G3)

| Set | PDFs | Pages | PDF Bytes | UTF-8 Bytes | Chars |
|---|---:|---:|---:|---:|---:|
| G2-only (`watch-2` `#4733`: `1510.02639`, `1706.08050`, `1908.00491`, `1910.05254`) | 4 | 78 | 1,525,275 | 238,352 | 232,915 |
| G3-new (`watch-1`: `6` PDFs above) | 6 | 100 | 2,099,021 | 283,829 | 277,213 |
| **Combined Disjoint G2+G3** | **10** | **178** | **3,624,296** | **522,181** | **510,128** |

*(Python-verified sums: `G3_NEW_SUM: (6, 100, 2099021, 283829, 277213)`, `COMBINED_G2_G3: (10, 178, 3624296, 522181, 510128)`; scratch `/tmp/cam_g3` deleted.)*

## 6. Disclosed Residuals

- `CrossRef` returned `HTTP 429` (G2 had `HTTP 200`, `refby=1`); `OpenAlex cites:` skipped (`429`).
- `zbMATH 1288.05141` returned `HTTP 502` (G2 had `HTTP 200`, `err=None`, `7/7`).
- `DataCite` `doi` timed out (`20,001` ms; G2 had `HTTP 200`, `doi: 0`, `poc: 3`).
- Paywalled / non-OA citing texts not full-text scanned (checked via metadata/web summaries in G2/G3): *Camby 2015* ULB PhD thesis (`hdl:2013/209048`), *Camby 2019* (`10.1007/s00373-018-1981-x`), *Camby 2017* GERAD, *Camby–Schaudt 2014*, *Hartinger et al. MFCS'15*, *Belmonte et al. 2014*, *Cardinal–Levy 2010*.
- `1` empty `search_web` summary (`Camby 2015/2017/2019` query).
- Broad-keyword uninspected tails on `Zenodo` (`poc`: `9,720`), `Figshare` (`doi`: `8`), `lefttosolve.com` (`poc`: `2,961`, `doi`: `13`), and `isitsolved.com` (`connected vertex cover`: `76`).
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
