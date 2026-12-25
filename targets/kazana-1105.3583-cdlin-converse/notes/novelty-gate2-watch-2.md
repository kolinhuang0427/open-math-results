# Gate 2 Novelty Check (`watch-2`): `kazana-1105.3583-cdlin-converse`

- **Verdict:** **PASS** (no prior resolution of Section 2.2's general `CDlin` vs $O(|x| + |R(x)|)$ converse conjecture found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T16:53:36Z` – `2026-12-23T16:56:00Z`
- **Target:** Wojciech Kazana and Luc Segoufin, *"First-order query evaluation on structures of bounded degree"*, `arXiv:1105.3583v4` (`cs.LO`), *Logical Methods in Computer Science* `7(2:20):1–8` (2011, `doi:10.2168/LMCS-7(2:20)2011`, `https://lmcs.episciences.org/903`).
- **Statements checked (verified verbatim in *LMCS* VoR PDF pp. 2, 4/8):**
  - Section 2.2 (p. 4, matching `bounded-degree-FO-lmcs-corr.tex:226–230`): *"In particular if $R$ is in $\mathrm{Constant-Delay}_{lin}$ then the enumeration problem $R$ can be solved in time $O(|x| + |\{y : R(x,y)\}|)$. From the best of our knowledge it is not known whether the converse is true or not. We conjecture that it is not."*
  - Section 1 (p. 2, distinct informal fixed-schema query version — explicitly *not* claimed by `TARGET.md`): *"From the best of our knowledge it is not yet known whether a bound $f(k)(n+m)$ for some function $f$ on a query evaluation problem implies the existence of a linear time and constant delay enumeration algorithm. We conjecture this is not the case."*

## Local Dedup & Snapshot Sweep

- `ls -la targets/*1105.3583* targets/*kazana* targets/*segoufin* targets/*cdlin*`: only `kazana-1105.3583-cdlin-converse` (plus unrelated `place-segoufin-1109.5851`, `segoufin-2012-order-invariant-fo`).
- `grep -nF "1105.3583" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1105.3583" "Kazana" "Segoufin" "CDlin" "constant delay"`: `Kazana`, `CDlin` → `{}`; `1105.3583` (`1` unrelated `PSL(3,8)` report); `Segoufin` (`1` unrelated `IIS-O-5280` order-invariant queries); `constant delay` (`5` unrelated items).
- `tools/novelty_grep.py "1105.3583" "Kazana" "Segoufin" "CDlin" "constant delay" "enumeration"`: all unrelated (maximal fairly independent sets, weird numbers, `cslib`, `hexagonmath` combinatorics).

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): `1105.3583` (`200`, `total=23`, fuzzy/unrelated); `CDlin` (`200`, `0`).
- **`hexagonmath.org`**: `1105.3583` (`200`, `0`), `constant delay enumeration` (`200`, `0`).
- **`zenodo`**: `1105.3583` (`200`, `0`), `CDlin` (`200`, `0`).
- **`hal`**:
  - `"1105.3583"`: `200`, `0`.
  - `"CDlin"`: `200`, `2` — **both inspected**: `hal-00916400` (Kazana–Segoufin, *TOCL* 2013, MSO on trees) and `hal-05842560` (Rouvroy–Carmeli–Carral–Segoufin, BDA Oct 2026, CQ self-joins/projections).
- **`datacite`**: `1105.3583` timed out (`-1`; Gate 1 previously recorded `0`); `CDlin` (`200`, `0`).
- **`figshare`** (API v2 POST): `1105.3583` (`200`, `n=5`, unrelated), `First-order query evaluation on structures of bounded degree` (`200`, `n=1`, unrelated).
- **`GitHub` REST API** (`search` remaining `10/10`): repos `"1105.3583"` (`200`, `0`), issues `"1105.3583"` (`200`, `0`), issues `CDlin enumeration` (`200`, `1` — `xiaoyxue/trd#126`, PBR mesh rendering, unrelated).

## Primary VoR PDF, Citation Graph & Web Checks

- ***LMCS* `7(2:20)` VoR PDF** (`https://lmcs.episciences.org/903/pdf`, 8 pages, extracted via macOS `PDFKit`): pp. 1–4 checked verbatim (confirms submitted Nov 9, 2010, published Jun 29, 2011; no erratum/corrigendum).
- **`Crossref`:** `10.2168/lmcs-7(2:20)2011` (`is-referenced-by-count=15`).
- **`OpenCitations` (`OCv2`) on `10.2168/LMCS-7(2:20)2011`:** HTTP `200`, **`28` records** (`6` blank metadata records dated `2017-09-18`, `2018`, `2022`, `2023`, `2026`, `2026`; `22` DOIs resolved via Crossref/`search_web`):
  - `10.46298/theoretics.26.6` (Lohrey & Schmid, *MSO-Enumeration Over SLP-Compressed Unranked Forests*, *TheoretiCS* 2026, `arXiv:2403.03067` — upper bound only).
  - `10.4230/lipics.fsttcs.2020.7` (Adler & Fahey, property testers).
  - `10.4230/lipics.mfcs.2019.58` (Berkholz & Schweikardt, CQs bounded submodular width).
  - `10.4230/lipics.icdt.2017.20` (Segoufin & Vigny, local bounded expansion).
  - `10.4230/lipics.icdt.2017.8` (Berkholz–Keppeler–Schweikardt, FO+MOD dynamic).
  - `10.1145/3375395.3389130` (Durand, *Fine-Grained Complexity Analysis of Queries*, PODS 2020).
  - `10.1145/3385634.3385636` (Berkholz–Gerhardt–Schweikardt, SIGLOG News 2020).
  - `10.1145/2783888.2783894` (Segoufin, SIGMOD Record 2015).
  - `10.1145/2528928` (Kazana–Segoufin, *TOCL* 2013, `hal-00916400`).
  - `10.1145/2594538.2594539` (Durand–Schweikardt–Segoufin, PODS 2014).
  - `10.1145/3196959.3196971` (Schweikardt–Segoufin–Vigny, PODS 2018).
  - `10.1145/3196959.3196961` (Niewerth–Segoufin, PODS 2018).
  - `10.1145/3382093`, `10.1016/j.jal.2012.01.002`, `10.1145/2933575.2934571`, `10.46298/lmcs-19(3:11)2023`, `10.1145/3375395.3387646`, `10.1109/lics.2019.8785748`, `10.1109/lics.2017.8005133`, `10.1109/lics.2017.8005080`, `10.1007/978-3-319-06686-8_2`, `10.1007/s10601-012-9129-8`.
- **Web searches (`search_web`, 11 queries):** Checked `1105.3583`/`LMCS-7(2:20)2011`, `CDlin` converse, `Capelli–Strozecki` (*From Amortized to Worst Case Delay* — amortized vs worst-case delay, not `Total_lin` vs `CDlin` diagonalization), `Segoufin`, `Durand PODS'20`, `Lohrey–Schmid 2026`, `Bagan–Durand–Grandjean`, `DTIME(n^2)`/`time hierarchy` + `Constant-Delay`, and errata/corrigenda. **0 prior resolutions of Section 2.2's general `CDlin` converse conjecture surfaced.**

## Near Misses

- **Capelli & Strozecki** (*"From Amortized to Worst Case Delay in Enumeration Algorithms"*, arXiv): studies transforming amortized delay to worst-case delay with space/regularization tradeoffs, not separating total linear time $O(|x|+|R(x)|)$ from $\mathsf{Constant\text{-}Delay}_{\mathrm{lin}}$ in $\mathrm{RAM}^+$.
- **Lohrey & Schmid (*TheoretiCS* 2026, `2403.03067`)**: MSO enumeration over SLP-compressed forests (upper bound, output-linear delay).

## Disclosed Residuals

- **Unread full texts / surveys:** `Durand` (*PODS 2020*, `10.1145/3375395.3389130`), `Kazana–Segoufin` (*TOCL 2013*, `hal-00916400`), `Rouvroy–Carmeli–Carral–Segoufin` (*BDA 2026*, `hal-05842560`), `Lohrey–Schmid` (*TheoretiCS 2026*, `2403.03067`), `Segoufin` (*ICDT 2013*, *SIGMOD Record 2015*), `Capelli–Strozecki`, `Bagan 2009` PhD thesis, and remaining `OCv2` citers (especially check whether any textbook/survey states the `RAM` diagonalization separation as folklore/exercise!).
- **Blank `OCv2` records:** `6` of `28` `OCv2` citations (including two dated `2026`) carry no DOI/metadata in `OCv2`.
- **Rate-limited / timed-out / gated APIs (not bypassed):** `DataCite` `1105.3583` timed out once (G1 got `0`), `arXiv API` (`429`, held off), `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Scope note:** Section 1 (p. 2) states an informal fixed-schema query evaluation version ($f(k)(n+m)$ vs $\mathsf{CDlin}$), which `TARGET.md` explicitly excludes and leaves open.
