# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/dickey-2611.17312-degree-five/`

- **Checked UTC:** `2026-11-28T14:39:56Z–14:40:25Z`
- **Target:** `arXiv:2611.17312v1` (*The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*, Ethan Dickey & Athina Terzoglou; submitted `2026-11-12`; `[cs.GT, cs.CC]`), §8 (`sections/conclusion.tex` L14, *Degree five*) & §5.1 (`sections/uniqueness.tex` L98).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`14:39:56Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [first-try PASS, `"written proof, internally audited"`], `notes/check-check-2.py`).
- Executed `.venv/bin/python -u targets/dickey-2611.17312-degree-five/notes/check-check-2.py` -> exit `0`, raw output:
  - `Suite 0 PASS: primary source, both verbatim quotes, and compiled labels verified.`
  - `Suite 1 PASS: Lemma 1 (1,098), Thm 1 Case 3 (1,024), and order 5-6 uniqueness & Cor 2.1 (33,792) verified.`
  - `Suite 2 PASS: Theorem 2 (64 4-tournaments) and Corollary 1.2 threshold & C_13 verified.`
  - `Suite 3 PASS: Prop 2.2 T_6, Theorem 3 (Tv, T1, T2, T3), and N=7..12 random stress verified.`
  - `PASS` (`DICKEY_EXIT:0`)
- Verified `RESULTS.md` (`0`), `watch/WATCHLIST.md` (`0`), `watch/snapshots/discovered/CATALOG.md` (`1,516` entries / `1,248` snapshots; `0`), and `watch/snapshots/hexagonmath-index.md` (`1` unrelated Hurwitz interval polynomial hit on `"degree-five"`).

## Fresh `<1h` Live Registry & GitHub Checks (`14:40:05Z–14:40:25Z`)
- **arXiv API (`id_list=2611.17312`, `search_query=all:2611.17312`):** Sole version `http://arxiv.org/abs/2611.17312v1` (`2026-11-12T18:57:05Z`), no citing follow-ups.
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.17312`):** `https://openalex.org/W7226014881`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref (checked at `13:17Z`):** `0` relevant hits.
- **GitHub (`gh search repos` + `gh search code`):** `gh search repos` (`2611.17312`, `TEQ-retentive`) `[]`; `gh search code` (`2611.17312` — `bigDSanalyst/syndicate-audit`, `ehijano/rss_fetch` only; `TEQ-retentive` — `elder-plinius/V3R1T4S` Schwartz order-<24 note & TUM notes only; `degree five tournament` `[]`).
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` (`ecc626e`, `13:16:27Z`), `joshlf/pnp` (`492307b`, `13:13:31Z`), `lluiseriksson/*` (`lean-connes-kreimer` `14:09:09Z`) — `0` overlaps.
- **ECCC 2026 (`TR26-347` latest), HexagonMath RSS (`50` items), Papex sitemap (`20` records):** `0` overlapping hits.
