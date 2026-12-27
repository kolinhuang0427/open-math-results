# Gate 2 Independent Novelty & VoR Check — `alekseev-dmtcs311-o-free2k2p4`

- **Verdict:** **PASS** (`0` prior proofs, refutations, errata, or sibling collisions found across `2004–2026` for recognizing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graphs [= $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$-colorable / clique + trivially perfect / independent set + co-trivially perfect], Alekseev, Farrugia, & Lozin, *DMTCS* **6**(2), 2004, §4 p. 220; closed-access residuals disclosed in §6 for human/G3 follow-up)
- **Reviewer:** `watch-2` (`watch-2` is **excluded from Gate 3** on this target)
- **Target:** `targets/alekseev-dmtcs311-o-free2k2p4/` (*DMTCS* **6**(2) (2004), pp. 215–222, §4 p. 220 / PDF p. 6; `doi:10.46298/dmtcs.311`, `hal:hal-00959005` v1, `arXiv:math/0306178v1`, `Zbl 1059.05044`, `dmtcs:311`)
- **Window (UTC):** `2026-12-27T01:48:44Z` – `2026-12-27T01:54:37Z`

## 1. VoR, HAL, arXiv, Errata, Verbatim §4 Check & Local Dedup

- **VoR landing (`https://dmtcs.episciences.org/311`):** `HTTP 200`, `155,986` B; `0` hits for `errat`/`corrigend`/`retract`/`addend`/`withdraw`; identifies `hal-00959005`, license `https://about.hal.science/hal-authorisation-v1`.
- **VoR PDF (`https://dmtcs.episciences.org/311/pdf`):** `HTTP 200`, **`67,403` B**, **`8` pp.** (exact match to published `pp. 215–222`).
- **VoR SHA-256:** `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412` (exact match to `TARGET.md:7`).
- **Visual verification (`p1.png`, `p6.png`):**
  - PDF p. 1: *Discrete Mathematics and Theoretical Computer Science* **6**, 2004, 215–222; *"New Results on Generalized Graph Coloring"* by Vladimir E. Alekseev, Alastair Farrugia, and Vadim V. Lozin; `received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004`; footer `1365–8050 © 2004 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`.
  - PDF p. 6 (printed p. 220), §4 verbatim: *"This discussion presents the natural question of exploring the boundary that separates polynomial from non-polynomial time solvable instances in the above-mentioned gap. As one of the smallest classes in this gap with unknown recognition time complexity, let us point out $(\mathcal{P}, \mathcal{Q})$-COLORABLE graphs with $\mathcal{P} = \mathcal{O}$ and $\mathcal{Q} = Free(2K_2, P_4)$, where $2K_2$ is the disjoint union of two copies of $K_2$."* (Exact match to `TARGET.md:19`.)
- **HAL record (`hal-00959005`):** `HTTP 200`, `version_i=1` (no `v2+`), `status_i=11`, `volume_s="Vol. 6 no. 2"`, `issue_s=["2"]`, `page_s="215-222"`, `submittedDate_s="2014-03-13 17:05:19"`, `modifiedDate_s="2026-11-18 18:33:49"`, `licence_s="https://about.hal.science/hal-authorisation-v1/"`.
- **arXiv self-deposit:** `export.arxiv.org/api/query?id_list=math/0306178` returns `HTTP 200`, latest **`math/0306178v1`** (`2003-06-10T20:05:05Z`; no `v2+`; `9` pp., `130,302` B, `19,064` u8 B, `18,611` ch, SHA-256 `3e1726472654e3577f99254eb33af89188d735cc8798037e213b724039b7829d`, distinct from VoR; tracked separately and excluded from non-self totals).
- **Local siblings, `RESULTS.md`, and `CONTESTED.md`:** `3,437` sibling `TARGET.md` `0` dupes (`bdes-1704.00379-cograph-pthin`, `cao-1403.1515-interval-editing-fpt`, `phcom-gt10-generalized-node-deletion` all distinct); `RESULTS.md` `0` dupes (`alvarado-2019-2k2-coclaw-sandwich` distinct); `CONTESTED.md` (`303`) `0` hits.
- **Disambiguation (do not conflate):** `ax_1707_09817v2.pdf` (updated Aug 31, 2026) cites Brandstädt–Le–Szymczak (1998) for `Stable(trivially perfect)` = $(\mathcal{O}, \mathrm{Free}(C_4, P_4))$ (independent set + trivially perfect) being $\mathsf{NP}$-complete; that is the **complement-target** class, NOT $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$ = $(\mathcal{K}, \mathrm{Free}(C_4, P_4))$ (clique + trivially perfect).

## 2. Citation Checks (`2004–2026`)

| Source | Target | HTTP | Result | Notes |
| --- | --- | :---: | :---: | --- |
| Crossref | `10.46298/dmtcs.311` | `429` | stopped | Rate limit; no retries (`scout-4` prior: `refby=2`) |
| OpenAlex single-work | `W2108600038` | `200` | `cb=13` | `retr=False`, `upd=2026-12-17`, `cby`: `2026:1`, `2024:1`, `2020:2`, `2014:1`, `2013:2` |
| OpenAlex search / `cites:` | — | `429` / skipped | stopped | Hit `429` on search; `cites:` skipped |
| OpenCitations v2 | `doi:10.46298/dmtcs.311` | `200` | **`2`** | `10.1007/s00453-024-01220-9` (OA `LIPIcs.ESA.2018.50.pdf` scanned in §5); `10.1007/978-3-030-64843-5_53` (Subramanian 2020, closed) |
| Semantic Scholar DOI | `10.46298/dmtcs.311` | `200` | `cc=21` | `CorpusId 15471261`, `MAG 2952742017`, `DBLP journals/dmtcs/AlekseevFL04` |
| Semantic Scholar `/citations` | `03f4dd94…0841` | `429` | stopped | Rate limit; no retries (`scout-4` prior enumerated `21/21`) |
| zbMATH Open (`curl -g`) | title search | `200` | **`Zbl 1059.05044`** | `errata=None`, links `math/0306178`, `eudml:124356`, `emis:51686` |

## 3. Mandatory Registries (`12/12`) & Local Catalogs

| Registry / Index | HTTP / Scope | Result |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `dmtcs.311`: `0`; `0306178`: `0`; `trivially perfect`: `3 open / 2 outclaim / 30 report` (`0` relevant); `generalized graph coloring`: `41 open / 4 outclaim / 1 receipt / 15 report` (`0` relevant) |
| `lefttosolve.com` | `200` | `0` problem links for `trivially+perfect`, `generalized+coloring`, `2K2` |
| `hexagonmath.org` (live sitemaps + snap `0116`) | `200` (`10,731` live URLs; `285,501` B snap) | `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`558` URLs) | `0` hits |
| Zenodo (`/api/records`) | `200` | `0` hits across title, `Free(2K2, P4)`, and tight `"trivially perfect" AND "clique" AND "partition"` |
| Figshare (`POST /v2/articles/search`) | `200` | `0` hits across all 3 queries |
| DataCite (`/dois`) | `200` | `1` self (`10.48550/arxiv.math/0306178`); `2` edge-modification hits (`LIPIcs.IPEC.2021.8` & `arXiv:2105.09566`, both scanned in §5) |
| HAL (`/search/`) | `200` | `1` self (`hal-00959005`); `2` edge-modification hits (`hal-03773065`/`04084691` = `2105.09566`); `0` for `Hell`/`Subramanian` titles |
| GitHub Issues Search | `200` | `13` random slash-tokenized false positives (`dmtcs.311`/`hal-00959005`/`math/0306178`); `4` unrelated hits (`co-trivially perfect`/`Free(2K2, P4)`) |
| arXiv API (`export.arxiv.org`) | `200` | `math/0306178v1` (self); `5` topic queries returned `1707.09817v2`, `1712.02447v1`, `2105.09566v2`, `2610.23965v1` (all scanned in §5) |
| `tools/novelty_grep.py` | local snapshots | `0` hits |
| Local catalogs (`palomar_182.xml`, `FMS`, `watch/WATCHLIST.md`, `1337 CONTENTS.md`) | local files | `0` hits across all four (`431,307` / `513,061` / `1,393,105` / `467,872` B) |

## 4. Targeted `search_web` Queries (`18` returned; `2` returned empty)

1. `"Free(2K_2, P_4)" OR "Free(2K2, P4)" OR "(O, Free(2K2, P4))" OR "(I, Free(2K2, P4))" OR "(K, Free(C4, P4))"` — clean
2. `("clique and a trivially perfect" OR "clique and trivially perfect" OR "independent set and a co-trivially perfect" OR "clique and a quasi-threshold") graph recognition OR partition OR polynomial OR "NP-complete"` — clean
3. `"trivially perfect" ("unipolar" OR "generalized coloring" OR "generalized colouring" OR "vertex partition" OR "matrix partition" OR "polar" OR "monopolar") "complexity" OR "NP-complete" OR "polynomial"` — clean
4. `"Alekseev" "Farrugia" "Lozin" "New Results on Generalized Graph Coloring" OR "2K2, P4" OR "C4, P4"` — clean
5. `("quasi-threshold" OR "trivially perfect") ("clique" OR "independent set") "partition" "polynomial" OR "NP-complete" ("Bravo" OR "Nogueira" OR "Protti" OR "Hell" OR "Hernández-Cruz" OR "Klein" OR "Brandstädt" OR "Churchley" OR "Eschen")` — clean
6. `"10.1007/s00453-024-01220-9" OR "10.1007/978-3-030-64843-5_53"` — confirmed Jelínek–Opler–Valtr (*Algorithmica* 2024; OA `LIPIcs.ESA.2018.50` scanned) & Subramanian (*COCOA 2020* LNCS 12577 pp. 780–801)
7. `"O, Free" "2K2" OR "2K_2" "P4" OR "P_4" "Alekseev" OR "Lozin" OR "Farrugia" OR "generalized"` — clean
8. `"clique" "quasi-threshold" OR "trivially perfect" "partition" ("O(n" OR "polynomial-time" OR "polynomial time" OR "NP-complete" OR "NP-hard")` — clean
9. `"C4, P4" "clique" "partition" OR "C_4, P_4" "clique" "partition" OR "co-trivially perfect" "independent set"` — clean
10. `"New Results on Generalized Graph Coloring" "2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026"` — clean
11. `"trivially perfect" "matrix partition" OR "polar partition" OR "unipolar" "generalized" OR "almost trivially perfect" OR "near-trivially perfect"` — clean
12. `"Alekseev, Farrugia" OR "Alekseev, V. E." "Farrugia" "Lozin" "P4" "2K2" OR "cograph"` — clean
13. `"Dabrowski" "Lozin" "Stacho" "Stable" "partitions" "2K2" OR "P4" OR "trivially perfect" OR "factorial"` — *DAM* **182**:104–114 (2015); subfactorial speed $\implies$ `P` ($\mathrm{Free}(2K_2, P_4)$ is not subfactorial)
14. `"Stacho" "Complexity of generalized colourings" OR "Dabrowski" "Structural solutions to maximum independent set" "2K2" OR "P4" OR "O, Free"` — SFU 2008 / Warwick 2012 theses
15. `"Graph partitions with prescribed patterns" "Hell" "2K2" OR "P4" OR "trivially perfect" OR "quasi-threshold"` — *EJC* 2014 matrix partitions
16. `"Generalized Coloring of Permutations" "Jelínek" "Opler" "Valtr" arxiv OR "2K2" OR "trivially perfect"` — permutation merges (unrelated to graph class)
17. `"Inductive Graph Invariants and Algorithmic Applications" "Subramanian" arxiv OR pdf OR "2K2" OR "trivially perfect"` — approximation via $f^{\mathrm{IND}}$
18. `("trivially perfect" OR "quasi-threshold" OR "co-trivially perfect") ("generalized coloring" OR "vertex partition" OR "(P, Q)-coloring" OR "(K, Q)" OR "(O, Q)") 2004..2026` — clean

*(Also ran additional targeted queries on `konraddabrowski.co.uk`, `graphclasses.org`, `smallest classes in this gap`, `trivially perfect vertex deletion clique`, `Stable-Π`, `Free(C4, P4) clique`, `Dabrowski-Lozin-Stacho` DOI, `Alekseev-Farrugia-Lozin 2024–2026`, all clean; caught and discarded a bogus AI-suggested SFU item ID `8427` [MFA thesis] and bogus AI-suggested DOI `10.1016/j.dam.2014.10.034` [read-once contact networks].)*

## 5. Non-VoR OA PDFs `PDFKit`-Scanned (`7` Distinct Non-Self SHA-256 + `1` Self-Deposit)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 | Disposition |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1707_09817v2.pdf` | 25 | 493,248 | 86,467 | 84,974 | `aceee9434d17a9fc6b35693a9632cd92060e2fd21e26d2dd665750a153204dfa` | Dabrowski et al. (updated Aug 31, 2026); cites `Stable(TP)` = `NPC` only |
| `ax_1712_02447v1.pdf` | 9 | 221,820 | 32,647 | 32,321 | `20f965b2f74bdb44f1b632f581f52685e4eeb1232297407f782905057dc4e018` | Colouring $(2P_2, H)$-free / $(P_5, H)$-free — `0` hits |
| `ax_2105_09566.pdf` | 19 | 636,723 | 60,444 | 59,256 | `0f2c3722d2fdfd8b45226e629f15f2b369e6a4ac64ac528dc022d17e5010917a` | Bathie–Bousquet–Pierron (2021, edge modification kernels) — `0` hits |
| `ax_2610_23965v1.pdf` | 8 | 260,909 | 12,660 | 12,302 | `5e86c5f541b65083b2dfacab6713df979594e8fb38b1f7f471e86d1c7f1ddc09` | Chain partitioned probe graphs (Oct 2026) — `0` hits |
| `lipics_esa_2018_50.pdf` | 14 | 507,158 | 46,759 | 45,908 | `95dac86cfb000ba1536b9aa577e7c679e15e12994ef0d4d8b40ea86eecc4a922` | Jelínek–Opler–Valtr (`ESA 2018`, OA version of `s00453-024-01220-9`) — cites `dmtcs.311` as bg only |
| `lipics_ipec_2021_8.pdf` | 14 | 715,624 | 46,117 | 45,386 | `6578c22a9411854cfaa2758cbc7b3a008b7045f517334b341bbede301dc2b23e` | Published `2105.09566` (`IPEC 2021`) — `0` hits |
| `lipics_isaac_2020_40.pdf` | 13 | 661,916 | 41,025 | 39,845 | `94af4b67c288ebdf760883c026783cb0ff3ee314f052380b6a3634633eea058b` | Tamura–Ito–Zhou (`ISAAC 2020`) — FPT minimization, cites `dmtcs.311` as bg only |
| **Non-self total (`7` PDFs)** | **`102`** | **`3,497,398`** | **`326,119`** | **`319,992`** | — | **`0` resolving hits (`0` overlap w/ VoR or `math/0306178v1`)** |
| Self-deposit `ax_math0306178v1.pdf` | `9` | `130,302` | `19,064` | `18,611` | `3e1726472654e3577f99254eb33af89188d735cc8798037e213b724039b7829d` | Author arXiv `v1` (distinct from VoR) |
| **Incl. self-deposit (`8` PDFs)** | **`111`** | **`3,627,700`** | **`345,183`** | **`338,603`** | — | **Strictly disjoint from VoR** |

## 6. Disclosed Residuals & Hygiene

- **Rate-limited / unavailable APIs:** Crossref (`429`, stopped), OpenAlex search (`429`, stopped), OpenAlex `filter=cites:` (skipped; `1` `2026` citation on `W2108600038` not individually enumerated), Semantic Scholar `/citations` (`429`, stopped; `scout-4` prior enumerated `21/21`), `wrap.warwick.ac.uk` timeout.
- **Closed-access / uninspected works (important for G3 / human check):** `Dabrowski–Lozin–Stacho 2015` (*DAM* **182**:104–114; note `scout-4`'s `10.1016/j.dam.2013.07.001` unverified and web-suggested `10.1016/j.dam.2014.10.034` is a *different* paper), `Dabrowski 2012` Warwick PhD thesis, `Stacho 2008` SFU PhD thesis (`item/8427` was a wrong MFA thesis, discarded), `Hell 2014` (*EJC* `10.1016/j.ejc.2013.06.043`, ScienceDirect not bypassed), `Subramanian 2020` (`10.1007/978-3-030-64843-5_53` / *DMAA* 2022), `Dukes–Lowdon–MacGillivray 2014`; `DBLP`, `ECCC`, `MathSciNet`, `Google Scholar` not directly queried.
- **Unmodified:** `TARGET.md`, `verify.py`, `PROOF.md` (if being promoted concurrently), and all prior `notes/` untouched; `0` commits/pushes; `0` `__pycache__`. `/tmp/alek311_g2` deleted after programmatic 64-hex SHA verification.
- **Scope:** Gate 2 novelty and VoR check only — does not audit the mathematical proofs in `notes/pro-attack-audit-2.md` / `notes/verify_attack_audit2.py`.
