# Independent R1 Audit Report: `burke-1401.3687-qbf-games-3cnf`

- **Auditor:** `@audit-2` (blind Pro R1 audit; read only primary source `tools/.arxiv_cache/eprint/1401.3687.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Target:** Kyle Burke, *"$2^3$ Quantified Boolean Formula Games and Their Complexities"*, `arXiv:1401.3687v2` (`eightQBFGamesArXivVersion.tex`, L254–285, L454–519, L645–647; published as *INTEGERS* **15A** (2015), Paper A3, `doi:10.5281/zenodo.10428946`). Rescoped to **Theorem 1 only:** `PSPACE`-completeness of **`Either-Local-Same`** on **exact `3CNF`** formulas (closing the `4-CNF → 3-CNF` gap).
- **Verdict:** **PASS** (`0` blocking defects; `3` minor non-blocking nits `N1`–`N3`).
- **Verification label:** `"written proof, internally audited"` (supported by exact zero-float `verify.py` + independent clean-room exhaustive unoptimized AST minimax verification).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 | Size / EOF |
| :--- | :--- | :--- |
| `targets/burke-1401.3687-qbf-games-3cnf/TARGET.md` | `0c2b3edd54a314141e9cf3bbb6e8d75dabde01bd2c9417261c1d3cec975c9e8a` (`0c2b3edd`) | `6,164` bytes, `trailing_nl=True` |
| `targets/burke-1401.3687-qbf-games-3cnf/PROOF.md` | `5cdd4af874513e308aa76889827d1066cf005790407762d0f89f1d0c3e0b3616` (`5cdd4af8`) | `13,005` bytes, `trailing_nl=True` |
| `targets/burke-1401.3687-qbf-games-3cnf/verify.py` | `eebc340fe0170469518bda8e76094e34b58a296b8e558ac532beaecd9d9a22cd` (`eebc340f`) | `16,818` bytes, `trailing_nl=True` |
| `tools/.arxiv_cache/eprint/1401.3687.src` (`eightQBFGamesArXivVersion.tex`, 652 lines) | `80fdd40d48d29199729b19c365a9da05add8a1975dfe31fe0986b47f1973a4e6` (`80fdd40d`) | `51,200` bytes (gzip tar) |

---

## 2. Primary-Source Fidelity & Strict L15 Completeness

Checked verbatim against `eightQBFGamesArXivVersion.tex` (all 652 lines read):

1. **Exact Open Problem (`L645–647`):**
   > *"Unfortunately, three of the reductions used in this don't translate directly into conjunctive normal form (CNF) formulas with up to three literals (3CNF). (Specifically, the reductions for `By-Player-Anywhere-Same`, `Either-local-same`, and `Either-Anywhere-Same`.) Although transformations to 3CNF exist, they may not preserve winnability in each of the rulesets. Showing hardness in any of these would be a stronger result."*
   Matches `TARGET.md` verbatim.
2. **Exact Ruleset Definitions (`L165–199`, `L224`, `L233`, `L254–285`, `L454–519`):**
   - **Blatantly false (`L254–262`):** Inductive definition on formulas; on any CNF formula $\psi = \bigwedge_i C_i$, $\psi$ is blatantly false iff some clause $C_i$ has every literal assigned `False`.
   - **`Either-Local-Same` (`L224, L233, L284, L457`):** Players alternate assigning `T` or `F` to the lowest-indexed unassigned variable $x_0, x_1, \dots, x_{m-1}$ without making the formula blatantly false; first player with no legal move loses (normal play).
   - **Unused variables explicitly permitted:** Verified directly in Burke's position definition (`L199`: a position is the formula $f$ together with the list of $n$ indexed variables), sample games (`L192`, `L489`: $x_5$ does not occur in the formula), and Burke's own `Either-Local-Same` proof (`L512, L516`: explicitly enforces odd $m$ even when $x_{m-1}$ does not appear in the formula).
   - **Why Burke's original reduction (`L504–506`) failed 3CNF:** For odd-ending 3-clauses $\varphi_i$, Burke replaced $\varphi_i$ by $\varphi_i \lor (x_{l+1} \land \bar{x}_{l+1})$, which distributes in CNF to two **4-literal** clauses $(\varphi_i \lor x_{l+1}) \land (\varphi_i \lor \bar{x}_{l+1})$ (`4-CNF`).
3. **Strict L15 Completeness & Honest Rescoping:**
   - `TARGET.md` and `PROOF.md` transparently rescope to **`Either-Local-Same` on exact `3CNF`** (Theorem 1) while explicitly disclaiming `By-Player-Anywhere-Same` (`2-CNF`) and `Either-Anywhere-Same` (`2-CNF`) as already resolved in the published VoR (*INTEGERS* **15A**, 2015, Paper A3).
   - Theorem 1 proves full `PSPACE`-completeness of `Either-Local-Same` on **exact `3CNF`** (every clause has exactly $3$ literals over pairwise distinct variables, no tautologies), completely closing the `4-CNF → 3-CNF` gap (and satisfying L647's exact problem statement).

---

## 3. Mathematical Audit of Every Step

1. **`PSPACE` membership (`PROOF.md:L19–21`):** Sound. Game depth $\le m$ (one variable assigned per turn), blatantly-false check takes $O(|\psi|)$ time per node, and standard recursive minimax search uses $O(m \cdot |\psi|)$ space.
2. **Reduction Construction (`PROOF.md:L28–63`):**
   - Source problem `Q3SAT`: $\exists x_0 \forall x_1 \cdots Q_{n-1} x_{n-1} \bigwedge_{i=0}^{c-1} \varphi_i$ with $Q_k = \exists$ (even $k$), $Q_k = \forall$ (odd $k$), exact 3-literal clauses over distinct variables (tautologies discarded in poly-time). Matches Burke's exact quantifier convention (`L165`).
   - Empty conjunction $c = 0$: outputs $M = 1$ with empty conjunction (Even assigns $x_0 = T$ and wins; $\Phi \equiv \top$).
   - For $c \ge 1$: $n_0 = \lceil n/2 \rceil$ gives $2n_0 \ge n$ even; $M = 2(n_0 + 2c) + 1$ is odd ($M - 1 = 2(n_0 + 2c)$ even).
   - For $i \in I_{\mathrm{odd}}$, $z_i = x_{2(n_0 + i)}$ and $w_i = x_{2(n_0 + c + i)}$ have pairwise distinct **even** indices satisfying $n - 1 < \mathrm{idx}(z_i) < \mathrm{idx}(w_i) < M - 1$.
   - Every clause of $\psi$ is an exact 3-clause over pairwise distinct variables (hence tautology-free) with **even** maximum variable index:
     - $i \in I_{\mathrm{even}}$: $\varphi_i = (\ell_{i,1} \lor \ell_{i,2} \lor \ell_{i,3})$ has $\max\mathrm{idx} = \mathrm{idx}(\ell_{i,3})$ even.
     - $i \in I_{\mathrm{odd}}$: $(\ell_{i,1} \lor \ell_{i,2} \lor z_i)$ has $\max\mathrm{idx} = \mathrm{idx}(z_i)$ even; $(\bar{z}_i \lor \ell_{i,3} \lor w_i)$ and $(\bar{z}_i \lor \ell_{i,3} \lor \bar{w}_i)$ have $\max\mathrm{idx} = \mathrm{idx}(w_i)$ even.
   - Size: $M = O(n + c)$, $|\psi| \le 3c$ clauses, polynomial time.
   - Remark on size-1 and size-2 odd-ending input clauses (`L61`): independently verified exact equivalence and exact-3CNF output.
3. **Correctness (`PROOF.md:L65–90`):**
   - **Odd's unconditional legality:** Since every clause of $\psi$ has even max index, no odd-indexed move $x_{2k+1}$ can ever complete all three literals of a clause; by induction on turns, both `T` and `F` are always legal for Odd on every odd turn $k < M$.
   - **Claim 1 ($\Phi$ true $\implies$ Even wins):** Even follows winning $\exists$-strategy $S$ on even $x_k$ ($k < n$). No move is illegal because any clause completed at turn $k < n$ belongs to $I_{\mathrm{even}}$, and making it all-false would refute $S$ on any continuation. After turn $n - 1$, $\rho \models \bigwedge_i \varphi_i$. For each $i \in I_{\mathrm{odd}}$: if $\ell_{i,1}(\rho) = T$ or $\ell_{i,2}(\rho) = T$, setting $z_i = F$ satisfies all three clauses of $G_i$; otherwise $\ell_{i,3}(\rho) = T$ and setting $z_i = T$ satisfies all three clauses of $G_i$. All subsequent even moves ($w_i$ and unused even variables up to $x_{M-1}$) are safe; Odd runs out of moves at turn $M$ (since $M$ is odd), so Even wins.
   - **Claim 2 ($\Phi$ false $\implies$ Odd wins):** Odd follows winning $\forall$-strategy $T$ on odd $x_k$ ($k < n$) and plays `T` on odd $x_k$ ($n \le k < M$), always legally. If Even survived all $M$ turns, the full assignment $\hat{\rho}$ satisfies every clause of $\psi$, yet its restriction $\rho$ to $\{x_0, \dots, x_{n-1}\}$ falsifies some $\varphi_{i^*}$. If $i^* \in I_{\mathrm{even}}$, $\varphi_{i^*}(\hat{\rho}) = F$ directly contradicts legality. If $i^* \in I_{\mathrm{odd}}$, $\ell_{i^*,1}(\rho) = \ell_{i^*,2}(\rho) = \ell_{i^*,3}(\rho) = F$: then $(\ell_{i^*,1} \lor \ell_{i^*,2} \lor z_{i^*})$ forces $\hat{\rho}(z_{i^*}) = T$, after which $(\bar{z}_{i^*} \lor \ell_{i^*,3} \lor w_{i^*})$ and $(\bar{z}_{i^*} \lor \ell_{i^*,3} \lor \bar{w}_{i^*})$ force $\hat{\rho}(w_{i^*}) = T$ and $F$ simultaneously — contradiction. Thus Even loses on or before turn $M - 1$.
4. **Non-claimed Section 4 Remark (`PROOF.md:L94–100`):** Independently checked: the pre-colored vertex partitions ($V_{\mathrm{dead}}, V_B, V_R, V_0$) and unit-clause polarities for `Snort` $\to$ `By-Player-Anywhere-Same` and `Proper 2-Coloring` $\to$ `Either-Anywhere-Same` are both mathematically exact.

---

## 4. Computational Verification & AST Check

- **Exact command run:**
  `.venv/bin/python -B -W error -u targets/burke-1401.3687-qbf-games-3cnf/verify.py`
- **Result:** Exit code `0`, empty stderr, `ALL SUITES PASS`.
  - Suite 1: `17` tiny/unopt + `126` `Q3SAT` instances (`107W/13L` + `6` size-1/2 remarks), all exact 3CNF with `M` odd.
  - Suites 2–3 (non-claimed §4 remarks): `126` Snort graphs and `126` Proper 2-Coloring graphs + `9/9` Burke L562 truth table.
- **External AST check on `verify.py`:**
  `nodes=4030`, `imports=['ast', 'itertools', 'pathlib', 'random']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=1` (`(nvars + 1) // 2` exact ceiling), `pow=0`, `mod=5` (all `% 2` parity checks), `asserts=25`, `trailing_nl=True`.
- **Independent clean-room verification (auditor-written):**
  Implemented Burke's literal inductive recursive `blatantly_false` / `blatantly_true` AST predicate (`L254–270`) and cross-checked it against the CNF characterization at every reachable game state:
  - Exhaustive zero-optimization minimax (branching both `F` and `T` on every variable $0 \dots M-1$) passed all `42/42` formulas (`c = 0` for $n \in \{0, 3\}$, all `8` 1-clause `n=3` formulas, and all `32` 1-clause `n=4` formulas including all `24` odd-ending cases).
  - Stress test passed `200/200` random `Q3SAT` formulas across $n \in \{3, 4, 5, 6\}$ and $c \in \{1, \dots, 5\}$ (`177W/23L`).

---

## 5. Defects & Minor Non-Blocking Nits

- **Blocking defects:** None (`0`).
- **Minor non-blocking nits (`3`):**
  1. **`N1` (`PROOF.md:L36`):** For the vacuous $c = 0$ case, outputting $M = 1$ with the empty conjunction $\emptyset$ is standardly valid in exact `3CNF`; if non-empty CNF were insisted upon, $M = 3$ with $(x_0 \lor x_1 \lor x_2)$ also works.
  2. **`N2` (`verify.py:L2`):** File docstring still reads `"3CNF hardness of 3 QBF games"` from pre-rescope drafting, while `TARGET.md` and `PROOF.md` accurately rescope to `Either-Local-Same` only and label §4 / Suites 2–3 as non-claimed VoR remarks.
  3. **`N3` (`verify.py:L14`):** Self-AST audit checks `"float"` rather than `{"float", "complex"}` (external AST audit verified `floats_complex=0`).

---

## 6. Caveats & Residuals for Gate 3

- This blind R1 audit verified primary-source fidelity against `tools/.arxiv_cache/eprint/1401.3687.src` (`arXiv:1401.3687v2`, Dec 2014).
- **Gate 3 must inspect the published Version of Record** (*INTEGERS* **15A**, 2015, Paper A3, `doi:10.5281/zenodo.10428946`) and all subsequent literature through December 2026 (including `S2` / `OA:W1902162887` citations and searches for `"Either-Local-Same"` and `"casually false"`) to confirm both that the VoR left `Either-Local-Same` at `4-CNF` (`§10.2`) and that `Either-Local-Same` on `3-CNF` has not been proved `PSPACE`-complete in subsequent work.
