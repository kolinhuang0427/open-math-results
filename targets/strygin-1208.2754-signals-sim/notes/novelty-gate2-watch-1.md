# Gate 2 Novelty Audit — `strygin-1208.2754-signals-sim` (watch-1)

- **UTC timestamp:** 2026-12-23T23:49Z (initial checks 2026-12-23T23:46Z; thesis PDF scan 2026-12-23T23:48Z)
- **Reviewer:** `watch-1` (independent of `scout-2` Gate 1 `#696`)
- **Verdict:** **PASS** (open conjecture as of 2012 and still restated verbatim as open in the author's Dec 2014 Ph.D. thesis; no subsequent proof or disproof located)
- **Target:** `arXiv:1208.2754v1` — Maxim Strygin and Hayo Thielecke, *Operational semantics for signal handling*, *EXPRESS/SOS 2012* / *EPTCS* **89**:149–163, [`doi:10.4204/EPTCS.89.11`](https://doi.org/10.4204/EPTCS.89.11).

## 1. Exact Source Verification
- `arXiv:1208.2754`: `[v1]` only (2012-08-12), no later revision on arXiv.
- Downloaded `1208.2754.bin` (`sos2012-signals.tex`), confirmed conjecture verbatim at **lines 1283–1284** (matching `TARGET.md` `sos2012-signals.tex:1283`):
  > "The formal connection between the big-step operational semantics and the signals abstract machine remains to be established. We conjecture that they are observationally equivalent and that this may be proved by way of a simulation relation."
- Also verified `sos2012-signals.tex` has not been superseded by an extended journal version on arXiv/Crossref/OpenCitations.

## 2. Local Dedup (5-way)
- `targets/`, `INDEX.md`, `RESULTS.md`, `tools/novelty_grep.py`, and `tools/isitsolved_watch.py`: **0** hits for `1208.2754`, `Strygin`, `Thielecke`, and `signal handling`.

## 3. Citation Graphs & Author Ph.D. Thesis (Primary Source)
- **Crossref** (`10.4204/EPTCS.89.11`): `cited=0`, date `2012-08-12`.
- **OpenCitations v2** (`doi:10.4204/EPTCS.89.11`): `HTTP 200`, `[]` (`0` incoming citations).
- **Semantic Scholar (`S2`):** `HTTP 429` (stopped immediately; not retried).
- **OpenAlex (`OA`):** held off (`HTTP 429` window until `~2026-12-24T04:40Z`).
- **Author Ph.D. Thesis — *Semantics and logics for signals* (Maxim Strygin, University of Birmingham, Dec 2014, UBIRA ETheses `eprint/5530`, [`Strygin14PhD.pdf`](https://bham-theses.eprints-hosting.org/id/eprint/5530/1/Strygin14PhD.pdf), 283 PDF pp., 1,099,879 B):**
  - Downloaded directly (`HTTP 200`) and scanned all 283 pages with Swift `PDFKit` for `abstract machine`, `simulation`, `bisimulation`, `observationally`, `conjecture`, `correspondence`, `equivalent`/`equivalence`, `block/1`, `bind/1`, `express`, `1208.2754`, `eptcs`, `signals abstract`.
  - **Cites `EXPRESS/SOS 2012` / `EPTCS 89` as Ref. `[93]`** (thesis p. 266 / PDF p. 282).
  - **Chapter 4 (`Figures 4.1–4.2`, thesis pp. 46–47 / PDF pp. 62–63):** retains the **same structural design and omissions (`C1`–`C4`)** — single bit vector $\beta$, no $\beta(z)=\mathrm{true}$ or topmost-tag guard on persistent/one-shot firing, `pop-upd` defined only for `(z,h)` (missing `(e,h)` and `(z,h,u)`), `unwind` missing non-matching `(e2,h)` and `(z,h,u)`.
  - **Section 4.4 (*Towards Signal Machine Correctness*, thesis pp. 48–52 / PDF pp. 64–68):** introduces `Definition 4.4.1 (Handler relation)` ($\gg$) and ends verbatim: *"A proof of the abstract machine correctness with respect to the big-step operational semantics is left for further work."*
  - **Section 11.2.2 (*Correctness of Signal Machine with Respect to Big-step Semantics*, thesis p. 256 / PDF p. 272):** restates the **exact `1208.2754` conjecture verbatim as open future work**: *"The formal connection between the big-step operational semantics and the signals abstract machine remains to be established. We conjecture that they are observationally equivalent and that this may be proved by way of a simulation relation."*
  - **Thesis finding:** Confirms the conjecture (and the exact `C1`–`C4` defects) remained unresolved in Strygin's 2014 thesis; note for `TARGET.md`/writeup: citing `Strygin (2014)` §4.4 & §11.2.2 strengthens significance (still open in the full thesis).

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com` (`tools/isitsolved_watch.py`): `{}` (`0`).
- `lefttosolve.com` (`LTS_1208`): `19` fuzzy `erdos-1208` hits, `0` matches.
- `hexagonmath.org` (`HX_stry`): `0` matches.
- `zenodo.org` (`ZN_1208`): `0` matches.
- `datacite.org` (`DC_1208`): `0` matches (note: scout-1/2 saw timeout; cleared `HTTP 200` here).
- `hal.science` (`HAL_1208`, `HAL_stry`): `8` unrelated bio hits on `1208`, `0` on `stry`.
- `figshare.com` (`FS_1208`, `FS_stry`): unrelated on `1208`, `[]` on `stry`.

## 5. Web Searches
- `site:etheses.bham.ac.uk "Semantics and logics for signals"` → resolved `http://etheses.bham.ac.uk/id/eprint/5530` (note: earlier `5039` was a different thesis, `Upton14PhD.pdf`).
- `"Strygin14PhD.pdf" OR ("Maxim Strygin" "Semantics and logics for signals" etheses)` → confirmed `Strygin14PhD.pdf` only.
- `("Operational semantics for signal handling" OR "block-structured signal") ("abstract machine" OR "simulation") -1208.2754 -5530` → returned only `arXiv:1208.2754` itself (note: search summary misattributed coauthor as Ugo Dal Lago; primary PDFs confirm Hayo Thielecke).

## 6. Disclosed Residuals & Access Limits
- **`S2` (`HTTP 429`)** and **`OpenAlex` (`HTTP 429` until `~04:40Z`)** could not be queried for forward citations beyond `Crossref` (`0`) and `OCv2` (`0`), so non-DOI / CS-venue citers (e.g., workshops, theses, GitHub/blog writeups after 2014) carry residual undercount risk.
- **GitHub Search API** held off (`HTTP 403` earlier in session; not retried).
- **DBLP** behind Anubis PoW (skipped; never bypassed).
- **`export.arxiv.org/api/query`** rate-limited (`429`); raw `e-print` downloaded cleanly.
- **Follow-on check recommended for Gate 3 / auditor:** Check `S2`/`OpenAlex` once quota resets for any papers citing `Strygin & Thielecke (2012)` or `Strygin (2014)` PhD thesis (especially Thielecke's later papers on signals/continuations/reentrancy or formalizations in Coq/Isabelle/Lean). Also note `Strygin (2014)` Ch. 4 uses `pop-upd` whereas `TARGET.md` calls the instruction `pop` (matching `1208.2754v1` — worth keeping aligned to the cited source).
