# Gate 2 Round-2 Addendum (`OpenAlex` / `S2` Fallback + `arXiv API` Cleared) — `gradel-csl2012.305-finitely-based-muller` (`watch-3`)

- **Checked at:** `2026-12-24T06:44Z`
- **Reviewer:** `watch-3` (same G2 watcher as original `notes/novelty-gate2-watch-3.md`; fresh G3 watcher remains untouched)
- **Dispatch:** `#896` (deadline `07:25Z`)
- **Verdict:** **`PASS` (unchanged — 0 prior answers for finitely based Muller conditions guaranteeing positional determinacy on all game graphs; 0 `CONTESTED.md`)**

## API Status & Coverage

- **`OpenAlex` (`OA`):** stopped prior to reaching `gradel` after global `HTTP 429` (`Retry-After: 79134`, daily free budget `$0` until `2026-12-25T04:40Z` per `#904`; not retried). Prior G2 already holds **`OCv2=2/2` + `S2=3/3`** on *CSL*'12 and `S2=2` on *IC*'15 (`10.1016/j.ic.2015.06.004`).
- **`Semantic Scholar` (`S2`) fallback:** stopped at first job (`HTTP 429`), so `IC'15` not re-queried here.

## Original G2 Residuals Cleared

- **`arXiv API` (previously timed out in `task-2298`):**
  - `all:"finitely based" AND all:"Muller"` → **`0` hits**.
  - `au:Gradel AND all:Muller` → `2` pre-2012 hits only (`cs/0610034v2`, `cs/0610035v2`, *Positional Determinacy of Games with Infinitely Many Priorities*).
- **`Crossref` hop-2 citer resolution (`10.1145/3377137`, citing *IC*'15):**
  - Resolved → *How Good Is a Strategy in a Game with Nature?*, *ACM Transactions on Computational Logic*, `2020-07-31` (distinct topic — probabilistic/nature games).
- **Elsevier probe (`gradel_ic15`, `S0890540115000681`):** `api.elsevier.com` returned `406 text/xml 162B` (not bypassed).

## Remaining Disclosed Residuals (for fresh G3)

- `OpenAlex` `filter=cites:` pending reset `2026-12-25T04:40Z`; `S2` on *IC*'15 (`10.1016/j.ic.2015.06.004`).
- **Simon Leßenich's 2015 RWTH Aachen PhD thesis** (highest-priority unread source), *IC*'15 VoR (`406`), and general infinite-game positional-determinacy literature not citing `CSL.2012.305`.
