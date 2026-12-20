# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/li-1412.8746-ncips-frege-poly/`
- **Source:** Fu Li, Iddo Tzameret, and Zhengyu Wang, *"Characterizing Propositional Proofs as Non-Commutative Formulas"*, `arXiv:1412.8746v4` (11 Sep 2015; *CCC 2015*, `doi:10.4230/LIPIcs.CCC.2015.412`, pp. 412–432; *SIAM J. Comput.* **47**(4):1424–1462, 2018, `doi:10.1137/16M1107632`), §Conclusions (`Ideal_non-commutative.tex` L2784–2789).
- **Checked UTC:** `2026-12-20T22:03:19Z`–`2026-12-20T22:05:10Z`
- **Role separation:** Author = `scout-1`; Gate 2 = `watch-4` (`notes/novelty-gate2-watch-4.md`); Blind auditor = `audit-2`; Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior polynomial `NCFIPS -> Frege` simulations or Thompson/$K=W^\perp$ non-commutative formula PIT proofs in Frege found across all covered sources; all residuals explicitly disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1412.8746" "16M1107632" "CCC.2015.412" "NCFIPS" "TR26-166" "non-commutative IPS" "noncommutative IPS"`: 1 hit across 248 files (`watch/snapshots/watch-3/eccc-2026-index.md:218`, `TR26-166`, 4 Sep 2026 — verified below).
- `tools/isitsolved_watch.py query`: `"1412.8746"` (`0`), `"NCFIPS"` (`0`), `"Tzameret"` (`1` unrelated: `IIS-C-3482`, `1606.05050` §7 Open Problem 4).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & Citing E-Print `.tex` Scans
- `abs 1412.8746` (`v4`, `2015-09-11`); live queries:
  - `all:"NCFIPS" OR all:"non-commutative IPS" OR all:"noncommutative IPS"` -> `0`.
  - `all:"beyond noncommutativity" OR (all:"Quasi-polynomial Frege" AND all:"IPS")` -> `0`.
  - `all:"1412.8746" OR (all:"non-commutative formula" AND all:"Frege")` -> `1` (`1412.8746v4` itself).
  - `au:Tzameret AND (all:Frege OR all:IPS)` (descending, `14` results): checked top entries (`2610.33938v1` Oct 2026 / LICS 2026, `2605.04544v1` May 2026, `2509.16824v1` Sep 2025).
  - `au:Mukhopadhyay AND (all:Frege OR all:IPS)` (descending): checked `2507.09515v2` (FSTTCS 2025; no arXiv copy of `TR26-166`).
  - `all:"Thompson" AND all:"Frege" AND all:"polynomial"` -> `0`.
- **Freshly fetched & full `.tex`/`.bib` scanned (complementing Gate 2's scans of `2605.04544`, `2506.17210`, `2507.09515`, `2306.02184`):**
  - `2610.33938` (*Meta-Mathematics of Algebraic Complexity*, Garlik–Gryaznov–Lu–Santhanam–Tzameret, Oct 2026 / LICS 2026): cites `LTW18` in `reference.bib` only; **no** poly `NCFIPS -> Frege`.
  - `2509.16824` (*`AC^0[p]`-Frege Cannot Efficiently Prove...*): `0` hits.
  - `2412.20114` (*Functional Lower Bounds in Algebraic Proofs*, Hakoniemi–Limaye–Tzameret, STOC 2024): `main.tex:1127` explicitly states *"Li, Tzameret and Wang [LTW18] showed that IPS over non-commutative formulas is **quasipolynomially equivalent** in power to the Frege proof system."*
  - `2205.07175` (*Simple Hard Instances for Low-Depth Algebraic Proofs*, Govindasamy–Hakoniemi–Tzameret, FOCS 2022): background citation only.
  - `1911.06738` (*Semi-algebraic proofs, IPS lower bounds, and the $\tau$-conjecture*, Alekseev–Grigoriev–Hirsch–Tzameret, SICOMP 2024): background citation only.

## 3. Complete Citation Indexes & Fresh GitHub Check
- **Semantic Scholar (`200 OK`, `next=None` on ALL 3 identifiers!):**
  - `DOI:10.1137/16M1107632`: `14/14` citers (`2605.04544`, `PichS26` `10.1145/3801091`, `2507.09515`, `2506.17210`, `2412.20114`, `2306.02184`, `2205.07175`, `SanthanamT26` `10.1137/21m1447519`, `BussN21` Handbook Ch. 10, `1911.06738`, `Hinde19` QBF thesis, `TzameretC17` determinant identities, `Comput. Complex. Column 2020`, duplicate `PichS` entry).
  - `DOI:10.4230/LIPIcs.CCC.2015.412`: `8/8` (`FlemingKP19`, `GrochowP18`, `LiT18` IJAC, `1607.00443`, `1606.05050`, `1312.6242`, 2 Fu Li summaries/thesis).
  - `ARXIV:1412.8746`: `8/8` (identical to CCC 2015).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - `W2883171272` (`10.1137/16M1107632` = `10.48550/arXiv.1412.8746`): `cited_by_count=21` (`2026:8, 2025:3, 2024:2, 2022:1, 2021:2, 2020:1, 2019:1, 2016:2, 2015:1`).
  - `W2962734785` (`10.4230/LIPIcs.CCC.2015.412`): `cited_by_count=3` (`2026:1, 2019:1, 2016:1`).
  - Checked metadata/OA URLs for `10.1137/21m1447519` (`hdl.handle.net/10044/1/119645`), `10.1145/3801091` (Pich–Santhanam 2026, distinct EF-to-`P!=NP` topic), `10.1137/20m1374523`, `10.1145/3798129.3800721`, `10.1145/3798129.3800865`.
- **OpenCitations v2 (`200 OK`):** `10.1137/16M1107632` -> `6` citers (all in S2 above); `10.4230/LIPIcs.CCC.2015.412` -> `0`.
- **HexagonMath (`200 OK`):** `0` hits across `"1412.8746"`, `"16M1107632"`, `"NCFIPS"`, `"non-commutative IPS"`, `"Tzameret Frege"`.
- **Zenodo (`200 OK`):** `0` hits. **Figshare (`200 OK`):** `0` hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`, closing Gate 2's `GH repos 403` residual!):**
  - `0` repos across all 5 queries (`"1412.8746"`, `"16M1107632"`, `"NCFIPS"`, `"non-commutative IPS"`, `"noncommutative IPS"`).
  - `0` issues on the first 4 queries; `1` hit on `"noncommutative IPS"` -> **`cslib-community/cslib-frontier#12499`** (8 Dec 2026 automated inventory issue), **inspected body & comments**: only separately lists `Noncommutative/{Nisan,HigmanTrick,IntervalDecomposition}.lean` (unrelated; no `NCFIPS -> Frege` simulation).
- **`search_web` (5 queries):** Verified **Chatterjee, Chatterjee, Ghosal & Mukhopadhyay** (`TR26-166`, 4 Sep 2026, *"Quasi-polynomial Frege Simulation of IPS beyond Noncommutativity"*), whose abstract explicitly cites Li–Tzameret–Wang (2018) as a *quasi-polynomial* equivalence and stays *quasi-polynomial* in the partially commutative setting; verified `SICOMP 47(4):1424–1462` (2018); verified `PichS26` (`2312.08163`) and `SanthanamT26` are orthogonal; 0 prior Thompson/$K=W^\perp$ Frege proofs found.

## 4. Disclosed Residuals
- **OpenAlex** `filter=cites:` HTTP `429` (shared IP budget exhausted until `2026-12-21T04:40Z`); post-`04:40Z` audit IDs: **`W2883171272`** (`21`, `2026:8`), **`W2962734785`** (`3`, `2026:1`).
- **CrossRef** direct DOI lookups returned HTTP `429` during this Gate 3 check (metadata previously verified `200` at Gate 1/audit).
- **Unread primary/citing PDFs:** ECCC **`TR26-166`** & **`TR14-169`** (Weizmann maintenance; `TR26-166` abstract verified via `search_web`), paywalled *SIAM J. Comput.* **47**(4):1424–1462 (2018) VoR PDF (`10.1137/16M1107632`), `Buss & Nordström 2021` Handbook Ch. 10, `Li & Tzameret 2018` IJAC, `Fleming–Kothari–Pitassi 2019`, `Hinde 2019` PhD thesis, `Santhanam–Tzameret 2025` (`hdl.handle.net/10044/1/119645`), `Pich–Santhanam 2026` (`10.1145/3801091`), `Comput. Complex. Column 2020`, `Tzameret–Cook 2017`. `dblp` not scraped (Anubis PoW).
