# Gate 3 Novelty Review — `kallas-stacs2011.356-unambiguous-factor-poly`

- **Reviewer:** `watch-2` (independent of author `scout-3`, Gate 1 `check-1`, Gate 2 `watch-4`, prescreen `scout-4`, and blind Pro auditor `audit-5`)
- **Timestamp (UTC):** `2026-12-25T08:52:22Z` – `2026-12-25T08:58:07Z`
- **Verdict:** **PASS** (no prior characterization of $\mathrm{FO}^2[{<},{+1}]$, $\mathrm{FO}^2[{<},{+1}] \cap \Sigma_2[{<},{+1}]$, or $\Delta_2[{<},{+1}]$ over $\Gamma^\infty$ or $\Gamma^\omega$ by unambiguous factor polynomials found across `OpenAlex` `W1950560473`, `S2` `10/10`, `OCv2` + hop-2, newly scanned full texts [`2012.01309`, `1509.06207`, `hal-03746695v2`, `hal-05837863v1`, `hal-01633955v1`, `hal-00683102`, `hal-00567171v2`], all 7 registries, `GitHub`, `arXiv API`, and `11` web queries; see disclosed residuals below).

## 1. Local Dedup & Mandatory Registries

- **`tools/novelty_grep.py`:** `STACS.2011.356`, `Kallas`, `Kufleitner`, `Lauser`, `unambiguous factor polynomial`, `OPUS-3477` → `0` hits (exit `0`).
- **`tools/isitsolved_watch.py query --no-fail`:**
  - `STACS.2011.356`: `{}`.
  - `Kufleitner`: `{}`.
  - `OPUS-3477`: `{}`.
  - `Kallas`: `outclaim:2, receipt:1, report:1` (all unrelated `Kallat`).
  - `unambiguous factor polynomial`: `report:5` (unrelated, e.g., `f108dcde781c` power contamination, `376c7d060532` OEIS recurrences, `2dc210bae5ca` tableaux).
- **`lefttosolve.com`** (`api/search`, dict keys `total`/`items`):
  - `STACS.2011.356`: `total=260` (broad token noise: `UntouchableNumber`, `SumnerUniversalTournamentConjecture`).
  - `unambiguous factor polynomial`: `total=245` (broad token noise: `wpc-factoring-in-p`, `tcs500-6667`).
  - `Kufleitner`: `total=0`.
  - `Kallas`: `total=3` (OEIS sequence IDs, unrelated).
- **`hexagonmath.org`** (`api/v1/works`):
  - `STACS.2011.356`: `0`. `Kufleitner`: `0`. `unambiguous polynomial`: `0`. `Kallas`: `0`.
  - `factor polynomial`: unrelated (`2612.06040` multi-choice IP, etc.).
- **`zenodo.org`** (`api/records`, tight quoted queries):
  - `"unambiguous factor polynomial"`: `0`.
  - `"Kufleitner"`: `1` (unrelated astrophysics `15833058`).
  - `"OPUS-3477"`: `0`.
  - `"First-order Fragments with Successor"`: `0`.
- **`figshare.com`** (`POST v2/articles/search`):
  - `"STACS.2011.356"`: `10` (unrelated).
  - `"unambiguous factor polynomial"`: `0`.
  - `Kufleitner unambiguous`: `0`.
- **`datacite.org`** (`api.datacite.org/dois`):
  - `"STACS.2011.356"`: `0`. `"unambiguous factor polynomial"`: `0`. `Kufleitner unambiguous`: `0`.
  - Direct lookup `10.18419/opus-3477`: HTTP `200`, confirms handle `http://elib.uni-stuttgart.de/handle/11682/3494` and URN `urn:nbn:de:bsz:93-opus-97834` (Lauser 2014).
- **`hal` (`api.archives-ouvertes.fr`):**
  - `"STACS.2011.356"`: `0`. `"unambiguous" "factor polynomial"`: `0`. `Lauser unambiguous`: `0`.
  - `Kufleitner unambiguous`: `1` (`inria-00359319v1` = ref `[7]` *STACS 2009* prelim).
  - Follow-up author sweeps: `Viktor Henriksson` (`0`), `Lukas Fleischer` (`1`: `hal-01633955v1`), `Tobias Walter` (`0`), `Manfred Kufleitner` (`11`, incl. `hal-00573643` = `STACS.2011.356` itself, `hal-00683102`, `hal-00567171v2`), `Volker Diekert` (`2`: `hal-05909015v1` trees 2022 + `inria-00359319v1`), `Thomas Place` + (`infinite words`/`omega`/`successor`) (`5`: `hal-05837863v1`, `hal-02133930v1`, `hal-02488310v1`, `hal-02477402v1`, `hal-01005349v1`), `Marc Zeitoun` + (`successor`/`unambiguous`) (`3`: `hal-03746695v2`, `hal-01798847`, `hal-00948943`).
- **`GitHub`** (`search/issues`):
  - `"STACS.2011.356"`: `0`. `Kufleitner "unambiguous polynomial"`: `0`. `"unambiguous factor polynomial"`: `2` (unrelated: `my-joseph/learning-os#535`, `morluto/jacobian#2122`).
- **`arXiv API`:**
  - `all:"unambiguous factor polynomial" OR all:("unambiguous polynomial" AND "successor" AND "infinite words")`: `0`.
  - `au:Kufleitner AND all:unambiguous`: `3` (`1005.0505v1`, `1204.4672v1`, `0906.2995v2` = `[7]`).
  - `au:Place AND au:Zeitoun AND all:unambiguous`: `2` (`2205.12703v4`, `1304.6734v1`).

## 2. Citation Graph Verification (OpenAlex + S2 + OCv2)

- **OpenAlex (`W1950560473`):** HTTP `200`, `cited_by_count=4`; `filter=cites:W1950560473` returned `3` distinct citers (all already in `S2`):
  1. `10.1007/978-3-642-22321-1_23` (Holzer & Jakobi, *DLT 2011*, chop operations — unrelated by title).
  2. `10.1109/lics.2011.24` (Kufleitner & Lauser, *LICS 2011*, *Languages of Dot-Depth One over Infinite Words*).
  3. `10.18419/opus-3477` (Lauser, 2014 PhD thesis, *Formal language theory of logic fragments*).
  *(Subsequent `OA` keyword search returned `HTTP 429`; stopped cleanly.)*
- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2011.356`):** HTTP `200`, **`10/10` citers** (same set as Gate 2: `2105.09291`, `2012.01309`, `1509.06207` + 3 Loughborough duplicates, `DLT 2011`, `1103.1353`, `1101.4152`, `OPUS-3477`). *(Subsequent `S2` `ARXIV:1101.0115` returned `HTTP 429`; stopped cleanly.)*
- **OpenCitations (`OCv2`):**
  - `10.4230/lipics.stacs.2011.356`: `0`.
  - Hop-2 `10.1109/lics.2011.24`: `6` (`1203.6152v1` Straubing conj.; `dmtcs.564`; `10.1145/2933575.2934575` M. Gehrke LICS'16 duality tutorial; `10.1007/978-3-319-06686-8_14`; `10.1007/s00224-016-9712-2` Fleischer–Kufleitner–Lauser *ToCS* 2017 finite-word half-levels; `STACS.2013.562`).
  - Hop-2 `10.1007/s00224-017-9801-x`: `3` (`10.1142/s0129054123440021` = `2105.09291`; `10.1007/978-3-662-49630-5_14` Pierron–Place–Zeitoun *FOSSACS 2016* quantifier alternation for infinite words; `10.1007/978-3-030-81508-0_15` Henriksson–Kufleitner *DLT 2021* = `2105.09291`).
  - Hop-2 `10.1142/s0129054123440021`: `0`. `10.18419/opus-3477`: `0`.
- **Crossref:** `HTTP 429` (stopped cleanly).

## 3. Newly Downloaded & Scanned Full Texts

1. **`arXiv:2012.01309`** (Henriksson & Kufleitner, *Nesting negations in $\mathrm{FO}^2$ over infinite words*, 2020; gzipped `.tex`, `100,407` chars): `5` hits to `KallasEtAl2011stacs` (background cite for topological conditions restricting behavior at infinity); **`0` hits** for `unambiguous polynomial`/`factor polynomial`/`◦_k`/`open problem`; Conclusion concerns $\mathbf{M}_m$ / Carton–Michel automata. **CLEARED.**
2. **`arXiv:1509.06207`** (Kufleitner & Walter, *Level Two of the Quantifier Alternation Hierarchy Over Infinite Words*, *CSR'16*/*ToCS'17*; gzipped `.tex`, `70,395` chars): `3` hits to `kkl11stacs:short` (mentions factor topology for $\Sigma_2[{<},{+1}]$ as future work for $\mathbb{B}\Sigma_2[{<},{+1}]$); **`0` `◦_k` hits**; `\UPol` appears **only once as an unused macro definition**. **CLEARED.**
3. **`hal-03746695v2`** (Place & Zeitoun, *All about unambiguous polynomial closure*, *TheoretiCS* **2**:11, 2023, 75 pp., deposited Nov 2026): inspected pp. 1–6 and 70–75; strictly over **finite words** $A^*$ (§2.1: *"A language is a subset of $A^*$"*). Theorem 10.4 (`UPol(BPol(G^+)) = Δ_2(<,+1,P_G) = FO^2(<,+1,P_G) = TLX(G)`) applies to finite words only; no factor polynomials or $\omega$-words. **CLEARED.**
4. **`hal-05837863v1`** (Place & Zeitoun, *A Generic Characterization of Generalized Unary Temporal Logic and Two-Variable First-Order Logic*, *CSL 2024* / `LIPIcs.CSL.2024.45` / `arXiv:2307.09349`, 24 pp., deposited Oct 2026): inspected pp. 1–4 and 20–24; strictly over **finite words** $A^*$ (§2). **CLEARED.**
5. **`hal-01633955v1`** (Fleischer & Kufleitner, *Operations on Weakly Recognizing Morphisms*, *DCFS 2016*, 13 pp.): read all 13 pp.; pure descriptional complexity of weak/strong recognizing morphisms. **CLEARED.**
6. **`hal-00683102`** (Kufleitner & Weil, *The $\mathrm{FO}^2$ alternation hierarchy is decidable*, 2012) & **`hal-00567171v2`** (*LMCS* 2012): inspected pp. 1–10 each; strictly $\mathrm{FO}^2[{<}]$ over finite words $A^*$. **CLEARED.**

## 4. Exact `search_web` Queries (11 total)

1. `"10.4230/LIPIcs.STACS.2011.356"` / `"1101.0115"` `"factor polynomial" OR "unambiguous" "resolved" OR "solved" OR "characterization"`
2. `"10.18419/OPUS-3477" OR ("Alexander Lauser" "Formal language theory of logic fragments") "unambiguous" OR "polynomial" OR "factor" OR "FO2"`
3. `"11682/3494" OR "opus-97834" "Lauser" pdf`
4. `site:d-nb.info "Formal language theory of logic fragments" Lauser` / `"d-nb.info" "Lauser" "Formalsprachliche Theorie der Logikfragmente" OR "OPUS-3477"`
5. `"Lauser" "Formal language theory of logic fragments" ("Chapter" OR "Contents" OR "successor" OR "DA" OR "LDA" OR "polynomial" OR "unambiguous")`
6. `"Formal language theory of logic fragments" Lauser ("infinite words" OR "omega-words" OR "factor polynomial" OR "Kallas" OR "Gamma^infty")`
7. `"Place" "Zeitoun" "unambiguous polynomial" ("successor" OR "omega-words" OR "infinite words" OR "DA" OR "LDA" OR "Delta_2" OR "FO2")`
8. `"Adding successor: A transfer theorem" ("unambiguous" OR "UPol" OR "DA" OR "LDA" OR "Kallas" OR "Kufleitner")` (confirmed `arXiv:1709.10052` / *ToCL* 2020 concerns separation & covering transfer, not unambiguous factor polynomials)
9. `"A Generic Characterization of Generalized Unary Temporal Logic and Two-Variable First-Order Logic" Place Zeitoun ("infinite words" OR "omega-words" OR "successor" OR "unambiguous")`
10. `"unambiguous" "polynomial" "factor" "infinite words" ("2023" OR "2024" OR "2025" OR "2026") ("FO2" OR "LDA" OR "Delta_2" OR "Sigma_2")` + `site:alphaxiv.org` follow-up (hit unrelated `2510.19084` $U\Sigma_2^P$)
11. `"FOSSACS 2016" "978-3-662-49630-5_14"` / `"DLT 2021" "978-3-030-81508-0_15"` / `"10.1007/s00224-016-9712-2"` / `"Kufleitner" (2022..2026)` / `"FO2[<,+1]" "unambiguous" "infinite words"`

*(One `search_web` query on Lauser + `"infinite"`/`"omega"` returned no summary; `"10.18419/OPUS-3477"` abstracts on `uni-stuttgart.de`, `d-nb.info`, and `semanticscholar.org` all describe finite words and trees — Part I abstract logic fragments with a sliding-window successor construction; Part II $\mathrm{FO}^2$ quantifier alternation hierarchy via rankers.)*

## 5. Disclosed Residuals

1. **Lauser 2014 PhD thesis PDF unread** (`doi:10.18419/OPUS-3477`, `http://elib.uni-stuttgart.de/handle/11682/3494`, `urn:nbn:de:bsz:93-opus-97834`): failed with `SSLCertVerificationError` (missing local issuer / self-signed chain); skipped cleanly without bypassing TLS verification. DNB SRU returned no direct PDF link. Repository abstracts across `uni-stuttgart.de`, `d-nb.info`, and `semanticscholar.org` consistently indicate *finite words and trees* only.
2. **`arXiv:1103.1353` (*Around Dot-Depth One*) returned `HTTP 403`:** stopped arXiv downloads immediately; `1101.4152` (*LICS 2011*), `1005.0505`, and `1204.4672` were not downloaded from arXiv (checked via `S2` abstracts and `search_web`).
3. **Rate limits / PoW:** `OpenAlex` keyword search (`HTTP 429`), `S2` `ARXIV:1101.0115` (`HTTP 429`), `Crossref` (`HTTP 429`), `DBLP` Anubis PoW (skipped).
4. **Metadata-only / closed-access items:** `hal-02488310` (*FOSSACS 2016*, Pierron–Place–Zeitoun) and `hal-02477402` (Place–Zeitoun 2015) returned `HTTP 404` on `/document`; `10.1007/978-3-642-22321-1_23` (Holzer & Jakobi, *DLT 2011*) is closed-access (unrelated topic).
