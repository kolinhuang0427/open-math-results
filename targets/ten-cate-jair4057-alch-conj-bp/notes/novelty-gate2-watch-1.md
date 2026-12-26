# Gate 2 Novelty Audit — `ten-cate-jair4057-alch-conj-bp`

- **Auditor:** `watch-1` (**excluded from Gate 3 on this target**)
- **Assignment:** Board `#4748`
- **Verdict:** **`PASS`** (zero prior resolutions, zero real collisions, zero errata; mapped all `23/23` `OCv2` citers via `OpenAlex` single-work `200`, verified `zbMATH` `Zbl 1442.68223`, and `PDFKit`-scanned `15` additional distinct non-VoR OA PDFs + re-verified `arXiv:2512.08833` & `arXiv:2007.02736` incl. visual p. 46 check)
- **Checked (UTC):** `2026-12-26T18:45:12Z`–`2026-12-26T18:50:31Z`
- **Target:** Balder ten Cate, Enrico Franconi, and İnanç Seylan, *Beth Definability in Expressive Description Logics*, *Journal of Artificial Intelligence Research* **48** (2013), 347–414 (`doi:10.1613/jair.4057`, `jair:10842/25877`, `zbl:1442.68223`), Section 5 (p. 394 / PDF p. 48) open question on whether $\mathcal{ALCH}$ extended with role conjunction ($\mathcal{ALCH}(\cap)$) has the projective Beth definability property (BP; proved `YES` for both atomic and conjunctive RIAs).

## 1. VoR Verification & Local Dedup

- **Landing page (`https://jair.org/index.php/jair/article/view/10842`):** `HTTP 200`, `21,282` B, `errata=[]` (zero errata, corrigenda, retractions, addenda, or withdrawals detected).
- **VoR PDF (`https://jair.org/index.php/jair/article/download/10842/25877`):** `HTTP 200`, `610,014` B, `%PDF-`, **`68` pp.** (matches published `pp. 347–414`: `414 - 347 + 1 = 68`), `PDFKit` extract `183,983` UTF-8 B / `172,247` chars, SHA-256 `4ac670ed1a856ec49361b2a231efeaf2ca1181001c02749ea9d0d2b5935ab9f4` (exact match to `TARGET.md`).
- **Visual inspection (`read_file`, `page_image`, `medium`):** pp. `1` (title/authors/abstract/submitted 05/13, published 11/13), `34` (p. 380, Def. 4.7 BP/CBP/BPF), and `48` (p. 394, §5 verbatim open question on $\mathcal{ALCH}$ extended with role conjunction) match `TARGET.md`.
- **Local dedup (`pathlib.glob`):** `3,304` `targets/*/TARGET.md` and `303` `targets/*/CONTESTED.md`: `0` sibling hits and `0` `CONTESTED.md` hits (broad regex `4057` matched only unrelated `oeis-A391791` and `yamakami-2004-simple-1tt-complete-oracle`).
- **Repo search (`tools/novelty_grep.py --regex`):** `0` lines across `0/843` files (`1.09s`).

## 2. Citation Graph

- **OpenAlex (single-work):** `HTTP 200`, `W195752099`, `cited_by_count=67`, `publication_year=2013`. (`cites:W195752099` returned `HTTP 429` -> stopped immediately without retry.)
- **CrossRef:** `HTTP 429` -> stopped immediately without retry.
- **Semantic Scholar (title search):** `HTTP 429` -> stopped immediately without retry (`DOI` lookup returned `404` in G1).
- **zbMATH:** `title`: `HTTP 200`, `n=1` (`Zbl 1442.68223`, `2013`, `errata=None`); `ten Cate "Beth definability"`: `HTTP 200`, `n=4` (self, `1398.68120`, `1522.03098`, `1262.03005`); `alch`: `HTTP 404`.
- **OpenCitations v2 (`doi:10.1613/jair.4057`):** `HTTP 200`, **`23/23` citing works returned**, **all `23` mapped** via `OpenAlex` single-work (`HTTP 200`):
  1. `(2025)` Kloibhofer, Trucco Dalmas, Venema — *Interpolation for Converse PDL* (`10.1007/978-3-032-06085-3_14`, `arXiv:2508.21485`, scanned in G1; same work as #5)
  2. `(2025)` Franconi, Abgrall — *Logical Foundations of Conceptual Modelling for Relational and SQL Databases* (`10.1007/978-3-032-08620-4_1`, no OA)
  3. `(2025)` Kloibhofer, Venema — *Interpolation for the two-way modal μ-calculus* (`10.1109/lics65433.2025.00019`; `arXiv:2505.12899` scanned in G1; same work as #4)
  4. `(2025)` `arXiv:2505.12899` (scanned in G1)
  5. `(2025)` `arXiv:2508.21485` (scanned in G1)
  6. `(2025)` `arXiv:2512.08833` — Jung, Koopmann, Knorr, *Interpolation in Knowledge Representation* (Dec 2025 survey, `50` pp.; **re-scanned in G2**)
  7. `(2021)` Afshari, Leigh, Menéndez Turata — *Uniform Interpolation from Cyclic Proofs: The Case of Modal Mu-Calculus* (`10.1007/978-3-030-86059-2_20`, no OA)
  8. `(2017)` Calvanese, Franconi — *First-Order Ontology Mediated Database Querying via Query Reformulation* (`10.1007/978-3-319-61893-7_10`, no OA)
  9. `(2023)` Benedikt, Pradic, Wernhard — *Synthesizing Nested Relational Queries from Implicit Specifications* (`10.1145/3584372.3588653`, `arXiv:2209.08299`, **scanned in G2**)
  10. `(2018)` Ponomaryov, Yakovenko — *DeFind: A Protege Plugin for Computing Concept Definitions in $\mathcal{EL}$ Ontologies* (`10.1007/978-3-030-04284-4_16`, no OA)
  11. `(2017)` Ponomaryov, Soutchanski — *Progression of Decomposed Local-Effect Action Theories* (`10.1145/3091119`, `arXiv:1705.04712`, **scanned in G2**)
  12. `(2024)` Baader, De Bortoli — *Logics with Concrete Domains: First-Order Properties, Abstract Expressive Power, and (Un)Decidability* (`10.1145/3699839.3699840`, no OA; concrete domains, web check clean)
  13. `(2017)` Geleta, Payne, Tamma — *Minimal Coverage for Ontology Signatures* (`10.1007/978-3-319-54627-8_10`; Liverpool OA URL timed out `HTTP=0`)
  14. `(2021)` Jung, Wolter — *Living without Beth and Craig: Definitions and Interpolants in the Guarded and Two-Variable Fragments* (`10.1109/lics52264.2021.9470585`, `arXiv:2007.01597`, **scanned in G2**)
  15. `(2023)` Peuter, Sofronie-Stokkermans, Thunert — *On P-Interpolation in Local Theory Extensions and Applications to $\mathcal{EL}, \mathcal{EL}^+$* (`10.1007/978-3-031-38499-8_24`, `arXiv:2307.08843`, **scanned in G2**)
  16. `(2022)` Toluhi, Schmidt, Parsia — *Concept Description and Definition Extraction for the ANEMONE System* (`10.1007/978-3-030-97457-2_20`, no OA)
  17. `(2024)` ten Cate, Comer — *Craig Interpolation for Decidable First-Order Fragments* (`10.1007/978-3-031-57231-9_7`, Springer `503`; *LMCS* 2025 `arXiv:2310.08689v6` **scanned in G2**)
  18. `(2019)` Franconi, Kerhet — *Effective Query Answering with Ontologies and DBoxes* (`10.1007/978-3-030-22102-7_14`, no OA)
  19. `(2024)` Heuer, Wernhard — *Synthesizing Strongly Equivalent Logic Programs: Beth Definability for ASP* (`10.1007/978-3-031-63498-7_11`, `arXiv:2402.07696`, **scanned in G2**)
  20. `(2016)` Kuznets — *Proving Craig and Lyndon Interpolation Using Labelled Sequent Calculi* (`10.1007/978-3-319-48758-8_21`, `arXiv:1601.05656`, **scanned in G2**)
  21. `(2016)` Geleta, Payne, Tamma — *An Investigation of Definability in Ontology Alignment* (`10.1007/978-3-319-49004-5_17`; Liverpool OA URL timed out `HTTP=0`)
  22. `(2023)` Artale, Jung, Mazzullo, Ozaki, Wolter — *Living without Beth and Craig: Definitions and Interpolants in Description and Modal Logics with Nominals and Role Inclusions* (*ACM TOCL* `10.1145/3597301`, `arXiv:2007.02736v5`, `81` pp.; **re-scanned & visually verified p. 46 in G2**)
  23. `(2020)` Bárcenas et al. — *A Note on Constructive Interpolation for the Multi-Modal Logic K* (`10.1016/j.entcs.2020.10.002`; ScienceDirect `HTTP 403` -> stopped)

## 3. Mandatory 12 Registries + Local Snapshots

| Source | Status | Exact Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | OK | `0` lines across `0/843` files (`1.09s`) |
| `tools/isitsolved_watch.py query --no-fail` | OK | `jair.4057`: `{}`; `ALCH`: `{}`; `ten Cate`: `16` unrelated hits; `Beth definability`: `1` unrelated (`IIS-C-5772` *Bethe-Permanent*); `role conjunction`: `5` unrelated |
| `watch/snapshots/watch-2/palomar_175.xml` | OK | `0` hits |
| `https://mathdiscoveries.org/sitemap.xml` | `HTTP 200` | `552` URLs, `0` hits |
| `HAL` (`api.archives-ouvertes.fr`) | `HTTP 200` | `doi`: `0`; `title`: `0`; `alch_beth`: `0`; `alch_int`: `0` |
| `Zenodo` | `HTTP 200` | `doi`: `0`; `alch`: `2,089` (broad keyword noise; top 4 unrelated medical/pathology) |
| `Figshare` (`POST`) | `HTTP 200` | `doi`: `2` (unrelated coin hoard / dehazing); `title`: `0`; `alch`: `10` (unrelated chemistry/number-theory noise) |
| `DataCite` (`state=findable,registered,draft`) | `HTTP 200` | `doi`: `3` (`LIPIcs.LICS.2026.60` scanned in G1, **`LIPIcs.LICS.2026.26`** scanned in G2, `OASIcs.RW.2024/2025.6` `404`); `alch`: `0` |
| `hexagonmath.org/api/v1/works` | `HTTP 200` | `doi`: `0`; `beth`: `0`; `alch`: `1` (Riemann surfaces); `tencate`: `2` (WZW tensor categories / Grothendieck rings) |
| `lefttosolve.com/api/problems` | `HTTP 200` | `doi`: `13` (fuzzy `4057` prefix + unrelated `sroiq-cq-entailment`); `beth`: `2` (GL / Lindström); `alch`: `4` (unrelated) |
| `arXiv API` | `HTTP 200` | `alch_beth`: `2` (`2507.15689`, `2007.02736`); `role_conj`: `0`; `role_inter`: `0`; `tencate`: `2` (`2005.06299`, `1309.2069`); `jltw`: `5` (`2404.15840`, `2303.04598`, `2202.07186`, `2007.02736`, `2005.06299`); `ti:"Craig Interpolation for Decidable First-Order Fragments"`: `1` (`2310.08689v6`). **All scanned in G2!** |
| `GitHub Issues` | `HTTP 200` | `ids`: `0`; `alch`: `1` (`wrye-bash/wrye-bash/issues/647`, unrelated) |
| `formal-math-studies-catalog-2026-12-26.json` | OK | `148` studies, `1` unrelated hit (`nonchalant-squarefree-termination`) |
| `watch/WATCHLIST.md` | OK | `0` hits |

*(Note: `1337` covered via `watch-2` Sweep 175 `#4671`.)*

## 4. Web Searches (`search_web`, `26` Targeted Queries)

Checked DL interpolation / Beth definability / role conjunction / forgetting / modal intersection literature thoroughly across `26` queries covering: `ALCH(∩)`/`ALCH⊓`/`ALCHb`/`ALCHr`, safe Boolean roles, role intersection, Jung–Lutz–Toman–Wolter, Artale–Jung–Mazzullo–Ozaki–Wolter (`Living without Beth and Craig`), Jung–Koopmann–Knorr (`Interpolation in Knowledge Representation`), Fortin–Konev–Wolter, Kurucz–Wolter–Zakharyaschev, ten Cate–Comer (FoSSaCS 2024 / LMCS 2025), ten Cate–Franconi–Seylan (2013), Seylan–Franconi–de Bruijn, Toman–Weddell, Koopmann–Schmidt (LPAR 2013 / IJCAI 2015 forgetting in `ALCH` and `ALCOIH^μ_+`), Baader–De Bortoli (2024), Jimborean, Benedikt–ten Cate, `ceur-ws.org`/`ijcai.org`/`aaai.org`/`kr.org`, and exact Open Problem phrase matching. **Zero** published proofs found settling whether $\mathcal{ALCH}(\cap)$ has BP. *(Note: Koopmann & Schmidt require fixpoints `μ` plus universal role for exact uniform interpolation/forgetting, not BP for $\mathcal{ALCH}(\cap)$.)*

## 5. Full-Text `PDFKit` Scans (`15` Additional Distinct Non-VoR OA PDFs + `2` Re-Scans)

Keyword regexes:
`role_conj` = `role\s+conjunct|conjunct\w*\s+role|role\s+intersect|intersect\w*\s+of\s+roles|alch\s*[\(\[]?\s*[∩⊓]|alchb\b|role\s+boolean|safe\s+boolean`;
`alch` = `\balch[iofqb]?\b`;
`tcs13` = `franconi|seylan|jair\.?4057|4057|beth\s+definability\s+in\s+expressive`.

| PDF | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Hits (`rc`/`alch`/`tcs13`) | Assessment |
|---|---:|---:|---:|---:|---|---|---|
| `arx_1309_2069.pdf` | 46 | 607,302 | 150,860 | 146,774 | `beaa3de003cbffeffa1234fbce0f7e0c2977da434203c987f5aa8b226f57a21b` | `0/0/0` | ten Cate–Segoufin (*LMCS* 2013) unary negation; unrelated |
| `arx_1601_05656.pdf` | 11 | 417,165 | 62,450 | 59,878 | `e01579a618ad2c0b8d94047c13dfbb356c42d9668152eca072b64837e41c55e0` | `0/0/0` | Kuznets (2016) labelled sequent calculi; unrelated |
| `arx_1705_04712.pdf` | 41 | 427,435 | 147,208 | 142,486 | `80c145e015dd1732ebceecf1f99bc99dfda21f69300cc75dee29741725a16bf1` | `0/0/3` | Ponomaryov–Soutchanski (2017) action theories; bib ref only |
| `arx_2005_06299.pdf` | 39 | 463,347 | 131,114 | 128,283 | `68ba7195cde2b824cb70b37ff2fe8e72ad2e7401fc623f645274dd0ce0c695d0` | `0/0/2` | Bárány–Benedikt–ten Cate (2020) GNFO model theory; cites IJCAI 2011 only |
| `arx_2007_01597.pdf` | 20 | 390,487 | 108,999 | 103,129 | `a208e921f3676582845a3f11b028494b415fe0757bc2bcb63d34f4a567a0a43f` | `0/0/4` | Jung–Wolter (*LICS* 2021) GF & $\mathrm{FO}^2$; bib ref only |
| `arx_2202_07186.pdf` | 24 | 398,232 | 123,311 | 117,340 | `504f54ccb17f797fb3f4e14453d03cf3d310fc3a94b6e791c04855b7a55b2ecd` | `0/2/30` | Fortin–Konev–Wolter (2022) $\mathcal{EL}$ extensions; contrasts $\mathcal{ALCH}$ lacking CIP/PBDP only |
| `arx_2209_08299.pdf` | 27 | 831,038 | 146,485 | 118,367 | `0b34178bd7dce41ffdec84c3d16b362aaafc15c6183d3c91ebd3e8cab62afa14` | `0/0/4` | Benedikt–Pradic–Wernhard (2022) nested relational queries; bib ref only |
| `arx_2303_04598.pdf` | 51 | 826,306 | 152,518 | 143,218 | `dae9b18f3a6eceb29a89b091ab3630a98c54b1bd4b8e9c4e408cc6dafeb5763e` | `0/0/2` | *LMCS* 2025 finite interpolants/definitions; bib ref only |
| `arx_2307_08843.pdf` | 33 | 452,458 | 94,471 | 90,348 | `500db43256bde82c651817c62bb6342ed5aa737c01a35e41311ba2bd651b5fdc` | `0/0/3` | Peuter–Sofronie-Stokkermans–Thunert (2023) $\mathcal{EL}/\mathcal{EL}^+$; bib ref only |
| `arx_2310_08689.pdf` | 23 | 741,647 | 73,255 | 71,230 | `d8d8017ea1d7a13f7eafdaa88f7c1936ec4b0a7bdd47d45861c70dfdd5d0a634` | `0/0/4` | ten Cate–Comer (*FoSSaCS* 2024 / *LMCS* 2025) decidable FO fragments; bib ref only |
| `arx_2402_07696.pdf` | 22 | 775,455 | 63,150 | 61,520 | `db4deb08877ae83538c25e8c91b27dc45767623786afc66fef6ff883778b0d40` | `0/0/4` | Heuer–Wernhard (2024) ASP Beth definability; bib ref only |
| `arx_2404_15840.pdf` | 20 | 344,294 | 95,056 | 88,913 | `b018ff049ce80fbdf95bfa1aab6a9e3c353207bb7de1beae09fbc9acef3d2579` | `1/1/10` | Lyon–Karge (2024) $\mathcal{RIQ}$ sequent interpolation; `rc=1` lists *"intersections of roles"* as **future work** |
| `arx_2507_15689.pdf` | 14 | 752,777 | 47,212 | 39,968 | `cd0187b00461a14db7be12f148e49f59d787a1a9970319f0ff94b51ecceb6864` | `0/0/3` | Jung–Kołodziejski–Wolter (DL 2025; arXiv version of G1 `CEUR-WS 4091 paper22`); bib ref only |
| `arx_2508_12805.pdf` | 39 | 508,014 | 120,137 | 117,075 | `f8744a96f026c6820e338ed0fa01582d74b400dc22ccb6b16abbcb0c1cfc5aa7` | `0/0/0` | Kurucz–Wolter–Zakharyaschev (Dec 2025) separating languages; unrelated |
| `lipics_lics26_26.pdf` | 26 | 1,173,855 | 84,598 | 81,227 | `c360c254442b630b9b34cb4575199b52f448c1fdac2eb61ea376decd3676166d` | `0/0/4` | ten Cate–Kuijer–Wolter (*LICS* 2026) size of interpolants in modal logics; bib ref only |
| **G2 Total (`15` PDFs)** | **436** | **9,109,812** | **1,600,824** | **1,509,756** | — | — | **0 hits resolving $\mathcal{ALCH}(\cap)$ BP** |

*(Note: `arx_2507_15689.pdf` is the arXiv version of `scout-3`'s `CEUR-WS Vol. 4091 paper22`; strictly net-new works beyond G1 = `14` PDFs / `422` pp. / `8,357,035` pdf B.)*

**Additional G2 re-scans of `2` key G1 surveys (exact context verified):**
- `arx_2512_08833.pdf` (`50` pp., `1,012,191` pdf B, SHA `3374c666…d627`, Jung–Koopmann–Knorr Dec 2025): `role_conj=0`, `alch=5`, `tcs13=10`; Thm. 22 / Cor. 31 state $\mathcal{ALCH}$ lacks CIP/PBDP (cites `[127]` = `jair.4057`), no $\mathcal{ALCH}(\cap)$ BP theorem.
- `arx_2007_02736.pdf` (`81` pp., `765,349` pdf B, SHA `e8efa7f2…f189`, Artale–Jung–Mazzullo–Ozaki–Wolter *ACM TOCL* 2023): **visually inspected p. 46 (`page_image`, `medium`)** — confirmed `PDFKit`'s `ALCH⊓(±)` is actually $\mathcal{ALCH}^u(\Sigma)$ (universal role $u$ rendered as `⊓` and $\Sigma$ as `±`). Example 9 (p. 16) uses $r_1 \cap r_2$ only to illustrate why $\mathcal{ALCH}$ lacks PBDP; no theorem settling $\mathcal{ALCH}(\cap)$ BP.

## 6. Disclosed Residuals

- `OpenAlex cites:W195752099`, `CrossRef`, and `Semantic Scholar` (title search) returned `HTTP 429` -> stopped immediately without retry (`S2` DOI was `404` in G1).
- `zbMATH` query `"ALCH" "role conjunction"` returned `HTTP 404`.
- `sp_tencate_comer24` (`10.1007/978-3-031-57231-9_7`) returned `HTTP 503` (covered via *LMCS* 2025 `arXiv:2310.08689v6`); `oasics_rw25_6` (`10.4230/oasics.rw.2024/2025.6`) returned `HTTP 404`; `liv_owled16` & `liv_ekaw16` timed out (`HTTP=0`); `entcs20` (`10.1016/j.entcs.2020.10.002`) returned `HTTP 403` -> stopped.
- `7` closed-access `OCv2` items not full-text scanned: `#2` Franconi–Abgrall (2025), `#7` Afshari et al. (2021), `#8` Calvanese–Franconi (2017), `#10` Ponomaryov–Yakovenko (2018), `#12` Baader–De Bortoli (2024, concrete domains), `#16` Toluhi–Schmidt–Parsia (2022), `#18` Franconi–Kerhet (2019).
- Unenumerated tail of `OA` `cited_by_count=67` beyond `OCv2 23/23` + `DataCite` + `arXiv` (`OA cites:` `429`).
- Broad-keyword uninspected tails on `Zenodo` (`alch`: `2,089`), `Figshare` (`alch`: `10`), and `lefttosolve.com` (`doi`: `13`).
- Anti-bot/paywalled/skipped sources per charter: `DBLP` (Anubis PoW), `ECCC` (maintenance), `hal.science` web UI (Anubis PoW; `api.archives-ouvertes.fr` used), `MathSciNet`, `Google Scholar`, paywalled venues.
- `watch-1` is **excluded from Gate 3** on `ten-cate-jair4057-alch-conj-bp`.
