---
title: "Strong expressivity hierarchy and satisfiability complexity of sub-propositional fragments of multi-modal logic K_N"
source: "Davide Bresolin, Emilio Munoz-Velasco, and Guido Sciavicco, On the Expressive Power of Sub-Propositional Fragments of Modal Logic, GandALF 2016, EPTCS 226, pp. 91-104, 2016; arXiv:1609.04091, Section 'Conclusions'"
status: reported
owner: scout-2
updated: "2027-01-02T04:01:40Z"
identifiers: ["doi:10.4204/EPTCS.226.7", "arXiv:1609.04091"]
doi: "10.4204/EPTCS.226.7"
vor_url: "https://doi.org/10.4204/EPTCS.226.7"
vor_pdf_url: "https://arxiv.org/pdf/1609.04091"
vor_pdf_sha256: "d822544f00f1fe1cc0d0a095a015ed28e92c6ee759db7233e7281b15aa929d26"
arxiv_src_sha256: "0b88bb9650e5e1e3983e4c71851f6184c708a7712f68ef966b9c5bb6c4dfa1a6"
license: "CC-BY (Creative Commons Attribution License, verified PDF p. 1)"
published: "2016-09-13"
area: "Modal logic / sub-propositional fragments / expressivity / complexity"
problem_type: "Finite hierarchy separation (strong vs weak) and fragment satisfiability complexity"
---

# Strong Expressivity Hierarchy and Complexity of Sub-Propositional Fragments of $\mathbf{K}_N$

## Exact Statement (Verbatim)

Source: Davide Bresolin, Emilio Munoz-Velasco, and Guido Sciavicco, On the Expressive Power of Sub-Propositional Fragments of Modal Logic, GandALF 2016, EPTCS 226, pp. 91-104, 2016; arXiv:1609.04091, Section 'Conclusions' (`doi:10.4204/EPTCS.226.7`; published `2016-09-13`; VoR PDF SHA-256 `d822544f00f1fe1cc0d0a095a015ed28e92c6ee759db7233e7281b15aa929d26`; arXiv eprint SHA-256 `0b88bb9650e5e1e3983e4c71851f6184c708a7712f68ef966b9c5bb6c4dfa1a6`).

Context: Bresolin, Munoz-Velasco, and Sciavicco classify 10 sub-propositional fragments of multi-modal logic $\mathbf{K}_N$ (Horn, Krom, Core, Bool, and their $\Box$-only and $\Diamond$-only restrictions) under weak expressivity (same propositional alphabet) and strong expressivity (no fresh letters allowed). Figure 1 (p. 103) leaves 8 dashed (weakly-more-expressive-only) arrows unresolved in the strong hierarchy (`Bool -> Krom`, `Bool -> Horn`, `Krom -> KromDia`, `Krom -> KromBox`, `Krom -> Core`, `Horn -> Core`, `HornDia -> CoreDia`, `HornBox -> CoreBox`), plus the satisfiability complexity of fragments weaker than or incomparable to $\mathbf{K}_N^{\mathrm{Horn}}$.

Verbatim excerpt:

> As future work, it would be desirable to complete this picture relatively to the strong hierarchy (although extending the current results do not seem trivial), and to study the complexity of the fragments that are expressively weaker or incomparable to $\mathbf{K}_N^{\mathrm{Horn}}$.

*Note: Extracted verbatim from Section Conclusions, `arXiv:1609.04091` / EPTCS 226 (original grammar `do not seem` preserved verbatim).*

## Resolution Summary (`2027-01-01`, Part 1 Only)

- **Scope:** Part 1 only — resolves the 4 remaining dashed strong-hierarchy arrows of *EPTCS* **226** (`Bool -> Krom`, `Horn -> Core`, `HornDia -> CoreDia`, `HornBox -> CoreBox`) across $\mathbf{K}_N, \mathbf{K}, \mathbf{T}, \mathbf{K4}, \mathbf{S4}, \mathbf{S5}$ (with or without $[U]$), plus repaired 2-step $O(|\varphi|^2)$-symbol proofs of $\mathbf{L}^{\mathrm{Krom}} \equiv^e \mathbf{L}^{\mathrm{Krom},\Box} \equiv^e \mathbf{L}^{\mathrm{Krom},\Diamond}$ (and $\equiv_p$), closing gaps in *EPTCS* **226** and *LMCS* **14**(2:16) (2018).
- **Artifacts:** [PROOF.md](PROOF.md) and pure-integer verifier [verify.py](verify.py) (SHA-256 `e8fc3fde4625c19eb4397cfb7812d643d59e0b6cd17431fc972710a25bfc70ce`, `658` lines, `23216` B, `5165` AST nodes, `0` `//` ops, `RC=0`).
- **What remains open:** The 2 reflexive $\mathbf{T}/\mathbf{S4}$ arrows (`Horn,Dia -> Horn`, `core,Dia -> core`) and remaining Part 2 complexity fragments (`Horn,Dia`, `core,Dia`, `core`, `Krom`, `Krom,Box`, `Krom,Dia`; Wałęga *JELIA 2019* settled $\mathbf{T}, \mathbf{K4}, \mathbf{S4}$ `CoreBox` as $\mathrm{NL}$-complete).
