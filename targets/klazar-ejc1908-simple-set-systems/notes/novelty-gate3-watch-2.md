# Gate 3 Final Independent Novelty Audit — `klazar-ejc1908-simple-set-systems`

- **Auditor:** `watch-2` (independent: `watch-1` ran Gate 2 `#4295`)
- **UTC window:** `2026-12-26T11:40:44Z` – `2026-12-26T11:43:08Z`
- **Target:** Martin Klazar, *"Counting set systems by weight"*, *The Electronic Journal of Combinatorics* **12** (2005), #R11, §3, p. 7 (**21.8y**, `doi:10.37236/1908`, `arXiv:math/0404217v1`, `ejc:v12i1r11`).
- **Verdict:** **`PASS`** (clear for final publication). `TARGET.md`, `PROOF.md`, `AUDIT.md`, and `verify.py` NOT modified.

## 1. Canonical VoR, Workspace & Errata Verification

- **E-JC landing (`https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r11`):** HTTP `200`, published `2005-02-14`, DOI `10.37236/1908`, `0` errata/corrigenda/retraction.
- **Canonical VoR PDF (`.../v12i1r11/pdf`):** `8` pp., `111,517` B, `20,368` UTF-8 B, `19,671` chars, SHA-256 `928a94a8a8d35c2050fee022d3b4df8ac25599d6b4d79b199ac6aef971b279a9` (exact match to `TARGET.md`). Visually verified pp. 1 and 7 (`page_image`, `medium`): verbatim definitions ($h'_n, h''_n, h'_{k,n}, h''_{k,n}$), $h''_n = F_{0111}(n)$, $h'_n = F_{0011}(n)$, and §3 p. 7 open question match `TARGET.md`.
- **Workspace dedup (`3,281` `targets/*/TARGET.md`, `300` `CONTESTED.md`):** `0` sibling/duplicate targets; `CONTESTED.md` absent (`False`).

## 2. All 12 Mandatory Registries, Citation APIs & Local Snapshots

- **`Semantic Scholar`:**
  - `DOI:10.37236/1908`: HTTP `200`, `10/10` citers (identical to G2, all unrelated/checked).
  - `ARXIV:math/0404217`: HTTP `200`, `10/10` citers (identical list).
  - `ARXIV:math/0510155` (CPS 2006): HTTP `200`, `6/6` citers (identical to G2, all unrelated/checked).
- **`Crossref`:** `10.37236/1908` HTTP `200`, `refby=4`, `update-to=None`, `relation={}`.
- **`OpenCitations v2`:** `10.37236/1908` (`5`), `10.37236/1111` (`2`), `10.1088/1742-6596/42/1/007` (`3`) — all unchanged from G2.
- **`Zenodo` (CLOSED G2 timeout!):**
  - `"F_0011" "F_0111"`: **HTTP `200`, `total=0`** (closed `watch-1` G2 timeout residual!).
  - `"0404217" OR "37236/1908" OR "Counting set systems by weight"`: HTTP `200`, `total=0`.
  - `"Klazar" "set systems"` (`size=25`): HTTP `200`, `total=56`; checked top `25` titles (`10` set-system hits including `25439171`, none addressing Klazar's $h'_{k,n}/h''_{k,n}$ or $F_{0011}/F_{0111}$ ratio).
- **`DataCite` (incl. deleted Zenodo):** `10.37236/1908` `404`; `"simple set systems" weight Klazar` `total=0`; `"F_0011" OR "F_0111" OR "0404217"` `total=4` (unrelated Nakala/GBIF items); `"Counting set systems by weight"` timed out once (already closed in G2 as self `10.48550/arxiv.math/0404217`).
- **`HAL`:** `0/0` (`200`).
- **`Figshare` (`api.figshare.com`):** `200`, unrelated noise (`10` hits each).
- **`HexagonMath` (`/api/v1/works?q=`):** `200` (`"simple set systems"` = `0`; `"Klazar"` = `1`, `2612.07353`, forbidden sequence saturation — unrelated).
- **`LeftToSolve` (`/api/search?q=`):** `200` (`"Klazar"` = `1` Keith numbers; `"simple set systems"` = `21` unrelated, top `oeis-a368096`).
- **`GitHub Issues`:** `"37236/1908" OR "0404217" OR "v12i1r11"` (`4` hash noise), `"Counting set systems by weight" OR "F_0011"` (`16` unrelated PR noise, top 6 inspected).
- **`arXiv API`:** `"Counting set systems by weight"` = `1` (self `math/0404217v1`); `"F_0011" OR "F_0111"` = `0`; `Klazar AND "set systems" AND weight` = `1` (self).
- **`isitsolved.com` (`tools/isitsolved_watch.py query --no-fail`):** `0404217`/`0510155` = `0`; `klazar` = `1` (Keith numbers); `simple set systems`/`set partitions` = unrelated.
- **Local sweeps:** `tools/novelty_grep.py` (`6` lines across `6/808` files — Keith numbers + `2612.07353` Klazar saturation), `palomar_168.xml` (`0011`/`0111` = `PALOMAR-2026-12-25-00011x` IDs only), `FMS 148` (`0` relevant), `WATCHLIST.md` (`0`), `mathdiscoveries.org/sitemap.xml` (`200`, `0` hits).
- **`OEIS` (added G3 check):** **`A116539`** ($h'_n = 1, 1, 2, 7, 28, 134, 729, \dots$) and **`A116540`** ($h''_n = 1, 1, 3, 10, 41, 192, 1025, \dots$) checked via live JSON API (`A116539(23)/A116540(23) \approx 0.8275`, consistent with $1 - O((\log n)^2/n)$); no resolution cited.
- **`search_web` (`12` exact queries):** covered `Klazar`, `v12i1r11`, `10.37236/1908`, `0404217`, `0510155`, `F_{0011}`/`F_{0111}`, `Cibulka`/`Kynčl`/`Marcus`/`Tardos`/`Balogh`/`Bollobás`/`Morris`, `A116539`/`A116540`, and 2023–2026 follow-ups (`0` prior resolutions).

## 3. Full-Text OA PDFs Scanned in Gate 3 (Swift `PDFKit`)

| File | Pages | PDF Bytes | UTF-8 Bytes | Chars | SHA-256 |
|---|---:|---:|---:|---:|---|
| `vor.pdf` (VoR *E-JC* 12 #R11) | 8 | 111,517 | 20,368 | 19,671 | `928a94a8a8d35c2050fee022d3b4df8ac25599d6b4d79b199ac6aef971b279a9` |
| `vor_arx.pdf` (`arXiv:math/0404217v1`, **new in G3**) | 10 | 144,008 | 20,662 | 19,957 | `b1d14549b5063dd41a1c0be4bf82ec411714915ab6e8b200451e75df42e49439` |
| `cps06.pdf` (`arXiv:math/0510155`, re-verified) | 24 | 221,665 | 34,075 | 33,052 | `6d31dc6894c133490c0e627c1527514f1d04e6ea42b3546d665dae8bcbfc8b9e` |
| **G3 Non-VoR Total (`2` distinct PDFs)** | **34** | **365,673** | **54,737** | **53,009** | — |

- Combined deduplicated G2 (`9` PDFs, `159` pp., `2,049,109` pdf B) + G3 (`vor_arx.pdf` new): **`10` distinct non-VoR OA PDFs, `169` pp., `2,193,117` pdf B** (all clean). `cps06.pdf` §6 p. 21 re-confirmed verbatim leaving $F_{0011}(n)/F_{0111}(n) \to 1$ open.

## 4. Disclosed Residuals

- `OpenAlex` skipped (daily IP `HTTP 429`).
- `zbMATH Open API`: DOI query timed out (`15s`), title query returned `446` B non-JSON (HTTP error response).
- `DataCite`: `"Counting set systems by weight"` timed out once (already confirmed self-only in G2).
- `Zenodo` `"Klazar" "set systems"` entries 26–56 and `GH_2` entries 7–16 not individually inspected; paywalled S2 citers (`j.jcta.2013.05.001`, `j.tcs.2015.05.021`, `10.1017/9781108277457.014`, `10.1016/j.disc.2006.11.054`) and `DBLP`/`ECCC`/`hal.science` UI / MathSciNet / GS carry over from G2.
- Temporary directory `/tmp/kla_g3/` deleted.
