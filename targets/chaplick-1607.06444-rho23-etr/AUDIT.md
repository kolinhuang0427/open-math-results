# Consolidated Internal Audit — `chaplick-1607.06444-rho23-etr`

- **Result ID:** `#417` (FLAGSHIP — double-blind Pro audit: `audit-3` `R1 → R2 → R3 PASS` + blind `audit-2` `ADV R1 PASS`)
- **Target:** [`targets/chaplick-1607.06444-rho23-etr/`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/)
- **Primary Source:** S. Chaplick, K. Fleszar, F. Lipp, A. Ravsky, O. Verbitsky, and A. Wolff, *"The Complexity of Drawing Graphs on Few Lines and Few Planes"*, `arXiv:1607.06444v4` (`2016-07-21` / `v4` `2024-03-01`; *WADS 2017*, `doi:10.1007/978-3-319-62127-2_23`; *JGAA* **27**(6):459–488, 2023, `doi:10.7155/jgaa.00630`), Section `\ref{s:open}` (`arxiv-complexity.tex:L2557–2561`).
- **Outcome:** `proved` (**YES — deciding $\rho^2_3(G) \le k$ is $\exists\mathbb{R}$-complete**, via a polynomial-time many-one reduction from `STRICT-INEQ`, with membership in $\exists\mathbb{R}$ from `lem:inER` of Chaplick et al.).
- **Label:** `written proof, internally audited` *(double-blind internal Pro audits; this is not external peer review and not formalized in Lean 4.)*
- **Date (UTC):** `2026-12-30T02:29:03Z`

## 1. Audited Artifact SHA-256 Inventory

- Pre-publish screened `TARGET.md` (before publish status update): `9a6163f0f9ac5496d3fd4b227d41445deb8bb45b3f03e36510b8ea7fd12a2201`
- [`PROOF.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/PROOF.md) (promoted verbatim from `notes/attack-1-proof.md`, R3): `604c1ccfa35d61033e4ec2e2aaf08cbdddf80caf394143c1a4dcf6258ccc490d`
- [`verify.py`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/verify.py) (promoted verbatim from `notes/attack-1-verify.py`, R3; no pre-existing root `verify.py`): `6edc4612edf9ab23bcc8e942e70e70aedae544abdaa4199541239f11f73139f0`
- [`notes/audit-3-r1.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/audit-3-r1.md) (blind Pro R1 FAIL: `B1–B4`, `CE1–CE3`, `M1–M5`): `c0cc16c04cace7887beefd2b71bde17f729fafb37a4daa3bc5e91994c3a24311`
- [`notes/audit-3-r2.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/audit-3-r2.md) (R2 FAIL: R1 closed; surgical `R2-B1`/`CE4`, `R2-M1..M3`): `7a6339c312952d3e659a2af3d9d108084589fddadbc2afaa7bca20aac2b3d52c`
- [`notes/audit-3-r3.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/audit-3-r3.md) (R3 **PASS**, `0` blocking, `0` nits): `9d9d6058f19cda33de3a678c36907ddc98ce39e83442c28a2eca7758dcefb230`
- [`notes/audit-2-adv-r1.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/audit-2-adv-r1.md) (independent blind adversarial Pro hunter ADV R1 **PASS**, `0` blocking, `4` minor nits `N1–N4`): `f1d5e61e4d16704265525f4477d41ba6b271befc14d49ec45536e1d94194d21b`
- [`notes/watch-1-g2.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/watch-1-g2.md) (Gate 2 `CLEAR`): `8d6c14db00e5357714497f12543848beb7565f801d92a21ce009808b1f88efe2`
- [`notes/watch-2-g3.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/watch-2-g3.md) (Gate 3 `PASS/CLEAR`): `5ed944004d527809744852d704a009efc706a7dbd2b932d5efae0ba773c96d40`
- [`notes/gate1-refresh-and-probe-scout-1.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/gate1-refresh-and-probe-scout-1.md): `52f99b0ac3268f3063a4a29be89d8daa974ccd658fe9b92624d1caf118da52ea`
- [`notes/scout-1-attack.md`](file:///Users/kolin/Documents/open-math/targets/chaplick-1607.06444-rho23-etr/notes/scout-1-attack.md): `7befecb0577cad4ca50030c35f25c35f4fd135e4d9a82cb6d60bd36134366dd8`

## 2. Double-Blind Internal Audit Trail (`audit-3` R1→R2→R3 & `audit-2` ADV R1)

1. **`audit-3` — Blind Pro R1 → R2 → R3 (`auto` / Gemini Pro Next):**
   - **R1 (`notes/audit-3-r1.md` — FAIL):** Caught 4 blocking soundness defects (`B1–B4`, + `M1–M5`) via 3 exact-rational 3D crossing-free counterexamples (`CE1`: unconstrained gate blocks breaking Thm. 4.1(3) & Prop. 5.3; `CE2`: off-line jumps breaking Lem. 3.4; `CE3`: zero-off-line fallacy breaking Thm. 4.1(5)/Lems. 5.1–5.2; `B4`: circular uniqueness in Thm. 4.1(1)), while confirming §§6–7 algebraic compiler & YES embedding substantively sound.
   - **R2 (`notes/audit-3-r2.md` — FAIL):** Confirmed ALL R1 `B1–B4` & `M1–M5` genuinely closed by the Jump-Proof Interleaved Comb + 4-level non-circular hierarchy + zero-ring symmetric 3-band pinning; caught 1 surgical blocker `R2-B1` via 3D rational `CE4` (twin negative fins allow 2 positive reps/tainted plane → up to `4+4+4=12 > 7` tainted copies/cell, breaking `56=8×7`; plus Sec 6.2 `c≠d, s_r≠0, y≠0` needed multiplicity-≤2 collisions) and minor `R2-M1..M3`.
   - **R3 (`notes/audit-3-r3.md` — PASS, `0` blocking, `0` nits, `0` regressions):** Confirmed `R2-B1(a)` (`104 = 8 × 13` mult-≤2 pigeonhole killing `CE4`), `R2-B1(b)` (3-way Book-$A$ `a_1=a_2=a_3` & 4-way `P_r(w_y/h_y)` collisions proving `c≠d, w_y≠h_y, s_r≠0`), and `R2-M1..M3` (`M_max`-parameterized Band $E_s$, `|V|=O(k^{10}), |E|=O(k^{11})`, matching/plane wording) completely closed.
2. **`audit-2` — Independent Blind Adversarial Pro Hunter ADV R1 (`notes/audit-2-adv-r1.md` — PASS, `0` blocking `B*`, `4` non-blocking expositional nits `N1–N4`):**
   - Strictly blind to `audit-3` R1/R2/R3 and `watch-1/2`. Verified primary source `arXiv:1607.06444v4` (`arxiv-complexity.tex`), graph simplicity & polynomial reduction size (`|V|=O(k^{10})=O(L^{20}), |E|=O(k^{11})=O(L^{22})`), Lems. 3.1–3.5, Thm. 4.1 (incl. coplanarity elimination), Prop. 5.2 (`104=8×13`), §§6–7 soundness & completeness.
   - **Independent stress tests (zero shared geometry code):** `sympy` symbolic factorization & pairwise distinctness (incl. wire doubling `e==f==w1` and negative-monomial/final-`mul_wire`), extreme-`k` (`108..10000`) cascading bounds, and independent exact-integer 3D embedding with `M_max=9` and shared private planes (`|V|=368, |E|=3110, k=16`, **`4,834,495` edge pairs, `0` crossings, `0` touches**).
   - **Minor non-blocking expositional nits (`N1–N4`; `PROOF.md` kept verbatim):** `N1` (§6.1 negation without zero wire: `W_2=W_1+W_1, W_{-1}=W_1-W_2, W_{c1}=W_{-1}*W_{|c1|}`); `N2` (Lem. 3.2 wording: injective matching from `X` into `Y`, `X ∩ Y = ∅`); `N3` (§7(5) explicit 2-line note on fixed cross-plane gate ladders separated by `R=1000 M_max^2 M_block` & `ε`-star radii); `N4` (Lem. 3.3(3) phrase noting each monotone subpath intersects `L_2 ∩ H` in at most one unbroken subpath).

## 3. Verbatim Verifier Output (post-promotion)

Command: `.venv/bin/python -B -W error -u targets/chaplick-1607.06444-rho23-etr/verify.py` (exit `0`, ~4s):

```text
[PASS] 1. AST & zero-float self-audit (zero ast.Div, zero floats, stdlib only)
[PASS] 2. Symmetric R3 3D crossing-free YES embedding (Bands E1<<E2<<E3): |V|=360, |E|=3252, k=18 planes, 5286126 edge-pairs verified (0 crossings); B1/B4 invariants: 38/38 Book-B matched to A, 22/22 Book-C matched to A&B
[PASS] 3. R3 soundness & geometry regressions (B1-B4, M1-M5, R2-B1, R2-M1-M3): Interleaved-Comb 8/8 parallel/halfplane crossings forced; 4-level B0..B3, 104-copy (8x13) mult<=2 pigeonhole, 3-way/4-way collisions, & 4/4 M_max-parameterized Band E_s checks OK; Prop 6.2 interval S in (1595776258371/48828125000000, 5232638835744183/12207031250000000) subset (0,1)
[PASS] 4. Exact algebraic compiler (4 disjoint copies of STRICT-INEQ in Prop 6.2 box): |A|=9632, |B|=5108, |C|=10212 (100% pairwise distinct!), 5108 comp + 13468 mul gates verified + 4-key Wy p_cache & negative-param soundness OK
OVERALL: PASS
```

## 4. Novelty Gate Receipts & Honest Residuals

- **Gate 2 (`watch-1`, `notes/watch-1-g2.md`, `2026-12-30T01:25:31Z–01:28Z`, `CLEAR`):** Checked `novelty_grep.py` (`7/7`), `isitsolved_watch.py` (`3/3`), `arXiv` (`8/8`; `1607.06444v4` latest), **`S2 24/24 next=None`**, `OA W2489413438` (`cbc=8`), CR (`3`), `OCv2` (`2/2` mapped), `6` `.src` e-print scans (**`2407.18006` *∃ℝ Compendium* `main.tex:L3404` explicitly confirms `\openq`!**), HexagonMath, Figshare, Zenodo (`0`, closing G1 TO), HAL, GitHub (`1337isnot1337`, `lluiseriksson`), and `7` `search_web` queries. `0` prior resolutions found.
  - *G2 residuals:* Unread `Open Problems from CCCG 2025` (no arXiv/DOI in S2), `Optimal Straight-Line Drawings of Non-Planar Graphs` (2017), `1908.09400`/`2008.06300`/`2202.11604` (titles screened), `1` extra CR delta (`CR=3` vs `OCv2=2`); `OA search`/`filter=cites:`, `DBLP`/`zbMATH`, GitHub code/repo search, `1337` `"plane cover"` tail.
- **Gate 3 (`watch-2`, `notes/watch-2-g3.md`, `2026-12-30T01:25:48Z–01:29:45Z`, `PASS/CLEAR`, disjoint from G2 & `audit-3/2`):** Checked `targets/` & `RESULTS.md` (`0` dups), `novelty_grep.py` (`6/6`), `isitsolved_watch.py` live + `5/5` snapshot scan (`0` hits), Zenodo (`4/4`; `25664158` Dec 2026 Platonic line cover distinct), HAL (`4/4`), HexagonMath snapshot (`7,081`) + live, Figshare (`3/3`), GitHub REST (`lluiseriksson`, `BoundlessResearch`, issues/repos), **`OCv2` `JGAA 2023` `2/2` + `WADS 2017` `19/19` + *JoCG 2020* `8/8` + *GD 2016* top `10/18` resolved**, CR (`2/2 upd=None`), `OA` (`4/4` single works), `arXiv` (`9/9`) + **`25` unique `.src` scans** (incl. `2407.18006v1` `main.tex:L3404` `\openq`!), and `10` `search_web` queries. `0` prior resolutions found.
  - *G3 residuals:* `OA filter=cites:` & `S2` `429` (G2 covered `S2 24/24`); `DataCite` TO (`3/3`); `8` pre-2019 *GD 2016* citers; small `OA` vs `OCv2` deltas; paywalled/non-arXiv bodies (`jcss.2025.103692`, `978-3-031-49275-4_7`, `978-3-031-23101-8_8`, `978-3-030-96731-4_27`, `978-3-030-68766-3_23`); `GH lluis graph` tail (`8/60`); `DBLP`/`zbMATH`, authenticated GitHub code search.

## 5. Non-Claims & Scope Limits

- Settles $\rho^2_3(G) \le k$ for arbitrary input integer $k$ (membership in $\exists\mathbb{R}$ from `lem:inER` of Chaplick et al., hardness via Theorem 1.1). Fixed-$k \ge 3$ complexity and other line/plane cover variants are not claimed.
- `written proof, internally audited` — **this is not external peer review and not formalized in Lean 4.**
