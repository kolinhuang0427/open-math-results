# Gate 3 Novelty Receipt — `flm-cs0310034-min-stab-triang`

- **Timestamp (UTC):** `2026-12-13T12:00Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness proofs for Minimum General Crossing Number Triangulation `Cr-Delta(P)` found across all refreshed local/live sources after blind Pro v2 re-audit PASS `#966`!)
- **Exact statement checked:** Sándor P. Fekete, Marco E. Lübbecke, & Henk Meijer, *Minimizing the Stabbing Number of Matchings, Trees, and Triangulations*, `arXiv:cs/0310034v3` (Sep 2008) / *SODA 2004* / *Discrete Comput. Geom.* **40**(4):595–621 (2008, `doi:10.1007/s00454-008-9114-6`), §6 p. 23 (`revise.21.08.2008.tex` L1908–1917) & `TOPP Problem 20` (`https://topp.openproblem.net/p20`): **deciding `Cr-Delta(P) <= K*` for planar integer point sets `P subset Z^2` (over ALL lines in `R^2`) is strongly `NP`-complete**. *(Edge-stabbing number `St-Delta(P)`, general-position point sets, and constant-factor approximations explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T11:58Z–12:00Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `11:58Z`):** `0` relevant hits (`RESULTS.md:10471` is `CRA` `1105.0791`).
2. **Live `TOPP Problem 20` page (`https://topp.openproblem.net/p20`, `11:58Z`):** Verbatim confirms *"The complexity of minimizing the stabbing number or crossing number in a triangulation remains open."*
3. **Citation graph refresh (`11:58Z`):** `CR DCG08` = **`9`**, `OC DCG08` = **`9`**, `S2 DCG08` = **`39`** (all unchanged; top 25 post-2008 titles + all post-2014 titles inspected in Gate 1/2).
4. **GitHub Code & Issue Search (cooldown elapsed, `11:58Z–11:59Z`):**
   - `"minimum crossing number triangulation"`: **`0`**!
   - `"0310034" triangulation`: `95` (`edemaine/topp:topp.bib`, weekly arXiv, OCCT `shell1.brep`, CSVs — no proof).
   - `repo:open-goat/pequalnp-proofs "0310034"`: `15` — sampled `lean/PEqualNP/Outside/L_meta_11111.lean` and confirmed pure hex-string table noise (`0x0020300203...0310034...`).
   - **Sweep 300 issue/PR numeric hits inspected (`#919` follow-up):** `2` issues (`MaayanLab/blitzgsea#45`, `ZeroK-RTS/CrashReports#35634`) and `22` PRs (top 5: Chromium mirrors & `AyronK/arpg-timeline#197`) — 100% unrelated noise!
5. **Prior Gate 2 & Watch Checks (`11:21Z–11:31Z`; `11:55Z` sweeps in progress):** `hexagonmath` `3,640` `0` relevant, `isitsolved` `0`, `novelty_grep` `0` relevant, `#923/#924/#929` sweeps `0` collisions.

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- Only 1 of 15 `open-goat/pequalnp-proofs` `L_meta_*.lean` files (`L_meta_11111.lean`) and top 5 of 22 `"0310034"` PRs / 95 code hits were inspected (all sampled entries are pure hex/hash/bib noise).
- Paywalled *DCG* 2008 final PDF (vs. verbatim `cs/0310034v3`), non-arXiv items among the `39` S2 citers (e.g., *Computing Triangulations with Minimum Stabbing Number* 2017, *2014* thesis), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
