# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/czerner-2611.14783-drat-mip/` (`arXiv:2611.14783v2`, Philipp Czerner, Adrian Krauss, Josia Pietsch, & Javier Esparza, *A Multi-Prover Interactive Protocol for Certification of Resolution Refutations*, `cs.LO`, §7 Conclusion `main.tex` L1699–1703 & Appendix C `sec:rup`)
- **Timestamp:** `2026-11-28T11:32:33Z–11:33:52Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T11:32:33Z`)
- **Command:** `.venv/bin/python -u targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` (`EXIT:0`)
- **Exact Output:**
  - `SOURCE_CHECK: {'conclusion_sec': 7, 'target_claims_sec8': False, 'proof_claims_sec8': False, 'actual_authors_present': True, 'target_has_krauss': True, 'proof_has_krauss': True, 'post_patch_guards': True}`
  - `POLY_CHECK: {'raw_pos_neg_nonzero': True, 'raw_piv_oob_nonzero': True, 'raw_ym_rat_nonzero': True, 'deg_W_L105': 5, 'deg_Z_L99': 4}`
  - `REGRESSION_CHECK: {'oob_rup_caught': True, 'oob_rat_caught': True, 'oob_israt_caught': True, 'oob_step_partner_caught': True, 'wraparound_blocked_at_p2129': True, 'l125_qr_rejected': True, 'l135_rup_split_rejected': True, 'packed_slack_verified': True}`
  - `PASS`
- **AST Float Check (`notes/check-check-2.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/czerner-2611.14783-drat-mip/TARGET.md` (`1679` bytes)
  - `targets/czerner-2611.14783-drat-mip/PROOF.md` (`31695` bytes)
  - `targets/czerner-2611.14783-drat-mip/AUDIT.md` (`31312` bytes; `audit-2` blind delta Re-Audit 2 PASS, `written proof, internally audited`)
  - `targets/czerner-2611.14783-drat-mip/notes/check-check-2.py` (`36075` bytes)
  - `targets/czerner-2611.14783-drat-mip/notes/check-check-2.md` (`4122` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T11:32:33Z–11:33:52Z`)
- **`watch/snapshots/**` (`1421` files scanned):** Only 6 hits — all inside `watch/snapshots/arxiv/` (our own arXiv submission/citation cache). 0 hits across `1337-solved-conjectures`, `ai-collections`, `discovered`, `formal`, `openai-math`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992` (`2026-11-28T08:42:38Z`), `research` `0b376b41ed622763cde4358cb86f45b4d49dd7c0` (`2026-11-28T11:32:17Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.14783`, `czerner`, `drat`, `eacertify` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.14783"` and `"DRAT"` both returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.14783"` -> `[]`; `gh search code '"2611.14783"'` -> `[]`.
- **arXiv API (`id_list=2611.14783`):** `2611.14783v2` (`published 2026-11-10T22:13:35Z`, `updated 2026-11-16T15:46:10Z`), latest version.
- **Zenodo / Crossref / ECCC / Web:** Zenodo `q=2611.14783` -> `0` hits; Crossref, ECCC (`site:eccc.weizmann.ac.il`), and general web clear (no interactive certification `MIP` protocol for `DRAT` found).
