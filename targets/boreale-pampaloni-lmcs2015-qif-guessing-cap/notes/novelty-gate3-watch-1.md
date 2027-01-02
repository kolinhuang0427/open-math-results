# Gate 3 Novelty & Pre-Promotion Check — `boreale-pampaloni-lmcs2015-qif-guessing-cap`

- **Verdict:** **`G3_PASS`**
- **Checked (UTC):** `2027-01-02T01:48:07Z`
- **OpenAlex credits:** `oa_cr=2` billed (`filter=cites:W1589478560&include_xpac=true&per-page=200` for merged *LMCS* + `arXiv:1507.05766` + `filter=cites:W2963239916&include_xpac=true&per-page=200` for *FORTE 2014*), `3` free single-DOI lookups (`W1589478560` ×2, `W2963239916`), live **`x-ratelimit-remaining: 674`**.
- **Blindness & hygiene:** Independent check against primary VoR, citation graphs, OA PDFs, arXiv API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `COUNTEREXAMPLE.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Primary VoR & Target Artifact Verification

- **VoR PDF:** `https://lmcs.episciences.org/1606/pdf` (`HTTP 200`, `425,147` B, `31` pp., `85,368` chars). SHA-256 `11da20731ef2f7cbe5576687db9e5450408dd91aeb00c161d8ade16107a36dd4` (exact match to `TARGET.md`).
- **Authors & venue:** Michele Boreale (Università di Firenze, DiSIA) and Francesca Pampaloni (Independent researcher, Italy), *Logical Methods in Computer Science* **11**(4:5):1–31, submitted `2014-12-09`, published `2015-11-10` (exact match).
- **License:** Visually verified PDF p. `31` footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`). Crossref lists the arXiv non-exclusive distribution license for `am`/`vor`/`tdm`.
- **Errata & verbatim quote:** *LMCS* landing HTML `HTTP 200` has `0` matches for `errat`/`corrig`/`retract`/`withdraw`; OpenAlex `is_retracted: False`. Visual inspection of PDF p. `16` (Section 5) confirms verbatim: *"Concerning capacity, we do not have a general formula for the maximizing distribution. In what follows, we limit our discussion to two important cases for $U(\cdot)$, Shannon entropy and error entropy. In both cases, capacity only depends on the number $K$ of indistinguishability classes. For guessing entropy, we conjecture that $C(\mathcal{S}) = \frac{K-1}{2}$, but at the moment a proof of this fact escapes us."*
- **`verify.py` SHA-256:** `210e92ab711201ed5d6babed3a379669c061e6e76d089abfa17dc5ee0e71f772` (`sha8=210e92ab`, unchanged).

## 2. Citation Graphs, OA PDFs, arXiv, Web & Local Dedup

- **OpenAlex (`oa_rem=674`):**
  - `W1589478560` (merges *LMCS* `10.2168/LMCS-11(4:5)2015` and `10.48550/arXiv.1507.05766`): `cited_by_count=23`, `23/23` returned (`0` delta).
  - `W2963239916` (earlier conference version *FORTE 2014*, `10.1007/978-3-662-43613-4_11`): `cited_by_count=16`, `16/16` returned.
- **Semantic Scholar (`S2`):** `HTTP 200`, `35/35` citations (superset of `OA` including `2025/2026` Boreale probabilistic-programming papers and `arXiv` preprints `2606.09931`, `2610.37055`, `2611.31122`, `2612.38844`).
- **Crossref (`10.2168/LMCS-11(4:5)2015`):** `HTTP 200`, `is-referenced-by-count=7`. **DataCite & OpenCitations `OCv2`:** `HTTP 404`.
- **Full-text OA PDF scans (`5` PDFs, `224` pp., `568,049` chars, `0` collisions):**
  1. **Francesca Pampaloni (2014) PhD thesis** (*Quantitative models of information flow: tuning the power of the adversary*, IMT Lucca, `iris.imtlucca.it`, `144` pp., `251,515` chars): Theorem `6.3.9` proves $C(\mathcal{S}) = \log K$ ($U=H$) and $1 - 1/K$ ($U=E$) only; `0` guessing-entropy capacity proof or refutation.
  2. **Alvim et al., *CSF 2016*** (*Axioms for Information Leakage*, `hal-01330414`, `17` pp., `87,015` chars): `0` capacity/counterexample hits.
  3. **Boldyreva–Grubbs–Wilson, *PoPETs 2024*** (`popets-2024-0127.pdf`, `22` pp., `132,891` chars): searchable encryption leakage, `0` capacity hits.
  4. **Antoninko (2026)** (`zenodo.25582462/files/adaptivity.pdf`, *The Value of Adaptivity Beyond First Distinguishability*, `18` pp., `53,473` chars): binary-probe adaptivity ratios, `0` guessing hits.
  5. **Zenodo `25704492` (2026)** (*What No Observer Can Decide*, `23` pp., `43,199` chars): `0` guessing/capacity hits.
- **arXiv (`tools/arxiv_fetch.py`, `3` queries + `13` abstract fetches, all `RC=0`):** `2` (`"guessing entropy"` + `"capacity"`: `1112.4237v1`, `1004.0062v1`, pre-2015 Yasuoka–Terauchi), `0` (`au:Boreale` + `"guessing"`), `0` (`"adaptive secrecy capacity"` / `"guessing capacity"`). All `12` citing abstracts checked (`2612.38844`, `2611.31122`, `2610.37055`, `2606.09931`, `1803.10042`, `1905.04332`, `2012.12060`, `2607.01856`, `2603.22463`, `1802.10465`, `1801.08090`, `1705.05030`) — `0` collisions.
- **HAL:** `HTTP 200`, `1` self (*FORTE 2014*, `hal-01398015`). **Zenodo:** `113,673` noisy generic hits.
- **Web (`8` queries, `2015–2027`):** Checked *The Science of Quantitative Information Flow* (Springer 2020), Tamashiro 2026 Figshare (*When Adaptivity Counts: Hit-Count Inspection with Information-Only Queries*), *Entropy* 2018 / *TOPS* 2022, *IJAR* 2016, *TCS* 2019, *CSF* 2016/2019, and `ora-dpaad0jvd` (2018) — `0` resolutions surfaced.
- **Local & watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (`yasuoka-1207.0871-qif-se-const-pp` is a distinct QIF complexity target).

## 3. Disclosed Residuals

- `tuprints.ulb.tu-darmstadt.de/6258/1/PhDthesis_Huy.pdf` (Do 2017 PhD thesis, *Detection and Exploitation of Information Flow Leaks*) is gated by Anubis JS PoW (not bypassed).
- `zenodo.org/api/records/22098944` (Tamashiro 2026, *When Adaptivity Counts*) returned `HTTP 429` (not retried; checked via web summary — hit-count inspection queries).
- `qmro.qmul.ac.uk` bitstreams for Khouzani–Malacaria *CSF 2016* (`12477`, HTML) and *CSF 2017* (`24948`, `HTTP 404`) did not yield PDFs.
- `10.5287/ora-dpaad0jvd` (2018 Oxford thesis, *Quantifying information flow*) checked via metadata/web only; `2025/2026` Boreale probabilistic-program papers (`VMCAI`/`ICTCS`/`JLAMP`) are unrelated by title/abstract.
- Paywalled / closed VoRs not read in full: *IJAR 2016* (Boreale–Corradi), *TCS 2015/2019*, *CSF 2017/2019*, *JCS 2020*, *EuroS&P 2019*, *GLOBECOM 2023*, *The Science of Quantitative Information Flow* (Springer 2020), and `HAL`/`IEEE` `CSF` copies.
- DataCite & OpenCitations `OCv2` returned `HTTP 404`; DBLP skipped (Anubis JS PoW); Zenodo broad query noisy (`113,673` total).
