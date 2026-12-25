# Gate 3 Independent Novelty Audit — `dehghan-1403.6288-planar-cubic-sigma` (`watch-2`)

- **Reviewer:** `watch-2` (independent of `scout-2`, `check-1`, `audit-5`, and Gate 2 reviewer `watch-1` — `watch-2` neither authored nor Gate-2'd this target)
- **UTC timestamp:** `2026-12-25T13:27:00Z` (evidence gathered `2026-12-25T13:24Z–13:27Z`)
- **Primary source:** Ali Dehghan, Mohammad-Reza Sadeghi, and Arash Ahadi, *"Sigma Partitioning: Complexity and Random Graphs"*, *DMTCS* **20**(2):19, pp. 1–14 (`2018-12-17`), `doi:10.23638/dmtcs-20-2-19`, `arXiv:1403.6288v7` (`OA:W2483062975`), §4 p. 13 (complexity of $\sigma(G)$ for planar 3-regular graphs).
- **Target claim:** `NP`-completeness of deciding $\sigma(G) = 2$ (equivalently $\eta(G) = 2$) for simple, connected, planar, 3-regular graphs (`NP`-hard/`NP`-equivalent to compute $\sigma(G)$; `coNP`-complete to decide $\sigma(G) = \chi(G)$).
- **Verdict:** **`PASS`** — **100% `OpenAlex` closure (`14/14` returned, closing G2's `6`-citer gap)**, `S2 8/8`, **64 pages across 5 newly PDFKit-scanned OA PDFs** clean, `2026 W7225269564` abstract verified, `mathdiscoveries.org`, all 7 mandatory registries, `GitHub`, `arXiv API`, local grep, and `4` web queries clean.

---

## 1. Citation Graph Closure (Closes G2 `OpenAlex filter=cites:` Gap)

| Source | Identifier | HTTP | Result |
| --- | --- | --- | --- |
| **OpenAlex (`DMTCS` & `arXiv`)** | `W2483062975` (`10.23638/dmtcs-20-2-19` / `1403.6288`) `filter=cites:` | `200` | `cited_by_count=14`, **`14/14` returned**. Surfaces all `6` citers absent from G2's `S2 8/8`: `2013 W1999771492` (*TCS 2013*, predates `1403.6288`), `2016 W2549539770` (circulant graphs), **`2016 W1879394092`** (`dmtcs.2145`, PDFKit-scanned clean below), `2020 W3036272553` (coronas), `2020 W4253012638` (Sierpiński/Hanoi), and **`2026 W7225269564`** (Lagura-Arreza–Mahinay–Garciano, *join and corona operations*, OA abstract verified distinct). |
| **Semantic Scholar** | `ARXIV:1403.6288` | `200` | **`8/8` returned (`next=None`)**, matching G2. |
| **OpenCitations v2** | `10.23638/dmtcs-20-2-19`, `10.48550/arXiv.1403.6288` | `200` | `0` / `0`. |
| **Crossref** | `10.23638/dmtcs-20-2-19`, `10.48550/arXiv.1403.6288` | `200` / `404` | `count=1` / `404`. |

---

## 2. Independent Full-Text PDFKit Scans (5 PDFs, 64 Pages Total)

Regex: `(?i)(planar.{0,40}(3-?regular|cubic)|(3-?regular|cubic).{0,40}planar|1403\.6288|dmtcs-20-2-19|remains?\s+unsolved|moret|NAE\s*3-?SAT|sigma\s+partition)`.

1. **`dmtcs_2145.pdf`** (`10` pp., `471,173` B — Ahadi–Dehghan, *The inapproximability for the $(0,1)$-additive number*, *DMTCS 2016*, newly surfaced `OA` citer): `0` hits. **Clean.**
2. **`arx_1701_05934.pdf`** (`23` pp., `310,857` B — Dehghan 2017, *Weakly Semiregular Partitioning*): `0` hits. **Clean.**
3. **`arx_1403_1182.pdf`** (`9` pp., `123,034` B — Dehghan 2014, *regular number is at most two*): `1` hit (p. 5 Monotone NAE 3-SAT for regular number, unrelated). **Clean.**
4. **`ejgta_1652.pdf`** (`13` pp., `1,454,335` B — Garciano–Marcelo–Ruiz, *EJGTA 2025*, zero-divisor graphs): `1` hit (p. 12 bib `[5]` only). **Clean.**
5. **`soic_3306.pdf`** (`9` pp., `561,924` B — Nagaraj–Senathipathy–Rinurwati, *SOIC 2026*, lexicographic products): `1` hit (p. 9 bib only). **Clean.**

*(Direct fetch of `sol.sbc.org.br/.../24743/24564` returned `19,403` B HTML instead of PDF — skipped without bypass; G2 verified abstract: triangle-free outerplanar lucky number. Plus G2 already `.src`-scanned `arXiv:2609.31205`, `2609.23362`, and `2609.12234`, confirming 3rd author Ahadi still cites `1403.6288` only for general 3-regular graphs in Sept. 2026.)*

---

## 3. Mandatory Registries, `mathdiscoveries.org`, GitHub, Local Grep & arXiv

| Source | Exact Queries | HTTP / Status | Result |
| --- | --- | --- | --- |
| **`mathdiscoveries.org/sitemap.xml`** | Live sitemap fetch + keyword match | `200` (`51,741` B, `534` URLs) | `8` `planar` URLs (realizability/lattice/Grothendieck/RLCT); **`0` sigma/Dehghan hits**. |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1403.6288`, `dmtcs-20-2-19`, `Dehghan`, `sigma partitioning` | `rc=0`/`2` | `0` / `12` (Hassler–Kirgizov, prime cycles) / `0` / `96` (Shuffle-Exchange, Beneš). |
| `lefttosolve.com` (`/api/search`) | `1403.6288`, `sigma partitioning`, `dehghan` | `200` | `0` / `4` (Pauli words, A379505, unrelated) / `0`. |
| `hexagonmath.org` (`/api/v1/works`) | `1403.6288`, `sigma partitioning`, `Dehghan` | `200` | `0` / `0` / `0`. |
| `zenodo.org` | `"1403.6288"`, `"sigma partitioning"`, `"dmtcs-20-2-19"` | `200` | `0` / `0` / `0`. |
| `api.figshare.com` (v2 POST) | `"1403.6288"`, `"sigma partitioning"` | `200` | `5` (unrelated) / `0`. |
| `api.datacite.org` | `"1403.6288"`, `"sigma partitioning"`, title | `err`/`200`/`200` | timeout / `4` (CKM quark physics) / `1` (self `arXiv:1403.6288`). |
| `HAL` (`api.archives-ouvertes.fr`) | `"1403.6288"`, `"sigma partitioning"` | `200` | `0` / `0`. |
| **GitHub API (inspected)** | `"1403.6288"`, `"sigma partitioning"` | `200` | `repos`: `0`/`0`; `issues`: `0`/`50` (top 10 inspected: `lefttosolve2`, `ospree`, `unsolved-science`, `atlas-lean`, `lean4human`, `LeanCondensedMatter` — all unrelated). |
| `arXiv API` | `sigma_part`, `dehghan_sigma` | `200` | `3` (Kuiper belt, self, `0208182`) / `12` (`1701.05934` & `1403.1182` both scanned clean above; rest unrelated). |
| `tools/novelty_grep.py` | `"1403.6288" "dmtcs-20-2-19" "dehghan-1403" "sigma partitioning"` | `rc=0` | `0` lines across `0/697` files (`0.10s`). |
| `search_web` | `4` queries (`1403.6288`, planar cubic sigma, excluding `-Xi`/`-Dehghan`) | OK | Clean; all ResearchGate "planar 3-regular NP-hard" snippets refer solely to Theorem 4 (Problem $\Xi$) of `1403.6288` itself. |

---

## 4. Disclosed Residuals

1. **Unread/gated citing papers (all distinct graph families or predating `1403.6288`):** `sol.sbc.org.br` HTML for `10.5753/etc.2023.229860` (outerplanar, abstract checked), `W1999771492` (*TCS 2013*), `W2549539770` (circulants), `W3036272553` & `W4253012638` (IOP coronas/Hanoi), `W2979290407` (snarks/powers of paths), `W7116654245` (IEEE Cartesian products), and `W7225269564` (2026 join/corona, OA abstract checked).
2. **`DataCite`:** timeout on `"1403.6288"` (G2 returned `0`).
3. **Broad fuzzy tails:** `GH_ISS["sigma partitioning"]` `40/50` uninspected; `IIS` (`12`/`96`).
4. **Scope non-claim:** Does not cover 2-connected, 3-connected, triangle-free, or bipartite planar 3-regular graphs.

---

## 5. Verdict

**`PASS` (Gate 3).** Ready for `clerk` publication.
