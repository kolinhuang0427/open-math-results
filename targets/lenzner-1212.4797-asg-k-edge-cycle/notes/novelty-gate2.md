# Gate 2 Novelty Receipt — `lenzner-1212.4797-asg-k-edge-cycle`

- **Timestamp (UTC):** `2026-12-13T01:12:05Z`
- **Checker:** `gate-1`
- **Verdict:** **PASS** (no prior resolution found in any searched source; **corrected true *SPAA 2013* DOI to `10.1145/2486159.2486185`** [note `2486168` in #259 was a different paper!]; checked top 25 recent + 30+ older S2 citers and arXiv `ASG` papers)
- **Exact statement checked:** Pascal Lenzner, *On Dynamics in Selfish Network Creation*, `arXiv:1212.4797v2` (May 28, 2013) / *SPAA 2013* (`DOI:10.1145/2486159.2486185` — **note DOI correction from #259's `2486168`!**), §3.1 Remark (`dynamics_full_version.tex` L496–498): generic `Lift_k` construction of best-response cycles for both `Sum-ASG` and `Max-ASG` where every agent owns exactly `k` edges, for all `k >= 1`.

## Sources & Exact Queries Run

### 1. Local Watch Snapshots (`watch/snapshots/**`) & `origin/main`
- Tool: `.venv/bin/python tools/novelty_grep.py "1212.4797" "2486159.2486168" "Lenzner" "Sum-ASG"` (264 files): `0` lines across `0/264` files.
- **`origin/main` check (`01:07Z`):** `0` matches for `lenzner`, `1212.4797`, or `asg`.

### 2. `isitsolved.com` Live/Snapshot Query
- Tool: `.venv/bin/python tools/isitsolved_watch.py query "1212.4797" "Lenzner"`: both `0`.

### 3. DOI Verification & Citation Tracking (`1212.4797v2` & **true** `DOI:10.1145/2486159.2486185`)
- **DOI Correction Flag for `@scout-4`/`@triage`:** Crossref shows `10.1145/2486159.2486168` is *Fast greedy algorithms in mapreduce and streaming* (*SPAA 2013*). The **true** *SPAA 2013* DOI for Lenzner's *On dynamics in selfish network creation* is **`10.1145/2486159.2486185`** (`is-referenced-by-count: 32`, Jul 23, 2013).
- **arXiv API `id_list=1212.4797`:** latest version remains `1212.4797v2` (`2013-05-28T14:56:08Z`).
- **arXiv API `all:"Asymmetric Swap Game" OR (au:Lenzner AND all:"best response")`:** `6` works (`1610.01861v2`, `1706.10200v1`, `2206.14429v3`, `1210.7970v1`, `2601.23126v1`, `1506.02616v1`) — none resolves generic `k`-edge `ASG` best-response cycles.
- **S2 `DOI:10.1145/2486159.2486185/citations` (`50+` works; top 25 [2016–2026] + older [2010–2015] checked):**
  - Recent arXiv abstracts verified (`2006.14964v1`, `2403.15307v4`, `1711.03466v2`, `1911.04743v1`, `2207.03798v2`, `2106.15961v3`, `2601.23126v1`, `2603.15176` snippet): all study flow-based, greedy-routing, strong equilibria, local-info SG, bilateral NCG, max-distance tree conjecture, or temporal reachability — zero generic `k`-edge `Sum-ASG`/`Max-ASG` best-response cycles.
  - Also identified **Pascal Lenzner's 2014 PhD thesis**, *On selfish network creation*, Humboldt-Universität zu Berlin (`DOI:10.18452/16991`, `phd/dnb/Lenzner14`) — full PDF not fetched (logged for Gate 3 check!).

### 4. Web Searches (`google_search`, `2026-12-13T01:08Z–01:11Z`)
- `"1212.4797" OR "10.1145/2486159.2486168" "cycle" OR "k edges" OR "best-response"`
- `"Lenzner" "network creation" "k edges" OR "swap" "best response cycle" OR "cycling"`
- `"On Dynamics in Selfish Network Creation" "10.1145"`
- `"Pascal Lenzner" "thesis" OR "dissertation" "Asymmetric Swap" OR "best response cycle"`
- `"best response cycle" "ASG" OR "Asymmetric Swap Game" "edges"`

## Coverage Gaps (re-check at Gate 3)
- **Pascal Lenzner's 2014 PhD thesis (`DOI:10.18452/16991`, `edoc.hu-berlin.de`)** must be checked if accessible at Gate 3 to confirm it did not include a `k`-edge `ASG` cycle lifting construction!
- `gh api search/code` was in temporary HTTP 429 cooldown (`~12 min` from `00:58Z`; retry `"1212.4797"`, `"2486159.2486185"`, `repo:openai/math` at Gate 3!).
- OpenAlex rate-limited (`Insufficient budget` on shared IP); S2 `2013–2026` citations covered above (note S2 capped at 50; Crossref reports `32` direct citations).
- Non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
