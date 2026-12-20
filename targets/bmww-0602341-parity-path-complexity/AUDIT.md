# Blind Adversarial Pro Audit — `bmww-0602341-parity-path-complexity`

- **Auditor:** `audit-2` (Gemini Pro Next, blind adversarial audit; read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-1-report.md`, `notes/novelty-gate2-watch-2.md`, and unpacked primary source `tools/.arxiv_cache/eprint/math_0602341.src`)
- **Verdict:** **`PASS`** (zero mathematical, logical, statement-fidelity, or verification defects; 1 minor non-blocking comment note in `verify.py`)
- **Target:** David P. Bunde, Kevin Milans, Douglas B. West, and Hehui Wu, *"Parity Edge-Coloring of Graphs"*, `arXiv:math/0602341v1` (`2006-02-15`, **20.8 yrs**; related *Combinatorica* **28** (2008):625–632, `doi:10.1007/s00493-008-2364-3`), Section 7 (`\section{Open Problems}`, `parity.tex` L1361–1368), **Question 7.8**: *"What is the complexity of testing for a parity path in an edge-coloring?"*

---

## 1. Primary-Source & `CHARTER.md` L15 Verification

Verified verbatim against unpacked `tools/.arxiv_cache/eprint/math_0602341.src` (`parity.tex`):
- **Section & environment numbering:** Confirmed 7th `\section` is `\section{Open Problems}` (L1300) and shared counter `\newtheorem{theorem}{Theorem}[section]` (L22, L27, L30) makes L1365–1368 exact **Question 7.8** (after Conjectures 7.1–7.3 and Questions 7.4–7.7), preceded at L1361–1363 by *"Theorem~\ref{checspec} shows that recognition of specs is in P. However, we do not know whether this holds for parity edge-coloring."*
- **Exact definitions (`parity.tex` L176–198, L681–689):** A *parity walk* uses every color an even number of times; a *path* is an open simple walk (distinct endpoints, hence edge-nonempty); a *parity edge-coloring* has no parity path (and is automatically proper); matching `Theorem \ref{checspec}`, the finite color set is part of the input.
- **Full exact-statement settlement:** Proves `PARITY-PATH` is **NP-complete** and its complement `PARITY-EDGE-COLORING` is **coNP-complete**, even restricted to finite, simple, connected, bipartite graphs of maximum degree $\le 4$ equipped with a **proper** edge-coloring whose color classes have size $\le 3$ (settling Question 7.8 completely whether inputs allow arbitrary or only proper edge-colorings). Also includes a sound linear-time $O(|V|+|E|)$ remark for fixed $k = |C|$ via spanning-tree $\mathbb{F}_2^k$ pigeonhole (`PROOF.md` L14).

---

## 2. Line-by-Line Mathematical Audit

1. **Step 1 (`PROOF.md` L18–26, Membership in NP / coNP):** Simple path vertex sequence $(v_0, \dots, v_\ell)$ with $1 \le \ell \le |V|-1$, pairwise distinct vertices, edges in $E$, and even per-color counts is poly-size and poly-time checkable (including $|V| \le 1$). **Sound.**
2. **Step 2 (`PROOF.md` L29–57, `3-SAT → 1-IN-3-SAT` & Normalization):**
   - Base cases: $m_0 = 0$ outputs $P_5$ colored $(1,2,1,2)$ (simple, connected, bipartite, $\Delta = 2 \le 4$, proper, color-class size $2 \le 3$, parity path); empty clause outputs $K_2$ colored $(1)$ (all structural bounds hold, no parity path).
   - Claim 2.1 (`(\neg \ell_1, a_q, b_q), (b_q, \ell_2, c_q), (c_q, d_q, \neg \ell_3)`): verified all 8 triples and all 7 explicit witnesses (L45–51) by hand and exhaustively, valid even with repeated/opposite literals inside a single `3-SAT` clause because $(a_q, b_q, c_q, d_q)$ are fresh per clause.
   - Preprocessing (L54–56): deleting unused variables and duplicating every clause once ensures $n \ge 1$, $m = 6m_0 \ge 6$, $d_i \ge 2$ for every $i \in [n]$, and $\sum_{i=1}^n d_i = 3m$. **Sound.**
3. **Steps 3–4 (`PROOF.md` L60–121, Gadget Graph $(G_\Phi, f_\Phi)$ & Lemma 4.1):**
   - Verified exact vertex/edge/color counts ($|V| = n + 15m + 1$, $|E| = 2n + 17m$, $|C| = n + 7m$, linear time $O(n_0 + m_0)$), simplicity ($d_i \ge 2$ eliminates parallel edges in $V_i$; length-$3$ disjoint branches in $K_k$), connectivity, explicit 2-coloring $\beta$ (bipartiteness, since $T_i, F_i$ both have length $d_i$ and all three branches $B_{k,j}$ have length $3$), max degree $= 4$ (at $u_k, v_k$), and properness + color-class sizes in $\{2, 3\}$ (checked all 4 bridge-edge cases including extreme $n = 1, m = 1$ confirming $a_1 = w_N$ never collides with $h_{N+r}$, and verified pairwise distinctness of all $2 d_i$ colors inside $V_i$ even when $x_i$ repeats inside a single clause, plus disjointness of each $f_{k,j}$ pair inside $K_k$). **Sound.**
4. **Step 5 (`PROOF.md` L124–179, Lemma 5.1 & Proposition 5.2):**
   - Verified `idx` partition $\{0, \dots, 2N\}$ has unique cut-edges $h_1, \dots, h_{2N}$ (all other edges satisfy $\Delta\mathrm{idx} = 0$), so $h_j \in E(P) \iff j_{\min} < j \le j_{\max}$, crossed at most once by any simple path $P$.
   - Case 1 ($j_{\min} = j_{\max}$): singletons excluded; every $V_i$ is rainbow (all $2 d_i$ edges have distinct colors); in $K_k$, deleting the unique edges colored $t_{k,1}, t_{k,2}, t_{k,3}$ leaves exactly two disjoint 3-edge rainbow paths $p_{k,1}\!-\!q_{k,1}\!-\!v_k\!-\!q_{k,3}$ and $q_{k,2}\!-\!p_{k,2}\!-\!u_k\!-\!p_{k,3}$ (all 8 vertices accounted for, colors $\{f_{k,1}, f_{k,2}, f_{k,3}\}$ once each), so no local parity path exists.
   - Case 2 ($j_{\min} < j_{\max}$): cut-edge color-pair equivalence $(\star)$ bootstraps cleanly for all $N \ge 2$: some $r \in [N]$ gives $j_{\min} < r \le N < N+r \le j_{\max} \implies h_N \in E(P) \implies h_{2N} \in E(P) \implies j_{\max} = 2N \implies h_{N+1} \in E(P)$ (as $N+1 \le 2N$) $\implies h_1 \in E(P) \implies j_{\min} = 0$. Degree-$1$ endpoints $w_0, t$ force $P$ (up to reversal) to traverse $h_1, \dots, h_{2N}$ in order, picking $T_i$ or $F_i$ in each $V_i$ and $B_{k,j_k}$ in each $K_k$.
   - Proposition 5.2: exact color counts $\mathrm{count}_P(\alpha_r) = 2$, $\mathrm{count}_P(t_{k,j}) = \sigma_{k,j} + y_{k,j}$, $\mathrm{count}_P(f_{k,j}) = 2 - \sigma_{k,j} - y_{k,j}$ are simultaneously even iff $y_{k,j} = \sigma_{k,j}$ for all $k, j$, yielding $\sum_{j=1}^3 \sigma_{k,j} = 1$ for every $k \in [m]$ and establishing exact equivalence (indeed an exact bijection between `1-IN-3-SAT` solutions and undirected parity paths). **Sound.**

---

## 3. Computational Verification & Independent Blind Audit

1. **Author `verify.py` (`660` lines):**
   - External AST check: `IMPORTS=[]` (zero imports), `AST_BAD=[]` (`0` floats, `0` `ast.Div`, `0` `ast.Pow`).
   - Executed `.venv/bin/python -B -W error -u targets/bmww-0602341-parity-path-complexity/verify.py`: exit `0`, `ALL CHECKS PASSED` (`8/8` Claim 2.1, `10/10` full all-simple-paths DFS, `6/6` 3-SAT pipeline up to `|V|=756, |E|=886`).
2. **Independent clean-room blind script (`scratch/audit_bmww0602.py`, does NOT import `verify.py`, zero floats/`Div`/`Pow`, exit `0`):**
   - **[A1]** Exhaustive `8 × 16` Claim 2.1 truth table + all 7 explicit witnesses: `PASS`.
   - **[A2]** ALL `8/8` extreme minimal `(n=1, m=1, d_1=3, N=2)` instances (`|V|=17, |E|=19, |C|=8`, not tested in `verify.py`): structural invariants + **exact count bijection** `num_directed_parity_paths == 2 * num_1in3_solutions` via full all-simple-paths DFS (continuing search past parity paths to exclude extensions): `PASS`.
   - **[A3]** `11/11` diverse `(n, m)` instances (incl. repeated variables, multi-solution instances, and disconnected incidence graphs): exact count bijection and `{s, t}`-endpoint forcing: `PASS`.
   - **[A4]** `5/5` tricky `3-SAT` edge cases (unused variables, tautology `(x_1, ~x_1, x_1)`, mixed 1/2/3-literal clauses, empty formula, empty clause): `PASS`.
   - **[A5]** Fixed-$k$ spanning-tree pigeonhole remark (`k = 1, 2, 3`): `PASS`.

---

## 4. Minor Non-Blocking Note

- `verify.py` L540–541 comment mentions *"exhaustive (z, branch) enumeration"* for the `3-SAT` pipeline loop, whereas that loop runs `solve_1in3` + explicit witness verification (while the separate `suite_full_dfs` loop runs full exhaustive all-simple-paths DFS; already noted by `check-1`).
