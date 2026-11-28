# Gate 3 Novelty Receipt — `czerner-2611.14783-drat-mip`

- **Checker:** `watch-5`
- **Timestamp (UTC):** `2026-11-28T11:34:00Z`
- **Target:** `targets/czerner-2611.14783-drat-mip/` (`arXiv:2611.14783v2` [`cs.LO`], Czerner–Krauss–Pietsch–Esparza, §7 `main.tex` L1699–1703 — `DRATCertify`)
- **Verdict:** **PASS** — Charter label: **`written proof, internally audited`**

## Fresh Live Novelty Checks (`<1h`)

- **Local snapshots (`tools/novelty_grep.py "2611.14783" "DRATCertify" "EACertify" "Czerner"`):** `15` hits across `6/1,421` snapshot files (`2611.14783v2` source entry + unrelated Bläser–Czerner Go paper); `0` prior settlements of `DRATCertify`.
- **arXiv live (`https://arxiv.org/abs/2611.14783`):** Latest `[v2]` (`2026-11-16`, *"A Multi-Prover Interactive Protocol for Certification of Resolution Refutations"*); no v3.
- **OpenAlex & Semantic Scholar (`citing_papers.json` L4445–4453 / `citing_papers.md` L414):** `OpenAlex cited_by=0; S2=0`.
- **Crossref & Zenodo:** Crossref (`0` citing/resolving works); Zenodo `"2611.14783"` `0`, `"DRATCertify"` `0`, `"EACertify"` `0`.
- **`airr.science`:** `/search/?q=` for `"2611.14783"`, `"DRATCertify"`, `"Czerner DRAT"` all returned `[]`.
- **GitHub & `trureturing`:** `gh search code "2611.14783"` (`5` hits: `ehijano/rss_fetch` + numeric CSV floats only), `"DRATCertify"` (`0`), and `the-omega-institute/trureturing` (`0` issues for `2611.14783`; `4` unrelated issues for `DRAT`).
- **ECCC / conferences (`search_web`):** Clear across ECCC, STOC, FOCS, CCC, ITCS, ICALP, STACS, LICS, SAT, CAV (`arXiv:2611.14783v2` sole source).

## Exact Checker & Path Verification

- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py`
- **Result:** Exit `0`, `PASS` (`SOURCE_CHECK`, `POLY_CHECK`, `REGRESSION_CHECK` incl. `l125_qr_rejected`, `l135_rup_split_rejected`, `packed_slack_verified`).
- **AST check:** `AST_FLOATS: []`, `AST_DIVS: []`.
- **Verified files on disk:** `targets/czerner-2611.14783-drat-mip/TARGET.md` (1,679 B), `PROOF.md` (31,695 B), `AUDIT.md` (31,312 B), `notes/check-check-2.py` (36,075 B).
