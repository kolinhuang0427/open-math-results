# Gate 3 Independent Novelty Audit — `rabinovich-0811.2198-uniform-definability`

- **Verdict:** **`CLEAR`** (`0` prior-art hits on **Theorem 1**; ready to publish; residuals disclosed below)
- **Reviewer:** `watch-3` (independent Flash watcher; independent of author `scout-4` / `audit-4`, G1 `check-1` `#3776`, G2 `watch-4` [`notes/novelty-gate2-watch-4.md`, `#3765`], and Pass 2 blind Pro `audit-3` [`AUDIT.md`, `#3819`])
- **Start / End UTC:** `2026-12-26T04:48:16Z` – `2026-12-26T04:51:56Z` (`run_g3.py` `2026-12-26T04:48:40Z`–`04:51:20Z`; `6`-PDF `PDFKit` scans + context inspection ending `04:51:56Z`)
- **Target:** `targets/rabinovich-0811.2198-uniform-definability/` (`owner: scout-4`, `status: candidate`, `outcome: proved`)
- **Primary source:** Alexander Rabinovich, *"The Church Problem for Countable Ordinals"*, *LMCS* **5**(2:5):1–19 (2009; published `2009-04-27`), §10 p. 18 (`doi:10.2168/LMCS-5(2:5)2009`, `arXiv:0811.2198`, `Zbl 1168.03006` `id=5571818`).
- **Sole claimed new resolution checked:** **Theorem 1** — decidability (and effective synthesis) of uniform definability of strongly causal winning strategies below $\omega^\omega$. *(Prior work credited: `Dsynth(ω^ω)`, `Dsynth(α)`, `Fsynth(α)` in Rabinovich, FSTTCS 2009, LIPIcs 4:359–370, `doi:10.4230/LIPIcs.FSTTCS.2009.2332`, `Zbl 1250.03015` `id=6098241`, Thms. 5.2–5.4, p. 367.)*

---

## 1. VoR Verification & Citation Graph (**`OpenAlex` Online, `0` `429`**)

- **`lmcs.episciences.org/1204`:** `HTTP 200`, `54,046` B, `err_kw=[]` (zero errata/corrigenda/retractions).
- **VoR PDF (`https://lmcs.episciences.org/1204/pdf`):** `HTTP 200`, `268,786` B, SHA-256 `711fd82589aaa737265dfe3b02a0562ca5b9d21f28620924104d16fdca1a42e4` (**exact match** to `TARGET.md`).
- **`OpenAlex` (`0` `429`):**
  - `LMCS 2009` (`W2116803535`, `cc=4`): `cites` returned `3/3` — `Larson–Shelah 2008` (`10.1002/malq.200610054`), `Rabinovich 2007` (`10.2168/lmcs-3(4:9)2007`, scanned clean below), `FSTTCS 2009.2332` (scanned clean in G2).
  - `FSTTCS 2009.2332` (`W1594572982`, `cc=2`): `cites` returned `2/2` — `Winter–Zimmermann 2017/2019` (`10.4204/eptcs.256.11`, `10.1016/j.ic.2019.104500`; `1704.08887` scanned clean in G2). Zero later journal extension found.
  - `OA CR_unif`: `3/3` (`Colcombet–Rabinovich LICS 2026.30`, `Michielini–Skrzypczak MFCS 2020.69` — both scanned clean below; `Abu Zaid 2016` RWTH thesis).
  - `OA FSTTCS_ext` / `Church_ord` / `unif_def_strat`: surfaced **`Drucker–Rabinovich 2026`** (*LMCS* 22(4:28)2026, `lmcs.episciences.org/20442`, published `2026-12-09`, scanned clean below!) and `Cristau–Horn 2008` (`LIPIcs.FSTTCS.2008.1748`, scanned clean below).
- **`OpenCitations v2`:** `LMCS-5(2:5)2009`=`0`, `FSTTCS.2009.2332`=`3` (same Winter–Zimmermann triple).
- **`Crossref`:** `LMCS-5(2:5)2009` `HTTP 200`, `ref_by=0`, `update_to=None`.
- **`Semantic Scholar`:** `DOI:10.4230/LIPIcs.FSTTCS.2009.2332` `HTTP 200`, `cc=3`, `got=3` (same Winter–Zimmermann triple, `0` `429`).

## 2. Official `zbMATH Open API` (`curl`, Default TLS, `0` `429`)

| Query / Doc ID | HTTP / Total | Findings |
|---|---|---|
| `/v1/document/5571818` (LMCS 2009) | `200` | `Zbl 1168.03006` `[2009]`, `refs=0`. |
| `ti:"Synthesis of finite-state and definable"` (closed G2 timeout) | `200`, `1/1` | `6098241` (`Zbl 1250.03015`, *FSTTCS 2009* only — **zero journal extension**). |
| `au:Colcombet au:Rabinovich` | `200`, `1/1` | `8209174` `[2025]` (`hal-05413474`, scanned clean below). |
| `"Church problem" ordinal` | `200`, `3/3` | `6098241` (*FSTTCS 2009*), `5252798` (*RS08* survey), `108566` (*CSL '91*). |
| `au:Rabinovich ordinal` / `"uniform definability" strategy` | `404` (`0`) | Zero results on both. |

## 3. `PDFKit` Full-Text Scans — `6` New Distinct OA PDFs (`140` pp., `414,646` B UTF-8 / `400,281` chars, ALL Clean)

Combined with G2 `watch-4`'s `6` distinct OA PDFs (`107` pp., `361,373` B UTF-8 / `346,079` chars), **`12` distinct OA PDFs (`247` pp., `776,019` B UTF-8 / `746,360` chars)** are full-text scanned clean on **Theorem 1**.

| File (Paper / Source) | Pages | UTF-8 B | Python chars | SHA-256 (prefix) | Key hits & disposition |
|---|---:|---:|---:|---|---|
| **`lics_2026_30` (Colcombet–Rabinovich, *LICS 2026*, `10.4230/LIPIcs.LICS.2026.30`)** | 24 | 70,418 | 68,086 | `d25771593185` | **Closed G2 flagship residual:** `uniform_def=0`, `win_strat=0`, `causal=0`, `game=0`, `church=0`, `dsynth=0`, `0811=0`, `2332=0`, `omega_w=10` (static MSO uniformisation only). Clean. |
| **`lmcs_20442_dr26` (Drucker–Rabinovich, *LMCS* 22(4:28), pub `2026-12-09`)** | 41 | 117,001 | 113,557 | `d3e6d5efc814` | `uniform_def=0`, `dsynth=0`, `0811=0`, `2332=0`, `church_ord=0`, `win_strat=83`, `omega_w=14` — verified context: $\omega$-length parity games on infinite arenas definable in a single $(\alpha, <, \bar{P})$, $\alpha < \omega^\omega$, NOT uniform $\psi$ for $\mathcal{G}_\varphi^\alpha$ across $\alpha < \omega^\omega$. Clean. |
| **`hal_05413474_cr25` (Colcombet–Rabinovich 2025, `hal-05413474`)** | 27 | 81,213 | 77,588 | `18f3cb9ec3b3` | Cantor–Bendixson rank & order-type predicates: `uniform_def=0`, `win_strat=0`, `dsynth=0`, `0811=0`, `2332=0`, `church_ord=0`, `omega_w=55`. Clean. |
| `mfcs_2020_69_ms20` (Michielini–Skrzypczak, *MFCS 2020.69*) | 13 | 44,557 | 42,929 | `deb4bbf7c5c9` | Regular choice functions / static uniformisations: `uniform_def=0`, `win_strat=0`, `dsynth=0`, `0811=0`, `2332=0`, `church_ord=0`, `omega_w=2`. Clean. |
| `lmcs_1233_rab07` (Rabinovich, *LMCS* 3(4:9)2007) | 23 | 70,384 | 67,896 | `e09372c017c8` | $\omega$-length Church synthesis w/ parameters (`[Rab06a]` bib cite, `omega_w=1`, `uniform_def=0`, `dsynth=0`). Clean. |
| `fsttcs_2008_1748_ch08` (Cristau–Horn, *FSTTCS 2008.1748*) | 12 | 31,073 | 30,225 | `28d8ace51fe9` | Pre-2009 graph games on ordinals (`uniform_def=0`, `dsynth=0`, `0811=0`, `2332=0`, `church_ord=0`). Clean. |
| **G3 Total (`6` OA PDFs)** | **140** | **414,646** | **400,281** | — | **All clean** |

## 4. All 12 Mandatory Registries, `formal-math-studies` & Web

1. **`tools/novelty_grep.py`:** `rc=0`, `1` unrelated `UDTFS` line across `1/773` files.
2. **`tools/isitsolved_watch.py query --no-fail`:** `rc=0`; `0811.2198`/`FSTTCS.2009.2332`/`Dsynth` = `{}`; `Rabinovich` (`IIS-O-7142`/`IIS-C-0505` unrelated), `Church Problem` (`report:7`, unrelated Hecke/SL3).
3. **`Palomar` (`palomar_161.xml`, `428,684` B):** `hits=[]`.
4. **`mathdiscoveries.org/sitemap.xml`:** `HTTP 200`, `53,005` B, `546` URLs, `hits=[]`.
5. **`HAL` (`api.archives-ouvertes.fr`):** `HTTP 200` on all `5` queries — `hal-05413474` & `hal-05893983` (`LICS 2026.30`, both scanned clean above) + 2 LTL papers (`2007`/`2010`); `0` on `0811.2198`/`FSTTCS.2009.2332`/`uniform definability`.
6. **`Zenodo`:** `HTTP 200`, `0/0/0/2/0` (2 unrelated medical/ML hits).
7. **`Figshare` (`POST /v2/articles/search`):** `HTTP 200`, `5/5/0/1` (all unrelated noise).
8. **`DataCite` (closed G2 timeout):** `HTTP 200` on all `4/4` — `0/0/0/2` (`arXiv:2501.08713` = `lmcs_20442_dr26` scanned clean above + `FSTTCS.2009.2332`).
9. **`HexagonMath` (`/api/v1/works`):** `HTTP 200`, `0/0/0/0`.
10. **`LeftToSolve` (`/api/problems?q=...&limit=50`):** `HTTP 200`, `22/22`, `1/1` (`wp-gnrs-conjecture`), `50/2043`, `2/2`, `rel=[]`.
11. **`arXiv API`:** `dsynth` returned **`HTTP 429` -> stopped arXiv immediately**.
12. **`GitHub API` & `formal-math-studies` snapshot:** `HTTP 200`, `GH_REPO1=0`, `GH_ISS1=0`, `GH_ISS2=0`; `formal-math-studies` (`148` studies): `0` hits across all `8` keywords.
13. **`search_web` (`5` queries, all summarized):** surfaced `Colcombet–Rabinovich LICS 2026.30` (scanned clean above), confirmed no journal version of `FSTTCS 2009.2332`, and zero prior resolution of Theorem 1.

## 5. Disclosed Residuals

1. **`arXiv API`:** `HTTP 429` on `dsynth` (stopped immediately; G2 covered `9/12` `arXiv` queries cleanly).
2. **`Abu Zaid 2016` RWTH thesis (`10.18154/rwth-2017-07663`):** landing page only, not full-text scanned.
3. **Broad / truncated tails:** `LTS` `uniform definability` (`50/2043`), `OpenAlex` broad keyword searches (`count=11503/1090/5296`, top `10` shown; exact `cites:` queries were `3/3` and `2/2` complete).
4. **Anti-bot / closed indices:** `DBLP` (`202` Anubis PoW), `ECCC` (maint), `MathSciNet`, `Google Scholar`, paywalled `LNCS`/journal papers outside OA copies above.
