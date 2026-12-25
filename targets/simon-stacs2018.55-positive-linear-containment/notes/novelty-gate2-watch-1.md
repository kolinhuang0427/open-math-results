# Gate 2 Novelty Audit — `simon-stacs2018.55-positive-linear-containment` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T15:01Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `simon-stacs2018.55-positive-linear-containment` — Hans U. Simon, *"On the Containment Problem for Linear Sets"*, *STACS 2018* (LIPIcs Vol. 96, Article 55, pp. 55:1–55:12, `doi:10.4230/LIPIcs.STACS.2018.55`, `arXiv:1710.04533v2`, CC-BY), §5, p. 55:11
- **Verdict:** **PASS** (no prior proof, counterexample, or collision found; **100% of S2/OCv2 citing papers full-text scanned clean**; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF & arXiv v2)

Downloaded and extracted both VoR PDF `stacs2018_55.pdf` (12 pp., `PDFKit` → `stacs2018_55.txt`) and `arXiv:1710.04533v2` PDF (15 pp., `1710.04533.txt`). Confirmed §5 (*Open Problems*, *STACS 2018* p. 55:11 lines 789–794; `1710.04533v2` lines 760–765):

> "In the proof of our hardness results, we made essential use of the fact that $\langle P \rangle$ contains all linear combinations of the periods in $P$ with coefficient vectors from $\mathbb{N}_0^{|P|}$. We would be interested to know whether the computational complexity of the containment problem is still the same when we deal with coefficient vectors from $\mathbb{N}^{|P|}$ (thereby ruling out 0-coefficients)."

- (`PDFKit` drops the blackboard-bold $\mathbb{N}$ glyph, rendering `\mathbb{N}_0^{|P|}` / `\mathbb{N}^{|P|}` as `|P| 0` / `|P|`; wording matches `TARGET.md` verbatim across both VoR and `arXiv:1710.04533v2`. Note: `TARGET.md` appropriately notes that the distinct homogeneous variant `c = d = 0`, $\langle P \rangle^+ \subseteq \langle Q \rangle^+$, is excluded.)

## 2. Citation & Full-Text PDF Audits (**3/3 S2, 1/1 OCv2 — ZERO unread citing papers**)

- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2018.55`, `HTTP 200`, 1 metadata + 1 citations call):** `paperId=476c0930ea0d44271228a506827136c49d2113d3`, `citationCount=3`, `influentialCitationCount=0`. (`S2 ARXIV:1710.04533` intentionally skipped per `scout-2` reporting `429`.)
  1. **Christoph Haase (2018)**, *"A survival guide to Presburger arithmetic"*, *ACM SIGLOG News* (`10.1145/3242953.3242964`) — downloaded Oxford author OA PDF (`https://www.cs.ox.ac.uk/people/christoph.haase/home/publication/haa-18/haa-18.pdf`, 16 pp., `1,999,678 B`) and extracted (`haase18.txt`, `PDFKit`). Grepped full text: cites `[Simon 2018]` once (line 595) summarizing $\Pi_2^p$-hardness of 1-D binary linear-set inclusion; does **not** mention positive coefficients / ruling out `0`-coefficients / §5.
  2. **Dmitry Chistikov & Christoph Haase (2020)**, *"On the Power of Ordering in Linear Arithmetic Theories"*, *ICALP 2020* (`10.4230/LIPIcs.ICALP.2020.119`) — downloaded VoR PDF (`drops.dagstuhl.de`, 15 pp., `758,025 B`) and extracted (`icalp2020_119.txt`, `PDFKit`). Grepped full text: cites `[16]` (`STACS.2018.55`) only in §6.1 (line 602) on aggregation of several dimensions into one for $\Pi_2^p$-completeness of 1-D semilinear universality (Huynh 1982); does **not** address positive coefficients / §5.
  3. **Dmitry Chistikov & Christoph Haase (2020)**, *"On the power of ordering inlinear arithmetic theories"* (`CorpusId: 218551055`) — duplicate S2 preprint record for #2.
- **OpenCitations v2 (`-L`, `doi:10.4230/LIPIcs.STACS.2018.55`):** `HTTP 200`, `1` citation (`doi:10.4230/lipics.icalp.2020.119`, #2 above).
- **Crossref (`doi:10.4230/LIPIcs.STACS.2018.55`):** `HTTP 404` (LIPIcs DOIs are registered with DataCite, not Crossref).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"STACS.2018.55" "1710.04533" "positive linear" "linear set containment" "linear-set containment"` → `15` lines across `15/600` files, all unrelated (`positive linear` combinations in quantum/metrics/ReLU/math-ph/cslib docstrings; `0` hits on `STACS.2018.55`, `1710.04533`, or linear-set containment).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `"STACS.2018.55"` → `{}` (`0` hits)
  - `"1710.04533"` → `{}` (`0` hits)
  - `"linear set containment"` → `4` open / `11` outclaim / `274` report (top 20 inspected — generic `linear`/`set` keyword noise; unrelated).
  - `"semilinear"` → `3` outclaim / `11` report (all inspected: `IIS-C-1642` Larsson–Saha–Yokoo/Gurvich–Vyalyi, `IIS-C-2546` Thomas conjecture, `IIS-C-3388` Fujita, `PΓL₃(8)`/`PSL(3,8)`/`rh-lean-roadmap`; unrelated).
  - `"Presburger"` → `1` open (`IIS-O-7082` primes) / `1` outclaim (`IIS-C-5517` `chh-1511.04893`; unrelated).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries; `1` keyword match (`furedi-ruszinko-near-linear-six-point-avoidance`, combinatorics — unrelated).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON `{"search_for":"linear set containment STACS 2018","page_size":10}`):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `q="linear set" containment` (`total: 6424`, top 10 unrelated containment/weed/SCP hits) + `q="linear set" "Simon" Presburger` (`total: 54967`, top 10 inspected — `Presburger` word equations/automata/Petri nets, unrelated).
- **`datacite` (`-g`):** `HTTP 200`, `total: 0` (`1710.04533 OR STACS.2018.55`).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 0` (`"linear set" AND "containment"`).
- **GitHub API repo search:** `"1710.04533" OR "STACS.2018.55"` → `total_count: 0`.
- **arXiv API:**
  - `all:"linear set" AND all:containment` → `20` entries (all inspected: finite-geometry scattered linear sets, MRD codes, control, etc.; closest topical neighbor `2211.02889v3` *Geometry of Reachability sets of Vector Addition Systems*, distinct).
  - `au:Simon AND all:"linear sets"` → `10` entries (only `1710.04533v2` itself and unrelated `1708.06460v1` *On the Descriptional Complexity of Operations on Semilinear Sets* by Simon Beier et al.).

## 4. Web Queries (`search_web`)

1. `"1710.04533" OR "STACS.2018.55" OR ("positive" "linear set" containment)` (only source paper).
2. `"Containment of" "linear sets" OR "semilinear sets" "positive coefficients" OR "N^{|P|}" OR "at least one"` (no resolution found).
3. `"Simon" "STACS 2018" ("semilinear" OR "linear set" OR "Presburger" OR "containment") journal OR thesis OR dissertation OR pdf` (pure LIPIcs, no journal extension).
4. `("linear set containment" OR "inclusion of linear sets") ("2019" OR ... OR "2026") ("co-NP" OR "Pi_2" OR "PSPACE" OR "EXP" OR "2-EXP" OR "positive")` (no resolution found).
5. `"Hans U. Simon" OR "Hans Ulrich Simon" ("linear set" OR "semilinear" OR "Presburger" OR "STACS 2018") ("2018" OR ... OR "2025")` (only *STACS 2018*).
6. `"A survival guide to Presburger arithmetic" "positive" OR "linear set" OR "Simon"` (confirmed Haase *SIGLOG News* 2018).
7. `"A survival guide to Presburger arithmetic" site:ox.ac.uk OR site:haase.name OR site:github.io pdf` (located Oxford OA PDF `haa-18.pdf`, scanned above).
8. `"Hans U. Simon" OR "Hans Ulrich Simon" "containment problem" "linear sets"` (only *STACS 2018*).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`); **`S2 ARXIV:1710.04533`** skipped (`429` reported by `scout-2`); **`Crossref`** returns `404` on LIPIcs DOIs.
2. Any unindexed paper or thesis citing `1710.04533` / *STACS 2018* outside S2's 3 DOI records (all 3 scanned in full) and `OCv2`'s 1 record.
3. Uninspected tail of `isitsolved` broad `"linear set containment"` keyword matches (`274` reports) and `zenodo` broad hits (no hits on exact IDs `STACS.2018.55` / `1710.04533`).
