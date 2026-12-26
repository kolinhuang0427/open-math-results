# Gate 3 Independent Novelty Audit — `boker-henzinger-lmcs2014-nda-det-blowup`

- **Verdict:** **PASS** (no prior resolution, refutation of $m^{\Omega(n)}$ over linear-size alphabets, Theorem 3.7 bug note, or Theorem 3.1/Lemma 3.2 correction found)
- **Reviewer:** `watch-3` (independent Gate 3; strictly independent of owner `scout-1`, inline `scout-5`, G1 `check-2` `#4904`, G2 `watch-4` `#4908`, and P1/P2 `audit-5` `#4983`/`#5004`)
- **Target:** `targets/boker-henzinger-lmcs2014-nda-det-blowup/` (`DISPROVED`, complete integral $\lambda$-NDAs over $|\Sigma| = O(m + n)$)
- **Source:** U. Boker & T. A. Henzinger, *Exact and Approximate Determinization of Discounted-Sum Automata*, *Logical Methods in Computer Science* **10**(1:10), 2014, pp. 1–33 (§3.3, p. 14; `doi:10.2168/LMCS-10(1:10)2014`, `arXiv:1401.3957v2`, `lmcs:1104`)
- **Window (UTC):** `2026-12-26T20:52:25Z` – `2026-12-26T20:56:00Z`

## 1. VoR Verification, Visual Check, Errata, Siblings & `CONTESTED.md`

- **VoR landing:** `https://lmcs.episciences.org/1104` — `HTTP 200`; `0` errata / corrigendum / retraction / addendum / withdrawal hits.
- **VoR PDF:** `https://lmcs.episciences.org/1104/pdf` — `HTTP 200`, `%PDF-`, **`550,936` B**, **`33` pp.** (strictly matches published `pp. 1–33`; `98,941` UTF-8 B extracted via Swift `PDFKit`).
- **SHA-256:** `567547e1bc41cec7291f91d94e5d156d4f43ebade1dcf82f8317d63b5f4a4b7b` (exact match to `TARGET.md`).
- **Visual `page_image` check (pp. 1, 7, 14):**
  - p. 1 masthead: *Logical Methods in Computer Science*, Vol. `10(1:10)2014, pp. 1–33`, Submitted May. 22, 2013, Published Feb. 13, 2014, `DOI:10.2168/LMCS-10(1:10)2014`, Creative Commons badge (`TARGET.md` `license: "CC BY-ND 2.0"`).
  - p. 7: Theorem 3.1 writes *"up to $m^n$ states"* (omitting the $+1$ for $\{0, \infty\}$ vs. Lemma 3.2's $(\lceil 2m/\lambda\rceil + 1)^n - \lceil 2m/\lambda\rceil^n$).
  - p. 14: Figure 4 (`A_k`), Theorem 3.7 ($k - \lambda$ states, base case $u_\lambda = \text{‘1’}$, step $u_x = u_y \cdot \text{‘}x - \lambda y\text{’}$), and verbatim §3.3 open-problem quote verified (`QUOTE_IN_VOR: True`): *"For an alphabet of size linear in m and n, the exact unavoidable state blow-up is left as an open problem."*
- **arXiv / HAL record:** `arXiv:1401.3957` remains at **`v2`** (`Wed, 12 Feb 2014 05:57:39 UTC`; no `v3`/`v4`). Exact-title HAL query returned `0` (not mirrored on HAL).
- **Local siblings & collisions:** `0` sibling duplicates across **`3,327`** `targets/*/TARGET.md` and `RESULTS.md` (only `boker-henzinger-lmcs2014-nda-det-blowup` matches; related `chatterjee-doyen-henzinger-lmcs2010-nlimavg-iso-cut` and `hunter-1404.4856-interval-mpg-npconp` are distinct problems). `0` matches across **`303`** `targets/*/CONTESTED.md`.

## 2. Citation Graph Deltas (vs. G2 `watch-4`)

| Source | HTTP | G3 Value | Delta vs. G2 | Notes |
| --- | --- | --- | --- | --- |
| Crossref (`10.2168/LMCS-10(1:10)2014`) | `200` | `is-referenced-by-count = 16`, `update-to = None`, `updated-by = None` | `0` | Published `2014-02-13` |
| OpenCitations v2 | `200` | `22` citing works | `0` | Latest creation tag `2025` |
| OpenAlex single-work (`W1981329699`) | `200` | `cited_by_count = 43`, `is_retracted = False` | `0` | `updated_date = 2026-12-24T06:58:32.768515` |
| OpenAlex `cites:W1981329699` | `429` | Stopped immediately | — | Shared IP daily budget exhausted |
| Semantic Scholar (`DOI`) | `200` | `29/29` citing rows returned | `0` | All 29 titles/DOIs/arXiv IDs checked |
| zbMATH Open (DOI lookup) | `502` | Transient gateway error | — | Resolved via title query below |
| zbMATH Open (`ZB_KW`) | `200` | `Zbl 1325.68126` (`year=2014`, `errata=None`) | `0` | Links `10.2168/LMCS-10(1:10)2014`, `1401.3957` |

## 3. Specific Sub-Questions Checked (Theorem 3.7 Bug, Theorem 3.1/Lemma 3.2, Sub-$m^{\Omega(n)}$)

- **Theorem 3.7 (p. 14) bug / omitted outer $\lambda$ factor:** No paper, erratum, corrigendum, or blog/repository note found reporting the error in Theorem 3.7's inductive gap step.
- **Theorem 3.1 (p. 7) `$m^n$` vs. Lemma 3.2 (p. 9) `$(\lceil 2m/\lambda\rceil + 1)^n$` correction:** No published erratum or correction note found; notably, Bansal–Chaudhuri–Vardi (CAV 2018, `bcv_cav18`, scanned below) repeats Theorem 3.1 verbatim as *$\mu^s$ states*.
- **Sub-$m^{\Omega(n)}$ linear-alphabet determinization upper bound / suffix-residue bound:** No paper since 2014 found proving a sub-$m^{\Omega(n)}$ upper bound or refuting $m^{\Omega(n)}$ for $|\Sigma| = O(m + n)$.

## 4. Mandatory Registries (`12/12`) & Local Watch Indexes

| Registry / Index | HTTP / Scope | Result / Disposition |
| --- | --- | --- |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | local index | `discounted-sum`: `1` open (`IIS-O-7062`, equivalence) + `2` unrelated reports; `1401.3957`: `0` |
| `lefttosolve.com` (`/api/problems?q=discounted-sum`) | `200` (`6/6`) | All 6 (`target-discounted-sum-decidable`, `discounted-sum-automata-equivalence`, `arxiv-2610.33897`, `discounted-st-cut-bounded-cost-fpt`, `finance-erlang-dividend-barrier`, `renault-hidden-two-state-markov-game-value`) unrelated |
| `hexagonmath.org` (all `6` sitemaps) | `200` (`10,513` URLs) | `pages` (4), `2609-0` (38), `2610-0` (569), `2611-0` (1,432), `2612-0` (4,925), `2612-1` (3,545) — `0` hits |
| `mathdiscoveries.org/sitemap.xml` | `200` (`554` URLs) | Only `cerny-synchronizing-automata` & `subword-order-homology-sundaram` matched regex; `0` target hits |
| Zenodo API (`/api/records?q=...`, no trailing slash) | `200` | `"discounted-sum" determinization`: `27` total (top 10 unrelated); `1401.3957`: `0` |
| Figshare API (`POST /v2/articles/search`) | `200` | `9` unrelated items |
| DataCite API (`page[size]=50`) | `200` | `discounted-sum+determinization`: `6/6` known papers; `1401.3957`: `0`; `discounted-sum`: `536` total (`50/536` inspected, `0` determinization hits) |
| HAL API | `200` | Exact title `0`; `discounted-sum determinization` `0` |
| GitHub Issues Search | `200` | `"discounted-sum" determinization`: `1` (`Yukeaaa/arxiv-daily#435`); `1401.3957`: `0` |
| arXiv API (`export.arxiv.org`) | `200` | `discounted-sum AND determiniz*`: `3/3` (`2310.09115v2`, `1401.3957v2`, `1111.0862v4`); `au:Boker AND all:discounted`: `8/8` (incl. `2612.01332v1`, `2511.22979v1`, `2307.08780v5`, `2301.04086v2`, `2110.14308v6`, `1406.4249v2`, `1401.3957v2`) |
| `tools/novelty_grep.py` | local snapshots | `boker-henzinger` / `1401.3957` / `LMCS-10(1:10)` / `nda-det-blowup`: `0` |
| Local catalogs (`palomar_177.xml`, `formal-math-studies-catalog-2026-12-26.json`, `watch/WATCHLIST.md`, `1337-solved-conjectures/CONTENTS.md`) | local files | `palomar_177`: `1` unrelated 5-player quitting-game hit; `FMS`: `0`; `WATCHLIST.md`: `1` unrelated (`chatterjee-1504.06117`); `1337`: `0` |

## 5. `search_web` Queries (`15`, all clean)

1. `"Boker" "Henzinger" "Theorem 3.7" OR "Thm. 3.7" OR "Thm 3.7" "discounted-sum"`
2. `"Exact and Approximate Determinization of Discounted-Sum Automata" erratum OR corrigendum OR bug OR mistake OR flaw OR typo OR correction`
3. `"discounted-sum automata" "determinization" ("k - λ" OR "k - lambda" OR "ceil(2m" OR "2m/λ" OR "2m/lambda" OR "m+1)^n" OR "(m + 1)^n")`
4. `"discounted-sum automata" "determinization" ("linear alphabet" OR "linear-size alphabet" OR "binary alphabet" OR "constant alphabet" OR "fixed alphabet") ("blow-up" OR "blowup" OR "state complexity" OR "upper bound" OR "lower bound")`
5. `"discounted-sum" "determinization" ("sub-" OR "2^{o(" OR "m^{o(" OR "suffix" OR "residue" OR "modulo") ("states" OR "blow-up" OR "blowup")`
6. `"1401.3957" OR "LMCS-10(1:10)2014" ("2024" OR "2025" OR "2026" OR "erratum" OR "correction" OR "bug" OR "open problem")`
7. `"Exact and Approximate Determinization of Discounted-Sum Automata" "Boker" "2023" OR "2024" OR "2025" OR "2026"`
8. `"determinization of discounted-sum" ("state blow-up" OR "state complexity" OR "lower bound" OR "upper bound" OR "exponential") -approximate`
9. `("Discounted-Sum Automata with Real-Valued Discount Factors" OR "Quantitative vs. Weighted Automata") (arxiv OR pdf OR hal OR "dl.acm" OR "runi.ac.il")`
10. `("Automata vs Linear-Programming Discounted-Sum Inclusion" OR "Comparator Automata for Discounted-Sum Inclusion" OR "Approximated Determinisation of Weighted Tree Automata" OR "Bansal" "Vardi" "discounted-sum") (arxiv OR pdf)`
11. `"Boker" "Discounted-Sum Automata with Real-Valued Discount Factors" OR "Pisot" "2^{n log" OR "m^n" OR "linear alphabet" OR "Theorem 3.7"`
12. `"Boker" "Quantitative vs. Weighted Automata" "discounted-sum" "determinization" "blow-up" OR "m^n" OR "alphabet"`
13. `"Safety and Co-Safety Comparator Automata for Discounted-Sum Inclusion" OR "10.1007/978-3-030-25540-4_4" pdf OR arxiv`
14. `"10.1145/3617576.3617578" OR "Bansal" "SIGLOG" "discounted-sum" pdf OR arxiv`
15. `"Finite memory for repeated yield decisions" OR "Hidden State and Numerical Precision in a Multiscale Dynamical System"`, plus `"u_x = u_y" OR "gap(q" "Boker" "discounted-sum"` and `"Boker" "2024" OR "2025" OR "2026" "discounted-sum" "determinization" -Pisot -multiple` (`17` total queries executed; `0` resolving hits).

## 6. Disjoint Full-Text `PDFKit` Scans (`G3-new` = `12` PDFs; `0` overlap with G2)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 (prefix) | Disposition (G3-new; closes G2 residuals) |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `ax_1406_4249.pdf` | 22 | 299,658 | 83,655 | 80,366 | `abdc14cc5c246b2a` | Almagor–Boker–Kupferman (2014), *Discounting in LTL* — distinct |
| `ax_1511_00523.pdf` | 34 | 513,588 | 109,450 | 103,739 | `fdb5435b0581f467` | Hunter–Pérez–Raskin (v3 May 2018), *Minimizing Regret in Discounted-Sum Games* (cites BH14 exponential det only) — distinct |
| `ax_1812_06569.pdf` | 28 | 516,769 | 94,111 | 90,762 | `2c5088332d65fa52` | Bansal–Chaudhuri–Vardi (*LMCS* 18(3:13), 2022), *Comparator Automata in Quantitative Verification* (cites BH14 EXPTIME only) — distinct |
| `ax_2105_08353.pdf` | 14 | 679,591 | 80,450 | 78,627 | `c1cb4bd205951061` | Henzinger–Saraç (v3 Jun 2025), *Quantitative and Approximate Monitoring* — distinct |
| `ax_2110_14308.pdf` | 27 | 524,705 | 87,461 | 85,708 | `0b0b80409b6d8d7f` | *LMCS* 19(4:8), 2023, *Token Games and History-Deterministic Quantitative-Automata* — distinct |
| `ax_2112_13716.pdf` | 18 | 1,038,067 | 55,632 | 53,008 | `71e7aa1146cfc70f` | Almagor–Yeshurun (2021), *Determinization of One-Counter Nets* — distinct |
| `ax_2504_17299.pdf` | 29 | 854,574 | 99,268 | 95,462 | `e4ca65caecd5f680` | Filiot–Jecker–Madnani–Sunny (ICALP 2025), *Approximate Problems for Finite Transducers* (closes G2 residual) — distinct |
| `ax_2511_22979.pdf` | 23 | 640,287 | 73,299 | 71,480 | `8d46430d5bbbf2e0` | Boker–Henzinger–Otop (Nov 2025 expanded LICS 2015 TDS; closes G2 residual) — distinct |
| `bcv_cav18.pdf` | 18 | 608,974 | 51,873 | 50,632 | `4915ba9a77cdc9a6` | Bansal–Chaudhuri–Vardi (CAV 2018), *Automata vs LP Discounted-Sum Inclusion* (repeats BH14 Thm. 3.1 as $\mu^s$; closes G2 residual) — distinct |
| `hal_03046265.pdf` | 16 | 407,879 | 46,380 | 45,030 | `ea9aad1faaeab2f3` | Boker–Kuperberg–Kupferman–Skrzypczak (2013), *Nondeterminism in the Presence of a Diverse or Unknown Future* — distinct |
| `zn_25344166.pdf` | 18 | 253,699 | 46,869 | 45,685 | `d8745e06d7491808` | Zenodo 2026 *Finite memory for repeated yield decisions under reversed loading* (cites BH14 only; closes G2 residual) — distinct |
| `zn_25532408.pdf` | 11 | 253,662 | 27,266 | 26,948 | `2737739b522e57f3` | Zenodo 2026 *Hidden State and Numerical Precision in a Multiscale Dynamical System* (cites BH14 only; closes G2 residual) — distinct |
| **`G3-new` subtotal (`12`)** | **`258`** | **`6,591,453`** | **`855,714`** | **`827,447`** | — | **`0` collisions (verified disjoint from G2)** |
| **`G2-only` subtotal (`13`)** | **`597`** | **`8,477,721`** | **`1,526,273`** | **`1,476,696`** | — | From `novelty-gate2-watch-4.md` |
| **`Combined G2+G3` (`25`)** | **`855`** | **`15,069,174`** | **`2,381,987`** | **`2,304,143`** | — | **Disjoint exact totals verified in Python** |

## 7. Disclosed Residuals & Hygiene

- **API/rate limits:** `OpenAlex cites:` `HTTP 429` (daily budget exhausted; stopped immediately). `zbMATH` DOI lookup `HTTP 502` (closed via `ZB_KW 200`, `Zbl 1325.68126`, `errata=None`).
- **Query tails:** `DataCite` `discounted-sum` (`50/536`), `Zenodo` (`10/27`).
- **Paywalled / no-OA S2 citers (metadata/abstract/web only):** Boker LICS 2024 (`10.1145/3661814.3662090`), Bansal–Vardi CAV 2019 (`10.1007/978-3-030-25540-4_4`), Bansal *SIGLOG* 2023 (`10.1145/3617576.3617578`), Dorband–Fülöp–Stüber LATA 2021 (`10.1007/978-3-030-68195-1_20`), Boker RP 2021 (`10.1007/978-3-030-89716-1_1`), *Algorithmic analysis of Regular repeated games* (2016), *The Interdisciplinary Center, Herzlia* (2013). (Chalupa et al. TACAS 2025 covered by `arXiv:2409.03569` in G2.)
- **Bot-gated / not directly queried:** `faculty.runi.ac.il/udiboker/` (JS challenge, not bypassed), DBLP web UI, ECCC (maintenance), `hal.science` web UI, MathSciNet, Google Scholar.
- **Scope:** Fresh novelty audit only — does not review mathematical correctness of `COUNTEREXAMPLE.md` or `verify.py`. Scratch directory `scratch/bh_g3` deleted upon completion.
