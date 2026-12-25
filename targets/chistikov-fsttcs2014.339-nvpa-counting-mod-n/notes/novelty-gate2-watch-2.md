# Gate 2 Novelty Check — `chistikov-fsttcs2014.339-nvpa-counting-mod-n` (`watch-2`)

- **UTC:** `2026-12-24T18:59Z`
- **Verdict:** **PASS** (0 prior settlements or collisions found; `watch-2` excluded from Gate 3)
- **Target:** Dmitry Chistikov, *"Notes on Counting with Finite Machines"*, *FSTTCS 2014*, LIPIcs Vol. 29, pp. 339–350, `doi:10.4230/LIPIcs.FSTTCS.2014.339` — Section 6 ("Open questions"), Question 3, p. 349.

## Primary Source & License Verification (VoR PDF)
- Downloaded LIPIcs VoR PDF directly (`HTTP 200`, `481,636 B`, 12 pages) from `https://drops.dagstuhl.de/storage/00lipics/lipics-vol029-fsttcs2014/LIPIcs.FSTTCS.2014.339/LIPIcs.FSTTCS.2014.339.pdf` and extracted pages 1, 8–12 via Swift `PDFKit`.
- **License:** `© Dmitry Chistikov; licensed under Creative Commons License CC-BY` (also archived verbatim as CC BY 3.0 with a 1-page cover sheet in Warwick WRAP: `http://wrap.warwick.ac.uk/97742`, `doi:10.82444/warw.33750928`, Figshare ID `33750928`, 13 pages, `820,155 B`).
- **Verbatim statement verified (p. 349, §6 Question 3):**
  > "3. What is the state complexity of recognizing the language $\{a^{tn}b^{tn} : t = 0, 1, 2, \ldots\}$ with nondeterministic visibly pushdown automata?"
  (VPA definition §5 p. 346 and Theorems 6 & 7 pp. 346–347 also match `TARGET.md` verbatim; note `a \in \Sigma_{\mathrm{call}}`, `b \in \Sigma_{\mathrm{ret}}`, no $\varepsilon$-transitions.)
- **Journal extension / author thesis check:** No journal extension found (Warwick WRAP `2018` PDF confirmed to be the unchanged 2014 LIPIcs VoR; Chistikov–Martyugin–Shirmohammadi *JALC* 2019 `hal-02411524` is a distinct paper on synchronizing automata over nested words). Note: Chistikov's Candidate of Sciences thesis (MSU) predates FSTTCS 2014 (per search results, supervised by A. Voronenko; unrelated).

## Local Dedup
- `tools/novelty_grep.py "FSTTCS.2014.339" "chistikov" "Chistikov" "NVPA" "a^{tn}" "339-350" "counting modulo" "visibly pushdown" "nested word"` across `616` snapshot files: `15` lines, **0 hits** for Open Question 3 or `FSTTCS.2014.339` (hits are `chistikov-1510.05460` one-counter pumping constant, `Chistikov et al. LMCS 2022` big-O, `IIS-C-6405` counting mod prime PHP, `IIS-C-6212` pushdown module checking, `IIS-O-7061` TC0/NC1 dichotomy for VPL).

## Citation Graph & OA Full-Text Scans
- **Semantic Scholar (`DOI:10.4230/LIPIcs.FSTTCS.2014.339`):** `HTTP 200`, `citationCount=2`, **`2/2` citers retrieved & scanned**:
  1. Yakaryılmaz & Montoya (2015), *"On discerning strings with finite automata"*, *CLEI 2015*, `doi:10.1109/CLEI.2015.7360021` (S2 `CLOSED`). Found expanded version **Belovs–Montoya–Yakaryılmaz, `arXiv:1602.07967`** (*IJFCS* 2017, *"On a Conjecture by Christian Choffrut"*). Scanned full e-print (`45,353 B`, 2 `.tex`/`.bbl` files): **0 hits** for `chistikov`, `visibly`, `nvpa`, `vpa`, `pushdown`, `a^{tn}`, `fsttcs`, `notes on counting`.
  2. Chistikov, Czerwiński, Hofman, Pilipczuk, Wehar (2015 / *LMCS* `15(1:19)2019`), *"Shortest Paths in One-Counter Systems"*, `arXiv:1510.05460`. Scanned full e-print (`77,098 B`, `.tex`/`.bbl`): **0 hits** for VPA/NVPA/`a^{tn}`; cites `[Chistikov14]` strictly for $\Theta(\sqrt{n})$ one-counter automata counting to $n$.
- **OpenCitations (`OCv2`):** `HTTP 200`, `0` citations.
- **Crossref:** `DOI` `HTTP 404` (expected for LIPIcs); bibliographic query returned **`HTTP 429`**, stopped immediately.
- **OpenAlex:** Skipped (`$0` daily budget exhausted until `2026-12-25T04:40Z`).
- **Additional OA full-text scan:** `hal-02411524` (Chistikov–Martyugin–Shirmohammadi, *JALC* 2019, *"Synchronizing Automata over Nested Words"*, `863,626 B`, 32 pages extracted via Swift `PDFKit`): **0 hits** for `a^{tn}` / `sqrt` / Open Question 3 (cites `FSTTCS 2014` only in passing for $O(\log n)$-state NWA counting feature).

## Mandatory Registries (7/7 checked)
1. **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail`): `chistikov` (`2` outclaims = `IIS-C-6213` only), `nvpa` (`0`), `visibly pushdown` (`IIS-O-7061`, `IIS-C-6212`), `nested word` (unrelated reports), `counting mod` (unrelated) — **0 hits**.
2. **`lefttosolve.com`:** `q=chistikov` (`0/0`), `q=visibly pushdown` (`vpl-in-ac0-decidable`, `arxiv-2604.22375` VPL in groups) — **0 hits**.
3. **`hexagonmath.org`:** `/search?q=chistikov` (`HTTP 200`, 1 match = *"A rational polytope whose rational extension complexity exceeds its real extension complexity"* citing Chistikov–Kiefer–Marušić–Shirmohammadi–Worrell) — **0 hits**.
4. **`zenodo.org`:** `q="Chistikov" AND ("visibly pushdown" OR "NVPA" OR "FSTTCS.2014.339" OR "Notes on Counting")` -> `0` hits.
5. **`HAL` (`api.archives-ouvertes.fr`):** `q=Chistikov AND ("visibly pushdown" OR "NVPA" OR "Notes on Counting" OR "FSTTCS")` -> `1` hit (`hal-02411524`, scanned clean above).
6. **`DataCite`:** `2` hits: `10.4230/lipics.fsttcs.2014.339` (source paper) and `10.82444/warw.33750928` (Warwick WRAP deposit of same 2014 VoR, verified above).
7. **`Figshare` (`POST /v2/articles/search`):** `"Notes on Counting with Finite Machines"` -> `1` hit (`33750928`, same WRAP deposit); `"visibly pushdown" "state complexity"` -> `0` hits.
8. **`GitHub` REST API:** `repos "visibly pushdown" chistikov` (`0`), `repos "FSTTCS.2014.339"` (`0`), `issues "Notes on Counting with Finite Machines"` (`0`), `issues "FSTTCS.2014.339"` (`0`), `issues "visibly pushdown" "a^{tn}"` (`1` unrelated `taco-jpg/p196-algorithm#476`). (`gh` CLI not on `PATH` in this shell; unauthenticated GitHub code search not run.)

## arXiv API & Web Alias Checks
- **arXiv API (`HTTP 200` on all 7 queries):** `all:"Notes on Counting with Finite Machines"` (`0`), `all:"visibly pushdown" AND all:"state complexity" AND (all:"sqrt" OR all:"counting" OR all:"modulo")` (`0`), `au:Chistikov AND (all:"visibly pushdown" OR all:"counting")` (`2` unrelated: `2103.05087v1`, `1411.0659v2`), `all:"input-driven pushdown" AND all:"state complexity"` (`0`), `all:"discerning strings" AND au:Yakaryilmaz` (`0`), `all:"nested word" AND all:"state complexity" AND all:"counting"` (`0`), `all:"visibly pushdown" AND all:"state complexity"` (`0`), `all:"nested word automata" AND all:"state complexity"` (`0`), `all:"Chistikov" AND all:"339"` (`0`), `au:Okhotin AND (all:"input-driven" OR all:"visibly pushdown")` (`2` unrelated: `2012.03395v1`, `2103.04079v1`).
- **`search_web` (14 queries):** Covered `"Chistikov" "FSTTCS" 2014`, `"visibly pushdown"|"NVPA" "state complexity" "sqrt(n)"|"counting"|"modulo"`, `"a^{tn} b^{tn}"`, `"Yakaryılmaz" "Montoya" "discerning strings"`, Okhotin/Salomaa/Pighizzini/Holzer/Kutrib, `input-driven pushdown`, `unambiguous input-driven pushdown automata` (*TCS* 2015, determinization/complementation/homomorphism $2^{\Theta(n^2)}$ blow-ups — distinct), `Salomaa 2011 I&C`, Chistikov Warwick publications, `site:arxiv.org "visibly pushdown" "state complexity"`, unary NVPA. **0 hits** settling Open Question 3.

## Disclosed Residuals for Gate 3
1. **`OpenAlex`:** Skipped (`$0` daily budget until `2026-12-25T04:40Z`); re-check citers of `10.4230/LIPIcs.FSTTCS.2014.339` once reset (especially since S2 returned only 2 citers vs possible additional unindexed workshop/thesis citations).
2. **`Crossref` bibliographic query:** Returned `HTTP 429` (stopped immediately); `DOI` returned `404` (LIPIcs).
3. **Paywalled / closed sources not scanned in full:**
   - Exact IEEE *CLEI 2015* PDF (`doi:10.1109/CLEI.2015.7360021`, Yakaryılmaz–Montoya 2015; expanded `arXiv:1602.07967` *was* scanned clean).
   - Okhotin & Salomaa *TCS* 2015 (*"Descriptional complexity of unambiguous input-driven pushdown automata"*) and *JCSS* 2017 (*"State complexity of operations on input-driven pushdown automata"*) and *SIGACT News* 2014 survey (abstracts/summaries checked clean; full texts paywalled).
4. **GitHub code search:** Unauthenticated code search requires a token (`gh` CLI not in shell `PATH`); repos + issues searches ran clean.
5. **ECCC / DBLP:** Skipped (Anubis PoW).
