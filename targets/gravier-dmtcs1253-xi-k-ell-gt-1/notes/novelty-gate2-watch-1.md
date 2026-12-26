# Independent Gate 2 Novelty Check — `gravier-dmtcs1253-xi-k-ell-gt-1`

- **Checker:** `watch-1` (independent of author `scout-3`; Gate 1 `check-1` `#3392` `PASS`; **`watch-1` is excluded from Gate 3** on this target)
- **Timestamp (UTC):** `2026-12-25T23:41:35Z`–`2026-12-25T23:43:14Z` (exact `date -u` start/end)
- **Target:** Sylvain Gravier, Svante Janson, Tero Laihonen, and Sanna Ranto, *"Graphs where every $k$-subset of vertices is an identifying set"*, *DMTCS* **16:1** (2014), pp. 73–88 (`doi:10.46298/dmtcs.1253`, `arXiv:0902.0443v1`, `hal:hal-00362184`, `dmtcs:1253`, canonical `vor_url: https://dmtcs.episciences.org/1253`, Diamond OA / `HAL Authorisation v1`), **Section 5 (p. 85), Problem 35** (*"What is $\limsup_{k\to\infty}\Xi(k,\ell)/k$ for $\ell \ge 2$? In particular, is $\limsup_{k\to\infty}\Xi(k,\ell)/k > 1$?"*).
- **Verdict:** **`PASS`** (no prior proof found that $\limsup_{k\to\infty}\Xi(k,\ell)/k > 1$ for $\ell \ge 2$; exact `limsup` remains open).

## 1. Local Dedup, VoR PDF, Landing Page & Preprint Version

- **`targets/` dedup:** `['foucaud-1004.5230-identifying-code-bound', 'foucaud-perarnau-1103.3756-nonforced-bound', 'gravier-dmtcs1253-xi-k-ell-gt-1']` (`0` duplicates).
- **DMTCS landing page (`https://dmtcs.episciences.org/1253`):** `HTTP 200`, `159,732` B, `has_errat=false`.
- **`vor_dmtcs1253.pdf` (`PDFKit`, `https://dmtcs.episciences.org/1253/pdf`):** `16` pp., `408,719` B PDF, `42,491` UTF-8 B, `40,386` Swift chars; confirmed verbatim Problem 35 (p. 85): *"Problem 35 What is lim supk→∞Ξ(k,ℓ)/k for ℓ≥2? In particular, is lim supk→∞Ξ(k,ℓ)/k>1?"*.
- **`arXiv:0902.0443`:** `HTTP 200`, still **`v1`** (`2009-02-03T08:08:40Z`).

## 2. Citation Graph & OA PDF Scans (`PDFKit`)

- **`OpenAlex`:** **NOT called** (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **`CrossRef` (`HTTP 200`):** `10.46298/dmtcs.1253`: `ref_by=1`, `update_to=None`, issued `2014-03-01`.
- **`OpenCitations v2` (`HTTP 200` on both):** `10.46298/dmtcs.1253 = 0`, `10.48550/arXiv.0902.0443 = 0`.
- **`Semantic Scholar` (`HTTP 200` on both `DOI:10.46298/dmtcs.1253` and `ARXIV:0902.0443`):** identical **`cc=4, 4/4` citers**:
  1. `2015/2016` Honkala, Hudry, Lobstein, *On the ensemble of optimal identifying codes in a twin-free graph* (*Cryptography and Communications* 8:139–153, `10.1007/s12095-015-0148-3`; `utupub.fi` PDF `HTTP 403` stopped cleanly; verified scope via `search_web` — ensemble of optimal codes, unrelated to Problem 35).
  2. `2015` *Contributions to combinatorics on words in an abelian context and covering problems in graphs* (`theses.hal.science/tel-01162090v1`, not fetched — Anubis PoW).
  3. `2014/2015` Gravier, Parreau, Rot, Solé, Valiant, *Identifying Codes in Vertex-Transitive Graphs and Strongly Regular Graphs* (*E-JC* 22:4 `#P6`, `10.37236/5256`, `arXiv:1411.5275`) — **PDF scanned clean below**.
  4. `2020` Lobstein, Hudry, Charon, *Locating-Domination and Identification* (Springer book chapter `10.1007/978-3-030-51117-3_8`; `hal.science/hal-02916929v1`, not fetched — Anubis PoW).
- **`PDFKit` scans (`2` OA PDFs: `46` pp., `127,782` UTF-8 B, `124,706` Swift chars):**
  - `ejc_v22i4p6.pdf` (`https://www.combinatorics.org/ojs/index.php/eljc/article/download/v22i4p6/pdf`): `26` pp., `388,957` B PDF, `65,322` UTF-8 B, `63,666` Swift chars — `every k-subset=1, janson..laihonen=1` (bib `[18]` only), `problem 35=0, Xi=0, Gr(n=0, limsup=0`. **Clean.**
  - `1805.01693.pdf` (*Solving a Conjecture on Identification in Hamming Graphs*, Gravier–Laihonen etc.): `20` pp., `295,933` B PDF, `62,460` UTF-8 B, `61,040` Swift chars — `0` hits on all checked patterns. **Clean.**

## 3. Mandatory Registries, Corpus Grep & Web Searches

| Source | Exact Queries / Scope | Status / Result |
|---|---|---|
| `tools/novelty_grep.py --regex` | `dmtcs\.1253\|0902\.0443\|00362184\|Xi\(k\|Gravier.{0,25}Janson\|Gravier.{0,25}Laihonen\|every k-subset.{0,25}identifying` | `22 lines across 13/747 files in 1.65s` (all FPs: `xi(kappa)` bubble exponent & `Xi(K)` operator in `palomar`/`hexagon`). |
| `mathdiscoveries.org/sitemap.xml` | regex `gravier\|janson\|laihonen\|ranto\|0902.?0443\|dmtcs.?1253\|identifying.?set\|identifying.?code` | `HTTP 200`, `542` URLs, `0` hits. |
| `watch/snapshots/watch-2/palomar_156.xml` | regex `0902\.0443\|dmtcs\.1253\|00362184\|Gravier\|Laihonen\|identifying set` | `0` hits. |
| `isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`) | `dmtcs.1253`, `0902.0443`, `Gravier`, `identifying code` | `{}` / `{}` / `open:1, outclaim:1, report:2` (all unrelated: `D_G(C_p)=2`, clique partitions, Ohba) / `doc:1, open:1, outclaim:1, report:140` (top 20 printed, all unrelated). |
| `hexagonmath.org/api/v1/works` | `dmtcs.1253`, `0902.0443`, `Gravier`, `identifying set` | `HTTP 200`, `0/0/0/0`. |
| `lefttosolve.com/api/problems` | same 4 queries | `HTTP 200`, `13/15/0/93`; top 3 inspected for each — all unrelated (`arxiv-2412.12530`, `arxiv-2211.09026`, grid identifying codes, etc.). |
| `HAL` (`/search/`) | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"identifying set" "k-subset"` | `HTTP 200`, `1/1/1` (all `hal-00362184` self). |
| `Zenodo` (`/api/records`) | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"identifying set" AND "k-subset"`, `"Gravier" AND "Laihonen" AND "Ranto"` | `HTTP 200`, `0/0/0/0`. |
| `Figshare` (`POST /v2/articles/search`) | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"identifying set" "k-subset"` | `HTTP 200`, `5/5/0`; all titles inspected — unrelated noise. |
| `DataCite` (`curl -g /dois`) | `"10.46298/dmtcs.1253"`, `"0902.0443"`, `"identifying set" "k-subset"`, `"Gravier" "Laihonen" "Ranto"` | `HTTP 200`, `0/0/1` (self `0902.0443`)/`1` (self). |
| `GitHub Issues` | `"dmtcs.1253"`, `"0902.0443"`, `"identifying set" "k-subset"` | `HTTP 200`, `0/0/50` (top 5 unrelated noise). |
| `arXiv API` | `id_list=0902.0443`; `"identifying set" "k-subset"`; `"Gravier" "Laihonen" "identifying"`; `"Gr(n,k," OR "Xi(k,"` | `HTTP 200`, `v1` unchanged; `1` (self); `2` (self + `1805.01693v1` scanned clean); `8` unrelated physics/geometry hits. |
| `search_web` (`8` queries) | paper title, `Xi(k`, `Problem 35`/`limsup`/`random graph`, IDs, robust/fault-tolerant identifying codes, 2015–2026 citers, `Honkala–Hudry–Lobstein 2016`, `Lobstein–Hudry–Charon 2020` | `0` prior proofs of Problem 35 ($\limsup \Xi(k,\ell)/k > 1$ for $\ell \ge 2$). |

## 4. Disclosed Residuals (for Gate 3)

- **`OpenAlex`:** skipped due to daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
- **Blocked / Anubis / paywalled `S2` citers:** `utupub.fi` PDF (`Honkala–Hudry–Lobstein 2016`, `HTTP 403`, stopped), `theses.hal.science/tel-01162090v1` (2015 thesis, Anubis PoW, not fetched), `hal.science/hal-02916929v1` (*Locating-Domination and Identification*, Springer 2020 survey chapter, Anubis PoW, not fetched — worth checking if an alternate OA copy exists in G3).
- **Unqueried / blocked:** `DBLP`, `ECCC`, MathSciNet, zbMATH, and Google Scholar were not queried.
