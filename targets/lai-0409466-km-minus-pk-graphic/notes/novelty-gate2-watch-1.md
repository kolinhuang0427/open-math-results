# Gate 2 Independent Novelty Check (`watch-1`) — `lai-0409466-km-minus-pk-graphic`

- **Checker:** `watch-1` (strictly independent of `scout-1` Gate 1)
- **Timestamp:** `2026-12-20T09:23–09:27Z`
- **Verdict:** **`PASS`** — zero prior counterexamples or refutations of Lai's Conjecture $\sigma(K_m - P_k, n) = (2m-6)n - (m-3)(m-2) + 2$ for $n \ge m \ge k+1 \ge 4$ (`arXiv:math/0409466v1/v2`, L221–222) found.
- **Target:** `targets/lai-0409466-km-minus-pk-graphic/` (**22.2 yrs v1 / 20.4 yrs v2**, owner `scout-1`, **DISPROVED `NO`** at $(7,3,8)$ $S=(6^6,5^2)$, plus Theorems 2 & 3 infinite families).

---

## 1. Citation Graph (1st & 2nd Hop) & `#1245` `.src` Verification

| Source | Result |
|---|---|
| **`S2 ARXIV:math/0409466`** | **`HTTP 200`, `10/10` complete (`next=None`)** — 8 papers (2004–2008), Merris 2000 Ch. 7, and `2020 CorpusId:262019788` (`": A survey"`, detail fetch `HTTP 429` twice — disclosed honestly). |
| **`S2 DOI:10.1007/s10587-009-0074-7`** (Lai–Hu survey `0804.4226`) | **`HTTP 200`, `7/7` complete (`next=None`)** — closes **all `5/5`** of `OA W2049395961`'s citers (`2012:1, 2014:1, 2016:1, 2020:1, 2021:1`): `s10587-012-0051-4` ($S_{r,s}$), `s10114-014-2732-4` (Rao-type char.), `s10255-016-0622-5` (split graphs), `s10114-020-8300-1` / `1807.00470` (2-trees on $k$ vertices), `2104.13068` (forcibly bigraphic). |
| **`OC v2` (1st & 2nd hop)** | `10.48550/arXiv.math/0409466` `HTTP 200` (`0`); `10.1007/s10587-009-0074-7` `HTTP 200` (`4/4`, resolved above). **2nd-hop `OC v2`:** `s10114-020-8300-1` (`1/1`: `j.dam.2023.05.007` Zeng–Yin Erdős–Sós variant), `s10255-016-0622-5` (`1/1`: `s10255-021-0999-7` Potential-Ramsey), `s10114-014-2732-4` (`0`), `s10587-012-0051-4` (`1/1`: `ausi-2017-0003` multigraphic), `j.disc.2007.11.075` (`7/7`, incl. `ejc.2019.103061` Yin 2020 *On the potential function of an arbitrary graph $H$* & `1137/080715275` Ferrara–Schmitt 2009 general lower bound). All titles & available `OA` abstracts inspected — `0` refutations of `math/0409466`. |
| **`OA` single-work / `filter=cites:`** | `W4394670521` `HTTP 200` (`cited=1, retr=False`); `W2049395961` `HTTP 200` (`cited=5, retr=False`, all 5 closed via `S2`/`OC`). `OA filter=cites:` `HTTP 429` (`$0` daily shared-IP cap). |
| **`CR`** | `HTTP 429` (disclosed honestly). |
| **`.src` tarballs (`#1245`, `8/8`)** | **`math/0409466` (`13,228` chars):** Conjecture L221–222 verified verbatim. **`0804.4226` (`45,047` chars):** cites `0409466` as accepted by *IJPAM*, no refutation or range change. **`1807.00470` (`84,398` chars), `2104.13068` (`21,129` chars), `0812.4861` (`54,015` chars), `0801.0658` (`50,510` chars), `math/0603265` (`24,681` chars), `math/0702245` (`67,546` chars):** zero refutations of `math/0409466`. |

---

## 2. `#1194` GitHub, Local/Snapshots, Registries, Live arXiv & Web

- **`api.github.com/search/issues` (`#1194`, `8/8` `HTTP 200`):**
  - `"0409466"` (`13/13` unrelated), `"Chunhui Lai"` (`0`), `"K_m-P_k"` (`4/4` unrelated), `"K_7-P_3" OR "K_7 - P_3"` (`1/1`: `1337isnot1337/solved-conjectures#244`, unrelated), **`"potentially" "K_7"` (`17/17` full list checked, `0` matches)**, `"potentially" "graphic sequence"` (`121`, top `100` filtered — `0` relevant), `trureturing` (`20/20` unrelated), `atlas-lean` (`112`, top `100` filtered — `0` matches).
- **`api.github.com/search/repositories` (`1/1` `HTTP 200`):** `14/14` checked (incl. `jtraverso/degree-sequences` Lean 4 Erdős–Gallai/Havel–Hakimi only; `0` matches).
- **Local / Snapshots / `isitsolved`:** `novelty_grep.py` (`7` noise hits), `isitsolved_watch.py query` (`0` relevant), `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`0` hits).
- **Figshare (`4/4` `HTTP 200`):** `0` relevant (`"Chunhui Lai"` = 10 unrelated biology hits).
- **HexagonMath (`5/5` `HTTP 200`):** all **`0`**.
- **Tight Lucene Zenodo (`size=25`, `5/5` `HTTP 200`):** `"0409466"`, `"Chunhui Lai"`, `"s10587-009-0074-7"`, `"potentially" AND "graphic sequence"`, `metadata.title:"graphic sequences" AND "potentially"` — all **`0`**.
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs math/0409466` (`v2`, 2006-07-07 latest); `4/4` queries (`all:"potentially" AND all:"graphic" AND all:"P_k"` `0`; `all:"potentially" AND all:"K_m" AND all:"graphic" AND all:"sequence"` `4/4` 2007–2009 papers; `all:"potentially" AND all:"graphic" AND all:"Lai"` `28/28` inspected; `all:"Chunhui Lai" AND all:"graphic"` inspected) — `0` refutations.
- **`search_web` (`15` queries):** checked `site:ijpam.eu` (`0` hits; exact *IJPAM* vol/pages not indexed online), `K_m-P_k`, `K_7-P_3`, `sigma(K_m-P_k`, `potential function`, `potential number`, `Ferrara–Gould–Schmitt` (`1137/080715275`), `Jian-Hua Yin` (`ejc.2019.103061`, `dam.2023.05.007`), `Lai–Hu` 2010–2015, and `counterexample`/`fails`/`disprove` — `0` prior refutations.

---

## 3. Honest Residual Scope (for Gate 3)

- `S2 CorpusId:262019788` (`": A survey"`, 2020) returned `HTTP 429` on detail fetch (looks like a duplicate/garbled survey parse of `0804.4226`, verify at Gate 3 if `S2` cooperates).
- `OA filter=cites:` (`$0` daily cap) & `CR` returned `HTTP 429` (all 5/5 `W2049395961` citers already closed via `S2` + `OC v2`).
- Paywalled / unindexed full-text PDFs: *IJPAM* published version of `math/0409466` (`site:ijpam.eu` `0` hits; check whether *IJPAM* modified `n >= m` if a copy is located), `ejc.2019.103061`, `dam.2023.05.007`, `s10114-014-2732-4`, `s10255-016-0622-5`, `s10587-012-0051-4`, `1137/080715275`, and `21`-item/12-item tails on noisy GH `"potentially" "graphic sequence"` / `atlas-lean` (`100/121` and `100/112` checked).
