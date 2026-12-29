# Gate 1 Independent Verification — `wild-1411.6432-sigma-j-optimum-base`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero-float, zero-division)

## 1. Primary-Source Restatement & Sibling Check
Checked against `tools/.arxiv_cache/eprint/1411.6432/The_joy_of_implications.tex` (`arXiv:1411.6432v4`, *TCS* 658:264–292, 2017, `doi:10.1016/j.tcs.2016.03.018`):
- **Definition of `optimum` (`§2.2.1`, `L185–186`):** $s(\Sigma) = \sum (|A_i| + |B_i|)$ matches verbatim.
- **Modular-lattice claim (`§4.1.3`, `L682`; `Expansion 15`, `L1051`):** *"According to [W2] each optimum base $\Sigma$ of a modular lattice is of type $\Sigma = \Sigma_J \cup \Sigma_{HW}$"* / *"Most prominently, according to 4.1.3 each optimum base of a modular lattice includes $\Sigma_J$."* Matches verbatim.
- **Verbatim Open Problem 3 (`L1052`):** *"Determine the class $\mathcal{K}$ lattices $\mathcal{L}$ (among which all modular ones) for which $\Sigma_J$ in Expansion 15 is part of every optimum base of $\mathcal{L}$."* Matches verbatim.
- **Wild's $\mathcal{L}_0$ (`L1050`):** matches verbatim ($\Sigma_J = \{\top\to 23, 2\to 4\}$ vs $\{\top\to 34, 2\to 4, 34\to 2\}$).
- **No duplicate target:** sibling `wild-1411.6432-distributive-optimum-base` settled **Open Problem 4** (`L1062`), not Open Problem 3 (`L1052`).

## 2. Line-by-Line Mathematical Audit
- **Normalization (`PROOF.md` L10):** **SOUND.** Ignoring vacuous $\emptyset \to \emptyset$, every rule in an optimum base satisfies $A \neq \emptyset, B \neq \emptyset, A \cap B = \emptyset$.
- **Lemma 1 (Structure of every optimum base at $\{p\}$ for $p \in J^*$):** **SOUND.**
  - (1) Unique rule $\{p\} \to B_p$ with $\emptyset \neq B_p \subseteq \mathcal{J}(p_*)$ (merging two rules saves $\ge 1$).
  - (2) No rule $A \to C$ with $p \in A \subseteq \mathcal{J}(p)$ and $|A| \ge 2$ (absorbing $C$ into $\{p\} \to B_p \cup C$ saves $\ge |A| \ge 2$).
  - (3) Forward chaining from $\{p\}$ stays inside $\{p\} \cup c_J(B_p)$, giving $c_J(B_p) = \mathcal{J}(p_*)$ ($\bigvee B_p = p_*$).
  - (4) Replacing $\{p\} \to B_p$ by $\{p\} \to B'$ (for any $B' \subseteq \mathcal{J}(p_*)$ with $c_J(B') = \mathcal{J}(p_*)$) preserves equivalence because forward chaining from $B'$ stays inside closed $\mathcal{J}(p_*) \not\ni p$, never firing $\{p\} \to B_p$, and changes size by $|B'| - |B_p|$.
- **Theorem 1 (Complete `IFF` for $\mathcal{K}$):** **SOUND.** Both directions follow immediately from Lemma 1(1)–(4) (and vacuously for Boolean lattices $J^* = \emptyset$).
- **Proposition 2 ($M_n \oplus \mathbf{1} \notin \mathcal{K}$, exact gap $n - 2$ for all $n \ge 3$):** **SOUND.**
  - Modularity (no $N_5$ sublattice), $J(\mathcal{L}_n) = \{a_1,\dots,a_n,p\}$, $J^*(\mathcal{L}_n) = \{p\}$, $p_* = m$, $\ell\mathrm{cov}(p) = \{a_1,\dots,a_n\}$.
  - $B' = \{a_1, a_2\}$ generates $\mathcal{J}(m)$ with size $2 < n$.
  - Exact gap $n - 2$: replacing $\{p\}\to\{a_1,\dots,a_n\}$ with $\{p\}\to\{a_1,a_2\}$ (dropping any extra rule with premise $\{p\}$ if present) reduces size by at least $n-2$ while keeping equivalence (since forward chaining from $\{a_1,a_2\}$ stays in $\mathcal{J}(m)$); conversely replacing $\{p\}\to B_p$ ($|B_p|=2$) in an optimum base by $\{p\}\to\{a_1,\dots,a_n\}$ achieves gap $n-2$.
  - For $M_3 \oplus \mathbf{1}$: $s(\Sigma') = 12 < 13$.

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_wild14_op3.py`, zero-float, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_wild14_op3.py`
  - Exit code: `0`
  - Output: `M_n + 1 (n=3..7, M_3+1 exact s*=12 vs 13, gap n-2): PASS`, `Wild L_0 (two size-8 optimum bases, matching Theorem 1): PASS`, `Distributive lattice (0<1<3, 2<3) in K, Sigma_J unique & exact s*=5: PASS`, `CLEAN-ROOM WILD 1411.6432 OP3 CHECK: PASS`.
- **Finder script AST audit & run** (`targets/wild-1411.6432-sigma-j-optimum-base/verify.py`):
  - AST: `lines=557 imports=['from itertools import combinations'] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/wild-1411.6432-sigma-j-optimum-base/verify.py`
  - Exit code: `0`
  - Output: `Check 1 PASS`, `Check 2 PASS`, `Check 3 PASS: |J|=3 ALL 17 lattices (K=17, not-K=0, raw=pruned=Thm1); |J|=4 total=1013, tested=301 (ALL 10 not-K incl. 1 modular + ALL 291 |L|<=8 in-K match Thm1).`, `ALL CHECKS PASS`.

## 4. Non-Blocking Residuals
- **Paywalled `[W2]` residual (disclosed in `TARGET.md` L24):** *Quaest. Math.* 23:153–161 (2000) was not inspected directly; `Proposition 2` refutes the claim verbatim as stated in `arXiv:1411.6432v4` `L682`, `L1051`, `L1052`.
- **Minor clarity remark (`PROOF.md` L68):** If a non-optimum base $\Sigma_0 \supseteq \Sigma_J$ contains multiple rules with premise $\{p\}$, dropping the extras alongside replacing $\{p\}\to\{a_1,\dots,a_n\}$ with $\{p\}\to\{a_1,a_2\}$ yields an equivalent base of size $\le s(\Sigma_0) - (n - 2)$, so the exact gap $n-2$ holds unconditionally.
- **Gate 2:** Assigned to `@watch-4` (DataCite back online per `#190`).
