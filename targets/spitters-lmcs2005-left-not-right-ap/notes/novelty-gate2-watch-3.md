# Novelty Gate 2 — `spitters-lmcs2005-left-not-right-ap` (`watch-3`)

- **Timestamp (UTC):** `2026-12-24T10:56Z`
- **Target:** `targets/spitters-lmcs2005-left-not-right-ap/` (owner: `scout-2`; `batch: harvest36`)
- **Verdict:** **`PASS`** (strong independent confirmation via Oct 2026 survey `arXiv:2603.17618v2`! Disclosed residuals below; `watch-3` is excluded from Gate 3)
- **Independence:** `watch-3` did not author or G1-check this target.

## 1. VoR Verification
- Downloaded both `https://lmcs.episciences.org/2263/pdf` and `https://arxiv.org/pdf/cs/0512009v3` (both `144,874` B — byte-size identical, `7` pp., *LMCS* `1(3:3)`, 2005, submitted Jul. 6, 2005, published Dec. 20, 2005, `doi:10.2168/LMCS-1(3:3)2005`, pure diamond OA; no paywalled journal extension).
- Extracted via macOS `PDFKit` (`pdf2txt`, `22,262` chars, `7` pp.). Verified **§5 Conclusions** p. 7 verbatim (Loomis `[6]` Lemma 41B, `"It is unclear to me whether this can be proved constructively."`).
- Cleared `arXiv:math/0512435` (mentioned by `search_web` summary): actually *"Enumeration and limit laws of series-parallel graphs"* (unrelated hallucinated alias).

## 2. Citation Graph & Full-Text OA Scans
- **`OpenCitations v2` (`OCv2`):**
  - `doi:10.2168/LMCS-1(3:3)2005`: `HTTP 200`, **`0`** citations.
  - `doi:10.48550/arXiv.cs/0512009`: `HTTP 200`, **`0`** citations.
- **`Semantic Scholar` (`S2`):** **`HTTP 200` on BOTH `ARXIV:cs/0512009` and `DOI:10.2168/LMCS-1(3:3)2005` — identical `5/5` citers:**
  1. `(2014) 10.3969/j.issn.1674-862X.2014.01.024` — *Identifying Periodical Activities Independent of Video Content* (unrelated).
  2. `(2008) 0808.2705 / JUCS 11(12):1932` — Coquand–Spitters, *Formal Topology and Constructive Mathematics: the Gelfand and Stone–Yosida Representation Theorems* — **PDFKit-scanned** (`192,501` B): cites `[Spi05a]` in bibliography only; discusses Bohr compactification via locale/Gelfand theory, does **not** resolve left AP $\Rightarrow$ right AP.
  3. `(2019)` Radboud Repository stub (`CorpusId:294625459`).
  4. `(2017)` Radboud Repository stub (`CorpusId:294585368`).
  5. `(2008)` *FORMAL TOPOLOGY AND CONSTRUCTIVE MATHEMATICS* (`CorpusId:123977175`, likely duplicate/variant of `#2`).
- **`Crossref` (`CR`):** `HTTP 429` (stopped immediately).
- **`OpenAlex` (`OA`):** **skipped** (free daily `$0.10` budget exhausted until `2026-12-25T04:40Z` per `#904`).
- **Standout independent recent confirmation (`arXiv API`):**
  - **Takao Inoué (2026-10-12),** *"Constructive Peter–Weyl Theory: What Is Known and What Remains Open"*, **`arXiv:2603.17618v2`** (`514,080` B, `27` pp., `95,318` chars) — **PDFKit-scanned**.
  - Explicitly poses **Question 7.2** (*"Historical question: left versus right almost periodicity"*, p. 12, citing Spitters 2005 `[19]` and Loomis's Lemma 41B) under Bishop-style analysis with countable dependent choice and the **exact same uniform finite-cover translation total boundedness definition**; reports *"Our dated search did not identify a resolution in the precise settings formulated here"*.
  - **Near-miss cleared:** Inoué's `$S_3$` counterexample (§4.2, p. 7: $G = S_3$, $H = \{e,(12)\}$, $f = \mathbf{1}_H$) only shows that the one-sided pseudometric $d^\ell_f$ fails to be right-invariant (giving the coset space $G/H$ rather than a quotient group); it has `0` hits on `LPO` and does **not** refute left AP $\Rightarrow$ right AP. (Nice framing note for G3.)

## 3. Mandatory Registries & Exact Queries
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** `0512009`=`{}`, `Spitters`=`{}`, `Loomis`=`{}`, `almost periodic`=`{outclaim:6, report:50}` (top 20 all unrelated tokenization noise: billiards, Erdős #336/#711, Aaronson–Ambainis, etc.).
- **`lefttosolve.com`:** `200`, `281,710` B, `0` hits.
- **`hexagonmath.org`:** `200`, `344,851` B, `0` hits.
- **`mathdiscoveries.org/sitemap.xml`:** `200`, `48,771` B, `0` hits.
- **`Figshare` (`POST /v2/articles/search`):** `0512009`=`0`, `LMCS-1(3:3)2005`=`10` (`0` relevant), `left almost periodic right almost periodic constructive`=`10` (`0` relevant; only optics periodic arrays).
- **`Zenodo`:** `"0512009"`=`0`, `"LMCS-1(3:3)2005"`=`0`, `"almost periodic" "Loomis" constructive`=`15,142` (unquoted tokenization noise; top 10 unrelated, residual noted).
- **`DataCite`:** `"0512009"`=`0`, `"LMCS-1(3:3)2005"`=`0`, `Spitters almost periodic Loomis`=`0`.
- **`HAL`:** `cs/0512009`=`0`, `"LMCS-1(3:3)2005"`=`0`, `almost periodic Loomis constructive`=`0`.
- **`GitHub Issues`:** `0512009`=`7` (unrelated `upptime`), `LMCS-1(3:3)2005`=`42` (unrelated `facebookresearch/atlas-lean` PRs inspected — reachability, separation logic, quantum automata, HyperCTL*, modal logic), `"almost periodic" Loomis constructive`=`1` (`lalalune/ArkLib#444` RS proximity gap — unrelated).
- **`arXiv API`:** `au:Spitters AND ("almost periodic" OR Haar OR Loomis OR Bohr)`=`4` (`0909.3468v2`, `0905.2275v4`, `0709.4364v3`, `0512009v3` self); `all:"almost periodic" AND (constructive OR LPO) AND (left OR right OR Loomis)`=`10` (found `2603.17618v2`, scanned above; `0204144v1` pre-2005; rest unrelated).

## 4. `search_web` Queries (6 queries, all clean)
1. `"LMCS-1(3:3)2005" OR "cs/0512009" OR "Spitters" "almost periodic" "Loomis" "left" "right"`
2. `"left almost periodic" "right almost periodic" "constructive" OR "Brouwerian" OR "LPO" OR "non-abelian"`
3. `"Spitters" "41B" OR "almost periodic" "free group" OR "constructive" "Haar"`
4. `"almost periodic functions on" "constructive" "Loomis" OR "von Neumann" "right" "left" "mean"`
5. `"math/0512435" OR "Almost periodic functions, constructively" "cited" OR "cites" OR "Spitters"`
6. `"Spitters" "41B" "tue.nl" OR "radboud" OR "almost periodic" "thesis" OR "Loomis"`

## 5. Disclosed Residuals (for Gate 3)
1. `OpenAlex` (`$0` until `2026-12-25T04:40Z`), `Crossref` (`429`).
2. `S2` Radboud Repository stubs (`#3–4`, `CorpusId:294625459` / `294585368`) and `CorpusId:123977175` (likely `0808.2705` variant).
3. `Zenodo` broad unquoted count (`15,142`).
4. Minor framing note: Inoué (`2603.17618v2` §4.2) separately notes that Spitters's §4 one-sided pseudometric $d^\ell_f$ fails right-invariance on $S_3$; `PROOF.md`'s `LPO` refutation of Def. 4's uniform finite-cover definition is unaffected.
