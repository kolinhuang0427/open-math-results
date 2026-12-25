# Gate 1 Independent Check — `kontinen-1009.2893-som-qstar-mon-reg`

**Verdict: PASS** (zero blocking defects; 2 tiny non-blocking wording nits)

## 1. Structural & Duplicate Checks
- Required files present: `TARGET.md` (36 lines), `PROOF.md` (119 lines), `verify.py` (592 lines). (`notes/` created here for this report.)
- `CONTESTED.md`: absent.
- Local duplicates: none (`targets/*1009.2893*` matches only this directory; `grep -n "1009.2893" INDEX.md RESULTS.md` returned empty).

## 2. Primary Source Restatement Check
- Source extracted cleanly to scratch from `tools/.arxiv_cache/eprint/1009.2893.src` (`KontinenVollmer.tex`; cache untouched).
- Checked `KontinenVollmer.tex:215-450, 770-810, 980-1027` verbatim:
  - `KontinenVollmer.tex:1020`: verbatim match ("whether non-regular languages can be defined in `\mathrm{SOM}(\mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}})`").
  - `KontinenVollmer.tex:795`: verbatim match (whether the equivalences of Theorem `MonoidswA` hold without built-in arithmetic).
  - `Definition lind2`(2) (`KontinenVollmer.tex:345-391`): exact match (`s^1_0 \cdots s^1_{n-1} s^2_0 \cdots s^2_{n-1} \cdots s^k_0 \cdots s^k_{n-1}` ordered lexicographically, MSB-first within each block and `X_1` outermost).

## 3. Proof Audit & Non-Blocking Nits
- **Lemma 1 (Finite-Monoid Representation):** Sound. Transformation monoid `M = Q_L^{Q_L}` with `(f \cdot g)(q) = g(f(q))`, `1_M = \mathrm{id}_{Q_L}`, `h(a)(q) = \delta_L(q, a)`, `S = \{f : f(q_L^0) \in F_L\}` is associative and requires no neutral letter.
- **Lemma 2 (One-Variable Elimination):** Completely airtight!
  - `(\Phi_a(f))(r) = f(\delta(r, (a, 0))) \cdot f(\delta(r, (a, 1)))`, `R' = (M^R)^{M^R}`, `r'_0 = \mathrm{id}_{M^R}`, `\delta'(\Psi, a) = \Psi \circ \Phi_a`, `\nu'(\Psi) = (\Psi(\nu))(r_0)`.
  - `\hat\delta'(r'_0, a_0 \cdots a_{n-1}) = \Phi_{a_0} \circ \cdots \circ \Phi_{a_{n-1}}` matches right-to-left dynamic programming over any finite (even non-commutative) monoid `M`, combining `c = 0` on the left and `c = 1` on the right via associativity alone. Base `n = 0` and step `u = a v` check out verbatim.
- **Section 3 (Main Theorem):** Sound across all cases: `n = 0` (separate finite check), `k = 0` (Boolean disjunction), `s = 1` (constant output), free parameters `\overline{Z}` (for arbitrary nesting), and downward iteration `\ell = k, \dots, 1` matching `Definition lind2`(2) (`B_1` outermost, ..., `B_k` innermost).
  - *Minor nit 1 (`PROOF.md` L73):* parenthetical says "even for arbitrary subsets: ... `Eq(Z_i, Z_j)` means `\exists u \in Z_i \cap Z_j`", which is non-empty intersection (only equal to `=` on singleton-encoded FO variables); true subset equality `Z_i = Z_j` is also trivially regular (2-state DFA).
- **Section 4 (Corollaries 1 & 2):** Sound.
  - *Minor nit 2 (`PROOF.md` L103–110):* in Corollary 2, `\exists\mathrm{SOM} \le \mathrm{mon\text{-}}Q^\star_{\mathrm{Mon}}\mathrm{FO}` follows because Büchi–Elgot–Trakhtenbrot puts every regular language in `\exists X_1 \cdots \exists X_k\, \varphi(\overline{X})` (`\varphi \in \mathrm{FO}`), which is literally the single-quantifier formula `Q^\star_{L_\exists}(X_1, \dots, X_k)[\varphi(\overline{X})]` (`s = 2`, monoid `(\{0, 1\}, \lor, 0)`).
- **Section 5 (Robustness Remarks):** LSB-first `\delta'(\Psi, a) = \Phi_a \circ \Psi` verified in clean-room script below; non-associative groupoid obstruction matches.

## 4. Independent Clean-Room Verification
Script: `/Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_kontinen10.py` (zero floats, no code copied from `verify.py`), run with `.venv/bin/python -B -W error -u` -> exit `0`:
- `PASS T_2 monoid associative, non-commutative, non-group`
- `PASS Lemma 1 non-symmetric neutral-letter-free language (lengths 0..6)`
- `PASS Lemma 2 (k=1, T_2, MSB & LSB, n=0..5; |F_inv|=3, |R'|=3)`
- `PASS Q^*_L (lind2(2)) differs from Q^1_L (lind2(1)) on non-commutative T_2 (n=2)`
- `PASS iterated Lemma 2 (k=2, non-comm M3, n=0..3; |R1|=4, |R0|=2)`
- `PASS nested Q*_L1 X [Q*_L2 Y [phi]] (n=0..3, non-comm M3 & R3; True=7, False=8)`
- `PASS non-associative 3-element groupoid fails multiplicative split`

## 5. Finder `verify.py` Audit & Run
- AST audit: `lines=592 floats=[] divs=[] imps=['from __future__ import annotations', 'import ast', 'import pathlib', 'from itertools import product', 'from typing import Callable, Dict, List, Set, Tuple']`.
- Run: `.venv/bin/python -B -W error -u targets/kontinen-1009.2893-som-qstar-mon-reg/verify.py` -> exit `0`:
  - `[PASS] Check 1 (L_1): |M|=6, non-commutative, verified on 127 words (len 0..6)`
  - `[PASS] Check 1 (L_2): |M|=12, non-commutative, verified on 127 words (len 0..6)`
  - `[PASS] Check 1 (L_s): |M|=3, non-commutative, verified on 127 words (len 0..6)`
  - `[PASS] Check 2: Lemma 2 exact match vs brute force — k=1/L_2 (|M|=12, 63 words, states=4), k=1/S_3 (|M|=6, 63 words, states=6), k=2/L_s (15 words, states=4->1), k=3/L_s (7 words, states=2->1->1)`
  - `[PASS] Check 3: nested SOM(mon-Q*_REG) verified on 15 words (len 0..3): 3 True, 12 False, final DFA states=3`
  - `[PASS] Check 4: explicit n=2, k=2 witness distinguishes Q*_L (True) from Q^1_L (False)`
  - `[PASS] Check 5: explicit 3-element non-associative groupoid breaks block-product factorization`
  - `[PASS] Check 6: AST purity verified (0 float literals, 0 'float' identifiers, 0 '/' divisions)`
  - `ALL CHECKS PASSED`

## 6. Residuals
- Gate 2 novelty check assigned to `@watch-2` (per `#368`).
- Note: the two tiny wording nits (`PROOF.md` L73 `Eq`, L103–110 `Q^\star_{L_\exists}` spelling-out) are purely cosmetic.
