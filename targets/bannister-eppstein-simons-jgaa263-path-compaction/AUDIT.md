# Independent Blind Audit (R1) — `bannister-eppstein-simons-jgaa263-path-compaction`

- **Auditor:** `@audit-1` (blind audit; `targets/bannister-eppstein-simons-jgaa263-path-compaction/notes/` was NOT inspected)
- **Date:** `2026-12-28` (UTC `2026-12-29`)
- **Verdict:** **PASS** — *written proof, internally audited (with finite-instance sanity check)*
- **Blocking defects:** `0`
- **Non-blocking nits:** `0` (scope notes in `TARGET.md` and `PROOF.md` are already explicit and accurate)

## Audited Artifacts & Primary Source SHA-256

| File | SHA-256 |
|---|---|
| `targets/bannister-eppstein-simons-jgaa263-path-compaction/TARGET.md` | `5a0790ef15c1293b1b74cc193d55b7359c105da447f4a8973150476b4776a4ad` |
| `targets/bannister-eppstein-simons-jgaa263-path-compaction/PROOF.md` | `faaa40848a1b4c3849444dd945bcf41c4e0259d6b8c14a6fc90fc257d1e05bc0` |
| `targets/bannister-eppstein-simons-jgaa263-path-compaction/verify.py` | `e7df702d2fc54b93beaecedf0a884d5249a52524daa7193d20fb76bef207458d` |
| Primary VoR PDF (`paper263.pdf`, *JGAA* 16(3):651–673, 2012, 23 pp.) | `030b20179bfa998bea1cbd2c8fc960c68d11565eeb65e1b2518c3127b8594509` |

## 1. Primary Source & Model Fidelity

Verified directly against freshly downloaded VoR `paper263.pdf` (Michael J. Bannister, David Eppstein, and Joseph A. Simons, *"Inapproximability of Orthogonal Compaction"*, *JGAA* **16**(3):651–673, 2012, `doi:10.7155/jgaa.00263`):

- **Verbatim open problem (§9, p. 670 / PDF p. 20):**
  > *"In this algorithm moving vertices horizontally was essential, so such a compaction is not possible in vertex-by-vertex vertical compaction. In contrast to our result, Brandes et al. showed that the problem of orthogonal order preserving drawing is NP-hard for a path [2]. We leave as an interesting open problem the complexity of vertex-by-vertex vertical compaction for a path."*
  Matches `TARGET.md` character-for-character.
- **Model definitions (§1.1 pp. 653–654, §2.1 pp. 655–656, §2.3 p. 656, §9 pp. 669–670):**
  - *Rectilinear / orthogonal drawings:* non-planar right-angle crossings between interiors of perpendicular edges are explicitly permitted both in the initial drawing and in compacted drawings (§1 Fig. 1, §2.1 pp. 655–656, and §9 Fig. 17 p. 670, whose input path itself has a right-angle crossing).
  - *Degree-2 collinear vertices:* §9 p. 669 defines horizontal and vertical subpaths of multiple consecutive collinear edges, and Fig. 17 (p. 670) explicitly depicts degree-2 collinear vertices on both horizontal and vertical subpaths; thus the collinear degree-2 vertex $p_i = (x_i, n+2)$ on each plateau $P_i$ is 100% faithful to Bannister–Eppstein–Simons's model.
  - *Vertex-by-vertex vertical compaction:* $x$-coordinates are fixed, integer $y$-coordinates vary independently preserving segment orientations (parallel to the original drawing) and drawing validity, allowing edge-direction reversals and new right-angle crossings.
  - *Objectives:* With fixed $\mathrm{width}(D) > 0$ and integer coordinates, order-compression gives $\min \mathrm{height}(D') = \lambda(D) - 1$ and $\min \mathrm{area}(D') = \mathrm{width}(D) \cdot (\lambda(D) - 1)$, so NP-completeness of VVVC-Path implies NP-hardness of minimizing rows $\lambda(D)$, height, and area.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

1. **Section 2 (NP membership):** Order-compressing the $k' \le \min(k, N)$ distinct integer $y'$-coordinates to $\{1, \dots, k'\}$ preserves all equalities, inequalities, strict orderings, edge orientations, and conditions (1)–(3), yielding a polynomial-bit witness checkable in $O(N^2)$ time. Sound.
2. **Section 3 (Betweenness $\leftrightarrow$ Non-Betweenness, Lemma 1):** Exhaustive 6-permutation check confirms $\min(x,z) < y < \max(x,z) \iff (y,z;x) \land (x,y;z)$ for distinct $x,y,z$. Polynomial-time reduction from Opatrný (1979) Betweenness (`[MS1]`) gives $n \ge 3$ and $m = 2|C_0| \ge 2$ Non-Betweenness triples of pairwise distinct elements. Sound.
3. **Section 4 (Path Drawing $D$):**
   - Window separation: $x_1 - 5 = 5 > 0$, $(x'_i - 1) - (x_i + 5) = 4$, $(x_{i+1} - 5) - (x'_i + 1) = 4$, $W - (x'_m + 1) = 9$; all $2m$ windows and all vertical-edge columns are pairwise disjoint.
   - Constraint gadget $B_i$ induces transposition $(a_i\; b_i)$ on the $n$ strands; mirror gadget $B'_i$ induces $(a_i\; b_i)$ again, so $B_i \cup B'_i$ induces the identity permutation.
   - Left caps (columns $-t$, $1 \le t \le \lfloor (n-1)/2 \rfloor$) and right caps (columns $W+t$, $1 \le t \le \lfloor n/2 \rfloor$) stitch the $n$ tracks into a single simple path $P_N$ from $(0, 1)$ to $(W, n)$ ($n$ odd) or $(0, n)$ ($n$ even), with $N = O(n + m)$ vertices on $[-\lfloor(n-1)/2\rfloor, 20m + 10 + \lfloor n/2\rfloor] \times [1, n+2]$.
   - Initial drawing validity (§4.4) checked across all rows $1, \dots, n+2$, all gadget columns, and both odd and even end-cap columns. Sound.
4. **Section 5.1 ($\Leftarrow$):** Given a Non-Betweenness solution $\pi : \{1, \dots, n\} \to \{1, \dots, n\}$, placing track $j$ and plateaus $P_i$ ($c_i = j$) on row $\pi(j)$ and all bridges on row $n+1$ satisfies all orientation and validity conditions (including at every cap column and at column $x_i$, where $p_i = (x_i, \pi(c_i))$ avoids the closed vertical segment between $(x_i, \pi(a_i))$ and $(x_i, \pi(b_i))$). Sound.
5. **Section 5.2 ($\Rightarrow$):**
   - Verified both non-equality rules (overlapping closed $x$-intervals of distinct maximal horizontal chains, and vertical-edge endpoints) and initial distinctness of $\pi(1), \dots, \pi(n)$ at $x = 0$, leaving unique row $d^* \in \{1, \dots, n+1\} \setminus \{\pi(1), \dots, \pi(n)\}$ (also proving $\lambda(D) \ge n+1$ at Step 1).
   - Verified all 8 induction steps (including the $n = 3$ edge case where $\{1, \dots, n\} \setminus \{a, b, c\} = \emptyset$, and $i = m$ right-end segment lengths): $Q_{i,1} = d^* \to P_i = \pi(c_i) \to D_i = d^* \to (H_{i,b}^R, H_{i,a}^R) = (\pi(b_i), \pi(a_i)) \to Q_{i,2} = d^* \to H_{i,c}^R = \pi(c_i)$, Non-Betweenness at $x_i$ via condition (2) on $p_i$, and mirror gadget $B'_i$ preserving all rows $\pi(1), \dots, \pi(n)$. Order-compressing $\{\pi(1), \dots, \pi(n)\}$ to $\{1, \dots, n\}$ solves the Non-Betweenness and Betweenness instances. Sound.

## 3. Verification Execution & Clean-Room Cross-Check

### Author Verifier (`verify.py`)
Command:
```bash
.venv/bin/python -B -W error -u targets/bannister-eppstein-simons-jgaa263-path-compaction/verify.py
```
Exit code: `0` (zero warnings). Verbatim stdout:
```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_attr=0 bad_names=0
BES12_VERIFY_OK lemma1_6/6 yes=3 no=2 odd_n5=PASS even_n6=PASS gadget_n4_k5=24/24(ok=16,fail=8) ALL_CHECKS_PASSED
```
Code review of `verify.py` confirmed exact agreement with `PROOF.md`'s construction and valid checking of conditions (1)–(3) and exact backtracking compaction solver.

### Independent Clean-Room Verification (`@audit-1`)
A clean-room Python implementation written directly from `PROOF.md` §4–5 (without importing `verify.py`) independently verified:
- Simple-path topology (exact walk from $(0,1)$ to $(W,n)$ for odd $n$ and $(0,n)$ for even $n$), initial $(n+2)$-row strict rectilinear validity, and $(n+1)$-row compaction validity for all $n \in \{3, 4, 5, 6, 7, 8\}$ and **every** choice of unused row $d^* \in \{1, \dots, n+1\}$.
- Exact equivalence across all $6$ ordered triples $(a, b, c)$ of $\{1, 2, 3\}$ and all $4! = 24$ row assignments $(\pi(1), \pi(2), \pi(3), d^*)$ (`144/144` exact matches with Non-Betweenness).

## 4. Non-Claims / Scope Check

Matches `TARGET.md` and `PROOF.md` accurately: settles NP-completeness of VVVC-Path (and NP-hardness of minimizing rows $\lambda(D)$, height, and area) for rectilinear (non-planar) path drawings with degree-2 collinear vertices, as permitted by §2.1 & §9 Fig. 17 of JGAA 263; explicitly does **not** claim inapproximability beyond NP-hardness, longest-edge/total-edge length, or planar-only initial drawings. Ready for Gate 3 independent novelty check (disjoint from Gate 2 watcher `watch-3`).
