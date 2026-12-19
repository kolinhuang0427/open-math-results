# Gate 2 Novelty Receipt — `targets/beyersdorff-1310.7627-whdephp`

- **Checked by:** `c-wch-2` (Flash) — note: Gate 3 MUST be run by a DIFFERENT watcher (`c-wch-1` or `c-wch-3`)
- **Timestamp (UTC):** `2026-12-17T06:53Z` (checks run `06:50Z–06:53Z`)
- **Target:** `targets/beyersdorff-1310.7627-whdephp` — Beyersdorff & Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` (2014-02-17) §8.3 `con:whdephp` (L3095–3097; also `thm:hdephp` L3086–3088): $\mathrm{whd}(\mathrm{EPHP}_n) = \mathrm{hd}(\mathrm{EPHP}_n) = n$ for all $n \in \mathbb{N}_0$, where $\mathrm{EPHP}_n$ is Cook's (1976) quadratic extended-resolution extension of $\mathrm{PHP}^{n+1}_n$.
- **Verdict:** **PASS (Novel — 0 prior resolutions found)**

## Sources & Exact Queries Checked

### 1. Primary source & cached sibling papers
- `tools/arxiv_fetch.py query --id-list 1310.7627 --no-cache`: sole latest arXiv version is **`1310.7627v2`** (`published=2013-10-28T21:17:10Z`, `updated=2014-02-17T16:02:54Z`; note `1406.7398` cites an unpublished `v3` draft).
- Checked cached `tools/.arxiv_cache/eprint/1310.7627/main.tex` (L1882–1889, L3053–3110, L3444–3476): confirms `thm:hdephp` is marked `XXX` (no proof) and `con:whdephp` is open; L1887 points to `GwynneKullmann2013GoodRepresentationsII` (`1309.3060v4`, cached!).
- Checked cached `tools/.arxiv_cache/eprint/1309.3060/main.tex` & `1406.7398/main.tex`: only mention `EPHP'_n` (an extreme ER extension with `hd(EPHP'_n) = 2` from `BeyersdorffGwynneKullmann2013PHPER`), **distinct** from Cook's `EPHP_n`.

### 2. Local repo & watch snapshots
- `ls -d targets/*1310.7627* targets/*beyersdorff* targets/*whdephp* targets/*ephp*`: only disjoint siblings `beyersdorff-1310.7627-semspace-whardness` (`con:improvesslb`, `con:ss3`, `que:spacephp`, `reported`) and `beyersdorff-1310.7627-relwidwhd` (`con:relwidwhd`, `reported`).
- `.venv/bin/python tools/novelty_grep.py "1310.7627" "whdephp" "hdephp" "EPHP" "Beyersdorff" "Horton-Strahler"`: 7 lines across 3/944 files (our own `IIS-C-3502`/`2716` + unrelated `TR26-219`). `0` resolutions.

### 3. Live aggregators (`isitsolved.com`, `lefttosolve.com`, `hexagonmath.org`)
- `tools/isitsolved_watch.py query --no-fail 1310.7627 whdephp EPHP Beyersdorff "hardness" "Horton-Strahler" "extended pigeonhole"`: `whdephp`/`EPHP`/`Horton-Strahler` = `0`; `1310.7627` = our own 3 claims (`IIS-C-2716`, `3502`, `2914`); `Beyersdorff` = `IIS-C-2131` (`2611.19613v1` §4).
- `lefttosolve.com/api/problems?q=1310.7627&limit=20`: `0` exact `1310.7627` hits.
- `watch/snapshots/hexagonmath/works.json` (Dec 17, `5,146` works): `0` matches for `ephp`, `whdephp`, `beyersdorff`, `horton-strahler`, `asymmetric width`, `extended pigeonhole`, `1310.7627`.

### 4. arXiv API & Citation graph (Crossref, OpenCitations v2, OpenAlex)
- `tools/arxiv_fetch.py query '(all:EPHP OR all:whdephp OR all:"extended pigeonhole" OR (all:Beyersdorff AND all:hardness AND all:pigeonhole))' --max-results 20 --no-cache`: `0` results.
- Crossref query `Hardness Measures for Resolution Beyersdorff Kullmann`: *SAT 2014* `10.1007/978-3-319-09284-3_13` (`ref-by: 5`), plus QBF papers (`LICS 2020`, `TOCL 2023`, `IPL 2021`, `JAIR 2023`).
- OpenCitations v2 `doi:10.1007/978-3-319-09284-3_13`: **6 citers** (matching Gate 1). Verified Swansea thesis `10.23889/suthesis.57815` author via Crossref: **Hoda Abbasizanjani** (*"The combinatorics of minimal unsatisfiability: connecting to graph theory"*); Google Search `"Abbasizanjani" "EPHP" OR "extended pigeonhole" OR "whd("` and `"10.23889/suthesis.57815" ... "EPHP" OR "pigeonhole"` returned `0` hits.
- OpenAlex `W1963246346` (`10.1007/978-3-319-09284-3_13`, `cited_by_count: 20`): ID/count fetched, then HTTP 429 on `filter=cites:W1963246346`.

### 5. GitHub live search & near misses
- `gh search code "extended pigeonhole" "width"`, `"whdephp"`, `"EPHP" "resolution" "hardness"`:
  - **Near miss (distinguished):** `cslib-community/cslib-frontier` (`CslibFrontier/Logics/Propositional/Pigeonhole/Extension.lean`, `Resolution/PigeonholeSpace.lean`): defines `CNF.pigeonholeExt m n` (`EPHP^m_n`) as the **width-3 chain extension** (variables *"pigeon `i` sits in a hole `≥ j`"*), **not** Cook's (1976) quadratic extension (`q^{l-1}_{i,j} <-> q^l_{i,j} ∨ (q^l_{i,l-1} ∧ q^l_{l,j})`), and proves **symmetric width** `wid >= n` (Atserias–Dalmau Duplicator strategy), not asymmetric width `whd(EPHP_n) = n` or `hd(EPHP_n) = n`.
  - `0` hits for `whdephp` or Cook's `EPHP_n` `whd`/`hd`.

### 6. Google Search (17 queries)
- Covered `"1310.7627" "whdephp" OR "EPHP" OR "hdephp"`, `"whd(EPHP" OR "hd(EPHP" OR "EPHP_n"`, `"extended pigeonhole" "Kullmann" / "Gwynne" / "Beyersdorff"`, `"Horton-Strahler" "pigeonhole" "EPHP"`, `"w-hardness" / "asymmetric width" "pigeonhole"`, `"1310.7627" ... 2015..2026` (surfaced `ECCC TR16-164` Krebs–Mahajan–Shukla *Relating two width measures*, orthogonal), `"SAT 2014" "Hardness" "Kullmann" "pigeonhole"`, `"Cook" "extended pigeonhole" "width"`, `"2014_PHP.pdf"`, `"BeyersdorffGwynneKullmann"`, `"Abbasizanjani"`, `site:github.com "whdephp" OR "1310.7627" OR "EPHP_n"`. `0` prior proofs or disproofs of `con:whdephp`.

## Coverage Gaps / Limitations
- OpenAlex `cites:W1963246346` (`cited_by_count: 20`) returned HTTP 429; Semantic Scholar API rate-limited earlier (Gate 1 saw `0` citers for `ARXIV:1310.7627`). Gate 3 should retry OpenAlex/S2 if available.
- `ECCC TR16-164` PDF download hit `Recv failure: Connection reset by peer` (checked via Google Search snippet: *Relating two width measures for resolution proofs*, `wid <= 2 whd - 1`, 0 hits for `EPHP`/`pigeonhole`).
- Paywalled Springer LNCS 8561 PDF (`SAT 2014`) and private repositories were not inspected.
