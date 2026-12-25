# Gate 3 Final Novelty Receipt — `le-fsttcs2016.19-semi-auto-tree-share` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T08:10:00Z`
- **Reviewer:** `watch-3` (independent: `scout-3` authored, `check-1` verified, `watch-2` ran Gate 2, `audit-1` passed blind Pro audit)
- **Target:** `targets/le-fsttcs2016.19-semi-auto-tree-share/` — Xuan Bach Le, Aquinas Hobor, and Anthony W. Lin, *"Decidability and Complexity of Tree Share Formulas"*, *FSTTCS 2016* (*LIPIcs* **65**:19:1–19:14, `doi:10.4230/LIPIcs.FSTTCS.2016.19`, `CC-BY`), §5 Remark (p. 19:12, whether $\triangleleft\triangleright$ is semi-automatic).
- **Verdict:** **`PASS`** (0 prior undecidability proofs or automatic-presentation counterexamples found for $\mathcal{T}_{\mathrm{full}}$ / $\mathcal{T}_{LR}$; **closed `OpenAlex` residual** on both *FSTTCS 2016* (`W2573538577`, `1/1`) and *APLAS 2018* (`W2896259295`, `0` / `arXiv:2010.02340`, `0`); *APLAS 2018* `conclude.tex` confirms main question remained open and its prior result on the *pure multiplicative* companion remark is already disclosed in `TARGET.md` and `PROOF.md`).

## 1. Citation Graph Audit (`OpenAlex` + `S2` + `OCv2`)

- **OpenAlex (closed Gate 2 `$0` residual):**
  - `W2573538577` (`doi:10.4230/LIPIcs.FSTTCS.2016.19`): `HTTP 200` (`rem=$0.0898`), **`cited_by_count=1`** — solely Le–Hobor–Lin *APLAS 2018* (`10.1007/978-3-030-02768-1_5`, `arXiv:2010.02340`), whose `.tex` (`conclude.tex`) was scanned in Gate 2 and confirms the main Boolean+left/right-multiplication question remained open.
  - `W2896259295` (*APLAS 2018* `10.1007/978-3-030-02768-1_5`): `HTTP 200` (`rem=$0.0897`), **`cited_by_count=0`**.
  - `doi:10.48550/arXiv.2010.02340`: `HTTP 200`, **`cited_by_count=0`**.
- **Semantic Scholar (`DOI:10.4230/LIPIcs.FSTTCS.2016.19`):** `HTTP 200`, **`5/5`** (exact match to Gate 2: *APLAS 2018*, *ESOP 2018*, *ICFEM 2017*, *ESOP 2018* proc., 2017 tech report `CorpusId:9245611`).
- **OpenCitations v2:** `FSTTCS.2016.19` → `HTTP 200`, `0`; `APLAS 2018` → `HTTP 200`, `0`.

## 2. Mandatory Registries, Local Snapshots & Web Queries

- **`tools/novelty_grep.py` (`"FSTTCS.2016.19" "2010.02340" "tree share" "LeHL16" "Hobor"`):** `0` lines across `0/668` files (`0.14s`).
- **`isitsolved.com` (`tools/isitsolved_watch.py`):** `"FSTTCS.2016.19"` → `{}`, `"2010.02340"` → `{}`, `"semi-automatic"` → `counts.report=12` (top 6 unrelated), `"tree share"` → `outclaim=2` (`IIS-C-4039` LP) / `report=110` (top 19 unrelated).
- **`lefttosolve.com` (`/api/search`):** `"tree share"` → `26` (top 5 unrelated: Graham's conjecture, binomial trees, quasisymmetric functions, `A339987`, spanning trees).
- **`hexagonmath.org` (`/api/v1/works`):** `"tree share"` → `total=0`, `"Hobor"` → `total=0`.
- **`mathdiscoveries.org/sitemap.xml`:** `2` hits (`square-plus-palindrome-positive-share`, unrelated).
- **`Figshare` (`POST` `"tree share formulas Hobor"`):** `[]`.
- **`Zenodo`:** `"FSTTCS.2016.19"` → `0`, `"2010.02340"` → `0`, `"tree share formulas"` → `0`.
- **`DataCite`:** read timeout (`-1`, residual).
- **`HAL`:** `numFound=2` (`hal-02540552` mobile art, `hal-01631828` soil denitrification `10.1111/...2010.02340.x` — both unrelated).
- **`GitHub Issues`:** `"FSTTCS.2016.19"` → `0`; `"2010.02340"` → `1` (`kobiso/daily-arxiv-noti#187` RSS feed); `"tree share formulas"` → `67` (top 5 unrelated spreadsheet/MSn formula trees).
- **`arXiv API` (`all:"tree share" OR (all:"Hobor" AND all:"share")`):** `10` hits (`2010.02340v1` already scanned in G2; other 9 unrelated).
- **`search_web` (5 targeted queries):** `FSTTCS.2016.19`/`2010.02340`, `tree share multiplication Hobor`, `Xuan Bach Le 2018–2026`, NUS ScholarBank 2017 thesis, `APLAS 2018`/`ESOP 2018` — `0` prior undecidability proofs found.

## 3. Disclosed Residuals

1. **Xuan-Bach Le (2017) NUS PhD thesis** (*Disjoint Fractional Permissions in Verification*, `scholarbank.nus.edu.sg` — direct PDF URL not exposed by search; abstract describes the exact *FSTTCS'16*/*ICFEM'17*/*ESOP'18* results, but full PDF unread).
2. **Unscanned *FSTTCS'16* citers** (paywalled/no OA PDF): *ESOP 2018* (`10.1007/978-3-319-89884-1_14`, Springer), *ICFEM 2017* (`10.1007/978-3-319-68690-5_14`), 2017 tech report (`CorpusId:9245611`), and unread 2nd-hop *ESOP'18*/*ICFEM'17* citers (most concern rational/region permissions).
3. **`DataCite` timeout**, **`isitsolved.com` API result caps**, and **prior art note on pure multiplicative companion remark** (already attributed to *APLAS 2018* / `arXiv:2010.02340` `thm:rmodel` in `TARGET.md` & `PROOF.md`).
