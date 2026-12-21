# `check-1` Report — `targets/qlms-0909.1428-1qfac-classical-states/`

- **Verdict:** **PASS** (1 important attribution flag for Gate 2 / Audit: `2112.03746` Cor. L392–394 already implies Theorem 1's universal `NO` via finite $L_n$; see §1).
- **Date:** `2026-12-21`
- **Primary sources checked:**
  - `tools/.arxiv_cache/eprint/0909.1428/main.tex` (`arXiv:0909.1428v5`, `Comments:` clean: `"32 pages, 6 figures. We have added a number of results concerning the state complexity, and the proof methods for accepting languages and equivalence have been changed. Also, the title has been changed"`)
  - `tools/.arxiv_cache/eprint/2112.03746/IC-1QFAC.tex` (`arXiv:2112.03746v2`, `Comments:` clean: `"19 pages, comments are welcome"`)

## 1. Primary-Source Statement Match & `CHARTER.md` L15 Compliance

1. **Verbatim quote match:**
   - `0909.1428/main.tex` §6 L1518 matches `TARGET.md` L20 verbatim (only LaTeX spacing normalized).
   - `2112.03746/IC-1QFAC.tex` §6 L618 matches `TARGET.md` L24 verbatim.
   - Model definition (`0909.1428/main.tex` Def. 1 L486–516, Rem. 2 L543–549) and bounded-error convention (L284: $\lambda > 0, \varepsilon > 0$; no end-markers; `1QFAC` lets both $U_{s\sigma}$ and $\mathcal{M}_s$ depend on $s$) match `PROOF.md` §0 verbatim. (And `PROOF.md` Thm. 2(a) covers both $\lambda \in \mathbb{R}$ and $\lambda \in (0, 1)$, as well as general finite output alphabets $\Gamma$ in the necessity direction.)
2. **Strict `CHARTER.md` L15 compliance:** **PASS.** Theorem 2 gives a complete exact `IFF` characterization of $c_{\min}(L)$ for **all** regular languages (finite and infinite), proves exact `0`-error collapse (same $k$, $\le n(n+1)^{r-1}$ basis states), proves $\mathsf{NP}$ decidability, recovers `2112.03746` Thms. `\ref{finite_RL}`/`\ref{infinite_RL}`, determines exact $c_{\min}(L(h,p)) = h+3$ for all $h,p \ge 1$ (vs. $C_{L(h,p)} \equiv 1$), and separates $c_{\min}(L)$ from congruence-quotient bounds ($3 < 4$). `2112.03746` OP2 (non-isolated cutpoint) is properly disclosed as separate.
3. **Important attribution note (for Gate 2 / Audit):**
   - `2112.03746/IC-1QFAC.tex` L392–394 (`Corollary` after `Theorem \ref{finite_RL}`) already proves: for any finite regular $L$, if $|\Sigma| = 1$ or $|L| = 1$, then $c_{\min}(L) = m$ (minimal DFA size). Because Theorem 1's witness $L_n = \{a^{n-2}\}$ is finite with $|\Sigma| = 1$ and $|L_n| = 1$, the **universal-reading `NO`** to `0909.1428` OP1 already followed from Xiao–Qiu's Corollary L392–394 (`TARGET.md` L30/L36 does not cite that corollary). The main result — Theorem 2's exact characterization for all (including infinite) regular languages, zero-error collapse, $\mathsf{NP}$ decidability, Corollary 4 ($c_{\min}(L(h,p)) = h+3$), and Proposition 5 ($3 < 4$) — directly settles `2112.03746` OP1 (L618) and the instance-by-instance reading of `0909.1428` OP1 (L1518).
   - *(Minor note: `2112.03746` L447 writes $\max_{x \in L} C_L(x) = \max_{x \in L} |x| + 2$, which is off by $1$ on $x \in L$ itself; `PROOF.md` Cor. 3(2) correctly uses $x\sigma \in \Sigma^+$ to obtain $C_L(x\sigma) = \ell + 2$.)*

## 2. Manual Line-by-Line Proof Audit (`PROOF.md`)

- **§0–§1 Theorem 2:**
  - `(b) => (a)`: $\lambda = \varepsilon = 1/2 \in (0,1)$, exact.
  - `(a) => (c)`: Pigeonhole on unitary $V = W \operatorname{diag}(e^{i\theta_j}) W^\dagger$ with $N > 2\pi/\varepsilon$, $N^d+1$ points in $N^d$ cubes gives $m \ge 1$ with $\|V^m - I\|_{\mathrm{op}} < \varepsilon$. Difference-of-squares bound gives $|p(zu^my, a) - p(zy, a)| < 2\varepsilon$, forcing $zy \in L \iff zu^my \in L$. Since $m - 1 \ge 0$, $\delta_L^*(q, u) = \delta_L^*(q', u)$ implies $x \equiv_L x'$, hence $q = q'$. Works for all $\lambda \in \mathbb{R}$ and any finite $\Gamma$ (since $\|P_{t,a}\|_{\mathrm{op}} \le 1$). Airtight.
  - `(c) => (d)` & `(d) => (c)`: Intra-SCC mutual reachability gives $|Q_s| = |Q_{s'}|$ and bijection $\delta_L(\cdot, \sigma) : Q_s \to Q_{s'}$, and loop composition gives injectivity on $Q_s$. Airtight.
  - `(d) => (b)`: Topological SCC order $C_1, \dots, C_r$ ($s_0 \in C_1$), basis $B = Q \times (Q \cup \{\bot\})^{r-1}$ ($\bot \notin Q$). Intra-SCC transitions extend bijections $Q_s \to Q_{s'}$ to $\pi_{s,\sigma} \in \mathrm{Sym}(Q)$. Cross-SCC transitions $C_i \to C_j$ ($i < j$) apply the involution $\Pi_{s,\sigma}$ swapping $(q, \bot) \leftrightarrow (\delta_L(q, \sigma), q)$ and fixing $E = (Q \times Q) \setminus D$; disjointness holds because $\bot \notin Q$ and injectivity of $q \mapsto (\delta_L(q, \sigma), q)$ holds unconditionally in the second coordinate. Inductive invariant ($q = \delta_L^*(q_0, x) \in Q_s$, $h_\ell = \bot$ for all $\ell > i$) is airtight.
  - `NP` decidability: Hopcroft minimization, immediate accept if $k \ge n$, else guess $O(k|\Sigma|\log k)$-bit $\delta$, check Tarjan SCCs + product BFS + intra-SCC image cardinality in $O(n^2|\Sigma|)$. Airtight.
- **§2 Theorem 1 ($L_n = \{a^{n-2}\}$, $n \ge 2$):** DFA minimality and pigeonhole contradiction on $s_0, \dots, s_{n-1}$ checked for $n = 2$ and general $n \ge 2$. Airtight.
- **§3 Corollary 3 ($C_L(x)$ & finite exactness):** Matches `2112.03746` L427 & L436 verbatim; disjoint run partition + pigeonhole + finite permutation order $M \ge 1$ gives $z \equiv_L zu^M$. Edge cases $\emptyset$ and $\{\epsilon\}$ ($\Sigma = \emptyset$) handled; counter semi-automaton gives $\ell + 2$ for nonempty finite $L$ with $|\Sigma| \ge 1$. Airtight.
- **§4 Corollary 4 ($L(h, p)$, $h, p \ge 1$):** Reachability, distinguishability (all 4 subcases for $j = j'$), self-reachability of every state ($C_{L(h,p)} \equiv 1$), upper bound via $\mathcal{D}_1$, and exhaustive pair-collision lower bound (Cases 1, 2, 3, 4a, 5, 6, and Case 4b with all $3 + 3$ transitions of $s_3$ for $h=1$, including $p=1$ where $2p-2=0$) checked line by line. Airtight.
- **§5 Proposition 5 ($c_{\min} = 3 < 4 = k_{\mathrm{quot}}$):** Minimality, all $\binom{4}{2}=6$ colliding pairs for proper congruence quotients, overlapping $Q_{s_0}=\{0,1\}, Q_{s_1}=\{2,3\}, Q_{s_2}=\{1,2\}$, and explicit Pauli $\{I, X\}$ unitaries checked line by line. Airtight.

## 3. Independent Clean-Room Verification (before reading `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_qlms.py` (exact ints only, zero floats, zero `/`).
- Command: `.venv/bin/python -B -W error -u .../clean_check_qlms.py` -> **exit `0`**, `CLEAN-ROOM QLMS-0909.1428 CHECK: PASS`:
  - **CHECK 1 (Thm 1):** $L_n$ minimal for $n=2..6$; ALL complete unary SAs with $k < n$ fail `(d)` (e.g. $288$ SAs for $n=5$, $3413$ for $n=6$); general Thm 2 `(d)=>(b)` construction verified exact (`bsize=6,48,500`, full bijectivity & involution checked for `bsize <= 150`) on $n=2,3,4$ up to length $n+4$.
  - **CHECK 2 (Cor 3):** $C_L$ checks on $\emptyset$, $\{\epsilon\}$, and $\{01,1\}$ ($C_L(010)=4$, counter $k=4$ exact `bsize=500` on `127` words, all `729` $k=3$ SAs fail `(d)`).
  - **CHECK 3 (Cor 4):** $\mathcal{D}_2$ minimal, $\mathcal{D}_1$ passes `(d)`, all states self-reachable ($C_L \equiv 1$) for 8 pairs $(h,p)$ up to $(3,5)$; general Thm 2 `(d)=>(b)` involution construction verified bijective, involutive, and exact on all `511` words (len $\le 8$) for `L(1,2)` (`bsize=56`), `L(1,3)` (`bsize=110`), `L(2,2)` (`bsize=90`); ALL $746$ complete binary SAs with $k \le 3$ fail `(d)` on `L(1,1), L(1,2), L(1,3)`; Cases 1–6 + Case 4b witness algebra verified for all $h=1..4, p=1..5$.
  - **CHECK 4 (Prop 5):** $\mathcal{M}_L$ minimal; `14/14` proper partitions checked (`2` proper congruences: `[[3,2,1,0]]` and `[[2,0],[3,1]]`), `0` loop-injective; all `17` $k \le 2$ binary SAs fail `(d)`; explicit `(k=3, d=2)` `{I, X}` 1QFAC verified unitary ($U^T U = I$) and exact on all `2,047` binary words (len $\le 10$).

## 4. Author `verify.py` Audit & Execution (after clean-room PASS)

- Full read of `targets/qlms-0909.1428-1qfac-classical-states/verify.py` (570 lines): clean, faithful, non-tautological; symmetry-breaking in `exists_semi_automaton_d` (`s > max_used`, `limit = min(max_used+2, k)`) verified sound (canonical first-visit labeling of reachable states).
- External AST check: `floats: [] divs: [] imports: []`.
- Run: `.venv/bin/python -B -W error -u targets/qlms-0909.1428-1qfac-classical-states/verify.py` -> **exit `0`**:
  - `THM1_AND_COR3_LN PASS (n=2..6)`
  - `COR4_CASE_ANALYSIS PASS (h=1..4, p=1..5)`
  - `COR4_LHP PASS (exhaustive + exact 0-error simulation k=4, d=56 on L(1,2) len<=9)`
  - `PROP5 PASS (14/14 proper partitions rejected, k_min=3 < k_quot=4, 1QFAC k=3 d=2 checked on 1023 words)`
  - `PASS`
