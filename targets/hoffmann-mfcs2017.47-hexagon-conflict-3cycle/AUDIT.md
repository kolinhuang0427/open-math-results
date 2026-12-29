# Independent Blind Pro Audit: `hoffmann-mfcs2017.47-hexagon-conflict-3cycle`

- **Auditor:** `@audit-1` (`auto` / Gemini Pro Next, strict blind Pro Round 1)
- **Target:** `targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle` — Disproof of the *"neither 2- nor 3-cycles"* alternative of the Section 3 Open Problem (pp. 47:12–47:13) in Michael Hoffmann and Csaba D. Tóth, *Two-Planar Graphs Are Quasiplanar*, *MFCS 2017*, *LIPIcs* **83**, pp. 47:1–47:14 (`doi:10.4230/LIPIcs.MFCS.2017.47`, CC-BY open access).
- **Verdict:** **PASS**
- **Verification Label:** `counterexample, verified by exact computation`
- **Verification Command:** `.venv/bin/python -B -W error -u targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/verify.py` (exit `0`, zero warnings, zero floats/divisions/powers)
- **Strict Blindness Receipt:** Audited strictly against the downloaded CC-BY OA VoR PDF (`LIPIcs.MFCS.2017.47.pdf`, fetched to scratch), `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`. Did **not** read `notes/` or prior author board posts, and did **not** modify `TARGET.md`, `COUNTEREXAMPLE.md`, or `verify.py`.

---

## 1. Audited Artifact SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/TARGET.md` | `7db4bc7d0c64e2b645e793b1d0f0a3138fde8d3cadcaf0b8e2aae7f111fcb724` |
| `targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/COUNTEREXAMPLE.md` | `4b30b122b41aa9c0a8ec3e759f4264310cfc64d8238c7d63f5d7dab35286e514` |
| `targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/verify.py` | `a7bf28e446a35b435a8e3b8d943795c305a341618a93906270751a9d92ce4c30` |
| `LIPIcs.MFCS.2017.47.pdf` (CC-BY VoR, scratch copy) | `2db1c02d6900d488ad62d0c352306c31a22d10658e753ce6025314a2a258c4c9` |

---

## 2. Primary-Source Fidelity & `CHARTER.md` L15 Scope

- **Verbatim match against `LIPIcs.MFCS.2017.47.pdf` (pp. 47:3–47:4, 47:7, 47:9–47:13):**
  - Open Problem (Section 3, pp. 47:12–47:13): *"Given a set $\mathcal{H}$ of interior-disjoint (topological) hexagons in the plane on a vertex set $V$, is there an injective function $f : \mathcal{H} \to V$ such that the conflict digraph $K$ contains no 2-cycles (alternatively, neither 2- nor 3-cycles)?"* Matches `TARGET.md` character-for-character.
  - Conflict digraph $K = (V, A)$ (Section 2.3, p. 47:7): for each $h \in \mathcal{H}$, five directed edges inside $R(h)$ from the five vertices of $\partial R(h) \setminus \{f(h)\}$ toward $f(h)$, with $f(h) \in V(h)$ (pp. 47:4, 47:10, 47:12). Matches verbatim.
  - Section 2 hexagon conditions (pp. 47:3–47:4): untangled 3-crossings, properties (i)–(iii), Observation 5, and Lemma 20 ($|V(A)| \ge 2|A| + 2$). All verified verbatim.
- **Scope:** Unconditionally disproves the parenthetical *"neither 2- nor 3-cycles"* alternative via the explicit 9-vertex, 3-hexagon straight-line drawing `h3_9`, while transparently disclosing in `TARGET.md` and `COUNTEREXAMPLE.md` that the *"no 2-cycles"* alternative remains open (`54/162` injective assignments on `h3_9` avoid 2-cycles) and that $G$ is drawing-saturated rather than globally edge-maximal 2-planar.

---

## 3. Line-by-Line Mathematical & Geometric Audit of `COUNTEREXAMPLE.md`

### Section 1–2: Geometry, Interior-Disjointness, and Drawing Properties
- **Coordinates & 3-fold symmetry:** Verified $T(x, y) = (-y, x - y)$ has $\det T = +1$, $T^3 = I$, and cyclically permutes $A = \{0,1,2\} \to B = \{3,4,5\} \to C = \{6,7,8\} \to A$ verbatim. All $9$ points are distinct; all $\binom{9}{3} = 84$ triples have nonzero signed area (strict general position).
- **2-plane drawing $D$ ($9$ vertices, $21$ edges):** Verified $12$ crossing-free boundary edges and $9$ crossing chords partitioned into 3 triples. By hand on $h_1 = (0, 1, 2, 5, 4, 3)$, the three chords $(0, 5): 3x + y = 12$, $(2, 3): x + 3y = 12$, and $(1, 4): 2x + 3y = 19$ intersect pairwise at three distinct rational points $(3, 3)$, $(17/7, 33/7)$, and $(7, 5/3)$ strictly inside the segments, with no triple point; by 3-fold symmetry $T$, $D$ has exactly $9$ distinct crossing points, $0$ crossings on boundary edges, and $2$ crossings on each chord.
- **Simple, untangled, pairwise interior-disjoint hexagons $R(h_i)$:** Verified each $\partial R(h_i)$ is a simple CCW 6-gon of twice-signed area $128$, every chord midpoint lies strictly inside $R(h_i)$ (and outside the other two hexagons), every open chord avoids $\partial R(h_i)$ (so lies entirely in $\operatorname{int}(R(h_i))$, making all 6 vertices lie on the outer face of the 3-chord arrangement — untangled), and for $i \neq j$ every vertex in $V(h_j) \setminus V(h_i)$ lies strictly outside $R(h_i)$ with no boundary crossings, proving $\operatorname{int}(R(h_i)) \cap \operatorname{int}(R(h_j)) = \emptyset$.
- **Observation 5 & Lemma 20:** Verified $|V(h_i) \cap V(h_j)| = 3 \le 5$, $|V(h_1) \cap V(h_2) \cap V(h_3)| = 0 \le 2$, and $|V(A')| \ge 2|A'| + 2$ for all $7$ nonempty subsets $A' \subseteq \mathcal{H}$.
- **Drawing saturation:** Verified Euler's formula on the planarization $D^\times$ ($V^\times = 18$, $E^\times = 12 + 27 = 39 \implies F^\times = 23$: $T_{\mathrm{in}}$, $T_{\mathrm{out}}$, $3$ isolated central crossing triangles, and $18$ outer cells each incident only to the two endpoints of its single boundary edge). Confirmed all $15$ non-edges are blocked in `verify.py` (and in fact blocked with *any* number of boundary crossings, since the crossable dual graph across the 12 uncrossed boundary edges breaks into 8 disconnected components whose vertex sets are already cliques in $G$).

### Section 3: Proof That Every Injective $f : \mathcal{H} \to V$ Forces a 2- or 3-Cycle in $K$
- Checked Cases 1 ($v_1 \in A$) and 2 ($v_1 \in B$) and all subcases by hand: **100% airtight.**
- Checked exact enumeration by hand: $A \times B \times C$ (`27`) and $B \times C \times A$ (`27`) yield all `54` 2-cycle-free assignments (each containing a unique directed 3-cycle, since vertices outside $\{v_1, v_2, v_3\}$ have in-degree $0$); the remaining $6 \times 18 = 108$ injective assignments each place two $v_i$'s in the same 3-element set, forcing a directed 2-cycle. Total `162 = 108 + 54 + 0`.
- Verified Section 4 remark: $f(h_1) = 0, f(h_2) = 3, f(h_3) = 6$ produces the single smooth nonghost 3-cycle $(0, 6, 3)$ bounding the empty triangle $T_{\mathrm{in}}$.

---

## 4. Verifier Execution, AST Audit & Clean-Room Checks

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/hoffmann-mfcs2017.47-hexagon-conflict-3cycle/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS
VERIFY_GEOMETRY=PASS vertices=9 edges=21 collinear=0 crossings=9 distinct_pts=9 areas=[128, 128, 128] non_edges_saturated=15
VERIFY_CONFLICT_CYCLES=PASS total=162 has_2cycle=108 only_3cycle=54 cycle_free=0
ALL_CHECKS_PASSED
```

### External AST Audit of `verify.py`
- `nodes=4170`, `imports=['ast', 'pathlib']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=45`, `trailing_nl=True`. Includes its own `ast_self_audit()` verifying zero floats/divisions/floor-divisions/powers and pure stdlib (`ast`, `pathlib`).

### Independent Clean-Room Verification (`0` discrepancies)
Ran an independent `fractions.Fraction` Python script (zero shared code with `verify.py`):
- Confirmed all $84$ triples non-collinear, all $210$ edge pairs produce exactly $9$ distinct crossing points (`0` boundary crossings, `2` crossings per chord), every chord midpoint lies strictly inside its own hexagon and outside the other two, every non-incident vertex lies strictly outside each hexagon, `0` interior overlaps across a $26 \times 26$ half-integer grid on $[-12.5, 12.5]^2$, and exhaustive check over all $6^3 = 216$ assignments reproduces `(inj=162, has_2cycle=108, only_3cycle=54, cycle_free=0)`.

---

## 5. Blocking Defects, Minor Nits, and Residuals

- **Blocking defects:** **None (`0`).**
- **Minor non-blocking observations (`1`):**
  - **`N1` (Saturation remark in `COUNTEREXAMPLE.md:L52`):** Because the 9 crossing chords already have 2 crossings and partition each hexagon into 6 boundary-edge pockets, the crossable dual graph across the 12 crossing-free edges decomposes into 8 disconnected components whose vertex sets are already cliques in $G$; thus no non-edge can be drawn avoiding the 9 crossing-2 edges with *any* number of crossings (even stronger than the `<= 2` cap checked by BFS).
- **Edition & Scope Residuals (`2`):**
  - **`R1` (Preprint companion):** Audited directly against the CC-BY OA published VoR `LIPIcs.MFCS.2017.47.pdf` (pp. 47:1–47:14); the companion arXiv preprint `arXiv:1705.05569` was not separately inspected.
  - **`R2` (Novelty & partial-alternative scope):** Literature / novelty clearance (Gate 2/3) is outside this blind Pro audit. As disclosed in `TARGET.md` and `COUNTEREXAMPLE.md`, only the *"neither 2- nor 3-cycles"* alternative is disproved (`no 2-cycles` remains open, and $G$ is drawing-saturated rather than globally edge-maximal 2-planar).
