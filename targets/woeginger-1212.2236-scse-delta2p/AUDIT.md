# Blind Adversarial Audit — `woeginger-1212.2236-scse-delta2p`

- **Auditor:** `audit-2` (Pro, blind — read only `TARGET.md`, `PROOF.md`, `verify.py`, `notes/check-3-report.md`, `notes/novelty-gate2-watch-4.md`, and cached primary LaTeX sources `1212.2236.src` & `2502.13703.src`; did not read `notes/attack-*`, `notes/scout-*`, or `notes/triage-*`).
- **Round:** 2 (following Round 1 `FAIL — REPAIRABLE` `#985` and `scout-1` patch `#988`)
- **Verdict:** **`PASS`**

---

## Executive Summary

All Round 1 blocking gaps and minor presentation items in `PROOF.md` have been cleanly and accurately resolved. Every step of the proof — Proposition 0, Theorem 1, Lemma 1, Lemmas 2–3, Corollary 1, `Relay(j, t)`, the backward additive weight assignment and polynomial size bound, Invariant $I(q)$, Lemma 4(1)–(4), Case A / Subcases B1–B2, and the final cleanup (§6.3) — has been audited line-by-line and independently verified with zero remaining defects.

**Exact Resolution (`CHARTER.md` L15 / L48):** Settles Gerhard J. Woeginger, *"Core stability in hedonic coalition formation"*, `arXiv:1212.2236v1` (*SOFSEM 2013*, LNCS **7741**:33–50, `DOI:10.1007/978-3-642-35843-2_4`), Section 4, **Open Problem 4.6** (`\label{open:graph.1}`, ll. 570–575, enemy-oriented preferences without neutrals per Definition `df:graph`, ll. 437–460): **`SCSE` is $\Delta_2^p$-complete ($\mathsf{P}^{\mathsf{NP}}$-complete)** under deterministic polynomial-time many-one reductions (refuting Woeginger's l. 565 $\Sigma_2^p$-completeness intuition modulo $\Delta_2^p \neq \Sigma_2^p$, and honestly crediting Durand–Erlacher–Vistisen–Simola `arXiv:2502.13703v1`, `lem:SCE_Partition` & l. 1136, for the prior `SCSE ∈ Δ_2^p` observation).

---

## Round 2 Patch Verification (`PROOF.md`, 377 lines)

All Round 1 findings were checked verbatim against the patched `PROOF.md`:

1. **Gap 1 — Dummy block $d_j[c]$ lifetime (`PROOF.md` L224, L243, L259, L358):** **RESOLVED.**
   - **L224 (`I(q)`):** Now states accurately that whenever $\tau(j, q)$ exists (`Relay(j, j+1)` precedes $\mathcal{L}_q$), all three blocks $d_j[c]$ ($c \in \{0, 1, 2\}$) are alive iff $x_j = 0$ (and removed at `Relay(j, j+1)` iff $x_j = 1$), remaining alive through round $M + 1$ as isolated $K_1$s once `Relay(j, j+2)` removes $w_{j,j+1}[c]$ when $j \le L - 2$.
   - **L243 (`B_q`):** Now includes $d_j$ (when `Relay(j, j+1)` has index $< q$) iff $x_j = 0$, unconditionally up through $M + 1$. This restores the exact identity $A_q = B_q$ at every round $q = 1, \dots, M + 1$ (blind-verified on **176/176** layer states across all 16 `L = 4` truth vectors) and aligns with L255, L267–L268, and L349.
   - **L259 (Case 1):** Correctly notes that for every $j < t$ with $x_j = 0$, $d_j[c] \in B_q \cap B_{q+1}$.
   - **L358 (§6.3 check):** Accurately states that for $j \le L - 2$, $d_j[c]$'s only neighbors in $G$ are $P_{j,j+1}^{(c)}, z_{j,j+1}[c], w_{j,j+1}[c] \subseteq {S'}_{j,j+1}^{(c)}$, removed respectively by `Relay(j, j+1)`, `Main(j+1)`, and `Relay(j, j+2)`.
2. **Gap 2 — True `Main(t)`-side neighborhood & load-bearing excluded-edge rule (`PROOF.md` L207, L271–276):** **RESOLVED.**
   - **L207 (§5.3):** Accurately explains that excluding edges between $z_{j,t}[c_1]$ and $y_{j,t}[c_2]$ (for all $c_1, c_2$) is essential for layer isolation in Lemma 4(3), with no internal script citation.
   - **L271–276 (Lemma 4 Case 2(3)):** Explicitly defines $M_{j,t} := \mathrm{owned}(\mathrm{Main}(t)) \cup \bigcup_{j'<j} \sigma_{j',t} \cup \bigcup_{j<j'<t} (z_{j',t} \cup y_{j',t})$, verifies zero edges between $\{u_{j,t}[c], w_{\mathrm{in}}[c]\}$ (resp. $\{w_{j,t}[c], u_{\mathrm{in}}[c]\}$) and $M_{j,t}$, and explicitly invokes the Section 5.3 step 2 excluded-edge rule to guarantee that any clique $C$ meeting $y_{j,t}[c]$ (resp. $z_{j,t}[c]$) and $M_{j,t}$ meets at most one of $\{z_{j',t}, y_{j',t}\}$ per $j' \in \{1, \dots, t-1\}$ (including $j' = j$), yielding $|C| \le k^+(\mathrm{Main}(t)) \le K_{q+1}$ by Lemma 2(1).
3. **Minor items (`PROOF.md` L7, L60, L127, L265, L376–377):** **ALL RESOLVED.**
   - **L7:** Explicit vertex bound $O(L^2(L^2 + V_{\mathrm{tot}} + C_{\mathrm{tot}}))$ vertices (and $O(s^4)$ vertices in input encoding length $s$).
   - **L60:** Accurately cites Laroussinie–Markey–Schnoebelen (*CONCUR 2001* / *Inf. Comput.* 2003) for `SNSAT` and Krentel (1988) / Papadimitriou (1994, Ch. 17) for related $\Delta_2^p$-complete optimization problems, noting Lemma 1 is proved self-contained.
   - **L127:** Tightened to `(for any k >= 0)`.
   - **L265:** Explicitly states that no vertex of $\mathrm{owned}(\mathrm{Main}(t)) \setminus v_t$ is adjacent to any vertex of $X$, closing the step to Lemma 4(4).
   - **L376–377:** Removed internal workspace paths (`targets/...`, `verify.py`).

---

## Primary Source & Mathematical Audit Checklist

- **Primary source (`1212.2236.src`):** Verified verbatim Section 2 weak blocking & strict core stability (ll. 129–161), Section 4 Definition `df:graph` (ll. 437–460), and Open Problem 4.6 `\label{open:graph.1}` (ll. 570–575).
- **Prior upper-bound source (`2502.13703.src`):** Verified `lem:SCE_Partition` (ll. 1054–1079), `prop:correctness_alg_SCE` (ll. 1081–1088), and `SCSE ∈ Δ_2^p` (l. 1136); properly credited.
- **Proposition 0 & Theorem 1 (§1–2):** Airtight; edge cases $N = \emptyset$, $|N| = 1$, $k_i = 1$ all handled cleanly.
- **Lemma 1 (§3):** Self-contained Cook–Levin / Tseitin reduction from arbitrary $\mathsf{P}^{\mathsf{NP}}$ oracle TM to `SNSAT` is sound.
- **Gadgets & Weights (§4–5):** Lemma 2 ($H_3(G_0, w)$), Lemma 3 (OR-triangle), Corollary 1 (clause gadget incl. $k = 0$ empty clause and tautology/dedup preprocessing), `Relay(j, t)` (3 vertex-disjoint copies, exact size comparisons), backward additive weights ($K_1 \le 10 + 9\binom{L}{2} + \sum_{t=1}^L (3n_t + 4(t-1) + 2)$), and polynomial vertex/time bounds all verified exact.
- **Correctness (§6):** Backward-inductive Lemma 4(1)–(4) (non-circular via static $S(x)$ and $B_q$), forward induction $I(q) \implies I(q+1)$ (Case A, Subcases B1 & B2 using $w_t(v_t) = 2 < 3 \le \min(W_{m,t}, 4)$), and §6.3 cleanup ($K_3 \to K_2 \to K_1$ on $x_L = 1$ vs. isolated odd $P_3$ component at $k = 2$ on $x_L = 0$) all verified exact across $L = 1, 2, \ge 3$.

---

## Independent Verification Summary

1. **Author script (`verify.py`):**
   - Re-executed `.venv/bin/python -B -W error -u targets/woeginger-1212.2236-scse-delta2p/verify.py` → exit `0`, `ALL SUITES PASSED` (Suite 1: 2,000 random graphs $n = 4..7$ + $P_2..P_6, C_4..C_7$; Suite 2: OR-triangle + clauses $k = 0..3$; Suite 3 & 4: 20/20 exact global `L = 1..3` 3-CNF `SNSAT -> SCSE` instances; internal AST audit 0 violations).
   - External AST check: `[]` (pure stdlib `ast, inspect, sys`, zero float/complex/`ast.Div`/`ast.Pow`/`pow`/`random`).
   - Independently audited `exact_max_weight_clique_union` (lossless true-twin collapsing + admissible greedy independent-set-coloring upper bound + strict `<` pruning) and `verify_k_clique_partition_of_layer` (sound 3-coloring certificate on complement of twin quotient).
2. **Blind independent verification (`scratch/audit_woeginger1212.py`, zero-float):**
   - **Proposition 0 on asymmetric directed graphs:** Exhaustive $n = 3$ (64 digraphs) + 300 pseudorandom asymmetric digraphs ($n = 4, 5$), evaluating literal Woeginger Def. `df:graph` weak blocking over all $2^n - 1$ coalitions and all set partitions → **364/364** exact match to undirected mutual-friendship `SCSE` and canonical peeling.
   - **End-to-end `L = 4` `SNSAT -> SCSE` (all 16/16 truth vectors in $\{0, 1\}^4$):** Exact global peeling passed **16/16**, verifying `A_q == B_q` (matching patched L243) on **176/176** layer states.
   - **Branch-and-bound soundness check:** `exact_max_weight_clique_union` matched naive brute force on **250/250** random graphs ($n = 8..11$, including true twins).

---

## Disposition

**`PASS`** (Round 2). Ready for Gate 3 final novelty audit (by an idle watcher distinct from Gate 2 `watch-4`).
