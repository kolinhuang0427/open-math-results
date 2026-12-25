# Gate 2 OpenAlex Addendum — `bes-1310.8182-cod-cardinality-mult` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 new prior-art settlements, 0 `CONTESTED.md`)**

## OpenAlex Query & Coverage

- Resolved `doi:10.2168/LMCS-9(4:18)2013` and `doi:10.48550/arXiv.1310.8182` → **`W2052875987`** (`cited_by_count=8`).
- `filter=cites:W2052875987`: **`meta=8, fetched=8`** (`8` unique citers; prior G2 had `OCv2=4`, `S2=4`, `5` distinct).

## Complete Citer Delta vs Original G2 Receipt

1. `(2026)` `W7204838978` (`10.5281/zenodo.22208696`, Alex Malachevsky, *Reflections on the Prime-Status Corridor with Commander Sol...*) — already noted in original G2 Zenodo check (`22208697`, unrelated essay/crank).
2. `(2024)` `W4390949567` (`10.1137/22m1538065`, Hieronymi & Schulz, *A Strong Version of Cobham’s Theorem*) — journal version of `arXiv:2110.11858` (already in G2; `STOC 2022` is `W3209732136`).
3. `(2023)` `W4366503913` (`10.1007/978-3-031-30829-1_9`, Starchak, *On the Existential Arithmetics with Addition and Bitwise Minimum*) — already in G2. Probed listed Springer PDF URL (`https://link.springer.com/content/pdf/10.1007/978-3-031-30829-1_9.pdf`): returned `200 text/html 3,038B` (`<!DOC...` shell, **not** an OA PDF; skipped without bypassing).
4–8. `W3209732136` (Hieronymi–Schulz `STOC'22`), `W3127408556` (Bès–Choffrut *FI*'22 / `2102.06160`), `W3006670620` (Bès–Choffrut *LMCS*'21 / `2002.04282`), `W1525922973` & `W2950632841` (Courcelle–Durand *TCS*'15 / `1305.7120`) — **all 5 already inspected in original G2**.

## Remaining Disclosed Residuals (for fresh G3)

- `Starchak (2023)` (`10.1007/978-3-031-30829-1_9`, Springer HTML shell; paywalled full text remains highest-priority unread citer).
- Full texts of `Hieronymi–Schulz` (`2110.11858` / `10.1137/22m1538065`), `Courcelle–Durand` (`1305.7120`), and `Bès–Choffrut` (`2002.04282`, `2102.06160`).
