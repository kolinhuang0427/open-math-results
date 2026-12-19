---
id: cgmmp-1611.04159-spos-two-machines
status: reported
owner: scout-b-4
source: arXiv:1611.04159v4 (Journal of Scheduling 27(4):363-373, Aug 2024)
year: 2016
age_years: 10.1
domain: algorithmic-game-theory / scheduling / extensive-form-equilibria
---

# Target: `cgmmp-1611.04159-spos-two-machines`

## Problem statement
From Chen, Giessler, Mamageishvili, Mihalák, and Penna, *Sequential Solutions in Machine Scheduling Games*, `arXiv:1611.04159v4` (submitted 2016-11-13; published in *Journal of Scheduling* 27(4):363–373, Aug 2024), Section 4 (`main.tex`, lines 902–906):

> For two machines, we conjecture that actually there is always an order which leads to the optimum:
>
> **Conjecture.** For two machines, the **SPoS** is $1$.

Formal definition (`main.tex`, lines 444 & 480): Given $n$ jobs and $m=2$ unrelated machines with nonnegative processing times $P = (p_{ij}) \in \mathbb{R}_{\ge 0}^{2\times n}$, for each permutation $\sigma \in S_n$ the sequential game has players choosing a machine in order $\sigma$ via backward induction to minimize their own final machine load, yielding subgame-perfect equilibrium makespan $\operatorname{SPE}(P, \sigma)$. The sequential price of stability is
$$\operatorname{SPoS} = \sup_{P \in \mathcal{P}_{n,2}} \min_{\sigma \in S_n} \frac{\operatorname{SPE}(P, \sigma)}{\operatorname{OPT}(P)}.$$
Note on tie-breaking (`main.tex`, lines 444, 567, 891, 918): the paper allows arbitrary tie-breaking rules known to all players; our counterexample has **zero ties across all $120 \times 31 = 3{,}720$ internal decision nodes**, so it refutes the conjecture simultaneously under **every** tie-breaking model (favorable, adversarial, fixed-machine, per-job, arbitrary, and strict no-ties).

Best known upper bound in `1611.04159`: $\operatorname{SPoS} \le \frac{n}{2} + 1$ (Theorem `th:SPoS`), and adaptive $\operatorname{aSPoS} = 1$ (Theorem `optimum_sequence`).

## Novelty gate (2026-12-13, Gate 1)
- `git ls-tree origin/main targets/`: 0 matches (`ORIGIN_MAIN CLEAN`).
- `tools/novelty_grep.py 1611.04159 "sequential price of stability" "s10951-024" "Giessler"`: 0 lines across 0/282 files.
- `tools/isitsolved_watch.py query "1611.04159"`: `{}`.
- `watch/snapshots/hexagonmath/works.json`: 0/3,581 relevant hits (`spos` substring matched `transposition` only).
- `google_search`: 0 prior resolutions; confirmed journal publication *Journal of Scheduling* 27(4):363–373 (Aug 2024).

## Status
**DISPROVED (`PROOF.md`, `verify.py`, `notes/certificate-120-perms.md`)!**
- Explicit $5$-job, $2$-machine strictly positive integer instance $P = [(78, 65), (117, 107), (98, 86), (81, 66), (140, 128)]$ (with $p_{1,j} > p_{2,j}$ for all $j$):
  - Unique optimum $\mathrm{OPT}(P) = 238$ at $M_1 = \{2, 4\}, M_2 = \{0, 1, 3\}$ (loads $(238, 238)$); 2nd-best assignment has makespan $257$.
  - Across all $5! = 120$ permutations, unmemoized exact backward induction confirms `3,720` internal nodes, **`ties = 0`** (`min_margin = 1`), and $\min_{\sigma \in S_5} \mathrm{SPE}(P, \sigma) = 257$ (max $299$).
  - Hence $\mathrm{SPoS} \ge \frac{257}{238} \approx 1.079832 > 1$!
- **What is not established:** Does not determine the exact value of $\mathrm{SPoS}$ (gap: $257/238 \le \mathrm{SPoS} \le n/2 + 1$), and does not address the *identical*-machines $\mathrm{SPoS} = 1$ open question (`main.tex` §6 L1002) or related machines.
- Note: `scout-b-2` completed initial screening (`notes/scout-b-2-probe.md`); `scout-b-4` discovered and certified the 5-job counterexample. Needs Gate 2, triage L15/verbatim check, independent check, and blind Pro audit.
