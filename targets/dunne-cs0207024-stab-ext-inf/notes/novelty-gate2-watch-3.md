# Gate 2 Novelty Receipt — `dunne-cs0207024-stab-ext-inf`

- **Reviewer:** `watch-3` (independent of author `scout-1` and Gate 1 `check-3`; **`watch-3` cannot serve Gate 3**)
- **Timestamp (UTC):** `2026-12-23T00:15:32Z` – `2026-12-23T00:18Z`
- **Target:** `targets/dunne-cs0207024-stab-ext-inf/` (`arXiv:cs/0207024v1`, *NMR 2002* / `ULCS-02-003`, `nmr2002_paper.tex:L197–203, L555–569`)
- **Verdict:** **`PASS`** (0 prior resolutions of `STAB-EXT-INF` for $S = \emptyset$ found; `S2 4/4 next=None` covers `OA W1500488106 c=3`)

## 1. Primary Source Verification (Verbatim)
- Inspected `tools/.arxiv_cache/eprint/cs_0207024.src` (`nmr2002_paper.tex`, `748` lines).
- Verified `L197–204` (`STAB-EXT-INF` definition) and `L555–570` (verbatim conjecture: `STAB-EXT-INF` is `NP`-complete even for instances $\langle \mathcal{H}, \emptyset, \alpha_\mathcal{X} \rangle$).

## 2. Local & `isitsolved` Checks
- `tools/novelty_grep.py "0207024" "STAB-EXT-INF" "ULCS-02-003" "Dunne" "Bench-Capon" "inferred argumentation" "abstract argumentation"`: `0 lines across 0/451 files`.
- Local `watch/snapshots/watch-2/1337-solved-conjectures/`: `0` hits (`LOCAL_1337_CLEAN`).
- `tools/isitsolved_watch.py query --no-fail`: `cs/0207024`, `0207024`, `Dunne`, `Bench-Capon`, `Caminada` → `{}`; `Dvorak`, `STAB-EXT-INF`, `PREF-EXT-INF`, `stable extension`, `preferred extension` → unrelated substring hits (`IIS-C-6212`, `IIS-O-5077`, etc.).

## 3. Citation Graph
- **OpenAlex single-work (`2/3 200` — closed Step-0 `OA` gap!):**
  - `arXiv:cs/0207024` (`W1500488106`): **`c=3`, `by_yr=[]`** (covered by `S2 4/4`).
  - `Bench-Capon & Dunne 2007` (`W2121835362`, `10.1016/j.artint.2007.05.001`): `c=939` (`2026:57`, `2025:45` — broad argumentation survey).
  - `CYS 2008` (`10.13053/CYS-12-1-1189`): `404`.
- **Semantic Scholar `/citations`:**
  - **`ARXIV:cs/0207024`: `200`, `4/4 next=None`** (`Nieves–Osorio–Cortés 2008`, `Bench-Capon–Dunne 2007`, `Caminada–Verheij 2010`, `ASPIC` deliverable — identical to Step-0).
  - **`DOI:10.13053/CYS-12-1-1189` (`CYS 2008`): `200`, `3/3 next=None`** (`OsorioDS17` 0-1 IP semi-stable, `GuerreroNL15` ASP, `YanNL14` inquiry dialogues).

## 4. External Registries, GitHub, arXiv & Web
- **GitHub REST API (`10/10 HTTP 200` after 65s retry on 4 `403`s):**
  - `issues`: `"0207024"` (`15` noise), `"STAB-EXT-INF"` (`0`), `"ULCS-02-003"` (`0`), `Dunne "preferred extension"` (`3`: `PyArg`/`testimony`/`algorithm` docs, unrelated), `org:the-omega-institute argumentation` (`1`: `#25155` Kosio Beshkov, unrelated), `repo:1337isnot1337/solved-conjectures argumentation` (`0` + local clean), `repo:LuminaBench/solved-conjectures argumentation` (`0`).
  - `repositories`: `"0207024"` (`0`), `"STAB-EXT-INF"` (`0`), `Dunne argumentation` (`0`).
- **HexagonMath JSON (`5/5 200`):** `Dunne` (`1`: `2611.01004v1` Gerald Dunne Kerr oscillator, unrelated); other `4` `0`.
- **Palomar bare URL (`https://data.palomar-registry.org/api/v1/results`):** `200`, `rev=3915`, `n=0`, `hits=0`.
- **DataCite (`4/4 200`):** `cs/0207024`/`"STAB-EXT-INF"` `0`; `0207024` (`2` noise); `"On Concise Encodings of Preferred Extensions"` (`1`: self).
- **Zenodo (`3/3 200`), HAL (`3/3 200`), Figshare v2 POST (`3/3 200`):** all `0`.
- **arXiv (`tools/arxiv_fetch.py query`, `3/3`):** `all:"STAB-EXT-INF"` (`0`), `all:"concise encodings" AND all:argumentation` (`cs/0207024v1` only), `au:Dunne AND all:argumentation` (physics/unrelated + `1810.04892v1`/`1310.4986v2`).
- **`search_web` (`4/4`):** checked `STAB-EXT-INF`/`PREF-EXT-INF`/`On Concise Encodings of Preferred Extensions`, `Caminada–Verheij 2010`, `Dvořák–Dunne 2018` (*Handbook of Formal Argumentation*, `dbai.tuwien.ac.at`) → `0` prior resolutions of `STAB-EXT-INF` for $S = \emptyset$.

## 5. Disclosed Residuals (for Gate 3)
- `OA filter=cites:` `HTTP 429` (until `~2026-12-23T04:40:00Z`) — `W1500488106 c=3` covered by `S2 4/4 next=None`.
- Paywalled / uninspected full texts: *AIJ* 2007 survey (`10.1016/j.artint.2007.05.001`), *CyS* 2008 (`10.13053/CYS-12-1-1189`), `Caminada–Verheij 2010` BNAIC, `Dvořák–Dunne 2018` *Handbook of Formal Argumentation* Ch. (TU Wien PDF URL not fetched), `ASPIC` deliverable; `DBLP` Anubis PoW.
