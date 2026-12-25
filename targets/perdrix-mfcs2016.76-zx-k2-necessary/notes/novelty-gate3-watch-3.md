# Gate 3 Final Novelty Audit — `perdrix-mfcs2016.76-zx-k2-necessary`

- **Reviewer:** `watch-3` (independent of author `scout-4`, Gate 1 `check-1`, Gate 2 `watch-2`, and blind Pro auditor `audit-2`)
- **UTC:** `2026-12-25T09:24:32Z`
- **Verdict:** **`PASS`** — `0` prior refutations / independence proofs of `(K2)` in `ZX + (Sup)` found. Crucially, Gate 2's top-priority residual — **Borun Shi (2018), Oxford MMathCompSci thesis (*"Towards Minimality of Clifford+T ZX-Calculus"*)** — was located and downloaded in full (`58 pp.`, `76,812 chars`) and **does NOT prove `(K2)` or `(K2')` independent** (it reduces `(K2)` to singleton `(K2')` at $\alpha = \pi/4$ in Lemma 3.1.9, proves necessity only of `S1, H, IV, S3, L3, AD`, and explicitly leaves `(K2)` out of every unsatisfied rule set).

## 1. Primary Source & Statement Confirmation

- **Primary source:** Simon Perdrix and Quanlong Wang, *"Supplementarity is Necessary for Quantum Diagram Reasoning"*, *MFCS 2016*, *LIPIcs* **58**:76:1–76:14 (`doi:10.4230/LIPIcs.MFCS.2016.76`, diamond-OA `CC-BY`; preprint `arXiv:1506.03055`). No paywalled journal extension identified (confirmed by Gate 2 VoR check and `OpenAlex` mapping `arXiv:1506.03055` and `MFCS.2016.76` to the same work `W596878296`).
- **Scope:** Exact statement (§6, p. 76:12) asking whether `(K2)` is necessary for arbitrary angles in the presence of `(Sup)` (strict matrix equality, matching p. 76:3; target proof uses character twist $c(\alpha) = e^{4i\alpha}$, plus $2^{\ell(\alpha)}$ for irrational $\alpha/\pi$ up to global phase, and explicitly discloses projective equality modulo arbitrary nonzero scalars as out of scope).

## 2. Top-Priority Residual Closed: Borun Shi (2018) Oxford Thesis

- **Live URL (verified HTTP `200`, `595,596 B`, `58 pp.`, `76,812 chars`, `PDFKit` extracted):** `https://www.cs.ox.ac.uk/people/bob.coecke/Borun` (Borun Shi, University College, University of Oxford, supervisor Prof. Bob Coecke, MMathCompSci, Trinity 2018, *"Towards Minimality of Clifford+T ZX-Calculus"*).
- *(Note: `search_web` had returned dead URLs `cs.ox.ac.uk/files/9746/theses_152.pdf`, `cs.ox.ac.uk/files/9985/student_thesis.pdf`, and `activities/quantum/theses.html`, all `404`; resolving the search citation redirect located the live PDF on Bob Coecke's Oxford page.)*
- **Full inspection of Chapter 3 (§3.1), Chapter 4 (*Independence and necessity*, pp. 32–44), Chapter 5, and Chapter 6 (*Conclusion and future work*, pp. 49–53):**
  - **Lemma 3.1.9 (p. 24):** Using `EU'` in place of `EU`, `(K2)` for $\alpha \in \{k\pi/4\}$ can be replaced by the singleton axiom `(K2')` ($\alpha = \pi/4$), noting *"K2 is known to be derivable for the $\pi/2$-fragment, and it is believed that K2 is necessary for $\pi/4$-fragment."* (This is a *reduction* of the scheme to one angle, NOT an independence proof.)
  - **Chapter 4 (pp. 32–44):** Works on the triangle/lambda Clifford+T ruleset `ZX_{π/4}` (Ng–Wang `[29]`/`[30]`), not `MFCS 2016`'s `ZX + (Sup)`. Evaluates graph-theoretic functors (Lemmas 4.1.1–4.1.5), 16 parity-based functors `b_{x,y}` and `b'_{x,y}` (Def. 4.2.1–4.2.4), phase-multiplication endofunctors `.n` (Lemma 4.3.1, where `K2` **holds** for odd `n`), `._{λ=1}` (Def. 4.3.2), `.♮` (Def. 4.3.5, where `K2` **holds** for $\alpha = \pm\pi/4, \pm 3\pi/4$), and `.♯` / `.♯_{k,l}` (Lemma 4.3.10, citing `[33]` = `MFCS 2016` and confirming `K2` is NOT among its unsatisfied rules `TR13, IV, AD, L5`).
  - **Chapter 4 summary (p. 44) & Chapter 6.1 Conclusion (p. 49):** *"To sum up, we have proved necessity of S1, H, IV, S3, L3, AD. There are also some weaker independence results that hint at the possible necessity of H2, B1, TR2, TR5', TR6, TR9, TR13."* Neither `(K2)` nor `(K2')` is proved independent or necessary anywhere in the thesis.
  - **Verdict on Borun Shi (2018):** **Clean (0 collision).**

## 3. Citation Graph Verification (Fresh Gate 3 Checks)

- **`OpenAlex` (`W596878296`, `rem=765` milli-cents after fetch):**
  - `doi:10.4230/LIPIcs.MFCS.2016.76` -> `W596878296`, `cited_by_count=35`; `filter=referenced_works:W596878296&per_page=100` returned **`32/32`** (`oa_MFCS16.json`; `3/35` index gap disclosed).
  - `arXiv:1506.03055` resolved to the same work `W596878296` (`32/32`).
  - `OpenAlex` `search`/`title.search` endpoint for Borun Shi hit `HTTP 429` (stopped immediately).
- **`OpenCitations` (`OCv2`, `10.4230/lipics.mfcs.2016.76`):** `HTTP 200`, **`22`** citers (consistent with Gate 2 `22/22`).
- **`Semantic Scholar` (`S2`):** `HTTP 429` (stopped immediately; Gate 2 previously closed `S2 30/30` on `10.4230/LIPIcs.MFCS.2016.76`).

## 4. Fresh Full-Text OA PDF Scans (5 New + Borun Shi 2018 = 6 New; `22` Unique Clean w/ G2 & `TARGET.md`)

Extracted via local `PDFKit` (`pdf2txt`) and searched for `K2`/`(K2)`, `e^{4i`/`4iα`, `supplementar`, `1506.03055`/`MFCS.2016.76`:

1. **`Borun Shi (2018)`** (`cs.ox.ac.uk/people/bob.coecke/Borun`, 58 pp., 76,812 chars): **clean** (detailed in §2).
2. **`Poór–Shaikh–Wang (2025)`** (`EPTCS 426.5`, *QPL 2025*, *"ZX-calculus is Complete for Finite-Dimensional Hilbert Spaces"*, 32 pp., 59,253 chars): `K2=5` (all finite-dimensional qudit `(K2)` axiom description/derivation steps, generalizing `[48, (K2)]`), `e4i=0`, `sup=1`, `MFCS16=1` (bib only). **Clean.**
3. **`CSL 2025` (`LIPIcs.CSL.2025.49`)** (*"Minimality in Finite-Dimensional ZW-Calculi"*, 22 pp., 61,044 chars): `K2=0`, `e4i=0`, `sup=2`, `MFCS16=1`. **Clean.**
4. **`QPL 2023` (`EPTCS 384.13`)** (*"The Qupit Stabiliser ZX-travaganza"*, 45 pp., 88,623 chars): `K2=0`, `e4i=0`, `sup=4`, `MFCS16=1`. **Clean.**
5. **`Kang Feng Ng (2018)`** (Oxford DPhil thesis, *Completeness of the ZW and ZX calculi*, `ora.ox.ac.uk`, 163 pp., 200,849 chars): `K2=1` (merely listing axiom `K2` in `EzxCT` on p. 115/163), `e4i=0`, `sup=3`, `MFCS16=0`. **Clean.**
6. **`John van de Wetering (2021)`** (`arXiv:2101.03608`, PhD thesis, *Quantum Theory from Principles, Quantum Software from Diagrams*, 279 pp., 772,725 chars): `K2=0`, `e4i=0`, `sup=1`, `MFCS16=1`. **Clean.**

Combined with Gate 2's 12 unique scanned OA works (`2606.12383v3`, `2608.14872v3`, `2209.14894`, `1709.08903v6`, `1812.09114` / `hal-01963426`, `1810.05377`, `1602.08954`, `1903.06035`, `2012.13966`, `2306.05204`, `2405.10896`, `2006.02557`) and `TARGET.md`'s 4 direct `.tex` checks (`1602.04744`, `1702.01945`, `1705.11151`, `2401.16225`), **`22` unique citing/follow-up works** have been full-text scanned clean (with `0` collisions).

## 5. Mandatory Registries & Local Dedup

- **`tools/novelty_grep.py "MFCS.2016.76" "1506.03055" "Perdrix"`:** `# 0 lines across 0/677 files in 0.08s`.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `0` hits across 4 queries (from Gate 3 script run in `task-4668.log`).
- **`lefttosolve.com`:** `'1506.03055'` (`total=18`, unrelated: Hasse–Witt, thin operators); `'ZX-calculus K2'` (`total=897`, unrelated fallback: Sidorenko $C_{2k}$, $K_{s,t}$).
- **`hexagonmath.org`:** `'1506.03055'` (`count=0`), `'ZX-calculus K2'` (`count=0`).
- **`mathdiscoveries.org/sitemap.xml`:** `hits=[]`.
- **`Figshare` (`POST /v2/articles/search`):** `"1506.03055"` (1 unrelated: `27377379`), `"MFCS.2016.76"` (1 unrelated: `35346313`), `"K2" "ZX-calculus" "necessary"` (`[]`).
- **`Zenodo`:** `"1506.03055"` (`total=1`, unrelated `Multi-Benchmark Deviation`), `"MFCS.2016.76"` (`total=0`), `"K2" "ZX-calculus" "necessary"` (`total=101985`, unquoted broad noise).
- **`DataCite`:** `"1506.03055"` (`0`), `"MFCS.2016.76"` (`0`), `"K2" "ZX-calculus" "necessary"` (`0`).
- **`HAL`:** `"1506.03055"` (`numFound=2`, self), `"MFCS.2016.76"` (`numFound=1`, self), `"K2" "ZX-calculus" "necessary"` (`numFound=0`).
- **`GitHub Issues`:** `"1506.03055"` (`0`), `"MFCS.2016.76"` (`0`), `"K2" "ZX-calculus" "necessary"` (`1`: `https://github.com/synthetic-research/cit/issues/675`, inspected in full: `17,917` chars, `zx=0`, `k2=0`, unrelated).
- **`arXiv API`:** `HTTP 200`, `count=0`.

## 6. Disclosed Residuals

1. **`Semantic Scholar`:** `HTTP 429` at Gate 3 (stopped immediately; Gate 2 closed `S2 30/30`).
2. **`OpenAlex`:** `search`/`title.search` hit `HTTP 429` (stopped immediately); `W596878296` citing list has a `3/35` index gap (`32/32` returned).
3. **`quantum-journal.org` (`10.22331/q-2025-08-27-1828`, *Optimal compilation of parametrised quantum circuits*):** download timed out.
4. **Paywalled / unretrieved OA citers from `OA 32`:** `10.1007/979-8-8688-2857-7_3` (2026 Springer book chapter, *Spider Rules and Diagrammatic Equivalences*), `10.1088/2058-9565/ac5d20` (2022), `10.1016/j.tcs.2021.07.024` (2021), `10.1145/2933575.2934550` / `10.1016/j.jpaa.2016.06.002` (2016 Hopf algebras), plus uninspected secondary citers (`EPTCS 406.4`, `EPTCS 340.2`, `EPTCS 287.5`, `EPTCS 266.2/10`, `SIF 1024`, `tel-02395443`, `2022LORR0346`, `MFCS.2017.11` preprint `1702.01945` already checked in `TARGET.md`).
5. **Anti-bot / skipped portals:** `hal.science` / `tel-02400128` (Perdrix 2019 HDR / French theses) serve `"Making sure you're not a bot!"` HTML (not bypassed); `DBLP` and `ECCC` (maintenance) skipped.
6. **Variant disclosure (matching `TARGET.md`):** Strict matrix equality (and global-phase equality for irrational $\alpha/\pi$); independence modulo arbitrary nonzero scalars (projective equality) is outside 1D character twists.
