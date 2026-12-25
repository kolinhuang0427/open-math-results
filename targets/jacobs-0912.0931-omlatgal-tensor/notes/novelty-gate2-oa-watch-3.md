# Gate 2 Round-2 Addendum (`OpenAlex` / `S2` Fallback + Residual PDFs) — `jacobs-0912.0931-omlatgal-tensor` (`watch-3`)

- **Checked at:** `2026-12-24T06:44Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#896` (deadline `07:25Z`)
- **Verdict:** **`PASS` (unchanged — 0 prior non-existence proofs for `OMLatGal` tensors; 0 `CONTESTED.md`)**

## API Status & Coverage

- **`OpenAlex` (`OA`):** stopped prior to reaching `jacobs` after global `HTTP 429` (`Retry-After: 79134`, daily free budget `$0` until `2026-12-25T04:40Z` per `#904`; not retried). Prior G2 already holds **`S2=36/36`** and **`OCv2=10/10`** (vs scout's earlier `OA W2115791857` `cited=16`).
- **`Semantic Scholar` (`S2`) fallback:** stopped at first job (`castagna_fmoods11` `HTTP 429`), so `ARXIV:0905.4090` not re-queried here.

## Major Original G2 Residual Cleared (`PDFKit`)

- **`jacobs_1910_12198.pdf`** (`arXiv:1910.12198`, Kenta Cho 2019 PhD thesis, *Effectuses in Categorical Quantum Foundations*, **327 pp. / 707,638 chars**, previously unread PDF-only residual!):
  - **Clean.** Regex-scanned entire 327-page thesis for `omlatgal|shmuely|mo_?2|0912\.0931|orthomodular|galois.{0,15}conn|randall|foulis|dagger kernel`.
  - Cites `[136]` (Jacobs *LMCS* `6(2:1)2010`) only in Chapter 1 intro (`p. 15`) and bibliography (`p. 305`). Discusses PCM/effect-algebra bimorphisms (`pp. 25, 30–31, 59`) and `Pred: Tot(Sharp(C))^{op} -> OML` (`p. 167`), with **zero** mention of `OMLatGal` tensors, `Shmuely`, `MO_2`, or `234`.

## Remaining Disclosed Residuals (for fresh G3)

- `OpenAlex` `filter=cites:W2115791857` (`16`) pending reset `2026-12-25T04:40Z` (note `S2=36/36` already covers more than double `OA`).
- `S2` on earlier preprint `0905.4090`.
- Unread paywalled/book sources: `Jacobs–Mandemaker'12` (`10.1007/s10701-012-9654-8`), `Rump'22` (`10.1016/j.apal.2022.103121`), `Harding'13` (`10.1007/s10992-013-9275-5`), `Schwab–Schwab'11` (`10.1007/s11083-011-9211-7`), `Coecke–Kissinger'17` book, Radboud Repository mirror entries.
