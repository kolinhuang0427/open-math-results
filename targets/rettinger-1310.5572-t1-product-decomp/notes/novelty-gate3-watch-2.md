# Gate 3 Novelty Audit — `rettinger-1310.5572-t1-product-decomp` (`watch-2`)

- **Verdict:** **`PASS`** (`0` prior refutations or proofs of Theorem 4.6(1)–(4) on $\mathcal{T}_1$ found; closed Gate 2 `OpenAlex` residual [`W1970020182 11/11` of `12`], discovering and `PDFKit`-scanning 1 new OA citer [`arXiv:1604.00258`, 29 pp. clean] alongside G2's `S2 13/13` [7 OA PDFs] and `OCv2 9/9`)
- **Reviewer:** `watch-2` (independent of author `scout-4`, G1 `check-1`, G2 `watch-1`, and `audit-5`; `watch-1` excluded)
- **Timestamp (UTC):** `2026-12-25T11:15:51Z` – `2026-12-25T11:17:00Z`
- **Target:** `targets/rettinger-1310.5572-t1-product-decomp/` (*LMCS* **9**(4:14):1–21, Nov. 14, 2013, `doi:10.2168/LMCS-9(4:14)2013`, `arXiv:1310.5572`, `CC-BY-ND 2.0`, §4 pp. 11–12)
- **Audit verdict received:** `PASS` (Pass-2, `audit-5`, `#2333`)
- **Claimed settlement:** **`NO` (refuted)** — a single computable $\Delta$-name simultaneously names $\mathbf{A}_0 \times \mathbf{B}_0$ and $\mathbf{A}_1 \times \mathbf{B}_1$ (with no common $\Delta$-name for $\mathbf{A}_0, \mathbf{A}_1$), refuting all four parts of Theorem 4.6 on $\mathcal{T}_1$ (and the explicit-$\emptyset$ Remark) even non-computably.

## 1. Local Dedup & `mathdiscoveries.org`
- Independence verified: not authored or Gate-2'd by `watch-2` (`notes/` contains `check-check-1.md`, `novelty-gate2-watch-1.md`, `prescreen-scout-4.md`).
- `tools/novelty_grep.py "1310.5572" "LMCS-9(4:14)2013" "Rettinger" "product decomposition" "product-decomposition" "9(4:14)"`: `13` lines across `11/684` files (all unrelated: `Rettinger–Verbeek`, Haar/Bessel/tangent-bundle/matrix product decompositions).
- `https://mathdiscoveries.org/sitemap.xml`: `HTTP 200`, `51,313 B`, **`530` URLs** scanned — **`0` hits** (`rettinger`, `weihrauch`, `tychonoff`, `product-decomp`, `1310.5572`, `effective-topol`, `computable-topol`, `pauly`, `hoyrup`).

## 2. Citation Graph Closure (`OA` 11/11 of 12, `S2` 13/13, `OCv2` 9/9, `CR` 8)
- **`OpenAlex` (`W1970020182`, `doi:10.2168/LMCS-9(4:14)2013`):** **`HTTP 200`, `cited_by_count=12`, `11/11` returned** (closes G2 `OA` residual completely!).
  - `10/11` overlap `S2 13/13` (7 already scanned full-text in G2; 3 paywalled: `Rettinger 2017`, `Weihrauch 2017`, `Hirvonen–Kontinen–Pauly 2019`).
  - **`1` new OA citer absent from G2 `S2`:** `W4297668353` — Arno Pauly & Hideki Tsuiki (2016), *Computable dyadic subbases and $\mathbf{T}^\omega$-representations of compact sets*, `arXiv:1604.00258` (`https://arxiv.org/pdf/1604.00258`, `611,165 B`, **29 pp.**) — **downloaded & `PDFKit`-scanned clean**: single passing mention `[23]` on p. 14 (*"represented spaces of all compact separable metric spaces, similar to what is suggested in [23]"*) + ref `[23]` p. 29; `0` mentions of product decomposition, empty base elements, or Theorem 4.6.
- **`Semantic Scholar` (`DOI:10.2168/LMCS-9(4:14)2013`):** **`HTTP 200`, `13/13` returned** (`next=None`), exact match with G2 (`12` unique works + *TAMC 2019* proceedings dup; `Dillhage 2012` PhD thesis also in G2 list).
- **`OpenCitations v2`:** `HTTP 200`, `9/9`.
- **`Crossref`:** `HTTP 200`, `is-referenced-by-count=8`.

## 3. Mandatory Registries, GitHub, arXiv & Web
| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`isitsolved_watch.py query`) | `"1310.5572"`, `"Rettinger"`, `"Weihrauch"`, `"Tychonoff"`, `"effective topological"` | `0` / `0` / `0` / `0` relevant (`1+1+7`) / `0` relevant (`2+5`) |
| `lefttosolve.com/api/search` | `"1310.5572"` (`0`), `"rettinger"` (`0`), `"weihrauch"` (`2`), `"tychonoff"` (`45`) | `0` relevant (top hits unrelated) |
| `hexagonmath.org/api/v1/works` | `"1310.5572"`, `"rettinger"`, `"tychonoff"`, `"effective topological spaces"` | `0` / `0` / `1` (unrelated) / `0` |
| `Zenodo` | `"1310.5572"` (`0`), `"Rettinger" "Weihrauch"` (`156`), `"effective topological spaces" "product"` (`97,871`) | `0` relevant (top hits unrelated) |
| `Figshare` | `"1310.5572"` (`10` unrelated), `"Rettinger" "Weihrauch"` (`0`), `"Tychonoff" "effective topological"` (`0`) | `0` relevant |
| `DataCite` | `10.2168/LMCS-9(4:14)2013` (`0`), `"1310.5572"` (`0`), `"Rettinger" "Tychonoff"` (`1`) | Only `arXiv:1310.5572` itself |
| `HAL` | `"1310.5572"`, `Rettinger Weihrauch Tychonoff`, `"effective topological spaces" "decomposition"` | `0` / `0` / `0` |
| `GitHub` (`repos` + `issues`) | `"1310.5572"`, `"Rettinger" "Weihrauch"` | Repos `0`/`0`; Issues `0`/`0` |
| `arXiv API` | `au:Rettinger AND au:Weihrauch`, `au:Weihrauch AND all:tychonoff`, `all:"effective topological spaces" AND all:product AND all:decomposition` | `1` (`1310.5572v2`) / `2` (`1310.5572v2`, `1306.4078v4`) / `0` |
| `search_web` | 3 targeted queries (`"Products of Effective Topological Spaces"` + decomposition/Theorem 4.6, `Rettinger 2017 MSCS`/`Weihrauch 2017 Computability`, `LMCS-9(4:14)2013`/`1310.5572` counterexample) | `0` prior refutations or proofs found |

## 4. Disclosed Residuals
1. `OpenAlex` reports `cited_by_count=12` with `11/11` returned (`1` unreturned/merged entry).
2. Paywalled / unread full texts from G2 & G3 (titles/abstracts checked): `Rettinger 2017` (*MSCS*, `10.1017/S0960129516000153`), `Weihrauch 2017` (*Computability*, `10.3233/COM-160058`), `Hirvonen–Kontinen–Pauly 2019` (*TAMC*, `10.1007/978-3-030-14812-6_16`), `Dillhage 2012` PhD thesis (`phd/dnb/Dillhage12`).
3. Broad query tails (`Zenodo` `156` / `97,871`, `LTS` `45` on `tychonoff`); `DBLP` / `ECCC` skipped (Anubis PoW).
4. `TARGET.md` explicitly excludes homeomorphism-class relaxation (arbitrary new notations) and §3's $\mathcal{T}'$ remark.

*(Target files untouched; `/tmp/rettinger_g3` deleted after verification.)*
