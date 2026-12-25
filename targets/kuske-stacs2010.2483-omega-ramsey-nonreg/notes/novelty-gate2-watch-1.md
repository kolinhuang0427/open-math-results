# Gate 2 Novelty Audit — `kuske-stacs2010.2483-omega-ramsey-nonreg` (`watch-1`)

- **Timestamp (UTC):** `2026-12-24T16:15Z`
- **Reviewer:** `watch-1` (independent; excluded from Gate 3 on this target)
- **Target:** `kuske-stacs2010.2483-omega-ramsey-nonreg` — Dietrich Kuske, *"Is Ramsey's Theorem $\omega$-automatic?"*, *STACS 2010* (LIPIcs Vol. 5, pp. 537–548, `doi:10.4230/LIPIcs.STACS.2010.2483`, `arXiv:0912.2625v2`, CC-BY-ND), p. 548 (*Open questions*, 2nd question)
- **Verdict:** **PASS** (no prior refutation found; **Bergsträßer–Ganardi–Lin–Zetzsche *LICS 2022* and *POPL 2024* both still cite Kuske 2010 as a long-standing open problem**; erroneous attribution in *CSL 2017* noted; residuals disclosed below)

## 1. Verbatim Statement Verification (VoR PDF & `arXiv:0912.2625v2`)

Downloaded and extracted VoR `stacs2010_2483.pdf` (12 pp., `PDFKit`) and `0912.2625.pdf` (12 pp., `PDFKit`). Confirmed *Open questions*, p. 548 (lines 621–626; `0912.2625v2` lines 604–609):

> "A related question concerns Ramsey quantifiers. Rubin [Rub08] has shown that the set of nodes of an automatic graph whose neighbors contain an infinite anticlique is regular (his result is much more general, but this formulation suffices for our purpose). It is not clear whether this also holds for $\omega$-automatic graphs. A positive answer to this second question (assuming that it is effective) would entail an affirmative answer to the decidability question above."

- Matches `TARGET.md` verbatim. Also confirmed Kuske 2010 itself proves **no** non-regularity of the Ramsey quantifier (its Theorem 3.13 proves non-existence of regular infinite cliques/anticliques via $\not\sim_e$, which is distinct from non-regularity of $\{x : N(x) \text{ has an infinite anticlique}\}$).

## 2. Citation & Full-Text PDF Audits (`11` S2 + `4` OCv2 = `7/11` OA PDFs scanned)

- **Semantic Scholar (`ARXIV:0912.2625/citations`, `HTTP 200`, 1 call; 2nd meta call returned `429`, stopped):** **`11` citing records** (includes all `4/4` `OCv2` records):
  1. **`arXiv:2311.04031`** — Bergsträßer, Ganardi, Lin, Zetzsche, *"Ramsey Quantifiers in Linear Arithmetics"*, *POPL 2024* (`10.1145/3632843`, 33 pp.) — **PDF downloaded & scanned clean**; p. 2 line 137 **confirms still open**: *"the common extension of LIRA and automatic structures are the so-called $\omega$-automatic structures, for which eliminability of Ramsey quantifiers is a long-standing open problem [Kuske 2010]."*
  2. **`arXiv:2205.09015v3`** — Bergsträßer, Ganardi, Lin, Zetzsche, *"Ramsey Quantifiers over Automatic Structures: Complexity and Applications to Verification"*, *LICS 2022* (`10.1145/3531130.3533346`, 19 pp.) — **PDF downloaded & scanned clean**; line 1537–1538 **confirms still open** (`[16]` = Kuske 2010).
  3. **`arXiv:2304.11034`** — *"Revisiting Membership Problems in Subclasses of Rational Relations"*, *LICS 2023* (`10.1109/LICS56636.2023.10175722`) — **PDF downloaded & scanned clean** (only mentions Kuske–Lohrey `[40]` $\not\sim_e$ and bibliography `[32]`).
  4. **`10.4230/LIPIcs.CSL.2017.35`** — F. Abu Zaid, E. Grädel, F. Reinhardt, *"Advice Automatic Structures and Uniformly Automatic Classes"*, *CSL 2017* — **PDF downloaded & scanned**; **notable mis-citation** at p. 35:6 (line 261): asserts *"The Ramsey quantifier is not regularity preserving anymore for $\omega$-automatic structures [17]"* citing `[17]` = Kuske 2010 itself without proof (immediately moving to Lemma 7 for countable structures with advice). Because Kuske 2010 p. 548 explicitly leaves this open, `[17]` does **not** prove the claim.
  5. **`10.4230/LIPIcs.STACS.2012.577`** — F. Abu Zaid, E. Grädel, Ł. Kaiser, *"The Field of Reals is not $\omega$-Automatic"*, *STACS 2012* (12 pp.) — **PDF downloaded & scanned clean** (cites Kuske `[9]` for embedding $(\{0,1\}^\omega, <_{\mathrm{lex}})$ into uncountable $\omega$-automatic linear orders).
  6. **`arXiv:1205.1775`** — *"Automatic Ordinals"* (*IJUC* 2012) — **PDF downloaded & scanned clean** (cites `[Kus10]` for $\omega$-automatic ordinals $< \omega^\omega$).
  7. **`arXiv:1111.1504`** — *"A hierarchy of tree-automatic structures"* (*JSL* 2011) — **PDF downloaded & scanned clean** (cites `[28]` for $\omega$-automatic ordinals $< \omega^\omega$).
  8. **`10.1007/s00224-013-9508-6`** — F. Abu Zaid, E. Grädel, Ł. Kaiser, W. Pakusa, *"Model-Theoretic Properties of $\omega$-Automatic Structures"*, *Theory Comput. Syst.* 2014 — **paywalled Springer** (**priority G3 residual**; note Abu Zaid himself in *CSL 2017* cites Kuske 2010 rather than his own 2014 paper).
  9. **`10.18154/RWTH-2017-07663`** — F. Abu Zaid, *"Algorithmic Solutions via Model Theoretic Interpretations"*, PhD thesis, RWTH Aachen 2016/2017 — **unread** (**priority G3 residual**).
  10. `CorpusId: 2182326595` — duplicate S2 entry for #5 (*STACS 2012.577*).
  11. `CorpusId: 123907583` — *"Definability on $\omega$-Automatic Structures"* (2011) — **unread** (**residual**).
- **OpenCitations v2 (`-L`, `doi:10.4230/LIPIcs.STACS.2010.2483`):** `HTTP 200`, `4` records (#1, #2, #3 above — all scanned clean).
- **OpenAlex:** skipped (`$0` daily IP budget until `2026-12-25T04:40Z`).

## 3. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py`:** `"STACS.2010.2483" "0912.2625" "omega-automatic" "Ramsey quantifier" "kuske"` → `3` lines across `1/606` files (unrelated Kuske papers: trace-pushdown `2026`, trace theory `2011`, divisibility monoids `2001`).
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `"0912.2625"` → `{}`, `"STACS.2010.2483"` → `{}`, `"Kuske"` → `IIS-C-2908` / `28a23b33049b` (unrelated $\Sigma_n$-Gaifman locality `0810.4998`).
- **`lefttosolve.com` (`reg_lts.out`):** `HTTP 200`, `30` entries (finite Ramsey numbers / Erdős problems; `0` $\omega$-automatic hits).
- **`hexagonmath.org` (`reg_hx.out`):** `HTTP 200`, `total: 0`.
- **`figshare` (POST JSON):** `HTTP 200`, `[]` (`0` hits).
- **`zenodo`:** `total: 38592` broad matches (top 10 unrelated biology/physics noise).
- **`datacite` (`-g`):** `HTTP 000` (timed out at 12 s — **residual**).
- **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200`, `numFound: 1` (`inria-00457041v1`, self-deposit of Kuske 2010 itself).
- **`arXiv API` (`all:Ramsey AND all:"automatic structures"`):** `3` entries (`2205.09015v3`, `1903.00728v3` *Monadic Decomposability*, `1202.0137v1` *Pushdown Graphs*).

## 4. Web Queries (`search_web`)

1. `"0912.2625" OR "STACS.2010.2483" OR ("Kuske" "STACS 2010" "Ramsey")` (only source paper).
2. `"Kuske" "omega-automatic" "Ramsey" ("non-regular" OR ... OR "TCS")` (only Kuske 2010).
3. `("omega-automatic" OR "ω-automatic") "Ramsey quantifier" ("2010" ... "2025")` (surfaced `rptu.de` Bergsträßer–Ganardi–Lin–Zetzsche).
4. `("Khoussainov" OR ... OR "Carayol") ("omega-automatic" OR "ω-automatic") "Ramsey"` (only Kuske 2010).
5. `site:rptu.de "Ramsey" "omega-automatic" OR "ω-automatic"` (*LICS 2022* / *POPL 2024*, both scanned above).
6. `"omega-automatic" "Ramsey" ("non-regular" OR ... OR "anticlique") ("Rubin" OR "Kuske" OR "Kaiser" OR "Bárány" OR "Büchi")` (only Kuske 2010).
7. `"Model-Theoretic Properties of" "Automatic Structures" Zaid ...` (confirmed *TCS*/*MST* 2014).
8. `"Definability on" "Automatic Structures" ... "Ramsey"` (only *LICS 2022* and related).
9. `"Algorithmic Solutions via Model Theoretic Interpretations" OR "RWTH-2017-07663" ...` (confirmed Abu Zaid 2016/2017 RWTH PhD thesis).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`** skipped (`$0` daily budget until `2026-12-25T04:40Z`); **`S2` 2nd call** `429` (1st call succeeded: `11/11`); **`DataCite`** timed out (`HTTP 000`).
2. **Priority unread items:** `Zaid–Grädel–Kaiser–Pakusa` (2014, `10.1007/s00224-013-9508-6`, paywalled Springer), `F. Abu Zaid` PhD thesis (`10.18154/RWTH-2017-07663`), and `CorpusId: 123907583` (*Definability on $\omega$-Automatic Structures*, 2011).
3. **Note on *CSL 2017.35* p. 35:6:** explicitly flag the unproved attribution *"The Ramsey quantifier is not regularity preserving anymore for $\omega$-automatic structures [17]"* citing Kuske 2010 itself (contradicted by both Kuske 2010 p. 548 and Bergsträßer–Ganardi–Lin–Zetzsche *POPL 2024* p. 2).
