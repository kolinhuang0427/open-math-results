# Adversarial Blind Audit (Pass 1) — `zhou-zhang-jair3117-partial-entailment`

- **Auditor:** `audit-5` (Pro, blind Pass 1; read only `TARGET.md`, `PROOF.md`, `verify.py`, and primary VoR PDF/landing page)
- **Date:** 2026-12-26
- **Verdict:** **`NEEDS_FIX`** (1 localized blocking mathematical error in `PROOF.md` Lemma 1(4), line 33; all main theorems, reductions, membership proofs, primary-source statements, and finite verifications are otherwise sound)

---

## 1. Primary-Source Verification (VoR PDF & Landing Page)

- **JAIR landing page:** `https://www.jair.org/index.php/jair/article/view/10683` — confirms `doi:10.1613/jair.3117`, title *A Logical Study of Partial Entailment*, authors Yi Zhou & Yan Zhang, *Journal of Artificial Intelligence Research* **40** (2011) 25–56, published by AI Access Foundation.
- **VoR PDF:** `https://jair.org/index.php/jair/article/download/10683/25529` downloaded to `/tmp/audit5_zhou_jair3117.pdf` (`261,699` bytes, `32` PDF pages = printed pp. 25–56).
- **SHA-256 (exact match with `TARGET.md`):**
  `e9d4b30e75cab7dce0119cdec316a7514f7d7dcce056d5735ebe58ad6356f2b4`
  *(Note: `TARGET.md` line 15 also asserts identical SHA-256 for `arXiv:1401.3864v1`; only the JAIR VoR PDF was downloaded and hashed in this audit.)*
- **Visual & text inspection of primary PDF:**
  - **PDF p. 1 (printed p. 25, visually inspected):** confirms authors, title, *JAIR* **40** (2011) 25–56, submitted 06/10, published 01/11, copyright notice `©2011 AI Access Foundation. All rights reserved.`
  - **PDF p. 18 (printed p. 42, high-res visual + text inspection):** confirms Section 3.2 verbatim conjecture matches `TARGET.md` lines 19–20 verbatim (modulo trivial LaTeX spacing in `O(\log n)`).
  - **PDF pp. 2–7, 15–17 (printed pp. 26–31, 39–41, text inspection):** confirms propositional language $\mathcal{L}$ over finite $\mathrm{Atom}$ with $\{\top, \bot, \neg, \to\}$ ($\wedge, \vee, \leftrightarrow$ standard abbreviations), Definition 2 (`PI(\Gamma, P)`, p. 29), Proposition 2 (p. 30), Definitions 4–6 (`WPE`, `PE`, `SPE`, p. 31 — including exact wording $\pi \cap \pi' \neq \emptyset$ and $\pi \cap -\pi' = \emptyset$ in Definition 5), and Proposition 14 / Table 5 (p. 41: `PRIC` $\mathrm{DP}$-complete, `WPE` in $\Delta_3^P[O(\log n)]$ and $\Pi_2^P$/$\Sigma_2^P$-hard, `PE` in $\Pi_3^P$ and $\Pi_2^P$/$\Sigma_2^P$-hard, `SPE` $\Pi_3^P$-complete).

---

## 2. Blocking Defect (`NEEDS_FIX`)

### B1. Incorrect proof of $\mathrm{PRIC} \in \mathrm{DP}$ in `PROOF.md` Lemma 1(4), line 33

- **Location:** `PROOF.md` line 28 (statement) and line 33 (proof).
- **Quoted text (line 33):**
  > This uses $|\pi| + 2$ queries to $\mathrm{SAT}$ (or a single $\mathrm{NP}$ query for (1) and a single $\mathrm{coNP}$ query for the disjunction over all $l \in \pi$ of $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ being satisfiable, placing the problem in $\mathrm{DP}$).
- **Why this is mathematically wrong (three errors in one parenthetical):**
  1. **Condition (2) is omitted:** condition (2) ($\Gamma \wedge \pi \wedge \neg F$ is unsatisfiable) is dropped completely from the $\mathrm{DP}$ argument, even though it is the actual $\mathrm{coNP}$ component.
  2. **Conjunction vs. disjunction reversed:** condition (3) requires that *for every* $l \in \pi$ (a **conjunction**, not a disjunction), $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ is satisfiable.
  3. **$\mathrm{NP}$ vs. $\mathrm{coNP}$ misclassified:** both a conjunction and a disjunction of polynomially many SAT ("being satisfiable") checks lie in $\mathrm{NP}$, **not** $\mathrm{coNP}$.
- **Impact:** Lemma 1(4) explicitly asserts $\mathrm{PRIC} \in \mathrm{DP} \subseteq P^{\mathrm{NP}}$, and Section 3.1 (lines 205–206) and `TARGET.md` (line 32) cite $\mathrm{DP}$ membership via Lemma 1(4). While the statement $\mathrm{PRIC} \in \mathrm{DP}$ is true (and the preceding $|\pi| + 2$ $\mathrm{SAT}$-query argument for $P^{\mathrm{NP}}$ is correct), the parenthetical proof of $\mathrm{DP}$ in line 33 is false as written.
- **Required fix (2-line edit to line 33):** Replace the parenthetical with the standard $\mathrm{DP} = \{L_1 \cap L_2 : L_1 \in \mathrm{NP},\; L_2 \in \mathrm{coNP}\}$ proof:
  - $L_1 \in \mathrm{NP}$: $\pi$ is syntactically consistent, $\Gamma \wedge \pi$ is satisfiable, **and** for every $l \in \pi$, $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ is satisfiable (witnessed simultaneously by guessing $|\pi| + 1$ assignments — one model of $\Gamma \wedge \pi$ and one model of $\Gamma \wedge (\pi \setminus \{l\}) \wedge \neg F$ per $l \in \pi$ — and checking all in polynomial time);
  - $L_2 \in \mathrm{coNP}$: $\Gamma \wedge \pi \wedge \neg F$ is unsatisfiable.

---

## 3. Line-by-Line Mathematical Audit of `PROOF.md` (All Other Sections Verified Sound)

- **Section 1 (lines 13–38):** Definitions, Lemma 1(1)–(3), the $|\pi| + 2$ SAT-query part of Lemma 1(4), the $|\Gamma| = 1$ note, and the $\{\top, \bot, \neg, \to\}$ abbreviation note are all sound. Verified that $\leftrightarrow$ is used only on single atoms ($x \leftrightarrow x'$ in Theorem 2's $K$), while $A$ and $B$ each appear at most twice in their reductions, so expansion to $\{\top, \bot, \neg, \to\}$ causes only constant-factor blowup. *(Blocking defect B1 is confined strictly to the $\mathrm{DP}$ parenthetical on line 33.)*
- **Section 2.1 ($\mathrm{WPE} \in \Delta_3^P[O(\log n)]$, lines 44–62):** Sound. Characterization via $L(\Gamma, Q)$ handles all degenerate cases ($\Gamma \cup \{P\}$ inconsistent, $\Gamma \cup \{Q\}$ inconsistent, $\Gamma \models Q$ with $L(\Gamma, Q) = \emptyset$, $\Gamma \models P$ with $\emptyset \in \mathrm{PI}(\Gamma, P)$, and $k = 0$). Binary search over $\{0, \dots, 2k\}$ uses at most $\lceil \log_2(2k+1) \rceil$ adaptive queries to $\mathcal{O}_1$, plus 2 queries ($\mathcal{O}_0, \mathcal{O}_2$), total $\le \lceil \log_2(2n+1) \rceil + 2 = O(\log n)$. Uniqueness $S = L(\Gamma, Q)$ at exact cardinality $c^* = |L(\Gamma, Q)|$ is airtight.
  - *Minor non-blocking polish (lines 53–54):* Explicitly state "if $s > 2k$ (resp. $c > 2k$), reject immediately" so the polynomial witness-size bound for $\mathcal{O}_1, \mathcal{O}_2 \in \Sigma_2^P$ is visibly enforced even on arbitrary binary inputs $(s, c)$ exceeding $2k$.
- **Section 2.2 (Lemma 2: $\mathrm{IMP\text{-}2QBF}$ is $\Delta_3^P[O(\log n)]$-hard, lines 64–96):** Sound. Clocked oracle machine bound on all oracles, dummy padding with $\Phi_\top := \exists u \forall v.\, u$ (ensuring $h^*_t = 0$ can never occur on a padded dummy query), strict bound $R = 2^q < 2^c(|x|+2)^c$, Lex-max Claim (1)–(2), closure of $2\text{-}\mathrm{QBF}_{\exists\forall}$ under disjoint-variable conjunction ($\mathrm{valid}(h)$) and disjunction ($\Theta_j$), edge cases $h = 0^q$, $j = R - 1$, and $m = 0$ (all histories accepting) all hold cleanly.
- **Section 2.3 (Lemmas 3, 4, 5, lines 98–161):** Sound.
  - **Lemma 3:** Disjoint-component union $\mathrm{PI}(\Gamma, D) = \bigcup_{c=1}^s \mathrm{PI}(\Gamma_c, D_c)$ under $\Gamma_c$ consistent and $\Gamma_c \not\models D_c$ is airtight in both directions (including $\Gamma_c \cup \{D_c\}$ inconsistent).
  - **Lemma 4:** Fresh $v_0 \in V'$ ensures $|V'| \ge 1$; both directions verified including $B \equiv \top$, $B \equiv \bot$, $U = \emptyset$, $V = \emptyset$.
  - **Lemma 5:** Exact characterization $\mathrm{PI}(\Gamma_\Theta, b \wedge A) = \{\{b\} \cup \pi : \pi \in \mathrm{PI}(A)\}$ verified in both directions including $A \equiv \top$ and $A \equiv \bot$.
- **Section 2.4 ($\mathrm{IMP\text{-}2QBF} \le_m^P \mathrm{WPE}$, lines 163–195):** Sound. Handles $m = 0$ explicitly; pairwise disjointness of all $2m + 1$ components in Step 1 and $m + 1$ components in Step 2 holds; padding $|Y'_j| \ge 2$ yields $L(T_j) = Y'_j \cup (-Y'_j)$ exactly; $X_j$ atoms are absent from $\Gamma, Q$ so never enter $L(\Gamma, Q)$; equivalence $(\exists \pi \in \mathrm{PI}(A_j),\, \mathrm{Atom}(\pi) \subseteq X_j) \iff \Psi_j$ holds uniformly including $X_j = \emptyset$, $Y_j = \emptyset$, $A_j \equiv \top$, $A_j \equiv \bot$.
- **Section 3.1 ($\mathrm{PE} \in \Pi_3^P$, lines 201–206):** Sound (contingent on B1 fixing Lemma 1(4)'s $\mathrm{DP}$ proof; note also $P^{\mathrm{NP}} = \Delta_2^P \subseteq \Pi_2^P$ already suffices).
- **Section 3.2 ($\mathrm{PE}$ $\Pi_3^P$-hardness from $3\text{-}\mathrm{QBF}_{\forall\exists\forall}$, lines 208–243):** Sound.
  - **Claim 1 ($\mathrm{PI}(\Gamma, P) = \{\pi_\sigma\}$):** Airtight in both directions; $M'$ modification in $(\subseteq)$ respects $\mathrm{Atom}(l) \cap \{w\} = \emptyset$ and preserves $\neg w \in \pi$ if present.
  - **Claim 2 ($P \succ_\Gamma Q \iff \forall X \exists Y \forall Z.\, A$):** Airtight in both directions. In $(\Rightarrow)$, property (1) properly preserves positive $z \in \pi'$ when setting $z := \mathrm{true}$ (while $\neg z \notin \pi'$ from $\pi_\sigma \cap (-\pi') = \emptyset$), properties (2)–(3) rule out $z \in \pi'$ and $\neg w \in \pi'$, and $M(z_0) = \mathrm{false}$, $M(z_{00}) = \mathrm{true}$ cleanly decouple $\Gamma$'s two formulas across all $|X|, |Y|, |Z| \ge 0$, $A \equiv \top$, $A \equiv \bot$.
- **Section 4 & Scope and Non-Claims (lines 245–250):** Accurate, appropriately scoped, no overclaims.

---

## 4. Verification Script, AST Audit & Independent Clean-Room Check

### 4.1 Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/zhou-zhang-jair3117-partial-entailment/verify.py` (exit `0`, zero warnings):
```text
AST AUDIT PASS: imports=['ast', 'sys']
CHECK 1 PASS: QM matches Def. 2 on 8/8 cases + irrelevant-atom check
CHECK 2 PASS: PE 20/20 cases (true=7, false=13), Claims 1-2 exact
CHECK 3 PASS: WPE Lemmas 4-5 (9+6), full WPE 15/15 (true=10, false=5), L(T_j) exact
CHECK 4 PASS (q=2): Lex-Max + IMP-2QBF verified across 80 (tree, acc) pairs
CHECK 4 PASS (q=3): Lex-Max + IMP-2QBF verified across 2304 (tree, acc) pairs
CHECK 5 PASS: All 7/7 negative gadget mutations caught as expected
ALL CHECKS PASSED
```

### 4.2 External Full AST Audit & Bytecode Check
- **Imports:** `['ast', 'sys']` only.
- **Banned constants/ops/calls:** Zero `float`/`complex` constants; zero `Div`, `FloorDiv`, `Pow`, `Mod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert` across `BinOp`, `AugAssign`, and `UnaryOp`; zero calls to `float`, `complex`, `Decimal`, `Fraction`, `pow`, `round`, `divmod`, `eval`, `exec`, `compile`, `__import__` (the only occurrence of the identifier `float` is on line 33 inside `audit_self`: `isinstance(node.value, float)`).
- *Minor non-blocking note:* `audit_self` in `verify.py` does not explicitly list `complex`, `Decimal`, or `Fraction`, though external AST inspection confirms none appear anywhere in `verify.py`.
- **Bytecode hygiene:** `find targets/zhou-zhang-jair3117-partial-entailment -name "__pycache__" -o -name "*.pyc"` returned empty (`0` files).

### 4.3 Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit5_zhou_clean.py`)
Built an independent brute-force truth-table + Definition 2 / Definition 4 / Definition 5 evaluator over $\{\top, \bot, \neg, \to\}$ (no Quine–McCluskey, zero shared code with `verify.py`) and ran under `.venv/bin/python -B -W error -u /tmp/audit5_zhou_clean.py` (exit `0`, `13s`, zero warnings):
```text
CLEAN_A PASS: WPE binsearch oracle algorithm exact on 48 cases (edge+random)
CLEAN_B PASS: PE 3QBF reduction exact on 64 cases (true=28, false=36)
CLEAN_C PASS: Lemma4=36, Lemma5=18, WPE IMP-2QBF exact on 25 cases (true=17, false=8)
CLEAN_D PASS: Lemma2 Lex-Max + early-halt padding exact on 200 random q=4 trees
```

---

## 5. Hygiene & Metadata Check

- **`tools/gen_index.py:parse_target_md`:** parsed `targets/zhou-zhang-jair3117-partial-entailment/TARGET.md` cleanly (`slug='zhou-zhang-jair3117-partial-entailment'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.1613/jair.3117', 'arxiv:1401.3864', 'zbl:1210.68108', 'jair:10683']`, `contested=False`).
- **LaTeX `$` delimiter parity (outside code spans/blocks, ignoring `\$`):**
  - `TARGET.md`: `$$=0` (even), single `$=146` (even).
  - `PROOF.md`: `$$=28` (even), single `$=2098` (even).
- **Leak check:** zero occurrences of `file://`, `notes/`, `## Literature Check`, `OpenAlex`, `429`, or `503` in `TARGET.md` or `PROOF.md`.

---

## 6. Pass 2 Re-Verification (`PASS`)

- **Auditor:** `audit-5` (Pro, blind Pass 2; still did NOT read `notes/`)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`**

### Checks Performed
1. **B1 resolution (`PROOF.md` Lemma 1(4), line 33):** Verified the revised proof cleanly establishes both $P^{\mathrm{NP}}$ (via $|\pi| + 2$ $\mathrm{SAT}$ queries: syntactic consistency check, one $\mathrm{SAT}$ query for (1), one negated $\mathrm{SAT}$ query for (2), and $|\pi|$ $\mathrm{SAT}$ queries for (3)) and $\mathrm{DP} = \{L_1 \cap L_2 : L_1 \in \mathrm{NP},\; L_2 \in \mathrm{coNP}\}$ ($L_1$: syntactic consistency $\wedge$ (1) $\wedge$ conjunction over all $l \in \pi$ of (3), witnessed simultaneously by $|\pi| + 1$ models in $\mathrm{NP}$; $L_2$: $\Gamma \wedge \pi \wedge \neg F$ unsatisfiable in $\mathrm{coNP}$), with $\pi = \emptyset$ explicitly handled. Completely airtight.
2. **Minor polish resolution (`PROOF.md` Section 2.1, lines 53–54):** Verified explicit immediate rejection for $s > 2k$ in $\mathcal{O}_1$ and $c > 2k$ in $\mathcal{O}_2$, enforcing polynomial witness bounds on all inputs.
3. **Diff containment & untouched files:** Confirmed `PROOF.md` lines 81–250 are completely unchanged (`250` lines, `43,949` bytes, SHA-256 prefix `73f4d237d1205311`), zero new gaps or overclaims introduced, and both `TARGET.md` (`48` lines, `5,581` bytes, SHA-256 prefix `102faa2ad2a325ba`) and `verify.py` (`775` lines, `27,342` bytes, SHA-256 prefix `aa9bc8a98a52fb66`) remain untouched.
4. **Re-execution & hygiene:**
   - `.venv/bin/python -B -W error -u targets/zhou-zhang-jair3117-partial-entailment/verify.py`: exit `0`, zero warnings, identical verbatim `ALL CHECKS PASSED` output; `0` `__pycache__` / `.pyc` files.
   - `parse_target_md`: clean (`slug='zhou-zhang-jair3117-partial-entailment'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.1613/jair.3117', 'arxiv:1401.3864', 'zbl:1210.68108', 'jair:10683']`).
   - `$` parity: `TARGET.md` (`$$=0`, `$=146`), `PROOF.md` (`$$=28`, `$=2136`), both even; zero leaks (`file://`, `notes/`, `## Literature Check`, `OpenAlex`, `429`, `503`).
