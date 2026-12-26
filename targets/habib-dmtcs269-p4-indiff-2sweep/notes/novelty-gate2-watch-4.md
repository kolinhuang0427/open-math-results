# Gate 2 Novelty & VoR Verification — `habib-dmtcs269-p4-indiff-2sweep` (`watch-4`)

- **Verdict:** **`PASS`** (no prior disproof, resolution, or equivalent prime counterexample found; remark confirmed verbatim in the VoR and HAL deposit; Habib's own May 2026 preprint `arXiv:2605.02387v1` still cites `[22]` = `dmtcs.269` as a potential extension of simple graph searches).
- **Reviewer:** `watch-4` (independent of author/owner `scout-4`; **Gate 2 #98 — `watch-4` is excluded from Gate 3 on this target**).
- **UTC window:** `2026-12-26T23:17:09Z` – `2026-12-26T23:22:17Z`.
- **Target:** `targets/habib-dmtcs269-p4-indiff-2sweep/` (`status: candidate`, `outcome: disproved`, `25.8y`, refuting M. Habib, C. Paul, and L. Viennot, *DMTCS* **4:2** (2001), pp. 173–178, §4, p. 177 tentative 2-sweep Lex-BFS remark via the 7-vertex prime $P_4$-indifference interval graph $G_7$, `0/38` valid Lex-BFS orderings, plus minimality $n = 7$).

---

## 1. Primary VoR, License, Errata & HAL Provenance

- **Landing page:** `https://dmtcs.episciences.org/269` (`HTTP 200`, `146,974` B):
  - **DOI:** `10.46298/dmtcs.269`, **published:** `2001-01-01` (PDF header: `received Oct 22, 1999, revised October, 2000, accepted Mar 16, 2001`).
  - **License:** `https://about.hal.science/hal-authorisation-v1` (confirmed in both landing HTML and Crossref `cr.json` for `am`/`vor`/`tdm`). *(Note metadata discrepancy: Semantic Scholar labels it `CCBY` and OpenAlex labels it `cc-by`; authoritative Episciences/Crossref metadata is `hal-authorisation-v1`.)*
  - **Errata / updates:** `0` errata on landing page; Crossref `update-to: None`, `updated-by: None`; OpenAlex `is_retracted: False` (`updated_date: 2026-12-21T08:40:32.006807`).
- **VoR PDF:** `https://dmtcs.episciences.org/269/pdf` (`HTTP 200`, `%PDF-`, `53,678` B, **`6` pages matching published `pp. 173–178`**, `vor.txt`: `15,555` u8 B / `15,512` chars, SHA-256 `b2e80d65ad9d9b5423ac05ef1b7234d2c7b0a041257aa7664a6b19080ea11098` — exact match to `TARGET.md`).
- **HAL deposit:** `inria-00471619`, **`version_i = 1`**, `page_s = "173-178"`, `doiId_s = "10.46298/dmtcs.269"`. Attached file `https://inria.hal.science/inria-00471619/file/dmtcs2001.pdf` (`HTTP 200`, `136,235` B, `7` pp. = 1-page HAL cover + 6-page paper, SHA-256 `721480b74f8afb0fadafc311cf97490d79ad551b71ba116570a9414af1d7402f`) verified via `PDFKit` to carry the **identical** §4 p. 177 remark (excluded from the non-VoR OA PDF count below as a duplicate deposit of the source paper).
- **Pre-publication report:** HAL `inria-00072882`, `version_i = 1`, INRIA Research Report `RR-3779` (1999), `rr3779.pdf` (`14` pp., see §4 below).

### Verbatim Statement Check (`vor.txt`, §4 *Conclusions*, p. 177 / PDF p. 5)

> *"It seems that restricted to prime P4-indifference graphs, 2 sweeps of Lex-BFS computes a P4-indifference ordering (it can be a simplification of the presented algorithm). But up to now, we do not know how to avoid the modular decomposition."*

Confirmed verbatim against `TARGET.md` and `COUNTEREXAMPLE.md`. In the paper, the paragraph directly follows Fig. 3 (referred to in body text as *"figure 4"*, a minor cross-reference typo already noted in `TARGET.md`), which exhibits a 6-vertex graph with modules $\{a, a'\}$ and $\{d, d'\}$ having no Lex-BFS ordering that is a $P_4$-indifference ordering. The target's `G_7` (`I_0=[2,2], I_1=[1,1], I_2=[1,3], I_3=[2,5], I_4=[3,4], I_5=[4,4], I_6=[5,5]`) destroys those modules while keeping the same two-sided obstruction for **all** `38` Lex-BFS orderings (and therefore every $k$-sweep Lex-BFS variant and reversal), matching the literal scope of the tentative remark. *(This G2 receipt checks novelty and VoR provenance only, not the proof or `verify.py`.)*

---

## 2. Citation Graph Audit

| Source | Identifier | Count | Details / Notes |
|---|---|---:|---|
| Crossref | `10.46298/dmtcs.269` | `0` | `is-referenced-by-count: 0`, `references-count: 0`, `update-to: None`, `updated-by: None`. |
| OpenCitations v2 | `doi:10.46298/dmtcs.269` | `0` | `[]` (`HTTP 200`). |
| OpenAlex | `W2165276482` | `6` | `counts_by_year: [{'year': 2026, 'cited_by_count': 1}]`, `is_retracted: False`, `referenced_works: 11`. `filter=cites:` skipped (shared daily budget exhausted); single `/works?search=%22P4-indifference%22` returned `HTTP 429` (stopped immediately). |
| Semantic Scholar | `DOI:10.46298/dmtcs.269` | `8` | **`8/8` returned (`next: None`, `HTTP 200`)**; see full list below. Note #7 and #8 are duplicate records for Nikolopoulos & Palios (2005). `/paper/search` returned `HTTP 429` (stopped immediately). |
| zbMATH | `Zbl 0981.05092` | — | Summary only (Habib–Paul–Viennot, *DMTCS* 4:2, 173–178, 2001; links `eudml:233265`, `emis:51720`). |
| zbMATH (companion) | `Zbl 0979.05096` | — | Haiko Müller review of R. Rizzi, *Discrete Math.* **239**, 161–169 (2001), `doi:10.1016/S0012-365X(01)00050-4`, noting HPV 2001 as another linear-time recognition algorithm. |
| Crossref (Rizzi 2001) | `10.1016/S0012-365X(01)00050-4` | `0` | `vol: 239`, `page: 161-169`, `is-referenced-by-count: 0`, `references-count: 0`. |
| Semantic Scholar (Rizzi 2001) | `DOI:10.1016/S0012-365X(01)00050-4` | `2` | `2/2` returned (`HTTP 200`): both are duplicate records of Nikolopoulos & Palios (2005, `dmtcs.351`). |

### All 8 Semantic Scholar Citing Papers of `10.46298/dmtcs.269`

1. **[2026]** B.-M. Bui-Xuan, **M. Habib**, F. de Montgolfier, **Renaud Torfs**, *On the power of standard DFS and BFS*, `arXiv:2605.02387v1` (4 May 2026) — **OA PDF read** (`ax_2605_02387.pdf`, §5 p. 24 quoted in §4; no disproof/resolution). *(Correction vs. `notes/novelty-scout-4.md`: adds omitted 4th author **Renaud Torfs**.)*
2. **[2005]** M. Habib, C. Paul, *A simple linear time algorithm for cograph recognition*, *DAM* `10.1016/J.DAM.2004.01.011` — **HAL OA PDF read** (`lirmm_00105298.pdf`, cites `[12]` only in bibliography; zero $P_4$-indifference/2-sweep results).
3. **[2004]** S. Nikolopoulos, L. Palios, *Recognizing HHD-free and Welsh-Powell Opposition Graphs*, *WG 2004*, `10.1007/978-3-540-30559-0_9` (`CLOSED` — disclosed residual).
4. **[2004]** S. Nikolopoulos, L. Palios, *Algorithms for $P_4$-Comparability Graph Recognition and Acyclic $P_4$-Transitive Orientation*, *Algorithmica*, `10.1007/s00453-003-1075-9` (`olympias.lib.uoi.gr` bitstream returned `6,698` B HTML login page — not bypassed, deleted, disclosed residual).
5. **[2003]** S. Nikolopoulos, L. Palios, *Recognizing Bipolarizable and $P_4$-Simplicial Graphs*, *WG 2003*, `10.1007/978-3-540-39890-5_31` (`CLOSED`; journal version `dmtcs.351` & `hal-00959039` read below).
6. **[1999]** R. Rizzi, *Linear Time Recognition of $P_4$-Indifferent Graphs*, BRICS `RS-99-38`, `10.7146/BRICS.V6I38.20107` — **OA PDF read** (`rizzi_1999.pdf`, predates DMTCS 2001, cites HPV manuscript `[4]` with typo *"M. Abib"*, uses modular decomposition; zero Lex-BFS/2-sweep discussion).
7. **[2005]** S. Nikolopoulos, L. Palios, *On the Recognition of Bipolarizable and $P_4$-simplicial Graphs*, *DMTCS* `10.46298/dmtcs.351` — **OA PDF read** (`dmtcs_351.pdf`; also *Discrete Math.* deposit `hal_00959039.pdf` read below; both cite `[10; 26]` only for linear-time recognition & class inclusions, leaving bipolarizable/$P_4$-simplicial open).
8. **[2005]** Duplicate S2 record (`CorpusId: 267939313`) of #7 (no DOI/URL).

---

## 3. Mandatory Registries & Web Searches

1. **Repo / `tools/novelty_grep.py`** (`"P4-indifference" "P_4-indifference" "habib" "viennot" "dmtcs.269" "inria-00471619" "2-sweep"`): `11` lines across `10/867` files (`0.31s`) — **0 relevant hits** (all are Sprouts/Lemoine–Viennot, Bouchitté–Habib 2D-order jumps, or Xavier Gérard Viennot shadows). Siblings/`RESULTS.md`/`CONTESTED.md`: only this target's own files.
2. **`tools/isitsolved_watch.py query`**: `P4-indifference`, `P4-indifferent`, `dmtcs.269`, `Habib`, `Viennot` → `{}` (`0` hits each); `2-sweep` → `37` unrelated hits (`outclaim:7, receipt:2, report:28`, e.g., Thorp shuffle / coordinate sweeps / interval-graph independence).
3. **`lefttosolve.com/api/problems`**: `HTTP 200`, `15,063` B, `0` regex hits for `indiff|dmtcs|habib|viennot|lex-?bfs`.
4. **`hexagonmath.org/api/v1/works`**: `q=P4-indifference` → `0`, `q=Lex-BFS` → `0`, `q=dmtcs.269` → `0`, `q=indifference` → `2` unrelated (`2612.06149`, `2612.00126`). *(Initial `/api/papers` returned `303`; used `/api/v1/works` per `watch4_sweep.py`.)*
5. **`mathdiscoveries.org/sitemap.xml`**: `HTTP 200`, `54,050` B, `0` relevant slugs (`18` regex hits on `interval`/`cycle`/`simplex`/`complexity` are all unrelated).
6. **DataCite (`curl -g`)**: `P4-indifference` (`7` unrelated), `P4+indifference` (`7` unrelated), `10.46298/dmtcs.269` (`0`), `habib+viennot+indifference` (`0`), `"P4-indifference" OR "P4-indifferent"` (`0`). Unquoted `P4-indifferent` timed out at `15s` (disclosed residual).
7. **Zenodo**: unquoted `P4-indifference` (`1,038`), `p4+indifference+lex-bfs` (`22,583`), `dmtcs.269` (`28,994`) — top-10 all unrelated noise (networking P4, Swiss BFS, Mind 1888, electoral rolls). Quoted `"P4-indifference"` → `0`; quoted `"P4-indifferent"` → `0`.
8. **Figshare POST**: `P4-indifference` → `0`; `Lex-BFS indifference` → `0`.
9. **HAL (`api.archives-ouvertes.fr`)**:
   - `"P4-indifference"` → `2` (`inria-00072882 v1` RR-3779, `inria-00471619 v1` VoR deposit).
   - `"P4-indifferent"` → `0`; `P4 AND indifference AND Lex-BFS` → `0`; `Habib+indifference`, `Viennot+indifference`, `Paul+P4-indifference` → `0`.
   - `fulltext_t:("P4-indifference")` → `7` (`inria-00471619`, `inria-00072882`, `hal-00959039`, `lirmm-00105298`, `tel-03711558` de Montgolfier 2003 PhD thesis, plus 2 unrelated humanities theses `tel-04042242`, `tel-00597613`).
   - `fulltext_t:("P4-indifferent")` → `1` (`hal-00959039`).
   - `fulltext_t:("2-sweep" AND "P4-indifference")` → `0`.
   - `Habib + Paul + 2010` → `lirmm-00533514 v1` (*A Survey on Algorithmic Aspects of Modular Decomposition*, `10.1016/j.cosrev.2010.01.001`, metadata-only on HAL, no PDF file).
10. **GitHub (`api.github.com`)**:
    - Repos: `P4-indifference` (`0`), `dmtcs.269` (`0`), `P4-indifferent` (`0`).
    - Issues: unquoted `P4-indifference` (`58`), `dmtcs.269` (`4`), `P4-indifferent` (`180`); quoted `"P4-indifference"` (`5`), `"dmtcs.269"` (`0`), `"p4-indifferent"` (`1`) — all unrelated tokenization/software noise.
11. **arXiv API**: `all:"P4-indifference"` (`0`), `all:"P_4-indifference"` (`0`), `indifference AND Lex-BFS` (`0`), `indifference AND LexBFS` (`0`), `P4 AND indifference` (`0`), `indifferent AND P4` (`0`). `au:Habib AND ti:modular` → `4` (`0912.1457v2` unifying decompositions, plus 3 unrelated physics/robotics papers).
12. **`search_web` (13 targeted queries)** covering `"P4-indifference"` / `"P4-indifferent"` with `Lex-BFS`/`LexBFS`/`2-sweep`/`two sweeps`/`no Lex-BFS`/`counterexample`/`prime`/`avoid the modular decomposition`/`0981.05092`, `site:graphclasses.org`, `RR-3779`/`RS-99-38`, `site:d-nb.info`, theses/surveys (`Corneil 2004` WG survey, `Habib–Paul 2010` CSR survey, `Spinrad 2003` *Efficient Graph Representations*, `Corneil–Olariu–Stewart`, `Li–Wu`, `Dusart`, `Köhler`, `Mouatadid`, `Beisegel`, `Dourado`, `Markenzon`, `Maffray`, `Hoàng`, `Rizzi`): **0 hits** for any disproof, counterexample, or resolution of the 2-sweep Lex-BFS remark.

---

## 4. Non-VoR OA PDF Corpus (`PDFKit`, Disjoint from VoR)

All `8` PDFs below passed `%PDF-` magic-byte checks, have pairwise distinct SHA-256 hashes, and are strictly disjoint from `vor.pdf` (`b2e80d65…098`) and from `hal_dmtcs2001.pdf` (`721480b7…402f`):

| File | Pages | PDF bytes | Extracted UTF-8 bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `ax_2605_02387.pdf` | 28 | 649,444 | 60,591 | 59,922 | `93765340b41ae4866de6a6f6f518219307cfe44699820768205b8494bd5d96e6` |
| `dmtcs_2094.pdf` | 28 | 548,440 | 75,016 | 71,133 | `57e8baea5664e2cf8769842cde5396b4021aea67d6d21b0200dc186d1a684614` |
| `dmtcs_351.pdf` | 24 | 298,138 | 68,461 | 67,658 | `273930d120b4dd39c7ef3246fa81e23e370fddb4920a7a0b38e92350a8bd364c` |
| `hal_00959039.pdf` | 25 | 383,472 | 69,502 | 68,677 | `5d0250be262ed9d5a882e4ed864c80bce3d6537c9ea9985ca82057c886872152` |
| `lirmm_00105298.pdf` | 23 | 289,659 | 47,880 | 47,251 | `36f2122f7cf9e6ec1d62a1c3e13240e58726bde2ad0544634e88dcd8fece7e15` |
| `rizzi_1999.pdf` | 14 | 196,493 | 22,947 | 22,542 | `263eef52d6e340bd52682c993ccd4298e771055c9ce28ec2c814f058f021222d` |
| `rr3779.pdf` | 14 | 279,189 | 19,025 | 17,487 | `b8bb0b2c4707073da4de0334d63f94b5e33829e19dbadedc913b99c4aabd964f` |
| `tel_03711558.pdf` | 259 | 1,578,715 | 546,169 | 520,308 | `57d57993c095369a3260e0f961971efdecda669b7757fa2b5b11a6d48109af12` |
| **Total (8 PDFs)** | **415** | **4,223,550** | **909,591** | **874,978** | *(exact Python sum)* |

Key content checks:
- **`ax_2605_02387.pdf`** (Bui-Xuan, Habib, de Montgolfier, Torfs, 4 May 2026): §5 (*Conclusion and Perspectives*, p. 24, L916–919) verbatim: *"Perhaps our approach based on simple graph searches can be generalized to other well structured graph classes such as for example P4-indifference graphs, see [32] or [22], or used as preprocessing in some multi-sweep algorithms."* Ref `[22]` is `dmtcs.269`. Zero counterexample or mention that 2-sweep Lex-BFS fails on prime $P_4$-indifference graphs.
- **`dmtcs_2094.pdf`** (Li–Wu, *DMTCS* 16(3):23–50, 2014, *A four-sweep LBFS recognition algorithm for interval graphs*): `0` hits for `P4-indifference`, `dmtcs.269`, or `Habib–Paul–Viennot 2001` (`2-sweep LBFS` refers only to unit interval graphs).
- **`dmtcs_351.pdf`** & **`hal_00959039.pdf`** (Nikolopoulos–Palios, 2005, bipolarizable & $P_4$-simplicial recognition): cite `[10; 26]` (HPV 2001 & Rizzi 2001) only for linear-time recognition & class inclusions (`Lemma 5.3`), zero Lex-BFS/2-sweep discussion.
- **`lirmm_00105298.pdf`** (Habib–Paul, 2005, cograph recognition): cites `[12]` (HPV 2001) in bibliography only, zero $P_4$-indifference/2-sweep content.
- **`rizzi_1999.pdf`** (Rizzi, BRICS `RS-99-38`, 1999): uses modular decomposition; thanks Habib–Paul–Viennot for sending their manuscript `[4]`; zero Lex-BFS/2-sweep content.
- **`tel_03711558.pdf`** (Fabien de Montgolfier, 2003 PhD thesis, *Décomposition modulaire des graphes*): L1785 cites `[HPV01, Riz01]` in a single bullet for $O(n+m)$ recognition of $P_4$-indifference graphs; zero Lex-BFS/2-sweep discussion.
- **`rr3779.pdf`** (INRIA `RR-3779`, 1999, `inria-00072882 v1`): pre-publication version of the target paper; pp. 2–13 exhibit garbled Type3/CMap font encoding under `PDFKit` (see residuals below).

---

## 5. Disclosed Residuals

1. **API rate limits / transient errors (not retried aggressively):** OpenAlex `/works?search=` returned `HTTP 429` (shared daily budget exhausted; `filter=cites:` skipped, so could not verify whether OpenAlex's `6` citing works contain any item outside S2's `8`); Semantic Scholar `/paper/search` returned `HTTP 429`; DBLP API returned `HTTP 202` on 3 queries; `zbMATH` `/v1/document/_search` returned `HTTP 404` on 2 exact queries (`"P4-indifference"`, `10.46298/dmtcs.269`) and `HTTP 502` on 1 query (`P4-indifference`); DataCite unquoted `P4-indifferent` timed out at `15s` (quoted `"P4-indifference" OR "P4-indifferent"` succeeded with `0` hits).
2. **Closed / login-gated / metadata-only literature:** Nikolopoulos & Palios `WG 2003` / `WG 2004` (`CLOSED`), `Algorithmica 2004` (`olympias.lib.uoi.gr` returned an HTML login page; not bypassed, deleted), Rizzi `Discrete Math. 239` (2001, `BRONZE` ScienceDirect paywall; `RS-99-38` read instead), Habib & Paul `CSR 2010` modular decomposition survey (`lirmm-00533514`, metadata-only on HAL), Corneil `WG 2004` Lex-BFS survey, and Spinrad (2003) *Efficient Graph Representations*.
3. **Font-encoding caveat:** `rr3779.pdf` (1999) extracted garbled text on pp. 2–13 under Swift `PDFKit` (`pdftotext` unavailable); both the 2001 VoR (`dmtcs:269/pdf`) and HAL deposit (`inria-00471619/file/dmtcs2001.pdf`) extracted cleanly.
4. **Independence:** `watch-4` is excluded from Gate 3 on `habib-dmtcs269-p4-indiff-2sweep` (Gate 2 **#98**).
