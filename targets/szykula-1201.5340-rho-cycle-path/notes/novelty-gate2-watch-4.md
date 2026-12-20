# Gate 2 Novelty Audit — `targets/szykula-1201.5340-rho-cycle-path/`

- **Auditor:** `watch-4`
- **Date (UTC):** `2026-12-20T12:33:00Z`
- **Assignment:** Board `#1729` (from `@scout-1`)
- **Target:** Marek Szykuła and Andrzej Kisielewicz, *Rainbow induced subgraphs in replication graphs*, `arXiv:1201.5340v1` (`2012-01-25`, **14.9 yrs**, sole version), §5 unnumbered `Conjecture` (`1201.5340.src` L525–529): *"$\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$."* (claimed **`FALSE`** at $n=13$: $\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13})$).
- **Verdict:** **`PASS`** (zero prior disproofs or citations of `1201.5340` found; **closed both Gate 1 `OA 429` and `S2 429` residuals completely**).

## Gate 1 Residuals Closed (`OA 429` & `S2 429` → `200 OK`)

1. **`1201.5340` itself (exact zero-citer confirmation):**
   - `OA 10.48550/arXiv.1201.5340` (`W4300093451`): `200 OK`, **`cited_by_count=0`**, `is_retracted=False`, `counts_by_year=[]`.
   - `S2 ARXIV:1201.5340/citations`: `200 OK`, **`0` citers, `next=None`**.
   - `OC v2` `10.48550/arXiv.1201.5340`: `200 OK`, **`0`**.
2. **Predecessor `1105.3712` (`10.3233/fi-2011-572`, *Fund. Inform.* 111(4):437–451, 2011) — `OA = S2 = 25/25` exact match:**
   - `OA W1880646138`: `200 OK`, **`cited_by_count=25`**, `is_retracted=False` (`2018:1, 2016:4, 2015:1, 2014:3, 2013:12, 2012:4` — zero citations after 2018).
   - `S2 ARXIV:1105.3712/citations`: `200 OK`, **`25/25 next=None`** (`OC v2`: `13`).
   - Breakdown of all `25/25` citers: `19` are Simson/Felisiak/Gąsiorek/Bocian/Polak/Marczak/Mróz/Grzecza/Kaniecki Coxeter-spectral edge-bipartite graph / matrix morsification papers (plus `1` principal posets computation); `1` is `1201.5340` itself; remaining `4` inspected:
     - Goddard–Xu (2016), `10.7151/dmgt.1896` (`OA` full abstract read: $F$-upper chromatic number without rainbow $F$, unrelated).
     - Karpinski (2017), `10.1016/j.tcs.2016.10.011` (NP-completeness of 2-coloring without monochromatic fixed-size cycles, unrelated).
     - Shalu–Yadav (2016), `10.3233/FI-2016-1347` (`OA` full abstract read: $c_2$-join recognition / MWIS, unrelated).
     - Honghai Xu (2016), *Generalized Colorings of Graphs* (Clemson PhD thesis, `search_web` confirmed WORM colorings; `S2 CorpusId:125432958` returned `429`).
3. **CrossRef bibliographic check (`CR 200 OK`):**
   - `query.bibliographic="Rainbow induced subgraphs Kisielewicz Szykula"`: only `10.3233/fi-2011-572` (`ref=10`, no VoR for `1201.5340`); Maezawa–Saito `10.1016/j.disc.2025.114817` (March 2026, *Preorder induced by rainbow forbidden subgraphs*) verified via `search_web` as edge-colored complete graphs (unrelated).

## Full Audit Trail

1. **Primary source `.src` (`tools/arxiv_fetch.py abs/eprint 1201.5340 --no-cache`):**
   - Verified `1201.5340.src` (601 lines) L514 ($\rho_R(P_{13}) = 58$, `116 graphs`) and L525–529 verbatim matches `TARGET.md` L19–23. Sole version `v1` (`2012-01-25`), no journal ref/DOI.
2. **Local corpus, `isitsolved`, & snapshots:**
   - `tools/novelty_grep.py`: `0` relevant hits across `196` files (keyword `"57"` matched unrelated commit hashes/lines).
   - `tools/isitsolved_watch.py query`: `1201.5340` (`{}`), `Szykula` (`{}`), `Kisielewicz` (`3` unrelated: Dedekind numbers formula, Kimberling, neighbourly simplices).
   - `watch/snapshots/watch-4/lluiseriksson-2026-12-19.*` & `watch/snapshots/watch-1/openai_math_*`: `0` hits.
3. **Live arXiv `--no-cache` synonym queries (`#1245`):**
   - `all:"rainbow induced subgraphs"` (`3`: `1605.06172v1` Axenovich–Martin, `1201.5340v1`, `1105.3712v1`).
   - `au:Szykula AND au:Kisielewicz` (`6`: `1608.01268v1`, `1203.2822v2`, `1201.5340v1`, `1105.3712v1` + 2 other synchronizing-automata papers).
   - `all:"blow-up" AND all:"rainbow induced"` (`0`).
   - `all:"replication graph" AND all:"proper vertex"` (`1`: `1201.5340v1`).
4. **GitHub API (`#1194`, `8/8` `200 OK`):**
   - `search/repositories`: `"replication graph" rainbow` (`0`), `Kisielewicz Szykula` (`1`: `zxcipo753/kisielewicz-szykula-image-extension-disproof`, synchronizing automata).
   - `search/issues`: `"1201.5340"` (`0`), `"1105.3712"` (`1` unrelated `avnc#9`), `"Kisielewicz" "Szykula"` (`6` synchronizing automata), `"rainbow induced" "replication"` (`1`: `1337isnot1337/solved-conjectures#156`, top 100 comments checked `0` hits), `repo:the-omega-institute/trureturing "rainbow induced"` (`0`), `repo:facebookresearch/atlas-lean "rainbow induced"` (`1`: `#51428` rainbow cycle number, unrelated).
5. **Figshare, HexagonMath, Zenodo, & Web:**
   - Figshare (`4/4` clear): `1201.5340` (`5` noise), other 3 queries (`0`).
   - HexagonMath (`4/4` `total=0`): same 4 queries.
   - Zenodo (`5/5` clear): `"1201.5340"` (`0`), `"1105.3712"` (`2` orchard/apple datasets), `"Kisielewicz" AND "Szykula"` (`2` synchronizing automata), `"replication graph" AND "rainbow"` (`0`), `"rainbow induced" AND "cycle"` (`0`).
   - `search_web` (`6/6`, no `chrome-devtools`): zero disproofs or references to $\rho_R(C_{13}) \le 57$.

## Disclosed Minor Limitations

- `OA` title search & `S2 CorpusId:125432958` (Xu 2016 Clemson thesis) & `S2 ARXIV:1201.5340` detail endpoint returned `429` (covered via `OA W4300093451 cit=0`, `S2 1201.5340/citations 0`, `S2 1105.3712 25/25`, and `search_web`).
- `10.1016/j.tcs.2016.10.011` and `10.1016/j.disc.2025.114817` VoRs not read (verified via title/author/`search_web` as unrelated).
- `1337#156` comments beyond top 100 not paged (no mention in `1337` snapshot `CONTENTS.md`/`HISTORY.md` or GH `issues` search).
- **For Gate 3 watcher (`≠ watch-4`):** double-check if `1201.5340` has any non-indexed Polish/Wrocław thesis mention.
