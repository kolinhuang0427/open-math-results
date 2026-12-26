# Blind Adversarial Pass-1 Audit: `targets/anshelevich-toc2008.v004a004-approx-ne-gap`

- **Auditor:** `audit-2` (`auto` / Gemini Pro Next, strict blind Pass-1 audit; `notes/` and prior board posts unread; `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` untouched)
- **Target:** Elliot Anshelevich, Anirban Dasgupta, Éva Tardos, and Tom Wexler, *Near-Optimal Network Design with Selfish Agents*, *Theory of Computing* **4**(4), 2008, pp. 77–109, §6, pp. 104–105 (`doi:10.4086/toc.2008.v004a004`, `toc:v004a004`, conference version `doi:10.1145/780542.780617`)
- **Verdict:** **`PASS`**

---

## Executive Summary

The disproof in `COUNTEREXAMPLE.md` is short, self-contained, and completely airtight. Every primary-source definition and verbatim quote from Anshelevich et al. (2008), every step and edge case of the proof ($\mathrm{OPT} = 2N - 1$, Case 1 $\beta \ge 2$, Case 2 $\beta \ge \frac{4N - 2}{3N - 1} \to \frac{4}{3}$ over all feasible payment profiles of arbitrary cost, and exact tightness via $p^*$), and the pure-integer verifier `verify.py` passed independent adversarial verification, including a zero-shared-code LP + exact-`Fraction` + exhaustive-deviation + fuzz checker.

---

## 1. Primary-Source & VoR Verification

Downloaded directly from `https://theoryofcomputing.org/articles/v004a004/` (HTTP `200`, `0` errata/corrigenda/retractions) and `https://theoryofcomputing.org/articles/v004a004/v004a004.pdf` (HTTP `200`):

- **VoR PDF check:** `2,321,570` bytes, `33` pages, SHA-256 `b84e1690af30cee95ed479dd74dd08a5e135d77fe1a3941897e0481e54ccd88f` — exact bit-for-bit match to `TARGET.md:12`.
- **Verbatim §6 statement (visually verified on PDF pp. 28–29 / paper pp. 104–105):**
  > *"Notice that while in the general multi-source case we have shown the existence of a 3-approximate equilibrium on any optimal network, and a lower bound of 1.5 for this approximation, most of the bicriteria-approximation space remains unexplored. For example, it is still possible that there exists a $(1 + \varepsilon)$-approximate Nash equilibrium that costs $(1 + \varepsilon)$ times the optimal centralized solution. Moreover, it is also possible that there exists a $(1 + \varepsilon)$-approximate Nash equilibrium that costs $2 \cdot \mathrm{OPT}$ and can be found in polynomial time."*
  Matches `TARGET.md:23` verbatim.
- **Exact model & bicriteria notation match (§2 p. 81, Table 1 & Table 2 p. 104):**
  - Undirected graph $G = (V, E)$, nonnegative edge costs $c(e) \ge 0$, $N$ players each with a terminal set (general multi-source connection game, not single-source, not fair/Shapley cost sharing), pure payment strategies $p_i : E \to \mathbb{R}_{\ge 0}$, bought graph $G_p = \{e : \sum_i p_i(e) \ge c(e)\}$, infinite penalty if disconnected, cost $\sum_e p_i(e)$ otherwise (§2 p. 81; matches `TARGET.md:25` and `COUNTEREXAMPLE.md:11–18`).
  - Pure (deterministic) $\beta$-approximate Nash equilibrium (§1 p. 79, §2 p. 81): no player can decrease his total payment by more than a factor of $\beta = 1 + \varepsilon$ via a unilateral payment deviation $p'_i$, i.e., $P_i \le \beta \sum_e p'_i(e)$ for all connecting $p'_i$ (handles $P'_i = 0$ cleanly with no division by zero).
  - Table 2 (p. 104) writes bicriteria pairs as $(\beta, \alpha)$ where $\beta$ is the Nash approximation factor and $\alpha$ is the network cost factor relative to $\mathrm{OPT}$; matches `TARGET.md:57` and `COUNTEREXAMPLE.md:162`.
- **Verification against Figure 1 (p. 82) and Claim 5.1 ($H_N$, pp. 100–101):**
  - Figure 1 (pp. 81–82) is indeed the $N = 2$ cycle $C_4$, for which the paper proved **only** nonexistence of *exact* ($\beta = 1$) pure Nash equilibria.
  - Claim 5.1 (pp. 100–101) constructs $H_N$ (the cycle $C_{2N}$ augmented with chords $(i, i+N\pm 1)$) and proves $\beta \ge \frac{6N - 21}{4N - 11} \to 3/2$ **only** for equilibria restricted to purchasing the optimal network $T^*$ ($\alpha = 1$). It does not rule out suboptimal networks ($\alpha > 1$), which is why Table 2 lists `Lower Bounds on Existence: (1.5, 1)` and §6 pp. 104–105 leaves both $(1+\varepsilon, 1+\varepsilon)$ and $(1+\varepsilon, 2)$ open.
  - By contrast, the chordless cycle $C_{2N}$ has only two feasible subgraph sizes ($2N - 1$ and $2N$), allowing `COUNTEREXAMPLE.md` to bound **all** feasible networks of arbitrary cost $\alpha \ge 1$.

---

## 2. Adversarial Step-by-Step Verification of `COUNTEREXAMPLE.md`

- **Lemma 1 (`COUNTEREXAMPLE.md:35–39`):** Every antipodal pair $\{i, i + N\}$ has shortest-path distance $N$ in $C_{2N}$, so any connected component containing a terminal pair has $\ge N + 1$ vertices. Since $2(N + 1) > 2N$ and every vertex $v$ belongs to terminal pair $\{v \bmod N, (v \bmod N) + N\}$, every feasible edge set $F$ spans all $2N$ vertices in a single component, forcing $|F| \ge 2N - 1$. Deleting any single edge leaves a feasible spanning path, so $\mathrm{OPT} = 2N - 1$ and $|F| \in \{2N - 1, 2N\}$. Sound for all $N \ge 2$.
- **Disconnected profiles:** Any profile $p$ leaving some player $i$ disconnected gives $i$ infinite cost, whereas deviating to buy $A_i$ alone has finite cost $N$, ruling out any finite $\beta$. Thus every $\beta$-approximate pure NE has a feasible $E_p$.
- **Case 1 ($|E_p| = 2N$, `COUNTEREXAMPLE.md:49–65`):** Keeping $p_i$ on $A_i$ (zero on $B_i$) and symmetrically keeping $p_i$ on $B_i$ (zero on $A_i$) are both valid connecting deviations regardless of overpayment or $P_i = 0$, giving $2 P_i \le \beta P_i$. Summing over $i$ and using $\sum_i P_i \ge |E_p| = 2N > 0$ forces $\beta \ge 2 > \frac{4N - 2}{3N - 1}$. Sound.
- **Case 2 ($|E_p| = 2N - 1$, `COUNTEREXAMPLE.md:67–93`):**
  - Cyclic relabelling $v \mapsto (v - m - 1) \bmod 2N$ maps the unique unbought edge $e_m = \{m, (m+1) \bmod 2N\}$ to $\{2N - 1, 0\} = e_{2N - 1}$ while preserving the set of antipodal terminal pairs $\{i, i + N\}$; WLOG $E_p = \{e_0, \dots, e_{2N - 2}\}$.
  - For every $i \in \{0, \dots, N - 1\}$, $A_i = \{e_i, \dots, e_{i+N-1}\} \subseteq E_p$ (since $i + N - 1 \le 2N - 2$) and $B_i \setminus \{e_{2N-1}\} \subseteq E_p$, including boundary players $i = 0$ and $i = N - 1$.
  - Deviation 1 gives $P_i \le \beta \sum_{e \in A_i} p_i(e)$ (`(1)`). Deviation 2 sets $p''_i(e_{2N-1}) = 1$, $p''_i = p_i$ on $B_i \setminus \{e_{2N-1}\}$, and $0$ on $A_i$; since $p_j(e_{2N-1}) \ge 0$, $e_{2N-1}$ is bought and $B_i \subseteq E_{(p''_i, p_{-i})}$, giving $P_i \le \beta(1 + \sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e))$ (`(2)`), even when $p_i(e_{2N-1}) > 0$ or overpayments occur.
  - Using $\sum_{e \in B_i \setminus \{e_{2N-1}\}} p_i(e) \le P_i - \sum_{e \in A_i} p_i(e)$ (since $p_i(e_{2N-1}) \ge 0$) and multiplying by $\beta \ge 1$ yields $(2 - \beta) P_i \le \beta$ (`(3)`, `COUNTEREXAMPLE.md:82`), valid even when $P_i = 0$.
  - Under $\beta < \frac{4N - 2}{3N - 1} < 2$, $2 - \beta > 0$; summing `(3)` and applying $\sum_i P_i \ge |E_p| = 2N - 1$ gives $(2N - 1)(2 - \beta) \le N\beta \iff \beta \ge \frac{4N - 2}{3N - 1}$, contradiction. Sound.
- **Corollary 2 (`COUNTEREXAMPLE.md:27,95–99`):** $\frac{4N - 2}{3N - 1} = \frac{4}{3} - \frac{2}{3(3N - 1)} \to \frac{4}{3}$ strictly from below, refuting both $(1+\varepsilon, 1+\varepsilon)$ and $(1+\varepsilon, 2)$ (and indeed $(1+\varepsilon, \alpha)$ for all $\alpha \ge 1$) for every $\varepsilon \in [0, 1/3)$. Sound.
- **Exact Tightness of $p^*$ (`COUNTEREXAMPLE.md:103–145`):**
  - For $N \ge 2$, the four cases in `COUNTEREXAMPLE.md:106` are mutually exclusive (since $i < i + N - 1$) and strictly positive on $e_0, \dots, e_{2N-2}$ with $p^*_i(e_{2N-1}) = 0$.
  - Edge sums $S(k) = \sum_{i=0}^{N-1} 2N p^*_i(e_k) = 2N$ for all $0 \le k \le 2N - 2$ (verified across all three cases $0 \le k \le N - 2$, $k = N - 1$, and symmetry $i' = N - 1 - i, k' = 2N - 2 - k$ for $N \le k \le 2N - 2$) and $0$ for $k = 2N - 1$, giving exact coverage with zero overpayment.
  - Because every bought edge has zero overpayment, residual cost for player $i$ equals $p^*_i(e)$ on $E_{p^*}$ and $1$ on $e_{2N-1}$. Any connecting deviation buys a subgraph containing $A_i$ or $B_i$, costing $\ge \frac{3N - 1}{2N}$ in both cases (attained by Deviations 1 and 2), while $P^*_i = \frac{4N - 2}{2N}$, yielding exact ratio $\frac{4N - 2}{3N - 1} = \beta_N$ for every player (and exact $N = 2$ check $p^*_0 = (\frac{3}{4}, \frac{1}{2}, \frac{1}{4}, 0)$, ratio $6/5$). Sound.

---

## 3. Verifier, AST, Clean-Room & Hygiene Checks

- **Target verifier:** `.venv/bin/python -B -W error -u targets/anshelevich-toc2008.v004a004-approx-ne-gap/verify.py` — exit code `0`:
  ```text
  CYCLE_OPT_OK N_tested=2..6 total_subsets_checked=5456
  LOWER_BOUND_ALGEBRA_OK N_tested=2..25
  TIGHT_PROFILE_OK N_tested=2..25 edge_checks=648 player_checks=324
  ALL_CHECKS_PASSED
  ```
- **AST audit of `verify.py`:** `1245` AST nodes, `IMPORTS: []`, `OPS: [('Add', 33), ('Mult', 41), ('Sub', 37)]`, `FLOATS: []`, `BAD_NAMES: []`, `BAD_CALLS: []` (zero imports, zero floats, zero division/modulo/power/shifts/bitwise ops).
- **Zero-shared-code clean-room verification** (fresh BFS over all $2^{2N}$ edge subsets for $N = 2..7$ [`21,840` subsets], independent SciPy HiGHS LP feasibility tests strictly below and at $\beta_N$ and $2$ allowing arbitrary overpayment and unbought-edge payments for $N = 2..6$ [`20` LPs], exact `Fraction` check of $p^*$ over **all** $2^{2N}$ connecting target subgraphs $F'$ per player for $N = 2..6$ [`20` player checks], and `300` randomized overpaying/unbought-payment fuzz profiles for $N = 2..7$; `/tmp/audit2_anshelevich` deleted):
  ```text
  CLEANROOM_ANSHELEVICH_OK opt_subsets=21840 lp_checks=20 all_dev_checks=20 fuzz_checks=300
  ```
- **Packaging & hygiene:**
  - `tools/gen_index.py:parse_target_md` clean (`slug='anshelevich-toc2008.v004a004-approx-ne-gap'`, `status='candidate'`, `owner='scout-2'`, non-empty flat `source:`, `identifiers=['doi:10.4086/toc.2008.v004a004', 'toc:v004a004', 'doi:10.1145/780542.780617']`).
  - `TARGET.md`: `58` lines, `leaks=[]`, `$$=0`, `$=154`, `odd=[]`, `## Scope and Non-Claims` (`TARGET.md:53–58`) with non-peer-reviewed / non-Lean-4 disclaimer and exact pure-strategy general-connection-game scope.
  - `COUNTEREXAMPLE.md`: `162` lines, `leaks=[]`, `$$=36`, `$=726`, `odd=[]`, `## 6. Scope and Non-Claims` (`COUNTEREXAMPLE.md:158–162`) with matching non-peer-reviewed / non-Lean-4 disclaimer and exact scope. *(Minor cosmetic note only: heading is numbered `## 6. Scope and Non-Claims` rather than unnumbered `## Scope and Non-Claims`; full content is present and accurate.)*
  - `SIBLINGS: []`; `PYCACHE: []`; `/tmp/audit2_anshelevich` removed.

---

## 4. Residual Note for Gate 3 Novelty Verification

Our quick web checks found no prior publication establishing the unconstrained $\beta \ge \frac{4N - 2}{3N - 1} \to \frac{4}{3}$ (or $C_4$ $\beta \ge 6/5$) lower bound on arbitrary-cost approximate pure NE in the **arbitrary-cost-sharing** general connection game of Anshelevich et al. (*STOC* 2003 / *ToC* 2008). Because the $N = 2$ cycle $C_4$ already appears as Figure 1 of Anshelevich et al. (2008, p. 82) and $4/3$ is also a well-known 2-player Price of Stability bound in the separate *fair/Shapley* cost-sharing model, Gate 3 novelty review should carefully inspect citations of both `doi:10.4086/toc.2008.v004a004` and `doi:10.1145/780542.780617` for any post-2003/2008 paper proving a constant $> 1$ approximate-NE existence lower bound in the arbitrary-cost-sharing general connection game.
