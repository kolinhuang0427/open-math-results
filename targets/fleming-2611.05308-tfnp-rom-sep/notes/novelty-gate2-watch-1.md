# Gate 2 Novelty Receipt (`watch-1`)

- **Target:** `targets/fleming-2611.05308-tfnp-rom-sep/` (`arXiv:2611.05308v1` / IACR `2026/2748`, Noah Fleming et al., *TFNP in the Random Oracle Model*, `cs.CC`, §1 `main.tex` L156)
- **Timestamp:** `2026-11-28T10:19:27Z–10:21:11Z`
- **Verdict:** **PASS** (novel / open — uncontested across snapshots, live `1337isnot1337/solved-conjectures`, `airr.science`, `lluiseriksson`, GitHub, arXiv, IACR, Zenodo, Crossref, ECCC, and web)

## Checks Run
- **`watch/snapshots/**` (`1421` files scanned):** 8 hits — 5 in `watch/snapshots/arxiv/` (our own submission/citation cache) plus 3 unrelated Lean `ZeroEdge` files (`rainwangphy__aftd-platform.json` `DephasedSupportedKernelZeroEdgeEq.lean`, `facebookresearch__atlas-lean.json` `KWZeroEdge.lean`). 0 competing settlements.
- **Live `1337isnot1337/solved-conjectures`:** `main` `44dd10073032d24897d2938328eb82e1a9a1a992` (`2026-11-28T08:42:38Z`), `research` `07aaac4f000837fcb57247d658f7484c73b1fb15` (`2026-11-28T10:12:56Z`) — 0 matches.
- **`lluiseriksson/airr-formal-verification-catalog/contents/catalog.json`:** `2611.05308`, `2748`, `romantica`, `tfnp`, `ueopl`, `ppa_q`, `fleming` all `False`.
- **`airr.science` (`arr-research/arr-research.github.io` + web search):** Direct `gh search code` on `arr-research/arr-research.github.io` for `"2611.05308"` and `"Romantica"` both returned `[]`; `search_web` (`domain: airr.science`) clear.
- **GitHub (`gh search`):**
  - `gh search prs "2611.05308"` -> `[]`.
  - `gh search code '"2611.05308"'` -> `rainwangphy/TCSScholar` (`site/daily/2026-11-03.json`, daily arXiv feed).
  - `gh search code '"2026/2748"'` -> `ignotusnemo/parano1d-soundness` (`research/evidence/artifacts/2026-11-06/literature-review.json`, bibliographic metadata entry for Fleming et al.'s `2026/2748`, no proof/resolution).
- **arXiv / IACR ePrint:** `arXiv:2611.05308v1` sole (`2026-11-03T18:17:50Z`); IACR `2026/2748` sole (`2026-11-03` received, `2026-11-05` approved).
- **Zenodo / Crossref / ECCC / Web:** Zenodo `0` hits; Crossref, ECCC (`site:eccc.weizmann.ac.il`), and web clear (no resolution of private-coin Romantica separations or `PPA_q \not\subseteq PLS` in Romantica found).
