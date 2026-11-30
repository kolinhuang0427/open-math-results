# Independent Adversarial Gate 3 Audit — `brzozowski-1203.2873-definite-syntactic`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/brzozowski-1203.2873-definite-syntactic/`
- **Primary Sources Checked:**
  - Janusz Brzozowski and David Liu, *"Syntactic Complexity of Finite/Cofinite, Definite, and Reverse Definite Languages"*, `arXiv:1203.2873v2`, `tools/.arxiv_cache/eprint/1203.2873/Syn_Definite_revised.tex` (§1–5 `L1–520`, specifically §2 definitions `L210–248`, §4 `B_{n,k}/B_n/C_n/\alpha/H_n` `L358–448`, `Conjecture` `L450–451`, §5 `L470–472`).
  - Szabolcs Iván and Judit Nagy-György, *"On Nonpermutational Transformation Semigroups with an Application to Syntactic Complexity"*, `arXiv:1402.7289` / *Acta Cybernetica* **22**(3):687–701 (2016), `tools/.arxiv_cache/eprint/1402.7289/main.tex` (`L580–730`, specifically `Theorem` at `L650–652`: exact equality of definite and generalized definite syntactic complexity).
- **Verdict:** **PASS** (zero mathematical, logical, or verification defects; clean, elementary, self-contained all-$n$ proof settling both parts of Brzozowski–Liu's Conjecture affirmatively for all $n > 1$, with strict $S_n$-conjugacy uniqueness of $B_n$ and exact minimum generating set $H_n$).

---

## 1. Primary-Source & Novelty Fidelity (PASS)

1. **Exact Problem Statement:** `TARGET.md` and `PROOF.md` (`L9–13`) reproduce `Syn_Definite_revised.tex` §4 `Conjecture` (`L450–451`) verbatim:
   > Let $L$ be a definite language with state complexity $n > 1$. Then $\sigma(L) \le \lfloor e \cdot (n - 1)! \rfloor$, and if equality holds then $|\Sigma| \ge \lfloor e \cdot (n - 1)! \rfloor - \lfloor e \cdot (n - 2)! \rfloor$.
   Left-to-right composition ($x(t_1 t_2) = (x t_1) t_2$), non-permutationality, minimal DFA, Myhill syntactic congruence on $\Sigma^+$, $B_{n,k}$, $B_n$, $C_n$, $\alpha$, and $H_n$ all match `Syn_Definite_revised.tex` verbatim.
2. **Prior-Art Audit:** Reviewed `notes/scout-4-prior-art.md` and `notes/novelty-gate2-watch-6.md` (clean 2012–Nov 2026 citation sweep confirming no prior proof or counterexample for $n \ge 5$).
3. **Minor Non-Blocking Bibliographic Polish (`PROOF.md` `L6`):** As noted in `notes/novelty-gate2-watch-6.md`, `PROOF.md` `L6` writes `"conference version in DCFS 2012, LNCS 7386, pp. 101–113"`, whereas `1203.2873` merged with Brzozowski–Li (*DCFS 2012*, LNCS 7386:117–129) into Brzozowski–Li–Liu, *J. Autom. Lang. Comb.* **17**(2–4):83–105 (2012). Purely cosmetic.

---

## 2. Adversarial Line-by-Line Mathematical Audit of `PROOF.md` (`L1–361`) (PASS)

1. **Lemma 1 (Characterization of $NP_Q$ & $T_L \le NP_Q$, `L59–82`):**
   - Part (1): $(\Leftarrow)$ immediate since any bijection on $X$ ($|X| \ge 2$) preserves $|X|$ under all powers. $(\Rightarrow)$ functional graph on finite $Q$ has nonempty cycle union $C$ bijectively mapped by $t$; $|C| = 1$ gives unique fixed point $r$; for $n \ge 2$, pigeonhole on $x, xt, \dots, xt^{n-1} \in Q \setminus \{r\}$ (if $xt^{n-1} \neq r$) gives $0 \le i < j \le n - 1$ with $xt^i = xt^j$, so $X := \{xt^i, \dots, xt^{j-1}\}$ satisfies $X t = X$ (hence $X \subseteq C$ disjoint from $\{r\}$), contradiction. Works for $n = 1$ via $t^0 = \mathrm{id}_Q = c_r$. Sound.
   - Part (2): Minimal DFA reachability + distinguishability gives $\Sigma^+ / {\approx_L} \xrightarrow{\sim} T_L$. Non-permutationality of $T_L$ for $L = E \cup \Sigma^* F$: pumping a cycle of order $d$ via $s = w^{rd} v$ with $rd|w| > M = \max(\{0\} \cup \{|z| : z \in E \cup F\})$ forces $u_1 s \in L \iff u_2 s \in L$ (both escape $E$ and share all suffixes of length $\le M$), contradicting $\delta(p, v) \in F_{\mathcal{D}} \not\iff \delta(q, v) \in F_{\mathcal{D}}$. Sound.
2. **Lemma 2 (Pair-DAG Sink Lemma, `L86–99`):**
   - For $|Q| \ge 2$ and any (possibly empty) subsemigroup $S \subseteq NP_Q$, directed graph $\mathcal{P}(S)$ on $\binom{Q}{2}$ with edges $P \to Pf$ whenever $|Pf| = 2$ (including self-loops) is acyclic: any cycle $P_0 \to \dots \to P_k = P_0$ ($k \ge 1$) yields $h = f_1 \cdots f_k \in S \subseteq NP_Q$ with $P_0 h = P_0$ (using left-to-right composition $P_0(f_1 f_2) = (P_0 f_1) f_2$), so $h|_{P_0}$ is a bijection on a 2-element set, contradiction. Finite nonempty DAG $\implies$ sink $\{u, v\}$ with $uf = vf$ for all $f \in S$. Sound.
3. **Lemma 3 (Global Bipartition & First-Sink Lemma, `L103–127`):**
   - For $n \ge 3$, recursive partition coarsening $\Pi_0, \dots, \Pi_{n-2}$ ($|\Pi_t| = n - t$): verified quotient map $\bar{f}^{(t)}$ is well-defined and a semigroup homomorphism, and $(\bar{f}^{(t)})^{n-1} = \overline{f^{n-1}}^{(t)} = c_{B_r}$ forces $\bar{f}^{(t)} \in NP_{\Pi_t}$. Merging the sink pair $(U_t, V_t)$ from Lemma 2 preserves respectfulness by all $f \in S$. At $t = 0$, $U_0 = \{u_0\}, V_0 = \{v_0\}$ gives $u_0 f = v_0 f$ for all $f \in S$; at $t = n - 2$ (works cleanly even at $n = 3$), labeling the block containing $\{u_0, v_0\}$ as $L$ gives $|L| \ge 2$, $|R| \ge 1$, and $S^{(n-2)} \subseteq NP_{\{L, R\}} = \{c_L, c_R\}$ gives $Qf \subseteq L$ or $Qf \subseteq R$ for every $f \in S$. Sound.
4. **Lemma 4 (Closed Form, Floor Identity, & Bipartition Inequality, `L131–178`):**
   - Part (1): $b_n = \sum_{j=0}^{n-1} (n-1)!/j!$, and for $n \ge 2$ ($m = n - 1 \ge 1$), $0 < e \cdot m! - b_{m+1} < \sum_{r \ge 1} (m+1)^{-r} = 1/m \le 1$, so $b_n = \lfloor e(n-1)! \rfloor$.
   - Part (2): Exact $b_{a+2} = a(a+1)b_a + a + 2$ and strict $b_{a+b} > a(a+1)\cdots(a+b-1)b_a$ for all $a, b \ge 1$.
   - Part (3): Verified $a^b b_a + b^{a-1} b_b < b_{a+b}$ for ALL $a, b \ge 2$:
     - $(a, b) = (2, 2)$: $4\cdot 2 + 2\cdot 2 = 12 < 16 = b_4$ (crucially using the first-sink saving $b^{a-1} = 2$ rather than $b^a = 4$!).
     - $a, b \ge 2$, $a + b \ge 5$: $b^{a-1} < b^a$, so symmetric $a^b b_a + b^a b_b < b_{a+b}$ suffices; WLOG $a \ge b \ge 2, a \ge 3$.
     - Case 1 ($b = 2, a \ge 3$): reduces to $2^{a+1} < a b_a + a + 2$; checked $a = 3$ ($16 < 20$), $a = 4$ ($32 < 64$), and induction $2^{a+2} < 2ab_a < (a+1)(ab_a+1) = (a+1)b_{a+1}$.
     - Case 2 ($a = b \ge 3$): $\prod_{j=1}^{a-1}(1 + j/a) > 1 + (a-1)/2 = (a+1)/2 \ge 2$ (strict since $a - 1 \ge 2$), giving $b_{2a} > 2a^a b_a$.
     - Case 3 ($a > b \ge 3$): $a(a+1)\cdots(a+b-1) - a^b > \frac{b(b-1)}{2} a^{b-1}$ (strict since $b \ge 3$ gives positive lower terms) and $b_a > b^{a-b} b_b$ by Part (2); multiplying with $a^{b-1} > b^{b-1}$ and $(b-1)/2 \ge 1$ gives $b_{a+b} - a^b b_a > \frac{b-1}{2} b^a b_b \ge b^a b_b$. Sound.
5. **Lemma 5 & Theorem 1 (Exact Upper Bound & $B_Q(\prec)$ Uniqueness, `L184–256`):**
   - Lemma 5: Recursive decomposition $B_Q(\prec) = \{c_{v_1}\} \sqcup \{t : v_1 t \in L,\; t|_L \in B_L(\prec|_L)\}$, closure, $|B_Q(\prec)| = b_n$, $B_Q(\prec) \subseteq NP_Q$, and constancy of all $(n-1)$-fold products $B_Q(\prec)^{n-1}$ all checked cleanly across $n = 1, 2$ and $n \ge 3$.
   - Theorem 1: Base cases $n = 1, 2$ exact. For $n \ge 3$, Lemma 3 partitions $S = S_L \sqcup S_R$ ($a = |L| \ge 2, b = |R| \ge 1$). Empty $S_L$ or $S_R$ handled cleanly; restriction maps $\rho_L : S_L \to NP_L$ and $\rho_R : S_R \to NP_R$ are homomorphisms; $|S_L| \le a^b |\rho_L(S_L)| \le a^b b_a$ and (using $u_0 f = v_0 f$ on $L$) $|S_R| \le b^{a-1}|\rho_R(S_R)| \le b^{a-1} b_b$. For $b \ge 2$, Lemma 4(3) forces $|S| < b_n$ strictly. For $b = 1$, $|S| \le (n-1)|\rho_L(S_L)| + 1 \le b_n$, with equality forcing $S_R = \{c_{v_1}\}$, $\rho_L(S_L) = B_L(\prec|_L)$ by IH, and full product $S_L = \{f : v_1 f \in L,\; f|_L \in B_L(\prec|_L)\}$, hence $S = B_Q(\prec)$ by Lemma 5(1). Sound.
6. **Theorem 2, Corollary 1, Remark 5.1, & Corollary 2 (`L262–351`):**
   - Theorem 2 cleanly separates $n = 2$ ($B_2 = \{c_1, c_2\}$, unique minimum generating set $B_2$ of size $2$) from $n \ge 3$ ($|C_n| = |\alpha(C_n)| = b_{n-1}$, $|H_n| = b_n - b_{n-1}$).
   - Notably, `PROOF.md` (`L288–307`) rigorously fixes the subtle gap in Brzozowski–Liu's own proof (`Syn_Definite_revised.tex` `L424–430`, where $c_1 \cdot c_1 = c_1 \in H_n$ is idempotent) by proving $B_n \cdot B_n \subseteq \alpha(C_n) \cup \{c_1\}$, $c_1 \notin \alpha(C_n)$, AND closure of $B_n \setminus \{c_1\}$, proving $H_n \subseteq G$ for every generating set $G$! Conversely, $s = [2, 3, \dots, n, n] \in H_n$ (using $n \ge 3$) and $t = t_0 s$ with $\Sigma(t_0) = \Sigma(t) - n$ prove $\langle H_n \rangle = B_n$.
   - Corollary 1 settles both inequalities of the Conjecture for all $n > 1$ (explicitly handling $n = 2$ via $2 > 0 = \lfloor e \cdot 1! \rfloor - \lfloor e \cdot 0! \rfloor$ and documenting this in `Remark 5.1`), and verifies reachability, distinguishability, and definiteness (via Lemma 5(3)) of minimal witnesses $\mathcal{D}_n$.
   - Corollary 2 accurately combines Corollary 1 with Iván & Nagy-György (`1402.7289/main.tex` `L650–652`) for generalized definite languages. Sound.

---

## 3. Direct Execution of Verification Scripts & AST Audits (PASS)

Both verification scripts were executed directly and independently AST-audited:
- `.venv/bin/python -u targets/brzozowski-1203.2873-definite-syntactic/verify.py`:
  - Exit code `0`, output: `Suites 1–5 OK` (`b_n` & Lemma 4 for $a,b \le 25$; Lemma 1 exhaustive over $T_1..T_4$; exhaustive closed subsemigroups of $NP_2, NP_3$, $U$ branch-and-bound in $NP_4$, timestamped merge trees $n = 3..6$; Theorem 2 & minimal definite DFAs $n = 2..6$), final line `PASS`.
  - External AST audit: `lines=869, floats=[], truedivs=[], float_calls=[], rands=[], math_attrs=['factorial'], imports=['ast', 'itertools', 'math', 'pathlib']`.
- `.venv/bin/python -u targets/brzozowski-1203.2873-definite-syntactic/notes/indep_check_check-3.py` (inspected only after blind math audit completed):
  - Exit code `0`, output: `Checks 1–3 PASS`, final line `ALL INDEPENDENT CHECKS PASS`.
  - External AST audit: `lines=517, floats=[], truedivs=[], float_calls=[], rands=[], math_attrs=[], imports=['__future__', 'collections', 'itertools']`.

**Final Verdict:** **PASS**.
