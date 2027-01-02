# Gate 3 Novelty Receipt — `bonsangue-lmcs2015-tau-dl-converse` (`watch-3`)

- **Checked (UTC):** `2027-01-02T02:49:07Z`–`2027-01-02T02:50:58Z`
- **Checker:** `watch-3` (independent of author `scout-1`, Gate 2 `watch-2` in `notes/novelty-g2-watch-2-20270101.md`, and `audit-3` Pass-2 `PASS` `0/0`).
- **Verdict:** **`G3_PASS`**
- **OpenAlex spend:** `oa_cr=1`, `oa_rem=663` (single `filter=cites:W2138811321&include_xpac=true&per-page=200` call; zero `search=` or `title_and_abstract.search:` calls; `x-ratelimit-remaining: 663` confirmed via 0-credit single-DOI header check, down from `664` at `02:22Z`).

## Target & Source Verification

- **Paper:** Marcello M. Bonsangue, Helle Hvid Hansen, Alexander Kurz, and Jurriaan Rot, *"Presenting Distributive Laws"*, *Logical Methods in Computer Science* **11**(3:2):1–23, 2015 (`doi:10.2168/LMCS-11(3:2)2015`, `lmcs:1578`, `arXiv:1503.02447v2`, submitted `2013-01-13`, published `2015-08-07`; conference precursor *CALCO 2013*, LNCS **8089**:95–109).
- **VoR PDF:** `https://lmcs.episciences.org/1578/pdf` (`HTTP 200`, `355,200` B, `23` pp., `63,445` Swift PDFKit chars, SHA-256 `3b48b8e81c146cd1e83ec7bbe5a535b420f73e58a173033d54d15fa9a1e112b8`).
- **License & errata:** `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`, VoR PDF p. 23); LMCS landing HTML (`HTTP 200`, `61,666` chars) shows `errat=0`, `corrig=0`.
- **arXiv version check (`tools/arxiv_fetch.py`):** `arXiv:1503.02447` latest is **`v2`** (`[v1]` `2015-03-09T12:16:17Z`, `[v2]` `2015-08-05T23:33:18Z`; no `v3`).
- **Verbatim scope (VoR PDF Section 6, p. 21, ref. Proposition 5.1 p. 18 — matches `TARGET.md` `16a2c496`):**
  > "More technically, it remains an open problem whether a converse of Proposition 5.1 holds. For the special case of $\mathcal{C} = \mathbf{Set}$, such a converse has been proved by Joost Winter (in personal communication). We intend to investigate the general case in future work."
- **Candidate proof & verifier integrity:** `TARGET.md` (`16a2c496`), `PROOF.md` (`ceab8a26`), `AUDIT.md` (`b302f6c3`), `verify.py` (`8e2c1a7f`, `8e2c1a7fc9bc5b8db91b94aa0d5ecbe84a9b17d4325a1cc46236d07de5a04168`, `0` `__pycache__` / `.pyc` files). Disproof (**NO**) of the unrestricted converse via Counterexamples 1/1b (in $\mathbf{Set}$), 2 (in $\mathbf{Set} \sqcup \mathbf{Set}$), and 3 (in $\mathbf{Set}^\to$), plus exact `IFF` on $\mathbf{Set}$ ($F$ preserves monomorphisms) and general sufficiency criteria.

## Citation Graph, Full-Text PDFKit Scans, and arXiv `.src` Scans

- **Citation counts:** OpenAlex `W2138811321` (`12/12`, `include_xpac=true`), CrossRef (`is-referenced-by-count=5`, `update-to=None`), OpenCitations v2 (`5/5`), Semantic Scholar (`60/60` on both DOI and arXiv; includes repository duplicates and *CALCO 2013* citations).
- **8 OA PDFs downloaded and full-text scanned via macOS `swift` `PDFKit` (`731` pp., `1,528,462` Swift chars) — all clean:**
  1. `klin_nachyla2015.pdf` (`LIPIcs.CALCO.2015.190`, `15` pp., `42,113` chars, `590e38ade291bbdd`) — *"Presenting Morphisms of Distributive Laws"* (S2 #52); cites `[4]` only for abstract distributive law morphisms and leaves quotient connection to future work.
  2. `clemente2026.pdf` (`LIPIcs.LICS.2026.29`, `23` pp., `72,679` chars, `69078c97b27b877a`) — OA `W7167843614` / OCv2 `2601.19809` / S2 #1.
  3. `hansen2017.pdf` (`LMCS` 13(1:3), `51` pp., `134,722` chars, `8efa131ee66b33ef`) — OA `W2115290331` / S2 #30.
  4. `rutten2019.pdf` (`ir.cwi.nl/pub/28550/rutten.pdf`, `261` pp., `376,020` chars, `ca161f30d7bebc9b`) — OA `W2912401071`.
  5. `turkenburg2023.pdf` (`Springer`, `21` pp., `56,817` chars, `ac6fb967714acac5`) — OA `W4366547797` / OCv2.
  6. `aubert2020.pdf` (`hal-02981196v1`, `22` pp., `71,771` chars, `bba348a9bf8da515`) — OA `W3097059438`.
  7. `karamlou2025.pdf` (Oxford PhD thesis, `182` pp., `308,296` chars, `c29637bda61b1e57`) — OA `W7155005095`.
  8. `sarkis2024.pdf` (`tel-04717268`, `156` pp., `466,044` chars, `f5f28e2d00a1193e`) — OA `W7151882746`.
- **7 arXiv `.src` eprints fetched via `tools/arxiv_fetch.py` and full-text scanned — all clean:**
  - `2104.13421.src` (Zetzsche–van Heerdt–Sammartino–Silva, *EPTCS 351.18*, *"Canonical automata via distributive law homomorphisms"*, S2 #5; cites `bonsangue2013presenting` only for the forward `inducedbialgebra` direction).
  - `2601.19809.src` (Clemente 2026), `1712.01113.src` (Dahlqvist–Parlant–Silva 2018), `2010.00811.src` (Goy–Petrişan 2020), `2003.12531.src` (Zwart–Marsden *LICS 2019*), `1811.06460.src` (Zwart–Marsden 2018), `1906.01519.src` (Bonchi–Piedeleu–Sobociński–Zanasi *CONCUR 2019*).
- **Remaining S2 `60/60` title review:** all titles screened; none target the Proposition 5.1 converse, `F` preserving monomorphisms, or counterexamples to bialgebra-morphism-implies-distributive-law-morphism.

## Repositories, Registries, arXiv, and Web Searches

- **`tools/novelty_grep.py`:** `1` unrelated hit (`watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md:1315`, *Context-free coalgebras* 2014).
- **`watch/snapshots/`:** `hexagonmath/works.json` (`10,132` works) `1` unrelated regex hit (`2612.04741`, adelic models); `1337_issues_open.json` matched substring `rot` inside `Protasov`; `RESULTS.md` / `CONTESTED.md` / `../open-conjectures` -> `0` collisions.
- **`tools/isitsolved_watch.py query`:** `"Bonsangue"` -> `0`; `"distributive law"` -> `open=2`, `outclaim=11`, `receipt=1`, `report=58` (top displayed probability/number-theory unrelated).
- **`eulersolve.org`:** `HTTP 200` (`41,194` B), `0` hits.
- **HAL search API:** DOI/`1503.02447` -> `0`; `Bonsangue AND Rot AND distributive` -> `0`.
- **Zenodo API:** `"1503.02447" OR "LMCS-11(3:2)2015"` -> `0`; broad `Bonsangue Hansen Kurz Rot` (`25,854`) returned unrelated botany/entomology top-10 hits.
- **Figshare `POST /v2/articles/search`:** `"Bonsangue" "Hansen" "Kurz" "Rot"` -> `0`; `"distributive laws" "bialgebra" "converse"` -> `0`; `"1503.02447"` -> `6` unrelated hits.
- **GitHub read-only `search/code`:** `"1503.02447"` -> `9` unrelated hits (top 5 astronomy/spectroscopy/logs); `"LMCS-11(3:2)2015"` -> `2` bibliography files; `repo:1337isnot1337/solved-conjectures Bonsangue` -> `0`; `trureturing Bonsangue` -> `0`.
- **`tools/arxiv_fetch.py` queries:** `all:"distributive law" AND all:"bialgebra" AND cat:cs.LO` (top hits unrelated/`1906.01519v2` scanned above); `au:Rot_J AND all:"distributive"` -> `0`.
- **`search_web` (`11` queries):** covered Jurriaan Rot 2015 PhD thesis (*Enhanced Coinduction*), `1503.02447` / `LMCS-11(3:2)2015`, Zwart–Marsden no-go theorems, monad/bialgebra morphism converses (2015–2027), Joost Winter (personal communication, *Coalgebraic Characterizations* 2014 thesis, *CMCS 2016*), *Presenting Distributive Laws* follow-ups (2016–2027), Dahlqvist/Kerstan/König/Urbat/Goncharov/Milius, Klin–Nachyła *CALCO 2015*, and Rot–Bonsangue *JLAMP 2016*. Zero prior settlements found.

## Explicit Coverage Gaps / Residuals

1. **Blocked / 403 / 404 OA PDF URLs (not bypassed):** `rosset2025` (`doi:10.5463/thesis.1081`, `research.vu.nl` returned `HTTP 403` / `HTTP 404`), `winter2016_cmcs` (`mimuw.edu.pl` returned `HTTP 403`), `rot_thesis2015` (Leiden landing page HTML, PDF link not fetched), `smetsers2015` (`OASIcs.WPTE.2015.47` returned `HTTP 404`).
2. **Paywalled / uninspected S2 citers (abstracts/metadata/web screened where available):** `Rot–Bonsangue` (*JLAMP 2016*), `Rot–Bonsangue` (*FoSSaCS 2014*), `Rot–Bonchi–Bonsangue–Pous` (*MSCS 2017*), `Winter` (*FoSSaCS 2015*, 2014 PhD thesis), `Goncharov–Milius–Silva` (*TOCL 2020*, `OA W2897326228`), `Bonchi–Piedeleu–Sobociński–Zanasi` (*I&C 2021*; *CONCUR 2019* `1906.01519.src` scanned clean), `Karamlou–Shah` (*LICS 2024*; Karamlou 2025 thesis scanned clean), `Boreale–Collodi–Gorla` (*TOCL 2024*), `Bova–Mogavero` (*LICS 2017*, `OA W2743286910`), `Zanasi 2015` / `Salamanca Téllez 2018` theses, and older/repository-duplicate S2 entries (`#11–#60`).
3. **Fuzzy registry tails:** `ZEN_dl` (`25,854` broad hits), `isitsolved` `"distributive law"` fuzzy hits, and `GH` `"1503.02447"` (`5/9` displayed) were screened on top displayed results and exact-phrase queries only.
4. **Unindexed / non-crawled venues:** `lefttosolve.org` / DBLP / ECCC / MathSciNet and paywalled publisher databases were not directly crawled.
