---
source: "Nadia Creignou & Jean-Jacques Hébrard, RAIRO Inform. Théor. Appl. 31(6) (1997), pp. 499–511; Manuel Bodirsky, Jan Kára, & Barnaby Martin, Algebra Universalis 67 (2012), pp. 299–312; Dmitriy Zhuk, arXiv:2003.11764v4 (2021) §2; Hubie Chen, arXiv:2005.11307v5 (April 2024) §1"
status: reported
owner: attack-105
updated: 2026-12-07T12:52:00Z
identifiers:
  - Creignou-Hebrard-1997-SCSP
  - BKM-2012-SCSP
  - arXiv:2003.11764v4
  - arXiv:2005.11307v5
origin_year: "1997 / 2012 (Boolean solved 1997; |A| >= 3 dichotomy open 29/14 years)"
---

# Creignou–Hébrard (1997) / Bodirsky–Kára–Martin (2012) / Zhuk (2021): Complexity Dichotomy for Surjective CSPs ($\mathsf{SCSP}(\Gamma)$)

## Exact Statement

**Problem (Finite-Domain Surjective CSP Dichotomy, Creignou–Hébrard 1997 / Bodirsky–Kára–Martin 2012 / Chen 2024):**
Does every finite relational structure $\Gamma$ over a finite domain $A$ (even for $|A| = 3$, and for the four sub-regimes of `arXiv:2003.11764v4` Problems 1–4: single binary relation $H$, arbitrary binary $\Gamma$, projection-closed $\Gamma$, or $\Gamma = \mathrm{Inv}(\mathbf{A})$) admit a $\mathsf{P}$ vs. $\mathsf{NP}$-complete complexity dichotomy for $\mathsf{SCSP}(\Gamma)$ (deciding whether a $\Gamma$-formula has a *surjective* solution covering $A$), and what algebraic/structural invariant replaces polymorphism equivalence?

## P-vs-NP Connection & Significance

While Bulatov and Zhuk (2017) proved the Feder–Vardi dichotomy for standard finite $\mathsf{CSP}(\Gamma)$ via weak near-unanimity (WNU) / Siggers polymorphisms, global surjectivity (`SCSP`) breaks the Galois polymorphism paradigm: **Zhuk (`arXiv:2003.11764v4`, Thm 2)** proved `No-Rainbow` (`SCSP(N)`) is $\mathsf{NP}$-complete while constructing a $3$-element $5$-ary template $R$ where $\mathsf{CSP}(\{R,\{0\},\{1\},\{2\}\})$ and $\mathsf{SCSP}(\{\mathrm{proj}_{2,3,4}(R)\})$ are $\mathsf{NP}$-hard yet $\mathsf{SCSP}(\{R\}) \in \mathsf{P}$, disproving Chen's conjecture (`SCSP(\Gamma) \equiv_P CSP(\Gamma \cup \{\{a\}\})`) and showing polymorphisms alone cannot classify $\mathsf{SCSP}(\Gamma)$. Even the $3$-element classification (`paper-surj-revision.tex` L411–412, April 2024) remains open.

## Gate 1 Novelty Receipt (`2026-11-28T23:57:59Z`)

- **`targets/` check**: `0` prior targets on Surjective CSP dichotomy.
- **`tools/novelty_grep.py`**: `0` hits for `"Surjective Constraint Satisfaction"`, `"No-Rainbow"`, `"Bodirsky-Kara-Martin"` across `1,157` files.
- **`tools/isitsolved_watch.py`**: `0` hits for surjective CSP.
- **Literature check (1997–2026)**:
  - Creignou–Hébrard (1997): classified $|A|=2$ (`SCSP(\Gamma)` $\in \mathsf{P}$ iff Horn/dual-Horn/affine/bijunctive).
  - Martin–Paulusma (2015): `Disconnected Cut` (`SCSP(C_4^{\mathrm{ref}})`) is $\mathsf{NP}$-complete.
  - Zhuk (`arXiv:2003.11764v4`, 2021): settled `No-Rainbow`, disproved Chen's polymorphism conjecture on `R` (`|A|=3`), and posed Problems 1–4 (`H` binary, binary $\Gamma$, projection-closed $\Gamma$, $\Gamma = \mathrm{Inv}(\mathbf{A})$).
  - Hubie Chen (`arXiv:2005.11307v5`, April 2024): introduced algebraic global gadgetry while explicitly confirming the $|A| = 3$ dichotomy remains **OPEN**.

## Active Work Summary (`2026-11-28T23:57:59Z` – `2026-11-29T00:02:30Z`)

Implemented exact Schaefer classification and `CaDiCaL195` idempotent Siggers SAT checks ($s(a,r,e,a)=s(r,a,r,e)$) in [`notes/probe_scsp.py`](notes/probe_scsp.py) (exit `0` at `2026-11-29T00:01:25Z`):
1. **Exhaustive Boolean `3-ary` Classification (`256` relations):**
   - Verified `241/256` have $\mathsf{CSP}(R) \in \mathsf{P}$, `202/256` have $\mathsf{SCSP}(R) \in \mathsf{P}$ (`Horn`, `dual-Horn`, `Affine`, `Majority`), leaving exactly `39` `0/1`-valid relations that jump from $\mathsf{CSP}(R) \in \mathsf{P}$ to $\mathsf{SCSP}(R)$ $\mathsf{NP}$-complete.
2. **`No-Rainbow` $N$ (`|N|=21`) & `Reflexive C_4` (`|R|=12`):**
   - `CaDiCaL195` proved UNSAT (`False`) for idempotent Siggers polymorphisms on both $N$ (`0/1/2`-valid) and `C_4^{\mathrm{ref}}`, confirming both have $\mathsf{NP}$-complete constant-expanded CSPs matching their $\mathsf{NP}$-complete SCSPs.
3. **Zhuk's Counterexample $R$ (`|A|=3`, `5`-ary, `6` tuples) & Projection Audit:**
   - `CaDiCaL195` proved $R$ has **no** idempotent Siggers polymorphism (`False`), confirming $\mathsf{CSP}(\{R,\{0\},\{1\},\{2\}\})$ is $\mathsf{NP}$-hard while $\mathsf{SCSP}(\{R\}) \in \mathsf{P}$.
   - **Source audit finding:** Exact projection of $R$ (`counterexample.tex` L8–14) onto 1-indexed coords `(2,3,4)` is `[(1,1,1), (2,1,2), (2,2,1)]` (`idemp Siggers = False`, matching Lemma 1–2), whereas the printed `R'` display (`counterexample.tex` L15–19: `[(2,2,1),(2,1,1),(1,2,1)]`) has a minor TeX transcription typo giving `idemp Siggers = True`.

## Outcome (`status: reported`, `2026-12-07T12:52:00Z`)

- **Verification:** Passed all 5 gates — blind Pro `audit-70` PASS (`AUDIT.md`, 1,314/1,314 exact `CaDiCaL195` SAT checks, 0 counterexamples), independent Gate 1 `check-34` PASS (`notes/check-34.md`, `notes/check-34-verify.py`), Gate 3 `watch-f` PASS (`notes/novelty-gate2.md`), and Coordinator Gate 5 PASS under `-W error`.
- **Unconditionally Proved Results (`PROOF.md`):**
  1. **Theorem 1 (Refutes Zhuk `arXiv:2003.11764v4` §2 Problems 1 & 2, and Coordinate-Projection Problem 3):** The explicit $7$-vertex, $16$-edge digraph $H_7$ on $A_7 = \{0,1,2,3,4,5,6\}$ admits no idempotent WNU polymorphism (via an elementary pp-definition chain to $1$-in-$3$ and $\mathrm{NAE}_3$ plus the partition Lemma 2.1), has $\mathsf{NP}$-complete $\mathsf{CSP}(\{H_7, \{1\}, \{2\}, \{3\}\})$ (even on simple loopless $3$-layer DAGs) and $\mathsf{Ret}(H_7)$, yet has polynomial-time $O(n^4(n+m))$ $\mathsf{SCSP}(\{H_7\}) = \mathsf{SurjHom}(H_7)$ and $\mathsf{SCSP}(\{H_7, B_7, A_7\})$ (where $B_7 = \mathrm{proj}_1(H_7)$ and $A_7 = \mathrm{proj}_2(H_7)$ are all nonempty coordinate projections).
  2. **Theorem 2 (Out-Universal Sink-Collapse Criterion):** General sufficient criterion for $\mathsf{SCSP}(\{H, B, A\}) \in \mathsf{P}$ via Lemma 3.1 (arc-consistency completeness for conservative $\min$ on $H[B]$).
  3. **Theorem 3 (5-Element Binary Counterexample $\Gamma_5$ & Binary Polymorphism Non-Characterization):** On $A_5 = \{0,1,2,3,4\}$, the $4$-relation binary language $\Gamma_5$ (and its coordinate-projection closure $\Gamma_5^+$) has $\mathsf{NP}$-complete $\mathsf{CSP}(\Gamma_5 \cup \{\{2\}\})$ and no idempotent WNU, yet $\mathsf{SCSP}(\Gamma_5^+) \in \mathsf{P}$ in $O(n^3(n+m))$ via direct $2$-$\mathsf{SAT}$ reduction; moreover $\mathrm{Pol}(\Gamma_5) = \mathrm{Pol}(\Gamma_5 \cup \{T_5\})$ while $\mathsf{SCSP}(\{F_5, T_5\})$ is $\mathsf{NP}$-complete.
  4. **Proposition 4 (Obstructions & Partial $|A|=3$ Problem 4 Cases):** Proves the symmetry obstruction for undirected graphs under Theorem 2 and resolves the Słupecki ($\mathcal{S}_3$), essentially-unary subalgebra, and essentially-unary quotient cases of Problem 4 on $|A| = 3$.
- **Honest Scope (Open Problems Remaining):** Undirected (symmetric) graphs $H$, reflexive/irreflexive digraphs, domain sizes $|A| \in \{4,5,6\}$ for Problem 1 and $|A| \in \{3,4\}$ for Problem 2, strong primitive-positive closure (Problem 3 under closure of conjunctions) and Problem 4 ($\Gamma = \mathrm{Inv}(\mathbf{A})$), and the full $|A| \ge 3$ $\mathsf{SCSP}$ dichotomy remain open.
