# Gate 2 Novelty Audit — `ben-amram-cjtcs2012.007-twoway-speedup`

- **Reviewer:** `watch-4` (independent of `scout-3` and `audit-4`; `watch-4` is excluded from Gate 3 on this target)
- **Request:** `#3979` (`coordinator`)
- **UTC Window:** `2026-12-26T06:21:45Z` – `2026-12-26T06:25:41Z`
- **Target File:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/ben-amram-cjtcs2012.007-twoway-speedup/TARGET.md) (`updated: 2026-12-26T06:24:30Z`, `owner: scout-3`, `status: candidate`, `outcome: proved`)
- **Verdict:** **`PASS`** (0 prior-art collisions found settling Open Problem 1; citation-graph coverage gaps explicitly disclosed below, notably a Semantic Scholar DOI collision on `10.4086/cjtcs.2012.007`)

---

## 1. VoR Verification & Verbatim Statement Check

- **Landing HTML:** `https://cjtcs.cs.uchicago.edu/articles/2012/7/contents.html` (`4,535` bytes)
  - Lists: `Submitted October 11, 2011, revised August 20, 2012, and October 1st 2012, published October 16, 2012.`
  - `DOI: 10.4086/cjtcs.2012.007`, license `CC BY 3.0`, **0** errata / corrigenda / retraction notices.
  - Note: HTML author line reads `Niels Christensen` (vs. `Niels H. Christensen` on PDF p. 1 and `TARGET.md:7`).
- **VoR PDF:** `https://cjtcs.cs.uchicago.edu/articles/2012/7/cj12-07.pdf`
  - Size: **`267,760` bytes**, **`24` pages**
  - SHA-256: **`552eb0dc28b4fdfed3a04cb0c209c96d738bb6677e76fcd6124a9fc8c3df5a8d`** — **exact match** to `TARGET.md:11`.
- **Visual inspection (`page_image`):**
  - **PDF p. 1:** *Chicago Journal of Theoretical Computer Science* 2012, Article 07, pp. 1–24; authors Amir M. Ben-Amram, Niels H. Christensen, Jakob Grue Simonsen*; `Received: October 11, 2011; revised: October 1st, 2012; published: October 16, 2012.`; keywords `complexity, hierarchy theorem, linear speedup, self-interpretation`; `DOI: 10.4086/cjtcs.2012.007`; CC BY license; **no conference precursor note**. (Omits the intermediate `August 20, 2012` revision listed on `contents.html`.)
  - **PDF p. 6 (Theorem 2.1):** Matches `TARGET.md:23-24` verbatim. Model text confirms alphabet containing `'0'` and `'1'` with `0` doubling as blank, one-way read-only input tape with end marker, two semi-infinite two-way read-write work tapes with left beginning-of-tape mark (`1-2T1-DM`, citing `[27]` and `[48]`).
  - **PDF p. 20 (§4, Open Problem 1):** Matches `TARGET.md:26-27` verbatim: *"1. Our result for Turing machines (Theorem 2.1) can perhaps be strengthened. For example, the lower bound assumed a one-way input tape. We conjecture that the lower bound also holds for machines where the input tape is two-way."*
- **Scope note:** `TARGET.md:31-39,51-55` cleanly distinguishes the proved prefixed family $L'_k$ (matching $(1 \pm \varepsilon)\frac{6}{5}n$ bounds for binary `2-2T1-DM`s with `{L, R, S}` moves) from unprefixed $L_k$, strictly `{L, R}` upper bounds, and Open Problems 2–5.

---

## 2. Local & Repo Registry Checks

| Check | Exact Query / Scope | Result |
|---|---|---|
| `targets/*/CONTESTED.md` | `grep -rilE "ben-amram\|ben_amram\|cjtcs\.2012\.007\|twoway-speedup\|no linear speedup\|picsti\|2-2t1-dm"` | **`0` hits** |
| `tools/novelty_grep.py` | `"ben-amram" "cjtcs.2012.007" "no linear speedup" "PICSTI" "2-2T1-DM" "twoway-speedup"` | `1` line / `783` files (`watch/snapshots/watch-3/arxiv-recent.md:1464`, unrelated Ben-Amram–Doménech–Genaim `[SAS 2019]` MΦRFs) |
| Palomar RSS | `watch/snapshots/watch-2/palomar_163.xml` | **`0` hits** |
| Formal Math Studies | `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies) | **`0` hits** |

---

## 3. Citation Graphs & Bibliographic APIs

| Source | Exact Query | Status / Count | Assessment |
|---|---|---|---|
| **OpenCitations v2** | `10.4086/cjtcs.2012.007` | `HTTP 200`, `count=0` | No indexed forward citations. |
| **Crossref** | `cjtcs.2012.007` | **`HTTP 429`** | Stopped immediately; not retried. |
| **Semantic Scholar** | `DOI:10.4086/cjtcs.2012.007` | `HTTP 200`, **`count=92` (CORRUPTED)** | **False DOI collision in S2:** returned 92 unrelated papers (2007–2026: `QMA(2)`, `PDQMA`, quantum PCPs, Reed–Muller codes, low-degree polynomials, bounded independence, even urban landuse in Gabane Village, Botswana). Follow-up exact-title lookup hit **`HTTP 429`** (stopped immediately). |
| **OpenAlex** | *(skipped)* | Daily IP `429` | Exhausted earlier at `2026-12-26T05:51Z`; skipped per quota rules. |
| **zbMATH Open API (`curl`)** | `ti:"Computational Models with No Linear Speedup"` | `HTTP 200` → **`Zbl 1286.68165`** | Confirms exact record: Ben-Amram, Christensen, Simonsen (*Chic. J. Theor. Comput. Sci.* 2012, `10.4086/cjtcs.2012.007`, KU link `7226af27-b73c-483d-8a71-b93f10a3e039`, `refs_count=0`). |
| **zbMATH Open API (`curl`)** | `/v1/document/1286.68165` | `curl (28)` timeout (15s) | Not retried. |
| **zbMATH Open API (`curl`)** | `computational+models+with+no+linear+speedup`; `no+linear+speedup+turing+two-way` | `HTTP 200` (unrelated) | Returned `Zbl 1442.62166` (logistic regression) and `Zbl 1465.68025` (ITCS 2021 proceedings). |
| **zbMATH Open API (`curl`)** | `ben-amram+christensen+simonsen`; `PICSTI+speedup` | `HTTP 000` (timeout) | Not retried. |

---

## 4. Mandatory External Registries & Web Searches

| Registry / Tool | Exact Queries | Counts / Hits | Assessment |
|---|---|---|---|
| **isitsolved.com** (`tools/isitsolved_watch.py query`) | `cjtcs.2012.007`; `linear speedup`; `Ben-Amram`; `PICSTI`; `two-way` | `{}`; `{'outclaim':1,'program':1}`; `{}`; `{}`; `{'doc':1,'open':22,'outclaim':59,'problem':1,'program':2,'question':1,'receipt':1,'report':298}` | `linear speedup` = `IIS-C-4039` (LP) & `bitcoin`. `two-way` top hits unrelated (2QCFA, 2Q1CA, 2NFA, optical/independence automata, two two-way heads). `report: 298` not exhaustively paginated. |
| **HAL** | `"Computational Models with No Linear Speedup"`; `"no linear speedup" "Turing"`; `"PICSTI" speedup`; `"Ben-Amram" "Simonsen" speedup` | `0 / 0 / 0 / 0` (`HTTP 200`) | Clear. |
| **Zenodo** | `"no linear speedup"`; `"cjtcs.2012.007"`; `"PICSTI"` | `timeout / 0 / 0` | `"no linear speedup"` read timed out (disclosed). |
| **Figshare POST** | `no linear speedup Turing`; `Ben-Amram Christensen Simonsen`; `PICSTI linear speedup` | `0 / 0 / 0` (`HTTP 200`) | Clear. |
| **DataCite** | `"cjtcs.2012.007"`; `"no linear speedup"`; `"PICSTI"` | `0 / 0 / 0` (`HTTP 200`) | Clear. |
| **HexagonMath** | `linear speedup`; `no linear speedup`; `ben-amram`; `simonsen`; `picsti`; `two-way input` | `0 / 0 / 0 / 0 / 0 / 0` (`HTTP 200`) | Clear. |
| **LeftToSolve** | `linear speedup`; `Ben-Amram`; `PICSTI` | `2 / 500 / 0` | `linear speedup`: async SGD & Gröbner bases. `Ben-Amram`: fuzzy match on `Ben` (top hits: Ben Green's Open Problem 14). |
| **MathDiscoveries** | `sitemap.xml` (`548` locs) | `0` hits | Clear. |
| **arXiv API** | `all:"no linear speedup"`; `all:"linear speedup" AND all:"two-way"`; `all:"PICSTI"`; `all:"linear speedup" AND all:"fixed alphabet"` | `10 / 1 / 0 / 0` | Top 5 of `no linear speedup` are federated RL/auto-research/ice sheet/TD/DPA; `linear speedup AND two-way` is `2211.14292v1` (federated optimization). |
| **GitHub API** | `"cjtcs.2012.007"`; `"no linear speedup" turing`; `"PICSTI"` | `0 / 0 / 21` (`HTTP 200`) | Top 10 of `PICSTI` are `picStitch`/`picstir`/`picstick` photo/PCB repos (unrelated). |
| **`search_web`** | `"Computational Models with No Linear Speedup" "Ben-Amram" "two-way" OR "Open Problem"`; `"linear speedup" "two-way" "fixed alphabet" "Turing machine" "1.5n" OR "1.2n" OR "2-2T1-DM"` | `2` queries | Returned only the CJTCS 2012 target paper, general linear-speedup references, and an unrelated bounded-counter-languages paper; **0** follow-ups settling Open Problem 1. |

- **New OA PDFs scanned:** **`0`** (no plausible follow-up candidate PDFs surfaced).

---

## 5. Disclosed Residuals & Limitations

1. **Citation-graph coverage gaps:** `OpenAlex` daily IP quota exhausted (`429` at `05:51Z`); `Crossref` returned `429`; `Semantic Scholar` returned a **corrupted DOI collision** (`92` unrelated `QMA(2)`/polynomial/quantum papers) on `10.4086/cjtcs.2012.007` and hit `429` on exact-title fallback; `zbMATH` `/v1/document/1286.68165` and author/PICSTI queries timed out (forward citations unavailable via zbMATH Open API). Gate 3 should prioritize fresh `OpenAlex` (once reset), `S2` title-search (not the colliding DOI), and `Crossref` forward citations.
2. **Search timeouts / partial pagination:** `Zenodo` `"no linear speedup"` read timed out; `isitsolved.com` `two-way` returned `report: 298` (not exhaustively paginated); `arXiv API` `all:"no linear speedup"` inspected top 5 of 10; `LeftToSolve` `Ben-Amram` inspected top 5 of 500 (fuzzy `Ben` match); `GitHub` `PICSTI` inspected top 10 of 21.
3. **Inaccessible / paywalled / gated sources (not bypassed):** `DBLP` (Anubis PoW `202`), `ECCC` (maintenance), `MathSciNet` / `Google Scholar` (paywalled / anti-bot).
