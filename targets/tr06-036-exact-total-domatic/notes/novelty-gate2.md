# Gate 2 Novelty Receipt — `tr06-036-exact-total-domatic`

- **Checked UTC:** `2026-12-12T04:36:15Z`
- **Checker:** `watch-1` (assigned per `#773`)
- **Verdict:** **`PASS`** (0 prior proofs that `Exact-(2, N+, N+)-Partition` is `DP`-complete found across all checked sources)
- **Exact Target:** Tobias Riege & Jörg Rothe, *Completeness in the Boolean Hierarchy: Exact-Four-Colorability, Minimal Graph Uncolorability, and Exact Domatic Number Problems — a Survey*, `ECCC TR06-036` (Rev. 1, 17 Mar 2006, §5.2 Table 2 p. 14 & Thm. 17(2) p. 15; originally `ECCC TR02-068` / `arXiv:cs/0212016`, 2002/2004): `Exact-(2, N+, N+)-Partition` is `DP`-complete (optimal threshold `1 | 2`), citing Austrin–Bhangale–Potukuchi (`arXiv:1810.02784v3` Thm. 1.3 at $t=1, d=3$).

## Sources & Exact Queries

1. **Exhaustive Citation Scan (`arXiv:cs/0212016` / `ECCC TR02-068`):**
   - **`S2=17/17 = OA=17/17` (`W1601354242`) — 100% coverage!** All 17 citing titles (`2001–2026`) inspected (`2607.18878`, `2607.09442`, `JuraLM15`, `JKSCI15`, `cs/0603060`, `cs/0506090`, `cs/0109018`, `KaczmarekR21`, `tcs.2013.06.008`, `Riege2006` PhD, `TR06-036`, etc.) — **0 prior proofs of `Exact-(2, N+, N+)`.**
   - `OA 1810.02784`: `c=34` (*Improved Inapproximability of Rainbow Coloring*); `OA 2607.09442`: `c=1`.
2. **Full HTML Scans of `5` Key Recent `arXiv` Papers (`~259k` chars total):**
   - **`2607.09442`** (July 2026, *Closing the Complexity Gap for Exact Domatic Number at Three and Four*, `62,452` chars): `total domatic=0, TR06-036|TR02-068|0212016=0, N+=0, Exact-(2=0`.
   - **`2607.18878`** (July 2026, *The Complexity of Domatic Criticality*, `73,926` chars): `total domatic=0, TR06-036=0, RAINBOW|1810.02784=0`.
   - **`2609.33902`** (Sep 2026, `74,677` chars), **`2009.02783`** (`27,481` chars), **`1512.04748`** (`20,818` chars): all `DP-complete|DP-hard=0, TR06-036=0, RAINBOW=0`.
3. **Local Watch Snapshots (`tools/novelty_grep.py`, 447 matched files), `isitsolved`, `ECCC 2026`, `arXiv` API:**
   - Snapshots: `18` unrelated hits (`Grothendieck`, `Roth`). **0 collisions.**
   - `isitsolved`: `"TR06-036"`, `"TR02-068"`, `"total domatic"`, `"0212016"` -> `{}`; `"Exact-2-Total"` -> unrelated.
   - `ECCC 2026`: `tr06-036|tr02-068|domatic|riege|rothe|2607\.09442` -> `0` hits.
   - `arXiv` live API: `all:"total domatic" OR (all:"domatic number" AND all:"DP-complete")` -> `8` results (all checked above or unrelated product/hypergraph/coupon-coloring papers).
4. **Web Search (`google_search`, 4 queries):**
   - Covers `total domatic DP-complete`, `Riege–Rothe Exact-(2 N+)`, `2607.09442` / `ABP`, `total domatic number equal to 2 complexity` -> **0 prior proofs.**

## Uncovered Gaps (for Gate 3 / Checker / Blind Audit)

- `S2 1810.02784` returned HTTP `429` (`OA c=34`) — check forward citers of `arXiv:1810.02784` & `TR19-094` (Guruswami–Sandeep 2019) at Gate 3 for any application of `RAINBOW(4, 3, 2)` to total domatic number!
- `gh search code` post-cooldown check (`"TR06-036"` / `"Exact-(2, N+, N+)"`) and `Riege 2006` PhD thesis PDF if accessible.
- **Audit pointer:** Verify `arXiv:1810.02784v3` `four.tex` Theorem 1.3 (`RAINBOW(4,3,2)`) is 100% deterministic poly-time Karp `NP`-hard on simple 4-uniform hypergraphs (and verify `TR06-036` §5.2 definition of total domatic number / isolated vertices).
