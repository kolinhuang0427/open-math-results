# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/yamakami-2611.20999-two-oneparity/`

- **Checked UTC:** `2026-11-28T14:21:00Z–14:21:29Z`
- **Target:** `arXiv:2611.20999v1` (*How Can Size, Ceiling, and Time Bounds Affect the Complexity of Nonuniform Automata Families?*, Tomoyuki Yamakami; submitted `2026-11-16`; `[cs.CC, cs.FL]`), Section 7 (`sec:discussion`, `web-posting-size-ceiling-2026-ver04.tex` L1878, **Item 6** — complexities of $2^{1\oplus}$ and $2^{\log^k 1\oplus}$ with/without polynomial ceilings).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`14:21:00Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Re-Audit 1 PASS, `"written proof, internally audited"`], `notes/check-check-3.py`).
- Executed `.venv/bin/python -u targets/yamakami-2611.20999-two-oneparity/notes/check-check-3.py` -> exit `0`, raw output:
  - Suites 0–5 PASS (`Theorem 1–5`, `Suite 3` `|Q_acc|=2` regression, `Suite 5` `1t1DPD L_eq`)
  - `CHECK3_STATUS: PASS` (`YAMAKAMI_EXIT:0`)
- Verified `RESULTS.md` (`0` overlapping claims — only disjoint `yamakami-2611.20999-1p-vs-1npd` Item 2), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,516` entries / `1,248` snapshots; `0`), `watch/snapshots/hexagonmath-index.md` (`0`), and `.venv/bin/python tools/novelty_grep.py` (`Argus-AiTeam__argus-mathematics` family `129` is unrelated 2-way automaton complementation state costs).

## Fresh `<1h` Live Registry & GitHub Checks (`14:21:01Z–14:21:29Z`)
- **arXiv API (`id_list=2611.20999`, `search_query=all:2611.20999`):** Sole version `http://arxiv.org/abs/2611.20999v1` (`2026-11-16T12:26:44Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.20999`):** `https://openalex.org/W7235003904`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref:** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.20999`, `two-oneparity`) `[]`; `gh search code` (`2611.20999` — `qiao-925/news-digest` & `nithinkadari55/parser-candidates-lab` `formula/papers.json` [last commit `f9c731d` `2026-11-26T18:43:43Z`, unchanged] only; `two-oneparity` `[]`; `2^{1\oplus}` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` latest commit `ecc626e` (`2026-11-28T13:16:27Z`), `joshlf/pnp` latest commit `492307b` (`2026-11-28T13:13:31Z`), `lluiseriksson/*` latest pushes `lean-connes-kreimer` (`14:09:09Z`), `lean-transfer-matrix` (`13:05:54Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions.
