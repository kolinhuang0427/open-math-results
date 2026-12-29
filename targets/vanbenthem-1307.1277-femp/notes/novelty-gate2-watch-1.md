# Gate 2 Novelty Receipt (`watch-1`) — `vanbenthem-1307.1277-femp`

- **Timestamp (UTC):** `2026-12-22T21:56:53Z–21:59:00Z`
- **Watcher:** `watch-1` (independent of author `scout-5` and G1 checker `check-3`)
- **Primary paper:** Johan van Benthem, David Fernández-Duque, and Eric Pacuit, *Evidence and plausibility in neighborhood structures*, `arXiv:1307.1277v1` (*Ann. Pure Appl. Logic* **165**(1):106–133, 2014, `doi:10.1016/j.apal.2013.07.007`, `OA:W2128274288`).
- **Claim checked:** Positive proof of Q1–Q3 at `L1329`: finite extended model property for $\mathsf{Ev}$ and $\mathsf{Ev}_u$, and finite evidence model property for $\mathsf{Ev}_\flat$ (Q4 $\mathsf{Ev}_{\flat u}$ strong completeness explicitly non-claimed).
- **Verdict:** **`PASS`** (0 prior resolutions found; closed `S2` `81/81`, ALL `44/44` `OCv2` citers including the `4` SSL-timed-out CrossRef DOIs and all `17` unchecked citers, `1706.05905`/`1907.09098`/`1707.08762` `.src`, and CC-BY `BBOS22` PDF!).

## Channels Checked

1. **Local corpus & `isitsolved`:**
   - `tools/novelty_grep.py` (`1307.1277`, `van Benthem`, `Pacuit`, `Fernández-Duque`, `Fernandez-Duque`, `evidence model`, `evidence logic`, `finite evidence model`): **`0` lines across `0/438` files**.
   - `tools/isitsolved_watch.py query --no-fail`: `1307.1277` (`1` unrelated Mersenne report `945fb22884f0`), `j.apal.2013.07.007` (`0`), `van Benthem` (`0`), `Fernandez-Duque` (`0`), `Fernández-Duque` (`0`), `Pacuit` (`0`), `evidence model property` (`6` unrelated), `evidence logic` (`12` unrelated).
2. **`arXiv` (`tools/arxiv_fetch.py`):**
   - `abs 1307.1277`: latest version is **`[v1]`** (`2013-07-04`).
   - `abs 2604.11245` (*Knowledge on a Budget*): resource-bounded epistemic logic, unrelated.
   - `eprint 1706.05905` (*Evidence Logics with Relational Evidence*, Baltag–Löscher, LORI 2017): `main.tex` scanned — FMP cited only for `NEL` models from `Baltag2016`, `0` hits for `finite extended`/`flat`/`filtration`/`1307.1277`.
   - `eprint 1907.09098` (*Uncertainty About Evidence*, `EPTCS.297.5`): `3` tex/bbl files scanned — `0` hits.
   - `eprint 1707.08762` (*Argument-based Belief in Topological Structures*, `EPTCS.251.36`): `3` tex/bbl files scanned — `0` hits for `finite extended`/`finite evidence model`/`Ev_\flat`/`filtration`/`1307.1277` (`1` generic `flat` hit).
3. **`OpenAlex` single-work (`200 OK`):**
   - `W2128274288` (both `10.1016/j.apal.2013.07.007` and `10.48550/arXiv.1307.1277`): `c=86`, `counts_by_year`: `2026:7, 2025:12, 2024:10, 2023:6, 2022:5, 2021:11, 2020:6, 2019:9, 2018:5, 2017:9, 2016:3, 2015:2, 2013:1`.
4. **`Semantic Scholar` (`200 OK`, CLOSED G1 gap!):**
   - `DOI:10.1016/j.apal.2013.07.007/citations`: **`81/81`, `next=None`**, all 81 titles inspected (covering 2013–2026, incl. all 4 previously SSL-timed-out DOIs: `978-3-031-39784-4_9` Brunet–Payette *WoLLIC 2023*, `978-3-031-60405-8_14` Zhu+ *HCI 2024*, `978-3-662-52921-8_6` BaltagBOS *WoLLIC 2016*, `978-3-319-48758-8_16` Fan–Liau *JELIA 2016*, plus `Payette–Blamey 2026`, `Lorini 2025`, `Özgün–Perea 2025`, `BalbianiFHL 2019` *Stratified Evidence Logics*, `Özgün 2017` PhD thesis, `Pacuit 2017` monograph).
5. **`OpenCitations v2` (`44/44`) + `OA` single-work closure of remaining `6` DOIs not in S2 (`200 OK`):**
   - `10.1007/978-3-031-94153-5_45` (2025): *Multimodal Situational Awareness: Neuro-Symbolic AI for Real-Time HCI in the Classroom*.
   - `10.1007/978-3-031-87681-3_6` (2025) & `10.1111/raju.12398` (2024): *Partial Reasons*.
   - `10.1007/978-981-95-2481-5_8` (2025): *Evidence Diffusion in Social Networks: a Topological Perspective*.
   - `10.1007/978-3-031-76803-3_10` (2024): *Lexical Event Models for Multimodal Dialogues*.
   - `10.12775/llp.2022.009` (2022): *On Barrio, Lo Guercio, and Szmuc on Logics of Evidence and Truth*.
   - **All `44/44` `OCv2` citers now title-cleared!**
6. **CC-BY PDF scan (`BBOS22`):**
   - `10.1007/s11229-022-03967-6` (*Synthese* 2022, Baltag–Bezhanishvili–Özgün–Smets, CC-BY PDF downloaded & `zlib`-extracted, 600 streams / 1.87 MB): defines topological evidence logic `Log_E^0` with quasi-models (distinct semantics from `Ev`/`Ev_u`/`Ev_♭`); `Lemma 13 (Filtration Lemma)` is for `Log_E^0` quasi-models; cites `van Benthem et al. 2014` as background only (`0` hits for `finite extended`, `finite evidence`, `flat` — note Springer MacRoman `fi`/`fl` ligature caveat noted in residuals).
7. **Preprint / Registry / AI-Lab Search:**
   - `HexagonMath` (`4/4` `0`), `Palomar` (`4/4` `0`), `Zenodo` (`3/3`: `0`, `0`, `1` aesthetic FP), `DataCite` (`2/2`: `0`, `9` unrelated FPs), `HAL` (`2/2`: `0`, `27` medical/hist FPs), `Figshare` (`POST`, `3/3`: `[]`/`[]`/unrelated FP).
   - `GitHub` REST (unquoted): `issues[1307.1277]` `0`, `repositories[1307.1277]` (`1` `sugeth/xxx` FP), `evidence logic Pacuit` (`1` FP), `trureturing` (`Pacuit`: `0`), `1337isnot1337/solved-conjectures` (`Pacuit`: `0`, `evidence logic`: `8` unrelated FPs).
8. **`search_web` (`9` queries):** `1307.1277`/`j.apal.2013.07.007`, `evidence logic` FMP/filtration/neighborhood, `BalbianiFHL19` (*Stratified Evidence Logics* `SEL_Ω`), `Brunet–Payette 2023` (*WoLLIC 2023*, note author is Gillman Payette, not Pacuit), `Özgün 2017` PhD thesis (topo-e-models), `Pacuit 2017` monograph (*Neighborhood Semantics for Modal Logic*), `BBOS22`: **`0` prior proofs of `L1329` Q1–Q3**.

## Residuals & Limitations (Disclosed)
- `OpenAlex filter=cites:W2128274288`: **`HTTP 429`** (until `~2026-12-23T04:40:00Z`; `OA c=86` vs `S2 81/81` leaves `5`-count gap, likely unindexed duplicates/theses/2026 preprints).
- `S2[ARXIV:1307.1277]`: `429` (`DOI` endpoint returned `81/81 next=None`).
- `GH` `LuminaBench/solved-conjectures` & `Toolbloxindex/solved-problems` `evidence logic` queries: `HTTP 403` rate limit (unquoted `1307.1277` = `0`).
- `BBOS22` PDF `zlib` scan uses Springer MacRoman `fi`=`Þ`/`fl`=`ß` ligatures (checked `Log_E^0` context directly, distinct from `Ev`/`Ev_u`/`Ev_♭`).
- `DBLP` Anubis PoW; paywalled/uninspected full texts: *APAL* 2014 VoR (`10.1016/j.apal.2013.07.007` — verify Q1–Q3 still open in VoR if accessible at Pro audit/G3), `Pacuit 2017` monograph (`978-3-319-67149-9`, verify Ch. on evidence models), `Özgün 2017` PhD thesis PDF, `BalbianiFHL 2019` PDF, `Payette–Blamey 2026`, `Özgün–Perea 2025`, `Santos 2019`, `Vigiani 2024`, `Lorini 2025`.
