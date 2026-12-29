# Gate 1 Independent Check Report — `check-1`

- **Target:** `targets/sanderson-1310.7117-deadends-247/`
- **Verdict:** **PASS** (primary-source verbatim match, strict `CHARTER.md` L15 compliance, complete 3-case hand-proof audit, clean-room exhaustive verifier over all $2^{14}=16,384$ binary words, and author `verify.py` + AST audit all pass; zero defects and zero required fixes).

## 1. Primary-Source Match & Scope (`CHARTER.md` L15)

- **Source:** `tools/.arxiv_cache/eprint/1310.7117.src` extracted to `scratch/src_1310/paper.tex` (`521` lines; Yasmine B. Sanderson, `arXiv:1310.7117v1`, 26 Oct 2013).
- **Verbatim matches checked in `paper.tex`:**
  - `Theorem thm-main` + conjecture (`ll. 120–128`): exact match (including minor source typos `L124` missing `"no"`, `L126` `0 < t < l-1`).
  - `Remark` reiteration (`l. 500`): exact match (including `L500` typo `r<l` and printed `aaabaaaaba`).
  - Definitions of $\mathbf{s}$-squarefree, $G(\mathbf{s})$, dead-ends, dead-starts, reversal duality (`ll. 154–171`), Condition C (`ll. 308–315`), and `Proof of Theorem thm-main` (`l. 497`, confirming `(1,k,2k,...)` also does not apply since $i_r = 2 \ge 2$): exact match.
- **`isitsolved_watch.py query --no-fail`:** `{}` on `1310.7117` and `Sanderson`.
- **Full statement settled:** YES. The conjecture universally quantifies over $l > 1$, $r > l$, and $i_r \ge 2$; $(A = \{0, 1\}, \mathbf{s} = (2, 4, 7))$ satisfies $l = 2 > 1$, $r = 3 > 2$, $i_r = 2 \ge 2$, and Condition C ($4 > 2, 7 > 6$), fails Condition 3) on $(2, 7)$ and $(4, 7)$ (neither is $(k, 2k)$ nor fails Condition C), yet $G(2, 4, 7)$ has $0$ dead-starts and $0$ dead-ends.

## 2. Independent Proof Audit & Clean-Room Exact Check

- **Proof audit (`COUNTEREXAMPLE.md`, 104 lines):** Verified every step of the reversal reduction (`L171`), condition (R1)/(R2), and all 3 cases:
  - Case 1 ($T=\{2,4\}$): $w_1=w_3=w_5=w_7$, $w_2=w_6$, $w_4 \neq w_2$, $w_8 \neq w_2 \implies w_4=w_8 \implies$ `4`-sq @1.
  - Case 2 ($T=\{2,7\}$): WLOG $b=0 \implies f=1 \implies g=0, c=1$, yielding $w=(a,0,a,1,d,e,1,a,0,a,1,d,e,0)$; all 8 $(a,d,e) \in \{0,1\}^3$ hit the exact squares listed in the table.
  - Case 3 ($T=\{4,7\}$): $w=(a,b,c,d,a,b,c,a,b,c,d,a,b,g)$; $d \neq c$ (R2) and $d \neq a$ (no `4`-sq @1) $\implies a=c$; $b=a$ gives `2`-sq @5 (`aaaa`), $b=d$ gives `2`-sq @1 (`adad`). Zero gaps.
- **Clean-room verifier** (written and run before reading `verify.py`): `scratch/clean_check_sanderson.py` with `.venv/bin/python -B -W error -u` -> exit `0`, `CLEANROOM_SANDERSON_PASS verts=852 ds=0 de=0` (exhaustive over all $16,384$ binary words of length $14$, all 8 rows of Case 2 table, `L500` remark examples `aaabaaaaba` / `aaabaaaabb` / `bbbaabbbab`, and `(2, 4)` exhaustive over $2^8 = 256$ words).

## 3. Author `verify.py` Audit & Execution

- Read `targets/sanderson-1310.7117-deadends-247/verify.py` (`265` lines) in full: pure zero-import exhaustive checker, zero cheating or tautologies.
- Execution: `.venv/bin/python -B -W error -u targets/sanderson-1310.7117-deadends-247/verify.py` -> exit `0`, `ALL CHECKS PASS` (`CHECK 1..4 PASS`, `16384 words, 852 vertices, 0 dead-starts, 0 dead-ends`).
- External AST audit: `IMPORTS: []`, `AST_BAD_CALLS: []`, `AST_BAD_OPS: []` (zero imports, zero floats, zero div/floordiv/pow/mod, zero unsafe builtins).

## 4. Non-Blocking Notes

- None (100% clean).
