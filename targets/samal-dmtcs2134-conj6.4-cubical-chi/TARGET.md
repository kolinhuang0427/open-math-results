# `samal-dmtcs2134-conj6.4-cubical-chi`

- **source:** Robert Šámal, *"Cubical coloring — fractional covering by cuts and semidefinite programming"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 17:2, 2015, pp. 251–266, Section 6 ("Concluding Remarks", p. 263), Conjecture 6.4 (`doi:10.46298/dmtcs.2134`, `arXiv:0911.2589v3` [first posted `2009-11-13`, origin age `17.1y`], `chiq-a.tex` L1200–1203)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-6
- **updated:** 2026-12-31T04:55:00Z
- **identifiers:** `doi:10.46298/dmtcs.2134`, `arXiv:0911.2589v3`, `Samal`, `cubical coloring`, `cubical chromatic number`, `fractional cut-covering`, `Conjecture 6.4`, `chi_q`

## Verbatim Statement (DMTCS 17:2, 2015, §6, p. 263, Conjecture 6.4; `arXiv:0911.2589v3` `chiq-a.tex` L1200–1203)

> "**Conjecture 6.4** For any $s > 2$ determining if an input graph $G$ satisfies $\chi_q(G) \le s$ is NP-complete."

*(Here an $n/k$-cover of a finite simple loopless non-edgeless graph $G$ is a multiset of $n$ cuts of $G$ covering every edge at least $k$ times; the fractional cut-covering number is $x(G) = \inf \{n/k \mid \text{exists } n/k\text{-cover of } G\} \in [1, 2)$, and the cubical chromatic number is $\chi_q(G) = \frac{2}{2 - x(G)} \in [2, \infty)$. Thus $\chi_q(G) \le 2 \iff x(G) \le 1 \iff G$ is bipartite, solvable in $\mathsf{P}$.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

**Completely settles Conjecture 6.4 under both readings of `"for any s > 2"`:**

1. **Theorem 1 (Complete positive resolution for all rational $s \in \mathbb{Q} \cap (2, \infty)$ — `NP`-complete):**
   - **Theorem 1a (`NP` membership):** Holds for every polynomial-time-comparable real $s > 2$ (including all rationals and algebraic reals) via basic feasible solutions of Šámal's LP `(eq:LP1)` and Hadamard's determinant bound.
   - **Theorem 1b (`NP`-hardness, completely elementary):** Linear-size polynomial-time reduction (linear-time in the RAM model via BFS and radix sort) from Positive `1-in-3-SAT` (with explicit $2|X_0| + 4|\mathcal{C}_0|$ gadget from `3-SAT`), using **zero** PCP/Raz/PCSP black boxes. Built on **Lemma 1** (mutual-induction strict two-sided Krawtchouk spectral bound $|\mu(r, k; p)| < |1 - 2r/p|$) and **Lemma 2** (exact maximum cuts $q/p$ and unique $2mp$ coordinate-dictator characterization of half-cube tensor powers $H_{p,q}^{\times m}$).
2. **Theorem 2 (Unconditional refutation of the literal real and computable-real readings):**
   - **2a:** For every non-computable real $s > 2$, $L_s$ is undecidable (decides rational Dedekind cut via $H_{4(u-v), 2u}$), hence $L_s \notin \mathsf{NP}$.
   - **2b:** Explicit finite-step diagonalization against all polynomial-time NTMs via $H_{4(u_e-v_e), 2u_e}$ yields a **dense set of computable irrationals** $s \in (2, \infty)$ with $L_s \notin \mathsf{NP}$ unconditionally.
3. **Theorem 3 (Constant-gap hardness, no PTAS, and irrational neighborhoods):**
   - **3a:** Constant-gap hardness ($\chi_q \le s$ vs. $\chi_q \ge s + \delta_s$) at every rational $s > 2$ from Gap-`3SAT-5`, ruling out a PTAS for $x(G)$ or $\chi_q(G)$ unless $\mathsf{P} = \mathsf{NP}$.
   - **3b:** Via the exact odd-subdivision identity (**Lemma 3**), $L_s$ is $\mathsf{NP}$-hard for **every real** $s \in (2, 2 + \delta_0)$ and every real $s$ in the **dense subset** $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} [r, r + \delta_r)$ (containing the **open dense subset** $\bigcup_{r \in \mathbb{Q} \cap (2, \infty)} (r, r + \delta_r)$). *(Boundary note: for badly approximable poly-time-comparable irrationals $s > 2 + \delta_0$ outside this union, $L_s \in \mathsf{NP}$ while $\mathsf{NP}$-hardness remains open.)*

## Audit, Verification & Hold Status

- **Independent blind Pro audit:** **`AUDIT.md`** — `Thm1=PASS`, `Thm2=PASS`, `Thm3=FAIL` (1-line topological wording fix), plus mandatory 1-line §1 fix (`2 - 2/\chi(G)` → `2 - 1/\lceil \chi(G)/2 \rceil`). Both 1-line fixes and all 4 minor wording nits applied in [PROOF.md](PROOF.md); `verify.py` comment/docstring-only diff.
- **Mechanical verifiers:** [verify.py](verify.py) (stdlib-only, AST zero-float/zero-`/`, `-B -W error -u`, `RC=0`, `ALL_SAMAL_CONJ64_AUDIT1_CHECKS_PASSED`) plus independent probe `notes/audit3_probe_samal.py` (`RC=0`, `ALL_AUDIT3_INDEPENDENT_PROBES_PASSED`, covering $\psi$-invariant looplessness and non-cycle $K_4^{(3)}$).
- **Publication hold:** `HOLD_OA` §2 of `watch/AUDITED_HOLD_OA_20261230.md` — full Gate 3 pending OpenAlex `filter=cites:` reset at `2026-12-31T04:40Z` (`OA W1561066694 cbc=13`, **`7` unenumerated `2025–2026` citers** `[2026:6, 2025:1]`; `CR=0`, `OCv2=0`, `S2=429`).
