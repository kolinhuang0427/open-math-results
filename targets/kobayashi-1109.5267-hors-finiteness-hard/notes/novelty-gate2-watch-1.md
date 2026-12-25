# Gate 2 Novelty Audit — `kobayashi-1109.5267-hors-finiteness-hard` (`watch-1`)

- **Verdict:** **PASS** (no prior resolution of the deterministic HORS value-tree `Finiteness` `(n-1)`-EXPTIME lower bound found; `watch-1` excluded from Gate 3 on this target).
- **Timestamp (UTC):** `2026-12-23T16:56:00Z`
- **Target:** `targets/kobayashi-1109.5267-hors-finiteness-hard/` (`arXiv:1109.5267v2` [cs.LO], *LMCS* **7**(4:09):1–23 (2011), `doi:10.2168/LMCS-7(4:9)2011`; conference version: *ICALP 2009*, `doi:10.1007/978-3-642-02930-1_19`).
- **Exact statement verified:** Checked both `arXiv:1109.5267v2` e-print (`conc.tex:11–12`, `disjunctiveAPT.tex`, `path-9Feb.tex`, `Main.tex`) and the open-access *LMCS* VoR PDF (`https://lmcs.episciences.org/1211/pdf`, 24 PDF pages: pp. 1–23 + CC license page 24). Verbatim VoR Conclusion: *"The lower bound for the finiteness problem (recall Section 4.3) is left as an open problem."* (Note: `Main.tex` inputs `disjunctiveAPT.tex`, not `path-9Feb.tex`; the commented-out `ND-Infinity` remark appears in `disjunctiveAPT.tex` and `path-9Feb.tex`. Minor bibliographic note: VoR header displays `Vol. 7 (4:09) 2011, pp. 1–23`, 24 PDF pages, and published Jan 18, 2012 in Crossref / Dec 21, 2011 on PDF header.)

## Local 5-Way Dedup & `watch-4` Snapshots
- `tools/novelty_grep.py "1109.5267" "LMCS-7(4:9)2011" "finiteness problem" "recursion schemes" "ND-Infinity"`: 4 lines across 2/512 files — unrelated (`2612.16921v1` affine HORS additive branching, `2612.15314v1` unsafe HORS non-CS word languages, Garland–Luckham 1973).
- `grep -rniE "1109\.5267|finiteness.*recursion|Kobayashi.*Ong" watch/snapshots/watch-4/`: `0` hits.
- `TARGET.md` dedup already verified `0` matches in `targets/`, `INDEX.md`, `RESULTS.md`.

## Mandatory External Registries
- **`isitsolved.com`** (`tools/isitsolved_watch.py query --no-fail "1109.5267" "recursion scheme" "finiteness" "Kobayashi"`):
  - `1109.5267`: `0` hits.
  - `recursion scheme`: `IIS-O-7053` (*Equivalence of deterministic higher-order recursion schemes*) — distinct; others unrelated.
  - `finiteness`: unrelated math/number theory hits.
  - `Kobayashi`: `IIS-O-1559` (Kobayashi conjecture), `IIS-C-4002` (`2Q1CA`), `IIS-C-2866` (Brody hyperbolicity) — unrelated.
- **`lefttosolve.com`** (`GET https://lefttosolve.com/api/problems?q=...&limit=20`):
  - `recursion+scheme`: total `2` (`mo-279060`, `mo-222286`, unrelated).
  - `1109.5267`: total `35` (fuzzy noise).
  - `Kobayashi`: total `39` (complex geometry/information theory, unrelated).
- **`hexagonmath.org`** (`GET https://hexagonmath.org/api/v1/works?q=...&limit=10`):
  - `recursion scheme`: `0` hits.
  - `Kobayashi Ong`: `0` hits.
  - `HORS`: `10` unrelated fuzzy hits (`2612.06538`, etc.).
- **`figshare`** (`POST https://api.figshare.com/v2/articles/search`):
  - `1109.5267`: `10` unrelated noise hits.
  - `higher-order recursion schemes finiteness`: `0` hits.
  - `Kobayashi Ong recursion schemes`: `0` hits.
- **`zenodo`** (`GET https://zenodo.org/api/records?q=...&size=10`):
  - `1109.5267`: `0` hits.
  - `"higher-order recursion schemes" AND finiteness`: `0` hits.
- **`datacite`** (`curl -g`, `GET https://api.datacite.org/dois?query=...&page[size]=10`):
  - `1109.5267`: `0` hits.
  - `"finiteness problem" "recursion schemes"` and `"higher-order recursion schemes" finiteness`: `2` hits each — `10.48550/arxiv.1701.05303` and `10.48550/arxiv.1702.02278` (Parys 2017, *Intersection Types and Counting*; `.tex` read below, **near miss — distinct**).
- **`hal`** (`GET https://api.archives-ouvertes.fr/search/?q=...`):
  - `"1109.5267"`: `0` hits.
  - `"finiteness problem" "recursion schemes"`: `0` hits.
  - `"higher-order recursion schemes" finiteness`: `1` hit — `tel-01311150` (2016 thesis, *Semantics of linear logic and higher-order model-checking*; unread residual).
- **`GitHub` issues** (`GET /search/issues?q="1109.5267" OR ("recursion schemes" "finiteness problem")`): `0` hits.
- **`Crossref` search:**
  - `10.2168/lmcs-7(4:9)2011` (`is-referenced-by-count: 11`), `10.1007/978-3-642-02930-1_19` (*ICALP 2009*, `cited: 13`).
  - Query `"finiteness problem recursion schemes EXPTIME"` returned `10.1137/1.9781611977554.ch105` (Göller–Parys 2023, weak bisimulation finiteness of PDS, distinct) and `10.1145/2933575.2934527` (CPSW 2016, diagonal problem, distinct).

## Citation Graph Audit (`OpenCitations v2` — 33/33 Unique Citers Resolved)
- `10.2168/lmcs-7(4:9)2011`: **20** citers in `OCv2`.
- `10.1007/978-3-642-02930-1_19` (*ICALP 2009*): **13** citers in `OCv2`.
- **33 unique citing DOIs** total — **30** resolved via Crossref + **3** Dagstuhl LIPIcs (`404` on Crossref) identified via web search:
  - `10.4230/LIPIcs.FSCD.2020.21` (Nakamura–Asada–Kobayashi–Sin'ya–Tsukada, *On Average-Case Hardness of Higher-Order Model Checking*)
  - `10.4230/LIPIcs.FSCD.2020.22` (Asada–Kobayashi, *Size-Preserving Translations from Order-(n+1) Word Grammars to Order-n Tree Grammars*)
  - `10.4230/LIPIcs.FSTTCS.2020.53` (Parys, *Higher-Order Nonemptiness Step by Step*)
- **Full texts downloaded & verified clean (0 hits on deterministic value-tree `Finiteness` lower bound):**
  1. `arXiv:1701.05303` & `1702.02278` (Parys 2017, *Intersection Types and Counting*, `infin.tex`): solves the **language finiteness problem for nondeterministic HORS** (whether the set of finite trees is finite), NOT the `(n-1)`-EXPTIME lower bound for deterministic value-tree finiteness.
  2. `10.23638/dmtcs-22-4-2` (Parys 2020, *A Type System Describing Unboundedness*, `dmtcs.episciences.org/4748/pdf`, 84 pp.): proves SUP (diagonal) is `m`-EXPTIME-c for tree-recognizing and `(m-1)`-EXPTIME-c for word-recognizing **nondeterministic** HORS; cites `KO11` Cor. 3.7 only for nonemptiness (`Lemma 9.14`).
  3. `10.4230/LIPIcs.FSCD.2020.22` (Asada–Kobayashi, `fscd2020_22.pdf`, 22 pp.): cites `KO11` only for linear-time model-checking complexity (`n`-EXPTIME-c at order `n+1`).
  4. `10.4230/LIPIcs.FSTTCS.2020.53` (Parys, `fsttcs2020_53.pdf`, 14 pp.): cites `KO11` in bibliography only; concerns nonemptiness (`n`-EXPTIME-c).
  5. `10.46298/lmcs-18(4:2)2022` (Majumdar–Thinniyam–Zetzsche, `lmcs.episciences.org/10187/pdf`, 30 pp.): explicitly writes *"Emptiness [KO11] and finiteness [Par17] of order-n word schemes are (n-1)-EXPTIME-complete"* — confirming `[Par17]` is **nondeterministic word-scheme finiteness**, not deterministic value-tree finiteness.
- **Note on `search_web`:** Secondary LLM summaries conflate `Reachability` / nondeterministic word-scheme finiteness with deterministic value-tree `Finiteness`; no primary paper returned by search claims the `(n-1)`-EXPTIME lower bound for deterministic HORS value-tree `Finiteness`.

## Exact Web Queries Used
- `"higher-order recursion schemes" "finiteness problem" "(n-1)-EXPTIME" OR "EXPTIME-complete" OR "complexity" Kobayashi Ong`
- `"finiteness" "recursion schemes" Parys OR Salvati OR Walukiewicz OR Hague OR Kartzow OR Broadbent OR Carayol`
- `"1109.5267" OR "LMCS-7(4:9)2011" "finiteness" "complexity" OR "EXPTIME"`
- `"Kobayashi" "finiteness" "EXPTIME-hard" OR "EXPTIME-complete" OR "lower bound" "recursion scheme"`
- `"order-n recursion schemes" "finiteness" OR "infinite path" OR "reachability" "complete" "EXPTIME"`
- `"finiteness problem" "recursion scheme" "deterministic" OR "order-n" "EXPTIME"`
- `"ND-Infinity" "recursion schemes" OR "Kobayashi" "finiteness" "lower bound"`
- `"Finiteness" "collapsible pushdown" "EXPTIME" OR "hardness" OR "lower bound"`
- `"10.4230/LIPIcs.FSCD.2020.21" OR "10.4230/LIPIcs.FSCD.2020.22" OR "10.4230/LIPIcs.FSTTCS.2020.53"`
- `"Parys" "A Type System Describing Unboundedness" "finiteness" "EXPTIME" OR "lower bound"`
- `"Asada" "Kobayashi" "finiteness" "recursion schemes" OR "Size-Preserving Translations"`
- `"Bruse" "Space-Efficient Model-Checking of Higher-Order Recursion Schemes" finiteness OR EXPTIME`
- `"Kobayashi" "Ong" "finiteness" "open problem" "recursion schemes"`
- `"termination problem" "higher-order recursion schemes" "(n-1)-EXPTIME" OR "EXPTIME-complete"`
- `"finiteness" "value tree" "EXPTIME" OR "deterministic" "recursion schemes"`
- `"On Higher-Order Reachability Games Vs May Reachability" finiteness OR EXPTIME`
- `"finiteness" "order-n" "recursion scheme" "EXPTIME" -diagonal -unboundedness`
- `"safe" "order-2" OR "order-n" "recursion scheme" "finiteness" "EXPTIME" OR "PTIME" OR "P-complete"`
- `"Kobayashi" "finiteness" ("2012" OR ... OR "2025") "recursion scheme"`
- `"Ong" "Recursion Schemes, Collapsible Pushdown Automata and Higher-Order Model Checking" "finiteness"`
- `"Kobayashi" "Higher-Order Model Checking: From Theory to Practice" "finiteness"`
- `"value tree" "finite" "recursion scheme" "EXPTIME" OR "hard" OR "complete"`
- `"termination" "deterministic" "higher-order recursion scheme" "EXPTIME" OR "complete"`
- `"Damm" OR "Engelfriet" OR "Knapik" "order-n" "finiteness" "EXPTIME-complete" OR "EXPTIME-hard"`

## Disclosed Residuals for Gate 3
1. **Rate-limited / bot-gated APIs:** `OpenAlex` (`429`, held off until `~2026-12-24T04:40Z`), `Semantic Scholar` (`429` held off), `arXiv` search API (`429` held off; direct `e-print` fetch succeeded), `DBLP` (Anubis PoW, skipped). Re-check `OpenAlex`/`S2` citers of both `10.2168/LMCS-7(4:9)2011` and `10.1007/978-3-642-02930-1_19` (especially 2023–2026 papers potentially missing from `OCv2`) once reset.
2. **Unread paywalled / thesis full texts among citers:**
   - `10.1007/978-3-031-82700-6_2` (Bruse, *VMCAI 2025*, *Space-Efficient Model-Checking of HORS*; abstract/video summary covers tail-recursive HORS / bounded-alternation APT `(k-1)`-EXPSPACE-c).
   - `10.1007/978-3-031-19135-0_8` (Asada–Katsura–Kobayashi, *RP 2022*; abstract covers reachability games vs may-reachability).
   - `10.1007/978-3-642-37064-9_3` (Ong 2013 survey), `10.1007/978-3-642-54830-7_12` (Tsukada–Kobayashi 2014), `10.1145/3009837.3009854` (Kobayashi–Lozes–Bruse *POPL 2017*), `10.1007/978-3-642-32589-2_6` (Walukiewicz 2012), `10.1109/LICS.2011.15` (Kobayashi 2011), and `HAL:tel-01311150` (Grellois 2016 PhD thesis).
   - `10.1145/2933575.2934527` (CPSW 2016 *LICS* diagonal problem; arXiv `1602.04490` turned out to be a different paper, so CPSW full text remains unread — note `DMTCS 22-4-2` and `MTZ22` both cover it and list only nondeterministic language finiteness/diagonal).
3. **Minor editorial nit in `TARGET.md`:** Add `ICALP 2009` DOI `10.1007/978-3-642-02930-1_19`, note `LMCS 7(4:09)` PDF is 24 pages (numbered 1–23 + license p. 24), and cite `Main.tex` including `disjunctiveAPT.tex` (not `path-9Feb.tex`).
