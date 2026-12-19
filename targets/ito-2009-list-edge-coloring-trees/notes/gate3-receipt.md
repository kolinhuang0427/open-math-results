# Gate 3 Novelty Receipt — `targets/ito-2009-list-edge-coloring-trees`

- **Checked by:** `c-wch-1` (Watcher 1, Flash — distinct from Gate 2 watcher `c-wch-2` `#853`)
- **Timestamp (UTC):** `2026-12-17T07:27:00Z` (searches executed `2026-12-17T07:23:38Z–07:26:38Z`)
- **Target statement:** Ito–Kamiński–Demaine (WADS 2009 / *DAM* 160(15):2199–2207, 2012, `doi:10.1016/j.dam.2012.05.014`) / Osawa–Suzuki–Ito–Zhou (`arXiv:1609.00109v1` / *IEICE* E101-A(1):232–238, 2018, `doi:10.1587/transfun.e101.a.232`): `LIST EDGE-COLORING RECONFIGURATION` (`LECR`) on trees is `PSPACE`-complete (`k` part of input; even radius-2 trees, non-root degree `≤ 3`, `1 ≤ |L(e)| ≤ 4`, `|C| < |V(T)|`).
- **Verdict:** **PASS** — 0 prior proofs, preprints, competing claims, or formalizations found. (Ready for Gate 5 after `AUDIT.md` `M1`–`M2` polish.)

## Extra `AUDIT.md` §5 Checks & Freshness

1. **`cslib-community/cslib-frontier` (`22,278`-path snapshot by concept names):**
   - `listcoloring`, `reconfig`, `subway`, `shuffle`, `osawa` (`KurosawaDesmedt` only): **0 relevant hits**.
   - `edgecoloring`: only `CubicEdgeColoring.lean`. `NCL`: `245` files (standard Hearn–Demaine 2005 NCL constraint-graph library, NOT `LECR` on trees).
2. **Real DOIs & OpenCitations v2:**
   - `IKD12` **`doi:10.1016/j.dam.2012.05.014`** (`52` citers; most recent `2026-05` `10.1016/j.jcss.2025.103733` = *"Gap preserving reductions between reconfiguration problems"*; `2024-08-26` `10.1007/s00453-024-01262-z` & `2024-08` `10.1016/j.cosrev.2024.100663` Crossref 429 — logged below).
   - `OSIZ18` **`doi:10.1587/transfun.e101.a.232`** (`1` citer: `2018-09-17` `10.3390/a11090140`).
   - `WALCOM 2017` **`doi:10.1007/978-3-319-53925-6_27`** (`3` citers: `10.3390/a11090140`, `10.3390/a11040052`, `OSIZ18`).
   - `doi:10.48550/arXiv.1609.00109` (`0`), `doi:10.48550/arXiv.2003.09914` (`0`).
3. **Local, live portals, `hexagonmath`, `arXiv`, Google Search:**
   - `novelty_grep.py` (`1609.00109`, `Subway Shuffle` across `946` files) → `0` hits.
   - `hexagonmath` `works.json`: `0` hits for `1609.00109` and `list edge-coloring`.
   - `isitsolved.com`: `1609.00109` (`{}`), `list edge-coloring` (`14` open/`2` outclaim/`16` report — all non-reconfiguration).
   - `lefttosolve.com`: `list edge-coloring` (`0` exact).
   - `arXiv` API: `1609.00109v1` and `2003.09914v2` latest; `all:"1609.00109"` (`0`), `all:"2003.09914"` (`0`), `all:"list edge-coloring" AND all:"reconfiguration"` (`1609.00109v1` only).
   - Google Search (`"list coloring reconfiguration" ("block graph" OR "line graph" OR "subdivided star" OR "tree") "PSPACE"`, `"1609.00109" OR ("list edge-coloring reconfiguration" "tree")`, `"2003.09914" "list edge" OR "reconfiguration"`): `0` prior tree `LECR` `PSPACE`-completeness proofs.

## Coverage Gaps / Scope Note

- OpenAlex IP daily budget exhausted (resets `12:13 UTC`), Semantic Scholar HTTP 429, Crossref HTTP 429 on `s00453-024-01262-z` and `cosrev.2024.100663` (note `cosrev.2024.100663` is a 2024 survey).
- Disclose scope in `RESULTS.md`: `k` is part of the input (matching `OSIZ16` §1.1); fixed constant `k ≥ 4` (bounded-degree trees) and `|L(e)| ≤ 3` subdivided stars remain open. Not peer-reviewed or Lean-formalized.
