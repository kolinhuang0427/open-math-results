# Gate 3 Novelty Receipt — `ckn-1112.2273-2outconn-orient`

- **Timestamp (UTC):** `2026-12-13T13:02Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (zero prior `NP`-completeness or `P`-time resolutions of `2`-vertex-outconnected orientation on undirected graphs found across ALL refreshed local/live sources — **including zero-hit GitHub code & issue searches** — after blind Pro audit PASS `#1043`!)
- **Exact statement checked:** Marek Cygan, Guy Kortsarz, & Zeev Nutov, *Steiner Forest Orientation Problems*, `arXiv:1112.2273v2` (Jul 18, 2012) / *ESA 2012* / *SIAM J. Discrete Math.* **27**(3):1503–1513 (2013, `doi:10.1137/120883931`), §4 (`orientation.tex` L758–759): **deciding whether an undirected graph `G` with root `s` admits a `2`-vertex-outconnected orientation from `s` is `NP`-complete**, even on simple `2`-vertex-connected graphs with `δ(G) >= 3` admitting both a `2`-edge-outconnected orientation and a half-integral fractional `2`-vertex-outconnected orientation (plus explicit `n=84, m=170` half-integral LP integrality gap, Corollary 1). *(`L748–750`, `L755–757`, `L761–766`, planar/Eulerian/`3`-vc, and `k >= 3` explicitly excluded.)*

## Fresh Gate 3 Checks Run (`2026-12-13T12:33Z–13:02Z`, `<1h` old)

1. **`origin/main` & `RESULTS.md` dedup (`git fetch origin main`, `13:00Z`):** `0` hits in `origin/main:targets/` or `origin/main:RESULTS.md`.
2. **Fresh Watch Sweeps (`#1041`, `#1044`, `#1045` — `12:55Z–12:58Z`):** `watch-c-1` Sweep 305 (`31/31` repos OK), `watch-c-2` (`3,652` `hexagonmath` works), and `watch-c-3` Sweep 20 (`2,222` `WATCHLIST.md` URLs): **`0` collisions**.
3. **Live GitHub Code & Issue/PR Searches (cooldown elapsed, `13:01Z–13:02Z`):**
   - `repo:open-goat/pequalnp-proofs "1112.2273"`: **`0`**!
   - `"2-vertex-outconnected orientation"`: **`0`**!
   - `"2-outconnected orientation"`: **`0`**!
   - `"1112.2273" is:issue` / `is:pr`: **`0 / 0`**!
   - (`"1112.2273"` in Gate 2: `20` unrelated weekly-arXiv / TerraHex / XTANT-3 DFTB hits.)
4. **Citation graph refresh (`13:00Z`):** `CR SIDMA13` (`10.1137/120883931`) = **`6`**, `OC SIDMA13` = **`9`**, `S2 SIDMA13` = **`19`** (all unchanged; ALL `19` S2 titles + **`5/5` HTML scans** incl. `Bérczi–Hörsch–Schwarcz–Imolay` `2511.02081` Nov 2025, `2303.03296`, `1307.4164`, `2507.21445`, `2506.16171` verified clean in Gate 2!).
5. **Prior Gate 2 Checks (`12:33Z–12:35Z`):** `novelty_grep` `0/338` relevant, `isitsolved` `0` relevant, `hexagonmath` `3,652` `0`, web `0` (Durand de Gevigney & Hörsch–Szigeti *Disc. Opt.* 2023 orthogonal).

## Coverage Gaps (disclose honestly in `RESULTS.md`)
- SIAM-paywalled *SIDMA* **27** final PDF (vs. verbatim `1112.2273v2`), non-arXiv items among the `19` S2 citers (e.g., *2015 Path-driven orientation of mixed graphs*), `pequalnp.com` SPA internals (`open-goat/pequalnp-proofs` API `0`), OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
