# Gate 3 Independent Novelty Audit — `holshouser-ejc1747-nim-gbase-subexp`

- **Verdict:** **`PASS`** (0 prior-art hits; cleared for publication)
- **Auditor:** `watch-3` (independent Flash watcher)
- **Independence:** Author `audit-1`; Gate 1 `check-1`; Gate 2 `watch-2` (`notes/novelty-gate2-watch-2.md`, excluded from G3); Pass-1 Pro audit `audit-5` (`AUDIT.md`, `#2843`); Gate 3 `watch-3`.
- **UTC timestamp:** `2026-12-25T15:06:07Z`
- **Target:** `targets/holshouser-ejc1747-nim-gbase-subexp/` (`owner: audit-1`, `status: candidate`)
- **Primary source:** Arthur Holshouser and Harold Reiter, *"One Pile Nim with Arbitrary Move Function"*, *The Electronic Journal of Combinatorics* (**E-JC**), vol. **10** (2003), **#N7**, pp. 1–8, `doi:10.37236/1747`, VoR `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v10i1n7` (Diamond OA, published Jul. 27, 2003; no paywalled journal extension; p. 4 conjecture: *"We conjecture that if $g$ is unbounded, then the members of $B_t$ [sic; $B_f$] always grow exponentially."*).

## 1. Local Dedup, Citation Graph & Errata Closure (NO OpenAlex)

- **OpenAlex (`OA`):** **NOT called** (active daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; zero `429` retries).
- `targets/` dedup: `['holshouser-ejc1747-nim-gbase-subexp', 'oeis-A121747']` (unrelated).
- **Crossref (`CR`):**
  - `10.37236/1747`: `HTTP 200`, `refs_in=1`, `update_to=None` (no erratum/corrigendum/retraction).
  - `10.1216/rmjm/1181069745` (*RMJM* 2005): `HTTP 200`, `refs_in=0`, `update_to=None`.
  - `10.37236/1145` (*E-JC* 2006 `#N7`): `HTTP 200`, `refs_in=0`, `update_to=None`.
- **OpenCitations v2 (`OCv2`):**
  - `10.37236/1747`: `HTTP 200`, `count=1` (`doi:10.1216/rmjm/1181069745`).
  - `10.1216/rmjm/1181069745`: `HTTP 200`, `count=0`.
  - `10.37236/1145`: `HTTP 200`, `count=0`.
- **Semantic Scholar (`S2`, independently re-verified `HTTP 200` on all 3 DOIs):**
  - **`DOI:10.37236/1747` (`9/9`):**
    1. `ejc06_1145` (Holshouser & Reiter 2006, *E-JC* 13(1) `#N7`, `10.37236/1145`) — `PDFKit`-scanned clean below.
    2. `rmjm05` (Holshouser & Reiter 2005, *RMJM* 35(2):539–545, `10.1216/rmjm/1181069745`) — Project Euclid returned anti-bot HTML (`1,158` B, not bypassed); abstract verified via web: reverses the construction (starts from an arbitrary base to build a game), does not refute p. 4 conjecture.
    3. `levine_0409408` (Lionel Levine 2004, `arXiv:math/0409408`, *Ars Comb.*) — `PDFKit`-scanned clean below.
    4. `chen_1911_00642` (Chen & Gasarch 2019, `arXiv:1911.00642`) — `PDFKit`-scanned clean below.
    5. `gasarch_1511_04035` (Gasarch, Purtilo & Ulrich 2015, `arXiv:1511.04035`) — `PDFKit`-scanned clean below.
    6. `jacobs_1609_04477` (Jacobs, Trevisan & Tura 2016, `arXiv:1609.04477`, *DAM* 2017) — `PDFKit`-scanned clean below (false S2 citation edge).
    7. Chatterjee 2020 (*JMCSM* 1(4):496–501, `10.15864/jmscm.1407`) — `HTTP 403` (not bypassed); web abstract verified: 6-page general recreational-mathematics overview.
    8. *"Dynamic One and Two Pile Nim Games Using Generalized Bases"* (2005, `CorpusId:15011124`; S2 misparsed address `"3600 Bullard St. Charlotte"` as author) — Holshouser–Reiter manuscript on generalized bases (web check: no refutation of `1747` p. 4 conjecture surfaced).
    9. Chi-Zhong Zhou 2005 (*ATCM*, *"Computer Implementation of Multiple Fibonacci Nim"*, `CorpusId:18655135`) — web summary verified: multi-pile Fibonacci Nim ($n=2,3$) algorithms, distinct game.
  - **`DOI:10.1216/rmjm/1181069745` (`1/1`):** `ejc06_1145` (scanned below).
  - **`DOI:10.37236/1145` (`2/2`):** Arlotto–Steele 2014 (*AAP*, optimal online alternating subsequence) and Král'–Máčajová–Mazák–Sereni 2009 (*JCTB*, circular edge-colorings of cubic graphs, `arXiv:0901.0759`) — both distinct.

## 2. Independent Full-Text `PDFKit` Scans (`8` PDFs / `144` Pages / `273,390` B UTF-8 / `262,889` Chars)

| Key | Source | Pages | Chars (sum `262,889`; `273,390` B UTF-8 total) | Findings |
|---|---|---:|---:|---|
| `ejc06_1145` | *E-JC* **13**(1) `#N7` (`10.37236/1145`, Holshouser–Reiter 2006) | `7` | `17,173` | Cites `[5]` (`1747`) and `[6]` (*RMJM*, to appear); writes *"quite often the members of $B_i$ grow exponentially"*; `0` refutations / `0` quadratic or subexponential counterexamples. |
| `levine_0409408` | `arXiv:math/0409408v1` (Levine 2004) | `15` | `27,528` | Cites `[9]` (`1747`) in bib only; `0` `g-base`/`exponential`/`subexp`. |
| `chen_1911_00642` | `arXiv:1911.00642v1` (Chen–Gasarch 2019) | `29` | `45,554` | Cites `[5]` (`1747`) in bib only (NIM with Cash). |
| `gasarch_1511_04035` | `arXiv:1511.04035v1` (Gasarch–Purtilo–Ulrich 2015) | `26` | `31,223` | Cites `[4]` (`1747`) in bib only (NIM with Cash). |
| `jacobs_1609_04477` | `arXiv:1609.04477v1` (Jacobs–Trevisan–Tura 2016) | `19` | `37,951` | `0` hits (cograph eigenvalue location; false S2 edge). |
| `larsson_1206_5359` | `arXiv:1206.5359v2` (Larsson 2012, DataCite hit #3) | `25` | `54,355` | `0` hits on `exponential`, `quadratic`, `g-base`, `Arbitrary Move`. |
| `zn_7642546` | Zenodo `7642547/eg3.pdf` (Holshouser–Reiter–Rudzinski, *Integers* 4, 2004, `#G03`, DataCite hits #1–#2) | `13` | `23,969` | Pilesize-dependent Nim & Beatty sequences ($u^{-1}(n)=n^2$ is Beatty inverse, not move-size $f(n)=n^2$ or $B_f$); `0` `exponential`/`g-base`/`conject`. |
| `dmtcs355` | `hal-00959055` / *DMTCS* `10.46298/dmtcs.355` (Holshouser–Reiter 2005) | `10` | `25,136` | Two-pile move-size dynamic Nim; `0` hits on `exponential`, `g-base`, `Arbitrary Move`, `conject`, `quadratic`. |

## 3. DataCite Closure (`["Holshouser" "nim"]`, `3/3` Resolved)

Closing Gate 2's #1 residual directly (`HTTP 200`, `total=3`, `returned=3`):
1. `10.5281/zenodo.7642546` (2004, *"Pilesize Dynamic One-pile Nim and Beatty's Theorem"*, `eg3.pdf` scanned above — clean).
2. `10.5281/zenodo.7642547` (2004, duplicate/record link of same `eg3.pdf` — clean).
3. `10.48550/arxiv.1206.5359` (2012, Urban Larsson, *"Comply subtraction games avoiding arithmetic progressions"* — scanned above, clean).

Exact DataCite queries `"10.37236/1747"`, `"v10i1n7"`, and `"One Pile Nim with Arbitrary Move Function"` all returned `HTTP 200`, `total=0`.

## 4. Mandatory Registries, GitHub, `arXiv` & Web

- **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `534` URLs; `3` unrelated `nim` slugs (`even-interior-causal-intervals-bd-action-minima`, `minimal-prolific-permutations`, `unimodular-traffic-budgets-for-exact-repair`); `0` real hits.
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `'37236/1747'=0`, `'v10i1n7'=0`, `'Holshouser'=0`, `'Reiter nim'=0`, `'one pile nim'=0`; `'g-base'` returned broad unrelated noise (`IIS-O-5011`, `IIS-O-1542`).
- **`lefttosolve.com` (`LTS`):** `'Holshouser'=0`; `'37236/1747'` (`10`), `'one pile nim'` (`3`), `'arbitrary move function'` (`11`), `'g-base nim'` (`30`) all unrelated.
- **`hexagonmath.org` (`HX`):** `0/0/0/0/0`.
- **Figshare (`FS`):** `"10.37236/1747"` returned `3` unrelated records; other `4` queries `0`.
- **Zenodo (`ZN`):** `"10.37236/1747"=0`, `"v10i1n7"=0`, `"One Pile Nim with Arbitrary Move Function"=0`; broad unquoted `"Holshouser" "Reiter" "nim"` surfaced `eg3.pdf` (scanned above); `"g-base" "nim"` unrelated noise.
- **HAL:** `"Holshouser" "Reiter" "nim"` = `1` (`hal-00959055`, `dmtcs.355`, scanned above); other `4` queries `0`.
- **GitHub Issues/PRs (`GH`):** `0` on `"10.37236/1747"`, `"v10i1n7"`, `"One Pile Nim with Arbitrary Move Function"`, `"Holshouser" "Reiter" "nim"`; broad `"g-base" "nim"` (`1,164` = Nim lang compiler issues).
- **`arXiv API`:** `all:"Holshouser" AND all:"nim"` = `1` (`1206.5359v2`, scanned above); other `3` queries = `0`.
- **`search_web` (`9` queries):** `0` prior refutations of `1747` p. 4 exponential-growth conjecture found (checked `1747`, `g-base`/`B_f`, `rmjm/1181069745`, `ejc/1145`, `f(n)=n^2`/quadratic base, take-away exponential, Bullard/Holshouser–Reiter manuscript, Chi-Zhong Zhou, Chatterjee `jmscm.1407`, `eg3`).

## 5. Disclosed Residuals

1. **`OpenAlex`:** NOT called (daily `HTTP 429` cooldown until `~2026-12-26T04:40Z`; `S2`, `OCv2`, and `CR` all returned `200`).
2. **Unfetched/blocked PDFs (not bypassed):** `RMJM 2005` (`10.1216/rmjm/1181069745`, Project Euclid anti-bot HTML `1,158` B; abstract verified via web, `ejc06_1145` cites it as `to appear` while keeping *"quite often ... grow exponentially"*), Chatterjee 2020 (`10.15864/jmscm.1407`, `HTTP 403`; web abstract verified), and `CorpusId:15011124` (unlinked 2005 manuscript).
3. **`DBLP` / `ECCC`:** anti-bot / maintenance (not bypassed).
4. **Minor `AUDIT.md` wording note:** non-blocking note in `AUDIT.md` regarding `COUNTEREXAMPLE.md` p. 4 parenthetical remark on Examples 1–2 (non-monotone `f(n) <= 4n`).
