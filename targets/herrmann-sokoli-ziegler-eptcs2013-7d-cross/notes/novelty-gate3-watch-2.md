# Gate 3 Independent Novelty Receipt — `herrmann-sokoli-ziegler-eptcs2013-7d-cross`

- **Checker:** `watch-2` (independent of Gate 2; blind to `notes/novelty-g2-*`, `PROOF.md`, `AUDIT.md`)
- **Timestamp (UTC):** `2027-01-02T03:30:52Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W1966302993&include_xpac=true&per-page=200`; 2 single-work lookups at `0` cr), **`oa_rem=646`** (`647 -> 646`). No `search=` or `title_and_abstract.search:` used.
- **Target & Scope:** Section 4 Conclusion, p. 91 — computational complexity of satisfiability of equations over the 7-dimensional (octonionic) cross product (`BP(NP^0_F)`-complete on $\mathbb{P}^6(\mathbb{F})$ for $\mathbb{F} \subseteq \mathbb{R}$, `BP(NP^0_R)`-complete for $\mathrm{XSAT}^0_{\mathbb{R}^7}$, `NP_R`-complete for $\mathrm{XSAT}_{\mathbb{R}^7}$ and $\mathrm{XSAT}_{\mathbb{P}^6(\mathbb{R})}$, circuit-`PIT`-equivalent for `NONTRIV`/`UNITVEC`/`NONEQUIV`). Poonen's rational projective plane question (`[Poon09]`) is background context only and excluded.
- **Artifact Check:** `verify.py` SHA-256 `b3d2550a681aeb4926588a271cf1919bef43c880916002f4bb0626a64e0c3e71` (`19,703` B, matches `TARGET.md` prefix `b3d2550a`).

## 1. Primary Published Source & Verbatim Verification

- **Venue / VoR:** Christian Herrmann, Johanna Sokoli, and Martin Ziegler, *"Satisfiability of cross product terms is complete for real nondeterministic polytime Blum-Shub-Smale machines"*, *MCU 2013*, *EPTCS* **128**, pp. 85–92, `doi:10.4204/EPTCS.128.16` (`arXiv:1309.1270`, published `2013-09-04`).
- **Cached VoR PDF:** `tools/.arxiv_cache/pdf/1309.1270.pdf` (SHA-256 `49d101f11308434ede9c82b7e19cf8d9adcb9505fbcf4814769ff71e00e2d0a8`, `8` pp.).
- **License / Journal Version:** `CC-BY` (Creative Commons Attribution License, PDF p. 1). No later journal version found across OpenAlex, Crossref, S2, HAL, or web searches.
- **Errata / Retraction:** `EPTCS` contents page (`https://cgi.cse.unsw.edu.au/~eptcs/content.cgi?MCU2013`, `HTTP 200`, `162,678` B) lists the paper cleanly at p. 85 with `0` errata/corrigenda/retraction/addendum notices; OpenAlex `is_retracted=False` on `W1966302993` and all `6` citers; Crossref `update-to=None`.
- **Verbatim Quote (PDF p. 7 / EPTCS p. 91, Section 4 Conclusion):** Confirmed verbatim via `swift` `PDFKit`: *"We wonder about the computational complexity of equations over the 7-dimensional cross product."*

## 2. Citation Graph & Full-Text Inspection (`6/6` OpenAlex Citers)

| Index / Query | Status | Hits | Details |
| :--- | :---: | :---: | :--- |
| OA `0`-cr `EPTCS.128.16` & `10.48550/arXiv.1309.1270` | `200` | merged | `W1966302993`, `cbc=6`, `retr=False` (`rem=647`) |
| OA `filter=cites:W1966302993&include_xpac=true&per-page=200` | `200` | `6/6` | Complete citer list below (`rem=646`) |
| Crossref `10.4204/EPTCS.128.16` | `200` | `2` | `is-referenced-by-count=2`, `update-to=None`, `relation={}` |
| OCv2 `doi:10.4204/eptcs.128.16` | `200` | `2` | `1908.09400` and `10.1145/2869073` (`W2346855750`) |
| S2 `DOI:10.4204/EPTCS.128.16` | `200` | `4` | All `4` in OA `6/6` (`2602.24164`, `1908.09400`, `1907.04645`, `10.1145/2869073`) |
| S2 `ARXIV:1309.1270` | `429` | — | Rate-limited (not retried) |
| HAL (`"cross product" "Blum-Shub-Smale"`, `"Sokoli" "Ziegler"`) | `200` | `0` | `0` hits |
| Zenodo (`"cross product terms"` / `"7-dimensional cross product"`) | `200` | `3` | All unrelated (quadratic forms, hydrogenerator, Apery/G2) |

### Citer-by-Citer Screening (All `6` OA Citers)

1. **`W7160771738` — Marcus Schaefer, Jean Cardinal, Tillmann Miltzow, *"The Existential Theory of the Reals as a Complexity Class: A Compendium"*, Springer 2026 (`doi:10.1007/978-3-032-10503-5_5`, `arXiv:2407.18006`):** Fetched via `tools/arxiv_fetch.py pdf 2407.18006` (`126` pp., `409,971` chars via `swift` `PDFKit`). Entry `(L11)` p. 38 lists only 3D Cross-Product Expression Satisfiability as $\exists\mathbb{R}$-complete citing `[HSZ13]`; **`0` hits** on `7-dim`, `seven-dim`, or `octonion`. **CLEAR.**
2. **`W7167786187` — Anuj Dawar & Nihil Shah, *"Complexity of Satisfiability in Kochen-Specker Partial Boolean Algebras"*, *LIPIcs.LICS.2026.37* (`arXiv:2602.24164`):** Downloaded Dagstuhl OA PDF (`947,200` B, `25` pp., `83,239` chars, `sha12=1c785286239a`) and scanned via `swift` `PDFKit`. Reduces from 3D `XSAT(RP^2)` (`[11]`); **`0` hits** on `7-dim`, `seven-dim`, or `octonion`. **CLEAR.**
3. **`W2346855750` — Christian Herrmann & Martin Ziegler, *"Computational Complexity of Quantum Satisfiability"*, *J. ACM* **63**(2), Art. 19 (2016, `doi:10.1145/2869073`):** Fetched earlier preprint `arXiv:1004.1696` via `tools/arxiv_fetch.py pdf 1004.1696` (`65` pp., `196,412` chars via `swift` `PDFKit`): `0` hits on `cross product`, `7-dim`, `octonion` (preprint predates 2013 paper; ACM *JACM* 2016 VoR is paywalled and not bypassed). **CLEAR (preprint only; VoR paywalled).**
4. **`W2969590246` — Jeff Erickson, *"Optimal Curve Straightening is $\exists\mathbb{R}$-Complete"* (`arXiv:1908.09400`, 2019):** Distinct geometric problem (curve straightening).
5. **`W2962411820` — Ivor van der Hoog, Tillmann Miltzow, Martijn van Schaik, *"Smoothed Analysis of Order Types"* (`arXiv:1907.04645`, 2019):** Distinct geometric problem (order types).
6. **`W4313594008` — Ivan Koswara, Gleb Pogudin, Svetlana Selivanova, Martin Ziegler, *"Bit-complexity of classical solutions of linear evolutionary systems of partial differential equations"*, *J. Complexity* (2023, `doi:10.1016/j.jco.2022.101727`):** Distinct topic (PDE bit-complexity; ScienceDirect bronze AM not fetched).

## 3. Broad Non-Citing Literature & Local Watch Checks

- **Web searches (4 queries, 2014–2026):** Checked `"Satisfiability of cross product terms" Herrmann Sokoli Ziegler`, `"7-dimensional cross product" satisfiability / BSS / NP_R / ETR`, `"Johanna Sokoli" OR "Christian Herrmann" cross product / octonion 2014..2026`, and `"cross product" "octonion" ETR`. No later paper classifying the complexity of 7D cross-product equation satisfiability was found.
- **Local Deduplication & Watch Artifacts:** `RESULTS.md` = `0`; sibling read-only `../open-conjectures` = `0`; `watch/` grep returned only `watch/logs/watch-1.md` (prior G2 log entry); `IIS` (`Herrmann`, `Sokoli`, `1309.1270`, `EPTCS.128.16`) = `0/0/0/0`; `eulersolve.org` reachable (`HTTP 200`, `41,050` B).

## 4. Residuals & Unchecked Channels

- **Not bypassed / unavailable:** `tools/.arxiv_cache/abs/1309.1270.html` not cached (`export.arxiv.org` skipped due to prior `HTTP 429`); `S2 ARXIV:1309.1270` returned `HTTP 429` (not retried; `S2 DOI` `200`, `4/4` in OA); *J. ACM* **63**(2) (2016) VoR (`10.1145/2869073`) paywalled (preprint `1004.1696` scanned); ScienceDirect `10.1016/j.jco.2022.101727` (unrelated PDE paper) not fetched; `dblp` Anubis JS PoW skipped; `MathSciNet` paywalled.
- **Overall Assessment:** No prior resolution found in the 2026 $\exists\mathbb{R}$ compendium (`2407.18006`), *LICS 2026* (`2602.24164`), citation graph, or web search. Zero errata/retractions; `verify.py` SHA matches. **`G3_PASS`.**
