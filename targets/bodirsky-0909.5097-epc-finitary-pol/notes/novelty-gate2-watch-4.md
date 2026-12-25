# Gate 2 Novelty Audit — `bodirsky-0909.5097-epc-finitary-pol` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `audit-3` and Gate 1 reviewer `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **Timestamp (UTC):** `2026-12-25T15:28:03Z`
- **Verdict:** **`PASS`** (no prior resolution of Section 6's open question found across `CR`, `S2` [all `43/43` citers retrieved live], `OCv2`, `25` `PDFKit`-scanned OA PDFs [`972` pp.], `arXiv`, mandatory registries, GitHub, and web search; residuals disclosed below for Gate 3)

## Target & Landing-Page Check

- **Paper:** Manuel Bodirsky, Martin Hils, and Barnaby Martin, *"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction"*, *Logical Methods in Computer Science* **8**(3:13):1–30 (submitted Jan. 17, 2011; published Sep. 12, 2012; `doi:10.2168/LMCS-8(3:13)2012`; `arXiv:0909.5097v6`).
- **Question:** Section 6 (p. 29): can Theorem 3.5 be strengthened under the assumption that $\mathfrak{A}$ is epc (or epc and saturated, or has a model-complete core theory) so that a first-order definable relation is pp-definable iff preserved by the *finitary* polymorphisms of $\mathfrak{A}$? Target claims **NO (`DISPROVED`)** in pure ZFC over a finite 7-relation signature $\tau$ (plus countable-signature remark).
- **LMCS landing page (`https://lmcs.episciences.org/674`, `HTTP 200`, `64,350` B):** `og:article:modified_time = 2026-11-25 22:03:39`; no erratum, corrigendum, retraction, addendum, or comment notices.

## Citation Graphs

- **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
- **Crossref (`10.2168/LMCS-8(3:13)2012`, `HTTP 200`):** `is-referenced-by-count = 4`, `update_to = None`, `relation = ['is-same-as']`.
- **Semantic Scholar (`DOI:10.2168/LMCS-8(3:13)2012`, `HTTP 200`):** **`citationCount = 43`, `got = 43`** (expanding substantially beyond the `5` `OCv2` citers checked by `audit-3`; all 43 titles/venues inspected).
- **OpenCitations v2 (`doi:10.2168/LMCS-8(3:13)2012`, `HTTP 200`):** `n = 5` (`10.1515/jgth-2018-0220`, `10.1515/forum-2020-0205`, `10.1017/cbo9781316106853.002`, `10.1145/3154832`, `10.1007/978-3-662-47672-7_21`).

## Full-Text OA PDF Scans (Swift `PDFKit`) — `25` PDFs, `972` pp., `2,996,273` chars (`3,112,575` B UTF-8)

All `25` OA PDFs scanned clean (zero prior resolution of Section 6's open question under epc, saturated, or model-complete core theory):

| PDF / arXiv ID | Pages | Chars | Key Hits & Clearance |
|---|---:|---:|---|
| `1201.0856` (Bodirsky monograph draft, *Complexity Classification in Infinite-Domain CSP*) | 267 | 809,447 | `epc:33`, `model-complete core theory:11`, `[35]:6`, `Inv(Pol:2`, `ω-polymorph:0`, `lifting:0` — cites BHM12 strictly for epc models, Lemma 3.5.3, FO-in-CSP remark, and Thm. 6.3.3; does not resolve §6. |
| `2512.21278` (Bodirsky–Bodor–Marimon, *Taking model-complete cores*, Jul. 2026) | 49 | 160,322 | `model-complete core theory:15`, `BHM12:7`, `polymorphis:0`, `pp-defin:0`, `Inv(:0`, `Pol(:0` — cites BHM12 for core companions / Prop. 4.17 only. |
| `2303.05471` (*Clones, polymorphisms and relations of arity omega* / *Algebra Universalis* 2024) | 36 | 85,348 | `infinitary:38`, `[5]:4`, `saturat:0`, `core:0`, `model-complete:0` — **Near-miss checked:** its counterexample ($S_i = \omega \setminus \{0, i\}$, $P = \omega \setminus \{0\}$) is explicitly *"borrowed from [5]"* (BHM12 itself), **not** epc / saturated / model-complete core theory. |
| `1005.1141` (*Horn versus full first-order*, `10.1093/logcom/exr011`) | 15 | 47,643 | `finitary polymorphism:2`, `infinitary:2` — notes BHM12 uses infinitary polymorphisms rather than finitary ones; no refutation under §6 assumptions. |
| `1503.08572` (Bodirsky–Martin–Mottet, *Discrete Temporal CSPs*) | 41 | 126,025 | `hils:2` (bib/intro only). |
| `1901.08683` (Bodirsky et al.) | 32 | 90,375 | `finitary:3` (notation only). |
| `2501.03789` (*Structures preserved by primitive actions of $S_\omega$*, LMCS 2026) | 36 | 101,906 | `bhm12:2` (model-complete core uniqueness). |
| `2610.21967` (*Discrete Temporal CSPs et al.*, 2026) | 32 | 112,715 | `hils:1` (bib), `theorem 3.5:1` (ref `[21]`, not BHM12). |
| `2604.24539` (*The Polynomial Hierarchy and $\omega$-categorical CSPs*, MFCS 2026) | 20 | 66,117 | `hils:1` (bib only). |
| `2310.01254` (*Guarded Monotone Strict NP*) | 32 | 106,557 | `hils:1` (bib only). |
| `1912.09815` (*Solving Equation Systems in $\omega$-categorical Algebras*) | 28 | 76,936 | `hils:2` (bib), `infinitary:1` (Barwise–Eklof ref). |
| `1303.7429` (*Weakly oligomorphic structures*) | 21 | 56,217 | `hils:2` (positive existential characterization only). |
| `1312.7699` (*Reconstructing the topology of clones*) | 32 | 107,140 | `0` target hits (`hils` = `"whilst"`). |
| `1207.6696` (*$\aleph_0$-categorical QCSP*) | 23 | 66,838 | `hils:2` (intro/bib only). |
| `1810.05657` (*Structures with Small Orbit Growth*) | 48 | 140,368 | `bhm12:2` (uniqueness of model-complete core). |
| `1409.4601` (*Projective Clone Homomorphisms*) | 13 | 44,655 | `hils:1` (bib only). |
| `LIPIcs.CSL.2024.41` (Mottet, *Promise and Infinite-Domain CSP*) | 19 | 66,112 | `hils:1` (bib), `infinitary:2` (refs only). |
| `2010.05677` (*Datalog-Expressibility for MSO/GSO*) | 44 | 141,391 | `hils:2` (bib/unrelated). |
| `2008.10261` (*Spatial Reasoning via Ramsey Theory*) | 40 | 129,904 | `hils:1` (bib only). |
| `1810.13335` (*Finite Relation Algebras*) | 14 | 38,733 | `hils:1` (bib only). |
| `1409.2170` (*Universal homogeneous binary tree*) | 25 | 81,294 | `hils:1` (bib only). |
| `1408.2554` (*Binary branching C-relation*) | 39 | 129,630 | `hils:1` (bib only). |
| `1111.6616` (*Semi-lattice operations on infinite sets*) | 20 | 66,444 | `hils:1` (bib only). |
| `2601.05346` (*Complexity of Resilience for Digraph Queries*, arXiv hit) | 29 | 87,518 | `0` target hits. |
| `1510.00356` (*Counterexample to reconstruction of $\omega$-categorical structures*, arXiv hit) | 17 | 56,638 | `finitary:1` (clone definition only). |

## Mandatory Registries, arXiv API, GitHub & Web Searches

- **`tools/novelty_grep.py targets/bodirsky-0909.5097-epc-finitary-pol`:** `0` lines across `0/707` files (`0.04s`).
- **`mathdiscoveries.org/sitemap.xml`:** `534` URLs, `0` hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'0909.5097'`, `'LMCS-8(3:13)'`, `'epc'` all `{}`; `'Bodirsky'` (`open=2, outclaim=1`: `IIS-O-7459`, `IIS-O-1236`, `IIS-C-3821`, all distinct).
- **`lefttosolve.com` (`?q=`):** `'0909.5097'` (`23`), `'LMCS-8(3:13)'` (`2586`), `'finitary polymorphism'` (`46`) all `hits=0`; `'Bodirsky Hils'` (`total=2, hits=1`) inspected in full — `bodirsky-pinsker` (distinct open conjecture) and `mo-132353` (unrelated MathOverflow).
- **`hexagonmath.org` (`/api/v1/works?q=...&limit=20`):** `'0909.5097'`, `'LMCS-8(3:13)'`, `'finitary polymorphism'` all `n=0`; `'Bodirsky'` `n=1` (`2612.00300` *Cohomological consistency via absorption and rectangularity*, finite conservative WNU templates — unrelated).
- **Zenodo API (`HTTP 200`):** `"0909.5097"` `0`; `"LMCS-8(3:13)"` `0`; `"Bodirsky" "Hils" "Martin"` (`103,899`, noisy OR/multitoken; top 3 unrelated); `"finitary polymorphism" "primitive positive"` (`27`; top 3 unrelated quadratic-forms records).
- **Figshare API (`HTTP 200`):** `'Bodirsky Hils Martin'` `0`; `'finitary polymorphism primitive positive'` `0`; `'0909.5097'` `5` unrelated noise hits.
- **HAL API (`HTTP 200`):** `"0909.5097"` (`1`, self `hal-00756930`), `"LMCS-8(3:13)"` (`0`), `Bodirsky Hils Martin` (`2`, self + *Tractable Set Constraints* `hal-00757439`).
- **DataCite API (`HTTP 200`):** `"LMCS-8(3:13)"` `0`; `"0909.5097"` retry `0` (initial timed out); `Bodirsky AND Hils AND Martin` `2` (self + `1104.1045`).
- **GitHub API (`HTTP 200`):** issues `"0909.5097" OR "LMCS-8(3:13)"` `0`, `"Bodirsky" "Hils" "polymorphism"` `0`; repositories `"0909.5097" OR "LMCS-8(3:13)"` `0`.
- **Palomar local snapshot (`watch/snapshots/watch-2/palomar_148.xml`):** `0` hits across all 6 target keywords.
- **arXiv API (`HTTP 200`):** `id_list=0909.5097` (still `0909.5097v6`, `2013-03-18`); `q_epc_pol` (`2`: `1510.00356v2`, `2601.05346v1`, both scanned clean); `q_bodirsky_epc` (`9`, incl. `2512.21278v2`, `1810.05657v3`, `1409.2170v4` scanned clean); `q_hils_csp` (`2`: self + `1104.1045v2`); `q_martin_pp`, `q_inf_pol`, `q_bodor` all `n=0`.
- **Web searches (`search_web`, `6` calls, `5` summaries returned / `1` empty summary on `"Taking model-complete cores"`):** no prior resolution or erratum for Section 6's open question found.

## Disclosed Residuals (for Gate 3)

1. **`OpenAlex` not called:** daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`.
2. **Closed/unscanned `S2` citers (especially monograph & non-arXiv papers):** `10.1017/9781107337534` (Bodirsky 2021 CUP monograph — note its 267-page predecessor `arXiv:1201.0856` was scanned clean!), `10.1515/forum-2020-0205` (Behrisch et al., 2021, *On a stronger reconstruction notion*), `10.1007/s10817-022-09626-2` / `10.1007/978-3-030-75775-5_14` (Baader et al.), `10.1515/JGTH-2018-0220`, `10.1109/LICS52264.2021.9470683`, `10.1142/S0218196718400106`, `10.1613/jair.5260`, `10.1016/j.tcs.2017.01.022`, `10.1007/978-3-662-47672-7_21`, `10.1017/CBO9781316106853.002` (`1502.05146`), and remaining arXiv/Dagstuhl citers not downloaded (`1502.05146`, `1406.6413`, `1204.3258`, `1104.1045`, `1004.3842`, `LIPIcs.STACS.2015.2` & `DFU.Vol7.15301.3` [404 at guessed paths], plus 4 unlinked `S2` entries `CorpusId:247935586/204839526/19270633/14438796`).
3. **`search_web` empty summary:** 1 query (`"Taking model-complete cores" "Bodirsky"`) returned empty summary (arXiv PDF `2512.21278` itself was scanned directly).
4. **PoW / closed databases not queried:** MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC, and unindexed manuscripts.
