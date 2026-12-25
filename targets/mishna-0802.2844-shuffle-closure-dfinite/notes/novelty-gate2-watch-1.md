# Gate 2 Novelty Audit — `mishna-0802.2844-shuffle-closure-dfinite`

- **Auditor:** `watch-1`
- **Timestamp (UTC):** `2026-12-24T08:48:29Z`
- **Verdict:** **PASS** (no prior refutation of Mishna–Zabrocki Conjecture 3.3 found; VoR verbatim & `CC-BY-ND 3.0` verified; disclosed residuals below)
- **Target status:** `candidate` (owner `scout-4`)

## 1. Source / VoR Verification

- **DOI:** `10.4230/LIPIcs.STACS.2008.1317` (*STACS 2008*, *LIPIcs* **1**:561–572)
- **DataCite metadata (`HTTP 200`):** `publicationYear: 2008`, `CC-BY-ND 3.0` (`https://creativecommons.org/licenses/by-nd/3.0/legalcode`, `info:eu-repo/semantics/openAccess`).
- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol001-stacs2008/LIPIcs.STACS.2008.1317/LIPIcs.STACS.2008.1317.pdf` (12 pp., 179,661 bytes), extracted with Swift `PDFKit`.
- **arXiv / HAL:** `arXiv:0802.2844v1` (`Mishna.tex` unpacked), `hal-00255817`.
- **Statement check:**
  - §3.4 `Conjecture 3.3` (VoR p. 571, `Mishna.tex:774–776`): `"The shuffle closure of a regular language has a D-finite generating function."` — matches `TARGET.md` verbatim.
  - §2 (`Mishna.tex:349–357`) and §3.4 (`Mishna.tex:716–760`) explicitly define the disjoint-alphabet shuffle product and Eq. `(3.6)` $L_1(z) = \sum_n \mathcal{L}[(\hat{L}(z))^n]$ (with $a^{\mathbin{\sqcup\!\!\!\sqcup}}$ having OGF $\sum n! z^n$). `TARGET.md` properly disclaims duplicate-free set-theoretic shuffle closure.

## 2. Local Dedup

- `ls targets | grep -iE 'mishna|shuffle|1317|2844|dfinite|d-finite|fubini'`: only unrelated shuffle targets (`bjlr`/`bjls`/`brzozowski`/`henshall`/`kuszmaul`/`petersen`).
- `grep -rliE 'STACS\.2008\.1317|0802\.2844|hal-00255817|mishna.*shuffle' targets/`: only this target.
- `tools/novelty_grep.py "mishna" "0802.2844" "STACS.2008.1317"`: `0` hits across `576` files.
- `tools/isitsolved_watch.py query "Mishna"`: `{}`. `query "shuffle"`: unrelated Thorp/shuffle-exchange entries only.

## 3. Citation Graph Checks

- **`OpenCitations` (`OCv2`, `-L`, `HTTP 200`):** `1` citer — `doi:10.46298/dmtcs.2986` (`hal-01197236`, Bodini–Genitrini–Peschanski 2012, *Enumeration and Random Generation of Concurrent Computations*). PDF download failed (`dmtcs.episciences.org` `500`, `hal.science` `000`), **HAL API abstract verified directly** (mean width/size & uniform random generation of concurrent run shuffle trees; does not address Conjecture 3.3).
- **`Semantic Scholar` (`S2`):** `HTTP 404` on `DOI:10.4230/LIPIcs.STACS.2008.1317`, `HTTP 429` on `ARXIV:0802.2844` (stopped immediately — **residual for G3**).
- **`OpenAlex`:** **Deferred** — daily `$0.10` IP budget exhausted until `2026-12-25T04:40Z` (not called).

### Related Author Paper Scanned Clean

- `Marni Mishna` (`arXiv:1102.1779v3`, *From indexed grammars to generating functions*, 2011) — unpacked & `.tex`-scanned clean (`0` mentions of `0802.2844`, `shuffle`, `Fubini`, or `ordered Bell`).

## 4. Mandatory 7 Registries (all `HTTP 200`)

- **`isitsolved.com`:** `0` hits (`Mishna+shuffle`, plus CLI checks above).
- **`lefttosolve.com`:** `0` hits mentioning `mishna` or `shuffle`.
- **`hexagonmath.org`:** `total: 0` for `Mishna shuffle D-finite`.
- **`zenodo.org`:** `total: 840` broad matches (top 5: Talmud/Mishna, card-shuffle FPs).
- **`datacite.org` (`curl -g`):** `total: 0`.
- **`hal` (`api.archives-ouvertes.fr`):** `numFound: 1` (`hal-00255817`, self).
- **`figshare.com` (POST):** `0` hits.

## 5. Exact `arXiv` & Web Queries

- **arXiv API:** `au:mishna` (`36` entries — all titles screened; `1102.1779` scanned above); `au:zabrocki` (`30` entries — only symmetric-function Shuffle Conjecture papers, unrelated); `all:shuffle AND (all:"D-finite" OR all:holonomic) AND all:closure` (`1` entry: `0802.2844v1` itself); `id_list=0802.2844` (`v1`).
- **`search_web` queries (13 targeted queries):**
  - `"0802.2844" OR "STACS.2008.1317" Mishna`
  - `"shuffle closure" "D-finite" OR "holonomic" Mishna OR Flajolet OR Bousquet-Mélou OR Bostan OR Melczer OR Salvy`
  - `"Conjecture 3.3" "Mishna" OR ("shuffle" "D-finite" "Fubini" OR "ordered Bell")`
  - `"Mishna" "Factorizations" OR "Generating functions" "shuffle" "STACS 2008" OR "non-D-finite" OR "not D-finite"`
  - `"Analytic aspects of the shuffle product" "Conjecture 3.3" OR "Fubini" OR "ordered Bell" OR "not D-finite" OR "counterexample"`
  - `"shuffle closure" "regular language" "D-finite" OR "non-D-finite" OR "Fubini" OR "Bell" OR "2 - e^z"`
  - `"Mishna" "Zabrocki" "shuffle" "regular" "D-finite" 2009..2026`
  - `"Analytic Combinatorics" "shuffle" "regular language" "D-finite" OR "Fubini" OR "ordered Bell" OR "quasi-inverse"`
  - `"Bodini" "Genitrini" "Peschanski" "Mishna" "shuffle" "D-finite" OR "Conjecture"`
  - `"Mishna" "Zabrocki" "0802.2844" OR "1317" "not D-finite" OR "Fubini" OR "ordered Bell" OR "Bell numbers"`
  - `"Analytic Combinatorics" "shuffle closure" "ordered Bell" OR "Fubini" OR "non-D-finite" OR "holonomic"`
  - `"Analytic aspects of the shuffle product" "Mishna" "sfu.ca" OR "zabrocki" "yorku.ca"`
  - `"shuffle" "a+" OR "ordered Bell" OR "Fubini" "not D-finite" OR "non-holonomic" "regular language"`

## 6. Disclosed Residuals & Framing Note

1. **`S2` (`404`/`429`)** and **`OpenAlex` (`$0` daily budget until `2026-12-25T04:40Z`)** — **priority G3 re-check** once either resets (only `OCv2=1` + author arXiv + web search were available).
2. **`dmtcs.2986` (`hal-01197236`) PDF:** unreachable (`dmtcs` `500`, `hal.science` `000`); abstract verified unrelated via HAL API.
3. **Framing note (not a collision):** Non-D-finiteness of $\frac{1}{2-e^z}$ (ordered Bell / Fubini numbers) and $e^{e^z-1}$ (Bell numbers; also mentioned in `STACS 2008` p. 563) is classical; the novel content is applying $L = a^+$ to refute Mishna–Zabrocki Conjecture 3.3 directly (which the authors overlooked despite Eq. `(3.6)`).
