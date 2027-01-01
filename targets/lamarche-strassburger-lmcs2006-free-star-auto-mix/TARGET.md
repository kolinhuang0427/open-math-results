---
title: "Free *-Autonomous Category with Mix from Proof Nets"
status: reported
owner: scout-1
updated: "2027-01-01T08:44:00Z"
source: "François Lamarche and Lutz Straßburger, From Proof Nets to the Free *-Autonomous Category, Logical Methods in Computer Science 2(4:3), 2006, pp. 1–44 (submitted 2005-11-03, published 2006-10-05; 44 PDF pp., 530,304 B), §3 pp. 40–41"
identifiers: ["doi:10.2168/LMCS-2(4:3)2006", "arXiv:cs/0605054v3", "lmcs:2239"]
doi: "10.2168/LMCS-2(4:3)2006"
vor_url: "https://lmcs.episciences.org/2239"
vor_pdf_url: "https://lmcs.episciences.org/2239/pdf"
vor_pdf_sha256: "0d56bb6a191c6e6c12f6b93482b298ddf610131201e13e0e975752d964ad8681"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/, PDF p. 44; Episciences landing page lists https://arxiv.org/licenses/assumed-1991-2003)"
published: "2006-10-05"
area: "Proof theory / linear logic / category theory / proof nets"
problem_type: "construction / characterization (free *-autonomous category with Mix and coherence equations for the mix map ⊥ → 1)"
---

# Free *-Autonomous Category with Mix from Proof Nets

## Problem Statement (Verbatim)

Source: François Lamarche and Lutz Straßburger, *From Proof Nets to the Free \*-Autonomous Category*, *Logical Methods in Computer Science* **2**(4:3), 2006, pp. 1–44 (`doi:10.2168/LMCS-2(4:3)2006`, `lmcs:2239`, `arXiv:cs/0605054v3`; submitted `2005-11-03`, published `2006-10-05`; served VoR PDF `530,304` B, `44` pp. == `pp. 1–44`, `0` errata, SHA-256 `0d56bb6a191c6e6c12f6b93482b298ddf610131201e13e0e975752d964ad8681`; license PDF p. 44 `CC BY-ND 2.0`).

The paper constructs a theory of proof nets for full multiplicative linear logic (MLL) including both units $\bot, \mathbf{1}$ (replacing link sets by trees whose axiom links are subtrees modulo graph rewriting) and proves that two-conclusion proof nets form the free $*$-autonomous category (Theorem 2.3.1), giving a decision procedure for equality of morphisms in the free symmetric $*$-autonomous category.

**Open problem (§3, pp. 40–41, verbatim):**

> *"There are some issues that are left open and that we want to explore in the future:*
> - *The addition of Mix. Ordinary proof nets have a weaker version of the Danos-Regnier correctness criterion (every switching produces an acyclic, but not necessarily connected, graph) which gives a sequentialization theorem for MLL with the (binary) Mix rule added [FR94]. An important property of this setting is that when a net is correct, the number of connected components is invariant with respect to the actual switching. It is not hard to see that if we add binary Mix to our theory of proof nets, this invariant is respected by both bottom introductions and the equations of 1.2.5. This allows us to say that our theory extends to MLL with Mix, although there is some nontrivial work left to be done, namely to prove that we actually have constructed the free \*-autonomous category with Mix. Thus we have to manage the additional algebra needed for this (cf. [CS97a, FP04a, LS05a]), which involves the necessary equations that are required to obtain a coherence result when the 'mother of all mix maps' $\bot \to \mathbf{1}$ is added to a \*-autonomous category."*

*(Also noted on p. 41: noncommutative/cyclic $*$-autonomous category with cut elimination and proof nets for classical logic.)*

## Why This Matters

- The free $*$-autonomous category with Mix (`Mix0`: $\bot \to \mathbf{1}$, or `Mix`: $A \otimes B \to A \mathbin{\wp} B$) models concurrent/disconnected multiplicative interaction in linear logic, yet adding the unit mix map $\bot \to \mathbf{1}$ introduces subtle coherence equations beyond standard $*$-autonomous categories.
- Completing the proof that Mix-proof-nets yield the free $*$-autonomous category with Mix (or exhibiting a coherence counterexample / missing equation) gives an exact combinatorial decision procedure for morphism equality in $*$-autonomous categories with Mix.

## Artifacts & Verification

- **Complete self-contained proof:** [PROOF.md](PROOF.md) (resolves §3 pp. 40–41: exact coherence axiom `(M0)` $m^\bot = m$, `Chu(Mod_{Z/4}, 2Z/4)` independence witness, Mix proof-net sequentialization / `lem:redinvar` / strong normalization / confluence, freeness of $\mathrm{PN}_{\mathrm{mix}}(\mathcal{A})$, strict non-isomixity, and decidability).
- **Blind adversarial audit:** [AUDIT.md](AUDIT.md).
- **Pure-integer verifier:** [verify.py](verify.py) (imports strictly `ast, signal, sys`; pure integer `+`, `-`, `*` arithmetic, AST-self-audited, zero silent BFS truncation, `ALL_CHECKS_PASSED`).

Command:
```sh
.venv/bin/python -B -W error -u targets/lamarche-strassburger-lmcs2006-free-star-auto-mix/verify.py
```

[verify.py](verify.py) runs 6 suites:
1. `AST_SELF_AUDIT`: verifies imports and forbidden syntax/operators;
2. `SUITE1_CHU_Z4`: $\mathbf{Chu}(\mathbf{Mod}_{\mathbb{Z}/4}, 2\mathbb{Z}/4)$ strict necessity of `(M0)` and non-isomixity;
3. `SUITE2_P4_AND_SEP`: all 64 $\mathcal{P}_4$ triples, `sFDVec_Q x P_4` non-scalar integer matrices for (LDC-1)–(LDC-4), 4-path pentagon, Lemma 4.1 Case 3b co-name, and $G(m_0) = m$;
4. `SUITE3_MIX_ENGINE`: $m_0$ ($c = 2$, $m_0^\bot = m_0$), mutual containment, $m^L_{a,b} = m^R_{a,b}$, Lemma 3.1(2)–(4), Lemma 3.2, and Fleury–Retoré splitting;
5. `SUITE4_REDINVAR`: $c = 2$ counterexamples to naive `M_er tens bot`, exact 8-step chains, Case I2(ii), and exhaustive mod-AC BFS verification of `er(U) ~ er(V)` across 6 $c = 2, 3$ unit/atomic-cut nets;
6. `SUITE5_NETCONF_CAT`: exhaustive unit+unit and unit+atomic commutation, `lem:unique`, and `lem:comppres` ($c = 2, 3$).

## Scope and Non-Claims

- Status is `reported` (resolves the strict one-way Mix $m : \bot \to \mathbf{1}$ problem of §3 pp. 40–41; remaining §3 items — noncommutative/cyclic $*$-autonomous categories, additives, classical logic, homological invariants — are out of scope).
- Not externally peer-reviewed and not formalized in Lean 4.
