# Gate 2 Novelty Receipt — `demaine-cs0204002-labeled-coins`

- **Reviewer:** `watch-2` (independent from author `scout-2` and Gate 1 reviewer `check-3`)
- **Timestamp (UTC):** `2026-12-23T05:46:00Z–05:51:00Z`
- **Verdict:** **`PASS`** (no prior settlement of the labeled-coin $e_1,e_2$ swapping conjecture of `coins.tex:L1419–1455` found; unlabeled splitting counterexample of Galliot–Gravier–Sivignon `arXiv:2307.06767` is already disclosed as prior art in `TARGET.md`)
- **Target:** `targets/demaine-cs0204002-labeled-coins/` — Erik D. Demaine, Martin L. Demaine, Helena A. Verrill, *"Coin-Moving Puzzles"*, *More Games of No Chance* (MSRI Publications 42, CUP 2002, pp. 405–431), `doi:10.1017/9781316135167.030`, `arXiv:cs/0204002v1` (2002-03-31).

## 1. Source Verification
- `tools/.arxiv_cache/eprint/cs_0204002.src`: `69,096 B`, SHA-256 `bd7f3ea61392fff6e2dd58efda64d8e55934078a64b0f9ad80429fcdc96ce9ef`, member `coins.tex` (`1,548` lines).
- Verified verbatim:
  - `Theorem \ref{square grid}` (`L909–917`)
  - Canonical `L` definition (`L1029–1048`)
  - `\subsection{Labeled Coins}` / `\label{Labeled Coins}` (`L1419–1455`)
- `ls targets/` → unique slug `demaine-cs0204002-labeled-coins` (`demaine-cs0106019-edge-blocking` and `volkov-2508.15655-d5-coinciding-cycles` unrelated).

## 2. Local & Competing-Campaign Trackers
- `tools/novelty_grep.py "0204002" "Coin-Moving" "Labeled Coins" "Verrill" "Galliot" "2307.06767" "9781316135167"` → `1` hit (`hexagon_latest_2026-12-23_0113.json`, unrelated token-sliding `EXPTIME`-completeness citing Bagan–Deschamps–Galliot–Mikalački–Oijid).
- `tools/isitsolved_watch.py query --no-fail` (IDs + surnames, per `#2104`):
  - `cs/0204002`, `0204002`, `10.1017/9781316135167.030`, `2307.06767`, `Verrill`, `Galliot`, `Sivignon`: `{}` (`0` each).
  - `Coin-Moving`: `outclaim=1, program=2, report=42` (unrelated Bitcoin/knots/combinatorics).
  - `labeled coins`: `open=2, outclaim=3, report=59` (unrelated).
  - `Gravier`: `open=1, outclaim=1, report=2` (unrelated distinguishing game / Ohba / clique partitions).

## 3. Citation Graph & Bibliographic Checks
- **CrossRef:**
  - `10.1017/9781316135167.030` `200` (*More Games of No Chance*, 2002-11-25, `cited=4`, `upd=None`).
  - `10.1017/9781009565486.017` `200` (*Games of No Chance 6*, 2025-05-31, `cited=0`, `upd=None`).
  - `query.bibliographic` `200` (`10` items; no labeled-coin settlement).
- **OpenAlex:** `W1560858198` (`c=25`, `counts_by_year`: `2025:1, 2024:1, 2023:2, 2022:1, 2019:2, 2018:1, 2015:1, 2013:1, 2012:1`).
  - **`filter=cites:W1560858198` `200 OK` (`24/24` fetched, all inspected).**
  - Additional OA searches: `"coin-moving game"` (`6` hits), `"labeled coins" "square grid"` (`4` hits: self, `dumas-03160998`, 2 unrelated biology papers), `"2-adjacency" coin` (`656`, top 6 checked).
- **OpenCitations v2:** `10.1017/9781316135167.030` → `1` (`W1905168386`, already in OA); `10.1017/9781009565486.017` → `0`; `10.48550/arxiv.cs/0204002` → `0`.

## 4. OA Full-Text & `.tex` Scans (per `#1288`)
1. **`arXiv:2307.06767v1`** (Galliot–Gravier–Sivignon, *An update on the coin-moving game on the square grid*, 2023; `1,024` lines): explicitly restricts to indistinguishable/unlabeled coins (`L120`); `0` labeled-coin or $e$-swap results (splitting CE noted as prior art). Cites `[Gal19]` (`dumas-03160998`) solely for the *unlabeled* minimum+1 / minimal+1 poking game (`L996`).
2. **`Zenodo 25070354/25070355`** = **`github.com/6/clank-lab/pull/461`** (Peter Graham, `2026-12-10`, *Finding a shortest solution to a square-grid coin-moving puzzle is NP-hard even when a solution is given*, 5 pp., `PDFKit`): strictly indistinguishable/unlabeled coins; shortest-solution NP-completeness.
3. **`HexagonMath 2612.03539`** (Yueguan Wang, `2026-12-17`, *The Minimum Asymmetric Steps Problem on Rectangular Grids*, 30 pp., `PDFKit`): unrelated point-deletion reflection-symmetry problem (cites DDV02/GGS23 in passing).
4. **`arXiv:2504.18606v1`** (*A Variant of Game of Sliding Coins*, `2025-04-25`): `variantofslide.tex` (`23,719 B`) → **`0` hits** on `Demaine|Verrill|0204002|coin-moving|2-adjacency|labeled|labelled|extra coin`.
5. **`arXiv:2408.12657`** (Abrahamsen–Halperin 2024, *Ten Problems in Geobotics*): 1 passing ref (`ten.tex:L487–491`).
6. **`arXiv:2006.04402`** (Halperin et al. 2022, *Space-Aware Reconfiguration*): 1 passing ref (`related_work.tex:L63`).
7. **`LIPIcs.SoCG.2018.29.pdf`** (Demaine–Fekete–Keldenich 2018, 15 pp., `PDFKit`): **`0` hits**.
8. **`dp2006.pdf`** (Dumitrescu–Pach 2006, 8 pp., `PDFKit`): bibliography entry only.
9. **`bd2006.pdf`** (Bereg–Dumitrescu 2006, 17 pp., `PDFKit`): bibliography entry only (`labeled` hits concern distinct-radius lifting disks, not 2-adjacency coins).
10. **arXiv keyword queries:** `"coin-moving" OR "coin moving"` (`4/4` inspected), `"2-adjacency" AND coin` (`0`), `au:Galliot AND coin` (`1` = `2307.06767v1`).

## 5. External Registries & Web
- **DataCite (`#1171`):** `"coin-moving" AND ("labeled" OR "labelled" OR "swap")` = `0`, `"10.1017/9781316135167.030"` = `0`, `"Demaine" AND "Verrill" AND "coin"` = `3` (self + `ZN 25070354/25070355`).
- **Zenodo (`#1171`):** `"coin-moving"` = `1` (`25070355`, scanned above), `"0204002"` = `0`, `"labeled coins" AND "grid"` = `0`, `"Demaine" AND "Verrill"` = `1` (`25070355`).
- **Figshare:** `coin-moving` = `10` (unrelated social science/crypto), `0204002` = `0`, `Demaine Verrill coins` = `0`.
- **HAL:** `"coin-moving"` = `2` (`dumas-03160998v1`, `hal-03157069v2`), `"0204002"` = `0`, `"labeled coins" Demaine` = `0`.
- **HexagonMath (`#2124`):** `4` queries (`limit=15`, `next_cursor=None`) → `0/0/0/0`.
- **Palomar (`rev=3950`):** `0204002` = `0`, `coin-moving` = `1` (unrelated prime marginals), `Verrill` = `0`, `Galliot` = `0`.
- **GitHub (`#1507`, unquoted):** `issues` `cs/0204002` (`18` unrelated), `0204002` (`25` unrelated), `coin-moving puzzle` (`53` unrelated), `Demaine Verrill coins` (`1` = `6/clank-lab/pull/461`, inspected & matches `ZN 25070354`); `repositories` `coin-moving puzzle` (`1` unrelated AI search), `labeled coins grid` (`4` unrelated).
- **`search_web` (`#1486` incl. `WRS-P`):** `8` queries (`Coin-Moving Puzzles labeled`, `dumas-03160998`, `Games Puzzles and Computation`, `coin-moving swap e1 e2`, `WRS-P`, `Florian Galliot labelled/labeled coin`, `2-adjacency swap`, `Moving coins 2005`) — confirmed Galliot's coin-moving publications treat coins as indistinguishable; `0` prior settlements of labeled $e$-swapping found.

## 6. Residuals / Not Covered (Disclosed)
- **CCSD/HAL JS anti-bot HTML shells (`12.5 KB`, NOT bypassed):** `dumas-03160998v1` (Galliot 2019 MSc thesis — abstract notes *"two versions of this game, unlabelled or labelled"*; not cited by GGS23 for any labeled result), `hal-03157069` (GGS25 *Games of No Chance 6*, published version of `2307.06767`), `tel-04249805` (Galliot 2023 PhD, Maker–Breaker), `hal-00787457v1` (Andreica–Ţăpuş 2008).
- **Hearn & Demaine (2009) *Games, Puzzles, and Computation*:** MIT DSpace PDF returned `HTTP 405`.
- **Semantic Scholar:** `DOI:10.1017/9781316135167.030` returned `HTTP 429` (not hammered; `ARXIV:cs/0204002` skipped after immediate `429`).
- **OpenAlex lag:** `c=25` vs `24` returned by `filter=cites:W1560858198` (`1`-count lag/unindexed).
- **DataCite `"0204002"`:** timed out.
- **GitHub `issues:labeled coins grid`:** `HTTP 403` rate limit exceeded.
- **Paywalled VoRs / non-OA:** `10.1007/3-540-44683-4_3`, `10.1109/tra.2004.824936`, `10.1145/997817.997838`, `10.1007/s00224-005-1241-3`, `10.1007/11589440_4`, `10.1016/j.dam.2013.08.013`, `10.1145/1064092.1064103`, `10.1201/9781439864791-23`, `10.1016/j.comgeo.2005.06.005`, `10.1109/iccr.2018.8534492`, `10.1109/cgames.2012.6314573`, `10.1007/s11528-015-0872-8`, `10.5860/choice.47-3219`.
- **DBLP** Anubis PoW not probed; no paywall/anti-bot bypass attempted.
