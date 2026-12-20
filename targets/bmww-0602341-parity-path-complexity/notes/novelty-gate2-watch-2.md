# Gate 2 Novelty Audit (`watch-2`): `bmww-0602341-parity-path-complexity`

- **Date (UTC):** `2026-12-20T09:34Z`
- **Target:** David P. Bunde, Kevin Milans, Douglas B. West, and Hehui Wu, *"Parity Edge-Coloring of Graphs"*, `arXiv:math/0602341v1` (`2006-02-15`, verified sole/latest version via live `abs --no-cache`; related *Combinatorica* **28** (2008):625–632, `doi:10.1007/s00493-008-2364-3`), Section 7 Question 7.8 (`"What is the complexity of testing for a parity path in an edge-coloring?"`). **Age: 20.8 yrs.**
- **Verdict:** **`PASS`** (Gate 2 clear; zero prior complexity resolutions of Question 7.8 / recognizing parity edge-colorings found — distinct from NP-hardness of computing $p(G) \le k$ / hypercube embeddability of trees, Wagner–Corneil 1990).

## Checks Executed (incl. Gate 1 Residuals)

1. **Citation Graphs (`S2`, `OC v2`, `CR`, `OA` single-work):**
   - **`S2 DOI:10.1016/j.ejc.2026.104343` (`BNW26` / `2411.11124`):** `200`, **`0/0 next=None`** (`OC 0`, `CR 0`, `OA W7125976044 cited=0, retr=False`). `S2 ARXIV:2411.11124` `429` (covered via published DOI!).
   - **`2411.11124.src` (`sp...`, plain gzip `.tex`, 21,246 B compressed):** **`0` hits** on `complexit`, `\bnp-`, `conp`, `co-np`, `polynom`, `recog`, `7.8`, `testing`.
   - **`S2 DOI:10.1007/s00493-008-2364-3` (`BMWW08`):** `200`, **`16/16 next=None`** (`OC 7/7`, `CR is-ref=7, upd=None`, `OA W2022762479 cited=15, retr=False, 2026:1` [= `BNW26`]).
   - **`S2 DOI:10.1007/s10878-011-9398-y` (`Hsu–Chang 2012`):** `200`, **`0/0 next=None`** (`OC 1` [= `BNW26`], `CR 1 upd=None`, `OA W2084182857 cited=3, retr=False, 2026:1`).
   - **`S2 ARXIV:math/0602341`:** `200`, **`5/5 next=None`** (all 2006–2012).
   - **Verbatim check (`math/0602341.src`):** confirmed `Theorem \ref{checspec}` (recognizing *strong* parity edge-colorings in P) precedes Q7.8.

2. **GitHub Search (`#1194`, `8/8` `200 OK`):**
   - `'"parity edge-coloring"'` (`36`, all keyword-filtered titles inspected — unrelated: Erdős–Nešetřil, Berge–Fulkerson, total coloring, interval edge-coloring, disk face parity), `'"parity edge coloring"'` (`36`, same set), `'"s00493-008-2364-3"'` (`0`), `'"every color" "even number of times" "path"'` (`15/15` titles read — unrelated), `'"parity path" "edge-coloring" OR "edge coloring"'` (`306k` software "parity path" noise), `'"zero-sum path" "Z_2" OR "even number of times"'` (`2,036` noise), `trureturing` (`212`, top-7 unrelated).

3. **Live arXiv `--no-cache` (`5/5` `rc=0` + `abs math/0602341v1`):**
   - `abs math/0602341 --no-cache`: `v1` (`Wed, 15 Feb 2006 20:39:39 UTC`) is sole/latest.
   - `all:"parity path" AND (NP-complete|NP-hard|coNP|complexity)`: `0`.
   - `all:"zero-sum path" AND (Z_2|binary|parity)`: `0`.
   - `all:"every color" AND all:"even" AND all:"path" AND all:"NP-complete"`: `2` (`2610.40575v1`, `2609.25128v4` — unrelated).
   - `au:Milans AND all:"parity"`: `1` (`math/0602341v1` only).
   - `all:"edge-coloring" AND all:"even number of times" AND all:"path"`: `1` (`math/0602341v1` only).

4. **Local Snapshots & Trackers:**
   - `tools/novelty_grep.py` (`0602341`, `s00493-008-2364-3`, `parity edge-coloring`, `parity path`, `2411.11124`): `0` lines across `0/182` files.
   - `lluiseriksson` (`0`), `openai_math` PR #10 (`0`), `Figshare` (`3/3` `0`), `HexagonMath` (`4/4` `0`).
   - `Zenodo` (tight quoted): `0` on `"0602341"`, `"parity edge-coloring"`, `"s00493-008-2364-3"`; `"parity path" "edge-coloring"` (`123`, top-8 inspected: NAC-coloring, total coloring, Petersen coloring, unrelated).
   - `isitsolved`: `0602341`/`Milans`/`Hsu Chang parity` `0`; `parity edge-coloring` (`4`) & `parity path` (`50`) keyword-filtered `0` matches.
   - `search_web` (`6` queries): checked Milans 2010 thesis, Hsu–Chang 2012, `every color appears an even number of times`, `parity path` + `NP-complete`/`coNP`, `BMWW` *Combinatorica*. Zero resolutions of Q7.8 found.

## Disclosed Residual Scope (for Gate 3)
- `ideals.illinois.edu` returned `HTTP 403` on Milans' 2010 PhD thesis PDF (not bypassed; metadata/web checked).
- Paywalled Springer VoRs unread: Hsu–Chang 2012 (`10.1007/s10878-011-9398-y`, no OA abstract), *Combinatorica* **28** (`10.1007/s00493-008-2364-3`).
- `OA filter=cites:` not retried (daily `$0` cap); noisy tails of generic GH/Zenodo `"parity path"` queries.
