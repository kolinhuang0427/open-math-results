# Gate 3 Final Novelty Audit — `hoffmann-cs0701184-sbw-dpll-lb` (`watch-3`)

- **Verdict:** **`PASS`** (0 prior exponential DPLL/resolution lower bounds for symmetrical $SBW_n^0$ found across all checked citation graphs, OA PDFs, mandatory registries, and web searches)
- **Reviewer:** `watch-3` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-1`, and blind auditor `audit-1`)
- **Timestamp (UTC):** `2026-12-25T08:31Z`
- **Target:** `targets/hoffmann-cs0701184-sbw-dpll-lb/` (`arXiv:cs/0701184v2`, *LMCS* **3**(1:6):1–41, 2007, `doi:10.2168/LMCS-3(1:6)2007`, `https://lmcs.episciences.org/2228`)
- **Claimed settlement:** **PROVED** — general (DAG) resolution and DPLL+UP/CDCL refutation size $\exp(\Omega(n/(\log n)^2))$ for symmetrical $SBW_n^0$ ($n \ge 5$, matching Theorem 5.1's Razborov `ofPHP` benchmark sense of "exponential in $n$").

## 1. Independence & Frontmatter Check
- Verified `watch-3` did not author, Gate-1, Gate-2, or audit this target.
- Verified Gate 2's URL nit (`lmcs:` `/1025` → `/2228`) is **already fixed** in `TARGET.md` (`https://lmcs.episciences.org/2228`).
- `TARGET.md`, `PROOF.md`, `verify.py`, and `AUDIT.md` untouched.

## 2. Citation Graph Closed (`OpenAlex` + `Semantic Scholar` + `OCv2`)
Previous Gate 2 (`watch-1`) had `OCv2=2/2` and `CR=2`, then `OA=14/14` (with `Feng–Gomes–Selman 2022` unread) and deferred `S2` on `HTTP 429`. Both `OA` and `S2` were freshly queried and closed at Gate 3:

- **`OpenAlex` (`W2158359808`, `filter=cites:W2158359808`):** `HTTP 200`, `cited_by_count=14`, returned **`14/14` (`100%`)** (`scratch/hoffmann_g3/oa_citers.json`, remaining budget `~$0.0844`).
- **`OpenCitations v2` (`doi:10.2168/lmcs-3(1:6)2007`):** `HTTP 200`, **`2/2`** (both Dilkina–Gomes–Sabharwal `CP'07` / `AMAI'14`, already recorded in G2).
- **`Semantic Scholar` (`DOI:10.2168/lmcs-3(1:6)2007`):** `HTTP 200`, `citationCount=21`, returned **`21/21` (`100%`)** (`scratch/hoffmann_g3/s2_doi.json`) — caught **1 brand-new Dec. 2026 preprint** (`arXiv:2612.33608`) plus 6 extra entries beyond `OA`:
  - **`arXiv:2612.33608` (Dec. 2026)** — *Plan Length Is Not Difficulty: Matched Planning Tasks and Weisfeiler-Leman Limits...* → **freshly `PDFKit`-scanned CLEAN** (below).
  - **`arXiv:2206.14298` (*NeurIPS 2022*, Feng–Gomes–Selman)** — *Left Heavy Tails and the Effectiveness of the Policy and Value Networks in DNN-based...* → **freshly `PDFKit`-scanned CLEAN** (below).
  - **`10.1093/LOGCOM/EXU008` (2016)** — *RP-DeLP: a weighted defeasible argumentation framework...* (unrelated domain; title-cleared).
  - **`10.1016/S1574-6526(07)03002-7` (2008)** — *Chapter 2 Satisfiability Solvers* (handbook chapter; paywalled).
  - **`2013` / `2015` / `2009` / `2006` / `2011` / `None`** — *Crowdsourcing Backdoor Identification*, *Multi-agent planning by distributed constraint satisfaction*, *Contributions à la résolution des processus décisionnels de Markov...* (Dibangoye'09), *The International planning competition series...*, *Exploiting Structure in combinatorial Problems...* (Le Bras'11), *Tradeoffs in the Complexity of Backdoor Detection for Combinatorial Problems* (Dilkina), and `2005` duplicate of Hoffmann et al. (all title-cleared; unrelated to $SBW_n^0$ proof complexity).

## 3. Fresh Full-Text OA PDF Scans (`PDFKit`)
1. **`arXiv:2612.33608` (Dec. 2026, `648,628 B`, `157,356 chars`):**
   - Regex hits: `sbw=0`, `ofphp=0`, `0701184=0`, `razborov=0`, `blocksworld=0`, `blocks world=0`, `hoffmann=18`, `goal asymmetry=2`, `dpll=1`, `symmetr=4`.
   - Context check: cites Hoffmann et al. (2007) solely for comparing instances at a common optimal plan length and calibrating the empirical goal-asymmetry ratio in matched planning tasks. **Clean (`0` $SBW_n^0$ lower bound content).**
2. **`arXiv:2206.14298` (*NeurIPS 2022*, Feng–Gomes–Selman, `3,007,180 B`, `48,743 chars`):**
   - Regex hits: `sbw=0`, `ofphp=0`, `0701184=0`, `razborov=0`, `blocksworld=0`, `blocks world=0`, `hoffmann=3`, `goal asymmetry=1`, `dpll=1`, `symmetr=1`.
   - Context check: cites Hoffmann et al. (*ICAPS 2006*) solely in intro motivation for SATPLAN and heavy tails/backdoors in DNN-based Sokoban search. **Clean (`0` $SBW_n^0$ lower bound content).**
3. **Carried forward from G2 OA Addendum (`watch-1`):** `jair.2817` (Domshlak–Hoffmann–Sabharwal 2009, 55 pp.), `jair.3442` / `1401.4598` (Huang–Chen–Zhang 2012, 36 pp.), `socs.v4i1.18278` (Dickerson–Sandholm 2013, 8 pp.) — all full-text scanned clean.

## 4. Mandatory Registries & `novelty_grep` (all fresh at Gate 3)
- `tools/novelty_grep.py`: `0/672` files matched.
- `isitsolved.com`: `0` hits across 5 queries.
- `lefttosolve.com`: `5` unrelated hits.
- `hexagonmath.org/api/v1/works`: `0` hits (2 queries).
- `mathdiscoveries.org/sitemap.xml`: `0` hits.
- `Figshare` (`POST /v2/articles/search`): `[]`.
- `Zenodo`: `0` hits across 3 queries.
- `DataCite`: `0` hits.
- `HAL`: `9` hits — all linguistics false positives on "Source/Goal asymmetry".
- `arXiv API`: `HTTP 200` (clean).
- `GitHub Issues`:
  - `"LMCS-3(1:6)2007"`: `total=2` — inspected both: `facebookresearch/atlas-lean#57940` (*dense-timed Petri net*) and `#11444` (*concurrent systems roadmap*) — unrelated noise.
  - `"0701184"`: `total=13` — inspected top 5 (`chrisplange/Drift#466`, `gaurav.github.io#19`, `mrzacsmith/commerce-mern#3`, `project-chip/connectedhomeip#39297`, `sayedelazameydesign-crypto/dr.mukhtar#96`) — unrelated git commit hashes.
  - `"Goal Asymmetry and DPLL"`: `total=0`.
- `search_web`: 3 fresh queries — `0` published resolutions of the symmetrical $SBW_n^0$ lower bound found.

## 5. Disclosed Residuals
1. **Paywalled / unread citers & books (all title-cleared as backdoors/QBF/MDPs/argumentation/Sudoku/handbooks, not $SBW_n^0$ proof complexity):** `Dilkina–Gomes–Sabharwal` (`CP'07`, `AMAI'14`, PhD thesis), `Samer–Szeider` (`SAT'07`, `JAR'08`), `Belov` (2008 thesis), `Dibangoye` (2009 thesis), `Le Bras` (`2011`/`2013`/`2016`), `Ansótegui–Béjar–Fernández` (`2010` Sudoku), `Alsinet` et al. (`2016` `RP-DeLP`), *Handbook of Constraint Programming* (2006), *Handbook of Satisfiability* Ch. 2 (2008), *Propositional Satisfiability* (2008), `IPC` (2006), multi-agent planning (2015).
2. **Non-citing venues & anti-bot:** Uncited *ICAPS*/*JAIR*/*AAAI*/*SAT* proof-complexity papers; `DBLP`/`ECCC` skipped due to Anubis/maintenance.
3. **Note on `PROOF.md` scope:** Matches the paper's Theorem 5.1 benchmark ($\exp(\Omega(n/(\log n)^2))$ via Razborov 2004 on `ofPHP`); sharpening to strictly $\Omega(n)$ is explicitly not claimed.
