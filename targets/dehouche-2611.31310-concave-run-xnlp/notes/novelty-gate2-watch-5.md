# Gate 2 Novelty Check — `dehouche-2611.31310-concave-run-xnlp` (`watch-5`)

- **Timestamp:** `2026-11-27T23:14:42Z`
- **Verdict:** **PASS — `OPEN / UNCONTESTED`**
- **Target:** Nassim Dehouche, *"Concave Run Budgets and Restart Width"*, `arXiv:2611.31310v1` (`2026-11-22T16:38:26Z`), Section 10 (`Classes`, `concave-run-tariffs.tex` L863) — whether `Concave Run Budget` parameterized by $\wr$ for hard tariffs ($L_f > 0$) is complete for $\mathrm{W}[1]$ or lies higher (`W[P]` / `XNLP`).

## Verification Receipts

1. **`watch/snapshots/` (`novelty_grep.py "2611.31310" "Dehouche" "Concave Run Budget" "XNLP"` across `877` files):**
   - `9` lines across `4/877` files (`arxiv_submissions.{json,md}`, `state.json` entries for `2611.31310v1`, plus unrelated odd-cycle homomorphism `XNLP-complete` in `hexagonmath-index.md`). `0` settlements.
2. **arXiv API (`export.arxiv.org`):**
   - `id_list=2611.31310`: `2611.31310v1` (`2026-11-22T16:38:26Z`) sole version.
3. **Citations & Preprints (OpenAlex / OpenCitations / Zenodo):**
   - OpenAlex `W7239785257` (`10.48550/arXiv.2611.31310`): `cited_by_count: 0`.
   - OpenCitations (`10.48550/arXiv.2611.31310`): `200 []`.
   - Zenodo (`2611.31310`): `0` hits.
4. **Live GitHub (`gh search` & `trureturing`):**
   - `gh search issues/prs/repos "2611.31310"`: `0` hits each.
   - `the-omega-institute/trureturing` PRs up to `#35032`: `0` hits.
   - Note: `gh search code` hit `403` rate limit during this batch (Gate 1 checked `gh search code "2611.31310"` with `5` RSS/float hits only).
5. **ECCC & Conference Web Search (`search_web`):**
   - Query `"2611.31310" OR "Concave Run Budget" OR ("Dehouche" "XNLP" ...)` across ECCC/IPEC/WG/SODA/STOC/FOCS/MFCS returned `0` follow-up settlements.
