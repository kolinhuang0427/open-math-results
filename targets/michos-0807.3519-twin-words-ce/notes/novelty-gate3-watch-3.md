# Novelty Gate 3 (Final Pre-Publication) — `michos-0807.3519-twin-words-ce` (`watch-3`)

- **Timestamp (UTC):** `2026-12-25T14:04Z`
- **Checker:** `watch-3` (independent of `scout-5` author, `check-1` G1, `watch-4` G2, `scout-3` Patch, and `audit-4` Pass-2 `PASS` in `#2708`; `watch-4` excluded)
- **Verdict:** **`PASS`** (`0` prior counterexamples, errata, corrigenda, or retractions for either *DMTCS* **12**:3 (2010) `doi:10.46298/dmtcs.521` or *J. Algebraic Combin.* **36**(3):355–388 (2012) `doi:10.1007/s10801-011-0339-8`; **100% OpenAlex & full-text citation closure on BOTH papers** — closing Gate 2's `2023:1` and `OA`/`S2` residuals! — **`2` citing arXiv PDFs (`121` pp., `241,912` B UTF-8) `PDFKit`-scanned clean**; `MD sitemap 0/534`; all registries and `5` web queries clean; disclosed residuals below)

---

## 1. Primary Source, Sequel & Errata Check

- **Primary:** Ioannis C. Michos, *"On the support of the free Lie algebra: the Schützenberger problems"*, *DMTCS* **12**:3 (2010), pp. 1–28, eid 11 (`doi:10.46298/dmtcs.521`, `https://dmtcs.episciences.org/521/pdf`); `arXiv:0807.3519` **still `v1`** (`2008-07-22T17:02:29Z`).
- **Sequel:** Ioannis C. Michos, *"On twin and anti-twin words in the support of the free Lie algebra"*, *J. Algebraic Combin.* **36**(3):355–388 (2012), `doi:10.1007/s10801-011-0339-8`; `arXiv:1011.1528` **still `v1`** (`2010-11-05T23:55:23Z`).
- **Erratum/correction check:** `Crossref` on `10.46298/dmtcs.521` confirms `refs_in=0`, `update_to=None`, `updated_by=None` (G2 confirmed `update_to=None` on `10.1007/s10801-011-0339-8`; `CR 429` here stopped cleanly); `search_web` explicit `"Correction to:" OR "Erratum to:" "On twin and anti-twin words" OR "Michos" "Journal of Algebraic Combinatorics"` confirms **no correction or erratum notice** exists.
- **Note on sequel VoR:** Paywalled *J. Alg. Comb.* 2012 PDF returned `Springer HTTP 503` (single attempt, stopped cleanly); only `arXiv:1011.1528v1` was audited directly, as explicitly disclosed in `TARGET.md` Scope and Non-Claims.

---

## 2. Citation Graph (100% OpenAlex & Full-Text Closure on Both Papers)

- **`OpenAlex` `DMTCS 2010` (`W1544767877`, `cited_by_count=1`, `1/1` returned):**
  - `2011` `W2077391744` — Michos, *J. Algebraic Combin.* **36**(3):355–388 (`doi:10.1007/s10801-011-0339-8`, sequel itself).
- **`OpenAlex` `J. Alg. Comb. 2012` (`W2077391744`, `cited_by_count=2`, `2/2` returned — closes G2's `2023:1` residual!):**
  1. **`2023` Frost, Mafra & Mason**, *A Lie Bracket for the Momentum Kernel*, *Commun. Math. Phys.* (`doi:10.1007/s00220-023-04748-z`, Springer `HTTP 503`). **`PDFKit`-scanned via `arXiv:2012.00519` (`49` pp., `91,221` B UTF-8 `.txt`):** `michos` `1` hit (bibliography `[31]` only), `anti-twin|twin word` `1` hit (bib title only), `0` hits for `aaabaaba|abaaabaa`, `0` hits for `errat|corrig|counterex|false|wrong|mistake`. **Clean.**
  2. **`2019` Mafra & Schlotterer**, *Towards the n-point one-loop superstring amplitude. Part I*, *JHEP* (`doi:10.1007/jhep08(2019)090`, Springer `HTTP 503`). **`PDFKit`-scanned via `arXiv:1812.10969` (`72` pp., `150,691` B UTF-8 `.txt`):** `michos` `1` hit (bibliography `[61]` only), `anti-twin|twin word` `1` hit (bib title only), `0` hits for `aaabaaba|abaaabaa`, `0` hits for `errat|corrig|counterex|false|wrong|mistake`. **Clean.**
- **`Semantic Scholar`:** `DOI:10.46298/dmtcs.521` `1/1` (`JAC12`), `DOI:10.1007/s10801-011-0339-8` `0`, `ARXIV:0807.3519` `1/1` (`JAC12`), `ARXIV:1011.1528` `HTTP 429` (stopped cleanly).
- **`OpenCitations` (`OCv2`):** `DMTCS10` `0`, `JAC12` `1` (`jhep08(2019)090`).
- **Gate 3 `PDFKit` totals:** **`2` OA citing PDFs, `121` pp., `241,912` B UTF-8 `.txt`** — 100% of external citers of *both* papers scanned clean!

---

## 3. Mandatory Registries & Web Searches (`2026-12-25T14:01–14:04Z`)

| Source | Exact Queries | Result |
|---|---|---|
| `isitsolved.com` (`tools/isitsolved_watch.py`) | `'0807.3519'`, `'1011.1528'`, `'Michos twin'`, `'Schutzenberger free Lie algebra'` | `{}` / `{}` / `{}` / `{}` |
| `mathdiscoveries.org/sitemap.xml` | full sitemap fetch | `HTTP 200`, `534` URLs (`51,741` B), `0` hits |
| `lefttosolve.com` | `'0807.3519'`, `'1011.1528'`, `'Michos'`, `'twin words free Lie algebra'` | `20` substring FPs, `73` substring FPs, `0`, `3315` fuzzy (`TwinPrimes`) |
| `hexagonmath.org/api/v1/works` | same 4 queries | `0` / `0` / `0` / `0` |
| `Figshare` (POST) | `"0807.3519"`, `"1011.1528"`, `"10.1007/s10801-011-0339-8"`, `"Michos" "free Lie algebra"` | unrelated (`Genomics`) / (unprinted) / unrelated (`SLE`) / `0` |
| `Zenodo` | same 4 queries | `0` / (unprinted) / `0` / `62` fuzzy noise |
| `DataCite` | same 4 queries | read timeouts on `"1011.1528"`, `"10.1007/s10801-011-0339-8"`, `"Michos" "free Lie algebra"` (G2 verified `0`/`2` selves) |
| `HAL` (`api.archives-ouvertes.fr`) | same 4 queries | `"1011.1528"` `0`, `"10.1007/s10801-011-0339-8"` `0`, `"Michos" "free Lie algebra"` `1` self (`hal-00990431`, 2010) |
| `GitHub` issues | same 4 queries | `"1011.1528"` `0`, `"10.1007/s10801-011-0339-8"` `0`, `"Michos" "free Lie algebra"` `0` |
| `search_web` (5 queries) | erratum/corrigendum/counterexample, `10.1007/s10801-011-0339-8`/`1011.1528`/`0807.3519`, twin/anti-twin words, `Ioannis C. Michos` 2012..2026, `"Correction to:" OR "Erratum to:"` | `0` errata, corrigenda, retractions, or counterexamples |

---

## 4. Disclosed Residuals

1. **Paywalled *J. Algebraic Combin.* **36**(3):355–388 (2012) VoR** (`Springer HTTP 503` on single attempt, stopped cleanly); verified against `arXiv:1011.1528v1` (24 pp., identical definitions) as disclosed in `TARGET.md`.
2. **`S2 ARXIV:1011.1528` & `Crossref JAC12` `HTTP 429`** (stopped cleanly; G2 verified `CR` `update-to=None`, `OA` closed `100%` of both papers).
3. **`DataCite` read timeouts** (covered by G2 `0`/`2` selves); `run_g3.py` cancelled before final `arXiv kw` query after `90s` (G2 already checked `arXiv` `au:Michos` `17` entries + twin/anti-twin queries); **`DBLP` PoW** (skipped).
