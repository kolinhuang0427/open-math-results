# Independent Blind Audit Report — `goldsmith-jair10577-cpnet-complete`

**Verdict: `PASS`** *(Pass 2 re-verification, `2026-12-31`: all 4 minor nits from Pass 1 resolved cleanly in promoted [PROOF.md](PROOF.md); [verify.py](verify.py) and [verify_ast.py](verify_ast.py) are byte-identical to the audited versions; 0 remaining defects).*

This independent blind audit inspected only [CHARTER.md](../../CHARTER.md), [TARGET.md](TARGET.md), [notes/draft-proof.md](notes/draft-proof.md), [verify.py](../../scratch/probe_goldsmith/verify.py), [verify_ast.py](../../scratch/probe_goldsmith/verify_ast.py), and the primary published paper (*JAIR* **33**, 2008, pp. 403–432, `doi:10.1613/jair.2627`, cached as `tools/.arxiv_cache/pdf/1401.3453.pdf`).

---

## 1. Primary Source Fidelity & `CHARTER.md` Scope Check

Verified verbatim against `tools/.arxiv_cache/pdf/1401.3453.pdf` (J. Goldsmith, J. Lang, M. Truszczyński, N. Wilson, *"The Computational Complexity of Dominance and Consistency in CP-Nets"*, *JAIR* **33**, 2008, pp. 403–432, `doi:10.1613/jair.2627`):

- **Definitions 1–5 (pp. 406–407):** Confirmed verbatim. A GCP-net over $V$ is a set of conditional preference rules $p : l > \neg l$ where $p$ is a propositional formula over $V \setminus \{x\}$; $p^+(x)$ and $p^-(x)$ aggregate rules for $x > \neg x$ and $\neg x > x$ (Def. 1). $\alpha_0 \prec \alpha_m$ iff there is a non-empty improving flip sequence of length $m \ge 1$ (Def. 2). A GCP-net is locally consistent iff $p^-(x) \land p^+(x)$ is unsatisfiable and locally complete iff $p^-(x) \lor p^+(x)$ is a tautology for all $x \in V$ (Def. 4). A propositional CP-net is a locally consistent and locally complete GCP-net (Def. 5).
- **Input-size convention (p. 408):** Confirmed verbatim: *"Unless stated otherwise, we assume that GCP-nets (and thus, CP-nets) are represented as a set of preference rules, as described in Definition 1. Therefore, the size of a GCP-net is given by the total size of the formulas $p^-(x), p^+(x), x \in V$."* The draft emits pure $\{\land, \lor, \neg\}$ tree formulas with zero Tseitin variables and zero self-dependencies, matching the paper's exact standard compact representation (used in Theorems 2, 4 and Propositions 8, 9, 11 via the §4.2.1 mapping).
- **Completeness definition & open problem (§6 p. 420, §7 pp. 424–425, §8 p. 430):** Confirmed verbatim: *"We do not know the complexity of deciding whether the preference relation induced by a CP-net is complete."* Throughout the paper, restrictions to *consistent* CP-nets are always stated explicitly (Theorem 2, Corollary 1, Proposition 13), whereas general CP-net problems (Theorem 4, Propositions 8–9, 11) allow cyclic/inconsistent Definition 5 CP-nets, whose dominance classes form a strict poset $\prec^{dc}$ (Section 7). Under Definition 2 and §6 p. 420, $\prec_N$ is complete iff no two distinct outcomes are dominance-incomparable ($\forall \alpha \neq \beta$, $\alpha \prec_N \beta$ or $\beta \prec_N \alpha$), which is equivalent to the condensation DAG of SCCs of $G(N)$ being a chain.
- **Scope & non-claims (`CHARTER.md`):** Satisfies `CHARTER.md` fully (18-year-old complexity-theory open problem from a primary peer-reviewed paper, resolved in the paper's exact representation, with bounded-parent, tabular CPT, conjunctive-form, and §7 `coNP` problems explicitly separated as non-claims).

---

## 2. Line-by-Line Mathematical Audit of [notes/draft-proof.md](notes/draft-proof.md)

### Section 1 — Membership in `PSPACE` (`L23–25`)
- Sound. Deciding dominance $\alpha \prec_N \beta$ is in $\mathsf{PSPACE} = \mathsf{coPSPACE}$ (p. 415), so deciding whether there exist $\alpha \neq \beta$ with $\alpha \not\prec_N \beta$ and $\beta \not\prec_N \alpha$ lies in $\mathsf{NPSPACE} = \mathsf{PSPACE} = \mathsf{coPSPACE}$ (indeed deterministically in $\mathsf{PSPACE}$ by iterating over all pairs $\alpha \neq \beta$ in $O(|V|)$ space). Base cases $|V| \in \{0, 1\}$ are trivially complete.

### Section 2 — Lemma 1: 3-Bit `(z_1, z_2, z_3)` Collapse Wrapper (`L29–73`)
- **Definition 5 compliance:** Every $\mathrm{pref}(w)$ depends only on $V \setminus \{w\}$, and setting $p^+(w) := (\mathrm{pref}(w) = 1)$ and $p^-(w) := \neg p^+(w)$ ensures local consistency and local completeness.
- **$S_{\mathrm{top}} = \{z_3 = 1\}$ is a single SCC (`L57`):** Verified all four $(z_1, z_2)$ slices on $z_3 = 1$. Any $(z_1, z_2, 1, x)$ reaches $(0,0,1,x)$ via the $(z_1, z_2)$ 4-cycle $(1,0) \to (1,1) \to (0,1) \to (0,0)$, then reaches $(0,0,1,0^K) \to (1,0,1,0^K) \to^* (1,0,1,y)$ and from there reaches every $(z'_1, z'_2, 1, y)$.
- **$\mathrm{garb} = \{z_3 = 0\} \setminus (\{(0,0,0)\} \times \mathrm{valid})$ merges into $S_{\mathrm{top}}$ (`L58–63`):** Verified all four garbage classes $(1,0,0,x)$, $(1,1,0,x)$, $(0,1,0,x)$, and $(0,0,0,x)$ ($x \notin \mathrm{valid}$) have both an incoming path from $S_{\mathrm{top}}$ and an outgoing path to $S_{\mathrm{top}}$.
- **Closed sink SCCs $V^*_a = \{(0,0,0)\} \times C_a$ (`L64–68`):** Verified $\mathrm{pref}(z_1)=\mathrm{pref}(z_2)=\mathrm{pref}(z_3)=0$ on $V^*_a$ (no $z$-exit), $(1,0,0,x) \to (0,0,0,x)$ enters from $\mathcal{S}$, every garbage-adjacent $x_i$-flip points inward, hypothesis (3) blocks inter-cycle flips, and hypothesis (1) ($|C_a| \ge 3$, automatically $\ge 4$ on the bipartite hypercube) prevents $\mathrm{succ}(u)=v$ and $\mathrm{succ}(v)=u$ from holding simultaneously, so every cycle edge is oriented forward and any internal Hamming-1 chord remains inside $V^*_a$. Thus the condensation DAG is the star $\mathcal{S} \to V^*_a$ ($a = 1, \dots, c$), which is a chain iff $c = 1$ (using $c \ge 1$).
- **Formula size (`L53`):** On $(z_1, z_2, z_3) = (0,0,0)$, $\mathrm{pref}(x_i) = 1 \iff \mathrm{valid}(v) \land (\neg \mathrm{valid}(u) \lor \neg[\mathrm{succ}(v) = u])$, verified against all 5 cases of lines 44–50, giving total size $O(K \cdot S)$ (see Nit 1 below for dummy-variable swap at L53).

### Section 3.1 — `A_5` Barrington DFS (`L78–112`)
- **Commutators (`L81–83`):** Under $(p \circ q)(x) = p(q(x))$, $g_2^{-1} g_1^{-1} g_2 g_1 = g$ holds for all 24 5-cycles $g \in A_5$ (for $\sigma_0 = (0\;1\;2\;3\;4)$, explicitly $g_1 = (0\;2\;4\;3\;1)$ and $g_2 = (0\;1\;4\;2\;3)$ are 5-cycles satisfying $g_2^{-1} g_1^{-1} g_2 g_1 = \sigma_0$, and all 24 5-cycles are conjugate in $S_5$; see Nit 2 below).
- **Barrington Evaluation Claim (`L96–112`):** Checked downward induction on $d = m, \dots, 0$ across all four combinations of $(Q_d, \mathrm{neg}) \in \{\forall, \exists\} \times \{0, 1\}$, leaf parity $x_k = d_k \bmod 2$ ($d_k \in \{0, 2\} \mapsto 0$, $d_k \in \{1, 3\} \mapsto 1$), canonical tuple count $T(m) = (4^{m+1}-1)/3$ ($m \ge 1$, padding quantifier-free $\Psi$ with dummy $\forall x_0$), and composition order. Airtight.

### Section 3.2 — Non-Recursive `next` and `prev` (`L114–125`)
- **`next_digits` (`L116`):** In any canonical tuple, $4$ occurs at most once (trailing entries are $0$), so the `while` loop executes at most once, stepping through all $T(m)$ canonical tuples in exact lexicographic cyclic order.
- **`next(S)` (`L117`):** Because $(d_0, \dots, d_{m-1})$ precede $(h_1, \mathrm{neg}_1, \dots, h_m, \mathrm{neg}_m)$ in $S$, updating $rS$ left-to-right ensures that when bit $j \ge 6m$ is checked/updated, all earlier bits of $rS$ ($d_0, \dots, d_{m-1}$ and $(h_1, \mathrm{neg}_1, \dots, h_k, \mathrm{neg}_k)$) are already finalized, so each $(h_{k+1}, \mathrm{neg}_{k+1})$ depends on only one level of `step_child` ($O(1)$ size).
- **`prev(S)` (`L118–123`):** For $d = 0^m$, wraps to $(4, 0, \dots, 0)$ with constant $(\sigma_0, 0)$. For $d \neq 0^m$ with $p = \max\{k : d_k > 0\}$, no $4$ precedes $p$, so $(h_p, \mathrm{neg}_p)$ in $S$ is active; level $p$ uses one `step_child` on $(h_p, \mathrm{neg}_p, Q_p, d_p - 1)$, level $p + 1$ sets $d'_{p+1} = 4$ whose child is constant $(\sigma_0, 0)$, and levels $\ge p + 2$ are constant $(0, \sigma_0, 0)$. Verified $\mathrm{next}(\mathrm{prev}(S)) = S = \mathrm{prev}(\mathrm{next}(S))$. Airtight.

### Section 3.3 — Register Encoding, Johnson Counter, and `dist_H >= 2` (`L127–161`)
- **Bit layout & counts (`L129–133`):** $M = 9m$, $rS, rS' \in \{0,1\}^{18m}$, $r, r' \in \{0,1\}^6$, $J \in \{0,1\}^L$ with $L = 2M + 12 = 18m + 12 \ge 30$, $K = 54m + 24$, $K + 3 = 54m + 27$. The 6 phases partition $\{0, \dots, 2L - 1\}$ cleanly.
- **Exact cycle partition & zero stray states (`L134–147`):** Verified `pred(succ(u)) = u = succ(pred(u))` across all intra-phase ticks and all 6 phase boundaries ($5 \leftrightarrow 6$, $11 \leftrightarrow 12$, $17 \leftrightarrow 18$, $23 \leftrightarrow 24$, $24+2M-1 \leftrightarrow 24+2M$, $2L-1 \leftrightarrow 0$), including both $\mathrm{old} \neq \mathrm{new}$ and $\mathrm{old} = \mathrm{new}$ cases. Since $\sigma_S$ and $\mathrm{next}$ are bijections, tracing `pred` from any $u \in \mathrm{valid}$ reaches one of the 5 start states at $(S_0, \ell = 0)$, leaving zero stray states and giving $c = 1$ cycle if $\Psi$ is TRUE and $c = 5$ cycles if $\Psi$ is FALSE, each of length $\ge 2L \cdot T(m) \ge 300 \ge 3$.
- **Inter-cycle distance $\mathrm{dist}_H(C_a, C_b) \ge 2$ (`L148–161`):** Verified the Johnson cyclic-distance identity $\mathrm{dist}_H(J(\ell_1), J(\ell_2)) = \min(|\ell_1 - \ell_2|, 2L - |\ell_1 - \ell_2|)$ algebraically for all $L \ge 1$, verified frozen-register separation within all 6 phases and across boundaries $11 \leftrightarrow 12$ and $23 \leftrightarrow 24$, and verified the odd-vs-even $\mathrm{rep}_2$ parity argument (at odd active index $\mathrm{loc} \in \{5, 5, 2M-1, 2M-1\}$) plus full-codeword separation across the remaining 4 boundaries ($5 \leftrightarrow 6$, $17 \leftrightarrow 18$, $24+2M-1 \leftrightarrow 24+2M$, $2L-1 \leftrightarrow 0$). Airtight.

### Section 3.4 — Polynomial Pure-`{AND, OR, NOT}` Formula Size (`L163–171`)
- Confirmed $x_k$ bit index `rS[6k + 4]` matches big-endian `rep2(d_k)` LSB (`3k + 2` $\mapsto$ physical `6k + 4, 6k + 5`).
- Confirmed zero recursive composition across $m$ levels, zero Tseitin variables, and strict polynomial size in $m + |\varphi|$.
- For the exact $O(m^3 + |\varphi|)$ bound on `valid(x)` and $O(m^4 + m|\varphi|)$ total bound, Phase 5 requires factoring the $(m+1)$-way case split over $p_0 = \min\{k : d_k = 4\}$ (or no $4$) outside the conjunction over digit bits $j < \min(t, 6m)$, matching Phase 6's outer $p$-split (see Nit 3 below).

---

## 3. Verification Execution & Independent Adversarial Checks

1. **Provided verifiers (re-run directly):**
   - `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u scratch/probe_goldsmith/verify_ast.py`: exited `0` (`AST_ALL_CHECKS_PASSED`; $m=1$ `8/8` cases, `81` vars, `2/8` all-variable materializations, `133,908` evals; $m=2$ `2/2` cases, `135` vars, `1,500` evals; $m=3$ `1/1` case, `189` vars, `1,040` evals; verified `w not in vars(p^+(w))` and exact unshared tree counts).
   - `PYTHONHASHSEED=1 .venv/bin/python -B -W error -u scratch/probe_goldsmith/verify.py`: exited `0` (`ALL_CHECKS_PASSED`; `24/24` $A_5$ commutators, 4 full-hypercube wrapper tests, $m=1$ `8/8` full trace + `dist_H >= 2` + `4/4` wrapper boundary, $m=2$ `64/64` + `8/8` full trace & `dist_H >= 2`, $m=3$ `160/160`, Johnson distance identity for $L \in \{21, 30, 45\}$).
   - Code audit of [verify.py](../../scratch/probe_goldsmith/verify.py) and [verify_ast.py](../../scratch/probe_goldsmith/verify_ast.py): pure integer/boolean stdlib arithmetic, genuine unshared tree-size counting in `ast_size_and_vars`, exact Definition 5 variable-exclusion assertions, no vacuous checks.
2. **Independent adversarial verifier ([indep_audit.py](../../scratch/audit_goldsmith/indep_audit.py)):**
   - Verified explicit 5-cycle commutator witness $g_1 = (0\;2\;4\;3\;1)$, $g_2 = (0\;1\;4\;2\;3)$ for $\sigma_0 = (0\;1\;2\;3\;4)$ and $S_5$-conjugacy covering all $24/24$ 5-cycles.
   - Re-implemented Lemma 1 from scratch and verified Definition 2 pairwise reachability directly (checking every pair $\alpha \neq \beta$ via all-pairs BFS, plus variable exclusion on every state and bit) on $K = 3$ 6-cycle, $K = 3$ Hamiltonian 8-cycle with chords, and $K = 4$ two 4-cycles at tight $\mathrm{dist}_H = 2$: all passed.
   - Confirmed zero Hamming-1 chords exist inside $\mathrm{valid}$ across all `8/8` $m=1$ instances of $R_\Psi$.
   - Measured unshared tree-AST scaling of `verify_ast.py` through $m = 4$ (`valid_ast` nodes: $m=1$: `79,213`; $m=2$: `1,970,989`; $m=3$: `5,828,824`; $m=4$: `11,828,243`, ratio `2.029 <= (4/3)^3 = 2.370`).
3. **Hygiene check on [notes/draft-proof.md](notes/draft-proof.md), [verify.py](../../scratch/probe_goldsmith/verify.py), and [verify_ast.py](../../scratch/probe_goldsmith/verify_ast.py):** Relative paths only (no absolute URI links), zero internal handles, balanced math delimiters (`8` display-math tokens and `1188` inline-math tokens in the draft).

---

## 4. Minor Non-Blocking Nits (Exact Line Citations)

All four items below are minor editorial/exposition clarifications; none affects correctness of the theorem:

1. **Dummy-variable swap in Lemma 1 size bound ([notes/draft-proof.md](notes/draft-proof.md), `L53`):** Line 53 refers to *"the single-bit predicates $[\mathrm{succ}(u) = v]$"*, whereas lines 44–50 set $u := x|_{x_i = 0}$, $v := x|_{x_i = 1}$ and use $[\mathrm{succ}(v) = u]$. Change `L53` to $[\mathrm{succ}(v) = u]$ for exact consistency.
2. **Self-contained $A_5$ 5-cycle commutator justification ([notes/draft-proof.md](notes/draft-proof.md), `L82–83`):** Simplicity of $A_5$ alone implies $[A_5, A_5] = A_5$ (products of commutators), not immediately that every 5-cycle is a *single* commutator of 5-cycles. Make `L82–83` self-contained without invoking `verify.py` by giving one explicit witness — e.g., $g_1 = (0\;2\;4\;3\;1)$ and $g_2 = (0\;1\;4\;2\;3)$ satisfy $g_2^{-1} g_1^{-1} g_2 g_1 = (0\;1\;2\;3\;4) = \sigma_0$ — and noting that all $24$ 5-cycles are conjugate in $S_5$.
3. **Phase 5 outer $p_0$-factoring for the exact $O(m^4 + m|\varphi|)$ bound ([notes/draft-proof.md](notes/draft-proof.md), `L116–117`, `L167–171`, and [verify_ast.py](../../scratch/probe_goldsmith/verify_ast.py), `L483–500`):** To achieve $O(m^2)$ per tick in Phase 5 (yielding `valid(x)` of size $O(m^3 + |\varphi|)$ and total CP-net size $O(m^4 + m|\varphi|)$ as stated on `L169–171`), state explicitly that the $(m+1)$-way case split on $p_0 = \min\{k : d_k = 4\}$ (or no $4$) is factored *outside* the conjunction over digit bits $j < \min(t, 6m)$, just as Phase 6 factors $p = \max\{k : d_k > 0\}$ outside its suffix conjunction. (In [verify_ast.py](../../scratch/probe_goldsmith/verify_ast.py) `L483–500`, `_p5_nds_digit_is` instead repeats the $p_0$-split per digit bit, giving a still-polynomial $O(m^4 + |\varphi|)$ asymptotic tree size for `valid_ast` and $O(m^5 + m|\varphi|)$ total, though dominated at $m \le 4$ by the $O(m^3)$ `STEP_TABLE` term.)
4. **Minor exposition & promotion-cleanup notes ([notes/draft-proof.md](notes/draft-proof.md), `L1–10`, `L17`, `L25`):**
   - On `L25`, note explicitly that the two $\alpha \not\prec_N \beta$ checks use a deterministic $\mathsf{PSPACE}$ subroutine (or simply iterate deterministically over all $\alpha \neq \beta$ in $O(|V|)$ space) to avoid any ambiguity about calling $\mathsf{coNPSPACE}$ inside $\mathsf{NPSPACE}$.
   - On `L17`, Proposition 10 is in $\mathsf{P}$ (for any representation); the compact formula reductions in the paper are Theorems 2, 4 and Propositions 7–9, 11 (plus Corollary 1).
   - When promoting [notes/draft-proof.md](notes/draft-proof.md) to root `PROOF.md`, remove draft-status header bullets (`L3–7`) and cite `arXiv:1401.3453` alongside `doi:10.1613/jair.2627`.

---

## 5. Pass-2 Verification Addendum (`2026-12-31`)

Re-audited promoted [PROOF.md](PROOF.md) (`196` lines) together with promoted [verify.py](verify.py) and [verify_ast.py](verify_ast.py):

1. **Verifier byte-identity:** Confirmed via SHA-256 that [verify.py](verify.py) (`64de640b...`) and [verify_ast.py](verify_ast.py) (`5ca2bc6d...`) are byte-identical to the audited versions that passed `ALL_CHECKS_PASSED` and `AST_ALL_CHECKS_PASSED` under `PYTHONHASHSEED=1`.
2. **All 4 Pass-1 minor nits verified resolved in [PROOF.md](PROOF.md):**
   - Nit 1 (`L51`): Updated to $[\mathrm{succ}(v) = u]$ matching Lemma 1's $u, v$ convention.
   - Nit 2 (`L80–81`): Added explicit self-contained 5-cycle witness $g_1 = (0\;2\;4\;3\;1)$, $g_2 = (0\;1\;4\;2\;3)$ with $g_2^{-1} g_1^{-1} g_2 g_1 = \sigma_0$ and $S_5$-conjugacy covering all $24$ 5-cycles.
   - Nit 3 (`L114`, `L165`, `L169`): Explicitly states outer $(m+1)$-way $p_0$-factoring in Phase 5 for the $O(m^4 + m|\varphi|)$ bound and accurately documents [verify_ast.py](verify_ast.py)'s unfactored $O(m^4 + |\varphi|)$ / $O(m^5 + m|\varphi|)$ polynomial tree size.
   - Nit 4 (`L1–5`, `L15`, `L23`): Draft headers stripped, `arXiv:1401.3453` added, relative links `[verify.py](verify.py)` / `[verify_ast.py](verify_ast.py)` verified, Proposition 10 noted in $\mathsf{P}$, and Section 1 clarified to deterministic $\mathsf{PSPACE}$ iteration over pairs $\alpha \neq \beta$.
3. **Hygiene & regression check:** Zero broken references, zero new mathematical defects, relative links only, zero internal handles, balanced math delimiters.

**Final Verdict: `PASS`.**
