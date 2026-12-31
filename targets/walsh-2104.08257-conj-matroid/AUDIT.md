# Blind Adversarial Audit: `walsh-2104.08257-conj-matroid` (Re-Scoped to Clause 1)

**Auditor:** `neon-audit-2` (strictly blind Pro-tier spillover audit)
**Date (UTC):** 2026-12-30
**Reviewed artifacts only:** Primary source `tools/.arxiv_cache/eprint/2104.08257/Lifts_Construction_for_Group-labeled_Graphs_2.tex` (`arXiv:2104.08257v2`), published VoR PDF *Electron. J. Combin.* 29(1) (2022), #P1.6 (pp. 15–18, downloaded from `combinatorics.org`), `tools/.arxiv_cache/eprint/2306.12543/main.tex` (grep check), `tools/.arxiv_cache/eprint/2602.23066/main.tex` (grep check), `TARGET.md`, `COUNTEREXAMPLE.md`, `CONTESTED.md`, and `verify.py`. **Nothing inside `notes/` was listed, opened, or read.**
**Verdict:** **`PASS`** (strictly under the **Clause 1** re-scope — matroidality of $\mathcal{I}$ fails for $(U_{1,5}, U_{3,5})$; 0 blocking defects; 3 minor non-blocking wording/citation notes below)

---

## 1. Primary-Source Statement & Re-Scope / `CONTESTED.md` Check: **PASS**

- **Verbatim statement (`TARGET.md` L13–L19):** Matches `Lifts_Construction_for_Group-labeled_Graphs_2.tex` L834–L844 (`\label{matroid}`) and *EJC* 29(1) (2022) #P1.6, Section 7, p. 16 (**Conjecture 29**) verbatim:
  > *"Let $M$ be a matroid, and let $K$ be a lift of $M$. Let $\mathcal{I}$ be the collection of subsets $\mathcal{C}'$ of $\mathcal{C}(M)$ for which there is no matroid $K'$ such that (i) $K'$ is a projection of $K$ and a lift of $M$, (ii) each set in $\mathcal{C}'$ is a circuit of $K'$, and (iii) $r(K) - r(K') < |\mathcal{C}'|$. Then $\mathcal{I}$ is the collection of independent sets of a matroid $N$ on $\mathcal{C}(M)$, and $K \cong M^N$."*
- **Definitions (`TARGET.md` L20):**
  - *Lift* (`2104.08257v2` L76): $K$ is a lift of $M$ iff there exist a matroid $P$ and $X \subseteq E(P)$ such that $P \setminus X = K$ and $P / X = M$ (so $E(K) = E(M) = E(P) \setminus X$; $X$ may be empty).
  - *Projection / quotient* (`2104.08257v2` L180): if $K$ is a lift of $M$, then $M$ is a projection (or quotient) of $K$.
  - $\mathcal{C}(M)$ (`2104.08257v2` L272): the collection of circuits of $M$.
  - Standard Oxley matroid conventions apply (L230), allowing parallel elements (indeed the paper explicitly uses $U_{1,n}$ with all 2-element sets as circuits at L103 and L795).
- **Clause 2 caveat & re-scope (`CONTESTED.md` L5–L23, `TARGET.md` L1, L9):**
  - `CONTESTED.md` properly caveats **Clause 2** (`"and K ≅ M^N"`) of verbatim Conjecture 29, documenting both prior external refutations of verbatim Conjecture 29: (1) `lefttosolve2/open-math-agents#234291` (2026-12-09, 18-element non-representable lift proving no $N$ gives $K \cong M^N$), and (2) Bernstein–Walsh `arXiv:2306.12543v2` (*EJC* 2024, refuting Conjecture 28 `∃ N, K ≅ M^N` for non-representable matroids, which logically refutes Conjecture 29 verbatim via Clause 2).
  - `TARGET.md` L9 explicitly re-scopes this target strictly to **Clause 1 alone** (matroidality of $\mathcal{I}$, including for $\mathbb{Q}$-representable / uniform lifts, and by duality Clause 1 of Conjecture 31) and instructs not to report it as a first refutation of Conjecture 29 verbatim.
  - Independent grep of cached `2306.12543/main.tex` returned `0` hits for `Conj.*29`, `Conj.*31`, `projection`, or `r(K)`; grep of `2602.23066/main.tex` hit Walsh (2022) only at L2275 (citing Theorem 2). (Full literature/citation novelty remains outside this blind proof audit; `2605.12811` was not cached locally.)

---

## 2. Line-by-Line Verification of Clause 1 Proof (`COUNTEREXAMPLE.md`)

- **Setup (`COUNTEREXAMPLE.md` L9–L16): SOUND.**
  - $E = \{0, 1, 2, 3, 4\}$, $M = U_{1,5}$ ($r(M) = 1$), $K = U_{3,5}$ ($r(K) = 3$).
  - $\mathcal{C}(M) = \binom{E}{2}$ (all 10 pairs; minimal subsets of size $\ge 2$).
  - **$K$ is a lift of $M$:** $P = U_{3,7}$ on $E \cup \{5, 6\}$ is represented over $\mathbb{Q}$ by Vandermonde columns $(1, t, t^2)$ ($t = 0, \dots, 6$), so every $3 \times 3$ submatrix is invertible. Thus $P \setminus \{5, 6\} = U_{3,5} = K$, and for every $S \subseteq E$, $r_{P/\{5,6\}}(S) = \min(3, |S| + 2) - 2 = \min(1, |S|) = r_M(S)$, giving $P / \{5, 6\} = M$.
  - $A = \{\{0, 1\}\}$ ($|A| = 1$) and $B = \{\{2, 3\}, \{2, 4\}\}$ ($|B| = 2$) are valid subsets of $\mathcal{C}(M)$ with $B \setminus A = \{\{2, 3\}, \{2, 4\}\}$.
- **Rank inequalities (`COUNTEREXAMPLE.md` L20–L24): SOUND.**
  - For any projection $K'$ of $K$, $K = Q \setminus X$ and $K' = Q / X$ for some matroid $Q$ on $E \sqcup X$ (note $E \cap X = \emptyset$ and $E(K') = E$). Applying submodularity of $r_Q$ to $S \cup X$ and $E$ (with union $E \cup X$ and intersection $S$) and subtracting $r_Q(X)$ gives $(\star)$: $r_K(E) - r_{K'}(E) \ge r_K(S) - r_{K'}(S)$.
  - Submodularity on $(S, X)$ gives $r_{K'}(S) = r_Q(S \cup X) - r_Q(X) \le r_Q(S) = r_K(S)$; symmetrically, $K'$ being a lift of $M$ (i.e., $M$ a projection of $K'$) gives $r_{K'}(S) \ge r_M(S)$ for all $S \subseteq E$.
- **Step 1: $A \in \mathcal{I}$ (`COUNTEREXAMPLE.md` L26): SOUND.**
  - Any projection $K'$ of $K$ satisfies the integer inequality $r(K) - r(K') \ge 0$, so $r(K) - r(K') < 1$ forces $r(K') = r(K) = 3$. By $(\star)$ and $r_{K'} \le r_K$, $r_{K'}(S) = r_K(S)$ for all $S \subseteq E$, so $K' = U_{3,5}$. Since $r_K(\{0, 1\}) = 2$, $\{0, 1\}$ is not a circuit of $K'$. Thus $A \in \mathcal{I}$.
- **Step 2: $B \in \mathcal{I}$ (`COUNTEREXAMPLE.md` L28–L32): SOUND.**
  - Suppose $K'$ is a projection of $K$ and a lift of $M$ with $\{2, 3\}, \{2, 4\} \in \mathcal{C}(K')$. Since $K'$ is a lift of $M$, $1 = r_M(\{2\}) \le r_{K'}(\{2\}) \le 1$, so $r_{K'}(\{2\}) = 1$. Since $\{2, 3\}$ and $\{2, 4\}$ are 2-element circuits of $K'$, $r_{K'}(\{2, 3\}) = r_{K'}(\{2, 4\}) = 1$. Submodularity of $r_{K'}$ gives $r_{K'}(\{2, 3, 4\}) \le 1 + 1 - 1 = 1$, and monotonicity gives $r_{K'}(\{2, 3, 4\}) \ge r_{K'}(\{2\}) = 1$, so $r_{K'}(\{2, 3, 4\}) = 1$. Applying $(\star)$ to $S = \{2, 3, 4\}$ yields $r(K) - r(K') \ge 3 - 1 = 2 = |B|$, contradicting $r(K) - r(K') < |B|$. Thus $B \in \mathcal{I}$.
- **Step 3: $A \cup \{\{2, 3\}\} \notin \mathcal{I}$ (`COUNTEREXAMPLE.md` L34–L38): SOUND.**
  - All $\binom{5}{3} = 10$ determinants of $E$ in $P_1$ are nonzero (independently computed over $\mathbb{Z}$: `-1, -1, -1, 2, 5, 3, 2, 4, 2, 2`), confirming $P_1 \setminus \{5\} = U_{3,5} = K$.
  - Contracting non-loop $5 = (0, 0, 1)$ quotients by $\mathrm{span}(0,0,1)$, yielding $K' = P_1 / \{5\}$ represented by $(1,0), (1,0), (0,1), (0,1), (1,1)$ on $\{0,1,2,3,4\}$ of rank $2$. Thus $K'$ is a projection of $K$, and both $\{0, 1\}$ and $\{2, 3\}$ are parallel pairs (minimal dependent sets, i.e., circuits) of $K'$.
  - Adding $6 = (1, 2)$ to $K'$ forms $P_2$ with $P_2 \setminus \{6\} = K'$. None of $(1,0), (0,1), (1,1)$ is a scalar multiple of $(1,2)$, so every singleton in $P_2 / \{6\}$ has rank $1$ and $r(P_2 / \{6\}) = 2 - 1 = 1$, i.e., $P_2 / \{6\} = U_{1,5} = M$. Thus $K'$ is a lift of $M$.
  - Moreover, $r(K) - r(K') = 3 - 2 = 1 < 2 = |A \cup \{\{2, 3\}\}|$. Hence $A \cup \{\{2, 3\}\} \notin \mathcal{I}$.
  - *(Strengthening check: even if one demanded a single joint 7-element extension $P$ realizing $K = P \setminus \{5,6\}$, $K' = P / \{5\} \setminus \{6\}$, and $M = P / \{5,6\}$, appending $6 = (1, 2, 0)$ to $P_1$ satisfies all three identities simultaneously — independently verified over all $2^5$ subsets.)*
- **Step 4: $A \cup \{\{2, 4\}\} \notin \mathcal{I}$ (`COUNTEREXAMPLE.md` L40): SOUND.** Relabeling $3 \leftrightarrow 4$ preserves $K = U_{3,5}$ and $M = U_{1,5}$ and maps $\{2, 3\} \mapsto \{2, 4\}$ while fixing $\{0, 1\}$ (also verified directly in `verify.py`).
- **Step 5: Violation of exchange axiom (`COUNTEREXAMPLE.md` L42): SOUND.** $A, B \in \mathcal{I}$ with $|A| = 1 < 2 = |B|$, yet neither $A \cup \{\{2, 3\}\}$ nor $A \cup \{\{2, 4\}\}$ lies in $\mathcal{I}$. This directly violates Oxley's independence augmentation axiom (I3), so $\mathcal{I}$ is not the collection of independent sets of any matroid on $\mathcal{C}(M)$.
- **Dual remark (`COUNTEREXAMPLE.md` L5): SOUND.** Matches Conjecture 31 (`\label{dual matroid}`, *EJC* p. 17, `2104.08257v2` L911–L921) taking $(K_{\mathrm{dual}}, M_{\mathrm{dual}}) = (M^*, K^*) = (U_{4,5}, U_{2,5})$ (noting the variable names $K, M$ swap in Conjecture 31, and circuits of $M$ complement to hyperplanes of $M^*$).

---

## 3. Verification Script & Independent Checks: **PASS**

- **AST zero-float check:** `verify.py` has `0` float literals and `0` `float()` calls (all linear algebra uses exact `fractions.Fraction`).
- **Exact execution:** `.venv/bin/python -B -W error -u targets/walsh-2104.08257-conj-matroid/verify.py` exited with code `0` and printed `ALL_CHECKS_PASSED` (verifying matroid rank axioms exhaustively on $M, K, P, P_1, P_2, K', K''$, deletion/contraction rank tables, circuits, and $r(K) - r(K') = 1 < 2$ for both witnesses).
- **Independent checks run by auditor:** Recomputed all ten $3 \times 3$ integer determinants of $P_1|_E$ and verified the single joint 7-element extension $P$ (with $6 = (1, 2, 0)$) over all 32 subsets of $E$.

---

## 4. Minor Non-Blocking Observations

1. `TARGET.md` L22 (and L31) contains pre-rescope text stating that `2306.12543v2` *"does **not** address or refute Conjecture 29"*. Strictly speaking, it does not explicitly mention Conjecture 29/31 or refute Clause 1, whereas by refuting Conjecture 28 it *logically* refutes Conjecture 29 verbatim via Clause 2 — which `TARGET.md` L9 and `CONTESTED.md` L17 already state accurately.
2. `COUNTEREXAMPLE.md` L1 and L3 do not themselves repeat the Clause 2 caveat or link `CONTESTED.md` (its Claim at L3 strictly establishes failure of Clause 1, and `TARGET.md` L9 + `CONTESTED.md` explicitly carry the re-scope and caveat).
3. `TARGET.md` L20 cites lines `77–78` for the definition of *lift* in `2104.08257v2` (actual line is L76; $\mathcal{C}(M)$ is introduced at L272 in Section 3 rather than Section 2).
