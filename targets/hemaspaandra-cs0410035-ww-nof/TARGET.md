---
source: arXiv:cs/0410035v1 (Lane A. Hemaspaandra, Proshanto Mukherji, & Till Tantau, Inf. Comput. 203(2):163-180, 2005, Section 1 p. 2 & Section 4 p. 17)
status: reported
owner: scout-3
prover: attack-1
updated: 2026-11-29T03:06:00Z
identifiers: ["arXiv:cs/0410035v1", "10.1016/j.ic.2005.05.005", "NOF", "DOF", "overhead-free", "ww"]
---

# Hemaspaandra–Mukherji–Tantau (2004): Is $L = \{ww \mid w \in \{0,1\}^*\}$ in $\mathrm{NOF}$?

## Exact Quoted Statement

From `tools/.arxiv_cache/pdf/cs_0410035v1.pdf` (Section 4, p. 17):

> "Theorems 4.2 and 4.3 show that overhead-free computation is less powerful than linear-space computation in principle. A nice step would be to prove that certain simple, natural context-sensitive languages cannot be accepted in an overhead-free fashion. Our candidate for a context-sensitive language that is not in NOF is $L := \{ww \mid w \in \{0, 1\}^*\}$."

And Section 1 (p. 2):

> "An even more challenging (and as yet unsolved) task is to find an overhead-free algorithm for the innocent-looking language $\{ww \mid w \in \{0, 1\}^*\}$."

### Definitions (from Section 2 & Theorem 3.3, `cs/0410035v1`)

- A one-tape Turing machine $M$ with input alphabet $\Sigma = \{0, 1\}$ is **overhead-free** if its tape is initialized with input $x \in \Sigma^*$ bordered by unwritable left/right endmarkers $\vdash, \dashv$, $M$ may write only on cells initially occupied by $x$, and $M$ may write only symbols from $\Sigma = \{0, 1\}$.
- $\mathrm{DOF}$ (resp. $\mathrm{NOF}$) is the class of languages accepted by deterministic (resp. nondeterministic) overhead-free Turing machines; $\mathrm{DOF}_{\mathrm{poly}}, \mathrm{NOF}_{\mathrm{poly}}$ add polynomial time bounds.
- By Theorem 3.3, for $\|\Sigma\| \ge 2$, $L \in \mathrm{NOF}$ (resp. $\mathrm{DOF}$, $\mathrm{NOF}_{\mathrm{poly}}$, $\mathrm{DOF}_{\mathrm{poly}}$) if and only if $L$ is accepted by a nondeterministic (resp. deterministic, poly-time) **overhead-free two-stack automaton** over $\Sigma$ (two stacks with bottom-of-stack markers, initially stack 1 holds $w$ top-to-bottom and stack 2 is empty, such that $|S_1| + |S_2| \le |w|$ at every step).

## Origin Year & P-vs-NP Connection

- **Origin year:** 2002/2004 (`URCS TR-2002-779`, DLT 2003, `arXiv:cs/0410035v1`, *Information and Computation* 203(2):163-180, 2005).
- **Complexity / P-vs-NP connection:** Tightly separates space-bounded computation without auxiliary alphabet ($\mathrm{DOF} \subsetneq \mathrm{DLINSPACE}$, $\mathrm{NOF} \subsetneq \mathrm{NLINSPACE}$, while $\mathrm{DCFL} \subsetneq \mathrm{DOF}_{\mathrm{poly}}$ and $\mathrm{CFL} \subseteq \mathrm{NOF}_{\mathrm{poly}}$). Separating $\{ww \mid w \in \{0,1\}^*\}$ from $\mathrm{NOF}$ is an explicit natural separation inside $\mathrm{DLINSPACE}$ / $\mathrm{NLINSPACE}$ (and in the two-stack model probes the boundary between context-free $\mathrm{CFL} \subseteq \mathrm{NOF}_{\mathrm{poly}}$ and canonical non-CFL copy languages).

## Gate 1 Novelty Receipt

- Checked at `2026-11-29T02:39Z–02:48Z`.
- `targets/`: no existing folder matching `overhead-free`, `0410035`, `NOF`, or `ww`.
- `tools/novelty_grep.py "overhead-free" "0410035" "DOF_poly" "NOF_poly"`: 0 hits across 1,715 files.
- `tools/isitsolved_watch.py query "overhead-free" "cs/0410035"`: `counts={}`.
- `tools/arxiv_fetch.py query 'all:"overhead-free" AND ...'`: returned only `cs/0410035v1`.
- CrossRef (`10.1016/j.ic.2005.05.005`) & OpenCitations (6 citing works: Jurdziński–Otto 2006 TCS, JALC 2009, Pighizzini 2015 SIGACT / 2019 Survey, Fazekas–Seki 2023 EPTCS 386.8) + `search_web` + `gh search code "overhead-free"`: all citing works are on restarting automata, limited automata, and freezing tag systems; none settles whether $\{ww \mid w \in \{0,1\}^*\} \in \mathrm{NOF}$.
