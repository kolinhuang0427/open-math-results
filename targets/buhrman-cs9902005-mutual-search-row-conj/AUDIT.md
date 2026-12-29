# Blind Adversarial Audit Report: `buhrman-cs9902005-mutual-search-row-conj`

- **Auditor:** `n2-audit-3` (temporary blind Neon auditor, `gemini-4-neon-2-high`; `notes/` not consulted)
- **Date (UTC):** `2026-12-29`
- **Verdict:** **PASS**
- **Label:** `"written proof, internally audited"`
- **Blocking defects:** **None**

---

## 1. Audited Artifact SHA-256 Hashes

- `targets/buhrman-cs9902005-mutual-search-row-conj/TARGET.md` (45 lines):
  `bc305691418a11723b2c96b6e05a22c0660aaa797a848a46a267ae627aef1b1a`
- `targets/buhrman-cs9902005-mutual-search-row-conj/PROOF.md` (129 lines):
  `cf89ea400e39160f79044e6a66c5ee58db1e30577902bb0209832809dcd516bb` (matches `TARGET.md` L16)
- `targets/buhrman-cs9902005-mutual-search-row-conj/verify.py` (337 lines):
  `ed81acb3f144285b14ce566ebacbd5506e7a2040b156c9a5780fec3d8cffc22e` (matches `TARGET.md` L38)

Primary-source copies independently fetched to scratch and verified verbatim:
- `arXiv:cs/9902005v1` PDF (`https://arxiv.org/pdf/cs/9902005v1`, 18 pp., submitted 2 Feb 1999, only arXiv version):
  `9cf45e376038b0841ca8e49f7806665bc6de43abc1a2ed914c482269b8a7e391`
- `arXiv:cs/9902005v1` e-print tarball (`mutual.tex`, 64,247 bytes):
  `67e9daa57698bc5cf42f6f478f2a670af72918aa1d4c7a563dd7587ab836327c`
- Published *JACM* 46(4):517–536 (Jul 1999) VoR PDF (`doi:10.1145/320211.320232`, 20 pp., hosted by co-author J.-H. Hoepman at `https://www.cs.ru.nl/~jhh/publications/jacm-mutual-search.pdf`):
  `623672194bfafae505753ee15dc7ebbc25b952ed328d522767284ba79c942e77`

---

## 2. Verbatim Primary-Source Statement & Definition Fidelity

1. **Conjecture (`cs/9902005v1`, §6, pp. 15–16; `mutual.tex` L1410–1412):**
   Verified visually (rendered `page_image`) and in LaTeX source:
   > ``Let $T$ be an algorithm for $n$ sites with cost $c$, such that no row is shorter than $\lfloor \frac{c}{2} \rfloor$. Then the $(k+1)$st shortest row of $T$ has length at most $(c+k)/2$.''
   
   Exact character-for-character match with `TARGET.md` L12 and `PROOF.md` L20.
2. **Published VoR retention (*JACM* 46(4):533–534, PDF pp. 17–18):**
   Verified visually against the typeset *JACM* PDF: the conjecture is retained verbatim, differing only in a comma after `Then` and inline fraction `⌊c/2⌋` (*“Let T be an algorithm for n sites with cost c, such that no row is shorter than ⌊c/2⌋. Then, the (k + 1)st shortest row of T has length at most (c + k)/2.”*), with no “Added in Proof” caveat on §6 (unlike Theorem 5 on p. 532). This resolves the JACM-retention residual noted in `TARGET.md` L33.
3. **Definitions & cited lemmas:**
   - **Def. 1** (`cs/9902005v1` p. 4; *JACM* p. 521), **Def. 2** (p. 4; p. 521), **Def. 3** (p. 5; p. 522), **Def. 4 / Fact 1 / Def. 5 / Lemma 4** (p. 6; pp. 523–524), and **Lemma 6** (p. 7; p. 524) all match `PROOF.md` §1 (*JACM* adds the word “directed” before “edges” in Defs. 1, 2, 4; mathematically identical).
   - **Cross-check of §2.1 synchronous protocol semantics:** Scheduling the $t$-th edge $(i, j)$ in increasing $\prec$-order at time slot $t \in \{0, \dots, \binom{n}{2}-1\}$ gives at most one non-$\perp$ query per slot globally (hence per pair of agents), and every pair $\{i, j\}$ terminates on its unique connecting edge with total non-$\perp$ queries equal to $|E_i^{\prec e}| + 1 + |E_j^{\prec e}| = c(e)$.
   - **Self-check of Lemma 4 & Lemma 6 (used as dependencies):** Both proofs in the source were audited directly and are valid. (For Lemma 6, the paper's proof covers $0 \le k \le n-2$ where at least two rows lie outside the shortest $k$; for $k = n-1$, $d_{(n-1)} \le n-1 \le c/2 + (n-1)$ holds trivially, so Lemma 6 holds for all $k \in \{0, \dots, n-1\}$.)
   - **Adversarial reading checks:**
     - *Indexing of $k$:* “$(k+1)$st shortest row” matches Lemma 6 ($0$-indexed $d_{(k)}$ for $0 \le k \le n-1$). The counterexamples violate at $k = m \in [3, c/2] \subset [1, n-1]$ (strictly interior, nontrivial range $(c+k)/2 < c$, and inside $[0, c/2]$ as used in Theorem 1). Moreover, for $m = 7$ and $m \ge 9$, $d_{(m)} > (c + m + 1)/2$, ruling out even an off-by-one reading.
     - *Floor/ceiling/parity:* $c(T_m) = 2m$ is even, so $\lfloor c/2 \rfloor = c/2 = \lceil c/2 \rceil = m = d_{(0)}$.
     - *Saturation & optimal refinement:* $c(T_m) = 2m = \deg(v^*) = \max_i \deg(i)$, so $T_m$ is saturated (Def. 3) and achieves the minimum cost among all total refinements of its underlying tournament (Def. 5).
     - *Global cost-optimality:* Not required by the conjecture as stated, and still holds for $T_3$ ($n = 10, c = 6$).
   - **Metadata check:** Crossref confirms `10.1145/320211.320232` is *Journal of the ACM* 46(4):517–536 (Jul 1999), matching `TARGET.md` L7 and `PROOF.md` L4.

---

## 3. Independent Mathematical Audit of `PROOF.md`

- **§3 & §4.1 (Well-definedness of $T_m$ and retirement order, $m \ge 1$):**
  $S = \{0, \dots, m-1\}$ ($|S| = m$) and $B = \{m, \dots, 3m\}$ ($|B| = 2m+1$, odd) partition $V = \{0, \dots, 3m\}$ ($n = 3m+1$).
  - Transitive orientation on $S$ is valid (empty at $m=1$).
  - Circulant orientation on $B$: for distinct $i, i' \in \{0, \dots, 2m\}$, $d = (i' - i) \bmod (2m+1) \in \{1, \dots, 2m\}$ and $(i - i') \bmod (2m+1) = 2m+1-d$; since $2m+1$ is odd, exactly one lies in $\{1, \dots, m\}$.
  - Cross-edges: for fixed $s \in S$, $p(s, 0), \dots, p(s, s)$ are $s+1$ consecutive integers with $s+1 \le m < 2m$ (for all $m \ge 1$), so $j(s, a) = p(s, a) \bmod 2m$ are pairwise distinct in $\{0, \dots, 2m-1\}$. Thus $s$ sends $s+1$ distinct arcs into $B \setminus \{v^*\}$ and none to $v^* = 3m$; all remaining $S$–$B$ pairs go $B \to S$.
  - Retirement order partitions $E$ into the disjoint sets $S^2$ (Phase $s$, Substep 1), $S \times B$ (Phase $s$, Substep 2), $B \times S$ (Phase $s$, Substep 3), and $B^2$ (Phase $m$), independent of within-substep ordering. **Airtight.**

- **§4.2 (Exact row lengths):**
  - Every $s \in S$ has $\deg(s) = (m - 1 - s) + (s + 1) = m$.
  - Lexicographic $(s, a) \mapsto p(s, a) = s(s+1)/2 + a$ is a bijection onto $\{0, \dots, N-1\}$ where $N = m(m+1)/2$ (since $p(0,0)=0$, $p(s,s)+1 = p(s+1,0)$, $p(m-1,m-1) = N-1$). Because $j(s,0), \dots, j(s,s)$ are pairwise distinct for each fixed $s$ (§4.1), $t_j = |\{(s,a) : p(s,a) \equiv j \pmod{2m}\}|$ equals the exact indegree of $m+j$ from $S$. Writing $N = 2mq + r$ ($0 \le r < 2m$) gives $t_j = q+1$ for $0 \le j < r$ and $t_j = q$ for $r \le j < 2m$, hence $\max_{0 \le j \le 2m-1} t_j = \lceil N/(2m) \rceil = \lceil (m+1)/4 \rceil$, and $t_{2m} = 0$.
  - Each $m+j \in B$ has $\deg(m+j) = m + (m - t_j) = 2m - t_j \le 2m$, with $\deg(v^*) = 2m$.
  - $t_j \le m$ for all $m \ge 1$ ($m=1$: $1 \le 1$; $m \ge 2$: $\lceil (m+1)/4 \rceil \le (m+4)/4 \le m$ since $4 \le 3m$). Hence $\deg(v) \ge m$ for all $v \in B$, giving $d_{(0)} = m$, $d_{(m)} = 2m - \lceil (m+1)/4 \rceil$, and $d_{(n-1)} = 2m$. **Airtight.**

- **§4.3 (Exact cost $c(T_m) = 2m$ and Def. 4 equivalence):**
  - Def. 4 equivalence (§1 L16): with $R = \{f \in E : e \prec f\}$ for $e = (i, j)$ ($i \neq j$), $e \in E_i \setminus R = E_i^{\prec e} \sqcup \{e\}$ and $e \notin E_j$, so $c(e) = |E_i^{\prec e}| + 1 + |E_j^{\prec e}| = r(i) + r(j)$ holds identically.
  - Phase $s$ ($0 \le s \le m-1$):
    - Substep 1 ($s \to s'$, $s < s'$): empty for $s = m-1$; prior phases retire only edges leaving $\{0, \dots, s-1\} \cup B$, so $r(s') = m$ and $r(s) \le m$, giving sum $\le 2m$; afterward $r(s) = m - (m - 1 - s) = s + 1$.
    - Substep 2 ($s \to v$, $v = m+j \in B$): $r(s) \le s+1$. Since $s \to v$ and $s \notin \{0, \dots, s-1\}$, $t_j \ge a_v + 1$ where $a_v = |\{s' < s : s' \to v\}|$. Exactly $s - a_v$ outgoing edges of $v$ (those to $\{0, \dots, s-1\}$) were retired in Substep 3 of Phases $0, \dots, s-1$ (including $s = 0$, where $a_v = 0$, $0$ retired), so $r(v) = (2m - t_j) - (s - a_v) = 2m - s - (t_j - a_v) \le 2m - s - 1$, giving $r(s) + r(v) \le 2m$. Afterward $r(s) = 0$.
    - Substep 3 ($v \to s$, $v \in B$): $r(s) = 0$ and $r(v) \le \deg(v) \le 2m$, giving sum $\le 2m$.
  - Phase $m$ ($u \to v$, $u, v \in B$): all $B \to S$ edges are retired and no $B \to B$ edges are, so $r(w) \le m$ for all $w \in B$, giving sum $\le 2m$.
  - Lower bound: for the last outgoing edge of $v^*$ (nonempty since $2m \ge 2$), $c(e) \ge \deg(v^*) = 2m$, so $c(T_m) = 2m$ (matching Lemma 6 at $k=0$ as well), and $T_m$ is saturated and optimally refined. **Airtight.**

- **§4.4 (Violation & unbounded linear gap):**
  $2 d_{(m)} - (c + m) = m - 2\lceil (m+1)/4 \rceil$. Writing $m = 4q + r'$ ($q \ge 0$, $r' \in \{0,1,2,3\}$) gives $\lceil (m+1)/4 \rceil = q + 1$ and $2 d_{(m)} - (c + m) = 2q + r' - 2$, which is strictly positive iff $m = 3$ or $m \ge 5$ (for $m \in \{1,2,4\}$ the values are $-1, 0, 0$). Since $\lceil (m+1)/4 \rceil \le (m+4)/4$, $d_{(m)} - (c+m)/2 \ge (m - 4)/4 = (n - 13)/12 \to +\infty$. **Airtight.**

- **§4.5 (Global cost-optimality of $T_3$ at $n = 10, c = 6$):**
  For $m = 3$: $N = 6 = 2m$, $t_0 = \dots = t_5 = 1$, $t_6 = 0$, sorted row lengths $(3, 3, 3, 5, 5, 5, 5, 5, 5, 6)$, $d_{(3)} = 5 > 4.5 = (6+3)/2$. For any MS algorithm on $n = 10$ with $c \le 5$, $d_{(k)} \le \min(\lfloor c/2 + k \rfloor, c) \le \min(\lfloor 5/2 + k \rfloor, 5)$, summing to $2 + 3 + 4 + 7 \cdot 5 = 44 < 45 = \binom{10}{2}$. Hence no algorithm on $10$ sites has cost $\le 5$, and $T_3$ is globally optimal. (Conditions (1)–(2) of $\mathrm{SR}_{10}$ also yield $c = 6, u = 4$.) **Airtight.**

---

## 4. Script Verification (`verify.py`)

- **Command executed:**
  ```
  .venv/bin/python -B -W error -u targets/buhrman-cs9902005-mutual-search-row-conj/verify.py
  ```
- **Exit code:** `0`
- **Verbatim stdout:**
  ```
  AST_AUDIT_OK nodes=2637
  FAMILY_TM_OK tested=1..25 greedy_opt=1..12 violating_count=22
  T3_GLOBAL_OPT_OK n=10 c=6 lemma6_upper_c5=44 lt_45=True
  SMALL_ODD_N8_OK n=8 c=5 degs=[2, 2, 4, 4, 4, 4, 4, 4]
  ALL_CHECKS_PASSED
  ```
- **Code audit of `verify.py`:** `build_Tm`, `check_tournament`, `build_retirement_order`, `verify_order_both_defs`, `greedy_optimal_cost`, `verify_family_Tm`, `verify_T3_global_optimality`, and `verify_small_odd_n8` accurately match the specification in `PROOF.md`, with no floats, no division/modulo/bitwise operators, and no hardcoded bypasses (note `22` violating $m$'s in `1..25` is $\{3\} \cup \{5, \dots, 25\}$, $1 + 21 = 22$).

---

## 5. Independent Clean-Room Sanity Checks

A fresh script (`scratch/audit_cleanroom.py`, reusing zero code from `verify.py`) was written and run with `.venv/bin/python -B -W error -u`:
- **Exit code:** `0`
- **Summary & key stdout:**
  ```
  CLEANROOM_FAMILY_OK m=1..60 (randomized_substeps + invariants + sim_m1..12 + greedy_m1..15)
  CLEANROOM_ALGEBRA_OK m=1..10000
  LEMMA4_BRUTEFORCE_OK n=3 (8 tournaments), n=4 (64 tournaments)
  EXHAUSTIVE_N2_TO_6_COUNTEREXAMPLES: []
  DEG_SEQ_CANDIDATES n=7: [(4, (2, 3, 3, 3, 3, 3, 4))]
  DEG_SEQ_CANDIDATES n=8: total=4, even_cost=2, sample=[(4, (2, 2, 4, 4, 4, 4, 4, 4)), (4, (2, 3, 3, 4, 4, 4, 4, 4)), (5, (2, 2, 2, 2, 5, 5, 5, 5)), (5, (2, 2, 4, 4, 4, 4, 4, 4))]
  N8_WITNESS_OK gc=5 sim_c=5 degs=[2, 2, 4, 4, 4, 4, 4, 4] saturated=False
  T3_AND_SR10_OK d3=[3, 3, 3, 5, 5, 5, 5, 5, 5, 6] sr10_c=6
  ALL_CLEANROOM_CHECKS_PASSED
  ```
- Verified $T_m$ for $m = 1..60$ (strict 0/1 tournament check, $p(s,a)$ bijection, exact $t_j$ and degree formulas, all intermediate §4.3 invariants, plus canonical, reversed, and randomized within-substep permutations).
- Directly simulated the §2.1 synchronous two-agent protocol slot-by-slot over all $\binom{n}{2}$ agent pairs for $m = 1..12$, confirming at most one active query per slot and worst-case cost exactly $2m$.
- Verified exact `Fraction` algebra for $m = 1..10000$ (including the stronger off-by-one inequality $d_{(m)} > (c+m+1)/2$ for $m=7$ and $m \ge 9$).
- Brute-forced all edge permutations on all $8$ ($n=3$) and $64$ ($n=4$) tournaments to cross-check Lemma 4 greedy optimality.
- Exhaustively confirmed zero counterexamples for $n \le 6$ (all tournaments) and $n = 7$ (the sole Lemma-6/Landau candidate `(4, (2,3,3,3,3,3,4))` fails since $d_{(0)} + d_{(1)} = 5 > 4$).
- Independently verified the `verify.py` $n = 8, c = 5$ witness under greedy refinement and direct §2.1 protocol simulation (`gc = sim_c = 5`, degrees `(2,2,4,4,4,4,4,4)`, non-saturated).

---

## 6. Minor Non-Blocking Nits

1. **Wording on minimality of $T_3$ (`PROOF.md` L5, L34):** L5 writes “the smallest member $T_3$” (meaning smallest *violating* member of $\{T_m\}$, since $T_1, T_2$ are smaller non-violating members); L34 writes “The smallest counterexample $T_3$” (meaning smallest counterexample *in $\{T_m\}$*, since `PROOF.md` L129 itself records the smaller odd-cost counterexample at $n = 8, c = 5$, and $n = 8$ is the true global minimum $n$).
2. **$\mathrm{SR}_n$ closed form in *JACM* vs. arXiv (`PROOF.md` L116):** Quotes `ceil((2 - sqrt(2)) * 9) = 6` from `cs/9902005v1` Theorem 2 (`ceil((2 - sqrt(2))(n - 1))`); in the published *JACM* 46(4) Theorem 2 (p. 527) the formula reads `ceil((2 - sqrt(2))(n - 1/2))`, which still gives `ceil(5.564...) = 6` at $n = 10$ (and $\mathrm{SR}_{10}$'s defining inequalities (1)–(2) directly give $c = 6$).
3. **Minor page-range citation (`PROOF.md` L11):** Cites `§2.1–2.4 (pp. 4–7)`; in `cs/9902005v1`, §2.1 begins on p. 3 and §2.4 ends on p. 8 (all specifically cited items, Defs. 1–4 and Lemma 6, do appear on pp. 4–7).
4. **Minor `PROOF.md` §5 vs. `verify.py` discrepancies:** `PROOF.md` L127 writes `4(2 d_{(m)} - (c+m)) >= 2(m - 4)`, whereas `verify.py` L276 checks the algebraically equivalent `2 * lhs >= m - 4`. `PROOF.md` L124 writes “checked without division via $4\lceil (m+1)/4 \rceil$”; `verify.py` implements `ceil_quarter` via `while 4 * q < x: q = q + 1`.
5. **Minor `verify.py` hygiene:** `import sys` (L12) is unused (though checked in `ast_audit_self`). `check_tournament` (L124–135) checks `adj[i][j] + adj[j][i] == 1` without explicitly checking `adj[i][j] in (0, 1)` (harmless since both builders only assign `0` or `1`). Several checks use `assert` (L144, 228, 241, 252–320), which would be skipped under `python -O` (not used here; core validators raise `AssertionError` explicitly).
6. **Small $n=8$ witness presentation (`PROOF.md` L129):** Mentioned only in §5 and `TARGET.md` L22 without explicit tournament/retirement proof in §4, and is non-saturated ($\max \deg = 4 < 5 = c$); does not affect the main theorem.
7. **Missing explicit Non-Claims subsection in `PROOF.md`:** `PROOF.md` makes no overclaims, though adding a brief explicit non-claims paragraph (as below) would clarify scope for readers.

---

## 7. Scope & Non-Claims

- **Not claimed: non-optimality of $\mathrm{SR}_n$ or improved bounds on two-agent MS.** Refuting the §6 row-length conjecture removes the authors' proposed proof route to $\mathrm{SR}_n$'s optimality, but does **not** disprove that $\mathrm{SR}_n$ is optimal, nor narrow the $(4 - 2\sqrt{3})n \approx 0.536n$ vs. $(2 - \sqrt{2})n \approx 0.586n$ gap, nor resolve the asynchronous, bidirectional asynchronous, randomized, or $k > 2$ multi-agent open problems in the paper.
- **Not claimed: infinite family of globally cost-optimal counterexamples.** Only $T_3$ ($n = 10, c = 6$) is proved globally cost-optimal. For all $m \ge 1$, $c(T_m) = 2m = \frac{2}{3}(n - 1)$, which strictly exceeds $c(\mathrm{SR}_{3m+1})$ for $m \ge 6$ (e.g., at $m = 6$, $n = 19$, $c(T_6) = 12 > 11 = c(\mathrm{SR}_{19})$).
- **Not claimed: formal proof-assistant mechanization.** This is a written proof audited internally, backed by exact pure-integer verification for $m \le 25$ (and clean-room verification for $m \le 60$).
- **Not claimed: exhaustive novelty sweep.** Beyond spot web searches and verifying *JACM* 1999 VoR retention directly, this audit does not repeat an exhaustive Gate 2 citation sweep across all databases/proceedings.
