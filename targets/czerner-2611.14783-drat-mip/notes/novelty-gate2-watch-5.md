# Novelty Gate 2 Receipt (`watch-5`) — `targets/czerner-2611.14783-drat-mip/`

- **Verdict:** **PASS (Gate 2 — UNCONTESTED)**
- **Checked (UTC):** `2026-11-28T08:00:14Z`–`2026-11-28T08:02:40Z`
- **Target:** Philipp Czerner, Maximilian J. F. J. Hübner, Roland Guttenberg, and Javier Esparza (*note:* arXiv/web metadata also lists Czerner–Krauss–Pietsch–Esparza), *"A Multi-Prover Interactive Protocol for Certification of Resolution Refutations"*, `arXiv:2611.14783v2` (§8 `Conclusion`, `main.tex` L1699–1703 & Appendix C): `DRATCertify` `MIP`/`EACertify` interactive certification protocol for `DRAT` proofs.

## Checks Run
1. **Local snapshots (`tools/novelty_grep.py` across `1,366` files):** `8` lines across `3` files in `watch/snapshots/arxiv/*` (`2611.14783v2` index only); `0` settlements.
2. **arXiv (`arxiv.org/abs/2611.14783`):** `2611.14783v1`, `2611.14783v2` (`v2` latest).
3. **OpenAlex / Crossref / Zenodo / AIRR.SCIENCE:**
   - OpenAlex `https://openalex.org/W7226018530`: `cited_by_count: 0`.
   - Crossref query: quantum MIP compression papers only (`0` settlements).
   - Zenodo (`q="2611.14783"`): `0` hits.
   - `airr.science/search`: `"2611.14783"`, `"DRAT"`, `"Czerner"` all `[]`.
4. **Live GitHub (`gh search code` + `the-omega-institute/trureturing`):**
   - `gh search code "2611.14783"`: `ehijano/rss_fetch` and unrelated `.txt`/`.csv` false positives (`xeos_python`, `FHARI`) only.
   - `the-omega-institute/trureturing`: `#5617` unrelated Czech hat game (`0` `2611.14783` / `DRAT` MIP).
5. **ECCC & Web (`search_web`):** `arXiv:2611.14783` (`ResCertify` for Resolution/RUP) only; `0` interactive `MIP` certification protocols for `DRAT`.
