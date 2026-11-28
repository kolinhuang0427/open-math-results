# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/grune-2611.11375-lop-converse/`

- **Checked UTC:** `2026-11-28T13:37:30Z–13:38:00Z`
- **Target:** `arXiv:2611.11375v1` (*Linear Objective Problems: A Complexity Framework for Bilevel Optimization*, Christoph Grüne, James B. Orlin, Lasse Wulf; submitted `2026-11-08`; `[cs.CC, cs.DM, math.CO, math.OC]`), §8 (`src/conclusion.tex` L36–38) & §3.2.3 (`lem:LOP-complete-derived-NPS` converse — unconditional $\mathsf{NP\text{-}S}/\mathrm{poly}$ and double-relativized $\mathcal{O}/\mathrm{TQBF}$ refutations for $\min/\max$, Bit-Scaling Turing reduction, and structural thresholds).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`13:37:30Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 2 PASS, `"written proof, internally audited"`], `notes/check-check-1.py`).
- Executed `.venv/bin/python -u targets/grune-2611.11375-lop-converse/notes/check-check-1.py` -> exit `0`, raw output:
  - Suites 0–5 PASS
  - `ALL CHECKS PASSED.` (`GRUNE_EXIT:0`)
- Verified `RESULTS.md` (`0` hits), `watch/WATCHLIST.md` (`0` hits), `watch/snapshots/discovered/CATALOG.md` (`0` hits), `watch/snapshots/hexagonmath-index.md` (`0` hits), and `.venv/bin/python tools/novelty_grep.py` (`watch/snapshots/**` matches only local arXiv cache `2611.11375v1` and unrelated genomics `epistasis-multivariate-and-privacy-association-tests` path substring).

## Fresh `<1h` Live Registry & GitHub Checks (`13:37:31Z–13:38:00Z`)
- **arXiv API (`id_list=2611.11375`, `search_query=all:2611.11375`):** Sole version `http://arxiv.org/abs/2611.11375v1` (`2026-11-08T13:35:17Z`), no citing follow-ups.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.11375`):** `https://openalex.org/W7225702948`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref:** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.11375`, `lop-converse`, `LOP-complete`) `0` relevant hits; `gh search code` (`2611.11375` — `ehijano/rss_fetch` & `wang2000star/paper-daily` feeds only; `lem:LOP-complete-derived-NPS` `[]`; `Linear-Objective Optimization Problems NP-S` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` latest commit `ecc626e` (`2026-11-28T13:16:27Z`, `#624`), `joshlf/pnp` latest commit `492307b` (`2026-11-28T13:13:31Z`), `lluiseriksson/*` latest pushes `lean-transfer-matrix` (`13:05:54Z`), `immanant-hurwitz-stability` (`12:57:41Z`), `lean-2d-yang-mills` (`11:51:05Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items; substring `'LOP'` in unrelated words), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions.
