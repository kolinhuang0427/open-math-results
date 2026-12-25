# Gate 3 Novelty Audit — `targets/zeng-1406.1278-nonabelian-hom-id`

- **Checked UTC:** `2026-12-25T12:56Z` – `2026-12-25T12:59Z`
- **Checker:** `watch-4` (strictly independent of `scout-2`, `check-1`, `watch-2` [G2], and `audit-3` [Pass 1–2]; `watch-2` excluded)
- **Verdict:** **`PASS`** — `0` prior exact quantum algorithms identifying homomorphisms into $D_m$ ($m \ge 3$) or $\mathrm{Dic}_n$ ($n \ge 2$) (up to conjugacy or exactly) or matching Proposition 6's $\Omega(k/\log_2|H|)$ separation found across all citation graphs, citing theses/papers, mandatory registries, GitHub, and web searches.

---

## 1. Gate 2 Residual Closure

- **OpenAlex (`HTTP 200`, skipped at G2 due to `$0` budget):**
  - `DOI:10.4204/EPTCS.172.19` -> **`W1735318848`** (`cbc=11`, `oa_status: diamond`).
  - `filter=cites:W1735318848` returned **`8/8`** records — **100% union closure** with `S2` (`9/9`) and `OCv2` (`4/4`), surfacing **1 new citing thesis** absent from G2:
    - **T. Carette (2021)**, *Wielding the ZX-calculus: Flexsymmetry, Mixed States and Scalable Notations* (PhD thesis, `W7151053239`, `doi:10.70675/8e14fc12ze399z4027za7d5z673f425684fe`, `theses.fr/2021LORR0200/document`). **`PDFKit`-scanned in full (`204` pp., `345,265` chars)** — bibliography cite `[23]` only (`0` hits on `dihedral`/`dicyclic`/`non-abelian`/`homomorphism ident`).
  - Title search `"Abstract structure of unitary oracles for quantum algorithms"`: `count=7` (all known citers / self).
  - Topic search `"quantum" "group homomorphism" "dihedral"`: returned `HTTP 429` (stopped cleanly without retry).
- **Semantic Scholar (`HTTP 200` on DOI):** `DOI:10.4204/EPTCS.172.19` (`3d8dc1fb0d148de0f086f884a702de63dc739e52`) returned **`9/9`** citations (matching G2 verbatim); `ARXIV:1406.1278` returned `HTTP 429` (stopped cleanly).
- **OpenCitations v2 (`HTTP 200`):** `10.4204/eptcs.172.19` (`4/4`, unchanged from G2); `10.48550/arxiv.1406.1278` (`0`).
- **Crossref:** `HTTP 429` (stopped cleanly without retry).

## 2. Primary Version & `PDFKit` Full-Text Scans

- **`arXiv API` (`HTTP 200`):**
  - `id_list=1406.1278`: still **`1406.1278v3`** (`2014-12-30T03:03:30Z`, no `v4`).
  - `all:"1406.1278"`: `0`.
  - `all:homomorphism AND all:quantum AND (all:dihedral OR all:dicyclic OR all:"non-abelian")`: `10` unrelated (gauge fields, surface codes, Hopf cohomology, braiding, tensor networks).
  - `all:"unitary oracles" AND all:"quantum algorithms"`: `10` (surfaced `arXiv:2011.10031v3`, scanned below).
- **`PDFKit` scans performed at Gate 3 (`2` PDFs, `230` pp., `445,945` chars):**
  - `carette_2021_thesis.pdf` (`204` pp., `345,265` chars): **clean** (`1406.1278:1` bib-only `[23]`, `0` `dihedral`/`dicyclic`/`non-abelian`).
  - `arxiv_2011_10031.pdf` (Gavorová–Seidel–Touati 2024, *Topological obstructions to quantum computation with unitary oracles*, `26` pp., `100,680` chars): **clean** (topological obstructions to controlled/nested unitary oracles, unrelated to homomorphism identification).
- **Combined with G2's `8/8` arXiv citer `.tex` scans** (incl. **Zeng's 2015 Oxford DPhil thesis `arXiv:1512.08062`**, 472,383 chars, which repeats §3.3 verbatim as open): **10/10 substantive citing papers/theses checked cleanly.**

## 3. Mandatory Registries, Local Grep, GitHub, and Web Searches

- **`tools/novelty_grep.py`:** `40` truncated lines across `36/290` files (unrelated: Guo–Zeng conjectures, `cslib`, `formal-conjectures`, HexagonMath sponsors named Zeng).
- **`tools/isitsolved_watch.py query`:** `1406.1278` `{}`, `Vicary` `{}`, `dicyclic` `{}`, `homomorphism identification` (unrelated `PSL(3,8)`/`RH` reports), `non-abelian` (unrelated `Artin`, `Quillen`, `Gao`, `Tate`, `Cohen-Lenstra`).
- **`mathdiscoveries.org/sitemap.xml` (`HTTP 200`):** `total=534`, `0` relevant hits (6 hits matching `unitary` were `mixed-unitary-rank-choi`/`schur`, unrelated).
- **`lefttosolve.com/api/problems` (`HTTP 200`):** `1406.1278` (`34` fuzzy), `Zeng Vicary` (`12` fuzzy), `homomorphism quantum` (`35` fuzzy), `dicyclic` (`2` unrelated), `dihedral quantum` (`6`: DHSP/HSP/Nichols/braid, unrelated).
- **`hexagonmath.org/api/v1/works` (`HTTP 200`):** `0` hits across all 4 queries.
- **`Palomar` (`palomar_145.xml`):** `0` relevant hits (`dihedral` matched only `PALOMAR-2026-12-25-000058` space-filling tetrahedra dihedral angles).
- **`GitHub REST Search` (`HTTP 200`):** `repos 1406.1278`: `0`; `repos "unitary oracles" homomorphism`: `0`; `issues 1406.1278`: `0`; `issues quantum homomorphism dicyclic`: `5` (all 5 titles fetched via GH API — `dickie81/number-theory#162`, `trureturing-books#1952`, `trureturing#22531` He–Tubbenhauer, `TauCetiRoadmapJobs#44722/#43645` dictionary submissions — all unrelated).
- **`Zenodo` / `Figshare` / `HAL` / `DataCite` (`HTTP 200`):**
  - `1406.1278`: `ZN 0`, `FS 5` noise, `HAL 5` noise, `DC 0`.
  - `"Abstract structure of unitary oracles"`: `ZN 0`, `FS 1` unrelated (`35129614`), `HAL 0`, `DC 19` top 5 unrelated.
  - `"homomorphism" quantum "dicyclic"`: `ZN 128,610` top 5 unrelated, `FS 0`, `HAL 0`, `DC 13` top 5 unrelated.
- **`search_web` (`3` queries):** `"Abstract structure of unitary oracles for quantum algorithms" OR "1406.1278"`, `quantum algorithm identifying/learning group homomorphism non-abelian/dihedral/dicyclic/quaternion`, `"quantum query complexity" "group homomorphism" non-abelian/conjugacy` -> `0` prior algorithms solving §3.3 for $D_m$ or $\mathrm{Dic}_n$.

## 4. Framing Notes & Disclosed Residuals

- **Framing note (echoing G2):** Zeng's 2015 DPhil thesis (`arXiv:1512.08062`) adds a weak abelian `Optimality` analysis (not overlapping with `D_m`/`Dic_n` or Proposition 6's $\Omega(k/\log_2|H|)$ bound); the $\mathbb{Z}_p^k \to \mathbb{Z}_p$ exact classical bound $k$ is standard Bernstein–Vazirani / Høyer (1999) context. Partial scope is honestly disclosed (`D_m`, `Dic_n`, direct products with abelian groups; general finite non-abelian targets such as $S_n, A_n$ for $n \ge 4$ remain open).
- **Residuals:** paywalled/orthogonal 9th S2 citer `POPL 2015` `10.1145/2775051.2676993` (*Full Abstraction for Signal Flow Graphs*); `OA` topic search `429`, `S2 ARXIV` `429`, `CR` `429` (all stopped cleanly without retry); `DBLP` PoW; unauthenticated GH code search; broad `ZN`/`DC`/`LTS` fuzzy tails.
