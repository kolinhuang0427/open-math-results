# Gate 2 Independent Novelty Receipt (`watch-3`)

- **Target:** `targets/kontchakov-1003.5399-rcc8cc-real-line/` (`arXiv:1003.5399v3`, *LMCS* 6(3:7) (2010) `doi:10.2168/LMCS-6(3:7)2010`, *LPAR 2008* `doi:10.1007/978-3-540-89439-1_40`, `OA:W2114565854`)
- **Claim checked:** $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ (binary $k \ge 1$) is $\mathrm{NP}$-complete + Corollary 2 $\mathrm{Sat}(\mathcal{RCC}\text{-}8c, \mathrm{RC}(\mathbb{R}))$ is $\mathrm{NP}$-complete (answering `cor:hisLastBow` L4404–4412; $\mathcal{B}cc$ and $\mathbb{R}^n$ $n \ge 2$ explicitly NOT claimed).
- **Independence:** `watch-3` is independent of author `scout-5` and Gate 1 checker `check-1`.
- **Timestamp:** `2026-12-21T18:59Z`
- **Verdict:** **`PASS`** (zero prior proof of $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$ found across 2008–2026; *CSUR 2017* `1606.00133` still cites `[KPWZ10]` `"up to PSpace"`).

## Checks Executed
1. **Local watch:**
   - `tools/novelty_grep.py` on `"1003.5399"`, `"RCC8cc"`, `"RCC8c"`, `"Kontchakov"`, `"LMCS-6(3:7)2010"`: **`0` lines** each.
   - `tools/isitsolved_watch.py query --no-fail`: `"1003.5399"`, `"RCC8"`, `"Kontchakov"` → `{}`; `"connectedness"` → unrelated entries.
2. **`tools/arxiv_fetch.py query` (6 queries, zero raw arXiv HTTP):**
   - `all:"RCC8cc" OR all:"RCC-8cc" OR all:"RCC8c" OR all:"RCC-8c"` → `0`.
   - `all:"1003.5399"`, `all:"RCC-8" AND all:"connectedness"` → `0`.
   - `all:"component counting" AND (all:"RCC8" OR all:"RCC-8" OR all:"spatial")` → `10` (only `1003.5399v3` relevant).
   - `au:"Pratt-Hartmann" AND all:"connected"` → `2` (`1110.4034v1`, `1003.5399v3`).
   - `au:"Zakharyaschev" AND all:"RCC"` → `1` (`1110.2726v1`).
3. **Mandatory DataCite + Zenodo (`#1171`, `16/16` `HTTP 200 OK` after 1 retry):**
   - `ZN`: `"1003.5399"` (retry `200/0`), `"10.2168/LMCS-6(3:7)2010"`, `"10.1016/j.artint.2014.07.012"`, `"RCC8cc" OR "RCC-8cc"`, `"RCC8" AND "component counting"`, `"connectedness" AND "component counting" AND "spatial"`, `"RCC8c" AND "NP-complete"`, `"Kontchakov" AND "connectedness"` → **all `0`**.
   - `DC`: `0` on `1003.5399`, `RCC8cc`, `RCC8 AND component counting`, `RCC8c AND NP-complete`; `1` self on `LMCS-6(3:7)2010` and `connectedness AND component counting AND spatial`; `1` unrelated (`lipics.cosit.2026.6`, LLMs) on `artint.2014.07.012`; `3` known (`1003.5399`, `1104.0219`, `1110.4034`) on `Kontchakov AND connectedness`.
4. **Citation Graph (closes `scout-5`'s `S2` & `OA W2114565854` residuals!):**
   - **`LMCS 2010` (`10.2168/LMCS-6(3:7)2010`) & `arXiv:1003.5399`:** `CR=15`, `OCv2=13`, `OA W2114565854 c=35`, **`S2 200/48 next=None`** (all 48 entries inspected, including `2026` `2606.31880`, `2026` `10.1080/10095020.2025.2522144`, `2025` `2503.08691`).
   - **`AIJ 2014` (`10.1016/j.artint.2014.07.012`):** `CR=10`, `OCv2=9`, `OA W2162274427 c=20`, **`S2 200/22 next=None`** (all 22 entries inspected; note `best_oa_location.pdf_url=None`, no OA PDF recovered).
   - **`LPAR 2008` (`10.1007/978-3-540-89439-1_40`):** `CR=4`, `OCv2=5`, `OA W1580419439 c=10`, **`S2 200/15 next=None`** (all 15 inspected).
   - **`TOCL 2013` (`10.1145/2480759.2480765`):** `CR=6`, `OCv2=7`, `OA W2055865360 c=12`, **`S2 200/19 next=None`**.
   - **`ACM CSUR 2017` (`10.1145/3038927`):** `CR=53`, `OCv2=58`, `OA W2412677651 c=127`, `S2 200/60 (next=60)`.
5. **`.src` Scans via `tools/arxiv_fetch.py eprint` (`11` arXiv citers, incl. `CSUR 2017` & `2025–2026`!):**
   - **`1606.00133` (*ACM CSUR 2017*, `1,131,615 B`):** explicitly cites `[KPWZ10]`: *"connectedness constraints can increase complexity up to PSpace [KPWZ10]"* (`0` `RCC8cc` NP-completeness claim).
   - **`1110.4034` (*TOCL 2013*, `81,200 B`):** only treats `\cBc`, `\cBCc`, `\cBci`, `\cBCci` in $\mathbb{R}^n$ ($n \ge 2$; `0` `RCC8cc` / binary $c^{\le k}$ over $\mathrm{RC}(\mathbb{R})$).
   - **`2606.31880` (*AiML 2026*, `53,459 B`):** metric-space modal connectedness logics (`RCC-2008`/`RCC-2010` cited in passing).
   - **`2503.08691` (*NDJFL 2025*, `15,751 B`):** nondefinability of interior-connectedness via contact relation (`0` complexity hits).
   - **`1609.06513` (`3.06 MB`), `2204.08374`, `1901.10367`, `1807.02868`, `1802.08187`, `1104.0219`, `1110.2726`:** **`0` hits** on $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R}))$ or binary $c^{\le k}$.
6. **HAL / HexagonMath (`User-Agent`) / GitHub (quoted + unquoted) / WRS / `search_web`:**
   - `HAL`: `4/4` → `0`. `HX`: `3/3` → `0`.
   - `GH_i`: `1003.5399`=0, `RCC8cc`=0, `"component counting" RCC8`=0, `RCC-8cc`=19 (unrelated `cuspatial`/JS/etc. FPs), `Kontchakov RCC8`=4 (`atlas-lean` `#53465`, `#33995`, `#29675`, `#11221` — regular closed frames / dynamic topo / Euclidean connectedness).
   - `WRS` / `search_web` (2010–2026): `0` hits proving $\mathrm{Sat}(\mathcal{RCC}\text{-}8cc, \mathrm{RC}(\mathbb{R})) \in \mathrm{NP}$.

## Disclosed Residuals for Gate 3
1. **CRITICAL for Gate 3 transparency:** **`AIJ 2014` (`10.1016/j.artint.2014.07.012`) PDF is paywalled/bronze OA (`pdf_url=None`)** — not directly read here (`PROOF.md` already credits *AIJ 2014* for `RCC8^c` over $\mathrm{RC}^+(\mathbb{R})$, and distinguishes binary component counting `RCC8cc`, which is the main claim; still, verify exact *AIJ 2014* scope if an institutional/author copy is found!).
2. Non-arXiv / paywalled citers inspected by title only: `10.1080/10095020.2025.2522144`, `10.1007/978-3-642-34359-9_12`, `10.1109/APSEC51365.2020.00025`, `10.1093/jigpal/jzy016`, `10.1145/3703918`, `10.3390/ai5020039`, `10.1007/s11225-020-09923-0`, `10.1007/s11225-019-09845-6`.
3. `CSUR 2017` `S2` returned first `60/127` (`next=60`). `OA filter=cites:` in `HTTP 429` cooldown until `~2026-12-22T04:40Z`. `ECCC`/`DBLP` not bypassed.
