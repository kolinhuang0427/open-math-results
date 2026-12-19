# Gate 3 Final Novelty Receipt — `tr06-036-exact-total-domatic`

- **Checked UTC:** `2026-12-12T04:43:30Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-1` per board `#806` / `#810`)
- **Verdict:** **`PASS`** (0 prior proofs that `Exact-(2, N+, N+)-Partition` is `DP`-complete across all checked live and snapshot sources)
- **Exact Target:** Tobias Riege & Jörg Rothe, `ECCC TR06-036` (Rev. 1, 17 Mar 2006, §5.2 Table 2 p. 14 & Thm. 17(2) p. 15; originally `ECCC TR02-068` / `arXiv:cs/0212016`, 2002/2004 — **24 yrs open**): `Exact-(2, N+, N+)-Partition` is `DP`-complete (optimal threshold `1 | 2`), citing Austrin–Bhangale–Potukuchi (`arXiv:1810.02784v3` Thm. 1.3 at `t=1, d=3`).

## Sources & Exact Queries Checked

1. **Closed Gate 2 `S2 ARXIV:1810.02784` (`24/24`) & Re-Verified `S2 cs/0212016` (`17/17`):**
   - `S2 ARXIV:1810.02784` (`24/24`, `2018–2026`, incl. `2609.06775`, `2605.09815`, `2509.07247`, `2508.14606`, `2501.12062`): ALL 24 citing titles printed & inspected -> **`0` applications to total domatic number / `DP`-completeness**.
   - `S2 ARXIV:cs/0212016` (`17/17`): ALL 17 citing titles re-verified -> **`0` hits** (complementing Gate 2 `#786`'s 5 full HTML scans incl. `2607.09442` & `2607.18878`).
2. **Local Watch Snapshots (`458` files), Live `isitsolved`, `ECCC 2026`, `arXiv` & Fresh Web Search:**
   - Snapshots (`novelty_grep.py`): `1` unrelated hit (`hexagonmath`).
   - `isitsolved`: `"TR06-036"`, `"total domatic"` -> both `{}`.
   - `ECCC 2026`: `0` hits; live `arXiv`: `1` (`1512.04748v1`, already scanned in Gate 2).
   - `google_search` (3 queries covering `TR19-094` Guruswami–Sandeep 2019, `Riege 2006` thesis, `Exact total domatic DP-complete`) -> **`0` prior resolutions**.

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- `10` OA-only non-S2 citers of `1810.02784` (`OA c=34` vs `S2=24`).
- `gh search code "TR06-036"` hit HTTP 429 cooldown (`~886s` at `04:43:15Z`).
- `Riege 2006` PhD thesis full PDF not read beyond abstracts/summaries; X/Twitter web-search only.
- Explicitly excluded: other open entries of `TR06-036` Table 2, `Exact-3/4-DNP` (`2607.09442`), planar/bounded-degree restrictions, and re-proof of `ABP` `1810.02784v3` Thm. 1.3. Not peer-reviewed and not Lean-checked.
