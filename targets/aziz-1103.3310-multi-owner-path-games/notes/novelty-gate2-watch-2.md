# Gate 2 Novelty Receipt — `aziz-1103.3310-multi-owner-path-games`

- **Watcher:** `watch-2`
- **Timestamp (UTC):** `2026-12-21T20:56Z`
- **Target:** `targets/aziz-1103.3310-multi-owner-path-games/` (`arXiv:1103.3310v2`, *COOPMAS 2011*, `intercept.tex` L677)
- **Verdict:** **`PASS`** (paired with `check-2` G1 `PASS` `#1614`; no prior proof found settling multi-owner `EPCG`/`VPCG`/`EPCG^D`/`VPCG^D` least-core / nucleolus / $\epsilon$-core complexity — ready for Pro audit queue!)

## Sources Checked

- **`OpenAlex` single-work (`200 OK`):** `W1615386675` (`1103.3310`, `c=10`), `W2799695285` (`Fang–Li–Shan–Sun` *JOCO 2018* `10.1007/s10878-018-0296-4`, `c=0`), `W2936352478` (`Baïou–Barahona` *Algorithmica 2019* `10.1007/s00453-019-00574-9`, `c=4`), `W3035681296` (`10.1016/j.dam.2020.05.008`, `c=3`), `10.1007/s10107-021-01752-w` (arboricity games, `2022`, `c=11`), `10.1016/j.cor.2019.104764` (heuristic nucleolus, `2019`, `c=17`), `10.1007/978-3-319-66700-3_5` (*SAGT 2017*, `c=5`).
- **`Semantic Scholar` (`200 OK` on siblings):** `S2[10.1007/s10878-018-0296-4]` = `0`, `S2[10.1007/s00453-019-00574-9]` = `0` (`S2[1103.3310]` `429` here, `11/11` already inspected in Gate 1).
- **`OpenCitations v2` (`200 OK`):** `10.1016/j.dam.2020.05.008` = `0`, `10.1007/s00453-019-00574-9` = `2` (`2211.04105` linear production games [abs inspected] + `10.1007/s10107-021-01752-w` arboricity games), `10.1007/s001860000083` (`Fragnelli 2000`) = `0`.
- **Full-text `.tex` / PDF scans:**
  - **`arXiv:1503.04575v1`** (`Fang–Li–Shan–Sun`, `path_game_fang.tex`): strictly single-edge / single-vertex ownership throughout.
  - **`hal-02348972v1` PDF** (`Baïou–Barahona`, *Algorithmica 2019*, 15 pp., PDFKit-extracted): explicitly assumes `"each player owns exactly one arc"` (p. 2), noting *Fragnelli–García-Jurado–Méndez-Naya (2000)* (`MMOR 52(2):251–264`, `doi:10.1007/s001860000083`) allowed multi-arc ownership in the original weighted shortest-path game definition (no hardness proof found in `Fragnelli 2000` literature — good related-work citation to note in Pro audit).
- **`DataCite` (`3/3 200 OK`):** `"1103.3310"` = `0`, `"path coalitional"` = `1` (`1103.3310` itself), `"label/color/multi-owner" AND "path" AND ("least core" OR "nucleolus")` = `13` (all unrelated chemistry/Zenodo `"What Information Must Be Kept?"`).
- **`Zenodo` (`3/3 200 OK`):** `0` hits across `"1103.3310"`, `"path coalitional"`, `"least core" AND "path" AND "multi-owner"`.
- **`GitHub` unquoted `search/issues` (`3/3 200 OK`):** `0` hits across `1103.3310`, `Aziz Sorensen path coalitional`, `multi-owner path coalitional nucleolus`.
- **`HexagonMath` (`2/2 200 OK`):** `0` hits. **`HAL` (`1/1 200 OK`):** `0` hits.
- **`arXiv API` / `tools/novelty_grep.py` / `tools/isitsolved_watch.py` / `WRS` / `search_web`:** `0` collisions (`1402.0572` = single-vertex multi-terminal CG; `0909.5293` = wiretapping / spanning connectivity).

## Disclosed Residuals

- **`Semantic Scholar`:** `ARXIV:1103.3310` hit `HTTP 429` here (all `11/11` citers checked in Gate 1).
- **`OpenAlex`:** `filter=cites:` globally `HTTP 429`.
- **Non-OA full texts (not bypassed):** `Fragnelli et al. 2000` (`10.1007/s001860000083` — cited via `Baïou–Barahona 2019` p. 2), `JOCO 2018` (`10.1007/s10878-018-0296-4`, covered via `1503.04575` `.tex`), `DBLP` (Anubis PoW).
