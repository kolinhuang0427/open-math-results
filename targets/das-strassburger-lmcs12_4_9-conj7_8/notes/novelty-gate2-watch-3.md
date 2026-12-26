# Gate 2 Novelty Check — `das-strassburger-lmcs12_4_9-conj7_8`

- **Checker:** `watch-3` (independent of `audit-4`; **`watch-3` is excluded from Gate 3 on this target**)
- **UTC window:** `2026-12-26T05:34:47Z` – `2026-12-26T05:40:45Z` (queries & PDF scans verified; receipt written immediately after)
- **Verdict:** **`CLEAR`** (no prior proof or counterexample found to Conjecture 7.8 of Das & Straßburger, *LMCS* **12**(4:9), 2016, nor to the stronger theorem removing hypothesis `(*)`)
- **Claimed result checked (`#3870`):** For every sound nontrivial constant-free negation-free linear inference $s \to t$, $\#_\wedge(s) \ge \#_\wedge(t)$, and equality implies $s \xrightarrow{*}_\mathsf{s} t$ modulo AC without assuming $(*)$.

## 1. Primary Source, VoR Verification, Precursor & Sibling Check

- **VoR landing:** `https://lmcs.episciences.org/2621` — `HTTP/2 200` (`Date: Sat, 26 Dec 2026 05:34:56 GMT`).
  - Title: *On linear rewriting systems for Boolean logic and some applications to proof theory*
  - Authors: Anupam Das (ORCID `0000-0002-0142-3676`), Lutz Straßburger
  - DOI: `10.2168/LMCS-12(4:9)2016`; Source: `arXiv:1610.08772` (`v4`); Secondary volume: *Selected Papers of TLCA 2015*
  - Dates on landing page: `Submitted on: May 5, 2016`, `Accepted on: December 28, 2016`, `Published on: April 27, 2017` *(note: PDF p. 1 header reads `Published Dec. 28, 2016`)*
  - License: landing page `arXiv.org - Non-exclusive license to distribute`; PDF p. 1 footer `© A. Das and L. Straßburger / Creative Commons`
  - Errata / corrigendum / revised version: **0** found on landing page
- **VoR PDF:** `https://lmcs.episciences.org/2621/pdf` — `530,691` bytes, `27` pp., `79,423` UTF-8 B / `76,873` chars extracted (`PDFKit`), SHA-256 `fb24617969eea0bebc0f1f04c04f0935ba222a8410e78afe83b1a036148b6762` (exact match to `TARGET.md`).
- **Verbatim statement confirmed (visual check of PDF p. 19):**
  > **Conjecture 7.8.** If $s \to t$ is sound, nontrivial, satisfies $(*)$ and $\#_\wedge(s) \le \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$.
- **Conference precursor (no paywalled journal extension):**
  - `[DS15]` Anupam Das and Lutz Straßburger, *No complete linear term rewriting system for propositional logic*, *RTA 2015*, LIPIcs **36**, pp. 127–142, `doi:10.4230/LIPIcs.RTA.2015.127`, `hal-01236948`, `Zbl 1366.68112` (OA PDF scanned — contains the earlier **Conjecture 44**, p. 140, with `#_∧(s) = #_∧(t)`).
  - *LMCS* **12**(4:9) is the diamond-OA extended journal version of `[DS15]`. Zero later paywalled journal extension exists.
- **Sibling check across all `targets/*/TARGET.md`:** Regex scan for `LMCS-12(4:9)`, `lmcs.episciences.org/2621`, `1422611`, `2111.05209`, `LMCS-19(2:11)`, `Das\b`, `Straßburger`, `Strassburger`, `linear rewriting`, `linear inference`, `No-mix`, `Conjecture 7.8` returned **0 siblings**. Hits checked: `bruscoli-0709.1201-ks-cocontraction` (different open problem: `KS` vs `aSKS` p-simulation), `das-tr15-100-obdd-gi` (different author, Bireswar Das), `sagan-2205.14078-conj7.5` (`q`-Stirling Conjecture 7.8), `kazda-1602.03124-deltamatroid-tutte-berge` (`No-Mixed-2-Flip` lemma).

## 2. Citation Graph & Bibliographic APIs

- **`OpenAlex` (`HTTP 200`, `0` `429`):**
  - Target `W2963630487` (`10.2168/lmcs-12(4:9)2016`, `pub_date: 2017-04-27`): metadata `cited_by_count=19` (`counts_by_year`: 2025:`4`, 2024:`1`, 2023:`1`, 2022:`3`, 2021:`2`, 2020:`2`, 2019:`2`, 2018:`2`, 2017:`2`); `filter=cites:W2963630487` returned **15** works (4-record discrepancy noted in §5 residuals):
    1. `W4415130804` (2025) Kudzman-Blais, *Linearly Distributive Fox Theorem*, `arXiv:2506.02180v3` — **PDF scanned**
    2. `W4404974316` (2024) Japaridze, *A Propositional Cirquent Calculus for Computability Logic*, `arXiv:2406.05879v2` — **PDF scanned**
    3. `W3213267890` (2023) Das & Rice, *Enumerating Independent Linear Inferences*, `LMCS 19(2:11)` / `arXiv:2111.05209` — **PDF scanned** (§7.0.3 confirms open!)
    4. `W3110522991` (2022) Acclavio, Horne & Straßburger, *An Analytic Propositional Proof System on Graphs*, `LMCS 18(4:1)` — **PDF scanned**
    5. `W3196962987` (2022) Japaridze & Lamichhane, *Cirquent Calculus in a Nutshell* — **PDF scanned**
    6. `W7223737166` (2022) Nguyên & Straßburger, *BV and Pomset Logic Are Not the Same*, `CSL 2022.32` — **PDF scanned**
    7. `W3183446349` (2021) Das & Rice, *New Minimal Linear Inferences in Boolean Logic Independent of Switch and Medial*, `FSCD 2021.14` — **PDF scanned**
    8. `W3032692372` (2020) Acclavio, Horne & Straßburger, *Logic Beyond Formulas*, `LICS 2020` — **PDF scanned**
    9. `W3020532926` (2020) Calk, Das & Waring, *Beyond formulas-as-cographs*, `arXiv:2004.12941` — **PDF scanned**
    10. `W2969458924` (2019) Ralph & Straßburger, *Towards a Combinatorial Proof Theory*, `TABLEAUX 2019` — **PDF scanned**
    11. `W2966315061` (2019) Heijltjes, Hughes & Straßburger, *Intuitionistic proofs without syntax*, `LICS 2019` — **PDF scanned**
    12. `W2811365892` (2018) Acclavio & Straßburger, *From Syntactic Proofs to Combinatorial Proofs*, `CADE/TABLEAUX 2018` — **PDF scanned**
    13. `W2793746179` (2018) Schuster & Wessel, *Suzumura consistency, an alternative approach* (unrelated, economics/order theory)
    14. `W2737894049` (2017) Japaridze, *Elementary-base cirquent calculus I*, `arXiv:1707.04823` — **PDF scanned**
    15. `W2724330153` (2017) Bruscoli & Straßburger, *On the Length of Medial-Switch-Mix Derivations*, `WoLLIC 2017` — **PDF scanned**
  - `Das–Rice 2023` (`W3213267890`, `10.46298/lmcs-19(2:11)2023`): `cc=0`, `cites:W3213267890` = **0**.
  - `Das–Rice FSCD 2021.14` (`W3183446349`): **6/6** citers checked (`W4400210525` Acclavio IJCAR 2024 `arXiv:2305.12975` **PDF scanned**; `W4400211218` modal interpolation; `W4400211170` IJCAR 2024 proc.; `W3213267890`; `W3110522991`; `W7223737166`).
  - `RTA 2015` precursor (`W2279916621`, `cc=6`): **5/5** returned citers all already covered above.
  - `Das 2013` (`W25034683`, `cc=14`): **13/13** returned citers inspected (adds `W7151746636` 2023 *Flux combinatoires* thesis & `W4297809238` Omidvar–Straßburger WoLLIC 2022 — see residuals).
  - Hop-2 citers: `acclavio_lmcs22` (`9/9`), `bruscoli17` (`5/5`), `acclavio_arx20` (`11/11`), `strass_csl27` (`0`). New relevant leads `W4365517271` (Lyon & Ostropolski-Nalewaja, `arXiv:2304.05697v3`, 2026), `W4225079164` (`FSCD 2022.19`), `W4226187705` (`FSCD 2022.22`), `W4312076504` (Nguyên & Straßburger, `LMCS 19(4:25)2023` / `arXiv:2209.07825`) — **all PDF-scanned**.
  - Author publication lists (`OpenAlex`):
    - **Anupam Das (`A5089810498`, `>2020`, `29/29`)**: no follow-up on Conjecture 7.8 after `LMCS 19(2:11)2023`.
    - **Lutz Straßburger (`A5106497188`, `>2020`, `27/27`)**: recent `2025–2026` works checked (`FSCD 2026.3`, `arXiv:2505.13284v2`, `arXiv:2505.20009v1`, `arXiv:2607.23798`, `arXiv:2611.21157`) — **all PDF-scanned**.
    - **Alex Rice (`A5067017084`, all `13/13`)**: moved to ∞-categories / Agda / quantum programs; no linear-inference follow-up after `2023`.
  - Keyword searches (`ds16_search`, `dr21_csl`, `lin_inf_search`, `conj78_search`, `conj_count_search`, `oa_acclavio_lin`, `oa_dr21_citers_search`): 0 hits solving Conjecture 7.8.
- **`OpenCitations`:** `OCv2` `ds16`=`11` (all covered by OpenAlex/scanned), `dr23`=`0`, `rta15`=`6`, `das13`=`3`, `fscd21`=checked; `OC Meta v1` `ds16`/`dr23`/`rta15`=`200`.
- **`Crossref`:** `ds16_doi` `200` (metadata/license confirmed); `dr23_doi` `429` (**stopped immediately**).
- **`Semantic Scholar`:** `ds16` `200` (`cc=15`, all 15 covered by OpenAlex/scanned); `dr23` `429` (**stopped immediately**).
- **`zbMATH Open API` (via system `curl -g -sSL`, default TLS):**
  - `doc/6703928` (`Zbl 1445.03069`, target *LMCS* 2016, `refs=35`, `200`)
  - `doc/7731922` (`Zbl 1580.03031`, Das–Rice *LMCS* 2023, `refs=35`, `200`)
  - `doc/7700619` (`Zbl 1541.03170`, Das–Rice *FSCD* 2021, `200`)
  - `ti:"No complete linear term rewriting system"` → `doc/6744195` (`Zbl 1366.68112`, *RTA* 2015, `200`)
  - `"linear inferences" Boolean` → `4` hits (only `6703928`, `7731922`, `7700619`, FSCD 2021 proceedings volume)
  - `"linear inference" switch` → `4` hits (only `7700619`, `7731922`, plus 2 unrelated finance/conflicting-license items)
  - `"number of conjunctions" Boolean` → `22` hits (all DNF/circuit complexity, 1968–1991)
  - `"Conjecture 7.8" "Strassburger"` / `au:Das au:Rice linear` → `404` (0 hits); `ds16_doi` / `das_strass` / `nontriv_lin` / `das13` → `502` or timeout (transient).

## 3. All 12 Mandatory Registries + `formal-math-studies` (`148` studies)

1. **`tools/novelty_grep.py`:** `10` lines across `6/778` files — all `Sagan–Swanson` `q`-Stirling Conjecture 7.8 (unrelated).
2. **`tools/isitsolved_watch.py query --no-fail`:** `Das`, `Strassburger` (`{}`), `linear inference`, `linear rewriting`, `Conjecture 7.8`, `LMCS-12(4:9)` (`{}`), `2111.05209` — 0 matches.
3. **`Palomar` (`watch/snapshots/watch-2/palomar_162.xml`):** 0 matches (only unrelated Bell nonlocality, Altman planar distances, affine conjunction decision lists).
4. **`mathdiscoveries.org/sitemap.xml`:** `200` (`546` URLs, `53,005` B) — 0 matches (43 broad keyword hits all unrelated).
5. **`HAL` (`api.archives-ouvertes.fr/search/`):** `200` across all 6 queries — `hal-01422611` (target), `hal-01236948` (RTA 2015), `hal-05914877` (`CSL 2027.18` *Interpolation via Generalized Splitting*, PDF scanned); 0 solving records.
6. **`Zenodo`:** `200` across all 6 queries — `17378830` (Samples 2025, LLM token streams) and `17453531` (Bucciarelli et al. 2025, $n$-dimensional Boolean algebra `nCL`) checked and unrelated; 0 matches.
7. **`Figshare` (`POST /v2/articles/search`):** `200` across all 4 queries — `0` hits for `linear rewriting Boolean logic`, `Strassburger linear`, `Anupam Das switch`; `11` unrelated bio/Boolean-network hits for `linear inference Boolean`.
8. **`DataCite` (`curl -g`):** `200` across all 5 queries — only `10.48550/arxiv.1610.08772`, `10.48550/arxiv.2111.05209`, `10.4230/lipics.fscd.2021.14`, and unrelated rewriting hits.
9. **`HexagonMath` (`/api/v1/works?q=...`):** `200` — `0` hits on `linear inference`, `linear rewriting`, `Strassburger`, `Anupam Das`, `switch medial`, `cograph Boolean`, `deep inference`, `boolean logic`, `proof theory`, `linear logic`, `switch rule` (sanity `"linear"` returned `200` with `works` array; `"cograph"`/`"combinatorial proof"` returned unrelated hits).
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`):** `200` across all 6 queries — 0 matching problems (`mo-404764` is an unrelated linear-logic axioms question).
11. **`arXiv` API:** `200` across all 6 queries (`0` `429`) — `all:"linear inference" AND all:Boolean` returned only `2111.05209v5` and `1610.08772v4`; `all:"Conjecture 7.8" AND all:Strassburger` returned `0`; `au:Strassburger` recent papers (`2607.23798v3`, `2505.20009v1`, `2209.07825v5`) all PDF-scanned.
12. **`GitHub` (`search/repositories` + `search/issues`):** `200` across all 4 queries — 0 matches (note `Mathnerd314/stroscot#11` unrelated compiler IR; `Janus-Fundamentum#241` unrelated).
13. **`formal-math-studies-catalog-2026-12-26.json` (`148` studies):** 0 matches.

## 4. Full-Text `PDFKit` Scans (`25` on-topic OA PDFs, verified in Python)

Excluded 1 mis-fetched unrelated file (`as22_flow`, `hal-03818230`, Paul Caro crystal-field physics, deleted). Across the **`25` relevant on-topic OA PDFs** (`23` distinct works counting `ahs20_lics`→`ahs22_lmcs` and `dr21_fscd`→`dr23_lmcs`, i.e., `22` distinct non-target works + target conference precursor `ds15_rta`):
- **Verified totals:** `25` PDFs, **`16,737,318` PDF bytes**, **`744` pages**, **`2,106,736` B UTF-8**, **`1,958,222` Python chars** (all clean on Conjecture 7.8):
  - `acc24_ijcar` (`arXiv:2305.12975v3`, `26` pp., SHA `f2b733d55bb6..646e`, `82,849` B / `77,150` ch) — 0 hits
  - `ahs20_arx` (`arXiv:2004.12941v1`, `47` pp., SHA `b9800339a071..08be`, `117,371` B / `114,066` ch) — cites `[DS15, DS16]` no-go theorem only
  - `ahs20_lics` (`LICS 2020`, `15` pp., SHA `bdc757fbb949..8b49`, `64,795` B / `62,628` ch) — bib only
  - `ahs22_lmcs` (`LMCS 18(4:1)`, `80` pp., SHA `6874cc3b5957..4f04`, `192,733` B / `181,836` ch) — linear homomorphisms context only
  - `as18_cade` (`CADE/TABLEAUX 2018`, `16` pp., SHA `d90d1b657ddc..e268`, `45,483` B / `42,809` ch) — bib only
  - `as25_ibv` (`arXiv:2505.13284v2`, 24 Apr 2026, `36` pp., SHA `105626a119e9..07fa`, `81,582` B / `65,373` ch) — 0 hits
  - `bgrs25_lics` (`arXiv:2505.20009v1`, `23` pp., SHA `eac50ba61ece..fc43`, `92,354` B / `87,013` ch) — 0 hits
  - `bs17_wollic` (`WoLLIC 2017`, `13` pp., SHA `1fc606163905..714d`, `26,415` B / `25,346` ch) — bib only
  - `dr21_fscd` (`FSCD 2021.14`, `19` pp., SHA `e65923a03d96..5352`, `63,196` B / `60,606` ch) — bib & nontriviality defs only
  - `dr23_lmcs` (`LMCS 19(2:11)`, `37` pp., SHA `fddf31c1dd62..5f1b`, `111,618` B / `106,202` ch) — **§7.0.3 (p. 29) explicitly keeps Conjecture 7.8 open:** *"None of the new 8 or 9 variable inferences presented in this work have this property, and it is indeed possible that each inference in $\mathcal{M}_{>3}$ always decreases the number of $\wedge$s."*
  - `ds15_rta` (`RTA 2015.127`, `17` pp., SHA `72f395cfaf02..35d1`, `50,986` B / `49,540` ch) — precursor **Conjecture 44** (p. 140)
  - `fscd22_19` (`FSCD 2022.19`, `19` pp., SHA `2c412d014ba8..a642`, `50,912` B / `48,380` ch) — 0 hits
  - `fscd22_22` (`FSCD 2022.22`, `25` pp., SHA `2cfc0a72d2f9..4721`, `69,653` B / `66,389` ch) — 0 hits
  - `hhs19_icp` (`LICS 2019`, `14` pp., SHA `b6e344c79799..6ad1`, `61,410` B / `58,559` ch) — bib only
  - `jap17_eb` (`arXiv:1707.04823v1`, `12` pp., SHA `52fc68eefccd..e7bf`, `49,295` B / `47,588` ch) — bib only
  - `jap24_cl` (`arXiv:2406.05879v2`, `20` pp., SHA `55a588e3aaab..3916`, `79,633` B / `76,378` ch) — bib only
  - `jl22_nut` (*Logical Investigations* 2022, `17` pp., SHA `41377e63af4d..7fd8`, `33,011` B / `32,086` ch) — bib only (ASCII-art circuit diagram hit `##`)
  - `kudzman25` (`arXiv:2506.02180v3`, 4 Sep 2026, `74` pp., SHA `0998410b60db..44d0`, `163,117` B / `143,621` ch) — cites `[18]` in intro context for medial/mix rules; `7.8. Lemma` is her own SLDC lemma
  - `lo26_horn` (`arXiv:2304.05697v3`, 3 Aug 2026, `41` pp., SHA `5def4578b30f..754d`, `167,336` B / `149,048` ch) — 0 hits
  - `ns22_csl` (`CSL 2022.32`, `17` pp., SHA `3c4f99ad9df8..545c`, `50,784` B / `48,053` ch) — bib only
  - `ns23_lmcs` (`LMCS 19(4:25)`, `60` pp., SHA `ffa8faad9273..9e5a`, `185,050` B / `178,037` ch) — 0 hits
  - `ralph19_cpt` (`TABLEAUX 2019`, `19` pp., SHA `f0507c0efe80..fbd6`, `39,957` B / `38,304` ch) — `[25, Theorem 7.8]` refers to Straßburger (2007) *RTA 2007* (medial), not DS16 Conjecture 7.8
  - `strass26_csl27` (`arXiv:2607.23798v3`, 2026, `45` pp., SHA `d87bc1429c00..5f73`, `89,130` B / `82,246` ch) — 0 hits
  - `strass26_fscd` (`FSCD 2026.3`, `24` pp., SHA `dc2458db703f..6b32`, `73,126` B / `64,430` ch) — 0 hits
  - `strass26_pal` (`arXiv:2611.21157`, 2026, `28` pp., SHA `3b642c7361ff..453e`, `64,940` B / `52,534` ch) — 0 hits

## 5. `search_web` Queries & Disclosed Residuals

- **`search_web` queries run (`16` total, `1` transient empty error):** Conjecture 7.8 + Das–Straßburger, Das–Rice `7.0.3`, `10.2168/LMCS-12(4:9)2016`, `1610.08772`/`hal-01422611`/`RTA 2015.127`, Das & Straßburger 2024–2026 pubs, combinatorial proofs + linear inference, `Flux combinatoires`, `Combinatorial Flows`, `Ralph` thesis, `MALL`/`BV`/`no-mix`, `Sequent Systems on Undirected Graphs`, `Foundations for an Abstract Proof Theory in the Context of Horn Rules`, `Combinatorial Flows as Bicolored Atomic Flows`, `Linearly Distributive Fox Theorem`.
- **Disclosed residuals for Gate 3:**
  1. `OpenAlex` `W2963630487` reports `cited_by_count=19` (`counts_by_year` shows `4` in 2025), while `filter=cites:W2963630487` returned `15` works (only `1` in 2025: `kudzman25`); Gate 3 should re-check whether any 2025 record was temporarily hidden/merged or is in an unindexed venue.
  2. `Crossref` `dr23_doi` and `Semantic Scholar` `dr23` returned `HTTP 429` (stopped cleanly without retry).
  3. `zbMATH` `ds16_doi` / `das_strass` / `nontriv_lin` / `das13` returned transient `502`/timeout; `doc/6703928` (`refs=35`), `doc/7731922` (`refs=35`), `doc/7700619`, and `6744195` all succeeded (`200`).
  4. Full texts not fetched (paywalled / 404 / thesis): Omidvar & Straßburger *WoLLIC 2022* (`W4297809238`, author URL `404`), `EPTCS 408.3` (*TLLA 2024*, `paper.cgi` redirect/HTML), *Flux combinatoires* 2023 thesis (`W7151746636`), B. Ralph 2019 PhD thesis (`W3012361779`), Schuster & Wessel 2018 (`W2793746179`, unrelated Suzumura consistency). Also transient `Errno 61`/`54` prevented fetching OpenAlex abstracts for those 4 IDs on the final quick check.
  5. Minor `TARGET.md` date note for `audit-4`: Episciences landing page lists `Published on: April 27, 2017` (`Accepted on: December 28, 2016`), whereas PDF p. 1 header reads `Published Dec. 28, 2016`.
