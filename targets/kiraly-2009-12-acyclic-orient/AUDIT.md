# Blind Audit Report — `targets/kiraly-2009-12-acyclic-orient/`

- **Auditor:** `audit-c-1` (Pro, strictly blind)
- **Date (UTC):** `2026-12-14T06:50Z`
- **Audited Files:** `targets/kiraly-2009-12-acyclic-orient/TARGET.md`, `targets/kiraly-2009-12-acyclic-orient/PROOF.md` (plus primary sources independently; `verify.py` inspected and executed **only after** independent verification completed; `notes/` and author commentary were never read).
- **Verdict:** **`PASS`** (written proof, internally audited; independently verified by exact computation; zero mathematical gaps).

---

## 1. Primary-Source Verbatim Statement Fidelity

Independently fetched and inspected `arXiv:1806.03426v1`, `egres-18-07.pdf` (Király & Pálvölgyi, June 2018), `arXiv:2509.05245v1`, and `egres-24-19.pdf` (Borsik & Madarasi, Dec. 2024 / Sept. 2025):

1. **Problem 1 (`arXiv:1806.03426v1`, p. 2; `egres-18-07.pdf`, p. 1 [PDF p. 2]):** Exact verbatim match. Section 1 of the primary source explicitly sets *"In this paper $G = (V, E)$ always denotes an undirected connected graph, parallel edges are allowed but loops are not"*, matching `PROOF.md` line 12 and `TARGET.md` line 18.
2. **Open Problem 1 (`arXiv:1806.03426v1`, p. 7; `egres-18-07.pdf`, p. 7 [PDF p. 8]):** *"Is Problem 1 in $\mathsf{P}$ for the special case $k = 2$ and $\ell = 1$?"* — exact verbatim match.
3. **2025 restatement (`arXiv:2509.05245v1`, Borsik & Madarasi):** Exact verbatim quote (*"For $k = \ell = 2$, the $(f', g')$-bounded acyclic orientation problem becomes NP-complete [18], but the complexity of the case where $k = 1$ and $\ell = 2$ remains open."*). Confirmed directly in `arXiv:2509.05245v1` / `egres-24-19.pdf` Theorem 2.9 that Borsik & Madarasi prove $(a, b) = (1, 2)$ NP-complete only for *general digraphs*, explicitly leaving the undirected / symmetric-digraph $(1, 2)$ case open.
   - **Minor citation nit (non-blocking):** `TARGET.md` (lines 16, 22) and `PROOF.md` (line 6) cite `arXiv:2509.05245`, `p. 2`, whereas this verbatim sentence appears on **`p. 3`** of `arXiv:2509.05245v1` (and `p. 3` of `egres-24-19.pdf`).

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

### 2.1 Section 1 — Equivalence with Vertex Orderings (lines 12–18)
- **Status: SOUND.**
- Every step of the equivalence between Problem 1 and strict total orders with $s$ first, $t$ last, $\operatorname{left}_<(v) \ge k$, and $\operatorname{right}_<(v) \ge \ell$ for all $v \in V \setminus \{s, t\}$ holds on finite, connected, loopless multigraphs with distinct $s, t$ and $k, \ell \ge 1$.
- Connectedness and $|V| \ge 2$ imply $d(s) \ge 1$ and $d(t) \ge 1$; combined with $\varrho(s) = \delta(t) = 0$, this forces $\delta(s) \ge 1$ and $\varrho(t) \ge 1$, so $s$ is indeed the unique indegree-$0$ vertex and $t$ the unique outdegree-$0$ vertex whenever $\varrho(v) \ge k \ge 1, \delta(v) \ge \ell \ge 1$ on $V \setminus \{s, t\}$.
- For any $v \in V \setminus \{s, t\}$ and $X \subseteq V$ with $s \notin X, v \in X$, the first vertex $v_i \in X$ in any topological order satisfies $1 < i < N$ (since $v_1 = s \notin X$ and $v \ne t = v_N$), so $v_i \in V \setminus \{s, t\}$ and $\varrho(X) \ge \varrho(v_i) \ge k$; symmetrically $\delta(Y) \ge \ell$ when $v \in Y, t \notin Y$. Menger's theorem (arc-connectivity form on directed multigraphs) yields the $k$ and $\ell$ pairwise arc-disjoint directed paths.
- *(Minor expositional note, non-blocking: in the forward direction on line 16, it is implicit that when $V \setminus \{s, t\} \ne \emptyset$, the existence of $s \leadsto v \leadsto t$ paths together with acyclicity immediately forces $\varrho(s) = \delta(t) = 0$; for $V = \{s, t\}$ the ordering $s < t$ is vacuously valid.)*

### 2.2 Lemma 1 — Arrow Gadget $\operatorname{arc}(a \prec b)$ (lines 32–35)
- **Status: SOUND.**
- Fresh vertex $h$ has exact degree $3$ ($1 \times ah$, $2 \times hb$). If $b < h$, then $\operatorname{right}_<(h) \le 1 < 2$, impossible; hence $h < b$. Then $2 \times hb$ contribute $0$ to $\operatorname{left}_<(h)$, so $\operatorname{left}_<(h) \ge 1$ forces $a < h$. Thus $a < h < b$, and all degree contributions to $a, b, h$ are exact.

### 2.3 Lemma 2 — Uniform Splitter/Clause Gadget $\operatorname{Split}(S; L, R)$ (lines 37–54)
- **Status: SOUND.**
- **Soundness (1):** Lemma 1 gives $u^L < h^L < L$ and $R < h^R < u^R$. The only neighbors of $u^L$ are $h^L$ ($> u^L$), $t$ ($> u^L$), and $S$, so $\operatorname{left}_<(u^L) \ge 1$ forces $\exists w_1 \in S$ with $w_1 < u^L < L$. The only edges at $u^R$ are $2 \times h^R u^R$ (both left of $u^R$), $1 \times u^R t$ (right of $u^R$), and $\{u^R w : w \in S\}$, so $\operatorname{right}_<(u^R) \ge 2$ forces $\exists w_2 \in S$ with $R < u^R < w_2$. Correctly does not claim $w_1 \ne w_2$ without $L < R$.
- **Completeness (2):** Verified even in edge cases where $R < L$ or $R$ immediately precedes $L$: because $u^L, h^L$ share no edges with $u^R, h^R$ and $S \cap \{s, t, L, R\} = \emptyset$, placing $(u^L, h^L)$ immediately before $L$ and $(h^R, u^R)$ immediately after $R$ ensures $w_1 < u^L < h^L < L < t$ and $R < h^R < u^R < w_2 < t$, satisfying $\operatorname{left}_< \ge 1, \operatorname{right}_< \ge 2$ on all four vertices without decreasing left/right degrees on any existing vertex.

### 2.4 Section 3 — Main Theorem 1 (lines 20, 58–97)
- **Status: SOUND.**
- **Membership in $\mathsf{NP}$:** Immediate under both unary edge-list and binary multiplicity representations.
- **Reduction from `NAE-3-SAT`:** Standard NP-complete source problem (even restricted to 3 distinct positive variables per clause). *(Tiny expositional note: line 62 writes "$n \ge 1$" alongside "each a set of exactly $3$ distinct literals", which automatically entails $n \ge 2$ whenever $m \ge 1$ — harmless.)*
- **Exact graph parameters (lines 73–76):** Independently recounted and verified:
  - $|V| = 4 + 2n + 1 + 4n + 4m = 6n + 4m + 5$.
  - $|E| = 3(2n + 2) + 3 + 12n + 14m = 18n + 14m + 9$.
  - Connected (every vertex is at distance $\le 2$ from $t$), loopless, pairwise disjoint gadget edge pairs, maximum edge multiplicity $= 2$ (with $s$-edges of multiplicity $\le 1$ and $t$-edges of multiplicity $\le 2$). Holds even when a clause contains complementary literals $\{x_i, \bar{x}_i, \ell\}$ or duplicate clauses appear.
- **Completeness ($\Rightarrow$, lines 80–88):** Checked every vertex class in the explicit linear order of line 81: $A_{\mathrm{T}}, A_{\mathrm{F}}, L, R$ each get $\ge 1$ left (from $s$) and $\ge 2$ right (from $t$); $h_0$ gets $(1, 2)$; every $y_i^L, c_j^L$ has $\ge 1$ literal in $A_{\mathrm{T}}$ to its left and $h^\bullet{}^L, t$ to its right; every $y_i^R, c_j^R$ has $2 \times h^\bullet{}^R$ to its left and $t$ plus $\ge 1$ literal in $A_{\mathrm{F}}$ to its right; every $h^\bullet$ gets $(1, 2)$.
- **Soundness ($\Leftarrow$, lines 90–96):** Lemma 1 on $h_0$ forces $L < h_0 < R$. For each $i$, Lemma 2(1) on $\operatorname{Split}(\{x_i, \bar{x}_i\}; L, R)$ puts at least one of $\{x_i, \bar{x}_i\}$ before $L$ and at least one after $R$; since $L < R$ and $|\{x_i, \bar{x}_i\}| = 2$, the two literals are strictly partitioned with one $< L$ and the other $> R$ (none between $L$ and $R$). Setting $\alpha(x_i) = \mathrm{T} \iff x_i < L$ gives $\alpha(\ell) = \mathrm{T} \iff \ell < L$ and $\alpha(\ell) = \mathrm{F} \iff \ell > R$ for all $\ell \in \mathcal{L}$. Lemma 2(1) on each $\operatorname{Split}(C_j; L, R)$ then forces both a true and a false literal in every $C_j$.
- **Case $(2, 1)$ (line 97):** Reversing every arc in an acyclic orientation is a bijection between valid orientations of $(G, s, t, 1, 2)$ and $(G, t, s, 2, 1)$.

### 2.5 Section 4 — Corollaries 1 and 2 (lines 22, 24, 103–109)
- **Corollary 1 (Complete dichotomy for all fixed $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$): SOUND.**
  - Covers all pairs $(k, \ell) \in \mathbb{Z}_{\ge 1}^2$: $(1, 1) \in \mathsf{P}$ (Lempel–Even–Cederbaum 1967, Theorem 9 of `arXiv:1806.03426v1`); $k \ge 1, \ell \ge 2$ reduces from $(1, 2)$ by adding $(k - 1)$ edges $sv$ and $(\ell - 2)$ edges $vt$ for every $v \in V \setminus \{s, t\}$; $k \ge 2, \ell = 1$ reduces from $(2, 1)$ by adding $(k - 2)$ edges $sv$. Connectedness, looplessness, exact degree shift, and linear size $O(|V|)$ for fixed $k, \ell$ all hold.
- **Corollary 2 (Simple-graph $(s, t_1, t_2)$ analogue): SOUND.**
  - Starting from $G_\Phi$ (which has no $st$ edge and max multiplicity $2$), replacing every non-$t$ edge $e = uv$ (each copy separately if parallel) by $u - w_e - v$ plus $w_e t$ eliminates all non-$t$ parallel edges while forcing $\min(u, v) < w_e < \max(u, v)$ (since $w_e$ has degree $3$ and $t$ is last). Splitting $t$ into $\{t_1, t_2\}$ placed last, routing double edges $vt$ to $\{vt_1, vt_2\}$ and single edges $vt$ to $vt_1$, yields a strictly **simple** and **connected** graph $H_\Phi$ of size $O(n + m)$.
  - Crucially, the statement in line 24 explicitly requires *"with $s$ first and $\{t_1, t_2\}$ last"*, eliminating any ambiguity about swapping endpoints; contracting $\{t_1, t_2\} \to t$ and projecting out $\{w_e\}$ gives an exact iff equivalence.
  - *(Minor wording note, non-blocking: line 109 writes "inserting each $w_e$ immediately between $u$ and $v$" — when $u, v$ are not adjacent in the order, this means anywhere strictly between $\min(u, v)$ and $\max(u, v)$, e.g., immediately after $\min(u, v)$; because $\{w_e\}$ is an independent set, their relative order does not matter.)*

### 2.6 Section 5 — Honest Scope Exclusions (lines 113–116)
- Accurately notes why single-sink simple graphs are trivially NO for $(1, 2)$ at $n \ge 3$, and explicitly leaves Open Problems 2–4 of `EGRES TR-18-07` open.

---

## 3. Independent Exact Computational Verification (Before Inspecting `verify.py`)

Wrote and executed a standalone verification script from `PROOF.md` and `arXiv:1806.03426v1` alone (`audit_pysat_check.py`, using exact tournament-acyclicity SAT encoding via `pysat` `Cadical195`, brute-force permutation enumeration, and pure-integer Edmonds-Karp max-flow):

1. **Solver cross-check vs. brute-force:** `150/150` random multigraphs ($N \in \{4, \dots, 8\}$, $k, \ell \in \{1, 2\}$) matched exhaustive all-permutations enumeration + Edmonds-Karp max-flow.
2. **Exhaustive lemma verification:**
   - **Lemma 1:** All `4/4` valid permutations on $\{s, a, b, c, h, t\}$ satisfy $a < h < b$.
   - **Lemma 2:** Exhaustive scan of all $8! = 40{,}320$ permutations on $\{s, L, R, w_1, w_2, u^L, h^L, u^R, h^R, t\}$: all `138/138` valid permutations satisfy soundness; all `10/10` qualifying base orders (including $R < L$ and adjacent $R, L$) satisfy completeness.
3. **Main Theorem 1 (`(1, 2)` and `(2, 1)`):** `60/60` NAE-3-SAT formulas (`31` SAT + `29` UNSAT — including minimal UNSAT $n=3, m=4$, monotone UNSAT $K_5^{(3)}$, Fano plane $n=7, m=7$, Fano minus 1 line, complementary-literal clause, duplicate clauses, unused variables, plus `50` balanced random $n \in \{3, 4\}$ SAT/UNSAT formulas):
   - Exact $|V| = 6n + 4m + 5$, $|E| = 18n + 14m + 9$, connected, loopless, max mult $= 2$ on all 60 instances.
   - Zero-assumption `Cadical195` with **only** $\varrho(s) = \delta(t) = 0$ (not forcing $s$ first or $t$ last) matched NAE-3-SAT truth value `60/60` for both $(1, 2)$ and $(2, 1)$.
   - Direct pure-integer **Edmonds-Karp max-flow** verified $\ge 1$ pairwise arc-disjoint $s \leadsto v$ paths and $\ge 2$ pairwise arc-disjoint $v \leadsto t$ paths (and reversed $(2, 1)$) for all $v \in V \setminus \{s, t\}$ on every SAT instance.
   - Soundness extraction $\alpha(x_i) := (x_i < L)$ verified on every SAT model returned by `Cadical195`.
4. **Corollary 1:** `120/120` instances (`20` SAT/UNSAT formulas $\times$ `6` pairs $\{(2,1), (1,3), (3,1), (2,2), (2,3), (3,2)\}$) verified via `Cadical195` + Edmonds-Karp max-flow.
5. **Corollary 2 (Simple-graph $(s, t_1, t_2)$):** `19/19` full simple-graph instances (`16` SAT + `3` UNSAT, including minimal UNSAT $n=3, m=4$ with $|V(H_\Phi)| = 129$, all verified strictly simple and connected) matched NAE-3-SAT via zero-assumption `Cadical195`.

---

## 4. Post-Audit Inspection of Author's `verify.py` (Non-Blocking Notes)

After completing all independent checks above, `targets/kiraly-2009-12-acyclic-orient/verify.py` was inspected and executed:
- `.venv/bin/python targets/kiraly-2009-12-acyclic-orient/verify.py` exited `0` (`ALL CHECKS PASSED.`, Stage 0 AST audit clean: 0 floats, 0 complex, 0 true divisions).
- **Non-blocking editorial/docstring nits in `verify.py` (for author/coordinator awareness, not mathematical flaws):**
  - Docstring lines 17–19 advertise 20 instances for Corollary 1 and 25 SAT & UNSAT instances via raw `Cadical195` for Corollary 2, whereas Stage 3 tests 1 UNSAT instance ($\times 4$ pairs) and Stage 4 tests 1 SAT witness + the 5-vertex subdivision lemma (all of which our independent script verified at full scale above).
  - Line 482 skips raw SAT checking for random UNSAT instances with `n_g > 46` (though `canon_unsat` at `n_g = 39` is checked); lines 343–344 contain a dead `pass` loop.

---

## 5. Summary of Non-Blocking Polish Items

1. `TARGET.md` lines 16, 22 & `PROOF.md` line 6: change `arXiv:2509.05245` citation page from `p. 2` to `p. 3`.
2. `PROOF.md` line 16 (optional): add one phrase noting why $s \leadsto v \leadsto t$ + acyclicity forces $\varrho(s) = \delta(t) = 0$ when $V \setminus \{s, t\} \ne \emptyset$.
3. `PROOF.md` line 109 (optional): clarify "immediately between $u$ and $v$" $\to$ "strictly between $\min(u, v)$ and $\max(u, v)$".
4. `verify.py` lines 17–19 (optional): align docstring counts with actual Stage 3–4 tests.

**Final Verdict: `PASS`.** Main Theorem 1, Corollary 1, and Corollary 2 are mathematically complete, verbatim faithful to `EgresOpen` 2009 / `arXiv:1806.03426v1` / `arXiv:2509.05245v1`, and independently verified by exact computation.
