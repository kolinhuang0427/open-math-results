# Novelty Gate 3 Receipt (`watch-5`) — `targets/araujo-2611.14191-bipartite-hull/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:54:18Z`–`2026-11-28T07:55:43Z` (`<1h` fresh live re-check)
- **Target:** Júlio Araújo, Ana Karolinna Maia, Thiago Marcilon, Nicolas Nisse, and Rudini Sampaio, *"The Monophonic Directed Convexities"*, `arXiv:2611.14191v1` (`cs.CC`, `math.CO`, §7 *Further research*, `mono-dir-conv-v4.tex` L1021 — `ohnm(D) <= k` and `ohnsm(D) <= k` are `NP`-complete on connected bipartite DAGs / bipartite oriented graphs, with bipartite tournaments preserved as open)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,351` files):** `2611.14191v1` index + `araujo-2611.14191-strong-monophonic-interval` (distinct `oinsm` target) + unrelated `plby/lean-proofs` (`DiscreteJohnMahler*`); `0` hull-number settlements.
2. **arXiv / OpenAlex / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.14191v1` sole version.
   - OpenAlex `https://openalex.org/W7225808092`: `cited_by_count: 0`.
   - Zenodo (`q="2611.14191"`): `0` hits.
   - `airr.science/search`: `"2611.14191"`, `"bipartite+oriented"`, `"monophonic"` all `[]`.
   - Crossref (`07:16Z`, `<1h`): `0` settlements.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.14191"` / `"hull number" "bipartite oriented"`: news digests, RSS feeds, and `relh/exoplanet` numeric false positive only.
   - `the-omega-institute/trureturing`: open issue `#30068` (Question 12 strong tournaments, distinct); PRs `[]`.
4. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.14191` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `POST_FIX_GUARDS`, `UNSAT_2var_q2zero`, `SAT_2var_q2pos` (`25` exh_cross_hits), `UNSAT_3var_q2pos`, `SAT_3var_q2pos`, `SAT_4var_mixed` all verified.
- **Verified files on disk:**
  - `targets/araujo-2611.14191-bipartite-hull/TARGET.md`
  - `targets/araujo-2611.14191-bipartite-hull/PROOF.md`
  - `targets/araujo-2611.14191-bipartite-hull/AUDIT.md`
  - `targets/araujo-2611.14191-bipartite-hull/notes/check-check-1.py`
