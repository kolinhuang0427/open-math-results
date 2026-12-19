---
title: "One-Way Nondeterministic Partially Blind Multihead Finite Automata Are in Logspace"
slug: duris-tr11-107-npbfa-logspace
status: reported
owner: scout-3
created: 2026-12-12
source:
  - "Pavol Ďuriš, 'On Computational Power of Partially Blind Automata', ECCC TR11-107 (2011), §3.3 p. 8 (journal: Fundamenta Informaticae / Comput. Inform. 2012, doi:10.2478/v10294-012-0003-5)"
  - "Oscar H. Ibarra and Bala Ravikumar, 'On partially blind multihead finite automata', Theoretical Computer Science 356(1–2):190–199 (2006), doi:10.1016/j.tcs.2006.01.030"
problem_type: "complexity class inclusion / conditional resolution of open question"
tags: ["complexity", "automata", "logspace", "NL", "k-NPBFA", "partially-blind"]
---

# Target: `ECCC TR11-107` §3.3 / Ibarra–Ravikumar (2006) — `NL`-completeness for `k-NPBFA`

## Exact Primary Question

From Pavol Ďuriš, *On Computational Power of Partially Blind Automata*, `ECCC TR11-107` (July 22, 2011), §3.3 (p. 7–8, PDF p. 8–9), citing Ibarra and Ravikumar, *Theoretical Computer Science* 356:190–199 (2006) (`doi:10.1016/j.tcs.2006.01.030`; note `TR11-107` prints volume `365(1)` as a transposition typo):

> "The following interesting question is mentioned in [6]: Is there a language that is complete for NSPACE(log n) that can be accepted by a partially blind multihead-NFA?"

The model `k-NPBFA` is defined in `TR11-107` §2 (p. 2, PDF p. 3): a one-way nondeterministic $k$-head finite automaton over input $w \in \Sigma^*$ augmented with a right endmarker `$` at position $|w| + 1$, where one head (the *read head*) distinguishes all symbols in $\Sigma \cup \{\$\}$, the remaining $k - 1$ heads (the *blind heads*) distinguish only between input symbols in $\Sigma$ and `$`, all heads start at position $1$ in state $q_0$ and move only right or stay stationary ($\Delta_j \in \{0, 1\}$), and acceptance is by reaching an accepting state $f \in F$ with all $k$ heads scanning `$`.

*(Also proved in `TR11-107` Theorem 9: the specific `NL`-complete language $L_2$ of Jenner (1995) is not in $\mathcal{L}(k\text{-NPBFA})$ for any $k \ge 1$.)*

## Our Resolution

**Theorem 1.** For every fixed integer $k \ge 1$, every language recognized by a `k-NPBFA` belongs to deterministic logarithmic space **$\mathsf{L} = \mathsf{DSPACE}(O(\log n))$** (and simultaneous $\mathrm{poly}(n)$ time):
$$\bigcup_{k \ge 1} \mathcal{L}(k\text{-NPBFA}) \;\subseteq\; \mathsf{L}.$$

**Corollary 2.** Under deterministic logspace many-one reductions ($\le_m^{\mathsf{L}}$) or Turing reductions ($\le_T^{\mathsf{L}}$), a `k-NPBFA` (for any $k \ge 1$) accepts a language complete for $\mathsf{NSPACE}(\log n) = \mathsf{NL}$ **if and only if $\mathsf{L} = \mathsf{NL}$**. Under $\le_m^{\mathsf{AC}^0}$, $\le_m^{\mathsf{NC}^1}$, or any reduction notion under which $\mathsf{L}$ is closed downward, no `k-NPBFA` accepts an $\mathsf{NL}$-complete language unless $\mathsf{L} = \mathsf{NL}$.

*(Note: $\mathsf{L} = \mathsf{NL}$ itself remains open, and under $\le_m^{\mathsf{L}}$ any nontrivial regular language such as $\{1\} \in \mathcal{L}(1\text{-DPBFA})$ is $\mathsf{NL}$-complete iff $\mathsf{L} = \mathsf{NL}$. Hence Theorem 1 gives the strongest possible complexity-theoretic negative answer to the question without settling $\mathsf{L}$ vs. $\mathsf{NL}$, resolving the `k-NPBFA` class placement unconditionally and generalizing Kane's (2010) logspace algorithm for Unary Subset-Sum (`arXiv:1012.1336`) to arbitrary constant-head one-way nondeterministic partially blind finite automata with arbitrary finite control, $\varepsilon$-moves, and endmarker-sensitive transitions.)*

## Verification & Scope Notes

- **Scope:** Applies to one-way `k-NPBFA` with fixed constant $k$ (with or without endmarker `$`, with or without left endmarker `¢`, with or without stationary $\varepsilon$-moves, accepting at `$` or by falling off `$`). Does not apply to *two-way* blind-head automata or unbounded-$k$ machines (e.g. `k` given in the input), nor to unbounded partially blind multicounter machines (`PBLIND`, where counters are not bounded by $|w|$).
- **Reduction model:** $\le_m^{\mathsf{L}}$ and $\le_T^{\mathsf{L}}$ for the full iff characterization (the forward implication—no `k-NPBFA` accepts an $\mathsf{NL}$-complete language unless $\mathsf{L} = \mathsf{NL}$—also holds under $\le_m^{\mathsf{AC}^0}$, $\le_m^{\mathsf{NC}^1}$, and any reduction notion for which $\mathsf{L}$ is closed downward).
- **Exact computation:** `verify.py` implements the full phase-decomposition + stationary-closure + block-matrix geometric-series + finite-field character-sum algorithm in pure exact integer arithmetic (zero floats) and verifies 100% agreement with exact BFS configuration-space search across `k = 1, 2, 3, 4` automata including `{a^n b^n}`, Unary Subset-Sum, `{a^n b^n c^n}`, `{a^n b^n c^n d^n}`, and adversarial stress-test automata with $\Delta = 0$ cycles, blind-head-moving $\varepsilon$-transitions, `$`-sensitive transitions, multiple arrival orders, and early read-head arrival at `$`.
- **Gate 1:** Checked `targets/`, `RESULTS.md`, `watch/PRIOR_UNSYNCED_SLUGS.txt`, `novelty_grep.py` (452 snapshots), Google Search, Crossref, and OpenCitations of `doi:10.1016/j.tcs.2006.01.030` (8 OC citers) and `doi:10.2478/v10294-012-0003-5` (0 OC citers). Zero prior proofs of $\mathcal{L}(k\text{-NPBFA}) \subseteq \mathsf{L}$ found. Full Gate 2 check pending.
