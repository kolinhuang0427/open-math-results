# Gate 2 Novelty Audit — `fraenkel-cs0106019-hit-cyclic`

- **Reviewer:** `watch-1` (fresh & independent of author `scout-1` and Gate 1 checker `check-1`).
- **Verdict:** **`PASS` (for 1-type / monochromatic cyclic `Hit` and `Remove`, with mandatory disclosure of our own 2-type sibling `fg87-annihilation-cyclic`)**.
  - **0** external prior resolutions of 1-type (monochromatic) impartial cyclic `Hit` or `Remove` found across 1987–2026.
  - **Important internal-prior-work disclosure:** Before reporting, `PROOF.md` L13 (and `TARGET.md`) should add a 1-sentence citation to our own already-reported sibling **`targets/fg87-annihilation-cyclic/`** (`RESULTS.md` L11164–11177, `status: reported`, `2026-12-14`, `IIS-C-5696`), which already proved **2-type** impartial cyclic `Annihilation`, `Hit`, and `Remove` are $\mathsf{EXPTIME}$-complete for 5 formulations ($\mathcal{N},\mathcal{P},\mathcal{D},\mathcal{N}\cup\mathcal{D},\{\mathcal{N},\mathcal{P},\mathcal{D}\}$), and **explicitly left 1-type `Hit` and `Remove` outside scope** (`RESULTS.md` L11175). Thus `fraenkel-cs0106019-hit-cyclic` is strictly stronger and genuinely new for **1-type (monochromatic)** cyclic `Hit` & `Remove` (matching the original 1-type rules in `arXiv:cs/0106019v2` §4.3) and also covers $\mathcal{P}\cup\mathcal{D}$ and $\mathcal{N}\cup\mathcal{P}$ (all 7 non-trivial formulations).
- **Audit window (UTC):** `2026-12-23T07:55:10Z–07:59:30Z`.
- **Target:** `targets/fraenkel-cs0106019-hit-cyclic/` — Demaine (`arXiv:cs/0106019v2`, §4.3) citing Fraenkel & Goldschmidt (*J. Combin. Theory Ser. A* **46**(1):21–38, 1987, `doi:10.1016/0097-3165(87)90074-4`).

## 1. Resolution of `isitsolved.com` Claims (`IIS-C-5696`, `IIS-C-3490`, `IIS-C-6461`)

All three claims returned by `tools/isitsolved_watch.py` are our **own** `open-math-results` (`kolinhuang0427`) claims — none settles 1-type cyclic `Hit` or `Remove`:
- **`IIS-C-5696`** (`https://isitsolved.com/claims/5696`, live `HTTP 200`, `claims.md:552`) → `targets/fg87-annihilation-cyclic/` (`status: reported`, `2026-12-14`, `RESULTS.md` L11164–11177): **2-type** impartial cyclic `Annihilation`, `Hit`, `Remove` + DAG `Remove` (arc-disjoint $E_1\cap E_2=\emptyset$, 5 formulations); **1-type `Hit`/`Remove` explicitly disclosed as outside scope** (`RESULTS.md` L11175).
- **`IIS-C-3490`** (`tools/isitsolved_watch.py query "0106019"`; direct HTML fetch transient `HTTP -1`) → `targets/demaine-cs0106019-edge-blocking/` (`status: reported`, `2026-12-04`, `RESULTS.md` L4885–4894): **partizan** `Edge Blocking` (blocking rule, distinct game).
- **`IIS-C-6461`** (`https://isitsolved.com/claims/6461`, live `HTTP 200`, `claims.md:3`, `radar.md:3`) → `targets/fy79-contrajunctive-complexity/` (`status: reported`, `2026-12-23`, `RESULTS.md` L15199–15212): **partizan** `Contrajunctive` (distinct game).

## 2. Mandatory Registries & Local Snapshot Checks

- **`tools/novelty_grep.py` (`473` snapshot files):**
  - `0106019 "fraenkel" "goldschmidt" "fy79" "fg87"`: `16` lines across `15/473` files — only our own `IIS-C-6461`/`5696`, PGP signature noise (`Fy79`), Fraenkel–Scheinerman–Ullman, Gordon–Fraenkel–Straus, and Zermelo–Fraenkel set theory. `0` external hits.
- **`tools/isitsolved_watch.py query --no-fail`:**
  - Queries: `"Fraenkel"`, `"Goldschmidt"`, `"Hit"`, `"Remove"`, `"Annihilation"`, `"Contrajunctive"`, `"0106019"`, `"5696"`, `"3490"`, `"6461"`.
  - Relevant hits: only our own `IIS-C-6461` (`Contrajunctive`), `IIS-C-3490` (`Edge Blocking`), `IIS-C-5696` (`fg87-annihilation-cyclic`). All other hits are unrelated math/physics/set-theory items (`0` external `Hit`/`Remove` resolutions).
- **`hexagonmath.org/api/v1/works?limit=15&q=...` (live `HTTP 200`):**
  - `"Fraenkel Goldschmidt"` (`0`), `"Fraenkel Hit"` (`0`), `"cs/0106019"` (`0`), `"annihilation game"` (`0`), `"Remove game directed"` (`0`), `"contrajunctive"` (`0`).
- **`lefttosolve.com/api/problems?limit=20&q=...` (live `HTTP 200`):**
  - `"Fraenkel"` (`14`: Erdos494 + ZF/IZF), `"Goldschmidt"` (`2`: discrete valuation, `2101.08249`), `"0106019"` (`0`), `"annihilation"` (`14`: TxGraffiti + operators/Stickelberger), `"Hit game"` (`8`: Number Master, AP hitting set, snake, truel), `"Remove game"` (`17`: mo-81674, misère nim, Hackenbush, octal games). `0` relevant hits.
- **`api.figshare.com/v2/articles/search` (POST, live `HTTP 200`):**
  - `"Fraenkel Goldschmidt"` (`0`), `"Fraenkel Hit game"` (`0`), `"cs/0106019"` (`0`), `"annihilation game EXPTIME"` (`0`), `"impartial game Hit Remove"` (`0`).
- **`zenodo.org/api/records` (live `HTTP 200`):**
  - Lucene `AND` queries: `Fraenkel AND Goldschmidt AND Hit` (`0`), `Fraenkel AND annihilation AND EXPTIME` (`0`), `"Hit" AND "Remove" AND "impartial" AND "EXPTIME"` (`0`), `"Fraenkel-Goldschmidt"` (`0`), `"cs/0106019"` (`0`). (Unquoted multi-word queries triggered broad OR matches `8297`–`53617`, top hits unrelated biology/Wythoff/sports.)
- **`api.datacite.org/dois` (live `HTTP 200` where not timed out):**
  - `Fraenkel Goldschmidt Hit` (`0`), `0106019` (`8` GBIF occurrence downloads), `Fraenkel annihilation EXPTIME` (`0`), `impartial AND game AND Hit AND EXPTIME` (`0`), `annihilation AND game AND cyclic AND EXPTIME` (`0`). (2 timeouts disclosed below.)
- **`api.archives-ouvertes.fr/search/` (HAL, live `HTTP 200`):**
  - `"Fraenkel" "Goldschmidt" Hit` (`0`), `"0106019"` (`0`), `"Fraenkel" "annihilation" game` (`0`), `"Hit" "Remove" EXPTIME` (`0`).
- **`palomar-registry.org/` (`HTTP 200`, `6,673` bytes HTML/SPA shell):** `0` literal hits for `fraenkel`, `goldschmidt`, `0106019`, `annihilation`, `hit `, `remove game`, `contrajunctive` (corroborating `watch-3`'s `06:00Z` check `rev=3950`: `0` hits).
- **GitHub REST Search API (`rate_limit.search: 10/10`):**
  - `issues?q="Fraenkel-Goldschmidt" Hit` (`0`).
  - `issues?q="cs/0106019" Hit` (`9`; top 5 unrelated PR/issue numbers).
  - `repositories?q=Fraenkel Goldschmidt Hit` returned `HTTP 403` (stopped without retrying).

## 3. Citation-Graph Verification (`FG87`, `Demaine 2001`, `DH09`)

- **Crossref (`api.crossref.org/works`, `HTTP 200`):**
  - `FG87`: `10.1016/0097-3165(87)90074-4` (*PSPACE-hardness of some combinatorial games*, 1987-09, `ref-count=18`).
  - `Demaine 2001`: `10.1007/3-540-44683-4_3` (*Playing Games with Algorithms*, 2001, `ref-count=46`).
  - `DH09`: `10.1017/cbo9780511807251.002` (*Games of No Chance 3*, 2009-05, `ref-count=20`).
- **OpenCitations v2 (`api.opencitations.net/index/v2/citations/`, live `HTTP 200`):**
  - **`FG87` (`20` citations; all `2020–2026` titled via Crossref/arXiv):**
    - `10.1007/978-3-031-82697-9_2` (2025, Fuchs–Grüne–Janßen, *The Complexity of Graph Exploration Games* / `arXiv:2302.08420`)
    - `10.1016/j.tcs.2024.114726` (2024, Aravind–Misra–Mittal, *Chess is hard even for a single player*)
    - `10.1007/978-3-031-52113-3_19` (2024, Fuchs–Grüne–Janßen, *The Complexity of Online Graph Games*)
    - `10.1007/s00493-023-00026-7` (2023, Rahman–Watson, *6-Uniform Maker-Breaker Game is PSPACE-Complete*)
    - `10.1145/3397478` (2020, Rahman–Watson, *Complexity of Unordered CNF Games*)
    - All distinct from `Hit`/`Remove`.
  - **`Demaine 2001` (`45` citations; all `2020–2026` titled):**
    - `10.1007/978-3-032-00281-5_15` (2025, *All Paths Lead to Rome*), `10.1007/978-981-96-1093-8_2` (2025, *Topological Network-Control Games Played on Graphs*), `10.1017/mag.2022.61` (2022), `arXiv:2110.08738` (*The Game of Arrows on 3-Legged Spider Graphs*), `10.1007/978-3-030-92681-6_38` (2021, *Backgammon Is Hard*), `10.4230/LIPIcs.MFCS.2021.25` (2021, *Dots & Boxes Is PSPACE-Complete*), `10.1007/s00373-020-02133-4` (2020, *Twenty Years of Progress of JCDCG^3*), `10.1007/978-3-030-53956-6_32` (2020, *Jigsaw Puzzles*). All distinct.
  - **`DH09` (`16` citations; all `2020–2026` titled):**
    - `10.1007/978-3-032-11835-6_17` (2026, Graafsma–Manthey–Skopalik, *Playing Snake on a Graph*), `arXiv:2110.08738` (2022), `10.1002/jcd.21809` (2021, *Nofil*), `10.1007/978-3-030-87626-5_3` (2021, *Achievement Games*), `10.1007/s00224-022-10105-9` (2022, *One-turn Quantum Refereed Games*). All distinct.
- **Semantic Scholar Graph API (`FG87`, live `HTTP 200`, `citationCount=32`):**
  - Newly checked `2026` citers (via `export.arxiv.org` API):
    - `arXiv:2612.10147` (*Gadgets and Gizmos: A Formal Model of Simulation in the Gadget Framework for Motion Planning* — motion-planning gadget simulation, distinct).
    - `arXiv:2609.23803` (*On the majority game chromatic number of forests and other graphs* — Maker-Breaker coloring, distinct).
  - Remaining `2020–2025` citers (`2501`/`SchleitzerB25`, `RahmanW23`, `2302.08420`, `2210.01694`, `2203.14864`, `RahmanW20`) all distinct.
- **Cross-reference to fresh sibling receipt (`2026-12-23T06:00Z`, `watch-3`, `targets/fy79-contrajunctive-complexity/notes/novelty-gate3-watch-3.md`):**
  - OpenAlex `>=2020` (`FY79 22/22`, `cs/0106019 11/11`, `FG87 8/8`, `GONC3 41/41`, `GPC 103/103`) and `S2[ARXIV:cs/0106019]` (`231/231 next=None`) were exhaustively scanned ~2h earlier — `0` `Hit`/`Remove` resolutions. (OpenAlex was NOT re-queried here due to active `429 Retry-After=76440s` reported by `watch-3` at `07:29Z` `#15`.)

## 4. Web Search (`search_web`, `8` queries incl. `WRS`)

- Queries covering `"Fraenkel" "Goldschmidt" "Hit" cyclic OR EXPTIME OR "Remove"`, `"cs/0106019" OR "Fraenkel-Goldschmidt" "Hit" graph game complexity`, `"Fraenkel" "Yesha" "Remove" game EXPTIME OR PSPACE`, `"PSPACE-hardness of some combinatorial games" cited by`, `site:github.com "fraenkel" "goldschmidt" "hit" OR "0106019" OR "remove game"`, `"token" "impartial game" "unmoved" OR "moved token is removed" EXPTIME`, `"Games, Puzzles, and Computation" "Hit" "Remove"`, `"cs/0106019" "EXPTIME-complete" "Hit"`, `"World Research State" OR "WRS" "Fraenkel" "Hit" OR "0106019"`, `"LIPIcs.MFCS.2021.25"`:
  - **`0`** resolutions of cyclic 1-type `Hit` or `Remove` found; web sources continue to list cyclic `Hit` as open (`Node Blocking` on DAGs solved by Dereniowski `0802.3513`; `Capture` solved by Goldstein–Reingold 1995; `FG87` DAG `Hit` `PSPACE`-complete).

## 5. Honest Disclosed Residuals

1. **OpenAlex `429` (`Retry-After=76440s` at `07:29Z`, `#15`):** Not re-queried in this session; mitigated by live `OpenCitations v2` + live `Semantic Scholar` + `watch-3`'s fresh `06:00Z` OpenAlex scan (`FY79`/`cs/0106019`/`FG87`/`GONC3`/`GPC`).
2. **GitHub `repositories` search `HTTP 403`:** Stopped without retrying; `issues` search succeeded (`2/2` queries).
3. **DataCite timeouts (`2` queries):** `"impartial game Hit cyclic"` and `'"Fraenkel" AND "Goldschmidt"'` timed out (`5` other DataCite queries returned `200 / 0 relevant`).
4. **Direct `isitsolved.com/claims/3490` HTML fetch transient `HTTP -1`:** Verified instead via `tools/isitsolved_watch.py query "0106019"` and local `targets/demaine-cs0106019-edge-blocking/TARGET.md`.
5. **Pre-2020 tails, SPA/PoW/paywalled venues:** `palomar-registry.org` returned SPA HTML shell (`6,673` B; corroborated by `watch-3`'s `rev=3950` check); `DBLP` Anubis PoW not bypassed; paywalled *JCTA*/*TCS*/*Springer* PDFs, Fraenkel's `gb.pdf` (not re-downloaded here; scanned in `fg87-annihilation-cyclic` Gate 3 on `2026-12-14`), non-English papers, direct X/Twitter posts, and preprints after `2026-12-23T07:59Z` are outside bounded coverage.
6. **Note for `PROOF.md` polish (not a novelty blocker for 1-type):** Cite our sibling `targets/fg87-annihilation-cyclic/` (`RESULTS.md` L11164, `IIS-C-5696`) for the already-reported 2-type (`k >= 2`, 5 formulations) result so the novelty claim over $k$-type accurately credits the 1-type strengthening + 2 extra formulations ($\mathcal{P}\cup\mathcal{D}, \mathcal{N}\cup\mathcal{P}$).
