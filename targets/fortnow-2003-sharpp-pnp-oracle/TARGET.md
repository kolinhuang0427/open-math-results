---
source: Manuel Blum and Sampath Kannan, "Designing programs that check their work", STOC 1989 / J. ACM 42(1):269–291 (1995); Lance Fortnow, "Worlds to Die Harder For: Open Oracle Questions for the 21st Century", SIGACT News 52(3) (2021) [PDF dated Aug 11, 2021], Problem 6.5 & Conjectures 6.2–6.3
status: reported
owner: attack-47
updated: 2026-12-06T10:42:30Z
identifiers: ["fortnow-2003-sharpp-pnp-oracle", "Worlds to Die Harder For", "Problem 6.5", "Conjecture 6.3", "Conjecture 6.2", "Blum-Kannan", "#P", "P^{NP}", "checkable"]
---

# Relativized `#P` vs. `P^{NP}` Separation & `SAT` Checkability (Blum–Kannan 1989 / Fortnow Problem 6.5 & Conjecture 6.3)

## Exact Quoted Statement

From Lance Fortnow, *"Worlds to Die Harder For: Open Oracle Questions for the 21st Century"* (`open-oracle-survey.pdf`, August 11, 2021, Section 6, Problem 6.5 and Conjectures 6.2–6.3):

> "**6.5 Build an oracle where for all $f \in \#\mathrm{P}$, $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}}$**
> ...
> **Conjecture 6.2** There is a multi-prover interactive proof system for SAT where the provers are probabilistic polynomial-time with oracle access to SAT.
> ...
> **Conjecture 6.3** Is there a function $f \in \#\mathrm{P}$ such that $\mathrm{P}^f = \mathrm{P}^{\mathrm{NP}}$?
> Even an $f$ such that $\mathrm{NP} \subseteq \mathrm{P}^f \subseteq \mathrm{PH}$ remains open."

## Origin Year & P vs. NP Connection

- **Origin year:** 1989 / 2003 (Blum–Kannan *STOC 1989* introduced program checkability and showed $\mathrm{NP}$-complete problems are checkable iff $\mathrm{SAT}$ admits $\mathrm{MIP}$ with $\mathrm{BPP}^{\mathrm{SAT}}$ provers; Fortnow 2003/2021 formulated Conjecture 6.3 and Problem 6.5).
- **Connection to P vs. NP:** Pinpoints whether the counting power of `#P` can isolate $\mathrm{NP}$-hardness without leaking `#P`-completeness (outside $\mathrm{PH}$), bridging self-checkability of `SAT`, Valiant–Vazirani isolation ($\mathrm{NP}$ vs. $\mathrm{UP}$), and Toda's theorem ($\mathrm{PH} \subseteq \mathrm{P}^{\#\mathrm{P}}$).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-11-28T21:39:18Z` – `2026-11-28T21:54:00Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"P^f"`, `"P^{NP}"`, `"NP subseteq P^f"`, `"multi-prover interactive proof system for SAT"`, `"Worlds to Die Harder For"` across `1,104` files -> `0` resolutions.
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"program checking"`, `"checkable"`, `"P^f"` -> `0` resolutions of Problem 6.5 / Conjecture 6.2 / Conjecture 6.3.
- **GitHub & arXiv:** `gh search code '"#P"' '"P^NP"' '"checkable"'` -> `0` hits; `tools/arxiv_fetch.py query 'all:"P^f" AND all:"P^NP" AND all:"#P"'` -> `0` hits; web search confirms Problem 6.5 and Conjectures 6.2–6.3 remain open through `2026-11-28`.
- **Not covered:** Unpublished manuscripts after Nov 28, 2026.

## Gate 2 Novelty Receipt

- **Checked UTC:** `2026-12-06T10:03Z` – `2026-12-06T10:20:36Z`
- **Local snapshots (`tools/novelty_grep.py`):** Queried `"Problem 6.5"`, `"Worlds to Die Harder For"`, `"Conjecture 6.3"`, `"Blum-Kannan"`, `"P^f"`, `"GapP"` across `172` watch snapshot files (incl. `1337-solved-conjectures`, `eccc-2026-index`, `openai-math`, `hexagonmath`, `isitsolved`) -> `0` resolutions (near misses: Chen's graph-packing Problem 6.5, Pantone–Bóna Conjecture 6.3, and `open-math-results` Fortnow Problem 5.5 — all distinct problems).
- **isitsolved (`tools/isitsolved_watch.py query`):** Queried `"Fortnow"`, `"P^f"`, `"#P"`, `"checkable"`, `"Problem 6.5"`, `"Conjecture 6.3"`, `"Blum-Kannan"` -> `0` resolutions of Problem 6.5 / Conjectures 6.2–6.3.
- **arXiv & Web search:** `tools/arxiv_fetch.py query 'all:"P^f" AND all:"P^NP"'` -> `1` unrelated hit (`math/0307388`, infinite time TMs); Google searches on `"Worlds to Die Harder For"`, `"P^f = P^NP"`, `"GapP" "FP^{NP}" oracle generic`, `"Midrijanis" OR "Nisan-Smolensky" oracle "#P"` -> `0` resolutions of Fortnow Problem 6.5 through `2026-12-06`.
- **Not covered:** Unpublished preprints not indexed in arXiv, ECCC, isitsolved, or watched repositories as of `2026-12-06T10:20:36Z`.

## Resolution Summary (`PROOF.md`, `verify.py`)

**Candidate — status: `candidate` (owner: `attack-47`, `PROOF.md`, `verify.py`).**
Completely resolves **Fortnow (2003/2021) Problem 6.5**, strengthened from $\#\mathrm{P}^A$ to $\mathrm{GapP}^A$:

1. **Core Combinatorial Collapse (Theorem 1):** Every real-valued function $f : \{0,1\}^V \to \mathbb{R}$ of multilinear polynomial degree $\le d$ computed by a height-$\le q$ decision tree of width-$\le w$ DNFs has a deterministic variable-query decision tree $D$ of depth $\le d q w$ (proved by combining greedy witness-freezing producing a constant subcube of codimension $\le q w$ with a multilinear degree-drop lemma reducing degree $d \to d - 1$ on every assignment to the frozen coordinates).
2. **Main Oracle Construction (Theorem 2 & Corollary 1):** Stage-by-stage finite-extension diagonalization constructs a computable oracle $A$ (and shows every 1-generic / Cohen generic oracle $G$ works) such that $\forall f \in \mathrm{GapP}^A$ (hence $\forall f \in \#\mathrm{P}^A$), $\mathrm{P}^{A,f} \neq \mathrm{P}^{\mathrm{NP}^A}$ and equivalently $\mathrm{P}^f \neq \mathrm{P}^{\mathrm{NP}^A}$.
3. **Bonus Collapse (Corollary 2):** Relative to $B = \mathrm{TQBF} \oplus G$, $\mathrm{GapP}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}^B$ and $\#\mathrm{P}^B \cap \mathrm{FP}^{\mathrm{NP}^B} = \mathrm{FP}_{\ge 0}^B$ while $\mathrm{P}^B \neq \mathrm{NP}^B$.
4. **Honest scope:** Settles Problem 6.5 (relativized counterexample to Conjecture 6.3, strengthened to $\mathrm{GapP}^A$); does not settle unrelativized Conjectures 6.2–6.3 or the relativized $\mathrm{NP}^A \subseteq \mathrm{P}^{A,f} \subseteq \mathrm{PH}^A$ question.
5. **Exact zero-float verification receipt:** `.venv/bin/python -W error -u targets/fortnow-2003-sharpp-pnp-oracle/verify.py` -> `PASS` (exit 0; AST check: `0 Div, 0 float constants, 0 float names`).

## Prior Screening Notes

`notes/attempt-1.md`, `notes/verify_sharpp_pnp.py`, `notes/scout-9-probe.md`, `notes/probe_width2_ns.py` remain archived in `notes/`.
