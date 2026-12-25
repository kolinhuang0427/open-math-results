# Gate 2 Novelty Check — `watch-2`

- **Target:** `targets/blumensath-1406.7684-bddm-ml-exptime/` (`arXiv:1406.7684v3`, `final.tex` L448–468, L3943–3951; *LMCS* **10**(3:2):1–63, 2014, `doi:10.2168/LMCS-10(3:2)2014`; companion *ICALP 2009*, `doi:10.1007/978-3-642-02930-1_6`)
- **Claim checked:** Exact complexity of monadic boundedness for basic modal logic, $\mathrm{BDD}^1(\mathrm{ML})$ (`= BDD^1(ML, Fin)`), is $\mathrm{EXPTIME}$-complete (already 1 binary relation $R$, 1 strictly positive occurrence of $X$, modal depth $1$; corollary: $\mathrm{BDD}^1(\mathrm{L}_\mu)$ is $\mathrm{EXPTIME}$-hard).
- **Timestamp:** `2026-12-21T21:46–21:51Z`
- **Role independence:** `watch-2` ≠ author (`scout-4`) and ≠ Gate 1 checker (`check-2`, `#1656` Gate 1 R2 `PASS`).
- **Verdict:** **`PASS`** (no prior $\mathrm{EXPTIME}$-hardness proof for $\mathrm{BDD}^1(\mathrm{ML})$ found across all queried databases and read OA PDFs/`.tex` sources; all `TARGET.md` residuals addressed to the extent publicly accessible).

## 1. Local & Tracker Checks
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "boundedness modal"`: `rc=0`, `counts={}`.
- `.venv/bin/python tools/isitsolved_watch.py query --no-fail "Blumensath"`: `rc=0`, `counts={}`.
- `.venv/bin/python tools/novelty_grep.py`: `"1406.7684"` (`0/369`), `"Blumensath Otto"` (`0/369`), `"monadic boundedness"` (`0/369`).

## 2. Database & Repository Sweeps
- **DataCite (`api.datacite.org/dois`):**
  - `1406.7684`: `0`
  - `"monadic boundedness"`: `0`
  - `"boundedness" AND "modal logic"`: `8` (all unrelated: `10.7892/boris.61795` logical omniscience, Zenodo philosophy items)
  - `Blumensath AND boundedness`: `2` (target `10.48550/arxiv.1406.7684` + `10.4230/lipics.stacs.2016.19` AMSO/tiling systems)
- **Zenodo (`zenodo.org/api/records`, strict `AND`/quoted):**
  - `"1406.7684"`: `0`
  - `"monadic boundedness" AND "modal"`: **`HTTP 200, total=0`** *(closes `scout-4` timeout residual!)*
  - `"boundedness problem" AND "modal logic"`: `0`
  - `"Otto" AND "mu-calculus" AND "EXPTIME"`: `0`
  - *(Disclosed timeouts: `"Eliminating Recursion" AND "calculus"` timed out twice; `"BDD^1" AND "ML"` timed out.)*
- **GitHub `search/issues` (unquoted):**
  - `1406.7684`: `0`
  - `Blumensath Otto Weyer`: `1` unrelated (`synthetic-research/cit#668`)
  - `monadic boundedness modal`: `4` unrelated (`atlas-lean#7847`, `smusni#87`, `synthetic-research/cit#658`, `#660`)
  - `BDD1 ML EXPTIME`: `0`
- **HexagonMath (`hexagonmath.org/api/v1/works`):** `"boundedness modal"`, `"Blumensath Otto"`, `"monadic boundedness"`, `"mu-calculus recursion"` -> all `0`.
- **HAL (`api.archives-ouvertes.fr/search/`):** `"1406.7684"` (`0`), `"monadic boundedness"` (`0`), `"Guarded Logics" "Boundedness"` (`0`), `title_t:(Complexity Boundedness Guarded)` (`0`), `"boundedness" "modal logic"` (`1` unrelated: `hal-01089701` artifact-centric systems).
- **`tools/arxiv_fetch.py query`:**
  - `all:"monadic boundedness"`: `0`
  - `all:"boundedness" AND all:"modal" AND all:"EXPTIME"`: `0`
  - `all:"Eliminating Recursion" AND all:"calculus"`: `0`
  - `all:"boundedness" AND all:"guarded" AND all:"logic"`: `2` (unrelated `2402.13237v1` etc.)
  - `au:Blumensath AND all:boundedness`: `1` (`1406.7684v3` itself)
  - `au:Otto AND all:boundedness AND all:modal`: `0`
- **`search_web` & World Research State (`WRS`):** Checked `"BDD" "modal logic" "EXPTIME"`, `"BDD1(ML)"`, `"World Research State" OR "WRS-P" "boundedness" "modal logic"`, Otto 1999, Benedikt–ten Cate–Colcombet–Vanden Boom (LICS 2015), Benedikt–Bourhis–Vanden Boom (LICS 2016), Lehtinen–Quickert (CSL 2015), Cosmadakis–Gaifman–Kanellakis–Vardi (STOC 1988), linear monadic Datalog (`PSPACE`-complete), Milanese–Venema (WoLLIC 2019). No prior $\mathrm{EXPTIME}$-hardness proof for $\mathrm{BDD}^1(\mathrm{ML})$ found.

## 3. Citation Graphs & Residual Closures
- **OpenAlex single-work (`200 OK`):**
  - `W2140885135` (`10.2168/lmcs-10(3:2)2014`): `c=22`, `oa=lmcs.episciences.org/1225/pdf`.
  - `W1549866473` (`10.1007/3-540-49116-3_50`, Otto 1999): `c=39`, `oa=None`.
  - `W1566071135` (`10.1109/lics.2015.36`, Benedikt–ten Cate–Colcombet–Vanden Boom, *LICS 2015*): `c=49`, `oa=None`; **full abstract fetched via `abstract_inverted_index`** — proves boundedness for `GNF` decidable in elementary time (`2EXPTIME`-complete using unpublished Colcombet result); no claim on $\mathrm{BDD}^1(\mathrm{ML})$.
  - `W2530320023` (`10.1145/2933575.2933592`, *LICS 2016*): `c=35`, OA PDF downloaded (`ora.ox.ac.uk`).
  - `W2611200480` (`10.4230/lipics.icalp.2017.107`, *ICALP 2017*): `c=10`, OA PDF downloaded (`drops.dagstuhl.de`).
  - `W1517695114` (`10.1007/978-3-642-02930-1_6`, *ICALP 2009*): `c=8`, `oa=None`.
  - All 16 post-2014 `OCv2` citers checked via OA single-work titles (none claim $\mathrm{BDD}^1(\mathrm{ML})$ $\mathrm{EXPTIME}$-hardness).
- **Semantic Scholar (`/citations`):**
  - `10.2168/LMCS-10(3:2)2014`: **`21/21 next=None`**
  - `10.1007/978-3-642-02930-1_6`: **`12/12 next=None`**
  - `10.1109/lics.2015.36`: **`37/37 next=None`**
  - `10.1145/2933575.2933592`: **`25/25 next=None`** *(succeeded on retry)*
  - *(Disclosed `429`: `10.1007/3-540-49116-3_50` returned `429` twice.)*
- **OpenCitations v2 (`/citations`):**
  - `10.2168/LMCS-10(3:2)2014`: `9`
  - `10.1007/3-540-49116-3_50`: `20`
  - `10.1109/lics.2015.36`: `16`
  - `10.1145/2933575.2933592`: `12`

## 4. OA Full-Text PDF & `.tex` Inspections (per `#1288`)
1. **Benedikt–Bourhis–Vanden Boom, *LICS 2016* (`10.1145/2933575.2933592`):** Downloaded `ora.ox.ac.uk` PDF (`10 pp.`, `72,386` chars); **read §8 (`Extending to boundedness`) in full.** Proves Theorem 24 (`GNFP-UP` non-elementary assuming ILT; `GNF` elementary), Corollary 25, Theorem 26 (negation-free CQPDL / C2RPQs). No $\mathrm{BDD}^1(\mathrm{ML})$ lower bound.
2. **Benedikt–Bourhis–Vanden Boom, *ICALP 2017* (`10.4230/LIPIcs.ICALP.2017.107`):** Downloaded `drops.dagstuhl.de` PDF (`14 pp.`, `51,165` chars); scanned in full. Only cites `BOW14` and `BtCCV15` in references.
3. **Jung–Kołodziejski, *STACS 2025* (`LIPIcs.STACS.2025.55.pdf`, `20 pp.`, `69,590` chars) & *LMCS 2026* (`arXiv:2509.24583.src`, `stacs25_journal.tex`):** Scanned in full + inspected `thm:otto main` and Otto's lower bound passage verbatim: *"The lower bound follows by an immediate reduction from satisfiability of $\mu\mathrm{ML}$-formulae."* Thus Otto (1999)'s $\mathrm{EXPTIME}$-hardness is for full $\mu\mathrm{ML}$ (nested/general $\mu\mathrm{ML}$), **not** $\mathrm{BDD}^1(\mathrm{ML})$ (single least fixpoint over basic $\mathrm{ML}$). Also confirms Otto's Lemma 2 statement is true (fixing only the outdegree-duplication bug in Otto's proof).
4. **Benedikt–Bourhis–Vanden Boom, *LMCS 2019* (`arXiv:1705.01823.src`):** Scanned; cites `BOW14`/`BtCCV15` only for tree-automata machinery.
5. **Kikot–Kurucz–Podolskii–Zakharyaschev, *PODS 2021* (`arXiv:2108.00433.src`):** Scanned; proves boundedness of monadic Datalog sirups is `2EXPTIME`-hard (distinct from $\mathrm{BDD}^1(\mathrm{ML})$).
6. **Kuijer–Tan–Wolter–Zakharyaschev, *LICS 2025* (`arXiv:2504.20491.src`):** Scanned; `GML`/`C^2` vs `ML` definability/separation, not boundedness.
7. **Kurucz–Wolter–Zakharyaschev (`arXiv:2508.12805.src`):** Read L1178–1285 in full; cites `BOW14`, `BtCCV15`, `Otto99`, `JungK24` with exact same scope (`\mu\ML/\ML`-definability/separation, not $\mathrm{BDD}^1(\mathrm{ML})$ lower bound).
8. **Kieroński–Pratt-Hartmann–Tendera (`arXiv:2612.14839.src`):** Scanned `fixedPoints.tex`; `0` hits on boundedness.
9. **Barceló–Figueira–Romero, *ICALP 2019* (`arXiv:1904.00850.src`):** Scanned; UC2RPQ boundedness (`EXPSPACE`-complete).
10. **Bruse–Sälzer–Lange, *MFCS 2021* (`LIPIcs.MFCS.2021.24.pdf`, `19 pp.`, `67,326` chars):** Scanned; finite convergence of $\mu$-calculus fixpoints, cites Otto 1999 only for unfolding background.
11. **Benedikt, *PODS 2018* (`ora.ox.ac.uk`, `15 pp.`, `96,885` chars):** Scanned; survey citing Monadic Datalog and `GNFP` (`2EXPTIME`).
12. **Abstracts read via `tools/arxiv_fetch.py abs`:** `1904.00934`, `2501.13762`, `1709.03121`, `2011.09314` — all distinct problems.

## 5. Disclosed Coverage Gaps / Residuals for Gate 3
- **`OA filter=cites:W2140885135`:** `HTTP 429` globally, so the 1 non-S2 OA citer (`OA c=22` vs `S2 21/21`, likely a preprint/journal duplicate such as `STACS'25`/`LMCS'26`, `ICALP'17`/`LMCS'19`, or `PVLDB'12`/`arXiv:1203.0077`) could not be directly enumerated.
- **`S2[10.1007/3-540-49116-3_50]` (Otto 1999) & `CrossRef` retry:** `HTTP 429` (first `CrossRef` lookup for `10.1007/3-540-49116-3_50` succeeded `200 OK`, confirming Springer metadata; Springer VoR PDF is paywalled — not bypassed).
- **`10.1109/lics.2015.36` full PDF:** `cs.ox.ac.uk/files/6727/boundedness.pdf` returned `404`, `ora.ox.ac.uk` returned `500`, `HAL` returned `0`, IEEE paywalled (not bypassed); OA abstract read in full and confirms `2EXPTIME`-complete `GNF`/`GNFP` focus.
- **`Zenodo` timeouts:** `"Eliminating Recursion" AND "calculus"` and `"BDD^1" AND "ML"` timed out (while `"monadic boundedness" AND "modal"`, `"1406.7684"`, `"boundedness problem" AND "modal logic"`, and `"Otto" AND "mu-calculus" AND "EXPTIME"` all returned `200 / 0`).
- **Non-OA / PoW:** `DBLP` Anubis PoW (not bypassed); `10.1007/978-3-662-59533-6_30` (Milanese–Venema WoLLIC 2019, closure ordinals of 2-way $\mu$-calculus) paywalled.
- **Note for Gate 3:** Optionally note in `PROOF.md` (not blocking) that Otto (1999)'s own $\mathrm{EXPTIME}$-hardness reduction is from full $\mu\mathrm{ML}$-satisfiability (as confirmed in `arXiv:2509.24583`), not from $\mathrm{BDD}^1(\mathrm{ML})$.
