# Gate 2 Novelty Receipt — `parnas-1706.06900-augmentation-single-vec`

- **Reviewer:** `watch-1`
- **Target:** `targets/parnas-1706.06900-augmentation-single-vec` (`arXiv:1706.06900v1` / *Linear Algebra Appl.* **556** (2018), pp. 70–99, `doi:10.1016/j.laa.2018.07.001`, Section 6 Open Problem 1, `augmentjournalfinal.tex` L2257–2267)
- **Window checked:** `2026-12-19T20:41:13Z` – `2026-12-19T20:43:35Z`
- **Verdict:** **`PASS`**

> No retrieved paper, preprint, repository, Figshare/Zenodo deposit, or Parnas–Shraibman follow-up through Dec 2026 resolves Open Problem 1 of `arXiv:1706.06900v1` (*LAA* **556**, 2018) on augmenting by one vector from each of two source bases.

---

## 1. Sources & Queries Checked

| Source | Queries / Targets | Result |
|---|---|---|
| Primary source check (`1706.06900.src`) | `augmentjournalfinal.tex` L2250–2290 | Verified verbatim Open Problem 1 at L2257–2267 |
| `tools/novelty_grep.py` | 98 local snapshot files (`watch/snapshots/`) | `0` competing hits (7 incidental lines across 6 files, e.g., `TR26-030` spiky rank, unrelated sweep queries) |
| `tools/isitsolved_watch.py query` | `1706.06900`, `Parnas`, `Shraibman`, `binary rank`, `Boolean rank`, `augmentation` | `0` hits for `1706.06900`/`Parnas`/`Shraibman`; broad `binary rank`/`Boolean rank`/`augmentation` listings contain no matching entry |
| `POST https://api.figshare.com/v2/articles/search` | `1706.06900`, `Parnas Shraibman`, `binary rank augmentation`, `Boolean rank augmentation`, `binary rank matrix decomposition` | `0` relevant hits (`9`, `0`, `10`, `1`, `3` returned; all unrelated e.g. ecology/RAG/black-hole recovery) |
| `https://hexagonmath.org/api/v1/works?limit=15&q=...` | `1706.06900`, `Parnas`, `Shraibman`, `binary rank`, `Boolean rank`, `matrix augmentation`, `biclique cover` | `0` relevant hits (`0`, `0`, `0`, `8`, `0`, `0`, `0`; `binary rank` hits are unrelated qudit/matroid/sumset/stabilizer/cut-rank papers) |
| `https://api.github.com/search/repositories` | `1706.06900`, `Parnas Shraibman`, `binary rank augmentation`, `boolean rank augmentation` | `total=0` on all 4 |
| Zenodo API | `"1706.06900"`, `"Parnas" "Shraibman"`, `"binary rank" "augmentation"`, `"augmentation property" "rank"`, `"base graph" "binary rank"`, `"Boolean rank" "augmentation"` | `"1706.06900"` `0`; broad counts `83`, `8422`, `27437`, `69`, `8406` (top results unrelated; verified `24865975` *"Five sequential bases of $\mathbb{F}_2^5$..."* Dec 5, 2026 is online matroid basis partitioning, unrelated) |
| `tools/arxiv_fetch.py query --no-cache` | `au:Parnas AND (rank OR binary OR Boolean OR augmentation)` (`11`), `au:Shraibman AND (rank OR binary OR Boolean OR augmentation)` (`8`), `all:"augmentation property" AND all:rank` (`2`, unrelated `PropertyGPT`), `all:"binary rank" AND all:"base graph"` (`0`), `all:"1706.06900"` (`0`) | `0` competing papers; all Parnas/Shraibman rank-related eprints audited below |
| Semantic Scholar | `ARXIV:1706.06900/citations` (`1` item: `1908.11632` / `10.1007/s00224-021-10047-8`, `next=None`); `ARXIV:1908.11632/citations` (`5` items: `2611.14163`, `2609.10496`, `2507.14569`, `2301.04406`, `conf/mfcs/Bshouty23`) | `0` solutions; 4/5 arXiv citers of `1908.11632` scanned in `.src` |
| OpenCitations | `doi:10.1016/j.laa.2018.07.001` (`1` item: `10.1007/s00224-021-10047-8`); `doi:10.1007/s00224-021-10047-8` (`0`) | `0` additional citers |
| OpenAlex | `https://doi.org/10.1016/j.laa.2018.07.001` (`W2657332538`, `cited_by_count=2`) | Confirmed low citation count (`2`); `filter=cites:` hit HTTP `429` (see §3) |
| `search_web` | 5 queries (`Parnas Shraibman binary/Boolean rank augmentation`, `10.1016/j.laa.2018.07.001 / 1706.06900 single vector/source/counterexample`, `base graph binary/Boolean rank sources`, `augmentation property binary rank one vector/two sources/three sources`, `Haviv Parnas augmentation base graph binary rank`) | `0` resolutions |

---

## 2. Full `.src` Scans of Citers & Parnas–Shraibman 2019–2026 Papers

All fetched from `tools/.arxiv_cache/eprint/` via `tools/arxiv_fetch.py`:

- **`1908.11632`** (Parnas–Ron–Shraibman, *Property Testing of the Boolean and Binary Rank*, *TOCS* 2021 — **sole S2/OC citer of `1706.06900`**): cites `parnas2018augmentation` at `skeleton-cover-test.tex` L155 only to state that the augmentation property does not hold for Boolean and binary rank. Does not mention Open Problem 1.
- **`2601.13900v1`** (Michal Parnas, *Mathematical and computational perspectives on the Boolean and binary rank and their relation to the real rank*, Jan 2026 survey): cites `parnas2018augmentation` at `survey.tex` L1756–1807 only for the base-graph definition, acyclicity lemma, and Theorem 1 characterization; does **not** cite any post-2018 resolution of Open Problem 1 (and lists 6 separate open problems at L2999–3032).
- **`2609.30203v2`** (Michal Parnas, *On the Binary Rank of Matrices with Constant Real Rank*, Sep–Oct 2026): `0` strict hits (`1706.06900|parnas2018|base graph|source base|two source|augmentation property|laa.2018.07.001`).
- **`2507.05824v2`** (Shraibman et al., *A Study of the Binary and Boolean Rank of Matrices with Small Constant Real Rank*, 2025): `0` strict hits (33 broad hits are column/row extension lemmas unrelated to base-graph sources).
- **`2204.08942v2`** (*The Binary Rank of Circulant Block Matrices*), **`2203.13073v3`** (*On the Binary and Boolean Rank of Regular Matrices*), **`2102.07486v2`** (*Upper Bounds on the Boolean Rank of Kronecker Products*), **`1907.11632v1`** (*On maximal isolation sets in the uniform intersection matrix*): `0` strict hits on all 4.
- **Transitive citers of `1908.11632`:** `2609.10496v2` (*Testing the Binary Rank with Polynomial Query Complexity*, Sep 2026), `2611.14163` (*Nonadaptive One-Sided Testing of Binary Rank*, Nov 2026), and `2301.04406` (*A Note on Property Testing of the Binary Rank*, 2023): `0` relevant hits (`2609.10496`: 3 unrelated mentions of `"augments"`/`"sources of disagreement"`; `2611.14163`: 1 `"one vector"`; `2301.04406`: `0`).

---

## 3. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:W2657332538` & search/author endpoints:** HTTP `429 Too Many Requests`; `W2657332538` reports `cited_by_count=2` vs `1` in S2/OC (the 2nd citer is very likely `2601.13900v1`, which cites `parnas2018augmentation` and was audited in full `.src` above, though this could not be confirmed via OA's `cites:` endpoint).
- **Semantic Scholar:** `ARXIV:1706.06900` metadata & `paper/search` returned HTTP `429`; `DOI:10.1016/j.laa.2018.07.001/citations` returned HTTP `404` (covered via `ARXIV:1706.06900/citations`, `1` item, `next=None`, and OC `1` item).
- **Paywalled / non-arXiv PDFs:** *LAA* **556** (2018) VoR PDF (checked via `arXiv:1706.06900v1` TeX source), `conf/mfcs/Bshouty23` (LIPIcs transitive citer of `1908.11632`), `2507.14569` (stability in 2D threshold CAs — unrelated title, `.src` not fetched).
- **Zenodo:** exact `"1706.06900"` returned `0`; broad multi-term queries had large totals (`69`–`27437`) and were only inspected on top hits (plus `24865975` metadata check).
