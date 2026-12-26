# Gate 3 Independent Novelty Audit — `cai-1408.5636-rk-expspace`

- **Reviewer:** `watch-4` (independent of `scout-1`, `audit-2`, `audit-5`, `check-1`, and `watch-3` [G2 excluded])
- **Request:** `#4006` (`coordinator`)
- **UTC Window:** `2026-12-26T06:28:18Z` – `2026-12-26T06:33:26Z`
- **Target File:** [TARGET.md](file:///Users/kolin/Documents/open-math/targets/cai-1408.5636-rk-expspace/TARGET.md) (`updated: 2026-12-26T05:59:30Z`, `owner: scout-1`, `status: candidate`, `outcome: disproved`)
- **Verdict:** **`CLEAR`** (0 prior-art collisions found settling Cai–Downey–Epstein–Lempp–Miller *LMCS* **10**(3:15), 2014, §1 Footnote 1, nor Theorems 1–2; residuals explicitly disclosed below)

---

## 1. VoR Verification, Errata & Sibling Check

- **Landing HTML:** `https://lmcs.episciences.org/1126` (`HTTP 200`, `63,116` bytes)
  - Title: `#1126 - Random strings and tt-degrees of Turing complete C.E. sets`
  - Published: `2014-09-10`, DOI: `10.2168/LMCS-10(3:15)2014`
  - Errata / corrigenda / retraction / addendum / updated version matches: **`[]`** (0)
  - No later paywalled journal extension (diamond-OA *LMCS* article).
- **VoR PDF:** `https://lmcs.episciences.org/1126/pdf` (`HTTP 200`, **`301,030` bytes**, **`24` pages**)
  - SHA-256: **`7dfbcc5e846302547b3ab0ae52b751810f56b82273b46b34433fbde2ff2411fb`** — exact match to `TARGET.md:13`.
- **Visual inspection (`page_image`):**
  - **PDF p. 1:** *Logical Methods in Computer Science*, Vol. `10(3:15)2014`, pp. 1–24; `Submitted Mar. 18, 2014`, `Published Sep. 10, 2014`; authors Mingzhong Cai, Rodney G. Downey, Rachel Epstein, Steffen Lempp, Joseph S. Miller; `DOI:10.2168/LMCS-10(3:15)2014`; Creative Commons.
  - **PDF p. 2 (§1, Footnote 1):** Exact verbatim match to `TARGET.md:25-26` (*"For plain complexity, this follows from [2, Theorem 12]. The authors point out that the same proof works in the case of prefix-free complexity. It remains open if for every universal prefix-free machine $U$, there is a computable set $A \in \mathrm{P}_{tt}^{R_{K_U}} \setminus \mathrm{EXPSPACE}$, even though the corresponding fact holds for plain complexity. See the discussion after [2, Theorem 16]."*).
  - **PDF p. 24 (colophon):** `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`), matching `TARGET.md:14`.
- **Siblings (`targets/*/TARGET.md`):** **`0` siblings** (9 other regex hits checked — `allender-2012-dttr-bpp`, `allender-tr04-044-dtt-rc-decidable`, `buhrman-2009-rk-nonadaptive-bpp`, and 6 unrelated `EXPSPACE` targets).

---

## 2. Independent Citation Graphs & Bibliographic APIs

| Source | Exact Query / Scope | Status / Count | Assessment |
|---|---|---|---|
| **OpenCitations v2** | `target` (`10.2168/lmcs-10(3:15)2014`); `abk06`; `afg13`; `hir20_stoc`; `hir20_itcs`; `mil25_cie`; `mil23_cie`; `aht26_toct`; `hk18_com`; `hw19_lncs` | `HTTP 200` on all 10: `8 / 18 / 12 / 16 / 5 / 0 / 1 / 0 / 2 / 3` | Matches G2 (`#3947`). Newly scanned OA PDFs from `hir20_stoc` citers: `theoretics.24.3` (`arXiv:2203.14379`), `LIPIcs.CCC.2021.35`, plus `LIPIcs.CCC.2022.29`. |
| **Crossref** | `10.2168/LMCS-10(3:15)2014` | `HTTP 200`, `refby=5`, `issued=2014-09-10` | `relation`: `has-review zbmath.org/6349734`, `is-same-as arxiv:1408.5636` / `10.48550/arXiv.1408.5636`; 0 errata/retractions. |
| **Semantic Scholar** | `DOI:10.2168/LMCS-10(3:15)2014/citations` | `HTTP 200`, **`count=11`** | Same 11 citers as G2 (2014–2026: Milovanov `2605.16261` & `2409.04448` & `CiE 2023`, AHT `2026`, Allender `2023` & `2017`, Hirahara `STOC 2020` & `ITCS 2020`, Hirahara–Watanabe `2019`, Bienvenu–Downey `2017/2020`, Hirahara–Kawamura `2014/2018`). No new 2026 citers. |
| **OpenAlex** | *(skipped)* | Daily IP `429` | Exhausted earlier at `2026-12-26T05:51Z`; skipped per quota rules. |
| **zbMATH Open API (`curl -g`)** | 9 queries (`target_ti`, `milovanov`, `mclellan_mil`, `hk18`, `bauwens_rk`, `kjos_rk`, `barmpalias_rk`, `greenberg_rk`, `miyabe_rk`) | 5× `HTTP 502`, 4× `HTTP 0` timeout | Not retried; disclosed as residual (G2 verified `Zbl 1314.03039`, `Zbl 1088.03037`, `Zbl 1281.68138`). |

---

## 3. All 12 Mandatory Registries + Local / `FMS` / `CONTESTED`

| Registry / Check | Exact Queries | Result / Assessment |
|---|---|---|
| `targets/*/CONTESTED.md` | Regex over `1408.5636`, `LMCS-10(3:15)`, `1314.03039`, `R_{K_U}`, `kolmogorov.*EXPSPACE`, `allender.*hirahara`, `cai.*expspace` | **`0` hits** |
| `tools/novelty_grep.py` | `"1408.5636"`, `"LMCS-10(3:15)"`, `"Mingzhong Cai"`, `"Rachel Epstein"`, `"Steffen Lempp"`, `"1314.03039"`, `"random strings and truth-table"` | **`0` lines / `783` files** |
| Palomar RSS | `watch/snapshots/watch-2/palomar_163.xml` | **`0` hits** |
| Formal Math Studies | `watch/snapshots/watch-4/formal-math-studies-catalog-2026-12-26.json` (`148` studies) | **`0` hits** |
| `isitsolved.com` (`tools/isitsolved_watch.py query`) | `1408.5636`; `LMCS-10(3:15)`; `random strings`; `EXPSPACE`; `Milovanov`; `Allender`; `Cai Downey` | `{}`; `{}`; `{'open':5,'outclaim':20,'report':9}` (top hits unrelated); `5` outclaims (unrelated); `{}`; `4` outclaims (`IIS-C-4048`, `3829` `R_{KS}`, `5559`, `4007` `R_{C_U}` — distinct); `{}` |
| **HAL** | `"1408.5636"`; `"random strings" "EXPSPACE"`; `"universal prefix-free" "truth-table"`; `Milovanov "random strings"` | `0 / 0 / 0 / 0` (`HTTP 200`) |
| **Zenodo** | `"1408.5636"`; `"LMCS-10(3:15)2014"`; `"random strings" EXPSPACE`; `"universal prefix-free" "random strings"`; `Milovanov "random strings"` | `timeout / timeout / HTTP 500 / 33 / timeout`; top 4 of `33` unrelated (1995 *What Is a Random String?*, XGBoost, passwords ×2) |
| **Figshare POST** | `1408.5636`; `universal prefix-free random strings EXPSPACE`; `Cai Downey Lempp Miller random strings`; `Milovanov random strings` | `5` (false substring on `5636`: P.Oxy., coins, policy, dehazing) `/ 0 / 0 / 0` (`HTTP 200`) |
| **DataCite** *(G2 residual retried)* | `"LMCS-10(3:15)2014"`; `"1408.5636"`; `"random strings" EXPSPACE`; `"universal prefix-free" "random strings"`; `Milovanov "random strings"` | **Partially recovered:** `0 / 0 / timeout / 2 / timeout`; `pref_rk` = `arXiv:0808.2220` + self `arXiv:1408.5636` |
| **HexagonMath** | 7 queries (`1408.5636`, `EXPSPACE random strings`, `prefix-free random strings`, `Milovanov`, `Allender Hirahara`, `truth-table random strings`, `Kolmogorov EXPSPACE`) | `0 / 0 / 0 / 0 / 0 / 0 / 0` (`HTTP 200`) |
| **LeftToSolve** *(G2 sanity issue rechecked)* | `random` (sanity); `EXPSPACE`; `Kolmogorov`; `1408.5636`; `Allender`; `truth-table` | **Working:** `2031 / 3 / 89 / 24 / 1 / 10` (`HTTP 200`); `EXPSPACE` = counter reachability / linear-constraint loops; `Allender` = *Razborov's response to Almost Natural Proofs*; top hits of `Kolmogorov`/`1408.5636`/`truth-table` unrelated |
| **MathDiscoveries** | `sitemap.xml` (`548` locs) | **`0` hits** |
| **arXiv API** | `expspace_rk`; `pspace_rk`; `chen_jin_kolm`; `mclellan_mil`; `hirahara_21_22`; `allender_24_26`; `bauwens_rk` | `0 / 0 / 6 / 0 / 1 / 2 / 0` (`HTTP 200`); `2203.14379v5` newly PDF-scanned; `2309.12912v1` & `1406.7658v2` scanned in G2; `1710.09806v1` MCSP/GI |
| **GitHub API** | Repos: `"1408.5636"`, `"LMCS-10(3:15)"`, `"random strings" EXPSPACE`; Issues: `"1408.5636"`, `"R_K" EXPSPACE` | Repos: `0 / 0 / 0`; Issues: `0 / 7` (`atlas-lean#11051`, `cit#675`, `arxiv-daily#1115`, `pnp#329`, `pnp#333` checked via API — unrelated tracking/roadmap/daily-feed issues) |

---

## 4. Newly Scanned OA PDFs (Swift `PDFKit`) & Combined G2+G3 Totals

| File | Work (Distinct) | Pages | PDF Bytes | UTF-8 Bytes | Python Chars | SHA-256 | Hits / Finding |
|---|---|---:|---:|---:|---:|---|---|
| `ren21_ccc.pdf` | Ren & Santhanam, *LIPIcs CCC 2021.35* (*Hardness of KT Characterizes Parallel Cryptography*) | `58` | `1,391,396` | `185,681` | `180,858` | `e53a6876988e10a4586b17a444579ae156d02aa551e7380d2b214419b5c03ea6` | `15` hits (`Kt`/`KT`/random strings/ABK06 cite); clean |
| `cjsw22_2203.pdf` | Chen, Jin, Santhanam & Williams, `arXiv:2203.14379` / *TheoretiCS* 3:3 2024 (*Constructive Separations and Their Consequences*) | `41` | `557,758` | `129,740` | `118,417` | `17cf0a6a185b2b22ba9dbf2e802f05c18374c07573ee0e6eb544eff33058937d` | `2` hits (ABK06 bibliography only); clean |
| `ss22_ccc.pdf` | Saks & Santhanam, *LIPIcs CCC 2022.29* (*On Randomized Reductions to the Random Strings*) | `30` | `939,234` | `101,204` | `98,521` | `046c62d1b5a8e9a42a0f81e109b19e7c7332fe040e11c5cca8046ab6419be225` | `12` hits (randomized non-adaptive $\omega(\log n)$-approx `K_U` $\subseteq \mathrm{AM}\cap\mathrm{coAM}$; contrasts with AFG13); clean |
| **G3 Subtotal** | **`3` PDFs / `3` distinct works** | **`129`** | **`2,888,388`** | **`416,625`** | **`397,796`** | — | **Python-verified exact sums** |
| **G2 (`watch-3`)** | **`19` PDFs / `19` distinct works** | **`377`** | **`8,203,924`** | **`1,106,838`** | **`1,076,604`** | — | Per `novelty-gate2-watch-3.md` |
| **Combined G2+G3** | **`22` PDFs / `22` distinct works (0 overlap)** | **`506`** | **`11,092,312`** | **`1,523,463`** | **`1,474,400`** | — | **Python-verified exact sums** |

---

## 5. `search_web` Checks (`11` Queries) & Target G2 Residuals

- **Queries executed:** `10.2168/LMCS-10(3:15)2014` / `EXPSPACE` / `PSPACE`; `universal prefix-free` `R_K` `EXPSPACE`/`PSPACE` (`Allender`/`Hirahara`/`Milovanov`/`Bienvenu`); `McLellan` `Milovanov` `TR22-134` & `Some Games on Turing Machines`; `Hirahara` `STOC 2020` (*Unexpected Hardness Results*); `Chen–Jin` `Theoretics 24.3` & `arXiv:2203.14379`; `Hirahara–Kawamura` `10.3233/COM-170075`; `Ren` `LIPIcs.CCC.2021`; `Bauwens`/`Kjos-Hanssen`/`Barmpalias`/`Miyabe`/`Zimand`; `Brandt 2024` (`Kt`); `Hirahara` `ITCS 2022` & `STOC 2021`; `Saks–Santhanam` `CCC 2022`.
- **Key findings on G2 residuals:**
  - `Chen–Jin–Santhanam–Williams` (*TheoretiCS* 3:3 2024 / `arXiv:2203.14379`): **cleared** via full-text scan.
  - `Ren–Santhanam` (*CCC 2021.35*): **cleared** via full-text scan.
  - `Saks–Santhanam` (*CCC 2022.29*): **cleared** via full-text scan.
  - `Brandt` (`TCC 2024`, *Lower Bounds for Levin–Kolmogorov Complexity*): `Kt` complexity, distinct.
  - `Hirahara` (`STOC 2021`, *Average-case hardness of NP...*; `ITCS 2022`, *Errorless vs Error-Prone* / *Excluding PH Pessiland*): time-bounded meta-complexity, distinct.
  - `McLellan–Milovanov` (`TR22-134` / *CiE 2023*): sub-adaptive reductions `P^R_sa ⊆ EXP`, `BPP^R_tt ⊆ AEXP(poly)`, Turing machine games (abstract verified via search; full text remains residual).
  - `Hirahara–Kawamura` (*Computability* 2018 / *MFCS 2014*): plain complexity `C_U` with mild query-length restrictions (abstract verified via search; full text paywalled).
  - `Hirahara` (*STOC 2020* / `TR20-050`): uniform hardness `EXP^NP ⊆ P^{R_K}` / `NEXP ⊆ NP^{R_K}` (abstract verified via search; ACM paywalled; `eccc.weizmann.ac.il/report/2020/050/download` returned `HTTP 200` `109,899`-byte HTML `noindex, nofollow` maintenance/gate page — deleted immediately without inspecting or bypassing).

---

## 6. Disclosed Residuals & Limitations

1. **Citation/API gaps:** `OpenAlex` daily IP `429` skipped; `zbMATH Open API` returned 5× `502` / 4× timeout; `DataCite` timed out on `rk_exp` & `milovanov`; `Zenodo` timed out on `1408`/`lmcs`/`milovanov` and returned `HTTP 500` on `rk_exp` (and top 4 of 33 `pref_rk` hits inspected).
2. **Partial pagination:** `isitsolved.com` `random strings` (`report: 9` / `outclaim: 20`), `LeftToSolve` `Kolmogorov` (`89`) / `1408.5636` (`24`) / `truth-table` (`10`), `GitHub` `"R_K" EXPSPACE` (`7` — top 5 inspected; `#675`, `#329`, `#333` bodies checked).
3. **Paywalled / gated full texts (not bypassed):** `Hirahara STOC 2020` (`TR20-050` / ACM), `McLellan–Milovanov CiE 2023` (`TR22-134` / Springer LNCS), `Hirahara–Kawamura 2018` (`10.3233/COM-170075`), `Hirahara–Watanabe 2019` (`10.1007/978-3-030-41672-0_6`), `Downey–Hirschfeldt 2019`, `Hirahara STOC 2021`/`ITCS 2022` (metadata/abstracts checked only). `DBLP` (Anubis PoW), `MathSciNet` / `Google Scholar` unavailable.
