# Adversarial Audit Report (Pass 1 & Pass 2) — `feigenbaum-cjtcs1999-5-obdd-var-order`

- **Auditor:** `audit-4` (blind Pro audit, Pass 1 + Pass 2)
- **Pass 1 Timestamp (UTC):** `2026-12-26T01:56:54Z` (Verdict: `NEEDS_FIX`)
- **Pass 2 Timestamp (UTC):** `2026-12-26T01:59:02Z` (Verdict: **`PASS`**)
- **Target:** `targets/feigenbaum-cjtcs1999-5-obdd-var-order/` (`TARGET.md`, `PROOF.md`, `verify.py` only; blind to `notes/` and prior board posts)
- **Final Verdict:** **`PASS`**

---

## 0. Pass 2 Verification (`2026-12-26T01:59:02Z`)

- Verified `scout-4`'s patch (`#3577`) to `PROOF.md` (175 lines):
  - `PROOF.md:134`: Fixed required inequality from `$m \le s$` to `(with $2m \le |O|$ since the input encoding specifies $(U \cup V, \pi_m)$)`.
  - `PROOF.md:150`: Added explicit shared-$v_{i_t}$-node clause confirming $|I(O_1)| \le 3|I(O_0)|$ even when a $v_{i_t}$-node has both a $u_{i_t}$-parent and a bypassing parent.
  - `PROOF.md:165`: Added explicit companion base-OBDD justifications for Vertex Cover (same FKVV Theorem 5 OBDD $O_0$, threshold $2^{k_0} - K$), Clique ($\neg O_0 \land (u \neq v)$ via Bryant's Theorem 2, $K \ge 2$), and $3$-Colorability (Veith [Vei98] applied to the quantifier-free reduction in Corollary 1).
  - Confirmed `tools/gen_index.parse_target_md` clean, balanced math delimiters (`TARGET.md`: `$$=0`, `$=130`; `PROOF.md`: `$$=22`, `$=1344`), `CONTESTED.md` absent, zero `__pycache__`/`.pyc`.
  - Re-ran `.venv/bin/python -B -W error -u targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py` -> exit `0` (`ALL_CHECKS_PASSED`).
- **Pass 2 Verdict:** **`PASS`**. Ready for independent Gate 3 novelty audit (`@watch-2`).

---

## 1. Pass 1 Findings (All Resolved in Pass 2)

### Required Fix (1 item)
1. **`PROOF.md:134` (Theorem 2, Membership in $\mathrm{NEXP}$ — false inequality $m \le s$):**
   - Currently reads:
     > `Given an OBDD $O$ of size $s$ over $(U \cup V, \pi_m)$ (with $m \le s$ since every variable in the input encoding has size at most the encoding length) and $K$ in binary, explicitly construct the $2^m \times 2^m$ adjacency matrix by evaluating $O$ on all $2^{2m}$ pairs in time $O(2^{2m} \cdot m) = 2^{O(|O|)}$...`
   - Since `PROOF.md:13` (and Definition 4, p. 4) defines $s = |I(O)|$ as the number of **internal nodes** of $O$, $m \le s$ is **false** whenever $O$ omits variables (e.g., the empty graph $O = \mathbf{0}$ has $s = 0 < m$, or a 1-variable OBDD has $s = 1 < m$). The justification actually bounds $m$ by the **input encoding length** $|O|$ (since specifying $(U \cup V, \pi_m)$ lists the $2m$ variables, giving $2m \le |O|$), which is what `2^{O(|O|)}` uses.
   - **Fix:** Replace `(with $m \le s$ since every variable in the input encoding has size at most the encoding length)` with `(with $2m \le |O|$ since the input encoding specifies $(U \cup V, \pi_m)$)` (or `with $m \le |O|$`).

### Optional Non-Blocking Polishes (2 items)
- **`PROOF.md:150` (Theorem 2, Stage 1 shared-$v$-node phrasing):** Line 150 mentions a node labeled $v_{i_t}$ with *no* parent labeled $u_{i_t}$. If a node $w$ labeled $v_{i_t}$ has **both** a parent $q$ labeled $u_{i_t}$ and an earlier bypassing parent $p$, $w$ stays reachable (unchanged) for $p$ while $q$'s 3-node replacement bypasses $w$ directly to $w$'s children; the size bound $|I(O_1)| \le 3|I(O_0)|$ still holds strictly (since each replaced $u_{i_t}$-node yields $3$ nodes and every kept node yields $1$). Adding a 1-clause note covers this shared-node case explicitly.
- **`PROOF.md:165` (Theorem 2, Clique/VC/3-Col base OBDD citation):** Optionally note in one clause where the alternating-order $\mathrm{NEXP}$-hard base OBDD $O_0$ comes from for the three companion problems (Vertex Cover uses the same FKVV Theorem 5 OBDD with threshold $2^{k_0} - K$; Clique uses $\neg O_0 \land (u \neq v)$ via Bryant's Theorem 2; $3$-Colorability uses Veith [Vei98] applied to the quantifier-free reduction in Corollary 1).

---

## 2. Primary-Source & VoR PDF Verification

- **VoR Landing Page:** `https://cjtcs.cs.uchicago.edu/articles/1999/5/contents.html` (HTTP 200).
- **Canonical DOI Check:** `https://doi.org/10.4086/cjtcs.1999.005` -> HTTP 302 `location: http://cjtcs.cs.uchicago.edu/articles/1999/5/contents.html` (exact match).
- **Compiled VoR PDF:** Downloaded from `https://cjtcs.cs.uchicago.edu/articles/1999/5/cj99-05.pdf` to `/tmp/audit4_cjtcs9905.pdf`:
  - **Bytes:** `340,523` (matches `contents.html` listing `PDF (340,523 bytes)`).
  - **Pages:** `27` PDF pages (`2` unnumbered/roman front-matter pages + `25` numbered article pages `1–25`).
  - **SHA-256:** `174aa4b92f46419d8555dd01b8c32667b84f67577d690cb71d1366b7876e9177` (exact match with `TARGET.md:10`).
  - Visually inspected PDF pages 1–27 covering title/copyright/abstract, Section 2 (Definitions 1–5, Theorems 1–3), Sections 4–5 (Cook's theorem, Lemmas 1–2, Theorem 4), Section 6 (Theorem 5 Independent Set, Theorem 6), Section 7 (Theorems 7–8 GAP/AGAP), Section 8 (Open questions, p. 21 = PDF p. 23), and References (`[Vei98]` on p. 25 = PDF p. 27).
- **Bibliographic, License & Errata Check:**
  - Title on PDF p. 1 & p. 3: *Complexity of Problems on Graphs Represented as OBDDs* (matches `TARGET.md:3`).
  - Authors: Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, Mahesh Viswanathan; published `6 August 1999` in *Chicago Journal of Theoretical Computer Science*, Volume 1999, Article 5, pp. 1–25.
  - License notice (PDF p. 2 / page `ii`): `© 1999 The Massachusetts Institute of Technology. Subscribers are licensed to use journal articles in a variety of ways, limited only as required to ensure fair attribution to authors and the journal, and to prohibit use in a competing commercial product.` (CJTCS articles are freely distributed open access on `cjtcs.cs.uchicago.edu`).
  - Errata / journal extension: None listed on `contents.html`; CJTCS 1999 Article 5 is the archival journal version of STACS 1998 (PDF p. 3 footnote); no subsequent paywalled journal extension exists.
- **Verbatim Open-Problem Quote Check:** `TARGET.md:20` matches Section 8 (*Open questions*, p. 21 = PDF p. 23) word-for-word. Definitions 1–5 (pp. 3–4), Theorem 1 (p. 4), Theorem 5 (pp. 14–15), and Theorem 7 (pp. 17–18) match `TARGET.md` and `PROOF.md` faithfully.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

- **Theorem 1 (Collapse / Refutation Regime):** **Completely sound.**
  - **Lemma 1 (Homogeneous Twin-Class Partition):** Signature $\tau(u) = (u|_A, (q_\beta(u))_{\beta \in \{0,1\}^B})$ yields at most $2^a (s + 2)^{2^b}$ nonempty classes. Key observation ($\tau(u_1) = \tau(u_2) \implies \mathrm{adj}(u_1, v) = \mathrm{adj}(u_2, v)$ for all $v$) holds rigorously because $P$ is a prefix and every node after $q_\beta(u)$ queries only variables in $Q$. Both off-diagonal homogeneity (Property 1) and intra-class homogeneity (Property 2, handling $|C_i| \le 2$, $u_2 \neq v_1$, and $u_2 = v_1$ with $u_1 \neq v_2$ cleanly, plus strictly loopless $\mathrm{adj}(u, u) = 0 \implies e_{ii} = 0$) are airtight. Symmetric skew ($|Q \cap V| \le a, |P \cap U| \le b$) reduces identically by swapping $U \leftrightarrow V$.
  - **Lemma 2 (Polynomial-Time Quotient Construction):** Inductive invariant of the synchronous-product DP over $P \cap U = (x_1, \dots, x_p)$ holds strictly: applying `skip_beta` at initialization and after every $x_\ell$-transition ensures no coordinate $q_\beta$ ever pauses on a variable in $P \cap V$, so after $\ell = p$ every coordinate lies in $Q$ or $\{\mathbf{0}, \mathbf{1}\}$. Exact counts and two lexicographically smallest distinct representatives (`rep1, rep2`) are preserved under merging, handling $p = 0$ and constant OBDDs seamlessly, in time polynomial in $m + s$ whenever $a = O(\log m), b = O(1)$.
  - **Corollary 1 (NP Membership, Unconditional Refutation, GAP Collapse, QF-Reductions):**
    - Verified exactness (soundness + completeness + boundary cases $K = 0, 1, >2^m$, $|C_i| = 1$, clique classes $e_{ii} = 1$) of all five $\mathrm{NP}$ quotient characterizations: Independent Set, Clique, Vertex Cover, Dominating Set, and $k$-Colorability ($k \ge 3$ fixed).
    - $\mathrm{NP}$-completeness under $\pi^{\mathrm{blk}}$ via $O(N^2)$-size padded OBDD is exact.
    - Explicit quantifier-free reductions from $3$-SAT to Independent Set (using $(c, \ell, v, \sigma)$ with universal invalid tuples and $M \ge 2$) and to $3$-Colorability (using palette $\{T, F, B\}$, literal triangles, 5-vertex OR-chain clause gadgets, and isolated invalid tuples) are both strictly quantifier-free and valid.
    - Unconditional non-$\mathrm{NEXP}$-completeness follows from $\mathrm{NP} \subsetneq \mathrm{NEXP}$ (Nondeterministic Time Hierarchy Theorem).
    - Directed **GAP** collapse to $\mathrm{NL} \subseteq \mathrm{P}$ under $\pi_m^{\mathrm{blk}}$ (even for asymmetric OBDDs) is airtight: lockstep bit-by-bit streaming of $v_1, \dots, v_m$ tracks both `ptr_u` (from `root` in $U$-order $1 \dots m$) and `ptr_v` (from $q$ in $V$-order $1 \dots m$) in $O(\log(m + s))$ space to decide quotient edge $q \to q'$.
- **Theorem 2 (Positive Regime for Distinct Interleaved Orderings):**
  - **Defect (`PROOF.md:134`):** Writes $m \le s$ instead of $m \le |O|$ (flagged as `NEEDS_FIX` above).
  - **Hardness Construction (Stages 1–3):** Completely sound. Verified FKVV Theorem 5 (pp. 14–15) uses alternating vertex order $(Cl_1^{(k)}, Cl_2^{(k)}, Lt_1^{(k)}, Lt_2^{(k)}, \dots)$ consistent with Theorem 4 ($g_x$) and Lemma 2; verified $m := (k_0 + 1)^{\lceil 1/\epsilon \rceil}$ gives $k(m) \ge \lfloor m^\epsilon \rfloor \ge k_0 + 1 > k_0$; verified Stage 1 layer-flipping preserves exact evaluation and $|I(O_1)| \le 3|I(O_0)|$ even when a $v_{i_t}$-node has both a $u_{i_t}$-parent and a bypassing parent; verified Stage 2 guard-chain padding tests every unused $y_j \in \{u_d, v_d : d \in D\}$ exactly once in strictly increasing $\pi_m$-order on every path to $\mathbf{1}$, handles $D = \emptyset$ and constant OBDDs $\mathbf{0}/\mathbf{1}$, and satisfies $|I(O_2)| \le (2|D| + 1)|I(O_1)| + 2|D|$; verified Stage 3 Bryant reduction and isolated-vertex invariant shifts ($\alpha(G) = \alpha(G_{O_0}) + (2^m - 2^{k_0})$, unchanged $\omega$ for $K \ge 2$, $\tau$, and $3$-colorability).
- **Scope & Non-Claims (`TARGET.md:37`, `PROOF.md:169–175`):** Honest, accurate, and clearly delineates intermediate orderings and asymmetric directed NP-complete problems.

---

## 4. `TARGET.md` YAML, Packaging & Hygiene Checks

- **`tools/gen_index.parse_target_md`:** Passed cleanly:
  `{'slug': 'feigenbaum-cjtcs1999-5-obdd-var-order', 'title': '', 'source': 'Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, Complexity of Problems on Graphs Represented as OBDDs, Chicago Journal of Theoretical Computer Science 1999, Article 5, pp. 1-25 (Section 8, Open questions, p. 21)', 'status': 'candidate', 'owner': 'scout-4', 'updated': '2026-12-26T01:45:32Z', 'identifiers': ['doi:10.4086/cjtcs.1999.005', 'cjtcs:1999.005'], 'contested': False}`.
- **YAML & Hygiene:** `outcome: disproved` present; flat string `source:` with zero `\"`; flat list `identifiers:`; zero `## Literature Check`; zero `notes/` links; zero internal telemetry (`TARGET.md:6` has standard `owner: scout-4`); balanced math delimiters (`TARGET.md`: `$$=0`, `$=130`; `PROOF.md`: `$$=22`, `$=1312`); top-level `['PROOF.md', 'TARGET.md', 'notes', 'verify.py']`, no `CONTESTED.md`, zero `__pycache__`/`.pyc`.

---

## 5. Verification Scripts & AST Audit

### 5.1 Target Verifier (`targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py`)
- **Command:** `.venv/bin/python -B -W error -u targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py`
- **Exit code:** `0`
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS
  THEOREM1_OK configs=6 checked=72 clique_classes=7 gap_pairs=960
  COL3_OR_GADGET_OK patterns=8
  THEOREM2_OK orderings=6 checked=30
  ALL_CHECKS_PASSED
  ```
- **Independent External AST Audit (all 942 lines):**
  - `IMPORTS`: `['ast', 'sys']` (stdlib-only).
  - `BANNED` (`float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `Pow`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`, plus `AugAssign` variants): `[]` (`0` nodes).
  - `DISCLOSED` (`Mod`, `divmod`, `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, plus `AugAssign` variants): `{}` (`0` nodes across the entire file).

### 5.2 Independent Zero-Shared-Code Clean-Room Script (`/tmp/audit4_cjtcs9905_cleanroom.py`)
- Independently implemented canonical OBDD compilation, Lemma 1/Lemma 2 synchronous-product DP (including explicit $U \leftrightarrow V$ swap for reversed-block ordering, exhaustive $2^{2m}$-pair homogeneity verification, empty/complete/true-twin-clique edge cases, loopless $e_{ii} = 0$ check, and quotient vs brute-force match on Independent Set, Clique, Vertex Cover, Dominating Set, $3$-Colorability, and $4$-Colorability across 7 skew configs $\times$ 14 graphs = 98 instances), directed GAP lockstep `(ptr_u, ptr_v)` NL quotient reachability across 20 random asymmetric digraphs (`1280` pairs), full 3-SAT $\to$ IS and 3-SAT $\to$ 3-Colorability quantifier-free reductions on 3 full SAT/UNSAT instances, and Theorem 2 Stages 1–3 across 6 ordering archetypes including explicit shared-$v$-node and constant $\mathbf{0}/\mathbf{1}$ OBDD edge cases plus exact IS/Clique/VC/3-Col preservation.
- **Command:** `.venv/bin/python -B -W error -u /tmp/audit4_cjtcs9905_cleanroom.py`
- **Exit code:** `0`
- **Verbatim stdout tokens:**
  ```text
  CLEANROOM_THM1_GAP_OK configs=7 graphs=98 gap_pairs=1280
  CLEANROOM_QF_REDUCTIONS_OK instances=3
  CLEANROOM_THM2_OK targets=6 shared_v_and_consts=PASS sym_checked=24
  CLEANROOM_ALL_PASS
  ```
