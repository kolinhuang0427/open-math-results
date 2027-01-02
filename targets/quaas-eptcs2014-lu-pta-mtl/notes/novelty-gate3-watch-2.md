# Gate 3 Independent Novelty Receipt — `quaas-eptcs2014-lu-pta-mtl`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-g2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T03:18:22Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W1983125523&include_xpac=true&per-page=200`; 2 single-work lookups at `0` cr), **`oa_rem=649`** (`650 -> 649`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Question 2 only (Section 5 Discussion, p. 15, integer parameter valuations $\pi : \mathcal{P} \to \mathbb{N}$ and $\mathbb{N}_{>0}$) — **UNDECIDABLE** for deterministic 1-clock, 1-parameter PTAs without $x = p$ (only $x \ge p, x \le p, x \ge 0, x \le 1$) with $L_\pi(\mathcal{A}) \neq \emptyset$ for all $\pi(p) \in \mathbb{N}$, settling both existential (Section 3, p. 9) and universal (Theorem 4.1, Section 4.4, p. 15) formulations. Question 1-universal is excluded; non-vacuous Question 1-existential for L/U-automata remains open.
- **Artifact Check:** `verify.py` SHA-256 `44cfff4fe8c8200e05a514d89251833d628612482415f6a529f60a237a9f1904` (`48,810` B, matches `TARGET.md`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** Karin Quaas, *"MTL-Model Checking of One-Clock Parametric Timed Automata is Undecidable"*, *SynCoP'14*, *EPTCS* **145**, pp. 5–17, `doi:10.4204/EPTCS.145.3` (`arXiv:1404.0087`, published `2014-03-31`).
- **Cached VoR PDF:** `tools/.arxiv_cache/pdf/1404.0087.pdf` (`146,246` B, `13` pp., SHA-256 `c86bf685b4cab82ed0d79aec633bb51b75d9bf59a4e2febd14753b8d614f87da`).
- **License / Journal Version:** `CC-BY` (Creative Commons Attribution License, PDF p. 1). No later journal version found across OpenAlex, Crossref, S2, HAL, or web searches.
- **Errata / Retraction:** `EPTCS` contents page (`https://cgi.cse.unsw.edu.au/~eptcs/content.cgi?SynCoP2014`, `HTTP 200`, `24,888` B) lists the paper cleanly at p. 5 with `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on `W1983125523` and all `8` citers; Crossref `update-to=None`.
- **Verbatim Quote (PDF p. 11 / EPTCS p. 15, Section 5 Discussion):** Confirmed verbatim via `swift` `PDFKit` (matching `TARGET.md` character-for-character, incl. *"We further remark that the proof does not work if we restrict the parameter valuation to be a function mapping each parameter to a non-negative integer."*).

## 2. Citation Graph & Full-Text Inspection (`8/8` OpenAlex Citers)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `EPTCS.145.3` & `10.48550/arXiv.1404.0087` | `200` | merged | `W1983125523`, `cbc=8`, `retr=False` (`rem=650`) |
| OA `filter=cites:W1983125523&include_xpac=true&per-page=200` | `200` | `8/8` | Complete citer list below (`rem=649`) |
| Crossref `10.4204/EPTCS.145.3` | `200` | `4` | `is-referenced-by-count=4`, `update-to=None`, `relation={}` |
| OCv2 `doi:10.4204/eptcs.145.3` | `200` | `7` | All `7` correspond to OA `8/8` entries |
| S2 `DOI:10.4204/EPTCS.145.3` | `200` | `5` | All `5` in OA `8/8` (`Quaas 2015`, `André 2015/2017`, `ALR 2019/2021`, `ALR 2022`, `Zbrzezny 2022`) |
| S2 `ARXIV:1404.0087` | `200` | `0` | Empty record (`cc=None`) |
| HAL (`"Quaas" "MTL"`, `"parametric timed automata" "MTL"`) | `200` | `0` | `0` hits; `"Quaas" "parametric timed"` returned `1` hit (`Bollig–Quaas–Sangnier`, *LMCS* 2019, flat freeze LTL) |
| Zenodo (`"Quaas" "parametric timed automata"`) | `200` | `157` | Noisy benchmark/IMITATOR datasets (top 5 unrelated to MTL) |

### Citer-by-Citer Screening (All `8` OA Citers)

1. **`W2954656065` — Étienne André, *"What’s decidable about parametric timed automata?"*, *STTT* **21**:203–219 (2019), `doi:10.1007/s10009-017-0467-0` (`arXiv:1907.01721`):** Fetched via `tools/arxiv_fetch.py pdf 1907.01721` (`19` pp., `92,375` chars via `swift` `PDFKit`). **Direct confirmation that Q2 remained open in 2019 (p. 9):** *"Note that the proof of undecidability of [Qua14] requires the parameters to be rational-valued (integer-valued parameters are not sufficient—and this latter case can hence be considered as open)."* **CLEAR.**
2. **`W2296504218` — Étienne André, *FTSCS 2015* (`doi:10.1007/978-3-319-29510-7_3`):** Closed precursor conference version superseded by #1 (*STTT* 2019).
3. **`W2763333357` — Karin Quaas, *"Verification for Timed Automata extended with Unbounded Discrete Data Structures"*, *LMCS* **11(3:20)** (2015):** Diamond OA PDF downloaded (`326,187` B, `sha12=a437c3ae89c1`) and scanned via `swift` `PDFKit`. Cites `[39]` (`Qua14`) as background only; studies timed automata with unbounded discrete data / counter nets. **CLEAR.**
4. **`W3101330757` — Étienne André, Didier Lime, Mathias Ramparison, *"Parametric updates in parametric timed automata"*, *LMCS* **17(2:13)** (2021):** Diamond OA PDF downloaded (`1,584,986` B, `sha12=c08a8cc5f012`) and scanned via `swift` `PDFKit`. Cites `Qua14` in introduction only; studies parametric updates. **CLEAR.**
5. **`W2938913988` — André–Lime–Ramparison (2019 chapter, `doi:10.1007/978-3-030-21759-4_3`):** Conference precursor superseded by #4 (*LMCS* 2021).
6. **`W3016701145` — Étienne André, Didier Lime, Olivier Roux, *"Reachability and liveness in parametric timed automata"*, *LMCS* **18(1:31)** (2022):** Diamond OA PDF downloaded (`559,609` B, `sha12=0ac6a336a616`) and scanned via `swift` `PDFKit`. Cites `Qua14` in §1.1.1 background only; studies reachability/liveness in PTAs and L/U-PTAs. **CLEAR.**
7. **`W4311669624` — Agnieszka M. Zbrzezny & Andrzej Zbrzezny, *"Bounded Model Checking for Metric Temporal Logic Properties of Timed Automata with Digital Clocks"*, *Sensors* **22**(23):9552 (2022):** OA PDF downloaded (`889,180` B, `26` pp., `75,359` chars, `sha12=aa3768379883`) and scanned via `swift` `PDFKit`. Studies non-parametric discrete/digital-clock timed automata SAT-BMC only. **CLEAR.**
8. **`W7149655993` — Mathias Ramparison, *"On the theory and practice of updatable parametric timed automata"*, PhD thesis (`tel-03212631`, 2019):** Returned `12,538` B non-PDF HTML wrapper (not bypassed); thesis focuses on updatable PTAs, and joint journal follow-up #4 (*LMCS* 2021) was scanned in full.

## 3. Broad Non-Citing Literature & Local Watch Checks

- **Web searches (6 queries, 2014–2026):** Checked Quaas SynCoP'14 journal versions/follow-ups, `"parametric timed automata" "MTL" "integer" parameters undecidable`, André *STTT* 2019 survey discussions, `"one-clock" "parametric timed" "integer" "MTL"`, and Karin Quaas's `2014–2026` publications across *LMCS*, *FMSD*, *TCS*, *JCSS*, *LICS*, *CONCUR*, *RP*, *FORMATS*. No post-2014 paper resolving integer-parameter MTL model checking for deterministic 1-clock, 1-parameter PTAs was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` has `1` unrelated `Quaas` hit (`carapelle-1306.0814` & `feng-lmcs2017-docm-mtl-tptl1-mc`); sibling read-only `../open-conjectures` = `0`; `watch/` grep returned only prior log/quota references (`watch/logs/watch-1.md`, `watch/logs/watch-3.md`, `watch/quota.txt`); `IIS` (`Quaas`, `1404.0087`, `EPTCS.145.3`) = `0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B).

## 4. Residuals & Unchecked Channels

- **Not bypassed / unavailable:** `tools/.arxiv_cache/abs/1404.0087.html` is not cached (`export.arxiv.org` skipped due to prior `HTTP 429`); `tel-03212631` (Ramparison 2019 PhD thesis) returned a `12,538` B non-PDF HTML wrapper; `W2296504218` (*FTSCS 2015*) is closed (superseded by *STTT* 2019 `1907.01721`, read in full); `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No prior resolution found; Étienne André's *STTT* 2019 survey (p. 9) explicitly confirms integer-parameter 1-clock PTA MTL model checking was still open 5 years after `SynCoP'14`. Zero errata/retractions; `verify.py` SHA matches. **`G3_PASS`.**
