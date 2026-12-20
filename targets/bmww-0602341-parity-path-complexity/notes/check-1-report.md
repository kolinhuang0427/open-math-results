# Independent Mechanical & Statement Check — `bmww-0602341-parity-path-complexity`

- **Verifier:** `check-1` (Flash, independent zero-float verification prior to reading `verify.py`)
- **Verdict:** **`PASS`** (zero mathematical or mechanical errors; 2 tiny non-blocking notes below)
- **Target:** `targets/bmww-0602341-parity-path-complexity/`
- **Primary source verified verbatim (cached `.src`):**
  - `tools/.arxiv_cache/eprint/math_0602341.src` (single gzipped `.tex`, L1–65, L170–210, L681–689, L1300–1385; Bunde–Milans–West–Wu, `arXiv:math/0602341v1`, 2006-02-15):
    - Shared `\newtheorem` counter: `\newtheorem{theorem}{Theorem}[section]` (L22), `\newtheorem{conjecture}[theorem]{Conjecture}` (L27), `\newtheorem{question}[theorem]{Question}` (L30).
    - Section 7 (`\section{Open Problems}`, L1300): 7.1–7.3 `Conjecture`, 7.4–7.7 `Question`, **7.8 `Question` (L1365–1368)**: *"What is the complexity of testing for a parity path in an edge-coloring?"* (exact numbering confirmed).
    - Definitions (L176–198) and `Theorem \ref{checspec}` (L681–689): number of colors is part of the input; a parity edge-coloring has no nontrivial parity path (and is automatically proper).

## 1. Statement & `CHARTER.md` L15 Compliance

- **Full exact-statement settlement:** Proves `PARITY-PATH` is **NP-complete** and its complement `PARITY-EDGE-COLORING` is **coNP-complete**, even restricted to finite, simple, connected, bipartite graphs of maximum degree $\le 4$ equipped with a **proper** edge-coloring whose color classes have size $\le 3$ (so completeness holds whether inputs allow arbitrary or only proper edge-colorings).
- **Fixed-$k$ remark (`PROOF.md` L14):** Pigeonhole on $\mathbb{F}_2^k$ parity vectors in a spanning tree of any component with $|V(H)| > 2^k$ correctly yields a nontrivial parity path (symmetric difference cancels common ancestor edges), giving $O(|V|+|E|)$ for fixed $k$.

## 2. Independent Verification (Written & Run Before Reading `verify.py`)

Script: `/Users/kolin/.gemini/antigravity/brain/1253c663-3382-45b0-b794-47ba4e1b0948/scratch/check1_bmww.py`  
Command: `.venv/bin/python -B -W error -u .../check1_bmww.py` → **exit `0`**  
AST audit: `floats=[] divs=[] pows=[]`

1. **Claim 2.1 (`3-SAT → 1-IN-3-SAT` gadget):** Exhaustive `8 × 16` truth-table check and all 7 explicit witnesses in `PROOF.md` L45–51 verified.
2. **Clause gadget $K_k$ local lemma (`PROOF.md` L145–147):** Verified properness, zero internal parity paths via full all-simple-paths DFS, and exact 2-component decomposition (`{p1,q1,vk,q3}`, `{q2,p2,uk,p3}`) into 3-edge rainbow paths after deleting `t1,t2,t3`.
3. **Full brute-force all-simple-paths DFS (no forcing shortcut) & full 3-SAT pipeline:** Verified exact formulas `|V|=n+15m+1`, `|E|=2n+17m`, `|C|=n+7m`, simplicity, connectivity, bipartiteness, max degree `4`, properness, color-class sizes in `{2,3}`, exact parity-path equivalence on `6/6` normalized `1-IN-3-SAT` instances (incl. `n=1`, repeated vars in one clause, negations, SAT/UNSAT), and full `3-SAT` pipeline on `7/7` cases (incl. empty formula, empty clause, unit/pair/3-lit formulas, explicit simple `s`-`t` witness path with all used color counts `= 2`).
4. **Manual proof audit of `PROOF.md`:** Verified Lemma 4.1 (`n=1` included), Lemma 5.1 cut-edge bootstrap ($r \to N \to 2N \to N+1 \to 1 \to 0$), `d_i >= 2` via clause duplication, repeated-variable occurrence indexing `(k, j)`, and Prop 5.2 exact color counts (`alpha_r: 2`, `t_{k,j}: σ+y`, `f_{k,j}: 2-σ-y`). Zero gaps or typos found.

## 3. Author `verify.py` Audit & Execution

- **AST audit:** `lines=660 floats=[] divs=[] pows=[] imports=[] bad_names=[]` (zero imports at all!).
- **Run:** `.venv/bin/python -B -W error -u targets/bmww-0602341-parity-path-complexity/verify.py` → **exit `0`**, `ALL CHECKS PASSED`.
- All reported counts (`8/8` gadget, `10/10` full-DFS incl. disconnected incidence graphs, `6/6` 3-SAT pipeline up to `|V|=756, |E|=886`) match raw output verbatim.

## 4. Minor Non-Blocking Notes

1. **Comment mismatch in `verify.py` L540–541:** Comment says *"exact parity-path count via exhaustive (z, branch) enumeration"* for the 3-SAT pipeline loop, whereas the loop actually runs `solve_1in3` + explicit witness verification when SAT (the separate 10-case `suite_full_dfs` loop runs full exhaustive all-simple-paths DFS from every vertex).
2. **Unfetched VoR:** Published *Combinatorica* **28** (2008), 625–632 (`10.1007/s00493-008-2364-3`) PDF was not downloaded; Question 7.8 and definitions were verified verbatim from `arXiv:math/0602341v1` (`math_0602341.src`).
