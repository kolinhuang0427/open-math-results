# Gate 3 Independent Novelty & Preemption Receipt — `brutsch-thomas-eptcs2016-baire-games`

- **Checker:** `watch-3` (independent Gate 3; `watch-2` ran Gate 2)
- **UTC timestamp:** `2027-01-02T04:21:55Z`
- **Verdict:** **`G3_PASS`**
- **OpenAlex credits used / remaining:** `oa_cr=2` (`1` credit for `W2501866676` *EPTCS* 220.2 citers, `1` credit for `W3214747365` *FI* 2022 citers; `4` single-work DOI/ID lookups unbilled), `oa_rem=621`
- **Target artifacts checked:** `TARGET.md` (`50955822`), `PROOF.md` (`dbdb581a`), `verify.py` (`144f950b`, full `144f950b94119892f12d3a345745f51d9071651bf150ad9e161e69648af710c2`, `__pycache__=0`)
- **Scope checked:** Open Items 1 and 2 of Brütsch & Thomas, *Playing Games in the Baire Space*, *Cassting'16/SynCoP'16*, *EPTCS* **220**, pp. 13–25 (`doi:10.4204/EPTCS.220.2`, `arXiv:1608.00653v1`, `CC-BY` on p. 1): direct MSO-free `2EXPSPACE` winner decision procedure (via unary one-counter parity games + Serre 2006), `3EXPTIME` MSO-free pushdown winning strategy (via Walukiewicz 2001), and self-contained polynomial CRT TQBF `PSPACE`-hardness lower bound. Pure $\mathbb{N}$-memory transducer extraction and the `PSPACE`-hard vs. `2EXPSPACE` gap remain open.

## 1. Journal Version & Author PhD Thesis Checks

- **Extended journal version:** B. Brütsch & W. Thomas, *"Solving Infinite Games in the Baire Space"*, *Fundamenta Informaticae* **186**(1–4), pp. 63–88, 2022 (`doi:10.3233/FI-222119`, `doi:10.46298/fi.8743`, `arXiv:2111.10881v4`, `26` pp., `83,426` chars, SHA-256 prefix `9a275ab44f97`). Full-text scan confirms it explicitly states *"in the present paper we do not enter questions of complexity"* and *"completely qualitative; we did not enter considerations on complexity. ... Thus a natural question is how to avoid the use of MSO-logic (even in the specification of games and in transducers) to obtain reasonable complexity bounds"* (Open Problem 1). It also explicitly notes the gap in *EPTCS* **220**'s reachability-to-parity reduction.
- **Brütsch 2018/2020 RWTH Aachen PhD thesis:** *Strategien in unendlichen Spielen: Strukturierte reaktive Programme und Transduktoren über unendlichen Alphabeten* (`doi:10.18154/RWTH-2020-03492`, `OA W6906491344`, record `785809`). Full `2,676`-char OpenAlex abstract reconstructed: covers the two variants (structured reactive programs + $(\Sigma^*)^\omega$ synthesis via deterministic $\mathbb{N}$-memory parity automata and transducers) qualitatively, with `0` mention of `2EXPSPACE`, `3EXPTIME`, `PSPACE`-hardness, one-counter parity games, Serre (2006), or Walukiewicz (2001). *(Thesis PDF is JS-challenge gated — not bypassed; disclosed as residual.)*
- **Conference VoR:** `arXiv:1608.00653v1` (`13` pp., `43,271` chars, SHA-256 prefix `d9eab0365470`), landing HTML (`200`, `40,736` B) shows `v1` only and `0` errata/corrigenda.

## 2. Citation & Index Coverage

| Source | Identifier | Result |
| --- | --- | --- |
| OpenAlex (*EPTCS* 220.2) | `W2501866676` | `cited_by_count=7`, `7/7` retrieved (`1` credit) |
| OpenAlex (*FI* 2022) | `W3214747365` | `cited_by_count=3`, `3/3` retrieved (`1` credit) |
| OpenCitations v2 (*EPTCS* 220.2) | `doi:10.4204/EPTCS.220.2` | `6` citations (`arXiv:2111.10881`, `FI-222119`, `LATA 2017`, `FOSSACS 2020`, `ATVA 2018`, `FMSD 2023` — subset of OA) |
| Semantic Scholar (*EPTCS* 220.2) | `DOI:10.4204/EPTCS.220.2` | `5/5` (exact subset of OA) |
| Semantic Scholar (`2111.10881`) / CrossRef (`EPTCS.220.2`) | `ARXIV:2111.10881` / `10.4204/EPTCS.220.2` | `HTTP 429` / `HTTP 429` (residuals; not retried) |
| HAL / Zenodo | `"Brutsch" "Baire"` / `1608.00653` / `2111.10881` | `4` unrelated / `196` noisy (top 5 unrelated) |
| arXiv API (`tools/arxiv_fetch.py`) | `all:"Baire" AND all:"games" AND (Thomas OR Brütsch)` | `2` total (`2111.10881v4` journal version) |
| Local `novelty_grep.py` / `isitsolved_watch.py` | `1608.00653`, `2111.10881`, `EPTCS.220`, `Baire game` | `0` target hits (`1` citation-state JSON line) / `0` hits |
| HexagonMath | API check | `200`, `4,214` B (no match) |
| `search_web` | `4` queries (Brütsch–Thomas, `RWTH-2020-03492`, Baire games complexity, `LATA 2017`) | `0` preemptions surfaced |

*Note on duplicate OA records:* `W3022817002` (`arXiv:1910.14294`) is the preprint of `W2982409668` (*FOSSACS 2020*); `W3214747365` (*FI* 2022) appears in `W2501866676`'s citers and was queried directly for its own 3 forward citers.

## 3. Full-Text OA PDF Scans (macOS `swift` `PDFKit`)

All 9 PDFs below were extracted with `scratch/facchini_g3/extract_pdf` (`611` total pages, `1732424` total chars) and scanned for `Baire`, `Brütsch`, `1608.00653`, `2111.10881`, `EPTCS 220`, `FI-222119`, `N-memory`, `one-counter parity`, `2EXPSPACE`, `3EXPTIME`, `Serre`, `Walukiewicz`, `TQBF`, and `Chinese Remainder`.

| Document | SHA-256 (12) | Bytes | Pages | Chars | Result |
| --- | --- | --- | --- | --- | --- |
| EPTCS 220.2 VoR (`arXiv:1608.00653v1`) | `d9eab0365470` | `139857` | `13` | `43271` | target VoR (`v1` only, `CC-BY`, 0 errata) |
| Brütsch & Thomas, *FI* 186(1–4):63–88, 2022 (`arXiv:2111.10881v4`) | `9a275ab44f97` | `276870` | `26` | `83426` | journal version: leaves MSO-free & complexity open (Open Prob. 1) |
| Drucker & Rabinovich, *LMCS* 22(4:28), 2026 (`lmcs.episciences.org/20442/pdf`) | `d3e6d5efc814` | `612308` | `41` | `113557` | clean (generalizes Walukiewicz qualitatively, no complexity analysis) |
| Kuperberg, Niwiński, Parys & Skrzypczak, *STACS 2026* (`LIPIcs.STACS.2026.63`) | `02b48047b457` | `894948` | `22` | `76183` | clean (bib ref `[9]` to *FI* 2022 only) |
| Vandenhove, PhD thesis, 2023 (`tel-04095220`) | `b4a7bfe396f8` | `3744732` | `269` | `683030` | clean (bib ref `[BT22]` only) |
| Lehaut, PhD thesis, 2020 (`tel-03987575v1`) | `5986875f9734` | `2444305` | `130` | `349257` | clean (bib ref `[BT16]` only) |
| Bollig, Lehaut & Sznajder, *FMSD* 2023 (`10.1007/s10703-023-00431-0`) | `7afdcb0cc694` | `876315` | `38` | `109898` | clean (intro quote + ref `[14]` to *EPTCS* 220) |
| Bérard, Bollig, Lehaut & Sznajder, *FOSSACS 2020* (`arXiv:1910.14294`) | `3d6a4460498a` | `2896943` | `38` | `192220` | clean (related-work cite `[8]` only) |
| Bollig, Lehaut & Sznajder, *ATVA 2018* (`hal-01849206v1`) | `3ceb3a852111` | `631349` | `34` | `81582` | clean (bib ref `[11]` only) |

## 4. Residuals & Honest Caveats

- **Brütsch 2018/2020 RWTH Aachen PhD thesis (`doi:10.18154/RWTH-2020-03492`):** PDF is JS-challenge gated (not bypassed); full `2,676`-char OpenAlex abstract checked (`0` complexity/MSO-free claims; *FI* 2022, published 2–4 years later, still explicitly leaves MSO-free construction and complexity open).
- **Brütsch, Landwehr & Thomas (*LATA 2017*, `doi:10.1007/978-3-319-53733-7_6`, `W2588374747`):** Paywalled Springer chapter (`oa=None`); checked via `search_web` summary (models/closure/non-emptiness of $\mathbb{N}$-memory automata over $\mathbb{N}$, qualitative game decidability, no `2EXPSPACE`/`3EXPTIME`/`PSPACE`-hardness complexity bound surfaced).
- `CR_eptcs` and `S2_ax21` returned `HTTP 429` (not retried); covered by `OA` (`7/7` + `3/3`), `OCv2_eptcs` (`6`), and `S2_eptcs` (`5/5`).
- No paper, thesis, erratum, or repository found in this check gives a direct MSO-free `2EXPSPACE` winner decision procedure, `3EXPTIME` pushdown strategy extraction, or `PSPACE`-hardness lower bound for *EPTCS* **220** deterministic $\mathbb{N}$-memory parity games in the Baire space.
