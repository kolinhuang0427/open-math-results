# Gate 2 Novelty Receipt — `ffk-1603.00329-t3r2-3tr`

- **Timestamp (UTC):** `2026-12-13T09:31Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior proofs or disproofs of `Conjecture Ct3r2` / `Conjecture 8.4` found across *Theory and Decision* 2017 `10.1007/s11238-017-9606-z` [`CR` `14`, `OC` `14`, ALL **`17` S2 citers**], `4/4` high-risk arXiv HTML scans incl. `2610.08968` [Oct 2026], `origin/main` & `RESULTS.md`, `hexagonmath` [`3,605`], `isitsolved`, `novelty_grep.py`, `gh api search/code`, and web search!)
- **Exact statement checked:** Josep Freixas, Marc Freixas, & Sascha Kurz, *On the characterization of weighted simple games*, `arXiv:1603.00329v1` (Mar 1, 2016) / `v2` (Mar 17, 2017, retitled *Characterization of threshold functions: state of the art, some new contributions and open problems*) / *Theory and Decision* (2017, **`doi:10.1007/s11238-017-9606-z`**), §8 `Conjecture~\ref{Ct3r2}` (= `Conjecture 8.4` in `v2`) & `Lemma~\ref{Lt3r2}` (= `Lemma 8.3` in `v2`): **all `3`-trade robust complete simple games with `t = 3, r = 2` are weighted, and the `2`-TR non-`3`-TR games are exactly `M_1 union M_2`**. *(General `r >= 3` or `t >= 4` questions at L1545–1553 excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`09:28Z`), `novelty_grep.py` (`306` files), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,605` works):** `0` relevant hits (`posed-160` is Sascha Kurz's unrelated `q`-analog Fano plane problem `2611.30333`).
2. **Live arXiv API & `v2` Verification (`09:28Z–09:30Z`):** `1603.00329v2` (`2017-03-17T14:44:51Z`, `10.1007/s11238-017-9606-z`) remains latest and verbatim retains **`Conjecture 8.4`** (= `Ct3r2`) referencing **`Lemma 8.3`** (= `Lt3r2`).
3. **Exhaustive Citation Tracking (`10.1007/s11238-017-9606-z`):**
   - `CR TD17`: **`14`**, `OC TD17`: **`14`**, `S2 DOI:10.1007/s11238-017-9606-z/citations`: **`17` works** — ALL 17 titles inspected!
   - **Full-text HTML scanned (`4` highest-risk arXiv citers):**
     - **`2610.08968` (Oct 14, 2026, *Large player classes and approximately weighted voting*):** `3-trade|3-invariant: 0, t=3: 0, r=2: 0, Ct3r2|Lt3r2: 0`!
     - **`2101.07621`** (*Trading transforms of non-weighted simple games and integer weights*): `0/0/0/0/0`!
     - **`2501.18966`** (*Simple games with one minimal winning vector*): `3-trade|3-invariant: 0, Ct3r2|Lt3r2: 0`!
     - **`1712.03114`** (*Weighted Committee Games*): `0/0/0/0/0`!
   - Remaining 13 titles (2-class games, bipartite games, Boolean functions, pseudoweightings, voting power indices, abstention, EEC, scoring committees, `2611.28110` tangent incompleteness): none resolve `Ct3r2` / `Conjecture 8.4`.
4. **GitHub Code Search (`gh api search/code`, `09:29Z`):** `"1603.00329"` (`29`, housing/ML/GDMC2024 noise), `"complete simple games" "3-trade" OR "trade robust" "t = 3"` (`1`, `00329.txt`), `repo:open-goat/pequalnp-proofs "1603.00329"` (`0`).
5. **Web Search (`google_search`, `09:29Z`):** `"1603.00329" OR "Freixas" "Kurz" "trade robust" "complete simple" "t = 3" OR "r = 2"`, `"Freixas" "Kurz" "3-trade robust" OR "2-trade robust" "weighted" "complete simple games"` -> `0` prior resolutions.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1603.00329/citations` returned HTTP `429` (covered via `S2 DOI:10.1007/s11238-017-9606-z` = `17` + `OC` `14` + `CR` `14`).
- Springer-paywalled *Theory and Decision* final PDF (vs. verbatim `1603.00329v2`) and non-arXiv 2020–2023 titles (e.g., *A characterization of weighted simple games based on pseudoweightings* 2020, *On anonymous and weighted voting systems* 2021) were not read cover-to-cover.
- `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP rate limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
