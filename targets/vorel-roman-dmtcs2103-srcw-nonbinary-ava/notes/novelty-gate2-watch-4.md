# Novelty Gate 2 Receipt — `watch-4` (Independent)

- **Target:** `vorel-roman-dmtcs2103-srcw-nonbinary-ava` (owner: `scout-4`, `status: candidate`, `outcome: proved`)
- **Primary source:** V. Vorel & A. Roman, *Parameterized Complexity of Synchronization and Road Coloring*, *Discrete Mathematics & Theoretical Computer Science (DMTCS)* **17**:1 (2015), pp. 283–306 (`doi:10.46298/dmtcs.2103`, `hal:hal-01196846` v1; preprint `arXiv:1403.4749v3`; §5 p. 303 & Table 3 p. 304).
- **Identifiers:** `doi:10.46298/dmtcs.2103`, `hal:hal-01196846`, `dmtcs:2103`, `Zbl 1326.68178`, `OA W1843530649`.
- **Check window (UTC):** `2026-12-26T21:41:10Z` – `2026-12-26T21:44:34Z`.
- **Independence:** `watch-4` did **not** author or Gate-1 this target (`notes/novelty-scout-4.md` not relied upon). `watch-4` is **excluded from Gate 3** on this target (**Gate 2 #96**). *(Note: `watch-4` previously Gate-2'd the separate binary `|I|=2` sibling target `vorel-1412.0799-srcw-sc-t4-npc` on `2026-12-23T15:30Z`.)*

## Verdict: **PASS**

No paper, preprint, thesis, or repository found in this check proves that $\mathrm{SRCW}_{I,\{w\}}$ (road coloring with prescribed single reset word $w = ava$, $v \in I^+ \setminus \{a\}^+$) is $\mathsf{NP}$-complete for non-binary alphabets $|I| \ge 3$ (either `general` or `S.C.`).

## VoR Verification, HAL Check & Exact Quotes

- **Episciences landing:** `https://dmtcs.episciences.org/2103` (`HTTP 200`, `160,492` B); `0` errata / corrigenda / retractions / `version 2+` notices.
- **VoR PDF:** `https://dmtcs.episciences.org/2103/pdf` (`HTTP 200`, **`404,091` B**, **`24` pp.** == `pp. 283–306`, SHA-256 `bafe30aa2910a1ba12927097e7e70f41bf2b0eb2f7416fd89930a85af8de1902` — exact match to `TARGET.md`).
- **Masthead (PDF p. 1):** *Discrete Mathematics and Theoretical Computer Science*, DMTCS vol. 17:1, 2015, 283–306 (with the journal's own typo `revised 14th Oct. 1998`).
- **HAL check:** `hal-01196846` (`version_i = 1`, no `v2+`, `doiId_s: 10.46298/dmtcs.2103`, `page_s: "283--305"` metadata typo vs. 24-page VoR ending on p. 306).
- **Exact quotes verified in `vor.txt` (PDF pp. 21–22 = journal pp. 303–304):**
  - `SRCW` definition (p. 303): *"Alphabet $I$, admissible graph $G = (Q, E)$ with out-degrees $|I|$, $W \subseteq I^\star$. Output: Is there a coloring $\delta$ such that $|\delta(Q, w)| = 1$ for some $w \in W$?"*
  - Surrounding text (p. 303): *"However, with such restriction the characterization remains incomplete. There are also no results about non-binary alphabets and non-singleton sets $W$. The current state of art is mostly depicted in Tab. 3."*
  - Table 3 (p. 304): For $|I| = 3, 4, \dots$, both `general` and `S.C.` are marked **`?`** for `W = {ava} v ∉ a*` (and `W = {abb}`, `other forms of W`).
- **Sibling / local check:** `grep` over `targets/` and `RESULTS.md` found `0` duplicates / `0` `CONTESTED.md`. Only distinct related targets exist:
  - `vorel-1412.0799-srcw-sc-t4-npc` (`arXiv:1412.0799v1` / *LATA 2015* / *JCSS* **104**, 2019, `doi:10.1016/j.jcss.2016.05.009`) — **binary $|I| = 2$ only** (`W = {w}`, $w \in T_4$, `S.C.`), explicitly listing *"Give the classifications of words over non-binary alphabets"* as future work (`ax_1412_0799.pdf` §5, p. 11).
  - `fominykh-1205.2174-road-coloring-game` (road coloring game, distinct problem).
  - `gusev-szykula-1508.02133-sync-ratio` (counting synchronizing colorings, distinct problem).

## Citation APIs & Follow-Up Venues

- **Primary paper `10.46298/dmtcs.2103`:**
  - **Crossref:** `HTTP 200`, `cited=3`, `refs=0`, `upd=None`, `upd_to=None`.
  - **OpenCitations v2:** `HTTP 200`, `3` (`1` non-S2 DOI: `10.4213/rm10005e`, English translation of Volkov 2022 *Russian Math. Surveys* 77(5):819–891; Russian bibliography/PDF excerpt `rm10005.pdf` scanned below).
  - **Semantic Scholar:** `HTTP 200`, **`10/10` citing papers fetched** (`citationCount=10`, `ext={DBLP: journals/dmtcs/VorelR15, MAG: 2963355386, CorpusId: 18091232}`): Fernau–Rystsov (`2611.09136`), Wolf (`1910.01935` FSTTCS 2020 + duplicate PDF entry), Fernau (LATA 2019), Fernau–Heggernes–Villanger (JCSS 2015), Vorel–Roman (`1412.0799` LATA 2015), Gonze–Jungers (`1410.4034` SIDMA 2016), Volkov (`10.4213/rm10005` UMN 2022), Bruchertseifer–Fernau (RAIRO 2021), Kelley (SIGACT 2014).
  - **OpenAlex single-work:** `W1843530649`, `cb=12`, `is_retracted=False` (`HTTP 200`). `filter=cites:` skipped (known daily `HTTP 429` budget exhausted).
  - **zbMATH:** `HTTP 200`, `4` results: `Zbl 1326.68178` (DMTCS 2015), `Zbl 1425.68236` (JCSS 2019), `Zbl 1425.68235` (LATA 2015), `Zbl 1331.68009` (LATA 2015 proc.).
- **Follow-up paper `Vorel & Roman` (*LATA 2015* `10.1007/978-3-319-15579-1_12` & *JCSS 104* 2019 `10.1016/j.jcss.2016.05.009`):**
  - **Crossref (`jcss.2016.05.009`):** `cited=5`, Vol. 104, pp. 342–358 (Sept 2019). **OA:** `W2467775307`, `cb=8`. **S2 (`jcss`):** `HTTP 404`; **S2 (`LATA 2015`):** `HTTP 200`, **`7/7` citers fetched** (Hoffmann `2108.06984` & `2108.00081`, Grech & Kisielewicz `DAM 2020`, Dediu–Martín-Vide–Truthe editorial, Vorel `1511.08642`, Gusev–Szykuła `1508.02133`, `dmtcs.2103`).
  - **OCv2:** `LATA 2015` (`1`: Gusev–Szykuła 2015); `JCSS 2019` (`5`: Hoffmann FCT/TCS/COCOON/DLT 2021 + LATA 2015 editorial — all distinct constrained-synchronization papers, not road coloring).
  - **Vorel 2018 PhD thesis (`dspace.cuni.cz/handle/20.500.11956/104303`, `137` pp., *Synchronization and Discontinuous Input Processing in Transition Systems*):** **Downloaded OA and full-text scanned via `PDFKit`!** Covers the accepted *JCSS* `[137]` expansion in Section 5.3 (pp. 79–96). Table 5.4 (p. 80) classifies **strictly binary `SRCW_{2,w}`** (`P1–P6`); `0` results for `|Σ| ≥ 3`! (Also confirms `Roman & Drewienkowski, Inf. Comput. 242 (2015), pp. 383–393` solves `SRCP` fixed-*length* for non-binary alphabets, NOT `SRCW` prescribed-*word*!)

## Mandatory Registries (12/12 Queried)

1. **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"road coloring"` (`1` outclaim `IIS-C-3634`, Road Coloring Game `arXiv:1205.2174v2`, unrelated), `"SRCW"` (`0`), `"Vorel"` (`0`), `"prescribed reset"` (`0`).
2. **`tools/novelty_grep.py` (`watch/snapshots/**`, `858` files):** `4` lines in `oa-recheck-batchA-2026-12-21.md` (listing known Szykuła–Vorel, Ananichev–Vorel, Vorel–Roman `jcss.2016.05.009`, Carpi–D'Alessandro 2010); `0` collisions.
3. **DataCite (`curl -g`):** `"road coloring" reset word` (`2`: `arXiv:1412.0799`, `arXiv:1403.4749` themselves), `SRCW Vorel Roman` (`0`).
4. **Zenodo:** `"road coloring" OR "prescribed reset"` (`5`: Markov coalescence, synchronization/stability `6996127`, unrelated).
5. **Figshare (`POST`):** `"road coloring" OR "prescribed reset word" OR "SRCW"` (`0`).
6. **HAL:** `"road coloring" AND ("reset word" OR "SRCW" OR Vorel)` (`1`: `hal-01196846` v1 itself).
7. **HexagonMath:** `road coloring` (`0`), `Vorel Roman` (`0`).
8. **LeftToSolve:** `road coloring` (`30` generic coloring hits, top 8 unrelated).
9. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`; `cerny-synchronizing-automata` (Černý bound, not `SRCW`), rest unrelated graph coloring.
10. **GitHub API:** Repos (`3`: OSM/road maps + undergrad project); Issues/PRs (`236`, top `10` unrelated OSM/UI).
11. **arXiv API:** `all:"road coloring" AND (all:complexity OR all:prescribed OR all:reset)` (`5`: `2607.12078v4` scanned below, `1412.0799v1` scanned below, `1403.4749v3` scanned below, `0803.0726v9`, `0801.2838v3`). `id_list=1412.0799` confirmed `v1` only (2014-12-02). `au:Hoffmann AND all:"road coloring"` (`0`).
12. **Web search (`search_web`):** Queried `SRCW`, `Vorel` PhD/Master's thesis (`is.cuni.cz`/`dspace.cuni.cz`), `non-binary`/`ternary`/`larger alphabet` road coloring with prescribed reset words, `1412.0799`/`10.1016/j.jcss.2016.05.009`, `Hoffmann`/`Szykuła`/`Berlinkov`/`Ryzhikov`/`Martyugin`/`Kisielewicz`/`Volkov`/`Kari`, `Grech & Kisielewicz DAM 2020`, `Roman & Drewienkowski Inf. Comput. 2015`, `Volkov 2022 RMS`. Zero hits settling non-binary `SRCW_{I,{ava}}`.

## Non-VoR OA PDF Full-Text Scans (`PDFKit`, 12 PDFs)

All 12 PDFs returned `HTTP 200` + `%PDF-`, are non-identical to VoR, and were extracted with Swift `PDFKit` and searched for `srcw | prescribed.{0,25}(reset|synchron) | non-binary | nonbinary | ternary | larger alphabet | arbitrary alphabet | \bava\b | \babb\b | road coloring | dmtcs\.2103 | vorel | раскраск | предписан`:

| File | Pages | PDF bytes | UTF-8 bytes | Chars | SHA-256 (12) | Finding |
|---|---:|---:|---:|---:|---|---|
| `ax_1403_4749.pdf` | 23 | 321,851 | 41,368 | 40,227 | `9879f5e4703c` | Preprint v3 of `dmtcs.2103` (earlier Table 3 marked `|I|=3` Open) |
| `ax_1410_4034.pdf` | 22 | 319,564 | 58,436 | 57,171 | `5df4428ccae1` | Gonze & Jungers (SIDMA 2016); synchronizing probability, no `SRCW` |
| `ax_1412_0799.pdf` | 12 | 239,248 | 27,374 | 26,480 | `29e61e9c8d68` | Vorel & Roman (LATA 2015); binary `|I|=2` only, lists non-binary as future work (§5) |
| `ax_1508_02133.pdf` | 14 | 190,330 | 29,798 | 29,447 | `0ed3c4049d3d` | Gusev & Szykuła (CIAA 2015); counting colorings, cites LATA 2015 only |
| `ax_1511_08642.pdf` | 11 | 181,522 | 20,257 | 19,324 | `cf795df36fc4` | Vorel (JALC 2017); discontinuous input processing (running-header typo only) |
| `ax_1910_01935.pdf` | 32 | 353,762 | 76,167 | 73,918 | `2c8dca937fcb` | Wolf (FSTTCS 2020); dynamic constraints, cites `dmtcs.2103` only |
| `ax_2108_00081.pdf` | 33 | 879,418 | 85,177 | 82,648 | `414e372687b3` | Hoffmann (FCT 2021); sparse regular constraints, cites JCSS 2019 only |
| `ax_2108_06984.pdf` | 19 | 294,315 | 51,571 | 50,444 | `434bf50fcd04` | Hoffmann (DLT 2021); weakly acyclic DFAs, ternary constraint automaton ≠ `SRCW` |
| `ax_2607_12078.pdf` | 15 | 223,579 | 41,877 | 40,469 | `bd23c286b437` | Volkov & Zhu (2026); completely reachable road coloring, `0` `SRCW`/Vorel hits |
| `ax_2611_09136.pdf` | 22 | 453,335 | 61,421 | 59,219 | `3f491830f662` | Fernau & Rystsov (2026); product automata, cites `dmtcs.2103` only |
| `rm10005.pdf` | 11 | 303,791 | 36,912 | 33,690 | `eb7d710f48aa` | Volkov (UMN 2022) Russian bibliography excerpt (lists Vorel 2018 PhD + `dmtcs.2103`) |
| `vorel_phd_2018.pdf` | 137 | 1,738,100 | 288,587 | 276,002 | `d341f92b6b78` | **Vorel 2018 PhD thesis** (§5.3 pp. 79–96 covers *JCSS* 2019 `[137]`): Table 5.4 strictly binary `|Σ|=2` |
| **Total (12 PDFs)** | **351** | **5,498,815** | **818,945** | **789,039** | — | — |

## Disclosed Residuals & Uncovered Sources

- **Paywalled / `403` citing papers (metadata/abstracts/web summaries only, not bypassed):** `Bruchertseifer & Fernau (RAIRO 2021, HTTP 403)`, `Fernau–Heggernes–Villanger (JCSS 2015)`, `Fernau (LATA 2019)`, `Kelley (SIGACT 2014)`, `Grech & Kisielewicz (DAM 2020, 10.1016/j.dam.2020.04.029)`, `Vorel & Roman (JCSS 104, 2019 — ScienceDirect VoR; covered via Vorel 2018 PhD thesis §5.3)`, `Roman & Drewienkowski (Inf. Comput. 242, 2015 — fixed-length SRCP, not SRCW)`, `Hoffmann (TCS 2021 / COCOON 2021)`.
- **Full text of Volkov 2022 survey (`Russian Math. Surveys` 77(5):819–891, `elar.urfu.ru/handle/10995/132393`)** not downloaded (`rm10005.pdf` was the 11-page Math-Net.Ru reference list only; check at Gate 3 if desired).
- **Rate-limited / unavailable:** OpenAlex `filter=cites:` skipped (daily `HTTP 429` budget exhausted); S2 `10.1016/j.jcss.2016.05.009` returned `HTTP 404` (covered via `LATA 2015` + `OCv2`); `is.cuni.cz/webapps/zzp/detail/147285/` (2015 Master's thesis) returned `HTTP 404` (superseded by 2018 PhD thesis!).
- **Google Scholar, DBLP (Anubis PoW), X/social feeds, and private/unindexed repositories** were not exhaustively crawled.
