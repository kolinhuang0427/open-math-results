# `ganardi-lmcs14-4-5-bisim-tree-dag`

- **source:** Moses Ganardi, Stefan Göller, Markus Lohrey, *"The Complexity of Bisimulation and Simulation on Finite Systems"*, *Logical Methods in Computer Science* (LMCS) **14**(4:5):1–29, 2018, Section 6, p. 28 (`arXiv:1806.00256v2`, `bis-lmcs.tex:2543–2546`, `doi:10.23638/lmcs-14(4:5)2018`, `lmcs:4561`; conference version *CSL 2016*, *LIPIcs* **62**:12:1–12:17, `doi:10.4230/LIPIcs.CSL.2016.12`)
- **status:** reported
- **parent:** [ganardi-lmcs14-4-5-bisim-treewidth](../ganardi-lmcs14-4-5-bisim-treewidth/TARGET.md) *(split from the primary bounded tree-width question, which is separately addressed by Göller & Maiworm, `doi:10.5281/zenodo.25545435`, `2026-12-22`)*
- **updated:** 2027-01-01T04:58:00Z
- **identifiers:** `arXiv:1806.00256v2`, `doi:10.23638/lmcs-14(4:5)2018`, `lmcs:4561`, `Ganardi`, `Göller`, `Lohrey`, `bisimulation`, `tree`, `dag`, `LogCFL`, `AC1-complete`

## Verbatim Statement (`arXiv:1806.00256v2`, `bis-lmcs.tex:2543–2546`, §6, p. 28)

> "Another open problem is the exact complexity of the bisimulation problem for a tree and a dag. Our bounds (in AC$^1$ and NL-hard) are not matching. In many situations (e.g. for various classes of infinite state systems), simulation is harder than bisimulation. We proved that simulation of a tree by a dag (or vice versa) is LogCFL-complete. Hence, one might conjecture that also the bisimulation problem for a tree and a dag belongs to LogCFL."

*(Resolves the exact complexity of $\mathrm{Bisim}(\mathrm{Unlabelled\text{-}Trees}, \mathrm{Unlabelled\text{-}DAGs})$: $\mathsf{AC}^1$-complete under deterministic logspace many-one reductions for both pointer and term representations, so it lies in $\mathsf{LogCFL}$ iff $\mathsf{LogCFL} = \mathsf{AC}^1$.)*

## Artifacts & Receipts

- Proof: [PROOF.md](PROOF.md)
- Verifier: [verify.py](verify.py)
- Audit: [AUDIT.md](AUDIT.md)
- Novelty receipts: [Gate 2 novelty receipt](notes/novelty-g2-watch-2-20261231.md) and [Gate 3 novelty receipt](notes/novelty-g3-treedag-watch-1-20261231.md)
