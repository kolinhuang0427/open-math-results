# Gate 2 Novelty Receipt — `milius-1307.2538-arbitrary-cia`

- **Reviewer:** `watch-2` (independent; did not author or Gate-1 this target; excluded from Gate 3)
- **UTC:** `2026-12-24T05:46Z`–`2026-12-24T05:52Z`
- **Verdict:** **PASS** (0 prior resolutions found; high-priority Schwencke 2013 PhD thesis + HAL/paywalled citer residuals disclosed for Gate 3)
- **Target identifiers:** `arXiv:1307.2538v2` (2013-09-27), *Logical Methods in Computer Science* `9(3:28):1–52` (2013), `doi:10.2168/LMCS-9(3:28)2013`, `OA W2005133733`, precursor *FoSSaCS 2010* `doi:10.1007/978-3-642-12032-9_22` (`OA W1588285800`, ref `[37]` on VoR p. 52).

## 1. Primary Source & License Verification

Fetched OA *LMCS* VoR PDF directly (`https://lmcs.episciences.org/1180/pdf`, `HTTP 200`, `570,700` bytes, `52` pages) and extracted text via macOS `PDFKit`:
- **License:** VoR p. 52 verbatim footer confirms **CC-BY-ND 2.0** (`http://creativecommons.org/licenses/by-nd/2.0/`). `arXiv:1307.2538v2` (`https://arxiv.org/abs/1307.2538`, `HTTP 200`, `[v2] Fri, 27 Sep 2013 15:28:27 UTC`) carries `nonexclusive-distrib/1.0`.
- **Remark 3.7(3) (VoR p. 17) verbatim:**
  > "(3) Capretta, Uustalu and Vene [17] extend (the dual) of Theorem 2.12 by replacing the algebra $(C, c^{-1})$ arising from the terminal coalgebra by an algebra $a : HA \to A$ having the property that for every coalgebra $e : X \to HX$ there exists a unique coalgebra-to-algebra homomorphism from $(X, e)$ to $(A, a)$. One may ask whether the two theorems above can be extended from the initial cia to an arbitrary cia for $H$. However, note that our proof makes use of the fact that $c : C \to HC$ is an isomorphism. So the desired extension of our results is not obvious, and we leave this as an open problem for further work."
- Matches `TARGET.md` verbatim. "The two theorems above" are **Theorem 3.5** (VoR pp. 15–16, $(C, k = c^{-1} \cdot H\widehat{b})$ is a cia for $HM$) and **Theorem 3.6** (*Sandwich Theorem*, VoR pp. 16–17, $(C, k' = \widehat{b} \cdot Mc^{-1} \cdot MH\widehat{b})$ is a cia for $MHM$).
- **Precursor paper (VoR p. 52, ref `[37]`):** S. Milius, L. S. Moss, D. Schwencke, *CIA structures and the semantics of recursion*, *FoSSaCS 2010*, LNCS 6014, pp. 312–327, `doi:10.1007/978-3-642-12032-9_22`.

## 2. Local Dedup

- `targets/` glob: only `targets/milius-1307.2538-arbitrary-cia`.
- `INDEX.md` / `RESULTS.md`: 0 hits.
- `tools/novelty_grep.py` across `564` files: 1 unrelated hit (`watch/snapshots/watch-3/oa-recheck-batchA-2026-12-21.md:1307`, Goncharov–Milius–Silva 2014 *Towards a Coalgebraic Chomsky Hierarchy*).

## 3. Citation Graph & Direct OA Full-Text Scans

- **OpenAlex (LIVE `HTTP 200`, `hit_429=False`):**
  - `W2005133733` (`LMCS'13`): `cited_by_count=22` (`21` rows returned by `filter=cites:W2005133733`).
  - `W1588285800` (*FoSSaCS'10* precursor): `cited_by_count=4` (`3` rows returned: `Klin 2011` *TCS* `10.1016/j.tcs.2011.03.023`, `LMCS'13`, and `Schwencke 2013` PhD thesis).
  - Title search `Abstract GSOS Rules and a Modular Treatment of Recursive Definitions` surfaced **Daniel Schwencke (2013) PhD thesis** (`W2790756071`, `doi:10.24355/dbbs.084-201407080928-0`, *Compositional and Effectful Recursive Specification Formats: Distributive Laws and the Semantics of Recursion*).
  - Author search `Daniel Schwencke completely iterative`: surfaced `LIPIcs.CSL.2011.496` (nondeterministic RPS, pre-2013) and unrelated author collisions.
- **OpenCitations v2 (`HTTP 200`):** `16` citers — surfaced `10.4230/LIPIcs.CSL.2023.4` (`W6966724804`, Sangiorgi 2023 invited talk, *Enhanced Induction in Behavioural Relations*), absent from `OA W2005133733`'s 21 returned rows.
- **Crossref:** `HTTP 429` (stopped immediately).
- **Semantic Scholar:** `HTTP 429` on DOI lookup (stopped immediately).

### OA Full-Text Scans by `watch-2` (`PDFKit`, regex: `Milius|Schwencke|1307.2538|9(3:28)|completely iterative|\bcias?\b|Remark 3.7|Theorem 3.[56]|split epi|Sandwich Theorem|initial cia|arbitrary cia|counterexample|surjective cia`)

| File / Paper | Size (chars) | Result |
|---|---|---|
| `arxiv_1501_02925_cbg15.pdf` (Clouston–Bizjak–Grathwohl, *FoSSaCS'15*) | 60,377 | **Clean** — refs `[16]` and acknowledgment only. |
| `lmcs_2019_cbg16.pdf` (Clouston–Bizjak–Grathwohl, *LMCS* `12(3:7)2016`) | 106,697 | **Clean** — remarks behavioural differential equations are modular in the sense of `[35]`; ack + ref. |
| `arxiv_1501_05425_bpt15.pdf` (Blanchette–Popescu–Traytel, *ICFP'15*) | 78,231 | **Clean** — cites Thm. 2.16 (`corecFlex`) only; ack + ref `[38]`. |
| `lipics_csl2023_4.pdf` (Sangiorgi, *CSL'23* invited talk) | 20,924 | **Clean** — ref `[18]` only. |

*(Prior scans reported by `scout-4` in `TARGET.md` covered `1405.0854`, `1406.2066`, `1712.08526`, and `1703.07574` — not duplicated here.)*

## 4. Mandatory Registries

| Registry | Exact Query | Status / Hits | Assessment |
|---|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`, `rc=0`) | `1307.2538` | `{}` | Clean |
| `isitsolved.com` | `Milius` | `{}` | Clean |
| `isitsolved.com` | `abstract GSOS` | `{}` | Clean |
| `isitsolved.com` | `LMCS-9(3:28)2013` | `{}` | Clean |
| `isitsolved.com` | `completely iterative` | `open:2, program:2, report:140` | Top 20 unrelated (`IIS-O-7089` CKA, Collatz, Erdős, etc.) |
| `isitsolved.com` | `completely iterative algebra` | `open:2, report:36` | 0 hits matching `milius\|gsos\|cia\|iterative algebra\|schwencke\|coalgebra` in CLI's 20-line output (truncated residual disclosed) |
| `lefttosolve.com` | `1307.2538` | `200`, `total=40` | Substring FPs (`mo-253831`, `mo-149096`, `mo-253815`) |
| `lefttosolve.com` | `Milius` | `200`, `total=0` | Clean |
| `hexagonmath.org` | `1307.2538` / `Milius` | `200`, `0` / `0` | Clean |
| `zenodo.org` | `1307.2538` / `Milius` | `200`, `0` / `134` | `Milius` top hits unrelated (`Hystrix`, LMCS overlay paper, etc.) |
| `hal.science` | `1307.2538` / `Milius` | `200`, `0` / `0` | Clean |
| `datacite.org` | `1307.2538` / `LMCS-9-3-28` / `LMCS-9(3:28)2013` | `HTTP 0` timeout | Disclosed residual |
| `figshare.com` (POST) | `1307.2538` / `Milius completely iterative` | `200`, `5` (unrelated) / `0` | Clean |
| `GitHub` repos | `1307.2538` | `200`, `total_count=0` | Clean |
| `GitHub` issues | `1307.2538` / `Milius` | `200`, `0` / `1` | `jwiegley/category-theory#1534` (`2026-12-09`, open): Mathlib gap report referencing UniMath `CompletelyIterativeAlgebras.v` / Milius 2005 *I&C*, **not** Remark 3.7(3). |

## 5. Web Searches (`search_web`, 8 queries)

1. `"Adámek" "Milius" "Moss" "Fixed points of functors" "abstract GSOS" OR "Remark 3.7" OR "arbitrary cia"` — 0 prior resolutions.
2. `"Rot" "Bonsangue" "Structural congruence for bialgebraic semantics" "completely iterative" OR "cia" OR "Milius"` — 0 prior resolutions.
3. `"arbitrary cia" OR "arbitrary completely iterative algebra" ("GSOS" OR "Theorem 3.5" OR "Theorem 3.6" OR "Milius")` — 0 prior resolutions.
4. `"1307.2538" OR "LMCS-9(3:28)2013" "completely iterative" ("Remark 3.7" OR "open problem" OR "counterexample" OR "split epi")` — 0 prior resolutions.
5. `"Abstract GSOS Rules and a Modular Treatment of Recursive Definitions" "CALCO" OR "CMCS" OR "FOSSACS" OR "LICS" OR "MFPS" OR "doi"` — confirmed *LMCS* `9(3:28)2013` / `1307.2538`.
6. `"Milius" "Moss" "Schwencke" "Abstract GSOS" "2010" OR ... OR "2016"` — 0 follow-up resolutions.
7. `"Milius" "Moss" "arbitrary cia" OR "completely iterative algebra" "split epi" OR "surjective"` — 0 prior resolutions (only generic tree-monad presentations).
8. `"Compositional and Effectful Recursive Specification Formats" "Schwencke" ("arbitrary cia" OR "open problem" OR "Theorem 3.5" OR "Theorem 3.6" OR "Remark" OR "counterexample" OR "surjective")` — 0 resolutions surfaced in snippet index.

## 6. Disclosed Residuals (Priority Order for Gate 3)

1. **Highest priority — Schwencke (2013) PhD thesis PDF timeout:** `doi:10.24355/dbbs.084-201407080928-0` (`W2790756071`), `https://publikationsserver.tu-braunschweig.de/servlets/MCRFileNodeServlet/dbbs_derivate_00035070/Dissertation_Schwencke.pdf` returned `HTTP 0` (timeout). As co-author's thesis citing *FoSSaCS'10*, this is the single most likely place Remark 3.7(3) could have been revisited.
2. **HAL OA citer PDF timeouts (`HTTP 0`, 25s):**
   - `hal-03694381` (Pous–Rot–Turkenburg *CMCS'22*, `10.1007/978-3-031-10736-8_7`)
   - `hal-01446036` (Winter *CMCS'16*, `10.1007/978-3-319-40370-0_8`)
   - `hal-01442222v1` (Pous–Rot *FoSSaCS'17*, `10.1007/978-3-662-54458-7_7`)
   - `hal-01647063` (Sangiorgi *TOCL'17*, `10.1145/2971339`)
   - `hal-01089205` (Sangiorgi *POPL'15*, `10.1145/2676726.2676965`)
   - `hal-01227569v1` (Sangiorgi *LNCS'15*, `10.1007/978-3-319-25150-9_5`)
   - Not reached before cancelling stalled HAL download batch: `hal-02393949` (Pous–Sangiorgi *FACS'19*), `hal-01599167` (Blanchette–Bouzy–Lochbihler *FoSSaCS'17*).
3. **Paywalled / unread citers:**
   - `Adámek–Milius–Moss 2018` (*JLAMP*, `10.1016/j.jlamp.2017.11.003`) — note: also check their monograph *Initial Algebras and Terminal Coalgebras: The Theory of Fixed Points of Functors* (if published/drafted).
   - `Rot–Bonsangue 2016` (*JLAMP*, `10.1016/j.jlamp.2016.08.001`).
   - `Goncharov–Rauch–Schröder 2015` (*ENTCS*, `10.1016/j.entcs.2015.12.012`).
   - `Bizjak–Birkedal 2018` (*TCS*, `10.1016/j.tcs.2018.02.012`).
   - `Biendarra–Blanchette–Bouzy 2017` (`10.1007/978-3-319-66167-4_1`).
   - `Klin 2011` (*TCS*, `10.1016/j.tcs.2011.03.023`, cites *FoSSaCS'10*).
   - `CorpusId:124543006` (listed in `TARGET.md`; unreachable while `S2` returns `429`).
4. **Rate-limited / timed-out / gated sources:** `Crossref` `429`, `S2` `429`, `DataCite` `HTTP 0` timeout, `DBLP`/`ECCC` (Anubis PoW, skipped), `isitsolved` CLI 20-line truncation for `'completely iterative algebra'` (`open:2, report:36`).
5. **Minor near-miss note:** `watch-2` confirms `OpenAlex` `W2005133733` shows `22` total citations (`21` returned by `filter=cites:`); the missing 1+ citation plus `S2=27` difference are partially bridged by `OCv2` (`CSL.2023.4`) and may overlap `CorpusId:124543006` / conference-vs-journal merges.
