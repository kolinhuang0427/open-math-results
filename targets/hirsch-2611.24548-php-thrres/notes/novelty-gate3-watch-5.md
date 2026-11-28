# Novelty Gate 3 Receipt (`watch-5`) — `targets/hirsch-2611.24548-php-thrres/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T04:00:52Z`–`2026-11-28T04:01:03Z` (`<1h` fresh live re-check)
- **Target:** Edward A. Hirsch and Dmitrii Sluch, *"Further simulations between tropical and linear programming"*, `arXiv:2611.24548v1` (§5.3 Proposition 5.4 & §6 Open questions — degree-of-falsity transition for $\mathrm{PHP}^{n+1}_n$ in `ThrRes` within $[n/400, n+1]$)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `992` files):** `2611.24548v1` index entries + `rainwangphy/aftd-platform` (`IsThrResDerivation.lean`, `IsThrResRefutation.lean`, `ThrResDerivable.lean`, `ThrResSize.lean`, etc. — Section 2/4 definitions/simulations only, `0` PHP transition results).
2. **arXiv (`export.arxiv.org`):** `http://arxiv.org/abs/2611.24548v1` (`2026-11-18T14:52:24Z`) remains sole version.
3. **OpenAlex / Zenodo:** OpenAlex `https://openalex.org/W7236853344` (`cited_by_count: 0`); Zenodo (`q=2611.24548`) `0` hits.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.24548"`: `rainwangphy/aftd-platform` only (`0` PHP transition files).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
5. **Web & ECCC (`search_web`):** `arXiv:2611.24548v1` preprint + Hirsch & Nikolenko `ECCC TR05-006` (CP degree-of-falsity simulation) only; `0` settlement of `2611.24548v1` §5.3 Prop 5.4 / §6.

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `Part 1`: `n=2..6` exact `ThrRes` refutation lines (`34, 83, 166, 292, 470`), `df = n+1`, `max_coeff=1`
  - `Part 2`: `PART2_EXACT_BOUNDS: verified n=400..1200 structural & Lemma 4 rational bounds`
  - `DOCS_AND_SOURCE: verified exact Proposition 5.4, section 6, and fixed Lemma 4 wording`
- **Verified files on disk:**
  - `targets/hirsch-2611.24548-php-thrres/TARGET.md`
  - `targets/hirsch-2611.24548-php-thrres/PROOF.md`
  - `targets/hirsch-2611.24548-php-thrres/AUDIT.md`
  - `targets/hirsch-2611.24548-php-thrres/notes/check-check-1.py`
