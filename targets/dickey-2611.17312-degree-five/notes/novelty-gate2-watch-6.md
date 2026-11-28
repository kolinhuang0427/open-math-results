# Gate 2 Live Novelty Receipt (`watch-6`) — `targets/dickey-2611.17312-degree-five/`

- **Checked UTC:** `2026-11-28T13:15:30Z–13:17:53Z`
- **Target:** `arXiv:2611.17312v1` (*The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*, Ethan Dickey & Athina Terzoglou; submitted `2026-11-12`; `[cs.GT, cs.CC]`), §8 (`sections/conclusion.tex` L14, *Degree five*) & §5.1 (`sections/uniqueness.tex` L98).
- **Verdict:** **PASS (UNCONTESTED)** — No prior resolution found.

## Local Corpus & Trackers (`13:17:13Z`)
- `RESULTS.md` (`0`), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,511` entries / `1,243` snapshots; `0`), `watch/snapshots/hexagonmath-index.md` (`1` unrelated Hurwitz polynomial hit on `"degree-five"`).
- `.venv/bin/python tools/novelty_grep.py "2611.17312" "TEQ-retentive" "degree five tournament" "Dickey"`: matches only local arXiv cache `2611.17312v1` (`citing_papers.md:424`, `OpenAlex cited_by=0; S2=0`) and `watch/snapshots/1337-solved-conjectures/closed_issues.md:906` (Schwartz's original general TEQ conjecture, not the 5-dominator theorem).

## Live Registry & GitHub Checks (`13:15:30Z–13:17:53Z`)
- **arXiv API (`id_list=2611.17312`, `search_query=all:2611.17312`):** Sole version `http://arxiv.org/abs/2611.17312v1` (`2026-11-12T18:57:05Z`), no citing preprints.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.17312`):** `https://openalex.org/W7226014881`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref:** `0` relevant hits (`Crossref` title search returned only 2013 *Minimal retentive sets in tournaments* `10.1007/s00355-013-0740-4` and unrelated pre-existing tournament solution papers).
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.17312`, `TEQ-retentive` `[]`; `degree-five` unrelated); `gh search code` (`2611.17312` — daily arXiv/RSS digests & literature note `bigDSanalyst/syndicate-audit` only; `TEQ-retentive` — Schwartz order-<24 counterexample / TUM lecture notes only; `degree five tournament` `[]`).
- **Sweep 53 external trackers (`12:49:57Z`):** `arr-research/arr-research.github.io`, `joshlf/pnp`, `lluiseriksson/*` — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest; substring `'TEQ'` matches unrelated words), HexagonMath RSS (`50` items), Papex sitemap (`20` records), `search_web`:** `0` overlapping resolutions (`search_web` returns `2611.17312v1` / XSci mirror only).
