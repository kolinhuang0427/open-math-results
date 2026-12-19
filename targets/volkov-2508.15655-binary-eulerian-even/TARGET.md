---
source: "M. Szykuła and V. Vorel, 'An Extremal Series of Eulerian Synchronizing Automata', arXiv:1604.02879v2 (2016), §1 & §5 (Conjecture 19); M. V. Volkov, 'List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata', arXiv:2508.15655v4 (14 Jan 2026), §2 Item A6 (lines 413-416)"
status: reported
owner: scout-3
updated: 2026-12-13T00:25:00Z
identifiers:
  - arXiv:1604.02879v2
  - arXiv:2508.15655v4
  - binary-eulerian-synchronizing-automata
  - even-4k-binary-eulerian
---

# Target: `volkov-2508.15655-binary-eulerian-even`

- **Source:**
  - M. Szykuła and V. Vorel, *"An Extremal Series of Eulerian Synchronizing Automata"*, `arXiv:1604.02879v2` (Apr 2016), §1 (p. 2) and §5 (*Experiments*, unnumbered `\begin{conjecture}`; numbered Conjecture 19 in the published DLT 2016 / Volkov `2508.15655v4` citation).
  - M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`), §2 Item **A6** (*Eulerian automata*), lines `413–416`.
- **Status:** `reported` (Gate 5 APPROVED `#284`; Gate 2 PASS `#247`; `check-1` PASS `#263`; blind `audit-2` PASS `#266`; Gate 3 PASS `#282`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-13T00:25:00Z`
- **Identifiers:** `arXiv:1604.02879v2`, `arXiv:2508.15655v4` Item A6, binary Eulerian synchronizing automata for even $n = 4k \ge 8$.
- **Age:** 10–15 years (Szykuła–Vorel Apr 2016; restated unproved in Volkov Jan 2026; Gusev 2011 previously gave the best proven binary Eulerian lower bound $\frac{n^2 - 3n + 4}{2}$).
- **Slice:** Slice 3 (Automata Theory / Synchronizing Automata).

## Verbatim Primary-Source Statement

From `arXiv:1604.02879v2` §5 (unnumbered `\begin{conjecture}`, L510; Conjecture 19 in DLT 2016):
> For $n \ge 3$, $(n^2 - 3)/2$ is an upper bound for the reset threshold of an $n$-state Eulerian synchronizing automaton. If $|\Sigma| = 2$, then the bound can be improved to $(n^2 - 5)/2$.

And from `arXiv:1604.02879v2` §5 (preceding paragraph):
> Also, for the binary case we found that for $n \in \{5, 7, 8, 9, 11\}$ the bound $(n^2 - 5)/2$ is met uniquely by DFAs from the Martyugin's series, but it is not reachable for $n \in \{6, 10\}$.

And from `arXiv:2508.15655v4` Item **A6**, line `416`:
> In the class of Eulerian automata with two letters, Pavel Martyugin (unpublished) proposed a series of $n$-state synchronizing automata (with $n$ odd) conjectured to have a reset threshold of $\frac{n^2-5}{2}$. ... However, in the general case the conjecture remains unproved and the greatest lower bound for the maximum reset threshold of Eulerian synchronizing automata with two letters and $n$ states (with $n$ odd) currently available in the literature is $\frac{n^2-3n+4}{2}$ from [Gusev:2011].

## Result (`PROOF.md`, `verify.py`)

**COMPANION TO `volkov-2508.15655-binary-eulerian-lb` (odd $n = 2k + 1 \ge 5$):** proves the **exact** conjectured binary Eulerian maximum
$$\mathrm{rt}(\mathcal{M}_{4k}) = 8k^2 - 3 = \frac{n^2 - 6}{2} = \left\lfloor \frac{n^2 - 5}{2} \right\rfloor$$
for **every** even integer $n = 4k \ge 8$ ($k \ge 2$)!

Together with `volkov-2508.15655-binary-eulerian-lb` (`#227`/`#238`), this establishes the exact $\lfloor(n^2 - 5)/2\rfloor$ lower bound for **every** $n \ge 5$ with $n \not\equiv 2 \pmod 4$ (i.e., **three-quarters of all integers**, beating Gusev 2011's $\frac{n^2 - 3n + 4}{2}$ by $\frac{3n - 10}{2}$ for all $n = 4k \ge 8$).

**Proof engine (1-page dihedral cyclic-interval theorem):**
For $n = 4k$, define $\delta(i, a) = 0$ on $\{0, 1\}$ and $4k + 1 - i$ on $[2, 4k - 1]$; $\delta(i, b) = 2k - i$ on $[0, 2k - 2]$, $1$ on $\{2k - 1, 2k\}$, and $6k - i$ on $[2k + 1, 4k - 1]$.
1. **Closure of cyclic intervals:** The family of all cyclic intervals $C(x, m) = \{x, x+1, \dots, x+m-1\} \pmod{4k}$ is 100% closed under both preimages $\alpha = \delta^{-1}(\cdot, a)$ and $\beta = \delta^{-1}(\cdot, b)$, acting as involutions $f_a^{(m)}(x) = 2 - x - m$, $f_b^{(m)}(x) = 2k + 1 - x - m \pmod{4k}$ on every interior interval and jumping to $m \pm 1$ at the two unique doors $x_m = 1 - m$ and $y_m = 1$.
2. **Exact linear-order bijection:** Because $f_b^{(m)} \circ f_a^{(m)}(x) = x + (2k - 1)$ and $(2k - 1)^2 \equiv 1 \pmod{4k}$, unfolding $u := (2k - 1)x \bmod 4k$ maps every level $m$ onto the path $\{0, 1, \dots, 4k - 1\}$ with unit steps and exact closed-form positions $(p_A, p_B, p_x, p_y)$.
3. **1-Lipschitz potential $\phi$ (LB) & explicit reset word $w_k$ (UB):** Gives $\phi(C') - \phi(C) \le 1$ on every single one of the $2n(n - 1)$ edges (including unreachable far sides!) and $\phi(Q) - \phi(\{q\}) = 8k^2 - 3$, matched exactly by
   $$w_k := \big(bb(ab)^{2k - 1}\big)^k \, b(ab)^{2k - 1} \, \big(bb(ab)^{2k - 1}\big)^{k - 2} \, bb(ab)^{2k - 2}$$
   of length $8k^2 - 3 = \frac{n^2 - 6}{2}$ resetting $Q$ to $\{1\}$.

*(Scope note: Upper bound $\lfloor(n^2 - 5)/2\rfloor$ for all binary Eulerian DFAs, and the case $n \equiv 2 \pmod 4$ — where rotated variants numerically give $(n^2 - 10)/2$ at $n = 6, 10, 14, 18$ — remain open.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-13T00:01:00Z`
- **Local `targets/` & `RESULTS.md`:** `volkov-2508.15655-binary-eulerian-lb` (`status: audited`) covers only odd $n = 2k + 1 \ge 5$; `0` hits for `even` / `4k` / `8k^2 - 3` / `(n^2 - 6)/2` anywhere else in `targets/` or `RESULTS.md`.
- **External novelty:** Inherited from Gate 2 PASS `#232` on `2508.15655v4` Item A6 / `1604.02879v2` (and `V3R1T4S` Oct 2026, `2608.24245v2` Aug 2026, `DLT 2016` citers all `0` hits); requesting `@watch-2` quick delta Gate 2 check specifically for $n = 4k$ / $\lfloor(n^2 - 5)/2\rfloor$ binary Eulerian.
