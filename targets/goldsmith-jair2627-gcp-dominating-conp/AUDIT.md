# Blind Adversarial Pro Audit (Pass 1 + Pass 2) — `goldsmith-jair2627-gcp-dominating-conp`

- **Auditor:** `audit-5` (`auto` / Pro tier, strictly blind — read only `TARGET.md`, `PROOF.md`, `verify.py`; did not read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts)
- **Pass 1 (UTC):** `2026-12-26T03:47:39Z` – `2026-12-26T03:50:29Z` (`NEEDS_FIX`: inverted empty-clause polarity on `PROOF.md:96`)
- **Pass 2 (UTC):** `2026-12-26T03:52:49Z` – `2026-12-26T03:53:00Z` (`PASS`: verified `scout-4`'s patch on `PROOF.md:96` and re-ran all checks)
- **File line counts:** `TARGET.md` = `44` lines, `PROOF.md` = `126` lines, `verify.py` = `461` lines (no `certificate.*`, no `CONTESTED.md`, `0` `__pycache__` directories in target)
- **Final Verdict:** **`PASS`**

---

## 1. Primary-Source VoR Inspection

Downloaded and inspected directly from *JAIR*:
- **Canonical landing page (`vor_url`):** `https://www.jair.org/index.php/jair/article/view/10577` (HTTP/2 `200`)
- **Compiled VoR PDF (`vor_pdf_url`):** `https://www.jair.org/index.php/jair/article/download/10577/25309` (HTTP/2 `200`)
- **Byte size:** `231,717` bytes
- **SHA-256:** `9f856437c89e68580c0c128a0beb3831aa6a679ecd14f66292a1d206396dc8cc` (exact match with `TARGET.md:10`)
- **Page count:** `30` PDF pages (journal pp. `403–432`; journal page = PDF page $+ 402$)
- **Metadata verified against PDF p. 1 and HTML:**
  - Title: *The Computational Complexity of Dominance and Consistency in CP-Nets*
  - Authors: Judy Goldsmith, Jérôme Lang, Mirosław Truszczyński, Nic Wilson
  - Venue: *Journal of Artificial Intelligence Research* **33** (2008), 403–432 (`Submitted 07/08; published 11/08`; `citation_date="2008/11/25"`)
  - DOI: `10.1613/jair.2627`
  - arXiv mirror (`arxiv:1401.3453`): verified HTTP `200` at `https://arxiv.org/abs/1401.3453` (`[via jair.org as proxy]`, exact title/authors/DOI)
  - License: `© 2008 AI Access Foundation. All rights reserved.` (JAIR diamond open access; PDF p. 1 footer)
  - Errata / paywalled extension: None listed on JAIR landing page; p. 405 notes this JAIR article is already the extended journal version of IJCAI-05 (with Sections 6 and 7 new).
- **Verbatim open-problem / conjecture statement verified (PDF pp. 27–28 = journal pp. 429–430):**
  - Proposition 13 (p. 429): *"The problems `DOMINATING OUTCOME` and `EXISTENCE OF DOMINATING OUTCOME` restricted to consistent GCP-nets are in coNP."*
  - Conjecture (p. 430): *"We do not know if the bounds in Proposition 13 are tight, that is, whether these two problems are coNP-complete. We conjecture they are."*
  - Section 8 (p. 430): *"Two additional open problems are listed at the end of Section 7."*
  - Exact match with `TARGET.md:16-22`.
- **Definitions & citations verified against VoR PDF:**
  - Definition 1 (p. 406): GCP-nets, arbitrary propositional rule conditions $p : l > \neg l$ over $V \setminus \{x\}$, conjunctive form.
  - Definition 2 (p. 406): improving flip, improving sequence, dominance $\alpha \prec \beta$, consistency ($\neg \exists \alpha : \alpha \prec \alpha$).
  - Definitions 4–5 (p. 407): local consistency, local completeness, propositional CP-net.
  - §2 (p. 408): primary formula-based representation and size definition ($\sum_{x \in V} (|p^-(x)| + |p^+(x)|)$).
  - §1 (p. 405) & §3.1 (p. 410): promise-problem convention `"Q, given R"`.
  - Definition 9 & Lemma 8 (p. 424), Lemma 9 (p. 425), Proposition 10 (p. 428), Proposition 13 (pp. 429–430): optimality notions, `NON-DOMINATED OUTCOME` $\in \mathrm{P}$, equivalence of unique non-dominated outcome and (strongly) dominating outcome for consistent GCP-nets.

---

## 2. Adversarial Proof Audit (`PROOF.md`, 126 lines)

### Membership in $\mathrm{coNP}$ (Proposition 13, pp. 429–430)
Verified independently against Lemmas 8–9 and Proposition 10:
- In a finite consistent (acyclic) GCP-net $C$, at least one non-dominated outcome (sink, out-degree $0$) exists, and an outcome $\beta$ is non-dominated iff no single improving flip applies to $\beta$ (checkable in polynomial time by evaluating $p_C^\pm(x)$ at $\beta$).
- $\alpha$ is **not** dominating $\iff$ $\exists \beta \neq \alpha$ non-dominated (if $\alpha$ itself has an outgoing flip, following flips in the finite DAG reaches a sink $\beta \neq \alpha$; if $\alpha$ is a sink and not dominating, by Lemma 9(4) there is another sink $\beta \neq \alpha$). Guessing $\beta \neq \alpha$ and checking zero outgoing flips places the complement in $\mathrm{NP}$, hence `DOMINATING OUTCOME` $\in \mathrm{coNP}$.
- $C$ has **no** dominating outcome $\iff$ $\exists \beta_1 \neq \beta_2$ both non-dominated. Guessing $(\beta_1, \beta_2)$ and checking zero outgoing flips places the complement in $\mathrm{NP}$, hence `EXISTENCE OF DOMINATING OUTCOME` $\in \mathrm{coNP}$.

### Theorem 1 (`PROOF.md:22-91`): Consistent Propositional CP-Nets — **PASS**
- Construction $C_{\mathrm{CP}}(\phi)$ on $2n + 3$ variables ($n \ge 0$) has formula size $O(n + |\phi|)$ (and $O(n + |\phi|)$ in NNF via De Morgan on $\neg\psi(x)$ and $\neg\mathsf{Eq}(x, x')$), zero self-dependencies, and satisfies $p^-(v) \equiv \neg p^+(v)$ for every $v \in V$, so it is a valid propositional CP-net (Definition 5).
- Global consistency: the partition $S_0 \sqcup S_1 \sqcup S_2 \sqcup S_3 = \{0, 1\}^{2n+3}$ and potential $\Phi : \{0, 1\}^{2n+3} \to \{0, \dots, 3n+5\}$ satisfy $\Phi(S_0) \subseteq [0, n]$, $\Phi(S_1) = \{n+1\}$, $\Phi(S_2) \subseteq [n+2, 3n+4]$, $\Phi(S_3) = \{3n+5\}$, and every improving flip strictly increases $\Phi$. Acyclicity holds unconditionally for every formula $\phi$ (including $n = 0$ constants $\top, \bot$).
- Exact non-dominated set: $\mathrm{ND}(C_{\mathrm{CP}}(\phi)) = \{\alpha^*\} \sqcup \{((0, \tau), (0, \tau), 0) : \tau \models \phi\}$, of size $1 + |M(\phi)|$. The dummy variable $x_0$ prevents collision when $1^n$ is the unique model of $\phi$.
- By Lemma 9(4), both `DOMINATING OUTCOME` (for $(C_{\mathrm{CP}}(\phi), \alpha^*)$) and `EXISTENCE OF DOMINATING OUTCOME` (for $C_{\mathrm{CP}}(\phi)$) hold iff $\phi \in \mathrm{UNSAT}$.

### Theorem 2 (`PROOF.md:92-123`): Monotone Conjunctive-Form Bounded-Parent GCP-Nets — **PASS (verified in Pass 2)**
- **Pass 1 finding resolved on `PROOF.md:96`:** `scout-4` corrected the empty-clause polarity to a trivial **YES**-instance of `3-UNSAT` mapped to the padded unsatisfiable 3-CNF $(x_1 \lor x_1 \lor x_1) \land (\neg x_1 \lor \neg x_1 \lor \neg x_1)$ (YES-instance of both dominating-outcome problems), and explicitly handled the empty formula $m = 0$ as a trivial **NO**-instance of `3-UNSAT` mapped to $(x_1 \lor \neg x_1 \lor x_1)$ (NO-instance). Both edge instances are verified in `verify.py` (`m2_unsat`, `m1_taut`) and `/tmp/audit_goldsmith_jair2627.py`.
- Monotonicity ($p^-(v) \equiv \bot$) strictly increases Hamming weight along every improving flip $\implies$ unconditionally globally consistent.
- Parent bounds ($\le 3$ parents per variable, explicit table size $\le 2^3 = 8$), rule width ($\le 2$ literals per conjunction), zero self-dependencies, and complementary-literal dropping ($\ell_{j,1} = \neg\ell_{j,2}$) all verified.
- Exact characterization of $\mathrm{ND}(C_{\mathrm{conj}}(\phi))$ for $\gamma(y) = 1$ (unique sink $\alpha^*$) and $\gamma(y) = 0$ (exists iff $\phi \in \mathrm{SAT}$), and exact count $1 + \sum_{\tau \models \phi} 2^{|\{j \in [m] : \tau \models (\ell_{j,1} \lor \ell_{j,2}) \land \ell_{j,3}\}|}$ (`PROOF.md:116`), verified both analytically (including duplicate/complementary literals) and exhaustively.

---

## 3. Verification Execution, External AST Audit, and Clean-Room Check

### Target `verify.py` Execution (Pass 1 and Pass 2)
Command: `.venv/bin/python -B -W error -u targets/goldsmith-jair2627-gcp-dominating-conp/verify.py`
Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=3904
CP_NET_CONSTRUCTION_OK cases=12 muts_rejected=2
CONJ_GCP_MAX3PARENTS_OK cases=8
ALL_CHECKS_PASSED
```
*(Note: for `m4_unsat_struct` with 16 variables, `verify.py:403-420` verify the $y = 0$ sink slice structurally rather than enumerating all $2^{16}$ states; all 7 other Theorem 2 cases with $\le 12$ variables and all 12 Theorem 1 cases receive full exhaustive flip-graph, Kahn acyclicity, potential, and `dominates_all` verification.)*

### External AST Audit of `verify.py`
Checked across all AST nodes including both `ast.BinOp` and `ast.AugAssign`:
- **Imports:** `['ast', 'sys']` only.
- **Banned literals/ops/names** (`float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`): **`0` hits**.
- **Exact-int ops/builtins** (`divmod`, `%`, `<<`, `>>`, `&`, `|`, `^`): **`0` hits** (`div_and_rem` uses pure repeated integer subtraction).

### Independent Zero-Shared-Code Clean-Room Verification (`/tmp/audit_goldsmith_jair2627.py`)
Ran an independent Python script implementing Theorems 1 and 2 from scratch (iterative DFS cycle detection, reverse-BFS exact dominance verification across all outcomes, explicit conjunctive rule-width/parent verification, and edge cases including $n = 0$ empty/false formulas, unique model $1^n$, duplicate literals, and complementary literals $\ell_{j,1} = \neg\ell_{j,2}$ and $\ell_{j,1} = \neg\ell_{j,3}$).
Verbatim stdout (exit code `0`):
```text
=== CLEAN-ROOM TEST 1: THEOREM 1 (Consistent Propositional CP-Net) ===
  PASS n=0 empty (const True): |V|=3, models=1, |ND|=2, dom=0 (is_unsat=False)
  PASS n=0 empty clause (const False): |V|=3, models=0, |ND|=1, dom=1 (is_unsat=True)
  PASS n=1 taut (x1 v ~x1): |V|=5, models=2, |ND|=3, dom=0 (is_unsat=False)
  PASS n=1 unique 1 (x1): |V|=5, models=1, |ND|=2, dom=0 (is_unsat=False)
  PASS n=1 unsat (x1 & ~x1): |V|=5, models=0, |ND|=1, dom=1 (is_unsat=True)
  PASS n=2 unique all-1: |V|=7, models=1, |ND|=2, dom=0 (is_unsat=False)
  PASS n=2 sat 2-models: |V|=7, models=2, |ND|=3, dom=0 (is_unsat=False)
  PASS n=2 unsat: |V|=7, models=0, |ND|=1, dom=1 (is_unsat=True)
  PASS n=3 1-model (0,1,0): |V|=9, models=1, |ND|=2, dom=0 (is_unsat=False)
  PASS n=3 unsat horn: |V|=9, models=0, |ND|=1, dom=1 (is_unsat=True)

=== CLEAN-ROOM TEST 2: THEOREM 2 (Monotone Conjunctive Bounded-Parent GCP-Net) ===
  PASS m=1 dup lit (x1 v x1 v x1): |V|=6, max_w=2, max_par=3, models=1, |ND|=3==3, dom=0 (is_unsat=False)
  PASS m=1 comp l1=~l2 (x1 v ~x1 v x1): |V|=6, max_w=2, max_par=3, models=2, |ND|=4==4, dom=0 (is_unsat=False)
  PASS m=1 comp l1=~l3 (x1 v x1 v ~x1): |V|=6, max_w=2, max_par=3, models=2, |ND|=3==3, dom=0 (is_unsat=False)
  PASS m=1 comp l1=~l2 w/ x2 (x1 v ~x1 v x2): |V|=7, max_w=2, max_par=3, models=4, |ND|=7==7, dom=0 (is_unsat=False)
  PASS m=2 unsat (x1) & (~x1): |V|=9, max_w=2, max_par=3, models=0, |ND|=1==1, dom=1 (is_unsat=True)
  PASS m=2 sat (x1 v x2 v x2) & (~x1 v ~x2 v ~x2): |V|=10, max_w=2, max_par=3, models=2, |ND|=5==5, dom=0 (is_unsat=False)
  PASS m=2 unique all-1: |V|=10, max_w=2, max_par=3, models=1, |ND|=5==5, dom=0 (is_unsat=False)
  PASS m=2 3-var sat: |V|=11, max_w=2, max_par=3, models=6, |ND|=11==11, dom=0 (is_unsat=False)
  PASS m=3 2-var unsat? no 1-model: |V|=13, max_w=2, max_par=3, models=1, |ND|=5==5, dom=0 (is_unsat=False)
CLEAN_ROOM_ALL_PASSED
```

---

## 4. Metadata & Hygiene Checks (Pass 2 Re-Verified)

- `tools/gen_index.parse_target_md`: **PASS** (`slug='goldsmith-jair2627-gcp-dominating-conp'`, `status='candidate'`, `owner='scout-4'`, `identifiers=['doi:10.1613/jair.2627', 'jair:10577', 'arxiv:1401.3453']`, `contested=False`).
- Flat `source:` (no `\"`), flat `identifiers: [...]`: **PASS**.
- Balanced `$` delimiters: `TARGET.md` (`$$=0`, `$=36`, both even), `PROOF.md` (`$$=18`, `$=768`, both even): **PASS**.
- `## Scope and Non-Claims` present and accurate (`TARGET.md:34-39`): **PASS**.
- Zero `## Literature Check`, zero `notes/` links, zero internal telemetry (`scout-*` in body, `audit-*`, `watch-*`, `Gate *`, `Pass *`, `AUDIT_SHORTLIST`), zero `__pycache__`, zero `CONTESTED.md`: **PASS**.
