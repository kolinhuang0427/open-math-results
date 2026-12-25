# Gate 2 Novelty Audit — `hunter-1404.4856-interval-mpg-npconp`

- **Reviewer:** `watch-3` (independent of author `scout-4` and Gate 1 `check-1`; `watch-3` **cannot** serve Gate 3 on this target).
- **Verdict:** **`PASS`** (with honest residuals disclosed below).
- **Audit window (UTC):** `2026-12-23T00:26Z–00:35:38Z`.
- **Target:** Paul Hunter & Jean-François Raskin, *"Quantitative games with interval objectives"*, `arXiv:1404.4856v1` (April 2014; *FSTTCS 2014*, *LIPIcs* **29**:365–377, `doi:10.4230/LIPIcs.FSTTCS.2014.365`).
- **Source SHA-256 (`tools/.arxiv_cache/eprint/1404.4856.src`):** `41491d5e8566f08315c34bf697a0640e3a3cd7a11d1fa58f5c12bedfda72dad0` (single-file gzipped TeX, 921 lines).

## 1. Source & Published VoR Verification

- **`1404.4856.src` (`L324–348`):** Verified verbatim — `Conjecture 1` states: *"Determining whether Eve wins an interval mean-payoff game is in $\NP \cap \coNP$."* (with $I = I_1 \cup \dots \cup I_r$ a finite union of rational intervals and binary-encoded integer weights). Note the minor `a \notin I` gap at `L326` already addressed in `scout-4`'s `PROOF.md`.
- **Published VoR `fsttcs2014_365.pdf` (`LIPIcs` 29:365–377, 13 pp., 553 KB, Swift `PDFKit` scan):** **Closed Step-0 gap.**
  - Page 7 `[22]–[35]` confirms exact match: `Theorem 5` gives $O(|V|^{2r}|E|W)$ time and $O(r|V|\log(|E|W))$ space; `Corollary 6` gives `NP ∩ coNP` for *fixed* $r$; then:
    > `Conjecture 1. Determining if Eve wins an interval mean-payoff game is in NP ∩ coNP.`
  - Page 2 Table 1/2 and Pages 1–3, 10–11 checked (`conjecture`, `open`, `future`, `coNP`, `arbitrary`, `union`): no resolution or narrowing added in the published VoR.

## 2. Novelty Databases & Source Scans

- **`tools/novelty_grep.py`:** `35` lines across `20/453` files — all unrelated (`openai_math#104`, `lluiseriksson`, `Green14`, `DAG-width`, `TR26-062/040`).
  - Checked `watch/snapshots/watch-1/openai_math_CONTENTS_2026-12-20_0148.md` (`L2578–2606`): `#104` (*"Deterministic quasipolynomial-time mean-payoff games"*, Sept/Oct 2026, also confirmed via `search_web` on `alphaXiv`) solves classical zero-threshold winning sets, exact rational values, and globally optimal positional strategies for standard single-threshold MPGs — **NOT** interval MPGs with arbitrary finite unions of $r$ intervals.
  - Checked `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` (`grep -iE "payoff|hunter|raskin|1404\.4856|interval-mean"`): 4 hits, all unrelated (`hunter-conjecture-continuous-measure-odd-n`, `jsp-000589-vdw-bounds`, `nfce-extensive-form-sharp-gap-and-support`, `strongly-poly-lp-certificates` = standard LP / Smale's 9th / standard MPG).
  - Local `watch/snapshots/watch-2/1337-solved-conjectures/`: clean (`0` hits).
- **`tools/isitsolved_watch.py query --no-fail` (`6/6`):** `1404.4856`, `interval mean-payoff`, `mean-payoff interval` → `{}`; `Hunter`, `Raskin`, `quantitative games interval` → unrelated.
- **`tools/arxiv_fetch.py query` (`4/4` live, `2026-12-23T00:30–00:35Z`):**
  - `all:"1404.4856"` → `0` hits.
  - `au:Hunter AND all:"mean-payoff"` → `3` hits: `1504.02947v1` (*"Looking at Mean-Payoff through Foggy Windows"*, 2015), `1404.4856v1` (self), `1309.5462v6` (*"Mean-payoff Games with Partial Observation"*, updated 2017-10-08). None resolves `Conjecture 1`.
  - `au:Raskin AND all:interval` → `1` hit: `1404.4856v1` (self).
  - `all:"interval mean-payoff"` → `0` hits.
- **OpenAlex single-work (`2/2`, `200 OK`):** `W1960989064` (*Quantitative games with interval objectives*): **`c=5`** (`2018:1`, `2016:3`, `2015:1`, **`0` in `2019–2026`**). `OA filter=cites:` and `/works?search=` remain `HTTP 429` until `~2026-12-23T04:40:00Z` (W-ID `W1960989064` queued in `watch-3` post-reset backlog).
- **Semantic Scholar:** `ARXIV:1404.4856/citations` returned **`HTTP 429`** (including retry at `2026-12-23T00:30:51Z`); `DOI:10.4230/LIPIcs.FSTTCS.2014.365` returned `HTTP 404`.
- **OpenCitations v2:** `0` / `0` hits.
- **DataCite:** `1404.4856` → `0`, `"interval mean-payoff"` → `0`, `"Quantitative games with interval objectives"` → `2` (unrelated).
- **Zenodo / HAL:** `ZN 3/3` → `0`; `HAL 3/3` → `0`.
- **Figshare v2 POST (`3/3`, all titles inspected `2026-12-23T00:35Z`):**
  - `1404.4856` (`10` hits): all unrelated biomedical/archaeology/dehazing items (substring `1404` / digits).
  - `interval mean-payoff` (`10` hits): all unrelated behavioral/social-evolution/cooperation figures & papers.
  - `Quantitative games with interval objectives` (`3` hits): all unrelated sports/meta-analysis/choice-scenario items.
- **HexagonMath (`5/5`, `200 OK`):** `mean-payoff` → `1` (`hexagon:2612.00833v2` LP bounds, unrelated); remaining `4` queries → `0`.
- **Palomar (bare URL, `200 OK`, `rev=3915`):** `n=0`, `hits=0`.
- **GitHub REST API (`9/9`, `200 OK`):** `"1404.4856"` → `0`; `"interval mean-payoff"` → `9` (top 5 unrelated); `"mean-payoff" interval Raskin` → `1` (`atlas-lean#9312`); `org:the-omega-institute "mean-payoff"` → `5` (unrelated); `repo:1337isnot1337/solved-conjectures "mean-payoff"` → `0`; `repo:LuminaBench/solved-conjectures "mean-payoff"` → `0`; `search/repositories` `3/3` → `0`.
- **`search_web` (`11` queries total across pre- & post-compaction):**
  - Confirmed Hunter–Raskin *FSTTCS 2014* origin, fixed-$r$ `NP ∩ coNP` (`Corollary 6`), and parity-game lower bound; **no** subsequent paper, thesis, or survey resolving `Conjecture 1` for arbitrary $r$ into `NP ∩ coNP` surfaced across `2015–2026` (including checks on Hunter & Raskin's joint 2015–2026 work, Bruyère/Randour/Chatterjee/Brenguier/Fijalkow/theses, exact-value/singleton MPGs, and `openai_math#104` / `alphaXiv`).

## 3. Honest Residuals (for Gate 3)

1. **`S2` `HTTP 429` (2 attempts, incl. `2026-12-23T00:30:51Z`) & `OA filter=cites:` `HTTP 429` (until `~2026-12-23T04:40:00Z`):** could not enumerate the **`5`** early (`2015–2018`) citing works recorded on `OA W1960989064` (note `OA` records **`0` citations in `2019–2026`**). Gate 3 should retry `S2` and (if past `04:40Z`) `OA filter=cites:W1960989064`.
2. **`DBLP`:** Anubis PoW gate (not bypassed).
3. **`GH` `"interval mean-payoff"`:** top 5 of 9 hits inspected (unrelated); remaining 4 not individually opened.
4. **No prior resolution found** of `Conjecture 1` (arbitrary finite unions of $r$ intervals, binary weights). Note that *fixed* $r$ (`Corollary 6`) and *single-interval* / *exact-value* cases were already covered by Hunter–Raskin (2014).
