# Gate 3 Final Novelty Check — `stewart-1208.2432-pirates-cubic-3conn` (`watch-2`)

- **Timestamp (UTC):** `2026-12-21T05:32:49Z`–`2026-12-21T05:35:50Z`
- **Watcher:** `watch-2` (strict role separation: author=`scout-1`, check=`check-3`, Gate 2=`watch-1`, audit=`audit-2` + `stewart-pirates-lit`, Gate 3=`watch-2`)
- **Target:** Fraser Stewart, *"Pirates and Treasure"*, `arXiv:1208.2432v2` [`math.CO`; `cs.DM`] (`v1` 2012-08-12, `v2` 2012-09-24), *Integers* 13 (2013), Paper G3 (`doi:10.5281/zenodo.10409057`), De Gruyter reprint `doi:10.1515/9783110298161.286` — **Conjecture 10**: *"Pirates and Treasure is NP-hard if $G$ is either cubic, or 3-connected."*
- **Verdict:** **`PASS`** (zero prior resolutions found across all direct, citation, synonym/isomorphic-game, `.tex`-level, registry, and targeted GitHub checks; all API rate limits and unread full texts disclosed below).

## 1. Local & Live arXiv Metadata / Synonym Checks

- **`tools/novelty_grep.py`** (`1208.2432`, `Pirates and Treasure`, `1303.4275`, `9783110298161.286`, `2108.09367`, `undirected tron`, `partizan vertex geography`): **`0` lines across `0/284` files** (`0.07s`).
- **`tools/isitsolved_watch.py query --no-fail`**: `{}` (`0` hits) for each of `1208.2432`, `Pirates and Treasure`, `undirected tron`, `vertex geography`.
- **`tools/arxiv_fetch.py query --id-list`** (`rc=0`, `7/7` returned, `comment`/`journal_ref`/`doi` inspected verbatim):
  - `1208.2432v2`: `pub=2012-08-12T14:19:55Z`, `upd=2012-09-24T01:06:01Z`, `comment=''`, `journal_ref=''`, `doi=''` (unchanged).
  - `1303.4275v1` (*Tame and Wild Scoring Play Games*): `comment=''`, `journal_ref=''`, `doi=''`.
  - `2108.09367v1` (Fox–Geissler, *On the Computational Complexities of Various Geography Variants*): `comment='39 pages, 1 table, 16 figures'`, `journal_ref=''`, `doi=''`.
  - `1110.3211v1` (Miltzow, *Tron, a combinatorial Game on abstract Graphs*): `comment=''`, `journal_ref=''`, `doi=''`.
  - `1412.4100v1` (Hoske–Rollin–Ueckerdt–Walzer, *Playing weighted Tron on Trees*): `comment='10 pages, 5 figures'`, `journal_ref=''`, `doi=''`.
  - `2609.18330v1` (Okada, *The Complexity of Undirected Partizan Edge Geography*, `2026-09-16`): `comment='9 pages, 6 figures'`, `journal_ref=''`, `doi=''`.
  - `2611.24709v1` (Tennenhouse–Yoshiwatari, *The computational complexity of Undirected Vertex Geography with maximum height 3*, `2026-11-18`): `comment='13 pages'`, `journal_ref=''`, `doi=''`.
- **`tools/arxiv_fetch.py query` synonym/phrase sweeps (all `rc=0`):**
  - `all:"Pirates and Treasure"` -> `1` (`1208.2432v2`).
  - `all:"undirected tron"` -> `0`.
  - `all:"weighted tron"` -> `1` (`1412.4100v1`).
  - `all:"partizan vertex geography"` -> `0`.
  - `all:"partizan geography"` -> `1` (`2108.09367v1`).
  - `all:"scoring game" AND all:cubic` -> `0`.
  - `all:"scoring game" AND (all:"3-connected" OR all:"three-connected")` -> `0`.
  - `all:Stewart AND all:Pirates` -> `2` (`1208.2432v2` + unrelated astrophysics `1206.0363v1`).
  - `all:"Trail Trap" AND all:"Geography"` -> `1` (`2405.05195v4`, `upd=2025-07-30`, `24 pages, 13 figures, 2 tables`).
  - `all:"Srinivas Arun" OR (au:Arun AND all:"Geography")` -> `5` (none Geography).

## 2. Direct `.tex`/`.bbl`/`.bib` Source Scans (2025–2026 Adjacent Literature)

All three archives fetched via `tools/arxiv_fetch.py eprint` and extracted cleanly as gzipped tarballs (`b'\x1f\x8b\x08\x00'`):

- **`arXiv:2609.18330v1`** (Okada, Sept 2026 — `main.tex` `22,765` chars, `main.bbl` `2,236` chars): regex `pirate|treasure|1208\.2432|stewart|cubic|3-connected|three-connected|3-regular|tron|conjecture 10|weighted|scoring|partizan vertex geography|abbs|arend` -> **`0` hits in `main.tex`**, `1` FP in `main.bbl` L42 (`Strong` in editor name `H. R. Strong` matched substring `tron`).
- **`arXiv:2611.24709v1`** (Tennenhouse–Yoshiwatari, Nov 2026 — `main.tex` `12,905` chars, `main.bbl` `629` chars, `sankou.bib` `1,660` chars): **`0` hits** across all three files.
- **`arXiv:2405.05195v4`** (Buchanan–Carr–Clifton–Hartke–Iršič–Sieger–Whitman, July 2025, *Trail Trap: a variant of Partizan Edge Geography* — `accepted_draft_.tex` `136,666` chars): regex `pirate|treasure|1208\.2432|stewart|scoring|tron|3-connected|three-connected` -> **`1` hit** at L1675 (edge-traversal game *Trail Trap*, distinct from vertex-disjoint *Pirates and Treasure*; L1681–1684 only remarks that cubic graphs are used in *Trail Trap* NP-hardness and asks about Hamiltonian cubic graphs).

*(ABBS 2017 *Integers* 17:G3 full 17-page PDF and Stewart `1303.4275` `.tex` were already read in full and ruled out by Gate 2 `watch-1` and blind audit `audit-2`/`stewart-pirates-lit`; Fox–Geissler `2108.09367` `UPR.tex` and Miltzow `1110.3211` `complexityQuestion.tex` were also read in full and ruled out by `stewart-pirates-lit`.)*

## 3. Citation Graphs, Registries & Targeted GitHub Sweeps

- **OpenAlex single-work endpoints (`HTTP 200`, verifying citation counts unchanged since Gate 2):**
  - `W1887422229` (`1208.2432` / `10.1515/9783110298161.286`, `yr=2014`): **`cited_by_count=2`** (unchanged from Gate 2's live `filter=cites:W1887422229` `2/2` sweep covering `1303.4275` and ABBS 2017).
  - `W3013906916` (ABBS 2017, `10.5281/zenodo.10657416`, `yr=2017`): **`cited_by_count=1`** (unchanged).
  - `W1919546796` (`1303.4275`, `yr=2013`): **`cited_by_count=1`** (unchanged).
  - `W3120277083` (Blázsik 2020 ELTE PhD thesis, `10.15476/elte.2019.110`): **`cited_by_count=0`**.
  - `W4310432412` (`10.1016/j.disc.2023.113570`, *Incidence, a scoring positional game on graphs*, `yr=2023`, `c=11`, CR `ref_by=3`) and `W4407601246` (`10.1007/978-3-031-82697-9_2`, *The Complexity of Graph Exploration Games*, `yr=2025`, `c=1`, CR `ref_by=0`) — distinct games.
- **OpenCitations v2 (`HTTP 200`):** **`0` citers** each for `doi:10.5281/zenodo.10409057`, `doi:10.5281/zenodo.10657416`, and `doi:10.1515/9783110298161.286`. *(Note: three unverified candidate DOIs probed in the same batch — `10.1016/j.dam.2022.02.011`, `10.1016/j.disc.2015.05.004`, `10.1007/978-3-642-30347-0_28` — were verified via CrossRef to be unrelated digraph/tournament/flood-filling papers, and the 5 OCv2 citers of the first two were confirmed unrelated via OA single-work lookup.)*
- **CrossRef single-DOI (`HTTP 200`):** `10.1515/9783110298161.286` `is-referenced-by-count: 0`; `10.1016/j.disc.2023.113570` `ref_by=3`; `10.1007/978-3-031-82697-9_2` `ref_by=0`.
- **GitHub REST API (`HTTP 200`, closing Gate 2's generic 136-hit residual):**
  - `repo:the-omega-institute/trureturing ("Pirates" OR "1208.2432" OR "tron" OR "vertex geography")` -> `3` hits, all unrelated Fibonacci issues/PRs (`#37049`, `#15467`, `#15520`).
  - `repo:1337isnot1337/solved-conjectures (...)` -> `0` hits.
  - `repo:tomato414941/truth-mines (...)` -> `1` hit, unrelated PR `#730` (few-distance sets).
  - Exact issue phrases: `"Pirates and Treasure" "cubic"` (`2` FPs: `bobber-run/pull/1`, `exercism-solutions/pull/2018`), `"Pirates and Treasure" "3-connected"` (`0`), `"1208.2432"` (`0`), `"Fraser Stewart" "Pirates and Treasure"` (`0`), `"Pirates and Treasure" "Conjecture"` (`0`), `"Pirates and Treasure" "graph" "cubic"` (`1` FP: `exercism-solutions/pull/2018`), `"undirected tron" OR "partizan vertex geography"` (`0` issues, `0` repos). *(An initial unparenthesized `"Pirates and Treasure" "Conjecture 10"` query matched `10.6M` generic `#10` issues due to GitHub query parsing and was superseded by `"Pirates and Treasure" "Conjecture"` = `0`.)*
  - Repositories `"Pirates and Treasure" graph OR cubic OR "1208.2432"` -> `5` RPG/game FPs.
- **Zenodo (`HTTP 200` on `/api/records?q=...`):** `"1208.2432"` -> `0`; `"Pirates and Treasure"` -> `2` (`10409057` Stewart 2013 VoR; `10657417` ABBS 2017 VoR); `"partizan vertex geography"` -> `0`; `"undirected tron"` -> `0` (verified via bounded `curl --max-time 8` after initial `urllib` timeout).
- **HexagonMath (`HTTP 200`, `page.total` schema verified):** `"1208.2432"` -> `0`; `"Pirates and Treasure"` -> `0`; `"undirected tron"` -> `0`; `"vertex geography"` -> `1` (`2612.05176`, *Go with situational superko...*, unrelated).
- **Figshare (`HTTP 200`):** `"1208.2432"` -> `5` unrelated numeric FPs; `"Pirates and Treasure graph"` -> `0`; `"partizan vertex geography"` -> `0`.

## 4. Web Search Checks (`search_web`, 10 queries)

- *Games of No Chance 5* / SLMath (`"Scoring Play Combinatorial Games" "Games of No Chance 5" "Pirates and Treasure" ...`, `"slmath.org" "Scoring Play Combinatorial Games" "Fraser Stewart"`): references Stewart's chapter in GONC5 (MSRI/SLMath, CUP); `https://library.slmath.org/books/Book70/files/00001.pdf` returned `404` and `https://www.slmath.org/publications/book/29517` (`200` HTML) had no open Stewart/Pirates PDF link. No resolution reported.
- Synonym literature (`"undirected Tron" OR "weighted Tron" ...`, `"undirected partizan" "geography" ...`, DOIs for Fox–Geissler *DAM* 314 (2022) pp. 105–128, Hoske–Rollin–Ueckerdt–Walzer *DM* 338(12) (2015) pp. 2341–2347, Miltzow FUN 2012 pp. 293–304): confirmed exact venues; no cubic or 3-connected settlement of *Pirates and Treasure* / undirected partizan vertex geography / undirected Tron.
- Follow-ups (`Árendás|Blázsik|Bodor|Szabó 2018..2026`): only the 2017 *Integers* 17:G3 paper surfaced.
- *Trail Trap* (2024–2026, *DAM*) & Srinivas Arun (*Geography, Kotzig's Nim, and Variants*, MIT/TCS — free deletion on bipartite/acyclic graphs): distinct games/variants, no overlap with Conjecture 10.

## 5. Disclosed Residuals & Uncovered Sources

- **Semantic Scholar API:** `HTTP 429` on all 8 attempts (`ARXIV:1208.2432`, `ARXIV:1303.4275`, `ARXIV:2108.09367`, `ARXIV:1110.3211`, `ARXIV:1412.4100`, `DOI:10.1515/9783110298161.286`, `DOI:10.5281/zenodo.10409057`, `DOI:10.5281/zenodo.10657416`).
- **OpenAlex `filter=cites:` and `search=`:** Returned `HTTP 429` ("Insufficient budget") at `~05:34Z`, so fresh live `filter=cites:` expansion for Fox–Geissler (`2108.09367`), Miltzow (`1110.3211`), and Hoske et al. (`1412.4100`) could not be fetched via OpenAlex API in this run (single-work count checks on `W1887422229`, `W3013906916`, `W1919546796`, `W3120277083` all returned `HTTP 200` and confirmed counts unchanged from Gate 2's live `filter=cites:W1887422229` `2/2` sweep).
- **DBLP JSON API:** `HTTP -1` (connection/timeout errors on all 6 queries).
- **Paywalled / inaccessible full texts:** Stewart's *Games of No Chance 5* chapter (*"Scoring Play Combinatorial Games"*, full text not accessed; Gate 2 snippet notes Conjecture 10 restated verbatim); `W4310432412` (`10.1016/j.disc.2023.113570`) and `W4407601246` (`10.1007/978-3-031-82697-9_2`) metadata only (distinct games); Blázsik thesis `10.15476/elte.2019.110` PDF `404` (`OA c=0`).
- **Not queried:** Google Scholar (no API / anti-bot), CrossRef keyword search (`429` at Gate 2), OEIS (no integer sequence in statement), non-English venues / unpublished theses.
- **Note on `PROOF.md` polish:** Per `AUDIT.md` §5, two minor non-blocking editorial items (`n` used before definition at L4; clarifying L7 wording to "both halves separately") remain unaffected by novelty.
