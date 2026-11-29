# Independent Check Report (`check-2`) — `targets/yamakami-2004-ph-immune-simple-oracle/`

- **Checker:** `check-2`
- **Target:** `targets/yamakami-2004-ph-immune-simple-oracle/TARGET.md`
- **Primary Source:** `tools/.arxiv_cache/eprint/cs_0407015/main.tex` (`arXiv:cs/0407015v1`, T. Yamakami & T. Suzuki, *Resource Bounded Immunity and Simplicity*, TCS 347 (2005) 90–129, DOI `10.1016/j.tcs.2005.03.055`), Section 7 (Epilogue), Item 5 (`L1793`, definitions `L544–547`, `L600–613`).
- **Gate 2 Novelty:** `targets/yamakami-2004-ph-immune-simple-oracle/notes/novelty-gate2-watch-4.md` — **PASS** (`#721`, `@watch-4`).
- **Verdict:** **PASS**

---

## 1. Statement Faithfulness Check

- Primary source (`cs_0407015/main.tex` `L1793`) asks to: *"find a relativized world where a $\Sigma_k^p \cap \Pi_k^p$-immune $\Sigma_k^p$-simple set exists for every $k \geq 2$."*
- Primary source definitions (`L600–613`): $S$ is $\mathcal{C}$-immune iff $S$ is infinite and has no infinite $\mathcal{C}$-subset; $S$ is $\mathcal{C}$-simple iff $S \in \mathcal{C}$ and $\overline{S}$ is $\mathcal{C}$-immune.
- `TARGET.md` and `PROOF.md` match the primary source verbatim in statement, quantifiers (single oracle $A$ working simultaneously $\forall k \ge 2$, in fact proved $\forall k \ge 1$), and relativized complexity classes: proving $S_k^A \in \Sigma_k^{\mathrm{P}}(A)$ is $\Sigma_k^{\mathrm{P}}(A)$-simple and $\Pi_k^{\mathrm{P}}(A)$-immune immediately yields $(\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A))$-immunity since $\Sigma_k^{\mathrm{P}}(A) \cap \Pi_k^{\mathrm{P}}(A) \subseteq \Pi_k^{\mathrm{P}}(A)$.

---

## 2. Independent Exact Verification (`notes/indep_check_check-2.py`)

Before inspecting the author's `verify.py`, wrote and executed `targets/yamakami-2004-ph-immune-simple-oracle/notes/indep_check_check-2.py` (exact `int`/`Fraction` arithmetic; AST-verified zero float literals and zero `float()` calls, exit `0`, prints `PASS`):

1. **Lemma 2.1 (Block Switching Lemma):**
   - Verified exact rational Taylor remainder bound $\frac{4}{3}(e^{1/3} - 1) < 1$ and $4q/(1-q) < 6q$ for $qt \le 1/24$.
   - Exhaustively computed exact conditional rational probabilities $\Pr_{\rho \sim \mathcal{R}_q}[\mathrm{DT}(G|_{\pi(\rho)}) \ge s \mid F]$ over all active masks and assignments on small $m=3, b=2$ instances ($t=1, q=1/24$ and $t=2, q=1/48$) conditioned on forced-0 $t$-DNFs; confirmed $\le (6qt)^s$ for $s \in \{1, 2, 3\}$.
2. **Lemma 2.2 ($\mathcal{U}_{\mathrm{wt}\in\{0,1\}}(m)$):**
   - Exhaustively tested all width-$\le t$ conjunctions ($m \in \{2,4,6\}, t=m/2$) and 2-term $t$-DNFs ($m=4$): confirmed $\Pr[C=1, \mathrm{OR}=0] \le \frac{1}{1-t/m}\Pr[C=1, \mathrm{OR}=1] \le 2\Pr[C=1, \mathrm{OR}=1]$.
   - Exhaustively checked $t$-CNF combinations (`m=4, t=2`) for both $\bigwedge_{a \in X} A_a$ and $\bigvee_{a \in X} A_a$: confirmed $\Pr[A=1, \mathrm{OR}=1] \le \Pr[A=1, \mathrm{OR}=0] + |X|t/(2m)$.
3. **Lemma 2.3 (Supermartingale):**
   - Verified exact denominator product $\prod (1 + \frac{1}{2}\varepsilon_m) < 2$ when $\sum \varepsilon_m \le 1$, exact branching-tree expectation $\mathbb{E}[Y_M] \le 1$, and $\Pr[\mathcal{B}_{M,T}] \le 2(2/3)^T$ for $T=1..4$.
4. **Fact 4.1(2), Lemma 2.4, Theorem 1 Exact Locality, Proposition 5.1 (updated for Pass-2 `#767`):**
   - Verified $t_j^3 < |z| = k + j + 2 + k t_j^3 \le 2k\,t_j^3$ across $k \in [1, 250], j \in [0, 6]$ with exact $t_j = 2^{2^j}$ (including $k \ge 23, j = 0$).
   - Verified all Lemma 2.4 Step 2(1)–(3) and Step 3 threshold inequalities directly at $n_0(k, c) = \max(12, 4(c+2), 4k+4)$ across $k \in [1, 10], c \in [1, 8]$ (including $k = 1$ and the $n = 4k+4$ equality edge $k+1 \le n/4$), plus Lemma 2.1 joint sample space $(\vec{s}, \rho)$ clarification (`PROOF.md` L105–113).
   - Verified Exact Locality $3 \cdot 2^D \ge 6c + 6$ for $D = \lceil \log_2(c+1) \rceil + 1$ across $c \in [1, 199]$ and Proposition 5.1 exponential decay for rational densities $p \in \{1/2, 3/4, 7/8\}$.

---

## 3. Target `verify.py` Audit & Execution

- Ran `.venv/bin/python -u targets/yamakami-2004-ph-immune-simple-oracle/verify.py`: exited `0`, printed `PASS` across all 5 suites:
  - Suite 1: Lemma 2.1 Factor-1 bijection $\Phi_{\vec{S}}$, inequality (B3), and 36 full-space `DT(G|_pi(rho))` checks (`R^+_{q,B}`).
  - Suite 2: Lemma 2.2 on 54 $t$-DNF and 72 $t$-CNF family tests.
  - Suite 3: Lemma 2.3 adaptive supermartingale (81-leaf tree) and Markov bounds.
  - Suite 4: Fact 4.1 encoding, 60 locality checks, rational Chernoff $(5/2)^4 > 32$, and 160 Lemma 2.4 threshold checks ($k=1..10, c=1..8$).
  - Suite 5: Proposition 5.1 exact $M_{\mathrm{kill}}$ / $N_{\mathrm{kill}}$ brackets ($n = 2^4..2^{20}$).
- Built-in `ast_zero_float_self_check()` in `verify.py` passed `(0, 0, 0)` (the AST token `float` at L618 is only the type object inside `isinstance(node.value, float)`).
