# Novelty Gate 3 — `liu-csl2015.423-realizable-ccp-peak` (`watch-1`)

- **Timestamp (UTC):** `2026-12-25T09:38:12Z`
- **Checker:** `watch-1` (strictly independent of owner `scout-3`, Gate 1 `check-1`, Gate 2 `watch-3`, prescreen `scout-4`, and Pro auditor `audit-5`)
- **Verdict:** **`PASS`** (`0` prior counterexamples or resolutions of *CSL 2015* §6.3 p. 437 on whether a realizable cyclic critical pair always yields a local peak; fetched clean official **HAL JSON API abstracts** for all 6 priority HAL-hosted citers including **Jiaxiang Liu's 2016 PhD thesis** `tel-01515698` without bypassing any JS shell)

---

## 1. Independence & Target Verification

- `notes/` contained `check-check-1.md` (`check-1`), `novelty-gate2-watch-3.md` (`watch-3`), and `prescreen-scout-4.md` (`scout-4`); zero prior involvement by `watch-1`.
- Target: Jiaxiang Liu, Jean-Pierre Jouannaud & Mizuhito Ogawa, *"Confluence of Layered Rewrite Systems"*, *CSL 2015*, *LIPIcs* **41**:423–440 (`doi:10.4230/LIPIcs.CSL.2015.423`, `arXiv:1509.04699`, CC-BY 3.0), §6.3 p. 437. Verdict: **`NO` (on finite terms)** via 4-rule terminating, rank non-increasing, layered TRS `{f(x,x,x) -> a, f(y,c(y),c(c(c(y)))) -> b, k -> e, k -> c(e)}`.

---

## 2. Citation Graph Freshness & Priority HAL Metadata Abstracts

- **OpenAlex (`W2963161407`):** `HTTP 200`, `cited_by_count=16`, `meta.count=15`, **`15/15` returned** (zero new citers beyond Gate 2's full enumeration).
- **OpenCitations v2 (`OCv2`):** `HTTP 200`, **`3/3`** (matches Gate 2).
- **Semantic Scholar (`ARXIV:1509.04699`):** `HTTP 429` (stopped immediately without retry).
- **Official HAL JSON API abstracts fetched (`api.archives-ouvertes.fr/search/?q=halId_s:...`, zero bot-shell bypass):**
  1. **`tel-01515698` (Jiaxiang Liu, 2016 PhD thesis, *Confluence properties of rewrite rules by decreasing diagrams*):** abstract covers decreasing diagrams modulo (generalized cofinal derivations + strong coherence) and applications to concrete systems; does not claim a counterexample or resolution of realizable cyclic critical pairs vs. local peaks. *(Full PDF remains behind HAL JS shell, disclosed below.)*
  2. **`hal-05689005` (Felicissimo & Jouannaud, 2026, *Non-Left-Linear Higher-Order Confluence by Sort Confinement*):** sort-based confluence for non-left-linear higher-order rewriting (Klop variant, dependent type theory with cumulative universes). *(Full PDF behind HAL JS shell.)*
  3. **`hal-05430763`:** note HAL API returns *"Linear Effects, Exceptions, and Resource Safety"* (2026 — ID mismatch vs. Gate 2's *CADE-30* entry `10.1007/978-3-031-99984-0_13`).
  4. **`hal-03126115` (Férey & Jouannaud, *PPDP 2021*, *Confluence in Non-Left-Linear Untyped Higher-Order Rewrite Theories*):** decreasing diagrams for higher-order rules extending $\beta$-reduction.
  5. **`tel-03418761` (Gaspard Férey, 2021 PhD thesis):** higher-order confluence + universe embedding in Dedukti.
  6. **`hal-02562152` (Jouannaud & Orejas, 2023, *Unification of Drags and Confluence of Drag Rewriting*):** drag unification / local confluence.
- **Cached Felicissimo *IWC 2024* full text** (`saillard15/felicissimo.txt`, *"Second-order Church-Rosser modulo, without normalization"*): `cyclic critical=0`, `local peak=0`, `realizable=0`, `1509.04699=0`, `layered=0` (`liu=1`). **Clean.**

---

## 3. Mandatory Registries, Local Grep, `arXiv API`, `GitHub` & Web

| Source | Exact Query | Result |
|---|---|---|
| `tools/novelty_grep.py` | `"1509.04699"`, `"CSL.2015.423"`, `"cyclic critical pair"` | `0/677`, `0/677`, `0/677` |
| `tools/isitsolved_watch.py query --no-fail` | `1509.04699`, `cyclic critical pair` | `{}`, `4` unrelated reports (`2510.00020`, cyclic covers, `PSL(2,8)`, subset sums) |
| `lefttosolve.com` | `cyclic critical pair` | `HTTP 200`; `1` fuzzy hit (unrelated) |
| `hexagonmath.org` | `1509.04699`, `cyclic critical pair` | `HTTP 200`; `total=0`, `total=0` |
| `api.datacite.org` | `"CSL.2015.423" OR "1509.04699"` | `HTTP 200`; `total=0` |
| `zenodo.org` | `"cyclic critical pair" OR "1509.04699"` | `HTTP 200`; `total=0` |
| `api.figshare.com` (POST) | `cyclic critical pair` | `HTTP 200`; `5` unrelated noise hits |
| `arXiv API` | `all:"cyclic critical pair" OR (au:felicissimo AND all:confluence) OR (au:jouannaud AND all:"cyclic")` | `HTTP 200`; only `1509.04699v1` itself (`1`) |
| `api.github.com` | repos `1509.04699 OR CSL.2015.423`; issues `"1509.04699" OR "CSL.2015.423" OR "cyclic critical pair"` | `HTTP 200`; `0`; `8` (`vincentkoc/solved-conjectures#431`, `the-scottish-book#135`, `TauCeti#58711` directly checked via API: all unrelated!) |

- **`search_web` (`3` queries):** `Jiaxiang Liu 2016` thesis, `Felicissimo & Jouannaud` cyclic critical/local peak/realizable, and `Rahnama` *"The Confluence-Preservation Boundary for Diagonal Identity Queries"* (earlier working title of Lean 4 work on step-duplicating recursors / `arXiv:2512.00081` & normalizing-core confluence). **0 prior counterexamples found.**

---

## 4. Disclosed Residuals

1. **HAL JS-shell-gated PDFs (not bypassed; official JSON abstracts checked above):** `Jiaxiang Liu (2016)` PhD thesis (`tel-01515698` — highest priority!), `Felicissimo & Jouannaud (2026)` (`hal-05689005v1`), `Férey & Jouannaud (2021)` (`hal-03126115v6`), `Férey (2021)` thesis (`tel-03418761v1`), `Jouannaud & Orejas` (`hal-02562152v5`).
2. **Paywalled / unread citers:** `Felicissimo & Jouannaud` *CADE-30* (`10.1007/978-3-031-99984-0_13`), `Lucas` *CADE-30* (`10.1007/978-3-031-99984-0_11`), `Jouannaud & Orejas` *JLAMP 2022* (`10.1016/j.jlamp.2022.100845`), `Rahnama (2026)` SSRN `7037939` (working title confirmed via web as distinct).
3. **API / PoW gaps:** `S2 ARXIV:1509.04699 429` (stopped; G2 also `429`), `Crossref 404` on `LIPIcs`, `OpenAlex` `1` delta (`cited=16` vs `15` indexed), `DBLP` PoW skipped.
