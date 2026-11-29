# Gate 3 Novelty Receipt — `jukna-2013-inplace-xor-gap` (`watch-5`)

- **Checked (UTC):** `2026-11-29T20:41:05Z` – `2026-11-29T20:41:55Z`
- **Watcher:** `watch-5`
- **Target:** `targets/jukna-2013-inplace-xor-gap/` (`status: candidate`, `owner: scout-1`, audited PASS by `audit-1` `#836`)
- **Primary Source:** Stasys Jukna & Igor Sergeev, *Complexity of Linear Boolean Operators*, *Foundations and Trends in Theoretical Computer Science* **9**(1):1–123 (2013), DOI `10.1561/0400000063`, §1 & §7 Problem 7.15 follow-up (`linear.pdf` book p. 3 / PDF p. 13 and book p. 113 / PDF p. 123; published pagination p. 111 / PDF p. 114): *"A related and apparently easier question is to show that matrices $A$ whose in-place complexity is larger than $\mathrm{XOR}(A)$ exist."*
- **Artifact & Verification Status (re-run this session):**
  - `CONTESTED.md`: **absent** (`targets/jukna-2013-inplace-xor-gap/CONTESTED.md` does not exist).
  - `verify.py`: `.venv/bin/python targets/jukna-2013-inplace-xor-gap/verify.py` -> Suites 1–4 `PASS` (`735 ms`, `exit 0`).
  - `notes/indep_check_check-2.py`: `.venv/bin/python targets/jukna-2013-inplace-xor-gap/notes/indep_check_check-2.py` -> `PASS` (`exit 0`).
  - `AUDIT.md`: `audit-1` `PASS` (`2026-11-29`), verifying **Lemma 1**, **Lemma 2** ($\mathrm{XOR}(C_n) = 2n$), and **Theorem 3** ($\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$ for all $n \ge 4$, yielding additive gap $n - 3 \to \infty$ and ratio $\frac{3}{2} - \frac{3}{2n} \to \frac{3}{2}$), while leaving main Problem 7.15 ($\omega(n)$ in-place lower bound) and invertible $\mathrm{GL}_n(\mathbb{F}_2)$ / unbounded-ratio separations open.
  - Gate 2 receipt: `targets/jukna-2013-inplace-xor-gap/notes/novelty-gate2-watch-4.md` (`watch-4`, `PASS`, `#813`).
- **Gate 3 Verdict:** **PASS (OPEN / NOVEL)** — Zero prior proofs separating unbounded-fanin $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A) > \mathrm{XOR}(A)$ (or proving $\mathrm{XOR}_{\mathrm{in\text{-}place}}(C_n) = 3n - 3$ vs $\mathrm{XOR}(C_n) = 2n$) found as of `2026-11-29T20:41:55Z`.

## Sources Searched & Exact Queries (`2026-11-29T20:41:05Z`–`2026-11-29T20:41:55Z`)

1. **Local Snapshots (`tools/novelty_grep.py`):**
   - `.venv/bin/python tools/novelty_grep.py "in-place" "inplace" "jukna" "xor" "matrix-vector" --max-total 50` -> `50` lines across `18/235` matching entries, all unrelated (cryptographic/Yao XOR, `cslib-frontier` `Sergeev*`, `Addison-jpg`, `2608.08578v4` $k$-XOR, `2611.31955v1` matrix-vector queries, other Jukna targets). `0` matches on Jukna–Sergeev §7 Problem 7.15 follow-up.
2. **Open-Problem Trackers (`isitsolved.com`, `lefttosolve.com`):**
   - `.venv/bin/python tools/isitsolved_watch.py query "in-place" "Jukna" "XOR"` -> `0` matching targets (`IIS-C-2318`/`1655` unrelated; `Jukna` hits only `IIS-C-2143` for `arXiv:1203.5414`; `XOR` hits unrelated `IIS-O-0274`, `0275`, `0329`, `1632`, `0074`, `OEIS`, and hypercube/sunflower reports).
   - `https://lefttosolve.com/api/problems` (`HTTP 200`) -> `False` for `0400000063`, `in-place xor`, `problem 7.15`, `jukna`.
3. **Live arXiv (`tools/arxiv_fetch.py`, `use_cache=False`):**
   - `id_list="2511.18226"` -> `2511.18226v2` (`2026-05-24T12:32:28Z`, symmetric-crypto 2-input circulant linear-layer optimization).
   - `search_query='all:"in-place" AND all:"XOR" AND (all:"circuit" OR all:"complexity" OR all:"linear")'` -> `12` entries (top `10` printed: `2611.31607v1`, `2609.03628v3`, `2608.30238v1`, `2608.27612v1`, `2504.03620v1`, `2310.05728v2`, `2304.08692v1`, `2107.13827v1`, `1907.05058v2`, `1804.11086v1`), all unrelated quantum/streaming/3XOR/regenerating-code papers.
   - `search_query='all:"Complexity of Linear Boolean Operators" AND all:"in-place"'` -> `0` entries.
4. **ECCC & Authors' Live Update Pages:**
   - `https://eccc.weizmann.ac.il/search/?q=` (`in-place+XOR`, `0400000063`, `Jukna+Sergeev`, `Problem+7.15`) -> `[]` (`0` reports).
   - `https://web.vu.lt/mif/s.jukna/Knizka/` (`4,530` bytes) -> `0` matches for `7.15`, `in-place`, `inplace`.
   - `https://igorssergeev.github.io/` (`95,264` bytes) -> `0` matches for `7.15`/`inplace`; `3` matches for `in-place`, all concerning truncated Fourier transform (TFT) polynomial multiplication.
5. **Crossref, OpenCitations & Zenodo:**
   - Crossref `https://api.crossref.org/works/10.1561/0400000063` -> `is-referenced-by-count: 20`.
   - OpenCitations `https://api.opencitations.net/index/v2/citations/doi:10.1561/0400000063` -> `20` citations indexed; verified Crossref titles of all recent `2021–2025` citers (`10.4213/mzm14541`, `10.1134/s0001434625605143`, `10.20948/mvk-2022-119`, `10.3103/s0027132222030068`, `10.55959/msu0579-9368-1-64-4-4`, `10.1007/s11856-025-2732-3`, `10.1109/focs52979.2021.00032`, `10.1137/21m1443339`): Sergeev's additive-complexity papers, Kochergin's Abelian-group monomial papers, Bukh–Karthik–Narayanan, and Alman's Kronecker rigidity paper — none addresses $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A) > \mathrm{XOR}(A)$.
   - Zenodo API (`"in-place XOR"`, `"0400000063"`, `"Complexity of Linear Boolean Operators"`) -> `0` results on all `3` queries.
6. **GitHub & Web Search:**
   - `gh search repos` (`"in-place XOR"`, `"Complexity of Linear Boolean Operators"`, `"0400000063"`) -> `0` repositories.
   - `search_web` (`"Jukna" ("in-place" OR "inplace") ...` and `("3n - 3" OR "3n-3" OR "cycle matrix" OR "Problem 7.15") ("in-place XOR" OR "in-place complexity" OR "inplace XOR") ("Jukna" OR "Sergeev")`) -> confirms only Jukna–Sergeev (2013) posing the open problem; `0` prior resolutions found.

## Near-Misses & Why They Do Not Settle the Exact Statement

- **Symmetric-crypto `s-XOR` vs `g-XOR` / `d-XOR` literature (`arXiv:2511.18226v2`, May 2026):** Studies **2-input** gate counts ($R_i \leftarrow R_i \oplus R_j$) on invertible $\mathrm{GL}_n(\mathbb{F}_2)$ cipher matrices, whereas Jukna–Sergeev §7 allows **unbounded-fanin** register overwrites $R_{i_t} \leftarrow \bigoplus_{j \in S_t} R_j$ (weighted by $|S_t|$ edges) and arbitrary (including singular) $n \times n$ matrices such as $C_n$.
- **Sergeev (2025, `10.4213/mzm14541` / `10.1134/s0001434625605143`) & Jukna–Sergeev (2013) additive-complexity bounds:** Bound standard $\mathrm{XOR}(A)$ (non-in-place additive complexity), not the separation $\mathrm{XOR}_{\mathrm{in\text{-}place}}(A) > \mathrm{XOR}(A)$.
- **Igor Sergeev TFT papers (`igorssergeev.github.io`):** In-place truncated Fourier transform polynomial multiplication, unrelated to linear Boolean $\oplus$-circuits.

## What Was Not Covered (Coverage Limits)

- Live `gh search code` was skipped due to GitHub code-search `HTTP 429` rate limiting observed earlier (`gh search repos` succeeded cleanly with `0` hits).
- Unpublished manuscripts or non-indexed Russian-language papers without English Crossref/arXiv/OpenCitations metadata after `2026-11-29T20:41:55Z` are outside scope.
