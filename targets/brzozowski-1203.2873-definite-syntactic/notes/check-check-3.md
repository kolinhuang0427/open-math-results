# Gate 1 & Gate 2 Independent Check Receipt (`check-3`)

- **Target:** `targets/brzozowski-1203.2873-definite-syntactic/`
- **Verdict:** **PASS**
- **Primary Source:** `tools/.arxiv_cache/eprint/1203.2873/Syn_Definite_revised.tex` (Janusz Brzozowski and David Liu, *"Syntactic Complexity of Finite/Cofinite, Definite, and Reverse Definite Languages"*, `arXiv:1203.2873v2`, *DCFS 2012* / *JALC* 2012) and `tools/.arxiv_cache/eprint/1402.7289/main.tex` (Iván & Nagy-György, *Acta Cybern.* 2016).

---

## 1. Gate 1: Statement Faithfulness & Prior-Art Check

1. **Verbatim Match to `Syn_Definite_revised.tex`:**
   - `TARGET.md` (`L17–23`) and `PROOF.md` (`L9–13`) quote Section 4 `Conjecture` (`L450–451`) and Section 5 (`L470–471`) verbatim:
     $$\sigma(L) \le \lfloor e \cdot (n-1)! \rfloor, \qquad \text{equality} \implies |\Sigma| \ge \lfloor e \cdot (n-1)! \rfloor - \lfloor e \cdot (n-2)! \rfloor \quad (n > 1).$$
   - Definitions of transformation composition (`L210–228`), non-permutational transformations (`L224–225`), definite languages (`L359–363`), and $B_n = \bigcup_{k=1}^n B_{n,k}$ / $C_n$ / $\alpha(C_n)$ / $H_n$ (`L382–415`) match verbatim.
   - `Remark 5.1` (`PROOF.md` `L347–348`) accurately identifies the $n = 2$ boundary nuance in Brzozowski–Liu (`L414–437`, `L443`): $|H_2| = 1$ fails to generate $B_2 = \{c_1, c_2\}$, where the exact minimum alphabet size achieving $\sigma(L) = 2$ is $2 > 0 = \lfloor e \cdot 1! \rfloor - \lfloor e \cdot 0! \rfloor$, so the conjectured inequality $|\Sigma| \ge 0$ holds for $n = 2$ and is sharp for all $n \ge 3$.
   - `Corollary 2` accurately cites Iván & Nagy-György (`1402.7289/main.tex` `L651`, Subsection *"The case of generalized definite languages"* `L476–700`) for exact equality between definite and generalized definite syntactic complexity.
2. **Prior-Art Check (`notes/scout-4-prior-art.md`):**
   - Clean 2012–Nov 2026 audit: `0` prior resolutions of $\sigma(L) \le \lfloor e(n-1)! \rfloor$ or the equality alphabet lower bound for $n \ge 5$.

---

## 2. Line-by-Line Mathematical Audit of `PROOF.md`

- **Lemma 1 (Non-permutational Characterization & $T_L \le NP_Q$):** Verified. Every finite functional graph $x \mapsto xt$ with cycle set $C$ of size $1$ has unique fixed point $r$ and $t^{n-1} = c_r$ by pigeonhole on $Q \setminus \{r\}$ (for $n \ge 2$; $t^0 = \mathrm{id}_Q = c_r$ for $n = 1$). Minimal DFA isomorphism $\Sigma^+ / {\approx_L} \cong T_L$ and non-permutationality of $T_L$ (pumping a cycle of order $d$ past suffix/exception bound $M = \max(\{0\} \cup \{|z| : z \in E \cup F\})$) are airtight.
- **Lemma 2 (Pair-DAG Sink Lemma):** Verified. For $|Q| \ge 2$ and any (possibly empty) subsemigroup $S \subseteq NP_Q$, any directed cycle $P_0 \to \dots \to P_k = P_0$ in $\mathcal{P}(S)$ on $\binom{Q}{2}$ gives $h = f_1 \cdots f_k \in S \subseteq NP_Q$ mapping $P_0$ surjectively (hence bijectively) onto $P_0$, impossible. Thus $\mathcal{P}(S)$ is a finite nonempty DAG and has a sink $\{u, v\}$ with $uf = vf$ for all $f \in S$.
- **Lemma 3 (Global Bipartition & First-Sink Lemma):** Verified. Iterated quotient coarsening $\Pi_0, \dots, \Pi_{n-2}$ ($n \ge 3$) preserves respectfulness of $S$, semigroup homomorphism $\overline{fg}^{(t)} = \bar{f}^{(t)}\bar{g}^{(t)}$, and $(\bar{f}^{(t)})^{n-1} = c_{B_r}$ (hence $\bar{f}^{(t)} \in NP_{\Pi_t}$). Termination at $|\Pi_{n-2}| = 2$ gives $Q = L \sqcup R$ with $\{u_0, v_0\} \subseteq L$, $u_0 f = v_0 f$, and $Qf \subseteq L$ or $Qf \subseteq R$ for every $f \in S$.
- **Lemma 4 (Closed Form, Floor Identity & Bipartition Inequality):** Verified. Both $b_n = \sum_{j=0}^{n-1} (n-1)!/j! = \lfloor e(n-1)! \rfloor$ ($n \ge 2$) via $0 < e m! - b_{m+1} < 1/m \le 1$ and $a^b b_a + b^{a-1} b_b < b_{a+b}$ for all $a, b \ge 2$ (`(2,2)` checked directly, `b=2, a>=3`, `a=b>=3`, and `a>b>=3`) hold strictly with zero gaps.
- **Lemma 5 & Theorem 1 (Exact Bound & $B_Q(\prec)$ Uniqueness):** Verified. Strong induction on $n \ge 1$ decomposes $S = S_L \sqcup S_R$, bounds $|S_L| \le a^b |\rho_L(S_L)| \le a^b b_a$ and (crucially using $u_0 f = v_0 f$ on $L$) $|S_R| \le b^{a-1} |\rho_R(S_R)| \le b^{a-1} b_b$. Empty $S_L$ or $S_R$ is trivial; $b \ge 2$ gives strict inequality $< b_n$ by Lemma 4(3); $b = 1$ gives $|S| \le (n-1)b_{n-1} + 1 = b_n$ with equality forcing $S = B_Q(\prec)$ via Lemma 5(1).
- **Theorem 2, Corollary 1 & Corollary 2:** Verified. Exact $B_n \cdot B_n \subseteq \alpha(C_n) \cup \{c_1\}$, $c_1 \notin \alpha(C_n)$, closure of $B_n \setminus \{c_1\}$, and inductive generation of $\alpha(t_0) = t_0 [2, \dots, n, n]$ from $H_n$ ($n \ge 3$) prove $H_n$ is the unique minimum generating set of $B_n$ of size $b_n - b_{n-1}$. Reachability, minimality, and definiteness (via Lemma 5(3) constancy of $B_n^{n-1}$) of $\mathcal{D}_n$ hold for all $n \ge 3$ (and $\mathcal{D}_2$ for $n = 2$).

---

## 3. Verification Execution Results

1. **Author's `verify.py`** (`.venv/bin/python -u targets/brzozowski-1203.2873-definite-syntactic/verify.py`):
   - **Exit code:** `0`, printed `PASS` (`1.17s` real, `27.54 MB` max RSS).
   - **AST audit:** `floats: []`, `truedivs: []`, `imports: ['import ast', 'import itertools', 'import math', 'from pathlib import Path']` (zero floats, zero divisions, zero `random`).
   - **Suites:** Suites 1–5 `OK` (Lemma 4 `a, b <= 25`; Lemma 1 exhaustive over $T_1..T_4$; exhaustive closed subsemigroups of $NP_2, NP_3$, $U$ branch-and-bound in $NP_4$, timestamped merge trees $n=3..6$; Theorem 2 & minimal definite DFAs $n=2..6$; AST self-audit).

2. **Independent From-Scratch Verifier** (`notes/indep_check_check-3.py`):
   - **AST audit:** `INDEP AST OK, imports: ['from __future__ import annotations', 'import itertools', 'from collections import deque']` (zero floats, zero `/` `ast.Div`, zero `import random`).
   - **Execution:** `/usr/bin/time -l .venv/bin/python -u targets/brzozowski-1203.2873-definite-syntactic/notes/indep_check_check-3.py` -> **Exit code:** `0`, `1.60s` real, `20.23 MB` max RSS (`< 1 GB`).
   - **Checks run:**
     - `Check 1 PASS`: Exact sequence $b_n$, pure-integer Taylor sandwich proving $b_n = \lfloor e(n-1)! \rfloor$ for $n = 2..15$, and Lemma 4(2)–(3) for all $2 \le a, b \le 30$.
     - `Check 2 PASS`: Exhaustive Lemma 1 over all $T_1..T_4$ (`1, 4, 27, 256` maps; $|NP_n| = n^{n-1}$); exhaustive Pair-DAG acyclicity (Lemma 2), quotient bipartition coarsening (Lemma 3), and uniqueness over all `4` subsemigroups of $NP_2$ and all `32` subsemigroups of $NP_3$; independent branch-and-bound over all `24` elements of $NP_4$ with sink $\{2,3\}$ confirming `max = 16` and exact `2` conjugates fixing `{2,3}` (`12` conjugates total in $NP_4$).
     - `Check 3 PASS`: Exact construction of $B_n$, $C_n$, $\alpha(C_n)$, $H_n$ (`n=2..6`), verification of $B_n^{n-1}$ constancy via level sets, $B_n \cdot B_n \subseteq \alpha(C_n) \cup \{c_1\}$, $\langle H_n \rangle = B_n$, and independent Moore partition-refinement minimality + definiteness checks on $\mathcal{D}_n$ ($n=3..6$).
