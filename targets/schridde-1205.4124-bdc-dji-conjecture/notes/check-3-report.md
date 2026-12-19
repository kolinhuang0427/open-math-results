# Independent Verification Report (`check-3`)

- **Target:** `targets/schridde-1205.4124-bdc-dji-conjecture`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T19:05Z`
- **Verdict:** **PASS** (primary-source quote/definitions match, `CHARTER.md` L15 complete exact settlement of both Part I and Part II of Conjecture `tMain`, weighted bipartite Kuo condensation proof in Theorem 2 checked line-by-line, independent zero-float verifier passed, AST zero-float/zero-`ast.Div` clean on both scripts).

---

## 1. Primary-Source Statement & Definition Verification

Checked verbatim against `tools/.arxiv_cache/eprint/1205.4124v1.src` (`The_permanent,_graph_gadgets_and_counting_solutions_for_certain_types_of_planar_formulas_-_Schridde.tex`, extracted to scratch, 2003 lines):
- **Conjecture `tMain` (Section 5, L1479–1502):** Quoted verbatim in `TARGET.md` L20–26 (minor citation polish: `schridde.tex` uses a shared theorem counter without printing `5.1`, and `tMain` is the unique conjecture in §5).
- **Definitions (L194, L590–603, L1291–1298):**
  - Bipartite double cover $\hat{\mathfrak{G}}$ has bipartite adjacency matrix $\begin{pmatrix} 0 & A \\ A^\top & 0 \end{pmatrix}$ (undirected, loop-free, with directed/self-loop graphs $\mathfrak{G}$ explicitly allowed — cf. L324–352, L493–498).
  - Terminal cyclic orders (L1291–1298): `connectable` = $(i'_1, o_1, i'_2, o_2)$, `extendable` = $(i'_1, i'_2, o_2, o_1)$.
  - Signature `S_G = (r_1, r_2, r_3, r_4, r_5, r_6)_p` (L590–603; note `schridde.tex` L599 has a harmless index typo `r_4, r_5` which `tMain` comment L1484–1486 fixes to `r_1..r_6` matching `TARGET.md` and `PROOF.md`).
  - Schridde's specific examples $(1, 2, 2, 2, 2, 2)_3$ and $(1, 2, 2, 2, 1, 1)_3$ appear at L1627.
- **Exact-statement settlement (`CHARTER.md` L15):**
  - Part I (`djiEquation` whenever not all $r_i > 0$): **proved TRUE unconditionally** for all weighted/unweighted directed graphs (with or without self-loops/parallel edges), all primes $p > 2$, and all 3 cyclic orders of $(i'_1, i'_2, o_1, o_2)$ on the outer boundary of $\hat{\mathfrak{G}}$.
  - Part II (*"all $r_i > 0 \implies$ only connectable"*): **disproved for every prime $p > 2$** by the 3-vertex unweighted symmetric graph $A_3$ with $(i_1, i_2) = (o_1, o_2) = (0, 2)$ (4 distinct terminal vertices $(0', 2', 2, 0)$ in $\hat{\mathfrak{G}}_3$), signature $(1, 1, 2, 1, 1, 1)_p$, and explicit straight-line `extendable` embedding on $[0, 4]^2$.
  - *(Note: `tMain` allows $i_1 = o_1, i_2 = o_2$ since the BDC terminals $i'_1, i'_2, o_1, o_2$ are still pairwise distinct; `A_3` also uses self-loops, matching Valiant/Schridde's gadget convention in L324–498.)*

---

## 2. Independent Line-by-Line Proof Audit

- **Theorem 2 (Weighted Bipartite Kuo Condensation):**
  - Multiset $M \uplus M'$ decomposes uniquely into vertex-disjoint even cycles (including $2$-cycles from shared edges) and exactly two vertex-disjoint alternating simple paths with endpoints $\{a, b, c, d\} \subset \partial D$.
  - Swapping along a path $\pi$ preserves the exact edge multiset $M \uplus M'$ and hence $w(M) w(M')$ in any commutative ring $R$ (including disconnected $H$ and negative/ring weights).
  - Alternating-bipartite parity ($a, b \in R_{\mathrm{vtx}}, c, d \in L_{\mathrm{vtx}}$): opposite-part path $\iff$ odd length $\iff$ both endpoints in same matching; same-part path $\iff$ even length $\iff$ endpoints in different matchings.
  - Non-crossing in disk $D$: Case 1 $(a,b,d,c)$ forbids $(ad, bc)$; Case 3 $(a,c,b,d)$ forbids $(ab, cd)$; Case 2 $(a,b,c,d)$ follows from Case 1 by swapping $c \leftrightarrow d$.
  - Bijections $\Phi_1: \mathcal{A} \xrightarrow{\sim} \mathcal{C}_1$, $\Phi_2: \mathcal{B} \xrightarrow{\sim} \mathcal{C}_2$ (Case 1) and $\mathcal{C} \xrightarrow{\sim} \mathcal{A}_1$, $\mathcal{B} \xrightarrow{\sim} \mathcal{A}_2$ (Case 3) are exact involutions preserving endpoint memberships and weights. Completely sound.
- **Part 1 (`djiEquation`):** Over $\mathbb{Z}/p\mathbb{Z}$ ($p$ prime), setting $x = r_1 r_2, y = r_3 r_4, z = r_5 r_6 \pmod p$, each of the 3 Kuo congruences forces one of $(x,y,z)$ to be the sum of the other two, ruling out exactly 2 zeros. Remaining zero counts $\{0, 1, 3\}$ yield either all $r_i \neq 0$ (exception) or `djiEquation` mod 2. Completely sound.
- **Part 2 ($A_3$):** Signature $(1, 1, 2, 1, 1, 1)$ verified exact; straight-line embedding on $[0, 4]^2$ verified geometrically crossing-free with strictly convex CCW terminal hull $(0', 2', 2, 0)$ and all internal vertices inside $(0, 4)^2$.
- **Part 3 (Schridde's examples):** Both $(1, 2, 2, 2, 2, 2)_3$ and $(1, 2, 2, 2, 1, 1)_3$ violate both extendable congruences mod 3 and satisfy connectable mod 3; both $\mathrm{diag}(2, J_2)$ and $J_2 \oplus J_2$ realize $(4, 2, 2, 2, 2, 2) \equiv (1, 2, 2, 2, 2, 2) \pmod 3$.

---

## 3. Independent Zero-Float Verification Script

Wrote `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_schridde_verify.py` (pure integer stdlib, zero floats/`ast.Div`, without reading or copying author `verify.py`).

### Raw Output (`check3_schridde_verify.py`)
```
  [1] Part 1 exhaustive (Z/3Z)^6: 365 valid non-exception tuples all satisfy djiEquation
  [1] Part 1 exhaustive (Z/5Z)^6: 4185 valid non-exception tuples all satisfy djiEquation
  [1] Part 1 exhaustive (Z/7Z)^6: 19045 valid non-exception tuples all satisfy djiEquation
  [2] Theorem 2 ladders n=2..6 + A_3 sig=(1, 1, 2, 1, 1, 1) + exact non-crossing CCW extendable embedding: PASS
  [3] Schridde1 (1, 2, 2, 2, 2, 2)_3 violates both extendable congruences mod 3 (conn=True)
  [3] Schridde2 (1, 2, 2, 2, 1, 1)_3 violates both extendable congruences mod 3 (conn=True)
  [3] Connectable witnesses sig=(4, 2, 2, 2, 2, 2) == (1,2,2,2,2,2)_3: PASS
  [4] Bonus 4-distinct-terminal extendable witness check: sig=(6, 1, 2, 4, 1, 2), Kuo_ext=0

ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & Zero-Float AST Audit
- `.venv/bin/python -B -W error -u targets/schridde-1205.4124-bdc-dji-conjecture/verify.py` exited `0` with `ALL CHECKS PASSED (ZERO FLOATS)`.
- AST audit: `check3_schridde_verify.py` has `AST_BAD= []`; author `verify.py` has zero float/complex literals or `ast.Div` (only `float`/`complex` name tokens inside its own `check_no_floats_ast()` check on L271).

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*
