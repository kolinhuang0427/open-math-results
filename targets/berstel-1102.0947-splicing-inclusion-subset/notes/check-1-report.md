# `check-1` Report: `berstel-1102.0947-splicing-inclusion-subset`

**Verdict: `PASS`** (with explicit `CHARTER.md` L15 scope flag for the Pro auditor and 5 minor non-blocking wording/code notes)

- **Target:** `arXiv:1102.0947v1` (`cs.FL`, 2011-02-04; *Theoretical Computer Science* **436**:2–22, 2012, `doi:10.1016/j.tcs.2012.03.008`), Jean Berstel, Luc Boasson, and Isabelle Fagnot, *"Splicing systems and the Chomsky hierarchy"*, §3 *A decision problem*, Remark (`splicing.tex`, lines 718–723; also §1, lines 334–337).
- **Files checked:** `TARGET.md`, `PROOF.md`, `verify.py`, and primary source `tools/.arxiv_cache/eprint/1102.0947.src` (`splicing.tex`). None of the author's files were modified.

## 1. Primary Statement & `CHARTER.md` L15 Check

- **Verbatim match:** Extracted `splicing.tex` directly from `tools/.arxiv_cache/eprint/1102.0947.src`. Both the §3 Remark (`\begin{rema}`: *"The inclusion problems, for both inclusions, i.e., the problem of deciding whether $\langf{{\cal S}} \subseteq K$ or whether $K\subseteq\langf{{\cal S}}$ (resp. $\langc{{\cal S}} \subseteq K$ or $K\subseteq\langc{{\cal S}}$) are still open."*) and §1 (*"It is decidable, given a circular splicing language and a regular language, whether they are equal. The corresponding inclusion problems are still open."*) match `TARGET.md` L16–20 verbatim. The flat and circular splicing definitions in `PROOF.md` L23–28 match `splicing.tex` §2.1–2.2.
- **Note on VoR:** The published Elsevier VoR (*TCS* **436**:2–22, 2012) is paywalled and was not opened; verification used `arXiv:1102.0947v1`.
- **`CHARTER.md` L15 flag for Pro auditor:** The Remark lists four inclusion problems in one sentence ($\mathcal{L}_F(\mathcal{S}) \subseteq K$, $K \subseteq \mathcal{L}_F(\mathcal{S})$, $\mathcal{L}_C(\mathcal{S}) \subseteq K$, $K \subseteq \mathcal{L}_C(\mathcal{S})$). `TARGET.md` L22–24 and `PROOF.md` L5–7 explicitly restrict the claim to the two **subset-inclusion** problems $\mathcal{L}_F(\mathcal{S}) \subseteq K$ and $\mathcal{L}_C(\mathcal{S}) \subseteq K$ (both $\Pi^0_1$-complete, even for fixed $A, R, K$ and a single varying non-donor word $[A^n a_0]$), honestly stating that the two reverse-inclusion problems $K \subseteq \mathcal{L}_F(\mathcal{S})$ and $K \subseteq \mathcal{L}_C(\mathcal{S})$ are **not** settled here. The Pro auditor should explicitly rule on whether splitting out the two subset-inclusion problems satisfies `CHARTER.md` L15.

## 2. Independent Exact-Arithmetic Verification

Before reading the author's `verify.py`, I wrote an independent pure-stdlib zero-float implementation from the definitions in `PROOF.md` and `splicing.tex`:
`/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_berstel.py`

Executed with `.venv/bin/python -B -W error -u`: **exit `0`**. Exact output:

```text
[PASS] DEC1-empty-loop: rules=1858, visited=2000, circ_ok=100, saw_H=False, expect_halt=False
[PASS] DEC1-pos-then-DEC2-loop: rules=3080, visited=2000, circ_ok=100, saw_H=False, expect_halt=False
[PASS] ALL4-halts-BFS: rules=5344, visited=2000, circ_ok=100, saw_H=False, expect_halt=True
[PASS] ALL4-halts-trace trace reached H in 293 steps (len=296)
[PASS] ALL4-loop-noH: rules=5372, visited=3000, circ_ok=100, saw_H=False, expect_halt=False
[PASS] EVEN-n1-noH: rules=4339, visited=3000, circ_ok=100, saw_H=False, expect_halt=False
[PASS] EVEN-n2-halts trace reached H in 449 steps (len=454)
[PASS] DEC2-c2=1-noH: rules=2408, visited=2500, circ_ok=100, saw_H=False, expect_halt=False
[PASS] DEC2-c2=2-halts trace reached H in 401 steps (len=406)
[PASS] Self AST audit clean: floats=0, divs=0
ALL INDEPENDENT CHECK-1 BERSTEL SUITES PASSED
```

Every BFS verified exact circular-vs-flat splicing bijection (`circ_ok=100`) on 100 visited words per machine, and traces confirmed halting on `ALL4-halts`, `EVEN-n2`, and `DEC2-c2=2` with zero false `H` on non-halting instances.

## 3. Author `verify.py` Execution & AST Audit

Executed `.venv/bin/python -B -W error -u targets/berstel-1102.0947-splicing-inclusion-subset/verify.py`: **exit `0`** (`32s`). Exact output:

```text
[PASS] BFS+CIRC M8 (immediate DEC1=0, DEC2=0 -> HALT): words=3000, circ_bijection=80, halt=True, rules=4107
[PASS] BFS+CIRC M1 (INC1, DEC1+ -> HALT): words=1094, circ_bijection=80, halt=True, rules=3674
[PASS] TRACES M2 (all 4 branches -> HALT): modes=4, rules=12107, halt=True
[PASS] TRACES M3 (non-halting loop, all 4 branches): modes=4, rules=10006, halt=False
[PASS] TRACES M5 (init_c1=3, self-loop DEC1 & DEC2 -> HALT): modes=4, rules=5344, halt=True
[PASS] TRACES M_even(n=0): modes=3, rules=4353, halt=True
[PASS] TRACES M_even(n=1): modes=3, rules=4353, halt=False
[PASS] TRACES M_even(n=2): modes=3, rules=4353, halt=True
[PASS] TRACES M_even(n=3): modes=3, rules=4353, halt=False
[PASS] TRACES M_even(n=4): modes=3, rules=4353, halt=True
[PASS] AST_ZERO_FLOAT_AND_TRUEDIV_OK
ALL BERSTEL-1102.0947 VERIFICATIONS PASSED (6/6)
```

External AST audit of `verify.py`:
`lines=1061 floats=[] divs=[] imports=[(20, ['ast']), (21, ['deque'])] bad_names=[989]`
- Zero `float` or `complex` constants, zero `ast.Div`.
- `bad_names=[989]` is solely `isinstance(node.value, float)` inside `verify_ast_clean()` (line 989).

## 4. Minor Non-Blocking Notes

1. `PROOF.md` L86 writes `$q_\tau \notin \{], B, p_a, p_b\}$` while L85 defines $\mathcal{R}_{C_2}$ using `$u_a, u_b$` (whose first symbols are $p_a, p_b$). `verify.py` L110 uses `u_a, u_b`, matching L85.
2. `PROOF.md` L298 says *"Apply (J) to reach $[C_1^{(t)} u_a \mathbf{a}_{\mathsf{probe}(q_t)} u_b C_2^{(t)}]$"*, omitting the intermediate mention of `(B)` (since `(J)` reaches $\mathbf{b}_{\mathsf{probe}(q_t)}$ and `(B)` completes the return to $\mathbf{a}_{\mathsf{probe}(q_t)} u_b$).
3. `verify.py` L888–894 (`check_invariant`) checks `c1[i - 1] in ("A", "U", "P", "F", "E")` when `c1[i] == "P"` (and mirror for `c2`), which is slightly weaker than `PROOF.md` L234–236 because it does not separately forbid a stale `F`/`E` immediately left of `P` (the proof argument in `PROOF.md` L271–280 handles this via $\mathcal{L}^{\mathrm{pr}}_1$ excluding $y_\tau, z_\tau, B$).
4. `verify.py` L983–998 (`verify_ast_clean`) checks `float` constants and `ast.Div` but omits `complex` constants and `ast.Pow`; the external AST check above confirms neither `float` nor `complex` constants exist.
5. `PROOF.md` L17 writes `$I_0 = \{[A^n a_0]\}$`, matching $\mathbf{a}_{\mathsf{main}(q_0)}$ under the indexing convention $\mathsf{main}(q_0) = 0$.

*(Update: notes 1 and 2 above were fixed in `PROOF.md` L86 and L298 after the initial check.)*
