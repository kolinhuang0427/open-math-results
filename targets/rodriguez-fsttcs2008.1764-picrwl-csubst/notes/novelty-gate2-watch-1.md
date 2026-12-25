# Gate 2 Novelty Audit — `rodriguez-fsttcs2008.1764-picrwl-csubst` (watch-1)

- **UTC timestamp:** 2026-12-24T06:50Z (queries run 2026-12-24T06:47Z–06:49Z)
- **Reviewer:** `watch-1` (independent of `scout-4` `#908` and `check-1`)
- **Verdict:** **PASS** (open conjecture from `FSTTCS 2008`, `LIPIcs 2:328–339`, §4 p. 335; no proof or disproof located across `S2` `6/6`, `OCv2` `1/1`, all `.tex` files of `TPLP 2012` `1203.2431` + 3 sibling arXiv tarballs `0908.0494`/`1002.1833`/`1209.2617`, all 7 mandatory registries, and 6 web queries)
- **Target:** `doi:10.4230/LIPIcs.FSTTCS.2008.1764` — Juan Rodríguez-Hortalá, *A Hierarchy of Semantics for Non-deterministic Term Rewriting Systems*, *FSTTCS 2008*, *LIPIcs* **2**:328–339 (`CC-BY-NC-ND` on PDF p. 1).

## 1. Exact Primary Source Verification
- **LIPIcs VoR PDF** (`fsttcs08_1764.pdf`, 12 pp., 443,661 B): Scanned PDF p. 1 & p. 8 (VoR p. 335) with Swift `PDFKit`:
  - **§4, p. 335:** verbatim match: *"$\pi\mathrm{CRWL}$ is closed under $\mathrm{CSubst}_\perp$ too (see [19]), and we conjecture that for $\theta \in \mathrm{CSubst}_\perp^?$ if $\vdash_{\pi\mathrm{CRWL}} e \to t$ then $\llbracket t\theta \rrbracket^{\mathrm{pl}} \subseteq \llbracket e\theta \rrbracket^{\mathrm{pl}}$."*
  - License on PDF p. 1: **Creative Commons License-NC-ND**.

## 2. Local Dedup (5-way)
- `targets/*rodriguez*`, `targets/*1764*`, `targets/*picrwl*`, `targets/*crwl*`: none.
- `INDEX.md`, `RESULTS.md`, `targets/*/CONTESTED.md`: `0` hits.
- `tools/isitsolved_watch.py`: `0` hits for `FSTTCS.2008.1764` and `CRWL`.
- `tools/novelty_grep.py`: `0` lines across `0/568` files.

## 3. Citation Graphs & Sibling `.tex` Scans
- **Semantic Scholar (`S2`):** `HTTP 200`, **`6/6` citers** (all classified):
  1. `10.4204/EPTCS.173.7` / `arXiv:1501.02035` — Riesco & Rodríguez-Hortalá (2015), *Lifting Term Rewriting Derivations in Constructor Systems by Using Generators* (scanned by `scout-4`: clean).
  2. `10.1017/S147106841200004X` / `arXiv:1203.2431` — Riesco & Rodríguez-Hortalá (2012), *Singular and plural functions for functional logic programming* (*TPLP*): **all `.tex` files scanned** (`core.tex`, `hierarchy.tex`, `plurals.tex`, `spplural.tex`, `preliminaries.tex`, `proofs.tex`, `conclusions.tex`, `brief_implemen.tex`) — `proofs.tex:450–456` even comments out `CSubst_⊥` closedness as unused (`% parece que no se usa para nada`), and no theorem proves `CSubst_⊥^?` closedness!
  3. `10.1016/j.entcs.2010.08.039` — Riesco & Rodríguez-Hortalá (2010), *A Natural Implementation of Plural Semantics in Maude* (*ENTCS*, GOLD OA): redirected to Elsevier `linkinghub` HTML (unread — residual).
  4. `10.1145/1706356.1706373` — Riesco & Rodríguez-Hortalá (2010), *Programming with singular and plural non-deterministic functions* (*PEPM*): CLOSED (unread — residual).
  5. `10.1007/978-3-642-32943-2_10` — Riesco & Rodríguez-Hortalá (2012), *S-Narrowing for Constructor Systems* (*ICTAC*): CLOSED (unread — residual).
  6. `CorpusId:18988934` — *Adding Plural Arguments to Curry Programs* (*TPLP* submission): no OA PDF (unread — residual).
  - Follow-up `S2` query for `1203.2431` returned `HTTP 429` (stopped immediately).
- **OpenCitations v2 (`HTTP 200`):** `1/1` (`10.4204/eptcs.173.7`).
- **3 sibling UCM arXiv tarballs scanned directly (`HTTP 200`):**
  - `arXiv:0908.0494`: defines `\icsus` macro (`L710`), `0` hits proving `CSubst_⊥^?` closedness.
  - `arXiv:1002.1833`: defines `\icsus` macro (`L106`), `0` hits proving `CSubst_⊥^?` closedness.
  - `arXiv:1209.2617`: `0` hits proving `CSubst_⊥^?` closedness.
- **OpenAlex (`OA`):** held off (`$0` daily IP budget, resets `2026-12-25T04:40Z` per `#904`).

## 4. Mandatory Registries (all `HTTP 200`)
- `isitsolved.com`: `0` matches.
- `lefttosolve.com` (`?q=FSTTCS.2008.1764`): `207` fuzzy hits.
- `hexagonmath.org` (`?search=CRWL+plural+semantics`): `0` matches.
- `zenodo.org`: `1` unrelated hit (*Verification of CRWL Programs with Rewriting Logic*).
- `datacite.org`: `0` matches (retried once after transient `000`).
- `hal.science`: `0` matches.
- `figshare.com` (`POST`): `0` matches.

## 5. Web Searches (6 queries)
- Surfaced **Juan Rodríguez-Hortalá (2010) Ph.D. Thesis, *Programming with non-determinism: a rewriting based approach*** (UCM, defended 2010-06-24; advisors F. J. López Fraguas & J. Sánchez Hernández; hosted on **Docta Complutense `docta.ucm.es`**, Angular/DSpace SPA — not bypassed, **high-priority Gate 3 residual**!).
- Also confirmed `SIC-10-08` (UCM TR `[19]`) is not indexed as open PDF, and *Adding Plural Arguments to Curry Programs* (Kiel) has no published proof of `CSubst_⊥^?` closedness.

## 6. Disclosed Residuals (Priority Checks for Gate 3)
- **Juan Rodríguez-Hortalá (2010) Ph.D. Thesis** (*Programming with non-determinism: a rewriting based approach*, `docta.ucm.es`, Angular SPA — **highest priority G3 check!**).
- **`TR SIC-10-08`** (UCM technical report `[19]`, unread).
- **4 unread `S2` citers:** `ENTCS 2010` (`10.1016/j.entcs.2010.08.039`, Elsevier redirect), `PEPM 2010` (`10.1145/1706356.1706373`), `ICTAC 2012` (`10.1007/978-3-642-32943-2_10`), `CorpusId:18988934` (*Adding Plural Arguments to Curry Programs*).
- **`OpenAlex` daily `$0` until `2026-12-25T04:40Z`**; `S2` `1203.2431` citers hit `429`; **DBLP** behind Anubis PoW (skipped); **GH Search API** held off (`403` earlier).
