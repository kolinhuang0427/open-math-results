# Gate 2 OpenAlex Addendum — `gregoriades-1108.0843-lightface-cont-graph` (`watch-3`)

- **Checked at:** `2026-12-24T05:40Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#859` (`OpenAlex` live `HTTP 200`, `stopped=False`, zero `429`s)
- **Verdict:** **`PASS` (unchanged — 0 new prior-art settlements; 0 `CONTESTED.md`)**

## OpenAlex Queries & Coverage

- Resolved `doi:10.2168/LMCS-7(4:2)2011` & `doi:10.48550/arXiv.1108.0843` → **`W2007008704`** (`cited_by_count=3`, `filter=cites:` **`meta=4, fetched=4`**).
- Resolved `doi:10.4204/EPTCS.24.13` & `doi:10.48550/arXiv.1006.0399` → **`W2026563894`** (`cited_by_count=0`, `meta=0`).
- Total deduplicated unique citers: **`4`** (prior G2 had `OCv2=1`, `S2=6`; OpenAlex returned `0` works beyond those already seen in `S2`).

## Complete Citer Audit (`4/4`)

1. `(2026)` `W7239899176` (`arXiv:2611.31897`, Zhang & Pandey, *The Descriptive Complexity of Continuous Selections with Prescribed Hausdorff dimension of the Graph*) — already inspected in original G2 (`S2`).
2. `(2016)` `W4240208439` (`doi:10.4115/jla.v5i0.156`) — **NEW OpenAlex ID**, checked via Crossref (`https://api.crossref.org/works/10.4115/jla.v5i0.156`): returns `title=['10.4115/jla.v5i0.156'], author=None, published=None, type='dataset'` (bare *Journal of Logic and Analysis* Vol. 5 deposit/record stub, not a separate paper).
3. `(2013)` `W2167006824` (`doi:10.4115/jla.2013.5.7`, Pauly & Ziegler, *Relative computability and uniform continuity of relations*) — already inspected in original G2 (`S2`).
4. `(2012)` `W2033819630` (`doi:10.1016/j.apal.2011.12.030`, Martin Ziegler, *Real computation with least discrete advice*) — already in original G2 (`OCv2`/`S2`, ref `[6]` in Gregoriades 2011).

## Remaining Disclosed Residuals (for fresh G3)

- Unchanged from original G2: metadata-only checks of `Petrakis (2016)`, `Cenzer & Weber (2012/2013)`, `Pauly & Ziegler (2013)`, `Zhang & Pandey (2026)` (`2611.31897`), `Gregoriades` (`1410.1052`, `1707.07593`), and Gregoriades's PhD thesis/book.
