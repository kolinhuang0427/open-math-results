# Gate 2 Independent Novelty & Literature Receipt — `eberhart-hirschowitz-seiller-lmcs2017-pi-sheaf-model`

- **Checker:** `watch-3` (Flash lane, independent of `scout-3`; **`watch-3` is excluded from Gate 3 on this target**)
- **Timestamp (UTC):** `2027-01-01T22:24:26Z`
- **Target:** Clovis Eberhart, Tom Hirschowitz, and Thomas Seiller, *"An intensionally fully-abstract sheaf model for $\pi$ (expanded version)"*, *Logical Methods in Computer Science* **13**(4:9):1–76 (`2017-11-15`), `doi:10.23638/LMCS-13(4:9)2017`, `arXiv:1710.06744v3`, `lmcs:4007` (precursor: *CALCO 2015*, `10.4230/LIPIcs.CALCO.2015.86`, `arXiv:1310.4306`). Section 7.4, Example 7.41 & Definition 7.42 (VoR PDF pp. 64–65): exotic *"never loses the ability to tick"* pole $\bot$ vs. fair testing equivalence $\sim_f$. See [TARGET.md](../TARGET.md).
- **Verdict:** **`G2_PASS`** (`0` duplicates, `0` errata/retractions, `0` prior resolutions of $\sim_\bot$ vs. $\sim_f$ found across checked APIs, `7/7` OA citers, `5/5` S2 citers, `1/1` OCv2 citer, HAL, Zenodo, and web search; Eberhart 2018 PhD thesis `tel-02147264v1` and two 2024 HDRs are HAL Anubis-gated residuals).
- **OpenAlex budget:** `1` billed query (`filter=cites:W3099205799&include_xpac=true&per-page=200`), plus free single-DOI lookups (`cu=0`). Live `x-ratelimit-remaining=702` (`limit=1000`).

## 1. Local Deduplication & Primary-Source Verification

- **Local repos/ledgers:** `targets/` (`0` duplicates), `RESULTS.md` (`0` collisions — only unrelated Alexander–Hirschowitz theorem and a passing `EberhartK19` residual mention in `klin-fsttcs2016.14`), `CONTESTED.md` (`0` hits), `../open-conjectures` (`0` hits), `tools/novelty_grep.py` (`0` hits for `1710.06744` and `Eberhart`), `tools/isitsolved_watch.py` (`Eberhart`, `Seiller`: empty; `Hirschowitz`: unrelated SHGH conjecture; `fair testing`: unrelated coin/dice/queue reports), `eulersolve.org` (`HTTP 200`, `0` hits).
- **VoR & Landing Page:** `https://lmcs.episciences.org/4007` (`HTTP 200`, `57,359` B): `0` hits for `errat`/`retract`/`corrig`/`withdraw`. Downloaded `https://lmcs.episciences.org/4007/pdf` (`HTTP 200`, `837,934` B): SHA-256 `3ef50f184fb19766f04a37c1d07bb25c6c156fea5f7a40fe62a5cb8f9263dc02` — exact match to [TARGET.md](../TARGET.md).
- **License metadata verified:** Episciences landing page, CrossRef (`am`/`vor`/`tdm`), and `arXiv:1710.06744v3` all list `https://arxiv.org/licenses/nonexclusive-distrib/1.0`.
- **arXiv primary source (`tools/arxiv_fetch.py`):** `arXiv:1710.06744` remains at **`v3`** (`[v1] 2017-10-18`, `[v2] 2017-10-23`, `[v3] 2017-11-14`, `Journal-ref: LMCS 13(4) Nov 15, 2017, lmcs:4007`). Note: HAL record `hal-01609945` erroneously lists `arxivId_s=1710.08122` (checked via `arxiv_fetch.py abs`: unrelated *Differential Galois theory and mechanics*).

## 2. Citation Graph & Preemption Checks

- **CrossRef (`10.23638/LMCS-13(4:9)2017`):** `HTTP 200`, `is-referenced-by-count=2`, `issued=2017-11-15`, `update-to=None`.
- **OpenCitations v2 (`doi:10.23638/LMCS-13(4:9)2017`):** `HTTP 200`, `1` citer (`doi:10.70930/tac/4btyrwft`, *TAC* 2019 — scanned below).
- **Zenodo (`1710.06744`):** `HTTP 200`, `total=0`.
- **zbMATH Open API:** `URLError` (self-signed certificate in chain; not bypassed, residual below).
- **OpenAlex `W3099205799` (*LMCS* 2017 merged with `arXiv:1710.06744`, `include_xpac=true`, `7/7` returned, `OA_rem=702`):**
  - `[1]` Tsukada–Asada–Hirata (`arXiv:2604.26829`, `2026-04-29`, *Full Definability in a Profunctorial Model*, eprint `.src` scanned): `2` passing intro citations (`Eberhart2017`, `Eberhart2018`); `0` hits for `fair testing`, `exotic`, `pole`, `tick`, or `heartsuit`.
  - `[4]` Beohar–Küpper (`arXiv:1909.01796`, *ENTCS* 2019, *Bisimulation Maps in Presheaf Categories*, eprint `.src` scanned): `0` hits for all 7 keywords — disjoint.
  - `[5]` Eberhart–Hirschowitz (*TAC* **34**(19), 2019, `tac_34_19.pdf` `701,089` B zlib-scanned): `fairtesting=1` (ref `[18]` Hirschowitz 2014 CCS only), `tick=1` (substring of `"stick"`), `0` hits for `exotic`, `pole`, `neverloses`, `incomparable`, `strictlyfiner` — disjoint.
  - `[7]` Kenan Oggad (`arXiv:2603.01056`, `2026-03-01`, *A Classifying Topos for the Spectrum of Equivalences*, eprint `.src` scanned): `9` hits comparing Grothendieck topologies; `0` hits for `fair testing`, `exotic`, `pole`, `tick`, or `heartsuit` — disjoint.
  - `[2]` Thomas Seiller (2024 HDR, `tel-04616661v1`), `[3]` Pierre Clairambault (2024 HDR, `tel-04523273`), and `[6]` **Clovis Eberhart (2018 PhD thesis, `tel-02147264v1`, *"Categories and String Diagrams for Game Semantics"*, `2018-06-22`)**: all three returned HAL Anubis anti-bot HTML pages (`Making sure you're not a bot!`, not bypassed; residuals below).
- **Semantic Scholar (`10.23638/LMCS-13(4:9)2017`, `HTTP 200`, `5/5` citations; `arXiv:1710.06744` `HTTP 429`):** adds Hirschowitz 2016 HDR (`books/hal/Hirschowitz16`, predates 2017 VoR) and LIMD 2019 team activity report (`CorpusId 221808345`); other 3 overlap OA (`2603.01056`, `1909.01796`, `TAC 2019`).
- **Extra arXiv TeX scan:** Eberhart–Hirschowitz–Seiller (`arXiv:1711.10860`, *LICS 2018*, *"What's in a game? A theory of game models"*, eprint `.src` scanned): `0` hits for `fair testing`, `exotic`, `pole`, `tick`, `heartsuit`, `1710.06744`, `7.41`, or `7.42`.

## 3. HAL API & Web Search (2017–2026)

- **HAL API (`HTTP 200`):** `hal_eb` (`numFound=8`: known 2015–2019 papers/thesis `hal-01609945`, `hal-00873626`, `hal-01372582`, `tel-02147264`, `hal-01634162`, `hal-01715405`, `hal-02274815`, `hal-01527171`; zero 2020–2026 items); `hal_hs` (`numFound=30`: relevant entries are the same 2012–2018 game-semantics papers plus unrelated `hal-04583895` 2025 operational game semantics and `hal-05452748` 2026 tropical geometry; remaining are unrelated sociology/labour-history noise).
- **Web search (9 queries):** Checked Eberhart's PhD thesis (`group-mmm.org`, `tel-02147264`, non-HAL mirror search), Eberhart/Hirschowitz/Seiller 2018–2026 follow-ups, `"never loses the ability to tick"`, `"exotic, yet perhaps relevant pole"`, `"Definition 7.42"`, and `LMCS-13(4:9)2017` / `1710.06744`. Note Hirschowitz (*LMCS* **10**(4:2), 2014) discusses fair testing in CCS (*"never loses the ability to perform tick"*), predating this 2017 $\pi$-calculus exotic-pole question. Zero prior remark or resolution of $\heartsuit.0 \sim_\bot 0$, incomparability, or $\sim_\bot = \sim_f$ on $\heartsuit$-free terms surfaced.

## 4. Explicit Residuals

1. **HAL Anubis anti-bot gates (not bypassed — highest-priority G3 residual):** Clovis Eberhart's 2018 PhD thesis (`tel-02147264v1`, `10.70675/77200150z215az474az87efz14656ede0998`), Thomas Seiller's 2024 HDR (`tel-04616661v1`), and Pierre Clairambault's 2024 HDR (`tel-04523273`). No non-HAL mirror of Eberhart's thesis PDF was surfaced by web search.
2. **Other API / tooling limits:** zbMATH Open API failed TLS verification (self-signed certificate in chain; not bypassed); Semantic Scholar `arXiv:1710.06744` lookup `HTTP 429` (DOI lookup succeeded, `5/5`); `dblp.org` not probed (Anubis PoW); no `gh` CLI code search run; `zlib` literal-string extraction only for `tac_34_19.pdf` (`pdftotext` unavailable); Hirschowitz 2016 HDR (`books/hal/Hirschowitz16`) and LIMD 2019 report unread; non-citing concurrency/game-semantics literature outside indexed citations.
