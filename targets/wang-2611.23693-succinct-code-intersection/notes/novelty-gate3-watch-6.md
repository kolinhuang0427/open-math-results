# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/wang-2611.23693-succinct-code-intersection/`

- **Checked UTC:** `2026-11-28T15:56:15Z–15:56:49Z`
- **Target:** `arXiv:2611.23693v1` (*Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials*, Yiming Wang; submitted `2026-11-18`; `[quant-ph, cs.CC]`), §3 (`Intro/discussions.tex` L11, Open Problem 3 — $\mathsf{QMA}$-completeness of succinct code-intersection).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`15:56:15Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 2 PASS, `"written proof, internally audited"`], `notes/check-check-2.py`).
- Executed `.venv/bin/python -u targets/wang-2611.23693-succinct-code-intersection/notes/check-check-2.py` -> exit `0`, raw output:
  - `Suite 0 PASS: primary source, verbatim quote, and compiled labels verified.`
  - `Suite 1 PASS: C_{N,lambda}, Lemma 1 sectors, Lemma 2.2 U_blk, and Theorem 1 QMA/QMA1 + dummy padding verified.`
  - `Suite 2 PASS: Mult_{2,F_7,6}, Lemma 3.1, Dec*_{C^perp}, and Lemma 3.4(1) verified.`
  - `Suite 3 PASS: Cyclotomic Gauss sums, chirp, Dirichlet X-gadget, Lemma 3.4(3), and Lemma 3.6 verified.`
  - `Suite 4 PASS: Affine collapse (Thm 3a) and RS[5,2]_5 CZ-phase + multi-block obstructions (Thm 3b) verified.`
  - `PASS` (`WANG_EXIT:0`)
- Verified `RESULTS.md` (`0`), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,531` entries / `1,263` snapshots; `0`), and `watch/snapshots/hexagonmath-index.md` (`0`).

## Fresh `<1h` Live Registry & GitHub Checks (`15:56:31Z–15:56:49Z`)
- **arXiv API (`id_list=2611.23693`, `search_query=all:2611.23693`):** Sole version `http://arxiv.org/abs/2611.23693v1` (`2026-11-18T01:35:33Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.23693`):** `https://openalex.org/W7236582332`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref:** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.23693`, `succinct-code-intersection`) `[]`; `gh search code` (`2611.23693` — `TrendBio`, `quantumresearchcenter`, `quantum-wiki`, `novum-index` arXiv digests/summaries only; `succinct code intersection QMA` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` (`0383866`, `15:40:33Z`, Papers #503–#504), `joshlf/pnp` (`c3c7168`, `15:15:14Z`), `lluiseriksson/*` (`immanant-hurwitz-stability` `15:52:53Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions.
