---
source: "arXiv:1504.06117v1 (LICS 2015, pp. 725-737, doi:10.1109/lics.2015.72; journal ACM TOCL 2017, doi:10.1145/3152769) & LIPIcs.MFCS.2016.24 (arXiv:1606.03598, doi:10.4230/LIPIcs.MFCS.2016.24)"
status: reported
owner: scout-3
updated: 2026-12-21T18:00:31Z
identifiers:
  - "arXiv:1504.06117v1"
  - "doi:10.1109/lics.2015.72"
  - "doi:10.1145/3152769"
  - "doi:10.4230/LIPIcs.MFCS.2016.24"
  - "arXiv:1606.03598"
---

# Exact Complexity of Emptiness for $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-Nested Weighted Automata

## Primary Problem Statements (Verbatim)

1. **Chatterjee, Henzinger, and Otop, *Nested Weighted Automata*, arXiv:1504.06117v1 (2015), `report.tex` L1586–1592 (`\label{thm:limavgsum}`)** (conference: *LICS 2015*, pp. 725–737, `doi:10.1109/lics.2015.72`; journal: *ACM Trans. Comput. Log.* **18**(4), Art. 31, pp. 31:1–31:44 (2017), `doi:10.1145/3152769`; also Table 2 `report.tex` L1728–1729, and Section 6 "Conclusion and Future Work" `report.tex` L2984–2986):

> **Theorem (`thm:limavgsum`).** The emptiness problem for $(\flimavg;\fsum^+)$-automata is $\PSPACE$-hard and in $\EXPSPACE$; and the universality problem for functional $(\flimavg;\fsum^+)$-automata is $\PSPACE$-hard and in $\EXPSPACE$.

> **Conclusion (`report.tex` L2984–2986).** Second, another interesting direction would be to establish optimal complexity results for the decision problems.

2. **Chatterjee, Henzinger, and Otop, *Nested Weighted Limit-Average Automata of Bounded Width*, *MFCS 2016*, *LIPIcs* 58, pp. 24:1–24:14 (`doi:10.4230/LIPIcs.MFCS.2016.24`, `arXiv:1606.03598`), p. 24:3 Table 1 (`LIPIcs.MFCS.2016.24.txt` L97–106):**

> **Table 1.** Decidability and complexity of emptiness and universality for weighted and nested weighted automata with LimAvg value function and Sum and Sum+ value function for slave automata.
>
> - `NWA (LimAvg, Sum+)` — Deterministic (Emptiness/Universality) & Nondeterministic Emptiness: **`ExpSpace, PSpace-hard`** (Nondeterministic Universality: `Undecidable`).

## Exact Model Definitions (`arXiv:1504.06117v1`, `report.tex` L524–689; `MFCS 2016`, p. 24:4)

- A **nested weighted automaton** is $\mathcal{A} = \langle \mathcal{A}_{\mathrm{mas}}; f; \mathcal{B}_1, \dots, \mathcal{B}_k \rangle$, where $\mathcal{A}_{\mathrm{mas}}$ is a $\{1, \dots, k\}$-labeled Büchi automaton over infinite words (finite state set $Q_m$, accepting set $F_m$), $f = \mathrm{LimAvg}$, and $\mathcal{B}_1, \dots, \mathcal{B}_k$ are weighted finite automata over finite words (disjoint state union $Q_s = \bigsqcup_{j=1}^k Q_j$, accepting sets $F_j$) with finite sets of rational weights (binary encoding) and value function $\mathrm{Sum}^+(\pi) = \sum_i |w_i|$ (equivalently $\mathrm{Sum}$ with non-negative rational weights).
- Transitions of $\mathcal{A}_{\mathrm{mas}}$ labeled by a slave returning $\bot$ on the empty word are **silent**; accepting runs of $\mathcal{A}$ consist of accepting runs of $\mathcal{A}_{\mathrm{mas}}$ and every invoked slave $\mathcal{B}_j$, with infinitely many non-silent transitions.
- $\mathrm{LimAvg}$ is $\limsup_{K\to\infty} \frac{1}{K}\sum_{i=1}^K \mathrm{cost}(\pi)[i]$ in `1504.06117v1` L599 and $\liminf_{K\to\infty} \frac{1}{K}\sum_{i=1}^K \mathrm{cost}(\pi)[i]$ in `MFCS 2016` p. 24:4 L216 (omitting $\bot$ symbols). Our proof establishes tight `PSPACE`-completeness for **both** $\limsup$ and $\liminf$, and for both unary and binary rational weights.
- Emptiness asks, given $\mathcal{A}$ and rational threshold $\lambda$, whether there exists a non-empty infinite word $w \in \Sigma^\omega$ with $\mathcal{L}_{\mathcal{A}}(w) := \inf_{\pi \text{ accepting on } w} \mathrm{val}(\pi) \le \lambda$ (equivalently $< \lambda$).
- Note on scope (CHARTER L15): We settle **completely** the `ExpSpace` vs `PSpace-hard` complexity gap in *MFCS 2016* Table 1 (`NWA (LimAvg, Sum+)`: deterministic emptiness, deterministic universality, and nondeterministic emptiness are all **`PSPACE`-complete**) and part (1) of *LICS 2015* `Theorem~\ref{thm:limavgsum}` (non-deterministic $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata emptiness is **`PSPACE`-complete**). We also prove that for any functional $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automaton satisfying the bounded-return condition (1) of `report.tex` L1604 (in particular all deterministic instances), the weighted universality check is in `PSPACE` via exact remaining-sum tracking $b(q) \in \{0,\dots,B,\bot\}$; we do **not** claim non-deterministic functional universality without verifying unweighted language universality (flagged as a caveat regarding `report.tex` L1165).

## Gate 1 Novelty Receipt (`2026-12-21T17:37Z`)

- `targets/` & `watch/TRIAGE_QUEUE.md`: no duplicate (`chatterjee-2009-{nlimavg-poslimavg,poscw-asbw-inclusion,poslimavg-sum}` are distinct 2009 papers).
- `tools/isitsolved_watch.py query "nested weighted automata"`: `counts={}`.
- **DataCite API:** `query=%22nested+weighted+automata%22` -> `9` hits (all 2014–2017 author/IST/LIPIcs/arXiv works); `query=%22nested+weighted%22+AND+%28PSPACE+OR+EXPSPACE%29` -> `2` hits (`10.4230/lipics.mfcs.2016.24` and `10.48550/arxiv.1606.03598`). Zero post-2017 resolutions.
- **Zenodo API:** `q=%22nested+weighted+automata%22` -> `total: 0`; `q=%22LimAvg%22+AND+%22Sum%22+AND+automata` -> `total: 0`.
- **GitHub API:** `q=%22nested+weighted+automata%22` -> `total_count: 0`.
- **OpenAlex / CrossRef:** `W2771837048` (*ACM TOCL 2017*, `10.1145/3152769`, `c=14`, CR `c=7`), `W1907842636` (*LICS 2015*, `10.1109/lics.2015.72`, `c=15`), `W2422101940` (*MFCS 2016*, `10.4230/lipics.mfcs.2016.24`, `c=7`). (`S2` returned `429`; `OCv2` returned empty/err — to be re-checked cleanly in Gate 2.)
- **`search_web`:** 4 targeted queries across 2015–2026 confirm general $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata emptiness remains cited as `PSPACE-hard and in EXPSPACE` (bounded-width variants are `PSPACE`-complete; general case never collapsed to `PSPACE`).

## Verdict

**Settled (`PSPACE`-complete — `EXPSPACE` upper bound collapsed to `PSPACE`, closing the 11.7-yr *LICS 2015* / 10.3-yr *MFCS 2016* Table 1 gap for deterministic emptiness/universality and nondeterministic emptiness of $(\mathrm{LimAvg}; \mathrm{Sum}^+)$-automata, for both $\limsup$ and $\liminf$ and binary rational weights).**
Full self-contained proof in [PROOF.md](PROOF.md) (fixing two subtle gaps in the original `Lemma~\ref{lim-avg-technical}` cycle-removal proof along the way) + exact zero-float verification suite in [verify.py](verify.py).
