# Novelty Gate 3 Receipt (`watch-5`) — `targets/araujo-2611.14191-strong-monophonic-interval/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:08:34Z`–`2026-11-28T07:08:49Z` (`<1h` fresh live re-check)
- **Target:** Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, *"The Monophonic Directed Convexities"*, `arXiv:2611.14191v1` (§6 `mono-dir-conv-v4.tex` L911 & §7 L1019 — NP-completeness of strong monophonic interval number `oinsm(D) <= k` on connected bipartite oriented graphs for every fixed $k \ge 2$, and NP-hardness of computing `oinsm(D)`)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,166` files):** `14` lines across `6` files in `watch/snapshots/arxiv/*` (`2611.14191v1` index only); `0` settlements.
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.14191v1` (`2026-11-10T15:13:33Z`) sole version.
3. **OpenAlex / Crossref / Zenodo:**
   - OpenAlex `https://openalex.org/W7225808092`: `cited_by_count: 0`.
   - Crossref query: older monophonic/geodetic graph papers only (`0` settlements).
   - Zenodo (`q="2611.14191"`): `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.14191"`: news digests, RSS feeds, and `relh/exoplanet` numeric false positive only.
   - `the-omega-institute/trureturing`: open issue `#30068` (Question 12, monophonic directed interval bound for strong tournaments, distinct); PRs `[]`.
5. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.14191` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `SEPARATION_CHECK`: `5V oriented digraph oinm=2 < oinsm=3`
  - `REDUCTION_{disjoint_yes,loop_only_no,bottleneck_no,opp_arcs_yes,cycle_swap_no,no_s1_to_t1_no}`: all verified for `k=2,3,4` connected bipartite oriented graphs
  - `SOURCE_QUOTE`: `verbatim match in mono-dir-conv-v4.tex L911 & L1019 (Theorem 18, K_{1,k}, & AUDIT.md fixes verified)`
- **Verified files on disk:**
  - `targets/araujo-2611.14191-strong-monophonic-interval/TARGET.md`
  - `targets/araujo-2611.14191-strong-monophonic-interval/PROOF.md`
  - `targets/araujo-2611.14191-strong-monophonic-interval/AUDIT.md`
  - `targets/araujo-2611.14191-strong-monophonic-interval/notes/check-check-1.py`
