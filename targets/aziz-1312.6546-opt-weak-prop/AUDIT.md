# Independent Blind Pro R1 Audit — `aziz-1312.6546-opt-weak-prop`

- **Auditor:** `@audit-1` (strictly blind Pro R1; `targets/aziz-1312.6546-opt-weak-prop/notes/` and prior author board posts NOT read)
- **Verdict:** **PASS** — **`0` blocking defects**, **`2` harmless minor nits (`N1`–`N2`)**, **`1` minor source-edition residual (`R1`)**.
- **Label:** `written proof, internally audited`
- **Verification command:** `.venv/bin/python -B -W error -u targets/aziz-1312.6546-opt-weak-prop/verify.py`

---

## 1. Audited Artifact & Primary-Source SHA-256 Digests

| File | SHA-256 |
| --- | --- |
| `targets/aziz-1312.6546-opt-weak-prop/TARGET.md` | `9c93e15470c17a6afe1519b1c898ca6b5d77bfba17b77ae8953d6f4b2ceccfef` |
| `targets/aziz-1312.6546-opt-weak-prop/PROOF.md` | `e2281836eb5263f0f7df9dcf55cb67b2a0d5a195ee45648a0efa8a3232665505` |
| `targets/aziz-1312.6546-opt-weak-prop/verify.py` | `fabdd12d2b98fa3ad5a17fe245b667b2d74d15f19f3cf0cc641880956ba6fc50` |
| `tools/.arxiv_cache/eprint/1312.6546.src` (`arXiv:1312.6546v4`, `fair.tex`) | `cbf0cec63f14e144cc573d05573f98689ba733d33143ced5cde1c4722b65ff56` |

---

## 2. Primary-Source Fidelity & Strict `CHARTER.md` L15 Scope Check — **PASS**

Verified verbatim against `fair.tex` unpacked from `tools/.arxiv_cache/eprint/1312.6546.src` (`arXiv:1312.6546v4`, `elsarticle` accepted manuscript dated 16 Jun 2015 for *Artificial Intelligence* **227**:71–92, Oct 2015, `doi:10.1016/j.artint.2015.06.002`):

1. **Model & definitions (`fair.tex` L375–420, L1119–1124, L1703–1710, L1716–1727, L1808–1846):**
   - Complete discrete assignments $p : N \to 2^O$ partitioning $O$ (`fair.tex` L383–387, L412: *"we require that the assignment is complete, that is, each object is allocated"*).
   - Weak orders $\succsim_i : E_i^1, \dots, E_i^{k_i}$ with indifferences allowed (`fair.tex` L376–380).
   - $1/\beta$-weak proportionality: $(1/\beta, \dots, 1/\beta) \nsucc_i^{SD} p(i)$ for all $i \in N$ (`fair.tex` L1703–1705), characterized by (EQ) or (GT) (`fair.tex` `Lemma~\ref{lemma:weaksdprop}` L1119–1124, `Thm~\ref{th:alphaweak-SDprop-inP}` L1716–1727).
   - $\beta^* := \inf\{\beta : \exists\text{ a } 1/\beta\text{-weak proportional assignment}\}$ and optimal weak proportionality value $1/\beta^*$ (`fair.tex` L1706–1710, L1808–1846).
2. **Verbatim open problem (`fair.tex` L1798–1801, L1848):**
   - Theorem (`L1799–1801`): *"If the number of agents is constant, a discrete optimal weak proportional assignment can be computed in polynomial time even if agents are allowed to express indifference between objects."*
   - Open problem (`L1848`): *"It remains open whether the theorem above can be generalized to the case where the number of agents is not constant."*
3. **Strict `CHARTER.md` L15 verdict — PASS:** The theorem in `fair.tex` L1799–1801 explicitly allows indifferences and restricts only $n$ to be constant; L1848 asks whether it generalizes to unbounded $n$. Proving `NP`-hardness of computing a discrete optimal weak proportional assignment (and computing/approximating $\beta^*$ within any factor $< 6/5$, as well as `NP`-completeness of $1/2$-weak proportionality) for unbounded $n$ with indifferences ($k_i \in \{2, 3\}$) is a **complete negative resolution** (assuming $\mathrm{P} \neq \mathrm{NP}$). The distinct fixed-ratio $\beta = n$ open problem (`weak SD proportionality` for unbounded $n$ with indifferences, `fair.tex` L2013) and the strict-preference case are explicitly disclosed as non-claims in both `TARGET.md` and `PROOF.md`.

---

## 3. Line-by-Line Mathematical Verification — **PASS**

1. **§1 Exact Criterion & `NP` Membership (`PROOF.md:L11–26`):**
   - Negation of $(1/\beta, \dots, 1/\beta) \succ_i^{SD} p(i)$ equals `(EQ) ∨ (GT)` verbatim.
   - Odd $|E_i^1| \in \{1, 5\}$ rules out `(EQ)` at $\beta = 2$, forcing `(GT)`: $|p(i) \cap P_i^\ell| \ge \lfloor |P_i^\ell|/2 \rfloor + 1$ for some $\ell \in \{1, \dots, k_i\}$.
   - Exact $O(nm)$-time integer verification establishes `NP` membership for $1/2$-weak proportionality.
2. **§2 Polynomial-Time `3-SAT` Reduction (`PROOF.md:L29–53`):**
   - Verified sizes: $D = \sum_{i=1}^N \max(p_i, q_i, 1) \ge \lceil 3M/2 \rceil \ge 2$ (for all $N, M \ge 1$), $n = 2D + M$, $m = 4D + 2M = 2n \ge 10$.
   - Verified edge cases: repeated literals in a clause (e.g., $(x_1 \vee x_1 \vee x_1)$) map bijectively to distinct $t_{i,s}$ objects; tautological clauses $(x_1 \vee \neg x_1 \vee x_2)$ map to distinct $t_{1,s}, f_{1,s'}$ objects; unused variables ($p_i = q_i = 0$) get $d_i = 1$ cleanly; $d_i = 1$ has $b_{i,0} = b_{i,1}$ with disjoint $E^1 = \{a_{i,1}\}$ and $E^2 = \{t_{i,1}, b_{i,1}\}$ / $\{f_{i,1}, b_{i,1}\}$; all bottom classes are non-empty ($|E^3| = m - 3 \ge 7 > 0$ and $|E^2| = m - 5 \ge 5 > 0$, see minor nit `N2`).
3. **§3 ($\Rightarrow$) Soundness & $\beta^* \le 5/3$ (`PROOF.md:L57–75`):**
   - Partition completeness and disjointness verified across all $s \in \{1, \dots, d_i\}$ (including $d_i = 1$), all clauses $j \in \{1, \dots, M\}$, and all $D - M \ge 1$ leftover literal objects assigned to $c_1$ (which only increases $|p(c_1) \cap E_{c_1}^1| \ge 3$).
   - Every agent satisfies `(GT)` for every $\beta > 5/3$: $1 > 1/\beta$ ($\beta > 1$), $2 > 3/\beta$ ($\beta > 3/2$), $\ge 3 > 5/\beta$ ($\beta > 5/3$). Thus $\beta^* \le 5/3$ and $p$ is $1/2$-weak proportional.
4. **§3 ($\Leftarrow$) Completeness, Claim 1–3, & Infimum Gap $\beta^* \ge 2$ (`PROOF.md:L77–108`):**
   - **Claim 1 ($S = \emptyset$, no agent uses full prefix $O$):** Verified exact arithmetic: $|S| \ge 2 \implies \ge 2(2D + M + 1) = m + 2 > m$; $|S| = 1$ with $w = c_j \implies \ge (2D + M + 1) + 3D + 3(M - 1) = m + (D + 2M - 2) \ge m + 1 > m$; $|S| = 1$ with $w \in \{u_{i,s}, v_{i,s}\} \implies \ge (2D + M + 1) + 1 + 3(D - 1) + 3M = m + (D + 2M - 1) \ge m + 2 > m$. Airtight.
   - **Claim 2 (Consistent cycle propagation):** Verified both Case A ($\exists s: a_{i,s} \in p(u_{i,s}) \implies \{f_{i,r}, b_{i,r-1}\} \subseteq p(v_{i,r})$ for all $r \in \{1, \dots, d_i\}$, including $d_i = 1$) and Case B ($\forall s: a_{i,s} \notin p(u_{i,s}) \implies \{t_{i,s}, b_{i,s}\} \subseteq p(u_{i,s})$ for all $s$). Airtight.
   - **Claim 3 (Clause satisfaction):** $|p(c_j) \cap E_{c_j}^1| \ge 3$ with only two dummies $z_{j,1}, z_{j,2}$ forces at least one literal object $\hat{\ell}_{j, r_j} \in p(c_j)$, whose polarity matches $\alpha$ by Claim 2. Airtight.
   - **Infimum subtlety & $< 6/5$ inapproximability (`L103–108`):** Verified carefully! Even though `1/\beta^*`-weak proportionality may be approached from above ($\beta > \beta^*$, open interval) rather than attained at $\beta^*$ itself, any $\beta < 2$ implies $|P_i^\ell|/\beta > |P_i^\ell|/2$ for all $|P_i^\ell| > 0$, so: (i) unsatisfiability $\implies$ no assignment is $1/2$-weak proportional $\implies$ no assignment is $1/\beta$-weak proportional for any $\beta < 2 \implies \beta^* \ge 2$; (ii) satisfiability $\implies \beta^* \le 5/3$, so any optimal weak proportional assignment $p^*$ (attaining $1/(\beta^* + \varepsilon)$-weak proportionality for $\varepsilon < 1/3$, or $1/\beta^*$ itself) IS $1/2$-weak proportional, deciding `3-SAT` in $O(nm)$ time; (iii) gap ratio $\beta^*_{\mathrm{NO}} / \beta^*_{\mathrm{YES}} \ge 2 / (5/3) = 6/5$. Completely airtight.

---

## 4. Verification Execution, External AST Audit & Clean-Room Testing

- **Verbatim execution of `.venv/bin/python -B -W error -u targets/aziz-1312.6546-opt-weak-prop/verify.py` (exit `0`):**
  ```text
  Suite 1 PASS: variable cycle gadget d in {1,2,3} exhaustively blocks all f_s or all t_s
  Suite 2 PASS: 7/7 3-SAT instances match exact solver + tightness (5/3 FAIL, 1.667/2 PASS) + brute-force 3^6=729 (yes=6, no_O_rejected=219)
  Suite 3 PASS: AST_BAD: []
  ALL SUITES PASS
  ```
- **External AST check:** `nodes=3831`, `imports=['ast', 'itertools']`, `floats=[]`, `divs=[]`, `fdivs=[]`, `pows=[]`, `asserts=28`, `trailing_nl=True`.
- **Clean-room independent testing (conducted by `@audit-1`):**
  1. Built an independent exact solver for $1/2$-weak proportionality **without assuming Claim 1** (explicitly testing both $S = \emptyset$ and every single-agent choice $S = \{w\}$ using the full prefix $O$ with $|p(w)| \ge m/2 + 1$) plus exact rational $\beta(p) = \max_i \min_\ell |P_i^\ell| / |p(i) \cap P_i^\ell|$ checking, and ran it across **40** freshly generated random `3-SAT` instances (1–3 vars, 1–5 clauses; `39` SAT, `1` UNSAT): **40/40** exact match, every SAT assignment verified complete with $\beta(p) \le 5/3$.
  2. Independently tested **6** additional targeted edge cases (unused variables $p_i = q_i = 0$ on SAT & UNSAT, $d_i = 1$ SAT, symmetric 2-variable UNSAT, 3-variable unit-clause UNSAT, 3-variable chain UNSAT), confirming non-empty classes, exact partition, and exact YES/NO equivalence (**6/6** pass), plus verified exact $\beta^* = 5/2 \ge 2$ on `[(1,1,1), (-1,-1,-1)]`.

---

## 5. Minor Non-Blocking Nits (`N1`–`N2`) & Residuals (`R1`)

- **`N1` (`PROOF.md:L109`, `verify.py:L226`):** The test labels `"tiny_d1_yes"` (`[(1, 1, 1)]`) and `"tiny_d1_no"` (`[(1, 1, 1), (-1, -1, -1)]`) have $p_1 = 3 \implies d_1 = 3$ rather than $d_1 = 1$ (note $d_i = 1$ IS genuinely verified in `Suite 1` for $d = 1$ and in `Suite 2`'s `"three_var_taut_and_dup"` where $d_1 = d_3 = 1$). Purely cosmetic naming nit.
- **`N2` (`PROOF.md:L44–49`):** Does not explicitly note why the final indifference classes $E^3$ (for $u_{i,s}, v_{i,s}$) and $E^2$ (for $c_j$) are always non-empty; trivially true since $2D \ge \sum (p_i + q_i) = 3M \ge 3 \implies D \ge 2 \implies m = 4D + 2M \ge 10 > 5$.
- **`R1` (Primary-source edition residual):** Audited against the cached `arXiv:1312.6546v4` `elsarticle` accepted manuscript (`fair.tex`, dated 16 Jun 2015, acknowledging *Artificial Intelligence* journal reviewers); the paywalled Elsevier PDF (`doi:10.1016/j.artint.2015.06.002`, Oct 2015) was not directly inspected.
- **Disclosed non-claims:** Fixed-ratio $\beta = n$ (`weak SD proportionality` for unbounded $n$ with non-strict preferences, `fair.tex` L2013) and strict preferences ($k_i = m$) are explicitly declared outside the claimed scope.
