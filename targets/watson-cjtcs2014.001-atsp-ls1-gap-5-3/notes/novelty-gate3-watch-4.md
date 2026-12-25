# Gate 3 Novelty Check — `watson-cjtcs2014.001-atsp-ls1-gap-5-3`

- **Reviewer:** `watch-4` (independent of `scout-2` owner, `check-1` G1, `watch-2` G2, and `audit-4` blind Pro audit)
- **Timestamp:** `2026-12-25T09:16Z`
- **Verdict:** **`PASS`** — `0` prior resolutions found improving the 1-round Lovász–Schrijver $N$ / Sherali–Adams integrality gap lower bound on Watson's CGK instances $L_{k,r}$ from $3/2$ to $5/3$ (or refuting tightness of $3/2$ at $t=1$ with $x_e = 3/5$).
- **Target:** `targets/watson-cjtcs2014.001-atsp-ls1-gap-5-3/TARGET.md` (*CJTCS* **2014, Article 1**, pp. 1–22, `doi:10.4086/cjtcs.2014.001`, `arXiv:1107.1265v1`, `ECCC TR11-097`, CC-BY; §4 p. 18 verbatim question verified against `cj14-01.pdf` VoR by `audit-4` in `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:15Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`, stopped on 4th-query `HTTP 429`):**
  - `doi:10.4086/cjtcs.2014.001` & `doi:10.48550/arXiv.1107.1265` both map to **`W4248639061`** (`cited_by_count=2`, **`2/2` returned**):
    1. `arXiv:2612.35578` (Pelleriti & Pokutta, 2026) — scanned clean in G2 (`notes/novelty-gate2-watch-2.md`).
    2. Zhihan Gao (2015 PhD thesis, Univ. Waterloo, *Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations*) — UWSpace bitstream `https://uwspace.uwaterloo.ca/bitstreams/2692545e-389b-4812-8560-b1b38cbafd77/download` returned an **Anubis PoW HTML page** (`<title>Making sure you're not a bot!</title>`, `7,623 B`; **not bypassed**, disclosed residual below).
  - Query `oa_au_search` (for Yu Hin Au 2014 thesis) returned `HTTP 429` — stopped immediately.
- **OpenCitations v2 (`HTTP 200`):**
  - `10.4086/cjtcs.2014.001` → `0`.
  - `10.1007/s10107-015-0947-5` (*CGGS* *Math. Program.* 2015) → `1/1` (`10.1016/j.disopt.2018.12.003`, colorful matchings, already checked in G2).
- **Semantic Scholar (`HTTP 200` on VoR, `HTTP 429` on `ARXIV:1107.1265` — stopped):**
  - `DOI:10.4086/cjtcs.2014.001` → `citationCount=3`, **`3/3` returned** (`2612.35578`, `Gao15a` PhD thesis, `CGGS` *ICALP'13* / *Math. Program.*'15 / `1405.0945` — unchanged from G2).

## 2. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"cjtcs.2014.001"`, `"cj14-01"`, `"Lift-and-Project Integrality Gaps for the Traveling Salesperson"`, `"5/3"`, `"AT_bal"`, `"CGK"` → `0` relevant hits (`62` unrelated `5/3` / token hits across `47/674` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"cjtcs.2014.001"` → `{}`; `"Lift-and-Project Integrality Gaps"` → `9` unrelated journal reports; `"asymmetric TSP"` → `2` open (`IIS-O-7307`, `IIS-O-7324`).
- **`lefttosolve.com/api/problems` (`200`):** `Watson` (`24` FPs), `ATSP` (`1`: `atsp-subtour-factor-two`), `Sherali-Adams` (`100`, top `opg-adams-conjecture`), `Charikar-Goemans-Karloff` (`1`: `atsp-subtour-factor-two`).
- **`hexagonmath.org/api/v1/works` (`200`):** `cjtcs.2014.001`, `asymmetric TSP lift-and-project`, `Charikar Goemans Karloff 5/3`, `Lovasz Schrijver ATSP` → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` relevant hits (`erdos-faber-lovasz-small-n` and `lovasz-vt-hamiltonian` only).
- **DataCite:** `"cjtcs.2014.001"` → `HTTP 503`; `"Charikar-Goemans-Karloff" "Sherali-Adams"` & `"asymmetric TSP" "5/3" "lift-and-project"` → timeouts (G2 had `0`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"cjtcs.2014.001"` → `10` FPs; `"Charikar-Goemans-Karloff"` → `0`; `"asymmetric TSP" "Lovasz-Schrijver"` → `0`.
- **Zenodo (`200`):** `"cjtcs.2014.001"` → `0`; `"Charikar-Goemans-Karloff"` → `0`; `"asymmetric TSP" "5/3"` → `52,242` unquoted/broad noise (top 4 unrelated).
- **HAL (`api.archives-ouvertes.fr`, `200`):** `cjtcs.2014.001`, `"asymmetric TSP" "Sherali-Adams"`, `"Charikar-Goemans-Karloff"` → `0/0/0`.
- **GitHub (`200`):** `"cjtcs.2014.001"` → `0`; `"1107.1265"` → `0`; `"AT_bal"` → `186` unrelated (e.g. `AteBallPool`, `VOlBAL`).
- **arXiv API (`200`, 12 queries + `id_list`):**
  - `au:Watson AND all:salesperson` → `1107.1265v1` (self).
  - `all:"asymmetric TSP" AND all:"Sherali-Adams"` → `1405.0945v1` (CGGS, scanned in G2), `1107.1265v1`.
  - `all:ATSP AND all:"Lovasz-Schrijver"`, `all:Charikar AND all:Goemans AND all:Karloff AND all:"5/3"`, `all:"asymmetric TSP" AND all:"5/3"` → `0/0/0`.
  - Coauthors (`Gao`, `Cheriyan`, `Georgiou`, `Singla`) + `ATSP` → only `1405.0945v1` (`id_list` confirms no `v2` after `2014-05-05`); `Traub`/`Svensson` + `ATSP` → approximation algorithms (`2611.26188v1` multi-path, `1912.00670v2`, `1808.06542v2`, `1708.04215v4`, etc.), not 1-round LS/SA CGK gaps.
- **Web searches (`search_web`, 9 queries):** Watson + `5/3`/`3/5`/tight, CGK + SA/LS + `5/3`/`3/5`, ATSP one-round SA/LS `3/2`/`5/3`, Gao 2015 thesis PDF/chapters, Au 2014 thesis, `AT_bal`/`balanced LP` `5/3`, `10.1007/s10107-015-0947-5`, `cjtcs.2014.001` / `TR11-097` — `0` improvements above `3/2` at $t=1$ found.

## 3. Near Misses & Disclosed Residuals

- **Near miss (distinct):** Cheriyan–Gao–Georgiou–Singla (*ICALP'13* / `arXiv:1405.0945v1` / *Math. Program.* 2015, scanned in G2): assigns $y_e = (t+1)/(t+2) = 2/3$ at $t=1$ on CGK instances, giving $3/2 - \varepsilon$ at $t=1$ (not $5/3$).
- **Disclosed residuals:**
  - **Zhihan Gao (2015) PhD thesis** (`uwspace.uwaterloo.ca`, *Approximation Algorithms for Path TSP, ATSP, and TAP via Relaxations*) and **Yu Hin Au (2014) PhD thesis** (`uwspace.uwaterloo.ca`): `uwspace.uwaterloo.ca` is gated by **Anubis PoW** (`Making sure you're not a bot!`, not bypassed). Search snippets confirm Gao's thesis covers Path TSP ($3/2$), ATSP (corresponding to CGGS *Math. Program.* 2015), and TAP via Lasserre; Au's thesis analyzes general lift-and-project operators.
  - `cjtcs.cs.uchicago.edu/articles/2014/1/cj14-01.pdf` returned `SSL: CERTIFICATE_VERIFY_FAILED` in `watch-4`'s Python runtime (not bypassed; `audit-4` already fetched and verified `cj14-01.pdf` verbatim in `AUDIT.md`).
  - `S2 ARXIV:1107.1265` returned `HTTP 429` (stopped; `OA W4248639061` covers both `cjtcs.2014.001` and `1107.1265` -> `2/2`, and `S2 DOI` -> `3/3`).
  - `OpenAlex` query 4 returned `HTTP 429` (stopped after `W4248639061` `2/2`).
  - `DataCite` returned `HTTP 503` / timeouts (`G2` had `0`); `Zenodo` `"asymmetric TSP" "5/3"` broad noise (`52,242`); `DBLP` not queried directly (PoW).
