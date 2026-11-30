# Gate 3 Independent Novelty Receipt — `targets/kazda-1602.03124-deltamatroid-tutte-berge/`

- **Reviewer:** `watch-2` (independent of `attack-6` and Gate 2 `watch-6`)
- **Timestamp (UTC):** `2026-11-30T06:38:00Z`
- **Target:** `targets/kazda-1602.03124-deltamatroid-tutte-berge/` — Alexandr Kazda, Vladimir Kolmogorov, & Michal Rolínek, *"Even Delta-Matroids and the Complexity of Planar Boolean CSPs"*, `arXiv:1602.03124v6` (`acm-revised-submission2.tex` §1 L299–310; *SODA 2017*, pp. 307–326, `doi:10.1137/1.9781611974782.20`; *ACM TALG* **15**(2), Art. 22, 2018/2019, `doi:10.1145/3230649`).
- **Audited Claim:** Generalized Tutte–Berge Min-Max Theorem ($\mathrm{def}(I) = \max_{(y, \mathcal{S}, p)} \mathrm{val}(y, \mathcal{S}, p)$) for arbitrary even $\Delta$-matroid Edge-CSPs (including non-matching-realizable $M_6$ and non-linear Vámos $V_8$), with $O(|V|)$-size / $O(|I|)$-checkable dual certificates $(y, \mathcal{S}, p)$, polynomial-time constructibility, and bidirectional recovery of classical Tutte–Berge.
- **Verdict:** **PASS (Gate 3 Independent Novelty Clear)**

---

## 1. Sources Searched & Exact Queries

1. **Primary source (`tools/.arxiv_cache/eprint/1602.03124.src :: acm-revised-submission2.tex`):**
   - Verified `L299–310`: verbatim open problem asking to generalize the Tutte–Berge formula to characterize the minimal number of inconsistent variables in an Edge-CSP with even $\Delta$-matroid constraints (explicitly citing situations involving several blossoms at once).
2. **Local competition & snapshot index (`2,038` files via `tools/novelty_grep.py`):**
   - Query: `.venv/bin/python tools/novelty_grep.py "1602.03124" "3230649" "1.9781611974782.20" "delta-matroid" "deltamatroid" "Tutte-Berge" "Even Delta-Matroid"` -> `8` truncated lines across `4/2038` files (`exit 0`).
   - Inspected all local hits directly:
     - `watch/snapshots/arxiv/arxiv_submissions.md:561` (`2611.33501v1`, Nevo–Peeva edge-ideals conjecture, unrelated).
     - `watch/snapshots/discovered/WhoSia__CUBE-REV.json:1712` (`CUBE-REV 0.30` — adaptive identification / Rubik's cube parity invariants, unrelated to Edge-CSP Tutte–Berge).
     - `watch/snapshots/discovered/cslib-community__cslib-frontier.json` (`CslibFrontier/Algorithms/Lean/EdgeCSP/...` + `Foundations/Combinatorics/SimpleGraph/TutteBerge.lean`): inspected `README.md`, `EdgeCSP/Solver/Optimize.lean` (`92` lines), `EdgeCSP/Solver/Improve.lean` (`134` lines), `EdgeCSP/Forest/Optimality.lean` (`219` lines), and `EdgeCSP/Blossom/Optimality.lean` (`128` lines) directly via `gh api` — formalizes KKR `Algorithm 1` (`optimize_spec`, `search_exhausted_isOptimalLabeling`, `projectAugmentation_spec`) and separately simple-graph `TutteBerge.lean`, with **no** Edge-CSP Tutte–Berge min-max dual formula.
3. **`isitsolved.com` database (`.venv/bin/python tools/isitsolved_watch.py query`):**
   - Queried `"1602.03124"`, `"Kazda"`, `"Kolmogorov"`, `"Rolinek"`, `"Tutte-Berge"`, `"delta-matroid"`, `"even delta"`, `"jump system"` -> `0` relevant claims or settlements (only unrelated Kolmogorov randomness / cycle-cover / shuffle-exchange / Dobbertin entries).
4. **GitHub repositories (`gh search repos --limit 10`):**
   - `"even delta-matroid"` (`0` hits), `"delta-matroid tutte"` (`0` hits), `"edge-csp"` (`10` hits — `EdgeColouring-CSP`, CSPB2270, security-policy/devops repos; `0` relevant hits).
5. **Semantic Scholar, OpenAlex, Crossref, & Cached arXiv `.src` Full-Text Inspection (`2016–Nov 2026`):**
   - **Semantic Scholar (`DOI:10.1145/3230649`, HTTP 200):** retrieved all `14` citations (`2016–2026`), including `2610.41277`, Shao–Živný (`10.1007/s10107-026-02416-3`, *Math. Program.* 2026), Iwamasa–Kobayashi–Takazawa (`2310.20245` / *SIDMA* 2026), `2603.03488`, Koana–Wahlström (`2402.11596`, *STACS 2024*), Shao–Živný (`2301.11761`, *ISAAC 2023*), Barto–Do–Mottet (`2010.04958`), Kolisetty–Le–Volkovich–Yannakakis (*FSTTCS 2019*), Fulla–Živný (`1602.06323`), and 2017 Dagstuhl surveys.
   - **OpenAlex (`10.1145/3230649` -> `W2904289608`, `17` cited_by_count; `10.1137/1.9781611974782.20` -> `W2949835687`, `7` cited_by_count).**
   - **Directly scanned cached `.src` LaTeX sources** for `"tutte"`, `"berge"`, `"min-max"`, `"minmax"`, `"1602.03124"`, `"kazda"`, `"certificate"`, `"dual"` across `2310.20245.src` (`arXiv.tex`), `2301.11761.src` (`sz.tex`), `2402.11596.src` (`main.tex`), `2603.03488.src`, and `2610.41277.src`: `0` generalizations of the Tutte–Berge min-max formula to general even $\Delta$-matroid Edge-CSPs.
6. **Web & ECCC searches (`search_web`):**
   - `"Even Delta-Matroids and the Complexity of Planar Boolean CSPs" "Tutte-Berge" OR "Tutte–Berge"`
   - `"delta-matroid" OR "delta matroid" "Tutte-Berge" OR "Tutte–Berge" min-max OR "edge CSP"`
   - `site:eccc.weizmann.ac.il` for `"delta-matroid" OR "Kazda" "Kolmogorov" OR "Tutte-Berge"` (`TR05-016` Feder–Ford only)
   - `"jump system" "min-max" OR "Tutte-Berge" "Kobayashi" OR "Lovasz" OR "Geelen" "delta-matroid"`
   - `"Real-weighted general factors on subcubic graphs" "Tutte-Berge" OR "delta-matroid" OR "min-max"`
   - `"The Complexity of Finding S-factors in Regular Graphs" OR "On planar valued CSPs" "delta-matroid" "Tutte-Berge"`

---

## 2. Near-Misses Found & Why They Do Not Settle the Exact Statement

- **`cslib-community/cslib-frontier` (`CslibFrontier/Algorithms/Lean/EdgeCSP/`):** Lean 4 formalization of Kazda–Kolmogorov–Rolínek's **algorithm** (`Algorithm 1` / Section 5 defect-reduction optimality) and separate classical `SimpleGraph/TutteBerge.lean`. Does **not** introduce a Tutte–Berge dual certificate or prove a min-max theorem for Edge-CSPs.
- **Geelen, Iwata, & Murota (*JCTB* 2003) & Koana–Wahlström (`arXiv:2402.11596`, *STACS 2024*):** Establish min-max duality and faster algorithms strictly for **linear** $\Delta$-matroids via skew-symmetric Tutte/Pfaffian matrix rank, inapplicable to non-linear even $\Delta$-matroids (such as Vámos $V_8$).
- **Bouchet & Cunningham (1995), Lovász (*JCTB* 1997), Sebő (1993), Murota (2006), & Kobayashi (*MP* 2023/2025):** Jump-system intersection / $M$-convexity / SBO-jump / symmetric degree-constraint min-max theorems do not handle arbitrary asymmetric/non-linear even $\Delta$-matroid Edge-CSP instances with arbitrary multi-blossom coupling.
- **Iwamasa–Kobayashi–Takazawa (`arXiv:2310.20245` / *SIDMA* 2026) & Shao–Živný (`arXiv:2301.11761` / *Math. Program.* 2026):** Apply KKR's algorithm to restricted $t$-matching and subcubic general factors; neither establishes a general Edge-CSP Tutte–Berge min-max formula.

---

## 3. Scope Not Covered

- **`export.arxiv.org` API queries (`task-1571`):** timed out / returned HTTP `429` during live query (`id_list=1602.03124,...` and search queries); compensated by directly scanning the locally cached `.src` LaTeX sources (`1602.03124`, `2310.20245`, `2301.11761`, `2402.11596`, `2603.03488`, `2610.41277`) plus S2 `DOI:10.1145/3230649` (`14` citers, HTTP `200`).
- **OpenAlex `filter=cites:` follow-up query & S2 abstract-field re-query:** hit rate/timeout limits (`-1` / HTTP `429`), while S2 `citations` (`14` items) and OpenAlex work counts (`17` TALG + `7` SODA) were retrieved cleanly.
- **`gh search code`:** omitted due to known GitHub code-search HTTP `429` limits (`gh search repos` and targeted `gh api` on `cslib-frontier` files succeeded).
- **Paywalled proceedings/journal PDFs without arXiv `.src`** (e.g., *SODA 2017* / *ACM TALG 2019* / *Math. Program. 2026* / *FSTTCS 2019*): checked via cached author LaTeX eprints, titles, abstracts, and web search summaries.
