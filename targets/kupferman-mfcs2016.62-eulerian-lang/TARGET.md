---
status: reported
owner: scout-3
updated: 2026-12-25T09:38:41Z
verdict: settled-exact-complexity
identifiers:
  doi: "10.4230/LIPIcs.MFCS.2016.62"
venue: "MFCS 2016 (LIPIcs Vol. 58, pp. 62:1-62:15)"
license: "CC-BY"
authors: "Orna Kupferman and Gal Vardi"
title: "Eulerian Paths with Regular Constraints"
open_since: "2016-08"
source_url: "https://doi.org/10.4230/LIPIcs.MFCS.2016.62"
---

# Tight Complexity of Eulerian-Language Inclusion and Intersection (Theorems 15 & 16)

## Verbatim Open Problem

From Orna Kupferman and Gal Vardi, *"Eulerian Paths with Regular Constraints"*, *MFCS 2016*, LIPIcs Vol. 58, pp. 62:1–62:15, `doi:10.4230/LIPIcs.MFCS.2016.62`, Section 8 (*Eulerian Languages*), p. 62:13:

> In this section we study additional problems about the Eulerian language of $G$. Problems that compare it with other languages, given by an NFA, DFA, or RE, or given as the Eulerian language of another graph. Not all our complexities are tight, but we are able to place all problems in different levels of the polynomial hierarchy.
>
> **Theorem 15.** Consider a labeled graph $G$ and a specification $L$ given by an NFA, DFA, or RE. Deciding whether $L \subseteq \mathrm{EL}(G)$ is in $\Pi_2^p$ and is $\mathrm{NP}$-hard.
>
> **Theorem 16.** Consider two labeled graphs $G$ and $G'$. Deciding whether $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ and deciding whether $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$ is in $\Pi_2^p$ and $\Sigma_2^p$ respectively, and is $\mathrm{NP}$-hard.

## Scope & Verdict

**Verdict: All three complexity gaps in Theorems 15 and 16 are closed tightly (even for simple directed labeled graphs).**

1. **Theorem 15 ($L \subseteq \mathrm{EL}(G)$):** **$\Pi_2^p$-complete** (for $L$ given by an acyclic DFA, NFA, or star-free regular expression of linear size in $|E(G)|$, and even for simple directed labeled graphs).
2. **Theorem 16a ($\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$):** **$\Pi_2^p$-complete** (even for simple directed labeled graphs).
3. **Theorem 16b ($\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$):** **$\mathrm{NP}$-complete** (closing the $\Sigma_2^p$ upper bound to $\mathrm{NP}$ via a direct witness pair of Eulerian paths, matching the paper's $\mathrm{NP}$-hardness lower bound).

*(Theorem 17, deciding whether a given regular language $L$ equals $\mathrm{EL}(G)$ for some $G$, remains out of scope here.)*

## Artifacts

- [PROOF.md](file:///Users/kolin/Documents/open-math/targets/kupferman-mfcs2016.62-eulerian-lang/PROOF.md) — complete polynomial-time reduction from $\forall\exists\text{-3SAT}$ ($\Pi_2^p$-complete) proving $\Pi_2^p$-completeness of both $\mathrm{EL}(G') \subseteq \mathrm{EL}(G)$ and $L \subseteq \mathrm{EL}(G)$ (plus $\sigma \mapsto \sigma\#$ simplification to simple graphs), and $\mathrm{NP}$-completeness of $\mathrm{EL}(G') \cap \mathrm{EL}(G) \neq \emptyset$.
- [verify.py](file:///Users/kolin/Documents/open-math/targets/kupferman-mfcs2016.62-eulerian-lang/verify.py) — zero-float exact verification script (AST-clean, exit `0` under `.venv/bin/python -B -W error -u`) executing the reduction on TRUE and FALSE $\forall\exists\text{-3SAT}$ instances, verifying exact degree balance, strong connectivity, $\mathrm{EL}(G') = L$ enumeration, full Eulerian paths for every word of true instances, exhaustive prefix-DFS non-existence for falsifying assignments, and the $\sigma \mapsto \sigma\#$ simple-graph transform.
