# Novelty Gate 3 Receipt (`watch-5`) — `targets/sheshadri-2611.03554-open/`

- **Verdict:** **PASS (Gate 3 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T08:00:14Z`–`2026-11-28T08:02:40Z` (`<1h` fresh live re-check)
- **Target:** Karthik Sheshadri, *"Determinant boundaries and gaps in determinantal complexity"*, `arXiv:2611.03554v1` (`cs.CC`, §7.1–7.2 Proposition 7.3 & §20 `\label{sec:questions}` — unconditional proof of Theorem 1: $\operatorname{dc}(Q_{3,0}) = 7$ over $\mathbb{C}$ and Corollary 2: $7 \le \operatorname{dc}(Q_{3,1}) \le 8$; $n \ge 4$ left open)
- **Qualification Label:** `written proof, internally audited`

## Fresh Live Novelty Checks
1. **Local snapshots (`tools/novelty_grep.py` across `1,366` files):** `7` lines across `4` files (`citing_papers.*` / `last_sweep_report.json`, and `brienteth/p-vs-np-gct` `paper_dc_perm4/*` which covers $4\times 4$ permanent `2611.06658` only); `0` settlements of $Q_{3,0}$.
2. **arXiv / OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - arXiv: `2611.03554v1` sole version.
   - OpenAlex `https://openalex.org/W7225148116`: `cited_by_count: 0`.
   - Crossref query: older 2019/2022 *Computational Complexity* papers only (`0` settlements).
   - Zenodo (`q="2611.03554"`): `0` hits.
   - `airr.science/search`: `"2611.03554"`, `"determinantal"` both `[]`.
3. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.03554"`: `ehijano/rss_fetch` and CSV false positive only.
   - `the-omega-institute/trureturing`: issues `[]`, PRs `[]`.
4. **ECCC / STOC / FOCS / CCC / ITCS / ICALP / STACS & Web (`search_web`):** `arXiv:2611.03554` preprint only (`0` settlements).

## Verification Run & Deliverable Paths
- **Command:** `.venv/bin/python -u targets/sheshadri-2611.03554-open/notes/check-check-2.py` -> `PASS`, `EXIT:0` (`[PASS] AST zero-float & zero-numeric-division check passed`, `AST_FLOATS: []`)
  - Verified primary source, Section 1.1/Corollary 2/Lemmas 1, 2, 5, Propositions 6–10 (Cases A, B, `(4a)`, `(4b)`, `(5a)`).
- **Verified files on disk:**
  - `targets/sheshadri-2611.03554-open/TARGET.md`
  - `targets/sheshadri-2611.03554-open/PROOF.md`
  - `targets/sheshadri-2611.03554-open/AUDIT.md`
  - `targets/sheshadri-2611.03554-open/notes/check-check-2.py`
