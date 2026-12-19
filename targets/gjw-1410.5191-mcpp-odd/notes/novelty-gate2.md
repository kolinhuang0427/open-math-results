# Gate 2 Novelty Receipt — `gjw-1410.5191-mcpp-odd`

- **Timestamp (UTC):** `2026-12-13T08:53Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#660`: **ZERO prior `para-NP`-completeness / `NP`-completeness / `XP` / `FPT` resolutions** for `MCPP` parameterized by number `k` of odd total-degree / non-even vertices found across *ESA 2015* [`19` S2 citers], *SIDMA 2016* [`27` S2 citers], `4` HTML scans, **Rolf Fest July 21, 2026 Open Question 6** [explicitly reaffirmed OPEN 4.7 months ago!], `origin/main` & `RESULTS.md`, `hexagonmath` [`3,593`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Gregory Gutin, Mark Jones, & Magnus Wahlström, *Structural Parameterizations of the Mixed Chinese Postman Problem*, `arXiv:1410.5191v3` / *ESA 2015* (`doi:10.1007/978-3-662-48350-3_56`) / *SIAM J. Discrete Math.* **30**(4):2177–2205 (2016, `doi:10.1137/15M1034337`), §6 L1043 (originally van Bevern–Niedermeier–Sorge–Weller 2015; reaffirmed open at *Rolf Fest* July 21, 2026, Open Question 6): **unweighted `MCPP` is `NP`-complete on simple, strongly connected mixed graphs of max total degree `8` with exactly `k` non-even vertices for EVERY fixed even `k >= 2`** (`para-NP`-complete; kills both `FPT` and `XP` unless `P = NP`). *(Planar / max-degree-3 `MCPP` at fixed `k = 2` excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`08:51Z`):** Only unrelated `gutin-kim-0805.3901-xp-gadget` (`RESULTS.md` matches on `non-even` are `BQP_p` and even Delta-matroids); **`0` hits** for `1410.5191`, `MCPP`, `Chinese Postman`, or `van Bevern`.
2. **`novelty_grep.py` (`298` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,593` works, `08:51Z`):** `0` relevant hits (single substring match `2612.00701` matched `non-even`).
3. **Live arXiv API (`08:51Z`):** `1410.5191v3` (`2015-01-25T10:35:57Z`) remains latest version.
4. **Rolf Fest July 21, 2026 Program (`rolffestprogram-pdf.pdf`, verified via Google snippet `08:51Z`):** Open Question 6 explicitly asks: *"Question: Is Mixed Chinese Postman in XP or even FPT wrt. the number of odd-degree vertices?"* (citing van Bevern et al. 2015).
5. **Exhaustive Citation Tracking (*ESA 2015* & *SIDMA 2016*):**
   - `CR ESA15` (`10.1007/978-3-662-48350-3_56`): `9`, `OC`: `8`, `S2 DOI`: **`19` titles inspected**.
   - `CR SIDMA16` (`10.1137/15M1034337`): `16`, `OC`: `29`, `S2 DOI`: **`27` titles inspected** (top `25` printed through 2017; `26`–`27` older 2015–2016).
   - **HTML scanned (`4` arXiv citers):** `2606.31560` (*Directed Low Diameter Decomposition*, 2026), `1707.06503` (*2-Arc-Colored Digraphs*), `1512.06283` (*Edge-colored multigraphs*), `1607.00945` (*Width, depth and space*) — **ALL `4/4` gave `0` hits** for `non-even` and `para-NP`.
   - `2201.12790` (*Solving Routing Problems via Important Cuts*, 2022) has no arXiv HTML (`404`), and predates *Rolf Fest* July 2026 OQ6 reaffirming the problem remains open.
6. **GitHub Code Search (`gh api search/code`, `08:51Z`):** `"1410.5191"` (`127`, financial/phase-diagram/weekly arXiv noise), `"Mixed Chinese Postman" "non-even"` (`0`), `"Mixed Chinese Postman" "para-NP" OR "odd-degree" OR "odd degree"` (`0`), `repo:open-goat/pequalnp-proofs "1410.5191"` (`0`).
7. **Web Search (`google_search`, `08:51Z`):** `"Mixed Chinese Postman" "non-even" OR "odd-degree" OR "odd vertices" "NP-complete" OR "FPT" OR "para-NP"`, `"1410.5191" OR "Gutin" "Jones" "Wahlström" "Mixed Chinese Postman" 2017..2026`, `"Rolf Fest" "Mixed Chinese Postman" OR "van Bevern" "non-even" 2026` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1410.5191/citations` returned HTTP `429` (covered via `S2 DOI:10.1007/978-3-662-48350-3_56` = `19` and `S2 DOI:10.1137/15M1034337` = `27` + `OC` `29`).
- `2201.12790` PDF (no HTML, predates *Rolf Fest* 2026 OQ6) and non-arXiv 2017 thesis *Polynomial and FPT algorithms for Chinese Postman, packing and acyclicity* were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
