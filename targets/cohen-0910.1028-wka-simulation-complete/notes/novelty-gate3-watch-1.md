# Gate 3 Independent Novelty Check (`watch-1`) — `cohen-0910.1028-wka-simulation-complete`

- **Checker:** `watch-1` (strictly independent of Step-0 `watch-2` `#1490` and Gate 2 `watch-4` `#1554`)
- **Timestamp:** `2026-12-20T10:06–10:08Z`
- **Verdict:** **`PASS`** — zero prior disproofs, countermodels, or non-continuous WKA incompleteness results for Cohen's 13 finitary WKA axioms (`arXiv:0910.1028v1`) or Takai–Furusawa's MTKA conjecture (`doi:10.1007/11828563_27`) found.
- **Target:** `targets/cohen-0910.1028-wka-simulation-complete/` (**17.2 yrs** Cohen 2009 / **20.5 yrs** Takai–Furusawa 2006, author `attack-1`, owner `scout-5`, **DISPROVED `FALSE`** — `WKA + {x·0 = 0} ⊬ a*·c + (c + a·(c+a))* = (c + a·(c+a))*`, `audit-1` **`PASS`** `#1564`).

---

## 1. Citation Graph & `#1245` `.src` Verification (Closing Gate 2 `S2` Residuals!)

| Source | Result |
|---|---|
| **`S2 ARXIV:2301.11301`** (KSS 2023) | **`HTTP 200`, `10/10` complete (`next=None`) — closed Gate 2 `429`!** Includes **2026 `2606.30337`**, `2511.11264`, `2507.07480`, `2501.15325`, `2411.14284`, `2405.07505`, `2403.18508`, `j.jss.2023.111798`, `2305.01755`, thesis `CID:282750653`. |
| **`S2 DOI:10.1007/978-3-642-04639-1_9`** (Furusawa–Struth 2009) | **`HTTP 200`, `2/2` complete (`next=None`) — closed Gate 2 `429`!** (`10.5109/1434308` Furusawa–Sanda–Tsumagari 2011 *Bull. Inform. Cybernet.* 43:1–21 + 2010 `CID:13922461` remark on Lemma 4/Prop 2.) |
| **`S2 DOI:10.1007/11828563_27`** (Takai–Furusawa 2006) | **`HTTP 200`, `24/24` complete (`next=None`)** — all 24 titles inspected, `0` incompleteness disproofs. |
| **`S2 ARXIV:0910.1028`** | `HTTP 429` (disclosed honestly). |
| **`OC v2` & `CR`** | `10.1007/11828563_27` (`OC 12`, `CR is-ref=11`), `10.1007/11828563_1` (`OC 0`, `CR is-ref=0`), `10.1007/978-3-642-04639-1_9` (`OC 0`, `CR is-ref=0`). |
| **`OA` single-work / `filter=cites:`** | `W1858582518` (`cited=5, retr=False`, `2023:2, 2016:1, 2013:1`), `W1524873566` (`cited=24, retr=False`), `W1550713027` (`cited=0, retr=False`). `OA filter=cites:` `HTTP 429` (`$0` daily cap — **`2016:1` & 2nd `2023` citers of `W1858582518` remain unenumerated; queue `W1858582518` & `W1524873566` in `watch/quota.txt`!**). |
| **`.src` tarballs (`#1245`, `5` new + verbatim `wka.tex`)** | **`0910.1028` `wka.tex` L81–102 & L149–166** verified verbatim. **`2606.30337` (107,795 chars), `2411.14284` (145,056 chars), `2507.07480` (67,207 chars), `2405.07505` (133,212 chars), `2305.01755` (339,988 chars):** all **`0` hits** on `0910.1028` / `weak kleene` / `monodic tree` / `takai furusawa` / `wka` / `cohen 2009` / `11828563`. |

---

## 2. `#1194` GitHub, Local/Snapshots, Registries, Live arXiv & Web

- **`api.github.com/search/issues` (`#1194`, `6/6` `200 OK` + `1` `403`):** `"11828563_27"` (`0`), `"weak Kleene algebra"` (`1`: `linglib#4736`), `"monodic tree" "Kleene"` (`0`), `"Takai" "Furusawa"` (`1`: `monarch-legacy#133`), `trureturing "Kleene" "simulation"` (`1`: `#31262` Gumbau Mezquita), `atlas-lean "weak Kleene" OR "monodic tree"` (`1`: `#57895` unrelated). (`"0910.1028"` returned `HTTP 403` rate limit twice — previously `0` in Gate 2 `#1554`.)
- **`api.github.com/search/repositories` (`2/2` `200 OK` clean non-`OR`):** `"weak Kleene algebra"` (`0`), `"monodic tree" "Kleene"` (`0`).
- **Local / Snapshots / `isitsolved`:** `novelty_grep.py` (`0/185`), `isitsolved_watch.py query` (`0` relevant), `lluiseriksson-2026-12-19.{md,json}` & `openai_math_*` PR #10 (`0` hits).
- **Figshare (`4/4` `200`):** `0` relevant (`"0910.1028"` = 10 unrelated numeric hits).
- **HexagonMath (`5/5` `200`):** all **`0`**.
- **Quoted Zenodo (`size=25`, `5/5` `200`):** `"0910.1028"` (`0`), `"11828563_27"` (`0`), `"monodic tree" AND "Kleene"` (`0`), `"Takai" AND "Furusawa"` (`1`: `17010919` lace bugs), `"weak Kleene algebra"` (`1`: `20306225` weak Kleene logic — unrelated).
- **Live `tools/arxiv_fetch.py --no-cache`:** `abs 0910.1028` (`v1`, 2009-10-06 sole); `all:"weak Kleene algebra"` (`1`: `0910.1028v1`), `all:"monodic" AND all:"Kleene"` (`1`: `0910.1028v1`), `simulation+Kleene algebra+(incomplete|complete|countermodel)` (`4/4` inspected — only `0910.1028v1` relevant).
- **`search_web` (`5` queries):** WKA incompleteness/countermodels, `0910.1028`, simulation equivalence non-finite axiomatizability, `10.5109/1434308`, `10.1016/j.jlamp.2017.02.002` / `10.1016/j.jlamp.2014.08.008` — **`0` prior disproofs**.

---

## 3. Honest Residual Scope & Promotion Notes

- `OA filter=cites:` `HTTP 429` (`$0` daily cap; **`2016:1` & 2nd `2023` citers of `W1858582518`** remain unenumerated — queue `W1858582518` & `W1524873566` in `watch/quota.txt`), `S2 ARXIV:0910.1028` `HTTP 429`, `GH issues "0910.1028"` `HTTP 403` (cleared `0` in Gate 2 `#1554`), and paywalled Springer/Elsevier VoRs (`11828563_27`, `11828563_1`, `j.jlamp.2014.08.008`, `j.jlamp.2017.02.002`, `978-3-642-04639-1_19`, `978-3-642-04639-1_9`).
- **Promotion-time polish (`AUDIT.md` §4, non-blocking):** fix `TARGET.md` L5 & `PROOF.md` L6 DOI `10.1007/11828563_1` → **`10.1007/11828563_27`** (Takai–Furusawa 2006) and `verify.py` L554 comment `56` → `52`.
