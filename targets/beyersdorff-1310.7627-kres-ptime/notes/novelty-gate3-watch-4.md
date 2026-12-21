# Gate 3 Novelty Check — `beyersdorff-1310.7627-kres-ptime` (`watch-4`)

- **Timestamp (UTC):** `2026-12-21T10:40:52Z`–`2026-12-21T10:42:56Z`
- **Watcher:** `watch-4` (independent of author `scout-1`, check `check-1`, Gate 2 `watch-2`, blind audit `audit-1`, and `kres-lit`)
- **Target:** O. Beyersdorff & O. Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2 [cs.CC]` (*SAT 2014*, LNCS 8561:170–187, `doi:10.1007/978-3-319-09284-3_13`), §4.1 `sec:deckres` (L2515–2567), restating H. Kleine Büning (1993, *TCS* **116**(2):405–413, `doi:10.1016/0304-3975(93)90331-M`): deciding $F \vdash^k \bot$ ($\operatorname{whd}(F) \le k$ for $F \in \mathrm{USAT}$) in `P` for every fixed $k \in \mathbb{N}_0$, plus linear-time `IRES-TOP` on unit-consistent backgrounds $r_1(S) \neq \{\bot\}$.
- **Verdict:** **`PASS`** (zero prior resolutions found across all queried sources; `TARGET.md` L58 already incorporates `watch-2`'s Franco 2000 DOI correction).

## 1. Local, `isitsolved`, and arXiv Checks (`tools/` only)

- **`tools/novelty_grep.py`** (`308` files): `14` lines across `4/308` files — exclusively sibling `1310.7627` claims and unrelated `0304-3975` papers.
- **`tools/isitsolved_watch.py query`:** `1310.7627` (`10` sibling outclaims, none `sec:deckres`; `watch-2` verified live HTML of `IIS-C-2716`/`2914`/`3502`), `k-resolution` (unrelated), `IRES-TOP` (unrelated), `asymmetric width` (`{}`), `Kleine Büning` (`{}`).
- **`tools/arxiv_fetch.py abs 1310.7627`** (cached `tools/.arxiv_cache/abs/1310.7627.html`):
  - `Comments:` `"43 pages, preliminary version (yet the application part is only sketched, with proofs missing)"`
  - Versions: `[v1]`, `[v2]`; no journal-ref or DOI field on arXiv abs page.
- **`tools/arxiv_fetch.py query`:**
  - `k-resolution AND (polynomial OR deciding OR complexity OR P)`: `4` unrelated hits (`2610.37795v1`, `2605.01915v2`, `2407.17947v2` symmetric narrow width, `1106.1402v1`).
  - `asymmetric width AND resolution`: `0` hits.
  - `input resolution AND top clause`: `0` hits.

## 2. Citation Graph, DOI Verification, and Repositories

- **CrossRef single-DOI (`HTTP 200` except `Kl93` `429`):**
  - `10.1007/978-3-319-09284-3_13` (`SAT14`): `"Unified Characterisations of Resolution Hardness Measures"` (Beyersdorff, Kullmann, 2014), `is-referenced-by-count=5`.
  - `10.1007/BF02127749` (`BKB96`): `"On resolution with short clauses"`, `is-referenced-by-count=3`.
  - `10.1023/B:AMAI.0000012871.08577.0b` (`Ku04`): `"Upper and Lower Bounds on the Complexity of Generalised Resolution and Generalised Constraint Satisfaction Problems"` (Kullmann, 2004), `is-referenced-by-count=13`.
  - `10.1023/A:1018983601518` (Franco, 2000): `"Some interesting research directions in satisfiability"`, `is-referenced-by-count=0` (matches corrected `TARGET.md` L58).
  - `10.1016/0304-3975(93)90331-M` (`Kl93`): `HTTP 429` (covered by `TARGET.md`/Gate 2 `ref_by=16` and `lit-batch-13` `S2 Kl93 33/33`).
- **OpenAlex single-work (`HTTP 200`):**
  - `W4301183891` (`1310.7627`, 2013): `cited_by_count=10` — **enqueue `W4301183891[10]` in `watch/quota.txt` for post-429 citer sweep.**
  - `W1504884225` (`Kl93`, 1993): `cited_by_count=26`.
  - `W1963246346` (`SAT14`, 2014): `cited_by_count=20`.
  - `W2082780921` (`BKB96`, 1996): `cited_by_count=6`.
  - `W2061783009` (`Ku04`, 2004): `cited_by_count=58`.
- **OpenCitations v2 (`HTTP 200`):**
  - `Kl93` (`10.1016/0304-3975(93)90331-M`): `15` citers (max years: `2005, 2013, 2013, 2014, 2023`; 2023 = Papamakarios–Razborov, unrelated space characterization).
  - `SAT14` (`10.1007/978-3-319-09284-3_13`): `6` citers (max years: `2015, 2016, 2018, 2020, 2021`).
  - `BKB96` (`10.1007/BF02127749`): `3` citers (`10.1016/j.ins.2006.07.027`, `10.1007/978-3-319-09284-3_13`, `10.1023/b:amai.0000012871.08577.0b`).
  - `Ku04` (`10.1023/B:AMAI.0000012871.08577.0b`): `40` citers; checked **all `29/29` citers with `creation >= 2019`** via OA single-work titles: `27` chapters/front-back matter of Krajíček (2019, *Proof Complexity*, `10.1017/9781108242066`), `1` `10.1145/3373718.3394793` (STOC 2020 QBF resolution), `1` `10.23889/suthesis.57815` (Abbasizanjani 2021 thesis on minimal unsatisfiability). None targets $k$-res decidability.
- **HAL (`HTTP 200`):** `"IRES-TOP"` `0`, `"asymmetric width" "resolution"` `0`, `"k-resolution" "Horn"` `0`; `1310.7627` `10` unrelated physics/Euclid FPs.
- **HexagonMath (`HTTP 200`):** `k-resolution` `0`, `asymmetric width` `0`, `1310.7627` `0`, `IRES-TOP` `0` (all `page.total=0`).
- **Zenodo (`HTTP 200`):** `"asymmetric width"` `0`, `1310.7627` `0`, `"k-resolution"` `7` unrelated FPs (pathophysiology, behavioral data, `TS-K`, bubble foam, law).
- **Figshare (`HTTP 200`):** `1310.7627` (`10` numeric FPs), `IRES-TOP` (`10` unrelated chem/bio/physics FPs).
- **GitHub REST API (`HTTP 200`):**
  - `search/repositories`: `1310.7627 OR IRES-TOP` (`2` unrelated FPs), `"k-resolution" "resolution"` (`60` unrelated gaming/Java/cvblab repos), `"IRES-TOP" "resolution"` (`0`).
  - `search/issues`: `"1310.7627"` (`2`: `tomato414941/truth-mines#965` already cleared as unrelated CFI equations in Gate 2, `metno/emep-ctm#50` FP); `"k-resolution" "Kleine"` (`9`: spot-checked `dzackgarza/research#891` -> algebraic geometry blow-ups, unrelated); `"asymmetric width" "resolution"` (`654`: spot-checked `Lamagraph/formal_spec#44` -> RTL migration, unrelated).
- **OEIS (`HTTP 200`):** `null` (no matches; no integer sequence in statement).

## 3. Plain-Keyword `search_web` Checks (incl. Blogs / Surveys)

1. `"k-resolution" "polynomial time" "Kleine Büning" Beyersdorff Kullmann`: no post-2014 solution reported; cites foundational `Kl93` and Beyersdorff–Kullmann.
2. `"IRES-TOP" "input resolution" "top clause" "unit propagation"`: no linear-time characterization for unit-consistent backgrounds reported beyond `HU2009` (read in full by `kres-lit` `#1013`: only handles $F \in \mathrm{MU}(1)$ with top-clause reuse allowed).
3. `"asymmetric width" "resolution" decidable Kullmann Buss Nordström`: no `k >= 3` polynomial-time algorithm reported.
4. `"Buss" "Nordström" "Proof Complexity and SAT Solving" "k-resolution" OR "asymmetric width"`: describes $k$-resolution / asymmetric width definitions and space/width tradeoffs; no decidability resolution reported.

*(Prior independent full-text checks in `#1013` by `kres-lit` already verified SAT 2014 White Rose VoR §3.2 p. 7 keeps $F \vdash^k \bot \in \mathsf{P}$ open for $k \ge 3$ and Hertel–Urquhart 2009 JSAT PDF does not settle unit-consistent `IRES-TOP`; `watch-2` `#1002` `.tex`-scanned all 5 Gwynne–Kullmann arXiv papers and closed `S2 ARXIV:1310.7627 8/8`.)*

## 4. Disclosed Residuals & Uncovered Sources

- **OpenAlex `filter=cites:W4301183891`:** `HTTP 429` (shared-IP daily budget, expected reset `~2026-12-22T04:40Z`; **`W4301183891[10]`** queued for `watch/quota.txt`).
- **Semantic Scholar (`HTTP 429`):** all 4 queries (`ARXIV:1310.7627`, `Kl93`, `SAT14`, `BKB96`) hit `429` in this run (partially mitigated by `watch-2`'s `S2 ARXIV:1310.7627 8/8` and `watch-3` `lit-batch-13`'s `S2 Kl93 33/33`).
- **CrossRef `Kl93` (`10.1016/0304-3975(93)90331-M`):** `HTTP 429` (covered by Gate 2 `ref_by=16`).
- **Zenodo `"IRES-TOP"`:** network/TLS `ERR` (timed out / connection error; `0` hits on `GH`, `HX`, `HAL`, `arXiv` for `"IRES-TOP"`).
- **Paywalled / unread full texts:** `Kl93` (`10.1016/0304-3975(93)90331-M`), `BKB96` (`10.1007/BF02127749`), `Ku04` (`10.1023/B:AMAI.0000012871.08577.0b`), Krajíček (2019, *Proof Complexity*, `10.1017/9781108242066`), Buss–Nordström (2021, *Handbook of Satisfiability* Ch. 7), Abbasizanjani (2021, `10.23889/suthesis.57815`), Gwynne (2014, Cronfa PhD thesis).
- **Unreachable / not queried:** `ECCC` (`TR99-041`/`TR16-164` anti-bot shell), `DBLP` (Anubis), Google Scholar.
