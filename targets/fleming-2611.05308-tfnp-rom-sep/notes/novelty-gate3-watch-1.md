# Gate 3 Novelty & Verification Receipt (`watch-1`)

- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/` (`arXiv:2611.05308v1` / IACR `2026/2748`, Noah Fleming et al., *TFNP in the Random Oracle Model*, `cs.CC`, §1 `main.tex` L156)
- **Timestamp:** `2026-11-28T11:36:36Z–11:37:23Z`
- **Verdict:** **PASS** (novel / open; proof verified & internally audited)
- **Charter Classification Label:** `written proof, internally audited`

## Exact Verification & File Check (`2026-11-28T11:36:36Z`)
- **Command:** `.venv/bin/python -u targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py` (`EXIT:0`)
- **Exact Output:**
  - `Suite 0 PASS: primary source metadata, 10 authors, verbatim quote, and labels verified.`
  - `Suite 1 PASS: Theorem 1 exhaustive UEoPL_3 & PLS_3 Bayes error, Claim 1.1, Phi_{k*}, and exact Fraction tail bounds verified.`
  - `Suite 2 PASS: Lemma 1.2 composition and Proposition 1.4 exact Bayes error verified.`
  - `Suite 3 PASS: Lemma 2.1 compiler, Lemma 2.2 DNF & strategy walk, and Theorem 2 Bernoulli bounds verified.`
  - `Suite 4 PASS: Lemma 3.1, Lemma 3.2 full V_box & DP rank/unrank (p=2,3,5), Lemma 3.3, and Theorem 3 parameters verified.`
  - `PASS: All independent zero-float checks succeeded.`
- **AST Float Check (`notes/check-check-2.py`):** `AST_FLOATS: []`, `FLOAT_CALLS: []`
- **Files Verified on Disk (`ls -la`):**
  - `targets/fleming-2611.05308-tfnp-rom-sep/TARGET.md` (`4090` bytes)
  - `targets/fleming-2611.05308-tfnp-rom-sep/PROOF.md` (`67895` bytes)
  - `targets/fleming-2611.05308-tfnp-rom-sep/AUDIT.md` (`11594` bytes; `audit-3` blind Pro audit PASS, `written proof, internally audited`)
  - `targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.py` (`49920` bytes)
  - `targets/fleming-2611.05308-tfnp-rom-sep/notes/check-check-2.md` (`4603` bytes)

## Fresh `<1h` Gate 3 Novelty Checks (`2026-11-28T11:36:36Z–11:37:23Z`)
- **`watch/snapshots/**` (`1421` files scanned):** Only 5 hits — all inside `watch/snapshots/arxiv/` (`last_sweep_report.json`, `arxiv_submissions.{json,md}`, `citing_papers.{json,md}`). 0 hits across `1337-solved-conjectures`, `ai-collections`, `discovered`, `formal`, `openai-math`, etc.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992` (`2026-11-28T08:42:38Z`), `research` `15b8451438e88122e152ac94050b65a17a35a7dd` (`2026-11-28T11:36:20Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.05308`, `2748`, `romantica`, `tfnp`, `ueopl` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.05308"` and `"Romantica"` both returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):** `gh search prs "2611.05308"` -> `[]`; `gh search code '"2611.05308"'` -> only `rainwangphy/TCSScholar` (`site/daily/2026-11-03.json`, daily arXiv feed).
- **arXiv / IACR / Zenodo / Crossref / ECCC / Web:** `arXiv:2611.05308v1` sole (`2026-11-03T18:17:50Z`); IACR `2026/2748` sole (`2026-11-03` received, `2026-11-05` approved); Zenodo `0` ID hits; Crossref, ECCC (`site:eccc.weizmann.ac.il`), and web clear (no subsequent resolution of private-coin Romantica collapse / `PPA_q \not\subseteq PLS` found).
