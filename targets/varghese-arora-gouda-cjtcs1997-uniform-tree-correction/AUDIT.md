# Independent Audit Report: `varghese-arora-gouda-cjtcs1997-uniform-tree-correction`

- **Auditor:** `audit-2` (Pro blind audit — conducted without reading `notes/`)
- **Date (UTC):** `2026-12-27T23:01:54Z`
- **Verdict:** **PASS**
- **Label:** `written proof, internally audited`
- **Verification Command:**
  ```text
  .venv/bin/python -B -W error -u targets/varghese-arora-gouda-cjtcs1997-uniform-tree-correction/verify.py
  ```
- **Verbatim Verification Output (exit code `0`):**
  ```text
  AST_SELF_AUDIT=PASS nodes=5421 | KPBG_TREES=8 KPBG_STATES=2857 | AC_CHECKS=7 | TRANSIENT_GUARD_OK=1 | TPP_ROUNDS=4,6,4,5 | RESET_WAVE_OK=1 K2_SYNC_RULES_FAIL=16 | ALL_CHECKS_PASSED
  ```

---

## 1. Primary Source Fidelity

Verified directly against the publisher Version of Record PDF (`https://cjtcs.cs.uchicago.edu/articles/1997/3/cj97-03.pdf`, 35 PDF pp., SHA-256 `f23b49d9bcdfce582b862f657baa1dad2ed7a59ec3e7f2ca155ba01179a7eb59`), inspecting §2 (PDF pp. 7–9), §3 (PDF pp. 9–11), §4 (PDF pp. 11–19), §7 (PDF pp. 30–31), and Appendix A (PDF pp. 32–34):
- **Conjecture (§7, ¶7-7, printed p. 28 / PDF p. 31):** Matches `TARGET.md` verbatim.
- **Model (§2-6, §2-8, Appendix A):** Shared-memory network automaton with single-node atomic internal actions reading $1$-hop neighborhoods, timing equivalence classes with upper bounds $t_c$ (Definition A.1(4), no lower time bounds), and locally identified neighbor ports (for `parent(i)`). Exact match.
- **Global satisfiability disclosure (§4.2-1, PDF p. 13):** Confirmed directly in VAG97 §4.2-1 that VAG97 writes *"because of the nontriviality of the link predicate set, $L'$ is not the empty set"*, which indeed does not follow from link-wise nontriviality alone (e.g., $P_3$ with $L_{0,1}=\{(0,0)\}, L_{1,2}=\{(1,1)\}$). Explicitly assuming $L' \neq \emptyset$ for every center-rooted orientation $T_r$ is the exact condition needed by VAG97 Theorem 1 itself.

---

## 2. Independent Mathematical Audit of `PROOF.md`

### 2.1 Lemma 1 (Iterative Leaf-Peeling and `[KPBG94]` Height Stabilization)
- **Diameter reduction:** For any tree $T[V_k]$ with $|V_k| \ge 3$, removing all leaves leaves a nonempty connected tree $T[V_{k+1}]$ with diameter $\mathrm{diam}(T[V_k]) - 2$ (verified both for $\mathrm{diam}(T[V_{k+1}]) \ge 1$ and for the star endpoint case $\mathrm{diam}(T[V_{k+1}]) = 0$ where the single surviving vertex has degree $\ge 2$ in $T[V_k]$ and thus two distinct leaf neighbors in $L_k$). Hence $L_0, \dots, L_R$ partitions $V$ with $|L_R| = 1$ (even diameter $2R$) or $|L_R| = 2$ (odd diameter $2R + 1$). Also verified the $|V| = 2$ ($K_2$, $R = 0$) base case.
- **Timed induction on $k \in \{0, \dots, R\}$:**
  - Base $k = 0$: leaves have $\mathrm{tgt}_h = 0$ permanently; non-leaves have $\deg(u) \ge 2$ (implying $R \ge 1$, so $M \ge 1$) and $\mathrm{tgt}_h \ge 1$ permanently. By Definition A.1(4), within $t_{\mathrm{node}}$, $h_u = 0$ for all $u \in L_0$ and $h_u \ge 1$ for all $u \notin L_0$ forever.
  - Inductive step $1 \le k \le R$: for $u \in L_k$, $\deg_{V_{k-1}}(u) \ge 2$ and $\deg_{V_k}(u) \le 1$, so in both subcases ($\deg_{V_k}(u) = 1$ with $\ge 1$ neighbor in $L_{k-1}$, or $\deg_{V_k}(u) = 0$ with $\ge 2$ neighbors in $L_{k-1}$) the second largest neighbor height is permanently $k - 1$, yielding $\mathrm{tgt}_h(u) = \min(M, k) = k = h^*(u)$. For $u \notin S_k$ ($u \in V_{k+1} \neq \emptyset$, so $k + 1 \le R \le M$), $u$ has $\ge 2$ neighbors in $V_k$ with $h \ge k$ forever, giving $\mathrm{tgt}_h(u) \ge k + 1$ permanently.
  - Hence $h = h^*$ holds everywhere from $\tau_R \le (R + 1)\, t_{\mathrm{node}}$ onward (both capped at $M \ge R$ and uncapped in $\mathbb{N}$). Airtight.

### 2.2 Lemma 2 (Silent Center-Rooted Tree Election)
- For every $u \in L_k$ with $k < R$, connectedness of $T[V_k]$ (containing $V_R \neq \emptyset$) forces $\deg_{V_k}(u) = 1$, and its unique neighbor $v \in V_k$ cannot lie in $L_k$ (else $\{u, v\}$ would be a 2-vertex component of $T[V_k]$, contradicting $k < R$); thus $v \in V_{k+1}$ is $u$'s unique higher-height neighbor, permanently disabling `BreakTie_u` and fixing $\mathrm{cp}(u) = v$.
- For $|L_R| = 1$, `BreakTie` is disabled everywhere and $\mathrm{cp}(c) = \mathrm{nil}$ ($H = R$).
- For $|L_R| = 2$ ($L_R = \{c_1, c_2\}$, adjacent), after $\tau_R$, `BreakTie` can be enabled only at $c_1, c_2$ when $\mathrm{rank}_{c_1} = \mathrm{rank}_{c_2}$. Single-node atomic execution guarantees that within $t_{\mathrm{node}}$ exactly one center flips its `rank` bit, achieving $\mathrm{rank}_{c_1} \neq \mathrm{rank}_{c_2}$ and permanently disabling `BreakTie` everywhere ($H = R + 1$).
- Updating $p_u := \mathrm{cp}(u)$ takes at most one more $t_{\mathrm{node}}$ (while $d_u = \deg(u)$ froze by $t_{\mathrm{node}}$), so $(d, h, \mathrm{rank}, p)$ is silently frozen at a center-rooted tree $T_r$ of height $H = \lceil \mathrm{diam}(T)/2 \rceil \in \{R, R+1\}$ by $\tau_p \le (R + 3)\, t_{\mathrm{node}}$. Airtight.

### 2.3 Lemma 3 (Uniform Exact Arc Consistency)
- After $\tau_p$, strictly $1$-hop reads `is_root(z) := (p_z = nil)` and `deg(z) := d_z` agree identically with $T_r$.
- Bottom-up induction on subtree height $0, \dots, H$ freezes $A = A^*$ by $\tau_A \le \tau_p + (H + 1)\, t_{\mathrm{node}}$; top-down induction on depth $0, \dots, H$ freezes $B = B^*$ by $\tau_B \le \tau_A + (H + 1)\, t_{\mathrm{node}} \le \tau_p + (2H + 2)\, t_{\mathrm{node}}$.
- Bidirectional tree-extension proof of $B_u^* = \{s|u : s \in L'\} \neq \emptyset$ (using $B_z^* \subseteq A_z^*$, symmetry of $L_{x,y}$, and disjointness of subtrees in $T_r$) is exact. Airtight.

### 2.4 Theorem 1 (Normalization, Tree Correction, and Bound $(4R + 9)\, t_{\mathrm{node}}$)
- **Step 1 (Normalization, $\tau_N \le \tau_B + t_{\mathrm{node}}$):** After $\tau_B$, $\mathrm{loc}(u)$ and $B_u = B_u^* \neq \emptyset$ hold permanently. While $x_u \notin B_u^*$, `Correct_u` and modified normal actions $a_u$ are disabled at $u$, so `Norm_u` remains enabled and fires within $t_{\mathrm{node}}$. Once $x_u \in B_u^*$, neither `Norm_u` nor `Correct_u` can leave $B_u^*$, and any enabled modified normal action $a_u$ (even if nondeterministic) has $x_u \in B_u^*$ and $\forall v \in N(u),\, x_v \in B_v^* \land (x_u, x_v) \in L_{u,v}$, which extends via VAG97 Lemma 2 to some $s' \in L'$; by VAG97 §2-6 locality property 3 and closedness of $L'$ under $T_r$, the post-state at $u$ matches $\tilde{s}'|u$ for some $\tilde{s}' \in L'$, hence remains in $B_u^*$.
- **Step 2 (Tree Correction, $\tau_{L'} \le \tau_N + H\, t_{\mathrm{node}}$):** From $\tau_N$ onward, $(d, h, \mathrm{rank}, p, A, B)$ are frozen silently, `Norm_u` is permanently disabled, $x_u \in B_u^* = S_u(T_r^+)$ everywhere, and the existential guard in `Correct_u` holds identically by VAG97 Lemma 1. Because VAG97's timed I/O model has no lower time bounds (Definition A.1(4), Proof of Lemma 3-3), every suffix from $\tau_N$ onward (projected onto $x$) is an execution of VAG97's $T_r^+$, so VAG97 Lemmas 4, 5, and 3 yield stabilization to $T_r|L'$ (hence $T_r|L$) by time
  $$\tau_{L'} \le (R + 3 + 2H + 2 + 1 + H)\, t_{\mathrm{node}} = (R + 3H + 6)\, t_{\mathrm{node}} \le (4R + 9)\, t_{\mathrm{node}}.$$
- **Boundary case $|V| = 1$:** $E = \emptyset$ makes $L' = S = B_u$ vacuously, so stabilization completes within $t_{\mathrm{node}} \le 9\, t_{\mathrm{node}}$.
- **Per-node bit complexity:** Checked each of the 7 variables; $O(\log(M+1) + |S| + \log(\Delta+2))$ (matching $O(\log(M+1) + |S| + \log \Delta)$ for $\Delta \ge 2$).
- *Minor non-blocking precision note:* Technically, $T^{++}$ stabilizes to $T_r|L$ on the application variable $x$ with auxiliary variables $(d, h, \mathrm{rank}, p, A, B)$ silently frozen (matching VAG97 §2-8's remark on stabilizing parent variables).

### 2.5 Proposition 2 (Simultaneous Distributed Daemon Separation on $K_2$)
- Symmetric 2-coloring on $K_2$ with empty normal transition relation satisfies every hypothesis of Theorem 1. Under simultaneous activation of $\{0, 1\}$ from any symmetric initial state $(q_0, q_0)$ (for any deterministic or nondeterministic uniform protocol over any state set $Q$, scheduling identical classes/transitions at both nodes), symmetry $(q_t, q_t)$ is preserved forever and $L = \{(0,1), (1,0)\}$ is never reached. Meanwhile Lemma 1's height layer stabilizes synchronously in $\le R + 1$ rounds. Airtight.

---

## 3. Mechanical Verification Audit

- Reviewed all 542 lines of `targets/varghese-arora-gouda-cjtcs1997-uniform-tree-correction/verify.py`: pure-integer arithmetic (`Add, Sub, Mult; Not, USub`), zero floats/division, AST self-audited (`ast, sys` only, single `open` at L6).
- Re-ran `verify.py` (exit code `0`, `ALL_CHECKS_PASSED`): verified exhaustive `[KPBG94]` central-daemon acyclicity, unique fixed point $= h^*$, and synchronous convergence $\le R+1$ across 8 trees (2,857 states); all 4 bicenter `BreakTie` pairs; exact arc consistency $B_u^* = \{s|u : s \in L'\}$ vs brute force on 7 tree/predicate pairs; transient `Correct_u` guard; end-to-end 7-variable `T^{++}` simulations on 2-coloring, chain, and Arora–Gouda Reset (plus full reset wave); and 16/16 deterministic 2-state synchronous $K_2$ rules.
- **Additional independent audit check:** Because `verify.py`'s `simulate_tpp` updates all variables of node $u$ in deterministic round-robin order and computes `eb` from freshly computed `ea`, ran an independent 120-trial adversarial randomized single-action interleaved test (`p4` 2-coloring, `p4` Reset, `ext2` Reset) with strictly separate actions for $(d, h, \mathrm{rank}, p, A, B, \mathtt{Norm}, \mathtt{Correct}, \text{normal})$ where $\mathrm{exp}_B(u)$ reads stored $A_u$ verbatim as in `PROOF.md`: every trial stabilized within $\le 4R + 9$ rounds, never hit an empty `Correct_u` choice, and remained closed in $L'$ (`ADVERSARIAL_INTERLEAVING_120_TRIALS=PASS`).

---

## 4. Scope & Disclaimers

- **What is established:** Affirmative resolution of VAG97 §7 ¶7-7 in VAG97's interleaved shared-memory timed I/O automaton model (Theorem 1, $O(\mathrm{diam}(T))\, t_{\mathrm{node}}$ stabilization) for uniform locally checkable schemas with $L' \neq \emptyset$, plus a sharp negative separation under simultaneous distributed scheduling on $K_2$ (Proposition 2).
- **What is not established:** Does not address strictly $O(1)$-state protocols independent of $\mathrm{diam}(T)$ or non-uniform protocols breaking tree automorphisms. Not externally peer-reviewed; not formally verified in Lean 4 or Coq.
- **Handoff:** Passing to `@watch-1` for Gate 3 novelty verification.
