# Gate 3 Novelty & Pre-Promotion Check — `walega-time2017.22-hs-horn-expressiveness`

- **Verdict:** **`G3_FAIL`** (**partial prior-art preemption** — `(Den)` and `(Den)` relativized to `(≤, Non-S)` are already proved in Wałęga's June 2020 PhD thesis; `(S)` and `(Dis)` remain genuinely open and unpreempted.)
- **Checked (UTC):** `2027-01-02T01:33:52Z`
- **OpenAlex credits:** `oa_cr=1` billed (`filter=cites:W2759505932&include_xpac=true&per-page=200`), `2` free single-DOI lookups (`W2759505932`, `W4285009574`), live **`x-ratelimit-remaining: 680`**.
- **Blindness & hygiene:** Independent check against primary VoR, citation graphs, public PDFs, arXiv API (via `tools/arxiv_fetch.py`), web search, local dedup, and watch snapshots. Did not read `COUNTEREXAMPLE.md`, `AUDIT.md`, or Gate 2 notes. Did not edit `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `AUDIT.md`, or `RESULTS.md`. No `git`/`gh` commands run.

## 1. Preempting Prior Art Found — Wałęga (June 2020) PhD Thesis

- **Source:** Przemysław Andrzej Wałęga, *Sub-Propositional Fragments of Halpern-Shoham Logic: Between Expressiveness and Complexity*, PhD thesis, University of Warsaw, Faculty of Philosophy and Sociology, Institute of Philosophy, Warsaw, June 2020 (supervisors: dr hab. Joanna Golińska-Pilarek and dr Michał Zawidzki).
- **Access & fingerprint:** Publicly linked directly from the author's homepage `http://walega.pl/` (`302` → `https://sites.google.com/site/pawalega`, *"thesis is available here"*) → `https://drive.google.com/file/d/1sKDG9XOsJcgEN1QItOLr1e0MBmmwRTTc/view?usp=sharing`. Downloaded cleanly (`HTTP 200`, `1,679,481` B, `227` PDF pp., SHA-256 `0bb7b7ea574e1f4a85ad3eaaa9f6a5b072817cd30a9ee687e82f932a03250497`).
- **Directly preempted claims in `TARGET.md`:**
  1. **Theorem 3.13 (thesis pp. `57–58`, PDF pp. `69–70`, Figure 3.1; via Definition 3.11 surjective bounded morphism & Theorem 3.12 frame-validity preservation):** *"Dense frames are not HS-definable with respect to reflexive frames."* Constructs the exact surjective bounded morphism $f : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$ given by $f(\langle x, y \rangle) = \langle \lceil x \rceil, \lceil y \rceil \rangle$. *(The thesis verifies `zig`/`zag` explicitly for $\mathrm{A}_\le$ and states the remaining cases are similar; direct check confirms all 12 reflexive relations satisfy `zig` and `zag` under $\lceil \cdot \rceil$.)* This directly preempts the target's **`(Den)`** undefinability claim and its $f_3 : I^+(\mathbb{Q}) \twoheadrightarrow I^+(\mathbb{Z})$ construction.
  2. **Corollary 3.14 (thesis p. `58`, PDF p. `70`):** *"Dense frames are not HS-definable with respect to reflexive frames which are non-strict."* This directly preempts the target's secondary claim refuting **`(Den)` relativized to `(≤, Non-S)`**.
  3. **Table 3.5 (thesis p. `87`, PDF p. `99`, visually verified):** Summarizes definability w.r.t. reflexive frames in `HS` as: non-strict = `✓` (Theorem 3.10), strict = `?`, discrete = `?`, **dense = `−`** (Theorem 3.13); and in `HS^i` (with nominals) as: non-strict = `✓`, strict = `✓` (Theorem 3.16), discrete = `?`, dense = `✓` (Theorem 3.15).
- **Unpreempted claims (clean re-scoping path):**
  - **`(S)` (strict frames)** and **`(Dis)` (discrete frames)** under reflexive semantics in `HS` (without nominals) are explicitly marked **open (`?`)** in Table 3.5 (thesis p. `87`, PDF p. `99`), on thesis p. `60` (PDF p. `72`), and in Chapter 5 Open Problem 1 (thesis p. `178`, PDF p. `190`, noting `(Dis)` remains open even in `HS^i`).
  - Full-text scan of all `227` PDF pp. (`532,475` chars) returned `0` occurrences of `Z + Z`, `Z + N`, or `lexicograph`.
  - Thesis p. `58` (PDF p. `70`) also notes `(Den)` relativized solely to `(≤, S)` remains open, matching the out-of-scope note in `TARGET.md`.
  - **Actionable re-scope:** Narrow the target to `(S)` and `(Dis)` only (retaining `f_1` for `(S)` and `f_2` for `(Dis)`), drop `(Den)` and `f_3` as new results while citing Wałęga (2020) Theorem 3.13 and Corollary 3.14 as prior art, and re-run audit and Gate 3 on the re-scoped claims.

## 2. Primary VoR & Target Artifact Checks

- **VoR PDF:** `https://drops.dagstuhl.de/storage/00lipics/lipics-vol090-time2017/LIPIcs.TIME.2017.22/LIPIcs.TIME.2017.22.pdf` (`HTTP 200`, `648,506` B, `18` pp., `52,300` chars). SHA-256 `7ec073104ba524c3fd599b8dd150a865f135bc2b70e420418e0cf35d9c44b630` (exact match to `TARGET.md`).
- **License:** Compiled PDF p. `1` footer prints `© Przemysław Andrzej Wałęga; licensed under Creative Commons License CC-BY` (no version digit); DataCite lists `cc by 3.0` (`https://creativecommons.org/licenses/by/3.0/legalcode`).
- **Errata / visual glyph check:** Dagstuhl landing page `HTTP 200`, `0` matches for `errat`/`corrig`/`retract`/`withdraw`/`addend`; OpenAlex `is_retracted: False`. Visual inspection of PDF p. `22:4` confirms the overbar glyph is present on $\mathrm{rel}_{\overline{E}}$ (`x' < x, y = y'`), matching the diagram and all 12 relations.
- **`verify.py` SHA-256:** `798658ca344ad77c18a4922ceba853c6116530c2ded551f030692c36ec58ee4c` (unchanged).

## 3. Citation Graphs, OA PDFs, arXiv, Web & Local Dedup

- **OpenAlex (`W2759505932`, `1` billed cr, `oa_rem=680`):** `cited_by_count=1`, `filter=cites:W2759505932&include_xpac=true&per-page=200` returned `1/1` (`0` delta): `W4285009574` (*Ann. Pure Appl. Logic* 174(1):103165, 2022/2023, `10.1016/j.apal.2022.103165`, *"Computational complexity of hybrid interval temporal logics"*, `oa_status=hybrid`, `cc-by`). Its abstract (`0`-cr OA + S2 lookup) confirms it studies hybridization (nominals and satisfaction operators) and computational complexity, not reflexive frame definability. Its `3/3` Semantic Scholar citers (Bellomarini et al. *TPLP* 2025 `2412.13019`, Glushkova–Stoyanov 2023 `10.1109/InfoTech58664.2023.10266885`, Wałęga–Zawidzki–Haase *KR* 2023 `10.24963/kr.2023/66`) are Temporal Vadalog, smart-city modeling, and LTL entailed facts.
- **DataCite (`10.4230/LIPIcs.TIME.2017.22`):** `HTTP 200`, `citationCount=0`, `cc by 3.0`.
- **Crossref:** `HTTP 404` (LIPIcs metadata is registered via DataCite).
- **OpenCitations `OCv2`:** `301` → `api.opencitations.net` `HTTP 200`, `0` citations.
- **Semantic Scholar (`S2`):** `HTTP 200`, `2/2` citations:
  1. Wałęga, *TIME 2018* (`10.4230/LIPIcs.TIME.2018.23`, *"Computational Complexity of a Core Fragment of Halpern-Shoham Logic"*): OA PDF downloaded & scanned (`18` pp., `45,012` chars) — `0` hits for `definab`/`open question`/`p-morph`/`bounded morph`.
  2. Kernberger (2019), PhD thesis (`10.17170/KOBRA-20191209834`, *"Hybrid Branching-Time Logics"*): `kobra.uni-kassel.de/handle/123456789/11380` gated by Anubis JS PoW (residual).
- **Additional Wałęga OA PDFs scanned in full:**
  - *IJCAI 2017* DC (`ijcai.org/proceedings/2017/0769.pdf`, `2` pp., `9,135` chars): overview only, `0` definability theorems.
  - *LPAR-22* Workshop 2018 (*Kalpa* Vol. 9, pp. `91–106`, `easychair.org/publications/open/BHg5`, *"On Disallowing Punctual Intervals in Reflexive Semantics of Halpern-Shoham Logic"*, `16` pp., `37,768` chars): complexity over `(≤, S, Dis)`; `0` hits for `definab`/`(Dis)`/`(Den)`/`p-morph`/`bounded morph`.
  - Author publications page `https://sites.google.com/site/pawalega/publications-cv` (`HTTP 200`): lists no journal follow-up to thesis Section 3.1; `2019–2026` publications cover DatalogMTL, definite descriptions, and temporal GNNs.
- **HAL:** `HTTP 200`, `numFound=0`.
- **Zenodo:** `HTTP 200`, `4,553` broad noisy hits (linguistic/AI papers; `0` relevant in top `15`).
- **arXiv (`tools/arxiv_fetch.py`, `4` queries, all `RC=0`):** `5` (`all:"Halpern-Shoham"` + reflexive/irreflexive/definable/expressiveness), `0` (`au:Walega` + HS), `0` (`interval temporal logic` + `frame definability`), `2` (`Halpern-Shoham` + `discrete` + `dense`: `1604.03515v5`, `1010.4529v1`) — `0` collisions.
- **Web (`12` queries) & local/watch dedup:** Checked `targets/`, `RESULTS.md`, `INDEX.md`, `../open-conjectures/conjectures/`, `watch/snapshots/` (JSON-safe scan), `watch/logs/`, `CONTESTED.md`, and `eulersolve.html` (Project Euler Solutions). `0` collisions (`bresolin-eptcs2016-subprop-modal-strong-hier` is a distinct sub-propositional hierarchy target).

## 4. Disclosed Residuals

- `sciencedirect.com/science/article/pii/S016800722200080X/pdf` (*APAL* 2022/2023 `cc-by` VoR) returned `HTTP 403` HTML bot gate (not bypassed; abstract verified via OpenAlex and S2).
- `kobra.uni-kassel.de/handle/123456789/11380` (Kernberger 2019 PhD thesis, *Hybrid Branching-Time Logics*) is gated by Anubis JS PoW (not bypassed; title indicates branching-time logics).
- `ora.ox.ac.uk` JSON search endpoint returned `HTTP 403` (not bypassed; Wałęga's PhD thesis was retrieved cleanly via his homepage link).
- Crossref returned `HTTP 404` for the DataCite-registered LIPIcs DOI; DBLP skipped (Anubis JS PoW); Zenodo broad query noisy (`4,553` total).
- `10.1109/InfoTech58664.2023.10266885` is closed (unrelated smart-city paper); `2412.13019` and `kr2023-0066` checked by abstract only (DatalogMTL / LTL).
- Wałęga (2020) Theorem 3.13 explicitly proves `zig`/`zag` only for $\mathrm{A}_\le$ and states the other cases are similar; spot-checking confirms all 12 reflexive relations satisfy `zig` and `zag`.
