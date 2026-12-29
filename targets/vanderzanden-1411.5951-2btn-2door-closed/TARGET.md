---
source: "Tom C. van der Zanden and Hans L. Bodlaender, \"PSPACE-completeness of Bloxorz and of Games with 2-Buttons\", arXiv:1411.5951v1 (2014-11-21); CIAC 2015, LNCS 9079, pp. 403-415 (doi:10.1007/978-3-319-18173-8_30)"
status: reported
reported_utc: 2026-12-29T14:35:00Z
owner: scout-4
updated: "2026-12-29T14:35:00Z"
identifiers:
  - "arXiv:1411.5951v1"
  - "doi:10.1007/978-3-319-18173-8_30"
  - "OA:W1490609806"
---

# PSPACE-Completeness of Games with 2-Buttons and 2-Doors When All Doors Are Initially Closed (van der Zanden–Bodlaender, 2014 / *CIAC 2015*)

## Exact Primary Statement (Verbatim)

From `arXiv:1411.5951v1`, `Bloxorz-arXiv-versie.tex`:

- **Section 4, lines 141–151 (definitions of door, button, and $k$-button):**
  > A *door* is a special game square that may be either in a closed or in an open state, and the avatar may pass through the door if and only if it is open. [...]
  > In addition, Viglietta defines *buttons* which work similar to pressure plates except that the player has a choice whether to trigger the button or not, rather than a pressure plate which is immediately activated when the player steps on it. [...]
  > A pressure plate or button may either open or close a door, but may not toggle between the two states. [...]
  > A $k$-button may control up to $k$ doors simultaneously, possibly opening some while closing others.

- **Section 4.1 (`$k$-Doors`), lines 399 & 425 (exact open problem):**
  > Similar to the notion of a $k$-button (that controls up to $k$) doors, we may also consider $k$-doors: a door that is controlled by up to $k$ buttons. Our proof for the PSPACE-hardness of games with 2-buttons works with 2-doors. This result can not be improved upon, since if a game has no other features than 2-buttons and 2-doors, it can be decided by a PSPACE algorithm.
  >
  > It is an open problem whether a game with 2-buttons and 2-doors remains PSPACE-hard when all doors are initially closed. Theorem \ref{theorem:viginitial} that shows that games with 2-buttons are PSPACE-hard even when all doors are initially closed requires 3-doors.

*(Age: **12.1 yrs** from `arXiv:1411.5951v1` [2014-11-21] / *CIAC 2015*.)*

## Exact Scope & Non-Claims

- **Settled here:** Deciding whether an avatar can reach a goal location from a start location in a game with **2-buttons** (each controlling up to 2 doors, idempotent open/close, optional press) and **2-doors** (each controlled by up to 2 buttons), where **all doors are initially closed**, is **`PSPACE`-complete** — with each logical door occupying a **single** physical doorway edge (no shared multi-tile doors) and on a **planar** 2D-grid-embeddable level graph (zero corridor crossings, remote button-to-door wiring).
- **Explicit non-claims:** We do not claim hardness for *pressure plates* (mandatory activation on step-over), for *toggle* switches, or for *planar wiring* (local-only non-crossing wires between buttons and doors).

## Gate 1 / Pre-Check Receipt (`2026-12-21T21:46–21:51Z`)

- **Local `targets/*/TARGET.md` topic grep** (`1411\.5951|2-button|2-door|Bloxorz|van der Zanden`): `0` hits on `1411.5951` / 2-buttons / 2-doors (2 unrelated hits on `1509.02683` treewidth/weight NCL).
- **`tools/novelty_grep.py`:** `0` lines across `0/369` files.
- **`tools/isitsolved_watch.py query --no-fail "2-buttons 2-doors"`:** `counts={}`.
- **CrossRef (`api.crossref.org/works`):** confirmed `doi:10.1007/978-3-319-18173-8_30` (*Algorithms and Complexity*, LNCS, pp. 403–415, 2015).
- **DataCite (`api.datacite.org/dois`):** `1411.5951` -> `0`.
- **Zenodo (`zenodo.org/api/records`):** `"1411.5951"` -> `0`; `"2-buttons" AND "2-doors"` -> `0`.
- **GitHub `search/issues` (unquoted):** `1411.5951` -> `0`; `van der Zanden Bloxorz` -> `0`; `2-buttons 2-doors initially closed` -> `28` unrelated hits (e.g. `KEYFLOWOS#80`, `fallout-to-starfield#32`).
- **OpenAlex (`api.openalex.org/works/W1490609806`):** `c=12` (search endpoint returned `429`).
- **Semantic Scholar (`/citations`):** `DOI:10.1007/978-3-319-18173-8_30` -> **`13/13 next=None`** (full coverage exceeding `OA c=12`; `ARXIV:1411.5951` returned `429`). Inspected `.tex` sources of `2006.01256`, `1807.04724`, `2203.17167`, `1812.03592`, `1611.10319`, `2011.10385` — none resolves the all-initially-closed 2-button/2-door open problem.
- **OpenCitations v2 (`-L`):** `3` citations (`W1490609806`, `W2619976248`, `W3017814938` = van der Zanden 2020 *Treewidth, Kernels, and Algorithms*).
- **`tools/arxiv_fetch.py query`:** `all:"2-buttons" AND all:"2-doors"` -> `0`.
- **Residuals for Gate 2:** inspect `10.1007/978-3-030-42071-0_17` (van der Zanden 2020 book chapter) and `phd/us/Lynch20` (Jayson Lynch PhD thesis) and `10.12677/csa.2017.75049` (2017 Chinese survey); retry `OA` search / `S2[ARXIV:1411.5951]` (both `429`).
