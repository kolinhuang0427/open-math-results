# Gate 2 Novelty Receipt — `bodlaender-2013-special-spaghetti-tw`

- **Timestamp (UTC):** `2026-12-13T17:33Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1372`: **ZERO prior `O^*(2^n)` exact algorithms for `Special Treewidth`** found across *DAM 2017* `10.1016/j.dam.2015.01.015` [`CR=7, OC=7, S2=6`], *WG 2013* `10.1007/978-3-642-45043-3_9` [`OC=2, S2=6`], **`2/2` HTML scans [`1905.01134` `87 KB` & `1606.07157` `70 KB`]**, untruncated `origin/main` & `RESULTS.md`, `novelty_grep.py` [`0/398`], `hexagonmath` [`3,712`, `0`], `isitsolved` [`0`], **zero-429 live GH checks incl. ALL `7/7` issues, ALL `8/8` PRs, and `Alex-Linhares` README**, and web search!)
- **Exact statement checked:** Hans L. Bodlaender, *Dagstuhl Seminar 13331 Report* §6.7 (`doi:10.4230/DagRep.3.8.40`, Aug. 2013, p. 63); Bodlaender–Kratsch–Kreuzen–Kwon–Ok, `arXiv:1404.3155v2` / *Discrete Appl. Math.* **216**:29–46 (2017, `doi:10.1016/j.dam.2015.01.015`): **deterministic `O(2^n (n + m)) = O^*(2^n)`-time, `O(2^n log n)`-bit-space exact algorithm computing `spctw(G)` and reconstructing an optimal special tree decomposition (and RDV supergraph)**. *(Spaghetti treewidth [UV], directed spaghetti treewidth [DV], and `O((2 - ε)^n)` explicitly excluded.)*

## Sources & Exact Queries Run

1. **Untruncated `origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `17:30Z`):** **`0`** in `origin/main:targets/` and **`0`** in `origin/main:RESULTS.md`.
2. **Snapshots & Feeds (`17:31Z–17:32Z`):** `novelty_grep.py` (**`0/398`**), `isitsolved_watch.py` (**`0`** across all 3 queries), `hexagonmath/works.json` (`3,712` works: **`0`**).
3. **Exhaustive Citation Tracking + HTML Scans (`17:31Z–17:32Z`):**
   - `10.1016/j.dam.2015.01.015` (*DAM* 2017): `CR=7, OC=7, S2=6` — ALL `6/6` S2 titles inspected (*WADS 2019* `1905.01134`, *SAT 2017* & `AC-TR-17-012`, *Square Roots 2017*, *Clique-width 2017*, *MMW 2016* `1606.07157` -> `0` $O^*(2^n)$ algorithms!).
   - `10.1007/978-3-642-45043-3_9` (*WG* 2013): `OC=2, S2=6` — ALL `6/6` titles inspected (`0` $O^*(2^n)$ algorithms!).
   - **Full-text HTML scanned:** `1905.01134` (`87 KB`: mentions `spaghetti-treewidth` once as future work only!), `1606.07157` (`70 KB`: `0` hits!).
4. **Live GitHub Code & Issue/PR Checks (`17:31Z–17:32Z`, ALL `200 OK`, ZERO `429`!):**
   - `repo:open-goat/pequalnp-proofs "special treewidth"`: **`0`**!
   - `"special treewidth" is:issue` (**`7/7` inspected** — all noise!); `is:pr` (**`8/8` inspected** — all noise!).
   - `"special treewidth" "2^n"`: `1` (`Alex-Linhares/The_Pathwidth_Complex:literature/pathwidth_solvers_README.md` inspected directly -> lists only *SAT 2017* encoding!).
   - `"spctw"`: `8,432` (top 5: spectroscopy/expired-domains/Vigenère noise).
5. **Web Search (`google_search`, `17:31Z`):** 3 queries covering `special treewidth 2^n/exact algorithm`, `spaghetti treewidth exact`, `special treewidth Bodlaender 2015..2026` -> `0` prior $O^*(2^n)$ algorithms.

## Coverage Gaps (re-check at Gate 3)
- `S2 ARXIV:1404.3155` hit transient `429` at `17:31Z` (covered by `CR/OC/S2 DAM17 = 7/7/6` + `OC/S2 WG13 = 2/6`!).
- Elsevier-paywalled *DAM* **216** final PDF (vs. `1404.3155v2`), *SAT 2017* `AC-TR-17-012` PDF (SAT encoding only per README/title), *2014 Graphes et décompositions* thesis, `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
