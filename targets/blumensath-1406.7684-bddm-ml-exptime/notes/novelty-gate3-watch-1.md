# Gate 3 Novelty Audit — `blumensath-1406.7684-bddm-ml-exptime` (`watch-1`)

- **UTC timestamp:** `2026-12-25T11:52:26Z`
- **Reviewer:** `watch-1` (strictly independent of author `scout-4`, Gate 1 `check-2`, Gate 2 `watch-2`, and Pro auditor `audit-4`; `watch-2` excluded)
- **Primary source:** Achim Blumensath, Martin Otto, and Mark Weyer, *"Decidability Results for the Boundedness Problem"*, *LMCS* **10**(3:2):1–43 (Aug. 15, 2014; `doi:10.2168/LMCS-10(3:2)2014`, `https://lmcs.episciences.org/1225/pdf`, `arXiv:1406.7684v3`), §2 Def. 2.1 p. 5 & §12 Thm. 12.4 p. 42; companion *ICALP 2009* (`doi:10.1007/978-3-642-02930-1_6`).
- **Verdict:** **`PASS`** (0 prior `EXPTIME`-hardness proofs for $\mathrm{BDD}^1(\mathrm{ML})$ found; **closed Gate 2 `OA filter=cites:` gap across all 5 works = `109` unique citers, directly read Martin Otto's STACS 1999 PostScript `mllmu.ps`, and `PDFKit`-scanned 11 NEW OA PDFs = `341` pp. / `1.20M` chars clean**)

## 1. Citation Graph Closure (`OA` / `S2` / `OCv2`)

- **OpenAlex `filter=cites:` (HTTP `200`, closed Gate 2 `429` gap):**
  - `LMCS 2014` (`W2140885135`): `cited_by_count=22`, `filter=cites:` **`21/21`** fetched (= `S2 21/21`).
  - `ICALP 2009` (`W1517695114`, `10.1007/978-3-642-02930-1_6`): `cited_by_count=8`, **`8/8`** fetched.
  - `Otto 1999` (`W1549866473`, `10.1007/3-540-49116-3_50`): `cited_by_count=39`, **`38/38`** fetched.
  - `BtCCVB 2015` (`W1566071135`, `10.1109/lics.2015.36`): `cited_by_count=49`, **`42/42`** fetched.
  - `BBVB 2016` (`W2530320023`, `10.1145/2933575.2933592`): `cited_by_count=35`, **`29/29`** fetched.
  - **Union:** **`109` unique citing works** — all titles and OA abstracts inspected (`0` hits for `BDD^1(ML)` / `monadic boundedness` / `modal boundedness`).
- **Semantic Scholar:** `DOI:10.2168/LMCS-10(3:2)2014` → HTTP `200`, **`21/21`**.
- **OpenCitations v2 (HTTP `200`):** `LMCS'14` `9`, `ICALP'09` `5`, `Otto'99` `20`, `BtCCVB'15` `16`, `BBVB'16` `12` (unchanged).

## 2. Primary Source & Full-Text `PDFKit` Scans

- **Closed Gate 2 `Otto 1999` (`STACS 1999`, `10.1007/3-540-49116-3_50`):** Fetched author's public PostScript **`https://www.logic.rwth-aachen.de/pub/otto/mllmu.ps`** (339 KB, `32,247` extracted chars). Confirmed verbatim: *"This proves the Exptime bound in the main theorem. This bound is essentially optimal, since there is a straightforward reduction of $L_\mu$-..."* — zero `BDD^1(ML)` lower bound (`0` hits for `bounded`, `lower bound`).
- **11 NEW OA PDFs (`341` pp., `1,199,879` chars, space-normalized `PDFKit` scan; all `0` hits for `bdd1(ml)`, `bdd^1(ml)`, `bdd(ml)`, `monadicboundedness`, `1406.7684`, `boundednessofml/forml/formodal`):**
  - `jk26_lmcs` (`lmcs.episciences.org/18976/pdf`, 38 pp., 128,886 chars — published *LMCS* **22**(3:6) 2026 VoR of `2509.24583`; `bdd_word=5`, cites `BOW14` only as background).
  - `agr25_icdt` (`LIPIcs.ICDT.2025.31`, 19 pp., 66,430 chars — `bdd_word=19`, linear monadic Datalog w/ LTL operators, `PSpace`-hard).
  - `ffn26_lics` (`LIPIcs.LICS.2026.43`, 29 pp., 90,187 chars — `bdd_word=0`).
  - `bk25_kr` (`kr2025-0009`, 11 pp., 59,543 chars — `bdd_word=0`).
  - `tcc25_lmcs` (`lmcs.episciences.org/16436/pdf`, 23 pp., 71,230 chars — `bdd_word=0`).
  - `flo25_lmcs` (`lmcs.episciences.org/15535/pdf`, 53 pp., 173,331 chars — `bdd_word=0`).
  - `ffp23_arxiv` (`arXiv:2304.10381`, 35 pp., 123,693 chars — `bdd_word=0`).
  - `bbvb19_lmcs` (`lmcs.episciences.org/5753/pdf`, 53 pp., 167,106 chars — `bdd_word=2`, bib only).
  - `bfr19_icalp` (`LIPIcs.ICALP.2019.104`, 15 pp., 52,505 chars — `bdd_word=74`, UC2RPQ boundedness).
  - `fkl19_lmcs` (`lmcs.episciences.org/5502/pdf`, 46 pp., 154,586 chars — `bdd_word=1`, bib only).
  - `bco12_arxiv` (`arXiv:1203.0077`, 19 pp., 112,382 chars — `bdd_word=31`, GN-Datalog boundedness §8).
  - *(Supplements Gate 2's 12 already-scanned OA PDFs/`.tex` files incl. `BBVB'16`, `BBVB'17`, `STACS'25`, `2108.00433`, `2504.20491`, `2508.12805`, `2612.14839`, `1904.00850`, `MFCS'21.24`, `PODS'18`.)*

## 3. Mandatory Registries, `arXiv`, `GitHub` & `search_web`

- **Local `tools/novelty_grep.py`:** `1406.7684`, `"LMCS-10(3:2)"`, `"Blumensath"`, `"monadic boundedness"`, `"BDD^1"`, `"Weyer"` → `4` unrelated lines across `2/687` files.
- **`mathdiscoveries.org/sitemap.xml`:** HTTP `200`, **`532` URLs**; `2` hits (`arxiv-1701-04472-fixed-points-morphisms`, unrelated).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"1406.7684"` `{}`, `"Blumensath"` `{}`; `"BDD"` `13` unrelated hits (lattice BDD / Erdős / OEIS).
- **`lefttosolve.com/api/problems`:** HTTP `200` — `q=boundedness` `189` (top 30 unrelated), `q=modal+logic` `50` (top 30 unrelated).
- **`hexagonmath.org/api/v1/works`:** HTTP `200` — `q=boundedness+modal` `0`, `q=1406.7684` `0`.
- **`arXiv API`:** `id_list=1406.7684` → `v3` sole version; `boundedness AND "modal logic"` `1` unrelated (`2502.09451v2`); `"monadic boundedness"` `0`.
- **`HAL` JSON API:** `"1406.7684"` `0`, `"monadic boundedness"` `0`.
- **`DataCite`:** `1406.7684` `0`, `"monadic boundedness"` `0`.
- **`Zenodo`:** `"1406.7684"` `0`; `"monadic boundedness" modal` `13,236` noisy fuzzy hits (top 5 unrelated; Gate 2 exact quoted `"monadic boundedness" AND "modal"` returned `0`).
- **`Figshare`:** `monadic boundedness modal` `5` unrelated hits.
- **`GitHub` repos:** `1406.7684` `1` unrelated (`Abutalha1/script.lua`); `monadic+boundedness+modal` `0`.
- **`search_web` (3 queries):** `BDD^1(ML)` / `monadic boundedness` + `modal logic` + `EXPTIME`, `Otto 1999 STACS`, `Blumensath/Otto/Weyer` boundedness — `0` prior `EXPTIME`-hardness proofs for $\mathrm{BDD}^1(\mathrm{ML})$.

## 4. Disclosed Residuals

- **`ubiquitypress.com` 2026 chapters** (`10.5334/bdg.{b,j,k}` — Kurucz–Wolter–Zakharyaschev, Afshari–Leigh, ten Cate–Comer): returned `HTTP 403`; stopped cleanly without retry (KWZ precursor `arXiv:2508.12805` already checked in G2; interpolation/cyclic proofs orthogonal).
- **`bibliotecadigital.exactas.uba.ar`** (Edwin Pin 2025 thesis `tesis_n7732_PinBaque.pdf`): expired SSL certificate; stopped cleanly (co-author of scanned `LIPIcs.LICS.2026.43` & `2304.10381`).
- **Paywalled / unread full texts:** `BtCCVB 2015` (`10.1109/lics.2015.36`, OA abstract read in full — `GNF`/`GNFP` `2EXPTIME`), `Milanese–Venema 2019` (`10.1007/978-3-662-59533-6_30`, closure ordinals of 2-way $\mu$-calculus), `Colcombet 2017` (`10.1109/lics.2017.8005061`, OA abstract read), `Colcombet 2013` (`10.1109/lics.2013.17`, OA abstract read), `Kreutzer–Otto–Schweikardt 2007` (`10.1007/978-3-540-73420-8_50`, acyclic structures), `Lutz–Sabellek 2022` (`EL` OMQs).
- **Graph / registry tails & PoW:** `OA` residual counts (`LMCS'14 1/22`, `Otto'99 1/39`, `BtCCVB'15 7/49`, `BBVB'16 6/35` unreturned by `filter=cites:`), `LTS`/`ZN` tails, `DBLP` Anubis PoW, `GitHub` code search unauthenticated.
