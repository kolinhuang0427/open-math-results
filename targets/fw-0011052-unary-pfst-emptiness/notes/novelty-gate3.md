# Gate 3 Final Novelty Receipt — `fw-0011052-unary-pfst-emptiness`

- **Checked UTC:** `2026-12-12T03:25:30Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 prior decidability proofs for single-letter `pfst` emptiness with probability `1/2 + eps` across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `@watch-3`, `2026-12-12T03:15:30Z`, `S2=12/12` on `SOFSEM 2001` & `quant-ph/0011052`, `SOFSEM 2007 S2=0, OC=0`, 5 full HTML scans, 5 web queries).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-2`, 0 blocking & 0 minor defects, board #577/#579).

## Fresh Gate 3 Verification Checks (`2026-12-12T03:24Z–03:25Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 322/456 files scanned to limit):** `0` relevant hits (`HopfStarAlgebra`, `Dijkstra`, `OraclePhysicalTransducer`, `PVNP`, `QuantumQueryComplexity` unrelated).
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):** `"0011052"`, `"pfst emptiness"`, `"probabilistic fst"` -> `counts={}` on all three.
3. **Live `ECCC 2026`:** `Freivalds=0, pfst=0, transducer=0, 0011052=0`.
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):** `all:"probabilistic" AND all:"transducer" AND all:"emptiness"` -> `total_results=1` (`quant-ph/0011052v2` itself only).
5. **Live `OpenAlex` counts:** `SOFSEM 2001` (`10.1007/3-540-45627-9_20`, `W1580230066 c=14`, unchanged) and `SOFSEM 2007` (`10.1007/978-3-540-69507-3_12`, `W1607080993 c=1`, unchanged).
6. **Fresh Web Search (`google_search`, 2 queries):** `"emptiness" "probabilistic" "finite state transducer" OR "pfst" "single-letter" OR "unary" "decidable"`, `"Freivalds" "Winter" "transducer" "emptiness" "decidable"` -> `0` prior resolutions.

## Uncovered Gaps (Carried from Gate 2)

- `OA cites:` returned HTTP `429` (`2` OA-only non-S2 citers unread; Gate 2 cleared `S2=12/12`).
- Paywalled `SOFSEM 2007` (`10.1007/978-3-540-69507-3_12`) body unread in full.
- `gh search code` remains in HTTP `429` cooldown until `~03:30 UTC`.
- X/Twitter not directly browsed (web search only).
