# Complete Resolution of Equivalence and Containment for Count-Distinct Queries with Comparisons

- **Target:** `targets/harari-1509.00100-countd-discrete-cont/` (`arXiv:1509.00100v1`, 2015-09-01, 11.3 yr)
- **Authors of primary source:** Babak Bagheri Harari (also indexed as Hariri) and Val Tannen, *"Decidability of Equivalence of Aggregate Count-Distinct Queries"*
- **Worker:** `n3-atk-7`
- **Date (UTC):** `2026-12-29`
- **Label:** `written proof, with key lemmas and reduction mechanically checked (zero-float stdlib Python); not peer-reviewed`
- **Primary source paths:** `tools/.arxiv_cache/eprint/1509.00100/conclusion.tex` (L3–11), `preliminaries.tex` (L6–8, L55–73, L129–165), `equivalence.tex` (L344–448), `introduction.tex` (L1–45), `general-aggregate-queries.tex` (L3–50), `main.bbl` (L1–29)
- **Companion verification script:** `notes/n3-atk-7-verify.py` (pure stdlib, zero floating point, exits `0`)

---

## 0. Executive Summary & Verbatim Open Questions

From `tools/.arxiv_cache/eprint/1509.00100/conclusion.tex:L6–11` (`arXiv:1509.00100v1`):

> "It is still open what will happen over discrete domains. Since we address the problem of equality through checking isomorphism, another legitimate open question is what will happen to the problem of containment of count-distinct queries."

As recorded in `TARGET.md` and `notes/gate1-refresh-and-probe-scout-1.md`, `arXiv:1509.00100v1` was never revised beyond an incomplete draft (`% to continue ....` at `equivalence.tex:L363`, `% to be completed` at `equivalence.tex:L447`), and its claimed dense-domain `core+flip` equivalence characterization (`equivalence.tex:L388–448`) is false as stated (refuted by $A(x_1) \land A(x_2) \land A(y) \land x_1 < y < x_2$ vs. $x_1 < x_2 < y$, both evaluating to $\max(0, |A^I|-2)$). Moreover, Sara Cohen (*"Few Rows Tell Them Apart: Equivalence of Queries Mixing Set and Bag Semantics"*, `arXiv:2609.09978v1`, 2026-09-09) confirms that equivalence with general comparisons remained open even over $\mathbb{Q}$ (`comparisons-rewrite.tex:L198–211`, `conclusion.tex:L11–13`).

We give a **complete, self-contained resolution** of **both** open questions—and simultaneously supply a complete proof fixing the broken dense-domain equivalence theorem—yielding a sharp decidability dichotomy across **every** standard notion of equivalence and containment, over **both** dense ($\mathbb{Q}, \mathbb{R}$) and discrete ($\mathbb{Z}, \mathbb{N}$) linearly ordered domains:

| Problem | Definition (for all finite $I$ over $\Delta$, all $\bar{a}$) | Dense ($\mathbb{Q}, \mathbb{R}$) | Discrete ($\mathbb{Z}, \mathbb{N}$) | Result |
|---|---|---|---|---|
| **Equivalence** ($q_1 \equiv q_2$) | $q_1(I) = q_2(I)$, i.e. $|\phi_1(\bar{a}, I)| = |\phi_2(\bar{a}, I)|$ | **$\Pi_2^p$-complete** | **$\Pi_2^p$-complete** | **Theorem 1** |
| **Tuple-containment** ($q_1 \subseteq q_2$, Cohen 2005) | $q_1(I) \subseteq q_2(I)$, i.e. $|\phi_1(\bar{a}, I)| \ge 1 \Rightarrow |\phi_1(\bar{a}, I)| = |\phi_2(\bar{a}, I)|$ | **$\Pi_2^p$-complete** | **$\Pi_2^p$-complete** | **Theorem 2** |
| **Cardinality / subbag containment** ($q_1 \sqsubseteq_{\le} q_2$, `1509.00100` Lemma `lem:flip-char` & Cohen 2006/2026) | $|\phi_1(\bar{a}, I)| \le |\phi_2(\bar{a}, I)|$ | **$\Pi_1^0$-complete (undecidable)** | **$\Pi_1^0$-complete (undecidable)** | **Theorem 3** |

Highlights:
1. **Theorem 1 (Small-Model Property & $\Pi_2^p$-Completeness of Equivalence):** A discrete second-difference / witness-hypergraph counting argument proves that any two inequivalent count-distinct conjunctive queries $q_1(\bar{x}, \mathrm{countd}(y))$ and $q_2(\bar{x}, \mathrm{countd}(y))$ (with arbitrary variable-variable and variable-constant comparisons in $\{=, <, \le, >, \ge, \neq\}$, arbitrary constants, arbitrary grouping variables $\bar{x}$, even for **unions** of CQs, and even under any downward-closed class of integrity constraints such as keys, FDs, EGDs, and denial constraints) already disagree on a finite database instance with at most
   $$4 r m^2 + 1$$
   tuples (where $r$ is the maximum relation arity and $m = \max_{t \in \{1, 2\}} (|\mathrm{rel}(q_t)| + |\mathrm{var}(q_t)|)$, tightening to $\max_t |\mathrm{rel}(q_t)|$ for safe queries). Over $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$ this yields a $\Pi_2^p$ decision procedure—improving `1509.00100`'s broken $\Delta_3^p$ claim to the exact $\Pi_2^p$-complete class and handling discrete domains uniformly. The same argument generalizes to $k$-ary `countd(y_1, ..., y_k)` (combined-semantics queries with $k$ multiset variables, **Corollary 1.4**), giving a computable bound $n \le 2(k+1)!(4r)^k m^{k+1}$ and proving decidability of combined-semantics equivalence with arbitrary comparisons over both dense and discrete domains (and $\Pi_2^p$-completeness for every fixed $k$).
2. **Theorem 2 ($\Pi_2^p$-Completeness of Tuple-Containment):** Under Cohen (2005) / Cohen–Nutt–Sagiv (2003) set-of-tuples containment $q_1(I) \subseteq q_2(I)$, an exact one-line reduction to equivalence ($q_1 \subseteq q_2 \iff q_1 \equiv q'_2$) shows tuple-containment is likewise $\Pi_2^p$-complete over both dense and discrete domains, with a polynomial counterexample bound $4r(m_1 + m_2)^2 + 1$.
3. **Theorem 3 (Undecidability of Cardinality / Subbag Containment):** Under cardinality containment $q_1 \sqsubseteq_{\le} q_2$ (as in `equivalence.tex:L401` and subbag containment of single-multiset-variable combined-semantics queries), deciding $q_1 \sqsubseteq_{\le} q_2$ is **$\Pi_1^0$-complete (undecidable)** already for **single, safe** count-distinct CQs using **only strict `<` comparisons**, over a **fixed 6-relation schema** $\{P/2, \mathrm{Col}/3, H/3, V/3, \mathrm{Cell}/4, \mathrm{Sq}/6\}$, over **every** infinite linearly ordered domain $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$—both (i) with integer constants and no grouping variables ($\bar{x} = \emptyset$), and (ii) completely constant-free with grouping variables $\bar{x}$ (over any infinite linear order $\Delta$ at all). Note that this explains *why* the second-difference proof of Theorem 1 fails for $\sqsubseteq_{\le}$: $\Delta(I) = \Delta(I \setminus \{t_1\}) + \Delta(I \setminus \{t_2\}) - \Delta(I \setminus \{t_1, t_2\})$ cannot preserve non-positivity because $0 + 0 - (-1) = +1$, which is precisely what happens on a valid tiling instance!

*(Note on `scout-1`'s cluster-blowup remark: our Theorem 3 instance is consistent with the cluster-blowup lemma—replacing the unique accepting tile $y_*$ by a cluster of size $\ge 2$ triggers the duplicate-accept detector $\widehat{\mathrm{Bad}}_{p_0}$, restoring $|\phi_1(J[w])| \le |\phi_2(J[w])|$.)*

---

## 1. Gate 1 Novelty Receipt (Through `2026-12-29T20:42Z`)

- **Repository dedup:** `ls -d targets/*1509* targets/*countd* targets/*harari*` returns only `targets/harari-1509.00100-countd-discrete-cont` (plus unrelated `1509.*` slugs); `grep -nF "1509.00100" INDEX.md RESULTS.md STATUS.md` returns only line 2001 of `INDEX.md` (this target).
- **`tools/novelty_grep.py`:** `"1509.00100" "count-distinct" "Bagheri Harari" "countd" "Harari"` $\to$ 10 matches across 10/1179 files, all unrelated (`countdown` in Lean/Hexagon, and David Harari / Tamás Szamuely on Tate–Shafarevich groups).
- **`tools/isitsolved_watch.py query --no-fail`:** `"1509.00100"` (1 unrelated TRIP-Stern report), `"count-distinct"` (top hits all unrelated combinatorics/number theory), `"Harari"` (unrelated Harary/graph hits), `"Hariri"` (0 hits).
- **`watch/` recursive grep** for `1509.00100|count-distinct|Bagheri|Harari|Hariri`: 0 relevant matches (only `Muhammad Rifqi Hariri` botany paper and unrelated `1509.*` entries).
- **arXiv API (`export.arxiv.org`, `2026-12-29T20:28Z`–`20:41Z`):**
  - `id_list=1509.00100`: still `1509.00100v1` (2015-09-01), never revised.
  - `all:"count-distinct" AND (all:equivalence OR all:containment)`: 8 hits (`1509.00100v1`, `cs/0210028v2`, rest unrelated).
  - `all:"cntd" AND cat:cs.DB`: 0 hits.
  - `all:"count distinct" AND cat:cs.DB`: 10 hits (`1509.00100v1`, `cs/0210028v2`, rest unrelated streaming/sketches/direct-access/Shapley).
  - `all:"combined semantics" AND cat:cs.DB`: 11 hits, including `1308.4027v2` (Chirkova, comparison-free) and **`2609.09978v1`** (Sara Cohen, *"Few Rows Tell Them Apart: Equivalence of Queries Mixing Set and Bag Semantics"*, 2026-09-09). Inspected full source of `2609.09978v1`: proves $2^w |Q|$ bounds over $\mathbb{Q}$ for comparison-free combined-semantics queries and a certified class of var-const comparisons (directed/retained/isolated), plus key-pinned var-var comparisons; explicitly leaves general two-sided existential var-const comparisons, unpinned var-var comparisons, and discrete domains open (`comparisons-rewrite.tex:L198–211`, `conclusion.tex:L11–13`), and does not treat cardinality/subbag containment undecidability for `countd(y)` or cite `1509.00100`.
  - `all:"aggregate queries" AND all:equivalence AND cat:cs.DB` and `... AND all:containment ...`: no resolution of `1509.00100`.
- **Zenodo API (`2026-12-29T20:29Z`):** `"1509.00100"` $\to$ `0` hits; `"count-distinct queries"` $\to$ `0` hits.
- **OpenCitations v2 (`2026-12-29T20:28Z`):** `citations/doi:10.48550/arxiv.1509.00100` $\to$ `[]` (`0` citations).
- **Crossref API (`2026-12-29T20:28Z`):** `"count-distinct" equivalence aggregate` $\to$ no follow-up resolving `1509.00100`.
- **GitHub API (unauthenticated, `2026-12-29T20:30Z`):**
  - `users/lluiseriksson/repos?per_page=100`: 100 repos checked, only keyword overlap `ballantine-orellana-schur-square` (unrelated).
  - `search/issues?q=user:lluiseriksson+1509.00100`: 0.
  - `search/issues?q=repo:BoundlessResearch/OpenProblems+1509.00100`: 0; `"count-distinct"`: 4 PRs (`#1773`, `#1538`, `#98`, `#1350`), all unrelated; `"conjunctive" "aggregate"`: 1 issue (`#277`, deletion propagation, unrelated); `"Tannen"` / `"Harari" OR "Hariri"`: 0.
  - `search/issues?q=1509.00100` and `search/repositories?q=1509.00100` and `"count-distinct" equivalence`: all 0.
- **Web (`search_web`):** Checked citations/follow-ups of `1509.00100`, Cohen–Nutt–Sagiv (ICDT 2003, JACM 2007), Cohen (SIGMOD Record 2005, PODS 2006, VLDB J. 2009), Jayram–Kolaitis–Vee (PODS 2006, bag-set containment with inequalities for *unbounded* multiset variables, not `countd(y)`), Chirkova (ICDT 2012, JCSS 2016), and Marcinkowski–Ostropolski-Nalewaja (2025, comparison-free bag containment). Note: a generic Waterloo thesis snippet summarized classical `MAX`/`MIN`/`COUNT-DISTINCT` without resolving general `var-var` comparisons (as confirmed by Cohen `2609.09978v1` in Sep 2026 stating no equivalence characterization or decision procedure existed for general comparisons).
- **Honest residuals (not covered):** OpenAlex returned `HTTP 429` (daily IP budget); Semantic Scholar returned `HTTP 429`; GitHub *code* search API returned `HTTP 401` (no auth token, `gh` CLI not installed); `lluiseriksson` repo check covered first page of 100 repos only; paywalled conference proceedings not indexed on arXiv/Crossref/web.

---

## 2. Exact Preliminaries and Semantics

We follow `1509.00100` (`preliminaries.tex:L6–8, L55–73, L129–165`; `general-aggregate-queries.tex:L3–50`), Cohen (2005, *SIGMOD Record* 34(1)), and Cohen–Nutt–Sagiv (2007, *JACM* 54(2)).

- **Domain:** Let $(\Delta, <)$ be a linearly ordered set. The standard *dense* domains are $(\mathbb{Q}, <)$ and $(\mathbb{R}, <)$ (in general, any dense linear order without endpoints); the standard *discrete* domains are $(\mathbb{Z}, <)$ and $(\mathbb{N}, <)$ (with $\mathbb{N} = \{0, 1, 2, \dots\}$, and $\mathbb{Z}_{\ge 1}$ works identically).
- **Schema and databases:** A relational schema $\mathcal{S}$ is a finite set of relation symbols $R$ with integer arities $\mathrm{arity}(R) \ge 0$. Set $r := \max_{R \in \mathcal{S}} \mathrm{arity}(R)$ (with $r = 0$ if $\mathcal{S} = \emptyset$). A (finite) *database instance* $I$ over $\Delta$ is a finite set of ground relational atoms $R(a_1, \dots, a_p)$ with $R \in \mathcal{S}$, $p = \mathrm{arity}(R)$, and $a_i \in \Delta$. Its *size* is $|I|$ (number of tuples), and its *active domain* $\mathrm{adom}(I) \subseteq \Delta$ is the set of elements occurring in $I$. Note $|\mathrm{adom}(I)| \le r |I|$.
- **Count-distinct conjunctive queries:** A *count-distinct CQ with comparisons* has the form
  $$q(\bar{x}, \mathrm{countd}(y)) \leftarrow A(\bar{x}, y, \bar{z}) \land C(\bar{x}, y, \bar{z}),$$
  where $\bar{x} = (x_1, \dots, x_p)$ ($p \ge 0$) is a tuple of distinct *grouping* (distinguished) variables, $y$ is a single *aggregated* variable, $\bar{z}$ is a tuple of *existential* variables, $\mathrm{rel}(q) = A$ is a finite set of relational atoms $R(t_1, \dots, t_\ell)$ with $t_i \in \mathrm{var}(q) \cup \Delta$, and $\mathrm{comp}(q) = C$ is a finite set of comparisons $t_1 \,\rho\, t_2$ with $t_1, t_2 \in \mathrm{var}(q) \cup \Delta$ and $\rho \in \{=, <, \le\}$ (Theorem 1 and Theorem 2 also allow $\rho \in \{>, \ge, \neq\}$ and even arbitrary fixed built-in relations on $\Delta$; Theorem 3 uses **only** $\rho \in \{<\}$). Write $\mathrm{var}(q) = \{x_1, \dots, x_p, y\} \cup \bar{z}$ and $\mathrm{const}(q) \subseteq \Delta$ for the finite set of constants occurring in $q$. A query $q$ is *safe* (range-restricted) if every variable in $\mathrm{var}(q)$ occurs in at least one relational atom in $\mathrm{rel}(q)$.
  *(Note: `1509.00100` `preliminaries.tex:L157` allows $\bar{x}$ and $y$ to overlap or variables to appear only in comparisons by restricting all variable assignments to $\mathrm{adom}(I)$; our Theorem 1 proof handles both general `adom(I)`-bounded queries and safe queries cleanly.)*
- **Semantics:** Given a finite instance $I$ and a tuple $\bar{a} \in \mathrm{adom}(I)^p$, define the matched $y$-set
  $$\phi_q(\bar{a}, I) := \big\{ \sigma(y) \;\big|\; \sigma : \mathrm{var}(q) \to \mathrm{adom}(I),\ \sigma(\bar{x}) = \bar{a},\ \sigma(\mathrm{rel}(q)) \subseteq I,\ \text{and } (\Delta, <) \models \sigma(\mathrm{comp}(q)) \big\},$$
  where $\sigma$ acts as the identity on constants in $\Delta$, and set $\phi_q(\bar{a}, I) := \emptyset$ whenever $\bar{a} \notin \mathrm{adom}(I)^p$. The query output is
  $$q(I) := \big\{ (\bar{a}, |\phi_q(\bar{a}, I)|) \;\big|\; \bar{a} \in \mathrm{adom}(I)^p,\ |\phi_q(\bar{a}, I)| \ge 1 \big\}.$$
  *(Remark on ungrouped SQL empty-answer convention: when $p = 0$, returning $\{(0)\}$ instead of $\emptyset$ when $|\phi_q(I)| = 0$ leaves Theorems 1 and 3 unchanged, and makes Theorem 2 identical to Theorem 1.)*
- **Equivalence and the two containment notions:** Given $q_1(\bar{x}, \mathrm{countd}(y))$ and $q_2(\bar{x}, \mathrm{countd}(y))$ with the same grouping arity $p$:
  1. **Equivalence** ($q_1 \equiv_\Delta q_2$): for every finite instance $I$ over $\Delta$, $q_1(I) = q_2(I)$ (equivalently, $\forall \bar{a} \in \Delta^p,\ |\phi_{q_1}(\bar{a}, I)| = |\phi_{q_2}(\bar{a}, I)|$).
  2. **Tuple-containment** ($q_1 \subseteq_\Delta q_2$, Cohen 2005 / Cohen–Nutt–Sagiv 2003): for every finite $I$ over $\Delta$, $q_1(I) \subseteq q_2(I)$ (equivalently, $\forall \bar{a} \in \Delta^p,\ |\phi_{q_1}(\bar{a}, I)| \ge 1 \Rightarrow |\phi_{q_1}(\bar{a}, I)| = |\phi_{q_2}(\bar{a}, I)|$).
  3. **Cardinality / subbag containment** ($q_1 \sqsubseteq_{\le, \Delta} q_2$, cf. `equivalence.tex:L401` and combined-semantics subbag containment in Cohen 2006/2026): for every finite $I$ over $\Delta$ and every $\bar{a} \in \Delta^p$, $|\phi_{q_1}(\bar{a}, I)| \le |\phi_{q_2}(\bar{a}, I)|$.
     *(Note: when $q_1, q_2$ have disjoint head/body constants, i.e., under the standard requirement "if $(\bar{a}, k_1) \in q_1(I)$ then $\exists (\bar{a}, k_2) \in q_2(I)$ with $k_1 \le k_2$", this is identical to $|\phi_{q_1}(\bar{a}, I)| \le |\phi_{q_2}(\bar{a}, I)|$, since $k_1 \ge 1$ and $k_1 \le k_2$ forces $k_2 \ge 1$.)*

*(Separation of dense vs. discrete equivalence: take $q_1(\mathrm{countd}(y)) \leftarrow A(y) \land A(z) \land 0 < y < 2 \land 2 < z < 4$ and $q_2(\mathrm{countd}(y)) \leftarrow A(y) \land A(z) \land 0 < z < 2 \land 2 < y < 4$. Over $\mathbb{Z}$, both return $\{(1)\}$ iff $\{1, 3\} \subseteq A^I$ (else $\emptyset$), so $q_1 \equiv_{\mathbb{Z}} q_2$. Over $\mathbb{Q}$, on $I = \{A(1), A(3/2), A(3)\}$ we get $|\phi_{q_1}(I)| = 2 \neq 1 = |\phi_{q_2}(I)|$, so $q_1 \not\equiv_{\mathbb{Q}} q_2$.)*

---

## 3. Theorem 1: Polynomial Small-Model Property and $\Pi_2^p$-Completeness of Equivalence

### Lemma 1.1 (Second-Difference Bound for Witness Hypergraphs)
Let $U$ be a finite set of size $n \ge 2$, let $m \ge 0$ be an integer, and let $\mathcal{F} \subseteq 2^U$ be a family of subsets of $U$ with $|W| \le m$ for every $W \in \mathcal{F}$. Define $\chi_{\mathcal{F}} : 2^U \to \{0, 1\}$ by
$$\chi_{\mathcal{F}}(X) := \begin{cases} 1 & \text{if there exists } W \in \mathcal{F} \text{ with } W \subseteq X, \\ 0 & \text{otherwise.} \end{cases}$$
For each unordered pair $\{u, v\} \in \binom{U}{2}$ ($u \neq v$), define the second difference at $U$:
$$\delta_{\mathcal{F}}(\{u, v\}) := \chi_{\mathcal{F}}(U) - \chi_{\mathcal{F}}(U \setminus \{u\}) - \chi_{\mathcal{F}}(U \setminus \{v\}) + \chi_{\mathcal{F}}(U \setminus \{u, v\}).$$
Then the set of nonzero pairs $\mathcal{B}_2(U, \mathcal{F}) := \big\{ \{u, v\} \in \binom{U}{2} : \delta_{\mathcal{F}}(\{u, v\}) \neq 0 \big\}$ satisfies
$$|\mathcal{B}_2(U, \mathcal{F})| \le m^2.$$

*Proof.* Note first that $\chi_{\mathcal{F}}$ is monotone: $X_1 \subseteq X_2 \implies \chi_{\mathcal{F}}(X_1) \le \chi_{\mathcal{F}}(X_2)$.
- If $\mathcal{F} = \emptyset$, then $\chi_{\mathcal{F}} \equiv 0$, so $\delta_{\mathcal{F}}(\{u, v\}) = 0$ for all $\{u, v\}$ and $|\mathcal{B}_2(U, \mathcal{F})| = 0 \le m^2$.
- If $\emptyset \in \mathcal{F}$, then $\chi_{\mathcal{F}} \equiv 1$, so $\delta_{\mathcal{F}}(\{u, v\}) = 1 - 1 - 1 + 1 = 0$ for all $\{u, v\}$ and $|\mathcal{B}_2(U, \mathcal{F})| = 0 \le m^2$. (In particular this covers $m = 0$.)
- Otherwise, $\mathcal{F} \neq \emptyset$ and $1 \le |W| \le m$ for every $W \in \mathcal{F}$ (so $m \ge 1$ and $\chi_{\mathcal{F}}(U) = 1$). Fix one set $W_0 \in \mathcal{F}$ and partition $W_0 = C \sqcup D$, where
  $$C := \{ u \in W_0 : \chi_{\mathcal{F}}(U \setminus \{u\}) = 0 \}, \qquad D := \{ u \in W_0 : \chi_{\mathcal{F}}(U \setminus \{u\}) = 1 \}.$$
  For each $u \in D$, since $\chi_{\mathcal{F}}(U \setminus \{u\}) = 1$, there exists a set $W_u \in \mathcal{F}$ with $W_u \subseteq U \setminus \{u\}$ (hence $u \notin W_u$ and $|W_u| \le m$); fix one such $W_u$.

  Now take any $\{u, v\} \in \mathcal{B}_2(U, \mathcal{F})$, and set $a_{10} := \chi_{\mathcal{F}}(U \setminus \{u\})$, $a_{01} := \chi_{\mathcal{F}}(U \setminus \{v\})$, and $a_{11} := \chi_{\mathcal{F}}(U \setminus \{u, v\})$. By monotonicity, $0 \le a_{11} \le \min(a_{10}, a_{01}) \le 1$. We exhaust all four values of $(a_{10}, a_{01}) \in \{0, 1\}^2$:
  1. $(a_{10}, a_{01}) = (0, 0)$: forces $a_{11} = 0$, giving $\delta_{\mathcal{F}}(\{u, v\}) = 1$. Since $\chi_{\mathcal{F}}(U \setminus \{u\}) = 0$ and $W_0 \in \mathcal{F}$, we cannot have $W_0 \subseteq U \setminus \{u\}$, so $u \in W_0$, hence $u \in C$. Symmetrically $v \in C$, so $\{u, v\} \in \binom{C}{2}$.
  2. $(a_{10}, a_{01}) = (0, 1)$: forces $a_{11} = 0$, giving $\delta_{\mathcal{F}}(\{u, v\}) = 1 - 0 - 1 + 0 = 0$, contradicting $\{u, v\} \in \mathcal{B}_2(U, \mathcal{F})$.
  3. $(a_{10}, a_{01}) = (1, 0)$: forces $a_{11} = 0$, giving $\delta_{\mathcal{F}}(\{u, v\}) = 1 - 1 - 0 + 0 = 0$, contradiction.
  4. $(a_{10}, a_{01}) = (1, 1)$: if $a_{11} = 1$ then $\delta_{\mathcal{F}}(\{u, v\}) = 1 - 1 - 1 + 1 = 0$, contradiction. Hence $a_{11} = 0$ (and $\delta_{\mathcal{F}}(\{u, v\}) = -1$). Because $\chi_{\mathcal{F}}(U \setminus \{u, v\}) = 0$ and $W_0 \in \mathcal{F}$, we must have $W_0 \cap \{u, v\} \neq \emptyset$. Relabel $\{u, v\}$ if necessary so that $u \in W_0$. Since $\chi_{\mathcal{F}}(U \setminus \{u\}) = 1$, we have $u \in D$, so $W_u \in \mathcal{F}$ was chosen with $u \notin W_u$. Again since $\chi_{\mathcal{F}}(U \setminus \{u, v\}) = 0$ and $W_u \in \mathcal{F}$, we have $W_u \cap \{u, v\} \neq \emptyset$; since $u \notin W_u$, we must have $v \in W_u$ (and $v \neq u$).

  Therefore
  $$\mathcal{B}_2(U, \mathcal{F}) \subseteq \binom{C}{2} \cup \bigcup_{u \in D} \big\{ \{u, v\} : v \in W_u \big\}.$$
  Since $|C| \ge 0$ and $|C| + |D| = |W_0| \le m$, we have $\binom{|C|}{2} = \frac{|C|(|C|-1)}{2} \le |C| m$, and hence
  $$|\mathcal{B}_2(U, \mathcal{F})| \le \binom{|C|}{2} + \sum_{u \in D} |W_u| \le |C| m + |D| m = (|C| + |D|) m \le m^2. \qquad \square$$

*(Generalization used in Corollary 1.4: for every $d \ge 1$, the $d$-th difference $\delta_{\mathcal{F}}(S) := \sum_{T \subseteq S} (-1)^{|T|} \chi_{\mathcal{F}}(U \setminus T)$ satisfies $|\{S \in \binom{U}{d} : \delta_{\mathcal{F}}(S) \neq 0\}| \le 2^{d-1} m^d$ for all $m \ge 1$, and $0$ for $m = 0$. Proof by induction on $d$: if $\mathcal{F} \neq \emptyset$ and $\emptyset \notin \mathcal{F}$, fix $W_0 \in \mathcal{F}$. Any $S \in \binom{U}{d}$ with $\delta_{\mathcal{F}}(S) \neq 0$ must satisfy $\chi_{\mathcal{F}}(U \setminus S) = 0$ (else $\chi_{\mathcal{F}}(U \setminus T) = 1$ for all $T \subseteq S$ by monotonicity, giving $\delta_{\mathcal{F}}(S) = \sum_{T \subseteq S} (-1)^{|T|} = 0$), so $S \cap W_0 \neq \emptyset$. For $d = 1$ this gives $\le |W_0| \le m$. For $d \ge 2$, write $S = \{u\} \cup S'$ with $u \in W_0$ and $S' \in \binom{U \setminus \{u\}}{d-1}$; splitting $T \subseteq S$ by $u \notin T$ vs. $u \in T$ gives $\delta_{\mathcal{F}}(S) = \delta_{\mathcal{F}}(S') - \delta_{\mathcal{F}_u}(S')$ where $\mathcal{F}_u := \{W \in \mathcal{F} : u \notin W\} \subseteq 2^{U \setminus \{u\}}$, so $S'$ has nonzero $(d-1)$-st difference for $\mathcal{F}$ on $U$ or for $\mathcal{F}_u$ on $U \setminus \{u\}$, giving $\le |W_0| \cdot 2 \cdot 2^{d-2} m^{d-1} \le 2^{d-1} m^d$.)*

### Lemma 1.2 (Polynomial Counterexample-Size Bound for `countd` Equivalence)
Let $\Delta$ be any domain (equipped with any fixed family of built-in predicates, in particular $\{=, <, \le, >, \ge, \neq\}$), and let $\mathcal{S}$ be a finite schema of maximum arity $r$. Let $q_1(\bar{x}, \mathrm{countd}(y))$ and $q_2(\bar{x}, \mathrm{countd}(y))$ be two count-distinct CQs (or unions of CQs) with built-in predicates and constants from $\Delta$, and set
$$m := \max_{t \in \{1, 2\}} \big(|\mathrm{rel}(q_t)| + |\mathrm{var}(q_t)|\big)$$
(for UCQs, taking the maximum over all disjuncts; for safe queries, $|\mathrm{rel}(q_t)| \ge 1$ automatically since $y \in \mathrm{var}(q_t)$, and we may tighten to $m := \max_{t \in \{1, 2\}} |\mathrm{rel}(q_t)|$). Let $\mathcal{C}$ be any class of finite database instances over $\mathcal{S}$ and $\Delta$ that is closed under taking subsets (in particular, all finite instances, or all finite instances satisfying any set of keys, FDs, EGDs, and denial constraints).

If there exists $I_0 \in \mathcal{C}$ with $q_1(I_0) \neq q_2(I_0)$, then there exists $I \in \mathcal{C}$ with $q_1(I) \neq q_2(I)$ and
$$|I| \le 4 r m^2 + 1, \qquad |\mathrm{adom}(I)| \le r(4 r m^2 + 1).$$

*Proof.* Note $m \ge 1$ since $y \in \mathrm{var}(q_t)$. Choose $I \in \mathcal{C}$ with $q_1(I) \neq q_2(I)$ minimizing $n := |I|$. If $n \le 1$, then $n \le 4 r m^2 + 1$ holds trivially. Assume $n \ge 2$. Since $q_1(I) \neq q_2(I)$, there exists $\bar{a} \in \mathrm{adom}(I)^p$ such that $|\phi_{q_1}(\bar{a}, I)| \neq |\phi_{q_2}(\bar{a}, I)|$. Set $B := \mathrm{adom}(I)$ and $s := |B| \le r n$. (Notice $s \ge 1$, so $r \ge 1$.)

For every $t \in \{1, 2\}$ and $b \in B$, let $\mathcal{F}_{t, b} \subseteq 2^I$ be the collection of all subsets $W \subseteq I$ with $|W| \le m$ for which there exists a disjunct $\psi$ of $q_t$ and an assignment $\sigma : \mathrm{var}(\psi) \to \mathrm{adom}(W)$ such that $\sigma(\bar{x}) = \bar{a}$, $\sigma(y) = b$, $\sigma(\mathrm{rel}(\psi)) \subseteq W$, and $\Delta \models \sigma(\mathrm{comp}(\psi))$.

We verify that for every subset $J \subseteq I$ and every $b \in B$, $b \in \phi_{q_t}(\bar{a}, J)$ if and only if there exists $W \in \mathcal{F}_{t, b}$ with $W \subseteq J$:
- ($\Leftarrow$) If $W \in \mathcal{F}_{t, b}$ and $W \subseteq J$, then $\mathrm{adom}(W) \subseteq \mathrm{adom}(J)$, so the witnessing $\sigma$ maps $\mathrm{var}(\psi)$ into $\mathrm{adom}(J)$ (in particular $\bar{a} \in \mathrm{adom}(J)^p$), sends $\mathrm{rel}(\psi)$ into $W \subseteq J$, preserves comparisons, and maps $y \mapsto b$; hence $b \in \phi_{q_t}(\bar{a}, J)$.
- ($\Rightarrow$) If $b \in \phi_{q_t}(\bar{a}, J)$, pick a disjunct $\psi$ of $q_t$ and witnessing $\sigma : \mathrm{var}(\psi) \to \mathrm{adom}(J)$. Set $W_0 := \sigma(\mathrm{rel}(\psi)) \subseteq J$. (If $\psi$ is safe, then $\sigma(\mathrm{var}(\psi)) \subseteq \mathrm{adom}(W_0)$, so $W := W_0$ already satisfies $|W| \le |\mathrm{rel}(\psi)| \le m$ and $W \in \mathcal{F}_{t, b}$.) In general, for each $v \in \mathrm{var}(\psi)$ with $\sigma(v) \notin \mathrm{adom}(W_0)$, choose one tuple $\tau_v \in J$ containing $\sigma(v)$ (which exists since $\sigma(v) \in \mathrm{adom}(J)$), and set $W := W_0 \cup \{\tau_v\}$. Then $W \subseteq J$, $|W| \le |\mathrm{rel}(\psi)| + |\mathrm{var}(\psi)| \le m$, and $\sigma(\mathrm{var}(\psi)) \subseteq \mathrm{adom}(W)$, so $W \in \mathcal{F}_{t, b}$.

Since $\phi_{q_t}(\bar{a}, J) \subseteq \mathrm{adom}(J) \subseteq B$ for every $J \subseteq I$, setting $\Delta_{\bar{a}}(J) := |\phi_{q_1}(\bar{a}, J)| - |\phi_{q_2}(\bar{a}, J)|$ gives
$$\Delta_{\bar{a}}(J) = \sum_{b \in B} \big(\chi_{\mathcal{F}_{1, b}}(J) - \chi_{\mathcal{F}_{2, b}}(J)\big).$$
Now let $\{u, v\} \in \binom{I}{2}$ be any unordered pair of distinct tuples in $I$. Since $\mathcal{C}$ is closed under subsets, $I \setminus \{u\}$, $I \setminus \{v\}$, and $I \setminus \{u, v\}$ all belong to $\mathcal{C}$ and have size strictly smaller than $n$. By minimality of $n$, $q_1$ and $q_2$ agree on each of these three instances, so $\Delta_{\bar{a}}(I \setminus \{u\}) = \Delta_{\bar{a}}(I \setminus \{v\}) = \Delta_{\bar{a}}(I \setminus \{u, v\}) = 0$. (This holds whether or not $\bar{a}$ lies in the active domain of the reduced instance, since by definition $\phi_{q_1}(\bar{a}, J) = \phi_{q_2}(\bar{a}, J) = \emptyset$ whenever $\bar{a} \notin \mathrm{adom}(J)^p$.) By contrast, $\Delta_{\bar{a}}(I) \neq 0$. Therefore,
$$\sum_{b \in B} \big(\delta_{\mathcal{F}_{1, b}}(\{u, v\}) - \delta_{\mathcal{F}_{2, b}}(\{u, v\})\big) = \Delta_{\bar{a}}(I) - 0 - 0 + 0 = \Delta_{\bar{a}}(I) \neq 0.$$
Hence every pair $\{u, v\} \in \binom{I}{2}$ belongs to $\mathcal{B}_2(I, \mathcal{F}_{t, b})$ for at least one $(t, b) \in \{1, 2\} \times B$. By Lemma 1.1 and a union bound,
$$\frac{n(n - 1)}{2} = \left|\binom{I}{2}\right| \le \sum_{t=1}^{2} \sum_{b \in B} |\mathcal{B}_2(I, \mathcal{F}_{t, b})| \le 2 s m^2 \le 2 r n m^2.$$
Dividing by $n / 2 > 0$ yields $n - 1 \le 4 r m^2$, i.e., $n \le 4 r m^2 + 1$. Since $|\mathrm{adom}(I)| \le r n$, the second inequality follows. $\square$

*(Remark on $\mathrm{adom}(I) \cup C$ semantics: for unsafe queries where variables may also take values in $C = \mathrm{const}(q_1) \cup \mathrm{const}(q_2)$ outside $\mathrm{adom}(I)$, taking $B := \mathrm{adom}(I) \cup C$ yields $s \le r n + |C|$ and $\frac{n(n-1)}{2} \le 2(rn + |C|)m^2$, giving $n \le 4rm^2 + 1 + 2m\sqrt{|C|}$—still polynomial. For safe queries, $\mathrm{adom}(I)$ and $\mathrm{adom}(I) \cup C$ and unrestricted-$\Delta$ semantics all coincide.)*

### Lemma 1.3 (Canonical Finite Domain for Ordered Domains)
Let $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$ and let $C = \{c_1 < c_2 < \dots < c_s\} \subseteq \Delta$ be a finite set of constants (with $C \subseteq \mathbb{Q}$ for $\mathbb{Q}$, $C \subseteq \mathbb{Z}$ for $\mathbb{Z}$, $C \subseteq \mathbb{N}$ for $\mathbb{N}$; for $\mathbb{R}$, given constants in $\mathbb{Q}$ or algebraic reals whose order is decidable). For any integer $N \ge 1$, there exists a finite subset $D_N \subseteq \Delta$ with $C \subseteq D_N$ and $|D_N| \le s + (s + 1) N$ (computable in time polynomial in $N$ and the binary bit-length of $C$) such that for every pair of count-distinct (U)CQs $q_1, q_2$ with comparisons in $\{=, <, \le, >, \ge, \neq\}$ and constants in $C$, any instance $I$ over $\Delta$ with $|\mathrm{adom}(I)| \le N$ and $q_1(I) \neq q_2(I)$ admits an instance $I'$ over $D_N$ with $|I'| = |I|$ and $q_1(I') \neq q_2(I')$.

*Proof.* Partition $\Delta \setminus C$ into the open intervals $G_0 = \{d \in \Delta : d < c_1\}$, $G_i = \{d \in \Delta : c_i < d < c_{i+1}\}$ ($1 \le i \le s-1$), and $G_s = \{d \in \Delta : d > c_s\}$ (if $s = 0$, take $G_0 = \Delta$ and set $D_N = \{0, 1, \dots, N-1\}$). For each $i \in \{0, \dots, s\}$, choose a subset $P_i \subseteq G_i$ of size $\min(N, |G_i|)$:
- For $\Delta \in \{\mathbb{Q}, \mathbb{R}\}$: every $G_i$ is infinite; take $P_0 = \{c_1 - N, \dots, c_1 - 1\}$, $P_s = \{c_s + 1, \dots, c_s + N\}$, and $P_i = \{c_i + \frac{j}{N+1}(c_{i+1} - c_i) : 1 \le j \le N\}$ for $1 \le i \le s-1$ (if $\Delta = \mathbb{R}$ with constants $c_i \in \mathbb{R}$, we only need the rank order of $P_i$, which is fixed by inserting $N$ fresh symbolic points in each $G_i$).
- For $\Delta = \mathbb{Z}$: take $P_0 = \{c_1 - N, \dots, c_1 - 1\}$, $P_s = \{c_s + 1, \dots, c_s + N\}$, and $P_i = \{c_i + 1, \dots, c_i + \min(N, c_{i+1} - c_i - 1)\}$ for $1 \le i \le s-1$ (note $P_i = \emptyset$ when $c_{i+1} = c_i + 1$).
- For $\Delta = \mathbb{N}$: same as $\mathbb{Z}$, except $P_0 = \{0, 1, \dots, \min(N, c_1) - 1\}$.

Set $D_N := C \cup \bigcup_{i=0}^s P_i$; clearly $|D_N| \le s + (s + 1) N$ and every element of $D_N$ has bit-length polynomial in $N$ and the encoding of $C$. Given $I$ with $|\mathrm{adom}(I)| \le N$, set $A_i := \mathrm{adom}(I) \cap G_i$. Since $A_i \subseteq G_i$ and $|A_i| \le N$, we have $|A_i| \le \min(N, |G_i|) = |P_i|$. Define $\pi : \mathrm{adom}(I) \cup C \to D_N$ by $\pi(c_i) = c_i$ for $c_i \in C$ and mapping $A_i$ strictly monotonically into the first $|A_i|$ elements of $P_i$ for each $i$. Then $\pi$ is a strictly order-preserving bijection onto its image fixing $C$ pointwise. Setting $I' := \{\, R(\pi(a_1), \dots, \pi(a_\ell)) : R(a_1, \dots, a_\ell) \in I \,\}$, we have $|I'| = |I|$, $\mathrm{adom}(I') = \pi(\mathrm{adom}(I)) \subseteq D_N$, and for every $\bar{a} \in \mathrm{adom}(I)^p$ and $b \in \mathrm{adom}(I)$, $b \in \phi_{q_t}(\bar{a}, I) \iff \pi(b) \in \phi_{q_t}(\pi(\bar{a}), I')$ (since comparisons in $\{=, <, \le, >, \ge, \neq\}$ with constants in $C$ are preserved and reflected by $\pi$). Because $\pi$ is injective, $|\phi_{q_t}(\pi(\bar{a}), I')| = |\phi_{q_t}(\bar{a}, I)|$, so $q_1(I') \neq q_2(I')$. $\square$

### Theorem 1 ($\Pi_2^p$-Completeness of Count-Distinct Equivalence, Dense and Discrete)
For every $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$ (with rational constants for $\mathbb{Q}, \mathbb{R}$ and integer constants for $\mathbb{Z}, \mathbb{N}$, encoded in binary), deciding whether $q_1 \equiv_\Delta q_2$ for two count-distinct conjunctive queries with comparisons in $\{=, <, \le\}$ (and even $\{>, \ge, \neq\}$, or for unions of such CQs, or under declared keys/FDs/EGDs of fixed arity) is **decidable and $\Pi_2^p$-complete**.

*Proof.*
**Upper bound ($\Pi_2^p$).** We place the complement (deciding $q_1 \not\equiv_\Delta q_2$) in $\Sigma_2^p = \mathrm{NP}^{\mathrm{NP}}$. Given $q_1, q_2$ (with $p$ grouping variables), compute $r = \max_{R \in \mathcal{S}} \mathrm{arity}(R)$, $m = \max_t (|\mathrm{rel}(q_t)| + |\mathrm{var}(q_t)|)$, $M_0 = 4 r m^2 + 1$, and $N = r M_0$. (All are polynomial in $|q_1| + |q_2|$; if $r = 0$, accept iff $q_1(\emptyset) \neq q_2(\emptyset)$, i.e. reject immediately since $\mathrm{adom}(I) = \emptyset$.) Construct the canonical ordered domain $D_N$ of Lemma 1.3 in polynomial time (size $|D_N| \le |C| + (|C| + 1) N$).

By Lemmas 1.2 and 1.3, $q_1 \not\equiv_\Delta q_2$ holds iff there exist a finite instance $I$ of size $n \le M_0$ over $D_N$ and a tuple $\bar{a} \in \mathrm{adom}(I)^p$ such that $|\phi_{q_1}(\bar{a}, I)| \neq |\phi_{q_2}(\bar{a}, I)|$. A nondeterministic polynomial-time Turing machine guesses $n \in \{0, \dots, M_0\}$, $I \subseteq \bigcup_{R \in \mathcal{S}} \{R\} \times D_N^{\mathrm{arity}(R)}$ of size $n$ (and checks any key/FD/denial constraint in polynomial time if present), and $\bar{a} \in \mathrm{adom}(I)^p$. For each $t \in \{1, 2\}$ and each $b \in \mathrm{adom}(I)$ (at most $2N$ queries), it calls an $\mathrm{NP}$ oracle to decide whether $b \in \phi_{q_t}(\bar{a}, I)$ (which is in $\mathrm{NP}$: guess a disjunct $\psi$ of $q_t$ and an assignment $\sigma : \mathrm{var}(\psi) \to \mathrm{adom}(I)$, and verify $\sigma(\bar{x}) = \bar{a}$, $\sigma(y) = b$, $\sigma(\mathrm{rel}(\psi)) \subseteq I$, and $\Delta \models \sigma(\mathrm{comp}(\psi))$ in polynomial time). It then sums the oracle answers to compute $|\phi_{q_1}(\bar{a}, I)|$ and $|\phi_{q_2}(\bar{a}, I)|$ and accepts iff they differ. This runs in $\mathrm{NP}^{\mathrm{NP}} = \Sigma_2^p$, so equivalence is in $\Pi_2^p$.

**Lower bound ($\Pi_2^p$-hardness).** By van der Meyden (1997, *JCSS* 54(1)), deciding containment $\alpha(\bar{x}) \sqsubseteq \beta(\bar{x})$ of safe constant-free conjunctive queries with comparisons in $\{<, \le\}$ over $\mathbb{Q}$—and hence identically over $\mathbb{R}, \mathbb{Z}, \mathbb{N}$, since constant-free queries are invariant under order-isomorphisms of finite active domains—is $\Pi_2^p$-complete. Given safe constant-free CQs $\alpha(\bar{x}), \beta(\bar{x})$ (with disjoint nondistinguished variables and the same free variables $\bar{x}$, possibly empty), introduce a fresh unary predicate $U$ and a fresh variable $y \notin \mathrm{var}(\alpha) \cup \mathrm{var}(\beta)$, and define
$$q_1(\bar{x}, \mathrm{countd}(y)) \leftarrow U(y) \land \alpha(\bar{x}), \qquad q_2(\bar{x}, \mathrm{countd}(y)) \leftarrow U(y) \land \alpha(\bar{x}) \land \beta(\bar{x}).$$
Both are safe, constant-free count-distinct CQs with comparisons in $\{<, \le\}$. If $\alpha \sqsubseteq \beta$, then for every finite $I$ and $\bar{a} \in \mathrm{adom}(I)^{|\bar{x}|}$, $I \models \alpha(\bar{a}) \implies I \models \beta(\bar{a})$, so $\phi_{q_1}(\bar{a}, I) = \phi_{q_2}(\bar{a}, I)$ and $q_1 \equiv_\Delta q_2$. Conversely, if $I \models \alpha(\bar{a})$ and $I \not\models \beta(\bar{a})$, pick any $u_0 \in \Delta$ (taking $u_0 \in \mathrm{adom}(I)$ if $I \neq \emptyset$) and let $I' := I \cup \{U(u_0)\}$. Because $U$ does not occur in $\alpha, \beta$ and $\beta$ is safe, we still have $I' \models \alpha(\bar{a})$ and $I' \not\models \beta(\bar{a})$, giving $|\phi_{q_1}(\bar{a}, I')| = |U^{I'}| \ge 1 > 0 = |\phi_{q_2}(\bar{a}, I')|$. Thus $\alpha \sqsubseteq \beta \iff q_1 \equiv_\Delta q_2$, establishing $\Pi_2^p$-hardness. (When $\alpha, \beta$ are Boolean, $q_1, q_2$ are also ungrouped, $\bar{x} = \emptyset$.) $\square$

### Corollary 1.4 (Multi-Attribute `countd(y_1, ..., y_k)` and Combined-Semantics Equivalence)
For $k$-attribute count-distinct (U)CQs $q_1(\bar{x}, \mathrm{countd}(\bar{y}))$ and $q_2(\bar{x}, \mathrm{countd}(\bar{y}))$ with $|\bar{y}| \le k$ ($k \ge 1$)—equivalently, combined-semantics (U)CQs with at most $k$ multiset variables over set-valued databases (Cohen 2006, 2009, `arXiv:2609.09978v1`)—with arbitrary comparisons in $\{=, <, \le, >, \ge, \neq\}$ and constants over $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$ (under any subset-closed constraint class such as keys/FDs): any inequivalent pair disagrees on an instance of size
$$n \le 2 (k + 1)! (4 r)^k m^{k+1}$$
(assuming $r \ge 1$; for $r = 0$, $q_1 \equiv q_2$). Hence equivalence is **decidable** for all $k$ (and $\Pi_2^p$-complete for every fixed $k$).

*Proof.* Let $k_t = |\bar{y}_t| \le k$ and take $B_t := \mathrm{adom}(I)^{k_t}$ ($|B_t| \le (rn)^{k_t} \le (rn)^k$, since $s = |\mathrm{adom}(I)| \ge 1$ whenever $q_1(I) \neq q_2(I)$). Repeat the proof of Lemma 1.2 using $\Delta_{\bar{a}}(J) = \sum_{\bar{b} \in B_1} \chi_{\mathcal{F}_{1, \bar{b}}}(J) - \sum_{\bar{b} \in B_2} \chi_{\mathcal{F}_{2, \bar{b}}}(J)$ and the $(k+1)$-st difference from the remark after Lemma 1.1. If $n \ge \max(k+1, 2k) = 2k$, then $n - i \ge n/2$ for all $1 \le i \le k$, so
$$\frac{n^{k+1}}{2^k (k+1)!} \le \binom{n}{k+1} \le 2 (rn)^k \cdot 2^k m^{k+1} = 2 (2r)^k n^k m^{k+1},$$
yielding $n \le 2(k+1)!(4r)^k m^{k+1}$. If $n < 2k$, the bound holds trivially since $k, r, m \ge 1$. Applying Lemma 1.3 with $N = r \cdot 2(k+1)!(4r)^k m^{k+1}$ gives decidability (and $\Sigma_2^p$ for non-equivalence when $k$ is fixed). $\square$

---

## 4. Theorem 2: $\Pi_2^p$-Completeness of Tuple-Containment

### Theorem 2 ($\Pi_2^p$-Completeness of $q_1(I) \subseteq q_2(I)$)
For every $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$, deciding tuple-containment $q_1 \subseteq_\Delta q_2$ (i.e., $q_1(I) \subseteq q_2(I)$ for all finite $I$ over $\Delta$) for count-distinct CQs with comparisons in $\{=, <, \le\}$ (and even $\{>, \ge, \neq\}$, or UCQs) is **decidable and $\Pi_2^p$-complete**, with a counterexample-size bound of at most $4 r (m_1 + m_2)^2 + 1$ tuples (where $m_t = |\mathrm{rel}(q_t)| + |\mathrm{var}(q_t)|$).

*Proof.* Given $q_1(\bar{x}, \mathrm{countd}(y)) \leftarrow A_1(\bar{x}, y, \bar{z}_1) \land C_1(\bar{x}, y, \bar{z}_1)$ and $q_2(\bar{x}, \mathrm{countd}(y)) \leftarrow A_2(\bar{x}, y, \bar{z}_2) \land C_2(\bar{x}, y, \bar{z}_2)$, let $y', \bar{z}'_1$ be fresh variables disjoint from $\mathrm{var}(q_1) \cup \mathrm{var}(q_2)$ and define the count-distinct CQ
$$q'_2(\bar{x}, \mathrm{countd}(y)) \leftarrow A_2(\bar{x}, y, \bar{z}_2) \land C_2(\bar{x}, y, \bar{z}_2) \land A_1(\bar{x}, y', \bar{z}'_1) \land C_1(\bar{x}, y', \bar{z}'_1).$$
*(If $y$ coincides with some $x_i \in \bar{x}$, keep $x_i$ in place of $y'$ in the copied $A_1, C_1$.)*
For every finite instance $I$ over $\Delta$ and every $\bar{a} \in \mathrm{adom}(I)^p$:
- If $\phi_{q_1}(\bar{a}, I) = \emptyset$, then the conjunct $A_1(\bar{a}, y', \bar{z}'_1) \land C_1(\bar{a}, y', \bar{z}'_1)$ has no satisfying assignment, so $\phi_{q'_2}(\bar{a}, I) = \emptyset$.
- If $\phi_{q_1}(\bar{a}, I) \neq \emptyset$, then the conjunct $A_1(\bar{a}, y', \bar{z}'_1) \land C_1(\bar{a}, y', \bar{z}'_1)$ has a satisfying assignment (using disjoint variables $y', \bar{z}'_1$), so $\phi_{q'_2}(\bar{a}, I) = \phi_{q_2}(\bar{a}, I)$.

Consequently, $q'_2(I) = \{(\bar{a}, |\phi_{q_2}(\bar{a}, I)|) : \bar{a} \in \mathrm{adom}(I)^p,\ |\phi_{q_1}(\bar{a}, I)| \ge 1,\ |\phi_{q_2}(\bar{a}, I)| \ge 1\}$.
- If $q_1(I) \subseteq q_2(I)$, then every $(\bar{a}, k) \in q_1(I)$ satisfies $k \ge 1$ and $(\bar{a}, k) \in q_2(I)$, hence $|\phi_{q_2}(\bar{a}, I)| = k \ge 1$, so $(\bar{a}, k) \in q'_2(I)$; conversely every $(\bar{a}, \ell) \in q'_2(I)$ has $|\phi_{q_1}(\bar{a}, I)| = k \ge 1$ so $(\bar{a}, k) \in q_1(I) \subseteq q_2(I)$, forcing $\ell = k$ and $(\bar{a}, \ell) \in q_1(I)$. Thus $q_1(I) = q'_2(I)$.
- Conversely, if $q_1(I) = q'_2(I)$, then since $q'_2(I) \subseteq q_2(I)$ by the formula above, $q_1(I) \subseteq q_2(I)$.

Thus $q_1 \subseteq_\Delta q_2 \iff q_1 \equiv_\Delta q'_2$ (computed in polynomial time), and $|\mathrm{rel}(q'_2)| + |\mathrm{var}(q'_2)| \le m_1 + m_2$. Applying Theorem 1 gives the $\Pi_2^p$ upper bound and the counterexample-size bound $4r(m_1 + m_2)^2 + 1$. (For UCQs, $q'_2$ distributes as $\bigvee_{i, j} (\psi_{2, j} \land \psi_{1, i}[\bar{z}'_1, y'])$, each disjunct having size $\le m_1 + m_2$, and the NP oracle checks membership in $\phi_{q_2}(\bar{a}, I)$ and non-emptiness of $\phi_{q_1}(\bar{a}, I)$ directly without expanding the product.)

For $\Pi_2^p$-hardness, the reduction in Theorem 1 has $\phi_{q_2}(I) \subseteq \phi_{q_1}(I)$ and $|\phi_{q_2}(I)| \in \{0, |\phi_{q_1}(I)|\}$ for every $I$, so $q_1 \subseteq_\Delta q_2 \iff q_1 \equiv_\Delta q_2 \iff \alpha \sqsubseteq \beta$. *(Under the ungrouped SQL convention $q(I) = \{(|\phi_q(I)|)\}$, $q_1(I) \subseteq q_2(I) \iff q_1(I) = q_2(I)$ directly.)* $\square$

---

## 5. Theorem 3: Undecidability of Cardinality / Subbag Containment

We now prove that cardinality/subbag containment $q_1 \sqsubseteq_{\le, \Delta} q_2$ is **$\Pi_1^0$-complete (undecidable)** already for single, safe count-distinct CQs using **only strict `<` comparisons** over a **fixed 6-relation schema**.

### 5.1 Auxiliary Problem `RECT-TILE`

An instance of `RECT-TILE` is a tuple $\mathcal{T} = (T, t_0, t_a, T_L, T_B, T_R, \mathcal{H}, \mathcal{V})$ where $T$ is a finite set of tiles, $t_0, t_a \in T$ are distinct ($|T| \ge 2$), $T_L, T_B, T_R \subseteq T$ satisfy $t_0 \in T_L \cap T_B$ and $t_a \in T_R$, and $\mathcal{H}, \mathcal{V} \subseteq T \times T$ satisfy:
- (R1) $(t_a, t) \notin \mathcal{H}$ and $(t_a, t) \notin \mathcal{V}$ for all $t \in T$;
- (R2) if $(u, v) \in \mathcal{V}$ and $v \in T_R$, then $u \in T_R$.

A *valid tiling* of $\mathcal{T}$ of size $M \times N$ ($M, N \ge 1$) is a function $\tau : \{0, \dots, M-1\} \times \{0, \dots, N-1\} \to T$ such that:
1. $\tau(0, 0) = t_0$ and $\tau(M-1, N-1) = t_a$;
2. $\tau(0, j) \in T_L$ and $\tau(M-1, j) \in T_R$ for all $0 \le j < N$, and $\tau(i, 0) \in T_B$ for all $0 \le i < M$;
3. $(\tau(i, j), \tau(i+1, j)) \in \mathcal{H}$ for all $0 \le i < M-1$, $0 \le j < N$;
4. $(\tau(i, j), \tau(i, j+1)) \in \mathcal{V}$ for all $0 \le i < M$, $0 \le j < N-1$.

Note that (R1) automatically guarantees $\tau(i, j) \neq t_a$ for every $(i, j) \neq (M-1, N-1)$ (since otherwise either $i < M-1$ or $j < N-1$, placing $t_a$ on the left of an $\mathcal{H}$-pair or bottom of a $\mathcal{V}$-pair).

### Lemma 3.1 (`RECT-TILE` is $\Sigma_1^0$-Complete)
Deciding whether a `RECT-TILE` instance admits a valid finite tiling is $\Sigma_1^0$-complete (undecidable).

*Proof.* Membership in $\Sigma_1^0$ is immediate by enumerating $M, N \ge 1$ and $\tau$. For $\Sigma_1^0$-hardness, we reduce from the halting problem for deterministic one-tape Turing machines $\mathcal{M} = (Q, \Gamma, \sqcup, \vdash, q_0, q_{\mathrm{acc}}, \delta)$ on a semi-infinite tape $\{0, 1, 2, \dots\}$ initially holding $\vdash$ in cell $0$ and $\sqcup$ in all cells $i \ge 1$, starting at cell $0$ in state $q_0 \neq q_{\mathrm{acc}}$, where $q_{\mathrm{acc}}$ has no outgoing transitions, $\delta : (Q \setminus \{q_{\mathrm{acc}}\}) \times \Gamma \to Q \times \Gamma \times \{-1, +1\}$ (partial or total), cell $0$ is marked by $\vdash$ ($\delta(q, \vdash)$ whenever defined has the form $(q', \vdash, +1)$, and for $a \neq \vdash$, $\delta(q, a) = (q', b, d)$ has $b \neq \vdash$). Assume without loss of generality that $\delta(q_0, \vdash)$ is defined.

Define Wang-style tiles $t = (\mathrm{bot}, \mathrm{top}, \mathrm{left}, \mathrm{right}, \mathrm{side})$ with $\mathrm{side} \in \{\mathrm{L}, \mathrm{M}, \mathrm{R}\}$, fresh markers $*, \mathrm{ACC}, \mathrm{END}, \mathrm{TOP}$, and head-transfer markers $(\mathrm{R}, q), (\mathrm{L}, q)$ for $q \in Q$:
1. **Headless tiles:** for $(a, \mathrm{side})$ with either $(a, \mathrm{side}) = (\vdash, \mathrm{L})$ or ($a \in \Gamma \setminus \{\vdash\}$ and $\mathrm{side} = \mathrm{M}$):
   - $(a, a, *, *, \mathrm{side})$;
   - $(a, (q', a), (\mathrm{R}, q'), *, \mathrm{M})$ for each $q' \in Q$ (only when $\mathrm{side} = \mathrm{M}$);
   - $(a, (q', a), *, (\mathrm{L}, q'), \mathrm{side})$ for each $q' \in Q$;
   - $(a, \mathrm{TOP}, \mathrm{ACC}, \mathrm{ACC}, \mathrm{M})$ (pass-through, only when $\mathrm{side} = \mathrm{M}$).
2. **Head tiles:** for each defined $\delta(q, a) = (q', b, d)$ ($q \neq q_{\mathrm{acc}}$), letting $\mathrm{side} = \mathrm{L}$ if $a = \vdash$ and $\mathrm{side} = \mathrm{M}$ otherwise:
   - $((q, a), b, *, (\mathrm{R}, q'), \mathrm{side})$ if $d = +1$;
   - $((q, a), b, (\mathrm{L}, q'), *, \mathrm{M})$ if $d = -1$ (so $a \neq \vdash$ and $\mathrm{side} = \mathrm{M}$).
3. **Accept-initiation tiles:** $((q_{\mathrm{acc}}, \vdash), \mathrm{TOP}, *, \mathrm{ACC}, \mathrm{L})$ and $((q_{\mathrm{acc}}, a), \mathrm{TOP}, *, \mathrm{ACC}, \mathrm{M})$ for each $a \in \Gamma \setminus \{\vdash\}$.
4. **Right-sentinel tiles:** $r_{\sqcup} := (\sqcup, \sqcup, *, \mathrm{END}, \mathrm{R})$ and $t_a := (\sqcup, \mathrm{TOP}, \mathrm{ACC}, \mathrm{END}, \mathrm{R})$.

Set:
- $t_0 := ((q_0, \vdash), \vdash, *, (\mathrm{R}, q_1), \mathrm{L})$ where $\delta(q_0, \vdash) = (q_1, \vdash, +1)$;
- $T_L := \{t \in T : t.\mathrm{side} = \mathrm{L}\}$, $T_R := \{r_{\sqcup}, t_a\}$, $T_B := \{t_0\} \cup \{t \in T : t.\mathrm{side} \in \{\mathrm{M}, \mathrm{R}\},\ t.\mathrm{bot} = \sqcup\}$;
- $(u, v) \in \mathcal{H} \iff u.\mathrm{right} = v.\mathrm{left}$ and $(u.\mathrm{side}, v.\mathrm{side}) \in \{(\mathrm{L}, \mathrm{M}), (\mathrm{L}, \mathrm{R}), (\mathrm{M}, \mathrm{M}), (\mathrm{M}, \mathrm{R})\}$;
- $(u, v) \in \mathcal{V} \iff u.\mathrm{top} = v.\mathrm{bot}$, $u.\mathrm{side} = v.\mathrm{side}$, and $u.\mathrm{top} \neq \mathrm{TOP}$.

Clearly (R1) holds (no tile has $\mathrm{left} = \mathrm{END}$ or $\mathrm{bot} = \mathrm{TOP}$) and (R2) holds ($\mathcal{V}$ preserves $\mathrm{side}$). Also $t_0 \neq t_a$, $t_0 \in T_L \cap T_B$, and $t_a \in T_R$.

- **If $\mathcal{M}$ reaches $q_{\mathrm{acc}}$** in $s \ge 1$ steps visiting only cells in $\{0, \dots, W - 1\}$ ($W \ge 1$): take $M = W + 1 \ge 2$ and $N = s + 1 \ge 2$. For each time $j \in \{0, \dots, s - 1\}$ place the unique head tile at the head cell $h_j$, the matching receiving tile at $h_{j+1} = h_j + d$, idle tiles $(a, a, *, *, \mathrm{side})$ at all other $i \in \{0, \dots, W - 1\}$, and $r_{\sqcup}$ at $(W, j)$. At $j = s$, place $(a, a, *, *, \mathrm{side})$ for $0 \le i < h_s$, the accept-initiation tile at $h_s$, pass-through tiles for $h_s < i < W$, and $t_a$ at $(W, s)$. Every condition holds.
- **If $\tau$ is a valid $M \times N$ tiling:** Since $\tau(0, 0) = t_0$ has side $\mathrm{L}$ and $\tau(M-1, N-1) = t_a$ has side $\mathrm{R}$, we have $M \ge 2$; by $\mathcal{H}$ and $\mathcal{V}$, column $0$ has side $\mathrm{L}$, columns $1, \dots, M-2$ have side $\mathrm{M}$, and column $M-1$ has side $\mathrm{R}$. Because $t_a.\mathrm{top} = \mathrm{TOP}$, we have $\tau(M-1, j) = r_{\sqcup}$ (with $\mathrm{left} = *$) for all $0 \le j \le N-2$. Row $0$ has $\mathrm{bot}$ labels $(q_0, \vdash), \sqcup, \dots, \sqcup$, encoding $\mathcal{M}$'s initial configuration $C_0$ (with head in $\{0, \dots, M-2\}$ and cell $M-1$ blank). By induction on $j = 0, \dots, N-2$: assuming row $j$'s $\mathrm{bot}$ labels encode $C_j$ with unique head $(q_j, a)$ at $h_j \in \{0, \dots, M-2\}$, we must have $q_j \neq q_{\mathrm{acc}}$ (else $\tau(h_j, j).\mathrm{top} = \mathrm{TOP}$, violating $\mathcal{V}$ with $j+1 \le N-1$). Thus $\delta(q_j, a) = (q', b, d)$ is defined and $\tau(h_j, j)$ is its unique head tile. Note that no tile with $\mathrm{bot} \in \Gamma$ has $\mathrm{right} = (\mathrm{R}, \cdot)$ or $\mathrm{left} = (\mathrm{L}, \cdot)$ or (since $\mathrm{top} \neq \mathrm{TOP}$) $\mathrm{ACC}$ on either side, and column $M-1$ has $\mathrm{left} = *$. Hence walking right from $h_j$ to $M-1$ and left from $h_j$ to $0$ forces $0 \le h_j + d \le M-2$, forces $\tau(h_j + d, j)$ to receive the head in state $q'$, and forces every other cell $i \in \{0, \dots, M-2\} \setminus \{h_j, h_j + d\}$ to use $(a, a, *, *, \mathrm{side})$. Therefore row $j+1$'s $\mathrm{bot}$ labels equal row $j$'s $\mathrm{top}$ labels, which encode $C_{j+1}$. Finally, at row $j = N-1$, $\tau(M-1, N-1) = t_a$ has $\mathrm{left} = \mathrm{ACC}$. Walking left from $i = M-2$, the only tiles with $\mathrm{right} = \mathrm{ACC}$ are pass-through tiles (side $\mathrm{M}$, $\mathrm{left} = \mathrm{ACC}$) and accept-initiation tiles ($\mathrm{left} = *$). Since column $0$ has side $\mathrm{L}$, we must hit an accept-initiation tile at some $h \in \{0, \dots, M-2\}$, forcing $C_{N-1}$ to have head state $q_{\mathrm{acc}}$ at $h$. Thus $\mathcal{M}$ reaches $q_{\mathrm{acc}}$. $\square$

### 5.2 Reduction `RECT-TILE` $\to$ Count-Distinct Cardinality Containment

### Theorem 3 ($\Pi_1^0$-Completeness of Cardinality / Subbag Containment $q_1 \sqsubseteq_{\le, \Delta} q_2$)
Fix the 6-relation schema $\mathcal{S}_0 = \{P/2, \mathrm{Col}/3, H/3, V/3, \mathrm{Cell}/4, \mathrm{Sq}/6\}$.
1. For every $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$, deciding $q_1 \sqsubseteq_{\le, \Delta} q_2$ for single, safe, ungrouped ($\bar{x} = \emptyset$) count-distinct CQs over $\mathcal{S}_0$ with non-negative integer constants and **only strict `<` comparisons** is **$\Pi_1^0$-complete (undecidable)**.
2. For every infinite linearly ordered set $(\Delta, <)$, deciding $q_1 \sqsubseteq_{\le, \Delta} q_2$ for single, safe, **constant-free** count-distinct CQs over $\mathcal{S}_0$ with **only strict `<` comparisons** (and grouping variables $\bar{x}$) is **$\Pi_1^0$-hard (undecidable)**—and $\Pi_1^0$-complete for $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$.

*Proof.*
**Upper bound ($\Pi_1^0$).** For $\Delta \in \{\mathbb{Q}, \mathbb{R}, \mathbb{Z}, \mathbb{N}\}$, the complement $\neg(q_1 \sqsubseteq_{\le, \Delta} q_2)$ is in $\Sigma_1^0$: recursively enumerate $N = 1, 2, 3, \dots$ and all finite instances $I$ over the canonical domain $D_N$ of Lemma 1.3 (which preserves $|\phi_{q_t}(\bar{a}, I)|$ for all $I$ with $|\mathrm{adom}(I)| \le N$) and all $\bar{a} \in \mathrm{adom}(I)^p$, and accept if $|\phi_{q_1}(\bar{a}, I)| > |\phi_{q_2}(\bar{a}, I)|$.

**Reduction from `RECT-TILE` (Part 1).** Given a `RECT-TILE` instance $\mathcal{T} = (T, t_0, t_a, T_L, T_B, T_R, \mathcal{H}, \mathcal{V})$, relabel $T = \{1, 2, \dots, k\}$ with $t_0 = 1$ and $t_a = k$ ($k \ge 2$). Introduce three fresh wall colors $0_C, 0_L, 0_B$ and define the extended color list $\Sigma = (\gamma_1, \dots, \gamma_K)$ of length $K := k + 3$ by
$$\gamma_1 = 0_C, \quad \gamma_2 = 0_L, \quad \gamma_3 = 0_B, \quad \gamma_{3+t} = t \quad (1 \le t \le k).$$
(In particular, $\gamma_4 = t_0 = 1$ and $\gamma_K = t_a = k$.)

Define the set of valid $2 \times 2$ square index-tuples $\mathcal{S} \subseteq \{1, \dots, K\}^4$ (with $(\alpha_1, \alpha_2, \alpha_3, \alpha_4)$ corresponding to $(\text{BL}, \text{L}, \text{B}, \text{TR}) = ((i-1, j-1), (i-1, j), (i, j-1), (i, j))$):
- **Origin:** $(1, 2, 3, 4)$ (i.e. $(0_C, 0_L, 0_B, 1)$).
- **Left border:** $(2, 2, 3+t_{x'}, 3+t_y)$ for all $t_{x'} \in T_L \setminus \{k\}$, $t_y \in T_L$ with $(t_{x'}, t_y) \in \mathcal{V}$.
- **Bottom border:** $(3, 3+t_x, 3, 3+t_y)$ for all $t_x \in T_B \setminus \{k\}$, $t_y \in T_B$ with $(t_x, t_y) \in \mathcal{H}$.
- **Interior:** $(3+t_w, 3+t_x, 3+t_{x'}, 3+t_y)$ for all $t_w, t_x, t_{x'} \in T \setminus \{k\}$, $t_y \in T$ with $(t_w, t_x) \in \mathcal{V}$, $(t_w, t_{x'}) \in \mathcal{H}$, $(t_x, t_y) \in \mathcal{H}$, $(t_{x'}, t_y) \in \mathcal{V}$.

Enumerate the *violation tags* $1, 2, \dots, L$ covering:
- $a_0, a_1, \dots, a_K$ ($K + 1$ out-of-range color checks);
- $b_0$ (duplicate color on one node);
- $p_0$ (two distinct accepting nodes);
- $h_0$ (backward-functionality violation of $H$);
- $v_0$ (backward-functionality violation of $V$);
- $q_{\bar{\alpha}}$ for each $\bar{\alpha} = (\alpha_1, \alpha_2, \alpha_3, \alpha_4) \in \{1, \dots, K\}^4 \setminus \mathcal{S}$ (invalid square checks).

Let $I_{\mathrm{cell}} := \{a_0, \dots, a_K, b_0, p_0\}$ and $I_{\mathrm{sq}} := \{q_{\bar{\alpha}} : \bar{\alpha} \in \{1, \dots, K\}^4 \setminus \mathcal{S}\}$, so $L = (K + 3) + 2 + (K^4 - |\mathcal{S}|)$.

Fix $2K + L + 5$ strictly increasing non-negative integer constants (which belong to $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$):
$$e_0 = 0, \quad c_r = 2r \ (1 \le r \le K), \quad e_r = 2r + 1 \ (1 \le r \le K),$$
$$d_0 = 2K + 2, \quad f_0 = 2K + 3, \quad f_1 = 2K + 4, \quad s_j = 2K + 5 + j \ (0 \le j \le L).$$
Thus $e_0 < c_1 < e_1 < c_2 < \dots < c_K < e_K < d_0 < f_0 < f_1 < s_0 < s_1 < \dots < s_L$.

For a variable $s$ (the *branch selector*) and each violation index $j \in \{1, \dots, L\}$, define the formula $\widehat{\mathrm{Bad}}_j(s)$ (using fresh, pairwise disjoint existential variables for each $j$):
- $j = a_0$: $\mathrm{Cell}(s_{a_0}, s, z_{a_0}, t_{a_0}) \land t_{a_0} < c_1$;
- $j = a_r$ ($1 \le r \le K - 1$): $\mathrm{Cell}(s_{a_r}, s, z_{a_r}, t_{a_r}) \land c_r < t_{a_r} \land t_{a_r} < c_{r+1}$;
- $j = a_K$: $\mathrm{Cell}(s_{a_K}, s, z_{a_K}, t_{a_K}) \land c_K < t_{a_K}$;
- $j = b_0$: $\mathrm{Cell}(s_{b_0}, s, z_{b_0}, t'_{b_0}) \land \mathrm{Cell}(s_{b_0}, s, z_{b_0}, t''_{b_0}) \land t'_{b_0} < t''_{b_0}$;
- $j = p_0$: $\mathrm{Cell}(s_{p_0}, s, z'_{p_0}, c_K) \land \mathrm{Cell}(s_{p_0}, s, z''_{p_0}, c_K) \land z'_{p_0} < z''_{p_0}$;
- $j = h_0$: $H(s, u'_{h_0}, v_{h_0}) \land H(s, u''_{h_0}, v_{h_0}) \land u'_{h_0} < u''_{h_0}$;
- $j = v_0$: $V(s, u'_{v_0}, v_{v_0}) \land V(s, u''_{v_0}, v_{v_0}) \land u'_{v_0} < u''_{v_0}$;
- $j = q_{\bar{\alpha}}$: $\mathrm{Sq}(s_{q_{\bar{\alpha}}}, s, c_{\alpha_1}, c_{\alpha_2}, c_{\alpha_3}, c_{\alpha_4})$.

*(Observe that $s_j$ in the first coordinate of $\mathrm{Cell}$ and $\mathrm{Sq}$ acts as a static relation tag keeping each $\widehat{\mathrm{Bad}}_j$ independent while using only the fixed schema $\mathcal{S}_0$; $H$ and $V$ each appear in only one violation index.)*

Define the ground conjunction $\mathrm{Gadget}$ (with no variables) consisting of:
1. $P(s_0, c_{3+t})$ for every $t \in \{1, \dots, k - 1\}$ (non-wall, non-accepting tile colors only; note $c_1, c_2, c_3, c_K$ are excluded);
2. $P(s_j, d_0)$ for every $j \in \{1, \dots, L\}$;
3. For every $j \in \{1, \dots, L\}$ and every $\ell \in \{0, 1, \dots, L\} \setminus \{j\}$, a dummy witness of $\widehat{\mathrm{Bad}}_j(s_\ell)$:
   - $\mathrm{Cell}(s_{a_r}, s_\ell, d_0, e_r)$ if $j = a_r$;
   - $\mathrm{Cell}(s_{b_0}, s_\ell, d_0, f_0) \land \mathrm{Cell}(s_{b_0}, s_\ell, d_0, f_1)$ if $j = b_0$;
   - $\mathrm{Cell}(s_{p_0}, s_\ell, f_0, c_K) \land \mathrm{Cell}(s_{p_0}, s_\ell, f_1, c_K)$ if $j = p_0$;
   - $H(s_\ell, f_0, d_0) \land H(s_\ell, f_1, d_0)$ if $j = h_0$;
   - $V(s_\ell, f_0, d_0) \land V(s_\ell, f_1, d_0)$ if $j = v_0$;
   - $\mathrm{Sq}(s_{q_{\bar{\alpha}}}, s_\ell, c_{\alpha_1}, c_{\alpha_2}, c_{\alpha_3}, c_{\alpha_4})$ if $j = q_{\bar{\alpha}}$.

Because $s_0, \dots, s_L$ are pairwise distinct, all atoms of $\mathrm{Gadget}$ are pairwise distinct, and whenever a finite instance $J$ satisfies $\mathrm{Gadget}$, we automatically have $J \models \widehat{\mathrm{Bad}}_j(s_\ell)$ for every $\ell \in \{0, \dots, L\}$ and every $j \in \{1, \dots, L\} \setminus \{\ell\}$. Moreover, every one of the $2K + L + 5$ constants occurs in at least one atom of $\mathrm{Gadget}$ (each $c_r$ occurs in $(r, r, r, 1) \notin \mathcal{S}$, as every tuple in $\mathcal{S}$ has 4th entry in $\{4, \dots, K\}$).

Abbreviate, for distinct variables $u, t_u$:
$$\mathrm{Color}(u, t_u) := \mathrm{Col}(s_0, u, t_u) \land \bigwedge_{j \in I_{\mathrm{cell}}} \mathrm{Cell}(s_j, s_j, u, t_u).$$
Using pairwise distinct variables $w, x, x', y, t_w, t_x, t_{x'}, t_y$, define
$$\begin{aligned}
q_1(\mathrm{countd}(y)) \leftarrow\;& \mathrm{Gadget} \land \bigwedge_{j=1}^{L} \mathrm{Col}(s_j, y, d_0) \\
&\land \mathrm{Color}(w, t_w) \land \mathrm{Color}(x, t_x) \land \mathrm{Color}(x', t_{x'}) \land \mathrm{Color}(y, t_y) \\
&\land H(s_{h_0}, x, y) \land H(s_{h_0}, w, x') \land V(s_{v_0}, x', y) \land V(s_{v_0}, w, x) \\
&\land \bigwedge_{j \in I_{\mathrm{sq}}} \mathrm{Sq}(s_j, s_j, t_w, t_x, t_{x'}, t_y) \land w < x \land x < y \land w < x' \land x' < y,
\end{aligned}$$
and, using pairwise distinct variables $y, s, t$ disjoint from all existential variables of the $\widehat{\mathrm{Bad}}_j$, define
$$q_2(\mathrm{countd}(y)) \leftarrow \mathrm{Gadget} \land \mathrm{Col}(s, y, t) \land P(s, t) \land \bigwedge_{j=1}^{L} \widehat{\mathrm{Bad}}_j(s).$$
Both $q_1$ and $q_2$ are computable from $\mathcal{T}$ (size $O(K^8)$), use distinct relational atoms over $\mathcal{S}_0$, are completely safe, and use only strict `<` comparisons. We prove: **$\mathcal{T}$ admits a valid tiling if and only if there exists a finite instance $J$ over $\Delta$ with $|\phi_{q_1}(J)| > |\phi_{q_2}(J)|$.**

#### Completeness ($\Rightarrow$)
Suppose $\tau : \{0, \dots, M-1\} \times \{0, \dots, N-1\} \to \{1, \dots, k\}$ is a valid tiling of $\mathcal{T}$ (recall $M, N \ge 1$, $\tau(0, 0) = 1$, $\tau(M-1, N-1) = k$, and $\tau(i, j) \in \{1, \dots, k-1\}$ for all $(i, j) \neq (M-1, N-1)$). Choose fresh integers $p_{i, j} := s_L + 1 + (i + 1)(N + 1) + (j + 1)$ for $-1 \le i \le M - 1$, $-1 \le j \le N - 1$ (strictly increasing in lexicographic order of $(i, j)$, so $p_{i-1, j-1} < p_{i-1, j} < p_{i, j}$ and $p_{i-1, j-1} < p_{i, j-1} < p_{i, j}$, and all lie in $\mathbb{N} \subset \Delta$). Define $\tilde{\tau}(i, j) \in \{1, \dots, K\}$ by
$$\tilde{\tau}(-1, -1) = 1, \quad \tilde{\tau}(-1, j) = 2 \ (j \ge 0), \quad \tilde{\tau}(i, -1) = 3 \ (i \ge 0), \quad \tilde{\tau}(i, j) = 3 + \tau(i, j) \ (i, j \ge 0).$$
Let $J$ consist of all ground atoms of $\mathrm{Gadget}$, together with:
- $\mathrm{Col}(s_0, p_{i, j}, c_{\tilde{\tau}(i, j)})$, $\mathrm{Col}(s_\ell, p_{i, j}, d_0)$ (for all $1 \le \ell \le L$), and $\mathrm{Cell}(s_j, s_j, p_{i, j}, c_{\tilde{\tau}(i, j)})$ (for all $j \in I_{\mathrm{cell}}$), for all $-1 \le i \le M-1$, $-1 \le j \le N-1$;
- $H(s_{h_0}, p_{i-1, j}, p_{i, j})$ for all $0 \le i \le M-1$, $-1 \le j \le N-1$;
- $V(s_{v_0}, p_{i, j-1}, p_{i, j})$ for all $-1 \le i \le M-1$, $0 \le j \le N-1$;
- $\mathrm{Sq}(s_j, s_j, c_{\alpha_1}, c_{\alpha_2}, c_{\alpha_3}, c_{\alpha_4})$ for all $j \in I_{\mathrm{sq}}$ and all $\bar{\alpha} \in \mathcal{S}$.

First, for every $j \in \{1, \dots, L\}$, no $\mathrm{Gadget}$ tuple touches the $s_j$-branch of $\widehat{\mathrm{Bad}}_j$ (as $s_0, \dots, s_L$ are distinct and $\mathrm{Gadget}$ skips $\ell = j$). Checking the grid tuples on branch $s_j$:
- $j = a_r$: every 4th coordinate of $\mathrm{Cell}(s_{a_r}, s_{a_r}, \cdot, \cdot)$ lies in $\{c_1, \dots, c_K\}$, never in the open interval tested by $a_r$.
- $j = b_0$: every $p_{i, j}$ has a single color $c_{\tilde{\tau}(i, j)}$.
- $j = p_0$: only $p_{M-1, N-1}$ has color $c_K$ (by (R1)).
- $j = h_0$ (resp. $v_0$): every $p_{i, j}$ has at most one $H$-predecessor $p_{i-1, j}$ (resp. $V$-predecessor $p_{i, j-1}$).
- $j = q_{\bar{\alpha}}$: only tuples from $\mathcal{S}$ appear in $\mathrm{Sq}(s_j, s_j, \cdot)$, whereas $\bar{\alpha} \notin \mathcal{S}$.

Thus $J \not\models \widehat{\mathrm{Bad}}_j(s_j)$ for every $j \in \{1, \dots, L\}$. In evaluating $q_2$, the atom $P(s, t)$ restricts $s$ to $\{s_0, s_1, \dots, s_L\}$, and the conjunction $\bigwedge_{j=1}^L \widehat{\mathrm{Bad}}_j(s)$ eliminates every $s_j$ ($j \ge 1$) while holding for $s = s_0$ (via $\mathrm{Gadget}$). For $s = s_0$, $P(s_0, t)$ holds iff $t \in \{c_4, \dots, c_{K-1}\}$, and $\mathrm{Col}(s_0, y, t)$ holds iff $y = p_{i, j}$ with $t = c_{\tilde{\tau}(i, j)}$. Hence
$$\phi_{q_2}(J) = \big\{ p_{i, j} : 0 \le i \le M-1,\ 0 \le j \le N-1,\ (i, j) \neq (M-1, N-1) \big\}, \qquad |\phi_{q_2}(J)| = MN - 1.$$
In evaluating $q_1$, for every $0 \le i \le M-1$ and $0 \le j \le N-1$, assigning $(w, x, x', y) = (p_{i-1, j-1}, p_{i-1, j}, p_{i, j-1}, p_{i, j})$ and $(t_w, t_x, t_{x'}, t_y)$ to their respective colors $c_{\tilde{\tau}(\cdot)}$ places the index 4-tuple in $\mathcal{S}$ (Origin for $(0, 0)$, Left border for $i = 0, j \ge 1$, Bottom border for $i \ge 1, j = 0$, Interior for $i, j \ge 1$) and satisfies every atom and strict comparison of $q_1$. Thus
$$\phi_{q_1}(J) \supseteq \big\{ p_{i, j} : 0 \le i \le M-1,\ 0 \le j \le N-1 \big\}, \qquad |\phi_{q_1}(J)| \ge MN > MN - 1 = |\phi_{q_2}(J)|.$$

#### Soundness ($\Leftarrow$)
Suppose $J$ is a finite database instance over $\Delta$ with $|\phi_{q_1}(J)| > |\phi_{q_2}(J)|$. Then $\phi_{q_1}(J) \neq \emptyset$, so $J \models \mathrm{Gadget}$. In particular, all constants $e_r, c_r, d_0, f_0, f_1, s_\ell$ lie in $\mathrm{adom}(J)$, and $J \models \widehat{\mathrm{Bad}}_j(s_\ell)$ for all $\ell \in \{0, \dots, L\}$ and $j \in \{1, \dots, L\} \setminus \{\ell\}$.

- **Step 1 (No violation fires on its own branch).** Suppose for contradiction that $J \models \widehat{\mathrm{Bad}}_{j^*}(s_{j^*})$ for some $j^* \in \{1, \dots, L\}$. Then $J \models \bigwedge_{j=1}^L \widehat{\mathrm{Bad}}_j(s_{j^*})$. For every $b \in \phi_{q_1}(J)$, the witnessing assignment of $q_1$ yields $\mathrm{Col}(s_{j^*}, b, d_0) \in J$, and $\mathrm{Gadget}$ yields $P(s_{j^*}, d_0) \in J$. Assigning $y \mapsto b$, $s \mapsto s_{j^*}$, $t \mapsto d_0$ (plus witnesses for $\widehat{\mathrm{Bad}}_j(s_{j^*})$) shows $b \in \phi_{q_2}(J)$. Thus $\phi_{q_1}(J) \subseteq \phi_{q_2}(J)$, contradicting $|\phi_{q_1}(J)| > |\phi_{q_2}(J)|$.

- **Step 2 (Decoded partial functions).** Define $E_{\mathrm{cell}} := \{(u, v) \in \mathrm{adom}(J)^2 : J \models \mathrm{Color}(u, v)\}$. By Step 1 and totality of $<$:
  - $J \not\models \widehat{\mathrm{Bad}}_{a_r}(s_{a_r})$ for all $0 \le r \le K$ implies every $(u, v) \in E_{\mathrm{cell}}$ has $v \in \{c_1, \dots, c_K\}$;
  - $J \not\models \widehat{\mathrm{Bad}}_{b_0}(s_{b_0})$ implies $E_{\mathrm{cell}}$ is a partial function $\mathrm{col} : \mathrm{adom}(J) \rightharpoonup \{c_1, \dots, c_K\}$ (write $\hat{c}(u) := r \in \{1, \dots, K\}$ when $\mathrm{col}(u) = c_r$);
  - $J \not\models \widehat{\mathrm{Bad}}_{p_0}(s_{p_0})$ implies $|\{u \in \mathrm{dom}(\hat{c}) : \hat{c}(u) = K\}| \le 1$;
  - $J \not\models \widehat{\mathrm{Bad}}_{h_0}(s_{h_0})$ implies $\{(u, v) : H(s_{h_0}, u, v) \in J\}$ is the inverse graph of a partial function $h^- : \mathrm{adom}(J) \rightharpoonup \mathrm{adom}(J)$ (so $h^-(v) = u \iff H(s_{h_0}, u, v) \in J$);
  - $J \not\models \widehat{\mathrm{Bad}}_{v_0}(s_{v_0})$ similarly gives a partial function $v^- : \mathrm{adom}(J) \rightharpoonup \mathrm{adom}(J)$ with $v^-(v) = u \iff V(s_{v_0}, u, v) \in J$;
  - $J \not\models \widehat{\mathrm{Bad}}_{q_{\bar{\alpha}}}(s_{q_{\bar{\alpha}}})$ for all $\bar{\alpha} \notin \mathcal{S}$ implies that whenever $\mathrm{Sq}(s_j, s_j, c_{\alpha_1}, c_{\alpha_2}, c_{\alpha_3}, c_{\alpha_4}) \in J$ for all $j \in I_{\mathrm{sq}}$, we have $(\alpha_1, \alpha_2, \alpha_3, \alpha_4) \in \mathcal{S}$.

- **Step 3 (Every non-wall, non-accepting colored node lies in $\phi_{q_2}(J)$).** If $u \in \mathrm{dom}(\hat{c})$ satisfies $\hat{c}(u) \in \{4, \dots, K - 1\}$, then $\mathrm{Col}(s_0, u, c_{\hat{c}(u)}) \in J$, $P(s_0, c_{\hat{c}(u)}) \in J$ (by $\mathrm{Gadget}$), and $J \models \bigwedge_{j=1}^L \widehat{\mathrm{Bad}}_j(s_0)$ (by $\mathrm{Gadget}$), so assigning $y \mapsto u, s \mapsto s_0, t \mapsto c_{\hat{c}(u)}$ gives $u \in \phi_{q_2}(J)$.

- **Step 4 (Unique accepting corner and closure $\phi_{q_2}(J) \subseteq \phi_{q_1}(J)$).** For every $u \in \phi_{q_1}(J)$, a witnessing assignment of $q_1$ forces $u \in \mathrm{dom}(\hat{c})$, $x = h^-(u) < u$, $x' = v^-(u) < u$, and $w = v^-(x) = h^-(x')$ (with $w < x, w < x'$) all in $\mathrm{dom}(\hat{c})$, and
  $$(\hat{c}(w), \hat{c}(x), \hat{c}(x'), \hat{c}(u)) \in \mathcal{S}.$$
  By definition of $\mathcal{S}$, the 4th coordinate satisfies $\hat{c}(u) \in \{4, \dots, K\}$. By Step 3, any $u \in \phi_{q_1}(J) \setminus \phi_{q_2}(J)$ must satisfy $\hat{c}(u) = K$. By Step 2, $|\phi_{q_1}(J) \setminus \phi_{q_2}(J)| \le 1$. Now
  $$0 < |\phi_{q_1}(J)| - |\phi_{q_2}(J)| = |\phi_{q_1}(J) \setminus \phi_{q_2}(J)| - |\phi_{q_2}(J) \setminus \phi_{q_1}(J)| \le 1 - |\phi_{q_2}(J) \setminus \phi_{q_1}(J)|.$$
  Since $|\phi_{q_2}(J) \setminus \phi_{q_1}(J)| \in \mathbb{Z}_{\ge 0}$, we obtain $|\phi_{q_2}(J) \setminus \phi_{q_1}(J)| = 0$ (i.e., $\phi_{q_2}(J) \subseteq \phi_{q_1}(J)$) and $|\phi_{q_1}(J) \setminus \phi_{q_2}(J)| = 1$. Let $y_*$ be the unique element of $\phi_{q_1}(J) \setminus \phi_{q_2}(J)$; then $y_* \in \phi_{q_1}(J)$ and $\hat{c}(y_*) = K$.
  Moreover, in the square $(\hat{c}(w), \hat{c}(x), \hat{c}(x'), \hat{c}(u)) \in \mathcal{S}$ of any $u \in \phi_{q_1}(J)$, every $z \in \{w, x, x'\}$ has $\hat{c}(z) \in \{1, 2, 3\} \cup \{4, \dots, K-1\}$; if $\hat{c}(z) \in \{4, \dots, K-1\}$, then $z \in \phi_{q_2}(J) \subseteq \phi_{q_1}(J)$ by Step 3!

- **Step 5 (Extracting a valid tiling).** Starting from $g(0, 0) := y_* \in \phi_{q_1}(J)$, repeatedly apply $h^-$: whenever $g(a, 0) \in \phi_{q_1}(J)$, $g(a+1, 0) := h^-(g(a, 0))$ satisfies $g(a+1, 0) < g(a, 0)$ and $\hat{c}(g(a+1, 0)) \in \{2\} \cup \{4, \dots, K-1\}$ (as 2nd coordinate of a tuple in $\mathcal{S}$). Since $\mathrm{adom}(J)$ is finite and $<$ is strict, there is a unique $M \ge 1$ such that $g(0, 0), \dots, g(M-1, 0) \in \phi_{q_1}(J)$ (with $\hat{c} \in \{4, \dots, K\}$) and $\hat{c}(g(M, 0)) = 2$. Symmetrically, repeatedly applying $v^-$ yields a unique $N \ge 1$ such that $g(0, 0), \dots, g(0, N-1) \in \phi_{q_1}(J)$ (with $\hat{c} \in \{4, \dots, K\}$) and $\hat{c}(g(0, N)) = 3$.

  Now iterate over $(a, b) \in \{0, \dots, M-1\} \times \{0, \dots, N-1\}$ in increasing order of $a + b$ (breaking ties arbitrarily), maintaining the invariant that before visiting $(a, b)$: $g(a, b) \in \phi_{q_1}(J)$, $g(a+1, b) = h^-(g(a, b))$ is already defined with $\hat{c}(g(a+1, b)) \in \{4, \dots, K-1\}$ if $a+1 < M$ and $= 2$ if $a+1 = M$, and $g(a, b+1) = v^-(g(a, b))$ is already defined with $\hat{c}(g(a, b+1)) \in \{4, \dots, K-1\}$ if $b+1 < N$ and $= 3$ if $b+1 = N$. At $(a, b)$, applying Step 4 to $u = g(a, b)$ gives a unique element $w := v^-(g(a+1, b)) = h^-(g(a, b+1)) \in \mathrm{dom}(\hat{c})$ such that
  $$\sigma_{a, b} := \big(\hat{c}(w),\ \hat{c}(g(a+1, b)),\ \hat{c}(g(a, b+1)),\ \hat{c}(g(a, b))\big) \in \mathcal{S}.$$
  Set $g(a+1, b+1) := w$ (not previously defined, since $a+1 \ge 1$ and $b+1 \ge 1$, and both $(a, b+1)$ and $(a+1, b)$ automatically inherit $h^-(g(a, b+1)) = g(a+1, b+1)$ and $v^-(g(a+1, b)) = g(a+1, b+1)$!). By inspection of the four clauses of $\mathcal{S}$:
  - $a+1 < M, b+1 < N$: $\sigma_{a, b}$ is Interior, so $\hat{c}(w) \in \{4, \dots, K-1\}$ and hence $w \in \phi_{q_1}(J)$;
  - $a+1 = M, b+1 < N$: $\sigma_{a, b}$ is Left border, so $\hat{c}(w) = 2$;
  - $a+1 < M, b+1 = N$: $\sigma_{a, b}$ is Bottom border, so $\hat{c}(w) = 3$;
  - $a+1 = M, b+1 = N$: $\sigma_{a, b}$ is Origin $(1, 2, 3, 4)$, so $\hat{c}(w) = 1$ and $\hat{c}(g(M-1, N-1)) = 4$.

  Define $\tau(i, j) := \hat{c}(g(M - 1 - i, N - 1 - j)) - 3 \in \{1, \dots, k\}$ for $0 \le i \le M-1$, $0 \le j \le N-1$. Then:
  - $\tau(0, 0) = 4 - 3 = 1 = t_0$ and $\tau(M-1, N-1) = K - 3 = k = t_a$;
  - for all $j$, $\sigma_{M-1, N-1-j}$ is Origin or Left border, so $\tau(0, j) \in T_L$;
  - for all $i$, $\sigma_{M-1-i, N-1}$ is Origin or Bottom border, so $\tau(i, 0) \in T_B$;
  - for all $0 \le i < M-1$ and $0 \le j < N$, $\sigma_{M-2-i, N-1-j}$ is Bottom border or Interior, giving $(\tau(i, j), \tau(i+1, j)) \in \mathcal{H}$;
  - for all $0 \le i < M$ and $0 \le j < N-1$, $\sigma_{M-1-i, N-2-j}$ is Left border or Interior, giving $(\tau(i, j), \tau(i, j+1)) \in \mathcal{V}$;
  - since $\tau(M-1, N-1) = t_a \in T_R$, downward induction on $j$ using (R2) gives $\tau(M-1, j) \in T_R$ for all $0 \le j < N$.

  Thus $\tau$ is a valid $M \times N$ tiling of $\mathcal{T}$.

**Proof of Part 2 (constant-free with grouping variables).** Replace the $2K + L + 5$ constants $(e_0, c_1, e_1, \dots, c_K, e_K, d_0, f_0, f_1, s_0, \dots, s_L)$ in $q_1$ and $q_2$ by $2K + L + 5$ distinct fresh grouping variables $\bar{x}$, and append the strict chain $e_0 < c_1 < e_1 < \dots < c_K < e_K < d_0 < f_0 < f_1 < s_0 < \dots < s_L$ to the comparisons of both $q_1$ and $q_2$. Since every entry of $\bar{x}$ appears in $\mathrm{Gadget}$, both queries remain safe. For completeness over any infinite linear order $(\Delta, <)$, pick any $(2K + L + 5) + (M + 1)(N + 1)$ distinct elements of $\Delta$, sort them strictly increasingly, assign the first $2K + L + 5$ to $\bar{a}$ (matching $\bar{x}$) and the remaining $(M+1)(N+1)$ to $p_{i, j}$ in lexicographic order; then $|\phi_{q_1}(\bar{a}, J)| \ge MN > MN - 1 = |\phi_{q_2}(\bar{a}, J)|$. For soundness, if $|\phi_{q_1}(\bar{a}, J)| > |\phi_{q_2}(\bar{a}, J)|$ for some finite $J$ and $\bar{a} \in \mathrm{adom}(J)^{|\bar{x}|}$, then $\phi_{q_1}(\bar{a}, J) \neq \emptyset$ forces $\bar{a}$ to satisfy the strict chain (so all $2K + L + 5$ entries are distinct and strictly ordered) and $\mathrm{Gadget}(\bar{a})$ to hold; Steps 1–5 apply verbatim with the fixed constants given by $\bar{a}$, yielding a valid tiling of $\mathcal{T}$. $\square$

---

## 6. Verification & Notes

All lemmas, examples, and the complete Theorem 3 reduction (including the DTM-to-`RECT-TILE` compiler, the `RECT-TILE`-to-$(q_1, q_2)$ fixed-6-relation-schema builder, syntactic safety/strictness/distinctness checks, completeness on both $\mathbb{Z}$ and $\mathbb{Q}$, cluster-blowup consistency, and adversarial soundness checks) are mechanically verified by `notes/n3-atk-7-verify.py` (pure Python stdlib, zero floating point, exit code `0`).

**Honest scope / what is NOT claimed:**
- Theorem 3 proves undecidability of $q_1 \sqsubseteq_{\le} q_2$ with either (i) integer constants and $\bar{x} = \emptyset$, or (ii) no constants and grouping variables $\bar{x}$. Whether the further restricted case of *simultaneously* constant-free AND ungrouped ($\bar{x} = \emptyset$) single-CQ cardinality containment $q_1 \sqsubseteq_{\le} q_2$ is decidable is not needed to settle `1509.00100` (which explicitly includes constants and grouping variables) and is left open.
- Theorem 1's bound $4 r m^2 + 1$ holds for subset-closed constraint classes (keys, FDs, EGDs, denial constraints), not for tuple-generating dependencies such as foreign keys (which are not closed under tuple deletion).
- Corollary 1.4 gives a computable bound and decidability for all $k$-ary `countd` (combined semantics), with polynomial size bound (and $\Pi_2^p$-completeness) for fixed $k$; tightening the $(k+1)!$ dependence in $k$ is left open.
