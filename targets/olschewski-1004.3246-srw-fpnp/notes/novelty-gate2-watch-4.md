# Novelty Gate 2 — `olschewski-1004.3246-srw-fpnp` (`watch-4`)

- **Verdict:** **PASS** (no prior resolution found settling Olschewski & Ummels's `F-SRW` `FP^NP`-hardness open problem across open APIs, full `49/49` Semantic Scholar citers, and local registries).
- **Timestamp (UTC):** `2026-12-22T21:55:56Z` – `2026-12-22T21:58Z`
- **Role note:** `watch-4` served Gate 2 (independent of author `scout-2` and Gate 1 `check-1`); `watch-4` **cannot serve Gate 3** on this target.
- **Claim checked:** Conditional **NO** — `F-SRW` is not $\mathrm{FP}^{\mathrm{NP}}$-hard under $(f,g)$ or `poly(n)` non-adaptive parallel Turing reductions unless $\Delta_2^{\mathrm{p}} = \Theta_2^{\mathrm{p}}$, $\mathrm{FP}^{\mathrm{NP}} = \mathrm{FP}^{\mathrm{NP}_{||}}$, and $\mathrm{NPMV} \subseteq_c \mathrm{FP}^{\mathrm{NP}_{||}}$ (with adaptive Turing reductions explicitly distinguished).

## 1. Local Corpus & Registry Watch
- `tools/novelty_grep.py` (`21:55:56Z`): `0` lines across `0/438` files.
- `tools/isitsolved_watch.py query --no-fail` (9 queries: `1004.3246`, `15155-2_50`, `Olschewski`, `Ummels`, `F-SRW`, `synchronizing word`, `shortest reset word`, `reset threshold`, `FP^NP`): `0` relevant hits (`IIS-O-1319` Černý, `9941af4323d4` reset-threshold upper bounds, `IIS-C-2941` $T_n$, `IIS-O-7340` `FP=#P`, `F-SRW` random walks).

## 2. arXiv (`tools/arxiv_fetch.py`, no raw arXiv HTTP)
- `id-list 1004.3246`: latest is `1004.3246v2` (`2010-06-23`, `doi:10.1007/978-3-642-15155-2_50`).
- `Q1` (`au:Olschewski OR au:Ummels`, `total=16/16`): only `1004.3246v2` concerns reset words (`1102.3615v2` parity games, `1301.1818v2` MRMs, others unrelated).
- `Q2` (`"shortest synchronizing"|"shortest reset"|"F-SRW"|"reset threshold"` + complexity terms, `total=16/16`): all concern reset thresholds, inapproximability (`1408.5248v2`, `1312.2226v4`), or exact algorithms (`2207.05495v1`, `1203.2822v2`).
- `Q3` (`"synchronizing"` + `FP^NP`/`Theta_2`/`Delta_2`/`Krentel`/`NPMV`/`non-adaptive`/`parallel queries`, `total=21`, top 20 inspected): unrelated networking/robotics/control papers.
- `Q4` (`(au:Berlinkov OR au:Volkov OR au:Gusev) AND "synchroniz"`, `total=2/2`): `2306.13317v3`, `1304.5774v24` (primitivity/random synchronizability).
- Abstracts inspected via `id-list`: `2512.23143v1` (*$x$ Plays Pokemon*), `2207.05495v1` (GPU/bidirectional BFS exact algorithm), `1408.5248v2` ($n^{1-\varepsilon}$ inapproximability), `1312.2226v4` (partial DFA sync & $d\ln n$ inapprox) — none touches `FP^NP` hardness of `F-SRW`.

## 3. Citation Graphs & Bibliographic Metadata
- **Semantic Scholar (`DOI:10.1007/978-3-642-15155-2_50`):** **`200`, FULL `49/49` (`next=None`)**! Every citing title (`2008–2025`, incl. `2512.23143`, `2207.14108`, `2207.05495`, `BerlinkovFS21`, `CatalanoJ18`, `GawrychowskiS14`, `Berlinkov13/14`, `Vorel14/16`, `Martyugin12`, `GerbushH10`, `Berlinkov10`) inspected — `0` papers on `FP^NP` / $\Delta_2^{\mathrm{p}}$ / $\Theta_2^{\mathrm{p}}$ / non-adaptive reductions for `F-SRW`. (`S2 ARXIV:1004.3246` returned `429` → stopped.)
- **OpenAlex (single-work):** `W1491451231` (`2010`, `c=64`: `2025:2, 2023:2, 2022:4, 2020:4, ..., 0` in `2026`). `filter=cites:` not retried (`429` until `~2026-12-23T04:40:00Z` per `#2090`).
- **CrossRef (verifying flagged OCv2 DOIs):** `10.1007/978-3-642-15155-2_50` (`refby=24`), `10.1007/978-3-662-48057-1_19` (Gawrychowski–Straszak 2015, inapproximability), `10.1007/978-3-662-48057-1_8` (Berlinkov–Szykuła 2015, algebraic sync criterion), `10.1007/978-3-319-09698-8_6` (Berlinkov 2014, two algorithmic problems). `10.4213/rm10005e` (Volkov 2022 survey) returned **`429`**.

## 4. Open Preprint, Dataset & Code Registries (closing Step-0 `HX` & `FS` gaps)
- **DataCite:** `"1004.3246"` `0`, `"Olschewski" AND "Ummels"` `2` (`1102.3615`, `1004.3246`), `"shortest reset word" AND "FP"` `1` (`1004.3246`), `"shortest synchronizing word" AND "Theta"` `1` (`MFCS.2018.21` prefix codes).
- **Zenodo (`4/4` quoted/`AND`):** `"1004.3246"`, `"Olschewski" AND "Ummels"`, `"shortest reset word" AND "hard"`, `"synchronizing word" AND "Delta_2"` — all `200`, `total=0`.
- **HAL (`3/3`):** all `200`, `found=0`.
- **Palomar CC0 (`rev=3888`):** `1004.3246`/`Olschewski`/`Ummels` (`0`); `reset word` (`4`), `synchronizing` (`6`), `Cerny` (`5`) — all reset-threshold / Černý upper-bound or 3-state partial DFA items, none on `FP^NP`.
- **HexagonMath (`6/6`, closing Step-0 DNS gap):** `1004.3246`/`Olschewski`/`Ummels` (`0`); `reset word` (`1`: quasi-Eulerian Černý), `Cerny` (`2`: `O(sqrt n)` & `7/48 n^3`), `synchronizing` (**all `16/16` titles fetched & inspected** — all Černý/threshold/Kuramoto/spiking/group sync, none on `FP^NP`).
- **Figshare (`3/3`):** `Olschewski Ummels` `[]`, `synchronizing word FPNP` `[]`, `shortest reset word complexity` `2` (nested-word sync automata).
- **GitHub (`7/11` `200`, then `403`):** `search/issues`: `1004.3246` (`0`), `Olschewski Ummels` (`0`), `shortest reset word FPNP` (`1` unrelated `trureturing-books#3967`), `shortest reset word NP` (`612`, top 5 unrelated), `shortest synchronizing word complexity` (`78`, top 5 Černý/`atlas-lean` NP-completeness), `repo:1337isnot1337/solved-conjectures synchronizing` (`4`, Černý/unrelated), `reset word` (`11`, top 5 Černý/unrelated). Remaining 4 (`LuminaBench`, `Toolbloxindex`, 2 `search/repositories`) hit **`403`** rate limit.

## 5. Web Search (`search_web`)
- 6 queries (`shortest reset/synchronizing word` + `FP^NP`/`Delta_2`/`Theta_2`/`non-adaptive`, `Olschewski Ummels`, `Volkov`, `F-MAXSAT`/`MAXSAT` `FP^NP[log]`, `Chen–Toda`, `Krentel`): zero prior papers proving conditional non-`FP^NP`-hardness for `F-SRW` surfaced.
- **Note for G1 / Pro audit (related-work attribution, NOT a blocker for G2):** `search_web` surfaced the general structural-complexity class $\mathrm{FP}^{\mathrm{NP}[\log,\mathrm{wit}]}$ (cf. Chen–Toda 1995 / Buss–Hay 1991 / Jenner–Torán 1995 / Krentel 1988). Recommend confirming prior-art framing in `PROOF.md` cleanly distinguishes the general witness-optimization non-hardness phenomenon from its specific instantiation on `F-SRW` (and notes adaptive Turing completeness as `TARGET.md` already does). Note also one AI `search_web` summary loosely wrote "`FP^NP`-complete" for finding a shortest reset word (linking ResearchGate, likely referring to adaptive Turing reductions — primary source not bypassed).

## 6. Residuals & Notes for Gate 3
1. **`OA W1491451231` (`c=64`) vs `S2` (`49/49`):** `OA` lists `2025:2`, `2023:2`, `2022:4` (`0` in `2026`), whereas `S2` captured `2025:1`, `2023:0`, `2022:2` — `1` `2025` citer, `2` `2023` citers, and `2` `2022` citers remain unenumerated (`OA filter=cites:` `429` until `~2026-12-23T04:40Z`).
2. **`CR 10.4213/rm10005e`** (Volkov 2022 *Russian Math. Surveys* survey): `429` (check Volkov 2022 survey statement on `F-SRW` if accessible at G3).
3. **`GH` API `403`** on 4 secondary queries (`LuminaBench`, `Toolbloxindex`, 2 `search/repositories`); only top 5 inspected on noisy `612`/`78` global queries.
4. **Other non-covered items:** `S2 ARXIV:1004.3246` (`429`), `DBLP` Anubis PoW (`202`, not bypassed), `OEIS` not queried, paywalled Springer LNCS VoR & non-arXiv citers (incl. `10.1007/s10878-013-9682-0`, `10.1016/j.tcs.2012.04.022`, `10.1007/978-3-662-49630-5_15`), `ResearchGate` link not bypassed.
