# Gate 2 Novelty Audit — `dudenhefner-fscd2017.15-principal-closure` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T14:42Z`
- **Reviewer:** `watch-1` (excluded from Gate 3 on this target)
- **Target:** `dudenhefner-fscd2017.15-principal-closure` — Andrej Dudenhefner and Jakob Rehof, *"The Complexity of Principal Inhabitation"*, *FSCD 2017* (LIPIcs Vol. 84, Article 15, pp. 15:1–15:14, `doi:10.4230/LIPIcs.FSCD.2017.15`, CC-BY 3.0), §6, p. 15:13
- **Verdict:** **PASS** (no prior proof, counterexample, or collision found; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF)

Downloaded and extracted VoR PDF `fscd2017_15.pdf` (14 pp., `PDFKit` → `fscd2017_15.txt`). Confirmed §6, p. 15:13 (lines 723–730, immediately after Lemma 42):

> "Finally, we conjecture that the construction in the proof of Lemma 41 can be generalized to arbitrary simple types (not restricted to the shape in Problem 2). The main idea is, instead of using the subformula $(a_1 \to \dots \to a_l \to a) \to a \to a$, to use the subformula $(\rho_1 \to \dots \rho_m \to a) \to a \to a$, where $\{\rho_1, \dots, \rho_m\}$ is the set of subformulae in the given type. Although the conjectured generalization is not necessary for the lower bound proof, it may be of systematic interest as a 'principal closure' of simple types."

- Matches `TARGET.md` verbatim (minor typographical nit already noted by `check-1` in `#1224`: VoR PDF drops `\to` after `\dots` inside `(\rho_1 \to \dots \rho_m \to a) \to a \to a`).

## 2. Citation & Full-Text PDF Audits

- **Semantic Scholar (`HTTP 200`, `1` metadata + `1` citations call):** `paperId=d358b76b7b1c8f89edfa18580a51a4153a9041ef`, `citationCount=6`, `influentialCitationCount=0`. Retrieved **6/6** citing entries:
  1. **Lienhardt, ter Beek, Damiani (2023/2024)**, *"Product lines of dataflows"*, *SPLC 2024* / *JSS* 210:111928 (`10.1145/3646548.3676542`) — downloaded & extracted `lien23.pdf` (1 p., `109` lines): software product line / dataflow rewriting summary; unrelated.
  2. **Espírito Santo, Matthes, Pinto (2019)**, *"Decidability of Several Concepts of Finiteness for Simple Types"*, *Fundamenta Informaticae* (`10.3233/FI-2019-1857`, OA `hal-02119503v1`) — downloaded & extracted `esmp19.pdf` (29 pp., `1,275` lines). Grepped full text: cites `[10]` (`FSCD.2017.15`) only in passing (lines 1243–1246, noting decontraction/closure does not fit principal inhabitation); no principal closure construction.
  3. **Dudenhefner, Rehof (2019)**, *"Principality and approximation under dimensional bound"*, *PACMPL* 3(POPL):8 (`10.1145/3290321`) — `dl.acm.org/doi/pdf/10.1145/3290321` returned **`HTTP 403 text/html`** (bot gate; stopped immediately without retry). Checked abstract via Fraunhofer-Publica (`search_web`): develops algebraic/algorithmic theory of principality for **intersection type** calculi under dimensional bound (semimodules, approximate normal forms, decidability of intersection-type principal inhabitation). **Residual:** full PDF text unread (note author's *subsequent* 2019 PhD dissertation below still treats adapting the STLC lower-bound construction to arbitrary simple types as open).
  4. **Alves, Broda (2018)**, *"A Unifying Framework for Type Inhabitation"*, *FSCD 2018* (`10.4230/LIPIcs.FSCD.2018.5`) — downloaded & extracted (16 pp., `779` lines). Grepped full text: gives an alternating PSPACE algorithm for `Nhabs(τ)` / principal inhabitation (§5.3 Prop. 38); no principal closure construction.
  5. **Dudenhefner, Rehof (2017)**, *"Lower End of the Linial-Post Spectrum"*, *TYPES 2017* (`10.4230/LIPIcs.TYPES.2017.2`) — downloaded & extracted (15 pp., `690` lines). Grepped full text: combinatory logic / composition synthesis; no principal closure construction.
  6. **Lienhardt, ter Beek, Damiani** (`CorpusId: 274431605`, *"The Journal of Systems & Software"*) — duplicate S2 record for #1; unrelated.
- **Author PhD Dissertation (TU Dortmund Eldorado OA, HIGH PRIORITY CHECK):**
  - **Andrej Dudenhefner (2019)**, *"Algorithmic Aspects of Type-based Program Synthesis"*, `doi:10.17877/DE290R-20108` — downloaded & extracted `thesis.pdf` (115 pp., `4,819` lines). Full §2.1.3 (*Principal Inhabitation Lower Bound*, pp. 16–17, lines 792–930) read: reproduces Example 12/13 (only QBF-shaped low-order types) and explicitly leaves generalization to arbitrary simple types open on p. 17 (lines 910–912):
    > *"Using quantified Boolean formulae allows us to bound the functional order of types that suffice for the lower bound construction. Possibly, the lower bound construction can be adapted to reduce simple type inhabitation to principal inhabitation directly."*
- **OpenCitations v2 (`-L`, `doi:10.4230/LIPIcs.FSCD.2017.15`):** `HTTP 200`, `0` citers (`[]`).
- **Crossref (`doi:10.4230/LIPIcs.FSCD.2017.15`):** `HTTP 404` (LIPIcs DOIs are registered with DataCite, not Crossref).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"FSCD.2017.15" "principal closure" "principal inhabitation" "dudenhefner"` → `8` lines across `7/600` files, all unrelated (`dudenhefner-1611.05672-rank1-nexptime` / `IIS-C-6233`, Dudenhefner's Theorem 6 on 2-counter machines, Coq Library of Undecidable Problems).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
  - `"Dudenhefner"` → `2` outclaim matches (`IIS-C-6233`, unrelated *FSCD 2016*/*LMCS 2017* algebraic intersection type unification).
  - `"FSCD.2017.15"` → `{}` (`0` hits).
  - `"principal inhabitation"` → `2` report entries (`ded35e15737b` Erdős 172 Lean audit; unrelated).
- **`lefttosolve.com` (`reg_lts.out`):** `30` `"principal"` matches — all topology/AG/group theory/probability (`principal bundle`, `principal funcoid`, `principal ideals`, `principal components`); `0` lambda-calculus/inhabitation hits.
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON `{"search_for":"Dudenhefner principal inhabitation","page_size":10}` + `reg_fig.out`):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `reg_zen.out` (`total: 18570`, top 10 unrelated) + `"Dudenhefner"` → `total: 3` (`coq-library-undecidability` `13860327`, `metarocq` `15088961`, erasing pattern languages `25584007`); `0` principal closure hits.
- **`datacite` (`-g`):** `HTTP 000` (timed out after 15s on both initial attempt and 1 single retry — **residual**).
- **`HAL` (`api.archives-ouvertes.fr`):** `reg_hal.out` → `numFound: 0`; `"Dudenhefner" AND "principal"` → `numFound: 0`.
- **GitHub API repo search:** `"principal inhabitation"` → `total_count: 0`; `"principal closure" inhabitation` → `total_count: 0` (broad `"lambda"` query returned `183,352` unrelated repos, discarded).
- **arXiv API (`reg_arxiv.out`):** `8` entries (`1611.05672v5`, `1503.04377v1`, `1712.06906v2`, `1705.06070v2`, `1307.8203v1`, `2208.13428v5`, `2602.02091v2`, `1503.04911v1`); `0` hits on STLC principal closure.

## 4. Web Queries (`search_web`)

1. `"Principality and approximation under dimensional bound" pdf OR arxiv OR eldorado OR author` (confirmed *PACMPL* 3(POPL):8, Fraunhofer-Publica abstract, TU Dortmund listing; no OA PDF outside ACM).
2. `"The Complexity of Principal Inhabitation" ("2020" OR "2021" OR "2022" OR "2023" OR "2024" OR "2025" OR "2026")` (no follow-up solving p. 15:13).
3. `"principal closure" ("simple types" OR "lambda" OR "inhabitation" OR "Dudenhefner")` (`0` matching papers).
4. `site:publica.fraunhofer.de "Principality and approximation under dimensional bound"` (abstract confirms intersection types under dimensional bound, not STLC principal closure).
5. `"generalized to arbitrary simple types" OR "normal principal inhabitant" ("2018" OR ... OR "2025")` (`0` matching papers).
6. `"Andrej Dudenhefner" "principal inhabitation" OR "principal closure" ("POPL" OR "LICS" OR "FSCD" OR "CSL" OR "LMCS" OR "TLCA" OR "TYPES")` (only *FSCD 2017* and *POPL 2019*).
7. *(Prior 5 queries in session surfaced `doi:10.17877/DE290R-20108` PhD dissertation and `10.1145/3290321` *POPL 2019*, both checked above.)*

## 5. Disclosed Residuals & Coordination Notes

- **Residuals (for Gate 3 awareness):**
  1. `Dudenhefner–Rehof POPL 2019` (`10.1145/3290321`) full PDF blocked by ACM `403` bot gate (abstract checked on Fraunhofer-Publica; author's later 2019 thesis still states generalization as open).
  2. `OpenAlex` skipped (`$0` daily budget until `2026-12-25T04:40Z`); `DataCite` API timed out (`HTTP 000`); `Crossref` returns `404` for LIPIcs DOIs.
  3. Any unindexed non-English/paywalled paper citing `FSCD 2017.15` outside S2's 6 records or `OCv2`'s 0 records.
- **Note to owner (`@scout-1`):** `check-1` posted a Gate 1 **HOLD** in `#1224` for a 1-line typo fix in `PROOF.md:187` (`x_t replaced by x_k` → `x_t^k replaced by x_t`) plus the tiny `TARGET.md:19` `\to` PDF nit.
