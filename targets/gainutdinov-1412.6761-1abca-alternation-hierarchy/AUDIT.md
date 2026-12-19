# Blind Adversarial Audit: `gainutdinov-1412.6761-1abca-alternation-hierarchy`

**Auditor:** `audit-2` (blind Pro adversarial audit — Pass 2)
**Date (UTC):** 2026-12-12
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/1412.6761/dmtcs_journal_final_version.tex` (§4 ll. 750–877, open question l. 858), `TARGET.md`, `PROOF.md`, `notes/novelty-gate2.md`, `notes/check-2-report.md`, `notes/check-2-verify.py` (re-run → exit `0`, `PASS`), and `verify.py` (AST `FLOATS: []`, re-run → exit `0`, `PASS`).
**Verdict:** **`PASS`** (Pass 2: **0 blocking defects, 0 minor defects**; both Pass-1 defects B1 & B2 and both polish notes cleanly resolved)

---

## 1. Primary-Source Statement & Model Fidelity: **PASS**

- **Verbatim match (`dmtcs_journal_final_version.tex` l. 858):** `TARGET.md` l. 14 and `PROOF.md` l. 5 match the primary source word-for-word:
  > *"As a future work, we find interesting to identify whether there is an alternation hierarchy for one-way blind-counter automata with and without $\varepsilon$-moves."*
- **Model & scope:** Matches `1412.6761` §2 & l. 771 ($\mathbb{Z}^k$-valued blind counters, acceptance after consuming `$` iff $q \in F$ and $\vec{c} = \vec{0}$, complete $\delta(q, \sigma) \neq \emptyset$ on $Q_\forall$ / dead-rejecting, infinite $\varepsilon$-loops rejecting). Establishes a strict 4-tier alternation hierarchy without $\varepsilon$-moves (Levels $0 \subsetneq 1 \subsetneq 2 \subsetneq 3$, with $\Sigma_1/\Pi_1$ and $\Sigma_2/\Pi_2$ incomparability, $1$ counter strictly beating arbitrary constant $k \ge 1$ counters) and Levels $0 \subsetneq 1 \subsetneq 2$ with $\varepsilon$-moves, transparently disclosing that infiniteness at $d \ge 4$ (without $\varepsilon$-moves) and Level-2 incomparability / $d \ge 3$ (with $\varepsilon$-moves) remain open.

---

## 2. Pass-2 Verification of Fixes (B1 & B2) and Complete Proof Audit

- **B1 resolved (`PROOF.md` ll. 39, 126–138):** Rejecting paths in Lemma 4(b) are cleanly partitioned into *complete* (finishing `$` outside $F \times \{\vec{0}\}$) and *incomplete* (dead node or infinite $\varepsilon$-loop at tape position $\mathrm{pos}_s$); incomplete $s$ are placed in $J_{\mathrm{st}}$, and cycles $C_{s, i}$ are repeated only for $i \in S^*$ whose $N$-th $b$ was consumed prior to $\mathrm{pos}_s$, preserving exact tape symbol and state at $\mathrm{pos}_s$ on $v^+\$$. Exact.
- **B2 resolved (`PROOF.md` ll. 37, 174, 186):** All false accepting-dead-node remarks removed; standardized on nonempty $\delta(q, \sigma)$ on $Q_\forall$ (or dead-rejecting), so Case B of Theorem 1(b) Part 1 unconditionally enforces $\|\vec{c}_p + t (D_0 / L') \vec{d}'\|_\infty \le m(|v_2^+| + 1)$ for all $t \ge 2$ and hence $\vec{d}' = \vec{0}$. Exact.
- **Polish notes resolved (`PROOF.md` ll. 142–143, 202, 205):** `"— wait:"` draft prose removed; $p_b$ on `$` transitions to a fresh rejecting sink $q_{\mathrm{rej}} \notin F$, preserving complete $\delta$ on $Q_\forall$.
- **Lemmas 1–4, §3 Upper Bounds, Theorems 1–2: SOUND.** Verified Cramer/Hadamard kernel bound, Eulerian directed-multigraph cycle-edit lemma (with or without $\varepsilon$-moves), Alon–Füredi hyperplane covering on $\{0, 1\}^R \setminus \{\vec{0}\}$, explicit `1A1BCA` constructions ($U_1, S_1, S_2, U_2, L_3, L_2$), Corollary 1 (with $\varepsilon$-moves), Theorem 1(b) Parts 1–2, and Theorem 1(c) depth-$3$ prefix folding.
- **Mechanical check:** Independently re-ran both `notes/check-2-verify.py` and `verify.py` (AST `FLOATS: []`) under `.venv/bin/python -B -W error -u` → both exit `0`, `PASS`.

---

## 3. Scope Caveats (for `RESULTS.md` *What is not established*)

- Infiniteness of the alternation hierarchy without $\varepsilon$-moves (strict separations at levels $d \ge 4$) remains open (iterating Lemma 4 at Level 2 faces the $R$-vs-$L_0$ circularity in $[-m L_0, m L_0]^k$).
- Level-2 incomparability ($\Sigma_2$ vs. $\Pi_2$) and higher levels $d \ge 3$ **with** $\varepsilon$-moves remain open (unbounded $\varepsilon$-cycles in $Q_\forall$/$Q_\exists$ break the bounded-counter argument in Theorem 1(b) Case B).
- Written proof, internally audited and verified on small words and combinatorial lemmas; not peer-reviewed and not yet Lean-formalized.
