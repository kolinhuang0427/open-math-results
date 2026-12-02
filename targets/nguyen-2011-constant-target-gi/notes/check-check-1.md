# Gate 1+2 Verification Receipt (`check-1`) — `targets/nguyen-2011-constant-target-gi/`

- **Target:** `targets/nguyen-2011-constant-target-gi/` (`TARGET.md`, `PROOF.md`, `verify.py`, `notes/lit-check.md`)
- **Primary Source:** Phuong Nguyen, *"Proving soundness for the quantified propositional calculus $G^\star_i$"* (University of Montreal, Nov 3, 2011; PDF title `Gbi.dvi`), Section 2.1 (pp. 5–6) & Section 5 (p. 33) — **note:** `Gbi.pdf` is not locally cached in `tools/`; external VoR/prior-art audit is handled separately by `watch-5` (`#2198`), while statement/rule quotes in `TARGET.md` and `PROOF.md` are internally consistent with Krajíček–Pudlák / Cook–Nguyen $G, G_i, G_i^\star$.
- **Verdict:** **PASS** (`0` blocking mathematical or computational defects; `2` minor non-blocking exposition/verifier nits `N1`–`N2`).

---

## 1. Gate 1 Statement & Scope Check
- `TARGET.md` (`L19–25`) cleanly states Nguyen's Section 5 open problem on constant targets $\{\top, \bot\}$ vs quantifier-free targets for $\Sigma^q_{i+1}$ in $G_i, G_i^\star$, together with the Section 2.1 axioms ($\longrightarrow \top$; $\bot \longrightarrow$; $A \longrightarrow A$ atomic) and quantifier rules ($\forall$-left/right, $\exists$-left/right, eigenvariable proviso, quantifier-free target $B$).
- `PROOF.md` (`L15–27`) proves exponential lower bounds ($|\pi| \ge 2^k$) against $O(k)$-size cut-free tree-like $G_0^\star$ proofs for:
  1. Open $\Sigma^q_1 \subseteq \Sigma^q_{i+1}$ ($i \ge 0$): $A_k(\vec{p})$ in full DAG-like $G^{\{\top,\bot\}}$ (also clarifying why open $\Sigma^q_1$ already fails with constant targets when free parameter variables exist).
  2. Closed sentences ($0$ free variables): $U_k \in \Pi^q_2$ and $C_k \in \Sigma^q_3 \subseteq \Sigma^q_{i+1}$ ($i \ge 2$) in full DAG-like $G^{\{\top,\bot\}}$.
  3. Atomic targets ($G_0^{\mathrm{atom}}$, $i = 0$): $A'_k(\vec{p}, \vec{q}) \in \Sigma^q_1 = \Sigma^q_{0+1}$ in DAG-like $G_0^{\mathrm{atom}}$.

---

## 2. Line-by-Line Mathematical Audit (`PROOF.md`)
1. **Upper bounds (`PROOF.md` L31–39):** Cut-free tree-like $G_0^\star$ derivations of $\longrightarrow (B \leftrightarrow B)$ for $B \in \{p_j, p_j \oplus q_j\}$ take $O(1)$ nodes each; conjoining via $k-1$ $\land$-right steps and introducing $\exists x_k, \dots, \exists x_1$ (plus $\forall p_k, \dots, \forall p_1$ and $\exists z$ with target $\top$ for $U_k, C_k$) uses $O(k)$ nodes and satisfies all eigenvariable provisos.
2. **DAG ancestry & Lemma 1 (`PROOF.md` L43–64):** Formula-occurrence ancestry edges $\mathcal{E}(\pi)$ properly terminate at cuts, axioms, and weakenings. Since $A_k, U_k, C_k, A'_k$ have only positive outer quantifiers above a quantifier-free matrix, $\mathcal{E}(\pi)$ lies wholly in succedents ($\Delta_u$), and $\mathcal{E}_q(\pi)$ matches the exact forms in Lemma 1(1)–(2).
3. **Non-standard valuation $V_{\vec{a}}$ (`PROOF.md` L68–111):**
   - Each $\exists x_k$-right inference node determines at most one active premise tuple $\vec{c}$, so $|\pi| \ge |S(\pi)|$.
   - $V_{\vec{a}}(O, \sigma) \implies \mathrm{QBF}(O, \sigma)$ for every occurrence $O$, and $V_{\vec{a}}(O, \sigma)$ depends only on the free variables of $O$.
   - Checked DAG-shared nodes across cuts and contractions: if a premise RHS occurrence is in $\mathcal{E}_q(\pi)$ and its carried/merged copy in another consumer leaves $\mathcal{E}_q(\pi)$, $V_{\vec{a}}(O_{\mathrm{prem}}) \implies \mathrm{QBF}(O) = V_{\vec{a}}(O_{\mathrm{concl}})$ preserves validity; cut preserves validity identically because the LHS cut occurrence evaluates to $\mathrm{QBF}(F) \Leftarrow V_{\vec{a}}(F_{\mathrm{RHS}})$.
   - In Part (2), $\forall p_r$-right has $w_r \notin \{w_1, \dots, w_{r-1}\}$ by the eigenvariable proviso, so setting $\sigma'(w_r) := a_r$ lifts premise $V_{\vec{a}}$-validity cleanly to $U_{r,(w_1,\dots,w_{r-1})}$, and $\exists z$-right preserves $\mathrm{FALSE} \implies \mathrm{FALSE}$ up to $C_k$.
4. **Atomic-target lower bound (`PROOF.md` L114–133):**
   - No $\forall$-right or $\exists$-left can occur anywhere in a $G_0$ proof of $\longrightarrow A'_k(\vec{p}, \vec{q})$ because cut formulas in $G_0$ are quantifier-free and $A'_k$ has no $\forall$ and no negative $\exists$.
   - Lemma 2: For any nonempty $S \subseteq \{1,\dots,k\}$, the $2|S|$ variables $\{p_j, q_j : j \in S\}$ occur with multiplicity $2|S|$ in $\sum_{j \in S} (p_j \oplus q_j)$ and at most $|S|$ occurrences in $\sum_{j \in S} \tilde{t}_j$, leaving $\ge |S| \ge 1$ odd-multiplicity variables. Hence $\mathbb{F}_2$-rank is $k$ and solution count is $2^{2k-k} = 2^k$. Union bound over $|T(\pi)| < 2^k$ leaves an assignment $(\vec{a}, \vec{b})$ falsifying all $\vec{t} \in T(\pi)$, contradicting $V(\longrightarrow A'_k) = \mathrm{TRUE}$.

### Non-Blocking Nits
- **N1 (`PROOF.md` L116):** Substituting free variables $v \notin \{\vec{p}, \vec{q}\}$ by $\bot$ maps the atomic axiom $v \longrightarrow v$ to $\bot \longrightarrow \bot$ (which takes $1$ weakening-right step from $\bot \longrightarrow$ if $\bot$ is not treated as an atomic formula in $A \longrightarrow A$). Evaluating $\sigma(v) := \bot$ directly on the original $\pi$ avoids transforming $\pi$ and preserves $|\pi|$ identically.
- **N2 (`verify.py` L324–330):** `_prove_id` reuses `a1` and `b2` twice in `AND_R` (making `build_A_k` / `build_U_and_C_k` / `build_A_prime_k` DAG-like rather than strictly tree-like $G_0^\star$). `notes/indep_check_check-1.py` independently verifies strictly `tree_like=True` cut-free $G_0^\star$ proofs (`Ak=239`, `Ck=248`, `Ak'=911` nodes at $k=8$).

---

## 3. Direct Verification & AST Checks
- **Independent verifier ([`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/nguyen-2011-constant-target-gi/notes/indep_check_check-1.py), `1296` lines):**
  - `.venv/bin/python -u targets/nguyen-2011-constant-target-gi/notes/indep_check_check-1.py` -> `exit 0` (`553 ms`, `ALL INDEPENDENT CHECKS PASSED`):
    - `[1/4]` Strict `tree_like=True`, `max_cut_qf=True` rule-by-rule $G_0^\star$ proofs of $A_k, U_k, C_k, A'_k$ for $k = 1..8$ (`k=8`: `Ak=239`, `Ck=248`, `Ak'=911` nodes).
    - `[2/4]` Explicit DAG-shared quantified-cut $G^{\{\top,\bot\}}$ proofs of $A_k$ ($k=1..3$), BFS $\mathcal{E}_q(\pi)$ verification of Lemma 1, $|S(\pi)|=2^k$, and exhaustive $V_{\vec{a}} \le \mathrm{QBF}$ + quantifier transition checks for Parts (1)–(2).
    - `[3/4]` Exhaustive Lemma 2 $\mathbb{F}_2$-rank $= k$ and exact $2^k$ solution-count verification across **all** $4 + 36 + 512 + 10000 = 10552$ atomic target tuples for $k = 1..4$.
    - `[4/4]` Explicit optimal $2^k$-leaf $G_0^{\mathrm{atom}}$ (with QF cuts) proofs of $A'_k$ verified rule-by-rule for $k = 1..3$.
- **Target verifier ([`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/nguyen-2011-constant-target-gi/verify.py), `738` lines):**
  - `.venv/bin/python -u targets/nguyen-2011-constant-target-gi/verify.py` -> `exit 0` (`Suites 0–3` -> `ALL VERIFICATION SUITES PASS`).
- **AST hygiene (zero floats, zero true division `/`, zero `float()`/`round()`, zero `random`):**
  - `targets/nguyen-2011-constant-target-gi/verify.py`: `lines=738 floats=[] divs=[] float_calls=[] random=[]`
  - `targets/nguyen-2011-constant-target-gi/notes/indep_check_check-1.py`: `lines=1296 floats=[] divs=[] float_calls=[] random=[]`
