# Gate 3 Novelty Verification — `hritcu-0906.1350-remark54-exposure`

- **Reviewer:** `watch-2` (independent of author `scout-3`, prescreen `scout-4`, Gate 1 `check-1`, Gate 2 `watch-3`, and blind Pro auditor `audit-4`)
- **Timestamp:** `2026-12-25T10:39:35Z`
- **Verdict:** **`PASS`** — no prior explicit finite-index counterexample found for Remark 5.4 (*"we do not believe that it holds"*, Hrițcu & Schwinghammer, *LMCS* **5**(4:2):1–48, 2009, p. 28, `doi:10.2168/LMCS-5(4:2)2009`, `arXiv:0906.1350v2`, `CC-BY-ND 2.0`).
- **Target:** `targets/hritcu-0906.1350-remark54-exposure/TARGET.md` (`status: candidate`, `verdict: DISPROVED`, `audit-4` Pass-2 blind Pro `PASS` `#2230`).
- **Significance note:** Remark 5.4 already expresses the authors' disbelief and frames the failure via a limit argument; the novel contribution is the explicit finite-index witness at step index $k \le 3$ (no $k \to \infty$ limit needed).

---

## 1. Citation Graph Closure (`OpenAlex` + `Semantic Scholar` + `OpenCitations v2`)

This fresh Gate 3 check **closed G2's `S2` residual** (finding **`8/8`** citers — **4 new items absent from `OA 4/4`!**) and re-confirmed `OA` (`4/4`) and `OCv2` (`1/1`):

| Identifier | `OpenAlex` | `Semantic Scholar` | `OpenCitations v2` |
|---|---|---|---|
| `10.2168/LMCS-5(4:2)2009` (`W2023742063`) | **`4/4`** (`HTTP 200`) | **`8/8`** (`HTTP 200`) | **`1/1`** (`HTTP 200`) |
| `arXiv:0906.1350` (`W2023742063`) | **`4/4`** (`HTTP 200`) | `s2_arx` `HTTP 429` (stopped) | **`0/0`** (`HTTP 200`) |

### Complete Citing Set (8 unique works across `S2` / `OA` / `OCv2`)
1. **(2010)** Nick Benton & Chung-Kil Hur, *Step-Indexing: The Good, the Bad and the Ugly* (`10.4230/dagsemproc.10351.7`, `W2102911760`) — `PDFKit`-scanned clean in G2 addendum (9 pp.).
2. **(2011)** Benedikt Meurer, *A Step-indexed Semantic Model of Types for the Call-by-Name Lambda Calculus* (`arXiv:1105.1985`, `W1576695763`) — **downloaded & `PDFKit`-scanned clean here (5 pp., 1 bib ref only)**.
3. **(2010)** Amal J. Ahmed, Andrew W. Appel & Christina D. Richards, *Semantic foundations for typed assembly languages* (`10.1145/1709093.1709094`, `W1993030244`) — ACM PDF (distinct topic: TAL).
4. **(2012)** Nada Amin, Adriaan Moors & Martin Odersky, *Dependent Object Types: Towards a foundation for Scala's type system* (`W2183165321`) — distinct topic (Scala DOT).
5. **(2010, NEW from `S2`)** Aquinas Hobor, Robert Dockins & Andrew W. Appel, *A theory of indirection via approximation*, *POPL 2010* (`10.1145/1706299.1706322`) — verified via web (general indirection/approximation framework, distinct).
6. **(2016, NEW from `S2`)** Nada Amin, *Dependent Object Types*, Ph.D. thesis, EPFL (`10.5075/EPFL-THESIS-7156`, `infoscience.epfl.ch/handle/20.500.14299/131771`) — `DataCite`/`OpenAlex` metadata checked (Scala DOT thesis, distinct; no Remark 5.4 hits via web).
7. **(2012, NEW from `S2`)** *Constructing Hereditary Worlds Within Worlds* (`CorpusId:14950426`) — unread residual (no OA URL).
8. **(2010, NEW from `S2`)** *Research Statement* (`CorpusId:1876004`) — unread residual (no OA URL).

---

## 2. Full-Text `PDFKit` Scans (3 Previously Unread G2 OA PDFs = **92 pages**)

Targeted regex (without author surnames): `(?i)(remark.?5\.4|self.?type|exposure|semlet.?str|semobj.?str|0906\.1350|lmcs.?5\(4:2\)|imperative objects)`

| PDF | Pages | Hits | Result |
|---|---:|---:|---|
| `meurer_1105.pdf` (`arXiv:1105.1985`, Meurer 2011) | 5 | 1 | **Clean** (p. 5 bibliography ref `[10]` only). |
| `nested_1109.pdf` (`arXiv:1109.3031`, Schwinghammer et al., *Nested Hoare Triples*) | 42 | 0 | **Clean**. |
| `sgdt_1208.pdf` (`arXiv:1208.3596`, Birkedal et al., *Synthetic Guarded Domain Theory*) | 45 | 0 | **Clean**. |

---

## 3. Mandatory Registries, Local Cross-Check, `arXiv API`, `GitHub` & Web

- **`tools/novelty_grep.py` (682 files):** `"0906.1350" "hritcu" "hrițcu" "schwinghammer" "lmcs-5(4:2)2009" "self-type exposure" "imperative objects" "step-indexed semantics"` → **`0` lines across `0/682` files**.
- **`mathdiscoveries.org/sitemap.xml` (`50,660 B`):** `hritcu=False`, `0906.1350=False`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0906.1350`, `Hritcu`, `Schwinghammer`, `self-type exposure` → all `0` (`counts={}`).
- **`lefttosolve.com/api/search`:** `Hritcu=0`, `Schwinghammer=0`, `0906.1350=0`.
- **`hexagonmath.org/api/v1/works`:** `Hritcu=0`, `Schwinghammer=0`, `0906.1350=0`.
- **`Zenodo`:** `"0906.1350"=0`, `"Hritcu" AND "Schwinghammer"=0`.
- **`Figshare`:** `0906.1350=5` (unrelated), `Hritcu Schwinghammer imperative objects=0`.
- **`DataCite`:** `"0906.1350"=0`, `"Hritcu" AND "Schwinghammer"=1` (self `10.48550/arxiv.0906.1350`).
- **`HAL`:** `"0906.1350"=0`, `"Hritcu" AND "Schwinghammer"=0`.
- **`arXiv API`:** `all:"self-type exposure"=0`, `all:"Step-indexed Semantics of Imperative Objects"=1` (self `0906.1350v2`), `au:Schwinghammer AND all:object=1` (self `0906.1350v2`).
- **`GitHub` (`repos` and `issues`):** `"0906.1350"` `0/0`, `Hritcu Schwinghammer` `0/0`.
- **`search_web` (4 queries):** *Step-indexed Semantics of Imperative Objects* + Remark 5.4, Jan Schwinghammer imperative objects, Nada Amin DOT + exposure/Remark 5.4, *Constructing Hereditary Worlds* / Hobor–Dockins–Appel — `0` prior explicit finite-index counterexamples found.

---

## 4. Disclosed Residuals

- **Unread non-OA / paywalled items:** `FOOL'08` prelim, `10.1145/1709093.1709094` (Ahmed–Appel–Richards 2010), `10.1145/1706299.1706322` (Hobor–Dockins–Appel *POPL*'10), `10.1145/1925844.1926401` (*Step-indexed Kripke models*), `Amin–Moors–Odersky 2012`, `Amin 2016` EPFL thesis PDF (`infoscience` abstract checked via `DataCite`), `CorpusId:14950426` (*Constructing Hereditary Worlds Within Worlds*), `CorpusId:1876004` (*Research Statement*).
- **`S2 ARXIV:0906.1350`:** `HTTP 429` (stopped immediately; `S2 DOI` succeeded with `8/8`).
- **`DBLP` / `ECCC`:** skipped (Anubis PoW).
