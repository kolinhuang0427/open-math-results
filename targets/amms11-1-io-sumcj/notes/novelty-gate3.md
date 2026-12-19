# Gate 3 Pre-Publish Novelty Receipt — `amms11-1-io-sumcj`

- **Timestamp (UTC):** `2026-12-14T17:46Z` (fresh `<1h` pre-publish check before Report `#403` push)
- **Checker:** `gate-5`
- **Verdict:** **PASS** (**`0` prior resolutions** of unweighted $1 \mid \mathrm{interval\ order} \mid \sum C_j$ strong $\mathsf{NP}$-completeness across untruncated `origin/main:RESULTS.md` [`7b37a4c7`, `11,156` lines] & `origin/main:targets/`, `CONTESTED.md` absent, `494` watch snapshots, `hexagonmath` [`3,972` works], `Okidoki9903/unsolved-science` ALL `7/7` PRs & `1/1` issue, `1337isnot1337/solved-conjectures` ALL `9/9` PRs & top `10` issues, global GH `"1510.04833" OR "1110.0512"` `0/0` & code `0`, **`OC AMMS11 = 25`**, **`S2 AMMS11 = 30`**, **`OC PBM18 = 31`** [incl. `2026` `2602.03444` & ALL `12/12` G2-unsampled `2020–2022` tail titled!], **`S2 PBM18 = 40`**, **`OC Sitters21 = 5/5`**, live `--no-cache` arXiv [`1510.04833` still latest **`v3`**, `query=1`], and fresh `google_search` [`2024–2026`]).
- **Previous receipt:** `notes/novelty-gate2.md` (`gate-4`, `2026-12-14T17:10Z`, PASS).
- **Duplicate folder status:** Confirmed `targets/pbm15-1510.04833-io-sumcj/TARGET.md` is now marked **`status: rejected`** (`updated: 2026-12-14T17:38:00Z`, *"Duplicate of targets/amms11-1-io-sumcj/"*).

## 1. Sources & Exact Refresh Results (`2026-12-14T17:44Z–17:46Z`)

| Source | Exact Query / Check | Result |
|---|---|---|
| `CONTESTED.md` | `ls -la targets/amms11-1-io-sumcj/CONTESTED.md` | **Absent** |
| Untruncated `origin/main:RESULTS.md` (`7b37a4c7`, `11,156` lines) | `grep -inE "amms\|1110\.0512\|interval order\|1510\.04833\|s10951-017-0519\|sitters\|ambühl\|mastrolilli\|moshkovitz\|schulman\|sumCj\|sum C_j\|single-machine scheduling"` | `4` unrelated hits (`Moshkovitz`, `Schulman` at L6194–6205, L6514, L10894). **`0` hits.** |
| `origin/main:targets/` | `git ls-tree --name-only origin/main targets/ \| grep -iE "amms\|pbm\|interval\|sumcj\|sched\|1510\|sitters"` | **`0` collisions** (`araujo-2611.14191`, `bonsma-1509.06357`, `fmnv-1405.2424`, `harary-1984`, `johnson-1985`, etc. all distinct) |
| `tools/novelty_grep.py` (`494` snapshot files) | `"1510.04833" "1110.0512" "s10951-017-0519" "interval order" "sum C_j" "Ambühl" "Mastrolilli"` | `16` lines across `11` files: `2612.17749v1` (Hell–Mastrolilli–Nevisi–Rafiey, *Minimum Cost Homomorphism*), `atlas-lean#49392` (`2+2` interval order characterization), `Pan–Skandera–Wang` permanents, zero-hit sweeps. **`0` relevant.** |
| `watch/snapshots/hexagonmath/works.json` (`3,972` works) | `1510.04833`, `1110.0512`, `s10951-017-0519`, `interval order`, `ambühl`, `ambuhl`, `mastrolilli`, `sitters`, `sumcj` → `0` each; `completion time` → `2` (`2612.00343`, `2611.00814`, coupon collection) | **`0` relevant** |
| Live `tools/isitsolved_watch.py query` | `"1510.04833"`, `"interval order scheduling"`, `"AMMS11"`, `"single machine interval order"`, retry `"1510.04833" "interval order"` | **Transient `HTTP 500`** (note: live check passed `0` relevant at G2 `17:10Z` and local snapshot `watch/snapshots/isitsolved/` is `0` via `novelty_grep.py`) |
| `Okidoki9903/unsolved-science` (live `gh api`) | ALL **`7/7`** PRs (`#3957`, `#3021`, `#3328`, `#627`, `#3700`, `#1349`, `#552`) & `1/1` issue (`#4175`) | **`0` relevant** |
| `1337isnot1337/solved-conjectures` (live `gh api`) | ALL **`9/9`** PRs (`#1899`, `#1192`, `#1968`, `#1551`, `#1489`, `#1808`, `#1442`, `#1105`, `#1308`) & top `10/47` issues (tokenized `"interval"` + `"order"` noise) | **`0` relevant** |
| Global GH PR/issue/code (`gh api`) | `is:pr` / `is:issue` `"1510.04833" OR "1110.0512"` (**`0/0`**); `code` `"interval order" "sum C_j" OR "total completion time" "NP-complete"` (**`0`**) | **`0` hits** |
| `OpenCitations` v2 (live `200 OK`) | `AMMS11 = 25` (unchanged vs G2); `PBM18 = 31` (unchanged vs G2; **NOW CLOSED** G2 gap: `2026` `arXiv:2602.03444v1` = *Multi-Core Parallelism in Blockchain Validation*, abstract verified; ALL `12/12` remaining `2020–2022` tail entries resolved via Crossref — incl. `s10951-021-00702-w` unit-length jobs, `focs52979.2021.00027` XNLP, `ejor`/`tcs`/`dam`/`cor`/`tre`/`apm`/`jifs` — **`0` solve unweighted `1 \| io \| sum C_j`**); `Sitters21 = 5/5` (unchanged vs G2) | **`0` new / `0` relevant** |
| `Semantic Scholar` (live `200 OK`) | `AMMS11 = 30` (unchanged vs G2); `PBM18 = 40` (live count retrieved); `ARXIV:1510.04833` = `429` | **Unchanged** |
| Live `tools/arxiv_fetch.py` (`--no-cache`) | `abs 1510.04833` (latest still **`[v3]`**); `query 'all:"interval order" AND (all:"completion time" OR all:"single machine" OR all:"single-machine")'` → `1` (`1307.4289v3`, Sitters PTAS) | **Confirmed open** |
| Fresh `google_search` (`2024–2026`) | `"interval order" "total completion time"...`, `"1 \| interval order" "sum C"...`, `"1510.04833" OR "Prot" "Bellenguez"...`, `"quasi-interval order" OR "over-interval order"...` | **`0` resolutions** |

## 2. Bibliographic Audit (`PROOF.md` References `1–11`)

- **Zero unrefereed preprint dependencies.** All 11 references in `PROOF.md` are peer-reviewed publications or standard monographs (verified `10/10` journal/conference DOIs via Crossref `200 OK` in G2 + Garey & Johnson 1979 monograph), and core DOIs re-confirmed live `200 OK` in G3:
  - `AMMS11`: `10.1287/moor.1110.0512` — *Math. Oper. Res.* **36**(4):653–669 (2011) — **OK**.
  - `PBM18`: `10.1007/s10951-017-0519-z` — *J. Scheduling* **21**(1):3–16 (2018; `arXiv:1510.04833v3`, Jan. 24, 2017) — **OK**.
  - `Sitters21`: `10.1137/19M126918X` — *SIAM J. Comput.* **50**(5):1580–1602 (2021) — **OK**.
  - Plus `[2]–[9]` (Chardon–Moukrim 2005, Fishburn 1970, Garey–Johnson 1979, Karp 1972, Lawler 1978, Lenstra–Rinnooy Kan 1978, Moukrim 1999, Papadimitriou–Yannakakis 1979) verified in `notes/novelty-gate2.md`.
- *Scope accuracy:* Unweighted $1 \mid \mathrm{interval\ order} \mid \sum C_j$ is strongly $\mathsf{NP}$-complete (and hence superclasses `qio` and `oio` are strongly $\mathsf{NP}$-hard); `Prop. 2` ($O(N \log N)$ for $\le 3$ distinct processing times) and `§6` (17-job `AMMS C_5` unweighted LOP-LP integrality gap `1858 < 1860`) are cleanly stated.

## 3. Honest Coverage Gaps

- Live `isitsolved.com` returned transient `HTTP 500` at `17:44Z–17:45Z` (live check passed `0` relevant at G2 `17:10Z`; local snapshot `watch/snapshots/isitsolved/` searched `0` via `novelty_grep.py`).
- `S2 ARXIV:1510.04833` returned `HTTP 429` (covered by `S2 PBM18 = 40` count + `OC PBM18 = 31/31` `2020–2026` titled!).
- Tokenized `1337isnot1337` issue query (`47` hits from `"interval"` + `"order"`): inspected top `10/47` (all unrelated); `0` hits for `1510.04833` / `1110.0512` globally.
- Paywalled Springer/INFORMS/SIAM/Elsevier PDFs (verbatim open question checked directly in `arXiv:1510.04833v3`), `pequalnp.com` SPA internals, non-English papers, direct X/Twitter posts, and unpublished preprints submitted after `2026-12-14T17:46Z` are outside bounded coverage.
