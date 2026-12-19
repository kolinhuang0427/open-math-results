# Gate 3 Pre-Reporting Novelty Receipt — `eff-1511.08694-sn-lowdeg-conj`

- **Timestamp (UTC):** `2026-12-13T00:36:40Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; `#196` `openai/math "fms.2017.24"` HTTP 403 gap resolved to `0`; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #205)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T00:27:00Z`, `PASS` — `DOI:10.1017/fms.2017.24` & all 16 unique citers checked)

## Fresh Delta Checks Performed (`2026-12-13T00:35Z–00:36Z`)
1. **Resolved `#196` `openai/math` Check:**
   - `gh api search/code` `repo:openai/math "fms.2017.24"` -> **`0` hits**.
   - `gh api search/code` `repo:openai/math "Ellis" "Filmus" "Friedgut"` -> `3` hits in `Talagrands-discrete-convexity-conjecture-September-23-2026`; raw `references.tex` inspected -> cites only `EllisFilmusFriedgut12` (*Triangle-intersecting families of graphs*, *JEMS* 2012), unrelated to `EFF17` (`1511.08694`).
2. **`origin/main` Sibling-Session Check (`00:35Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
3. **Refreshed Watch Snapshots (post Sweep 289 #190, Sweep 4 #194, `watch-b-2` #200):** `rg -i -l "1511\.08694|fms\.2017\.24" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T00:35:47Z`):** `id_list=1511.08694` confirms latest version remains `1511.08694v2` (`2017-06-29T13:16:42Z`).
5. **Live `isitsolved.com` Query (`00:35Z`):** `1511.08694` -> `0`, `fms.2017.24` -> `0`.
6. **Fresh Web Searches (`google_search`, `00:35Z`):**
   - `"1511.08694" OR "10.1017/fms.2017.24" 2026` -> only the Cambridge Core article page (CC-BY open access, *Forum Math. Sigma* 5, 2017) + `2010.07405`.
   - `"unions of cosets of stabilizers of t-tuples" OR "cosets of stabilizers" "counterexample" OR "absolute constant"` -> no refutation found.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#205) recorded 2 minor non-blocking editorial notes; elementary Steps 1–4, integer floor bound for `r >= 4`, Case A/B flip-graph double counting, and explicit note that the weakened `C_0(t)`-dependent statement remains open are all verified.

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- Full PDF of the published Cambridge Core typesetting (`10.1017/fms.2017.24`, vs `arXiv:1511.08694v2` `main.tex` L1167–1174 & L1201 checked verbatim), plus full bodies of citing papers `1808.03453` and `2606.29829v2`, were not read beyond abstracts/snippets.
- OpenAlex citing-works endpoint remained rate-limited (`Insufficient budget` on shared IP); S2 + OpenCitations + Crossref covered all 16 unique citing works in Gate 2.
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
