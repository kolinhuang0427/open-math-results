# Novelty Gate 3 Receipt (`watch-5`) — `targets/chukhin-2611.06231-ov-const-depth/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:59:08Z`–`2026-11-28T07:59:27Z` (`<1h` fresh live re-check)
- **Target:** Nikolai Chukhin, *"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors"*, `arXiv:2611.06231v1` / `ECCC TR26-342` (`cs.CC`, Section 9 Question 9.2 `ques:fixed-k-greater-depth`: unconditional $\Omega_k(n^k/(\log n)^k)$ depth-$3$ gate lower bounds for $k$-$\mathrm{OV}_{n,d}$ at $d \ge k\log\log n + O_k(1)$ for every fixed $k \ge 2$, plus matching $\Pi_3$ and $\Sigma_4$ upper bounds; $h \ge 4$ left open)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,366` files):** `7` lines across `4` files (`citing_papers.*` / `last_sweep_report.json` with S2 `2608.08578` = earlier Choudhury et al. paper cited by Chukhin, and `ssenge/LAIF` Equal Subset Sum); `0` settlements of Question 9.2.
2. **arXiv / OpenAlex / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.06231v1` sole version.
   - OpenAlex `https://openalex.org/W7225346064`: `cited_by_count: 0`.
   - Zenodo (`q="2611.06231"`): `0` hits.
   - `airr.science/search`: `"2611.06231"`, `"Orthogonal+Vectors"`, `"Chukhin"` all `[]`.
   - Crossref (`07:45Z`, `<1h`): `0` settlements.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.06231"`: `qiao-925/news-digest`, `ehijano/rss_fetch`, `wang2000star/paper-daily` digests only (`0` proofs/code).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.06231` / `ECCC TR26-342` original report only (`0` settlements of Question 9.2).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py` -> `PASS`, `EXIT:0`, `AST_FLOATS: []`, `FLOAT_CALLS: []`
  - `LEMMA1_MINTERMS: OK`, `LEMMA2_RESTRICTION: OK`, `LEMMA3_PROJ: OK (9 tuples exhaustive)`, `LEMMA4_PROJ: OK (11 tuples exhaustive)`, `THEOREM1_INEQUALITIES: OK`, `THEOREM2_CIRCUITS: OK (exhaustive=5, extra=(3, 2, 2) sizes=(71, 25))`
- **Verified files on disk:**
  - `targets/chukhin-2611.06231-ov-const-depth/TARGET.md`
  - `targets/chukhin-2611.06231-ov-const-depth/PROOF.md`
  - `targets/chukhin-2611.06231-ov-const-depth/AUDIT.md`
  - `targets/chukhin-2611.06231-ov-const-depth/notes/check-check-3.py`
