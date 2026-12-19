# Gate 2 Novelty Receipt — `bcr-1110.0341-firefighter-same-level`

- **Timestamp (UTC):** `2026-12-13T11:12Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#892`: **ZERO prior `NP`-completeness or `P`-time resolutions of `b-Save` (`b >= 2`) or `Max b-Save` (`b >= 1`, `S' = leaves` or `V`) on trees with every leaf at the same level** found across *DAM* 2013 `10.1016/j.dam.2012.11.011` [`CR` `30`, `OC` `27`, ALL **`33` S2 citers**], `3/3` high-risk HTML scans, *TCS* 2017, *Networks* 2019, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,631`], `isitsolved`, `novelty_grep.py` [`323`], `gh api search/code`, and web search!)
- **Exact statement checked:** Cristina Bazgan, Morgan Chopin, & Bernard Ries, *The firefighter problem with more than one firefighter on trees*, `arXiv:1110.0341v2` (Oct 3, 2011) / *Discrete Appl. Math.* **161**(7–8):899–908 (2013, `doi:10.1016/j.dam.2012.11.011`), §Conclusion (`dam.tex` L1016): **`b-Save` (`b >= 2`, `S' = leaves`) and `Max b-Save` (`b >= 1`, `S' = leaves` or `V`) are `NP`-complete on rooted trees where every degree-1 vertex lies at exact distance `H` from `s`**. *(Combined `Delta = b+2` + same-level restriction, variable `b(|V|)`, and `2`-approx explicitly excluded; `b = 1` `b-Save` already proved in King–MacGillivray 2010 `10.1016/j.disc.2009.05.007`.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`11:09Z`), `novelty_grep.py` (`0/323`), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,631` works):** `0` relevant hits.
2. **Exhaustive Citation Tracking (`10.1016/j.dam.2012.11.011`):**
   - `CR DAM13`: **`30`**, `OC DAM13`: **`27`**, **`S2 DAM13`**: **`33` works** — ALL 33 titles inspected!
   - **Full-text HTML scanned (`3` highest-risk arXiv citers; `2306.12575` has no HTML):**
     - **`1902.02159`** (*Firefighting on Trees*): `b-save: 0, NP-complete: 0` (only symmetric trees where vertices at the same level share degree).
     - **`1310.2322`** (*The Firefighter Problem: A Structural Analysis*): `same level|same depth: 0, b-save: 0`.
     - **`1601.00271`** (*Firefighting on Trees Beyond Integrality Gaps*): `b-save: 0, NP-complete: 0` (LP rounding / integrality gaps).
   - **Key non-arXiv citers checked via web:** **Chlebíková & Chopin (*TCS* 676:42–51, 2017)** (`pw <= 3`, `pw + Δ`, co-bipartite — does not treat same-level leaves); **Duffy & MacGillivray (*Networks* 74:62–69, 2019)** (`SFIRE` subcubic graphs).
   - Remaining titles (infectious vaccination `2610.05459`, flood fighting, moving firefighter, burning number, surviving rates, games, metaheuristics): none settle `b-Save`/`Max b-Save` on same-level-leaf trees.
3. **GitHub Code Search (`gh api search/code`, `11:11Z` & `10:50Z`):** `"1110.0341"` (`171`, SVG/weekly arXiv/bib/NYISO noise); prior `10:50Z` `"b-Save" firefighter` (`40` unrelated PS4/NLP hits).
4. **Web Search (`google_search`, `11:09Z–11:11Z`):** 5 queries covering `firefighter trees same level/same depth leaves NP-complete`, `1110.0341 Bazgan Chopin Ries`, `uniform/equidistant leaves`, *TCS* 2017, *Networks* 2019 -> `0` prior resolutions (`b = 1` King–MacGillivray 2010 `10.1016/j.disc.2009.05.007` already cited).

## Coverage Gaps (re-check at Gate 3)
- Elsevier-paywalled *DAM* **161**:899–908 final PDF (vs. verbatim `arXiv:1110.0341v2`), `2306.12575` PDF (no arXiv HTML), and non-arXiv 2013–2026 titles among the `33` S2 citers (e.g., *More fires and more fighters* 2013, *Parameterized complexity of firefighting* 2014) were not read cover-to-cover.
- `open-goat/pequalnp-proofs` single-repo check skipped at `11:11Z` due to secondary `429` cooldown (re-run at Gate 3).
- `pequalnp.com` SPA internals, OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
