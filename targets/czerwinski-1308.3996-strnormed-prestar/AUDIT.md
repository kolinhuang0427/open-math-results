# Blind Audit Report — `czerwinski-1308.3996-strnormed-prestar`

- **Auditor:** `audit-3` (independent Pro auditor, blind R1 review; `notes/` unread)
- **UTC timestamp:** `2026-12-29T02:26Z`
- **Verdict:** **PASS**
- **Verification label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/czerwinski-1308.3996-strnormed-prestar/verify.py` (exit `0`)

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
| --- | --- |
| `targets/czerwinski-1308.3996-strnormed-prestar/TARGET.md` | `5d1ef9e70459e87887930cc6b6260c3ffe721c67bbf8b66f2f32c35cfb49b327` |
| `targets/czerwinski-1308.3996-strnormed-prestar/PROOF.md` | `6364ca6495cc323ca42af10e8d3bdb4df96f818fb96e63e60b83e9608496889c` |
| `targets/czerwinski-1308.3996-strnormed-prestar/verify.py` | `ce3bcf8f9bdd3449a0c0608467e563812865241437a24e5de2365577fc13db42` |
| `tools/.arxiv_cache/pdf/1308.3996.pdf` (*LMCS* **9**(3:13):1–29, 2013, primary source) | `31ab7353795dbc5e45365769e2a70181be3cc2d1df0f26e1c41fbb91be1f8b71` |

## 2. Primary-Source Statement Fidelity

Verified directly against `tools/.arxiv_cache/pdf/1308.3996.pdf` (pp. 1–12, 21–29) and `tools/.arxiv_cache/eprint/1308.3996.src` (`main.tex`):

1. **Exact open question (§9 Conclusions, Bullet 5, VoR p. 28, `main.tex:2097–2098`):**
   > *"Finally, we do not know whether the construction of backward reachability set of a regular set for strongly normed MPDAs, even in the weak case, could be performed effectively."*
   Quoted verbatim in both `TARGET.md` and `PROOF.md`. (Note: although p. 3 of the Introduction of `1308.3996.pdf` contains a leftover draft remark saying *"regular and computable"*, Theorem 4.7 on p. 10 and p. 22 explicitly disclaims effectivity, `main.tex:1728–1740` comments out an abandoned weak-case effectivity attempt, and §9 Bullet 5 explicitly leaves the question open even in the weak case.)
2. **Exact definitions match (`1308.3996.pdf` §§2–4):**
   - MPDA rules $(r, X) \to (r', \alpha_1, \dots, \alpha_k)$ popping one symbol $X \in \Sigma_i$ from one stack (top-to-bottom / left-to-right), pairwise-disjoint stack alphabets, no empty-stack test (§2, pp. 4–5).
   - Strong normedness: from every $(r, \beta_1, \dots, \beta_k)$ there is a path to $(r, \varepsilon, \dots, \varepsilon)$ using only state-preserving transitions (§2, p. 6).
   - Regular (recognizable) sets of configurations: finite product monoid morphisms $h_q : \prod_j \Sigma_j^* \to \prod_j M_{q,j}$, equivalently finite unions of products of regular word languages, equivalently tuples of NFAs with accepting tuple sets per control state (§3, pp. 6–7).
   - LaTeX labels verified in `main.tex`: `thm:decid_mpda` = Theorem 4.1 (p. 8 / p. 24), `thm:np1` = Theorem 4.4 (p. 9), `thm:reach-set` = Theorem 4.7 (p. 10 / p. 22), `example_backward_set` = Example 4.10 (p. 10).

## 3. Line-by-Line Mathematical Verification

- **Preliminaries & Product Transition Monoid (`PROOF.md` §1):**
  - After standard $\varepsilon$-elimination on each NFA $\mathcal{B}_{q,j}$, $h_{q,j}(u) = \{(s, t) \mid s \xrightarrow{u}_{\mathcal{B}_{q,j}} t\}$ defines a finite monoid homomorphism onto $M_{q,j} \subseteq \mathcal{P}(S_{q,j}^2)$ with identity $I_{S_{q,j}}$ under left-to-right relation composition, $L_q = h_q^{-1}(N_q)$ (including edge cases $L_q = \emptyset$ and $\Sigma_j = \emptyset$), and each coordinate fiber $h_{q,j}^{-1}(n_j)$ is effectively recognized by a complete DFA on state set $M_{q,j}$.
- **Step 1 — Fully Active Decomposition (`PROOF.md` §2, Eq. (1)):**
  - The equivalence *"every initial symbol occurrence in $x$ is popped along $\pi$"* $\iff$ *"some descendant of every initial symbol occurrence in $x$ participates in a transition"* is exact (an untouched occurrence has only its own copy as descendant until popped).
  - $(\supseteq)$ holds by stack-suffix invariance (MPDA rules never test empty stacks); $(\subseteq)$ holds by taking $u_j$ as the longest unpopped suffix of $s_j$ and using LIFO order on $x_j$ (including $0$-step paths, where $x = y = (\varepsilon, \dots, \varepsilon)$ is vacuously fully active).
- **Step 2 & Lemma 1 — Partition by $(I, b)$ and Upward Closure (`PROOF.md` §2, Eq. (2)):**
  - Partitioning $F_{p,q,m}$ by nonempty stack index set $I \subseteq \{1, \dots, k\}$ and bottom-letter tuple $b \in \prod_{i \in I} \Sigma_i$ cleanly handles empty stacks (including $I = \emptyset$).
  - Simulation invariant in Lemma 1 is airtight: every extra occurrence sits strictly above a skeleton occurrence (in particular above $b_i$); before firing $\tau : (r, X) \to (r', \alpha_1, \dots, \alpha_k)$, any extra occurrences $e_1, \dots, e_s$ covering $X$ on stack $i$ are erased one by one via state-preserving paths $\rho_\ell$ from $(r, \varepsilon, \dots, e_\ell, \dots, \varepsilon)$ to $(r, \varepsilon, \dots, \varepsilon)$ (guaranteed by strong normedness), which by suffix invariance never touch anything below $e_\ell$ or on other stacks; firing $\tau$ preserves the lower-skeleton invariant for all remaining extra occurrences; full activity of $\pi$ forces every skeleton occurrence to be popped, so no extra occurrences can remain at termination, yielding exact endpoint $(q, y)$ via a fully active path.
- **Step 3 & Lemma 2 — Hatted MPDA $\mathcal{A}'$ (`PROOF.md` §2):**
  - (1) $\mathcal{A}'$ preserves exact state-transition pairs (hence weakness) and strong normedness (lifting any state-preserving emptying path of the hat-erasure in $\mathcal{A}$ step-by-step according to the popped top symbol's hat tag).
  - (2) $(\Rightarrow)$: hat-erasure maps $(p, x) \leadsto_{\mathcal{A}'} (q, \hat{y})$ to $(p, x) \leadsto_{\mathcal{A}} (q, y)$; since no rule of $\delta'$ pushes unhatted symbols and $\Sigma_j \cap \widehat{\Sigma}_j = \emptyset$, any unpopped initial occurrence of $x \in \prod_j \Sigma_j^*$ would survive unhatted in $\hat{y}$, impossible (and for $0$-step paths, $x = \hat{y} \Rightarrow x = y = (\varepsilon, \dots, \varepsilon)$, vacuously fully active). $(\Leftarrow)$: lifting a fully active path in $\mathcal{A}$ pops every initial occurrence of $x$, and every pushed symbol is hatted, forcing final configuration $(q, \hat{y})$.
- **Step 4 & Lemma 3 — Non-Circular Decidability Oracle & `ComputeBasis` (`PROOF.md` §2):**
  - **Lemma 3 (`reg ❀ reg` decidability):** Positive semi-procedure enumerates finite paths $S \leadsto_{\mathcal{M}} T$; negative semi-procedure enumerates complete-DFA-tuple regular sets $K$ and verifies (i) $T \subseteq K$, (ii) $S \cap K = \emptyset$, (iii) $\mathrm{Pre}_{\mathcal{M}}(K) \subseteq K$.
    - Verified expressiveness: subset construction lifts any NFA-tuple regular set to a complete-DFA-tuple regular set with accepting tuple set lifted by subset membership.
    - Verified coordinate-wise reachable-pair BFS: (i) is exact even for nondeterministic ($\varepsilon$-free) NFAs $T$ precisely because each $\mathcal{D}_{r,j}$ in $K$ is deterministic and complete; (ii) is exact; (iii) is exact because $\gamma_1, \dots, \gamma_k$ vary independently over $\Gamma_1^*, \dots, \Gamma_k^*$ and both $\mathcal{D}_{r',j}, \mathcal{D}_{r,j}$ are complete DFAs (covering $\alpha_j = \varepsilon$, $\gamma_j = \varepsilon$, and $r = r'$).
    - Verified non-circularity: completeness of the negative semi-procedure uses only the *existence* of a regular $\mathrm{Pre}^*_{\mathcal{M}}(T)$ (guaranteed non-constructively by Steps 1–2 + Higman's & Dickson's Lemmas / CHL13 Theorem 4.7), never effectivity.
  - **Effective regularity of $T'_{q,m}$ and $S'_{p,I,b}(M)$:**
    - $T'_{q,m}$ relabels the complete coordinate DFAs for $h_{q,j}^{-1}(m_j)$ via $a \mapsto \hat{a}$ with dead state on unhatted letters (correctly handling $\varepsilon$ when $m_j = I_{S_{q,j}}$).
    - $S'_{p,I,b}(M)$ handles $r = 0$, ($r \ge 1, I = \emptyset$), and ($r \ge 1, I \neq \emptyset$) cleanly. Each $\mathcal{D}_v$ tracks the longest matched prefix of $v$ ($L(\mathcal{D}_v) = \{u \mid v \not\sqsubseteq_H u\}$, with $L(\mathcal{D}_\varepsilon) = \emptyset$); $F_C$ characterizes $\mathbf{W}_I \setminus \uparrow M$ exactly (including when $(\varepsilon, \dots, \varepsilon) \in M \Rightarrow F_C = \emptyset$); the $\varepsilon$-free NFA $\mathcal{Q}_i$ has no outgoing transitions from $(q, 1)$ and no transitions on $\widehat{\Sigma}_i$, so it reaches $(q, 1)$ on $x_i$ iff $x_i = u_i b_i$ with $u_i \in \Sigma_i^*$ and $q = \delta_{\mathcal{P}_i}^*(q_{0,i}, u_i)$ (even when $u_i$ itself contains or ends in $b_i$).
  - **`ComputeBasis` correctness & termination:**
    - By Lemma 2(2), $S'_{p,I,b}(M) \leadsto_{\mathcal{A}'} T'_{q,m} \iff U \cap C_I(M) \neq \emptyset$.
    - Whenever YES, finite dovetailing over $(w, \pi)$ ordered by $\sum_{i \in I} |w_i| + |\pi|$ terminates and adds $w \in U \setminus \uparrow M$ to $M$.
    - Termination of the outer loop follows immediately from Higman's Lemma + Dickson's Lemma: $(\mathbf{W}_I, \sqsubseteq_H)$ is a WQO, forbidding an infinite sequence with $w^{(s)} \not\sqsubseteq_H w^{(t)}$ ($s < t$).
    - At termination (NO), $U \subseteq \uparrow M \subseteq U$ (by Lemma 1), so $U = \uparrow M$.
- **Step 5 & Corollary 1 (`PROOF.md` §§2–3):**
  - Algebraic substitution into (1)–(2) distributes componentwise concatenation over Cartesian products; each $\uparrow_H \{w_j\}$ has an explicit $(|w_j|+1)$-state NFA; disjoint union of per-term NFAs per stack with union of per-term accepting-state products yields an exact CHL13 §3 NFA-tuple representation of $B_p$ (including $B_p = \emptyset$).
  - Corollary 1 accurately notes that for weak strongly normed MPDAs, Lemma 2(1) preserves weakness and strong normedness of $\mathcal{A}'$, so each Step 2 oracle call can be answered in `NP` via CHL13 Theorem 4.4 (`thm:np1`) without separator enumeration.

No blocking defects were found.

## 4. Non-Blocking Cosmetic Nits

- **N1 (Source line number off by 7):** `TARGET.md` L17 and `PROOF.md` L3 cite `main.tex:2104–2105` for §9 Bullet 5, whereas in `1308.3996.src` (`main.tex`) §9 Bullet 5 is at `main.tex:2097–2098` (VoR p. 28 and verbatim quote are exact).
- **N2 (Illustrative example number in §4 / `verify.py`):** `PROOF.md` L141 and `verify.py` L939 refer to the non-regular forward-set example as `"CHL13 Example 3.1"`, whereas in `arXiv:1308.3996` (VoR p. 10, `main.tex:704–715`) it is **Example 4.8**.
- **N3 (Stale comment & unused helper in `verify.py`):** `verify.py` L965–966 has an outdated comment mentioning symbol `C` for `EX2` while the actual test code (L968–980) uses `B` matching `PROOF.md` L142; `make_upward_dfa_from_basis` (L631–643) is unused dead code.

## 5. Computational & Clean-Room Verification

### 5.1 Target `verify.py` Execution

Executed `.venv/bin/python -B -W error -u targets/czerwinski-1308.3996-strnormed-prestar/verify.py` (exit `0`):

```text
AST_SELF_AUDIT=PASS nodes=8972 | COMP_CHECKS=63 | EX1=22/26 (bases=14) | EX2=26/52 (bases=26) | EX3=16/52 (bases=10) | SEP_CHECKS=4 | ALL_CHECKS_PASSED
```

### 5.2 Independent Clean-Room Re-Verification

Independent Python tests verified:
- **Exact unbounded analytic ground truths** for all three examples of `verify.py` up to total stack length `3`: `EX1` ($\{(s_0, s_1) : X \in s_0 \lor B \in s_1\}$) = `22/26`, `EX2` (`p` with $X \in s_0$, or `q` with $(A \in s_0 \land B \in s_1)$ or $A$ strictly above $X$ in $s_0$) = `26/52`, `EX3` (`q` ending in $A$, or `p` ending in $A$ with $B$ strictly above final $A$) = `16/52` — matching `verify.py` identically.
- **Lemma 2(2) direct equivalence:** exhaustive comparison of hatted reachability in $\mathcal{A}'$ against explicit per-occurrence pop-tracked fully active reachability in a cyclic 2-state, 2-stack strongly normed MPDA across all $34$ `(p, x)` pairs of total length $\le 2$ (`lemma2_pairs=34`, zero discrepancies).
- **Lemma 3 coordinate-wise BFS on nondeterministic NFAs vs complete DFAs:** confirmed exact inclusion/non-inclusion detection when an NFA has both accepting and rejecting runs on the same word.
- **3-stack complement NFA $\mathcal{Q}_i$ edge cases:** verified `596` tuples over mixed unhatted/hatted alphabets including $I = \emptyset$, $M = \emptyset$, $M = \{()\}$, and $(\varepsilon, \varepsilon, \varepsilon) \in M$ (`comp3_checks=596`).
- **Step 5 disjoint-union NFA-tuple reconstruction:** verified on a non-product union of regular products $(\{A^+\} \times \{\varepsilon\}) \cup (\{\varepsilon\} \times \{B^+\})$ across all tuples of total length $\le 4$.

## 6. Verdict Summary

**PASS** (`written proof, internally audited`) — Theorem 1 and Corollary 1 rigorously settle CHL13 §9 Bullet 5 in full generality (both unrestricted and weak strongly normed MPDAs) with `0` blocking defects (3 minor cosmetic nits `N1–N3` recorded above). Ready for Gate 3 novelty review (G2=`watch-2`).
