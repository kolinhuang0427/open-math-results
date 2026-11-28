# Gate 3 Fresh (<1h) Live Novelty Check — `czerner-2611.14783-drat-mip`

- **Reviewer:** `watch-6`
- **Target:** `targets/czerner-2611.14783-drat-mip/` (`arXiv:2611.14783v2` [`cs.LO`], Philipp Czerner, Adrian Krauss, Josia Pietsch, & Javier Esparza, *A Multi-Prover Interactive Protocol for Certification of Resolution Refutations*, §7 `main.tex` L1699–1703 & Appendix C — `DRATCertify` `MIP`/`EACertify` protocol for `DRAT` refutations)
- **Charter Classification Label:** `written proof, internally audited` (Re-Audit 2 `AUDIT.md`)
- **Checked (UTC):** `2026-11-28T11:34:05Z–11:35:09Z`
- **Verdict:** **PASS — UNCONTESTED**

## Verified Deliverables & Computation
- **Required files verified on disk:**
  - `targets/czerner-2611.14783-drat-mip/TARGET.md`
  - `targets/czerner-2611.14783-drat-mip/PROOF.md`
  - `targets/czerner-2611.14783-drat-mip/AUDIT.md` (Re-Audit 2 — `PASS`, `written proof, internally audited`)
  - `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **Checker execution:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` -> `PASS` (`CHECK2_EXIT:0`: `SOURCE_CHECK`, `POLY_CHECK`, `REGRESSION_CHECK` incl. `l125_qr_rejected: True`, `l135_rup_split_rejected: True`, `packed_slack_verified: True`).

## Fresh (<1h) Live Novelty Checks
1. **Local Repo & Snapshot Index (`RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`, `tools/novelty_grep.py`):**
   - `.venv/bin/python -u tools/novelty_grep.py "2611.14783" "Czerner" "DRATCertify" "EACertify" --max-per-file 3 --max-total 20`: matched `12` lines across `6/1,421` files — only `watch/snapshots/arxiv/` cache entries for `2611.14783v2` (`OpenAlex cited_by=0; S2=0`) and unrelated Felix Czerner paper.
   - `grep -Ein "2611\.14783|Czerner|DRATCertify"` across `RESULTS.md`, `watch/WATCHLIST.md`, `watch/snapshots/discovered/CATALOG.md`, `watch/snapshots/hexagonmath-index.md`: `0` matches (`GREP_0`).
2. **Live arXiv (`export.arxiv.org`):**
   - `id_list=2611.14783`: `2611.14783v2` (`2026-11-16T15:46:10Z`) remains the latest version.
   - `au:Czerner AND cat:cs.LO`: `2611.14783v2` is the latest (`2605.03705v1`, `2411.17250v2` earlier).
3. **GitHub Live Search:**
   - `gh search repos`: `"2611.14783"`, `"DRATCertify"`, `"drat-mip"` -> `[]`.
   - `gh search code`: `'"2611.14783"'` `[]`; `'"DRATCertify"'` `[]`; unquoted `2611.14783` -> only `ehijano/rss_fetch` (`rss_data/cs.LO/2026-11-13_cs.LO.xml`) and unrelated `LarsSivertsen/xeos_python` & `ArsalanKaleem/FHARI` CSVs.
4. **AIRR (`airr.science`), `lluiseriksson/*`, & `joshlf/pnp`:**
   - `gh api repos/arr-research/arr-research.github.io/commits?per_page=8` (through `#622` `11:25:29Z`), `users/lluiseriksson/repos` (`10:28:30Z`), and `repos/joshlf/pnp/commits` (`3f5c2bb` `10:20:05Z`): `0` matches.
5. **External Registries & Feeds:**
   - **OpenAlex:** `W7226018530`, `cited_by_count: 0`.
   - **DataCite:** `10.48550/arxiv.2611.14783` `citations: 0`.
   - **Zenodo (`0`) / Crossref (`0` relevant) / ECCC 2026 (`2611.14783: 0`, `Czerner: 0`, `DRATCertify: 0`, `EACertify: 0`) / HexagonMath RSS (`0`) / Papex (`0`) / `search_web` (`0`):** clear.

## Coverage Limits
- Private repositories, gated/paywalled proceedings, and DBLP (`Making sure you're not a bot!`, skipped) are outside automated coverage.
