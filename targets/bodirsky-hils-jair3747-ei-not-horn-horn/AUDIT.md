# Blind Pro Adversarial Audit — `targets/bodirsky-hils-jair3747-ei-not-horn-horn/`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — did not read `notes/` or prior board chatter)
- **Pass:** Pass 1
- **Start UTC:** `2026-12-26T01:07:05Z`
- **End UTC:** `2026-12-26T01:09:01Z`
- **Verdict:** **`PASS`**

---

## 1. Primary-Source, Bibliographic & IJCAI 2011 Comparison Audit

Independently downloaded and visually inspected the compiled *JAIR* Version of Record PDF (`https://www.jair.org/index.php/jair/article/download/10795/25770`, 29 pp., `367` KB, SHA-256 `e93b3a3027c4333081736d21a73d19154551b40c97fa3b87fa907a48d1ae5854`), the JAIR OJS landing page (`https://www.jair.org/index.php/jair/article/view/10795`), Crossref metadata (`10.1613/jair.3747`), `arXiv:1104.1045`, and the IJCAI 2011 extended abstract PDF (`https://www.ijcai.org/proceedings/2011/0093.pdf`, 6 pp. [pp. 510–515], `681` KB, SHA-256 `7f86cf2e8d1ea4cc0d05cb7c5b63fa6e9942a0950ebd4274e62c0cd3d512d9c2`).

- **Title, authors, venue, pagination, dates, license:** Manuel Bodirsky and Martin Hils, *"Tractable Set Constraints"*, *Journal of Artificial Intelligence Research* **45** (2012), pp. 731–759 (`Submitted 06/12; published 12/12`; footer `©2012 AI Access Foundation. All rights reserved.`, JAIR diamond OA; `doi:10.1613/jair.3747`; OJS `citation_date: 2012/12/31`; `arXiv:1104.1045`, v1 `2011/04/06`, v2 `2012/07/18`). Zero paywalled journal extension.
- **Relation to IJCAI 2011 Corollary 10 (`0093.pdf`, p. 513):**
  - Directly inspected IJCAI 2011 (Bodirsky, Hils, Krimkevitch, pp. 510–514) Section 5 (p. 513): Examples item 5 is the formula $(x \sqcap y \ne x) \land (x \sqcap y \ne y) \land (v = \mathbf{1} \lor u = \mathbf{1} \lor x \sqcup y \ne \mathbf{1})$, which is preserved by $ei$ (in $\mathcal{E}\mathcal{I}$) but **not** preserved by $i$. Combining that example with Proposition 9 yields **IJCAI 2011 Corollary 10**: *"The set of relations admitting a Horn-Horn definition is strictly contained in $\mathcal{E}\mathcal{I}$."*
  - In **JAIR 2012** (p. 742), IJCAI 2011 Examples item 5 and Corollary 10 correspond directly to **Example 12** and **Corollary 14** (*"The class of Horn-Horn relations is a proper subclass of $\mathcal{E}\mathcal{I}$"*).
  - **Example 13** (JAIR 2012, p. 742) does **not** appear in IJCAI 2011; it is newly introduced in the 2012 journal VoR to ask the strictly finer question of whether Horn-Horn relations are strictly contained in the relations preserved by **both $e$ and $i$ separately**. Thus the problem was genuinely open in the 2012 journal VoR.
  - Note also that JAIR 2012 Definition 3 (p. 737) relaxes IJCAI 2011 Definition 7 (p. 513) by requiring inner-Horn only on *positive* outer literals (a larger class of Horn-Horn formulas); `PROOF.md` proves non-equivalence against the stronger JAIR 2012 Definition 3 (and hence a fortiori against IJCAI 2011 Definition 7).
- **Verbatim quote & definitions (`paper.pdf` pp. 6–12 = paper pp. 736–742):**
  - Inner/outer CNF conventions (p. 736), Definition 3 (Horn-Horn, p. 737), Definition 5 ($i, F, G, e, ei$, p. 738), Fact 7 / Proposition 8 / Proposition 9 (pp. 739–740), and Example 13 (p. 742) all match `TARGET.md` and `PROOF.md` verbatim.

---

## 2. Adversarial Line-by-Line Mathematical Audit (`PROOF.md` & `TARGET.md`)

1. **Part A — Preservation of $R$ by $i$ and $e$ (`PROOF.md:28–38`):**
   - *By $i$:* Every outer clause of $\phi$ has at most one positive outer literal, so $\phi$ is outer Horn and preserved by $i$ (Proposition 9, p. 740); direct verification via Fact 7 ($i : \mathfrak{S}^2 \to \mathfrak{S}$ is an isomorphism) is also exact.
   - *By $e$:* For any $(S_x, S_y, S_u, S_v) \in R$, $\overline{S_x} \sqcup S_y \ne \mathbf{1}$ gives $a \in S_x \setminus S_y$ and $S_x \sqcup \overline{S_y} \ne \mathbf{1}$ gives $b \in S_y \setminus S_x$ (so $a \ne b$). Since $e$ is injective and strongly preserves $\sqcap$ (Proposition 8, p. 739), $e(S_x) \not\subseteq e(S_y)$ and $e(S_y) \not\subseteq e(S_x)$ (second and third clauses hold). Moreover $\{a, b\} \in \mathrm{Fin}^* \setminus (F(S_x) \cup F(S_y))$ gives $G^{-1}(\{a, b\}) \notin e(S_x) \cup e(S_y)$, so $e(S_x) \sqcup e(S_y) \ne \mathbf{1}$ (first clause holds). Airtight.
2. **Part B — No equivalent Horn-Horn formula over $\mathfrak{S}$ (`PROOF.md:39–93`):**
   - *Step 1 ($s^* \notin R, s' \in R$):* Partition $P_1 \sqcup P_2 \sqcup P_3 \sqcup P_4 = \mathbb{N}$ and $Q_2 \sqcup Q_3 \sqcup Q_4 = \mathbb{N}$ into infinite nonempty blocks. On $s^*$: $s^*(x) \sqcup s^*(y) = \mathbb{N}$ while $s^*(u) \sqcup s^*(v) = \mathbb{N} \setminus P_1 \ne \mathbb{N}$ ($0 \in P_1$), falsifying Clause 1. On $s'$: $s'(u) \sqcup s'(v) = \mathbb{N}$, $\overline{s'(x)} \sqcup s'(y) = \mathbb{N} \setminus Q_4 \ne \mathbb{N}$ ($2 \in Q_4$), and $s'(x) \sqcup \overline{s'(y)} = Q_4 \ne \mathbb{N}$ ($0 \in Q_2$), satisfying all three clauses. Exact.
   - *Step 2 (Homomorphism $\rho = f^{-1}$):* Bijection $f : \mathbb{N} \to \mathbb{N} \setminus P_1$, $f(3m + r - 2) = 4m + r - 1$ ($r \in \{2, 3, 4\}$) maps $Q_r \mapsto P_r$ with $f^{-1}(P_1) = \emptyset$. Inverse image $\rho(S) = f^{-1}(S)$ is a Boolean-algebra homomorphism $\mathfrak{S} \to \mathfrak{S}$ with $\rho(s^*(w)) = s'(w)$ for all $w \in \{x, y, u, v\}$. By structural induction, $t(s') = \rho(t(s^*))$ for every term $t$, so $t(s^*) = \mathbf{1} \implies t(s') = \mathbf{1}$. Exact.
   - *Step 3 (Contradiction):* Any Horn-Horn formula $\psi$ defining $R$ has an outer clause $C$ false on $s^*$ and true on $s'$, hence an outer literal $L \in C$ false on $s^*$ and true on $s'$. By Step 2, $L$ cannot be negative ($t \ne \mathbf{1}$), so $L$ is positive ($t = \mathbf{1}$). Writing $t$ in inner CNF, some inner clause $c$ satisfies $c(s^*) \ne \mathbf{1}$ and $c(s') = \rho(c(s^*)) = \mathbf{1}$. Hence $c(s^*) \supseteq \mathbb{N} \setminus P_1$ and $\exists a_1 \in P_1 \setminus c(s^*)$. Edge cases (empty clause, $\mathbf{0}$, $\mathbf{1}$, duplicate literals, tautological $w \sqcup \bar{w}$) are properly eliminated. Evaluating at $a_1 \in P_1$ forbids $\bar{x}, y, \bar{u}, \bar{v}$, restricting variable literals of $c$ to $\{x, \bar{y}, u, v\}$. Evaluating at $0 \in Q_2$ forces $v \in c$, and evaluating at $1 \in Q_3$ forces $u \in c$, contradicting Definition 3(2) (inner Horn). Note also the accurate remark at `PROOF.md:93` (Definition 3(1) is not even needed). Airtight.
3. **Scope & Non-Claims (`TARGET.md:39–43`):** Accurately states that both the suspicion for Example 13 and the general open question on p. 742 are resolved, without affecting Corollary 14 or other theorems and without claiming a full characterization of relations preserved by $e$ and $i$.

---

## 3. Verification Script, AST, Packaging & Clean-Room Audit

### 3.1 Execution of Author's `verify.py`
Command: `.venv/bin/python -B -W error -u targets/bodirsky-hils-jair3747-ei-not-horn-horn/verify.py` (exit code `0`):
```text
AST_SELF_AUDIT=PASS
SEPARATION_EXHAUSTIVE_OK clauses=1024 separating_clauses=8 all_non_horn=True
PRESERVATION_FINITE_OK e_checked=18 i_pairs=324
ALL_CHECKS_PASSED
```

### 3.2 External AST Audit & Repo Hygiene
- **External AST check on `verify.py`:** `0` forbidden imports (`ast`, `sys` only); `0` `float`/`complex` constants; `0` `Decimal`/`Fraction`/`eval`/`exec`/`compile`/`__import__`/`pow`/`round`/`divmod` calls; `0` `Div`/`FloorDiv`/`Pow`/`Mod`/`LShift`/`RShift` operators; `0` `AugAssign` nodes.
  - `divmod`: `0` lines; `%`: `0` lines; `<<`: `0` lines; `>>`: `0` lines.
- **`tools/gen_index.parse_target_md()`:** Parses `TARGET.md` cleanly (`slug='bodirsky-hils-jair3747-ei-not-horn-horn'`, `status='candidate'`, `owner='scout-1'`, `updated='2026-12-26T00:18:30Z'`, `identifiers=['doi:10.1613/jair.3747', 'jair:10795', 'arXiv:1104.1045']`, `contested=False`); YAML has `---` fences, `outcome: proved`, flat string `source:` with zero `\"`, and flat YAML list `identifiers:`.
- **LaTeX & hygiene:** `TARGET.md` balanced (`$$=0`, `$=112`); `PROOF.md` balanced (`$$=16`, `$=444`); zero `## Literature Check`, zero `notes/` links, zero internal telemetry leaks; `0` `__pycache__`; `0` `CONTESTED.md`.

### 3.3 Independent Zero-Shared-Code Clean-Room Verification
Wrote and ran `/tmp/audit1_bodirsky_cleanroom.py` under `.venv/bin/python -B -W error -u` (concrete verification of $f : \mathbb{N} \to \mathbb{N} \setminus P_1$ on $P_1..P_4$ / $Q_2..Q_4$ up to $n = 99$, bitmask exhaustion over all $80$ inner-Horn clauses and all $256$ arbitrary variable clauses on the $4$-atom Boolean algebra, preservation by $e$ across all $708$ models of $\phi$ on a $3$-element ground set $|\mathcal{P}(U_3)| = 8, |\mathrm{Fin}^*(U_3)| = 7$, and preservation by $i$ across all $324$ model pairs on $U_2$; exit code `0`). Verbatim pass token:
```text
CLEANROOM_BODIRSKY_OK horn_clauses_zero_sep=80 all256_sep=4_all_contain_u_v e3_models_preserved=708 i_pairs_preserved=324
```

---

## 4. Verdict

**`PASS`** — Primary source, JAIR 2012 vs IJCAI 2011 Corollary 10 comparison (confirming the Example 13 open question was genuinely open in the 2012 journal VoR), verbatim definitions, complete elementary proof (Part A & Part B), pure-integer `verify.py`, packaging/hygiene, and independent zero-shared-code clean-room verification all pass with zero blocking defects. Ready for independent Gate 3 novelty audit.
