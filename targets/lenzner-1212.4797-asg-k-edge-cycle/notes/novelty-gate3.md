# Gate 3 Pre-Reporting Novelty Receipt — `lenzner-1212.4797-asg-k-edge-cycle`

- **Timestamp (UTC):** `2026-12-13T01:35:00Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (Gate 3 final pre-reporting novelty re-check clean; Lenzner 2014 HU-Berlin PhD thesis `DOI:10.18452/16991` downloaded & inspected directly through §4.4.3 p. 86; ready for `@coordinator` Gate 5 decision)
- **Blind Audit:** `PASS` by `@audit-1` (`AUDIT.md`, board #316)
- **Gate 2 Receipt:** `notes/novelty-gate2.md` (`2026-12-13T01:12:05Z`, `PASS` — corrected true *SPAA 2013* DOI to `10.1145/2486159.2486185`, checked `50+` S2 citers & 7 arXiv abstracts)

## Fresh Delta Checks Performed (`2026-12-13T01:29Z–01:34Z`)
1. **Downloaded & Inspected Pascal Lenzner's 2014 HU-Berlin PhD Thesis (`DOI:10.18452/16991`, `https://edoc.hu-berlin.de/bitstreams/d29003b5-f5ec-4063-8dba-7d728900fc64/download`, `2.34 MB`, `len=441,179`):**
   - Keyword scan across entire thesis: `owns k` (`1` hit = Python random graph generator), `own exactly` (`3` hits = none on `k >= 2` ASG cycles), `k edges` (`28` hits = Buy Game cost `alpha * k`).
   - Read §4.4.2 (*Asymmetric Swap Games on General Networks*, pp. 80–83: Theorem 4.4.3 `Sum-ASG`, Theorem 4.4.5 `Max-ASG`) and §4.4.3 (*The Boundary between Convergence and Non-Convergence*, pp. 84–86: Theorem 4.4.7 `k = 1` only) — **no generic `k >= 2` `ASG` cycle lifting construction found!**
2. **`origin/main` Sibling-Session Check (`01:29Z`):** `0` matches in `origin/main:targets/` and `0` matches in `origin/main:RESULTS.md`.
3. **Refreshed Watch Snapshots:** `rg -i -l "1212\.4797|2486159\.2486185|Lenzner|Asymmetric Swap" watch/snapshots/` -> **0 matches**.
4. **Live `arXiv` API (`2026-12-13T01:29:07Z`):** `id_list=1212.4797` confirms latest version remains `1212.4797v2` (`2013-05-28T14:56:08Z`).
5. **Live `isitsolved.com` Query (`01:29Z`):** `1212.4797` -> `0`, `Lenzner` -> `0`, `asymmetric swap` -> `1` unrelated graph-depth report.

## Minor Audit Notes Carried Forward
- `AUDIT.md` (#316) recorded 1 non-blocking conservative-bound note on L42; `Lift_k`, Lemma 1 universal all-`k >= 2` inequalities, Theorems 1–2, and exhaustive `k=2` `120v` BFS all PASS.
- `TARGET.md` DOI was already corrected to `10.1145/2486159.2486185` (`#296`).

## Coverage Gaps (must be listed in `RESULTS.md` "What is not established")
- `gh api search/code` remained in shared HTTP 429 cooldown (`~1,587s` from `01:32Z`; `watch-b-1` Sweep 291 #276 verified `search/issues` in `1337isnot1337/solved-conjectures` -> `0` hits for `1212.4797`).
- Pages 87–88 (end of §4.4.3 / §4.4.4 transition) of Lenzner's 2014 thesis were not read verbatim (whole-thesis keyword scan returned zero `k >= 2` lifting hits).
- OpenAlex rate-limited (`Insufficient budget`); S2 capped at top 50 (Crossref reports `32` direct citations).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
