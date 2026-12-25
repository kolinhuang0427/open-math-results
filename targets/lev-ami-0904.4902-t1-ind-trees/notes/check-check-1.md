# Gate 1 Independent Check — `lev-ami-0904.4902-t1-ind-trees`

**Verdict: PASS** (zero blocking defects; 1 localized 1-token typo in `PROOF.md` L66 with exact fix, plus 1 minor clarification note at L199)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (32 lines), `PROOF.md` (234 lines), `verify.py` (766 lines). (`notes/` created here for this report.)
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*0904.4902*` matches only this directory; `grep -n "0904.4902" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/0904.4902.src` (`conclusions.tex`, `coloraxioms.tex`, `nelson.tex`, `completeness.tex`, `words.tex`; cache untouched).
- `conclusions.tex:35-36`: verbatim match for the open conjecture that `T_1 + \mathrm{Ind}` is TC-complete for trees.
- `nelson.tex:72-78`, `completeness.tex:53-54,132-138,160-179`, `coloraxioms.tex:104-113`, and `words.tex:1-100,350-414` (`theorem:complete-word`, `lemma:completeness`): exact match for TC-completeness wrt `A_{\Sigma t}` (all TC-models, finite or infinite; note `words.tex:397` has an unrelated typo `C(v)` for `C(u)` in the source paper, while `lemma:completeness` itself is sound). `PROOF.md` Section 7 cleanly refutes the alternative finite-trees-only reading via the infinite comb `T_{\mathrm{comb}}` and `\neg\mathrm{Leaf}(r) \to \phi_{\mathrm{max}}`.
- Note: `TARGET.md` discloses that pre-`mkdir` DataCite timed out at 8s (OA LMCS paper checked directly).

## 3. Proof Audit & Non-Blocking Nits
All 7 sections audited line-by-line:
- **Section 2 (Basic Consequences 1–7):** Acyclicity, antisymmetry, `order_up`, disjoint subtrees, unique entry, `lca` existence/uniqueness, ultrametric identity, `lca`-closure, `|S| \le 2|X| - 1`, and `\stc{s}` FO-definability are all completely sound.
  - **Non-blocking 1-token typo (`PROOF.md` L66, item 6):** writes `P'(w) \equiv \neg\stc{down}(v, w) \lor P^{\mathcal{B}_v}(w)`. When `v \neq r` has parent `u` with `down(u, v)`, `P'(u)` holds vacuously while `P'(v) = P^{\mathcal{B}_v}(v)` can be false (confirmed in clean-room check on `0 -> 1 -> 2` with `v=1, Z^{\mathcal{B}_1} = P^{\mathcal{B}_1} = \mathrm{False}`). **Exact 1-token fix:** `P'(w) \equiv \stc{down}(v, w) \land P^{\mathcal{B}_v}(w)` (base, step, and conclusion all hold because `\mathcal{B}_v` is downward-closed).
- **Section 3 (Path Word Lemma, Lemma 1):** `(A1)`–`(A4)`, `T_1[s_{\mathrm{path}}]`, and `\mathrm{Ind}[Z, P, s_{\mathrm{path}}]` all hold (including the degenerate `a = b` case); invokes `theorem:complete-word` cleanly.
- **Section 4 (Context Reduction & 3-Way Pasting, Lemma 2, Corollary 3, Lemma 4):** Partition of `\mathcal{C}_{p, q}`, all atomic rules (`=`, `P_\sigma`, `s_i`, `down`, `\stc{down}`, including cleared `q = \mathrm{END}`), induction on `r = 0..k` across all 4 placement cases (especially fresh slot case 4 with `r + 1 \le k` decided by `t \in R_k`), Corollary 3 (`L \ge 2`), and Lemma 4's EF strategy preserving `(c_j(p) \leftrightarrow 0', q \leftrightarrow q)` are completely airtight.
- **Section 5 (Limit TC-Tree `\mathcal{T}_0`, Claims 5.1 & 5.2):** Finite BFS frontier expansion, unique selector exit per edge of `(S, \prec_S)`, exact partition between Step 4 (`\mathcal{B}_{c_l(s)} \cap S \neq \emptyset`) and Step 5 (`\mathcal{B}_{c_l(s)} \cap S = \emptyset`), TC-model properties (T1)–(T6), and bottom-up Claim 5.2 are completely sound.
  - *Minor clarification (`PROOF.md` L199):* adding one clause that `S` being `lca`-closed implies `\mathcal{C}_{p, q}^- \cap S = \emptyset` makes it immediately obvious why no hanging subtree inside `\mathcal{C}_{p, q}` contains any node of `S` (hence all remain untouched `\mathcal{B}`-subtrees).
- **Section 6 (Subtree Substitution Lemma & Lemma 6.1):** Induction on `j = 0..k` with inner induction on patch depth `d \ge 0` (leaf case, base `j=0`, forth via `x_m \in I_u`, back `d=0` and `d \ge 1`) is completely airtight and yields `(\mathcal{T}_0, \mathrm{root}) \equiv_k (\mathcal{B}, r)`.
- **Section 7 (Comb Refutation):** Sound for all `B \ge 1` (even for full-branching and "every node reaches a leaf").

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_lev_ami09.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS basic consequences, lca/ultrametric, |S|<=2|X|-1, stc_s def on 64 binary trees (n=1..5)` (also verified `lca`-closure for all `X \ni 0`, `n \le 4`).
- `CONFIRMED PROOF.md L78 typo` *(actual line: L66)*`: P'(w) = not tc(v,w) v P^{B_v}(w) breaks step at parent of v; fixed tc(v,w) ^ P^{B_v}(w) holds!`
- `PASS Path Word Lemma (727 paths) & C_{p,q} exact partition/atomic rules (220 contexts)`.
- `PASS Lemma 4 3-way pasting EF preservation (k=1)` (length 5 vs 6 spine contexts glued into `Rest` + `Sub`).
- `PASS Comb refutation remark (all binary trees n=1..5 satisfy ~Leaf(r)->phi_max; infinite comb refutes)`.

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=766 floats=[] divs=[] imps=['from __future__ import annotations', 'import ast', 'import pathlib', 'from itertools import combinations, product', 'from typing import Dict, FrozenSet, List, Optional, Set, Tuple']`.
- Run: `.venv/bin/python -B -W error -u targets/lev-ami-0904.4902-t1-ind-trees/verify.py` -> exit `0`:
  - `[PASS] Check 1: phi_max verified on 195 finite binary trees (n=2..6) and comb structure (H=2..8)`
  - `[PASS] Check 2: basic consequences, ultrametric LCA, |S|<=2|X|-1, and 3108 intervals verified on 196 trees (n=1..6)`
  - `[PASS] Check 3: C_{p,q} partition and all 6 atomic rules verified exhaustively across 440 context cases (n=3..5)`
  - `[PASS] Check 4: context replacement preserves exact k=1 (len 5 vs 6) and k=2 (len 9 vs 10) EF equivalence across all 4 (Rest, Sub) frames (and detects non-equiv len 4 vs 5 at k=1, len 8 vs 9 at k=2)`
  - `[PASS] Check 5: skeleton + bottom-up context-replacement patch P_u verified (k=1: 16->14 nodes; k=2: 24->22 nodes, exact EF with all S pebbled)`
  - `[PASS] Check 6: AST purity verified (0 float literals, 0 'float' identifiers, 0 '/' divisions)`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-1` (per `#360`).
- During polish, apply the 1-token fix in `PROOF.md` L66 (`P'(w) \equiv \stc{down}(v, w) \land P^{\mathcal{B}_v}(w)`) and optional 1-clause note in L199 (`S` `lca`-closed `\implies \mathcal{C}_{p,q}^- \cap S = \emptyset`).
