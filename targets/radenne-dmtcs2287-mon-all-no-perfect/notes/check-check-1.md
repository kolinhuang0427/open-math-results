# Gate 1 Independent Verification — `radenne-dmtcs2287-mon-all-no-perfect` (`check-1`)

**Verdict: PASS** (0 blocking defects; 3 tiny non-blocking wording/comment notes — notably `COUNTEREXAMPLE.md:49` `preserves every color` -> `fixes a and swaps b <-> c`)

- **Target:** `targets/radenne-dmtcs2287-mon-all-no-perfect/` (`owner: scout-4`, `outcome: disproved`)
- **Primary source (VoR PDF verified directly):** Gilles Radenne, *"Tilings of a Domain on a Hexagon Mesh with Balanced 3-Tiles"*, *Discrete Mathematics and Theoretical Computer Science Proceedings* **AA** (DM-CCG), 2001, pp. 287–300; received February 3, 2001, revised April 20, 2001, accepted May 4, 2001; `1365–8050 © 2001 Maison de l’Informatique et des Mathématiques Discrètes (MIMD), Paris, France`.
  - Downloaded `https://dmtcs.episciences.org/2287/pdf` to `scratch/radenne01/paper.pdf`: `117,086` B, `14` pp., SHA-256 `b4ea53a29571aee549fdaf68c7ac3dd23980656c61c89db88df0f3a1a476fc94`.
  - Visually inspected pp. 1–4 (pp. 287–290) and pp. 11–14 (pp. 297–300) (`page_image` + `page_text`). Verbatim open-question quote in `TARGET.md:17` matches PDF p. 298 word-for-word (*"Given a even domain $\mathcal{D}$ which admits monochromatic tilings for all colors, does it always admit a perfect tiling ? (We have not yet found counterexamples. In fact, the parity of a domain is one of the main arguments used by Conway in [CL90] to study perfect tilings.)"*). Definitions of the 5 balanced 3-tiles (2 triangles, 3 bars colored by center cell), balanced domains, `Per(D)`, `Mon_i(D)`, and even parity match pp. 287–289 verbatim.
  - **Scope check:** Unlike Conjecture 1 right above it (p. 298, *"Let $\mathcal{D}$ be a stricly balanced domain"*), the Section 4 question does **not** restrict $\mathcal{D}$ to be strictly balanced. `COUNTEREXAMPLE.md:113–118` properly disclaims the strictly balanced subcase and minimality of $12$ cells.
- **Hygiene & dedup:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`durr-cs9903020`, `goubault-larrecq-1202.2287`, `hoffmann-mfcs2017.47`, `worman-dmtcs388` are unrelated). Valid YAML frontmatter; zero `file://`, `notes/`, `## Literature Check`, or telemetry/rate-limit leaks in `TARGET.md` or `COUNTEREXAMPLE.md`.

## Mathematical & Proof Audit (`COUNTEREXAMPLE.md`)

- **Grid, coloring & tiles:** Axial coordinates with 6 neighbor vectors, $c(q, r) = (q - r) \bmod 3$ (proper 3-coloring since $dq - dr \in \{\pm 1, \pm 2\}$), triangles $T_\pm$, and bars $B_d$ ($d \in \{(1,0), (0,1), (1,-1)\}$) colored by center hexagon match PDF p. 287 exactly.
- **Step 1 ($\mathcal{D}_{12}$ topology & balance):** 12 distinct cells; color counts `a: 4`, `b: 4`, `c: 4` verified individually; $180^\circ$ rotation $(q, r) \mapsto (4 - q, 7 - r)$ maps $\mathcal{D}_{12}$ to itself; connected and $2$-vertex-connected (every single-cell deletion connected); complement connected in bounding box (no holes); boundary consists of $30$ edges and $30$ degree-$2$ vertices forming a single simple cycle (closed topological disk). Exact.
- **Step 2 (monochromatic tilings):** Verified all three explicit 4-tile partitions (`Mon_a`, `Mon_b`, `Mon_c`), each disjoint, covering all 12 cells, using 2 triangles and 2 bars of the claimed center color — and each is unique by exhaustive backtracking. Exact.
- **Step 3 (even parity):** Verified directly by exhaustive enumeration without relying on `[CL90]`: exactly `10` general tilings exist (`9` with `2` bars, `1` with `4` bars; all even). Exact.
- **Step 4 ($\mathrm{Per}(\mathcal{D}_{12}) = \emptyset$):** `(0, 4)` has only two neighbors `(0, 5), (1, 4)` in $\mathcal{D}_{12}$, forcing `T_+(0, 4)`; `(0, 6)` has only two neighbors `(0, 5), (1, 5)` in $\mathcal{D}_{12}$, forcing `T_+(0, 5)`. Both contain `(0, 5)` (and symmetrically `(4, 1), (4, 3)` force overlap on `(4, 2)`). Exhaustive backtracking confirms `Per(D_12) = ∅`. Exact.
- **Tiny non-blocking notes:**
  1. **`COUNTEREXAMPLE.md:49`** states that the $180^\circ$ rotation $(q, r) \mapsto (4 - q, 7 - r)$ *"preserves every color since $(4 - q) - (7 - r) = -(q - r) - 3 \equiv -(q - r) \pmod 3$"*. Actually $-(q - r) \pmod 3$ **fixes color `a` and swaps `b <-> c`** (e.g., `c(0, 5) = b` maps to `c(4, 2) = c`; note `verify.py:98` already checks `mod3(-cell_color((q, r)))` correctly). Non-blocking — it leaves $\mathcal{D}_{12}$ invariant, fixes `Mon_a`, swaps `Mon_b <-> Mon_c`, and maps the `(0,4),(0,6),(0,5)` overlap to `(4,3),(4,1),(4,2)`.
  2. `verify.py:134` comment says `(28 edges, 28 vertices)`, whereas lines 148–149 correctly assert `30` and `30`.
  3. `TARGET.md` omits its own `## Scope and Non-Claims` heading (`COUNTEREXAMPLE.md:113–118` contains it cleanly).

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_radenne01.py`, written before reading `verify.py`, pure integer arithmetic using dual-triple corner vertices for boundary cycle check, exit `0` after fixing our script's initial `color(sym) == color(u)` assertion that exposed `COUNTEREXAMPLE.md:49`):
  ```
  RADENNE01_CLEANROOM_OK tilings=10 bars={4: 1, 2: 9} mon={'a': 1, 'b': 1, 'c': 1} per=0
  ```
- **External strict AST audit** on `targets/radenne-dmtcs2287-mon-all-no-perfect/verify.py` (332 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 8, ['ast']), ('Import', 9, ['sys'])]
  ```
  Spotless zero-float pure integer arithmetic (zero `/`, `//`, `%`, `**`, `<<`, `>>`, `divmod`, `pow`, `round`).
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/radenne-dmtcs2287-mon-all-no-perfect/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_AUDIT=PASS
  DOMAIN_CELLS=12 COLORS=(4,4,4) TWO_CONNECTED=TRUE SIMPLE_DISK=TRUE BDY_LEN=30
  GENERAL_TILINGS=10 BAR_COUNTS={2:9,4:1} ALL_EVEN=TRUE
  MON_A=1(2_BARS) MON_B=1(2_BARS) MON_C=1(2_BARS) PERFECT_TILINGS=0
  ```

## Gate 2 Notes (for `watch-3`, already assigned)

- Because $\mathcal{D}_{12}$ is small and elementary, check S2 / non-OA papers (2001–2026) on tribone / balanced 3-tile tilings of hexagon domains (including Conway–Lagarias follow-ups, Thurston/Fournier/Desreux/Rémila/Kenyon/Bodini/Pak/Propp/Sheffield/Gilles Radenne) for any prior counterexample to the Section 4 p. 298 question, plus quoted Zenodo queries; do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
