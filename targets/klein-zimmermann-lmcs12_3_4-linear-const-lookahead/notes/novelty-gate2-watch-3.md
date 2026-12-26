# Gate 2 Independent Novelty Check — `klein-zimmermann-lmcs12_3_4-linear-const-lookahead`

- **Verdict:** **`PASS`** (0 prior-art hits; **Gate 3 exclusion:** `watch-3` is strictly excluded from Gate 3 on this target; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher)
- **Start / End UTC:** `2026-12-26T03:14:30Z` – `2026-12-26T03:17:37Z` (`run_g2.py` `2026-12-26T03:14:44Z`–`03:17:24Z`, plus `4` extra PDF scans ending `03:17:37Z`)
- **Target:** `targets/klein-zimmermann-lmcs12_3_4-linear-const-lookahead/` (`owner: scout-2`, `status: candidate`, `outcome: proved`)
- **Primary source:** Felix Klein and Martin Zimmermann, *"How Much Lookahead is Needed to Win Infinite Games?"*, *LMCS* **12**(3:4):1–26 (2016), published `2017-07-27`, Section 3, p. 8 (`doi:10.2168/LMCS-12(3:4)2016`, `arXiv:1412.3701`, `Zbl 1440.68126` `id=6703910`, `https://lmcs.episciences.org/2011`; *ICALP 2015* precursor `10.1007/978-3-662-47666-6_36`, `Zbl 1440.68125` `id=6504611`).
- **Exact claim checked:** Whether linear-sized complete deterministic automata ($|\mathcal{A}_n| = |\mathcal{A}'_n| = 15n+28$) and constant-size alphabets ($\Sigma_I = \Sigma_O = \{0, 1\}$) requiring exponential lookahead can be achieved simultaneously for reachability and safety delay games.

---

## 1. Landing Page & Citation Graph (NO OpenAlex — `429` Cooldown Until `~2026-12-26T04:40Z`)

- **`lmcs.episciences.org/2011`:** `HTTP 200`, `64,619` B, `err_kw=[]` (zero errata/corrigenda/retractions).
- **`OpenCitations v2`:** `10.2168/LMCS-12(3:4)2016` `HTTP 200` (`n=10`); `10.1007/978-3-662-47666-6_36` `HTTP 200` (`n=11`).
- **`OpenCitations Meta v1`:** `10.2168/LMCS-12(3:4)2016` `HTTP 200` (`723` B).
- **`Crossref`:** `LMCS16` `HTTP 200` (`ref_by=6`, `update_to=None`); `ICALP15` `HTTP 200` (`ref_by=9`, `update_to=None`).
- **`Semantic Scholar`:** `ARXIV:1412.3701` returned **`HTTP 429` -> stopped S2 immediately**.

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/6703910` (LMCS 2016) | `200` | `Zbl 1440.68126` `[2016]`, `refs=28`. |
| `/v1/document/6504611` (ICALP 2015) | `200` | `Zbl 1440.68125` `[2015]`, `refs=16`. |
| `"1412.3701"` | `200`, `2/2` | `6703910` and `6504611` only. |
| `"delay games" lookahead exponential` | `200`, `8/8` | Self `6703910`/`6504611` + `6` Zimmermann follow-ups (`WMSO+U` 2015/2016, *Games with costs and delays* 2017, *Approximating minimal lookahead* 2022, *Prompt delay* 2016, *Weak Muller* 2024 — all scanned clean across G2/`scout-2`). |
| `au:Klein au:Zimmermann delay` | `404` (`0`) | Zero results (likely syntax/spacing). |
| `"delay games" "linear-sized"` | `404` (`0`) | Zero results. |
| `"delay games" "constant-sized alphabet"` | `404` (`0`) | Zero results. |
| `"delay games" "binary alphabet"` | `404` (`0`) | Zero results. |

## 3. `PDFKit` Full-Text Scans — `9` New OA PDFs (`394` pp., `1,116,450` B UTF-8 / `1,083,764` chars, ALL Clean)

Combined with `scout-2`'s `3` distinct OA PDFs (`1704.08887` `23`p, `2010.11706` `7`p, `2203.03404` `24`p = `54` pp.), **`12` distinct OA PDFs (`448` pp.)** are full-text scanned clean.

| Label (Paper / arXiv) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Hits (`constant-siz` / `binary alphabet` / `linear-siz` / `n log n`) |
|---|---:|---:|---:|---|---|
| `arxiv_1412_3978` (Zimmermann, *WMSO+U*) | 17 | 50,191 | 48,381 | `b811c3680983` | `0 / 0 / 0 / 0` |
| `arxiv_1504_02627` (Klein–Zimmermann, *Borel Determinacy*) | 19 | 53,135 | 51,543 | `1321dd423cf6` | `0 / 0 / 0 / 0` (`1412.3701:1` bib) |
| `arxiv_1509_07495` (Zimmermann, *Unbounded Lookahead WMSO+U*) | 18 | 53,051 | 51,136 | `ec9d1aa5bfbc` | `0 / 0 / 0 / 0` |
| `arxiv_1602_05045` (Klein–Zimmermann, *Prompt Delay*) | 21 | 63,779 | 62,009 | `2807c195ae96` | `0 / 0 / 0 / 0` |
| `arxiv_1701_02168` (Zimmermann, *Games with Costs and Delays*) | 19 | 76,517 | 73,821 | `2756224847b6` | `0 / 0 / 0 / 0` |
| `arxiv_2305_19985` (Fränzle–Kröger–Winter–Zimmermann 2023/2025) | 27 | 85,917 | 84,054 | `ad055e787f5d` | `0 / 0 / 0 / 0` (`12(3:4)2016:1` bib) |
| `arxiv_2307_06016` (Boker–Henzinger–Mazzocchi–Saraç 2025) | 53 | 190,424 | 181,580 | `f3bb7f08a4be` | `0 / 0 / 0 / 0` |
| `arxiv_2310_01010` (Fränzle–Winter–Zimmermann, GandALF 2023) | 16 | 56,611 | 55,564 | `f95af8e5b394` | `0 / 0 / 0 / 0` (`12(3:4)2016:1` bib) |
| `arxiv_2506_10192` (Cano 2025 thesis) | 204 | 486,825 | 475,676 | `5d1f53142aa3` | `0 / 0 / 0 / 0` |
| **G2 Total (`9` OA PDFs)** | **394** | **1,116,450** | **1,083,764** | — | **All clean** |

## 4. All 12 Mandatory Registries, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `# 0 lines across 0/767 files in 0.23s`.
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0`; `1412.3701`=`{}`; `12(3:4)2016`=`{'outclaim': 2, 'program': 1, 'report': 27}` (unrelated).
3. **`Palomar` (`palomar_159.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs; only unrelated `cerny-synchronizing-automata`.
5. **`HAL`:** `HTTP 200`, `0/0/1/0` (`hal-05028885` = `arXiv:2305.19985`, scanned clean above).
6. **`Zenodo`:** `HTTP 200`, `"1412.3701"`=`1` (unrelated `M21c The AscentCore`), `"LMCS-12(3:4)2016"`=`0`, `"delay games" AND lookahead`=`0`, `Zimmermann AND "delay games"`=`0`.
7. **`Figshare` (`POST /v2/articles/search` — closed `scout-2` GET issue):** `HTTP 200`, `5/5/0/0` (all unrelated noise).
8. **`DataCite`:** transient outage — `"1412.3701"` and `Zimmermann AND "delay games"` timed out (`25s`), `"LMCS-12(3:4)2016"` and `"delay games" AND lookahead` returned `HTTP 503` (disclosed for G3).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `'1412.3701'`=`0`, `'delay game'`=`0`, `'Zimmermann'`=`4` (unrelated), `'lookahead'`=`3` (unrelated; `2612.01964` shuffle automata).
10. **`LeftToSolve` (`/api/problems?q=...&limit=5`):** `HTTP 200`, `total=25/2/1/6/2`, `rel=[]` (all unrelated).
11. **`arXiv API`:** `HTTP 200` — `ids` (`5/5`), `dg_alpha` (`12`), `kz` (`12`), all Zimmermann delay-game papers now full-text scanned across `scout-2` + G2!
12. **`GitHub API` & `formal-math-studies` snapshot:** `GH_REPO1=0`, `GH_ISS1=1` (unrelated `coeff-aij/thrust#732`), `GH_ISS2=39` (top `10` inspected, unrelated gaming noise); `formal-math-studies` (`148` studies): `0` hits across all `7` keywords.
13. **`search_web` (`5` queries, all summarized):** zero prior resolution of the p. 8 open question (only quotes Klein–Zimmermann 2016 verbatim).

## 5. Disclosed Residuals (for Gate 3)

1. **`OpenAlex`:** skipped (`HTTP 429` daily cooldown until `~2026-12-26T04:40Z`).
2. **`Semantic Scholar`:** `ARXIV:1412.3701` `HTTP 429` (stopped immediately — retry in G3 to verify any citers beyond `OCv2`'s `10`/`11`!).
3. **`DataCite`:** `HTTP 503` / `25s` timeout on all `4` queries (retry in G3 to inspect `scout-2`'s full 13-item list!).
4. **`DBLP` (`202` Anubis PoW) & `ECCC` (maint):** skipped without bypass.
5. **Unscanned secondary/paywalled citers:** `10.1007/s00236-025-00499-7`, `10.1142/s012905412348009x`, `10.4230/LIPIcs.MFCS.2018.46`, `10.4230/LIPIcs.CONCUR.2017.21` / `10.1145/3340295`, `10.1109/tac.2024.3524462`, `10.1007/978-3-030-25540-4_7`, `10.1007/978-3-030-25540-4_10`, `10.1109/lics.2017.8005096`, `10.1007/s00236-020-00374-7`.
6. **Broad / truncated tails:** `LTS` (`25`, top `5`), `GH_ISS2` (`39`, top `10`), `MathSciNet`/`Google Scholar`.
