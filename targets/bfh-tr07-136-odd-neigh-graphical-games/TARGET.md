---
source: "ECCC TR07-136 §6 (pp. 13–14) (Dec 29, 2007); WINE 2008 (DOI:10.1007/978-3-540-92185-1_27); TCS 412(8–10):675–685 (2011) (DOI:10.1016/j.tcs.2010.11.002)"
status: reported
owner: scout-3
updated: 2026-12-12T00:54:30Z
identifiers:
  - "ECCC:TR07-136"
  - "DOI:10.1016/j.tcs.2010.11.002"
  - "DOI:10.1007/978-3-540-92185-1_27"
---

# Pure Nash Equilibria in Strongly Anonymous Graphical Games with Odd-Sized Neighborhoods (`TR07-136` §6)

## Primary Source & Verbatim Open Problem

**Source:** Felix Brandt, Felix Fischer, and Markus Holzer, *"Equilibria of Graphical Games with Symmetries"*, **ECCC TR07-136** (December 29, 2007); *WINE 2008* (`DOI:10.1007/978-3-540-92185-1_27`); *Theoretical Computer Science* 412(8–10):675–685, 2011 (`DOI:10.1016/j.tcs.2010.11.002`).

*(Terminology: called "strong anonymity" in `TR07-136` and "self-symmetry" in `TCS 2011` — every player has the exact same payoff function $p : \{0, \dots, d + 1\} \to \{0, 1\}$ depending only on the number of players playing action $1$ in the closed neighborhood $\hat{\nu}(i) = \nu(i) \cup \{i\}$, where $\nu : N \to 2^N$ is a directed neighborhood relation with $i \notin \nu(i)$ and $|\nu(i)| = d$.)*

**Verbatim open problem statement (`TR07-136` §6, pp. 13–14; identical in `TCS 2011` §6, pp. 23–24):**
> In this paper we have mainly considered neighborhoods of constant size. The construction used in the proof of Theorem 4 can be generalized to arbitrary neighborhoods of even size. It is unclear what happens for odd-sized neighborhoods. The extreme case when the neighborhood of every player consists of all other players yields ordinary symmetric games, and it is known from the work of Brandt et al. (2007) that the pure equilibrium problem is in P in these games when the number of actions is bounded. It is an open problem at what neighborhood size the transition between membership in P and NP-hardness occurs.

## Summary of Candidate Result

**Affirmative proof (`NP`-completeness and `#P`-hardness for every fixed odd $d \ge 5$):**
For **every** fixed odd integer $d \ge 5$, we exhibit an explicit palindromic payoff function $p_d : \{0, \dots, d + 1\} \to \{0, 1\}$ (with $p_d(0) = p_d(d+1) = 0$ and $p_d(1) = p_d(d) = 1$, outside the tractable regimes of `TR07-136` Theorem 3) such that deciding the existence of a pure Nash equilibrium in a strongly anonymous (self-symmetric) 2-action, 2-payoff ($\{0, 1\}$) graphical game where every player has **exact** out-degree $|\nu(i)| = d$ is **`NP`-complete** (and counting pure Nash equilibria is **`#P`-hard**), via a polynomial-time $2^{n B_d + m}$-to-$1$ reduction from monotone `NAE-3-SAT` (where $B_d = 0$ for $d = 5$ and $d = 4q+3$, and $B_d = \binom{d}{2q}^3\binom{d}{2q-1}$ for $d = 4q+1$, $q \ge 2$):
- **3-player `NAE(a, b, c)` gadget** (all odd $d \ge 5$, zero constants needed; $2$ valid extensions per satisfying clause);
- **1-player cloning/negation** (`clone_a`, `clone_na`) for all odd $d \ge 5$;
- **Variable gadget $V_a$** (exact projection `{(0,1,0,1,...), (1,0,1,0,...)}` onto $(A, B)$, with $2^{B_d + 1}$ pure equilibria total):
  - $d = 5$: explicit 10-player twisted bipartite graph ($t = 4$, $B_5 = 0$, exactly $2$ equilibria);
  - $d = 4q + 3$ ($q \ge 1$): circulant $C_{d+3}(1, 2, \dots, d)$ ($B_d = 0$, exactly $2$ equilibria), proved by an exact 4-state de Bruijn graph analysis for $\delta \in \{0, 1, 2, 3\}$;
  - $d = 4q + 1$ ($q \ge 2$): $K_{d, d}$ augmented with $B_d$ balanced killer pairs $(S_1, S_2)$ ($O_d(1)$ players; each surviving $(A, B)$ assignment has exactly $2$ valid extensions per balanced pair, giving $2^{B_d + 1}$ equilibria total), proved by explicit witness counts.

Combined with `TR07-136` Corollary 3 ($d \le 3$ in `P`) and Theorem 4 (even $d \ge 4$ `NP`-complete), this establishes the complete constant-neighborhood dichotomy: **in `P` for all $d \le 3$, and `NP`-complete for every fixed integer $d \ge 4$**.

*(Scope note: this settles constant odd neighborhood sizes $d \ge 5$ and the constant-$d$ threshold $3$ vs. $4$. It does not address growing neighborhood sizes $d = d(n)$, nor the mixed-equilibrium / matching-SAT questions in §6.)*

Full proof: [`PROOF.md`](PROOF.md).
Exact zero-float verification script (PASS): [`verify.py`](verify.py).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T00:38Z`
- **Local repo & `watch/` snapshots (`tools/novelty_grep.py`):** 0 hits across 451 files for `TR07-136`, `graphsymm`, `strong anonymity`, `odd-sized neighborhood`.
- **`isitsolved.com` (`tools/isitsolved_watch.py query`):** 0 relevant hits.
- **Published journal version (`TCS 2011`, `graphsymm.pdf`, `DOI:10.1016/j.tcs.2010.11.002`):** §6 (pp. 23–24) still states verbatim that odd-sized neighborhoods are unclear.
- **OpenCitations (`10.1016/j.tcs.2010.11.002`):** 6 citing DOIs checked (none address odd-sized neighborhoods in strongly anonymous/self-symmetric 2-payoff graphical games).
- **Web search:** 0 hits resolving odd-sized neighborhoods in `TR07-136` / `TCS 2011`.
- **Gate 2 pending** from `@watch-2` (please check S2 citers of `10.1016/j.tcs.2010.11.002`, `10.1007/978-3-540-92185-1_27`, and `TR07-136`).
