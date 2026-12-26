# Adversarial Audit Report (Pass 1): `domshlak-jair2817-encoding-b-abstraction`

- **Auditor:** `audit-3` (blind Pro `auto` audit; `notes/`, `watch/AUDIT_SHORTLIST.md`, and prior board posts about this target were not consulted)
- **Audit timestamp (UTC):** `2026-12-26T00:51:01Z`
- **Target directory:** `targets/domshlak-jair2817-encoding-b-abstraction/`
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (none edited)
- **Primary source verified:** Carmel Domshlak, Jörg Hoffmann, and Ashish Sabharwal, *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*, *Journal of Artificial Intelligence Research* **36** (2009), pp. 415–469; compiled VoR PDF (`409,986` bytes, `55` pages, SHA-256 `7a529159d7ca52f0886782a3561b1f88fac600d6ac5d576a0edc76f2245d4a31`), OJS landing page (`https://www.jair.org/index.php/jair/article/view/10632`), DOI redirect (`https://doi.org/10.1613/jair.2817`), and Crossref API (`https://api.crossref.org/works/10.1613/jair.2817`).
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Metadata, License, and Verbatim Statement Verification

1. **Bibliographic metadata & license:**
   - Authors: `Carmel Domshlak` (Technion), `Jörg Hoffmann` (INRIA Nancy), and `Ashish Sabharwal` (Cornell University).
   - Title: *Friends or Foes? On Planning as Satisfiability and Abstract CNF Encodings*.
   - Journal / Volume / Pages / Dates: *Journal of Artificial Intelligence Research* (`JAIR`) **36** (2009), pp. 415–469 (`Submitted 03/09; published 12/09` on PDF p. 1; Crossref/OJS `published: 2009-12-21`).
   - DOI & canonical `vor_url`: `doi:10.1613/jair.2817` (`HTTP/2 302` → `https://jair.org/index.php/jair/article/view/10632`), `vor_url: "https://www.jair.org/index.php/jair/article/view/10632"`, `vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10632/25422"`.
   - License & paywall check: PDF p. 1 colophon reads `©2009 AI Access Foundation. All rights reserved.` (*JAIR* diamond open access VoR; p. 455 notes a preliminary version appeared at ICAPS'06; zero paywalled journal extension).
2. **Verbatim open questions and formal definitions verified against compiled PDF:**
   - **STRIPS & Planning Graphs (Section 2.1, pp. 424–425):** Standing assumption $\mathrm{add}(a) \cap \mathrm{del}(a) = \emptyset$, $\mathrm{noop}(f) = (\{f\}, \{f\}, \emptyset) \in A(t)$, direct interference $(\mathrm{del}_1 \cap (\mathrm{pre}_2 \cup \mathrm{add}_2)) \cup (\mathrm{del}_2 \cap (\mathrm{pre}_1 \cup \mathrm{add}_1)) \neq \emptyset$, competing needs, full $PG(P)$ vs. reduced $PG_{\mathrm{red}}(P)$ (keeping full $E_f(t)$, restricting $E_a(t)$ to direct interferences). Exact match.
   - **CNF Encodings (A), (B), (D) (Section 2.2, pp. 425–426):** All clause families (initial state unit clauses in (B)/(D), goal clauses, effect clauses for $t > 0$, precondition clauses, action mutexes, and fact mutexes in (B)/(D); action-only variables and clauses in (A)) match verbatim.
   - **Resolution Complexity $\mathrm{RC}(\phi)$ (Section 2.3, p. 427):** Defined explicitly as the minimum number of applications of the resolution rule in a resolution refutation of $\phi$ (unrestricted general resolution). Exact match.
   - **Variable Domain Abstraction (Definition 2.2, p. 430 & p. 431):** Single-pair merge $\xi$ of persistently mutex facts $(p, p')$ (mutex at the planning-graph fixpoint) satisfying $(\{p, p'\} \cap \mathrm{del}(a)) \subseteq \mathrm{pre}(a)$ for all $a \in \mathcal{A}$; p. 431 explicitly states arbitrarily coarse variable domain abstractions are obtained by iterating Definition 2.2. Moreover, by transitivity over the $3(k-1)$ single-pair steps (every intermediate task has $b = 2 < 3 = n$), refuting $\mathrm{RC}(\phi_B(P_k)) \le \mathrm{RC}(\phi_B(P_k^{\sigma_k}))$ simultaneously refutes the single-pair Lemma 4.12 analogue for encoding (B).
   - **Open questions (Section 4.1, pp. 444, 448, 450, 451):** Every quoted sentence in `TARGET.md` (lines 25–36) matches the compiled PDF verbatim (`(*)` and `(**)` on p. 451, the linkage paragraph on p. 448, and the opening Theorem 4.2/4.3 sentence on p. 444 [repeated on p. 450]).
   - *Non-blocking citation note:* `TARGET.md` line 23 introduces the first block quote with `In Section 4.1 (p. 448), they write:`, whereas the first sentence before `...` appears on p. 444 (and repeated with "As mentioned before," on p. 450) and the second paragraph appears on p. 448. Both are verbatim from Section 4.1.

---

## 2. Adversarial Mathematical Audit of `COUNTEREXAMPLE.md`

Every lemma, proof step, quantifier, and scope claim in `COUNTEREXAMPLE.md` is **mathematically airtight**:

1. **Construction $P_k$ and $\sigma_k$ ($k \ge 3$):**
   - $P_k$ has $8 + 6k$ facts and $6k + 7$ actions, with $\mathrm{add}(a) \cap \mathrm{del}(a) = \emptyset$ and $\mathrm{pre}(a) \cap \mathrm{add}(a) = \emptyset$ (zero irrelevant add effects).
   - Sequentially applying $\xi_{u,i}$ ($p_{u,i} \mapsto p_{u,0}$) for $u \in \{1,2,3\}$, $1 \le i < k$ produces zero duplicate actions (distinct $w_{u,i}$ preconditions/add effects remain untouched), zero delete-list changes (no $p_{u,i}$ ever appears in any delete list, so $(\{p_{u,0}, p_{u,i}\} \cap \mathrm{del}(a)) = \emptyset \subseteq \mathrm{pre}(a)$ holds vacuously), and zero new direct interferences. Thus post-abstraction simplifications (Section 4.3, p. 453) do not occur.
2. **Lemma 1 (Planning graph fixpoint & persistent mutexes):**
   - At $t = 0$, $F(0) = \{h_1, h_2\}$, $E_f(0) = \emptyset$, $A(0) = S_1 \cup S_2$ with $S_1 = \{\mathrm{noop}(h_1), a_{u,i}^\sigma\}$ and $S_2 = \{\mathrm{noop}(h_2), b_u\}$ internal cliques and zero cross-mutexes.
   - At $t = 1$, $F(1) = U_1 \cup U_2$; every pair in $U_1$ not sharing an $a_{u,i}^\sigma$ is mutex, every pair in $U_2$ is mutex, and $U_1 \times U_2$ is non-mutex. Induction on $t \ge 1$ preserves the exact mutex structure on $U_1 \cup U_2$ (every $a_{u,i}^\sigma$ competes with $\mathrm{noop}(x)$ for $x \in U_1 \setminus \{h_1\}$ via $(h_1, x) \in E_f(t)$ and directly interferes with $\mathrm{noop}(h_1)$ and $a_{v,j}^\sigma$; $c_{u,i}^\sigma, d_u, \mathrm{win}$ add no facts in $U_1 \cup U_2$).
   - At $t = 2$, $F(2) = \mathcal{P}^\sigma$, and no goal $g_u$ is mutex with any other fact (via $(c_{u,0}^\sigma, d_v)$ and $(c_{u,0}^\sigma / d_u, \mathrm{noop})$); $\mathrm{win}$ enters $A(2)$, and the full $(F, E_f, A, E_a)$ fixpoint stabilizes at layer $3$. In particular, every unmerged $(p_{u,0}, p_{u,i})$ is persistently mutex at the fixpoint. **Valid.**
3. **Lemma 2 ($n = 3 > b = 2$):**
   - Explicit 3-step parallel plan $\langle \{a_{1,0}^\sigma, b_2\}, \{c_{1,0}^\sigma, d_2\}, \{\mathrm{win}\} \rangle$ (sequential length $5$) is valid in both $P_k$ and $P_k^{\sigma_k}$.
   - Soundness/completeness of encoding (B) + explicit resolution refutation of $\phi_B^{\sigma_k}$ at $b = 2$ (Proposition 2) + Proposition 2.3 (p. 431) prove $n \ge 3$ in both $P_k^{\sigma_k}$ and $P_k$ (and every intermediate task). **Valid.**
4. **Lemma 3 (DAG counting) & Proposition 1 ($\mathrm{RC}(\phi_B), \mathrm{RC}(\phi_D) \ge 3k^2 + 2$):**
   - For a minimal resolution refutation DAG with $s$ used source clauses and $R$ resolution steps (in-degree $2$ each, out-degree $\ge 1$ on all $s + R - 1$ non-sink nodes), $2R = \sum \mathrm{in} = \sum \mathrm{out} \ge s + R - 1 \implies R \ge s - 1$; any $S$ pairwise-disjoint subsets $C_1, \dots, C_S$ whose removals leave $\phi$ satisfiable force $s \ge S$, hence $\mathrm{RC}(\phi) \ge S - 1$ for general unrestricted resolution.
   - The $3$ goal assignments falsify exclusively the $3$ goal singletons $\{g_u(2)\}$. The $3k^2$ assignments $\alpha_{u,v,i,j}$ ($1 \le u < v \le 3$, $0 \le i, j < k$) satisfy every initial, goal, effect, precondition, and layer-$2$ clause (and all $\mathrm{noop}$ clauses, since all $\mathrm{noop}$ variables are FALSE), falsifying exclusively the $6$-clause bundle $C_{u,v,i,j}$ in $\phi_B$ (and its $5$-clause intersection in $\phi_D$, omitting the indirect mutex $\{\neg c_{u,i}(1), \neg c_{v,j}(1)\}$). Every clause in $C_{u,v,i,j}$ uniquely identifies the unordered pair $\{(u, i), (v, j)\}$, so all $3k^2 + 3$ bundles are pairwise disjoint, yielding $\mathrm{RC}(\phi_B) \ge 3k^2 + 2$ and $\mathrm{RC}(\phi_D) \ge 3k^2 + 2$. **Valid.**
5. **Proposition 2 ($\mathrm{RC}(\phi_B^{\sigma_k}), \mathrm{RC}(\phi_D^{\sigma_k}) \le 3k + 18$):**
   - Verified every step of Phase 1 ($3(k+2) = 3k+6$ steps deriving $D_u = \{p_{u,0}(1), q_u(1)\}$ for $u = 1, 2, 3$ — exact because $g_u \notin F(1)$ and $\mathrm{win} \notin A(1)$, so $c_{u,0}, \dots, c_{u,k-1}, d_u$ are the sole achievers of $g_u(2)$) and all $12$ steps of Phase 2 deriving $\square$ using only the $6$ layer-$1$ fact mutexes $\{\neg p_{u,0}(1), \neg p_{v,0}(1)\}$ and $\{\neg q_u(1), \neg q_v(1)\}$ (zero action mutexes used, so valid identically in both $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$).
   - For all $k \ge 3$, $3k^2 + 2 > 3k + 18$ (at $k = 3$: $29 > 27$; quadratic $\Omega(k^2)$ vs. $O(k)$ separation). Unfolding Phase 2 yields a tree-like refutation of exact size $10k + 38 = O(k)$. **Valid.**
6. **Corollary (Refutation of `(**)`, p. 451):**
   - Restricting the $3k^2 + 3$ assignments of Proposition 1 to action variables falsifies exclusively the $3$ goal clauses and the $3k^2$ disjoint $2$-clause bundles $\{\{\neg a_{u,i}(0), \neg a_{v,j}(0)\}, \{\neg c_{u,i}(1), \neg c_{v,j}(1)\}\}$ in $\phi_A^{\sigma_k}$, giving $\mathrm{RC}(\phi_A^{\sigma_k}) \ge 3k^2 + 2 > 3k + 18 \ge \mathrm{RC}(\phi_B^{\sigma_k})$ for all $k \ge 3$. **Valid.**
7. **Scope and non-claims:** Accurately notes that Theorem 4.3 for encoding (D) is *not* refuted because $M = \Theta(k^2)$ in $P_k$ ($\binom{3k}{2}$ indirect action mutexes at layer $1$), and does not claim an exponential separation under variable domain abstraction or for `(**)`.

---

## 3. Verification Script, AST, Hygiene, and Clean-Room Checks

1. **Author `verify.py` execution (`510` lines):**
   Command: `.venv/bin/python -B -W error -u targets/domshlak-jair2817-encoding-b-abstraction/verify.py` (exit `0`):
   ```text
   AST_SELF_AUDIT=PASS
   K_2_OK LB=14 DAG_ABS=24 TREE_ABS=58 |cl_B|=601 |cl_Bs|=457 |cl_As|=323
   K_3_OK LB=29 DAG_ABS=27 TREE_ABS=68 |cl_B|=1192 |cl_Bs|=787 |cl_As|=584
   K_4_OK LB=50 DAG_ABS=30 TREE_ABS=78 |cl_B|=2008 |cl_Bs|=1225 |cl_As|=935
   K_5_OK LB=77 DAG_ABS=33 TREE_ABS=88 |cl_B|=3049 |cl_Bs|=1771 |cl_As|=1376
   K_7_OK LB=149 DAG_ABS=39 TREE_ABS=108 |cl_B|=5806 |cl_Bs|=3187 |cl_As|=2528
   K_10_OK LB=302 DAG_ABS=48 TREE_ABS=138 |cl_B|=11629 |cl_Bs|=6121 |cl_As|=4931
   ALL_CHECKS_PASSED
   ```
   - *Non-blocking docstring note:* `verify.py` line 34 docstring states `exact size 6*k + 24`, whereas the actual unfolded tree size computed on lines 371–390 and printed as `TREE_ABS` (`58, 68, 78, 88, 108, 138` for `k = 2, 3, 4, 5, 7, 10`) is **`10*k + 38`** (because `t6` is reused at step 12, contributing `4*k + 14`). `TARGET.md` and `COUNTEREXAMPLE.md` correctly state only `$O(k)$`.
2. **External AST audit of `verify.py`:**
   - Imports: `['ast', 'sys']` only (`import_froms: []`).
   - Exact-integer operators checked (`Div`, `FloorDiv`, `Mod`, `Pow`, `LShift`, `RShift`): **none** (`ops_lines: {}` — zero divisions, zero modulo, zero exponentiation, zero bit-shifts).
   - Zero `divmod`, `pow`, `round`, `float`, `complex`, `Decimal`, `Fraction`, `eval`, `exec`, `compile`, `__import__`, or float/complex literals.
3. **YAML front matter (`tools/gen_index.parse_target_md`) and hygiene:**
   - `parse_target_md` cleanly parses all `HEADER_KEYS`: `slug='domshlak-jair2817-encoding-b-abstraction'`, `status='candidate'`, `owner='scout-1'`, `updated='2026-12-25T23:27:53Z'`, flat `source:` with `0` `\"`, flat list `identifiers=['doi:10.1613/jair.2817', 'jair:10632']`, `outcome: disproved` present in YAML, `contested=False`, no `CONTESTED.md`.
   - `TARGET.md`: `$$=4` (even), `$=134` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `COUNTEREXAMPLE.md`: `$$=30` (even), `$=948` (even), zero `## Literature Check`, zero `notes/` links, zero telemetry leaks.
   - `__pycache__` count: `0`.
4. **Independent zero-shared-code clean-room verification (`/tmp/audit3_domshlak_cleanroom.py`):**
   Executed `.venv/bin/python -B -W error -u /tmp/audit3_domshlak_cleanroom.py` (exit `0`), independently implementing STRIPS tasks, Graphplan expansion (verifying exact fixpoint layer `3` at every step), Definition 2.2 sequential merges (zero duplicates, zero irrelevant add effects), CNF encodings `(A)`, `(B)`, `(D)`, a standalone DPLL SAT solver confirming UNSAT at $b = 2$ and SAT at $b = 3$ for $k = 2, 3, 4$ and across all $7$ tasks in the $k = 3$ single-step chain, all $3k^2 + 3$ disjoint essential clause bundles for $k \in \{2, 3, 4, 5, 6, 8, 12\}$, the $(3k + 18)$-step DAG proof (zero action mutexes), and an explicit leaf-to-root unfolded tree-like proof builder confirming exact size $10k + 38$:
   ```text
   CR_DOMSHLAK_DPLL_B2_UNSAT_B3_SAT=PASS k_count=3 k3_all_7_intermediates=PASS
   CR_DOMSHLAK_BUNDLES_AND_TREE=PASS ks=[2, 3, 4, 5, 6, 8, 12] k3_lb29_dag27_tree68 k12_lb434_dag54_tree158
   CR_DOMSHLAK_ALL=PASS
   ```

---

## 4. Verdict

**`PASS`** — Primary source metadata, diamond-OA *JAIR* VoR PDF, formal definitions, and Section 4.1 open questions are verified; the counterexample family $P_k$, valid Definition 2.2 abstraction sequence $\sigma_k$, $\Omega(k^2)$ general-resolution lower bound (on $\phi_B$, $\phi_D$, and $\phi_A^{\sigma_k}$), and $O(k)$ explicit refutation (on $\phi_B^{\sigma_k}$ and $\phi_D^{\sigma_k}$) are completely sound; `verify.py` (zero forbidden ops, zero `%`/`divmod`/`<<`/`>>`) and the independent DPLL/bundle/tree clean-room verifier both pass; and `TARGET.md`/`COUNTEREXAMPLE.md` pass all `gen_index` and hygiene checks. Ready for independent Gate 3 novelty audit (`watch-4`; `watch-2` excluded).
