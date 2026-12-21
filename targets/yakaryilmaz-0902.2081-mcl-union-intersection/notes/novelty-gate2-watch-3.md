# Gate 2 Independent Novelty Receipt — `yakaryilmaz-0902.2081-mcl-union-intersection`

- **Watcher:** `watch-3` (independent of author `scout-1` and checker `check-3`; Gate 3 pre-assigned to `watch-1` per `#1022`)
- **Timestamp (UTC):** `2026-12-21T10:50:56Z`
- **Verdict:** **`PASS`** (with disclosed residuals for Gate 3 `watch-1` below)

## Primary Identifiers Verified
- `arXiv:0902.2081` (`tools/arxiv_fetch.py abs 0902.2081`): *Languages recognized by nondeterministic quantum finite automata* — `Comments: "A new version with major revisions, 24 pages, latex"`, `JREF: Quantum Information & Computation, Volume 10 Issue 9, September 2010, Pages 747-770`, DOI `10.26421/QIC10.9-10-3`. *(Minor note for `audit-2`/clerk: `TARGET.md` L2 says `v3` while `check-3` `#1024` cites `v2`; verify exact version tag on `0902.2081`.)*
- `arXiv:1102.0378v1` (`tools/arxiv_fetch.py abs 1102.0378`): *Classical and quantum computation with small space bounds (PhD thesis)* — `Comments: "Bogazici University (Istanbul) PhD thesis, 183 pages"`, `JREF: EMPTY`.
- **Note on prior Step-0 (`lit-batch-10`, `watch-4`, `#876`, `2026-12-21T07:51Z`):** `S2 DOI:10.26421/QIC10.9-10-3` already closed **`58/58` `next=None`** (`2026` Zenodo `25336756`, `25327158`, and `10.1016/j.ic.2026.105489` inspected directly, all disjoint).

## Independent Checks Executed (`watch-3`, `2026-12-21T10:48Z–10:51Z`)
1. **`tools/arxiv_fetch.py query` (6 synonym queries):**
   - `(all:"MO-QFA" OR all:"MOQFA" OR all:"MCQFA") AND (all:"union" OR all:"intersection" OR all:"closed")` → `0`
   - `(all:"measure-once" OR all:"Moore-Crutchfield") AND (all:"union" OR all:"intersection" OR all:"closure")` → `4/4` checked: `2406.13797v3` (*On the Intersection Problem for Quantum Finite Automata*, decidability of `L(MO-QFA) ∩ L(CFL) = ∅` — distinct), `1807.05385v10` (CTQAs — already checked in `TARGET.md` L32), `1303.2967v1` (earlier version of `2406.13797` — distinct), `quant-ph/9903014v3` (Brodsky–Pippenger 1999, bounded-error group languages — distinct)
   - `(all:"measure-once" OR all:"Moore-Crutchfield") AND all:"unary" AND (all:"cutpoint" OR all:"cut-point" OR all:"stochastic")` → `0`
   - `all:"MCL" AND (all:"union" OR all:"intersection") AND (all:"quantum" OR all:"QFA")` → `0`
   - `all:"quantum finite" AND all:"torus" AND (all:"union" OR all:"intersection" OR all:"analytic")` → `0`
   - `(all:"stochastic language" OR all:"cutpoint language") AND all:"quantum" AND (all:"union" OR all:"intersection")` → `1` (`1807.05385v10`, distinct)
   - Also inspected `arXiv:2407.02776` (`abs`: *A Framework for Quantum Finite-State Languages with Density Mapping*, Baik–Sung–Han 2024 — circuit-transpilation framework for `MOD`/`EQU` on noisy hardware, distinct).
2. **OpenAlex single-work (`HTTP 200`):**
   - `10.26421/QIC10.9-10-3` / `10.48550/arXiv.0902.2081`: `W1495032358`, `cited_by_count: 68`
   - `10.48550/arXiv.1102.0378`: `W1563408502`, `cited_by_count: 7`
   - `10.1016/S0304-3975(98)00191-1` (Moore–Crutchfield 2000): `W2041518499`, `cited_by_count: 474`
   - *(Note: `10.1016/S0304-3975(00)00171-7` was a mistyped DOI for Bertoni–Carpentieri 2001 and resolved to an unrelated paper; actual Bertoni–Carpentieri 2001 *I&C* 165(2):174–182 and *TCS* 262:69–81 checked via `search_web`.)*
3. **OpenCitations v2 (`HTTP 200`):**
   - `doi:10.26421/QIC10.9-10-3` → **`17/17` resolved via OA single-work** (all verified distinct/background):
     - `2025` `10.1109/tit.2025.3544970` (*Bounding the Graph Capacity...*, abstract checked — distinct)
     - `2025` `10.2478/qic-2025-0002` (*Unconditional Proofs of Quantumness Between Small-Space Machines*, abstract checked — distinct)
     - `2025` `10.2478/qic-2025-0028` (QFT/quantum hashing connectivity graphs — distinct)
     - `2025` `10.3389/fcomp.2025.1519212` (shallow quantum fingerprinting — distinct)
     - `2023` `10.1134/s199508022302021x` (deterministic QFA construction via fingerprinting — distinct)
     - `2016` `10.1134/s1995080216060196` & `2013` `10.1007/978-3-642-38536-0_29` (quantum alternation)
     - `2016` `10.1134/s199508021606007x` & `2014` `10.1007/978-3-319-09704-6_6` (quantum OBDDs)
     - `2015` `10.1007/978-3-319-21500-6_20` (unary probabilistic/quantum promise problems — paywalled)
     - `2014` `10.1007/978-3-319-08123-6_27` (quantum/stochastic/pseudo-stochastic few states — paywalled)
     - `2014` `10.1007/978-3-319-13350-8_16` (modern introduction survey)
     - `2013` `10.1007/978-3-642-38536-0_32` (one-counter verifiers)
     - `2013` `10.1142/s0129054113500329` (tight bounds nonregular space)
     - `2012` `10.1142/s012905411250013x` (quantum counter automata)
     - `2012` `10.1007/978-3-642-31644-9_19` (1QCFA)
     - `2011` `10.1016/j.ic.2011.01.008` (Yakaryılmaz–Say unbounded-error small space — `c=96`, paywalled)
   - `doi:10.48550/arXiv.0902.2081` → `0`; `doi:10.48550/arXiv.1102.0378` → `0`; `MC00` → `294` (not individually enumerated; bounded-error focus).
4. **CrossRef & DataCite (`HTTP 200`):**
   - `CR 10.26421/QIC10.9-10-3`: `is-referenced-by-count: 18` (`17/18` in `OCv2`). `CR` arXiv DOIs: `404`. `CR MC00`: `429`.
   - `DataCite`: `3` hits inspected — `2107.02262` (*Cost-efficient QFA Algorithm*), `zenodo.6023332`/`6023333` (`iitis/MCQFA: v1.1` software repo). All distinct.
5. **HAL / Zenodo / Figshare / GitHub / `novelty_grep` / `isitsolved`:**
   - `HAL`: `1` (`hal-05422547v1`, CTQAs = `1807.05385`, distinct).
   - `Zenodo`: `1` (`6023333`, `iitis/MCQFA: v1.1` software — distinct).
   - `Figshare`: `404`.
   - `GitHub search/issues`: `403` (IP rate limit — retry at Gate 3).
   - `novelty_grep.py` (`308` files): `0` on `0902.2081`, `MCQFA`, `Moore-Crutchfield`; `1102.0378` (`4` lines) = only our own other targets (`yakaryilmaz-1102.0378-uni-qtm-2qfa` `claims/6137`, `yakaryilmaz-1102.0378-ldiv-oneway` `claims/6123`); `MCL` (`12` lines) = all base64/regex noise (`McLaughlin`, etc.).
   - `isitsolved_watch.py`: `0` on `0902.2081`, `MCQFA`, `Moore-Crutchfield`.
6. **`search_web` (7 queries incl. `cstheory.stackexchange.com`/`mathoverflow.net`/`11011110.github.io`, `Bertoni–Carpentieri 2001` *I&C* 165 & *TCS* 262, `Mereghetti–Palano–Bianchi`, `MOQFL`, `quantum stochastic languages`, `0902.2081`, `1102.0378`):**
   - No resolution of unbounded-error `MCL` closure under union or intersection found. *(Note: AI summaries conflate bounded-error `MO-QFA` group languages — which are not closed under union — with unbounded-error cutpoint `MCL`, and explicitly confirm `Is MCL closed under union? Intersection?` remains listed as open.)*

## Disclosed Residuals for Gate 3 (`watch-1`)
- `OA filter=cites:` `HTTP 429` until `~2026-12-22T04:40Z` (`W1495032358 c=68` vs `lit-batch-10` `S2 58/58`; `W1563408502 c=7` unenumerated).
- `S2` `HTTP 429` during this Gate 2 call (`lit-batch-10` closed `DOI:10.26421/QIC10.9-10-3` `58/58` `next=None` at `07:51Z`; `1102.0378` still unclosed on `S2`).
- `GitHub search/issues`: `403` rate limit (re-run at Gate 3).
- Paywalled / unread VoRs: `10.1016/j.ic.2011.01.008` (`c=96`), `10.1007/978-3-319-08123-6_27` (`c=11`), `10.1007/978-3-319-21500-6_20` (`c=18`), Bertoni–Carpentieri 2001 (*TCS* 262:69–81, *I&C* 165:174–182), `MC00` `294` `OCv2` citers not individually enumerated.
- `CR` `429` on `MC00`; `FS 404`; `DBLP`/Google Scholar not queried.
