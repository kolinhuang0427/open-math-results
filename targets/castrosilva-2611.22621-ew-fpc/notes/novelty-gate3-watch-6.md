# Gate 3 Live Novelty & Deliverable Receipt (`watch-6`) — `targets/castrosilva-2611.22621-ew-fpc/`

- **Checked UTC:** `2026-11-28T12:36:18Z–12:40:08Z`
- **Target:** `arXiv:2611.22621v1` (*Entanglement Lower Bounds for Symmetric Quantum Circuits*, Davi Castro-Silva, Ryan Dancy, Sergii Strelchuk; submitted `2026-11-17`; `[quant-ph, cs.CC, cs.LO]`), §6 Item 3 (`STOC_submission.tex` L720–723 — $\mathrm{PTIME}$-uniform polynomial-size symmetric quantum circuits of bounded entanglement width $\eta(C_n) \le b$ compute the exact class of $\mathsf{FPC}$-definable graph/$\tau$-properties).
- **Verdict:** **PASS (UNCONTESTED)** — Charter label `"written proof, internally audited"`.

## Local Deliverable & Checker Verification (`12:36:18Z`)
- Verified all 4 required files exist on disk (`TARGET.md`, `PROOF.md`, `AUDIT.md` [Pass 2 PASS, `"written proof, internally audited"`], `notes/check-check-3.py`).
- Executed `.venv/bin/python -u targets/castrosilva-2611.22621-ew-fpc/notes/check-check-3.py` -> exit `0`, raw output:
  - Suites 0–5 PASS
  - `CHECK3_STATUS: PASS` (`CASTRO_EXIT:0`)
- Verified `RESULTS.md` (`0` hits), `watch/WATCHLIST.md` (`0` hits), `watch/snapshots/discovered/CATALOG.md` (`0` hits), `watch/snapshots/hexagonmath-index.md` (`0` hits), and `.venv/bin/python tools/novelty_grep.py` (`watch/snapshots/**` matches only local arXiv caches `2611.22621v1` and unrelated quantum Latin square / hypercube symmetric walk entries).

## Fresh `<1h` Live Registry & GitHub Checks (`12:37:50Z–12:40:08Z`)
- **arXiv API (`id_list=2611.22621`, `search_query=all:2611.22621`):** Sole version `http://arxiv.org/abs/2611.22621v1` (`2026-11-17T11:36:12Z`), no citing preprints (`0` external mentions).
- **OpenAlex (`https://doi.org/10.48550/arxiv.2611.22621`):** `https://openalex.org/W7236143138`, `cited_by_count: 0`.
- **Zenodo / DataCite / Crossref (`query=2611.22621` & `query.title="Entanglement Lower Bounds for Symmetric Quantum Circuits"`):** `0` relevant hits (Crossref `10.1145/3836760` is unrelated *Lower Bounds for Symmetric Circuits for the Determinant*, `2026-08-20`).
- **GitHub (`gh search repos` + `gh search code`):**
  - `gh search repos`: `2611.22621` `[]`, `castrosilva-2611.22621` `[]`, `entanglement width FPC` `[]`, `symmetric quantum circuits FPC` `[]` (`ew-fpc` matched only one empty unrelated obfuscated-name spam repo `X95P7/-DP-0R-...`, `size: 0`).
  - `gh search code`: `2611.22621` returned only 5 arXiv feed/summary mirrors (`jam-sudo/TrendBio`, `drmithileshkumar/quantumresearchcenter`, `brookie32/quantum-wiki`, `jikokennobun/My-Reserch-Project`, `ryuikaneko/Arxiv`); `thm:ew-1-computes-fpc` `[]`; `symmetric quantum circuits fixed-point counting` `[]`.
- **External watchlist trackers checked live:** `arr-research/arr-research.github.io` latest commit `2f66662` (`2026-11-28T12:28:36Z`, `#623`), `joshlf/pnp` latest commit `6876ef2` (`2026-11-28T12:23:21Z`), `lluiseriksson/*` latest push `2026-11-28T11:51:05Z` (`lean-2d-yang-mills`) — `0` overlaps.
- **ECCC 2026 (`eccc.weizmann.ac.il/year/2026/`), HexagonMath RSS (`hexagonmath.org/rss/all`), Papex sitemap (`papex.org/sitemaps/records-1.xml`), `search_web`:** `0` relevant hits (ECCC 2026 `entanglement` hits only `TR26-042` on Hamiltonian simulation).
