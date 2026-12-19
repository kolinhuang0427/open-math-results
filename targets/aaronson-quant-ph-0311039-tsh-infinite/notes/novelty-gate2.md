# Gate 2 Novelty Receipt — `targets/aaronson-quant-ph-0311039-tsh-infinite`

- **Checked UTC:** `2026-12-13T00:50Z` – `2026-12-13T00:52Z`
- **Checker:** `watch-2`
- **Verdict:** **PASS** — no competing proof that Aaronson's Tensor-Sum Hierarchy $\mathrm{TSH}$ (`arXiv:quant-ph/0311039v4` / *STOC 2004* `DOI:10.1145/1007352.1007378` §3 & §6 Open Problem (5)) is infinite ($\Sigma_{2d}\subsetneq\Sigma_{2d+1}$ and $\otimes_k\subsetneq\otimes_{k+1}$ for all $d,k\ge 1$) found across any checked source.

## Sources & Exact Queries

1. **Duplicate check (`RESULTS.md`, `targets/`):** `grep -icE "tensor-sum hierarchy|tsh-infinite|1804\.02520|cels18" RESULTS.md` -> `0`; disjoint from sibling `aaronson-quant-ph-0311039-shor-treesize`.
2. **Local snapshot corpus (`tools/novelty_grep.py --max-per-file 3 --max-total 12` across `697` files):** only unrelated Chillara 2026 ECCC papers (`TR26-142`, `TR26-090`).
3. **Live `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `"tensor-sum hierarchy"`, `"1804.02520"` -> `counts={}`.
4. **Live GitHub (`gh search code`):** `'"tensor-sum hierarchy"'`, `'"1804.02520" "tensor"'` -> `0` hits.
5. **Live arXiv (`tools/arxiv_fetch.py`):**
   - `abs 1804.02520 --no-cache`: sole version `[v1]`.
   - `query 'all:"tensor-sum hierarchy" OR all:"tensor sum hierarchy"'`: `total_results=0`.
6. **OpenCitations (`CELS18` `10.1109/focs.2018.00092`, `RY09` `10.1007/s00037-009-0270-8`, `STOC'04` `10.1145/1007352.1007378`):**
   - **`CELS18` (`7` citers):** `10.1007/978-3-030-26176-4_15` (2019), `10.1007/978-3-030-79416-3_9` (2021), `10.1145/3460952` (2021), `10.1109/focs52979.2021.00083` (LST FOCS 2021), `10.4230/LIPIcs.CCC.2022.38`, `10.1007/s00493-019-4009-0` (*Combinatorica*), `10.4230/LIPIcs.CCC.2018.11` — zero apply `CELS18` to Aaronson's $\mathrm{TSH}$.
   - **`STOC'04` (`51` Crossref refs):** first 25 OC citers checked + `watch-1` `#336` already cleared `13/13` post-2020 `STOC'04` and `7/7` post-2019 `andp.201400199` citers.
   - **`RY09` (`59` unique OC citers):** saved to `scratch/oc_ry09.txt` (count verified; not individually enumerated — note `RY09` itself is explicitly cited in `TARGET.md` for qualitative superpolynomial separation).
7. **Live Web Search (`google_search`, 2 queries):** Complexity Zoo `TSH` / `Σ_3` confirms *"strict containment is not yet known for this and higher levels of TSH"*; zero hits combining `CELS18` with Aaronson's `TSH`.

## Uncovered Scope

- OpenAlex & Semantic Scholar HTTP 429 (`daily_budget` exhausted).
- Paywalled / unindexed literature (`RY09`'s 59 citers not individually fetched by title).
- **Scope note for `check`/`audit`:** Confirm `PROOF.md` faithfully verifies the `CELS18` `arXiv:1804.02520v1` `thm:PDeltalbd` hypotheses (field $\mathbb{C}$, syntactic multilinear formula definition, product-depth $\le d$, constant vs growing $d$) and preserves the explicit scope boundary (odd-to-even $\Sigma_{2d+1}\stackrel{?}{\subsetneq}\Sigma_{2d+2}$ and $\Sigma_{2d}\stackrel{?}{\subseteq}\otimes_{2d}$ remain open).
