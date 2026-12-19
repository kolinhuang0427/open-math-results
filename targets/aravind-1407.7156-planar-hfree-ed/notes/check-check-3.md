# Independent Zero-Float Verification (`check-3`)

**Target:** `targets/aravind-1407.7156-planar-hfree-ed/`  
**Verdict:** **PASS** (zero gaps, zero flaws, zero typos!)  
**Date (UTC):** 2026-12-13  

## 1. Primary-Source Verbatim & Dedup Check

- **`origin/main:RESULTS.md`:** `0` collisions (only unrelated `aravind-1508.06511-snd-readk-det` and `canonne-2611.26951-*`).
- **`tools/.arxiv_cache/eprint/1407.7156/ed.tex` L51, L54, L415–417:** Exact verbatim match (*"For a set of graphs $\mathcal{H}$, the $\textsc{$\mathcal{H}$-free Edge Deletion}$ problem asks to find whether there exist at most $k$ edges in the input graph whose deletion results in a graph without any induced copy of $H \in \mathcal{H}$."* / *"does $\textsc{$\mathcal{H}$-free Edge Deletion}$ admit polynomial kernel for planar input graphs?"*).
- **Scope exclusions (`TARGET.md` L23, `PROOF.md` L18):** Honestly notes singleton connected non-`2`-connected planar `H` (`28` vertices, `42` edges); full dichotomy over all finite planar families `\mathcal{H}` (esp. `3`-connected planar `H`, `C_4, C_5`, `P_4, P_5`) remains open.
- **Coverage note:** Verified locally against `arXiv:1407.7156v2` (`ed.tex`).

## 2. Independent Zero-Float Verification (`notes/check-check-3.py`)

Written strictly from `ed.tex` and `PROOF.md` definitions **before** reading or running `verify.py`. Pure Python stdlib `int`/`set` logic (AST-verified: `floats: []`, `div_ops: 0`, `float/Decimal: []`).

Command:
`.venv/bin/python -B -W error -u targets/aravind-1407.7156-planar-hfree-ed/notes/check-check-3.py` -> **exit 0, `CHECK-3 ALL CHECKS PASSED`**
- **Lemma 1:** `H_0 = C_{12} \square K_2` (`24`v/`36`e, triangle-free, `3`-connected across all `276` pairs), `H_0^+ = H_0 + {0, 3}` (`24`v/`37`e, triangle-free, unique `1`-edge deletion `{0, 3} -> H_0` across all `37` edges), exact CCW rotation system from `PROOF.md` L37–39 (`V-E+F = 24-37+15 = 2`, exact outer `10`-face `(0,3,4,5,6,7,8,9,10,11)`).
- **Lemma 2:** Every spoke edge lies in exactly `2` `4`-cycles, every `12`-cycle edge in exactly `1`; full `|Aut(H_0)| = 48` (`D_{12} \times C_2`) enumeration yields exact `24`-pair same-cycle distance-`5` orbit of `{4, 11}`; confirms `{4, 11}, {5, 10}` in orbit and `{4, 5}, {10, 11}, {4, 10}, {5, 11}` outside.
- **All 5 bricks (raw induced-`H` subgraph finder with spoke-4-cycle isomorphism check):**
  - `ROOT`: `1 -> 0` (deleting `e_{root}`).
  - `OR`: `0 -> 1` (del `e_{in}`) `-> 0` (del `e_L` or `e_R`).
  - `AND`: `0 -> 2` (del `e_{in}`) `-> 1` (del `e_1` or `e_2`) `-> 0` (del both).
  - `COPY`: `0 -> 1` (del `e_{in}`) `-> 0` (del `e_{out}`).
  - Tunneling `LENS + T_u(11), T_w(4)`: `0` accidental tris (`4` total), `0 -> 2` (del `e_f`) `-> 1` (del `e_{tun}` or `x_u` or `x_w`) `-> 0` (del `e_{tun}` + `{x_u or x_w}`).

## 3. Line-by-Line Audit of `PROOF.md`

- **L26–51 (Lemmas 1–2):** Sound.
- **L57–78 (Lemma 3 book reinforcement & 5 bricks):** Sound (`1 + (K+1) = K+2 > K`).
- **L84–118 (Lemma 4 `Connected Planar VC`, cross-composition, `K = d + 3m - 1 + k = O(n + log t)`):** Sound (`d = max(1, ceil(log_2 t))`, `c_r = 3m - 1` invariant across all active faces, `d` OR edges above level `d` + `e_{r^*}` in `c_{r^*}`).
- **L124–134 (Lemma 5 planarity):** Sound (orientation `\bar{\pi}` places outer `10`-face left of `3 -> 4 -> ... -> 11 -> 0 -> 3`; `11_f = u, 4_f = w` puts top arc facing `F` and bottom arc facing `F'`; pairwise disjoint chords on `\partial F`; bridges are plain `LENS`es; `K+1` book pages fan cleanly on one side of each reinforced edge).
- **L142–155 (Lemma 6 zero accidental triangles):** Sound (`G_{prisms}` triangle-free since `dist_{H_0^+}(11, 4) = 3`; tunneling `T_{rel, 2}(10_f)` attaches only to isolation `COPY` brick `C_{tun}(F')` disjoint from `V(G_r)` and `V(B)`).
- **L157–168 (Lemma 7 core localization):** Sound (1-cuts remove leaf triangles & split `OR`-tree; 2-cuts remove reinforcement pages & isolate `AND`/`COPY` bricks; surviving apices `11_{C_{tun}}`, `11_A` have deg `0`, `11_{C_f}` has deg `2 < 3`; `M_r[V(G_r)]` independent).
- **L170–204 (Lemmas 8–9 & Theorem 1):** Sound (untriggered `H_0^+` has `37 != 36` edges; tunneling `LENS` leaves `{5, 4}` or `{5, 11}`, non-isomorphic to `H` by Lemma 2; Bodlaender–Jansen–Kratsch 2014 Thm. 3.8).

## 4. Finder's `verify.py`

Run after independent check:
`.venv/bin/python -B -W error -u targets/aravind-1407.7156-planar-hfree-ed/verify.py` -> **exit 0, `ALL CHECKS PASSED`** (3 full multi-face suites up to `V = 115,622, E = 186,810, F = 71,190, V-E+F = 2, 0` accidental tris, exact `NO+NO` `OPT=18` vs `NO+YES` `OPT=17`).  
AST check on `verify.py`: `floats: []`, `div_ops: 0`, `float/Decimal: []`.
