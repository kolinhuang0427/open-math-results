# Gate 3 Novelty Audit — `devries-fscd2016.18-strict-rootactive`

- **Reviewer:** `watch-1` (independent; did not author, Gate 1, or Gate 2 this target; `watch-4` performed Gate 2 and is excluded)
- **Checked (UTC):** `2026-12-25T12:43:14Z–12:47:03Z`
- **Verdict:** **PASS** (no prior resolution of Fer-Jan de Vries's *FSCD 2016* §7 conjecture / complete classification of strictly $\lambda_{\mathcal{R}}$-definable partial functions for rootactive terms $\mathcal{R}$ found)

## 1. Citation Graph Closure (Closing G2 `OpenAlex` / `DataCite` Residuals)
- **`OpenAlex` (`HTTP 200`, 100% closure on `W2554886787` / `10.4230/LIPIcs.FSCD.2016.18`):** **`3/3` citers** (`meta=3`), plus hop-2 and author checks:
  1. **W. Hammache (2021)**, *Contrôle du calcul et limites du sens : fonctions, computation et types de G. Frege à A.Church*, PhD thesis `2021LYSE3034` (`W7150989126`, `10.70675/22ef231fzd622z41a8z8ea5z8b29a2998b2c`, `oa=green`): **OA PDF (`354` pp.) downloaded & space-normalized `PDFKit`-scanned** (`1,027,562` raw / `870,111` norm chars). Cites `[DV16]` once (PDF p. 325, fn. 24) solely for the philosophical remark that choosing a set of meaningless terms amounts to choosing a theory of meaning for $\lambda$-calculus. `0` `rootact`, `0` `strict lambda`.
     - *Hop-2 (`1/1` in OA):* **B. Eng (2023)**, *Une exégèse de la syntaxe transcendantale*, PhD thesis `tel-04179276v1` (`W7151387913`, `10.70675/c35c3159z5288z441azb91ezf012cbb00130`): **OA PDF (`442` pp.) downloaded & space-normalized `PDFKit`-scanned** (`993,481` raw / `827,037` norm chars). About Girard's transcendental syntax; `0` `devries`, `0` `fscd`, `0` `rootact`, `0` `meaningless`, `0` `berarducci`.
  2. **Ł. Czajka (2020)**, *An operational interpretation of coinductive types*, *LMCS* 16(1:11) (`W2981732651`, `10.23638/lmcs-16(1:11)2020`, `0` citers in OA): **compiled VoR OA PDF (`49` pp.) downloaded & space-normalized `PDFKit`-scanned** (`134,772` raw / `109,058` norm chars, extending G2's `.tex`/`.bbl` scan). Cites `[13]` once for background literature on meaningless-term sets containing root-active terms; `0` `strict lambda`, no $\lambda_{\mathcal{R}}$-definability claim.
  3. **K. H. Xu (2017)**, *A class of bounded functions, a database language and an extended lambda calculus*, *TCS* 691:81–106 (`W2734960952`, `10.1016/j.tcs.2017.07.002`, `oa_status=bronze`, `any_repository_has_fulltext=False`, no abstract in OA): **paywalled residual** (EP data model / bounded functions with finite codomain; see §4).
     - *Hop-2 (`1/1` in OA):* **K. H. Xu (2024)**, *Outline of a PAC Learnable Class of Bounded Functions Including Graphs*, `10.3233/FAIA241356` (`W4405377106`, `0` citers in OA): **full OA abstract read** via OpenAlex — EP database graph representation and PAC learnability, unrelated to strict $\lambda_{\mathcal{R}}$-definability.
- **Author check (`Fer-Jan de Vries`, `A5111428676`, `>2015`):** only 2 OA works — *FSCD 2016* itself and *Encoding many-valued logic in $\lambda$-calculus*, *LMCS* 17(2:25), 2021 (`W3186360345`, `10.46298/lmcs-17(2:25)2021`, `0` citers in OA). **Downloaded & space-normalized `PDFKit`-scanned (`16` pp., `44,172` raw / `36,796` norm chars)**: encodes McCarthy's 3/4/5-valued logics in infinitary $\lambda$-calculus; does not cite *FSCD 2016*, `0` conjectures, `0` strict $\lambda_{\mathcal{R}}$-definability. Also checked `https://www.cs.le.ac.uk/people/fdevries/` (`Recent publications until June 2021`; no newer *FSCD 2016* follow-up listed).
- **`DataCite` direct DOI (`10.4230/LIPIcs.FSCD.2016.18`):** `HTTP 200`, `citationCount=0`, rights confirmed **Creative Commons Attribution 3.0 Unported (`cc by 3.0`)**.
- **`OpenCitations v2`:** `0` citations on `10.4230/LIPIcs.FSCD.2016.18`, `10.1016/j.tcs.2017.07.002`, and `10.23638/LMCS-16(1:11)2020`.
- **`Crossref`:** `HTTP 404` on `10.4230/LIPIcs.FSCD.2016.18` (LIPIcs DOIs are DataCite-registered).
- **`Semantic Scholar`:** `HTTP 429` on initial call (stopped immediately without retry; G2 already closed `S2` at `2/2` on `CorpusId: 1755263`).

## 2. Mandatory Registries, Local Dedup & Exact Queries
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, **`534` URLs**, `0` hits (`lambda`, `rootact`, `root-act`, `devries`, `de-vries`, `berarducci`, `meaningless`, `definab`, `fscd`).
- **Local snapshots (`tools/novelty_grep.py`):** `2` unrelated lines across `2/692` files.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"de Vries"` (`0`), `"Berarducci"` (`0`), `"FSCD.2016.18"` (`0`), `"meaningless"` (`0`), `"rootactive"` (`0`), `"root-active"` (`15` unrelated reports), `"lambda definability"` (unrelated `IIS-O-*`/RH reports), `"strictly"` (only `IIS-C-5854`, Zakrzewski 2007 STLC — distinct).
- **`lefttosolve.com`:** API `lambda definability` (`6` unrelated), `rootactive` (`0`), `root-active` (`2,064` unrelated polynomial/root items); `search_web` `site:lefttosolve.com ("rootactive" OR "root-active" OR "FSCD.2016.18" OR "de Vries" OR "meaningless")` (`0`).
- **`hexagonmath.org`:** API `0` on `lambda definability`, `rootactive`, `root-active`. **Near miss caught via `search_web`:** `hexagon:2612.01528v1` (Xuyang Peng, *First-Visit Trees for Contextual Equivalence in the Lambda Calculus*, Dec. 2026) — **downloaded & space-normalized `PDFKit`-scanned (`16` pp., `46,018` raw / `38,084` norm chars)**: solves TLCA Problem 18 (five contextual equivalences / strong activity relative to $X$); `0` `definab`, `0` `meaningless`, `0` `lambdar`, `0` *FSCD 2016*.
- **`arXiv API`:** `all:rootactive OR all:"root-active"` (`5` unrelated), `all:"undefined and meaningless" OR all:"strict lambda" OR all:"strictly lambda"` (`2` unrelated), `au:de_Vries AND all:lambda` (`3` unrelated), `au:Xu AND all:"bounded functions" AND all:lambda` (`0`), `all:Berarducci AND all:definab` (`0`), plus 3 Xu/EP/whnf queries (`0`).
- **`HAL` JSON API:** `"FSCD.2016.18" OR rootactive OR "root-active"` (`3` forestry/agronomy), `"de Vries" AND (meaningless OR "lambda definability" OR Berarducci)` (`1`: 2012 alpha-corecursion), `authLastName_s:Xu AND bounded AND lambda` (`1` unrelated), `halId_s:tel-04179276` (`1`, scanned above).
- **`Zenodo`:** `"FSCD.2016.18" OR rootactive OR "meaningless in lambda definability"` (`0`); `"bounded functions" "extended lambda"` (`1` unrelated 1921 Fourier paper); broad `"root-active" "lambda"` (`14,636`, top 10 unrelated).
- **`DataCite` search:** `"FSCD.2016.18" OR rootactive` (`0`); `"root-active" AND lambda` (`6` unrelated Zenodo physics posts); `10.1016/j.tcs.2017.07.002` (`0`).
- **`Figshare` (POST):** `"FSCD.2016.18"` (`5` unrelated PLOS/climate), `"rootactive lambda"` (`0`), `"root-active lambda definability"` (`0`), `"Weak hnf but not hnf lambda terms"` (`0`).
- **`GitHub` API:** tight quoted repo/issue queries for `"FSCD.2016.18"` / `"On Undefined and Meaningless in Lambda Definability"` / `"strictly"+"root-active"` (`0`).

## 3. Web Search Queries (`search_web`, 11 queries)
1. `"10.4230/LIPIcs.FSCD.2016.18" OR "On Undefined and Meaningless in Lambda Definability"` — confirms *FSCD 2016* LIPIcs 52:18 is canonical VoR.
2. `("rootactive" OR "root-active") ("lambda definability" OR "strictly" OR "λR-definable" OR "partial recursive") "lambda"` — no resolution.
3. `"A class of bounded functions, a database language and an extended lambda calculus" ...` — Xu *TCS* 691 (2017), finite-codomain bounded functions / EP data model / Froglingo.
4. `"Fer-Jan de Vries" ("undefined" OR "meaningless" OR "strict" OR "rootactive" OR "Berarducci") 2016..2026` — only *FSCD 2016*.
5. `site:lefttosolve.com ...` — `0` hits.
6. `"Weak hnf but not hnf lambda terms and their finitely measurable properties"` — Xu preprint on `W\H` bounded functions (`froglingo.com` unreachable `000 0B`).
7. `"Kevin H. Xu" "lambda" ...` — confirms EP/Froglingo focus.
8. `"strictly" "λR-definable" OR "lambda_R-definable" OR "strict lambda-definability" ...` — only Zakrzewski STLC (distinct).
9. `site:froglingo.com ...` — `0` hits.
10. `"de Vries" "FSCD 2016" OR "LIPIcs.FSCD.2016" ...` — only *FSCD 2016*.
11. `"10.1016/j.tcs.2017.07.002" ...` / `"Kevin Houzhi Xu" ...` / `"W2734960952" ...` — no link to strict $\lambda_{\mathcal{R}}$-definability (one redirect flagged `hexagonmath.org/pdf/2612.01528v1`, downloaded & scanned clean above).

## 4. Disclosed Residuals
1. **Paywalled citer:** K. H. Xu, *TCS* 691:81–106 (2017, `10.1016/j.tcs.2017.07.002`, bronze, no repository copy, no OA abstract; ScienceDirect not bypassed; `http://www.froglingo.com/` unreachable `000 0B`). Xu's topic is bounded functions with finite codomain / EP database language; Xu's 2024 follow-up abstract (`10.3233/FAIA241356`) was read via OpenAlex.
2. **Xu 2024 PDF endpoint:** `https://ebooks.iospress.nl/pdf/doi/10.3233/FAIA241356` returned an HTML landing page (login link only); full OA abstract read via OpenAlex.
3. **API/bot limits:** `S2` returned `HTTP 429` (G2 already closed `S2` at `2/2`); `Crossref` returned `HTTP 404` (LIPIcs uses DataCite, verified `200`, `citationCount=0`); `DBLP`/`ECCC` PoW not attempted.
4. **Scope note:** *FSCD 2016* §1's separate non-strict $\lambda_{\mathcal{R}}$-definability question in the Berarducci model is explicitly excluded in `TARGET.md`.
