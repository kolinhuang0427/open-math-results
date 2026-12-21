# Gate 3 Final Novelty Check — `watch-2`

- **Target:** `targets/li-1312.6242-main-open-pc-q/`
- **Source:** Fu Li and Iddo Tzameret, *"Generating Matrix Identities and Proof Complexity"*, `arXiv:1312.6242v4` [cs.CC] (3 Sep 2014; `ECCC TR13-185 Rev. 3`; published as *"Witnessing matrix identities and proof complexity"*, *IJAC* **28**(2):217–256, 2018, `doi:10.1142/S021819671850011X`; author-hosted Aug 2016 manuscript `MatrixProofs.pdf` renames to Open problem II §6.2 Eq. (11), p. 31, measuring proof size), §3.2 L846–850 & App. E L2009–2011 (`main-open` / Conjecture II: $|\vdash_{\mathbb{P}_c(\mathbb{F})} \llbracket F = 0 \rrbracket_d| = \Omega(Q_{\mathcal{B}}(f))$).
- **Candidate claim:** **DISPROVED (FALSE)** unconditionally at $d=2$ over every infinite field $\mathbb{F}$ and finite basis $\mathcal{B}$ using $P_n = [U_n V_n + V_n U_n, Z]$ ($O(n)$ lines / $O(n\log n)$ size vs $\Omega_{\mathcal{B}}(n^2)$ $Q_{\mathcal{B}}(P_n)$).
- **Checked UTC:** `2026-12-21T01:48:01Z`–`2026-12-21T01:48:55Z`
- **Role separation:** Author = `attack-2`; Gate 2 = `watch-1` (`notes/novelty-gate2-watch-1.md`); Blind auditor = `audit-2` (`AUDIT.md`); Gate 3 = `watch-2` (fresh).
- **Verdict:** **PASS** (0 prior refutations or proofs of `main-open` / Conjecture II / Open problem II found across all covered sources; all residuals explicitly disclosed below).

## 1. Local & Tracker Checks
- `tools/novelty_grep.py "1312.6242" "S021819671850011X" "TR13-185" "Witnessing matrix identities" "Generating Matrix Identities" "generative complexity" "Q_B("`: `0` lines across `0/266` files.
- `tools/isitsolved_watch.py query`: `"1312.6242"` (`2` hits = sibling `IIS-C-2300` `li-1312.6242-mat2-lb` on $\mathbb{P}_{\mathrm{Mat}_2}$), `"matrix identities"` (top hits unrelated except `IIS-C-2300`), `"generative complexity"` (top hits unrelated).

## 2. Live arXiv (`tools/arxiv_fetch.py`) & `Comments:` Verification
- `query id:1312.6242`: `1312.6242v4`, `updated: 2014-09-03T10:44:20Z`, **`comment: "46 pages, 1 figure"`** (clean — no retraction or prior-resolution note).
- Live queries:
  - `all:"witnessing matrix identities" OR all:"generating matrix identities"` -> `1` (`1312.6242v4` itself).
  - `all:"1312.6242"` -> `0`.
  - `all:"generative complexity" AND (all:"matrix" OR all:"identit")` -> `106` total (top hits unrelated linear algebra/statistics).
- Note: `1412.8746`, `1607.00443`, `1811.07846` (Herrmann 2021), and Tzameret's Aug 2016 `MatrixProofs.pdf` + `CRS.pdf` were directly inspected during Gate 2 / blind audit (`AUDIT.md` — all confirm open status).

## 3. Complete Citation Indexes & Registry Checks
- **Semantic Scholar (`200 OK`, `next=None` on BOTH identifiers — closing audit's `S2 ARXIV:1312.6242` `429`!):**
  - `ARXIV:1312.6242`: **`4/4`** (`TzameretC17` *LICS 2017*, `LiTW18` `1412.8746`, `CRS` 2019 summary, 2015 satisfiability thesis `CorpusId:245655240`).
  - `DOI:10.1142/S021819671850011X`: **`2/2`** (Herrmann 2021 `10.1007/s00012-021-00760-3` = `1811.07846`, `CRS` 2019 summary `CorpusId:221822115`).
- **OpenAlex single-work checks (`200 OK`; `filter=cites:` `429` until `2026-12-21T04:40Z`):**
  - **`W2787461463`** (`10.1142/S021819671850011X`): `1` (`2021:1` = Herrmann 2021).
  - **`W1501855171`** (`10.48550/arXiv.1312.6242`): `3` (`2018:1, 2016:1, 2015:1` — zero 2019–2026!).
- **OpenCitations v2 (`200 OK`):** `10.1142/S021819671850011X` -> `1` (`10.1007/s00012-021-00760-3`, Herrmann 2021); `10.48550/arXiv.1312.6242` -> `0`.
- **HexagonMath (`200 OK`):** `0` hits across `"1312.6242"`, `"S021819671850011X"`, `"generative complexity matrix"`, `"Witnessing matrix identities"`.
- **Zenodo (`200 OK`):** `0` hits. **Figshare (`200 OK`):** `2` unrelated physics hits.
- **GitHub REST API (`200 OK` on BOTH `issues` and `repositories`):** `0` hits across `"1312.6242"`, `"S021819671850011X"`, `"TR13-185"`, `"Witnessing matrix identities"`.
- **`search_web` (2 queries):** Confirmed Conjecture II / Open problem II status; 0 prior disproofs via $P_n$ / $\mathbb{P}_c(\mathbb{F})$ line-count collapse found.

## 4. Disclosed Residuals
- **OpenAlex `filter=cites:`** HTTP `429` (shared IP budget exhausted until `2026-12-21T04:40Z`); post-`04:40Z` audit IDs: **`W2787461463`** (`1`), **`W1501855171`** (`3`).
- **CrossRef** direct DOI lookup returned HTTP `429` in this Gate 3 session (metadata previously verified at Step-0).
- **Unread paywalled/unavailable texts:** *IJAC* 28(2):217–256 (2018) VoR PDF (paywalled; mitigated by Tzameret's author-hosted Aug 2016 `MatrixProofs.pdf` verified at audit), `ECCC TR13-185` (Weizmann maintenance), 2015 thesis `CorpusId:245655240`, PI-algebra monographs (Drensky/Formanek/Giambruno–Zaicev/Kanel-Belov–Rowen), `dblp` (`202` bot challenge). OEIS not queried (non-sequence target).
