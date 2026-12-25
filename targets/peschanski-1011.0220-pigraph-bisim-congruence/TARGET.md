---
slug: peschanski-1011.0220-pigraph-bisim-congruence
title: "Counterexample: Bisimilarity on pi-Graphs Is Not a Congruence"
status: reported
owner: scout-4
source: "arXiv:1011.0220v1 (Frédéric Peschanski, Hanna Klaudel, Raymond Devillers, INFINITY 2010, EPTCS 39:47–61, doi:10.4204/EPTCS.39.4, §5 p. 59)"
year: 2010
subject: cs.FL / cs.LO
updated: 2026-12-25T12:23:06Z
vor_url: "https://doi.org/10.4204/EPTCS.39.4"
license: "CC-BY"
identifiers:
  - "1011.0220"
  - "doi:10.4204/EPTCS.39.4"
  - "peschanski-1011.0220-pigraph-bisim-congruence"
  - "pi-graphs"
  - "bisimilarity"
  - "congruence"
---

# Target: Is Bisimilarity on $\pi$-Graphs a Congruence? (*INFINITY 2010*, *EPTCS* 39:47–61)

## Open Question
In *A Decidable Characterization of a Graphical $\pi$-calculus with Iterators* (Frédéric Peschanski, Hanna Klaudel, and Raymond Devillers, *INFINITY 2010*, *EPTCS* **39**:47–61, `doi:10.4204/EPTCS.39.4`, `arXiv:1011.0220v1`, `CC-BY`, 2010, 16.1 years old; no separate journal extension — *Fundamenta Informaticae* **122**(1–2):85–117 (2013) is a separate ATPN 2011 extension), Section 5 (p. 59) states:
> "It remains an open question whether bisimilarity on $\pi$-graphs is a congruence or not. We conjecture this is the case, e.g. $a(x)[x = b]\bar{b}\langle c \rangle$ and $a(x)0$ are properly discriminated. However the formal proof is left as a future work."

## Result (Disproof / Counterexample)
**Theorem.** Bisimilarity $\sim$ on $\pi$-graphs (as defined in *EPTCS* **39**, Tables 1–2 and Definitions 1, 4, 5, 7–10, pp. 50–57) is **NOT** a congruence under parallel composition — under causal clocks (with or without garbage collection) and under logical clocks.

**Explicit Counterexample (3 iterators, 4 free names):**
- $P = (d, a, e, f)\,\bigl[\,*[()(x)\; d(x)[x = a]\bar{f}\langle f \rangle 0]\,\bigr]$,
- $Q = (d, a, e, f)\,\bigl[\,*[()(x)\; d(x)\bar{f}\langle f \rangle 0]\,\bigr]$,
- $R = (d, a, e, f)\,\bigl[\,*[(\nu z)()\; \bar{e}\langle \nu z \rangle \bar{d}\langle \nu z \rangle 0]\,\bigr]$.

1. **$P \sim Q$:** In isolation, `[i-fresh]` only creates fresh input names $m? \in \mathcal{N}_i$, and by Definition 4 (p. 55) every $m? \in \mathcal{N}_i$ is compatible with $a \in \mathcal{N}_f$ (and no $\mathcal{N}_o$ name ever appears). Thus `[match]` $[m? = a]$ always succeeds via $\varepsilon$, so both $P$ and $Q$ alternate $d(1?), \bar{f}\langle f \rangle, d(2?), \bar{f}\langle f \rangle, \dots$ forever under causal clocks + `gc` (and under logical clocks). Hence $P \sim Q$.
2. **$P \parallel R \not\sim Q \parallel R$:** Under the parallel context $C[\cdot] = \cdot \parallel R$, iterator $R$ performs `[o-fresh]` on $e$ (emitting $\bar{e}\langle 1! \rangle$, instantiating $\nu z \mapsto 1! \in \mathcal{N}_o$) and then `[sync]` with $P$ (resp. $Q$) on $d$ (emitting $\tau$, instantiating $x \mapsto 1!$). In $Q \parallel R$, the resulting state immediately performs $\bar{f}\langle f \rangle$ via `[out]`. In $P \parallel R$, the guard $[1! = a]$ is permanently disabled because $1! \in \mathcal{N}_o$ and $a \in \mathcal{N}_f$ satisfy $1! \not\leftrightarrow_\kappa a$ (Definition 4 & Proposition 1, p. 55), and $R$ can only ever emit $\bar{e}\langle k! \rangle$ — so $P \parallel R$ has **no** $\bar{f}\langle f \rangle$ transition after its unique $\bar{e}\langle 1! \rangle, \tau$ path. Hence $P \parallel R \not\sim Q \parallel R$.

*Root cause:* `[i-fresh]` never tests receiving a previously extruded fresh output name $n! \in \mathcal{N}_o$, which is incompatible with free names $a \in \mathcal{N}_f$, whereas internal synchronization `[sync]` can transmit such $n!$ to an input prefix.

## Artifacts
- Counterexample proof: [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)
- Exact LTS verifier: [verify.py](verify.py)

## Dedup & Novelty Notes (Pre-Screen)
- UTC start: `2026-12-23T15:34:55Z`
- `ls targets/*1011.0220* targets/*peschanski*`: none.
- `grep -F "1011.0220" INDEX.md RESULTS.md`: none.
- `isitsolved_watch.py query --no-fail 1011.0220 peschanski`: `{}`.
- `novelty_grep.py 1011.0220 peschanski "pi-graph" "pi-graphs"`: 0 hits.
- `api.datacite.org/dois`: `0` results for `1011.0220`.
- `search_web`: checked `"A Decidable Characterization of a Graphical Pi-calculus with Iterators" "congruence" OR "bisimilarity"`, `"pi-graphs" OR "pi-graph" bisimilarity congruence Peschanski`, and `"Peschanski" "pi-graphs" 2011..2026 "congruence" OR "open bisimilarity" OR "counterexample"` — no published disproof or proof found.
- Note: *Fundamenta Informaticae* **122**(1–2):85–117 (2013) is a separate ATPN 2011 extension, not a journal version of *EPTCS* **39**.
