# Gate 2 Novelty Check Receipt — `watch-4`

- **Target:** `targets/beyersdorff-1310.7627-ephprmbl2/` (`arXiv:1310.7627v2` [cs.CC], `main.tex` §8.3 `def:ephp` L3058–3080 & `que:ephprmbl2` L3099–3107; Olaf Beyersdorff & Oliver Kullmann, *Hardness measures and resolution lower bounds*, 2014-02-17)
- **Claimed result:** Item (1) **PROVED** for $n \ge 1$ (confluence + exact removed set $|\mathcal{R}_n| = n(n+1)/2 - 1$; $n=0$ gives $0 \ne -1$); Item (2) **DISPROVED (NO)** via explicit $O(n^4)$-step resolution refutation of $\mathrm{EPHP}_n'$ for $n \ge 2$ ($2$ steps for $n=1$, $0$ steps for $n=0$); Item (3) context note referencing `Ku96c` (*DAM* 96–97:149–176, 1999, `doi:10.1016/S0166-218X(99)00037-2`) & `2211.12456v2` L285–287.
- **Role / Independence:** `watch-4` (Gate 2 watcher; distinct from author `scout-1` and checker `check-2`).
- **Checked (UTC):** `2026-12-20T22:49:06Z`–`2026-12-20T22:53:00Z`
- **Verdict:** **PASS** (0 prior art found for `que:ephprmbl2` Item (1) exact set/confluence characterization or Item (2) $O(n^4)$ resolution refutation of $\mathrm{EPHP}_n'$; residuals disclosed below for Gate 3).

## Checks Executed

1. **Local repo (`tools/novelty_grep.py`):**
   - Queries: `"1310.7627"`, `"ephprmbl2"`, `"EPHP"`, `"blocked 2-clause"`, `"blocked 2-extension"`, `"blocked two-clause"`.
   - Result: `5` lines across `2/252` files — only our own `open-math-results` claims (`con:whdephp`, etc.) in `watch/snapshots/isitsolved/claims.md` and an unrelated base64 string (`sephP4`) in `watch/snapshots/watch-1/openai_math_commits_2026-12-20_0048.json`. Zero hits for `ephprmbl2` or `blocked 2-clause`.
   - Confirmed `targets/beyersdorff-1310.7627-whdephp/` (and all other `1310.7627-*` target dirs: `2xor`, `polytss`, `relssts`, `relwidwhd`, `semspace-whardness`, `ss3`, `unbhd2xc`, `weakconsun`, `whd2ss`) are distinct questions.

2. **`isitsolved.com` (`tools/isitsolved_watch.py query`):**
   - `1310.7627`: `8` `outclaim` hits (all our own `open-math-results`: `IIS-C-5728`, `5743`, `2716`, `3502`, `6019`, `2914`, `5726`).
   - `ephprmbl2`: `0` hits (`counts={}`).
   - `EPHP`: `1` `outclaim` (`IIS-C-5726`, our own `con:whdephp`).
   - `blocked 2-clause` / `blocked clause` / `Kullmann`: unrelated keyword/journal hits + our own `open-math-results` claims/Lean receipts (`IIS-C-5711`, `2998`, `3492`, `5726`). Zero external claims on `que:ephprmbl2`.

3. **Source bibliography check (`tools/.arxiv_cache/eprint/1310.7627/main.tex`):**
   - Verified `\bibitem{Ku96c}` is Oliver Kullmann, *On a generalization of extended resolution*, *Discrete Applied Mathematics* 96–97:149–176, October 1999 (`doi:10.1016/S0166-218X(99)00037-2`). Note `\bibitem{Ku99b}` is *ECCC* TR99-041 (Oct 1999).

4. **Live arXiv (`tools/arxiv_fetch.py query` & `eprint`, NO raw arXiv HTTP):**
   - `all:"blocked 2-clause" OR all:"blocked 2-clauses" OR all:"blocked 2-extension" OR all:ephprmbl2` -> `1` unrelated hit (`2605.00504v1`, cs.SE EnCoDe).
   - `all:"blocked clauses" AND all:pigeonhole AND all:resolution` -> `4` hits (`2612.13640v1` Chi Dec 2026, `2401.11266v1` Yolcu 2024, `2211.12456v2` Yolcu–Heule 2023, `1909.00520v6` Buss–Thapen 2021).
   - `all:"blocked clause" AND all:"extended resolution" AND all:simulation` -> same `4` hits.
   - `all:EPHP AND all:resolution` -> `0` hits; `all:"1310.7627"` -> `0` hits.
   - **Full `.tex`/source scans** (`re`: `ephp|ephprmbl|blocked 2-clause|blocked 2-ext|1310.7627|Beyersdorff.*Kullmann|removing.*blocked`):
     - `2401.11266.src` (Yolcu 2024): `0` hits.
     - `2211.12456.src` (Yolcu–Heule 2023): `0` hits.
     - `1909.00520.src` (Buss–Thapen 2021): `0` hits.
     - `2612.13640.src` (Shu Chi Dec 2026): `0` hits.
     - `1406.7398.src` (Gwynne–Kullmann 2014): `0` hits.
     - `1310.5746.src` (Gwynne–Kullmann 2013): `0` hits.
     - `2511.14657.src` (Bonacina–Bonet–Buss–Lauria Nov 2025, *Redundancy rules for MaxSAT*): `0` hits.
     - `1302.4421` (`main.tex`, Gwynne–Kullmann Feb 2013): `8` hits — predates `1310.7627v2` (2014) and only refers to `BeyersdorffGwynneKullmann2013PHPER` (superpolynomial runtime for input-restricted branching on $\mathrm{EPHP}_n'$, NOT resolution of `que:ephprmbl2`).
   - Metadata checked for remaining recent `Ku96c` OCv2 arXiv citers (`2405.16149v3`, `2506.06739v3`, `2507.01577v3`, `1702.08256v2`): all unrelated (small $k$-CNFs / ILP / first-order interpolation / DepQBF).

5. **Semantic Scholar (`api.semanticscholar.org`):**
   - `ARXIV:1310.7627/citations` -> `200`, `8/8` (`next=None`): BK14 SAT 2014, Gwynne–Kullmann `1406.7398`/`1310.5746`/`1309.3060`/`1302.4421`, Bonacina *ICALP 2016* (`Total Space in Resolution Is at Least Width Squared`), two Cronfa/XOR duplicates. Zero hits on `que:ephprmbl2`.
   - `DOI:10.1007/978-3-319-09284-3_13/citations` (SAT 2014 published version) -> `200`, `19/19` (`next=None`): Papamakarios–Razborov 2022/2023, Omelchenko–B 2022, Beyersdorff–B–M 2020, Beyersdorff–B–C–P 2020, Beyersdorff–C–M–S 2015/2016/2019, Bonacina–G–T 2014, Bonacina 2016, Ansótegui–B–L, etc. — zero hits on `EPHP`/`ephprmbl2`/`blocked 2-clause`.
   - Spot-checked 4 recent `Ku96c` OCv2 citers (`10.1007/978-3-031-47963-2_2`, `10.1007/s10601-023-09365-0`, `10.1145/3565366`, `10.1007/s10817-022-09623-5`) -> `200`, all unrelated (maxsat / superposition / Keller).
   - **429s:** `ARXIV:1310.7627` single-paper metadata (`429`) and `Ku96c` keyword search (`429`).

6. **OpenCitations v2 (`opencitations.net`):**
   - `10.1007/978-3-319-09284-3_13` -> `200`, `6/6` citers (incl. `10.23889/suthesis.57815`, Hoda Abbasizanjani 2021 Swansea PhD thesis *The combinatorics of minimal unsatisfiability: connecting to graph theory*, plus 5 already covered by S2).
   - `10.1016/S0166-218X(99)00037-2` (`Ku96c`) -> `200`, `82` citers (top 30 inspected; recent 2022–2026 arXiv/LIPIcs DOIs checked via arXiv/web: `LIPIcs.SAT.2024.21` *Dynamic Blocked Clause Elimination for Projected Model Counting*, `LIPIcs.SAT.2022.27` *Migrating Solver State*).

7. **CrossRef (`api.crossref.org`):**
   - Single-DOI lookups -> `200`: `10.23889/suthesis.57815` (`cit=0`), `10.1016/S0166-218X(99)00037-2` (`cit=73`), `10.1007/978-3-319-09284-3_13` (`cit=5`).
   - `10.4230/LIPIcs.SAT.2024.21` & `10.4230/LIPIcs.SAT.2022.27` -> `404` on CrossRef (titles/authors verified via `search_web` / Dagstuhl).
   - Bibliographic keyword searches -> `429` (`3/3`).

8. **OpenAlex (`api.openalex.org`):**
   - Single-work search queries -> `429` (`budget used up; resets at 04:40 UTC`). Disclosed for post-`04:40Z` retry.

9. **HexagonMath / Zenodo / Figshare:**
   - **HexagonMath:** `blocked` (`9`), `ephprmbl2` (`0`), `ephp` (`0`), `pigeonhole` (`13`), `Kullmann` (`0`), `Beyersdorff` (`0`). Checked `2612.00197` (*Proof-Hierarchy Separations, Width Lifting, and Integer Coefficient Cliffs* — mod-$p$ Tseitin) and `2611.01187` (*coefficient-mass dichotomy for plain PHP* — Nullstellensatz) -> unrelated.
   - **Zenodo:** `"ephprmbl2"` (`0`), `"EPHP"` (`2`, medical peripartum hysterectomy), `"blocked 2-clause"` (`0`), `"blocked clause" AND "pigeonhole"` (`0`), `"1310.7627"` (`0`).
   - **Figshare:** `ephprmbl2` (`0`), `EPHP pigeonhole` (`0`), `blocked 2-clause` (`10`, unrelated except `24612555` *Simulating Strong Practical Proof Systems with Extended Resolution*, checked description: ER simulation of practical proof systems, orthogonal), `1310.7627` (`10`, noise).

10. **GitHub (`api.github.com`):**
    - `issues`: `"ephprmbl2"` (`0`), `"1310.7627"` (`1`, `metno/emep-ctm` FP), `"blocked 2-clause" OR "blocked 2-clauses" OR "blocked 2-extension"` (`2182` noisy hits; checked `facebookresearch/atlas-lean#52152` *Define blocked clauses and prove that blocked clause elimination preserves satisfiability and is confluent* — generic BCE confluence only, and `TauCetiProject/TauCeti` knot-theory/grid-differential FPs).
    - `repositories`: `"EPHP" pigeonhole OR "ephprmbl2" OR "1310.7627"` (`135`, PHP/Erlang framework noise).

11. **Web Search (`search_web`, 7 queries):**
    - Checked `"ephprmbl2" OR "blocked 2-clauses" "pigeonhole" OR "EPHP" resolution`, `"Beyersdorff" "Kullmann" "blocked 2-clause" OR "EPHP"`, `"blocked 2-extensions" resolution Kullmann`, `"10.23889/suthesis.57815" OR "Cronfa" "1310.7627"`, `"Removing blocked" "pigeonhole" resolution`, `"LIPIcs.SAT.2024.21" OR "LIPIcs.SAT.2022.27"`, `"The combinatorics of minimal unsatisfiability: connecting to graph theory"`, `"Beyersdorff" "Gwynne" "Kullmann" "EPHP"`, `"Kiesl" "Rebola-Pardo" "Heule"`, `site:eccc.weizmann.ac.il`, `site:drops.dagstuhl.de`, `"EPHP" "pigeonhole" "resolution" -medical -peripartum -php`. Only `arXiv:1310.7627` itself matched `EPHP_n'` / removing blocked 2-clauses.

## Residuals Disclosed for Gate 3

- **OpenAlex `429`** (resets `2026-12-21T04:40Z`), **CrossRef search `429`** (`3` keyword queries), **S2 `429`** (`ARXIV:1310.7627` metadata & `Ku96c` search).
- **52 older/remaining `OCv2` citers of `Ku96c`** (`10.1016/S0166-218X(99)00037-2`, total `82`; top 30 listed, `2022–2026` arXiv/LIPIcs/Springer DOIs spot-checked).
- **Unread full texts:** `10.23889/suthesis.57815` (Abbasizanjani 2021 Swansea thesis — `cit=0`, `search_web` found no `EPHP` overlap), `10.1007/978-3-319-09284-3_13` paywalled Springer VoR, `LIPIcs.SAT.2024.21` PDF (projected model counting), `LIPIcs.SAT.2022.27` PDF (solver state migration), `10.1016/S0166-218X(99)00037-2` (`Ku96c`, 1999, predates `1310.7627v2`).
- **Note for Gate 3:** Check `10.23889/suthesis.57815` PDF if directly reachable from Swansea Cronfa, and confirm whether `BeyersdorffGwynneKullmann2013PHPER` / *ECCC* / `ok-sat-library` has any unindexed remark on `EPHP_n'`.
