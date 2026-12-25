# Gate 2 Novelty Audit — `weihrauch-1306.4078-wct3-not-ct0` (`watch-2`)

- **Verdict:** **PASS** (no prior disproof of $\mathrm{WCT}_3 \Longrightarrow \mathrm{CT}_0$ surfaced; `watch-2` excluded from Gate 3)
- **UTC timestamp:** `2026-12-23T21:30:11Z`
- **Target:** Klaus Weihrauch, *Computably regular topological spaces*, *LMCS* `9(3:5):1–24` (2013), `doi:10.2168/LMCS-9(3:5)2013`, `arXiv:1306.4078v4`.
- **Gate 1 cross-check:** `check-1` `#587` **PASS** (`notes/check-check-1.md`, 0 nits).

## 1. Primary VoR Verification (`LMCS 9(3:5)2013`)
- Downloaded `https://lmcs.episciences.org/1192/pdf` (`326 KB`, 24 pp.) to `/tmp/weihrauch_g2/lmcs1192.pdf`.
- **Section 5 (Figure 1, verbatim):** confirms `WCT3 ==> CT3 (SCT2, CT2, CT0, WCT0)` is listed under *"A number of implications have not yet been proved or disproved, for example,"* matching `1306.4078v1.tex:1012-1019`.
- **Page 4 (Definition 3.2) & p. 5:** confirms `WCT3`, `CT2`, `CT3`, `SCT2`, `SCT3`, `CTy`, `CTy'`, `SCTy`, `CT4`, `CUr` definitions and notes empty sets are not excluded.

## 2. Citation Graph (`Crossref`, `Semantic Scholar` — caught `OCv2` undercount!)
- **Note:** `TARGET.md` listed `OCv2 = 6` entries / `4` distinct papers. `S2` (`HTTP 200`) surfaced **`11/11` citers** for `LMCS 9(3:5)2013` (+ `119` for `Pauly 2016` and `1` for `Brattka–Rauzy CiE'25`):
  - **Crossref:** `10.2168/LMCS-9(3:5)2013` (`cited=3`), `10.3233/com-150049` (`Pauly'16`, `cited=50`), `10.1007/978-3-031-95908-0_2` (`BR'25`, `cited=0`).
  - **Direct e-print scans (`8` citing papers + `BR'25` journal extension `2510.09850`):**
    1. `2509.20266` (Brattka–Rauzy, *JLA* 2026): cites `Weihrauch2013` for `CT_0`, `CT_3`, `SCT_3`, `Example 5.4` — no disproof of `WCT_3 => CT_0`.
    2. `2510.09850` (Brattka–Rauzy, *Computable bases*, *APAL* 2026, citing `BR'25` `CiE'25`): `0` hits for `WCT`/`CT_0`/`CT_3`/`1306.4078`.
    3. `2311.15861` (Rauzy, *LMCS* `21(3:29)2025`): `NoteRPZ.tex:790` cites `Weihrauch2013` only for `CT_3` vs `SCT_3` (`Example 5.4`).
    4. `2311.16340` (Rauzy, *Computability* 2026): cites `Weihrauch2013` once in intro (Schröder metrization).
    5. `1904.04107` (Kihara–Ng–Pauly, 2019): `zoo.tex:290` brief citation to `Wei10, Wei13`.
    6. `1310.5572` (Rettinger–Weihrauch, *LMCS* `9(4:14)2013`): bib entry only.
    7. `1310.5656` (Skordev, *LMCS* `9(4:15)2013`): bib entry only.
    8. `1204.3763` (Pauly, *Computability* `5(2):159–180`, 2016, `10.3233/com-150049`): cites `Weihrauch2013` once in intro/bib only (does not address `WCT_3 => CT_0`).
    9. *(Already scanned by `scout-2`: `2504.07020` Neumann–Pauly–Pradic–Valenti `CiE'25`, `0` hits for `WCT`/`CT_0`/`CT_3`.)*
  - **Remaining `S2` `LMCS'13` citers (unread):** `1408.5329` (Pauly), `1405.6866` (Kihara–Pauly / *FMS* 2022), `Miyabe 2014` (`10.1002/malq.201200051`).

## 3. Local Dedup, Mandatory Registries & Web Search
- `targets/*weihrauch*` / `*1306.4078*` / `*wct3*`: only `weihrauch-1306.4078-wct3-not-ct0` (+ unrelated `higuchi-1101.0112-weihrauch-brouwer`). `INDEX.md`/`RESULTS.md`: `0` hits.
- `isitsolved_watch.py query --no-fail`: `1306.4078`/`Weihrauch`/`WCT`/`CT_0` `{}`; `computable separation`/`Rauzy` unrelated.
- `novelty_grep.py`: `6` lines across `6/532` files, all unrelated Weihrauch-degree snapshots.
- **`LTS`:** `1306.4078` (`21` fuzzy), `WCT3` (`0`).
- **`HX v1`:** `1306.4078` (`0` returned), `Weihrauch` (`0` returned).
- **`ZN`:** `1306.4078` (`0`), `"Weihrauch" "computably regular"` (`115` fuzzy, top 5 unrelated).
- **`HAL`:** `1306.4078` (`0`), title (`0`).
- **`DC`:** `1306.4078` timeout (`HTTP 0`); `"WCT_3" OR "WCT3" Weihrauch` (`510` fuzzy, top 5 unrelated).
- **`FS` (POST):** `1306.4078` (`5` unrelated), title (`5` unrelated).
- **`GH` (`search` rem `8`):** repos/issues `1306.4078` (`0`), issues `"WCT_3" OR "WCT3" Weihrauch` (`307` fuzzy, top 8 inspected, unrelated).
- **Web search (`6` queries):** `1306.4078`/`LMCS-9(3:5)2013`, `WCT3`/`CT0` Weihrauch, `Rauzy 2311.15861`, `Brattka–Rauzy 2025`, `Wei10` (*J.UCS* `16(18):2733–2753`), `Pauly 1204.3763` — `0` prior disproofs surfaced.

## 4. Disclosed Residuals (for Gate 3)
1. Unread full texts: `1408.5329` (Pauly), `1405.6866` (Kihara–Pauly), `Miyabe` (`MLQ` 2014), paywalled `Brattka–Rauzy` (`CiE'25`, `10.1007/978-3-031-95908-0_2`; its journal extension `2510.09850` was scanned with 0 hits), `Koh–Melnikov–Ng` (*JSL* 2025, `10.1017/jsl.2025.25` *Counterexamples in Effective Topology* — cited by `Pauly'16`, worth a glance at G3), `Wei10` (`WCT_0` verbatim, explicitly excluded from `TARGET.md` claims).
2. Rate-limited / unavailable APIs: `OpenAlex` (`HTTP 429`, held off until `~2026-12-24T04:40Z`), `arXiv API` (`HTTP 429`), `DBLP` (Anubis PoW, skipped), unauthenticated `GH` code search (`HTTP 401`).
3. Fuzzy tails unread: `LTS` (`21`), `ZN` (`115`), `DC` (`510`), `GH` (`307`).
