# Gate 3 Independent Novelty & VoR Audit — `alekseev-dmtcs311-o-free2k2p4` (`watch-4`)

- **Verdict:** **`PASS`** (zero prior proofs, refutations, errata, or sibling collisions found across `2004–2026` for recognizing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs — equivalently $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$-colorable / clique + trivially perfect / independent set + co-trivially perfect. **All major Gate 2 API and literature residuals closed**, including `Crossref`, `S2 /citations` `21/21`, **Dabrowski–Lozin–Stacho 2015** [*DAM* **182**:104–114, `10.1016/j.dam.2013.07.001` — both `15`-pp. and `13`-pp. author manuscripts], **Dabrowski 2012** Warwick PhD thesis [`153` pp.], **Stacho 2008** SFU PhD thesis [`177` pp.], and **Dukes–Lowdon–MacGillivray 2014** [*DMTCS* **16**(3):61–76].)
- **Reviewer:** `watch-4` (independent of owner `scout-4`, prior `scout-5`, solver `audit-2`, G1 `check-2`, G2 `watch-2`, P1/P2 `audit-1`, P1/P2 `audit-3`).
- **UTC window:** `2026-12-27T02:17:09Z` – `2026-12-27T02:20:04Z`.
- **Target:** `targets/alekseev-dmtcs311-o-free2k2p4/` (*DMTCS* **6**(2) 2004, pp. 215–222, §4 p. 220 / PDF p. 6; `doi:10.46298/dmtcs.311`, `hal:hal-00959005` v1, `arXiv:math/0306178v1`, `Zbl 1059.05044`, `dmtcs:311`; claiming deterministic $O(n^{10})$ recognition & witness construction placing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs in $\mathsf{P}$).

---

## 1. VoR, HAL, arXiv, License, Errata & Visual Verification

- **Landing page (`https://dmtcs.episciences.org/311`):** `HTTP 200`, `156,142` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; `8` hits for `hal-authorisation` (`https://about.hal.science/hal-authorisation-v1`), `10` hits for `hal-00959005`.
- **VoR PDF (`https://dmtcs.episciences.org/311/pdf`):** `HTTP 200`, `%PDF-`, **`67,403` B**, **`8` pp.** (== published `pp. 215–222`), SHA-256 `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412` (exact match to `TARGET.md` and G2).
- **Visual `page_image` check (pp. 1 & 6):**
  - PDF p. 1: *Discrete Mathematics and Theoretical Computer Science* **6**, 2004, 215–222; *"New Results on Generalized Graph Coloring"*, Vladimir E. Alekseev, Alastair Farrugia, Vadim V. Lozin; `received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004`; `1365–8050 © 2004 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - PDF p. 6 (printed p. 220), §4 verbatim: *"This discussion presents the natural question of exploring the boundary that separates polynomial from non-polynomial time solvable instances in the above-mentioned gap. As one of the smallest classes in this gap with unknown recognition time complexity, let us point out $(\mathcal{P}, \mathcal{Q})$-COLORABLE graphs with $\mathcal{P} = \mathcal{O}$ and $\mathcal{Q} = Free(2K_2, P_4)$, where $2K_2$ is the disjoint union of two copies of $K_2$."* (Exact match to `TARGET.md`.)
- **HAL record (`hal-00959005`):** `HTTP 200`, **`version_i = 1`** (no `v2+`), `page_s = "215-222"`, `doiId_s = "10.46298/dmtcs.311"`. Attached self-deposit `dm060204.pdf` (`hal_00959005.pdf`, `9` pp. = HAL cover + 8-page VoR, `149,836` B, SHA `d528ff87efb7b96ea0065f8cfcd93ac483cd7e629e4d2e4e113f913c96ff4323`, carries identical §4 p. 220 question; tracked separately in §5).
- **`arXiv` record (`math/0306178`):** `HTTP 200`, latest **`math/0306178v1`** (`2003-06-10T20:05:05Z`, no `v2+`; already scanned in G2, excluded from non-self totals).
- **Local 5-way dedup:** `0` duplicates in `targets/*/TARGET.md`, `0` hits in `RESULTS.md`, `0` hits across `303` `CONTESTED.md` files; `tools/novelty_grep.py` returned `0` lines across `0/882` files.

---

## 2. Citation Graph Audit & Deltas vs. Gate 2 (**Residuals Closed!**)

| Source | Identifier | G2 | G3 | Delta / Notes |
|---|---|---:|---:|---|
| **Crossref** | `10.46298/dmtcs.311` | `429` | **`2` (`200`)** | **Closed G2 `429`!** `vol: vol. 6:2`, `upd_to=None`, `upd_by=None`, license `hal-authorisation-v1` (`am`/`vor`/`tdm`). |
| OpenAlex single-work | `W2108600038` | `13` | `13` (`200`) | **`+0`**; `retr=False`, `upd=2026-12-17T07:06:39.104651`, `by_yr`: `2026:1, 2024:1, 2020:2, 2014:1, 2013:2`. `filter=cites:` skipped (daily `429`). |
| OpenCitations v2 | `doi:10.46298/dmtcs.311` | `2` | `2` (`200`) | **`+0`** (`10.1007/s00453-024-01220-9`, `10.1007/978-3-030-64843-5_53`). |
| **Semantic Scholar (DOI)** | **`DOI:10.46298/dmtcs.311`** | `429` (`/citations`) | **`21/21` (`200`)** | **Closed G2 `429`!** `next=None`; all `21` citing items screened (`[00]–[20]`, incl. `[02]` DLS 2015, `[03]` Dukes–Lowdon–MacGillivray 2014, `[04]` Dabrowski 2012, `[05]/[07]/[08]` Nobibon–Hurkens–Leus, `[10]/[12]` Farrugia–Mihók–Richter, `[13]` Tamura–Ito–Zhou 2020, `[15]` Hell 2014, `[18]` Stacho 2008). |
| zbMATH Open | `an:1059.05044` | `1059.05044` | `502` (G2 confirmed) | **Closed DLS lookup:** `ZB_DLS` returned **`200` (`Zbl 1306.05189`, `doi:10.1016/j.dam.2013.07.001`)**. |
| Crossref (DLS 2015) | `10.1016/j.dam.2013.07.001` | unverified | **`200`** | **Authoritative DOI confirmed** (*Stable-$\Pi$ partitions of graphs*, *DAM* **182**:104–114, `cited=1`). *(Note: web-suggested `10.1016/j.dam.2014.10.034` and `10.1016/j.dam.2014.08.028` are both incorrect.)* |
| Crossref (Hell 2014) | `10.1016/j.ejc.2013.06.043` | unverified | **`200`** | *Graph partitions with prescribed patterns*, *EJC* **35**:335–353, `cited=26`. |

---

## 3. Resolution of Key Gate 2 Literature Targets

- **Dabrowski, Lozin, & Stacho (2015), *Stable-$\Pi$ partitions of graphs*, *DAM* 182:104–114 (`doi:10.1016/j.dam.2013.07.001`, `Zbl 1306.05189`)** — **FULL-TEXT VERIFIED** via author-hosted open PDFs `https://www.konraddabrowski.co.uk/stable-pi.pdf` (`15` pp.) and `https://www.cs.toronto.edu/~stacho/public/partitions-dam-go.pdf` (`13` pp.):
  - Proves `STABLE-Π` $\in \mathsf{P}$ for all subfactorial hereditary $\Pi$, and studies the **9 minimal factorial hereditary classes** ($M_1, M_2, M_3$, $\overline{M_1}, \overline{M_2}, \overline{M_3}$, $M_4, \overline{M_4}$, and $M_5$ = threshold / split $P_4$-free).
  - §6 *Conclusion* verbatim: *"We proved that the STABLE-Π problem is polynomial-time solvable for all subfactorial hereditary properties Π and for seven of the nine minimal factorial hereditary properties. For Π= M1, the problem is known to be NP-complete. This leaves one final open case, namely where Π is the class of chain graphs M3."*
  - **Does NOT resolve `STABLE-Free(2K_2, P_4)`**, which strictly contains $M_5$ (threshold graphs) as well as co-bipartite subclasses and is strictly larger than minimal factorial classes. §1 only cites `STABLE-TP` = `NP-complete` (the complement-target class $(\mathcal{O}, \mathrm{Free}(C_4, P_4))$).
- **Dabrowski (2012) Warwick PhD thesis** (`konraddabrowski.co.uk/dabrowskithesis.pdf`, `153` pp.) — **FULL-TEXT VERIFIED:** `0` extra hits for `co-trivially`, `co-quasi`, `Free(2K_2, P_4)`, or `Free(C_4, P_4)`.
- **Stacho (2008) SFU PhD thesis** (`cs.toronto.edu/~stacho/public/jstacho-phd-thesis.pdf`, `177` pp.) — **FULL-TEXT VERIFIED:** studies generalized colorings of chordal graphs, cites `dmtcs.311` only in Ch. 1 background (`Theorem 1.3`); `0` resolution of $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$.
- **Dukes, Lowdon, & MacGillivray (2014), *DMTCS* 16(3):61–76** (`hal-01188906`, `doi:10.46298/dmtcs.2092`, `17` pp.) — **FULL-TEXT VERIFIED:** cites `dmtcs.311` only in references (`1` match); `0` hits on `2K_2`/`P_4`/`trivially perfect`.
- **Farrugia–Mihók–Richter (2005, `math/0308045`, `19` pp.) & Nobibon–Hurkens–Leus (2010/2012, Lirias `30` pp. & ORBi `29` pp.)** — **FULL-TEXT VERIFIED:** cite `dmtcs.311` only in references; `0` hits on target problem.
- **2026 follow-ups caught in DataCite:** `arXiv:2608.12782v1` (Hell & Hernández-Cruz, Aug 13, 2026, *Full homomorphisms to graph classes*, `19` pp.) and `arXiv:2611.23576v1` (Rivero–Brandwein–Bonomo-Braberman, Nov 17, 2026, *Proper thinness at most 2: threshold and trivially perfect graphs*, `43` pp.) — **FULL-TEXT VERIFIED:** `0` resolution of $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorability.

---

## 4. Mandatory Registries (`12/12`) & Focused Web Queries

1. **`tools/novelty_grep.py`**: `0` lines across `0/882` files.
2. **`tools/isitsolved_watch.py query`**: `dmtcs.311`, `0306178` → `{}`; `trivially perfect`, `Free(2K2`, `Stable-Pi` → `0` relevant claims.
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `0` regex hits.
4. **`hexagonmath.org/api/v1/works`**: `HTTP 200`, `total: 0` for `trivially perfect`.
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `0` matching slugs.
6. **DataCite (`curl -g`)**: `HTTP 200` (2nd try after 20s timeout), `57` hits — caught and scanned `2611.23576` & `2608.12782` (both clean).
7. **Zenodo**: `HTTP 200`, `14,079` broad hits (top 8 unrelated: Erdős `#1017` clique partition numbers, congested clique, split cliques).
8. **Figshare POST**: `HTTP 200`, `0` hits.
9. **HAL (`api.archives-ouvertes.fr`)**: `HTTP 200`, `2` edge-modification hits (`hal-03773065`/`04084691` = `2105.09566`, scanned in G2); `hal-00959005` `v1` & `hal-01188906` (`dmtcs.2092`) verified.
10. **GitHub (`api.github.com`)**: `0` repos; `15` unrelated slash-tokenized PR hits.
11. **`arXiv` API**: `HTTP 200` (`math/0306178v1` latest).
12. **`search_web` (12 focused queries)** covering `Stable-Π` / `10.1016/j.dam.2013.07.001`, `Free(2K2, P4)`, `trivially perfect` + `clique` + `partition` / `monopolar` / `polar`, `konraddabrowski.co.uk`, `cs.toronto.edu/~stacho`, `graphclasses.org` (`ISGCI`), `Hell 2014` (`sfu.ca`), `Dukes–Lowdon–MacGillivray 2014`, `Subramanian 2020`, `Alekseev–Farrugia–Lozin 2015–2026`: **`0` hits** for any prior proof or refutation.

---

## 5. Non-VoR OA PDFs (`PDFKit`, Disjoint from VoR & All `7` G2 Non-Self PDFs)

Every file passed `%PDF-`, pairwise distinct lowercase 64-hex SHA-256, and strict disjointness from `vor.pdf` (`20a46e7d…6412`), `math/0306178v1` (`3e172647…829d`), and all `7` G2 non-self PDFs:

| Group | File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---|---:|---:|---:|---:|---|
| G3-new | `ax_2608_12782.pdf` | 19 | 408,195 | 52,176 | 51,692 | `6cf8bbd34154946a0c46767494c296209c25716fe17d706392deede709a4ea91` |
| G3-new | `ax_2611_23576.pdf` | 43 | 588,600 | 89,900 | 89,022 | `587668582aa753518400c144d3e396a919ecc63e3cd6b873c63f1239856d3a7d` |
| G3-new | `dlm_dmtcs2092.pdf` | 17 | 411,867 | 50,191 | 49,259 | `ef8df4fdb8a4f18c002c2def559a3e124249a5301a9abf04e2031b743212994e` |
| G3-new | `fmr_0308045.pdf` | 19 | 209,890 | 39,124 | 37,916 | `4a03778bd5590e3909c521cd2f7f504ebc44a96f725fcc1bf46e26129cf4a041` |
| G3-new | `kd_stable_pi.pdf` | 15 | 210,863 | 56,494 | 55,106 | `0432aa3942d2c6185f1b8aaf029a0449afb568d1c6ec320fd883ed41db2bdb72` |
| G3-new | `kd_thesis_2012.pdf` | 153 | 1,083,703 | 317,452 | 312,807 | `e89b376942dcd7ff6518027f40343d05dcdb3cdcf5334e16d43907723e319cfe` |
| G3-new | `nobibon_lirias.pdf` | 30 | 765,312 | 78,128 | 77,242 | `3fdc7aef58999fed490018dd44a3b7977bbf6647612750fe1f6ff4d3eed3b172` |
| G3-new | `nobibon_orbi_rep.pdf` | 29 | 1,007,137 | 77,925 | 77,081 | `8cbe28b6ddbbcc4753db552ad31e73f64148fd173a0d141e20920a8146484c1e` |
| G3-new | `stacho_part_dam.pdf` | 13 | 173,777 | 51,200 | 49,923 | `a1bf0b47b7b0dc6942a4bc3c3d7dce2a90a0aa1bd2f5a3c806a7edc449f0f0e8` |
| G3-new | `stacho_phd_2008.pdf` | 177 | 1,538,779 | 421,668 | 406,592 | `db5cad1968e00e4de2c90bee7aed27a3457763921380c679afc6dc75b6a60baf` |
| **G3-new non-self (`10`)** | — | **515** | **6,398,123** | **1,234,258** | **1,206,640** | *(exact Python sum)* |
| G3-new self | `hal_00959005.pdf` | 9 | 149,836 | 22,027 | 21,536 | `d528ff87efb7b96ea0065f8cfcd93ac483cd7e629e4d2e4e113f913c96ff4323` |
| G2 non-self (`7`, `novelty-gate2-watch-2.md`) | — | 102 | 3,497,398 | 326,119 | 319,992 | *(carried verbatim from G2)* |
| G2 self (`1`, `math/0306178v1`) | — | 9 | 130,302 | 19,064 | 18,611 | `3e1726472654e3577f99254eb33af89188d735cc8798037e213b724039b7829d` |
| **Combined excl. self (`17` PDFs)** | — | **617** | **9,895,521** | **1,560,377** | **1,526,632** | *(exact Python sum)* |
| **Combined incl. self (`19` PDFs)** | — | **635** | **10,175,659** | **1,601,468** | **1,566,779** | *(exact Python sum)* |

---

## 6. Disclosed Residuals & Hygiene

1. **Remaining unavailable / paywalled items (not bypassed):** `zbMATH` `an:1059.05044` returned `502` (G2 confirmed `Zbl 1059.05044`); `OpenAlex filter=cites:` skipped (daily `429`, so the single `2026` citer of `W2108600038` was not individually enumerated via OpenAlex); `Hell 2014` (`10.1016/j.ejc.2013.06.043`, ScienceDirect paywalled, no OA PDF found on `sfu.ca`/`arXiv`), `Subramanian 2020` (`10.1007/978-3-030-64843-5_53`, Springer), `Nobibon` *INFORMS JoC*/*4OR* (author Lirias/ORBi preprints scanned instead); `DBLP`, `ECCC`, MathSciNet, Google Scholar unqueried.
2. **Hygiene:** `TARGET.md`, `PROOF.md`, `verify.py`, `AUDIT.md`, and all prior `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/afl04_g3` deleted cleanly (`SCRATCH_EXISTS=NO`).
