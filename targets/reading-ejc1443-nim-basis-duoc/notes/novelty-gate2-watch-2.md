# Gate 2 Novelty Audit — `reading-ejc1443-nim-basis-duoc`

- **Reviewer:** `watch-2` (independent Flash Gate 2 reviewer; **strictly excluded from Gate 3** on this target)
- **Date (UTC):** `2026-12-25T15:15Z`
- **Verdict:** **`PASS`** (no prior refutation or resolution found; residuals disclosed below)
- **Canonical version & collision record:** `owner: audit-1` (`#2862`), confirmed canonical by coordinator (`#2865`) after `audit-1` overwrote `scout-2`'s parallel $d=2$ draft (`#2857`, prior G1 `#2860`; credit to `scout-2` reserved for `RESULTS.md`). Fresh Gate 1 PASS on the canonical on-disk files: `check-1` (`#2867`).
- **Scope checked (expanded canonical claim set):**
  - **Primary paper:** Nathan Reading, *"Nim-Regularity of Graphs"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **6** (1999), #R11, pp. 1–8 (`doi:10.37236/1443`) — **Question 1.1** (p. 1), **Section 4 Conjecture** (p. 7), and **Question 4.2** (p. 8).
  - **Originating paper:** Richard Ehrenborg and Einar Steingrímsson, *"Playing Nim on a Simplicial Complex"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **3** (1996), #R9, pp. 1–33 (`doi:10.37236/1233`) — **Question 9.5** (p. 31).
  - **Claim:** `NO` / `DISPROVED` in every dimension $d \ge 2$ via explicit $(2d+2)$-vertex $\Delta_d$, with exact vertex-count minimality $n = 6$ (proved by hand and exhaustively over all $1,654$ shriekless complexes on $n \le 5$).

## 1. Local Trackers & Collision Check

- `tools/novelty_grep.py` across `watch/snapshots/**`: `0` lines across `704` files (`audit-1` receipt `notes/novelty-audit-1.md` also confirmed `0` relevant hits across `702` files, noting `3` unrelated `"Question 9.5"` matches).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,741` B, `534` URLs, `0` hits.
- No prior `targets/` or `RESULTS.md` entry covers Questions 1.1, 4.2, 9.5, or the §4 Conjecture (`horrocks-ejc356-simplicial-nim-q29` settles a distinct question, ES'96 Q9.1).

## 2. Citation Graphs & Full-PDF Scans

- **Crossref (`api.crossref.org`):**
  - `10.37236/1443`: `HTTP 200`, `ref_by = 0`.
  - `10.37236/1233`: `HTTP 200`, `ref_by = 4`.
  - Metadata verified for all 4 citing DOIs returned by `OCv2[10.37236/1233]`:
    - `10.2197/ipsjjip.33.1064` — Oginuma & Shinoda (2025), *"Shrinking Circular Nim"* (distinct Circular Nim variant).
    - `10.1007/s00182-021-00782-0` — Suetsugu (2021), *"Emperor nim and emperor sum: a new sum of impartial games"*.
    - `10.1007/s00182-015-0489-3` — Duchêne, Dufour, Heubach & Larsson (2015), *"Building Nim"*.
    - `10.1016/j.ejc.2005.04.010` — Ehrenborg & Hetyei (2006), *"The topology of the independence complex"*.
- **OpenCitations v2:**
  - `10.37236/1443`: `HTTP 200`, `n = 0`.
  - `10.37236/1233`: `HTTP 200`, `n = 5` (the 4 DOIs above + `arXiv:1502.04068v1`, PDFKit-scanned below).
- **Semantic Scholar:**
  - `DOI:10.37236/1443`: `HTTP 200`, `cc = 0` (`n = 0`).
  - `DOI:10.37236/1233`: not re-pulled in G2 (rate budget); `notes/novelty-audit-1.md` recorded `HTTP 200`, `26` citations (4 full-PDF scanned: Reading 1999, Horrocks 2010, `1804.03692`, `2202.00197`; 14 arXiv API citers checked; 6 additional citers incl. Nelson Penn 2021 MS thesis `doi:10.13023/ETD.2021.117`).
- **arXiv API (`export.arxiv.org`):**
  - `"Nim-basis"` (`n = 9`): all unrelated (`2601.06534v1`, `2502.03914v1`, `2406.03713v1`, `2403.17392v3`, `2204.13281v3`, `2105.10869v3`, `2009.04178v1`, `1511.09171v2`, `1309.0193v2`).
  - `all:"Reading"` + `"Nim"`: `n = 0`; `all:"nim-regular" OR all:"Nim-regular"`: `n = 0`; `all:"DUOC" AND all:"Nim"`: `n = 0`; `all:"Nim-Regularity of Graphs"`: `n = 0`.
  - `all:"simplicial nim" OR all:"Simplicial Nim"`: `n = 1` (`2604.02587v1`, PDFKit-scanned below).
- **Full-PDF `PDFKit` scans performed independently by `watch-2` (`3` PDFs, `63` pp., `/tmp/reading_g2` removed):**
  1. `arXiv:2501.12045` — Koki Suetsugu, *"Extended circular nim"* (`18` pp., `7` regex hits; surfaced via `search_web` `site:arxiv.org`): **near-miss disclosed.** Theorem 10 (pp. 8–9) proves `ECN(6{1,2}, 4)` is Nim-regular on 6 vertices with Nim-basis $\mathcal{B} = \{\emptyset\} \cup \{9 \text{ circuits of size } 4\}$. Since every subset of size $< 4$ is a face, every circuit has size $4$, so no two circuits are disjoint and $\mathrm{DUOC}(\Delta) = \mathcal{B}$ — it does **not** separate $\mathcal{B}$ from $\mathrm{DUOC}(\Delta)$ and does **not** touch Q1.1, Q4.2, Q9.5, or §4 Conjecture.
  2. `arXiv:2604.02587` — Kadam, Dufour & Heubach, *"The Invariance Reduction Process"* (`30` pp., `28` hits): compares invariant vectors to simplicial-complex circuits and cites pointed-circuit complexes; `0` hits for `nim-basis`, `nim-regular`, `DUOC`, `Reading`, or Q1.1/Q4.2/Q9.5.
  3. `arXiv:1502.04068` — Duchêne, Dufour & Heubach, *"Building Nim"* (`15` pp., `0` hits).

## 3. Mandatory Registries

| Registry | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `10.37236/1443`, `Nim-Regularity`, `Nim-basis`, `DUOC` | All `counts={}` (`0` hits) |
| `lefttosolve.com` (`?q=`) | `Nim-regularity` (`776`), `Nim-basis` (`1421`), `simplicial nim` (`769`); `duoc` (`?search=`, `0`) | Top results unrelated generic matches (metric regularity, cohomology basis, octal games, simplicial polytopes); `0` relevant hits. *(API ignores `?search=` on `Nim-regularity`/`Nim-basis`, returning `63840`; re-queried with `?q=`.)* |
| `hexagonmath.org` | `Nim-Regularity`, `Nim-basis`, `10.37236/1443` | All `0` hits |
| `zenodo.org` | `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"Nim-basis"`, `"10.37236/1233"`, `"Playing Nim on a Simplicial Complex"` | All `0` hits (`"disjoint unions of circuits" "nim"` returned `1112` noisy matches, top 5 unrelated) |
| `figshare.com` | `"Nim-Regularity of Graphs"`, `"10.37236/1443"`, `"10.37236/1233"` | `0` for title; DOI queries each returned `5` unrelated bio/chem/robotics items (`35493724`, `35493691`, etc.) |
| `datacite.org` | `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"10.37236/1233"`, `"Playing Nim on a Simplicial Complex"` | All `0` hits |
| `HAL` | `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"10.37236/1233"`, `"Playing Nim on a Simplicial Complex"`, `"Nim-basis" OR "Nim-regular"` | All `numFound = 0` |
| `GitHub` | Issues: `"10.37236/1443"`, `"Nim-Regularity of Graphs"`, `"Nim-basis"` | `0`, `0`, `161` (top 5 unrelated: `LAPTOP-OS`, `IF3110-01-Simple-Blog`, `TNLean`, `sagittarius-astar`, `SD3203-Teknologi-Basis-Data`); repo search `HTTP 403` (stopped cleanly) |

## 4. Web Search Queries (`search_web`)

1. `"Nim-Regularity of Graphs" "Reading" "Question 1.1" OR "Question 4.2" OR "DUOC" OR "counterexample"` — only Reading (1999) VoR.
2. `"Ehrenborg" "Steingrímsson" "Question 9.5" OR "Playing Nim on a Simplicial Complex" "Nim-basis" OR "disjoint unions of circuits"` — only Ehrenborg–Steingrímsson (1996) VoR.
3. `"Nim-regular" "simplicial complex" "counterexample" OR "circuits"` — Reading (1999), Ehrenborg–Steingrímsson (1996), UKY thesis; no refutation found.
4. `site:uknowledge.uky.edu "Nim-regular" OR "Nim-basis" OR "Reading" "simplicial nim"` — Nelson Penn (2021) MS thesis (*Computational Utilities for the Game of Simplicial Nim*); mentions Reading's shriek graph, no refutation reported.
5. `site:arxiv.org "Nim-basis" OR "nim-regular" OR "Nim-regular"` — surfaced `arXiv:2501.12045` (PDFKit-scanned above).
6. `"disjoint union of circuits" OR "disjoint unions of circuits" "simplicial" "Nim"` — only Reading (1999) / Ehrenborg–Steingrímsson (1996).

## 5. Disclosed Residuals

1. **`OpenAlex` not queried:** `HTTP 429 Retry-After=50958` daily budget cooldown until `~2026-12-26T04:40Z`.
2. **Anubis PoW / anti-bot gates (never bypassed):** `DBLP`, `ECCC`, and Nelson Penn (2021, UKY MS thesis, `doi:10.13023/ETD.2021.117`) PDF endpoint (Cloudflare JS challenge, per `notes/novelty-audit-1.md`).
3. **`GitHub` repository search `HTTP 403`:** stopped cleanly without retrying (`issues` search succeeded `200`).
4. **Closed/non-arXiv citers of `10.37236/1233`:** `S2`'s 26-citer list was taken from `notes/novelty-audit-1.md` rather than re-pulled in G2; closed/non-arXiv citers (`Ehrenborg–Hetyei 2006`, `Oginuma–Shinoda 2025`, `Suetsugu 2021`, `Duchêne et al. 2015`, `Panholzer–Seitz 2014`, `Fraenkel 2012`, `Metakides 2008`, `Suetsugu 2024`) were checked by title/venue/abstract, not full-PDF scanned.
5. **Gate 3 independence:** `watch-2` performed Gate 2 and is strictly excluded from Gate 3 on `reading-ejc1443-nim-basis-duoc`.
