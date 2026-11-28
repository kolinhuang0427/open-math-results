# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/canonne-2611.26951-farness-szk/`

- **Checked UTC:** `2026-11-28T15:13:26Z–15:13:54Z`
- **Target:** `arXiv:2611.26951v1` (*Verification of Statistical Properties: Redefining the Possible*, Clément Canonne, Sam Polgar, Aditya Vikram Singh, Sri Aravindan Thyagarajan, Joy Qiping Yang; submitted `2026-11-20`; `[cs.CC]`), §5.2 (`sec-farness.tex` L164–168 Open Problem 4 `openproblem:szk:farness` & Theorem 5.2 — HVSZK + Perfect HIPOZK farness verification).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`15:13:26Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 2 PASS, `"written proof, internally audited"`], `notes/check-check-1.py`).
- Executed `.venv/bin/python -u targets/canonne-2611.26951-farness-szk/notes/check-check-1.py` -> exit `0`, raw output:
  - `Suite 0 PASS: primary source, metadata, Open Problem 4 quote, labels, and PROOF patches verified.`
  - `Suite 1 PASS: Lemma 1 F_2 matrix-rank PSM verified exhaustively for L=1..4.`
  - `Suite 2 PASS: Theorem 1 Sum-of-Logs comparator and bounds verified in exact arithmetic.`
  - `Suite 3 PASS: Theorem 2 Polarization polynomials, Lipschitz error, integer NC^1 sign, and soundness bound verified.`
  - `ALL CHECKS PASSED.` (`FARNESS_EXIT:0`)
- Verified `RESULTS.md` (`0` hits on Open Problem 4 / farness-szk — only disjoint Open Problems 2 & 6), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,529` entries / `1,261` snapshots; `0`), `watch/snapshots/hexagonmath-index.md` (`0`), and `.venv/bin/python tools/novelty_grep.py` (`2604.10819v3` verified DP verification only).

## Fresh `<1h` Live Registry & GitHub Checks (`15:13:27Z–15:13:54Z`)
- **arXiv API (`id_list=2611.26951`, `search_query=all:2611.26951`):** Sole version `http://arxiv.org/abs/2611.26951v1` (`2026-11-20T01:04:11Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.26951`):** `https://openalex.org/W7238771209`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref (checked earlier today):** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.26951`, `farness-szk`, `HIPOZK`) `[]`; `gh search code` (`2611.26951` — daily arXiv/RSS digests + unrelated load-test log only; `openproblem:szk:farness` `[]`; `HIPOZK farness` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` (`ecc626e`, `13:16:27Z`), `joshlf/pnp` (`492307b`, `13:13:31Z`), `lluiseriksson/*` (`lean-connes-kreimer` `14:09:09Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions.
