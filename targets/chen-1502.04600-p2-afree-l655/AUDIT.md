# Blind Adversarial Audit (Pass 2): `chen-1502.04600-p2-afree-l655`

- **Verdict:** `PASS` (**Scope & novelty ruling:** `APPROVE SPLIT` as standalone resolution of `§4 L655`, keeping parent target `chen-1502.04600-p2-pmtn-prec-normal` open for `§1 L103` and `§6 L2154–2156`)
- **Audited files:** [TARGET.md](TARGET.md), [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), [verify.py](verify.py)
- **Primary source verified:** Bo Chen, Ed Coffman, Dariusz Dereniowski, and Wiesław Kubiak, *Structural Properties of an Open Problem in Preemptive Scheduling* (`arXiv:1502.04600v1`, Feb 2015; published as *Normal-form preemption sequences for an open problem in scheduling theory*, *Journal of Scheduling* **19**:701–728, Dec 2016, `doi:10.1007/s10951-015-0446-9`), `normal_v34_arxiv.tex` (`L103`, `L117–118`, `L127–190`, `L490–532`, `L648–692`, `L751–992`, `L1029–1236`, `L1535–1551`, `L1952–2156`).

---

## 1. Executive Summary

Both Pass-1 minor nits have been cleanly resolved across [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), [verify.py](verify.py), and [TARGET.md](TARGET.md) with zero regressions. The unweighted 12-job instance $\mathcal{J}_{12}$ and its weakly connected 13-edge variant $\mathcal{J}_{12}^+ = \mathcal{J}_{12} \cup \{0 \prec 5\}$ **unconditionally and rigorously refute** the verbatim open question in `arXiv:1502.04600v1`, Section 4 (`normal_v34_arxiv.tex`, `L655`). Every mathematical step, source definition, boundary condition, non-overclaim, and exact pure-`Fraction` verification assertion passes blind adversarial review.

---

## 2. Pass-2 Resolution of Pass-1 Nits

1. **Nit 1 (Event vector & Block 1 split in $\mathcal{P}^*$) — RESOLVED CLEANLY:**
   - [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (`L36`, `L39–49`, `L68`, `L74`) and [verify.py](verify.py) (`L83–97`, `L108`, `L126–128`, `L139–158`, `L199–201`) split the former Block 1 $[0, 1]$ at $e_2 = \frac{1}{2}$ into Block 1 $[0, \frac{1}{2}]: \{0:\frac{1}{2}, 1:\frac{1}{2}\}$ and Block 2 $[\frac{1}{2}, 1]: \{0:\frac{1}{2}, 2:\frac{1}{2}\}$, followed by Block 3 $[1, \frac{3}{2}]: \{1:\frac{1}{2}, 2:\frac{1}{2}\}$.
   - All $11$ blocks now contain at most $2$ jobs, with every active job executing for the full duration $\Delta_k$ of each block in which it appears (`amt == dt`), so the schedule is directly realizable on $2$ machines with zero intra-block preemptions, starts, or completions.
   - The exact event vector $\{0\} \cup \{\mathrm{start}_{\mathcal{P}^*}(a), C_{\mathcal{P}^*}(a) : a \in V\}$ equals the $12$-point vector $e = (0, \frac{1}{2}, 1, \frac{3}{2}, 2, 3, \frac{7}{2}, 4, 5, 6, 7, 8)$, strictly satisfying `normal_v34_arxiv.tex` `L144–146` and `Lemma \ref{lem:P_to_xi}` (`L173`).
   - Normality ($i = \infty$) is preserved across all $11$ blocks: for every $k \in \{1, \dots, 11\}$, $\Delta_k \in \{\frac{1}{2}, 1\} \subseteq 2^{-k}\mathbb{Z}$ and $\xi_k(a) \in \{\frac{1}{2}, 1\} \subseteq 2^{-(k+1)}\mathbb{Z}$.
   - All event and block indices are updated consistently with zero stale references: $e_7 = \frac{7}{2}$, $e_8 = 4$ ($j = 7, j' = 8$ in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) `L36`, `L68`; [TARGET.md](TARGET.md) `L24`; [verify.py](verify.py) `L139–140`), and the shared-predecessor block $[1, \frac{3}{2}]$ is Block 3 (`blks1[2]` in [verify.py](verify.py) `L199` and `Block 3` in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) `L74`).
   - [verify.py](verify.py) now enforces `signal.alarm(30)` (`L9`), `complex_cnt == 0` in `ast_audit_self` (`L18`, `L27–28`, `L33–34`, `L38`), `len(blk) <= 2` (`L108`), and exact event-vector equality `events == sorted({F(0)} | set(starts) | set(comps))` (`L126–128`).
2. **Nit 2 (Staging hygiene & citations) — RESOLVED CLEANLY:**
   - The draft self-audit note and dual-verifier receipts have been stripped from [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and replaced with a single exact verification receipt pointing to [verify.py](verify.py) (`L78`).
   - `Case 2a` (`L1234`, `"since c' \nprec b_1 for in-trees"`) is now cited alongside `Case 1` (`L1057` / `L1089–1090`) at [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) `L74`.
   - All three explicit non-overclaims (`L10–15`: the $i \neq \infty$ general-DAG analogue of `Proposition \ref{pro:no-A-configurations}`, `§1 L103`, and `§6 L2154–2156`) remain intact and prominent.
   - Hygiene check on [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md): zero absolute file-URI links, zero internal identifiers, balanced display-math (`2`) and inline-math (`578`) delimiters, all relative links valid.

---

## 3. Scope, Novelty, and Mathematical Verification Summary

1. **Verbatim open question & non-vacuity (`normal_v34_arxiv.tex`, §4, `L655`):**
   > "The proof works for in-trees, however, it does not for general precedence constraints. The question whether there is an $\mathcal{A}$-free maximal schedule for each $\mathcal{J}$ and general precedence constraints remains open."
   Echoed at `L117–118` and `L2154–2155`. This is a genuine, non-vacuous structural question (not an $i = \infty$ loophole): for in-trees `Theorem \ref{thm:normal_exist}` (`L1535`) implies every maximal schedule has $i = \infty$, Section 4's transformations preserve $i = \infty$ (`Lemma \ref{lem:at-start-of-b}` `L856` explicitly writes *"possibly equal $\infty$"*; `Lemma \ref{lem:advance:a}` `L792` and `Case 1` `L1099` preserve $i$), and $\mathcal{J}_{12}$ breaks Section 4 precisely where the in-tree out-degree $\le 1$ hypothesis is invoked (`Case 1` `L1089–1090` and `Case 2a` `L1234`), because $\{1, 2\} \prec \{3, 4\}$. OpenAlex (`W3100513207`, 2 citers) and web searches confirm no prior resolution.
2. **Source definitions (`normal_v34_arxiv.tex`):**
   - Instance (`L127–138`): $n$ UET jobs ($p_j = 1$), integer release dates $r(a) \in \mathbb{Z}_{\ge 0}$, arbitrary DAG $\prec$, independent iff $a \nprec b$ and $b \nprec a$. Exact match.
   - Events/blocks (`L144–155`, `L173`), normality/maximality (`L490–532`), and $\mathcal{A}$-configuration (`L659–666`): exact match, with condition (v) verified under both $\mathcal{J}(\xi_j) \cup \dots \cup \mathcal{J}(\xi_{j'-1})$ and verbatim `L664` $\mathcal{J}(\xi_j) \cup \dots \cup \mathcal{J}(\xi_{j'})$.
3. **Proof soundness ([COUNTEREXAMPLE.md](COUNTEREXAMPLE.md), `L30–74`):**
   - **Upper bound & normality (Part 1):** $\mathcal{P}^*$ is feasible for both $\mathcal{J}_{12}$ and $\mathcal{J}_{12}^+$ (in particular $C_0 = 1 \le 2 = r_5$), normal ($i = \infty$), with objective $(1 + \frac{3}{2} + \frac{3}{2}) + (\frac{7}{2} + 4) + (3 + 3 + 4 + 5 + 6 + 7 + 8) = \frac{95}{2}$.
   - **Unconditional lower bound $\mathrm{OPT} \ge \frac{95}{2}$ (Part 2):** Valid over all Lebesgue-measurable schedules of $\mathcal{J}_{12}$ (hence also $\mathcal{J}_{12}^+$). Sorted completion times of $\{0, 1, 2\}$ give $t^* \ge \frac{3}{2}$ and $\sum_{j=0}^{2} C_j \ge 4$; jobs $\{5, \dots, 11\}$ give $\sum_{j=5}^{11} C_j \ge 36 + 6\alpha + 5\gamma$ where $\max(C_5, C_6) = 3 + \alpha$ and $C_7 = 4 + \alpha + \gamma$; $\{3, 4\}$ satisfy $u_1 \ge \frac{5}{2}$, $w_3, w_4 \le \frac{1}{2}$, $v_1 + v_2 \le 2\alpha$. All three exhaustive cases verify: Case 1 ($\alpha \ge \frac{1}{2}$) gives $\ge 48 > \frac{95}{2}$; Case 2 ($0 \le \alpha < \frac{1}{2}, v_2 < \frac{1}{2}$) gives $\ge \frac{95}{2} + 4\alpha + 4\gamma \ge \frac{95}{2}$; Case 3 ($0 \le \alpha < \frac{1}{2}, v_2 \ge \frac{1}{2}$) gives $\alpha \ge \frac{1}{4}$ and $\ge \frac{93}{2} + 5\alpha + 5\gamma \ge \frac{191}{4} > \frac{95}{2}$.
   - **Forced $\mathcal{A}$-configuration (Part 3):** Equality $\sum C_j = \frac{95}{2}$ forces Case 2 with $\alpha = \gamma = 0$, locking $\{5, 6\}$ a.e. on $[2, 3]$, job $7$ a.e. on $[3, 4]$, $C_8..C_{11} = 5..8$, $t^* = \frac{3}{2}$, $w_3 = w_4 = \frac{1}{2}$ ($\mathrm{start}(3) = \mathrm{start}(4) = \frac{3}{2}$), and $\{C_3, C_4\} = \{\frac{7}{2}, 4\}$. Relabeling so $C_3 = \frac{7}{2} = e_j$ and $C_4 = 4 = e_{j'}$, job $3$ has maximal non-preemptive interval $[3, \frac{7}{2}]$ ($\ell = \frac{1}{2}$), job $4$ does zero work on $[3, \frac{7}{2}]$ and runs non-preemptively on $[\frac{7}{2}, 4]$ with $\mathrm{start}(4) = \frac{3}{2} < 3$, and job $3$ (ancestors $\{0, 1, 2\}$, no descendants) is independent of every job in $\{4, \dots, 11\}$ in both $\mathcal{J}_{12}$ and $\mathcal{J}_{12}^+$.

---

## 4. Computational Verification Receipt

Executed [verify.py](verify.py) directly under `.venv/bin/python -B -W error -u` (with in-script `signal.alarm(30)`) for both `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2` (and also via `runpy` with wall-clock timing):

- **Exit code:** `0` for both `PYTHONHASHSEED=1` (`0.0083s`) and `PYTHONHASHSEED=2` (`0.0099s`).
- **Verbatim output (identical across both seeds):**
  - `AST_SELF_AUDIT: PASS (imports=['ast', 'fractions', 'signal', 'sys'], floats=0, complex=0, ast.Div=0)`
  - `J_12: PASS (OPT=95/2, normal=True, forced_A=(3,4,7/2,1/2), connected=False, blocks=11, max_jobs_per_block=2)`
  - `J_12_conn: PASS (OPT=95/2, normal=True, forced_A=(3,4,7/2,1/2), connected=True, blocks=11, max_jobs_per_block=2)`
  - `CASE1_SHARED_PREDECESSOR_CHECK: PASS (both 1,2 in block [1,3/2] precede both 3,4)`
  - `ALL CHECKS PASSED`
- **Independent cross-check (Pass 1):** Confirmed via `scipy.optimize.milp` on the $\frac{1}{2}$-grid that $\mathrm{OPT}(\mathcal{J}_{12}) = 47.5 = \frac{95}{2}$.
