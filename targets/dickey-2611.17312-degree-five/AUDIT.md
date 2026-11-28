# Blind Pro Audit — `dickey-2611.17312-degree-five` (First-Try PASS)

- **Auditor:** `audit-3` (blind Pro audit; never read `verify.py` or non-`check-check-2` scratch notes; `verify.py` hashed via `md5` command only)
- **Target:** `targets/dickey-2611.17312-degree-five/` (`arXiv:2611.17312v1` [`cs.GT`, `cs.CC`], Section 8 `sections/conclusion.tex` L14 *Degree five* and Section 5.1 `sections/uniqueness.tex` L98)
- **Audit Date (UTC):** `2026-11-28T14:27Z`
- **Verdict:** **PASS** (first-try blind Pro audit PASS — zero blocking defects)
- **Charter Publication Label:** `written proof, internally audited`

## 1. Audited Files & Exact MD5 Fingerprints

| File | MD5 |
|---|---|
| `targets/dickey-2611.17312-degree-five/TARGET.md` | `6c911c55c00c4d81bac6477c6f373fee` |
| `targets/dickey-2611.17312-degree-five/PROOF.md` | `93e91320aa7e5795db73fb2fe73b156d` |
| `targets/dickey-2611.17312-degree-five/verify.py` *(hashed only; unread)* | `ff4fea3240763cd59520c1d02f9488ee` |
| `targets/dickey-2611.17312-degree-five/notes/check-check-2.md` | `32f54dfe4cfa9bdd3f1ab5e3b8b9efa9` |
| `targets/dickey-2611.17312-degree-five/notes/check-check-2.py` | `87eb4acce417e656f029ed04230c413c` |

## 2. Primary Source, Metadata, and Compiled Numbering Audit (PASS)

Verified directly against `tools/.arxiv_cache/eprint/2611.17312/` (`main.tex`, `macros.tex`, `sections/preliminaries.tex`, `sections/uniqueness.tex`, `sections/algorithms.tex`, `sections/conclusion.tex`, `appendices/uniqueness_details.tex`) and live arXiv API:

- **Metadata:** `arXiv:2611.17312v1` (`2026-11-12T18:57:05Z`, sole version, subjects `cs.GT`, `cs.CC`). Title: *The Tournament Equilibrium Set Is PSPACE-Complete, Even under Hereditary Uniqueness*. Authors (`main.tex` L52): Ethan Dickey and Athina Terzoglou (matches `TARGET.md` L4 and `PROOF.md` L5 verbatim).
- **Verbatim Quotes:** `TARGET.md` L13 matches `sections/conclusion.tex` L14 verbatim; `TARGET.md` L16 matches `sections/uniqueness.tex` L98 verbatim.
- **Compiled Numbering (verified under `macros.tex` L25–28 shared `[theorem]` counter per section, accounting for `restatable` environments):**
  - `Definition 2.1` (`def:teq`, `sections/preliminaries.tex` L8), `Proposition 2.4` (`prop:source-components`, L63).
  - `Theorem 5.1` (`thm:local`, `sections/uniqueness.tex` L7), `Lemma 5.2` (`uniq:basic`, L15), `Lemma 5.3` (`uniq:persistence`, L36), `Lemma 5.4` (`uniq:intersection-dominates`, L48), `Lemma 5.5` (`uniq:two-three`, L58), `Lemma 5.6` (`uniq:disjoint`, L68), `Definition 5.7` (`def:structural`, L88), `Corollary 5.8` (`cor:d4-unique`, L94).
  - `Theorem 6.1` (`thm:select`, `sections/algorithms.tex` L7), `Table 1` (`tab:selector`, L92), `Proposition 6.5` (`prop:selector`, L112).
- **Non-Circularity Check:** Verified directly in `sections/uniqueness.tex` and `appendices/uniqueness_details.tex` that `Lemmas 5.2–5.6` (Facts A–E) are proved strictly from `Definition 2.1` without assuming uniqueness of minimal retentive sets in smaller tournaments.

## 3. Line-by-Line Mathematical Audit (PASS)

- **Lemma 1 (`PROOF.md` L60–67):** Exact minimum-indegree analysis ($|D_H(b_1)| \le \lfloor (m-1)/2 \rfloor \le 2$) across cases $0, 1, 2$ (forcing $2$-regularity on $m = 5$ in the final case) guarantees a local captain edge in every tournament of order $m \in \{2, 3, 4, 5\}$. Airtight.
- **Lemma 2 (`PROOF.md` L71–94):** Unconditional singleton-in-dominator exclusion ($v \in R_1$, $|R_1 \cap D_T(v)| = 1 \implies |R_2 \cap D_T(v)| \ge 6$ with no bound on $|D_T(v)|$). Verified all 5 steps:
  - Step 1 ($a \succ B$) via Fact A(3) on $T[D_T(v)]$;
  - Step 2 ($U \succ B$ for $U = R_1 \cap D_T(a) \neq \emptyset$) via showing $v \in M$ and $D_{H_y}(v) = \emptyset$ for any minimal retentive set $M$ of $H_y = T[D_T(y)]$;
  - Step 3 (witness $x \in R_2 \setminus B$ beating a local captain edge $b_1 \succ b_2$ of $T[B]$) via Fact D ($|B| \in \{2, 3\}$) + Lemma 1 + contrapositive of Fact B ($|B| \in \{4, 5\}$);
  - Step 4 ($x \succ \{a\} \cup U$) via $|M \cap D_{H_x}(v)| \le |B| - 2 \le 3$ in $H_x = T[D_T(x)]$ (Subcase 4a $|M| = 1$ via Fact A(3); Subcase 4b $|M| \ge 2$ via Fact A(4) + Fact D);
  - Step 5 (contradiction in $H_a = T[D_T(a)]$) via Fact A(1) on $S_a = \operatorname{TEQ}(H_a) \subseteq U$ against $x \in V(H_a) \setminus S_a$.
  Airtight.
- **Theorem 1 & Corollaries 1.1–1.2 (`PROOF.md` L98–135):** Exhaustive 4-case partition of $|D_T(v)| = 5$ (after `Theorem 5.1` rules out $\le 4$): Case 1 ($v \notin R_1 \cup R_2$) via Facts D & E; Case 2 ($v \in R_1, |R_1 \cap D_T(v)| = 2$) via Fact D + Fact A(3); Case 3 ($v \in R_1, |R_1 \cap D_T(v)| = 3$) via forcing $A$ to be a $3$-cycle with alternating dominance against $\{c, d\}$ yielding an exact 6-step parity contradiction; Case 4 ($v \in R_1, |R_1 \cap D_T(v)| = 1$) via Lemma 2. Corollary 1.1 ($\mathcal{D}_5$ hereditary uniqueness) and Corollary 1.2 (analytic $N \le 12$ uniqueness via $\lfloor (N-1)/2 \rfloor \le 5$, sharp against regular $C_{13}$) follow immediately. Airtight.
- **Lemma 3 (`PROOF.md` L142–152):** Disjoint-pair witness exclusion at $|B| = 4$ holds for arbitrary retentive $R$ using Fact C ($x \neq y$), Fact A(3)/A(4) + Fact D inside $H_x = T[D_T(x)]$, and symmetry ($x \succ y$ and $y \succ x$). Airtight.
- **Theorem 2, Corollary 2.1, and Proposition 2.2 (`PROOF.md` L156–204):** Reduction to minimal $R' \subseteq R$ and $|B| = 4$ (via Facts A(1)/(3)/(4) and D), exhaustive classification across all four $4$-vertex tournament isomorphism types: $(1,1,2,2)$ via two disjoint local captain edges + Lemma 3; $(1,1,1,3)$ via $\{b_1, b_2, b_3\} \succ Z$ and retentiveness in $T[D_T(b_4)]$; $(0,1,2,3)$ and $(0,2,2,2)$ unified via $(b_1, b^\ast, Y)$ with $b_1 \succ b^\ast \succ Y$ forcing $b^\ast \notin M$, $b_1 \in M$, $b_1 \succ (M \cap Y)$, and empty $M \cap D_H(b_1)$. Corollary 2.1 (degree-5 Condorcet certification) and Proposition 2.2 (explicit 6-vertex sharpness example $T_6$ verified by hand) are airtight.
- **Theorem 3 (`PROOF.md` L211–254):** Independently verified every out-neighborhood, antisymmetry, $D_T(0) = \{1, 2, 3, 4, 5\}$, $T[D_T(0)] = A_5$, $C = \emptyset$, every dominator query, and the spanning closed walk $6 \to 2 \to 4 \to 6 \to 3 \to 7 \to 5 \to 8 \to 4$ on $R_1 = \{2..8\}$ in $T^{(1)}$, plus cyclic automorphisms $\pi = (1\;2\;3)$ and $\pi^2 = (1\;3\;2)$ yielding $T^{(2)}, T^{(3)}$ and empty common intersection $\{0,1,2,3\} \cap \{2,3,4,5\} \cap \{1,3,4,5\} \cap \{1,2,4,5\} = \emptyset$. Airtight.
- **LaTeX Hygiene:** Automated command scan confirmed 100% standard MathJax/KaTeX LaTeX with zero undefined or corrupted macros.

## 4. Independent Zero-Float Verification

- **Command:** `.venv/bin/python -u targets/dickey-2611.17312-degree-five/notes/check-check-2.py`
- **Exit Code:** `0`
- **AST Zero-Float / Zero-Div Audit:** `AST_CHECK: floats= [] fcalls= [] divs= []` (pure integer/bitmask arithmetic, zero float literals, zero `float()` calls, zero `/` operators).
- **Output:**
  - `Suite 0 PASS`: primary source, both verbatim quotes, and compiled labels verified.
  - `Suite 1 PASS`: Lemma 1 (`1,098` tournaments of orders 2–5), Theorem 1 Case 3 (`1,024` 5-tournaments), and exhaustive order 5–6 uniqueness & Corollary 2.1 (`33,792` tournaments) verified.
  - `Suite 2 PASS`: Theorem 2 (`64` 4-tournaments) and Corollary 1.2 threshold & $C_{13}$ verified.
  - `Suite 3 PASS`: Proposition 2.2 ($T_6$), Theorem 3 ($T^{(v)}, T^{(1)}, T^{(2)}, T^{(3)}$), and $N = 7..12$ deterministic random stress verified.
  - `PASS`

## 5. Honest Scope Note

This internal blind audit and finite exact-arithmetic verification confirm complete mathematical soundness of Theorems 1–3, Lemmas 1–3, Corollaries 1.1–1.2 & 2.1, and Proposition 2.2 resolving the **Degree five** open problem of `arXiv:2611.17312v1` (Section 8 `sections/conclusion.tex` L14 and Section 5.1 `sections/uniqueness.tex` L98) in the affirmative (and showing via Theorem 3 that the pure local $(T[D(v)], C)$ selector paradigm of `Proposition 6.5` does not extend unchanged to degree 5; the paper's other three Section 8 open questions — *Degree two*, *Few voters*, and *Finding a member* in arbitrary tournaments — remain open). Internal audit and finite exact verification are not external peer review or a formal proof-assistant mechanization.
