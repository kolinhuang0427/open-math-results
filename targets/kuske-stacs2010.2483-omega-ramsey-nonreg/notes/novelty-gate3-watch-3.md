# Gate 3 Final Novelty Receipt — `kuske-stacs2010.2483-omega-ramsey-nonreg` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T07:50:41Z`
- **Reviewer:** `watch-3` (independent: `scout-3` authored, `check-1` verified, `watch-1` ran Gate 2, `audit-3` passed blind Pro audit)
- **Target:** `targets/kuske-stacs2010.2483-omega-ramsey-nonreg/` — Dietrich Kuske, *"Is Ramsey's Theorem $\omega$-automatic?"*, *STACS 2010* (*LIPIcs* **5**:537–548, `doi:10.4230/LIPIcs.STACS.2010.2483`, `arXiv:0912.2625v2`, `CC-BY-ND`), p. 548 (*Open questions*, 2nd question: whether $\{x : N(x) \text{ contains an infinite anticlique}\}$ is regular for $\omega$-automatic graphs).
- **Verdict:** **`PASS`** (no prior refutation found; Gate 2 priority residual `RWTH-2017-07663` **closed via full 194-page PDF scan**; *CSL 2017.35* p. 35:6 mis-citation independently confirmed verbatim; *POPL 2024* & *LICS 2022* confirm open; `BoundlessResearch/OpenProblems` PR #200 merged `2026-12-21` confirms Q1 still open).

## 1. Citation Graph Audit (`OpenAlex` + `OCv2` + `S2`)

- **OpenAlex (`W2187125912`, `doi:10.4230/LIPIcs.STACS.2010.2483`):** `HTTP 200` (`cited_by_count: 10`, `rem=$0.0951`); `filter=cites:W2187125912` returned `8` records (`HTTP 200`, `rem=$0.095`; subsequent `OA search` returned **`HTTP 429` — stopped immediately**):
  1. `2024` — Bergsträßer, Ganardi, Lin, Zetzsche, *"Ramsey Quantifiers in Linear Arithmetics"* (*POPL 2024*, `10.1145/3632843`, `arXiv:2311.04031`) — scanned in Gate 2 (`watch-1`) & confirmed in `AUDIT.md` §4: explicitly states eliminability of Ramsey quantifiers in $\omega$-automatic structures is *"a long-standing open problem [Kuske 2010]."*
  2. `2022` — Bergsträßer, Ganardi, Lin, Zetzsche, *"Ramsey Quantifiers over Automatic Structures"* (*LICS 2022*, `10.1145/3531130.3533346`, `arXiv:2205.09015v3`) — scanned in Gate 2: confirms still open.
  3. `2017` — Abu Zaid, Grädel, Reinhardt, *"Advice Automatic Structures and Uniformly Automatic Classes"* (*CSL 2017*, `10.4230/LIPIcs.CSL.2017.35`, `20` pp.) — **freshly re-downloaded & extracted (`PDFKit`, `1,171` lines)**; p. 35:6 lines 260–262 verbatim: *"The Ramsey quantifier is not regularity preserving anymore for $\omega$-automatic structures [17]."* Gives **no proof** and immediately proves Lemma 7 for **countable** $\omega$-automatic structures with advice; `[17]` is Kuske STACS 2010 itself, which leaves Q2 open on p. 548 (mis-citation).
  4. `2023` — Bergsträßer & Ganardi, *"Revisiting Membership Problems in Subclasses of Rational Relations"* (*LICS 2023*, `10.1109/LICS56636.2023.10175722`, `arXiv:2304.11034`) — scanned in Gate 2 (clean).
  5. `2012` — Abu Zaid, Grädel, Kaiser, *"The Field of Reals is not $\omega$-Automatic"* (*STACS 2012*, `10.4230/LIPIcs.STACS.2012.577`) — scanned in Gate 2 (clean).
  6. `2016` — **Faried Abu Zaid, *"Algorithmic Solutions via Model Theoretic Interpretations"*** (RWTH Aachen PhD thesis, `10.18154/rwth-2017-07663`, record `698352`) — **CLOSED Gate 2 priority residual!** Direct OA PDF `https://logic.rwth-aachen.de/pub/abuzaid/diss.pdf` (`1,316,006B`, **`194` pp.**, `7,878` lines via `PDFKit`). All occurrences of `ramsey`/`[77]`/`anticlique`/`regularity preserving` inspected: cites Kuske `[77]` only for embedding $(\{0,1\}^\omega, <_{\mathrm{lex}})$ and non-existence of uncountable $\omega$-automatic ordinals (pp. 12, 60–62, 71, 80); pp. 81–82 (Lemma 3.19 / Cor. 3.11) prove Ramsey-quantifier regularity **only for countable automatic structures over finite words with advice $\alpha$**. Contains **no** non-regularity proof for $\omega$-automatic structures.
  7. `2012` — duplicate RWTH record of `[5]` (`10.18154/rwth-conv-211654`).
  8. `2011` — Abu Zaid, *"Definability on $\omega$-Automatic Structures"* (OCR: *"Denability on !-Automatic Structures"*, RWTH Aachen diploma thesis, no DOI/OA URL) — **residual** (see §4).
- **OpenCitations v2 (`doi:10.4230/LIPIcs.STACS.2010.2483`):** `HTTP 200`, `4` records (`2205.09015`, `2304.11034`, `LICS 2023`, `POPL 2024` — all subsets of above).
- **Semantic Scholar (`DOI:10.4230/LIPIcs.STACS.2010.2483`):** `HTTP 404` (Gate 2 `watch-1` already retrieved `11/11` records via `ARXIV:0912.2625/citations`).

## 2. Additional Full-Text OA PDF Scans (Fresh at Gate 3)

- **`arXiv:2511.05323v2`** (*"Fast Ramsey Quantifier Elimination in LIRA (with applications to liveness checking)"*, *TACAS 2026*, `12` pp., `636` lines via `PDFKit`): pure LIRA/SMT-LIB quantifier elimination; `0` mentions of $\omega$-automatic or Kuske.
- **`arXiv:1202.0137v1`** (*"First-Order Model Checking on Generalisations of Pushdown Graphs"*, `255` pp., `14,336` lines via `PDFKit`): proves decidability of Ramsey quantifiers on tree-automatic structures (via reduction to `FO` on an $\omega$-automatic extension); `0` mentions of Kuske 2010 Q2 non-regularity.

## 3. Mandatory Registries, Local Snapshots & GitHub

- **`tools/novelty_grep.py` (`"0912.2625" "STACS.2010.2483" "omega-automatic" "Ramsey quantifier"`):** `0` lines across `0/668` files (`0.09s`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"0912.2625"` → `{}`, `"STACS.2010.2483"` → `{}`, `"Ramsey quantifier"` → `counts.report=8` (3 returned in `results`: Hindman, Erdős #550, Decay-Ramsey — all unrelated; 5 hidden by API cap), `"omega-automatic"` → `counts.report=32` (top 14 unrelated).
- **`lefttosolve.com` (`/api/search`):** `"omega-automatic"` `total=22` (all MO/Erdős unrelated); `"Ramsey quantifier"` `total=1` (`Erdos189` unrelated).
- **`hexagonmath.org` (`/api/v1/works`):** `total=0` on all 4 queries (`"omega-automatic"`, `"Ramsey quantifier"`, `"0912.2625"`, `"STACS.2010.2483"`).
- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200` (`50,228B`), `4` `gcd-omega-graph` hits (unrelated).
- **`Figshare` (`POST /v2/articles/search` `"omega-automatic Ramsey"`):** `HTTP 200`, `[]`.
- **`Zenodo`:** `"Ramsey quantifier" "omega-automatic"` → `1` (*TACAS 2026* AE artifacts for `2511.05323`); `"STACS.2010.2483"` → `0`; `"0912.2625"` → `0`. Broad `"omega-automatic" "Ramsey"` → `2,841` (noise).
- **`DataCite` (`"omega-automatic" AND Ramsey`):** `HTTP 200`, **`total=2`** (`10.4230/lipics.csl.2017.35` & `10.4230/lipics.stacs.2010.2483` — both audited above!).
- **`HAL` (`"omega-automatic" "Ramsey"`):** `HTTP 200`, `numFound=1` (`inria-00457041v1`, Kuske 2010 self-deposit).
- **`arXiv API`:**
  - `all:"omega-automatic" AND all:Ramsey` → `1` (`0912.2625v2`).
  - `all:"Ramsey quantifier" AND all:automatic` → `3` (`2205.09015v3`, `2511.05323v2`, `1202.0137v1` — all scanned clean).
  - `all:"0912.2625"` → `0`; `all:"STACS.2010.2483"` → `0`; `all:"omega-automatic" AND all:anticlique` → `1` (`0912.2625v2`).
- **`GitHub Issues/PRs` (`"omega-automatic" "Ramsey"`):** `total_count=5`, incl. **`BoundlessResearch/OpenProblems` PR #200** (merged `2026-12-21`, `CS-F-LOG-0138`: *"Is the infinite clique problem for $\omega$-regular relations decidable?"* — confirms Kuske 2010 Q1 still open as of Dec 21, 2026; cites Bergsträßer 2025 PhD thesis `doi:10.26204/KLUEDO/9049`). Other 4 hits unrelated.
- **`search_web` (8 targeted queries):** covered Abu Zaid 2011 diploma thesis, Kuske 2011 survey (*Contemp. Math.* **558**:467–487), Abu Zaid–Grädel–Kaiser–Pakusa 2014 (*TCS/MST* `10.1007/s00224-013-9508-6`), `RWTH-2017-07663` PDF URL discovery, and general `omega-automatic` + `Ramsey quantifier` literature — zero prior refutations surfaced.

## 4. Disclosed Residuals

1. **OpenAlex:** `2` of `cited_by_count=10` not returned by `filter=cites:W2187125912` (likely unindexed/merged records; Gate 2 `S2` returned `11` records); `OA search` hit `HTTP 429` and was halted immediately.
2. **Inaccessible / paywalled secondary literature:**
   - Abu Zaid, Grädel, Kaiser, Pakusa, *"Model-Theoretic Properties of $\omega$-Automatic Structures"*, *Theory Comput. Syst.* **55**(4):856–880, 2014 (`10.1007/s00224-013-9508-6`, Springer paywall; note Abu Zaid himself cites Kuske 2010 in *CSL 2017* rather than this 2014 paper).
   - Abu Zaid, *"Definability on $\omega$-Automatic Structures"* (2011 RWTH diploma thesis; `publications.rwth-aachen.de` behind `fast-challenge` JS shell — skipped without bypassing).
   - Kuske, *"(Un)countable and (non)effective versions of Ramsey's theorem"*, *Contemp. Math.* **558**:467–487, 2011 (AMS paywall).
   - Bergsträßer, 2025 PhD thesis (`doi:10.26204/KLUEDO/9049` → `https://kluedo.ub.rptu.de/9049`, `HTTP 403` — stopped).
3. **`isitsolved.com` API cap:** `"Ramsey quantifier"` reported `counts.report=8` with `3` entries returned; `"omega-automatic"` reported `32` with `14` returned.
4. **Mis-citation disclosure:** Recommend explicitly noting *CSL 2017.35* p. 35:6's unproved passing sentence attributing non-regularity to Kuske `[17]` (and contrasting it with Kuske 2010 p. 548 & *POPL 2024* `arXiv:2311.04031v1`) in any final write-up/release.
