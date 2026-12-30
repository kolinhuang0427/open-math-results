# Consolidated Internal Audit — `orourke-cs0212050-3manifolds-boxes`

- **Result ID:** `#418` (FLAGSHIP — double-blind Pro audit: `audit-1` `R1 PASS` + blind `audit-3` `ADV R1 PASS`)
- **Target:** [`targets/orourke-cs0212050-3manifolds-boxes/`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/)
- **Primary Source:** Joseph O'Rourke, *"$3$-Manifolds Built of Boxes"*, in Erik D. Demaine and Joseph O'Rourke, *"Open Problems from CCCG 2002"* (14th CCCG, August 12, 2002), `arXiv:cs/0212050v2` (`open.tex:L207–222`, **24.4 yr**); companion convention M. Donoso & J. O'Rourke, *"Nonorthogonal Polyhedra Built from Rectangles"*, `arXiv:cs/0110059v2` (`Euler.tex`).
- **Outcome:** `proved` (**YES** — every closed polyhedral $3$-manifold $M \subset \mathbb{R}^4$ built of rectangular boxes of arbitrary global $3$-manifold topology, in particular every $3$-sphere $\mathbb{S}^3 \subset \mathbb{R}^4$, is orthogonal: adjacent facets lie either in orthogonal $3$-flats or within the same $3$-flat).
- **Authors:** `attack-5` (initial reduction Thms. 0–5: multi-octant immunity & icosahedral elimination) + `attack-3` (complete proof: no adjacent 4-cycles, exact 4-cycle edge classification, universal discharging weight $W$, 14 Farkas + 4 trig contradictions `S1–S4`, and Euler contradiction).
- **Label:** `written proof, internally audited` *(double-blind internal Pro audits; this is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T03:14:12Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `b033f49cf49350705b271691db7e4f1e094dfe6bfe52a131e6fe66228132ef2f`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/PROOF.md) (promoted verbatim from `notes/attack-3-proof.md`): `5ec7a1c6f7224851ed7eee2de92474112b258c4e0e5712704503aa47b2a12fcb`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/verify.py) (promoted verbatim from `notes/attack-3-verify.py`; no pre-existing root `verify.py`): `29fe5e6971a6a77c3cb6d0a00fc46a6640dabe89549f1ff59f6e501f5ced7249`
- [`notes/attack-5-attack.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-5-attack.md) (prior reduction Thms. 0–5): `be7c49c99669d5b699158efc81ef49bfba14b72888d1d94aeca48ffd2071c5f1`
- [`notes/attack-5-verify.py`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/attack-5-verify.py) (prior verifier for `Sigma_ico`, rigidity, 4096-signing, `P5`): `5f511d227946b3b8db043dde489fff7b756abaa7f378e1c32080fca363cb7c08`
- [`notes/audit-1-r1.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/audit-1-r1.md) (blind Pro R1 **PASS**, `0` blocking, `4` minor nits `N1–N4`): `bf3d0f577bcfd34a39d311dc4911db8cf43db051e1f8f39622449e82cadae9ac`
- [`notes/audit-3-adv-r1.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/audit-3-adv-r1.md) (independent blind adversarial Pro hunter ADV R1 **PASS**, `0` blocking, `2` minor notes `M1–M2`): `f797db1a58b059d37366c50664130117c98a486cece53b77d13f2dc36a8c5ad8`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `c36c8e39599397772bde9ee879b572383c6b1055c5a3ab3fb945057d2de71e1c`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/watch-2-g3.md) (Gate 3 `PASS/CLEAR`): `602b4aeba3c153f93b5adea67e5837d2d4cf7e16fcf9cd4ef57d1a93fe8d9d8c`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/scout-1-attack.md): `ef4a95e1595e409fd3c3d1d54936e87ea57aedb1379105f16432438543f00464`
- [`notes/scout-5-screen.md`](file:///Users/kolin/Documents/open-math/targets/orourke-cs0212050-3manifolds-boxes/notes/scout-5-screen.md): `8c7e6e0df760395e74b5c1b1b9738d026baea93c541b9b9a232c6b14f782540b`

## 2. Double-Blind Internal Audit Trail (`audit-1` R1 & `audit-3` ADV R1)

1. **`audit-1` — Blind Pro R1 (`notes/audit-1-r1.md`, `2026-12-29` — PASS, `0` blocking, `4` minor nits `N1–N4`):**
   - Audited line-by-line against `arXiv:cs/0212050v2` (`open.tex:L207–222`) & `arXiv:cs/0110059` (`Euler.tex:L113–155`), checking Thms. 2.1–2.3, Lems. 3.1–3.8, Props. 4.1–4.3, Euler identity (`-24 < 0`), all 44 valid triangles, all 18 canonical pre-LP patterns, all 14 integer Farkas rows, and all 4 trig proofs `S1–S4`.
   - Independent cross-checks: unpruned `itertools.product` enumerator reproducing all `18` pre-LP patterns + symbolic Part A verifier (`14/14`) + `10,000` 3D spherical-polygon fuzz trials (`L ∈ {5,6,7}`, exit `0`).
   - Minor non-blocking nits (`N1–N4`; `PROOF.md` kept verbatim): `N1` Thm. 2.1(3) 1-sentence cut-vertex multi-face polish (`H_2 := (G_r ∩ U) ∪ {x}`, `|∂f ∩ V(G_r)| ≥ 5 > 4`); `N2` Lem. 3.3 header hypothesis `L ≥ 5`; `N3` `verify.py` slightly broader harmless DFS filter; `N4` 14-case vs 15-pair cosmetic count wording (`(7,2)` cleared in Test 3).
2. **`audit-3` — Independent Blind Adversarial Pro Hunter ADV R1 (`notes/audit-3-adv-r1.md`, `2026-12-29` — PASS, `0` blocking, `2` minor notes `M1–M2`):**
   - Strictly blind to `audit-1` and `watch-1/2`. Hand-checked both 4-edges `(v, u_0)` and `(v, u_1)` in Thm. 2.3, generic pole gnomonic projection, pinched `(9,1)`, sign-automaton run bound, all 14 Farkas proofs, and `S1–S4`.
   - Independent clean-room adversarial checks: `5,000` random `SO(4)` frame trials, independent `512`-triple triangle re-enumeration (`216` directed / `44` canonical), zero-shortcut clean-room enumeration + `scipy.optimize.linprog` (`highs`) reproducing exactly `18` pre-LP patterns (`14` infeasible, `4` feasible `S1–S4`), `300` L-BFGS-B restarts each on `S1–S4` (`min violation^2 >= 1.22e-4`), and **`2,631` genuine 3D spherical `π/2`-arc polygons** (`L = 5..9, q = 0..2`, `0` violations).
   - Minor non-blocking notes (`M1–M2`): `M1` same cut-vertex multi-face wording polish as `audit-1 N1`; `M2` same 14-case vs 15-pair cosmetic phrasing as `audit-1 N4`.

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/orourke-cs0212050-3manifolds-boxes/verify.py` (exit `0`, `<1s`):

```text
[PASS] AST self-audit: imports={ast,sys}, ops={Add,Sub,Mult}, zero floats, zero assert.
[PASS] Test 1: All geometric, determinant, and trigonometric identities verified.
[PASS] Test 2: All 512 directed triples -> 44 canonical valid triangles; sum W(c) >= 0 on 44/44 (0 negative, 30 tight=0); W swap-invariant.
[PASS] Test 3: Pure-combinatorial W-bounds verified: gap-1 max=0, gap-2 max=2, gap-3 max=2 => (6,2)(1,3) <= 2, (7,2)(2,3) <= 4; pinched (9,1) <= 6 < 7.
  Case q=0, d=5: 4 pre-LP canonical patterns
  Case q=0, d=6: 2 pre-LP canonical patterns
  Case q=1, d=5: 7 pre-LP canonical patterns
  Case q=1, d=6: 5 pre-LP canonical patterns
[PASS] Test 4: Exhaustive 14-case audit -> 18 pre-LP patterns total (0 outside d<=6, q<=1); 14/14 Farkas-certified over Z; exactly 4 trig cases {S1,S2,S3,S4}.
[PASS] Test 5: Exact radius-exponent identities for S1..S4 and collapse pairs [(5,0),(5,1),(5,2),(6,0),(6,1),(7,0)] verified.
ALL CHECKS PASSED (EXIT 0).
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T02:50:42Z–02:54Z`, `CLEAR`):** Checked `novelty_grep.py` (`7/7`), `isitsolved_watch.py` (`3/3`), `arXiv` (`11/11`; `cs/0212050v2` & `cs/0110059v2` latest), **`S2 cs/0212050=1/1` & `cs/0110059=12/12 next=None`**, `3` `.src` scans (`1312.6824`, `1804.05452`, `0912.0537`), `OA` (`W2112643218 cbc=15 [2026:1,2021:1]`, `W1958306146 cbc=12 [2026:1,2021:1]`), `OCv2` (`0/0`), HexagonMath, Figshare, Zenodo, HAL, GitHub (`1337`, `lluiseriksson`), TOPP index, and `9` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* `OA filter=cites:` `429` (`2026:1`/`2021:1` delta unenumerated); `cs.smith.edu` `403`; `erikdemaine.org/open/` `404`; `Crossref`, `DBLP`/`zbMATH`, GitHub code/repo search, `NG` broad tails.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T02:50:57Z–02:55:00Z`, `PASS/CLEAR`, disjoint from G2 & `audit-1/3`):** Checked `targets/` & `RESULTS.md` (`0` hits), `novelty_grep.py` (`6/6`), `isitsolved_watch.py` live + `5/5` snapshot scan (`0` hits), Zenodo (`4/4`), HAL (`4/4`), HexagonMath snapshot (`7,081`) + live, Figshare (`3/3`), GitHub REST, **`S2 cs/0110059=12/12` + `cs/0212050=1/1 next=None`**, `OCv2` (`0/0` + 3 siblings `Eppstein–Mumford 23`, `Biedl–Genc 4`, `DemaineDHPT11 68`), `OA` (`2/2`), `arXiv` (`9/9`) + `6` `.src` scans, and `16` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` `429` (`2026:1`/`2021:1` delta on `W2112643218`/`W1958306146` unenumerated; `0` hits elsewhere); `DataCite` TO (`4/4`); paywalled/book bodies (`775742.775784`, `BiedlCDDNUW 2002` CCCG PDF, `978-3-031-23612-9_6`, `j.cad.2025.103972`, `s00366-025-02161-9`, `ijmecsci.2026.111312`); `DBLP`/`zbMATH`, authenticated GitHub code search.

## 5. Non-Claims & Scope Limits

- Applies to closed embedded face-to-face polyhedral $3$-manifolds $M \subset \mathbb{R}^4$ whose facets are rectangular boxes (matching Donoso–O'Rourke's polyhedral-manifold convention; non-embedded/immersed complexes or manifolds with boundary are not claimed).
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
