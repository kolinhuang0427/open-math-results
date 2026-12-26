# Gate 1 Independent Verification — `zanuttini-jair1170-affine-relevance-poly` (`check-1`)

**Verdict: PASS** (0 blocking defects; 2 tiny non-blocking docstring nits in `verify.py`)

- **Target:** `targets/zanuttini-jair1170-affine-relevance-poly/` (`owner: scout-4`, `outcome: proved`)
- **Primary source (VoR PDF verified directly):** Bruno Zanuttini, *"New Polynomial Classes for Logic-Based Abduction"*, *Journal of Artificial Intelligence Research* **19** (2003), pp. 1–10; `Submitted 10/02; published 7/03`.
  - Downloaded `https://jair.org/index.php/jair/article/download/10334/24699` to `scratch/zanuttini03/paper.pdf`: `155K`, `10` pp., SHA-256 `140698431f38f085e935b7f309462db6985065855361d2f488c71f7fb42a27b5` (exact match to `notes/novelty-scout-4.md`).
  - OJS landing page (`10334`): `citation_doi=10.1613/jair.1170`, `citation_date=2003/07/01`, `citation_volume=19`, `citation_firstpage=1`, `citation_lastpage=10`.
  - Visually inspected PDF pp. 1–3, 5–6, and 8 (`page_image` + `page_text`; high resolution on pp. 5–6, 8). Verbatim quotes of **Definition 2** & **Definition 3** (p. 3, incl. `"an hypothesis"`), **Proposition 2** (p. 6), and the **Section 7** relevance question (p. 8) in `TARGET.md` match the VoR PDF word-for-word.
- **Hygiene & dedup:** `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/novelty-scout-4.md` present; no `CONTESTED.md`; `0` `__pycache__`/`*.pyc`. Local dedup across `targets/`, `INDEX.md`, and `RESULTS.md` found `0` collisions (`creignou-1006.4923-positive-affine-abduction` is distinct: positive-only explanations in Post's lattice). `gen_index.parse_target_md()` clean (`status: candidate`, `outcome: proved`, `owner: scout-4`, flat `source:`, flat `identifiers: ["doi:10.1613/jair.1170", "jair:10334", "arxiv:1106.5263"]`, canonical `vor_url`, `license:`). `## Scope and Non-Claims` present (cleanly scopes out DNF Propositions 4–5, positive-literal/conjunctive-query Post-lattice `ABD(Γ)`/`IsFacet(Γ)`, witness construction, counting/enumeration, and single-polarity abducibles). Balanced `$`/`$$` (`TARGET.md`: 142/0; `PROOF.md`: 1346/12); `0` body leaks (`file://`, `notes/`, `## Literature Check`, telemetry, `\"`).

## Mathematical & Proof Audit (`PROOF.md`)

- **Step 1 (projection to $R x = r, C x = d$):** Consistent literal hypotheses identify with $(S, v)$. Handles $A = \emptyset$, $k = 0$, $r_0 = 0$, tautological ($0=0$) and contradictory ($0=1$) disjuncts of $\alpha$. RREF with $V \setminus A$ before $A$ accurately projects $\Sigma$ and $\Sigma \land \neg\alpha$ onto $A$ (free variables in $V \setminus A$ extend uniquely to pivots in $V \setminus A$). Since $W_A \subseteq U_A$ and $W_A \ne \emptyset$, $\operatorname{rowspan}(R) \subseteq \operatorname{rowspan}(R')$ and extending $R$ by linearly independent rows of $R'$ yields full-row-rank $\binom{R}{C}$ with $W_A = \{Rx = r \land Cx = d\}$. $W_A = \emptyset$ and $m = 0$ ($W_A = U_A$) cases exact.
- **Step 2 (Lemma 1):** Full row rank of $\binom{R}{C}$ yields uniqueness of $(p, q)$, hence properties (1)–(4) (in particular, no nonzero $(0, q) \in \operatorname{rowspan}(H)$). Both directions of Lemma 1 exact over $\mathbb{F}_2$.
- **Step 3 (Lemmas 2–3):** Lemma 2 strong induction exact ($\operatorname{supp}(w+u) = \operatorname{supp}(w)\setminus\operatorname{supp}(u)$ over $\mathbb{F}_2$). Lemma 3 ($\Leftarrow$) splits any $w$ along connected components of $G_B$; ($\Rightarrow$) uses RREF pivot uniqueness to show each row support $C_\rho$ is a circuit, then strong circuit elimination minimizing $|K_1 \cup K_2|$ along a path from $x_0$ to $z_t$ (all edge cases including $K_1 = K_2$ covered).
- **Step 4 (Necessity):** Decomposition $\operatorname{rowspan}(H) = \mathcal{V}_* \oplus \bar{\mathcal{V}}$ across $P_* = A_* \sqcup Z$ and $\bar{A}$ lifts uniquely via Step 2(1) to $H_{\mathrm{aug}}$ and implies $(x_*, \bar{x}') \in U_A$ and $(x_*, \bar{x}) \in W_A \iff (x_*, \bar{x}') \in W_A$. Thus restricting any explanation $E$ to $E_* = E|_{A_*}$ preserves satisfiability and entailment, forcing every best explanation to satisfy $S \subseteq A_*$. (Note $A_* \ne \emptyset$ whenever $m \ge 1$ by Step 2(2).)
- **Step 5 (Sufficiency):** Given $x_0 \in A_*$, Lemma 3 yields $(a_K, q_K) \in \mathcal{S}$. Choosing $(a, q) \in \mathcal{S}$ minimizing $|S| = |\operatorname{supp}(a)|$: Claim 1 (no nonzero $(a',0)$ with $\operatorname{supp}(a') \subsetneq S$), Claim 2 ($a \notin \operatorname{span}(\mathcal{L})$, including $\mathcal{L} = \emptyset$ when $|S|=1$), and Claim 3 (constructing $v = v^* + h$ with $\langle a', v \rangle = \beta'$ on $\mathcal{E}$ and $\langle a, v \rangle = \beta \oplus 1$) are all airtight. Final 4 checks ($x_0 \in S$, $\Sigma \land E$ SAT via Step 2(2) since $\operatorname{supp}(a') = \operatorname{supp}(a) \implies a' = a$ over $\mathbb{F}_2$, entailment by Lemma 1, and subset-minimality by Claim 3 + Lemma 1) are exact.
- **Step 6 (Complexity):** $O(k n \min(k, n)) + O((k+k') n \min(k+k', n)) + O(r_1 |A|^2) + O(n^3) + O(n^2) = O((k+k') n \min(k+k', n) + n^3)$ bit operations (since $r_0 + m \le |A| \le n$, $m \le n$, and $G_B$ has $\le 3n$ vertices and $\le 2n^2$ edges). Exact.

## Clean-Room & `verify.py` Audit

- **Independent clean-room script** (`scratch/check_zanuttini03.py`, written before reading `verify.py`, pure integer bitmasks + `collections.deque`, exit `0`):
  `ZANUTTINI03_CLEANROOM_OK curated=11 random=1200 counts={'W_empty': 662, 'W_eq_U': 153, 'W_eq_U_emptyA': 119, 'nontrivial': 277} perms=1080 decouple=266`
  Exact agreement against brute-force enumeration of all $2^n$ assignments and $3^{|A|}$ hypotheses across 11 edge cases + 1,200 random Def.-2 instances ($n=1..6$, $|A|=0..n$, $k=0..6$, $k'=1..4$); also verified column-order invariance across 1,080 extra permutations (incl. $Z$-first and reversed) and Step 4 decoupling across 266 nontrivial instances.
- **External strict AST audit** on `targets/zanuttini-jair1170-affine-relevance-poly/verify.py` (620 lines, read in full):
  ```
  EXT_AST_HITS: [('Import', 22, ['ast']), ('Import', 23, ['sys']), ('Name', 60, 'float'), ('Name', 60, 'complex')]
  ```
  (`float`/`complex` on L60 are strictly inside `isinstance(node.value, (float, complex))` in `ast_self_audit()`.) Zero `/`, `//`, `%`, `**`, `<<`, `>>`, bitwise ops, `divmod`, `pow`, `round`, `AugAssign`, `eval`, `exec`, `compile`, or `__import__`.
- **Finder's verifier** (`.venv/bin/python -B -W error -u targets/zanuttini-jair1170-affine-relevance-poly/verify.py`, exit `0`, `0` `__pycache__`/`*.pyc`):
  ```
  AST_SELF_AUDIT=PASS
  EDGE_CASES_OK count=10
  EXHAUSTIVE_N3_OK single=196 tags={'EMPTY_W': 14, 'W_EQ_U': 14, 'OK': 168} pair_disj=1820
  DETERMINISTIC_SUITE_OK checked=388 breakdown=[('EMPTY_W', 126), ('W_EQ_U', 81), ('m=1', 128), ('m=2', 46), ('m=3', 7)]
  SPARSE_SUITE_OK checked=244 m_ge_2=111
  CLAIM3_WITNESSES_OK verified=9
  ALL_CHECKS_PASSED
  ```

## Non-Blocking Docstring Nits (optional cleanup)

1. `verify.py:15-16`: docstring says `n in {4, 5, 6}, k in {1, 2, 3, 4}, k' in {1, 2, 3, 4}`, whereas `verify_random_suite` (L410–412) samples `n in {3, 4, 5}`, `k in {1, 2, 3}`, `kp in {1, 2, 3}`.
2. `verify.py:17`: docstring says `Claims 1-4`, whereas `PROOF.md` Step 5 has Claims 1–3.

## Gate 2 Notes (for `watch-1`, already assigned)

- Check OA PDFs for `Nordh–Zanuttini 2008` (`hal-00995230`), `Creignou–Zanuttini 2006` (`10.1137/S0097539704446311`), Zanuttini's 2003 technical report (cited pp. 2, 6), `2014 Local-to-Global Consistency Implies Tractability of Abduction`, and `2026 Choosing What to Observe`, plus `zbMATH Open API` (`ti:abduction` + `relevance`/`facet`/`essential`/`affine`). Do **not** call `OpenAlex` (cooldown until `~2026-12-26T04:40Z`).
