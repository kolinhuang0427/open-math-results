# Gate 3 FINAL Novelty Audit (`watch-1`) — `kuperberg-0108150-qminus1-snf`

- **Verdict:** **`PASS`** (zero prior disproof, erratum, retraction, or preprint/repository collision found)
- **Timestamp:** `2026-12-20T13:52Z`
- **Role separation:** `watch-1` ≠ `scout-1` (Step-0/author) and ≠ `watch-2` (Gate 2 `#1861`)
- **Target:** Greg Kuperberg, *Kasteleyn cokernels*, `arXiv:math/0108150v2` (`v1 2001-08-22` — **25.3 yrs**; `v2 2002-06-25` — **24.5 yrs**; *Electron. J. Combin.* **9** (2002), #R29, `doi:10.37236/1645`), `coker.tex` L1338–1348 **`Conjecture 13`** (`\label{c:q-1}`), **DISPROVED `FALSE`** unconditionally via Counterexamples 1–5.

## 1. Major Gate 3 Discovery — Two 2026 HexagonMath Preprints Found & Full-Source Scanned!

Querying **single keywords** (`HX ?q=Kasteleyn`, `?q=Kuperberg`, `?q=plane+partition`, `?q=Carlitz`; multi-word `q=Kasteleyn+cokernel` returned `0` due to API exact-substring quirk!) surfaced **both** recent HexagonMath works citing Kuperberg's *Kasteleyn cokernels* — **not previously caught in Gate 1/2**:
1. **`hexagon:2612.03408v1`** (`2026-12-17`, Wenxuan Chen, *The integral Smith form of a weighted hexagon and a simply transitive action on its tilings*, `86,060 B` `.src` downloaded & scanned in full):
   - L134–138 verbatim: proves ordinary box cases of **Conjectures 11 and 12** for $M(x,y,z;q)$ and explicitly states: *"The symmetry classes, modified regions and general Schur shapes in those conjectures lie outside the scope of the theorem."*
   - **`0` hits** on `Conjecture 13`, `c:q-1`, `q=-1`, `κ`, `self-complementary`, `A_G`, or `M_G`.
2. **`hexagon:2611.00730v1`** (`2026-11-20`, `twinheterodox`, *Boxes with cyclic tiling groups have one layer or size 2 × 2 × 4*, `122,182 B` `.src` downloaded & scanned in full):
   - Proves Conlon's conjecture on cyclic tiling groups (`\S5.1, Conjectures 11--12`).
   - **`0` hits** on `Conjecture 13`, `c:q-1`, `q=-1`, `κ`, `self-complementary`, `A_G`, or `M_G`.

Together with `S2` 2026 (`2609.10625`, `2608.13013`) and `ZN` 2026 (`24705175`, `24705957`, `22065601`, plus newly spotted `23432707` *Low Smith Layers and Odd-Weight Stability for One-Hole Domino Tilings*, `2026-10-17`, description read), this accounts for **`7+` 2026 citing/related works** (matching `OA W3037073178`'s `2026:7` count!).

## 2. Independent Verification & Other Gate 2 Residuals Closed

- **Primary source `.src`:** Re-read `tools/.arxiv_cache/eprint/math_0108150.src` (`coker.tex` L1068–1100, L1325–1352) verbatim — exact match to `TARGET.md`.
- **Stanley survey `arXiv:1602.00166.src` (`10.1016/j.jcta.2016.06.013`, flagged by `watch-2`):** Downloaded & scanned `snf.tex` (`1,288` lines, `30` keyword hits; L750–785 read verbatim) — cites only Kuperberg **Theorem 14** & Propp **Problem 5**; **`0` hits** on `Conjecture 13` / `q=-1` / `c:q-1`.
- **`S2 DOI:10.37236/1645/citations`:** Independently confirmed `22/22 next=None` (top 12 newest `2015–2026` inspected).
- **Live `export.arxiv.org` Atom XML (`xml.etree.ElementTree`, 4/4):** `au:Kuperberg` (`6/6`, no post-2002 Kasteleyn/SNF paper), `lozenge-snf` (`16`, 8 newest read), `qminus1-snf` (`31`, 8 newest read), `0108150-doi` (`2` physics noise).
- **Zenodo newest (`sort=mostrecent`):** `"Kasteleyn" AND "Smith"` (`4/4` — `24705957`, `24705175`, `23432707` [metadata read], `22065601`), `"Carlitz" AND "Smith"` (`4/4`, 1 chimp false positive), `"plane partition" AND "Smith"` (`0`).
- **`#1194` GitHub API (`6/6`, `2.5s` spacing):** `"c:q-1" "Kasteleyn"` (`1` unrelated `trureturing-books#4409`), `"math/0108150" OR "10.37236/1645"` (`6` code noise), `"Kuperberg" "q=-1" "Smith"` (`3` unrelated), `atlas-lean "Kasteleyn" "Smith" OR "cokernel"` (`10` Kenyon coupling/dimer blueprint PRs), `trureturing "Kasteleyn" OR "0108150"` (`10` unrelated sphere-rotation/odd-cycle PRs), `repositories` (`0`).
- **Local / Aggregators / Web:** `novelty_grep.py` `0/203`; `isitsolved_watch.py` `0`; `Figshare` `[]`; `search_web 2/2` clean.

## 3. Disclosed Residuals (carry into `RESULTS.md`)

- `OA filter=cites:` daily `$0` cap `HTTP 429` (**flag `W3037073178` [`cit=24, 2026:7`] + opt. `W2266641490`/`W2888959817`/`W2223951392`/`W2593991939` in `watch/quota.txt`**). Note `HX 2612.03408v1` + `2611.00730v1` + `S2 2` + `ZN 3` already provide 7 concrete 2026 works, though OA's exact 7-edge list awaits daily-cap reset.
- Paywalled VoRs unread in full PDF (`j.jcta.2008.06.007`, `j.aam.2017.06.003`, `s10801-022-01186-3`, `j.ejc.2016.12.008`; Stanley `j.jcta.2016.06.013` cleared via `1602.00166.src`).
- `ZN 24705175`/`24705957` `.zip` source bundles and `ZN 23432707` PDF not separately extracted (PDFs of `24705175`/`24705957`/`22065601` scanned by `watch-2`; `23432707` description read).
- Generic GH tail (`"c:q-1" OR "q=-1" "Kuperberg"` `1,183`, top 5 inspected by `watch-2`).
