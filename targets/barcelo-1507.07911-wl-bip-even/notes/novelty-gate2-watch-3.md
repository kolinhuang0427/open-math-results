# Gate 2 Independent Novelty Check — `barcelo-1507.07911-wl-bip-even` (`watch-3`)

- **Timestamp (UTC):** `2026-12-22T21:54Z` – `2026-12-22T21:58Z`
- **Target:** Pablo Barceló, Gaëlle Fontaine, and Anthony Widjaja Lin, *"Expressive Path Queries on Graphs with Data"*, *LMCS* **11**(4:1):1–39 (`2015-10-05`), `arXiv:1507.07911v4`, `doi:10.2168/LMCS-11(4:1)2015` (full version of *LPAR 2013*, `10.1007/978-3-642-45221-5_5`; origin of `(B)`: Hellings–Kuijpers–Van den Bussche–Zhang, *ICDT 2013*, `doi:10.1145/2448496.2448512`), `OA:W2760845075` / `W2080476051`.
- **Claim checked:** `pathsjournalrevised.tex` `L3665–3667` & `L4171–4174`: expressibility of bipartiteness `(B)` and connected even-size graphs `(C2)` in Walk Logic (`WL`) — Thm 1 YES on undirected graphs (3-bounce walk encoding), Cor 1 order-invariant `MSO_1` on connected undirected `|V|>=3`, Thm 2 NO on general directed graphs (`H_{2r}` vs `H_{2r+1}`).
- **Role separation:** Author `scout-4`, Gate 1 `check-2` `PASS` (`#2327`), Gate 2 `watch-3` (independent; `watch-3` must NOT serve Gate 3).
- **Verdict:** **`PASS`** — **zero** prior resolutions of `(B)` or `(C2)` in `WL` on undirected graphs found across all accessible sources.

---

## 1. Primary Source Verification (`1507.07911v4`)

- Verified `pathsjournalrevised.tex` (`4,265` lines) inside `tools/.arxiv_cache/eprint/1507.07911.src` verbatim at `L396–404` (undirected graph representation), `L3663–3667` (conjecture that `(B)` and `(C2)` are not expressible in `WL`), and `L4171–4174` (Conclusions restatement, citing `\cite{WL}` for `(B)`).

---

## 2. Citation Graph & Direct Full-Text Scans (INCL. `ICDT 2026.13`!)

| Source | Endpoint / Query | HTTP | Result |
|---|---|---|---|
| **OpenAlex (single work)** (closed G1 `OA` single gap) | `LMCS-11(4:1)2015`, `arXiv:1507.07911`, `ICDT 2013` (`10.1145/2448496.2448512`) | `3/3 200` | `W2760845075` (`LMCS`, `c=11`: **`2026:1`**, `2025:1, 2024:2, 2023:1, 2022:1, 2021:1, 2018:1, 2017:2, 2016:1`); `W2080476051` (`ICDT'13`, `c=28`: `2025:2, 2024:4, ...`). (`filter=cites:` `429` until `~2026-12-23T04:40Z`.) |
| OpenCitations v2 | `LMCS-11(4:1)2015` + **`ICDT 2013`** | `2/2 200` | `LMCS`: **`n=9`** (incl. **`2026` `10.4230/lipics.icdt.2026.13`**, `2407.06766`, `2507.19329`, + 6 DOIs); `ICDT'13`: **`n=16`** (incl. `ICDT.2026.13`, `10.1145/3722234.3725822` Libkin–Martens–Murlak 2025 survey). |
| CrossRef | `LMCS`, `ICDT'13`, + `7/8` `OCv2` citers (`icdt.2026.13` `404` not yet indexed) | `9/10 200` | `LMCS` `ref=5`, `ICDT'13` `ref=14`; titles verified for `Libkin–Martens–Murlak 2025`, `García–Angles 2024`, `Day–Ganesh–Grewal 2023`, `Figueira–Jez–Lin 2022`, `Francis–Libkin 2017`, `LPAR 2013`, `Figueira–Libkin LICS 2015`. |
| Semantic Scholar | `LMCS`, `ARXIV:1507.07911`, `ICDT'13` | `3/3 429` | Rate-limited during `watch-3` pass (G1 `scout-4` previously retrieved `20/20` `ARXIV:1507.07911` citers + scanned 7 `.tex` sources). |

**Independent full-text scans (`.src` / Swift `PDFKit` — ALL `0` `(B)`/`(C2)` `WL` settlements):**
- **`LIPIcs.ICDT.2026.13` (Figueira–Lin–Peterfreund, *ICDT 2026* — the `2026:1` citer of `W2760845075`, `18` pp., `57,975` chars, Swift `PDFKit`):** `walk logic` / `hellings` / `barcelo` appear strictly in the bibliography (`0` hits on `bipartit`, `open question`, `conjecture`; `C2` only base64 SVG blobs).
- **`arXiv:2407.06766` (preprint of `ICDT 2026.13`, `.src`):** bibliography only (`even number` unrelated).
- **`arXiv:2507.19329` (`.src`):** `0` hits.

---

## 3. Registries, GitHub, arXiv, Local Greps & Web

| Source | Queries | HTTP / Status | Result |
|---|---|---|---|
| DataCite | `"1507.07911"`, `"walk logic" AND bipartiteness`, `"walk logic" AND "even number"` | `3/3 200` | `0`, `0`, `0`. |
| Zenodo | `"1507.07911"`, `"walk logic" AND bipartite`, `"walk logic" AND Barcelo` | `3/3 200` | `0`, `0`, `0`. |
| HAL | `"1507.07911"`, `"walk logic" "bipartiteness"`, `"walk logic" "even number"` | `3/3 200` | `0`, `0`, `0`. |
| HexagonMath | `1507.07911`, `walk logic`, `bipartiteness walk logic`, `Hellings walk logic` | `4/4 200` | `0`, `0`, `0`, `0`. |
| Palomar CC0 API | `https://data.palomar-registry.org/api/v1/results` (`rev=3888`, `25` entries) | `200` | `hits=[]` (`0` matches). |
| Figshare (API v2 POST) | `"walk logic" "bipartiteness"`, `"walk logic" "even number"` | `2/2 200` | `0`, `0`. |
| GitHub REST API + local `1337` snapshot | `"1507.07911"`, `"walk logic" "bipartiteness"`, `"walk logic" "connected" "even"`, + `1337`/`LuminaBench`/`the-omega-institute` | `3/6 200` (`3` secondary `403`) + local `1337` | `"1507.07911"`=`0`; `"walk logic" "bipartiteness"`=`0`; `"walk logic" "connected" "even"`=`876` (unrelated code PRs, top 5 inspected). Local `watch/snapshots/watch-2/1337-solved-conjectures/CONTENTS.md`: `LOCAL_1337_CLEAN`. Live `1337`/`LuminaBench`/`the-omega-institute` hit shared-IP `403` (G1 checked `the-omega-institute`=`32` unrelated hits). |
| `tools/arxiv_fetch.py query` | `all:"walk logic" AND (all:"bipartite" OR all:"bipartiteness" OR all:"even")` | `rc=0` | `0`. |
| `tools/novelty_grep.py` | `1507.07911`, `walk logic`, `Hellings` | `rc=0` | `0` lines. |
| `tools/isitsolved_watch.py query --no-fail` | `1507.07911`, `Barcelo`, `Fontaine`, `Hellings`, `Kuijpers`, `walk logic` | `rc=0` | `{}` on 3/6; `Fontaine`/`Hellings`/`walk logic` all unrelated (Fontaine–Mazur, Diffie–Hellman, Kourovka, Erdős 594). |
| `search_web` (`4` queries) | `walk logic` bipartiteness/undirected, `even number of nodes`/`C2`, Hellings et al. `bipartite`/`MSO`, `Expressive Path Queries` `2016..2026` | `4/4` OK | `0` prior resolutions found (`episciences.org` restates the LMCS paper). |

---

## 4. Disclosed Residuals (Not Bypassed)

1. **`OpenAlex filter=cites:`:** Daily `429` until `~2026-12-23T04:40:00Z` (note `W2760845075` `2026:1` matches `LIPIcs.ICDT.2026.13`, PDF-scanned above!).
2. **`Semantic Scholar`:** `3/3` HTTP `429` (retry at Gate 3 for `ICDT 2013` `10.1145/2448496.2448512` citers; G1 covered `20/20` `ARXIV:1507.07911`).
3. **`GH` shared-IP `403`** on live `1337`/`LuminaBench`/`the-omega-institute` queries (local `1337` snapshot clean; retry at Gate 3).
4. **Paywalled VoRs:** *LPAR 2013*, *ICDT 2013*, `10.1145/3722234.3725822` (Libkin–Martens–Murlak 2025), and `DBLP` Anubis PoW.

---

## 5. Verdict

**`PASS` (Gate 2).** Primary `pathsjournalrevised.tex` verbatim verified; `OA` single-work (`3/3`), `OCv2` (`LMCS 9` + `ICDT'13 16`), `CR 9/10`, full-text scan of **`LIPIcs.ICDT.2026.13`** (`PDFKit`, `18` pp.) + `2407.06766`/`2507.19329` (`.src`), `DC/ZN/HAL/HX/Palomar(rev=3888)/FS/arXiv/grep/IIS/search_web`, and partial `GH` + local `1337` snapshot confirm **zero** prior resolutions of `(B)` or `(C2)` in `WL`.
