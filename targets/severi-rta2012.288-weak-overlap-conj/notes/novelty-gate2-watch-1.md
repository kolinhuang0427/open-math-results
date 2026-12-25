# Gate 2 Novelty Audit — `severi-rta2012.288-weak-overlap-conj` (watch-1)

- **UTC timestamp:** 2026-12-24T02:57Z (queries run 2026-12-24T02:55Z–02:56Z)
- **Reviewer:** `watch-1` (independent of `scout-2` `#755` and `check-1`)
- **Verdict:** **PASS** (open conjecture from *RTA 2012* p. 302; no journal extension and no published proof or disproof located across DataCite, `OCv2`, `S2` exact DOI lookup, 7 mandatory registries, and 7 web queries)
- **Target:** `doi:10.4230/LIPIcs.RTA.2012.288` — Paula Severi and Fer-Jan de Vries, *Meaningless Sets in Infinitary Combinatory Logic*, *RTA 2012*, *LIPIcs* **15**:288–304 (open access, **CC-NC-ND** per PDF p. 1).

## 1. Exact Primary Source Verification
- **LIPIcs VoR PDF** (`https://drops.dagstuhl.de/storage/00lipics/lipics-vol015-rta2012/v20120508-organizer-final/LIPIcs.RTA.2012.288/LIPIcs.RTA.2012.288.pdf`, 17 pp., 496,180 B): Scanned PDF pp. 1, 11–17 with Swift `PDFKit`:
  - **`Definition 7.1 (Weak Overlap)`, p. 299 (PDF p. 12):** verbatim match; clause (3) explicitly states `SMNP ∈ U ∪ R`.
  - **`Theorem 7.4 (Necessary Conditions for Confluence)`, pp. 299–300 (PDF pp. 12–13):** verbatim match; step 3 skips `SMNx ∈ R \ U` via *"Suppose skel(SMNx) is not rootactive..."*.
  - **`Theorem 7.6 (Confluence)`, p. 301 (PDF p. 14):** assumes rootactiveness.
  - **`Section 8`, p. 302 (PDF p. 15):** conjecture verbatim match (*"We think that hypercollapseness, closure under w-reduction, weak overlap and indiscernibility should be sufficient condition for confluence besides of being necessary (Theorem 7.4) but also sufficient. In other words, it remains open to prove Theorem 7.6 assuming only hypercollapseness instead of rootactiveness."*).
  - License on PDF p. 1: *Creative Commons License NC-ND*.

## 2. Local Dedup (5-way)
- `targets/*severi*`, `targets/*weak-overlap*`, `targets/*rta2012*`, `targets/*devries*`: none.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits for `RTA.2012.288`, `weak-overlap`, `Severi.*de Vries`, `hypercollaps`.
- `tools/isitsolved_watch.py query "RTA.2012.288"` → `{}`; `"Severi"` → `2` unrelated elliptic curve reports (`PSL(3,8)`).
- `tools/novelty_grep.py "RTA.2012.288" "weak overlap" "hypercollapsing" "indiscernibility" "Severi"` → `20` unrelated lines (`Severity`, `Severi-Brauer`, `Chiaselotti`, `Djokovic-Severini-Szollosi`).

## 3. Citation Graphs
- **DataCite** (`"RTA.2012.288" OR ("Severi" "Combinatory Logic")`): `HTTP 200`, `total=1` (`10.4230/lipics.rta.2012.288` itself).
- **Crossref** (`10.4230/LIPIcs.RTA.2012.288`): `HTTP 404` (Dagstuhl/LIPIcs registers DOIs with DataCite, not Crossref).
- **OpenCitations v2** (`doi:10.4230/LIPIcs.RTA.2012.288`): `HTTP 200`, `0` citers (`[]`).
- **Semantic Scholar (`S2`):** `HTTP 200` on `DOI:10.4230/LIPIcs.RTA.2012.288` — **`cnt=1, got=1`**:
  1. Endrullis, Hendriks & Klop (2012), *Highlights in infinitary rewriting and lambda calculus*, *TCS* `464:48–71`, [`doi:10.1016/j.tcs.2012.08.018`](https://doi.org/10.1016/j.tcs.2012.08.018) (marked BRONZE OA; `doi.org` served HTML redirect, `few.vu.nl` mirror returned `404` — unread, disclosed residual).
  - Subsequent `S2` title search hit `HTTP 429` (stopped immediately).
- **OpenAlex (`OA`):** held off (`HTTP 429` window until `~04:40Z`).

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com` (`tools/isitsolved_watch.py`): `0` matches.
- `lefttosolve.com` (`?q=Severi`): `47` Néron–Severi hits, `0` matches.
- `hexagonmath.org` (`?search=weak+overlap+confluence`): `0` matches (unrelated fuzzy hits).
- `zenodo.org` (`"Meaningless Sets in Infinitary Combinatory Logic"`): `total=0` (note: unquoted OR query hit `580` unrelated `Severi` biology/medical items).
- `datacite.org`: `total=1` (self only).
- `hal.science` (`"RTA.2012.288" OR ("Severi" "hypercollapsing")`): `numFound=0`.
- `figshare.com` (`POST` `"Severi weak overlap confluence"`): `[]`.

## 5. Web Searches (7 queries)
- `"RTA.2012.288" OR ("Severi" "de Vries" "weak overlap") OR ("hypercollapsing" "indiscernibility" "confluence")` — paper itself + `RTA 2011` (`LIPIcs 10:313–328`).
- `("Paula Severi" "Fer-Jan de Vries") ("Combinatory Logic" OR "meaningless" OR "confluence" OR "infinitary") after:2012` — `RTA 2012` only.
- `("Endrullis" "Hendriks" "Klop" "meaningless" OR "464" "infinitary") ("weak overlap" OR "hypercollapsing" OR "Severi")` — *TCS* `464` survey only.
- `("meaningless terms" "weak overlap") OR ("Definition 7.1" "Severi" "de Vries") OR ("infinitary combinatory logic" "meaningless" "confluence" 2013..2026)` — no follow-up resolution.
- `"Meaningless Sets in Infinitary Combinatory Logic" ("open" OR "solved" OR "conjecture" OR "counterexample" OR "refut")` — no disproof.
- `"Decomposing the lattice of meaningless sets" OR ("Paula Severi" "combinatory logic" "meaningless" -RTA.2012.288)` — *WoLLIC 2011* only.
- `"Severi" "2012" "288" "hypercollapsing" OR ("meaningless sets" "infinitary combinatory logic" "Theorem 7.4" OR "Theorem 7.6")` — `RTA 2012` only.

## 6. Disclosed Residuals & Scope Note
- **Unread citing survey:** `Endrullis, Hendriks & Klop` (2012), *TCS* `464:48–71` (`10.1016/j.tcs.2012.08.018`, ScienceDirect HTML / `few.vu.nl` `404`). Priority Gate 3 check if an OA copy (e.g. `endrullis.de` / `research.vu.nl`) is reachable.
- **`OpenAlex` hold-off (`~04:40Z`)** and **`S2` title-search `429`** (exact DOI query `cnt=1` succeeded); non-DOI / post-2012 theses or papers (e.g., Bahr, Czajka, Endrullis, de Vries, Severi) carry residual undercount risk.
- **DBLP** behind Anubis PoW (skipped); **GitHub Search API** held off (`403` earlier).
- **Statement-scope note (disclosed in `TARGET.md`):** Disproves the literally printed conjecture using `Definition 7.1(3)` (`U ∪ R`), which also exposes the skipped `SMNx ∈ R \ U` case in `Theorem 7.4(3)` (p. 300); whether the strengthened `Definition 7.1(3')` (`SMNP ∈ U`) + hypercollapseness implies confluence remains open.
