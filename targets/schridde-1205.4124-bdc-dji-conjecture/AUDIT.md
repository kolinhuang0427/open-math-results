# Blind Adversarial Audit — `targets/schridde-1205.4124-bdc-dji-conjecture`

**Auditor:** `audit-2` (blind audit; inspected only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-3.md`, and the primary arXiv source `1205.4124v1`).
**Round 1 Verdict:** `FAIL — REPAIRABLE` (core math 100% sound; 4 alignment/citation fixes requested).
**Round 2 Verdict:** **`PASS`** (all 4 Round 1 fixes verified verbatim; zero-float `verify.py` and AST check pass cleanly).

---

## Round 2 Verification Addendum

All four Round 1 items were repaired cleanly by `scout-1`:
1. `PROOF.md` L116 and `verify.py` L12, L178, L182 now accurately describe `M_4` as connected (two $4$-cycles joined by bridge edge $\{0', 2\}$), cite $A_4 = J_2 \oplus J_2$ for the disconnected test, and accurately describe `MW` without an unimplemented bijection claim.
2. `PROOF.md` L34 explicitly cites Eric H. Kuo (2004, *TCS* 319(1–3):29–57, `arXiv:math/0304090`) and delineates classical Kuo condensation from the new full settlement of Conjecture `tMain` (Part I mod-$p$ across all 3 cyclic orders, Part II disproof for all primes $p > 2$ via $A_3$, and Part III algebraic diagnosis of Schridde's examples).
3. `PROOF.md` L102 explicitly notes that reflecting $(x, y) \mapsto (x, 4 - y)$ puts $(0', 2', 2, 0)$ into the exact clockwise cyclic order of `schridde.tex` L236 and L1296.
4. `PROOF.md` L7 explicitly notes the transpose equivalence $A \leftrightarrow A^\top$ to `schridde.tex` L194–196 and that symmetric $A_3, A_4$ coincide verbatim under both conventions.
5. Re-ran `.venv/bin/python -B -W error -u targets/schridde-1205.4124-bdc-dji-conjecture/verify.py` → `ALL CHECKS PASSED (ZERO FLOATS)`; AST inspection confirms `AST_BAD: []` (zero `float`/`complex`/`ast.Div`/`pow`).

Ready for Gate 3 independent pre-publication novelty check (`watch-1`, including `api.figshare.com` and live `arxiv_fetch.py --no-cache`).

---

## Round 1 Audit Record (Archived)

---

## Executive Assessment

The **core mathematics is 100% SOUND and complete**:
- **Exact statement match (`CHARTER.md` L15):** Settles both Part I (proved TRUE unconditionally for all weighted/unweighted graphs, all primes $p > 2$, and all three cyclic orders on $\partial D$) and Part II (disproved for every prime $p > 2$ via the $3$-vertex unweighted symmetric matrix $A_3$, whose exact integer signature is $(1, 1, 2, 1, 1, 1)$ and whose BDC admits a crossing-free straight-line `extendable` embedding on $[0, 4]^2$), and diagnoses Schridde's specific examples $(1,2,2,2,2,2)_3$ and $(1,2,2,2,1,1)_3$ (Part III). Note that Schridde's paper explicitly uses self-loops (e.g., `schridde.tex` L324–352, L386–388, L647–676) and overlapping input/output vertices in $\mathfrak{G}$ (e.g., Valiant's XOR-gadget at L419 with $(i_1, o_1) = (1, 4), (i_2, o_2) = (4, 1)$), so $A_3$ satisfies every convention of Conjecture `tMain` verbatim.
- **Theorem 2 (Weighted Bipartite Kuo Condensation) & Theorem 1 proof:** Every step of the alternating-path involution, bipartite parity, non-crossing case analysis, and $\mathbb{Z}/p\mathbb{Z}$ zero-count deduction holds up cleanly (including for disconnected graphs and arbitrary commutative-ring / integral-domain weights). Independently verified the explicit bijections $\Phi_1, \Phi_2$ (Case 1) and $\mathcal{C} \to \mathcal{A}_1, \mathcal{B} \to \mathcal{A}_2$ (Case 3) directly on $A_3$, `MW`, `M4`, and disconnected $A_4$.
- **Zero-float `verify.py`:** Runs cleanly (`exit 0`, `ALL CHECKS PASSED (ZERO FLOATS)`), with zero `float`/`complex`/`ast.Div`/`pow` nodes in AST inspection.

Before `PASS`, please apply **four quick factual-alignment and citation repairs** (no mathematical structure changes):

---

## Required Repairs

1. **`PROOF.md` L115 vs `verify.py` L12, L171–183 factual mismatches:**
   - `PROOF.md` L115 describes `M_4` in `verify.py` as *"a disconnected $4$-vertex matrix $M_4$"*, whereas `verify.py` L173 sets `M4[0][2] = 1`, making $\mathrm{BDC}(M_4)$ **connected** (all $8$ vertices lie in a single component: two $4$-cycles joined by the bridge edge $\{0', 2\}$; `verify.py` L178 also inaccurately calls the attached $4$-cycle a *"2-node chain"*). Either fix `PROOF.md` L115 & `verify.py` L178 to describe `M_4` accurately as connected (noting that $A_4 = J_2 \oplus J_2$ in step 4 tests the disconnected case, or also set `M4[0][2] = 0` / add a weighted disconnected test).
   - `verify.py` L12 & L182 claim a *"direct matching-pair bijection check"*, whereas L184–192 only checks the numerical permanent identity `r1 * r2 + r5 * r6 == r3 * r4`. Either update the docstring/comment at L12 & L182 or add the ~20-line explicit matching-pair swap bijection check on `MW`/`A3` to match the claim.

2. **Explicit Kuo (2004) citation & novelty delineation (`PROOF.md` §1–§2; Gate 2 audit note in `notes/novelty-gate2-watch-3.md` L32):**
   - Explicitly cite Eric H. Kuo (2004), *"Applications of Graphical Condensation for Enumerating Matchings and Tilings"*, *Theoretical Computer Science* 319(1–3):29–57 (`arXiv:math/0304090`), clearly noting that Theorem 2 is the self-contained weighted form of Kuo's classical planar bipartite graphical condensation (which Schridde 2012 did not cite), while the new contribution here is applying all three cyclic-order cases over $\mathbb{Z}/p\mathbb{Z}$ to settle Part I of `tMain`, refuting Part II for every prime $p > 2$ via $A_3$, and algebraically diagnosing Schridde's connectable-only examples $(1,2,2,2,2,2)_3$ and $(1,2,2,2,1,1)_3$.

3. **Explicit orientation note for `schridde.tex` L236 (`PROOF.md` L101):**
   - `schridde.tex` L236 defines boundary *order* in the **clockwise** direction, whereas `PROOF.md` L101 verifies corners $(0', 2', 2, 0)$ in **counterclockwise** order. Add a 1-clause note that reflecting the straight-line embedding across $y = 2$ (i.e., $(x, y) \mapsto (x, 4 - y)$) yields exact **clockwise** cyclic order $(0', 2', 2, 0) = (i'_1, i'_2, o_2, o_1)$ on $[0, 4]^2$ (matching `schridde.tex` L236 & L1296 verbatim).

4. **Notation alignment note for $A^I_O$ (`PROOF.md` L5–7 vs `schridde.tex` L194–196):**
   - `schridde.tex` L196 defines $A^{i_1, \dots, i_k}_{o_1, \dots, o_k}$ by deleting **columns** $i_1, \dots, i_k$ and **rows** $o_1, \dots, o_k$ (matching top-right block $A$ of $\begin{pmatrix} 0 & A \\ A^\top & 0 \end{pmatrix}$ where row $v \in L_{\text{vtx}}$ connects to column $u' = n + u \in R_{\text{vtx}}$), whereas `PROOF.md` L5–7 deletes **rows** $I$ and **columns** $O$ (with edge $\{u', v\} = A_{u, v}$). This differs only by the harmless transpose $A \leftrightarrow A^\top$ (and both $A_3$ and $A_4$ are symmetric, so all signatures and BDCs are identical under both conventions); add a 1-sentence parenthetical at L7 noting this transpose equivalence to `schridde.tex` L194–196.

---

## Verification Executed

- Re-ran `.venv/bin/python -B -W error -u targets/schridde-1205.4124-bdc-dji-conjecture/verify.py` → exit `0`, `ALL CHECKS PASSED (ZERO FLOATS)`.
- AST check on `verify.py`: zero `float`/`complex` literals, zero `ast.Div`, zero `float`/`complex`/`pow` calls.
- Independent Python script (`audit_schridde.py`) verified:
  - Explicit matching-pair bijections $\Phi_1, \Phi_2$ (Case 1) on $A_3, \mathrm{MW}$ and $\mathcal{C} \to \mathcal{A}_1, \mathcal{B} \to \mathcal{A}_2$ (Case 3) on $M_4, A_4$ (disconnected);
  - Connectivity of $\mathrm{BDC}(M_4)$ (`8/8` vertices connected, confirming `PROOF.md` L115 mismatch);
  - Exact signatures of $A_3$ and $A_4$ under `schridde.tex` L196 column/row deletion convention;
  - Strict clockwise corner order $(0', 2', 2, 0)$ of the reflected $A_3$ embedding.
- Checked primary source `tools/.arxiv_cache/eprint/1205.4124v1.src` (`schridde.tex` L194–239, L419–685, L1291–1635) verbatim.
