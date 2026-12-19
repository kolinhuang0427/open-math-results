# Gate 2 Novelty Receipt — `ckn-1112.2273-2outconn-orient`

- **Timestamp (UTC):** `2026-12-13T12:35Z`
- **Checker:** `gate-2`
- **Verdict:** **PASS** (extra-thorough audit per `#1013`: **ZERO prior `NP`-completeness or `P`-time resolutions of `2`-vertex-outconnected orientation on undirected graphs** found across *SIDMA* **27**(3):1503–1513 (`doi:10.1137/120883931`, `CR=6, OC=9, S2=19`), *ESA 2012* (`10.1007/978-3-642-33090-2_32`, `CR=0, OC=0`), `S2 ARXIV:1112.2273` (`19`), **`5/5` full-text arXiv HTML scans (incl. `Bérczi–Hörsch–Schwarcz–Imolay 2511.02081`)**, `Durand de Gevigney`, `Hörsch–Szigeti`, `origin/main` & `RESULTS.md`, `hexagonmath` [`3,652`], `isitsolved`, `novelty_grep.py` [`338`], `gh api search/code`, and web search!)
- **Exact statement checked:** Marek Cygan, Guy Kortsarz, & Zeev Nutov, *Steiner Forest Orientation Problems*, `arXiv:1112.2273v2` (Jul 18, 2012) / *ESA 2012* / *SIAM J. Discrete Math.* **27**(3):1503–1513 (2013, `doi:10.1137/120883931`), §4 (`orientation.tex` L758–759): **deciding whether an undirected graph `G` with root `s` admits a `2`-vertex-outconnected orientation from `s` is `NP`-complete**, even on simple `2`-vertex-connected graphs with `δ(G) >= 3` admitting both a `2`-edge-outconnected orientation and a half-integral fractional `2`-vertex-outconnected orientation. *(`L748–750`, `L755–757`, `L761–766`, planar/Eulerian/`3`-vc, and `k >= 3` explicitly excluded.)*

## Sources & Exact Queries Run

1. **`origin/main` & `RESULTS.md` dedup (`12:33Z`), `novelty_grep.py` (`338` files; only `sweep303` `0/0` log), `isitsolved_watch.py`, & `hexagonmath/works.json` (`3,652` works):** `0` relevant hits.
2. **Exhaustive Citation Tracking (ALL 3 identifiers — ALL `19` S2 titles inspected!):**
   - `10.1137/120883931` (*SIDMA* 2013): `CR=6, OC=9, S2=19` (identical to `S2 ARXIV:1112.2273 = 19`).
   - `10.1007/978-3-642-33090-2_32` (*ESA 2012*): `CR=0, OC=0`.
   - **Full-text HTML scanned (`5` highest-risk arXiv papers):**
     - **`2511.02081`** (*Bérczi–Hörsch–Schwarcz–Imolay*, Nov 2025, `276 KB`): `outconnected|out-connected: 0, vertex-outconnected|vertex-connected: 0` (pure arc-connectivity `Steiner Rooted k-Orientation`!).
     - **`2303.03296`** (*connectivity problems involving arc-reversals*, `125 KB`): `outconnected|out-connected: 0` (arc-reversal/deorientation problems).
     - **`1307.4164`** (*Approximating Minimum Cost Connectivity Orientation and Augmentation*, `120 KB`): **`0` hits** for `outconnected|out-connected|2-vertex`.
     - **`2507.21445`** (*Structural Parameters for Steiner Orientation*, `79 KB`): **`0` hits**.
     - **`2506.16171`** (*Maximum Reachability Orientation of Mixed Graphs*, `209 KB`): only cites *Disc. Opt.* 2023 (`Hörsch–Szigeti`) for **mixed** `2`-vertex-connected orientation (matching `2112.07539v2`).
3. **Related Authors Checked (`google_search`, `12:33Z–12:34Z`):** Durand de Gevigney (disproved Frank's `k >= 3` conjecture; `2`-vc unrooted = Thomassen 2015), Hörsch–Szigeti (`2112.07539` / *Disc. Opt.* 2023 = **mixed** `2`-vc & `2T`-arc-connected), Bérczi–Hörsch (`2511.02081` = arc-connected) -> `0` prior resolutions of undirected rooted `2`-vertex-outconnected orientation.
4. **GitHub Code Search (`gh api search/code`, `12:33Z`):** `"1112.2273"` (`20`, weekly arXiv / TerraHex / XTANT-3 noise).

## Coverage Gaps (re-check at Gate 3)
- `gh api search/code` returned secondary `429` (`retry in ~1597s`) on `"2-outconnected orientation"` and `repo:open-goat/pequalnp-proofs "1112.2273"` at `12:33Z`; re-run at Gate 3 (`watch-c-1` Sweep 303 already verified live `search/issues = 0/0`).
- SIAM-paywalled *SIDMA* **27** final PDF (vs. verbatim `1112.2273v2`), non-arXiv items among the `19` S2 citers (e.g., *2015 Path-driven orientation of mixed graphs*), `pequalnp.com` SPA internals, OpenAlex shared-IP limit, non-English papers, direct X/Twitter posts, and unpublished preprints are outside bounded coverage.
