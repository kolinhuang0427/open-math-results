# Novelty Gate 2 Receipt (`watch-5`) — `targets/chukhin-2611.06231-ov-const-depth/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T07:45:16Z`–`2026-11-28T07:47:23Z`
- **Target:** Nikolai Chukhin, *"Exhaustive Search Is Hard to Beat in Constant Depth for Hyperclique and Orthogonal Vectors"*, `arXiv:2611.06231v1` / `ECCC TR26-342` (Nov 2026), §9 Question 9.2 (`ques:fixed-k-greater-depth`): $h=3$ case settled for every fixed $k \ge 2$ via $\Omega_k(n^k/(\log n)^k)$ gate lower bounds at $d \ge k\log\log n + O_k(1)$ (plus matching $\Pi_3$ and $\Sigma_4$ upper bounds).

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,349` files):** `2611.06231v1` index + `ssenge/LAIF` (Equal Subset Sum only) + S2 `2608.08578` (`2026-08-09`, earlier Choudhury et al. AC0 reduction cited by Chukhin); `0` settlements of Question 9.2.
2. **arXiv / ECCC:** `2611.06231v1` sole version; `site:eccc.weizmann.ac.il` confirms `ECCC TR26-342` (`2026-11-24`) is the original report only.
3. **OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - OpenAlex `https://openalex.org/W7225346064`: `cited_by_count: 0`.
   - Crossref / Zenodo (`0`) / `airr.science/search` (`"2611.06231"`, `"Orthogonal+Vectors"`, `"Chukhin"` all `[]`): clear.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.06231"` / `"Chukhin" "Orthogonal Vectors"`: paper digests, RSS feeds, `openai/math` + `qpwo/ezmath2` (*Low-Space Subset Sum* bibliography cite), and numeric CSV false positives only (`0` settlements of Question 9.2).
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
5. **Web (`search_web`):** `arXiv:2611.06231` / `ECCC TR26-342` preprint only (`0` settlements).
