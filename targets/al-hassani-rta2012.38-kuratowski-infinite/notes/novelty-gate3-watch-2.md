# Gate 3 Novelty Audit — `al-hassani-rta2012.38-kuratowski-infinite` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior formal proofs of infiniteness for generalized Kuratowski variants `{2}`, `{3}`, `{4}` found; **100% citation closure across all 3 graphs** — `OA 19/19`, `S2 11/11`, `OCv2 1/1`, closing G2 `OA` & `S2` residuals completely — plus direct `PDFKit` confirmation of `Mahesar 2014` PhD thesis [198 pp.] and `ARW 2012` [72 pp.])
- **Reviewer:** `watch-2` (independent of author `scout-1`, G1 `check-1`, G2 `watch-3`, prescreen `scout-4`, and `audit-3`; `watch-3` excluded)
- **Timestamp (UTC):** `2026-12-25T11:04:12Z` – `2026-12-25T11:06:41Z`
- **Target:** `targets/al-hassani-rta2012.38-kuratowski-infinite/` (*RTA 2012*, *LIPIcs* **15**:38–52, `doi:10.4230/LIPIcs.RTA.2012.38`, `CC-BY-NC-ND 3.0`, §6 p. 50 Table 1)
- **Audit verdict received:** `PASS` (Pass-2, `audit-3`, `#2298`)
- **Claimed settlement:** **`YES`** — explicit shift-invariant $\mathbb{Z}$-indexed poset models $P_2, P_3, P_4$ proving $|S/{\equiv}| = \infty$ for variants `{2}` ($c-=-i$), `{3}` ($i-=-c$), and `{4}` ($c--=--c$) via pairwise distinct chains $(--ci)^r$, $(--ic)^r$, $(--ici)^r$ ($r \ge 0$).

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-3.md`, `prescreen-scout-4.md`).
- `tools/novelty_grep.py "RTA.2012.38" "al-hassani" "Al-Hassani" "kuratowski" "Mahesar" "interior-closure"`: **`0 lines across 0/682 files`**.
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — **`0` hits** (`kuratowski`, `closure`, `complement`, `al-hassani`, `hassani`, `mahesar`, `sacerdoti`, `sorge`, `rta`, `ciraulo`, `bowron`, `pseudocomplement`).

## 2. Citation Graph Closure (`OA` 19/19, `S2` 11/11, `OCv2` 1/1)
- **`OpenAlex` (`W2105496053`, `doi:10.4230/LIPIcs.RTA.2012.38`):** **`HTTP 200`, `cited_by_count=19`, `19/19` returned** (closes G2 `OA` residual completely):
  - `14` entries = Giovanni Sambin (2025), *Positive Topology: A New Practice in Constructive Mathematics* (Oxford Univ. Press, `10.1093/9780191746796.001.0001` book + 13 chapters `.003.0001`–`.003.0013`) — constructive pointfree topology, paywalled (topic checked via `search_web`).
  - `1` = `Mahesar 2014` PhD thesis (`W71006734`) — **downloaded & `PDFKit`-scanned below!**
  - `1` = `ARW 2012` proceedings (`W1567243393`) — **downloaded & `PDFKit`-scanned below!**
  - `1` = `Bowron 2023` (`10.1016/j.topol.2023.108703`, *Boundary-border extensions of the Kuratowski monoid*) — classical GE monoid (`arXiv:2210.10928` checked in G2 & `search_web`).
  - `1` = `Sorge 2014` (`10.1007/978-3-319-13770-4_2`, *AISC 2014* invited talk, 2-page overview, paywalled; checked via `search_web`).
  - `1` = `Ellerman 2013/14` (`10.1093/jigpal/jzt036`, *An introduction to partition logic*, OUP PDF returned `HTTP 403`, skipped without bypass).
- **`Semantic Scholar` (`DOI:10.4230/LIPIcs.RTA.2012.38`):** **`HTTP 200`, `11/11` returned** (closes G2 `S2` residual completely): overlaps `OA` on Sambin 2025, Bowron 2022/23, Sorge 2014, Mahesar 2014, Ellerman 2014; adds:
  - `Bowron 2025` (`arXiv:2504.14475`, *Kuratowski Monoids on Posets*) — already `PDFKit`-scanned in G2 (16 pp. clean).
  - `Ciraulo 2025` (`10.4115/jla.2025.17.fds1`, *J. Log. Anal.* 17:FDS1) — already `PDFKit`-scanned in G2 (27 pp. clean).
  - `Jouannaud & Li 2012` (`10.4230/LIPIcs.CSL.2012.350`, also `OCv2 1/1`) — already `PDFKit`-scanned in G2 (16 pp. clean).
  - `Przemska 2020` (`10.1515/ms-2017-0365`, *Mathematica Slovaca*, *The lattices of families of regular sets in topological spaces*) — checked via `search_web`, distinct regular-set lattices.
  - `Franklin, Kawamura, Nemoto, Kapron 2023` (`CorpusId:263164619`, *Computability, Continuity, Constructivity*) — workshop volume/overview, distinct.
  - `Bowron 2022` (`CorpusId:253018502`, *The Closure-Complement-Boundary Theorem in Topological Spaces*) — classical boundary extension, distinct (checked via `search_web`).
- **`OpenCitations v2`:** `HTTP 200`, `1` (`10.4230/lipics.csl.2012.350`).
- **`Crossref`:** `HTTP 404` (expected for *LIPIcs*).

### Full-Text `PDFKit` Scans (New in G3: 270 pp. + G2's 59 pp. = 329 pp.)
1. **`mahesar14.pdf`** (`https://etheses.bham.ac.uk/5023/1/Mahesar14PhD.pdf`, `1,343,903 B`, **198 pp.**): **verbatim confirmation** on PDF p. 164 (printed p. 152, Table 11.2: `{2}` `(−−ci)*`, `{3}` `(−−ic)*`, `{4}` `(−−ici)*`): *"Up to this point, we have proved formally only the infinite subgraph of the general case... Thus the formal proof for these cases is still outstanding."* And PDF p. 176 (printed p. 164, §13.3): *"generalized case with additional axiom 2 or 3 or 4 only given in Chapter 11 are still outstanding and further investigation is need for these cases."*
2. **`arw12.pdf`** (`https://pure.manchester.ac.uk/ws/files/33531030/FULL_TEXT.PDF`, `4,863,076 B`, **72 pp.**): 2012 *ARW 19* proceedings containing Al-Hassani et al.'s concurrent extended abstract (pp. 66–67); no proof for `{2}`, `{3}`, `{4}`.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"RTA.2012.38"`, `"Al-Hassani"`, `"Mahesar"`, `"Kuratowski"`, `"closure-complement"` | `0` / `1` unrelated (`fe7ad0688e68`) / `0` / `1` unrelated (`IIS-C-3593`) / `0` relevant (top of `3+1+46` unrelated) |
| `lefttosolve.com/api/search` | `"RTA.2012.38"` (`14`), `"kuratowski"` (`24`), `"closure-complement"` (`46`), `"al-hassani"` (`18`), `"mahesar"` (`0`) | `0` relevant (top hits include `arxiv-2504.14475` already scanned in G2; rest unrelated) |
| `hexagonmath.org/api/v1/works` | `"RTA.2012.38"`, `"kuratowski"`, `"closure-complement"`, `"al-hassani"` | `0` / `1` (planar 8-coloring) / `0` / `0` |
| `Zenodo` | `"RTA.2012.38"` (`0`), `"Kuratowski" "closure-complement"` (`64`), `"Al-Hassani" "Kuratowski"` (`133`), `"Mahesar" "Kuratowski"` (`114`) | `0` relevant (top hits unrelated) |
| `Figshare` | `"RTA.2012.38"` (`10`), `"Al-Hassani" "Kuratowski"` (`0`), `"closure-complement" rewriting` (`10`) | `0` relevant |
| `DataCite` | `10.4230/LIPIcs.RTA.2012.38`, `"Kuratowski" "Term Rewriting"`, `"Al-Hassani" Kuratowski`, single-DOI endpoint | **Timeout (`HTTP -1` / curl 28)** — disclosed residual (also timed out in G2) |
| `HAL` | `"RTA.2012.38"`, `"Kuratowski" "closure-complement"`, `Al-Hassani Kuratowski` | `0` / `0` / `0` |
| `GitHub` (`repos` + `issues`) | `"RTA.2012.38"`, `"Al-Hassani" kuratowski`, `"closure-complement" "axiom 2"` | Repos `0`/`0`/`0`; Issues `0`/`0`/broad match on `"2"` (`27.8M`, ignored) |
| `arXiv API` | `kuratowski AND "closure-complement"` (`6`), `kuratowski AND "term rewriting"` (`0`), `(au:Ciraulo OR au:Bowron) AND kuratowski` (`2`), `au:"Al-Hassani" AND kuratowski` (`0`) | All `6` checked (`2504.14475` scanned in G2; `2005.13009` in G2; `1907.08203`, `1803.00516`, `1508.07703` abstracts fetched & verified distinct; `0405401` predates 2012) |
| `search_web` | 7 targeted queries (`RTA.2012.38`/Mahesar/Al-Hassani, Bowron 2025, Ciraulo 2025, Przemska 2020, Sorge 2014, Sambin 2025, Bowron 2022) | `0` prior formal proofs for `{2}`, `{3}`, `{4}` surfaced |

## 4. Disclosed Residuals
1. `DataCite` timed out on all 3 query calls and the single-DOI lookup (`curl` exit 28; also timed out in G2).
2. `Ellerman 2013/14` (`10.1093/jigpal/jzt036`) OUP PDF returned `HTTP 403` (skipped without bypass).
3. Paywalled / unread full texts of secondary citers (topics verified via `search_web`/abstracts): Sambin 2025 OUP book/chapters (`10.1093/9780191746796.001.0001`), Sorge 2014 (*AISC 2014*), Przemska 2020 (`10.1515/ms-2017-0365`), Bowron 2022/2023 (`CorpusId:253018502` / `10.1016/j.topol.2023.108703`), Franklin et al. 2023 (`CorpusId:263164619`).
4. `Crossref` `HTTP 404` (expected for *LIPIcs*); `isitsolved` top-20 display cap on broad `"closure-complement"` (`46` reports); `DBLP` / `ECCC` skipped (Anubis PoW).
5. `TARGET.md` explicitly excludes Table 2 finite cases (already verified in `Mahesar 2014`), Conjecture 5 (p. 42), and full classification of $S/{\equiv}$ beyond infiniteness.

*(Target files untouched; `/tmp/alhassani_g3` deleted after verification.)*
