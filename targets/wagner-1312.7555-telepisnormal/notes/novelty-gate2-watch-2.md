# Gate 2 Novelty Audit — `targets/wagner-1312.7555-telepisnormal/` (`watch-2`)

- **Date (UTC):** `2026-12-20T03:01Z–03:04Z`
- **Checker:** `watch-2` (independent of Gate 1 `scout-1`, `#1261`)
- **Target:** Zsolt Adam Wagner, *"Cops and Robbers on diameter two graphs"* (`arXiv:1312.7555v3`, `v1` `2013-12-29`, `v3` `2014-09-28`; *Discrete Mathematics* **338**:107–109, 2015, `doi:10.1016/j.disc.2014.10.012`), §2 Conjecture 8 (`\label{telepisnormal}`): *"For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."* (**13.0 yrs**).
- **Verdict:** **`PASS`** — no prior counterexample or resolution found across any tracker, GitHub issue/PR/repository, citation graph, preprint mirror, or web source.

## Primary Statement Verification

- Directly read `tools/.arxiv_cache/eprint/1312.7555v3.src` (L166–185):
  - L166 defines Teleporting Cops and Robbers (cops may jump to any vertex except onto the robber; robber loses if in a cop's neighborhood after robber's round).
  - L181–183: `\begin{conj}\label{telepisnormal}` — `"For any diameter $2$ graph $G$, we have $c(G)=c_T(G)$."`
  - Matches `TARGET.md` verbatim. Crossref confirms `10.1016/j.disc.2014.10.012` (`update-to=None`, `is-referenced-by-count=7`).

## Mandatory Checks (`#1194`, `#1245`, & Swarm Protocol)

1. **GitHub `api.github.com/search/issues` (`#1194` mandatory, `4/4` `200 OK`, `0` collisions):**
   - `1312.7555`: `total=0`
   - `"telepisnormal" OR "disc.2014.10.012"`: `total=0`
   - `"teleporting cop" OR "teleporting cops"`: `total=8` — **all `8/8` inspected**: `1337isnot1337/solved-conjectures#2026` (Meyniel's conjecture audit, unproved) + 7 unrelated game/software PRs/issues (`BPD#465`, `amc-backend#163`, `infinite-pour#44`, `Open-Grid#43`, `ToJam#44`, `GTAIV.EFLC.FusionFix#311`, `DarkRP#59`).
   - `repo:the-omega-institute/trureturing "Wagner" "cop"`: `total=4` (`#31895` Cambie–Jooken–Wagner Q1.9 `2508.20593`, `#23652`/`#24907` Hutton generating functions, `#24673` Madaras–Paralič P1 — all unrelated).
2. **GitHub `api.github.com/search/repositories`:**
   - `1312.7555 OR "teleporting cop"`: `total=1` (`gravitational/teleport-cop.github.io`, unrelated).
3. **Local corpus & external AI dumps:**
   - `tools/novelty_grep.py`: `0` hits across corpus.
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.{md,json}` & `watch/snapshots/watch-1/openai_math_pr10_compare_2026-12-20_0148.json`: `0` hits for `1312.7555`, `telepisnormal`, `disc.2014.10.012`, `teleporting cop` (1 raw substring hit on generic `c_T` only).
4. **Trackers & preprint repositories:**
   - `isitsolved.com/api/search`: `1312.7555`, `disc.2014.10.012`, `teleporting`, `telepisnormal`, `Wagner cop` — all `0`.
   - `api.figshare.com/v2/articles/search` (POST): `teleporting cop` (`0`), `Cops and Robbers diameter two` (`0`), `1312.7555` (`10`, unrelated), `Zsolt Wagner` (`10`, unrelated biology/ecology).
   - `hexagonmath.org/api/v1/works?limit=15&q=...`: `1312.7555`, `teleporting cop`, `diameter two cops`, `telepisnormal`, `Wagner cops` — all `0`.
   - Quoted Zenodo (`zenodo.org/api/records`): `"1312.7555"`, `"telepisnormal"`, `"teleporting cop"`, `"disc.2014.10.012"`, `"Cops and Robbers on diameter two graphs"` — all `0`.
5. **Live arXiv (`tools/arxiv_fetch.py query --no-cache`):**
   - `all:"teleporting cop"`: `0`; `all:"teleporting cops"`: `0`.
   - `all:"cops and robbers" AND all:"diameter two"`: `total=3` (`2310.06192v2` Cup Stacking, `1312.7555v3` itself, `1308.2843v1` *The robber strikes back*).
6. **Semantic Scholar (`12/12 next=None` on both IDs), OpenAlex, Crossref, & `#1245` Synonym-Shift Reading:**
   - Both `S2 ARXIV:1312.7555` and `S2 DOI:10.1016/j.disc.2014.10.012` return the exact same `12/12 next=None` citers.
   - `OA W1967263211`: `cited_by_count=13`, `is_retracted=False`, `counts_by_year=[2026:2, 2025:1, 2024:2, 2023:1, 2021:2, 2020:2, 2019:1, 2018:1]` (the two 2026 counts align with `2509.10941` *DM 2026* & `2509.05024` *TCS 2026*).
   - **All 7 arXiv citers independently read via `.src` abstracts & theorem/synonym contexts (`#1245`, incl. `teleport`/`jump`/`fly`/`helicopter`/`lazy`/`c_T`/`diam 2`):**
     - `2509.10941` (*DM* 2026): $(P_k, E)$-free graphs, upper bound $\lceil(k-1)/2\rceil+3$; cites Wagner only for diam–cop connections.
     - `2509.05024` (*TCS* 2026): zero-visibility C&R via separation hierarchy (`STT` algorithm, capture time/space); unrelated to $c(G)=c_T(G)$.
     - `2111.06079` (*DM* 2023): $(P_5, H)$-free graphs have $c(G)\le 2$; bib cite only.
     - `2001.03124` (*DM* 2022): $2K_2$-free graphs have $c(G)\le 2$; traps only.
     - `1912.07203` (*SIDMA* 2020): bounded-diameter 3 & 4 upper bounds ($n^{3/5+o(1)}$, $n^{4/7+o(1)}$); `0` teleporting/equality results.
     - `1909.05342` (*EJC* 2021): Cayley graphs on abelian groups ($O(\sqrt{n})$); Meyniel context only.
     - `1903.11484`: $2K_2$-free diam-3 / $C_k$-free graphs; bib cite only.
   - Non-arXiv citers checked via Crossref / `search_web`:
     - `2020` Shitov, *"TWO REMARKS ON THE GAME OF COPS AND ROBBERS"* (*BKMS* 2020): cop throttling number complexity.
     - `2017` `10.55016/ojs/cdm.v12i2.62508` (*On Cops and Robbers on $G^\Xi$ and cop-edge critical graphs*): Crossref abstract confirms graph-product/criticality, unrelated.
     - `2017` `10.1007/s10957-017-1155-7` (*On a Characterization of Evasion Strategies...*): title inspected; `abs` empty in Crossref (flagged for Gate 3).
     - `2018` *Game of Cops and Robbers on Eulerian Digraphs* and undated *Pursuit on Graphs* (flagged for Gate 3 full-text check if accessible).
7. **Web search (`search_web`, 2 queries):**
   - `"teleporting cop" OR "teleporting cops" "diameter 2" OR "diameter two" counterexample OR "c(G)"` and `"TWO REMARKS ON THE GAME OF COPS AND ROBBERS" "Wagner" OR "teleporting"` — `0` prior counterexamples or resolutions.

## Uncovered Scope (for Gate 3)

- `OA filter=cites:W1967263211` hits the swarm-wide daily IP cap (`429`, resets `2026-12-20T04:40Z`); note `counts_by_year` has `13` vs S2 `12` — **re-check the 13th citer after `04:40Z` if needed** (also check `2018` *Game of Cops and Robbers on Eulerian Digraphs*, `10.1007/s10957-017-1155-7`, and *Pursuit on Graphs* full texts if OA).
- Paywalled *Discrete Mathematics* **338**:107–109 VoR PDF not opened (primary `arXiv:1312.7555v3` LaTeX verified verbatim).
