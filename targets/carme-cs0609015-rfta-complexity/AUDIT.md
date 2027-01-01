# Independent Blind Audit Report — `carme-cs0609015-rfta-complexity`

**Verdict: `PASS`** *(Pass-2 re-verification, 2026-12-31: Pass-1 Fatal Defect 1, Moderate Defect 2, and all 3 minor nits are cleanly resolved; 0 blocking or moderate defects remain — see Section 6).*

**Summary:** Primary source fidelity against `arXiv:cs/0609015v1` (`dlt03.tex`), `CHARTER.md` scope/substance, Section 2 bottom-up and (repaired) top-down $\mathsf{EXPTIME}$ membership algorithms, and **all six $\mathsf{EXPTIME}$-hardness constructions** (Sections 3–8: $A_6^-$ for Cases 1 & 6, $A_2$ for Case 2, $A_3$ for Case 3, $A_4$ for Case 4, and $A_5$ for Case 5) are **mathematically sound** and verified end-to-end. *(Pass 1 initially returned `FAIL` due to Defects 1–2 documented in Sections 2–3 below; all repairs were verified in Pass 2 in Section 6.)*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [notes/draft-proof.md](notes/draft-proof.md), [verify.py](../../scratch/probe_carme/verify.py), and the primary paper `tools/.arxiv_cache/eprint/cs_0609015.src` (`dlt03.tex`, DLT 2003, LNCS 2710, pp. 171–182, `doi:10.1007/3-540-45007-6_13`).

---

## 1. Primary Source Fidelity & `CHARTER.md` Scope Check

Verified verbatim against `dlt03.tex` (`arXiv:cs/0609015v1`):

- **Conjecture & open problems (`dlt03.tex` L172–174, L893):** Confirmed verbatim. All six decision problems match the paper's exact questions (bottom-up and top-down RFTA membership, prime/composite residual, and canonical RFTA membership) and disprove the string-case $\mathsf{PSPACE}$ conjecture under $\mathsf{PSPACE} \neq \mathsf{EXPTIME}$.
- **Definitions & canonical characterizations (`dlt03.tex` L216–296, L354–424, L505–555, L642–681, L838–871, Appendix L950–1220):** Confirmed verbatim.
  - Ranked alphabet has $\mathcal{F}_0 \neq \emptyset$ (`L216`).
  - Bottom-up $C_q$, $t^{-1} L = \bigcup_{t \to_A^* q} C_q$ (Eq. (1)), composite/prime residuals (`L505`), and Theorem `theorem_can_asc` (`L533–555`) match Section 1 of [notes/draft-proof.md](notes/draft-proof.md) (`L29–33`). Conditions (i)–(v) are verified necessary and sufficient for $A \cong A_{\mathrm{can}}(L(A))$ (including the $L = \emptyset$ edge case, where $\emptyset$ is composite and $A_{\mathrm{can}}(\emptyset)$ has $Q = \emptyset$).
  - Top-down $L_q$, $Q_c$, Lemma `cL_union_des_Lq` (`L662–667`), composite/prime residuals (`L838–842`), and Theorem `theorem_can_des` (`L844–871`) match Section 1 (`L34–39`). Conditions (i)–(v) are verified necessary and sufficient for $A \cong A_{\mathrm{can}}(L(A))$.
- **Bibliographic citations:** Verified `doi:10.1007/3-540-45007-6_13` (J. Carme, R. Gilleron, A. Lemay, A. Terlutte, M. Tommasi, DLT 2003, LNCS 2710, pp. 171–182) and Comon et al., *Tree Automata Techniques and Applications* (TATA), Theorem 1.7.5 ($\mathsf{EXPTIME}$-completeness of tree automaton intersection non-emptiness).
- **Scope (`CHARTER.md`):** Fully satisfies `CHARTER.md` (23-year-old complexity-theory conjecture from a peer-reviewed conference paper, settling all 6/6 sub-problems).

---

## 2. Blocking / Fatal Defect (Must Fix Before Promotion)

### Defect 1 (FATAL — Mathematical & Verifier Bug): Incorrect Top-Down Reachable Context-Set Construction $\mathcal{R}_{\mathrm{td}}$ for Arity $k \ge 2$

- **Locations:** [notes/draft-proof.md](notes/draft-proof.md), `L60–61` (Section 2, Top-down Step 2); [verify.py](../../scratch/probe_carme/verify.py), `L308–318` (`td_check`).
- **Exact error:** Both the draft (`L60`) and `verify.py` (`L308–318`) define the transition from $S \in \mathcal{R}_{\mathrm{td}}$ through $f \in \mathcal{F}_k$ ($k \ge 1$) at hole position $j \in \{1, \dots, k\}$ as
  $$S' = \{a_j \in Q_{\mathrm{live}} \mid \exists q \in S,\, \exists (q(f) \to f(a_1, \dots, a_k)) \in \Delta,\, \forall i,\, a_i \in Q_{\mathrm{live}}\},$$
  claiming $\mathcal{R}_{\mathrm{td}} = \{Q_c \cap Q_{\mathrm{live}} : c \in \mathcal{C}(\mathcal{F})\}$.
- **Why this is false for $k \ge 2$:** In a ground context $c' = c[f(t_1, \dots, \diamond, \dots, t_k)]$, every rule $q(f) \to f(a_1, \dots, a_k)$ that fires simultaneously must accept the **same** ground sibling subtrees $t_i \in \mathcal{T}(\mathcal{F})$ ($i \neq j$), not independent arbitrary trees from $L_{a_i}^A$. Collapsing all rules with live sibling states into a single union $S'$ both misses genuine subsets $Q_{c'}$ and fabricates unrealizable unions (and can also miss $\emptyset \in \mathcal{R}_{\mathrm{td}}$ when some sibling ground term $t$ has $U_t = \emptyset \in \mathcal{R}_{\mathrm{rev}}$).
- **Concrete counterexamples (reproduced in [indep_audit.py](../../scratch/audit_carme/indep_audit.py)):**
  1. *False negative on `dlt03.tex`'s own example (`L750`):* Consider the 3-state canonical $\downarrow$-RFTA recognizing $L = \{f(a,b), f(b,a)\}$ with $I = \{q_0\}$ and rules $q_0(f) \to f(q_a, q_b)$, $q_0(f) \to f(q_b, q_a)$, $q_a(a) \to a$, $q_b(b) \to b$. The true top-down residuals are $L_{q_0}$, $f(\diamond, b)^{-1} L = \{a\} = L_{q_a}$, $f(\diamond, a)^{-1} L = \{b\} = L_{q_b}$, and $\emptyset$ ($4$ distinct subsets in $\mathcal{R}_{\mathrm{td}}$). Both `draft-proof.md` `L60` and `verify.py` `td_check` compute only $\mathcal{R}_{\mathrm{td}} = \{\{q_0\}, \{q_a, q_b\}, \emptyset\}$ and falsely report `rfta = False, can = False, missing = ['qa', 'qb']`.
  2. *False positive on a trimmed 5-state binary $\downarrow$-FTA:* With $I = \{q_0\}$, rules $q_0(f) \to f(q_a, q_b), f(q_b, q_a)$, $q_0(h) \to h(q_{ab}, q_a), h(q_c, q_a)$, $q_0(u_1) \to u_1(q_a)$, $q_0(u_2) \to u_2(q_b)$, $q_0(u_3) \to u_3(q_c)$, and leaf rules $q_a(a)$, $q_b(b)$, $q_c(c)$, $q_{ab}(a)$, $q_{ab}(b)$, the state language $L_{q_{ab}} = \{a, b\}$ is **not** a top-down residual (since $h(\diamond, a)^{-1} L = \{a, b, c\}$ and no context reaches $\{q_a, q_b\}$). Yet `draft-proof.md` `L60` and `verify.py` `td_check` hallucinate $\{q_a, q_b\} \in \mathcal{R}_{\mathrm{td}}$ with $L_{\{q_a, q_b\}} = \{a, b\} = L_{q_{ab}}$ and falsely output `rfta = True`.
  3. *Impact on `verify.py` Case 5 binary tests:* On `m2_bin_DISJ`, `m2_bin_INT`, and `m2_proj_DISJ`, `verify.py` computed incorrect $\mathcal{R}_{\mathrm{td}}$ cardinalities (`15, 16, 14` instead of exact `13, 19, 15`), meaning `rfta` and `prime` were not validly checked on binary instances.
- **Required fix:** Use $\mathcal{R}_{\mathrm{rev}}$ (already computed in Step 1!) to quantify over sibling ground-tree state-sets $(U_i)_{i \neq j} \in \mathcal{R}_{\mathrm{rev}}^{k-1}$ (including $U_i = \emptyset$ whenever $\emptyset \in \mathcal{R}_{\mathrm{rev}}$): for each $S \in \mathcal{R}_{\mathrm{td}}$, $f \in \mathcal{F}_k$ ($k \ge 1$), $j \in \{1, \dots, k\}$, and $(U_i)_{i \neq j} \in \mathcal{R}_{\mathrm{rev}}^{k-1}$, add
  $$S' = \{a_j \in Q_{\mathrm{live}} \mid \exists q \in S,\, \exists (q(f) \to f(a_1, \dots, a_k)) \in \Delta,\, \forall i \neq j,\, a_i \in U_i\}.$$
  By induction on hole depth, this computes $\mathcal{R}_{\mathrm{td}} = \{Q_c \cap Q_{\mathrm{live}} : c \in \mathcal{C}(\mathcal{F})\}$ **exactly** in time $O(|\mathcal{F}| \cdot k_{\max} \cdot |\Delta| \cdot |\mathcal{R}_{\mathrm{td}}| \cdot |\mathcal{R}_{\mathrm{rev}}|^{k_{\max}-1}) = 2^{\mathrm{poly}(|A|)}$ (preserving $\mathsf{EXPTIME}$ membership). Update both [notes/draft-proof.md](notes/draft-proof.md) (`L60–61`) and [verify.py](../../scratch/probe_carme/verify.py) (`L308–318`), and add the two counterexamples above as regression unit tests in `verify.py`.

---

## 3. Moderate Defect (Receipt Overstatement)

### Defect 2 (MODERATE): Unsubstantiated Test-Coverage Claims in [notes/draft-proof.md](notes/draft-proof.md)

- **Locations:** [notes/draft-proof.md](notes/draft-proof.md), `L144`, `L167`, `L189` vs. [verify.py](../../scratch/probe_carme/verify.py), `L739–770`.
- **Issue:** Lines `144`, `167`, and `189` each claim `verify.py` verifies Cases 2, 3, and 4 on *"nondeterministic/empty instances"*, whereas `verify.py` (`L739–770`) actually runs only four deterministic nonempty instances (`un_univ`, `un_even`, `bin_univ`, `bin_even`) and omits `assert r["trimmed"]` for Cases 2–4.
- **Required fix:** Add nondeterministic and empty-language test instances (and `trimmed` assertions for trimmed nonempty inputs $B$) to `verify.py`, or edit `L144`, `L167`, `L189` to match what `verify.py` actually executes.

---

## 4. Verification of All Other Proof Components (All Sound!)

Every component outside Defects 1–2 was audited line by line and independently verified in [indep_audit.py](../../scratch/audit_carme/indep_audit.py):

- **Section 2 — Bottom-up $\mathsf{EXPTIME}$ membership (`L40–55`) & `bu_check` (`verify.py` L36–240):** Sound. Reachable set $\mathcal{R}$ tracks $\emptyset$ properly; pair-reachability $\mathcal{P}(q, T)$ correctly quantifies over side-sets $(S_i)_{i \neq j} \in \mathcal{R}^{k-1}$; Cases 1, 2, and 6 saturation checks match Theorem `theorem_can_asc` verbatim and run in $2^{\mathrm{poly}(|A|)}$ time.
- **Section 2 — Top-down $\mathcal{R}_{\mathrm{rev}}$ & product saturation (`L58–59`, `L62–64`):** Sound. $\mathcal{R}_{\mathrm{rev}}$ and the exact characterization of $L_S^A \subseteq L_T^A$ and $f(L_{q_1}^A, \dots, L_{q_k}^A) \subseteq L_q^A$ (including empty-language edge cases) are exact.
- **Section 3 — Source problems & (INT-DFTA) preprocessing (`L71–80`):** Sound. Trimming + sink completion preserves reachability of every state, handles $Q_f^i = \emptyset$ and $Q_f^i = Q_i$ cleanly, and guarantees $|Q_i| \ge 2$ and $\emptyset \neq Q_f^i \subsetneq Q_i$ on all remaining $D_i$.
- **Section 4 — Cases 1 & 6 ($A_6^-$, `L83–122`):** Completely airtight! Unique markers $m_{q_{\mathrm{acc}}} = \diamond$ and $m_q = u_q(\diamond)$ yield $C_q \subseteq C_S \iff q \in S$, making $\{C_q\}$ an antichain of prime residuals; when $t^* \in \bigcap L(D_i)$, singleton witnesses $S_{\mathrm{chk}(t^*)} = \{q_T\}$, $S_{d_q} = \{q\}$, $S_{p_{\mathrm{acc}}} = \{q_{\mathrm{acc}}\}$ force full saturation automatically; when $\bigcap L(D_i) = \emptyset$, structural induction on $\mathcal{T}(\mathcal{F} \cup \{\mathrm{chk}\})$ proves $S_s \cap Q_0 \neq \emptyset$ for every $s$ reaching $q_T$, so $C_{q_T}$ is not a residual. Verified on `m=1, 2, 3` unary & binary instances.
- **Section 5 — Case 2 ($A_2$, `L126–144`):** Sound. Verified all reachable subsets $S_t$ of $A_2$ (every $t$ reaching $Q_B$ lies in $\mathcal{T}(\mathcal{F})$ and hence reaches $q_T$, which accepts $f(b, \diamond) \notin C_{q_B}$), so $b^{-1} L(A_2) = C_{q_B}$ is composite iff $C_{q_B} = C_{q_1} \cup C_{q_2} \iff L(B) = \mathcal{T}(\mathcal{F})$. Verified on unary, binary, nondeterministic universal, and empty $B$.
- **Section 6 — Case 3 ($A_3$, `L148–167`):** Sound. Omitting $q_T(z) \to z$ makes $L_{q_T} = \mathcal{T}(\mathcal{F})$ and $L_{q_B} = L(B) \cup \{z\}$; all deeper contexts stay in $Q_B \cup \{q_T\}$ (missing $z$), so $L_{q_B}$ is a residual iff it equals the top-level unary-marker residual $\mathcal{T}(\mathcal{F}) \cup \{z\}$ iff $L(B) = \mathcal{T}(\mathcal{F})$. Verified under the corrected `td_check_correct` on unary, binary, and nondeterministic universal $B$.
- **Section 7 — Case 4 ($A_4$, `L171–189`):** Sound. All deeper contexts below the top-level unary markers accept only terms in $\mathcal{T}(\mathcal{F})$, disjoint from $L_{q_B} = \{e_1, e_2\} \cup g_0(\mathcal{T}(\mathcal{F}))$, so only $L_{q_1}$ and $L_{q_2}$ are nonempty strict sub-residuals.
- **Section 8 — Case 5 ($A_5$, `L193–244`):** Completely airtight mathematically! Verified the $\mathrm{eval}_i$ characterization of $L_q$ ($q \in Q_i$), primeness of every state against **all** true top-down residuals (including deeper binary contexts!), $I = \{q : L_q \subseteq L(A_5)\}$, and all saturation checks (1)–(4) confirming the exact 3 omitted rules when $\bigcap L(D_i) = \emptyset$. Re-verified all binary Case 5 instances (`m2_bin_DISJ`, `m2_bin_INT`, `m2_proj_DISJ`, and `m=1`) under the corrected `td_check_correct` in [indep_audit.py](../../scratch/audit_carme/indep_audit.py): all pass with `rfta = True, prime = True, I_exact = True`.

---

## 5. Minor Non-Blocking Nits (Exact Line Citations)

1. **Case 4 polytime computation of $Q_c \cap Q_{\mathrm{live}}$ ([notes/draft-proof.md](notes/draft-proof.md), `L66`):** Briefly note that for a given context $c \in \mathcal{C}(\mathcal{F})$, $Q_c \cap Q_{\mathrm{live}}$ is computed in polynomial time by evaluating $U_{t_i} = \{q \in Q : t_i \in L_q^A\}$ bottom-up on every sibling ground subtree $t_i$ along the path to $\diamond$, then propagating $Q_c$ top-down using $a_i \in U_{t_i}$ ($i \neq j$).
2. **Explicit trimmedness precondition in §§5 & 7 ([notes/draft-proof.md](notes/draft-proof.md), `L19`, `L128`, `L173`; [verify.py](../../scratch/probe_carme/verify.py), `L494–498`):** State explicitly in §§5 and 7 (as §6 `L150` does) that $B$ is preprocessed via §3 (`L74`) to be trimmed with $L(B) \neq \emptyset$ so $A_2$ and $A_4$ satisfy the `L19` trimmedness claim. In `verify.py` `build_case4` (`L494–498`), emit `q1(g0) -> g0(q)` and `q2(g0) -> g0(q)` in a separate `for q in B_I:` loop rather than inside `for q, sym, args in B_rules:` so it matches `draft-proof.md` `L176` even if an initial state has no rules.
3. **Promotion-time cleanup ([notes/draft-proof.md](notes/draft-proof.md), `L20`, `L87`, `L152`):** Strip draft-history parentheticals (`L87` *"earlier Case 1 attempt"*, `L152` *"Important fix over earlier TARGET.md draft"*) when promoting to `PROOF.md`. Unescaped math delimiters in `draft-proof.md` are balanced (`18` display-math tokens, `1648` inline-math tokens), though using a non-dollar symbol name (e.g., $\sharp_q$ or $\sigma_q$) for the top-down unary markers in Sections 6–8 avoids escaped dollar signs inside math mode.

---

## 6. Pass-2 Verification Addendum (2026-12-31)

Re-audited the revised [notes/draft-proof.md](notes/draft-proof.md) (`254` lines) and [verify.py](../../scratch/probe_carme/verify.py) (`860` lines) against every defect and nit raised in Pass 1:

- **Defect 1 (FATAL) — Resolved:** [notes/draft-proof.md](notes/draft-proof.md) (`L60–62`) and [verify.py](../../scratch/probe_carme/verify.py) (`L342–355`) now define $\mathcal{R}_{\mathrm{td}}$ by quantifying over sibling ground-tree state-sets $(U_i)_{i \neq j} \in \mathcal{R}_{\mathrm{rev}}^{k-1}$ (including $U_i = \emptyset$ whenever $\emptyset \in \mathcal{R}_{\mathrm{rev}}$), with an explicit inductive proof of $\mathcal{R}_{\mathrm{td}} = \{Q_c \cap Q_{\mathrm{live}} : c \in \mathcal{C}(\mathcal{F})\}$ and runtime $O(|\mathcal{F}| \cdot k_{\max} \cdot |\Delta| \cdot |\mathcal{R}_{\mathrm{td}}| \cdot |\mathcal{R}_{\mathrm{rev}}|^{k_{\max}-1}) = 2^{\mathrm{poly}(|A|)}$. All arity edge cases ($k = 1$, $k = 2$, general $k \ge 2$, and $U_i = \emptyset$) are handled soundly. Both Pass-1 counterexamples were added as regression unit tests (`REG1`, `REG2`), and all three binary Case 5 checks now yield the exact $\mathcal{R}_{\mathrm{td}}$ cardinalities (`13`, `19`, `15`).
- **Defect 2 (MODERATE) — Resolved:** [verify.py](../../scratch/probe_carme/verify.py) (`L742–820`) now tests `bin_nd_univ` (4-state nondeterministic universal binary automaton) and `bin_empty` (empty-language binary automaton) across all three of Cases 2, 3, and 4, and asserts `trimmed` (`chk_trim=True`) on every trimmed nonempty input, matching [notes/draft-proof.md](notes/draft-proof.md) (`L145`, `L169`, `L191`, `L246`).
- **Minor Nits 1–3 — Resolved:**
  1. Case 4 polytime computation of $Q_c \cap Q_{\mathrm{live}}$ is now explicitly specified in [notes/draft-proof.md](notes/draft-proof.md) (`L67`).
  2. Sections 5 and 7 (`L129`, `L175`) now explicitly state the Section 3 preprocessing precondition ($B$ trimmed, $L(B) \neq \emptyset$), and `build_case4` ([verify.py](../../scratch/probe_carme/verify.py), `L566–568`) now emits `q1(g0) -> g0(q)` and `q2(g0) -> g0(q)` in a dedicated `for q in B_I:` loop.
  3. Draft-history parentheticals at `L88` and `L154` were removed cleanly. *(Non-blocking promotion-time cosmetic note: when promoting to root `PROOF.md`, strip `— Fixed!` from the Section 6 heading at `L150`, and optionally replace the escaped dollar-sign unary markers in Sections 6–8 with a non-dollar symbol such as $\sharp_q$ or $\sigma_q$; unescaped math delimiters are balanced with `20` display-math and `1732` inline-math tokens.)*
- **Fresh Verifier Execution:** Re-ran `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u scratch/probe_carme/verify.py` and `PYTHONHASHSEED=2 .venv/bin/python -B -W error -u scratch/probe_carme/verify.py`; both exited `0` with `AST_SELF_AUDIT=PASS` and `ALL_6_OF_6_EXACT_CHECKS_PASS!!`:
  - `[REG1  f(ab,ba)   ] |R_td|=4 rfta=True can=True`
  - `[REG2  nonres_qab ] trimmed=True rfta=False missing=['qab']`
  - `[C2    bin_nd_univ ] trim=True exp_comp=True comp=True`, `[C2    bin_empty   ] trim=False exp_comp=False comp=False`
  - `[C3    bin_nd_univ ] trim=True exp_rfta=True rfta=True`, `[C3    bin_empty   ] trim=True exp_rfta=False rfta=False`
  - `[C4    bin_nd_univ ] trim=True exp_comp=True comp=True`, `[C4    bin_empty   ] trim=False exp_comp=False comp=False`
  - `[C5    m2_bin_DISJ   ] |R_td|=13`, `[C5    m2_bin_INT    ] |R_td|=19`, `[C5    m2_proj_DISJ  ] |R_td|=15`
- **Pass-2 Final Verdict:** **`PASS`** (0 blocking or moderate defects; mathematically sound and machine-verified across all 6/6 sub-problems).
