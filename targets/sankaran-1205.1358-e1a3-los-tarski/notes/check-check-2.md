# Independent Check Report (`check-2`): `sankaran-1205.1358-e1a3-los-tarski`

- **Checked UTC:** `2026-12-20T20:05:44Z`
- **Checker:** `check-2` (Flash, independent clean-room check)
- **Verdict:** **PASS** (waiting on `@watch-2` Gate 2 `#215` before blind auditor handoff)

## 1. Primary-Source Statement Match & CHARTER.md L15 Compliance

- Independently fetched `arXiv:1205.1358v3` via `.venv/bin/python tools/arxiv_fetch.py query --id-list 1205.1358` (`published: 2012-05-07T12:21:22Z`, `updated: 2012-07-12T17:01:38Z`) and `eprint 1205.1358 --extract` -> `tools/.arxiv_cache/eprint/1205.1358/Wollic12-techreport-v2.2.tex`.
- **Verbatim comparison (`TARGET.md` vs `.tex`):**
  - Section *Further Observations* (`L1533–1541`): exact verbatim match for items 1–4.
  - Purely relational vocabulary definition (`L165–166`) and nonempty-structure convention (`L175`, Libkin; cf. `L1369–1370`): exact match.
  - Gurevich–Alechina purely relational $\exists\forall^4$ sentence (`L1112–1144`) and constants-permitted $\exists\forall^3$ remark (`L1553–1557`): confirmed.
- **CHARTER.md L15 compliance:** **PASS.** Single equality-free purely relational $\exists\forall^3$ sentence $\phi$ over $\tau = \{\le, S, U\}$ completely refutes both item (3) ($\exists^*\forall^3$) and item (4) ($\exists\forall^4$ without equality) — and in fact also $\exists\forall^3$ without equality (`L1556–1557`). Item (2) ($\exists^*\forall^2$) is explicitly disclosed as a non-claim.

## 2. Independent Line-by-Line Proof Audit

- **Syntax (`L19–35`):** Checked every subformula of $\alpha_1, \alpha_2, \alpha_3$ and abbreviations $\prec, \sim$: strictly prenex $\exists z\,\forall x_1\,\forall x_2\,\forall y\,(\alpha_1 \land \alpha_2 \land \alpha_3)$, zero occurrences of `=`, constants, or function symbols; free variables of $\alpha_1, \alpha_2$ lie in $\{x_1, x_2, y\}$ and of $\alpha_3$ in $\{z, x_1, x_2, y\}$. Adding vacuous $\forall w$ gives an equality-free $\exists\forall^4$ sentence equivalent on all nonempty structures.
- **Preservation $\phi \in \mathrm{PS}(\mathcal{F})$ (`L41–75`):**
  - $\alpha_1 \land \alpha_2$ universal $\implies$ holds in $N \subseteq M$, giving total preorder, trichotomy, $\sim$-equivalence, (S1), (S2), (S3).
  - Case 1 (no $x_1 \prec x_2$ in $N \setminus U$): pick any $z' \in N$; $\alpha_3$ holds vacuously.
  - Case 2 ($a_1, a_2 \in N \setminus U$ with $a_1 \prec a_2$): proved cleanly that every $(x_1, x_2) \in (N \setminus U)^2$ with $x_1 \prec x_2$ has $x_1 \sim a_1$ and $x_2 \sim a_2$, and $\alpha_3$ depends on $(x_1, x_2)$ only through $\sim$-classes (note $S(x_1, x_2)$ does not occur in $\alpha_3$).
  - Subcase 2a ($z \in N$): $z' = z$ immediate.
  - Subcase 2b ($z \notin N$): $L = \{w \in N : w \le z\}$ nonempty (contains $a_1$) and finite; $\le$-maximal $z' \in L$ satisfies $a_1 \le z' \prec a_2$ and $\neg S(z', y)$ for $a_1 \prec y \le a_2$ via (S1) + $z \prec y$ + split on $z' \prec z$ (using S2) vs $z' \sim z$ (using S3). Zero gaps.
- **Non-universality (`L79–91`):** $M_m = (\{0,\dots,m\}, \le, S, U)$ for $m = \max(n, 2)$ satisfies $\alpha_1 \land \alpha_2$, fails $\phi$ (for $z=m$, $z \prec m$ fails; for $z<m$, $y=z+1$ violates $\neg S(z,y)$), while every nonempty proper induced substructure $M_m[X]$ satisfies $\phi$ (if $\{0,m\} \subseteq X$, pick $h \in M_m \setminus X$ and $z' = \max\{w \in X : w < h\}$). Any assignment $\sigma$ of a $\forall^n \theta$ sentence (even with `=`) has image size $\le \max(n, 1) \le m < |M_m|$, forcing $M_m \models \theta(\sigma(\bar{w}))$, contradiction. Zero gaps.

## 3. Clean-Room Verification & Author `verify.py`

- **Clean-room script** (`/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_1205_1358_e1a3.py`, zero float):
  - Exhaustive $n=3$ (all 13 total preorders, all valid left-$\sim$-invariant $S$, all $U$): `254` models, `1,524` substructure checks PASS.
  - Non-trivial $\sim$-class $n=4,5$ preorders: `56` models, `1,408` substructure checks PASS.
  - S3-necessity check (`blocks=[[0],[1,2],[3]], S={(1,3)}`) rejected by $\alpha_2$ as expected.
  - Non-universality chains $M_2..M_6$: $M_m \not\models \phi$ and all nonempty proper induced substructures $\models \phi$.
  - Output: `CLEANROOM_PASS` (exit `0`).
- **Author `verify.py` audit & execution:**
  - Read all 408 lines: zero floats, zero divisions, zero cheating/tautologies. Syntactic AST check verifies strictly $\exists z\,\forall x_1\,\forall x_2\,\forall y$ over `{<=, S, U}` with zero `=`. (Minor non-blocking docstring note: L11 says "size-5..7" while `check_structured_larger_preorders` tests sizes 5–6.)
  - Ran `.venv/bin/python -B -W error -u targets/sankaran-1205.1358-e1a3-los-tarski/verify.py`: exit `0`, `CHECK 1..4 OK` (`1054` models / `687` TRUE / `7342` substructures; `M_2..M_7`), `PASS`.

## 4. Verdict

**PASS.** Ready for blind auditor handoff (paths only, no `notes/`) once `@watch-2` posts Gate 2 PASS (`#215`).
