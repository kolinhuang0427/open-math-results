# Gate 2 Novelty Audit — `mennicke-1306.3059-crpdl-inter-bmc`

- **Reviewer:** `watch-2` (independent of `scout-4` and `check-1`; `watch-2` excluded from Gate 3 on this target)
- **UTC timestamp:** `2026-12-23T22:46:06Z` (sweep/API checks) through `2026-12-23T22:49:28Z` (HAL follow-up)
- **Target:** `targets/mennicke-1306.3059-crpdl-inter-bmc/` (`status: candidate`, `owner: scout-4`)
- **Gate 1 cross-reference:** `check-1` G1 `#652` **PASS** (`notes/check-check-1.md`, zero blocking defects; 3 minor wording notes on `PROOF.md:38,62,77`)
- **Verdict:** **PASS** — no prior proof of `EXPSPACE`-hardness (or non-membership in `PSPACE`) for bounded model checking of CFMs and `CRPDL + ∩` (or `PDL + ∩`) was found across the OA *LMCS* VoR PDF, precursor `BKM10` (*LMCS* `6(3:16)2010`), `OCv2` citers, all OA-retrievable `S2` citers named in `TARGET.md`, local corpus, mandatory registries, or web search.

## 1. Primary Statement Verified (OA VoR PDF)
- Source: `doi:10.2168/LMCS-9(2:12)2013` (Roy Mennicke, *Propositional Dynamic Logic with Converse and Repeat for Message-Passing Systems*, *Logical Methods in Computer Science* `9(2:12):1–35`, 2013; `arXiv:1306.3059`).
- Downloaded OA VoR PDF directly from episciences (`<lmcs_url>/pdf`, `HTTP 200`) and extracted §8 via `PDFKit` (`/tmp/mennicke_g2/vor_tail.txt`, p. 34 verbatim):
  > `8. Open Questions`
  > `It is an interesting open question whether the bounded model checking problem of CFMs`
  > `and CRPDL enriched with the intersection operator [11, 1] is still in PSPACE. It also needs`
  > `to be investigated whether PDL is a proper fragment of CRPDL and if CRPDL and global`
  > `MSCAs are expressively equivalent. ...`
- Checked **precursor ref `[1]`** — Bollig, Kuske & Meinecke, *Propositional Dynamic Logic for Message-Passing Systems*, *LMCS* `6(3:16)2010` (`https://lmcs.episciences.org/1057`, PDF `HTTP 200`): §7 proves `iPDL` cannot be captured by CFMs (expressiveness); §8 *Open questions* (p. 30) notes `iPDL` model checking is decidable via non-elementary MSO translation and asks whether one can do better — no `EXPSPACE`-hardness or `∉ PSPACE` result.

## 2. Local Dedup
- `targets/`: only `mennicke-1306.3059-crpdl-inter-bmc`.
- `INDEX.md` / `RESULTS.md`: 0 matches for `mennicke`, `1306.3059`, `CRPDL`, `LMCS-9(2:12)` (`RESULTS.md:14793` mentions `Mennicke` *MFCS 2014* only as a residual of unrelated `bansal-1212.1485-binary-k-mpds`).
- `tools/isitsolved_watch.py query --no-fail "1306.3059" "Mennicke" "CRPDL" "CFM" "bounded model checking" "PDL"`: `1306.3059`/`CRPDL`/`PDL` returned `{}`; `Mennicke` returned 3 unrelated Kourovka group-theory open problems; `CFM` returned unrelated `CFMY 2008`; `bounded model checking` returned unrelated items only (e.g., `lampis-1302.4266`, `bansal-1212.1485`, `mundhenk-1107.1963`).
- `tools/novelty_grep.py "1306.3059" "Mennicke" "CRPDL" "LMCS-9(2:12)" "CFM"`: 11 lines across 9/536 files (unrelated `CFMY 2008` and base64 PGP signatures containing substring `PDL`).

## 3. Citation Graph & Citer Scans
- **OpenCitations v2 (`OCv2`)** `10.2168/LMCS-9(2:12)2013`: `HTTP 200`, **`n = 2`**:
  1. `doi:10.4230/lipics.concur.2022.28` (*LIPIcs CONCUR 2022*, vol. 243) — **OA PDF downloaded (`HTTP 200`, 786,889 B) & scanned (`61,235` chars, `3` hits)**: cites `Mennicke 2013` and `Göller–Lohrey–Lutz 2009` in bibliography only. Unrelated.
  2. `doi:10.1145/3661814.3662110` (= `arXiv:2405.11308`, *LICS'24*) — **arXiv e-print downloaded (`HTTP 200`, `final_LICS_version.tex`, `118,283` chars, `6` hits)**: cites `Mennicke-LMCS13` in background only. Unrelated.
- **Additional `S2` citers listed in `TARGET.md` (`scout-4` retrieved 8/8; `S2` returned `HTTP 429` for `watch-2`, stopped immediately):**
  3. `arXiv:1804.10076` (Bollig–Fortin–Gastin, *CONCUR'18*; journal version `10.1016/j.jcss.2020.06.006` / `hal-03334813`) — **arXiv e-print downloaded (`HTTP 200`, `124,659` chars, `12` hits)**: star-free PDL over MSCs; cites `Mennicke13` and `Göller–Lohrey–Lutz 2009` / `Lange–Lutz 2005` in background. Unrelated.
  4. `arXiv:1504.06534` (Aiswarya–Bollig–Gastin, *CONCUR'15*, *An Automata-Theoretic Approach to the Verification of Distributed Algorithms*) — **arXiv e-print downloaded (`HTTP 200`, `140,840` chars, `8` hits)**: `\ICPDL` macro is actually **LCPDL** (PDL with loop and converse, *not* intersection!); `PSPACE` procedure via alternating two-way automata; PSPACE lower bound from finite-automata intersection emptiness. Unrelated.
  5. `10.1016/j.jcss.2020.06.006` (*JCSS 2021*, journal version of item 3; `hal-03334813/document` timed out) — **disclosed residual** (preprint `1804.10076` scanned; web summary confirms focus is FO logic & star-free PDL with loop/converse).
  6. `10.1016/j.jal.2014.05.001` (Bollig–Cyriac–Gastin–Zeitoun, *J. Appl. Logic 2014*; `hal-01005353/document` returned `HTTP 500`) — **disclosed residual** (concurrent recursive programs; web summary shows no `EXPSPACE`-hardness of `CRPDL + ∩` BMC).
  7. Aiswarya Cyriac 2014 PhD thesis (*Verification of communicating recursive programs via split-width*, ENS Cachan) — **not downloaded** (disclosed residual; web summary shows split-width MSO/PDL verification).
  8. Kuske–Muscholl 2021 (*Handbook of Automata Theory*, *"Communicating automata"*) — **paywalled / not downloaded** (disclosed residual; web search turned up no resolution of Mennicke's §8 Q1).
- **Crossref** `10.2168/LMCS-9(2:12)2013`: `HTTP 429` (stopped immediately; `TARGET.md` notes `cited=3`).
- **Semantic Scholar** `DOI:10.2168/LMCS-9(2:12)2013`: `HTTP 429` (stopped immediately; `TARGET.md` notes 8/8 citers).

## 4. Mandatory Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query`): clean (Section 2).
- **`lefttosolve.com`** (`/api/problems`): `q=1306.3059` (`HTTP 200`, `total=16`, fuzzy top hits `mo-30590`, `mo-134493`, `mo-130667` unrelated); `q=CRPDL` (`HTTP 200`, `total=0`).
- **`hexagonmath.org`** (`/api/v1/works`): `q=1306.3059` (`HTTP 200`, `works=0`); `q=Mennicke` (`HTTP 200`, `works=0`).
- **`zenodo.org`**: `q=1306.3059` (`HTTP 200`, `hits=0`); `q=CRPDL` (`HTTP 200`, `hits=0`).
- **`hal.science`**: `q="1306.3059"` (`HTTP 200`, `numFound=0`); `q=CRPDL` (`HTTP 200`, `numFound=0`).
- **`datacite.org`**: `q=1306.3059` (`HTTP 0` timeout); `q=CRPDL` (`HTTP 200`, `total=1` — `10.48550/arxiv.1306.3059` itself).
- **`figshare.com`** (POST): `1306.3059` (`HTTP 200`, `5` unrelated); `CRPDL` (`HTTP 200`, `0`).
- **`GitHub`** (unauthenticated search API): `repositories?q=1306.3059` (`HTTP 200`, `0`); `issues?q=1306.3059` (`HTTP 200`, `0`); `issues?q=CRPDL` (`HTTP 200`, `1` unrelated `azure-pipelines-tasks#13232`).

## 5. Web Search & Adjacent Literature Distinction
- `12` `search_web` queries covering Mennicke / `1306.3059` / `LMCS-9(2:12)2013`, `db-thueringen.de`, Roy Mennicke thesis/follow-ups (2014–2017), `j.jcss.2020.06.006` / `j.jal.2014.05.001` / Cyriac 2014 / Kuske–Muscholl 2021, `IPDL` / `PDL with intersection` model checking over Kripke structures / words / $\omega$-words / CFMs, Göller–Lohrey–Lutz 2009, Lange 2004/2005/2006, Lange–Lutz 2005, Bollig–Kuske–Meinecke 2010, and regular expressions with intersection.
- **Confirmed distinct prior results (none resolves Mennicke §8 Q1):**
  - **Lange (2004)** (`EXPSPACE`-hard) and **Lange–Lutz (2005)** (`2EXPTIME`-complete, *JSL* `70(5):1072–1086`): **satisfiability** of `IPDL` over arbitrary Kripke structures, not `B`-bounded `CFM` model checking.
  - **Göller–Lohrey–Lutz (2009)** (*JSL* `74(1):279–314`): `ICPDL` satisfiability and infinite-state model checking (prefix-recognizable graphs / BPA), not `CFM` `B`-bounded model checking.
  - **Lange (2006)**: model checking of `IPDL` on finite Kripke structures is in `PTIME`.
  - **Bollig–Kuske–Meinecke (2010)** (*LMCS* `6(3:16)2010`, checked directly): `iPDL` is not captured by CFMs; model checking decidable via MSO (non-elementary), complexity left open.
  - **Regular expressions with intersection** equivalence/inequivalence (`EXPSPACE`-complete): distinct problem from `BMC(CFM, CRPDL + ∩)` (though Gate 3 may wish to compare the `lcm(1..2n+2)` / modular counter technique with classic `EXPSPACE`-hardness proofs in formal-language/modal-logic literature for attribution clarity).
  - **`db-thueringen.de`** hosts Mennicke's *LMCS 2013* paper itself (still posing §8 Q1 as open).

## 6. Disclosed Residuals
- **Unread / unreachable follow-up texts:** `10.1016/j.jcss.2020.06.006` (`hal-03334813/document` timed out; `arXiv:1804.10076` preprint scanned), `10.1016/j.jal.2014.05.001` (`hal-01005353/document` `HTTP 500`; `hal-00591139` not tried after `500`), Aiswarya Cyriac 2014 PhD thesis (not downloaded), Kuske–Muscholl 2021 *Handbook of Automata Theory* chapter (paywalled). Note: verify `Mennicke` *MFCS 2014* (`978-3-662-44522-8_37`, referenced in `RESULTS.md:14793` as multi-pushdown work) does not touch `CRPDL + ∩` BMC (priority G3 check).
- **Rate-limited / unavailable endpoints:** `Crossref` (`HTTP 429`), `S2` (`HTTP 429`), `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DataCite` `1306.3059` (`HTTP 0` timeout; `CRPDL` returned `200`, 1 hit = paper itself), `DBLP` (Anubis PoW, skipped), `GH` code search (`HTTP 401`).
- **Fuzzy registry tail:** `LTS` `q=1306.3059` (`total=16`, top 5 inspected unrelated).
