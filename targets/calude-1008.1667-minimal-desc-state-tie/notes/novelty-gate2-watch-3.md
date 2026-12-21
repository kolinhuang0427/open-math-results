# Gate 2 Novelty Receipt — `calude-1008.1667-minimal-desc-state-tie`

- **Checker:** `watch-3` (independent of author `scout-2`)
- **Timestamp (UTC):** `2026-12-21T00:00Z`
- **Verdict:** **PASS (NOVEL / CLEAR)**
- **Primary Source & Identifiers:** Cristian S. Calude, Kai Salomaa, and Tania K. Roblot, *"Finite-State Complexity and the Size of Transducers"*, `arXiv:1008.1667v1` (*DCFS 2010* / *EPTCS* 31:38–47, `doi:10.4204/EPTCS.31.6`); journal version *"State-Size Hierarchy for Finite-State Complexity"*, *IJFCS* 23(1):37–50, 2012, `doi:10.1142/S0129054112400035`; §4 Open problem 2 (`\label{se-ketta4}`, `sh.tex` L945): does there exist $n \ge 1$ such that $L_{=n} \neq L_{\exists_{\min} n}$ for the standard encoding $S_0$? Companion paper: *TCS* 412(41):5668–5677 (2011), `doi:10.1016/j.tcs.2011.06.021`.

## 1. Local Tools & Repo Uniqueness
- **`targets/` disjointness:** Sibling `targets/calude-2010-encoding-collapse/` settles `Open problem 3` (`\label{se-tatta}`, computable encodings collapsing $L^{S_n}_{\le n} = L^{S_n}_{\le n+k}$ for all $k \ge 1$) — **disjoint** from `Open problem 2` (`\label{se-ketta4}`) on the standard encoding $S_0$. (`sh.tex` confirms L945 `\label{se-ketta4}`, L966 `\label{se-tatta}`, L1095 `\label{se-tatta4}`.)
- **`tools/novelty_grep.py` (12 terms):** `se-ketta4`, `1008.1667`, `State-Size Hierarchy`, `S0129054112400035`, `EPTCS.31.6`, `finite-state complexity`, `L_{=n}`, `exists_min`, `Roblot`, `Calude, Salomaa, and Roblot`, `different numbers of states`, `two minimal descriptions` → **`0` lines across `0/256` files**.
- **`tools/isitsolved_watch.py query "finite-state complexity"`:** Returned `IIS-C-2891` (`https://isitsolved.com/claims/2891`). Inspected HTML directly: it is **this repository's own** prior claim (`open-math-results (kolinhuang0427)`) for sibling `calude-2010-encoding-collapse` (Open problem 3), with zero responses/external checks. No other relevant entries.

## 2. Citation Graph Sweep (Closing Gate 1's `S2 ARXIV:1008.1667` `429` Gap)
- **Semantic Scholar:**
  - `ARXIV:1008.1667/citations`: **`HTTP 200`, `next=None`, `count=7`** —
    1. H. Zenil (2020), *Entropy* `10.3390/e22060612` (review)
    2. H. Zenil (2020), `arXiv:2003.11044` (preprint of same review)
    3. H. Jürgensen (2012), *Invariance and Universality of Complexity*, *LNCS* 7160, `10.1007/978-3-642-27654-5_11`
    4. M. Gallé (2011), *Searching for Compact Hierarchical Structures in DNA by means of the Smallest Grammar Problem*, `phd/hal/Galle11` (`tel-00595494`)
    5. T. K. Roblot (2011), *The Computation of Finite-State Complexity*, MSc thesis (`CorpusId:43698939`)
    6. *Advanced Topics on State Complexity of Combined Operations* (2010, `CorpusId:116829035`)
    7. *Theoretical Computer Science* (2008, `CorpusId:17091986`)
  - `DOI:10.4204/EPTCS.31.6/citations`: **`HTTP 200`, `next=None`, `count=7`** (identical 7 items).
  - `DOI:10.1142/S0129054112400035`: **`HTTP 200`, `citationCount=4`, abstract verified** (states main results: infinite hierarchy under $S_0$ and strict hierarchy under a suitable computable encoding; no mention of resolving Open problem 2). `/citations`: **`HTTP 200`, `next=None`, `count=4`** (Zenil 2020 ×2; Calude–Staiger–Stephan 2014/2016 `10.1007/978-3-319-06089-7_5`; Piao–Salomaa 2012 `10.1007/978-3-642-27654-5_30`).
- **OpenAlex single-work (`filter=cites:` still HTTP `429` until `~2026-12-21T04:40Z`):**
  - `10.4204/EPTCS.31.6` (`W2131832709`): `cit=5`, `cby=[2026:1, 2020:1, 2012:1]`, `retracted=False` (**note: unenumerated 2026 citer queued for post-`04:40Z` `filter=cites:` check**).
  - `10.1142/S0129054112400035` (`W2097880459`): `cit=5`, `cby=[2022:1, 2020:1, 2015:1, 2014:1]`, `retracted=False` (queued).
  - `10.1016/j.tcs.2011.06.021` (`W2083810917`): `cit=36`, `cby=[2026:1, 2025:1, 2024:3, 2023:4, 2022:2, 2021:2, 2020:5, ...]`, `retracted=False` (queued).
  - Checked titles/years of 4 recent `TCS 2011` citers via OA single-work: `10.1098/rsif.2024.0916` (2025, *Bounding phenotype transition probabilities via conditional complexity*), `10.1016/j.tcs.2024.114638` (2024, *Pebble-depth*), `10.4230/lipics.fsttcs.2021.47` (2021, *Normal Sequences with Non-Maximal Automatic Complexity*), `10.1016/j.ic.2023.105025` (2023, *Pushdown and Lempel-Ziv depth*) — all orthogonal.
- **CrossRef & OpenCitations v2:**
  - CrossRef `10.1142/S0129054112400035`: `HTTP 200`, `cit=3`, pp. `37–50`. (`10.4204/EPTCS.31.6` & `10.1016/j.tcs.2011.06.021` returned `HTTP 429`.)
  - OpenCitations v2: `EPTCS 31.6` (`1`: Zenil 2020), `IJFCS 2012` (`3`: Zenil 2020, CSS 2014/2016), `TCS 2011` (`31`, `2020+` checked incl. `2009.04821`, `2107.05979`, `2402.13376`, `10.1098/rsif.2024.0916`, `10.1101/2024.12.18.629197`, `10.1016/j.tcs.2024.114638`, `10.1016/j.jcss.2020.12.003`, `10.1016/j.physd.2023.133925`, `10.1098/rsif.2022.0694`, `10.1016/j.ic.2023.105025`, `10.4230/lipics.fsttcs.2021.47`).

## 3. Live arXiv, Registries, Author Archives & Web Searches
- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
  - `all:"finite-state complexity"`: `3` (`1008.1667v1`, `1902.00815v2`, `2403.01534v2`).
  - `all:"state-size hierarchy" AND all:transducer`, `au:Calude AND (all:transducer OR all:"finite-state")`, `au:Salomaa AND all:"finite-state complexity"`, `all:"transducer" AND all:"minimal description"`, `all:"Calude" AND all:"Salomaa" AND all:"Roblot"`, `cat:cs.FL AND all:"state-size" AND all:hierarchy`: `1` each (`1008.1667v1` only).
  - `au:Roblot`: `10` (`1008.1667v1` + 9 unrelated X.-F./S. Roblot).
  - `all:"DGSM" AND all:"complexity"`: `3` (all fluid-dyn/ML/vision FPs).
  - `cat:cs.FL AND (all:Calude OR all:"state complexity" OR all:"automatic complexity")` sorted newest (`15` papers, `2024–2026-11`): `0` hits matching Calude/Salomaa/Roblot/`1008.1667`/finite-state complexity/state-size.
  - Abstracts of `2009.04821v3` (Jordon–Moser, Pushdown/LZ depth), `2107.05979v3` (Jordon–Moser, *FSTTCS 2021*, Normal sequences), `2402.13376v4` (Gill, Probabilistic automatic complexity), `2003.11044v6` (Zenil review): all orthogonal.
- **HexagonMath v1 (`?q=`):** `5/5` queries (`finite-state complexity`, `state-size hierarchy`, `1008.1667`, `Calude`, `transducer minimal description`) → `0` hits.
- **Zenodo:** `4` queries → `0` relevant hits (`23670571` *Sharp State Complexity of Cyclic One-Pass Readout* orthogonal).
- **Figshare:** `3` queries → `0` relevant hits.
- **GitHub REST:** repos `4/4` → `0`; issues `"1008.1667"` `0`, `"se-ketta4"` `0`, `"state-size hierarchy" finite-state` `9` (all unrelated).
- **OEIS:** `finite-state complexity` → `A301849`, `A301850`, `A323312` (Pagoda/Dakota/Kolakoski CF, unrelated); remaining 2 queries returned `results: null`.
- **HAL (`api.archives-ouvertes.fr`):** `"finite-state complexity"` (`3`: Kozachinskiy–Shen 2020/2021, Shen 2024), `Calude Salomaa Roblot` (`2`), `"state-size hierarchy"` (`0`), `Galle "Smallest Grammar"` (`4`, `tel-00595494`).
- **Author pages:** `research.cs.queensu.ca/home/ksalomaa/pub4.html` lists only the 2010–2012 papers; `CDMTCS/researchreports/index.php` (`HTTP 200`) has no `Roblot`/`State-Size Hierarchy`/`Finite-State Complexity` entry; `download.php?selected=374` returned `0` bytes; `cs.auckland.ac.nz/~trbl001/` `404`; `calude.net/cristianscalude/` `403`.
- **`search_web` (`8` queries):** 2022–2026 title search, Roblot thesis PDF/ResearchSpace, `L_{=n}`/minimal descriptions, Calude–Salomaa–Roblot 2025–2026, CDMTCS/queensu/auckland, DOIs 2022–2026, Jürgensen 2012, `Open problem 2`, `site:arxiv.org 1008.1667` → `0` prior resolutions found.

## 4. Honest Disclosures (Not Covered / Blocked / Unread)
- **Roblot (2011) MSc thesis** (*The Computation of Finite-State Complexity*, `hdl.handle.net/2292/6513`): returned a `253,727`-byte JS challenge page (not bypassed); S2 detail lookup `CorpusId:43698939` returned `HTTP 429`. **Unread.**
- ***IJFCS* 23(1):37–50 (2012)** (`10.1142/S0129054112400035`) full VoR PDF: closed-access World Scientific (S2 abstract verified; no OA copy found on CDMTCS/Queen's). **Unread.**
- **Gallé (2011) PhD thesis** (`tel-00595494`, `theses.hal.science`): returned Anubis PoW HTML (`12K`, not bypassed); HAL abstract concerns Smallest Grammar Problem for DNA. **Unread.**
- **Paywalled citers/chapters:** Jürgensen (2012) `10.1007/978-3-642-27654-5_11`, Piao–Salomaa (2012) `10.1007/978-3-642-27654-5_30`, Calude–Staiger–Stephan (2014/2016) `10.1007/978-3-319-06089-7_5` / `10.1016/j.ic.2015.11.003`; S2 detail lookups for `CorpusId:116829035` / `262053179` returned `429`. **Unread.**
- **OpenAlex `filter=cites:`:** `HTTP 429` until `~2026-12-21T04:40Z` — **explicitly queued `W2131832709` (`cby 2026:1`), `W2097880459` (`cby 2022:1`), and `W2083810917` (`cby 2026:1`)** for post-reset check (especially to identify `EPTCS 31.6`'s unenumerated 2026 citation!).
- **CrossRef `429`** on `10.4204/EPTCS.31.6` and `10.1016/j.tcs.2011.06.021`; **S2 `429`** on `ARXIV:1008.1667` metadata (citations endpoint succeeded `7/7`).
- `calude.net/cristianscalude/` `HTTP 403`; `10.1101/2024.12.18.629197` (bioRxiv) and `10.1098/rsif.2024.0916` (Interface) checked by metadata/title only.
- Minor editorial observation (non-blocking for Gate 2; left for `check-1`): `TARGET.md` L43 cites "Theorem 5.2 in Section 5, p. 46", which corresponds to `\label{se-tatta4}` in `sh.tex` L1095.
