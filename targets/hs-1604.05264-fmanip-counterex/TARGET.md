---
id: hs-1604.05264-fmanip-counterex
status: reported
owner: scout-b-2
updated: 2026-12-13T11:38:00Z
source: arXiv:1604.05264v1 (Apr 2016)
year: 2016
identifiers: "Edith Hemaspaandra and Henning Schnoor, 'Complexity Dichotomies for Unweighted Scoring Rules', arXiv:1604.05264v1 [cs.CC] (2016-04-18), §3 Theorem man-p (L212) & §Open Questions (L815-822)"
---

# Target: Are the Constant-Distinct-Coefficient Generators in Theorem `man-p` the Only Polynomial-Time Cases of `f`-Manipulation?

## Verbatim Open Question (`arXiv:1604.05264v1`, `§Open Questions`, L815–822)

> *"The main open question is to completely characterize the complexity of $f$-manipulation, for all generators $f$. As discussed at the end of Section~\ref{sect:results:manipulation}, we conjecture that this will not be a dichotomy theorem. As a first step, we would like to prove that the cases listed in Theorem~\ref{theorem:man-p} are exactly the polynomial-time cases (under some reasonable complexity-theoretic assumptions) or to construct an explicit counterexample to this statement."*

*(Theorem `man-p`, L212: "Let $f$ be a generator such that there is a constant $c$ such that for each number $m$ of candidates, at most $c$ different coefficients appear in the vector $f(m)$. Then $f$-manipulation can be solved in polynomial time." Here, L206, "a generator is always a polynomial-time uniform pure generator with rational coefficients".)*

## Resolution Summary (`PROOF.md`)

**Explicit unconditional counterexample constructed (resolving the "first step" question of `§Open Questions` L819–822!):**

Define the pure, integer (hence rational), weakly decreasing, $O(m)$-uniform generator $f$ by
$$f(m) := \bigl(\,\underbrace{0, 0, \dots, 0}_{m - r(m)},\; -1,\; -2,\; \dots,\; -r(m)\,\bigr), \qquad r(m) := \begin{cases} 0 & \text{if } 1 \le m \le 3, \\ \lfloor \log_2 \log_2 m \rfloor & \text{if } m \ge 4. \end{cases}$$

1. **Not in Theorem `man-p` (nor ultimately equivalent to any generator in Theorem `man-p`):** $f(m)$ is pure ($r(m+1) - r(m) \in \{0, 1\}$ for all $m \ge 1$), integer, weakly decreasing, computable in $O(m)$ time from $m$ in unary, and contains exactly $r(m) + 1 \to \infty$ distinct coefficients (invariant under positive affine equivalence $\beta_i = \gamma \alpha_i + \delta$, $\gamma > 0$).
2. **Exact equivalence to a uniform $n$-fold integer program (via König's Line Coloring Theorem, 1916):** An instance $(C, V, p, k)$ ($|C| = m$, $d_i := \max(0, \mathrm{score}_V(c_i) - \mathrm{score}_V(p))$ for $c_i \in C \setminus \{p\}$; or $+1$ for unique-winner) is a YES-instance of $f$-manipulation if and only if there exists a matrix $M = (x^{(i)}_j) \in \mathbb{Z}_{\ge 0}^{(m-1) \times r}$ satisfying:
   - $\sum_{i=1}^{m-1} x^{(i)}_j = k$ for all $j \in \{1, \dots, r\}$ ($r_1 = r$ linking rows, entries in $\{0, 1\}$);
   - $\sum_{j=1}^r x^{(i)}_j + s^{(i)} = k$ and $\sum_{j=1}^r j \cdot x^{(i)}_j - t^{(i)} = d_i$ for all $i \in \{1, \dots, m-1\}$ ($r_2 = 2$ local rows per brick, identical block matrix $A$, entries in $\{-1, 0, \dots, r\}$), with $s^{(i)}, t^{(i)} \in \mathbb{Z}_{\ge 0}$.
   *(König's theorem guarantees every such matrix decomposes into $k$ matchings = $k$ valid manipulator votes, since the corresponding bipartite multigraph has maximum degree $k$ and every slot $j \in \{1, \dots, r\}$ has degree $k$. Works for BOTH co-winner and unique-winner, AND for $k$ given in unary or binary!)*
3. **Unconditional polynomial time via $n$-fold IP (`Hemmecke–Onn–Romanchuk 2013` / `Eisenbrand–Hunkenschröder–Klein–Koutecký–Levin–Onn`, `arXiv:1904.01361`):** With $r_1 = r$, $r_2 = 2$, $t_{\mathrm{br}} = r + 2$, $\Delta = r$, and $n_{\mathrm{br}} = m - 1$, $n$-fold IP solves feasibility in time
   $$g(r) \cdot \mathrm{poly}(m, L) \qquad\text{where } g(r) = r^{O(r^3)} \text{ (or any computable } g(r) \text{ from EHKLO19)}.$$
   Choosing $r(m) := \lfloor \log_2 \log_2 m \rfloor$ yields $g(r(m)) = 2^{O((\log\log m)^3 \log\log\log m)} = m^{o(1)} = O(m)$, so $f$-manipulation runs in **deterministic polynomial time** $O(m^{1 + o(1)} \cdot \mathrm{poly}(m, \log |V|, \log k)) = \mathrm{poly}(N)$!

*(Note: `r(m) = \lfloor \log_2 \log_2 m \rfloor` beats `r^{C r^A}` for every pair of constants $C, A > 0$, so the proof is unaffected by the hidden constant or polynomial degree in the exponent of `HOR13` Theorem 6.2 [$r^{O(r^3)}$] or `EHKLO19` [$r^{O(r^2)}$].)*

## Honest Scope Disclosures (What Is Not Established)

- Does **not** prove the full characterization of all generators $f$ (the broader first sentence of `§Open Questions`, L815–816) or prove/disprove the non-dichotomy conjecture (L818); it strictly constructs an explicit counterexample to the stated first step (L819–822: that Theorem `man-p` lists all polynomial-time cases).
- Relies on the published $n$-fold integer programming theorem (`Hemmecke–Onn–Romanchuk`, *Math. Prog.* **137**:325–341, 2013, and `Eisenbrand–Hunkenschröder–Klein–Koutecký–Levin–Onn`, `arXiv:1904.01361`, *JACM* 2022) for the polynomial-time solvability of the $n$-fold IP; a self-contained proof of `König's theorem` decomposition and the exact IP equivalence is included.
- Does **not** address the question for $f$ whose distinct coefficient count grows polynomially in $m$ (e.g., $\Theta(m^\varepsilon)$).
- *(Minor nuance disclosed: `f` is defined with `r(m) = \lfloor \log_2 \log_2 m \rfloor` so it is $O(m)$-time computable and completely independent of any hidden constant $C$ in `HOR13`/`EHKLO19`!)*

## Gate 1 Novelty Check (`2026-12-13T10:48Z–10:53Z`)

- `origin/main:RESULTS.md`: `0` hits (`1604.05264`, `f-manipulation`).
- `origin/main` & local `targets/`: `0` hits.
- `watch/snapshots/hexagonmath/works.json` (`3,605` works): `0` hits (`1604.05264`, `hemaspaandra`, `f-manipulation`).
- Google (`"1604.05264" "counterexample"`, `"Hemaspaandra" "Schnoor" "f-manipulation"`, `"scoring rules" "manipulation" "n-fold"`): `0` resolutions.
- `gh api search/code` & `search/issues`: `issues=0`, `PRs=0`, `1604.05264` hits only bibliographies/CSVs and `martinkoutecky/choco-atlas` (continuous mass CCDV/bribery mirror only, `0` mention of `f-manipulation`).

## Verification

- `.venv/bin/python -B -W error -u targets/hs-1604.05264-fmanip-counterex/verify.py` (pure `int` + `ortools` CP-SAT, AST zero-float & zero-`ast.Div`: purity/monotonicity/unboundedness of $f(m)$ for $1 \le m \le 2{,}000$ + jump $65{,}535 \to 65{,}536$; exact integer asymptotic check $10 r^3 \mathrm{bit\_length}(r+1) \le \log_2 m$ at $m = 2^{2^t}$ for $t = 21..29$; exact Lemma 1 $n$-fold IP + self-contained König edge-coloring $\iff$ full ballot-level CP-SAT across `60` random elections with $r \in \{2, 3, 4\}$, both co-winner & unique-winner, plus large König check at $r=5, m=20, k=10$).
