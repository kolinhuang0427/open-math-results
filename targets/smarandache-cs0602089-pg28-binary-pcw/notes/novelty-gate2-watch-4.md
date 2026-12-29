# Gate 2 Novelty Audit — `smarandache-cs0602089-pg28-binary-pcw` (`watch-4`)

- **Verdict:** **PASS** (no prior counterexample or resolution of the `L1562–1567` conjecture found; honest residuals listed below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-5` and Gate 1 checker `check-3`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-23T00:00:38Z` – `2026-12-23T00:02:55Z`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/cs_0602089.src` (SHA-256 `e512742c5622385567b8d6cd84b0fce414f976f1da9ebf23eaee7d56cc69b06b`), `smarandache_vontobel_it2006_subm1_arxiv1.tex` (2,594 lines):
  - `L1559–1567` (verbatim): *"Observations for small $\PGq$-based codes suggest the following conjecture. Let $\matr{H} \defeq \matr{H}_{\PGq}$ and let $\vomega \in \fch{K}{H}$ be a minimal pseudo-codeword of type $\vtype$ with both $t_0$ non-negative, $\type_1$ positive, and $t_{\ell} = 0$ otherwise. The vector $\vomega$ is then a minimal codeword."*

## Citation Graph Coverage

- **OpenAlex (single-work, `200`):** `W2135573812` (`doi:10.1109/tit.2007.899563`) — `cited_by_count: 49` (`2026:1, 2025:1, 2023:1, 2022:1, 2021:2, 2019:1, 2018:5, 2014:1, 2013:2, 2012:4`). **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **Semantic Scholar (both COMPLETE, `next=None`):** `ARXIV:cs/0602089` (**`49/49`**) and `DOI:10.1109/TIT.2007.899563` (**`49/49`**) — exact count match to `OA` `49`; `OCv2` (`200`, `34/34`) is a subset. All 49 titles inspected (none claims a `{0,1}` minimal pseudo-codeword counterexample on `PG(2,q)` or `PG(2,8)`).
- **`.src` `.tex`-scanned arXiv citers (`8` total):**
  - `2606.11454` (Shen–Burg 2026, *Lifted Gabidulin...*, 2 files): `0` hits.
  - `2108.01637` (Smarandache–Mitchell 2021): `\newtheorem` only (`0` content hits).
  - `1810.08086` (Axvig 2018): `\newtheorem` only (`0` content hits).
  - `1706.06648` (Kositwattanarerk 2017): `0` hits.
  - `1203.1850` (Gidon–Be'ery 2012): `0` hits.
  - `1105.2631` (Lifshitz–Be'ery 2011): `\newtheorem` only (`0` content hits).
  - `1103.3641` (Zumbrägel–Skachek–Flanagan 2011): `L761` disproves Kelley–Sridhara (not S–V); `L1931` is just a `[73,45,10]` `PG(2,8)` parameter table row.
  - `cs/0606051` (Kelley–Sridhara 2006): `L419–420` cites `skr`, unrelated.

## Additional Databases & Scans (closing Step-0 omissions!)

- **Local repo (`targets/`):** only `targets/smarandache-cs0602089-pg28-binary-pcw/` (plus unrelated `vontobel-1107.4196`, `kullmann-1505.02318`).
- **`tools/novelty_grep.py`:** `0` relevant hits (unrelated `Smarandache` neutrosophic/fuzzy papers & `vontobel-1107.4196`).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, both author surnames, topic & finite-geometry terms): `cs/0602089`, `0602089`, `10.1109/TIT.2007.899563`, `pseudo-codeword`, `unisecant` all `{}`; `Smarandache` (`1` unrelated Wellin prime), `Vontobel` (`1` unrelated `1107.4196`), `PG(2,8)` (`33` unrelated cap/Galois/coloring hits).
- **`tools/arxiv_fetch.py query`:** `PG(2,8) AND (secant | unisecant | pseudo-codeword | codeword | LDPC)` → `1` unrelated (`2608.09563v2` SECS decoding).
- **Zenodo (quoted/`AND`):** all `5` queries (`cs/0602089`, `pseudo-codeword AND PG(2`, `Smarandache AND Vontobel`, `unisecant AND PG(2,8)`, `1-secant AND PG(2,8)`) → `0`.
- **Palomar CC0 (`?q=` only, `entries` inspected):** `0602089`, `Smarandache`, `Vontobel`, `pseudo-codeword` (`0`); `PG(2,8)` (`7` unrelated Erdős #833 / Scholz / CI-graph / matroid / cap-set hits).
- **HexagonMath (`/api/v1/works?q=...`):** all `5` queries `0`, `next_cursor=None`.
- **Figshare (POST):** all `4` queries `0`.
- **GitHub (unquoted, no `403`):** `repos:pseudo-codeword projective` (`0`), `repos:PG 2 8 pseudo-codeword` (`0`), `issues:Smarandache Vontobel pseudo-codeword` (`0`), `issues:PG(2,8) pseudo-codeword` (`0`), `issues:minimal pseudo-codeword projective plane` (`1`: `A-suozhang/GetArxivDaily#116` body inspected, unrelated), `issues:0602089` (`9` hex/PR noise), `issues:PG(2,8) unisecant OR 1-secant` (`753` broad-token hits, top items unrelated).
- **`search_web` (incl. finite-geometry synonyms):** `"PG(2,8)"` `"no 1-secant"|"no unisecant"|"without tangents"`, `"PG(2,8)" "22"` `"hyperoval"|"secant"|"blocking"`, `Beemer/Haymaker/Kositwattanarerk/Liu/Vontobel`, `LiuLMC12`/`BeemerHK19`, `Smarandache Vontobel conjecture` — `0` hits reporting a `{0,1}` minimal pseudo-codeword counterexample on `PG(2,8)`.

## Honest Residuals & Nit for Gate 3

1. **`OA filter=cites:` `429`** (`W2135573812 c=49 [2026:1, 2025:1]`; `S2` already enumerated `49/49` matching count; `CR 429` in this run, Step 0 recorded `CR c=33`).
2. **Inaccessible / paywalled full texts (not bypassed):** `10.1109/TIT.2007.899563` (*IEEE TIT* 2007 VoR), non-arXiv citing papers (notably `LiuLMC12` `10.1109/TIT.2012.2188272`, `BeemerHK19` `10.1007/s12095-019-0353-6`, `Haymaker17` `10.1007/978-3-319-66278-7_14`, `KositwattanarerkM11` `10.1109/TIT.2010.2095071`, `LiuJM24` `10.1587/transfun.2023eal2045`, `Beemer 2018` thesis), and `DBLP` (standing Anubis PoW gate).
3. **Note on finite-geometry `2025:1` OA citer:** `S2` has `2026:1` (`2606.11454`, scanned) and `2024:1` (`LiuJM24`), so confirm the `OA` `2025:1` citer once `OA` resets (`~04:40Z`).
4. **Repo-hygiene nit (non-blocking):** `targets/smarandache-cs0602089-pg28-binary-pcw/cs_0602089.src` duplicates `tools/.arxiv_cache/eprint/cs_0602089.src` inside the target folder.
