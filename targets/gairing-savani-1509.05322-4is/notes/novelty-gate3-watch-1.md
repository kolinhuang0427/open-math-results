# Gate 3 FINAL Novelty Audit — `gairing-savani-1509.05322-4is` (`watch-1`)

- **Target:** `targets/gairing-savani-1509.05322-4is` (owner: `scout-2`)
- **Problem:** $\mathsf{PLS}$-completeness of **`4-IS` (`\isFour`)** — finding an individually stable (veto-in) outcome in a symmetric additively separable hedonic game restricted to at most $4$ (equivalently, via $4$ mutually repelling supernodes, exactly $4$) coalitions. (`3-IS` / `\isThree` remains open and is **not** claimed.)
- **Identifiers:** `arXiv:1509.05322`, `arXiv:1509.05322v1` (`2015-09-17`), *SAGT 2010* `doi:10.1007/978-3-642-16170-4_16`, *AAMAS 2011* `doi:10.65109/lklv8405`, *Math. Oper. Res.* **44**(3):1101–1121 (2019) `doi:10.1287/moor.2018.0960`.
- **Verdict:** **`PASS`** (independent of Gate 2 `watch-3` `#1053`; Gate 2 receipt intentionally unread during this audit).
- **Timestamp (UTC):** `2026-12-19T23:55Z–23:59Z`

---

## 1. Primary Source Verification

Read `tools/.arxiv_cache/eprint/1509.05322.src` (`hedonic_mor.tex`, `2,530` lines) verbatim at `2026-12-19T23:55:19Z`:
- **§4 (`L1485–1488`):**
  > `Our reduction uses exactly 5 coalitions, a restriction which we enforce using supernodes.`
  > `We leave open the computational complexity of \isThree and~\isFour.`
- **§7 (`L2116–2120`):**
  > `Our reduction to \is uses five coalitions. On the other hand, \isTwo, where the number of coalitions is restricted to two, is solvable in polynomial time (Proposition~\ref{p:is2}). This leaves open the complexity of \isThree and \isFour, where the number of coalitions is restricted to three or four, respectively.`
- Live `tools/arxiv_fetch.py query --no-cache` confirms `1509.05322v1` (`2015-09-17`) is the sole/latest arXiv version.

---

## 2. Local Snapshots, Formal/AI-Lab Repos & Preprint Registries

| Source | Query / Scope | Result (`2026-12-19T23:55Z–23:58Z`) |
|---|---|---|
| `RESULTS.md` & other `targets/*/TARGET.md` | Regex `1509\.05322\|gairing\|savani\|hedonic\|\b4-is\b\|\bisfour\b` | `0` duplicates of `4-IS` (`targets/aziz-brandt-seedig-1008.0074-ashg-ir-cis` is parked and concerns IR+CIS in asymmetric ASHGs, unrelated) |
| `tools/novelty_grep.py --max-per-file 3 --max-total 20` | `"1509.05322" "4-IS" "isFour" "Gairing" "Savani" "moor.2018.0960" "hedonic"` | Only unrelated substring hits (`4-isoxazole` in `figshare-backcheck-2026-12-19.json`, `d4-ym-oa4-isotropic` in `lluiseriksson-2026-12-19.{json,md}`) |
| `watch/snapshots/watch-4/lluiseriksson-2026-12-19.md` | Direct regex scan (`1,294` lines) | `0` hits |
| `watch/snapshots/isitsolved/**/*.md` | Direct regex `gairing\|savani\|1509\.05322\|hedonic.{0,30}(?:4-?is\|pls)\|individually.?stable\|\bisFour\b` (`4` files) | `0` hits |
| Figshare (`POST api.figshare.com/v2/articles/search`) | `"4-IS" "hedonic"`, `"Gairing" "Savani" "hedonic"`, `"individually stable" "PLS"`, `"1509.05322"` | `0`, `0`, `0`, `6` (numeric noise only) |
| HexagonMath (`api/v1/works?limit=15&q=...`) | `Gairing Savani`, `1509.05322`, `hedonic PLS`, `individually stable hedonic`, `4-IS` | `0`, `0`, `0`, `0`, `1` (unrelated: *Dual Smale Mean Value Hierarchy*) |
| GitHub Search API (`repositories`) | `"1509.05322"`, `"4-IS" "hedonic"`, `"Gairing" "Savani" "PLS"`, `"individually stable" "PLS"` | `0`, `0`, `0`, `0` (`HTTP 200`) |
| Zenodo API (`zenodo.org/api/records?size=10`) | `"1509.05322"`, `"Gairing" AND "Savani" AND "hedonic"`, `"individually stable" AND "PLS"`, `"4-IS" AND "hedonic"` | `0`, `0`, `0`, `0` (`HTTP 200`) |
| arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 15`) | `all:"Gairing" AND all:"Savani"` | `3/3`: `1709.08991v7` (switching games), `1509.05322v1` (target source), `1302.3116v4` (payoff queries) |
| arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 15`) | `all:"individually stable" AND all:"PLS"` | `1/1`: `1602.05342v2` (Igarashi–Elkind, graph-restricted hedonic games; `.src` scanned below) |
| arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 15`) | `all:"hedonic" AND (all:"Bilò" OR all:"Bilo" OR all:"Bullinger" OR all:"Hanaka")` | `18` total; top recent hits include `2612.16622v1` (Bodlaender–Hanaka–Otachi, XNLP/XALP unary bin packing; `.src` scanned) and `2607.27277v2` (Gilboa, strong popularity PCW-complete) — `0` `4-IS` hits |
| arXiv live (`tools/arxiv_fetch.py query --no-cache --max-results 15`) | `all:"4-IS" OR all:"isFour"` | `450,873` noisy matches; top `15` unrelated (spin glasses, nearly Kähler manifolds, CFTs) |

---

## 3. Citation Graph Checks (`S2`, `OC v2`, `CR`, `OA`)

- **Semantic Scholar (`S2`):**
  - `ARXIV:1509.05322`: **`46/46` (`next=None`)**
  - `DOI:10.1007/978-3-642-16170-4_16` (*SAGT 2010*): **`81/81` (`next=None`)**
  - `DOI:10.65109/lklv8405` (*AAMAS 2011*): **`23/23` (`next=None`)**
  - `DOI:10.1287/moor.2018.0960` (*MOR 2019*): `HTTP 404` (covered via `ARXIV:1509.05322` and `OC v2`).
- **OpenCitations v2 (`OC v2`):**
  - `10.1287/moor.2018.0960`: `23` rows (`22` unique DOIs)
  - `10.1007/978-3-642-16170-4_16`: `23` rows (`23` unique DOIs)
  - Union: **`45` unique DOIs** (`12` absent from `S2` DOI string matching).
  - Checked all `12` missing DOIs in Crossref (`mailto=` polite query): `11/12` returned `HTTP 200` (all unrelated: `10.1002/aaai.12203`, `10.1007/978-3-030-33792-6_43`, `10.1007/978-3-030-85947-3_21`, `10.1007/978-3-319-89441-6_22`, `10.1007/978-3-319-94776-1_23`, `10.1016/j.cosrev.2025.100835`, `10.1016/j.jcss.2020.05.007`, `10.1109/smc.2019.8913863`, `10.1145/3588753`, `10.1287/moor.2021.1159`, `10.65109/aqes2643`). The `1` Crossref `404` (`10.4230/lipics.icalp.2019.56`) resolved via `search_web` to Fearnley–Gordon–Mehta–Savani, *Unique End of Potential Line*, ICALP 2019 (LIPIcs 132:56:1–56:15), unrelated to `4-IS`.
- **Gate 1 `HTTP 429` DOIs (`TARGET.md` L44) — ALL 3 resolved & cleared:**
  1. `10.1287/moor.2024.0610`: Giannakopoulos, Grosz, Melissourgos, *On the Smoothed Complexity of Combinatorial Local Search*, *MOR* 51(3):2525–2561 (2026; `arXiv:2211.07547.src` scanned — discusses Nash stability / smoothed PLS only).
  2. `10.1016/j.artint.2025.104394`: Fanelli, Monaco, Moscardelli, *Relaxed core stability in hedonic games*, *Artificial Intelligence* (2025; core stability relaxations, verified via `search_web`).
  3. `10.1007/978-3-319-94776-1_23`: Carosi & Monaco, *Generalized Graph $k$-Coloring Games*, *COCOON 2018* (LNCS 10976; Crossref `200` + `search_web`).
- **Additional key journal/conference citers checked (`CR` / `search_web`):**
  - `10.1016/j.artint.2024.104160`: Brandt, Bullinger, Tappe, *Stability based on single-agent deviations in additively separable hedonic games*, *AIJ* 2024 (journal extension of *AAAI 2022* `10.1609/aaai.v36i5.20415`; Deviation Lemma / single-agent dynamics — no `4-IS` PLS-completeness).
  - `10.1007/s10472-023-09892-9`: Caskurlu & Kizilkaya, *On hedonic games with common ranking property*, *AMAI* 2023 (CR `200`).
  - `10.1609/aaai.v40i20.38711`: Bilò, Monaco, Moscardelli, *Compensate to Not Deviate: On Subsidised Equilibria*, *AAAI 2026* (subsidized equilibria in non-cooperative games).
  - `10.1007/s10479-025-06803-5`: *Stable coalition structures for transversal problems*, *AOR* 2025 (CR `200`).
- **OpenAlex single-work citation counts (`HTTP 200`):**
  - `W2260025217` (*MOR 2019*): `cited_by_count=52`
  - `W3138175020` (*SAGT 2010*): `cited_by_count=46`
  - `W7124155498` (*AAMAS 2011*): `cited_by_count=18`

---

## 4. Full-Text `.src` Scan of `22` Close / Recent Citing arXiv Papers

Downloaded via `tools/arxiv_fetch.py eprint` and regex-scanned all `.tex` files (handling directories, tarballs, and plain gzip) for `4-IS`, `3-IS`, `isFour`, `isThree`, `k-IS`, `four/five/three coalitions`, `at most 3/4 coalitions`, `bounded/constant coalitions`, `veto-in`, `PLS-complete/hard`, `Gairing`, `Savani`, `1509.05322`:

- **`2511.11531`** (Zech–Bullinger, *AAAI 2026*, `163,690` chars): `0` strict hits (cites GS19 only as background; open problem there is IR+CIS).
- **`2408.11488`** (*Individually Stable Dynamics in Coalition Formation over Graphs*, *AAAI 2025*, `211,428` chars): `3` strict hits in `paths.tex` — analyzes convergence of IS dynamics on **paths** starting from $\le 3$ vs $4$ coalitions under individually rational preferences; does **not** address `4-IS` PLS-completeness in symmetric ASHGs.
- **`2211.09571`** (Brandt–Bullinger–Wilczynski, *AAAI 2021* / `10.1145/3588753`, `372,324` chars): `0` strict hits (only 3-coalition cycle for IS dynamics in non-ASHG classes).
- **`2211.07547`** (Giannakopoulos–Grosz–Melissourgos, *MOR 2026* `10.1287/moor.2024.0610`, `199,769` chars): `0` relevant strict hits (`ATSP` only; Nash stability only).
- **`2211.17169`** (`10.1145/3711671`, `178,247` chars): `0` `4-IS` hits (3-coalition cycling example only).
- **`2607.23248`** (*SAGT 2026*, `105,446` chars): `0` strict hits.
- **`2602.21041`** (*IJCAI/ECAI 2026*, `180,172` chars): `0` `4-IS` hits (distance bounds for CNS updates).
- **`2602.14321`** (*AAMAS 2026*, `259,508` chars): `0` `4-IS` hits (offline learning of NS; `at most three coalitions` hit is an example partition $\pi^{\mathbf a}=(C_1,C_2,C_3)$).
- **`2410.14078`** (*Comp. Sci. Rev.* 2026 `10.1016/j.cosrev.2025.100835`, `143,425` chars): `0` `4-IS` hits (notes GS19 PLS-completeness of NS and IS).
- **`1602.05342`** (Igarashi–Elkind, `84,941` chars): `0` strict hits (in-neighbor stability / acyclic graphs).
- **`1908.11554`** (*Sparse Graphs*, `8` tex files): all `PLS-complete` hits verified as **Nash stability** on max-degree-7 graphs (plus commented-out `%k-weakly Nash stable`); `0` `4-IS` hits.
- **`2203.09655`** (*Friends, Enemies, and Neutrals*): `0` strict hits.
- **`2612.16622`**, **`2612.10872`**, **`2402.10815`**, **`2503.06017`**, **`2412.01666`**, **`2411.05713`**, **`2202.06925`**, **`2312.09119`**, **`2306.16965`**, **`2302.07618`**: `0` `4-IS` / `3-IS` hits.

---

## 5. Uncovered Scope (Honest Disclosure)

- **OpenAlex `filter=cites:` and `search=`:** `HTTP 429` (shared-IP unauthenticated daily budget exhausted; resets `04:40Z`). Mitigated via complete `S2` citation lists (`ARXIV:1509.05322` `46/46`, `SAGT 2010` `81/81`, `AAMAS 2011` `23/23`, all `next=None`) plus `OC v2` (`45` unique DOIs).
- **Semantic Scholar gaps:** `DOI:10.1287/moor.2018.0960` returned `404`; `DOI:10.1007/978-3-319-94776-1_23` returned `404`; burst `429` on 3 paper metadata calls (`artint.2024.104160`, `artint.2025.104394`, `moor.2024.0610`) and 4 S2 keyword searches (all 3 DOIs mitigated via Crossref / `.src` / `search_web`).
- **Paywalled VoR PDFs:** Full publisher PDFs for *AIJ* 2024 (`10.1016/j.artint.2024.104160`), *AIJ* 2025 (`10.1016/j.artint.2025.104394`), *JCSS* 2025 (`10.1016/j.jcss.2025.103748`), *JAIR* 2026 (`10.1613/jair.1.19776`), *AAAI* 2026 (`10.1609/aaai.v40i20.38711`), and *MOR* 2026 VoR (`10.1287/moor.2024.0610`, mitigated via `2211.07547.src`) were not read verbatim; cleared via titles, abstracts, `.src` preprints, and web search.
- **Unindexed theses/books & DBLP:** Non-arXiv theses (`2016`, `2021`, `2022`) were not read full-text. DBLP JSON API is behind an Anubis anti-bot challenge and was not probed.
- **arXiv noisy query:** `all:"4-IS" OR all:"isFour"` hits `450,873` substring matches; only top `15` examined (mitigated by conjunction queries, citation graphs, and web search).

## Verdict

**`PASS` (`2026-12-19T23:59Z`)** — No prior resolution of `4-IS` (`\isFour`) found. Safe to proceed with Gate 3 / final report packaging (keeping `3-IS` clearly disclosed as open).
