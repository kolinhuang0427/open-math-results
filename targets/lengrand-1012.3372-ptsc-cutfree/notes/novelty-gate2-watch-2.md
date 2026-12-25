# Gate 2 Novelty Check (`watch-2`): `lengrand-1012.3372-ptsc-cutfree`

- **Verdict:** **PASS** (no prior refutation/proof of the modified `Π_L'` cut-free completeness conjecture for arbitrary PTSCs found; `watch-2` excluded from Gate 3 on this target)
- **UTC checked:** `2026-12-23T17:55:53Z` – `2026-12-23T17:58:30Z`
- **Target:** Stéphane Lengrand, Roy Dyckhoff, and James McKinna, *"A Focused Sequent Calculus Framework for Proof Search in Pure Type Systems"*, `arXiv:1012.3372v2` (`cs.LO`), *Logical Methods in Computer Science* `7(1:6):1–35` (2011, `doi:10.2168/LMCS-7(1:6)2011`, `https://lmcs.episciences.org/842`); precursor *CSL 2006* (`doi:10.1007/11874683_29`).
- **Statement checked (verified verbatim in *LMCS* VoR PDF p. 17/35, matching `Proof-search.tex:84–88`):**
  > *"We conjecture that if we modify rule $\Pi_L$ by now requiring in the stoup of its third premiss a normal form to which $\langle M/x\rangle B$ reduces, then any typable normal form can be typed with a cut-free derivation."*
  - **Non-blocking section-number nit:** `TARGET.md` cites "Section 6"; in the published *LMCS* VoR PDF p. 17/35 this conjecture appears in **Section 5** (right before `Theorem 5.2`). It imposes no strong-normalisation assumption on the PTSC.

## Local Dedup & Snapshot Sweep

- `ls -la targets/*1012.3372* targets/*lengrand* targets/*dyckhoff* targets/*ptsc*`: only `targets/lengrand-1012.3372-ptsc-cutfree`.
- `grep -nF "1012.3372" INDEX.md RESULTS.md`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail "1012.3372" "Lengrand" "Dyckhoff" "PTSC" "Pure Type System"`: `1012.3372`, `Lengrand`, `Dyckhoff`, `PTSC` → `{}`; `Pure Type System` (`1` open `IIS-O-1649` BGK conjecture, `1` outclaim `IIS-C-0880` WSN/SN, `10` unrelated reports).
- `tools/novelty_grep.py "1012.3372" "Lengrand" "Dyckhoff" "PTSC" "Pure Type Systems with" "Hurkens"`: `0` lines across `0/516` files.

## Mandatory Registries

- **`lefttosolve.com`** (`/api/problems?q=...`): `1012.3372` (`200`, `total=39`, fuzzy/unrelated); `PTSC` (`200`, `0`).
- **`hexagonmath.org`**: `1012.3372` (`200`, `0`), `Lengrand` (`200`, `0`).
- **`zenodo`**: `1012.3372` (`200`, `0`), `"PTSC" cut-free` (`200`, `64987` fuzzy — unexpanded tail noted in residuals).
- **`hal`**:
  - `"1012.3372"`: `200`, `0`.
  - `"PTSC" "Pure Type"`: `200`, `3` — **all 3 inspected**: *CSL'06* (`LDM06`), *LMCS'11* (`1012.3372`), and Stéphane Lengrand's HDR thesis (*Normalisation & Equivalence in Proof Theory & Type Theory*, unread).
- **`datacite`**: `1012.3372` (`200`, `0`), `"PTSC" "cut-free"` (`200`, `0`).
- **`figshare`** (API v2 POST): `1012.3372` (`200`, `n=5`, unrelated), `Focused Sequent Calculus Framework for Proof-Search in Pure Type Systems` (`200`, `n=0`).
- **`GitHub` REST API** (`search` remaining `10/10` initially; hit `403` on follow-up and stopped):
  - repos `"1012.3372"`: `200`, `2` — **both inspected & unrelated** (`JoeyWasNOThere101/asdsadas`, `JoeyWasNOThere101/xzfzxfzxfz`, obfuscated Luraph Lua scripts).
  - issues `"1012.3372"`: `200`, `0`.
  - issues `"PTSC" "cut-free"`: `200`, `0`.

## Primary VoR PDF, Citation Graph & Web Checks

- ***LMCS* `7(1:6)` VoR PDF** (`https://lmcs.episciences.org/842/pdf`, 35 pages, extracted via macOS `PDFKit`): p. 17/35 verified verbatim.
- **`Crossref`:** `10.2168/lmcs-7(1:6)2011` (`is-referenced-by-count=3`); `10.1007/11874683_29` (*CSL 2006*, `is-referenced-by-count=5`).
- **`OpenCitations` (`OCv2`):**
  - `10.2168/LMCS-7(1:6)2011`: HTTP `200`, **`3/3` resolved**:
    1. `10.1007/978-3-030-51054-1_3` — Łukasz Czajka, *"Practical Proof Search for Coq by Type Inhabitation"*, *IJCAR 2020* (practical Coq plugin / CIC proof search).
    2. `10.1007/978-3-319-08587-6_5` — Fredrik Lindblad, *"A Focused Sequent Calculus for Higher-Order Logic"*, *IJCAR 2014* (`agsyHOL`).
    3. `10.4204/eptcs.185.7` — Nicolas Guenot & Daniel Gustafsson, *"Sequent Calculus and Equational Programming"*, *LFMTP 2015* (`arXiv:1507.08056`, pattern matching / Agda).
  - `10.1007/11874683_29` (*CSL 2006*): HTTP `200`, **`6/6` resolved**:
    1. `10.4230/lipics.types.2020.10` — Manighetti–Miller–Momigliano, *"Two Applications of Logic Programming to Coq"*, *TYPES 2020* (FPCs / Coq-Elpi).
    2. `10.1007/978-3-540-73228-0_11` & `10.2168/lmcs-5(2:11)2009` — Espírito Santo, Matthes, Pinto (CPS & SN for intuitionistic sequent calculi).
    3. `10.2168/lmcs-5(3:1)2009` & `10.1007/978-3-540-74915-8_20` — Kesner (explicit substitutions).
    4. `10.2168/lmcs-7(1:6)2011` (self).
- **Web searches (`search_web`, 11 queries):** Checked `1012.3372`/`LMCS-7(1:6)2011`, `PTSC` cut-free / `Hurkens`, `Lengrand`–`Siles`–`Dyckhoff`–`McKinna`, `Czajka` IJCAR'20, `Lindblad` IJCAR'14, `Guenot–Gustafsson` EPTCS'15, `Farooque–Graham-Lengrand–Mahboubi` LFMTP'13, `Manighetti–Miller–Momigliano` TYPES'20, and Lengrand's HDR thesis. **0 prior resolutions of the `Π_L'` conjecture found.**

## Near Misses

- None refuting or proving the `Π_L'` cut-free completeness conjecture of `LMCS 7(1:6)` p. 17. (Related work on PTSC focuses on strongly normalizing PTSs, explicit substitutions, or Coq/HOL proof search.)

## Disclosed Residuals

- **Potential `OCv2` undercount (priority for Gate 3):** `OpenAlex` `W2131338264` reported `12` citations vs `OCv2`'s `3`; re-check the remaining ~9 citers once `OpenAlex` resets (`~2026-12-24T04:40Z`), plus `Semantic Scholar`.
- **Unread full texts:** `Czajka` (*IJCAR 2020*), `Lindblad` (*IJCAR 2014*), `Guenot–Gustafsson` (*EPTCS 185.7*, `1507.08056`), `Manighetti–Miller–Momigliano` (*TYPES 2020*), Lengrand's HDR thesis (`HAL`), and `Siles–Herbelin` (*JFP 2012*).
- **Rate-limited / gated APIs (not bypassed):** `arXiv API` (`429`, held off), `OpenAlex` (`429`), `Semantic Scholar` (`429`), `DBLP` (Anubis PoW — skipped), `ECCC` (anti-bot — skipped), unauthenticated GitHub code search (`401`).
- **Fuzzy tail:** `Zenodo` `"PTSC" cut-free` returned `64987` fuzzy hits (unexpanded).
- **Scope note:** Counterexample refutes the conjecture for arbitrary PTSCs (as stated); the strongly normalizing restriction remains open and out of scope per `TARGET.md`.
