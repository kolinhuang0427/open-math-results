# Gate 2 Novelty Receipt — `am-1310.2775-pos-bags`

- **Timestamp (UTC):** `2026-12-13T10:11Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#791`: **ZERO prior counterexamples to Conjecture 9** found across `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py` [`313` files], live arXiv `1310.2775v1`, **`S2 ARXIV:1310.2775` = `0`**, `OC` = `0`, Hadrien Mélot's UMONS publication page & DBLP through 2026, `gh api search/code`, and web search!)
- **Exact statement checked:** Romain Absil & Hadrien Mélot, *On price of symmetrisation*, `arXiv:1310.2775v1` (Oct 10, 2013), `pos.tex` L405–424 `Conjecture 9` (`conj:price-trans`): **DISPROVED** for all `n >= 20` via the explicit infinite family `F_n` (`P^-(F_n) = (n^3 - 6n^2 + 17n - 15)/3 ~ n^3/3 > ((2 sqrt(2) - 1)/6) n^3 + O(n^2)`) and for all `13 <= n <= 19` via explicit 1-arc extensions (`G_13 = H_13(5) U {(7,5)}`, `484 > 482 > 468`). *(Does not refute `n <= 10` or `n in {11, 12}` or determine the global maximum.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`10:10Z`), `novelty_grep.py` (`313` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`0/313` lines in `novelty_grep.py`; `isitsolved` matches are BMM reflection groups / copulas / Laguerre).
2. **Live arXiv API (`10:10Z`):** `1310.2775v1` (`2013-10-10T11:22:45Z`) remains latest version (no DOI / journal_ref).
3. **Citation Tracking (`S2` retry resolved cleanly!):**
   - **`S2 ARXIV:1310.2775/citations`: `200`, count = `0`!**
   - **`OC doi:10.48550/arXiv.1310.2775`: `0`!** (verified at Gate 1)
   - **Hadrien Mélot's UMONS publication page (`staff.umons.ac.be/hadrien.melot/pubsfr.html`) & DBLP (`2013–2026`):** lists `Digenes` (2012) and subsequent undirected/chemical/PHOEG papers through 2026 — zero follow-up papers on price of symmetrisation!
4. **GitHub Code Search (`gh api search/code`, `10:10Z`):** `"1310.2775"` (`133`, arXiv meta/SKEMPI/CP-ABE/game-data noise), `"price of symmetrisation" OR "price of symmetrization"` (`0`), `repo:open-goat/pequalnp-proofs "1310.2775"` (`0`).
5. **Web Search (`google_search`, `10:10Z`):** `"price of symmetrisation" OR "price of symmetrization" "Absil" OR "Mélot" OR "Melot"`, `"1310.2775" OR "Romain Absil" "Hadrien Mélot" "transmission" OR "Wiener" OR "bag"` -> `0` prior counterexamples.

## Coverage Gaps (re-check at Gate 3)
- Unindexed university theses (e.g., Romain Absil's master/PhD work in French if not on arXiv/UMONS staff list), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
