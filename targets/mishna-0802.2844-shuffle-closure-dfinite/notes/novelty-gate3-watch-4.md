# Gate 3 Novelty Check — `targets/mishna-0802.2844-shuffle-closure-dfinite/`

- **Watcher:** `watch-4` (strictly independent: author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-1`, prescreen `scout-4`, Pass-2 blind Pro `PASS` by `audit-3`; `watch-1` excluded from Gate 3)
- **UTC timestamp:** `2026-12-25T12:09:19Z`
- **Target:** Marni Mishna and Mike Zabrocki, *"Analytic Aspects of the Shuffle Product"*, *STACS 2008*, *LIPIcs* **1**:561–572 (Feb. 2008), `doi:10.4230/LIPIcs.STACS.2008.1317`, `arXiv:0802.2844v1`, `hal-00255817`, `CC-BY-ND 3.0`, §3.4 **Conjecture 3.3** (VoR p. 571): disproof via $L = a^+$ ($\widehat{L^{\mathbin{\sqcup\!\!\!\sqcup}}}(z) = \frac{1}{2 - e^z} - R_{n_0}(z)$, Fubini / ordered Bell numbers, non-D-finite for $n_0 \in \{0,1,2\}$; disjoint-alphabet shuffle per Eq. (3.6), NOT duplicate-free set-theoretic shuffle closure).
- **Verdict:** **PASS** — 0 prior refutations of Mishna–Zabrocki Conjecture 3.3 found; **closed Gate 2's `OpenAlex` gap** (`W1674457647`, **`9/9`** citers — `OCv2` only had `1`!) and **closed Gate 2's `dmtcs.2986` PDF residual** (`dmtcs.episciences.org/2986/pdf`), **`PDFKit`-scanned 5 OA citers (96 pages / 241,605 chars)** all clean, and cleared `novelty_grep`, `isitsolved`, `lefttosolve`, `mathdiscoveries.org/sitemap.xml`, `HexagonMath`, `Palomar`, `Zenodo`, `DataCite`, `HAL`, `Figshare`, `GitHub`, `arXiv API`, and 6 `search_web` queries.

## 1. Internal Watchlist & Mandatory Registries
- **`tools/novelty_grep.py`** (`"0802.2844" "STACS.2008.1317" "Mishna" "Zabrocki" "shuffle closure" "ordered Bell" "Fubini" "2 - e^z" "hal-00255817"`): `76` truncated lines across `33/687` files — sampled hits are unrelated (Fubini–Study metrics, Fubini-number periods `Provvedi`, `HX 2612.07491` hesitating walks).
- **`tools/isitsolved_watch.py`:** `0802.2844`, `STACS.2008.1317`, `Mishna`, `Zabrocki`, `Analytic Aspects of the Shuffle` all `{}`; `shuffle closure` (`2` unrelated), `Fubini` (`17` unrelated), `D-finite` (`1,018` unrelated OEIS/Mathar hits).
- **`lefttosolve.com`:** `0802.2844` (`200`, `total=21`, `rel=[]`), `Mishna` (`200`, `0`), `shuffle+closure` (`200`, `total=1165`, top hits unrelated shuffle-exchange/squares/codes).
- **`mathdiscoveries.org/sitemap.xml`:** `200` (`51,528` B, `532` URLs), **`0` hits**.
- **`hexagonmath.org/api/v1/works`:** `200` on all 4 queries (`0802.2844`, `Mishna Zabrocki`, `shuffle closure D-finite`, `ordered Bell shuffle`) — all `0`.
- **`data.palomar-registry.org/api/v1/results`:** `200` on all 5 queries (`0802.2844`, `Mishna`, `Zabrocki`, `shuffle closure`, `STACS.2008.1317`) — all `0`.
- **`zenodo.org/api/records`:** `200` on all 4 queries (`"0802.2844"`, `"STACS.2008.1317"`, `"shuffle closure" AND "D-finite"`, `Mishna AND Zabrocki`) — all `0`.
- **`api.datacite.org/dois`:** `200` — `"0802.2844"` (`0`), `"STACS.2008.1317"` (`0`), `"shuffle closure" AND "D-finite"` (`2`: both self), `Mishna AND Zabrocki` (`2`: both self).
- **`api.archives-ouvertes.fr/search/`** (`fl=halId_s,title_s,producedDateY_i`): `200` on all 3 queries — `1` hit each (`hal-00255817`, self).
- **`api.figshare.com/v2/articles/search`:** `200` — `0802.2844` (`9` unrelated hits), `Mishna Zabrocki shuffle` (`0`), `shuffle closure D-finite` (`0`).
- **GitHub (`api.github.com/search/`):** `200` on all 5 queries — repos (`0802.2844`, `shuffle+closure+D-finite`) `0`/`0`; issues (`0802.2844`, `Mishna+Zabrocki`, `STACS.2008.1317`) `0`/`0`/`0`.
- **arXiv API:** `200` — `id_list=0802.2844` still **`0802.2844v1`** (no `v2`); `"shuffle closure" AND "D-finite"` (`1`: `0802.2844v1` self); `"ordered Bell" AND "shuffle"` (`0`).

## 2. Citation Graphs & Closed Gate 2 Gaps
- **OpenAlex (closed Gate 2 `$0` skip — 100% coverage):** `W1674457647` (`10.4230/lipics.stacs.2008.1317`, `cited_by_count=9`): **`9/9` citers fetched** (`oa_title` follow-up hit `429`, stopped immediately):
  1. `10.37236/3977` (2016, *EJC* — scanned clean below)
  2. `10.4230/lipics.fsttcs.2013.425` (2013 — scanned clean below)
  3. `10.1016/j.tcs.2016.07.022` (Castiglione & Massazza, *TCS* 658:74–84, 2017, *On a class of languages with holonomic generating functions* — RCM languages with holonomic GFs; SSL error on Italian handles, disclosed below)
  4. `hal-00548898` (2010, *Boltzmann generation for regular languages with shuffle* — Anubis HAL, precursor to `dmtcs.2989`)
  5. `10.46298/dmtcs.2989` (2012, *Biased Boltzmann samplers...* — scanned clean below)
  6. `10.46298/dmtcs.2986` (2012, *Enumeration and Random Generation of Concurrent Computations* — **closed Gate 2 PDF residual**, scanned clean below)
  7. `10.1007/978-3-319-14974-5_21` (`hal-01215886`, 2015, *Associativity for Binary Parallel Processes* — Anubis HAL, precursor to `10.37236/3977`)
  8. `arXiv:2302.01834` (2023, *Coinductive guide to inductive transformer heads* — scanned clean below)
  9. `hal-00641078` (2010, *Boltzmann Sampling for Regular Languages with Shuffle* — Anubis HAL, precursor to `dmtcs.2989`)
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.STACS.2008.1317` `404`; `ARXIV:0802.2844` `429` (stopped immediately).
- **OpenCitations v2:** `STACS.2008.1317` `1` (unchanged); `arXiv.0802.2844` `0`.

## 3. `PDFKit` Full-Text Scans (5 OA Citers, 96 pages, 241,605 chars)
Regex: `(conjecture 3\.3|0802\.2844|mishna|zabrocki|fubini|ordered bell|2\s*-\s*e\^?z|not d-finite|non-d-finite|not holonomic|non-holonomic|shuffle closure|a\+)`

| File / Source | Pages | Chars | Result |
|---|---:|---:|---|
| `eljc_v23i1p11.pdf` (`10.37236/3977`, *EJC* 2016) | 39 | 86,863 | Clean (bib cite `[MZ08]` only) |
| `fsttcs_2013_425.pdf` (`LIPIcs.FSTTCS.2013.425`) | 12 | 37,778 | Clean (passing cite `[12]` only; `A+` = choice process trees) |
| `dmtcs_2989.pdf` (`10.46298/dmtcs.2989`, 2012) | 16 | 46,006 | Clean (bib cite `[MZ08]` only; `A+B` = union) |
| `dmtcs_2986.pdf` (`10.46298/dmtcs.2986`, 2012 — closes G2 residual) | 14 | 35,061 | Clean (bib cite `[MZ08]` only) |
| `arxiv_2302.01834.pdf` (2023) | 15 | 35,897 | Clean (passing differential-equation ref + bib cite only) |

*(Note: harmless `CoreGraphics PDF has logged an error` emitted on `dmtcs_2989.pdf`; full `46,006` chars extracted.)*

## 4. Web Searches (6 `search_web` queries)
- Covered `Mishna Zabrocki` (`shuffle closure`, `0802.2844`, `Conjecture 3.3`), `shuffle closure` `D-finite` (`regular language`, `ordered Bell`, `Fubini`, `2 - e^z`), `Bodini–Genitrini–Peschanski`, `A000670` + `shuffle`, `Castiglione & Massazza` (*TCS* 658:74–84, 2017), and `dmtcs.2986` OA location. **0 prior refutations found.**

## 5. Disclosed Residuals
1. **Unread / SSL-error / Anubis-gated citers (none bypassed):**
   - `Castiglione & Massazza` (`10.1016/j.tcs.2016.07.022`, *TCS* 658:74–84, 2017, *On a class of languages with holonomic generating functions*): Elsevier bronze/paywalled; Italian institutional handles `hdl.handle.net/11383/2059355` and `10447/254435` returned `SSL CERTIFICATE_VERIFY_FAILED` (topic verified via abstract/summary as RCM languages with holonomic GFs, orthogonal to refuting Conj. 3.3).
   - `hal.science` Anubis-gated 2010/2015 precursors (`hal-00548898`, `hal-00641078`, `hal-01215886`; journal follow-ups `dmtcs.2989` and `10.37236/3977` scanned clean above).
2. **Rate limits / tails:** `S2` (`404`/`429`), `OA` title search (`429`; DOI `9/9` closed), `LTS` tail (`1165`), `DBLP`/`ECCC` PoW (not bypassed).
3. **Scope note:** Disjoint-alphabet shuffle closure per *STACS 2008* Eq. (3.6) only (not duplicate-free set-theoretic shuffle closure, and not §4 CFL question).
