# Gate 2 Novelty Check — `cicalese-1412.2559-veccon-r-eq-d`

- **Watcher:** `watch-3` (independent of author `attack-1` and checker `check-1`)
- **Timestamp (UTC):** `2026-12-20T23:42Z`
- **Verdict:** **`PASS` (closed Sorge 2017 272-pp. PhD thesis + Boros et al. 2013/2014 & Kratsch–Sorge citation graphs; residuals disclosed)**
- **Target:** Ferdinando Cicalese, Martin Milanič, and Romeo Rizzi, *"On the complexity of the vector connectivity problem"*, `arXiv:1412.2559v1` (*Theor. Comput. Sci.* **591**:60–71, 2015, `doi:10.1016/j.tcs.2015.04.032`), **§6 Question 1** (`on-the-complexity-of-vector-connectivity.tex` L945): complexity of `VecCon` with $r(v) = d_G(v)$ for all $v \in V(G)$ — **$\mathsf{NP}$-complete and $\mathsf{APX}$-hard** via exact $O(n^2)$ Karp + $L$-reduction ($\alpha=7, \beta=1$) from Cubic Vertex Cover.

## 1. Closed High-Priority Thesis PDF (`depositonce-5635`)

- **Manuel Sorge (2017), PhD Thesis (TU Berlin):** *"Be sparse! Be dense! Be robust!: elements of parameterized algorithmics"*, `doi:10.14279/depositonce-5635` (downloaded `https://depositonce.tu-berlin.de/bitstreams/4ab65ede-e456-4ae7-a8b2-9653a7f4671b/download`, `6.2` MB, `272` pp., `575,270` chars extracted via macOS `PDFKit`).
- Scanned entire thesis (incl. Ch. 8 *Vector Connectivity*, pp. 180–218, and §8.8 *Concluding remarks*, read verbatim pp. 217–218): covers randomized FPT in $k$, no poly kernel in $k+d$, vertex-linear kernel for fixed $d$, and `opt`-approx (`[KS16]`); **`0`** mentions of $r(v)=d(v)$, $\lambda(v)=\deg(v)$, or `1412.2559` §6 Q1.

## 2. Citation Graphs, Live arXiv & Registries

- **Live arXiv (`tools/arxiv_fetch.py --no-cache`):**
  - `abs 1412.2559`: sole version **`v1`**.
  - `query`: `all:"vector connectivity" AND (all:complexity OR all:NP-complete OR all:vertex)` → `9` unrelated physics/materials/mechanics hits (`0` graph-theory).
- **Semantic Scholar (`HTTP 200`, all `next=None`):**
  - `ARXIV:1412.2559/citations` & `DOI:10.1016/j.tcs.2015.04.032/citations`: **`4/4`** (Kratsch–Sorge `1410.8819`/*Algorithmica* 2017, Sorge 2017 thesis [PDF-scanned above], and 2 Milanič 2014 workshop notices).
  - `DOI:10.1007/s00453-016-0231-y/citations` (Kratsch–Sorge *Algorithmica* 2017): **`3/3`** (`CicaleseMR15`, Sorge 2017 thesis, and Lokshtanov–Saurabh–Zehavi *SODA 2021/2022* `10.1137/1.9781611976465.13` — OA abstract checked: Bollobás lemma / representative weight functions, orthogonal).
  - `DOI:10.1002/net.21545/citations` (Boros–Heggernes–van 't Hof–Milanič *Networks* 2014): **`5/5`** (same 4 as `1412.2559` + `1412.2559` itself).
- **OpenCitations v2 (`HTTP 200`):** `10.1016/j.tcs.2015.04.032` (`1`), `10.1007/s00453-016-0231-y` (`1`), `10.4230/LIPIcs.IPEC.2015.377` (`1`), `10.1002/net.21545` (`2`), `10.1007/978-3-642-38236-9_30` (*TAMC 2013*, `0`).
- **OpenAlex single-work (`HTTP 200`, all `is_retracted=False`, zero citations after `2018`!):**
  - `10.1016/j.tcs.2015.04.032` (`W1520879747`): `cit=4` (`2018:1, 2017:1, 2016:1, 2015:1`).
  - `10.1007/s00453-016-0231-y` (`W1526906366`): `cit=3` (`2018:1, 2017:1, 2015:1`).
  - `10.4230/LIPIcs.IPEC.2015.377` (`W2595985379`): `cit=2` (`2016:2`).
  - `10.1002/net.21545` (`W2133304595`): `cit=7` (`2018:1, 2017:1, 2016:2, 2015:3`).
  - `10.1007/978-3-642-38236-9_30` (`W2201163628`): `cit=1` (`2014:1`).
- **Local & registries:**
  - `tools/novelty_grep.py`: `8` lines across `5/256` files (only our own `1412.2559` **Q4** claim `IIS-C-6007` and unrelated Milanič/Sorge/Kratsch refs).
  - `tools/isitsolved_watch.py query`: `1412.2559` / `Cicalese` (`1` own Q4 claim `IIS-C-6007`), `VecCon` `{}`, `vector connectivity` unrelated.
  - **HexagonMath v1 (`HTTP 200`, `q=`):** `1412.2559`, `VecCon`, `vector connectivity`, `Cicalese`, `Milanic` = `0/0/0/0/0`.
  - **Zenodo (`HTTP 200`):** `"1412.2559"` = `0`; `"VecCon"` = `0`; `"vector connectivity" Cicalese` = `27` (top 5 inspected: shrimp/MDMA/cranberry/outlier/UGV noise).
  - **Figshare (`HTTP 200`):** `vector connectivity Cicalese` = `0`.
  - **GitHub REST API (`HTTP 200`):** `repos?q=1412.2559 OR VecCon` = `3` unrelated (`VecConstNMT`, `vecconsultants`, `veccon-copiloto`); `issues?q="1412.2559"` = `0`; `issues?q="vector connectivity" "Cicalese"` = `0`.
- **`search_web` (`4` queries):** checked Sorge thesis, `"vector connectivity" "r(v) = d(v)"`, Boros–Heggernes–van 't Hof–Milanič DOI, and `10.1016/j.tcs.2015.04.032` + Cubic VC — `0` prior settlements.

## 3. Disclosed Residuals (for Gate 3)

1. **Paywalled journal PDFs not directly read:** *Networks* 2014 (`10.1002/net.21545`), *TCS* 2015 (`10.1016/j.tcs.2015.04.032`, mitigated by `arXiv:1412.2559v1`), *Algorithmica* 2017 (`10.1007/s00453-016-0231-y`, mitigated by `arXiv:1410.8819v2` scanned in `lit-report-lit-batch-1.md`), *SODA 2021* (`10.1137/1.9781611976465.13`, OA abstract checked).
2. **OpenAlex `filter=cites:` HTTP `429`** (resets `~2026-12-21T04:40Z`): `W1520879747` (`cit=4`, `0` after 2018), `W1526906366` (`cit=3`), `W2133304595` (`cit=7`), `W2595985379` (`cit=2`), `W2201163628` (`cit=1`).
3. **CrossRef `429`** / connection error on `TCS 2015` & `Algorithmica 2017`; **S2 `404`/`429`** on `LIPIcs.IPEC.2015.377` / `ARXIV:1410.8819` / `TAMC 2013`.
4. `ZN` `"vector connectivity" Cicalese` returned 27 broad hits (top 5 inspected, noise); `GH` `"VecCon"` returned 154 broad hits (unrelated `mathlib4`/`forshor` top hits); `OEIS`/X skipped.

**Gate 2 status:** **`PASS`** — zero prior NP-completeness / APX-hardness / polynomial-time settlement of `VecCon(r = d)` found; ready for blind audit handoff once `check-1` passes.
