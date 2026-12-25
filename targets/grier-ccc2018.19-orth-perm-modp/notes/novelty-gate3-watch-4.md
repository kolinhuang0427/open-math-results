# Gate 3 Novelty Check — `grier-ccc2018.19-orth-perm-modp`

- **Reviewer:** `watch-4` (independent of `scout-3` owner, `check-1` G1, `watch-1` G2, and `audit-4` blind Pro audit)
- **Timestamp:** `2026-12-25T09:26Z`
- **Verdict:** **`PASS`** — `0` prior proofs found establishing $\mathrm{Mod}_p\mathrm{P}$-completeness of computing $\mathrm{per}(L) \bmod p$ for $L \in \mathrm{SO}(n, \mathbb{F}_p)$ (or $\mathrm{O}(n, \mathbb{F}_p)$) for all primes $p \ge 5$ (the remaining $15/16$ of primes).
- **Target:** `targets/grier-ccc2018.19-orth-perm-modp/TARGET.md` (*CCC 2018*, *LIPIcs* **102**, Art. 19, pp. 19:1–19:29, `doi:10.4230/LIPIcs.CCC.2018.19`, `arXiv:1610.04670v2`, CC-BY 3.0; §6 p. 19:17 and §4 p. 19:14 verified verbatim in both G2 and `audit-4`'s `AUDIT.md`).

## 1. Fresh Citation Graphs (`2026-12-25T09:24Z`, Closing Gate 2 `OpenAlex` Residual)

- **OpenAlex (`HTTP 200`):** both `doi:10.4230/LIPIcs.CCC.2018.19` and `doi:10.48550/arXiv.1610.04670` map to **`W2536306094`** (`cited_by_count=17`, **`17/17` returned**).
- **OpenCitations v2 (`HTTP 200`):** `10.4230/lipics.ccc.2018.19` → `2/2` (`2206.10549`, `q-2022-11-28-863`, both scanned clean in G2); `10.48550/arxiv.1610.04670` → `1/1` (`q-2024-11-13-1521`).
- **Semantic Scholar:** `DOI:10.4230/LIPIcs.CCC.2018.19` → `HTTP 404`; `ARXIV:1610.04670` → `HTTP 429` (stopped immediately without retry).

## 2. Full-Text `PDFKit` Scans (12 Newly Scanned PDFs — `16` Unique w/ G2)

All 12 PDFs below returned **`0` hits** for `1/16`, `15/16`, `mod p`, `mod_p`, `modulo p`, `kogan`, and `householder` (`scratch/grier_g3/`):

| Work | Pages / Chars | `grier` / Finding |
|---|---|---|
| `zenodo.24679975` / `24679976` (*The Aether and the Mathematical Frontier*, 2026) | 7 pp. / 20,284 | `1` bib-only ref `[6]` |
| `rmp` `2206.04079` (*Rev. Mod. Phys.* 2023, `10.1103/revmodphys.95.035001`) | 87 pp. / 492,572 | BosonSampling review; `0` mod-$p$ hits |
| `arXiv:2501.09413` (2025, *Quantum algorithm for gradient of log-det*) | 25 pp. / 93,329 | `1` bib-only ref `[27]` |
| `arXiv:2312.00286v2` (Bouland–Brod–Datta–Fefferman–Grier–Hernández–Oszmaniec, *PRX* 2026) | 35 pp. / 92,413 | BosonSampling linear modes; `0` mod-$p$ hits |
| `arXiv:2607.11708v1` (Jul. 2026, *Near-Optimal Mode Scaling for Boson Sampling*) | 22 pp. / 118,319 | `0` mod-$p$ hits |
| `arXiv:1704.03486` (*FOCS*'17, PSD permanent approx.) | 15 pp. / 35,813 | Cites `[GS16]` for real-orthogonal `#P`-hardness only |
| `arXiv:1811.02933` (*SICOMP*'19, Bethe approx.) | 23 pp. / 53,776 | `1` bib-only ref |
| `arXiv:1712.03191` (2017, partial distinguishability) | 13 pp. / 25,160 | `1` bib-only ref `[29]` |
| `arXiv:1904.06673` (*PRA*'19, experimental linear optics) | 8 pp. / 37,202 | `1` bib-only ref `[21]` |
| `arXiv:2111.03142` (Meiburg *FOCS*'22, PSD permanents & tomography) | 22 pp. / 56,631 | `1` bib-only ref |
| `arXiv:2208.00327` (*Quantum* 2022 #877, *Quantum-inspired permanent identities*) | 33 pp. / 71,988 | `1` bib-only ref `[9]` |
| `arXiv:2004.02425` (*COLT*'21, Anari et al., Bethe/Sinkhorn) | 59 pp. / 137,236 | `1` bib-only ref |

*(Plus G2's 4 scanned PDFs: `2206.10549`, `2110.06964v3`, `2607.09949v2`, `2602.10141v3` — all clean.)*

## 3. Mandatory Registries, Exact Queries & Web Search

- **`tools/novelty_grep.py`:** `"1610.04670"`, `"LIPIcs.CCC.2018.19"`, `"New Hardness Results for the Permanent Using Linear Optics"`, `"orthogonal matrix modulo"`, `"1/16th"`, `"15/16"` → `0` relevant hits (`4` unrelated lines across `677` files).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1610.04670"` → `{}`; `"Grier Schaeffer"` → `{}`; `"orthogonal permanent"` → `1` unrelated `outclaim` (`IIS-C-3552`, antisymmetrized geminal powers).
- **`lefttosolve.com/api/problems` (`200`, closing G2 `503`):** `Grier` → `0`; `Schaeffer` → `6` unrelated; `permanent orthogonal` → `2` unrelated MathOverflow items (`mo-378857`, `mo-172723`).
- **`hexagonmath.org/api/v1/works` (`200`):** 4 queries → `0/0/0/0`.
- **`mathdiscoveries.org/sitemap.xml` (`200`, `50,228 B`):** `0` hits.
- **DataCite (`200`):** `"1610.04670"` → `0`; `"LIPIcs.CCC.2018.19"` → `0`; `"permanent of an orthogonal matrix"` → `2` self (`CCC.2018.19`, `1610.04670`).
- **Figshare (`POST /v2/articles/search`, `200`):** `"1610.04670"` → `8` unrelated FPs; other 2 queries → `0/0`.
- **Zenodo (`200`):** `"1610.04670"` → `0`; `"LIPIcs.CCC.2018.19"` → `0`; 3rd query timed out.
- **HAL (`api.archives-ouvertes.fr`, `200`):** 3 queries → `0/0/0`.
- **GitHub (`200`):** `"1610.04670"` → `0`; `"LIPIcs.CCC.2018.19"` → `0`.
- **arXiv API (`200`, 6 queries):** `1610.04670v2` (self), `2312.00286v2` (scanned above), `2110.06964v3` (scanned G2), `2607.11708v1` (scanned above), `2612.22643v1` (permanent magnets, FP); `0` hits on `orthogonal matrix` + `permanent` + `modulo` / `Mod_p`.
- **Web searches (`search_web`, 7 queries):** orthogonal permanent mod $p$ / $\mathrm{Mod}_p\mathrm{P}$ / `15/16` / $\mathbb{F}_p$, Grier–Schaeffer theses, Mahajan/Thierauf/Cai/Kogan/Bouland/Movassagh, `2022 FOCS` / `Quantum 877` arXiv copies — `0` prior resolutions found.

## 4. Disclosed Residuals

- Unread physics/numerical OpenAlex citers (titles clearly orthogonal to $\mathrm{Mod}_p\mathrm{P}$): `10.1088/1402-4896/ad4688` (*Faster classical boson sampling*, 2024), `10.22331/q-2024-11-13-1521` (*Photon-number moments and cumulants of Gaussian states*, `quantum-journal.org` timeout), `10.1016/j.jcp.2022.110990` (ScienceDirect), `10.1038/s41534-023-00791-9` (*npj QI*, `HTTP 503`), `10.1016/j.laa.2020.09.032` (positive definite permanents), `10.13016/m20r9m459` (trapped atomic ions thesis).
- `S2 DOI` `404` and `S2 ARXIV:1610.04670` `HTTP 429` (stopped cleanly; `OpenAlex W2536306094` returned `17/17`).
- `Zenodo` `"permanent of an orthogonal matrix"` timeout (exact IDs `0/0`).
- `DBLP`/`ECCC` not queried directly (PoW).
