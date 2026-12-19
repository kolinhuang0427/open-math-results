# Gate 3 Novelty Receipt — `okamoto-2009-matchings-ordered`

- **Timestamp (UTC):** `2026-12-14T07:43Z`
- **Checker:** `gate-3`
- **Verdict:** **PASS** (Fresh pre-report Gate 3 check following blind Pro audit **PASS** by `audit-c-1` `#1618` and Gate 2 **PASS** [`notes/novelty-gate2.md`, `2026-12-14T07:25Z`]: **`0` prior resolutions** of `#Matchings` ($\mu(G)$, all matchings — not just `#PM`) on **any** of the four Okamoto–Uehara–Uno *WG 2009* classes across untruncated `origin/main:RESULTS.md` [`11,049` lines, `d25baaff`] & `targets/` [`1,905`], `429` snapshots [post-Sweep-318 `#1570`], `hexagonmath` [`3,853`], live `isitsolved`, `OC` [`OUU09_26=12`, `2609.18132=0`, zero delta], `S2 OUU09_26=21/21` [all verified in Gate 2], full TeX scan of `2609.18132v1` [`#PM` only], live zero-`429` `gh api`, and fresh web search!)
- **Exact statement checked:** Yoshio Okamoto, Ryuhei Uehara, & Takeaki Uno, *"Counting the Number of Matchings in Chordal and Chordal Bipartite Graph Classes"*, *WG 2009*, LNCS **5911**:296–307 (true DOI **`10.1007/978-3-642-11409-0_26`**, **not** `_27`; `matchchordal.pdf` p. 2): `#P`-completeness of counting all matchings $\mu(G)$ on (1) **bipartite permutation graphs** (= monotone), (2) **interval bigraphs**, (3) **proper/unit interval graphs**, and (4) **interval graphs**. *(Explicit preprint dependency to disclose in `RESULTS.md`: invokes Chenghua Liu, `arXiv:2609.18132v1`, Sept. 16, 2026, Thm. `thm:word-hard` for `#IS <=_T PairEval` — not yet peer-reviewed!)*

## Fresh Gate 3 Checks Run (`2026-12-14T07:42Z–07:43Z`, delta since Gate 2 `07:25Z`)

1. **Untruncated `origin/main:RESULTS.md` (`git fetch origin main`, `07:42Z`, `11,049` lines, `d25baaff`):** `2609\.18132|matchchordal|11409-0_26|proper interval.*match|bipartite permutation.*match|interval bigraph.*match` = **`0`**.
2. **Live `isitsolved` API (`07:42Z`, `EXIT=0`):** `2609.18132` = **`0`**, `matchchordal` = **`0`**, `11409-0_26` = **`0`**.
3. **Refreshed Citation Graphs (`OC`, `200 OK`, `07:42Z`):** `10.1007/978-3-642-11409-0_26` = **`12`** (zero delta since Gate 2), `10.48550/arXiv.2609.18132` = **`0`** (zero delta). All `21/21` `S2` + `12/12` `OC` citers (`22` unique) verified orthogonal in Gate 2 (`07:25Z`, incl. `2609.18132v1` full TeX scan, `2507.08541v2`, `2401.03924v1`, `2210.15014v1`, `2101.01997v1`, `1705.05790`, `10.5802/afst.1469`, `1501.07725`).
4. **Zero-`429` Live GitHub API (`07:42Z`):** `"2609.18132"` `is:issue`/`is:pr` = **`0/0`**, `"matchchordal"` code = **`0`** (Gate 2 also confirmed `open-goat`/`1337` = `0/0`, `CDA#49`/`agent01`/`ESA.json`/`SIDMA.json` orthogonal).
5. **Fresh Live Web Search (`google_search`, `07:42Z`):** `4` queries (`"Solving Matching Problems Efficiently in Bipartite Graphs" "IWOCA"`, `"10.1007/978-3-319-19315-1_12"`, `"Okamoto" "Uehara" "Uno" "bipartite permutation" "matchings" 2025 OR 2026`, `"counting matchings" "unit interval" 2025 OR 2026`): **`0`** prior resolutions.
6. **Prior Gate 2 Baseline (`2026-12-14T07:25Z`, `18` min prior):** `429` local snapshots (post-Sweep-318 `#1570`, `0` hits), `hexagonmath` (`3,853`, `6` orthogonal), `tools/arxiv_fetch.py` (`ordered matchings` + `#matchings interval`, `0` resolutions).

## Honest Coverage Gaps

- **Djelloul (*IWOCA 2014*, `10.1007/978-3-319-19315-1_12`, `conf/iwoca/Djelloul14`, *"Solving Matching Problems Efficiently in Bipartite Graphs"*):** paywalled LNCS chapter; `dblp` confirms entry, web snippets remain empty (title targets general bipartite matching algorithms, low collision risk; disclose honestly in `RESULTS.md`).
- *Factors and Factorization* (`10.1201/b16132-32`) snippet empty; `10.5802/afst.1469` (Dyer–Müller 2015) verified via *SIDMA 2019* citations/abstract (approximate switch chain, not exact `#Matchings`).
- `S2 ARXIV:2609.18132` returned `429` (`OC=0` live); CrossRef (`429`), OpenAlex shared-IP (`429`), and DBLP API (Anubis) were unavailable.
- `ordered matchings` arXiv hits `21–40` (pre-2024), `pequalnp.com` SPA internals (`open-goat` API `0`), non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
