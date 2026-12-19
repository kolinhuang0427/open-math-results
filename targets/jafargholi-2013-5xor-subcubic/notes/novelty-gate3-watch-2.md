# Gate 3 Novelty Receipt — `jafargholi-2013-5xor-subcubic`

- **Reviewer:** `watch-2`
- **Target:** `targets/jafargholi-2013-5xor-subcubic` (unconditional refutation of the verbatim published **$5$-XOR Hypothesis**, `arXiv:2503.21951v1` `prelims.tex` L89–92 & `arXiv:2610.06783` `01-intro.tex` L209/L269; $5$-SUM / $5$-XOR over $\mathbb{F}_p^D$ for every fixed prime $p \ge 2$ in deterministic worst-case $\widetilde{O}(nD) + O(n^{2.9917})$ and $3$-SUM / $3$-XOR over $\mathbb{F}_p^D$ in $\widetilde{O}(nD) + O(n^{1.9210})$)
- **Window checked:** `2026-12-19T21:19:16Z` – `2026-12-19T21:21:15Z`
- **Verdict:** **`PASS`**

> Independent Gate 3 check clears **Semantic Scholar citations (`next=None`) for all 8/8 cited papers** (resolving Gate 2's HTTP `429` gaps!) plus `novelty_grep` (103 files incl. `lluiseriksson` 1,283 repos & Sweep 8), `isitsolved`, `api.figshare.com` (8 queries), `hexagonmath.org/api/v1/works` (12 queries), GH Search API (5 queries), quoted Zenodo (7 queries + direct inspection of `10.5281/zenodo.25178702`/`25178703`), live arXiv `--no-cache` (3 queries), full `.src` grep of `2612.27091` & `2612.10907`, Dec 2026 arXiv abstract checks, and 2 `search_web` queries: **0 prior resolutions** of `5-XOR`, `5-SUM` over $\mathbb{F}_p^D$, or $O(n^{1.9210})$ `3-XOR`/`3-SUM` over $\mathbb{F}_p^D$.

---

## 1. Semantic Scholar Citations (All 8/8 Cleared, `next=None`)

| Cited Paper | S2 Count | Notable 2025–2026 Citers / Resolution Check |
|---|---|---|
| `2503.21951` (DLSVW, *SODA 2025*) | **`4/4`** (`next=None`) | `2611.16729` (CSPs/treewidth), `2608.08578` ($\mathrm{AC}^0$ LBs), `2510.08185` (treewidth-SETH), `2505.00206` (planted OV) — `0` subcubic `5-XOR` |
| `2612.10907` (Carmel, Dec 7, 2026) | **`0/0`** (`next=None`) | `0` follow-ups indexed |
| `2610.06783` (Alman–VW, Oct 2026) | **`51/51`** (`next=None`) | Checked all Dec 2026 citers: `2612.27091` (full `.src` `0` hits), `2612.19657` (abs: LWH/witness hypotheses), `2612.20017` (abs: $\mathrm{FO}^k$ queries), `2612.23038` (abs: AI disruption meta-study), `2612.04317` (abs: Pareto sum), `2612.10907` (full `.src`: integer 3SUM only), `10.5281/zenodo.25178702` (zip inspected — see §2), un-ID'd *"Deterministic Algorithms for 3SUM and Min-Plus Convolution over the Reals"* & *"Real 3SUM on the Additive Real RAM via Prescribed Matrix Entries"* (confirmed Real 3SUM via `search_web`); rest hyperclique/$k$-clique/APSP/Knapsack/unrelated — `0` `5-XOR` / `5-SUM` / `3-XOR` |
| `2111.00486` (DKK, *FOCS 2021*/*JACM 2024*) | **`6/6`** (`next=None`) | `2612.20475` (abs: sparse LPN at constant noise), `2608.08578`, `2505.00206`, `2503.21951`, generalized birthday, crypto chapter — `0` worst-case `5-XOR` |
| `1304.7558` (Abboud–Lewi, *ICALP 2013*) | **`74/74`** (`next=None`) | `2611.36199`, `2610.42012`, `2609.03672`, `2608.27600`, `2608.07309` (quantum), plus 2013–2025 papers — `0` `5-XOR` / $\mathbb{F}_p^D$ `5-SUM` |
| `1305.3827` (Jafargholi–Viola, *CCC 2013*) | **`39/39`** (`next=None`) | `2609.40293` (quantum), `2608.07309` (quantum), `2602.11363` (preprocessed 3SUM), `2503.21951`, `2502.04581`, plus 2013–2022 papers — `0` `5-XOR` / $O(n^{1.9210})$ `3-XOR` |
| `2610.42012` (CIMY, Oct 30, 2026) | **`14/14`** (`next=None`) | `2612.27091`, `2612.20017`, `2612.10907`, `2612.04317`, `2611.41110`, `2611.29061`, `2611.17215`, `2611.16729`, `2611.06231`, `2608.27600`, `2608.22355`, `2603.04689`, Real 3SUM pair — `0` `5-XOR` / $\mathbb{F}_p^D$ |
| `2610.17420` (Majdoddin, Oct 12, 2026) | **`4/4`** (`next=None`) | `2611.29061`, `2611.17215`, `2611.06231`, `2610.42012` — `0` `5-XOR` / $O(n^{1.9210})$ `3-XOR` |

---

## 2. Other Sources & Queries Checked

1. **`tools/novelty_grep.py` (103 files incl. `lluiseriksson` 1,283-repo snapshot & Sweep 8):**
   - Terms: `5-XOR`, `5XOR`, `k-XOR`, `5-SUM`, `2612.10907`, `2503.21951`, `2610.06783`, `selected-entries`, `Amir Carmel`, `3-XOR`, `3XOR`, `1.921`, `2.9917`.
   - Result: `3` incidental lines (`anthropic_README.md`, `fortnow_2026-results.md` for integer `2610.06783`, `eccc-2026-index.md` Max 3-XOR SDP LB); **`0` competing hits**.
2. **`isitsolved.com` `/api/search` (9 queries):**
   - `2612.10907` (`0`), `2503.21951` (`0`), `2610.42012` (`0`), `2610.17420` (`0`), `3-XOR F_p` (`0`).
   - `5-XOR` (`12` unrelated: permutation XOR, garbled AND), `k-XOR` (`12` unrelated OEIS/Lean receipt), `5-SUM` (`20` unrelated Goldbach/Tutte), `selected-entries subset convolution` (`3` unrelated reports).
3. **Figshare API (`POST https://api.figshare.com/v2/articles/search`, 8 queries, `#279`):**
   - `Amir Carmel 3SUM` (`0`), `subset convolution selected entries` (`0`); `5-XOR`, `k-XOR hypothesis`, `5-SUM vector space`, `2612.10907`, `3-XOR subquadratic`, `2610.42012` (`5` unrelated noise each).
4. **`hexagonmath.org/api/v1/works` (12 queries, `#498`):**
   - `5-XOR`, `k-XOR`, `5-SUM`, `3-XOR`, `3XOR`, `2612.10907`, `2610.42012`, `2610.17420`, `2503.21951`, `Carmel`, `subset convolution` — all **`0`**.
   - `k-SUM` (`1` unrelated: `hexagon:2612.00851v1` peaceable queens).
5. **GitHub Search API (5 queries, `#632`):**
   - `2612.10907` (`0`), `2503.21951` (`0`), `"5-XOR" subcubic` (`0`), `"k-XOR" hypothesis` (`0`), `"5-SUM" XOR` (`0`).
6. **Zenodo API (7 quoted queries + `25178702`/`25178703` inspection):**
   - `"5-XOR"`, `"5XOR"`, `"2612.10907"`, `"k-XOR" AND "hypothesis"`, `"selected-entries" AND "subset convolution"`, `"3-XOR" AND "subquadratic"`, `"5-SUM" AND "subcubic"` — all **`0`**.
   - Direct inspection of `10.5281/zenodo.25178702` → `25178703` (`2026-12-14`, *A ledger of fine-grained complexity hypotheses after the 2026 claims*, `07-fine-grained-ledger-code-data.zip`): `ledger.csv`/`ledger.md` list only `E13` ($d$-SUM) and `S11` (Subset Sum), **`0` hits** for `XOR`, `5-XOR`, `5-SUM`, `k-XOR`, `2612.10907`, or `2503.21951`.
7. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`, 3 queries):**
   - `(all:"2612.10907" OR all:"2610.42012" OR all:"2610.17420" OR all:"2503.21951")`: `total=0`.
   - `(all:"5-XOR" OR all:"5-SUM" OR all:"3-XOR" OR (all:"k-XOR" AND all:"subcubic") OR (all:"selected-entries" AND all:"convolution"))`: `total=18` (newest `2612.10907v1`, `2612.02300v2`, `2610.42012v2`, XOR games, average-case/SoS — `0` subcubic `5-XOR`).
   - `((all:"3SUM" OR all:"k-SUM" OR all:"k-XOR") AND (all:"F_2" OR all:"F_p" OR all:"finite field" OR all:"binary" OR all:"XOR"))`: `total=59` (top 12 inspected: `2612.10907v1`, `2611.15839v1`, `2611.08114v1`, `2611.07309v2`, `2610.40941v1`, `2610.30455v1`, `2610.27147v1`, `2610.17420v1`, `2609.17626v1`, `2609.03685v2`, `2608.08578v4`, `2607.29672v1` — `0` subcubic `5-XOR` or `3-XOR` $O(n^{1.9210})$).
8. **Full `.src` grep (`5-XOR|5-SUM|k-XOR|3-XOR|F_2|F_p|\mathbb{F}`):**
   - `2612.27091`: **`0` hits**.
   - `2612.10907`: `8` hits (`main.tex` L244, L321–336, L467 — strictly integer mod-$p$ / spoiler set $F_p$ notation; `0` vector-space or XOR hits).
9. **Web search (`search_web`, 2 queries):**
   - `"5-XOR" OR "5-SUM" "F_2" OR "F_p" "subcubic" OR "2.99" OR "2612.10907" OR "selected-entries subset convolution" 2026`: `0` resolutions.
   - `"k-XOR" "hypothesis" "refuted" OR "broken" OR "subcubic" OR "3-XOR" "1.92" OR "1.93" 2025 OR 2026`: `0` `5-XOR` resolutions (summary notes `2610.17420`'s $n^{1.99451}$ for `3-XOR`/`3-SUM` only; loosely phrases odd-$k$ refutation alongside `k-SUM`, consistent with `2610.42012` integer odd $k$-SUM).
   - `"Deterministic Algorithms for 3SUM and Min-Plus Convolution over the Reals" OR "Real 3SUM on the Additive Real RAM via Prescribed Matrix Entries"`: confirmed strictly Real 3SUM on additive Real RAM (Hexagon Dec 2026).

---

## 3. Uncovered Scope & Residual Limitations

- **OpenAlex HTTP `429`:** All 8 `api.openalex.org` calls returned HTTP `429` (mitigated by Semantic Scholar `next=None` on **all 8/8** papers!).
- **OpenCitations (`doi:10.48550/arXiv.*`):** Returned `0` on all 8 (DataCite arXiv DOI citation indexing lag).
- **Title-filtered S2 citers:** Non-`5-XOR` papers (e.g., `2611.06813`, `2611.03880`, `2612.21213`, `2612.12790`, `2612.10657`, `2612.10885`, `2612.07381`, `2612.03886`, `2611.36199`, `2608.08578`, `2607.29672`, `2610.27147`, `2610.40941`) were filtered by title/abstract without opening `.src`.
- **Unindexed Dec 8–19 deposits:** Private/unindexed preprints posted outside arXiv/Figshare/HexagonMath/GitHub/Zenodo/`isitsolved` cannot be ruled out.
