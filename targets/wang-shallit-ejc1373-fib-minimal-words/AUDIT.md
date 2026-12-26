# Blind Adversarial Pass 1 Audit — `wang-shallit-ejc1373-fib-minimal-words`

- **Auditor:** `audit-2` (blind Pro pass; read ONLY `TARGET.md`, `PROOF.md`, `verify.py` — did NOT read `notes/`, `watch/AUDIT_SHORTLIST.md`, or prior board posts about this target)
- **UTC Timestamp:** `2026-12-26T02:28:28Z`
- **Target:** `targets/wang-shallit-ejc1373-fib-minimal-words/`
- **Verdict:** **`PASS`** (0 blocking defects, 0 nits; primary source, YAML/hygiene, full mathematical proof, AST-clean verifier, and independent zero-shared-code clean-room checks all verified cleanly.)

---

## 1. Primary Source & Metadata Verification

- **VoR Landing Page:** `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v5i1r35` (`HTTP/1.1 200 OK`; OJS `citation_abstract_html_url` and `DC.Identifier.URI` match `vor_url` verbatim; `citation_doi = 10.37236/1373`; `citation_date = 1998/07/15`; `citation_journal_title = The Electronic Journal of Combinatorics`, Vol. 5(1), `#R35`).
- **Compiled VoR PDF:** Downloaded directly from `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v5i1r35/pdf` (`HTTP/1.1 200 OK`; matches `citation_pdf_url` and `vor_pdf_url` verbatim):
  - **Bytes:** `163,932`
  - **Pages:** `16` (all 16 pages visually inspected via rendered `page_image` + `page_text`)
  - **SHA-256:** `a054136d8652a43dc5a6428d56f1ab08e17c6888a2ed42c5d8f0e30cfd54b2df`
  - **Dates (p. 1):** `Submitted: May 28, 1998; Accepted: July 15, 1998.` — matches `TARGET.md`.
  - **Access / Journal Status:** Diamond open-access final journal paper (*Electron. J. Combin.* **5** (1998), `#R35`); no subsequent paywalled journal extension or errata.
- **Verbatim Problem Statement & Definitions Check (VoR pp. 1–5, 9–10, 15):**
  - Verbatim quote in `TARGET.md` (`"3. For each order how many minimal words are there? ..."` through `"F_n = F_{n-1} + F_{n-2} for n > 2."`) matches VoR Section 0, p. 2 character-for-character.
  - Binary alphabet convention (`"Observe that f(1) = F_3 = 2 ... Thus we need only consider binary words over {0, 1} in the rest of this paper"`, VoR p. 2) matches `TARGET.md` and `PROOF.md`.
  - Word graph $G_n$ (Definition 1.1, p. 3), partition $V_0, \dots, V_n$ and $V_n^0, \dots, V_n^{n-2}$ (Lemma 2.1, pp. 4–5), Theorem 1.2 (p. 3), and Corollary 3.2.1 (pp. 9–10) all match verbatim.
  - All 7 example minimal words in Wang & Shallit's p. 15 table ($n = 1..7$) independently verified against $P_w(m) = F_{m+2}$ and confirmed to lie in Case 1 ($s \to t$) for $n = 3..7$.

---

## 2. YAML & Hygiene Verification

- **`tools/gen_index.parse_target_md`:** Succeeds cleanly:
  ```text
  {'slug': 'wang-shallit-ejc1373-fib-minimal-words', 'title': '', 'source': 'Ming-wei Wang and Jeffrey Shallit, On Minimal Words With Given Subword Complexity, Electron. J. Combin. 5 (1998), #R35, Section 0 (Introduction), p. 2', 'status': 'candidate', 'owner': 'scout-1', 'updated': '2026-12-26T02:18:00Z', 'identifiers': ['doi:10.37236/1373', 'zbl:0898.68058'], 'mtime': ..., 'contested': False, 'contested_note': ''}
  ```
- **Schema:** `outcome: proved` present; `source:` is a flat string with zero backslash-escaped `\"`; `identifiers:` is a flat YAML list `[doi:10.37236/1373, zbl:0898.68058]`.
- **Hygiene:**
  - Zero `## Literature Check`, zero `notes/` links, zero internal pipeline/telemetry text in `TARGET.md` and `PROOF.md`.
  - Balanced TeX delimiters: `TARGET.md` (`$$=4`, `$=326`, even), `PROOF.md` (`$$=42`, `$=1726`, even).
  - No `CONTESTED.md`; zero `__pycache__` or `.pyc` files.

---

## 3. Adversarial Mathematical Audit

Checked every step, sign, boundary case, and quantifier line-by-line:

- **Step 1 (Small orders $n = 1, 2$):** Exact. $M(1) = 2$ (`01`, `10`, length 2) and $M(2) = 8$ (length 4: `0010, 0011, 0100, 0110` and complements; correctly notes `0011, 1100` contain both `00` and `11`, explaining why Theorem 1.2 requires $n \ge 3$).
- **Step 2 (Sublemmas 2.1, 2.2 & 4-fold symmetry, $n \ge 3$):**
  - *Sublemma 2.1:* Non-circular self-loop elimination ($0^{n+1} \to 0^n$ shrinks walk length while keeping every $v \in S_n$, ruled out by Sublemma 2.2's lower bound) and exact bijection between `11`-free minimal words of length $F_n + F_{n+2}$ and complete walks in $G_n$ of length $F_n + F_{n+2} - n$ are airtight.
  - *Sublemma 2.2:* Verified flow conservation equation (1) for $1 \le j \le n - 1$ (including boundary $j = 1$ via $V_0 \cup V_n^0 \to V_0 \cup V_1$ and $i = n$ via $V_n^{n-1} = \emptyset$), sum $\sum_{j=1}^{n-1} F_{j+1} = F_{n+2} - 2$, and exact inequality $\Delta(a, b) = b - \max(a - 1, 0) + \mathbf{1}_{b=0 \land a \ge 2} \ge 2 - n$ with equality iff $(a, b) \in \{(n, 0), (n, 1)\}$. Verified the subtle $(a, b) = (n, 0)$ elimination: equality in $y_n = \sum_{r=0}^{n-2} x_r \ge F_n$ forces $x_0 = 1$ (ruling out $x_0 \ge 2$), and then (1) at $j = 1$ forces $y_1 = 1 + 0 - 1 = 0$, contradicting $y_1 \ge 1$. Verified $v_1 \in \{s, t\}$ induction on $w_j = 0^j 1 0^{n-j-1}$ ($1 \le j \le n - 2$, vacuously true at $n = 3$ and contradiction $1 \ge 2$ at $j = n - 2$ for $n \ge 4$), endpoint pairing $(s, t)$ vs $(t, 0^{n-1}1)$, converse, and disjoint 4-fold symmetry under binary complementation and reversal ($M(n) = 4 C(n)$).
- **Step 3 (Sublemma 3.1 — forced vertex visits $z(v) = x(v)$):** Verified flow balance (2) for all $v \in V_j$ ($2 \le j \le n - 1$) and every subcase of the downward induction $j = n - 1, \dots, 2$, including the boundary $v = 010^{n-2}$ ($c_0 = s$) and $j = n - 1$ vs $2 \le j \le n - 2$.
- **Step 4 ($2 \times 2$ block decomposition & BEST's theorem):** Verified that Cases 1–5 partition $S_{n-1}$ completely (including $n = 3$ where $B_3 = \emptyset$ and Case 4 is empty), that $e^* = (t \to s) \notin E_n$ for $n \ge 3$, that $m(010^{n-2} \to s) = 0$, that $|B_n| = F_{n-1} - 1$ for all $n \ge 3$, and that $\mathcal{M}_n \leftrightarrow \{0, 1\}^{B_n}$ bijectively with exact row/column degree sums $x(u) \in \{1, 2\}$. Verified $(d^+(u) - 1)! = 1$ everywhere, $\det L(k)_{s,s} = 0$ whenever $G(k)$ is not strongly connected, and free action of $\prod_{m_k(e)=2} \mathbb{Z}_2$ on labeled Eulerian trails ending with $e^*$, establishing equation (3) rigorously.
- **Step 5 (Exterior-algebra collapse, $H_n$, and $\widehat{K}_n$ remark):**
  - Independently expanded identity (4) for both $x_w = 1$ and $x_w = 2$ — every sign and coefficient matches identically, collapsing the exponential sum with division by $2^{\#}$ to the division-free integer determinant $\det(\widetilde{M}_n)$ (permutation sign $\varepsilon^2 = +1$).
  - Verified that the pairs $\{0w, 1w\}$ ($w \in B_n$) are pairwise disjoint and avoid $s$, so commuting column additions $\mathrm{col}(1w) \leftarrow \mathrm{col}(1w) + \mathrm{col}(0w)$ and cofactor expansion along $+e_{0w}^T$ preserve determinant with sign $+1$, yield $|V(H_n) \setminus \{s\}| = F_{n+2} - F_{n-1} = 2 F_n$, and produce the loopless simple weighted digraph $H_n$ (weights in $\{1, 2\}$, no self-loops, no parallel edges since $\rho$ preserves the final character). Tutte's directed Matrix-Tree theorem gives $M(n) = 4 \det(\widetilde{L}_n) = 4 \, t(H_n, s)$.
  - Independently checked the remark on the $(F_n - 2) \times (F_n - 2)$ reduction $\widehat{K}_n$: verified algebraically (and computationally for $n = 3..11$, max path length `4`) that the out-degree-$1$ vertices of $H_n \setminus \{s\}$ form an acyclic forest of directed paths terminating in $\{s\} \cup \{v : d^+_{H_n}(v) = 2\}$ (never a directed cycle), every out-degree-$1$ edge has weight $1$, and the surviving vertex count is $(F_{n-1} - 1) + (F_{n-2} - 1) = F_n - 2$ (including $F_3 - 2 = 0$, empty determinant $1$).
- **Scope & Non-Claims:** Accurate and honest; explicitly notes absence of a pure product/power closed form via verified large prime divisors ($647 \mid M(8)$, $37987 \mid M(9)$) and restricts claims to $f(m) = F_{m+2}$.

---

## 4. Verifier Execution, External AST Audit & Clean-Room Verification

### 4.1 Target `verify.py` Execution

Command: `.venv/bin/python -B -W error -u targets/wang-shallit-ejc1373-fib-minimal-words/verify.py`
Exit code: **`0`** (`1.652s`)

Verbatim stdout:
```text
n= 3: C(n)=1  M(n)=4  |V(H_n)|=5  dim(K_hat)=0
n= 4: C(n)=1  M(n)=4  |V(H_n)|=7  dim(K_hat)=1
n= 5: C(n)=2  M(n)=8  |V(H_n)|=11  dim(K_hat)=3
n= 6: C(n)=16  M(n)=64  |V(H_n)|=17  dim(K_hat)=6
n= 7: C(n)=480  M(n)=1920  |V(H_n)|=27  dim(K_hat)=11
n= 8: C(n)=496896  M(n)=1987584  |V(H_n)|=43  dim(K_hat)=19
n= 9: C(n)=30457672704  M(n)=121830690816  |V(H_n)|=69  dim(K_hat)=32
n=10: C(n)=5882877324631277568  M(n)=23531509298525110272  |V(H_n)|=111  dim(K_hat)=53
ALL_CHECKS_PASSED
```

### 4.2 External AST Audit of `verify.py`

- **Imports:** `[(12, 'import', 'ast'), (13, 'import', 'sys')]` (strict minimal stdlib allowlist).
- **Banned literals/names/operators (`float`, `complex`, `Decimal`, `Fraction`, `/`, `//`, `**`, `pow`, `round`, `eval`, `exec`, `compile`, `__import__`):** `BANNED_HITS: []` (**`0` nodes**).
- **Exact-integer `%` / `divmod` / `<<` / `>>` / `&` / `|` / `^` / `~` ops:** `EXACT_INT_OPS: []` (**`0` nodes**).

### 4.3 Independent Zero-Shared-Code Clean-Room Verifier (`/tmp/audit2_ws/cleanroom_verify.py`)

Implemented from scratch with completely independent algorithms:
1. Direct exhaustive binary-word enumeration from raw $P_w(m) = F_{m+2}$ ($1 \le m \le n$) for $n = 1..5$ (including ruling out length $L - 1$ for $n = 1, 2, 3$).
2. Direct Case-1 complete walk DFS in $G_n$ for $n = 3..7$, directly checking $P_w(m) = F_{m+2}$ ($1 \le m \le n$) and 4-fold disjointness on all $4 \times 480 = 1,920$ words at $n = 7$ (plus verifying Wang & Shallit's p. 15 table words for $n = 1..7$).
3. Direct brute-force weighted spanning in-arborescence enumeration $t(H_n, s)$ (zero determinants!) for $n = 3..7$, AND independent uncontracted BEST sum (3) using `fractions.Fraction` + Bareiss exact integer determinant for $n = 3..7$.
4. Independent Bareiss fraction-free integer determinant on $\widetilde{L}_n$ ($n = 3..10$) and $\widehat{K}_n$ ($n = 3..11$), confirming zero out-degree-$1$ cycles (`max_outdeg1_chain=4`) and exact agreement with $C(3..10)$ (plus $C(11) = 152851798504054969843406377844736$).

Verbatim stdout (`CLEANROOM_EXIT=0`, `0.178s`):
```text
CR1_EXHAUSTIVE_WORDS_OK M1..5=(2,8,4,4,8)
CR2_CASE1_WALKS_AND_4FOLD_OK counts={3: 1, 4: 1, 5: 2, 6: 16, 7: 480}
CR3_DIRECT_ARBORESCENCES_AND_UNCONTRACTED_BEST_OK arb={3: 1, 4: 1, 5: 2, 6: 16, 7: 480} best={3: 1, 4: 1, 5: 2, 6: 16, 7: 480}
CR4_BAREISS_L_AND_K_OK max_outdeg1_chain=4 C10=5882877324631277568 C11=152851798504054969843406377844736
CLEANROOM_ALL_OK
```
(Plus `WS_TABLE_P15_OK n=1..7` verifying Wang & Shallit's p. 15 table.)
