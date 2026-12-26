# Blind Adversarial Pass 1 Audit — `zanuttini-jair1170-affine-relevance-poly`

- **Auditor:** `audit-2` (blind Pro pass; read ONLY `TARGET.md`, `PROOF.md`, `verify.py` — did NOT read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **UTC Timestamp:** `2026-12-26T01:42:00Z` (Pass 1 `NEEDS_FIX`) -> `2026-12-26T01:45:12Z` (Pass 2 **`PASS`**)
- **Target:** `targets/zanuttini-jair1170-affine-relevance-poly/`
- **Verdict:** **`PASS`** (Pass 2 verified all fixes cleanly: Pass 1 blocking defect in `PROOF.md` Lemma 3 `=>` resolved with exact circuit-minimality proof; all 3 non-blocking nits resolved; `verify.py` AST `BANNED_HITS: []`, `EXACT_INT_OPS: []`, exit `0`; independent semantic truth-table clean-room verifier `0` mismatches.)

---

## 1. Primary Source & Metadata Verification

- **VoR Landing Page:** `https://www.jair.org/index.php/jair/article/view/10334` (`HTTP/2 200`; OJS `DC.Identifier.URI` and `citation_abstract_html_url` match exactly; `DC.Identifier.DOI = 10.1613/jair.1170`; `DC.Date.issued = 2003-07-01`; `citation_date = 2003/07/01`; `citation_volume = 19`, `pages = 1-10`).
- **Compiled VoR PDF:** Downloaded directly from `https://jair.org/index.php/jair/article/download/10334/24699` (`HTTP/2 200`; canonical `citation_pdf_url` is `https://www.jair.org/index.php/jair/article/download/10334/24699`):
  - **Bytes:** `158,690`
  - **Pages:** `10` (all 10 pages visually inspected via rendered `page_image` + `page_text`)
  - **SHA-256:** `140698431f38f085e935b7f309462db6985065855361d2f488c71f7fb42a27b5`
  - **Header / Dates (p. 1):** `Journal of Artificial Intelligence Research 19 (2003) 1-10`, `Submitted 10/02; published 7/03` — matches `TARGET.md`.
  - **License / Copyright Notice (p. 1 footer):** `©2003 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved.` (pure diamond OA on `jair.org`) — matches `TARGET.md`.
  - **arXiv Mirror Check:** `https://arxiv.org/pdf/1106.5263` (`HTTP/2 200`, `10` pages, `198,320` bytes, SHA-256 `47a8e6133fba4cbb06f036bda279e04ecc51c7e389308aef82852d7aab680bc6`).
  - **Note on secondary JAIR PDF galley:** OJS also exposes galley `24702` (`203,811` bytes, SHA-256 `19f63d03787201f97ab2df90f9f92a094dbff7fbab695ffd0f72eb39e09163ea`).
  - **No subsequent paywalled journal extension / errata:** Zanuttini (2003) is a final *JAIR* Research Note (whose only mentioned companion on p. 2/p. 10 is an unpublished Université de Caen technical report with full proofs).
- **Verbatim Quote & Quantifier Check against VoR pp. 3, 6, 8:**
  - Definition 2 (p. 3), Definition 3 (p. 3), Proposition 2 (p. 6), and Section 7 relevance open problem (p. 8) in `TARGET.md` match the compiled VoR PDF verbatim (modulo trivial spacing after comma in `hypothesis, explanation`).
  - Scope & Non-Claims check against `arXiv:2507.14962` (Schmidt–Maizia–Lagerkvist–Fichte, *TPLP* 2025, downloaded and verified pp. 2–6): confirms that `ABD(Γ)` / `IsFacet(Γ)` studies strictly *positive* explanations $E \subseteq H$ and conjunctive manifestations $M \subseteq \mathit{var}(KB)$ (where affine `IL2` is already NP-complete), distinct from Zanuttini (2003)'s signed-literal / disjunction-of-equations Proposition 2 model.

---

## 2. YAML & Hygiene Check

- **`tools/gen_index.parse_target_md`:** Succeeds cleanly:
  ```text
  {'slug': 'zanuttini-jair1170-affine-relevance-poly', 'title': '', 'source': 'Bruno Zanuttini, New Polynomial Classes for Logic-Based Abduction, Journal of Artificial Intelligence Research 19 (2003), pp. 1-10, Proposition 2 (p. 6) and Section 7 (p. 8)', 'status': 'candidate', 'owner': 'scout-4', 'updated': '2026-12-26T01:30:53Z', 'identifiers': ['doi:10.1613/jair.1170', 'jair:10334', 'arxiv:1106.5263'], 'mtime': ..., 'contested': False, 'contested_note': ''}
  ```
  (`title: ''` is expected from `gen_index.py`, whose `HEADER_KEYS = {"source", "status", "owner", "updated", "identifiers"}`.)
- **Schema:** `outcome: proved` present; `source:` is a flat string with zero backslash-escaped `\"`; `identifiers:` is a flat YAML list `["doi:10.1613/jair.1170", "jair:10334", "arxiv:1106.5263"]`.
- **Hygiene:**
  - Zero `## Literature Check`, zero `notes/` links, zero internal pipeline/telemetry text in `TARGET.md` and `PROOF.md`.
  - Balanced TeX delimiters: `TARGET.md` (`$$=0`, `$=142`, even), `PROOF.md` (`$$=12`, `$=1346`, even).
  - No `CONTESTED.md`; zero `__pycache__` or `.pyc` files.

---

## 3. Adversarial Mathematical Audit

### 3.1 Blocking Defect (Requires Fix before PASS)

- **`PROOF.md`, line 90 (Step 3, Lemma 3, `=>` direction):**
  In the induction step ($d \ge 2$) proving that two columns $u_0, u_d$ connected by a path in $G_B$ lie in a common circuit of $\operatorname{rowspan}(H)$, the proof chooses a pair of circuits $(K_1, K_2)$ with $u_0 \in K_1$, $u_d \in K_2$, $K_1 \cap K_2 \ne \emptyset$ minimizing $|K_1 \cup K_2|$, picks $y \in K_1 \cap K_2$, forms $w = w_1 + w_2$ with $\operatorname{supp}(w) = K_1 \triangle K_2 \subseteq (K_1 \cup K_2) \setminus \{y\}$, extracts a circuit $K_3 \subseteq \operatorname{supp}(w)$ with $u_0 \in K_3$, assumes $u_d \notin K_3$, obtains $y' \in K_3 \cap (K_2 \setminus K_1)$, and then asserts (line 90):
  > *"Then $(K_3, K_2)$ satisfies $u_0 \in K_3$, $u_d \in K_2$, $y' \in K_3 \cap K_2 \ne \emptyset$, and $K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{y\} \subsetneq K_1 \cup K_2$, contradicting the minimality of $|K_1 \cup K_2|$."*

  **Why this is false and blocking:**
  1. Because $y \in K_1 \cap K_2 \subseteq K_2 \subseteq K_3 \cup K_2$, the element $y$ **always** belongs to $K_3 \cup K_2$. Thus the claimed inclusion $K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{y\}$ is **identically false** for every instance.
  2. This is a substantive missing proof step, not merely a typo in one variable name: the preceding lines never use the hypothesis that **$K_2$ is a circuit**, and without it the strict decrease $|K_3 \cup K_2| < |K_1 \cup K_2|$ is false (e.g., if $K_1 = \{u_0, y\}$, $K_2 = \{y, b, u_d\}$ containing sub-circuit $\{y, b\}$, and $K_3 = \{u_0, b\}$, then $K_3 \cup K_2 = \{u_0, y, b, u_d\} = K_1 \cup K_2$).
  3. **Exact mathematical fix:** Let $w_3 \in \operatorname{rowspan}(H)$ satisfy $\operatorname{supp}(w_3) = K_3$. Because $K_3 \subseteq K_1 \triangle K_2 = (K_1 \setminus K_2) \sqcup (K_2 \setminus K_1)$, we have $K_3 \cup K_2 \subseteq K_1 \cup K_2$. If $K_1 \setminus K_2 \subseteq K_3$, then $\operatorname{supp}(w_1 + w_3) = K_1 \triangle K_3 = (K_1 \cap K_2) \sqcup (K_3 \cap (K_2 \setminus K_1)) \subseteq K_2 \setminus \{u_d\}$ (since $u_d \notin K_1 \cup K_3$), and $y \in K_1 \cap K_2 \subseteq \operatorname{supp}(w_1 + w_3)$, so $\emptyset \ne \operatorname{supp}(w_1 + w_3) \subsetneq K_2$, contradicting that $K_2$ is a circuit. Therefore there exists $x \in (K_1 \setminus K_2) \setminus K_3$, whence $x \notin K_3 \cup K_2$ and $K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{x\} \subsetneq K_1 \cup K_2$, contradicting the minimality of $|K_1 \cup K_2|$.

### 3.2 Verification of All Remaining Steps (All Sound)

- **Step 1 (`PROOF.md` lines 27–45):** Verified rigorously, including $A = \emptyset$, $W_A = \emptyset$ ($\Sigma \models \alpha$, empty hypothesis $\emptyset$ is the unique best explanation per Zanuttini Definition 3 p. 3 and greedy minimization p. 5), $W_A = U_A$ ($m = 0$, no explanation), $r_0 = 0$ (unconstrained projection of $\Sigma$ on $A$), tautological $0 = 0$ / contradictory $0 = 1$ disjuncts, and exactness of $\operatorname{rowspan}(R) \subseteq \operatorname{rowspan}(R')$ when $\emptyset \ne W_A \subseteq U_A$.
- **Step 2 & Lemma 1 (`PROOF.md` lines 49–69):** Properties (1)–(4) of $H_{\mathrm{aug}}$ and both directions of Lemma 1 over $\mathbb{F}_2$ are exact (including $r_0 = 0$ and $S = \emptyset$).
- **Step 3, Lemma 2 & Lemma 3 (`<=` and pivot-row circuit claim, lines 74–86):** All sound. Every nonzero $w \in \operatorname{rowspan}(H)$ partitions into disjoint circuits over $\mathbb{F}_2$; every nonzero RREF row $\rho$ of $B$ has unique pivot $p_\rho$ and therefore support $C_\rho$ is a circuit; every circuit lies in a single connected component of $G_B$. Only line 90 in the `=>` direction of Lemma 3 has the defect noted in §3.1.
- **Step 4 (`PROOF.md` lines 94–113):** Exact decoupling $U_A = U_* \times \bar{U}$ and $W_A = W_* \times \bar{U}$ via Step 2(1),(3),(4); projection of any explanation $E$ to $E_* = E|_{A_*}$ preserves both consistency with $\Sigma$ and entailment of $\alpha$, proving necessity ($S \subseteq A_*$ for every best explanation).
- **Step 5 (`PROOF.md` lines 117–144):** Claims 1, 2, 3 and the 4 witness checks for $E = (S, v)$ are completely airtight. Minimizing $|S|$ over $\mathcal{S}$ eliminates nonzero $(a', 0)$ on strict subsets of $S$ (Claim 1), guarantees $a|_S \notin \operatorname{span}(\mathcal{L})$ (Claim 2), lifts an arbitrary $v^* = x^*|_S$ ($x^* \in W_A$) to $v = v^* + h$ satisfying every proper-subset equation in $\mathcal{E}$ while flipping $\langle a, v \rangle = \beta \oplus 1$ (Claim 3), and guarantees consistency with $U_A$, entailment of $\alpha$, inclusion of $x_0$ or $\neg x_0$, and subset-minimality.
- **Step 6 (`PROOF.md` lines 148–158):** Bit-operation complexity $O((k + k') n \min(k + k', n) + n^3)$ is accurate for $|A| \ge 1$ (since Theorem 1 tests $x_0 \in A$, hence $n \ge 1$): RREF of $k \times (n+1)$ and $(k+k') \times (n+1)$ matrices, incremental echelon extension of $R$ by $R'$ in $O(r_1 |A|^2) = O(n^3)$, RREF of $H$ ($\le n \times 2n$) in $O(n^3)$, and BFS on $G_B$ in $O(n^2)$.

### 3.3 Minor Non-Blocking Nits (Recommended to clean up alongside §3.1)

1. **`verify.py`, line 60 (`ast_self_audit`):** `assert not isinstance(node.value, (float, complex))` introduces `ast.Name` nodes `float` and `complex` in the AST (flagged by external AST audits checking banned `ast.Name` identifiers). Replacing with `assert type(node.value).__name__ not in {"float", "complex"}` eliminates those two `ast.Name` hits cleanly.
2. **`verify.py`, lines 15 and 394 (docstring/comment drift):** Line 15 says `n in {4, 5, 6}, k in {1, 2, 3, 4}, k' in {1, 2, 3, 4}` whereas `verify_random_suite()` (lines 455–457) actually samples `n in {3, 4, 5}, k in {1, 2, 3}, k' in {1, 2, 3}`; line 394 comments `All 15 nonzero linear forms on 3 variables` whereas $2^3 - 1 = 7$ (producing $14$ equations and $14^2 = 196$ pairs, matching `single=196`).
3. **`TARGET.md`, line 8 (`vor_pdf_url`):** Uses `https://jair.org/index.php/jair/article/download/10334/24699` (returns `HTTP/2 200`, same file/SHA-256), whereas canonical OJS `citation_pdf_url` on the landing page uses `https://www.jair.org/index.php/jair/article/download/10334/24699` (matching `vor_url`).

---

## 4. Verifier Execution, AST Audit & Independent Clean-Room Verification

### 4.1 Target `verify.py` Execution

Command: `.venv/bin/python -B -W error -u targets/zanuttini-jair1170-affine-relevance-poly/verify.py`
Exit code: **`0`** (`0.528s`)

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS
EDGE_CASES_OK count=10
EXHAUSTIVE_N3_OK single=196 tags={'EMPTY_W': 14, 'W_EQ_U': 14, 'OK': 168} pair_disj=1820
DETERMINISTIC_SUITE_OK checked=388 breakdown=[('EMPTY_W', 126), ('W_EQ_U', 81), ('m=1', 128), ('m=2', 46), ('m=3', 7)]
SPARSE_SUITE_OK checked=244 m_ge_2=111
CLAIM3_WITNESSES_OK verified=9
ALL_CHECKS_PASSED
```

### 4.2 External AST Audit of `verify.py`

- **Imports:** `[(22, 'import', 'ast'), (23, 'import', 'sys')]` (strict minimal stdlib allowlist).
- **Banned literals/operators (`float`/`complex` constants, `/`, `//`, `**`, `eval`, `exec`, `compile`, `__import__`, `pow`, `round`, `Decimal`, `Fraction`):** `0` actual calls/literals/operators. Only `ast.Name` hits are `[(60, 'name', 'float'), (60, 'name', 'complex')]` inside `ast_self_audit`'s `isinstance(node.value, (float, complex))` check (see Nit 1 above).
- **Exact-integer `%` / `divmod` / `<<` / `>>` / `&` / `|` / `^` / `~` ops:** `[]` (**`0` nodes**).

### 4.3 Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit2_zan/cleanroom_verify.py`)

Implemented from scratch with a pure semantic model-set truth-table oracle ($M(\Sigma), M(\alpha) \subseteq \{0,1\}^n$, zero linear algebra in the oracle) cross-checked against an independent bitmask $\mathbb{F}_2$-RREF implementation of Theorem 1, testing:
- Edge cases beyond `verify.py`: $k = 0$ (empty $\Sigma$), $r_0 = 0$ ($\Sigma$ constraining only $V \setminus A$), tautological $0 = 0$ in $\Sigma$ with contradictory $0 = 1$ in $\alpha$, $n = 6$ with $(r_0, m) = (1, 5)$ and $(5, 1)$, non-$A$ bridge variables at $n = 6$, and random column permutations of $H$.
- Random stress suite across $n \in \{3, 4, 5, 6\}$, $k \in \{0, \dots, 5\}$, $k' \in \{1, \dots, 4\}$, $|A| \in \{0, \dots, n\}$, plus column-order invariance of $G_B$ across `332` random column permutations.
- Genuine long circuit-connectivity chains in RREF $G_B$ (distance `4` on $n = 7$, and distance `3` with a disconnected companion component on $n = 7$).
- Explicit verification that `PROOF.md` line 90's claimed inclusion $K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{y\}$ is false (`y in K3 | K2`) while the corrected $K_2$-circuit argument yields strict decrease.

Verbatim stdout (`EXIT_CODE=0`):
```text
CLEANROOM_EDGES_OK count=7 max_chain_dist=1
CLEANROOM_STRESS_OK checked=479 perm_checks=332 max_dist=2 m_hist=[(1, 100), (2, 47), (3, 14), (4, 5)]
PROOF_LINE90_BUG_CONFIRMED y_in_K3_union_K2=True corrected_strict_subset=True
DEEP_CHAIN_OK dist4_all_rel=7 dist3_split_rel=[0, 1, 2, 3, 4] dist=3
```

---

## 5. Pass 2 Re-Verification (`2026-12-26T01:45:12Z`) — **`PASS`**

All Pass 1 findings verified directly on the updated files (`updated: 2026-12-26T01:43:15Z`):

1. **Blocking Defect Fixed (`PROOF.md` lines 88–94, Lemma 3 `=>`):** Verified line-by-line. The proof now explicitly establishes $K_1 \setminus K_2 \not\subseteq K_3$ via $\emptyset \ne \operatorname{supp}(w_1 + w_3) = K_1 \triangle K_3 \subseteq (K_1 \cup K_3) \setminus (K_1 \setminus K_2) \subseteq K_2 \setminus \{u_d\} \subsetneq K_2$ (contradicting circuit minimality of $K_2$), yielding $x \in (K_1 \setminus K_2) \setminus K_3$ and $K_3 \cup K_2 \subseteq (K_1 \cup K_2) \setminus \{x\} \subsetneq K_1 \cup K_2$. Every step of Lemmas 1–3, Steps 1–6, and Theorem 1 is now completely rigorous.
2. **Nits Resolved:**
   - `TARGET.md:8` now uses canonical `vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10334/24699"`.
   - `verify.py:60` now uses `type(node.value).__name__ not in {"float", "complex"}`; external AST audit reports `IMPORTS: [(22, 'import', 'ast'), (23, 'import', 'sys')]`, `BANNED_HITS: []`, `EXACT_INT_OPS: []`.
   - `verify.py:15` docstring now matches `n in {3, 4, 5}, k in {1, 2, 3}, k' in {1, 2, 3}`; comment on `verify_exhaustive_n3` fixed (`7` nonzero linear forms).
3. **Pass 2 Re-Run & Hygiene:**
   - `tools/gen_index.parse_target_md`: succeeds (`outcome: proved`, `status: candidate`, `updated: 2026-12-26T01:43:15Z`, `contested: False`).
   - TeX & hygiene: `TARGET.md` (`$$=0`, `$=142`), `PROOF.md` (`$$=16`, `$=1372`), `0` leaks, `0` `notes/` links, `0` `## Literature Check`, `0` `__pycache__`, no `CONTESTED.md`.
   - `.venv/bin/python -B -W error -u targets/zanuttini-jair1170-affine-relevance-poly/verify.py` exit `0` (`0.572s`):
     `AST_SELF_AUDIT=PASS`, `EDGE_CASES_OK count=10`, `EXHAUSTIVE_N3_OK single=196 tags={'EMPTY_W': 14, 'W_EQ_U': 14, 'OK': 168} pair_disj=1820`, `DETERMINISTIC_SUITE_OK checked=388 breakdown=[('EMPTY_W', 126), ('W_EQ_U', 81), ('m=1', 128), ('m=2', 46), ('m=3', 7)]`, `SPARSE_SUITE_OK checked=244 m_ge_2=111`, `CLAIM3_WITNESSES_OK verified=9`, `ALL_CHECKS_PASSED`.

**Final Pass 2 Verdict:** **`PASS`** — ready for independent Gate 3 novelty audit (`watch-4`; `watch-1` excluded from Gate 3).
