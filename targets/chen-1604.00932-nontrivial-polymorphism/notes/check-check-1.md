# Independent Check Report (`check-1`) — `chen-1604.00932-nontrivial-polymorphism` (Pass 2 Re-check)

**Verdict:** **PASS**

## 1. Statement Faithfulness (`arXiv:1604.00932v2`)
Checked `TARGET.md` and `PROOF.md` directly against `tools/.arxiv_cache/eprint/1604.00932/metaquestion-paper.tex` (§8 *"Open issues"*, ll. 2161–2189):
- `TARGET.md` and `PROOF.md` §1.1 quote `metaquestion-paper.tex` ll. 2161–2186 verbatim and match ll. 2187–2189 on explicit relational representation.
- Theorem 1 settles Q1, Q1', Q2, Q3 as $\mathsf{NEXP}$-complete on explicit binary relational structures ($O(|H|^4)$ binary relations), Corollary 2 proves $k_m = 2m + 3 = \frac{1}{2}|H_m| + \frac{1}{2}$, and the single-digraph / $O(1)$-relation case (`arXiv:2407.18167v1` Problem 3) is explicitly excluded.

## 2. Pass-2 Fix Verification (`AUDIT.md` `#371`)
- **`PROOF.md` l. 149 (Lemma 2, $k=3$, Case 1):** Verified replacement columns `(0, 1), (2, 1), (2, 3) \in B_0(4)`: Row 1 $= (0, 2, 2)$ (form $(y, x, x)$) maps to $0$, Row 2 $= (1, 1, 3)$ (form $(x, x, y)$) maps to $3$, yielding $(0, 3) \notin B_0(4)$ for both Minority $(y, y, y)$ and Maltsev $(y, x, y)$.
- **`PROOF.md` l. 159:** Polished draft phrasing in $a = 1$ subcase.
- **`verify.py` ll. 78–98:** Confirmed `eval_minor_pattern` explicitly evaluates both `("y", "y", "y")` and `("y", "x", "y")` on `cols_mm = ((0, 1), (2, 1), (2, 3))` and asserts `(0, 3) not in B0_4`.

## 3. Independent & Target Verifiers
- `.venv/bin/python targets/chen-1604.00932-nontrivial-polymorphism/notes/indep_check_check-1.py` -> exit code `0`, printed `PASS`.
- `.venv/bin/python targets/chen-1604.00932-nontrivial-polymorphism/verify.py` -> exit code `0`, printed `PASS`.
- Gate 2 novelty receipt already exists (`PASS`): `targets/chen-1604.00932-nontrivial-polymorphism/notes/novelty-gate2-watch-2.md`.
- Returning directly to `@audit-2` for Pass-2 audit.
