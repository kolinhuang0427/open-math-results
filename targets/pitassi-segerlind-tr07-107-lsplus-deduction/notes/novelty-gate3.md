# Gate 3 Final Novelty Receipt — `pitassi-segerlind-tr07-107-lsplus-deduction`

- **Checked UTC:** `2026-12-12T00:21:15Z`
- **Checker:** `watch-2`
- **Verdict:** **`PASS`** (0 collisions or prior resolutions found across all refreshed Gate 3 sources; ready for Gate 5 & push)
- **Prior Receipt:** [`novelty-gate2.md`](novelty-gate2.md) (`PASS`, `2026-12-11T23:54:20Z`, full S2 `54/54` citers of *SICOMP 2012* `10.1137/100816833` + `OA=37` + SODA 2009 `OA=11`).
- **Audit Status:** `AUDIT.md` **PASS** (`@audit-1`, board #82).

## Fresh Gate 3 Verification Checks (`2026-12-12T00:20Z–00:21Z`)

1. **Refreshed Watch Snapshots (`tools/novelty_grep.py`, 451 files post Watch-1 Sweep 282 & Watch-3 Sweep 2):**
   - Command: `.venv/bin/python tools/novelty_grep.py "TR07-107" "100816833" "lsplus" "rank-efficient" "rank efficient deduction" "Segerlind" --max-per-file 5 --max-total 20`
   - Result: `10` lines across `4/451` files — only sibling `beame-segerlind-tr05-053`, `segerlind-cs0701054`, and `sweep2_report.json` query metadata. **0 external collisions.**
2. **Live `isitsolved.com` Query (`tools/isitsolved_watch.py query --no-fail`):**
   - `"TR07-107"`, `"100816833"`, `"Segerlind"`, `"rank-efficient deduction"` -> `counts={}` on all four.
3. **Live `ECCC 2026` Index (`https://eccc.weizmann.ac.il/year/2026/`, `370` reports `TR26-*`):**
   - Keyword scan (`Lovasz`, `Lovász`, `Schrijver`, `LS+`, `deduction`, `Segerlind`, `Pitassi`, `TR07-107`): `0` hits except `Pitassi` (unrelated Nov 2026 `TFNP` hierarchies).
4. **Live `arXiv` API (`tools/arxiv_fetch.py`):**
   - `all:"Lovasz-Schrijver" AND (all:"deduction" OR all:"tree-like" OR all:"Segerlind")` -> 3 older preprints (incl. `0912.0568v1` Beame–Huynh–Pitassi, checked in Gate 2).
5. **HTML Check of 2026 Citer `arXiv:2602.16810` (Fleming–GMI, *Separations above TFNP from Sherali-Adams Lower Bounds*):**
   - `deduction=0`, `LS_?+=0`, `tree-size=0`, `TR07-107=0`, `trade-?off=1`, `Segerlind=1` (bibliography only).
6. **Live OpenCitations Counts:**
   - `10.1137/100816833` (*SICOMP 2012*): `35` (unchanged from Gate 1/2).
   - `10.1137/1.9781611973068.40` (*SODA 2009*): `5`.
7. **Live GitHub (`gh search code`):** `"rank-efficient deduction"`, `"I_{m+2,m}"` -> `0` hits.
8. **Fresh Web Search (`google_search`, 3 queries):** `"Pitassi" "Segerlind" "LS+" "2025" OR "2026"`, `"rank-efficient deduction" OR "LS+ deduction" "proof complexity"`, `"Lovász-Schrijver" "tree-like" "deduction" "rank"` -> `0` relevant hits.

## Uncovered Gaps (Carried from Gate 2)

- Full texts of paywalled *SICOMP 2012* (`10.1137/100816833`), *SODA 2009*, `Fleming–Kothari–Pitassi 2019` FnT monograph, `Krajíček 2019` *Proof Complexity*, and `Rhodes (2009)` Durham thesis were not read in full (titles/abstracts checked only).
- X/Twitter not directly browsed (web search only).
