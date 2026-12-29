# Independent Pro Audit Report (R1, Blind) — `herscovici-0905.3949-gnd-counterexample`

- **Auditor:** `audit-1` (Gemini Pro Next / `auto`, independent blind R1 audit; `notes/` not read)
- **Date (UTC):** `2026-12-29`
- **Primary source:** David S. Herscovici, Benjamin D. Hester, and Glenn H. Hurlbert, *t-Pebbling and Extensions*, `arXiv:0905.3949v2` [math.CO] (`tools/.arxiv_cache/eprint/0905.3949v2.src`, gzipped LaTeX source `paper.tex`, 1,867 lines; `v1` `2009-05-25`, `v2` `2011-03-22`; published in *Graphs and Combinatorics* **29**(4):955–975, 2013, `doi:10.1007/s00373-012-1152-4`)
- **Target statement (`paper.tex:1228–1232`, Section 2.5 `\subsection{Graphs of Larger Diameter}`, Conjecture 2.21, `\label{pi(G) <= pi(Gnd)}`):**
  ```latex
  \begin{conjecture}
  \label{pi(G) <= pi(Gnd)}
  Let $G$ be any $n$-vertex graph with diameter $d$.  Then $\pi(G) \leq
  \pi(G_{n,d})$.
  \end{conjecture}
  ```
- **Audited file SHA-256 digests:**
  - `TARGET.md`: `0a759b191d02a3a0f94b09161066cb6021bfdbf889425abbf5638c06a43ff4f4`
  - `COUNTEREXAMPLE.md`: `51a90f463aeec7f68fe900728a14e112ad3a90d8138a93e6826b50e3e1e8d539`
  - `verify.py`: `d78e3ad5569a3be9a66300bcc2a143afc2066756f018d92cb08b933efbbf3d73`
  - `tools/.arxiv_cache/eprint/0905.3949v2.src`: `93685285b9db0957c7274153107799ed1c6831342797c8441e100908755df3b3`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited` *(explicit counterexample family $C_{2d+1}$ for all $d \ge 5$, starting at $C_{11}$ with $43 > 42$ and $C_{13}$ with $85 > 78$; exact pebbling bounds proved analytically and cross-checked by exact integer computation in `verify.py`)*
- **Verification command:** `.venv/bin/python -B -W error -u targets/herscovici-0905.3949-gnd-counterexample/verify.py` (exit `0`, `ALL SUITES PASS`, stdlib-only zero-float AST)
- **Blocking defects:** `0`
- **Non-blocking nits:** `2` (`N1–N2`, zero impact on soundness or statement fidelity)

---

## 1. Primary Source & Statement Fidelity Check

Inspected `paper.tex` directly from `tools/.arxiv_cache/eprint/0905.3949v2.src`:

1. **Verbatim definitions & conjecture (`paper.tex:118–161, 293–301, 1135–1232`):**
   - Pebbling distribution, pebbling move, solvability, and $\pi(G) = \pi_1(G)$ (`L118–161`) match `TARGET.md:20–24` verbatim.
   - Construction of $G_{n, 2k}$ (`L1149–1154`) and $G_{n, 2k+1}$ (`L1156–1162`) matches `TARGET.md:36–39` and `verify.py:build_Gnd` verbatim:
     - For $n = 4m+1, d = 2m$ ($m \ge 1$): $\lfloor (4m+1-1)/m \rfloor = 4$ disjoint length-$m$ legs from center $v$, remainder $0$; order $4m+1$, diameter $2m$.
     - For $n = 4m+3, d = 2m+1$ ($m \ge 1$): clique $K_q$ with $q = \lfloor (4m+3)/(m+1) \rfloor = 3$, one length-$m$ leg per hub plus one remainder leg of length $(4m+3) - 3(m+1) = m$ at hub $h_0$; order $4m+3$, diameter $2m+1$.
   - Target `Conjecture \ref{pi(G) <= pi(Gnd)}` (`L1228–1232`, numbered **Conjecture 2.21** in Section 2.5 via `\newtheorem{conjecture}[theorem]{Conjecture}`) matches `TARGET.md:45–50` and `COUNTEREXAMPLE.md:3` verbatim.
   - Confirmed that Conjecture 2.21 carries **no** `"for all n > N"` restriction (unlike Conjecture 2.19 at `L1135–1140`) and immediately follows Proposition 2.20 (`\label{lb for pi(G)}`, `L1167–1174`), which is stated `"for all n and d"`.
   - Note also that the paper's own lower-bound proof for odd $d$ (`L1203`) omits the remainder leg $L_{0,b}$ (giving $2^{2m+1} + 2^{m+1} - 1$), whereas `COUNTEREXAMPLE.md` proves the true exact value $\pi(G_{4m+3, 2m+1}) = 2^{2m+1} + 3 \cdot 2^m - 2$ (both upper and lower bounds) so the comparison $\pi(C_{4m+3}) > \pi(G_{4m+3, 2m+1})$ is against the exact pebbling number of $G_{4m+3, 2m+1}$.

---

## 2. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

1. **Lemma 1 ($\pi(C_{2d+1}) \ge 2\lfloor 2^{d+1}/3 \rfloor + 1 = \frac{2^{d+2}-(-1)^d}{3}$, `COUNTEREXAMPLE.md:14–49`):**
   - Checked $2 a_d + 1 = \frac{2^{d+2}-(-1)^d}{3}$ and $3 a_d \le 2^{d+1} - 1$ for both even and odd $d \ge 1$.
   - Verified that truncating immediately before the first move entering root $0$ keeps all moves inside $C_{2d+1} \setminus \{0\}$ (the path $1 - 2 - \dots - 2d$) and leaves $D^*(1) \ge 2$ or $D^*(2d) \ge 2$.
   - Checked all 6 directed edge types for $(\Phi_1, \Phi_2) = (2W_L + W_R, W_L + 2W_R)$: every move gives $\Delta \Phi_1 \le 0$ and $\Delta \Phi_2 \le 0$. Since $\Phi_1(D_0) = \Phi_2(D_0) = 3a_d \le 2^{d+1}-1$, while $D^*(1) \ge 2 \implies \Phi_1(D^*) \ge 2^{d+1}$ and $D^*(2d) \ge 2 \implies \Phi_2(D^*) \ge 2^{d+1}$, $D_0$ is unsolvable. **Completely self-contained and airtight.**

2. **Lemmas 2 & 3 (Single-leg and path-prefix delivery, `COUNTEREXAMPLE.md:53–68`):**
   - Lemma 2: $\sum_{i=1}^\ell i D(u_i)$ strictly decreases on every inward move; $W_P = \sum_{i=1}^\ell 2^{\ell-i} D(u_i) + 2^\ell d_0$ is invariant, $\ge s$ initially, and at termination $2^\ell d_0 \ge s - (2^\ell - 1) > 2^\ell(\lfloor s/2^\ell \rfloor - 1)$, forcing $d_0 \ge \lfloor s/2^\ell \rfloor$. **Airtight.**
   - Lemma 3: Right-hand inequality follows directly from Lemma 2 (vacuous at $a = m$). Left-hand inequality uses strict decrease of $\sum_{i=0}^{a-1}(a-i)D(u_i)$ and invariance of $W_A = \sum_{i=0}^{a-1} 2^i D(u_i) + 2^a d_a$, giving $M + \sum_{i=1}^{a-1} D(u_i) \le W_A \le 2^a - 1$ when $d_a = 0$. **Airtight.**

3. **Proposition 4 (Exact $\pi(G_{2d+1, d})$, `COUNTEREXAMPLE.md:70–139`):**
   - **Case 1 ($d = 2m \ge 2$, $n = 4m+1$, $\pi = 2^{2m} + 2^{m+1} - 2$):**
     - Lower bound (`L78–90`): Checked every move on $E(D) = W_1 + \sum_{j=2}^4 \lfloor W_j/2^m \rfloor$, including $m = 1$ ($u_{1,0} = v$, weight $2^0 = 1$, $D(v) \ge 2 \implies W_1 \ge 2 = 2^1$) and $v \to u_{j,1}$ ($\Delta W_1 = -2, \Delta \lfloor W_j/2^m \rfloor \le +1 \implies \Delta E \le -1$). **Airtight.**
     - Upper bound (`L92–103`): Checked $a = 0$ ($2^{2m} - 2^m + 1 - 2^m = (2^m - 1)^2 \ge 0$), $a = m$ (RHS $= N - 1 < N$), and $1 \le a \le m-1$ (RHS $\le N - (2^{2m-1} - 2^{m-1} + 2) < N$). **Airtight.**
   - **Case 2 ($d = 2m+1 \ge 3$, $n = 4m+3$, $\pi = 2^{2m+1} + 3 \cdot 2^m - 2$):**
     - Lower bound (`L107–120`): Checked all 7 move families on $E(D) = W_2 + \lfloor F_0/2 \rfloor + \lfloor F_1/2 \rfloor$, including $h_0 \leftrightarrow h_1$ ($\Delta(\lfloor F_0/2 \rfloor + \lfloor F_1/2 \rfloor) \le -1 + 1 = 0$) and initial value $E(D_0) = 0 + \lfloor 1/2 \rfloor + \lfloor (2^{m+1}-1)/2 \rfloor = 2^m - 1 < 2^m$. **Airtight.**
     - Upper bound (`L121–137`): Verified that Subcases 2a ($r \in L_2$, symmetric to $L_1$) and 2b ($r \in L_{0,a}$, symmetric to $L_{0,b}$) exhaust all vertices of $G_{4m+3, 2m+1}$, and both yield $S_{\text{rest}} \le 2^{m+1} M^* + 5 \cdot 2^m - 3$. Checked $a = 0$ ($2^{2m+1} - 2^{m+1} + 1 \ge 2^m$ for all $m \ge 1$), $a = m$ (RHS $= N - 1 < N$), and $1 \le a \le m-1$ (RHS $\le N - (2^{2m} - 2^{m-1} + 2) < N$). **Airtight.**

4. **Theorem 1 (`COUNTEREXAMPLE.md:141–150`):**
   - Checked exact algebraic factorizations:
     - Even $d = 2m \ge 6$: $\frac{2^{2m+2}-1}{3} - (2^{2m} + 2^{m+1} - 2) = \frac{(2^m - 1)(2^m - 5)}{3} > 0$ ($m = 3$: $85 - 78 = 7$).
     - Odd $d = 2m+1 \ge 5$: $\frac{2^{2m+3}+1}{3} - (2^{2m+1} + 3 \cdot 2^m - 2) = \frac{(2^m - 1)(2^{m+1} - 7)}{3} > 0$ ($m = 2$: $43 - 42 = 1$).
   - **Airtight.**

---

## 3. Non-Blocking Nits

- **`N1` (`verify.py:486`):** In the internal self-check `suite_5_ast_audit`, `float` and `complex` were skipped from the `ast.Name` check to avoid matching `suite_5_ast_audit`'s own `isinstance(..., (float, complex))`. Our independent external AST audit verified `0` `float()`/`complex()` calls, `0` float/complex literals, and `0` `ast.Div` nodes anywhere in `verify.py`.
- **`N2` (`TARGET.md:18, 45`, `COUNTEREXAMPLE.md:1–3`):** Cites `Conjecture \ref{pi(G) <= pi(Gnd)}` at `L1228–1232`; in `paper.tex` it specifically renders as **Conjecture 2.21** (Section 2.5).

---

## 4. Verification Execution & Independent Clean-Room Checks

1. **Existing `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/herscovici-0905.3949-gnd-counterexample/verify.py`
   - Exit code: `0`
   - Verbatim stdout:
     ```text
     Suite 1 PASS: C_{2d+1} and G_{2d+1,d} orders and diameters exact for d=2..12
     Suite 2 PASS: Lemma 1 Lyapunov invariant verified on all edges d=2..15 + unrestricted BFS on C_5, C_7
     Suite 3 PASS: unrestricted G_{5,2}/G_{7,3} + constructive moves & algebraic bounds for m=1..50
     Suite 4 PASS: exact pi(C_{2d+1}) > pi(G_{2d+1,d}) verified for all d=5..100 (C_11: 43>42, C_13: 85>78)
     AST_BAD: []
     Suite 5 PASS: AST clean
     ALL SUITES PASS
     ```
   - External AST audit: stdlib-only imports (`__future__`, `ast`, `collections`, `random`, `sys`, `pathlib`), `0` float/complex literals, `0` `ast.Div` nodes, `0` `float()`/`complex()` calls.
2. **Independent clean-room check (auditor scratch):**
   - Independently constructed $G_{4m+1, 2m}$ and $G_{4m+3, 2m+1}$ for $m = 1, \dots, 7$ and verified the floored Lyapunov inequalities $\Delta E \le 0$ on every directed edge under worst-case leg remainders ($0, 2^{m-1}, 2^m - 1$) and hub parities ($0, 1$) — **ALL PASS**.

---

## 5. Completeness (`CHARTER.md`) & Gate 3 Caveats

- **Completeness:** Refutes `Conjecture 2.21` (`\ref{pi(G) <= pi(Gnd)}`) of `arXiv:0905.3949v2` for every diameter $d \ge 5$ (infinite counterexample family $C_{2d+1}$, starting at $C_{11}$ and $C_{13}$, with exponential gap).
- **Caveats for Gate 3 (disjoint watcher, excluding G2 `watch-1`):**
  1. The published 2013 *Graphs and Combinatorics* **29**(4):955–975 VoR (`doi:10.1007/s00373-012-1152-4`) is paywalled; Gate 3 should double-check any public metadata/reviews/citing works to confirm whether Conjecture 2.21 was retained verbatim from `arXiv:0905.3949v2` (and not revised/withdrawn in print or refuted in a citing paper).
  2. As already disclosed in `TARGET.md:65`, Conjecture 2.21 has no `"for all n > N"` quantifier (unlike Conjecture 2.19); this disproof refutes Conjecture 2.21 as literally stated (with $n = 2d+1 \to \infty$), without refuting an asymptotic fixed-$d$, $n > N(d)$ variant.
