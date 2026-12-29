# Gate 2 Novelty Audit — `martens-cs0606094-tci-phard` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution of $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$'s exact complexity found; honest residuals listed below for Gate 3)
- **Role / Independence:** `watch-4` (independent of author `scout-1` and Gate 1 checker `check-2`; **`watch-4` is excluded from Gate 3** on this target)
- **Checked (UTC):** `2026-12-22T23:37:10Z` – `2026-12-22T23:38:24Z`
- **Primary Source Verified:** `tools/.arxiv_cache/eprint/cs_0606094.src` (SHA-256 `a6d68bf5553907f3efdf978da8d0caf7aea1a2462fcbe2b91c57eddd7d7484e5`):
  - `conclusion.tex` `L21–25` (verbatim): *"We have to leave the precise complexity (that is, the \ptime-hardness) of $TC^i[\cT_{nd,uc}$, DTD(SL)$]$ as an open problem."*
  - `fixed-schema.tex` `L15–19` (Table 1): both `(in, nd, uc, DTD(SL))` and `(in, nd, bc, DTD(SL))` listed as `in PTIME`.
  - `fixed-schema.tex` `L445–498` (proof of `theo:nd,c,sl`): verifies the $\{a_1,\dots,a_s\}$ minor omission noted in `TARGET.md` L33 (`L450–454`).

## Citation Graph Coverage

- **OpenAlex (single-work, `200`):** `W2130093369` (`doi:10.1016/j.ic.2008.01.002`) — `cited_by_count: 21` (`2023:2, 2020:1, 2017:2, 2015:5, 2014:3, 2013:1, 2012:2`; **`0` in `2024–2026`**). **`filter=cites:` not queried** (standing daily `429` until `~2026-12-23T04:40:00Z`).
- **Semantic Scholar (both COMPLETE, `next=None`):** `ARXIV:cs/0606094` (`14/14`) + `DOI:10.1016/j.ic.2008.01.002` (`11/11`) → **`24` unique citing papers** (exceeding `OA`'s `21` and `OCv2`'s `15`), all titles inspected; **OpenCitations v2 (`200`, `15/15`)** is a subset:
  - **`.src` `.tex`-scanned arXiv citers (`3/3`):** `2304.05070` (*Static Analysis of Graph Database Transformations*, PODS 2023 — `main.bbl:730` only), `1311.7307` (*Schemas for Unordered XML on a DIME* — `dime.bbl:148` only), `1311.2400` (*Look-Ahead Removal for Top-Down Tree Transducers* — `dtla-jn.bbl:143` only) → **`0` body hits**.
  - Remaining 21 titles inspected (XML stream/XSLT/schema evolution/look-ahead removal/learning sequential transducers/cooperating distributed tree automata/VPTs/artifact systems/sesqui-pushout rewriting/`PODS'11` text-preserving XML/`ToCS'09` modulo constraints/`PODS'04` precursor) — none address $TC^i[\mathcal{T}_{nd,uc}, \mathrm{DTD}(\mathrm{SL})]$ or its $\mathsf{NL}/\mathsf{P}$-completeness. (`search_web` double-checked `PODS'11` Antonopoulos–Martens–Neven and `ToCS'09` Marcinkowski–Wieczorek.)

## Additional Databases & Scans (closing Step-0 omissions!)

- **Local repo (`targets/`):** only `targets/martens-cs0606094-tci-phard/`.
- **`tools/novelty_grep.py`:** `0` relevant hits (unrelated `Dudenhefner–Martens–Rehof`, `Heemstra–Martens–Wijs`, `Beedkar–Gemulla–Martens`, `j.ic.2010.01.002`, `j.tcs.2019.01.002`).
- **`tools/isitsolved_watch.py query --no-fail`** (ID, DOI, all 3 author surnames `Martens`/`Neven`/`Gyssens`, topic terms): `cs/0606094`, `0606094`, `10.1016/j.ic.2008.01.002`, `Neven`, `Gyssens`, `DTD(SL)`, `XML transformation typechecking`, `top-down tree transducer` all `{}`; `Martens` (`2` unrelated outclaims).
- **`tools/arxiv_fetch.py query`:** `all:"DTD(SL)" OR (all:"typechecking" AND all:"tree transducer") OR (au:Martens AND all:"typechecking")` → `3` (`1809.05730v1`, `cs/0701176v1`, `cs/0606094v1`).
- **DataCite:** `0606094` (`1` unrelated `1402.6178`), `10.1016/j.ic.2008.01.002` (`0`), `DTD(SL) typechecking` (`0`), `typechecking top-down XML transformations` (`0`).
- **Zenodo (closed Step-0 SSL error!):** all `4` queries `200`, `0` hits.
- **HAL:** all `4` queries `0`.
- **Palomar CC0 (`?q=` only, `entries` inspected):** `0606094`, `DTD(SL)`, `Martens Neven`, `XML typechecking` (`0`); `tree transducer` (`1` unrelated Lychrel carry-transducer).
- **HexagonMath (`/api/v1/works?q=...`):** `0606094`, `DTD(SL)`, `XML typechecking`, `Martens Neven` (`0`); `tree transducer` (`1` unrelated `2612.05202`), all `next_cursor=None`.
- **Figshare (POST):** `"DTD(SL)"`, `"top-down XML" "typechecking"`, `"cs/0606094"` (`0`); `"10.1016/j.ic.2008.01.002"` (`10` fuzzy noise hits, top items unrelated).
- **GitHub (unquoted, no `403`):** `repos:0606094` (`0`), `repos:XML typechecking transducer` (`0`), `issues:DTD SL typechecking` (`0`), `issues:Martens Neven Gyssens` (`0`), `issues:0606094` (`20`, top 6 PR noise), `issues:top-down XML typechecking` (`30`, top 6 unrelated).
- **`search_web`:** 5 queries covering paper title, `TC^i` `DTD(SL)`, `10.1016/j.ic.2008.01.002` (2018–2026), `PODS'11`, and `ToCS'09` — `0` prior resolutions found.

## Honest Residuals & Nit for Gate 3

1. **`OA filter=cites:` `429`** (`W2130093369 c=21`, `0` in `2024–2026`; `S2` already enumerated `24` unique citers) and **`CR 429`** in this run (Step 0 recorded `CR c=15`).
2. **Inaccessible / paywalled full texts (not bypassed):** `10.1016/j.ic.2008.01.002` (*I&C* 2008 VoR; `cs/0606094v1` verified verbatim), non-arXiv citing papers (e.g., `10.1016/j.tcs.2020.12.012`, `10.1016/j.tcs.2015.12.005`, `10.1145/1989284.1989316`, `10.1007/s00224-008-9132-z`), and `DBLP` (standing Anubis PoW gate).
3. **Repo-hygiene nit (non-blocking):** `targets/martens-cs0606094-tci-phard/cs_0606094.src` duplicates `tools/.arxiv_cache/eprint/cs_0606094.src` inside the target folder.
