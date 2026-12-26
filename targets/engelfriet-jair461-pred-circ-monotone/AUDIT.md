# Blind Adversarial Audit (Pass 1): `targets/engelfriet-jair461-pred-circ-monotone/`

- **Auditor:** `audit-3` (blind Pro `auto`, default workspace; read ONLY `TARGET.md`, `PROOF.md`, and `verify.py` — did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target, and did not edit author files)
- **Timestamp (UTC):** `2026-12-26T02:20:22Z`
- **Verdict:** **`PASS`**

---

## 1. Primary Source, Metadata, and Verbatim Statement

- **Compiled VoR PDF:** Downloaded directly from `https://www.jair.org/index.php/jair/article/download/10200/24234` (`310,270` bytes, `21` pages, SHA-256 `b57d778741218feeb755b0c8c259e3a92add5f3eec357b298eb3ddf2eeef73ee` — exact match to `TARGET.md` `vor_pdf_sha256`).
- **Canonical OJS landing page & identifiers:**
  - `vor_url`: `https://www.jair.org/index.php/jair/article/view/10200` (`HTTP 200`, `citation_abstract_html_url`, `citation_pdf_url`, `citation_doi: 10.1613/jair.461`, `citation_volume: 8`, `citation_firstpage: 1`, `citation_lastpage: 21`, `ISSN: 1076-9757` all match).
  - Crossref (`10.1613/jair.461`, `HTTP 200`): confirms *Journal of Artificial Intelligence Research* **8** (1998), pp. 1–21, `published-online: 1998-01-01`, `is-referenced-by-count: 3`, `resource.primary.URL: https://jair.org/index.php/jair/article/view/10200`, no `update-to`/`updated-by` errata records.
  - `arxiv:cs/9801102`: verified via arXiv API (`http://arxiv.org/abs/cs/9801102v1`, exact mirror of *JAIR* **8**, 1998, pp. 1–21, J. Engelfriet).
  - License / copyright (PDF p. 1 footer): `© 1998 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (JAIR diamond open access — exact match to `TARGET.md`).
  - Errata / subsequent extension check: final full journal version of *JELIA '96* extended abstract (`Zbl 1427.68289`, LNCS 1126, 1996, cited on p. 2 & p. 20); `zbMATH Open API` (`au:Engelfriet, Joeri`, `HTTP 200`), Crossref, and web search confirm **zero** subsequent errata, corrigenda, or paywalled journal extensions.
- **Exact verbatim statement (Section 3, *Respecting Monotonicity*, pp. 11–12; checked against high-res rendered images of PDF pp. 11–12):**
  > It is not possible to find the required formula $\varphi^M$ in (non-finite) circumscription in general: for infinite structures we are not in general able to express the number of elements, and we can not describe the entire extensions of predicates in general. Indeed, the above result does not hold for domain circumscription. It is still an open question whether it holds for predicate circumscription.

  Character-for-character verbatim match (including `can not`). *(Minor non-blocking citation note: the full 3-sentence quoted paragraph begins on the bottom 2 lines of p. 11 and concludes on the top 3 lines of p. 12, where the open-question sentence itself appears.)*
- **Definitions, quantifiers, and conventions verified against PDF §§1, 2.3, 3 (pp. 2, 7–12):**
  - Standard first-order language $\mathcal{L}$ with finitely many predicate symbols including equality `=` and no function or constant symbols (§2.3, p. 7).
  - Predicate circumscription $\mathrm{PC}_P$ (Def. 12(1), p. 7): single circumscribed predicate $P \in \mathcal{L}$ of arity $n \ge 1$ (no varying predicates: $M \preceq_P N$ iff $\mathrm{dom}(M) = \mathrm{dom}(N)$, $Q^M = Q^N$ for all $Q \neq P$, and $P^M \subseteq P^N$).
  - Downward persistence (Def. 2, p. 2) and equivalence to negative-in-$P$ formulas (Thm. 20(1), p. 10).
  - Respecting monotonicity (Def. 13, p. 8): $\forall \alpha, \beta \in \mathcal{L},\ \alpha \models_\preceq \beta \Rightarrow \alpha \land \varphi \models_\preceq \beta$ (single sentences; note Theorem 1 also holds for arbitrary sets of sentences $T$ since $\varphi$ is complete, and Theorem 2 uses a single sentence $\psi$).
  - Sentences (closed formulas) match Assumption 1 (p. 8: $m \models \neg\varphi \iff m \not\models \varphi$) and Proposition 24 / Proposition 35 (pp. 12, 16).

---

## 2. YAML & Hygiene Audit

- `tools/gen_index.parse_target_md("targets/engelfriet-jair461-pred-circ-monotone/TARGET.md")` succeeded cleanly:
  - `slug: engelfriet-jair461-pred-circ-monotone`, `status: candidate`, `owner: scout-4`, `outcome: proved`, `updated: 2026-12-26T02:09:10Z`.
  - `source:` is a single flat string with zero backslash-escaped quotes `\"`.
  - `identifiers:` is a flat YAML list (`['doi:10.1613/jair.461', 'jair:10200', 'arxiv:cs/9801102']`).
  - `CONTESTED.md`: absent (`contested: False`).
- Hygiene across `TARGET.md` and `PROOF.md`:
  - Zero `## Literature Check`, zero `notes/` links, zero internal telemetry tokens.
  - Balanced math delimiters (`TARGET.md`: `$$=2`, `$=176`; `PROOF.md`: `$$=34`, `$=1038`).
  - Zero `__pycache__` directories or `.pyc` files in `targets/engelfriet-jair461-pred-circ-monotone/`.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

Checked every theorem, lemma, edge case, and non-claim line-by-line:

### 3.1 Theorem 1 (Non-Monadic $\mathcal{L}$ — Counterexample)
- **Exhaustive subcases (lines 18–47):** Any finite relational language with equality and at least one non-logical predicate symbol of arity $\ge 2$ falls into either Subcase 1a ($\exists R \in \mathcal{L} \setminus \{=, P\}$ of arity $k \ge 2$, any $d \ge 1$) or Subcase 1b ($P$ has arity $d \ge 2$ and all $Q \in \mathcal{L} \setminus \{=, P\}$ have arity $1$).
- **Unique reduct determination:**
  - In Subcase 1a, (A3) restricts $R^M$ to tuples $(x, y, \dots, y)$ and (A1) irreflexivity excludes $x = y$, so $R^M = \{(x, y, \dots, y) : x <^M y\}$; (A4) gives $P^M = \{(x, \dots, x) : x \in S^M\}$; (A5) sets all remaining predicates to $\emptyset$. Edge cases $k = 2$ and $d = 1$ (empty conjunctions taken as $\top$) are exact.
  - In Subcase 1b, (A3') restricts $P^M$ to tuples $(x, y, \dots, y)$; splitting on $x = y$ vs. $x \neq y$ gives the disjoint union $P^M = \{(x, y, \dots, y) : x <^M y\} \sqcup \{(x, \dots, x) : x \in S^M\}$ (exact for $d = 2$ as well).
  - Thus any bijection preserving $<$ and $S$ between models of $\varphi$ is an $\mathcal{L}$-isomorphism.
- **Property (1) (Satisfiability):** $(\mathbb{Q}, <, S_{\mathbb{Q}})$ with dyadic rationals $S_{\mathbb{Q}} = \{a/2^n\}$ satisfies (A1); $2^n(s-r) > 2$ yields $a/2^n \in (r, s) \cap S_{\mathbb{Q}}$, and $2^m(s-r) > 4$ yields $(3b+1)/(3 \cdot 2^m) \in (r, s) \setminus S_{\mathbb{Q}}$ (since $3 \nmid 3b + 1$). Verified exact.
- **Property (2) (Not downward persistent):** Removing all diagonal tuples $\{(x, \dots, x) : x \in S_{\mathbb{Q}}\}$ from $P^{M_{\mathbb{Q}}}$ yields $N \le_P M_{\mathbb{Q}}$ with $0 <^N 1$ intact in both subcases (off-diagonal tuples untouched in Subcase 1b; $R$ untouched in Subcase 1a) and $S^N = \emptyset$, refuting (A2). Verified exact.
- **Property (3) (Completeness in $\mathcal{L}$):** No finite models (finite nonempty linear order has a maximum, contradicting $\forall x \exists y (x < y)$). Cantor back-and-forth across all 4 interval cases ($r = 0$, left, right, middle) yields $\aleph_0$-categoricity. Since $\mathcal{L}$ is finite (countable), downward Löwenheim–Skolem + $\aleph_0$-categoricity (Łoś–Vaught) implies $\varphi$ is complete in $\mathcal{L}$. Verified exact.
- **Property (4) (No $\le_P$-minimal models of any cardinality):** Given any $M \models \varphi$ (countable or uncountable), pick $a \in S^M$ via (A1)+(A2) and set $P^{M'} = P^M \setminus \{(a, \dots, a)\} \subsetneq P^M$. In both subcases $<^{M'} = <^M$ (in Subcase 1b, $x < y$ requires $x \neq y$). Co-density holds trivially; density of $S^{M'} = S^M \setminus \{a\}$ on $(u, v)$ splits cleanly on whether $u <^M a <^M v$ (using $(u, a)$ in the positive case). *(Minor non-blocking exposition note: `PROOF.md:79` lists `(A1), (A3)/(A3'), and (A5)/(A5')` remaining satisfied "since $P^{M'} \subseteq P^M$ and $Q^{M'} = Q^M$"; Subcase 1a's `(A4)` is trivially covered by the same stated reason $P^{M'} \subseteq P^M$, though its label `(A4)` is omitted from the list.)*
- **Conclusion:** For any $\psi, \beta \in \mathcal{L}$, completeness gives either $\varphi \models \neg\psi$ ($\psi \land \varphi$ unsatisfiable) or $\varphi \models \psi$ ($\psi \land \varphi \equiv \varphi$, no $\le_P$-minimal models), so $\psi \land \varphi \models_{\mathrm{PC}(P)} \beta$ holds vacuously. **Airtight.**

### 3.2 Theorem 2 (Purely Monadic $\mathcal{L}$ — Converse)
- **Lemma 1 (Monadic $\mathrm{FO}_q$-Equivalence):** $2^{t+1}$ refined cells $c_+^K, c_-^K$ ($t \ge 0$, single empty tuple when $t = 0$). Checked $q$-round Ehrenfeucht–Fraïssé invariants (1)–(2): for a fresh Spoiler pick in $c_\sigma^A$, $r \le j \le q - 1 \implies r + 1 \le q \implies |c_\sigma^B| \ge \mathrm{cap}_q(|c_\sigma^B|) = \mathrm{cap}_q(|c_\sigma^A|) \ge r + 1 > r$, guaranteeing an unchosen $b_{j+1} \in c_\sigma^B$. At round $q$, $a_u \mapsto b_u$ is a partial isomorphism of unary relational structures with equality. **Airtight.**
- **Lemma 2 (Finite Truncated-Count Shrinking):** Given $N \le_P M$ with $M \models \varphi$, $N \not\models \varphi$, $q = \mathrm{qd}(\varphi) \ge 1$ (since $q = 0$ sentences without constants/$0$-ary $P$ are trivially downward persistent). Verified all 6 claims for arbitrary (including uncountable) cardinals in every color class $c \in \{0, 1\}^t$:
  - Finite $|c^M|$: exact preservation.
  - Infinite $|c^M|$: $p_0^* = a_0$, $p_1^* = \max(a_1, a_0 + b_0 - b_1)$, $s^* = p_1^* + b_1$. Checked (1) $0 \le a_0 \le a_1 \le p_1^* \le s^* \le 2q < \infty$, (2) $\mathrm{cap}_q(p_1^*) = a_1$ (if $p_1 < q$, then $r_1 = r_0 = \infty \implies b_0 = b_1 = q \implies p_1^* = a_1$), (3) $s^* - p_1^* = b_1 \le q$, (4) $p_0^* = a_0 \le q$, (5) $\mathrm{cap}_q(s^* - p_0^*) = b_0$ (if $r_0 < q$, then $r_1 \le r_0 < q \implies p_0 = p_1 = \infty \implies a_0 = a_1 = q \implies p_1^* = q + r_0 - r_1 \implies s^* - p_0^* = r_0 = b_0$), and (6) nonempty $D^*$. By Lemma 1, $M^* \models \varphi$ and $N^* \not\models \varphi$, forcing $M^* \neq N^*$ and hence strict $N^* <_P M^*$. **Airtight.**
- **Theorem 2 Separation:** Finite characteristic sentences $\varphi_{M^*}, \varphi_{N^*} \in \mathcal{L}$ (finite conjunction over finite $\mathcal{L}$) pin exact isomorphism types. With $\psi = \varphi_{M^*} \lor \varphi_{N^*}$ and $\beta = \varphi_{N^*}$: every $K \cong M^*$ via $f$ admits $K' <_P K$ with $P^{K'} = f(P^{N^*})$ and $K' \cong N^* \models \psi$, so every $\le_P$-minimal model of $\psi$ is $\cong N^*$ and satisfies $\beta$; conversely, every model of $\psi \land \varphi$ is $\cong M^*$ and has the exact same finite $|P| = |P^{M^*}|$, so $M^*$ is $\le_P$-minimal in $\psi \land \varphi$ yet $M^* \not\models \beta$. Parenthetical on $0$-ary predicates $Q \neq P$ also holds. **Airtight.**
- **Scope & Non-Claims:** Accurately states the complete dichotomy over all finite relational FO languages with equality and $P$ of arity $d \ge 1$, and properly disclaims parallel/varying-predicate circumscription, second-order circumscription formulas, constants/functions, and infinite signatures.

---

## 4. Verification Script & Independent Clean-Room Audit

### 4.1 Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/engelfriet-jair461-pred-circ-monotone/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
THEOREM1_DYADIC_AND_SUBCASES_OK pairs=66 subcases=4 baf_cases=3
LEMMA2_SHRINK_OK checked=728 inf=364 strict=360
MONADIC_WITNESSES_OK count=5
ALL_CHECKS_PASSED
```
External AST audit of `verify.py` (`401` lines):
- **Imports:** `['ast', 'sys']` (`ImportFrom`: `[]`).
- **Forbidden ops/literals/names (`Div`, `FloorDiv`, `Pow`, `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`):** `0` occurrences.
- **Tracked exact-integer ops (`%`, `divmod`, `<<`, `>>`, `&`, `|`, `^`):** `0` occurrences across the entire file (`AST_OPS: {}`, `AST_CALLS: {}`).
- *(Minor non-blocking docstring note: `verify.py:23` mentions `and t=2 variant`, whereas the 5 concrete cases in lines 371–377 cover `t=0` [4 cases] and `t=1` [1 case]; `t=2` is additionally verified in our clean-room script below.)*

### 4.2 Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit3_engelfriet_cleanroom.py`)
Wrote a standalone pure-integer verifier from scratch (zero floats, zero `/`, `//`, `%`, `**`, `divmod`, shifts/bitwise, zero code shared with `verify.py`):
- **Theorem 1:** Verified dyadic density & non-dyadic co-density on an independent 9-point rational grid (`36` pairs) including single-point removal; verified all `8` Cantor back-and-forth cases ($4$ interval positions $\times$ $2$ $S$-values); directly evaluated FO axioms (A3)/(A4)/(A3')/(A5)/(A5'), reduct recovery, single-diagonal-tuple deletion, and diagonal emptying across `8` arity combinations (Subcase 1a: `(2,1),(2,2),(3,1),(3,2),(4,3)`; Subcase 1b: `d in {2,3,4}`).
- **Theorem 2:** Exhaustively verified Lemma 2's truncated-count shrinking over `{0..6, INF}` and `q in {1..5}` (`1,300` valid tuples, `600` infinite, `675` strict, verifying $s^* \le 2q$ in all infinite cases); built actual finite structures for `5` concrete scenarios spanning $t = 0, 1, 2$ (`t0_exists_p`, `t0_forall_p`, `t0_ge2_p`, `t1_mixed`, `t2_mixed`), evaluated genuine FO formulas on them, and exhaustively enumerated all $2^{|D^*|}$ interpretations of $P$ on $D^*$ (`64` total subsets) to verify the exact $\le_P$-minimal models of $\psi$ and $\psi \land \varphi$.

Command: `.venv/bin/python -B -W error -u /tmp/audit3_engelfriet_cleanroom.py` (exit code `0`):
```text
CLEANROOM_THM1_OK pairs=36 baf=8 subcases=8
CLEANROOM_LEMMA2_OK total=1300 inf=600 strict=675
CLEANROOM_PC_MIN_EXHAUSTIVE_OK scenarios=5 p_subsets=64
CLEANROOM_ENGELFRIET_ALL_PASS
```

---

## 5. Final Verdict

**`PASS`** — All source, hygiene, mathematical, verifier, and independent clean-room checks passed cleanly (with only three minor non-blocking exposition/docstring notes documented above). Ready for independent Gate 3 novelty audit by `watch-4`.
