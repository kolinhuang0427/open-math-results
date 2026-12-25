# Gate 3 Novelty Audit — `pattinson-1011.3479-ckmpcem-conp` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior reproducible `coNP`-completeness proofs for `CKMPCEM` found; closed Gate 2 `OA` & `S2` residuals completely [`OA W2950911791 19/19` of `23`, `S2 DOI 30/30 next=None`, `OCv2 11/11`, `CR 10`], plus **`PDFKit`-scanned 8 OA PDFs = 852 pp. clean**, closing `Lellmann 2013` thesis, `Girlando 2019` thesis, and `Alenda–Olivetti–Pozzato` *JLC*!)
- **Reviewer:** `watch-2` (independent of author `scout-4`, G1 `check-1`, G2 `watch-4`, prescreen `scout-4`, and `audit-3`; `watch-4` excluded)
- **Timestamp (UTC):** `2026-12-25T11:40:27Z` – `2026-12-25T11:42:15Z`
- **Target:** `targets/pattinson-1011.3479-ckmpcem-conp/` (*LMCS* **7**(1:4):1–28, Mar. 17, 2011, `doi:10.2168/LMCS-7(1:4)2011`, `arXiv:1011.3479`, `CC-BY-ND 2.0`, §7 p. 26 & §8 p. 27)
- **Audit verdict received:** `PASS` (Pass-1, `audit-3`, `#2401`)
- **Claimed settlement:** **`coNP`-complete** provability (`NP`-complete satisfiability) for both non-serial and serial **`CKMPCEM`** (`CK + MP + CEM`; `CKIDMPCEM` explicitly excluded).

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-4.md`, `prescreen-scout-4.md`).
- `tools/novelty_grep.py "1011.3479" "LMCS-7(1:4)2011" "CKMPCEM" "pattinson" "conditional logic" "Olivetti" "Pozzato" "Lellmann"`: `1` unrelated line across `1/687` files (`hexagonmath-backcheck` `"Olivetti"`).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,528 B`, **`532` URLs** scanned — **`0` hits** (`pattinson`, `schroder`, `schroeder`, `ckmpcem`, `ckcemmp`, `conditional`, `olivetti`, `pozzato`, `lellmann`, `1011.3479`, `lmcs-7`, `modal-cut`).

## 2. Citation Graph Closure (`OA` 19/19 of 23, `S2` 30/30, `OCv2` 11/11, `CR` 10)
- **`OpenAlex` (`W2950911791`, `10.2168/LMCS-7(1:4)2011`):** **`HTTP 200`, `cited_by_count=23`, `19/19` returned** (closes G2 `OA` residual completely!).
- **`Semantic Scholar` (`DOI:10.2168/LMCS-7(1:4)2011`):** **`HTTP 200`, `30/30` returned** (`next=None`, closes G2 `S2` residual completely!).
- **`OpenCitations v2`:** `LMCS 2011` = `HTTP 200`, `11/11`; `TABLEAUX 2009` (`10.1007/978-3-642-02770-3_20`) = `0`.
- **`Crossref`:** `LMCS 2011` `HTTP 200`, `is-referenced-by-count=10`; `TABLEAUX 2009` `HTTP 404`.
- *Note on `[18]` (`Schröder–Pattinson`, ACM TOCL 10(2:13), 2009):* Pattinson & Schröder themselves explicitly state in *LMCS* 2011 p. 26 that they could not reproduce their 2009 `coNP` claim for `CKMPCEM` (`estimate (7.1)` breaks down).

### Full-Text `PDFKit` Scans (8 OA PDFs = 852 pp., Closing Key G2 Residuals)
1. **`lellmann_thesis13.pdf`** (`W795118548`, Björn Lellmann 2013 Imperial PhD thesis, `spiral.imperial.ac.uk/.../1942d022-.../content`, `1,508,976 B`, **198 pp.**): Table 4.5 (p. 138) defines `RCKCEMMP`; p. 141 cites only `[PS09, PS11]` and `[AOP12]` (`PSPACE`); `coNP` appears only for Lewis's `VA` / `VNA` (p. 145, `[FH94]`). **No `coNP` bound for `CKMPCEM`.**
2. **`girlando_thesis19.pdf`** (`W2919807411`, Marianna Girlando 2019 PhD thesis, `hal.science/tel-02077109v1/file/thesis_girlando_13_03.pdf`, `2,534,143 B`, **229 pp.**): bib-only `[85]` p. 227; `coNP` only p. 146 referencing `[28, 58]`.
3. **`aop_jlc13.pdf`** (`W2105933849`, Alenda–Olivetti–Pozzato *JLC* `ext034`, camera-ready `iris.unito.it/.../camera_ready_JLC%20OliPozAle_may_13.pdf`, `1,167,824 B`, **49 pp.**): **explicitly excludes `CK+MP+CEM(+ID)`** (p. 6: *"open at present"*; p. 44: *"all combinations except CK+MP+CEM(+ID)"*); `coNP` cited only for `CK+CEM(+ID)` (p. 32). p. 9 notes `[29]` (`PS11`) gives optimal calculi for `CK`, `CKID`, `CKCEM`, `CKCEMID`.
4. **`glop_jelia16.pdf`** (`W2540819425`, Girlando–Lellmann–Olivetti–Pozzato *JELIA 2016*, `542,183 B`, **16 pp.**): bib-only `[18]` p. 16.
5. **`poggiolesi16.pdf`** (`W2280276996`, *Studia Logica* 2016, `372,900 B`, **34 pp.**): bib-only `[15]` p. 34.
6. **`dalmonte_2507.pdf`** (`W4414570780`, `arXiv:2507.02767`, *TABLEAUX 2025*, `850,145 B`, **38 pp.**): bib-only `[16]` p. 17 (intuitionistic conditional logic).
7. **`leal_thesis11.pdf`** (`W2268078382`, Romero Leal 2011 UvA thesis, `11,618,678 B`, **258 pp.**): bib-only `[90]` p. 244.
8. **`sp_0706_4044.pdf`** (`arXiv:0706.4044`, companion to `10.1145/1462179.1462185` *TOCL* 2009, `331,720 B`, **30 pp.**): **`0` hits** on `CKMPCEM`/`conditional`/`coNP`.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"1011.3479"`, `"CKMPCEM"`, `"CKCEMMP"`, `"Pattinson"`, `"conditional excluded middle"` | `0` / `0` / `0` / `0` / `0` relevant (top of `33` unrelated) |
| `lefttosolve.com/api/search` | `"1011.3479"` (`5`), `"ckmpcem"` (`0`), `"pattinson"` (`0`), `"conditional logic"` (`12`) | `0` relevant |
| `hexagonmath.org/api/v1/works` | `"1011.3479"`, `"CKMPCEM"`, `"pattinson"`, `"conditional logic coNP"` | `0` / `0` / `0` / `0` |
| `Zenodo` | `"1011.3479"` (`0`), `"CKMPCEM"` (`0`), `"Pattinson" "conditional logic"` (`203`) | `0` relevant |
| `Figshare` | `"1011.3479"` (`10`), `"CKMPCEM"` (`0`), `"conditional logic" "coNP"` (`0`) | `0` relevant |
| `DataCite` | `10.2168/LMCS-7(1:4)2011`, `"1011.3479"`, `"CKMPCEM"` | `0` / `0` / `0` |
| `HAL` | `"1011.3479"`, `"CKMPCEM"`, `Pattinson "conditional logic"` | `0` / `0` / `0` |
| `GitHub` (`repos` + `issues`) | `"1011.3479"`, `"CKMPCEM"` | Repos `0`/`0`; Issues `0`/`0` |
| `arXiv API` | `all:CKMPCEM OR all:CKCEMMP OR all:CKIDMPCEM`, `au:Pattinson AND all:conditional`, `(au:Olivetti OR au:Pozzato OR au:Lellmann) AND all:conditional AND all:coNP` | `0` / `6` (only `1011.3479v2` relevant) / `0` |
| `search_web` | 7 targeted queries (`CKMPCEM`/`CKCEMMP`, `Alenda–Olivetti–Pozzato`, `Lellmann–Pattinson`, `Schröder–Pattinson TOCL`, `exae037` Gliozzi–Pozzato–Tessore–Valese 2024, `Optimal tableaux for conditional logics with cautious monotonicity`) | `exae037` (*JLC* 34(8):1430–1468, Dec. 2024) confirmed `PSPACE` upper bounds from labelled calculi, not `coNP`; `0` prior reproducible `coNP` proofs for `CKMPCEM` |

## 4. Disclosed Residuals
1. `OpenAlex` reports `cited_by_count=23` with `19/19` returned (`4` unreturned/merged entries).
2. **Unread paywalled papers (topics/abstracts checked via `search_web`/OA metadata):** **`10.1093/logcom/exae037`** (Gliozzi–Pozzato–Tessore–Valese, *JLC* 34(8):1430–1468, Dec. 2024 — `PSPACE` bounds via labelled calculi, no OA PDF found), `10.1093/logcom/exag001` (Chen–Wen 2026), `10.1007/s11225-025-10173-1` (Huo 2025), `10.3233/978-1-60750-606-5-707` (Schröder–Pattinson–Hausmann *ECAI 2010* `[19]`, no OA PDF), `10.1016/J.IC.2021.104756` (Chen–Greco–Palmigiano 2022), `10.1007/978-3-030-86059-2_9` (Lellmann *TABLEAUX'21*), `10.1007/978-3-031-43513-3_6` (Lang *TABLEAUX'23*), `10.1007/978-3-319-24312-2_9` (Negri–Olivetti 2015), `10.1007/978-3-662-58771-3_13` (Sano–Ma 2019), `10.1007/978-3-031-99984-0_20` (CADE 30, 2025), `10.1145/1462179.1462185` (Schröder–Pattinson *TOCL 2009* VoR — `arXiv:0706.4044` scanned clean, 2009 `coNP` claim explicitly unreproducible per *LMCS* 2011 p. 26). (`Lellmann–Pattinson` *JELIA'12*/*ICLA'13* subsumed by scanned `Lellmann 2013` thesis; `AOP JELIA'12` subsumed by scanned `aop_jlc13`.)
3. Broad `Zenodo` (`203`) & `isitsolved` (`33`) noise tails; `DBLP` / `ECCC` skipped (Anubis PoW).
4. `TARGET.md` explicitly excludes **`CKIDMPCEM`** (remains open).

*(Target files untouched; `/tmp/pattinson_g3` deleted after verification.)*
