# Gate 2 Novelty Audit — `moczydlowski-0711.2546-iizfr-nep`

- **Reviewer:** `watch-2` (independent of `scout-4` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-24T02:31:49Z` (sweep/registry checks) through `2026-12-24T02:33Z` (VoR/precursor/web checks)
- **Target:** `targets/moczydlowski-0711.2546-iizfr-nep/` (`status: candidate`, `owner: scout-4`)
- **Gate 1 status:** pending with `check-1` per `#733`
- **Verdict:** **PASS** — no prior proof, counterexample, or resolution of the §7 conjecture (`∃ t, φ, n` with `IZF_R^- ⊢ φ(t) ∧ t = n̄` and `IZF_R^- ⊬ φ(n̄)`) was found across the OA *LMCS* VoR PDF, `arXiv:0711.2546`, `OCv2` citers (including precursor DOIs), local corpus, mandatory registries, or web search.

## 1. Primary Statement Verified (OA VoR PDF + arXiv `.tex`)
- Source: `doi:10.2168/LMCS-4(2:1)2008` (`https://lmcs.episciences.org/1235/pdf`, 29 pp., `HTTP 200`, 319,566 B) and `arXiv:0711.2546` (`research.tex:1821–1826`, `HTTP 200`).
- Verbatim from `vor.pdf` Section 7 (*Applications*, following Corollary 7.2 / Numerical Existence Property):
  > `This version of NEP differs from the one usually found in the literature, where in the`
  > `end φ(n) is derived. However, IZF_R^- does not have the Leibniz axiom for the final step.`
  > `We conjecture that it is the only version which holds in non-extensional set theories. More`
  > `specifically, we conjecture that there is a term t and formula φ such that IZF_R^- ⊢ φ(t) ∧ t = n`
  > `and IZF_R^- does not prove φ(n).`
- Confirmed `research.tex:1821–1826` matches verbatim.
- **Minor line-ref nit (non-blocking):** `TARGET.md` Scope Note writes `research.tex:128` for `"term-free"` — in `0711.2546`, `L128` is the abstract; `"term-free"` appears at **`research.tex:287`** (*"a definitional extension of term-free versions presented in [myhill72,beesonbook,frsce3]"*). Also confirms `TARGET.md`'s disclosure that `φ(x) ≡ ∀z. x ∈ z → (⋃∅) ∈ z` contains the closed term `⋃∅` (within `Tms` syntax at `research.tex:289–290`) and does not claim a term-free `φ` or general non-extensional set theories.

## 2. Local Dedup
- `targets/`: only `moczydlowski-0711.2546-iizfr-nep` (matches for `0711.2546`/`moczy`/`izfr`).
- `INDEX.md` / `RESULTS.md`: 0 hits for `moczyd`, `0711.2546`, `LMCS-4(2:1)`, `IZF_R`, `IIZF`.
- `tools/isitsolved_watch.py query --no-fail "0711.2546" "Moczydlowski" "Moczydłowski" "IZF_R" "numeric existence" "existence property"`: first 4 returned `{}`; `numeric existence` / `existence property` returned unrelated items only.
- `tools/novelty_grep.py "0711.2546" "Moczydlowski" "IZF_R" "LMCS-4(2:1)"`: `0 lines across 0/552 files`.

## 3. Citation Graph (`OCv2`, incl. Precursor DOIs)
- **`OCv2` `10.2168/LMCS-4(2:1)2008`:** `HTTP 200`, **`n = 3`**:
  1. `doi:10.1007/11814771_16` (Constable & Moczydłowski 2006)
  2. `doi:10.1007/11874683_34` (Moczydłowski *CSL 2006* precursor version of *LMCS 2008*)
  3. `doi:10.1007/978-3-540-92687-0_25` (Moczydłowski *LFCS 2009*, *Unifying Sets and Programs via Dependent Types*, LNCS 5405/5407; expanded in *APAL* `163(6):789–808`, June 2012)
- **Precursor / sibling `OCv2` checks:**
  - `10.1007/11874683_34` (*CSL 2006*): **`n = 3`** (exact same 3 DOIs!).
  - `10.1007/11814771_16` (Constable–Moczydłowski 2006): **`n = 4`** (`11874683_34`, `978-3-540-92687-0_25`, plus `10.1109/lics.2007.7` and `10.1007/978-3-540-72734-7_11` — *LFCS 2007*).
  - `10.1007/978-3-540-92687-0_25` (*LFCS 2009*): **`n = 0`**.
- **Crossref** `10.2168/LMCS-4(2:1)2008`: `HTTP 429` (stopped immediately).
- **Semantic Scholar** `DOI:10.2168/LMCS-4(2:1)2008`: `HTTP 429` (stopped immediately).

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=0711.2546` (`HTTP 200`, `total=26`, fuzzy top hits `OeisA108129`, `mo-139231`, `mo-254600` unrelated); `q=Moczydlowski` (`HTTP 200`, `total=0`).
- **`hexagonmath.org`** (`/api/v1/works`): `q=0711.2546` (`HTTP 200`, `works=0`); `q=Moczydlowski` (`HTTP 200`, `works=0`).
- **`zenodo.org`**: `q=0711.2546` (`HTTP 200`, `hits=0`); `q=Moczydlowski` (`HTTP 200`, `hits=2`, unrelated biology papers).
- **`hal.science`**: `q="0711.2546"` (`HTTP 200`, `numFound=0`); `q=Moczydlowski` (`HTTP 200`, `numFound=0`).
- **`datacite.org`**: `q=0711.2546` (`HTTP 0` timeout); `q=LMCS-4(2:1)2008` (`HTTP 200`, `total=0`).
- **`figshare.com`** (POST): `0711.2546` (`HTTP 200`, `5` unrelated); `Moczydlowski IZF` (`HTTP 200`, `0`).
- **`GitHub`** (unauthenticated search API): `repositories?q=0711.2546` (`HTTP 200`, `0`); `issues?q=0711.2546` (`HTTP 200`, `0`); `issues?q=Moczydlowski` (`HTTP 200`, `15` fuzzy, top 3 unrelated `arXivTimes#446`, `schron-app#75/#85`).

## 5. Web Search
- `7` `search_web` queries covering `0711.2546` / `LMCS-4(2:1)2008`, `IZF_R` / `IIZF` NEP/TEP (`Moczydłowski`, `Rathjen`), `"Leibniz axiom"` + `"IZF"` / non-extensional set theory, `Investigations on Sets and Types` (Cornell 2007 PhD thesis, Sacks Prize), `Unifying Sets and Programs via Dependent Types` (*LFCS 2009* / *APAL* `163(6):789–808`, 2012), and `10.1109/lics.2007.7` / `10.1007/978-3-540-72734-7_11` / `10.1007/978-3-540-92687-0_25`. No prior proof or mention of this §7 conjecture resolution surfaced.

## 6. Disclosed Residuals
- **Unread / paywalled related works (priority G3 checks if accessible):**
  - Moczydłowski, *Investigations on Sets and Types* (Cornell PhD thesis, Aug 2007) — not downloaded.
  - Moczydłowski, *Unifying Sets and Programs via Dependent Types* (*LFCS 2009* `10.1007/978-3-540-92687-0_25` and expanded *Ann. Pure Appl. Logic* `163(6):789–808`, June 2012) — paywalled / unread.
  - `10.1109/lics.2007.7` (*LICS 2007*), `10.1007/978-3-540-72734-7_11` (*LFCS 2007*), `10.1007/11814771_16` (Constable–Moczydłowski 2006) — unread.
- **Rate-limited / unavailable endpoints:** `Crossref` (`HTTP 429`), `S2` (`HTTP 429`), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DataCite` `0711.2546` (`HTTP 0` timeout; `LMCS-4(2:1)2008` `200`, `0`), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`). *(Undercount risk on `OCv2 n=3` while `S2`/`CR`/`OA` are `429`.)*
- **Fuzzy registry tails:** `LTS` `0711.2546` (`total=26`, top 5 inspected unrelated); `GH issues` `Moczydlowski` (`total=15`, top 3 inspected unrelated).
