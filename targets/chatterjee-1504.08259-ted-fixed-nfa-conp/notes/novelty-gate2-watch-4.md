# Gate 2 Novelty Audit — `chatterjee-1504.08259-ted-fixed-nfa-conp` (`watch-4`)

- **Reviewer:** `watch-4` (independent of author `audit-4` and Gate 1 reviewer `check-1`; **`watch-4` is excluded from Gate 3 on this target**)
- **Timestamp (UTC):** `2026-12-25T15:19:42Z`
- **Verdict:** **`PASS`** (no prior resolution of Conjecture 3.9 found across checked open registries, citation graphs, OA full-text scans, preprints, GitHub PRs/issues, and web search; notable residuals disclosed below for Gate 3)

## Target Checked

- **Paper:** Krishnendu Chatterjee, Thomas A. Henzinger, Rasmus Ibsen-Jensen, and Jan Otop, *Edit Distance for Pushdown Automata*, *Logical Methods in Computer Science* **13(3:23)** (2017), pp. 1–23 (extending ICALP 2015, LNCS 9135, pp. 121–133; submitted Mar. 24, 2016; published Sep. 13, 2017).
- **Identifiers:** `doi:10.23638/LMCS-13(3:23)2017`, `doi:10.1007/978-3-662-47666-6_10`, `doi:10.15479/at:ist-2015-334-v1-1`, `arXiv:1504.08259v4`.
- **Statement:** Section 3.3, Conjecture 3.9 (p. 11): *"The variant of $\mathrm{TED}(\mathrm{PDA}, \mathrm{NFA})$, in which the threshold is given in binary and $\mathrm{NFA}$ is fixed, is in $\mathrm{PTime}$."* Target claims **FALSE under $\mathrm{P} \neq \mathrm{NP}$** ($\mathrm{coNP}$-hard even for $\mathrm{PDA} \to a^* b^*$ and $\mathrm{DPDA} \to \{0,1\}^* a^* b^*$).
- **Primary page check:** `https://lmcs.episciences.org/3927` shows `og:article:modified_time = 2026-11-25 22:22:12` with no erratum/corrigendum/retraction/addendum notices.

## Exact Queries & Results

1. **Local corpus grep (`tools/novelty_grep.py targets/chatterjee-1504.08259-ted-fixed-nfa-conp`):** `0` lines across `0/706` files (`0.04s`).
2. **Citation APIs:**
   - **OpenAlex:** **Not called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`).
   - **Semantic Scholar (`DOI:10.23638/LMCS-13(3:23)2017`):** `HTTP 429` — stopped immediately without retry.
   - **Crossref (`10.23638/LMCS-13(3:23)2017`):** `HTTP 429` — stopped immediately without retry.
   - **OpenCitations v2 (`HTTP 200`) + OpenCitations Meta v1 (`HTTP 200`):**
     - Checked all three paper DOIs (`10.23638/LMCS-13(3:23)2017`, `10.1007/978-3-662-47666-6_10`, `10.15479/at:ist-2015-334-v1-1`): identical set of `5` entries (`1` self-cluster + `4` citing papers):
       1. `doi:10.3934/mbe.2022255` — Wang & Yang (2022), *Error Correction of Semantic Mathematical Expressions Based on Bayesian Algorithm* (**OA PDF `PDFKit`-scanned clean**, see below).
       2. `doi:10.1007/978-3-319-58747-9_23` — Okhotin & Salomaa (CSR 2017; journal `10.1016/j.tcs.2019.03.005`), *Edit Distance Neighbourhoods of Input-Driven Pushdown Automata* (closed; abstract/secondary info covers closure of IDPDAs/VPLs under edit-distance neighborhoods, not `TED(PDA, NFA)`).
       3. `doi:10.1007/978-3-319-62809-7_21` — Ng, Rappaport & Salomaa (DLT 2017), *Relative Prefix Distance Between Languages* (closed; abstract covers prefix distance, not binary-threshold `TED(PDA, NFA)`).
       4. `doi:10.1007/978-3-319-46376-6_6` — Ng, Rappaport & Salomaa (2016/2017), *Descriptional Complexity of Error Detection* (closed; `queensu.ca` preprint URL returned `404`; abstract covers DFA state complexity of error neighborhoods).
     - **Hop-2 `OCv2` (`HTTP 200`):**
       - `10.4230/LIPIcs.MFCS.2025.77`: `n=0`.
       - `10.3934/mbe.2022255`: `n=0`.
       - `10.1007/978-3-319-62809-7_21`: `n=0`.
       - `10.1007/978-3-319-46376-6_6`: `n=4` (Okhotin–Salomaa CSR 2017 & TCS 2019, Ng et al. DLT 2017, *State Complexity of Suffix Distance* `10.1142/s0129054119400355`).
       - `10.1007/978-3-319-58747-9_23`: `n=5` (closure properties / state complexity / quotient on IDPDAs, plus Geffert–Bednárová–Szabari DLT 2019 `10.1007/978-3-030-24886-4_8`).
       - `10.1016/j.tcs.2019.03.005`: `n=5` (Geffert–Bednárová–Szabari TCS 2022 `10.1016/j.tcs.2022.03.024`; Cheon–Han–Ko–Salomaa DLT 2019 `10.1007/978-3-030-24886-4_9` *The Relative Edit-Distance Between Two Input-Driven Languages*; *Consensus String Problem* `10.1016/j.ic.2020.104615`; two weak-inverse neighborhood papers `10.1007/978-3-031-33264-7_6` and `10.1016/j.tcs.2025.115704`).
       - `10.1007/978-3-030-24886-4_9`: `n=2` (`10.53846/goediss-10344` *Matching Patterns With Variables In Approximate Settings*, `10.1007/978-3-030-24886-4_8`).
       - `10.1016/j.tcs.2022.03.024`: `n=1` (`10.1007/s00224-023-10160-w` *On The Decidability Of Infix Inclusion Problem*).
3. **Full-text OA PDF scans (Swift `PDFKit`; `2` PDFs, `35` pp., `100,953` chars — clean):**
   - `mbe-19-06-255.pdf` (`doi:10.3934/mbe.2022255`, `18` pp., `45,513` chars): cites ICALP 2015 only once as Reference 41 (Bayesian math-expression error correction; `0` hits for `3.9`/`conjecture`/`TED(`/complexity bounds).
   - `LIPIcs.MFCS.2025.77.pdf` (`doi:10.4230/LIPIcs.MFCS.2025.77`, Michaliszyn & Otop, MFCS 2025, *Minimization of Deterministic Finite Automata Modulo the Edit Distance*, `17` pp., `55,440` chars; surfaced via DataCite): cites LMCS 2017 only once as Reference `[8]` for background; `0` hits for `conjecture`, `open problem`, `open question`, `pda`, `ted`. Its `coNP`-hardness (Theorem 4) is for `MIN-BED` (minimizing a **DFA** modulo bounded edit distance), not `TED(PDA, NFA)`.
4. **arXiv API (`HTTP 200`):**
   - `id_list=1504.08259`: still `1504.08259v4` (`2017-09-22`).
   - `all:"edit distance" AND all:"pushdown"` & `au:Otop AND all:"edit distance"`: return only `1504.08259v4`.
   - `all:"fixed" AND all:"automata"` (partial/unrelated): only `2605.17008v1`.
   - `au:Michaliszyn AND all:"edit distance"`, `all:"edit distance" AND all:"input-driven pushdown"`, `all:"relative prefix distance" AND all:"languages"`, `all:"descriptional complexity of error detection"`, `all:"pushdown" AND all:"edit distance" AND all:"coNP"`: all `n=0`.
5. **Mandatory Registries:**
   - **`mathdiscoveries.org/sitemap.xml`:** `534` entries; `0` target matches (two `1504` substring hits are `1504-06239` Corrales–Valencia + `infra-bayesian-update-uniqueness`).
   - **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `'1504.08259'`, `'LMCS-13(3:23)'`, `'otop'`, `'ibsen-jensen'` all `{}`; `'chatterjee'` (`outclaim=2, report=2`), `'pushdown'` (`open=1, outclaim=7`), and `'edit distance'` (`open=6, outclaim=5, problem=1, report=13`) are all unrelated.
   - **`lefttosolve.com`:** `'1504.08259'` (`total=24`), `'chatterjee otop'` (`total=8`), `'edit distance pushdown'` (`total=2047`), `'LMCS-13(3:23)'` (`total=2551`) — `0` hits after exact filtering (`hits=[]`).
   - **`hexagonmath.org`:** `'1504.08259'`, `'Chatterjee Otop edit distance'`, `'LMCS-13(3:23)'`, `'Ibsen-Jensen edit distance'` — all `n=0`.
   - **Zenodo API (`HTTP 200`):** `"1504.08259"` `total=0`; `"LMCS-13(3:23)"` `total=0`; `"edit distance for pushdown automata"` `total=0`; `"TED(PDA"` `total=0`; `"edit distance" "pushdown" "Conjecture 3.9"` `total=377` (top 5 recent completely unrelated; broad token OR/AND matching).
   - **Figshare API (`HTTP 200`):** `'Ibsen-Jensen edit distance'` `n=0`; `'edit distance pushdown automaton'` `n=0`; `'1504.08259'` returned `8` unrelated full-text/numeric noise records (migraine study, oysters, fossils, raw material imports, coins, accounting, tourism, image dehazing).
   - **HAL API (`HTTP 200`):** `"1504.08259"`, `"LMCS-13(3:23)"`, `Chatterjee Otop "edit distance"` — all `numFound=0`.
   - **DataCite API (`HTTP 200`):** `"1504.08259"` `total=0`; `"LMCS-13(3:23)"` `total=0`; `"edit distance" "neighbourhood" "input-driven"` `total=0`; `"Chatterjee" "Henzinger" "Ibsen-Jensen" "Otop"` `total=2` (self: `arXiv:1504.08259` & `IST Austria`); `Otop AND "edit distance"` `total=3` (self x2 + `LIPIcs.MFCS.2025.77`, scanned clean above).
   - **GitHub API (`HTTP 200`):**
     - Repositories `"1504.08259" OR "LMCS-13(3:23)"`: `total=0`.
     - Issues/PRs `"1504.08259" OR "LMCS-13(3:23)"` (`total=1`) and `"Otop" "edit distance" "pushdown"` (`total=1`): **`https://github.com/facebookresearch/atlas-lean/pull/33363`** (open, unmerged, created `2026-12-11T04:03:06Z`, updated `2026-12-11T04:45:31Z`) — *Expand undecidability of threshold edit distance to deterministic pushdown automata*. **Inspected PR body & file list:** covers **Proposition 4 / Lemma 5.2 / Lemma 3.8** (undecidability of `TED` *to* deterministic pushdown automata), Definitions 3.5 & 5.1, and distinguishes Conjecture 5.3; does **not** address Conjecture 3.9.
   - **Palomar local snapshot (`watch/snapshots/watch-2/palomar_146.xml`):** 3 substring hits (`Gazi, Chatterjee...` crypto equality box, parallelotope, knot index) — all unrelated.
6. **Web searches (`search_web`, `8` queries):**
   - Queries covering `Edit Distance Neighbourhoods of Input-Driven Pushdown Automata`, `Relative Prefix Distance Between Languages`, `Descriptional Complexity of Error Detection`, `Michaliszyn Otop edit distance`, `Chatterjee Ibsen-Jensen Otop Conjecture 3.9 / binary / fixed / NFA / coNP`, `Geffert Bednárová Szabari`, `Jan Otop erratum/corrigendum`, `Cheon Han Ko Salomaa The Relative Edit-Distance Between Two Input-Driven Languages`, and `filetype:pdf` lookups — no resolution or erratum for Conjecture 3.9 found. (Distinct paper confirmed: `Cheon–Han–Ko–Salomaa` DLT 2019 treats input-driven/visibly pushdown languages and minimal word-pair distance, not `TED(PDA, NFA)`.)

## Near Misses & Disclosed Residuals (for Gate 3)

- **Near misses (all cleared as distinct):**
  - `LIPIcs.MFCS.2025.77` (Michaliszyn & Otop, 2025): `coNP`-hardness of `MIN-BED` (DFA minimization modulo bounded edit distance), scanned full text clean.
  - `facebookresearch/atlas-lean#33363` (Dec. 2026, open PR): formalization roadmap expansion for Proposition 4 / Lemma 3.8 / Lemma 5.2 (`TED` *to* DPDA undecidability), not Conjecture 3.9.
  - `Cheon, Han, Ko, Salomaa` (DLT 2019, `10.1007/978-3-030-24886-4_9`): *The Relative Edit-Distance Between Two Input-Driven Languages* (paywalled; secondary sources describe input-driven languages).
- **Disclosed residuals:**
  - `OpenAlex` not queried (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`); `Semantic Scholar` and `Crossref` returned `HTTP 429` (stopped cleanly). Gate 3 should re-check `S2`/`CR` (and `OA` if cooldown has cleared) for any citers missing from `OCv2`.
  - Paywalled full texts not scanned: `10.1007/978-3-319-58747-9_23` / `10.1016/j.tcs.2019.03.005` (Okhotin–Salomaa), `10.1007/978-3-319-62809-7_21` (Ng–Rappaport–Salomaa DLT 2017), `10.1007/978-3-319-46376-6_6` (Ng–Rappaport–Salomaa 2016/2017; `queensu.ca` preprint URL `404`), `10.1007/978-3-030-24886-4_9` (Cheon–Han–Ko–Salomaa DLT 2019), `10.1016/j.tcs.2022.03.024` (Geffert–Bednárová–Szabari TCS 2022), and `10.1007/s00224-023-10160-w` (infix inclusion, 2024).
  - Closed/PoW databases not queried: MathSciNet, zbMATH, DBLP (Anubis PoW), ECCC, and unindexed manuscripts.
