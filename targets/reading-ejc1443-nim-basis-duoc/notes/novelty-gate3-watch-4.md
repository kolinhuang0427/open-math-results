# Gate 3 Novelty Audit — `reading-ejc1443-nim-basis-duoc` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `audit-1`, prior `scout-2` draft, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T15:22:36Z`
- **Verdict:** **`PASS`** (ready to publish; no prior refutation or resolution of Reading 1999 Q1.1 / §4 Conjecture / Q4.2 or Ehrenborg–Steingrímsson 1996 Q9.5 found across live citation graphs, full-text scans of all 16 arXiv citers of `ES'96`, mandatory open registries, GitHub, and web search; residuals disclosed below)

## Target & Landing-Page Checks

- **Primary source:** Nathan Reading, *"Nim-Regularity of Graphs"*, *The Electronic Journal of Combinatorics* **6** (1999), #R11, pp. 1–8 (`doi:10.37236/1443`) — Question 1.1 (p. 1), §4 Conjecture (p. 7), Question 4.2 (p. 8).
- **Originating source:** Richard Ehrenborg and Einar Steingrímsson, *"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* **3** (1996), #R9, pp. 1–33 (`doi:10.37236/1233`) — Question 9.5 (p. 31).
- **OJS landing pages (`HTTP 200`):** `v6i1r11` (`17,147` B) and `v3i1r9` (`17,754` B) checked — no erratum, corrigendum, retraction, addendum, comment, or revised-version notices.

## Citation Graphs (Both Seeds)

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`HTTP 200`):**
  - `10.37236/1443`: `is-referenced-by-count = 0`, `update_to = None`, `relation = []`.
  - `10.37236/1233`: `is-referenced-by-count = 4`, `update_to = None`, `relation = []`.
- **Semantic Scholar (`HTTP 200` on both seeds):**
  - `DOI:10.37236/1443`: `citationCount = 0` (`got = 0`).
  - `DOI:10.37236/1233`: **`citationCount = 26`, `got = 26` (all 26 retrieved live, closing G2's S2 re-pull residual):**
    - `16` arXiv-backed papers (all `16/16` downloaded & `PDFKit`-scanned clean below).
    - `Reading (1999)` (`10.37236/1443`) & `Horrocks (2010)` (`10.37236/356`, distinct Q9.1/Q9.3).
    - `Duchene–Dufour–Heubach–Larsson (2015)` (*IJGT*, `10.1007/s00182-015-0489-3`; preprint `arXiv:1502.04068` scanned clean below).
    - `Suetsugu (2021/2024)` (*IJGT*, `10.1007/s00182-021-00782-0`, *Emperor nim and emperor sum*).
    - `Panholzer–Seitz (2014)` (*RSA*, `10.1002/rsa.20474`, *Ancestors and descendants in evolving $k$-tree models*).
    - `Fraenkel (2012)` (*E-JC* Dynamic Survey `10.37236/22`, combinatorial games bibliography).
    - `Metakides (2008)` (*ECAI*, `10.3233/978-1-58603-891-5-10`, *Web Science*).
    - `Ehrenborg–Hetyei (2006)` (*Eur. J. Combin.*, `10.1016/j.ejc.2005.04.010`, *The topology of the independence complex*).
    - `Nelson Penn (2021)` UKY MS thesis (`10.13023/ETD.2021.117`, public metadata abstract re-verified below).
    - `CorpusId:295830408` (2015, *"Supported by the Killam Trust"* — secondary detail lookup hit `S2 HTTP 429`; stopped cleanly without retrying).
- **OpenCitations v2 (`HTTP 200`) + OpenCitations Meta v1 (`HTTP 200`):**
  - `10.37236/1443`: `n = 0`.
  - `10.37236/1233`: `n = 5` (`arXiv:1502.04068v1`, `10.2197/ipsjjip.33.1064`, `10.1007/s00182-021-00782-0`, `10.1007/s00182-015-0489-3`, `10.1016/j.ejc.2005.04.010`).
  - **Hop-2 `OCv2`:** `10.1007/s00182-015-0489-3` `n=0`; `10.1007/s00182-021-00782-0` `n=0`; `10.2197/ipsjjip.33.1064` `n=0`; `10.1016/j.ejc.2005.04.010` `n=44` (all 44 titles inspected: topological combinatorics / independence complexes / dominance complexes / LP-type problems / Witten index / 1 unrelated corporate-governance FP; none on Nim-regularity or DUOCs).

## Full-Text OA PDF Scans (Swift `PDFKit`) — All `16/16` arXiv Citers of `ES'96`

Total: **`16` PDFs, `353` pages, `727,740` chars (`757,994` B UTF-8)** — all clean (zero hits on Q1.1, Q4.2, Q9.5, §4 Conjecture, `DUOC`, `shriek`, or `1443`):

| arXiv ID | Pages | Chars | Hits / Clearance |
|---|---:|---:|---|
| `2501.12045` (`v2`, `2026-01-31`) | 18 | 56,561 | `nim-basis:4`, `nim-regular:2`, `circuit:1` — **Near-miss independently verified:** Theorem 10 proves `ECN(6{1,2}, 4)` is Nim-regular with $\mathcal{B} = \{\emptyset\} \cup \{9\text{ circuits of size }4\}$. Every subset of size $\le 3$ is a face ($s=2$ gives $\{i,i+2,i+4\}$; all other triples fit inside $4$ consecutive piles under $s=1$), so all $9$ circuits have size $4$; no two circuits are disjoint, hence $\mathrm{DUOC}(\Delta) = \mathcal{B}$ (does not separate $\mathcal{B}$ from $\mathrm{DUOC}$). |
| `2411.07497` | 19 | 31,159 | `0` hits (Oginuma–Shinoda, *Shrinking Circular Nim*, `10.2197/ipsjjip.33.1064`). |
| `2202.00197` | 5 | 12,824 | `0` hits (Suetsugu, *emperor sum theory*). |
| `2604.02587` | 30 | 82,635 | `circuit:28` only (Kadam–Dufour–Heubach, *Invariance Reduction Process*). |
| `2604.10364` | 20 | 47,897 | `reading:1` ("reading direction"), `circuit:1`. |
| `1804.03692` | 25 | 70,681 | `reading:1` ("careful reading"). |
| `2612.03458` | 6 | 14,351 | `disjoint union:1` (reflexivity criterion $S \sqcup \dots$, unrelated). |
| `2509.04943` | 11 | 21,705 | `0` hits. |
| `2510.03088` | 19 | 30,703 | `0` hits. |
| `1903.08138` | 20 | 40,016 | `0` hits. |
| `2103.09920` | 14 | 41,043 | `reading:3` ("reading the position forward or backward" / clockwise). |
| `1211.0091` | 25 | 59,746 | `0` hits. |
| `1502.04068` | 15 | 36,463 | `0` hits. |
| `0912.0448` | 21 | 45,472 | `0` hits. |
| `math/0310015` | 14 | 27,705 | `0` hits. |
| `math/0411531` | 91 | 108,779 | `reading:1` ("Threading knot diagrams"). |

- **Nelson Penn (2021) UKY MS thesis (`doi:10.13023/ETD.2021.117`):** Public landing page `https://uknowledge.uky.edu/cs_etds/104/` (`HTTP 200`, `33,929` B) meta-description abstract re-verified: modern Sprague–Grundy implementation and expression-modeling method for zero positions only (no mention of Q1.1/Q4.2/Q9.5/DUOC/counterexample; PDF endpoint not fetched/bypassed).

## Mandatory Registries, arXiv API, GitHub & Web Searches

- **`tools/novelty_grep.py targets/reading-ejc1443-nim-basis-duoc`:** `0` lines across `0/707` files (`0.04s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'10.37236/1443'`, `'10.37236/1233'`, `'Nim-basis'`, `'DUOC'`, `'Nim-Regularity'` — all `{}`.
- **`lefttosolve.com` (`?q=`):** `'10.37236/1443'` (`total=2103`), `'Nim-Regularity'` (`776`), `'Nim-basis'` (`1421`), `'DUOC'` (`0`), `'10.37236/1233'` (`2103`) — all `hits=0` after exact filter.
- **`hexagonmath.org` (`/api/v1/works?q=...&limit=20`):** `'10.37236/1443'`, `'Nim-Regularity'`, `'Nim-basis'`, `'DUOC'`, `'simplicial nim'`, `'10.37236/1233'` — all `n=0`.
- **Zenodo API (`HTTP 200`):** `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"Nim-basis"`, `"simplicial nim"` all `total=0`; `"DUOC" "nim"` `total=3246` (noisy multilingual token matches; top 3 unrelated).
- **Figshare API (`HTTP 200`):** `'Nim-Regularity of Graphs'` `n=0`; `'simplicial nim'` `n=0`; `'Nim-basis'` & `'10.37236/1443'` each returned `5` unrelated bio/chem/materials records.
- **HAL API (`HTTP 200`):** `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"Nim-basis"`, `"simplicial nim"`, `"10.37236/1233"` — all `numFound=0`.
- **DataCite API (`HTTP 200`):** `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"Nim-basis"`, `"10.37236/1233"` all `total=0`; `"simplicial nim"` `total=2` (`arXiv:2604.02587` scanned clean + Penn 2021 thesis abstract checked).
- **GitHub API (`HTTP 200`):**
  - Issues: `"10.37236/1443" OR "Nim-Regularity of Graphs"` `total=0`; `"10.37236/1233" OR "simplicial nim"` `total=1` (`https://github.com/facebookresearch/atlas-lean/pull/32737`, closed `2026-12-11`: *"Reduce face Chomp to the fixed subcomplex without changing its nimber"* — inspected PR body, distinct game/result).
  - Repositories: `"10.37236/1443"`, `"Nim-Regularity"`, `"Nim-basis" "simplicial"`, `"DUOC" "simplicial"` — all `total=0`.
- **Palomar local snapshot (`watch/snapshots/watch-2/palomar_148.xml`):** `2` substring hits for English word `"reading"`, `0` target hits.
- **arXiv API (`HTTP 200`):** `id_list=2501.12045` (`2501.12045v2`, `2026-01-31`), `1804.03692v2`, `2202.00197v1`; `DUOC+Nim`, `nim-basis`, `nim-regular`, `disjoint union of circuits+nim`, `au:Ehrenborg+nim` all `n=0`; `au:Suetsugu+nim` `n=10` (no Nim-basis/DUOC paper beyond `2501.12045v2`).
- **Web searches (`search_web`, `6` queries):** `Suetsugu Extended circular nim / Nim-regular / DUOC`, `Oginuma Shinoda / Panholzer Seitz / Metakides simplicial nim`, `Reading 1999 Nim-Regularity counterexample / Question 1.1 / Question 4.2`, `Suetsugu 2024 nim simplicial regular`, `10.37236/1443 OR v6i1r11 Reading`, `10.37236/1233 Ehrenborg Steingrímsson 9.5 / DUOC` — no prior refutation found.

## Disclosed Residuals

1. **`OpenAlex` not called:** active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **`S2 CorpusId:295830408` (*Supported by the Killam Trust*, 2015):** secondary metadata lookup returned `HTTP 429` (stopped cleanly without retry; all 26 primary citing entries for `10.37236/1233` were retrieved).
3. **Closed/non-arXiv full texts not scanned:** `Ehrenborg–Hetyei (2006)` (`10.1016/j.ejc.2005.04.010`; all 44 hop-2 titles checked), `Suetsugu (2021/2024)` (`10.1007/s00182-021-00782-0`), `Panholzer–Seitz (2014)` (`10.1002/rsa.20474`), `Metakides (2008)` (`10.3233/978-1-58603-891-5-10`), `Fraenkel (2012)` bibliography (`10.37236/22`), and `Nelson Penn (2021)` UKY thesis PDF (`doi:10.13023/ETD.2021.117`; public abstract checked, PDF endpoint not bypassed).
4. **PoW / closed databases not queried:** MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC, and unindexed manuscripts.
