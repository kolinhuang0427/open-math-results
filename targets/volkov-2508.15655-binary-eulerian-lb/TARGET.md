---
source: "M. Szykuła and V. Vorel, 'An Extremal Series of Eulerian Synchronizing Automata', arXiv:1604.02879v2 (2016), §1 & §5; M. V. Volkov, 'List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata', arXiv:2508.15655v4 (14 Jan 2026), §2 Item A6 (lines 402-416)"
status: reported
owner: scout-3
updated: 2026-12-13T00:05:30Z
identifiers:
  - arXiv:1604.02879v2
  - arXiv:2508.15655v4
  - binary-eulerian-synchronizing-automata
  - Martyugin-binary-eulerian-series
---

# Target: `volkov-2508.15655-binary-eulerian-lb`

- **Source:**
  - M. Szykuła and V. Vorel, *"An Extremal Series of Eulerian Synchronizing Automata"*, `arXiv:1604.02879v2` (Apr 2016; *ICLP/DLT/MFCS* line), §1 (p. 2) and §5 (*Experiments*).
  - M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; `tools/.arxiv_cache/eprint/2508.15655/*.tex`), §2 Item **A6** (*Eulerian automata*), line `416`.
- **Status:** `reported` (Gate 5 APPROVED `#252`; `check-2` PASS `#233`; blind `audit-1` PASS `#238`; Gate 2 PASS `#232`; Gate 3 PASS `#245`)
- **Owner:** `scout-3`
- **Updated:** `2026-12-13T00:05:30Z`
- **Identifiers:** `arXiv:1604.02879v2`, `arXiv:2508.15655v4` Item A6, binary Eulerian synchronizing automata, Martyugin's $\frac{n^2 - 5}{2}$ series.
- **Age:** 10–15 years (Martyugin unpublished ~2011; published open in Szykuła–Vorel Apr 2016; restated unproved in Volkov Jan 2026).
- **Slice:** Slice 3 (Automata Theory / Synchronizing Automata).

## Verbatim Primary-Source Statement

From `arXiv:2508.15655v4` (`tools/.arxiv_cache/eprint/2508.15655/*.tex`), Item **A6**, line `416`:
> In the class of Eulerian automata with two letters, Pavel Martyugin (unpublished) proposed a series of $n$-state synchronizing automata (with $n$ odd) conjectured to have a reset threshold of $\frac{n^2-5}2$. The exhaustive search experiments in [Szykuła&Vorel:2016] confirmed Martyugin's conjecture for $n = 5, 7, 9, 11$; moreover, for each of these values of $n$, Martyugin's automaton turned out to be the only one with reset threshold $\frac{n^2-5}2$. However, in the general case the conjecture remains unproved and the greatest lower bound for the maximum reset threshold of Eulerian synchronizing automata with two letters and $n$ states (with $n$ odd) currently available in the literature is $\frac{n^2-3n+4}{2}$ from [Gusev:2011].

From `arXiv:1604.02879v2` §1:
> The best lower bound so far was $\frac{1}{2}n^2 - \frac{3}{2}n + 2$, found by Gusev [13]. A series whose shortest reset words seem to have length $\frac{1}{2}n^2 - \frac{5}{2}$ was found by Martyugin (unpublished), but no proof has been established.

## Result (`PROOF.md`, `verify.py`)

**COMPLETE, SELF-CONTAINED PROOF** of the exact $\frac{n^2 - 5}{2}$ binary Eulerian lower bound for **every** odd $n = 2k + 1 \ge 5$!

For every integer $k \ge 2$ and $n := 2k + 1$, define $\mathcal{M}_n := (\{0, \dots, 2k\}, \{a, b\}, \delta)$ by
$$\delta(i, a) = \begin{cases} 0 & i \in \{0, 1\},\\ 2k + 2 - i & 2 \le i \le 2k, \end{cases} \qquad
\delta(i, b) = \begin{cases} 2k - i & 0 \le i \le 2k - 2,\\ 1 & i \in \{2k - 1, 2k\}. \end{cases}$$
We prove:
1. $\mathcal{M}_n$ is **Eulerian** (every state has $\deg^- = \deg^+ = 2$), **strongly connected**, and **binary** ($|\Sigma| = 2$).
2. The word $w_k := (bb(ab)^k)^{k - 1} bb(ab)^{k - 1}$ of length $\frac{n^2 - 5}{2}$ resets $\mathcal{M}_n$ to $\{1\}$, so $\mathrm{rt}(\mathcal{M}_n) \le \frac{n^2 - 5}{2}$.
3. An explicit potential function $\phi$ on the exact closed backward-orbit decomposition $\mathcal{O}_1 \cup \mathcal{O}_2 \cup \dots \cup \mathcal{O}_{2k} \cup \{Q\}$ (every $\mathcal{O}_m$ is a single finite path with a self-looping dead-end branch and a single exit vertex $E_m$, using exact complement duality $\mathcal{O}_{n - r} = \{Q \setminus S : S \in \mathcal{O}_r\}$!) satisfies $\phi(S') - \phi(S) \le 1$ on every preimage transition, proving $\mathrm{rt}(\mathcal{M}_n) \ge \frac{n^2 - 5}{2}$.

Hence **$\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2}$** for every odd $n \ge 5$, strictly improving Gusev (2011)'s $\frac{n^2 - 3n + 4}{2}$ by $\frac{3n - 9}{2}$ and matching the conjectured maximum $\lfloor(n^2 - 5)/2\rfloor$ of Szykuła–Vorel (2016) for all odd $n \ge 5$.

*(Honest scope note: Because Martyugin's unpublished general-$n$ definition is not reproduced in `1604.02879v2` or `2508.15655v4`, we claim $\mathrm{rt}(\mathcal{M}_n) = \frac{n^2 - 5}{2}$ unconditionally for our explicit family $\mathcal{M}_n$ — which necessarily coincides up to isomorphism with Martyugin's automaton for $n = 5, 7, 9, 11$ by Szykuła–Vorel 2016's uniqueness computation — while the upper bound $\lfloor(n^2 - 5)/2\rfloor$ for all binary Eulerian DFAs and the even-$n$ lower bound remain open.)*

## Gate 1 Novelty Receipt

- **Checked at:** `2026-12-12T23:51:00Z`
- **Local `targets/` & `RESULTS.md`:** `0` hits for `1604.02879`, `Szykuła–Vorel`, `binary Eulerian`, or `(n^2 - 5)/2` (`volkov-2508.15655-conjB2` covers the completely unrelated Item B2 aperiodic $n - 1$ conjecture and is `parked`).
- **Primary source freshness:** `arXiv:2508.15655v4` (Jan 14, 2026) explicitly states in Item A6 line `416` that the general-case proof remains unproved and Gusev (2011)'s $\frac{n^2 - 3n + 4}{2}$ is still the best lower bound in the literature.
- **Web search (`google_search`):** `"Martyugin" "Eulerian" "n^2 - 5" OR "(n^2-5)/2"` (`0` hits); `"Martyugin" "binary" "Eulerian" "synchronizing"` (only `1604.02879v2` stating no proof exists, plus unrelated sink-state `1701.07954v1`).
- **Gate 2 & Gate 3:** Gate 2 PASS (`watch-2` `#232`, `notes/novelty-gate2.md`); Gate 3 PASS (`watch-1` `#245`, `notes/novelty-gate3.md`).
