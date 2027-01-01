# Independent Adversarial Audit — `khuller-cs0205011-scss4`

- **Verdict:** `PASS` (Pass-2 verified after resolving all six Pass-1 defects cleanly with zero regressions)
- **Target:** [TARGET.md](TARGET.md) — S. Khuller, B. Raghavachari, and N. Young, *"Approximating the Minimum Equivalent Digraph"*, *SIAM J. Comput.* **24**(4):859–872 (1995), §7 Theorems 7.1–7.3 (`doi:10.1137/s0097539793256685`, `arXiv:cs/0205040v1`); companion paper *"On strongly connected digraphs with bounded cycle length"*, *Discrete Appl. Math.* **69**(3):281–289 (1996), `doi:10.1016/0166-218x(95)00105-z` (`arXiv:cs/0205011`, `DAM.tex` L160–212).
- **Audited Artifacts:** [TARGET.md](TARGET.md) (34 lines), [PROOF.md](PROOF.md) (206 lines), and [verify.py](verify.py) (949 lines), audited independently against primary LaTeX sources `arXiv:cs/0205040v1` (`journal.tex`), `arXiv:cs/0205011` (`DAM.tex`), `arXiv:0809.0188v1` (`digraphx.tex`), and `arXiv:1502.03241` (`paperfeb2015.tex`).

---

## 1. Executive Summary

The proof in [PROOF.md](PROOF.md) is **complete, self-contained, elementary, and mathematically airtight**: **unweighted (and undirected 2-connected, simple) $\mathrm{SCSS}_4$ is NP-complete (Theorem 1) and APX-hard (Theorem 2; admits no PTAS unless $\mathsf{P} = \mathsf{NP}$)**, resolving the exact bounded-cycle-length complexity gap left open between $\mathrm{SCSS}_3 \in \mathsf{P}$ and $\mathrm{SCSS}_5$ NP-hard in Khuller, Raghavachari, and Young (*SICOMP* 1995, §7; *DAM* 1996) and still noted as open in Berman, DasGupta, and Karpinski (*WADS* 2009 / `arXiv:0809.0188v1`).

Pass-2 independently confirmed that all six Pass-1 defects in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) have been cleanly repaired with zero mathematical regressions, exact arc-for-arc agreement between [PROOF.md](PROOF.md) and [verify.py](verify.py), and reproducible `PYTHONHASHSEED=1, 2, 3` exact-integer verification.

---

## 2. Primary-Source Fidelity & Literature Verification

1. **Problem model (`DAM.tex` L160–212; `journal.tex` L270–410, L970–1007):** Simple unweighted digraphs permitting directed 2-cycles $(u, v), (v, u)$, maximum simple directed cycle length $\le c$, minimizing the arc cardinality $|H|$ of a strongly connected spanning subgraph $(V, H)$. Membership in $\mathsf{NP}$ via two BFSs is exact.
2. **Verbatim statement (`arXiv:cs/0205040v1`, `journal.tex` L971–1007, L1059–1070, L1242–1244):** [TARGET.md](TARGET.md) (L16–18) and [PROOF.md](PROOF.md) (L3, L18, L199) now faithfully quote `journal.tex` verbatim (noting `[sic]` on the source's `SCCS_4`/`SCCS_5` spellings) and accurately cite Theorem 7.1 ($\mathrm{SCSS}_3 \in \mathsf{P}$), Theorem 7.2 ($\mathrm{SCSS}_5$ NP-hard), and Theorem 7.3 ($\mathrm{SCSS}_{17}$ MAX SNP-hard via Vertex Cover of maximum degree 7), matching `DAM.tex` L210–212.
3. **Related work & novelty (`arXiv:0809.0188v1`, `arXiv:1502.03241`):**
   - P. Berman, B. DasGupta, and M. Karpinski (*WADS* 2009, LNCS 5664, pp. 74–85, *"Approximating Transitive Reductions for Directed Networks"*, `doi:10.1007/978-3-642-03367-4_7`; preprint *"Approximating Transitivity in Directed Networks"*, `arXiv:0809.0188v1`, `digraphx.tex` L1947–1951, L2764) prove `MAX-SNP`-hardness for $\mathrm{SCSS}_5$ and explicitly state *"This leaves open only the case of $\gamma = 4$"*.
   - J. Bang-Jensen and T. M. Larsen (*J. Graph Theory* **82**(2):194–206, 2016, *"DAG-Width and Circumference of Digraphs"*, `arXiv:1502.03241`) prove NP-hardness of MSSS for DAG-width $\le 5$ using circumference $\le 5$.
   - Targeted literature checks found no prior resolution of unweighted $\mathrm{SCSS}_4$.
4. **Scope and non-claims:** [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) explicitly disclaim `MAX SNP`-hardness via an L-reduction, subclass tractability results, external peer review, and Lean 4 formalization.

---

## 3. Line-by-Line Mathematical Verification

1. **Lemma 1 (Occurrence-Splitting Ring Reduction, L22–43):** Checked all cases including $k_x = 1$ with $(p_x, q_x) \in \{(1,0), (0,1), (1,1)\}$, pairwise distinct variables in all ring and replaced clauses, exact ring semantics ($1 - u_{x,0} \le v_{x,0} \le \cdots \le 1 - u_{x,0}$), size bounds $N = \sum_x 2 k_x \le 6 m_0$ and $M = m_0 + N \le 7 m_0$, connectivity preservation via ring contraction, and gap preservation $u(\Phi) \le u'_{\mathrm{orig}} + B r \le B u'$ using pairwise disjointness of rings. Also verified $\Phi_{\mathrm{conn}}$ ($1 \le r \le m_0$, $B' = \max(B + 1, 3)$, $u(\Phi_{\mathrm{conn}}) = u(\Phi)$, connected $B(\Phi_{\mathrm{conn}})$).
2. **Lemma 2 (Simple Digraph, Cycle Bound $\le 4$, SC, Undirected 2-Connectivity, L59–107):**
   - Verified simplicity (zero self-loops, zero parallel arcs) and size bounds $|V| = 1 + 9N + M$, $|E| \le 21N + M$.
   - Re-derived every simple directed cycle case: through $0$ ($p = 1_i \implies |C| = 3$; $p = 7_i \implies |C| = 4$; $p = 2_i$ trapped by $\delta^+(K_{2,i}) = \{(2_i, 1_i)\} \implies |C| = 4$); avoiding $0, 1_i$ (nontrivial SCCs $\{3_i, 4_i\}$ size 2 and $K_{2,i}$ size 4); through $1_i$ avoiding $0$ (1 cycle of length 2 and 6 cycles of length 4). Total on $H_0 + 3$ clauses: 14 cycles with histogram `{2: 4, 3: 1, 4: 9}`.
   - Checked all 9 single-vertex deletions of $H_i - 0$ (all 13 undirected edges verified) and all global single-vertex deletions ($0$, $c_j$, $w \in V(H_i - 0)$, including $w = 1_i$ reaching $0$ via positive port $7_i \leftarrow c_{j_0} \leftarrow 0$ since every variable of $\Phi'$ has $\ge 1$ positive occurrence).
3. **Gadget $H_0$, Lemma 3, and §3.4 Witnesses (L47–58, L109–158):**
   - Verified all 5 size-1 cuts forcing $\mathrm{NEC}_i = \{(1,0),(2,1),(7,1),(1,8),(9,2)\}$.
   - Verified both block deficits $D_1 = e_1 + x_{83} + x_{37} - 3 \ge 0$ and $D_2 = e_2 + x_{15} + x_{59} - 3 \ge 0$ (explicitly checking every arc incident to $\{5, 6\}$ in $B_2$).
   - Verified exact 18-arc partition and identity $|E_i(H)| = 11 + D_1 + D_2 + x_{89} + b_0 + b_1 + b_2$, cuts `(C1)–(C5)`, the 3-line implication $D_1 = D_2 = x_{89} = 0 \implies b_0 = b_2 = 1$, and `NOR` rigidity.
   - Verified consistent `(b_0, b_1, b_2)` (`[7, 1, 2]`) port order across all prose, jump-system violation at $(101, 010, i = 1)$, and all 7 explicit witness arc sets (matching [verify.py](verify.py) arc-for-arc).
4. **Lemma 4 (Two-Sided Gap Bound, L160–167):**
   - Lower bound $|H| \ge M + 13N + \lceil u(\Phi')/2 \rceil$ holds cleanly (including for variables with 1 positive occurrence where $b_{i,2} = 0$).
   - Upper bound $|H| \le M + 13N + u(\Phi')$ now handles both cases cleanly: because every variable $x_i$ of a `(<=2, 1)-SAT` formula has either 1 or 2 positive occurrences and exactly 1 negative occurrence, and ALL `TRUE` literal cross-arcs are initially included, a variable with $\tau(x_i) = 1$ always has at least its first positive port $7_i$ initially active (`100` or `101`, never empty) and any extra arc from a falsified clause must enter its unique negative port $1_i$ (yielding `110` or `111`); symmetrically, a variable with $\tau(x_i) = 0$ always has $1_i$ initially active (`010`) and any extra arc(s) enter positive port(s) $7_i$ and/or $2_i$ (yielding `011`, `110`, or `111`). In all cases completing $E_i(H)$ via §3.4 costs 14 arcs (excess $+1$ per affected variable, at most $+u(\Phi')$ total).
5. **Theorems 1 and 2 (L168–180):**
   - Preprocessing outputs valid undirected 2-connected $\mathrm{SCSS}_4$ instances on trivial inputs: $G_{\Phi_{\mathrm{mini}}}$ ($K = 58$) for an empty clause, and a directed 3-cycle ($K = 3$, underlying $K_3$, max cycle length $3 \le 4$) for $m_0 = 0$.
   - Theorem 2 explicitly decides $m_0 = 0$ / empty clause in polynomial time before invoking the approximation algorithm, records strict $m_0' \le 3 m_0 - 1 < 3 m_0$ (for all $m_0 \ge 1$, both $r = 1$ and $2 \le r \le m_0$), uses $M + 13 N \le 85 m_0'$ and $6 \cdot 85 = 510$, and cleanly separates YES-instances ($\le (1 + \delta)(M + 13N)$) from NO-instances (strictly $> (1 + \delta)(M + 13N)$) at $\delta := \varepsilon / (510 B')$.

---

## 4. Computational Verification Audit

Audited all 949 lines of [verify.py](verify.py): pure integer arithmetic (`+`, `-`, `*` only; AST-audited imports strictly `['ast', 'signal', 'sys']`, zero floats/complex/division/modulo/pow/bitwise/dynamic calls), `signal.alarm(30)`, zero mocks or tautologies. Executed `.venv/bin/python -u -B -W error targets/khuller-cs0205011-scss4/verify.py` across `PYTHONHASHSEED=1, 2, 3`; all three runs exited `0` with zero warnings, zero `__pycache__`, and identical stdout:

```text
AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=8300
GADGET_CYCLES_OK total=14 lens={2:4,3:1,4:9} cross_pairs=9/9 H0m0_u2=True full_u2=True nec_5/5=True shortcut_5cyc=True
PROFILE_AND_LEMMA3_OK subsets=65536 sc_checked=2885 smin=[(0,0,1),(0,1,0),(1,0,0),(1,0,1)] jump=False submod_pols=[] witnesses_7/7=OK
LEMMA1_EDGE_CASES_OK cases=8
MINI_21_OK UNSAT(n=43,m=90,opt_prof=59>58,checked=306) SAT(n=42,m=87,opt_prof=57==57,checked=16)
END_TO_END_15_OK total=15 SAT=11 UNSAT=4 all_SC=True all_u2=True all_mcl_le4=True
GAP_CONST_CHECK 6*(7+13*6)=510 OK
ALL_KHULLER_SCSS4_CHECKS_PASSED
```

An independent check (`PYTHONHASHSEED=1`, `-u -B -W error`, `RC=0`) parsed $E_0$ and all 7 witness rows directly from [PROOF.md](PROOF.md) confirming arc-for-arc equality with [verify.py](verify.py) and confirmed that a directed 3-cycle is undirected 2-connected:

```text
ARC_FOR_ARC_MATCH=PASS E0=18/18 witnesses=7/7
YES_INSTANCE_CHECK 2cycle_u2=False 3cycle_u2=True
INDEP_KHULLER_AUDIT_COMPLETE
```

---

## 5. Pass-2 Repair Verification (`PASS`)

All six Pass-1 blocking defects were verified directly as fixed with zero regressions:

1. **Lemma 4 upper-bound proof ([PROOF.md](PROOF.md) L166):** Fixed to handle both $\tau(x_i) = 0$ and $\tau(x_i) = 1$ (with guaranteed active positive port(s) `100`/`101` under `(<=2, 1)-SAT`, transitioning to `110`/`111` at cost 14).
2. **Primary-source quote & `SCSS_17` ([TARGET.md](TARGET.md) L2, L14–18; [PROOF.md](PROOF.md) L3, L18, L199):** Verbatim `arXiv:cs/0205040v1` (`journal.tex` L971–1007) quote restored; Theorems 7.1–7.3 and `c = 17` accurately stated; zero remaining `SCSS_7` references.
3. **Berman–DasGupta–Karpinski (2009) & Bang-Jensen–Larsen (2016) ([PROOF.md](PROOF.md) L200–201):** Exact verified titles, venues, DOIs, and arXiv IDs restored.
4. **Undirected 2-connected `m_0 = 0` YES-instance ([PROOF.md](PROOF.md) L168):** Replaced with a directed 3-cycle ($K = 3$, underlying $K_3$).
5. **Theorem 2 strict gap & trivial cases ([PROOF.md](PROOF.md) L175–180):** Strict $m_0' \le 3 m_0 - 1 < 3 m_0$ gives strict $\mathrm{OPT}(G_{\Phi'}) > (1 + \delta)(M + 13N)$ at $\delta = \varepsilon / (510 B')$, with direct polynomial-time handling of $m_0 = 0$ and empty clauses.
6. **Target metadata & hygiene ([TARGET.md](TARGET.md) L26–27):** Stale pending verifier note removed; [TARGET.md](TARGET.md) (34 lines, balanced inline math, zero broken links) and [PROOF.md](PROOF.md) (206 lines, 24 display-math and 1,294 inline-math delimiters, zero broken links, zero local-file URIs or non-canonical arXiv export URLs) pass all hygiene checks cleanly.
