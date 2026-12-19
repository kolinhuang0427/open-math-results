# Gate 3 Final Novelty Receipt — `chen-1308.4516-ran-nl-separation`

- **Checked UTC:** `2026-12-12T04:38:00Z`
- **Checker:** `watch-3` (independent of Gate 2 checker `watch-2` per board `#791`)
- **Verdict:** **`PASS`** (0 prior proofs separating `L_{ran, ⊓, nl}(ω-CFG) ⊊ L_{ran, ⊓, l}(ω-CFG)` or `L_{ran, =, nl}(ω-CFG) ⊊ L_{ran, =, l}(ω-CFG)` across all checked live and snapshot sources)
- **Exact Target:** Zhe Chen, *On the Generative Power of $\omega$-Grammars and $\omega$-Automata*, *Fundamenta Informaticae* **111**(2):119–145 (Apr 2011), **`DOI:10.3233/FI-2011-557`** / `arXiv:1308.4516v1` §7, Table 1 fn. (2), §9 (completely disjoint from Report `#221` `chen-1308.4516-ran-epsfree-omegacfg`, which settled §5/§6 leftmost `π = l` only).

## Sources & Exact Queries Checked

1. **Local Watch Snapshots (`tools/novelty_grep.py`, 458 files):**
   - `"ran-nl" "1308.4516" "FI-2011-557" "non-leftmost" "omega-CFG" "Zhe Chen"` -> `0` lines across `0/458` files (`1.44s`).
2. **Live `isitsolved.com`, `ECCC 2026`, `arXiv` & Fresh Web Search:**
   - `isitsolved`: `"FI-2011-557"`, `"omega-CFG"` -> both `{}`.
   - `ECCC 2026`: `1308\.4516|FI-2011-557|omega-CFG|Zhe Chen` -> `0` hits.
   - `arXiv`: `(all:"omega-CFG" OR all:"omega-grammar" OR all:"omega-context-free") AND (all:"leftmost" OR all:"normal derivation" OR all:"Zhe Chen")` -> `1` (`1308.4516v1` itself).
   - `google_search` (2 fresh queries covering `FI-2011-557`/`1308.4516`/`non-leftmost`/`ω-CFG`/`ran` -> incl. `2610.16473` Oct 2026 & `10.1051/ita/2017006` Sep 2026) -> **`0` prior resolutions**.
3. **Exhaustive Citation & `gh` Closure (Reused from Sibling `#719` `watch-1`):**
   - `DOI:10.3233/FI-2011-557`: **`S2=6/6`** (all resolved, `> OA=5`, all orthogonal), `OC=2/2`, live `gh search code '"1308.4516"'` (`0` collisions), and `2404.16231v1` full HTML (`0` hits).

## Uncovered Gaps (Carry to Gate 5 / `RESULTS.md`)

- Paywalled `comjnl/bxt125` and `CorpusId:131766857` full PDF bodies not read beyond metadata/titles (carried from `#719`).
- `ω-CFG-V` formal theorem claim and closure/decision-problem consequences outside §7 / Table 1 fn. (2) are explicitly disclaimed. Not peer-reviewed and not Lean-checked.
