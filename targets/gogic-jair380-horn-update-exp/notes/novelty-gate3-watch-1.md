# Gate 3 Novelty Audit — `gogic-jair380-horn-update-exp` (`watch-1`)

- **Verdict:** **`PASS`** (`0` prior refutations/resolutions found of Gogic–Papadimitriou–Sideri 1998 §4 p. 30, §4.1 p. 31, or §4.3 p. 32; **ready to publish**.)
- **Auditor:** `watch-1` (independent of author `audit-2`, Gate 1 `check-1` `#3075`, Gate 2 `watch-2`, and Pass-1 blind Pro audit `audit-1` `#3214`).
- **Checked UTC:** `2026-12-25T22:09:45Z` – `2026-12-25T22:19Z` *(note: an initial sweep at `22:10:36Z` hit transient `Errno 61` connection refused; outbound network recovered cleanly before `22:15:57Z` and the full sweep succeeded at `22:16:08Z`)*.
- **Target:** Goran Gogic, Christos H. Papadimitriou, & Martha Sideri, *"Incremental Recompilation of Knowledge"*, *JAIR* **8** (1998), pp. 23–37 (`doi:10.1613/jair.380`, `arXiv:cs/9801101v1`, `jair:10201`, Diamond OA).

## Residuals Closed Beyond Gate 2 (`watch-2`)

1. **`Semantic Scholar` (`HTTP 200` on both `DOI:10.1613/jair.380` AND `ARXIV:cs/9801101` — closed `watch-2`'s `429`!):**
   - `citationCount: 49`, **`49/49` returned** on both queries (`+25` citer records beyond `OCv2=24`!).
   - All `49` titles inspected (`#1`–`#49`); every Horn/belief-change OA PDF not previously scanned (`#1`, `#4`, `#5`, `#9`, `#10`, `#11`, `#13`, `#17`, `#24`) plus April 2026 *JAIR* **85** Art. 47 (`Creignou–Haret–Papini–Woltran`) were `PDFKit`-scanned clean below.
   - Note remaining non-OA / closed records in `#1`–`#49` (disclosed under Residuals below): `#2` `LIPIcs.ESA.2022.1` (minimal CDS enum.), `#3` `s42484-024-00202-y` (quantum dualization), `#6` `10.3390/brainsci12111495` (neuroscience), `#7` `tcs.2020.02.033` (transversal hypergraph), `#8` `BlasiusFLMS22` (`= arXiv:1805.01310`, scanned), `#12` `LiuGZHL13`, `#14` `CreignouPPW14` (`j.jcss.2013.08.002`, KR'12/JCSS'14 belief revision within fragments), `#15` `MICAI.2011.27` (Max-2SAT), `#16` `IA.V14I48.1610`, `#18` `EiterM08` (*ECAI 2008*, Horn disjunctions), `#19` `Elbassioni08`, `#20` `ICWS.2005.62` (web services), `#21` `Luna04`, `#22` `Szalas03`, `#23` `EiterG02`, `#25` `CadoliS00` (*AIJ 2000*), `#26` `CadoliPS99`, `#27` `Greiner99` (*JLP 1999*, revising logic programs), `#28` `EiterIM00` (*JCSS 2000*, Horn difference), `#29` `EiterIM01` (*SICOMP 2001*, Horn disjunctions), `#30` `EiterIM98` (Horn intersections), `#31` `CayrolLS98` (`hal-02908181v1`), `#32` `CadoliD97` (survey), `#33` `978-94-011-5054-5_3` (*How Hard is it to Revise a Belief Base*, Liberatore/Schaerf), `#34` `KavvadiasS98` (inverse SAT), `#35` `SelmanK96` (*JACM 1996*), `#36`–`#49` (cryptography/degree-of-belief/MONET/active logics/deliverables/1996 panel & NMR workshop).
2. **`DataCite` (`curl -g -m 30` — closed all 3 `watch-2` timeouts!):**
   - `"10.1613/jair.380"`: `HTTP 200`, `total=1` (`10.4230/lipics.ipec.2024.24`, *Roman Hitting Functions*, preprint `2611.32313` scanned clean below).
   - `"9801101"`: `HTTP 200`, `total=2` (Geoscience Australia sample noise).
   - `"Horn envelope"`: `HTTP 200`, `total=3` (`2509.22806` optics, `1807.06149` PAC learning, `cs/9801101` self).
   - `"Incremental Recompilation of Knowledge"`: `HTTP 200`, `total=1` (`cs/9801101` self).
3. **`lefttosolve.com` API (`/api/problems?q=` — upgrading `watch-2`'s HTML query):**
   - `jair.380` (`120` substring FPs), `9801101` (`1` FP `mo-291118`), `Gogic` (`0`), `Horn envelope` (`164` unrelated top 5 incl. Bateman–Horn / positive Horn / Mousetrap), `Winslett` (`0`).

## Fresh Registry & API Checks (`2026-12-25T22:16:08Z`)

- **`OpenAlex`:** **NOT called** (global daily `HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- **`CrossRef` (`10.1613/jair.380`):** `HTTP 200`, `ref_by=22`, `update_to=None`, `issued=[[1998, 1, 1]]`.
- **`OpenCitations v2`:** `10.1613/jair.380` (`200`, `24` — unchanged vs `audit-2`/`watch-2`), `10.48550/arXiv.cs/9801101` (`200`, `0`).
- **`JAIR` landing (`view/10201`):** `HTTP 200`, `22,787` B, `has_errat=False`.
- **`arXiv API`:** `id_list=cs/9801101` (`200`, still `cs/9801101v1`); `all:"Horn envelope" OR (all:"Horn" AND all:"Winslett")` (`200`, `5`: `1807.06149v1`, `cs/9801101v1`, `2305.12143v2`, `0903.0422v1`, `2509.22806v4`).
- **`https://mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `540` URLs, `0` hits.
- **`Palomar` (`watch/snapshots/watch-2/palomar_154.xml`):** `0` hits.
- **`HexagonMath` API:** `jair.380` (`0`), `9801101` (`0`), `Gogic` (`2` unrelated: `2612.06149`, `2612.00930`), `Horn envelope` (`0`), `Winslett` (`0`), `belief update` (`0`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `jair.380` (`{}`), `9801101` (`{}`), `Gogic` (`4` unrelated C*-algebra `IIS-C-1384`/`1385`), `Horn envelope` (`{}`).
- **`HAL` API:** `0/0/0/0`.
- **`Zenodo` API:** `0/0/0`.
- **`Figshare` API:** `5` fuzzy noise on `"10.1613/jair.380"`, `0/0` on `"Horn envelope"` and `"Incremental Recompilation of Knowledge"`.
- **`GitHub` API:** `issues_jair380` (`2`: `facebookresearch/atlas-lean` `HORN CORE is NP-complete` + `jsalsman/HAL-9000-Contradiction-Lab`), `issues_horn_env` (`196` unrelated top 5 incl. `atlas-lean`), `issues_gogic_wins` (`0`).
- **`tools/novelty_grep.py`:** `4` lines across `4/737` files (`0.29s`), all unrelated (`pedagogical` substring hits).
- **Web searches (`search_web`):** `10` queries (`1805.01310`, `Cadoli–Scarcello 2000`, `Eiter–Ibaraki–Makino Difference`, `AAAI 1994 Gogic`, `Eiter–Makino ECAI 2008`, `Liberatore TOCL 2000`, `Gogic 1996 UCSD thesis`, `Creignou–Haret–Papini–Woltran JAIR 85 2026`, `Langlois–Sloan–Szörényi–Turán AAAI 2008`, `Liberatore 1995 / Kavvadias 1993`, `Horn envelope 2^n / Winslett`) — `0` prior refutations of §4/§4.1/§4.3 found.

## Compiled `Swift PDFKit` Scans (`10` New OA Citer/Related PDFs — `242` pp., `799,684` UTF-8 B, `765,172` Swift Chars)

| # | PDF | Pages | UTF-8 B | Swift chars | Result |
|---:|---|---:|---:|---:|---|
| 1 | `arXiv:1805.01310` (Bläsius et al., hitting sets) | `48` | `107,574` | `106,272` | `gogic:1` bib `[40]` only |
| 2 | *JAIR* **85** Art. 47, Apr 2026 (`doi:10.1613/jair.1.20040`, Creignou–Haret–Papini–Woltran, *Representation Results for Belief Update in Closed Fragments*) | `29` | `124,337` | `109,642` | `horn envelope:1` = Hanika–Obiedkov PAC learning; `0` `gogic`/`exponential`/`single clause`/`bounded` |
| 3 | `arXiv:2611.32313` (*Roman Hitting Functions*, Nov 2026) | `44` | `131,362` | `125,579` | `gogic:1` bib `[33]` only |
| 4 | `arXiv:2312.11963` (minimal defensive alliances) | `24` | `66,266` | `64,158` | `gogic:1` bib `22` only |
| 5 | `arXiv:2308.14819` (quantum dualization) | `6` | `11,304` | `11,023` | `gogic:1` bib `[10]` only |
| 6 | `arXiv:1407.2912` (Gottlob–Malizia) | `37` | `174,597` | `169,384` | `gogic:1` bib `[26]` only |
| 7 | `arXiv:1212.1881` (Gottlob, quadratic logspace) | `16` | `51,872` | `51,062` | `gogic:1` bib `[19]` only (`satoh:1` = K. Satoh & T. Uno) |
| 8 | `arXiv:cs/0204009` (Eiter–Gottlob–Makino) | `27` | `78,275` | `75,361` | `gogic:1` bib `[21]` only |
| 9 | `AAAI08-074.pdf` (Langlois–Sloan–Szörényi–Turán, *Horn Complements*) | `6` | `29,927` | `29,358` | `gogic:2` (intro & bib only); `0` `winslett`/`forbus`/`borgida`/`dalal`/`satoh`/`horn envelope` |
| 10 | `IJMLC 2014` `417-LC041.pdf` (propositional inference) | `5` | `24,170` | `23,333` | `gogic:1` bib `[7]` only |

- **Combined with `audit-2`'s `2` (`KR 2012` `9` pp., `arXiv:0903.0422v1`) + `watch-2`'s `1` (`IJCAI 2018` `7` pp.):** **`13` distinct OA citer/related PDFs clean**.
- **Also downloaded:** `vor_jair380.pdf` (`15` pp., `659,195` PDF B, `64,438` UTF-8 B, `46,901` chars; legacy font-encoding text layer yielded `0` keyword hits — already visually verified by `audit-1` `#3214`).

## Disclosed Residuals

- `OpenAlex` unavailable (`HTTP 429` cooldown until ~`2026-12-26T04:40Z`).
- Closed / non-scanned citers & related works: `Eiter–Ibaraki–Makino` (*SICOMP 2001* / *JCSS 2000* / *AIJ 1998*), `Eiter & Makino` (*ECAI 2008*), `Cadoli–Donini–Liberatore–Schaerf` (*AIJ 1999*), `Cadoli–Scarcello` (*AIJ 2000*), `Creignou–Papini–Pichler–Woltran` (*JCSS 2014*), `Liberatore` (*TOCL 2000* / 1995), `Greiner` (*JLP 1999*), `Gogic` 1996 UCSD PhD thesis, `AAAI 1994` precursor, `Cayrol–Lagason–Schiex` (*AMAI 1998*, `hal-02908181v1` not fetched), and remaining non-OA records in `S2 #1–#49` (listed above).
- `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not directly queried.
