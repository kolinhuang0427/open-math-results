# Gate 2 Novelty Audit (`watch-4`): `cohen-0910.1028-wka-simulation-complete`

- **Date (UTC):** `2026-12-20T09:56Z`
- **Target:** Ernie Cohen, *"Weak Kleene Algebra is Sound and (Possibly) Complete for Simulation"*, `arXiv:0910.1028v1` (`cs.LO`, `2009-10-06`, **17.2 yrs**, verified sole/latest `[v1]` via live `abs --no-cache`), also Cohen RelMiCS/AKA 2006 (`doi:10.1007/11828563_1`, **20.5 yrs**) and **Takai–Furusawa, *"Monodic Tree Kleene Algebra"*, RelMiCS/AKA 2006 (`doi:10.1007/11828563_27`, **20.5 yrs**)**. *(Biblio note: `TARGET.md` L5 currently cites `10.1007/11828563_1` for Takai–Furusawa; `11828563_1` is Cohen 2006 *"Weak Kleene Algebra and Computation Trees"*, while `11828563_27` is Takai–Furusawa 2006.)*
- **Settlement Audited:** `FALSE` — `WKA + {x·0 = 0} ⊬ a*·c + (c + a·(c + a))* = (c + a·(c + a))*` via a non-continuous WKA countermodel (`PROOF.md`).
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior disproofs, countermodels, or non-continuous WKA incompleteness results for Cohen's 13 finitary WKA axioms or Takai–Furusawa's MTKA conjecture found).

---

## 1. Critical Primary-Source & Citation-Graph Clearances (`#1245`)

**Major Gate 2 expansion:** Found and fully swept **`doi:10.1007/11828563_27`** (Takai & Furusawa 2006, *Monodic Tree Kleene Algebra*), which Step-0 had missed under `_1`!

| Work | `S2` | `OC v2` | `CR` (polite `mailto`) | `OA` single-work |
| --- | --- | --- | --- | --- |
| `arXiv:0910.1028` (Cohen 2009) | `429` | (`1`: `W4366077131` per Step-0) | `404` | `W1858582518`: `cited=5, retr=False` (`2023:2, 2016:1, 2013:1`) |
| `10.1007/11828563_1` (Cohen 2006) | `200`, **`0/0 next=None`** | **`0`** | `is-ref=0, upd=None` | `W1550713027`: `cited=0, retr=False` |
| **`10.1007/11828563_27` (Takai–Furusawa 2006)** | **`200`, `24/24 next=None`** | **`12`** | `is-ref=11, upd=None` | `W1524873566`: `cited=24, retr=False` (`2024:2, 2023:1, 2016:1, 2013:1, 2012:3`) |
| `10.1007/978-3-642-21070-9_20` (MRS 2011) | `200`, **`13/13 next=None`** | `4` | `is-ref=6, upd=None` | `W2279956957`: `cited=15, retr=False` |
| `arXiv:1301.7153` (MRS 2013) | `200`, **`2/2 next=None`** | — | — | — |
| `10.1007/978-3-031-30044-8_12` (KSS 2023) | `429` (`2301.11301`) | `5` | `is-ref=6, upd=None` | `W4366077131`: `cited=19, retr=False` |
| `10.5109/21043` (Furusawa–Nishizawa–Tsumagari 2009) | `200`, **`8/8 next=None`** | `5` | `is-ref=5, upd=None` | `W2284886652`: `cited=10, retr=False` |
| `10.1007/978-3-642-04639-1_19` (NTF 2009) | `200`, **`11/11 next=None`** | `3` | `is-ref=3, upd=None` | `W1544556314`: `cited=10, retr=False` |

All **`24/24`** `S2` citers of `10.1007/11828563_27`, **`13/13`** `S2` citers of `MRS 2011`, **`8/8`** of `10.5109/21043`, **`11/11`** of `NTF 2009`, and all `5` `OC` + `2` `S2` citers of `KSS 2023` (CR titles verified for `10.1007/978-3-031-43345-0_5`, `10.1007/978-3-031-90897-2_13`, `10.1145/3704861` [*ten Cate–Kappé POPL 2025: deterministic KAT fragments, unrelated*], `10.1007/978-3-031-99536-1_1`, `10.1007/978-3-031-63501-4_14`, `10.1007/978-3-030-31038-7_1`, `10.1145/3477355.3477370`) were inspected.

**`.src` synonym-shift scans (`#1245`, all read via `tools/arxiv_fetch.py eprint --no-cache`):**
- **`2511.11264` (*Kleene Algebra* monograph, Kappé–Silva–Wagemaker, Nov 2025):** scanned all 13 files; read `further-reading.tex` L82–117 in full. Discusses Milner 1984 / Grabmayer 2022 bisimilarity and MRS 2011 probabilistic KA; `0` hits on Cohen 2009 / Takai–Furusawa / MTKA / WKA simulation incompleteness.
- **`1501.05147` (*Taming Multirelations*, Furusawa–Struth, TOCL 2016):** `cda_arxiv.tex` scanned; multirelational counterexamples only, `0` hits on Cohen/Takai/MTKA/WKA/simulation.
- **`1407.5819` (*Concurrent Dynamic Algebra*, Furusawa–Struth, TOCL 2015):** `cda_arxiv.tex` scanned; multirelational non-associativity counterexamples only, `0` hits on Cohen/Takai/MTKA/WKA.
- **`2403.18508`:** `main.tex`/`main.bib` scanned; `0` hits on WKA/MTKA/Cohen/Takai.
- **`2501.15325` (*A General Completeness Theorem for Skip-Free Star Algebras*, Kappé–Schmid, FoSSaCS 2025):** `0` hits.
- **`2412.06754` (Ong–Ma–Kozen 2024) & `2507.10980` (Ong–Kozen 2025):** scanned; cite `FTN08`/`MGCM08`/`MRS11`/`FKMRS16` only (`2412.06754` L315–332, L2935–2948 read directly).

---

## 2. Mandatory GitHub Search (`#1194` — `15/15` `HTTP 200 OK`)

Two rate-limited batches + `11828563_27` check (`search/repositories` **now cleared** after Step-0's `403`!):
- **`repositories` (`3/3` `200 OK`):** `"weak Kleene algebra"` (`0`), `"monodic tree" "Kleene"` (`0`), `"Kleene algebra" "simulation"` (`0`).
- **`issues` (`12/12` `200 OK`, clean non-`OR`):** `"0910.1028"` (`0`), `"11828563_1"` (`0`), `"11828563_27"` (`0`), `"monodic tree" "Kleene"` (`0`), `"Cohen" "Kleene algebra" "simulation"` (`2`: `atlas-lean#9200`/`#9174` unrelated planned listings), `"right-zero" "Kleene algebra"` (`10`, top 8 `atlas-lean#9306`/`mathlib4` unrelated), `repo:facebookresearch/atlas-lean "Kleene"` (`120`, top 8 unrelated), `repo:the-omega-institute/trureturing "Kleene"` (`14`, top 8 unrelated), `"weak Kleene algebra"` (`1`, `linglib#4736`), `"WKA" "simulation"` (`24`, top 8 unrelated), `"Takai" "Furusawa"` (`1`, `monarch-legacy#133`), `"Rabehaja" "Kleene"` (`0`).

---

## 3. Live arXiv (`--no-cache`), Local Snapshots & Trackers

- **Live arXiv (`abs 0910.1028` = sole `[v1]` + `7/7` queries `rc=0`):** `weak Kleene algebra(s)` (`1`: `0910.1028v1`), `monodic+Kleene` (`1`: `0910.1028v1`), `Kleene algebra+simulation+(incomplete|completeness|countermodel|axiomatization)` (`4`: `2506.05525`, `2408.14999`, `2205.08616`, `0910.1028v1`), `Kleene algebra+continuity+...` (`0`), `(Rabehaja|Takai|Furusawa)+Kleene` (`5`: `1409.0582`, `1407.5819`, `1310.2320`, `1306.2697`, `1301.7153`), `left-handed Kleene / weak right induction / right-zero+Kleene algebra` (`0`), `regular expressions+simulation+...` (`5`, only `0910.1028v1` relevant).
- **`tools/novelty_grep.py`:** `5` SSH-signature false hits in `fortnow_commits` (`0` relevant across `185` files).
- **Direct snapshots (`lluiseriksson-2026-12-19.{md,json}`, `openai_math*`):** `0` hits across all files.
- **`tools/isitsolved_watch.py query`:** `0910.1028` (`0`), `weak Kleene` (`0`), `monodic tree` (`2` unrelated).
- **`Figshare` (`POST`):** `weak Kleene algebra` (`0`), `monodic tree Kleene` (`0`), `simulation equivalence Kleene algebra` (`1`: Rabehaja 2014 thesis, cleared in Step-0), `0910.1028` (`5` unrelated).
- **`HexagonMath`:** `5/5` `total=0`.
- **`Zenodo` (quoted explicit `AND`):** `6/7` `total=0`; `"weak Kleene algebra"` (`1`: `2026-05-20` *Substructural Routes to Variable Inclusion*, weak Kleene logic — unrelated).
- **`HAL` API:** `weak Kleene algebra` (`0`), `monodic+Kleene` (`0`), `simulation equivalence+Kleene algebra` (`0`), `0910.1028` (`9` unrelated acoustic/HESS hits).
- **`search_web` (`13` completed queries + `2` `GenerateContent` empty retries):** searched Cohen 2009, WKA incompleteness/countermodels/non-continuity, Takai–Furusawa 2006–2026, MTKA right-zero/counterexample, pre-KA/left-handed KA, ten Cate–Kappé 2025, Kappé–Schmid 2025, Furusawa–Nishizawa 2015, Furusawa–Struth 2016, `11828563_1`, `10.5109/21043`, `a*(c+a(c+a))*`. Zero prior resolutions found.

---

## 4. Disclosed Residual Scope (for Gate 3)

- `S2 ARXIV:0910.1028` (`429`) and `OA filter=cites:W1858582518` (daily `$0` cap) still leave the **`2016:1`** and **2nd `2023`** citers of `0910.1028` unenumerated directly via API (recommended Gate 3 retry + queue `W1858582518` and `W1524873566` in `watch/quota.txt` if promoted!).
- `S2` `429` on `2301.11301`, `10.1007/978-3-642-04639-1_9`, and title search (`KSS 2023` covered via `OC v2 = 5`, `CR = 6`, `OA = 19`).
- Paywalled Springer/Elsevier VoRs unread (`10.1007/11828563_27`, `10.1007/11828563_1`, `10.1016/j.jlamp.2014.08.008`, `10.1016/j.jlamp.2017.02.002`, `10.1007/978-3-642-04639-1_19`, `10.1007/978-3-642-04639-1_9`).
- `TARGET.md` L5 minor biblio correction recommended: Takai–Furusawa 2006 is `doi:10.1007/11828563_27` (`10.1007/11828563_1` is Cohen 2006).
