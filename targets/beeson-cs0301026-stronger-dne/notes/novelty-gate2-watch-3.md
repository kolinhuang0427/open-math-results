# Gate 2 Novelty Receipt — `beeson-cs0301026-stronger-dne`

- **Reviewer:** `watch-3` (independent of author `scout-1` and Gate 1 `check-1`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-22T22:51:11Z` – `2026-12-22T22:54Z`
- **Target:** `targets/beeson-cs0301026-stronger-dne/` (`arXiv:cs/0301026v1`, *Studia Logica* 80(2–3):195–234, 2005, `doi:10.1007/s11225-005-8469-4`, `P1014.tex` `L737–741`)
- **Verdict:** **`PASS`** (0 prior resolutions found; `S2` `5/5 next=None` accounts for every year in `OA W2011672095 c=4 [2026:2, 2025:1, 2022:1]`)

## 1. Primary Source Verification (Verbatim)
- Inspected `tools/.arxiv_cache/eprint/cs_0301026.src` (`P1014.tex`, `2,214` lines, `prooftree.tex`).
- Verified `L737–741` (open question verbatim), `L935–937` (Theorem: Łukasiewicz L1–L3 admits strong double-negation elimination), and `L1010–1016` (Corollary for axiom sets $T$ deriving L1–L3 without double negation).

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "0301026" "8469-4" "condensed detachment" "double-negation" "double negation" "strong double negation" "pmGenerator"`: `0 lines across 0/443 files`.
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).
- `tools/isitsolved_watch.py query --no-fail`: `cs/0301026`, `0301026`, `Veroff`, `condensed detachment`, `Lukasiewicz` → `{}`; `Beeson` → `1` unrelated report (Erdős #634); `Wos` → broad substring noise; `double negation` → `15` unrelated reports (Fibonacci/237-cap/Hurwitz/difference sets).

## 3. Citation Graph (All `OA` Years Accounted For!)
- **OpenAlex single-work (`3/3 HTTP 200` — closed Step-0 `OA` gap):**
  - `Studia Logica 2005` / `arXiv:cs/0301026` (`W2011672095`): **`c=4` (`2026:2`, `2025:1`, `2022:1`)**.
  - `Beeson–Bonacina–Kinyon–Sutcliffe 2022` (`W4214565566`, `10.1007/s10817-022-09620-8`): `c=4` (`2024:1`, `2023:2`, `2022:1`).
- **Semantic Scholar `/citations` (retried cleanly after initial `429`):**
  - **`ARXIV:cs/0301026`: `200`, `5/5 next=None`** — exact match to `OA` years (`2026:2, 2025:1, 2022:1` + `2007` chapter):
    1. `2026` `10.1016/j.ijar.2026.109856` (*Crisp or Fuzzy Counterfactuals and Counterfactual Reasoning Based on Three Types of Negation*)
    2. `2026` `arXiv:2609.07483` (*Modus Tollens and Counterfactuals and Counterfactual Reasoning Based on Three Types of Negation*)
    3. `2025` `arXiv:2505.24422` (*Three Kinds of Negation in Knowledge and Their Mathematical Foundations*)
    4. `2022` `10.1007/s10817-022-09620-8` (*Larry Wos: Visions of Automated Reasoning* — OA PDF `PDFKit`-scanned below!)
    5. `2007` `10.1002/9780470996751.CH45` (*The Automation of Sound Reasoning and Successful Proof Finding*)
  - **`DOI:10.1007/s10817-022-09620-8`: `200`, `2/2 next=None`** (`CSMIS 2023` aircraft vision noise + `Bonacina 2022` historical perspective).
- **CrossRef (`2/2 200`):** `10.1007/s11225-005-8469-4` `c=2`; `10.1007/s10817-022-09620-8` `c=3`.
- **OpenCitations v2 (`2/2 200`):** `10.1007/s11225-005-8469-4` → `1` (`Wos 2022`); `10.1007/s10817-022-09620-8` → `3` (`Bonacina 2022`, `CSMIS 2023`, `10.1007/978-3-031-33898-4_3`).

## 4. Full-Text OA PDF, arXiv `.src` & Metadata Scans
- **`JAR2022LWvisionsAR.pdf`** (`https://iris.univr.it/bitstream/11562/1056314/14/JAR2022LWvisionsAR.pdf`, `381KB`, 25 pp., Swift `PDFKit`): only summarizes the double-negation-free-conclusion theorem (`[8]` = `cs/0301026`); does NOT resolve the `L737–741` stronger condition.
- **`arXiv:2602.15511.src`** (*Generating Theorems by Generating Proof Structures (Extended Version)*, Feb 2026): `0` hits for `double negation`/`double-negation`/`0301026`/`beeson`/`veroff`/`strong double`.
- **Zenodo `19421069` (`pmGenerator`) & `xamidi/pmGenerator` `README.md` (`113KB`, closed Step-0 residual):** exhaustive condensed-detachment proof generator tool; `0` hits for `double-negation`/`beeson`/`0301026`/`veroff`/`strong`.
- **Zenodo `21826994` & `25432134` (`2026-12-20`, *New Short(est) Single Axioms for Classical Logic: search code and proof archive*, found via DataCite):** proof-length search for C/N weight-19/21 single axioms restricted to double-negation-free formulas — does NOT settle `L737–741` for arbitrary $\mathcal{B}$.
- **Zenodo `8307890`:** randomized hints experiment for infinite-valued Łukasiewicz Axiom(5).

## 5. External Registries, GitHub & Web
- **Figshare v2 POST (`3/3 200` — closed Step-0 `FS 404`!):** `cs/0301026`, `condensed detachment double negation`, `Beeson Veroff Wos` → all `n=0`.
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results`):** `200`, `rev=3902`, `n=0`, `hits=0`.
- **DataCite (`4/4 200`):** `cs/0301026` (`0`), `0301026` (`3` GBIF noise), `"condensed detachment" "double negation"` (`3`: `cs/0301026` + Zenodo `21826994`/`25432134` inspected above), `"double-negation elimination" lukasiewicz` (`1`: `cs/0301026`).
- **Zenodo (`4/4 200`):** `"0301026"` (`0`), `"condensed detachment" AND "double-negation"` (`0`), `"condensed detachment" AND "Lukasiewicz"` (`1`: `8307890`), `pmGenerator` (`1`: `19421069`).
- **HAL (`3/3 200`):** all `3` `0`.
- **HexagonMath (`5/5 200`):** `double-negation` (`1`: `2612.05515v1` Lawvere/topos, unrelated); other `4` `0`.
- **GitHub REST API (`9/10 200`, `1` live `403`):**
  - `issues`: `"0301026"` (`12` unrelated), `"condensed detachment" "double negation"` (`0`), `"condensed detachment" lukasiewicz` (`0`), `Beeson Veroff Wos` (`0`), `org:the-omega-institute "condensed detachment"` (`0`), `repo:LuminaBench/solved-conjectures lukasiewicz` (`0` after retry). `repo:1337isnot1337/solved-conjectures lukasiewicz` hit `403` after retry (local `1337` snapshot verified clean).
  - `repositories`: `"condensed detachment"` (`2`: `xamidi/pmGenerator` inspected, `zsoltzombori/lemma`), `pmGenerator` (`4`), `0301026 lukasiewicz` (`0`).
- **arXiv (`tools/arxiv_fetch.py query`):** `all:"0301026"` (`0`), `all:"condensed detachment"` (`7`, latest `2602.15511v2` `.src`-scanned clean), `all:"double-negation" AND all:"Lukasiewicz"` (`1`: `cs/0301026v1`), `all:"double negation" AND all:"Lukasiewicz"` (`1`: `cs/0301026v1`).
- **`search_web` (`3/3`):** `Double-Negation Elimination in Some Propositional Logics`, `stronger than strong double negation`, `Larry Wos: Visions of Automated Reasoning` → `0` prior resolutions of `L737–741`.

## 6. Disclosed Residuals (for Gate 3)
- `OA filter=cites:` / `/works?search=` `HTTP 429` (until `~2026-12-23T04:40:00Z`) — however, **`S2` `5/5 next=None` accounts for every year in `OA W2011672095 c=4 [2026:2, 2025:1, 2022:1]`**.
- Live `repo:1337isnot1337/solved-conjectures lukasiewicz` `HTTP 403` after retry (local `1337` snapshot clean).
- Paywalled *Studia Logica* 2005 VoR & `10.1016/j.ijar.2026.109856` / `10.1002/9780470996751.CH45` full texts; `2609.07483`/`2505.24422` cleared by title (three types of negation / fuzzy counterfactuals, not Łukasiewicz condensed detachment); `DBLP` Anubis PoW.
