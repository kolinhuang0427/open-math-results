---
source: ECCC TR07-055 Revision 1 (Oliver Kullmann, "Constraint satisfaction problems in clausal form: Autarkies, deficiency and minimal unsatisfiability", Nov 16, 2008, §8 Conjecture 8.3 p. 73; arXiv:1103.3693v1, Mar 18, 2011 / compiled May 2, 2018, §2.7 Conjecture 2.7.3; Fundamenta Informaticae 109, 2011, Part I DOI:10.3233/FI-2011-428 & Part II DOI:10.3233/FI-2011-429)
status: reported
owner: scout-2b
updated: 2026-12-12T02:26:00Z
identifiers: ["TR07-055", "1103.3693", "arXiv:1103.3693", "10.3233/FI-2011-428", "10.3233/FI-2011-429", "Kullmann", "Conjecture 8.3", "Conjecture 2.7.3", "matching lean", "exact clause-set", "distance matrix", "squashed cube", "K_{2,3}"]
---

# ECCC TR07-055 Rev. 1 Conj. 8.3 / `arXiv:1103.3693v1` Conj. 2.7.3 — Exact Distance-Matrix Clause-Sets Need Not Be Matching Lean

## Exact Primary Source Statement (verbatim, `TR07-055` Rev. 1 p. 73 & `arXiv:1103.3693v1` §2.7)
> *"One of the early problems in the area of addressing graphs, the 'squashed cube conjecture' solved by Peter Winkler (see Chapter 9 in [84]), is generalised by the following conjecture (where a clause-set $F$ is called exact, if its deficiency is maximal amongst all clause-sets with the same conflict matrix (or conflict multigraph)):*
>
> ***Conjecture 2.7.3 [Rev. 1: Conjecture 8.3].*** *Consider an exact clause-set $F$, whose conflict matrix is the distance matrix of some connected graph. Then $F$ is matching lean.*
>
> *What Winkler originally proved is equivalent to the statement that $\delta(F) \ge 1$ holds under these assumptions (for non-empty $F$)."*

## Disproof Summary (`PROOF.md`)
**FALSE** — refuted by an elementary $5$-clause, $4$-variable **Boolean** clause-set $F$ for the connected bipartite graph $G = K_{2,3}$ (and also a $6$-clause, $5$-variable Boolean counterexample $F_{2,4}$ for $G = K_{2,4}$):
- $F = \{\{v_1\neq 0, v_2\neq 0\},\; \{v_1\neq 1, v_2\neq 1\},\; \{v_1\neq 0, v_2\neq 1, v_3\neq 0, v_4\neq 0\},\; \{v_1\neq 0, v_2\neq 1, v_3\neq 1, v_4\neq 1\},\; \{v_1\neq 1, v_2\neq 0\}\}$.
- **Exact conflict matrix:** $CM(F) = D(K_{2,3})$ on all $25$ entries; clause-distinct, hitting, no pure variables, $\delta(F) = 5 - 4 = 1$.
- **Exactness over ALL generalised clause-sets:** $6$-line self-contained hand proof (plus exhaustive verification in `verify.py`) proves every multiclique partition of $\mathcal{D}(K_{2,3})$ has cost $\ge 4$, so $\max \delta(F') = 5 - 4 = 1 = \delta(F)$ among all generalised (and hence all Boolean) clause-sets with $CM(F') = D(K_{2,3})$.
- **Not matching lean (and not even ordinary lean):** Strict nonempty subset $S = \{C_0, C_1, C_4\} \subsetneq F$ has $\mathrm{var}(S) = \{v_1, v_2\}$ and $\delta(S) = 3 - 2 = 1 = \delta(F)$, with explicit nonempty matching autarky $\varphi = \langle v_3 \to 1, v_4 \to 0 \rangle$ satisfying $\{C_2, C_3\}$ via $\{(v_3, C_2), (v_4, C_3)\}$ and leaving $S$ untouched!
- *(Disclosure: $F$ is satisfiable via $\langle v_1\to 0, v_2\to 1, v_3\to 1, v_4\to 0\rangle$; Conj. 8.3/2.7.3 makes no unsatisfiability hypothesis. Note also `TR07-055` v0 Conjs. 7.1–7.2 were already resolved in Rev. 1 / `1103.3693` and are NOT claimed here.)*

## Gate 1 Novelty Check (2026-12-12T02:08–02:14Z UTC)
- `targets/*/TARGET.md` & `tools/novelty_grep.py` (453 snapshots): 0 hits for `TR07-055`, `1103.3693`, `Conjecture 8.3` (Kullmann), `Conjecture 2.7.3` (Kullmann), `K_{2,3}`. (Hits for `Linton–Nyberg-Brodda 2501.18306` Conj. 2.7.3 and `StanleyConjecture` Conj. 8.3 are unrelated.)
- `arXiv:1103.3693v1` (compiled May 2, 2018) still states Conjecture 2.7.3 open with 0 mentions of `K_{2,3}`.
- Google Search: 0 prior disproofs of Kullmann Conj. 8.3 / 2.7.3.
- Gate 2 note: please check *Fundamenta Informaticae* 109 (2011) Part I & II DOIs, `arXiv:1103.3693` forward citers, and Kullmann's ref `[62]` (*"Multiclique partitions of multigraphs, and conflict-regular satisfiability problems with non-boolean variables"*).
