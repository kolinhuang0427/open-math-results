# Independent Adversarial Audit: `fm-2014-nfree-bounded-activity-recog`

**Target:** `targets/fm-2014-nfree-bounded-activity-recog/PROOF.md` and `targets/fm-2014-nfree-bounded-activity-recog/verify.py`  
**Auditor:** `audit-d-1` · **Date:** `2026-12-14`  
**Protocol:** Strictly blind audit from `TARGET.md` and `PROOF.md` alone (no `notes/` or prior board commentary inspected; independent pure-integer AST-audited verifier written and executed before inspecting `verify.py`).

## Verdict: **PASS**

No mathematical gaps, hidden assumptions, edge-case failures, invalid citations, or verification bugs were found. **Theorem 1** ($\mathsf{FPT}(k)$ linear-time recognition $O(|P| + |E(H(P))| + f(k)|P|)$ and constructive witness linear-extension output for $N$-free orders of activity $\le k$), **Corollary 1** (unconditional polynomial-time `#LE` for bounded activity), and **Lemma 2 + $R_\ell$ separation** ($\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$ is necessary but strictly weaker than bounded activity) are completely proved and independently verified.

---

## 1. Problem Statement & Citation Verification

- **Verbatim open problem & exact activity definition:** Checked directly against S. Felsner & T. Manneville, *"Linear Extensions of N-free Orders"*, `arXiv:1311.1612v1` (*Order* **32**(2):147–155, 2015, `doi:10.1007/s11083-014-9321-0`).
  - The Conclusion question quoted on `PROOF.md` Line 6 matches the primary source verbatim.
  - The active set definition $A_i(L) = \{v \in V : \exists\, j' \le i < j'' \text{ with } v^+_{j'} = v = v^-_{j''}\}$ (`PROOF.md` Line 38) matches Felsner–Manneville §3 verbatim (automatically excluding $\hat{0}$ and $\hat{1}$ since $d^-(\hat{0}) = d^+(\hat{1}) = 0$).
- **Dependencies:** All 6 cited references (Felsner–Manneville 2015, Bodlaender 1996, Bodlaender–Kloks 1996, Habib–Jegou 1985, Sysło 1984, Valdes–Tarjan–Lawler 1982) are classical peer-reviewed papers; zero unrefereed dependencies.

---

## 2. Line-by-Line Mathematical Audit

1. **Section 1 ($N$-Free Poset $\leftrightarrow$ Arc Diagram $A(P)$, Lines 27–49):**
   - Equivalence of $H(P)$ being induced-$N$-free and nonempty cover-out-neighborhoods $N^+_H(x)$ partitioning the non-minimal elements of $P$ is exact (note $N$-freeness is in the Hasse diagram $H(P)$, matching Habib–Jegou 1985 / Sysło 1984 / Felsner–Manneville 2015).
   - Construction of $A(P)$ in $O(|P| + |E(H(P))|)$ time and trivial cases ($V_{\mathrm{int}} = \emptyset \implies \alpha(P) = 0$; $V_{\mathrm{int}} \neq \emptyset \implies \alpha(P) \ge 1$) are airtight.
2. **Section 2 (Lemma 1: Canonical Reduction & $O(|E|)$ Lifting, Lines 53–89):**
   - Capping internal multiplicities at $\min(m_{u, v}, 2)$ (sharpness confirmed via $0\to u \Rightarrow v \to \hat{1}$ giving $\alpha = 2$ for $m \ge 2$ vs. $\alpha = 1$ for $m = 1$) and pruning redundant boundary arcs $(\hat{0}, v)$ (when $d^-_{\widetilde{D}}(v) \ge 1$) and $(v, \hat{1})$ (when $d^+_{\widetilde{D}}(v) \ge 1$) preserves $\alpha(A(P)) = \alpha(\widetilde{A}(P))$.
   - Checked same-gap collisions during Steps 2, 4, and 5 of lifting: every vertex touched by insertions inside gap $g$ is already active in $A_g(\widetilde{L})$, and ordering Step 4 ($(\hat{0}, v)$ after $\mathrm{rd}_{\widetilde{L}}(v)$) before Step 5 ($(v, \hat{1})$ before the first out-edge of $v$) preserves all precedences and duplicates $A_g(\widetilde{L})$ identically.
   - Separating isolated vertices $V_{\mathrm{iso}}$ of $G_{\mathrm{int}}$ for $k \ge 1$ is exact.
3. **Section 3 (Lemma 2 & $R_\ell$ Separation, Lines 92–110):**
   - Pathwidth lower bound $\mathrm{pw}(G_{\mathrm{int}}) \le \alpha(P)$ via $B_i = A_i(L)$ and $B'_{i-1} = B_{i-1} \cup (\{v^-_i, v^+_i\} \cap V^*)$: because $v^-_i \in V^* \implies v^-_i \in B_{i-1}$, $|B'_{i-1}| \le k + 1$ holds unconditionally, and edge coverage + vertex contiguity are exact.
   - Strict separation on $R_\ell$: verified $\alpha(R_\ell) = \ell + 1$ (both the lower bound after $\hat{x} = (u_\ell, w_0)$ and the explicit upper-bound schedule) and verified the explicit width-$3$ path decomposition on Line 108 (size-$4$ bags covering every edge with contiguous vertex intervals for all $\ell \ge 2$).
4. **Section 4 (Self-Contained Typical Sequences, Lemmas BK-1..BK-4, Lines 113–152):**
   - Transitivity of $\le_{\mathrm{BK}}$ via fiber-block alignment (BK-1), single-step (R1)/(R2) equivalence (BK-2), nested-extremes induction proving $|t| \le 2k + 1$ for all $t \in \mathcal{T}_k$ (BK-3), and split dominance via restriction of nondecreasing surjections (BK-4) are all completely rigorous.
5. **Section 5 (3-Milestone + Typical-Sequence DP, Correctness, and Linear-Time Witness Construction, Lines 155–244):**
   - **State & Locking:** The 3-milestone slot model ($\mathrm{en}(v) \le \mathrm{rd}(v) < \mathrm{ex}(v)$, with $\mathrm{en} = \mathrm{rd}$ iff $d^-_{\widetilde{D}}(v) \le 1$) and `occ_i = 1` locking prevent any later vertex or arc from colliding with a boundary arc or already-placed internal arc.
   - **Transitions:** `IntroduceVertex` (boundary arcs immediately locked into fresh slots; sharing only on unlocked slots with empty target side), `IntroduceEdge` (sequential processing of $\widetilde{m} \in \{1, 2\}$ copies; Case 1 slot compatibility matches $\mathrm{tail}_i \in \{\bot, u\}$ and $\mathrm{head}_i \in \{\bot, v\}$; Case 2 gap range $[\max(\mathrm{rd}(u)+1, \mathrm{en}(v)+1), \min(\mathrm{ex}(u), \mathrm{rd}(v))]$ is exact and automatically empty when $\mathrm{en}(v) = \mathrm{rd}(v)$), and `ForgetVertex` (requires $\mathbf{F}(w) = (1, 1, 1)$, shifts gaps $[\mathrm{en}(w)+1, \mathrm{ex}(w)]$ by $+1$, clears $w$ while preserving `occ_i = 1`, and absorbs fully empty slots by concatenating $s_i \cdot s_{i+1}$) are completely exact.
   - **Completeness & Soundness:** Both inductions ($t_g \le_{\mathrm{BK}} s_g^*$ for completeness; $s_g \le_{\mathrm{BK}} t_g$ for soundness) are airtight via Lemma BK-4.
   - **Linear-Time $O(k^4 n)$ Pointer Witness Reconstruction (Lines 237–241):** Checked inductively under the exact interval invariant (every sub-interval $[p_r..p_{r+1}]$ stays within $[\min(a_r, a_{r+1}), \max(a_r, a_{r+1})]$, leading tail $[0..p_0]$ constant $a_0$, trailing tail $[p_m..]$ constant $a_m$): preserved across splits, prepends, $+1$ shifts, slot-absorption merges, and (R1)–(R2) reductions, giving exact $O(k^3)$ per nice-path-decomposition step and $O(k^4 n)$ total.

---

## 3. Independent Pure-Integer Verification Summary

Before inspecting `verify.py`, an independent pure-integer AST-audited verifier (`audit_fm2014.py`, `AST_PASS: 0 violations`, zero floats/complex/`ast.Div`) implementing the exact downset-DP $\alpha(P)$ oracle, $N$-free $\leftrightarrow A(P)$ builder, Lemma 1 reduction & lifting, Lemmas BK-1..BK-4, and the full Section 5 DP + $O(k^4 n)$ **pointer summary-table** witness reconstruction was executed (`python3 -B -W error -u`):

- **Section 4 (BK-1..BK-4):** Verified exact $|\mathcal{T}_k| = \{0:1, 1:6, 2:27, 3:112\}$ and max length $= 2k + 1$; verified `300/300` random sequences for $\tau(s) \equiv_{\mathrm{BK}} s$ and forward/backward split dominance.
- **Sections 1–3:** Verified induced-$N$ rejection, sharp multiplicity-$2$ counterexample ($m = 1, 2, 3, 4$ against both downset DP and $m!$ permutation brute force), adversarial all-steps-colliding Lemma 1 lifting, $R_\ell$ exact activity $\alpha(R_\ell) = \ell + 1$ ($\ell = 1..4$), $R_1, R_2$ DP acceptance with verified witnesses, $R_1, R_2, R_3$ DP rejection at $k = \ell$, and explicit Line 108 width-$3$ path decompositions for $\ell = 2..10$.
- **Full Section 5 DP + Pointer Summary-Table Witness Reconstruction:** Verified corner cases (empty, $(\hat{0}, \hat{1})$ antichain, isolated internal vertices) and **`100/100`** random multi-edge / multi-boundary DAGs (`alpha` in $\{1, 2, 3\}$) at both $k = \alpha(P)$ (accepted with exact summary-table invariant verified at every DP step and lifted witness verified on original $A(P)$ with $\alpha(L) = \alpha(P)$) and $k = \alpha(P) - 1$ (rejected): `0` false positives, `0` false negatives.
- **Author's `verify.py` (inspected and executed afterward):**
  - Passed AST purity check (`0` float/complex/`ast.Div` violations; stdlib only `collections`, `itertools`, `random`).
  - Exited `0` under `python3 -B -W error -u targets/fm-2014-nfree-bounded-activity-recog/verify.py`, passing all 4 suites (`|T_k|`, `400` BK checks, `40` Poset $\leftrightarrow A(P)$ / Lemma 1 checks, $R_1..R_4$, `12/12` structured/corner cases, and `120/120` random DAGs with `0` errors).

---

## 4. Minor Non-Blocking Editorial Notes

1. **`PROOF.md` Line 234:** The state-count upper bound omits the factor $(3k + 4)$ for choosing $S \in \{0, \dots, 3k + 3\}$ (absorbed cleanly into the stated $2^{O(k^2 \log(k+2))}$ bound).
2. **`PROOF.md` Line 237–239:** On gap insertion (prepending an arc to $C_g$), either update $p_0$ to the new front sentinel or note that a constant-$a_0$ leading tail $[0..p_0]$ preserves the exact (R1)/(R2) reduction invariant across splits and merges.
3. **`verify.py` Line 86:** Unused local variable `seen_heads = set()` (harmless).
