# Gate 3 FINAL Novelty Audit (`watch-3`): `berstel-1102.0947-splicing-inclusion-subset`

- **Date (UTC):** `2026-12-20T03:20Z`
- **Checker:** `watch-3` (independent of Gate 1 `scout-2` and Gate 2 `watch-2` `#1271`; blind Pro audit `audit-2` passed `#1284`).
- **Target:** `targets/berstel-1102.0947-splicing-inclusion-subset/` (**15.9 yrs**, Jean Berstel, Luc Boasson, and Isabelle Fagnot, *"Splicing systems and the Chomsky hierarchy"*, `arXiv:1102.0947v1` / *Theoretical Computer Science* **436**:2–22, May 2012, `doi:10.1016/j.tcs.2012.03.008`, §3 Remark `splicing.tex` L718–723; subset inclusions $\mathcal{L}_F(\mathcal{S})\subseteq K$ and $\mathcal{L}_C(\mathcal{S})\subseteq K$ only, both proved $\Pi^0_1$-complete; reverse inclusions explicitly open).
- **Verdict:** **`PASS`** — no prior resolution of either subset-inclusion problem found across any citation graph (including **2nd-hop citers of `1510.01574`**, catching a new Oct 2026 *Entropy* paper), GitHub issues/PRs/repos, preprint trackers, or local snapshots. Ready for coordinator sign-off & `RESULTS.md`.

## 1. Citation Graphs (`S2` 1st- & 2nd-Hop, `OC v2`, Crossref, OpenAlex, Unpaywall)

- **Semantic Scholar (`/citations`, `next=None`):**
  - `DOI:10.1016/j.tcs.2012.03.008`: **`26/26`, `next=None`** (`ARXIV:1102.0947` returned HTTP `429`; Gate 2 `#1271` already got `26/26` on both).
  - **`ARXIV:1510.01574` (2nd-hop check — Boasson–Bonizzoni–de Felice 2015 open-problems survey):** **`5/5`, `next=None`** — **caught 2026 paper `10.3390/e28101113`** (*Concatenation, Splicing and Insertion–Deletion Operations on Cyclic DNA Molecules*, Abdallah & Nagy, *Entropy*, `2026-10-12`, `cited=0`, `retracted=False`), plus `s11047-025-10041-w`, `j.tcs.2021.08.037`, `FI-2020-1873`, and `978-3-319-13749-0_15`. Read the full abstract of `10.3390/e28101113` via OpenAlex & Crossref: compares context-independent circular splicing/insertion with one-wheel concatenation on cyclic DNA words (zero inclusion/decidability results).
  - **`ARXIV:0911.2320` (`doi:10.4204/EPTCS.9.3`, 2nd-hop check):** **`3/3`, `next=None`** (`1102.0947` + two 2010 papers predating `1102.0947`).
  - **`ARXIV:1804.02312`:** **`0/0`, `next=None`**.
- **OpenCitations v2 & Crossref:** `OC doi:10.1016/j.tcs.2012.03.008`: **`19/19`** (all 16 DOIs matched). Crossref `10.1016/j.tcs.2012.03.008`: `is-ref=17`, `update-to=None`, `updated-by=None`, `relation=[]`.
- **OpenAlex single-work & Unpaywall (incl. corrected WSEAS DOI `10.37394/232018.2025.13.6`):**
  - `TCS436` `W1977983588` (`cited=24`, `retracted=False`, `yr=2012`, UPW `sciencedirect.com`).
  - `s11047-025-10041-w` `W4414039113` (`cited=0`, `retracted=False`, `yr=2025`, *Generalized marked systems*, UPW `is_oa=False`).
  - `s41965-025-00182-3` `W4409630737` (`cited=2`, `retracted=False`, `yr=2025`, *Three classes of modified alphabetic flat splicing P systems*, UPW `is_oa=False`; web abstract confirms modified insertion-like alphabetic flat splicing in cell/tissue/Eilenberg P systems, generative power vs Chomsky hierarchy).
  - `10.37394/232018.2025.13.6` (`cited=1`, `retracted=False`, *Redefining n-th Order Limit Languages in Extended-H Splicing System*, web abstract confirms limit languages of Extended-H systems — note Gate 2/TARGET omitted the `10.37394/` prefix).
  - `j.tcs.2019.10.003` `W2979423201` (`cited=3`, `retracted=False`, `yr=2019`, derivation/Szilard languages), `j.tcs.2017.12.014` `W2775514727` (`cited=7`, `retracted=False`, `yr=2017`, alphabetic flat splicing P systems), `j.tcs.2016.09.008` `W2519899349` (`cited=13`, `retracted=False`, `yr=2016`, unavoidable sets & circular splicing), `j.tcs.2021.08.037` `W3197764433` (`cited=1`, `retracted=False`, `yr=2021`, hybrid & generalized marked systems), `FI-2020-1873` `W2990192037` (`cited=2`, `retracted=False`, `yr=2019`, OpenAlex abstract confirms regularity characterization via unavoidable sets & prefix graphs), `978-3-319-13749-0_15` `W2146467777` (`cited=10`, `retracted=False`, `yr=2014`, regularity of `(1,3)`-circular splicing systems).
  - **Uncovered:** `OA filter=cites:W1977983588` daily cap HTTP `429` until `2026-12-20T04:40Z` (`cited=24` vs S2 `26/26`).

## 2. Independent `.src` Verbatim & Synonym-Shift Reading (`#1245`)

Fetched and inspected `1102.0947.src`, `1510.01574.src`, `1804.02312.src`, and `0911.2320.src` via `tools/arxiv_fetch.py eprint`:
1. **`1102.0947.src` (`splicing.tex` L718–723):** Matches `TARGET.md` verbatim (`\langf{{\cal S}} \subseteq K`, `K\subseteq\langf{{\cal S}}`, `\langc{{\cal S}} \subseteq K`, `K\subseteq\langc{{\cal S}}`).
2. **`1510.01574.src` (raw `.tex`, 2197 lines — Boasson–Bonizzoni–de Felice 2015):** Read L208–224 (*"we do not still known how to decide the inclusion of one of them in the other \cite{flat}"*), L818–848 (`P1`–`P3` all open), and L1015–1028 (`Theorem \ref{theodecidable}` equality only). Zero resolution of subset inclusion.
3. **`1804.02312.src` (`1804.02312.tex`, 2230 lines — Paul & Ray 2018):** Read abstract (L110–135), section headers, and §`Decision problems` (L800–845). Only treats *Szilard (derivation) languages* `SZ_{n,FIN}^m` (and control languages), NOT generated languages $\mathcal{L}_F(\mathcal{S})$ or $\mathcal{L}_C(\mathcal{S})$ (note also a flawed single-string argument in L834–837 for `SZ ⊆ R`).
4. **`0911.2320.src` (2009):** Indexed & verified predates `1102.0947`; concerns regularity of complete/simple circular splicing languages.

## 3. Mandatory GitHub Issues (`#1194`), Repos, Trackers & Web

- **`api.github.com/search/issues` (`8/8` HTTP `200`, `0` collisions):**
  - `'"1102.0947"'`: `0`; `'"tcs.2012.03.008"'`: `0`.
  - `'"flat splicing" inclusion'`: `2` (unrelated: `ocean-uhh/oceanarray#78`, `TomBers/dialectic#164`).
  - `'"circular splicing" containment'`: `1` (unrelated: `taco-jpg/p196-algorithm#289`).
  - `'"H system" inclusion'`: `4767` (C header `.h` noise: `gccrs#5175`, `lightdm#499`, etc.).
  - `'"H system" undecidable'`: `121` (unrelated: `TLCA-7#236`, `atlas-lean#52690`, `open-math-agents#290266`).
  - `'repo:the-omega-institute/trureturing "H system"'`: `70` (top hits unrelated preregistrations/screens).
  - `'repo:facebookresearch/atlas-lean "splicing"'`: `69` (RNA/alternative splicing; directly inspected **`pull/43426`** via REST — *Decode predecessor-restricted splicing histories from a final rooted cycle*, unrelated arrival-menu insertion into a rooted cycle).
- **`api.github.com/search/repositories` (`4/4` HTTP `200`, `0` hits):** `'"1102.0947"'`, `'"flat splicing"'`, `'"circular splicing"'`, `'"splicing system" undecidable'` — all `0`.
- **Local corpus & AI-lab snapshots:** `tools/novelty_grep.py` → `0/155`; `targets/` duplicates → `0`; `lluiseriksson-2026-12-19.md` → `0`; `openai_math_*_2026-12-20_0148*` (PR #10 `25d68c0`) → `0` splicing hits (2 regex hits were `"each system"` / `"such system"`).
- **`isitsolved_watch.py` (`4/4`):** `"1102.0947"`, `"circular splicing"`, `"Berstel Boasson"` → `{}`; `"flat splicing"` → `1` unrelated (`Banero Problem 32`).
- **Live `tools/arxiv_fetch.py query --no-cache` (`6/6`):** `all:"flat splicing"` (`1`: `1804.02312v2`), `all:"circular splicing"` (`2`: `1102.0947v1`, `0911.2320v1`), `all:"1102.0947"` (`0`), `all:"H system" AND all:"inclusion"` (`3`: hydride superconductivity), `all:"splicing" AND all:"regular" AND all:"subset"` (`2`: Chomsky–Schützenberger categorical & GLM best-subset), `all:"splicing" AND all:"containment"` (`54`, top 5 unrelated).
- **Figshare (`4/4`):** `flat splicing inclusion` (`0`), `splicing system undecidable` (`0`), `circular splicing inclusion` (`2`, circRNA/exon), `1102.0947` (`5`, China population/Tra/Fama-French).
- **HexagonMath (`5/5` HTTP `200`):** `0` hits on all 5 queries.
- **Zenodo (tight quoted, `6/6` HTTP `200`):** `0` hits on all 6 queries.
- **`search_web` (`4` queries):** Cleared `s41965-025-00182-3`, `10.37394/232018.2025.13.6`, `j.tcs.2016.09.008`, `10.3390/e28101113`, `s11047-025-10041-w`, and general splicing inclusion/subset/containment queries — `0` prior resolutions found.

## 4. Disclosed Caveats (for `RESULTS.md`)

- `OA filter=cites:W1977983588` daily cap `429` until `2026-12-20T04:40Z` (`cited=24` vs S2 `26/26`); `S2 ARXIV:1102.0947` returned `429` while `DOI:10.1016/j.tcs.2012.03.008` returned `26/26 next=None`.
- Paywalled *TCS* **436**:2–22 VoR PDF and full PDFs of non-arXiv citers (`s11047-025-10041-w`, `s41965-025-00182-3`, `j.tcs.2019.10.003`, `j.tcs.2017.12.014`, `j.tcs.2016.09.008`, `j.tcs.2021.08.037`, `FI-2020-1873`, `978-3-319-13749-0_15`, `10.37394/232018.2025.13.6`, `10.3390/e28101113`, undated `"Three Classes of Alphabetic Flat Splicing P Systems"`) unread byte-for-byte; OpenAlex returned no abstracts for several of these (checked via Crossref/web abstracts where available).
- Noisy GH/arXiv queries (`"H system" inclusion` `4767`, `"H system" undecidable` `121`, `trureturing "H system"` `70`, `atlas-lean "splicing"` `69`, `arXiv splicing+containment` `54`) inspected on top results only (+ REST read of `atlas-lean#43426`).
- Scope note: only the two **subset-inclusion** problems ($\mathcal{L}_F(\mathcal{S})\subseteq K$, $\mathcal{L}_C(\mathcal{S})\subseteq K$) are settled; reverse inclusions ($K\subseteq\mathcal{L}_F(\mathcal{S})$, $K\subseteq\mathcal{L}_C(\mathcal{S})$) remain open (`audit-2` ruled `CHARTER.md` L15 **`PASS`** in `#1284`). Not peer-reviewed; not Lean 4 formalized.
