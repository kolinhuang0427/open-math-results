---
title: "Uniform Closure Ordinal of Datalog on Linear Orders"
status: reported
outcome: disproved
owner: scout-1
updated: "2026-12-27T00:13:59Z"
source: "Martin Grohe and Goetz Schwandtner, The Complexity of Datalog on Linear Orders, Logical Methods in Computer Science 5(1:4), 2009, pp. 1–21 (published 2009-02-27; 21 PDF pp., 286,264 B), §7 p. 18 and §9 p. 20"
identifiers: ["doi:10.2168/LMCS-5(1:4)2009", "arXiv:0902.1179v2", "lmcs:811", "zbl:1164.68008"]
doi: "10.2168/LMCS-5(1:4)2009"
vor_url: "https://lmcs.episciences.org/811"
vor_pdf_url: "https://lmcs.episciences.org/811/pdf"
vor_pdf_sha256: "c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535"
license: "CC Attribution-NoDerivs (PDF p. 21: http://creativecommons.org/licenses/by-nd/2.0/; OpenAlex: cc-by-nd; Crossref: https://arxiv.org/licenses/nonexclusive-distrib/1.0)"
published: "2009-02-27"
area: "Finite and infinite model theory / database theory / complexity theory"
problem_type: "DISPROOF (refutes singly-exponential uniform closure ordinal conjecture via non-elementary tower lower bound)"
---

# Uniform Closure Ordinal of Datalog on Linear Orders

## Problem Statement (Verbatim)

Source: Martin Grohe and Goetz Schwandtner, *The Complexity of Datalog on Linear Orders*, *Logical Methods in Computer Science* **5**(1:4), 2009, pp. 1–21 (`doi:10.2168/LMCS-5(1:4)2009`, `lmcs:811`, `arXiv:0902.1179v2`, `zbl:1164.68008`; submitted `2006-12-20`, published `2009-02-27`; served VoR PDF `286,264` B, `21` pp. == `pp. 1–21`, `0` errata, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535`; license PDF p. 21 `CC Attribution-NoDerivs` / `http://creativecommons.org/licenses/by-nd/2.0/`, OpenAlex `cc-by-nd`, Crossref `https://arxiv.org/licenses/nonexclusive-distrib/1.0`), §7 (p. 18) and §9 (*Concluding remarks*, p. 20):

> §7, p. 18: *"By the EXPTIME-hardness of nonemptiness, it follows that the uniform closure ordinal of a datalog program over linear orders has to be at least singly exponential. We suspect that this lower bound is closer to the actual closure ordinal than our computable upper bound."*
>
> §9, p. 20: *"We also obtained a computable uniform upper bound on the closure ordinal of datalog programs on linear orders. Then best lower bound we know for the uniform closure ordinals is singly exponential."*

By Definition 7.1 (p. 14) and §2.1 (pp. 3–4), Datalog programs over $\{<\}$ have unbounded IDB arity, no equality, no constants, and no negation; $\mathrm{cl}(\Pi, \mathcal{A})$ is the length of the **shortest** sequential rule-application computation sequence reaching the fixed point on $\mathcal{A}$, and $\mathrm{ucl}(\Pi, \mathcal{LO}) := \max_{\mathcal{A} \in \mathcal{LO}} \mathrm{cl}(\Pi, \mathcal{A})$ over the class $\mathcal{LO}$ of all finite and infinite strict linear orders. *(Note: Schwandtner's PhD thesis, *Datalog on Infinite Structures*, 2008, `doi:10.18452/15836`, establishes tower bounds only on custom infinite structures $H_r$ with extra predicates and explicitly leaves pure linear orders open in Ch. 9.2, pp. 155–156.)*

## Resolution Summary (`outcome: disproved`)

The complete self-contained disproof is in [PROOF.md](PROOF.md) with pure-integer verification in [verify.py](verify.py).

We refute Grohe & Schwandtner's singly-exponential conjecture by constructing an explicit family of safe pure Datalog programs $\Pi_m$ over $\{<\}$ ($m \ge 1$, $m + 2$ IDB symbols, $3m + 4$ rules, max IDB arity $4m + 4$, max body IDBs $3$, max distinct variables per rule $4m + 10$, exact total variable occurrences $20m^2 + 80m + 46 = \Theta(m^2)$ tokens / $O(m^2 \log m)$ bits) using nested **guarded antiparallel-front doubling steppers** such that on $(\mathbb{Z}, <)$, on $(\mathbb{N}, <)$, and on every finite linear order $\mathcal{A}_N = (\{0, \dots, N\}, <)$ with $N \ge 3\,\mathrm{tow}(m) + 1$:
$$\mathrm{ucl}(\Pi_m, \mathcal{LO}) \;\ge\; \mathrm{cl}(\Pi_m, \mathcal{A}) \;\ge\; \mathrm{cl}_{\mathrm{par}}(\Pi_m, \mathcal{A}) \;\ge\; 1 + \sum_{k=0}^{m} \bigl(1 + \mathrm{tow}(k)\bigr) \;>\; \mathrm{tow}(m),$$
where $\mathrm{tow}(0) = 1$ and $\mathrm{tow}(k + 1) = 2^{\mathrm{tow}(k)}$. Consequently,
$$\sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO}) \;\ge\; \mathrm{tow}\!\left(\Omega\!\left(\sqrt{\frac{n}{\log n}}\right)\right)$$
in bit length (and $\mathrm{tow}(\Omega(\sqrt{n}))$ in token length), which is **strictly non-elementary** and exceeds $\exp_k(\mathrm{poly}(n))$ for every fixed $k \ge 1$.

## Verification

Command:
```sh
.venv/bin/python -B -W error -u targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/verify.py
```

[verify.py](verify.py) imports only `ast` and `sys` and uses only exact integer `+`, `-`, `*` arithmetic (zero floats, complex numbers, division, modulo, exponentiation, bitwise, or shift operations). It independently checks:
1. AST self-audit of [verify.py](verify.py) (`imports=['ast', 'sys']`, `bad=[]`);
2. Syntactic parameters, acyclicity, and pairwise disjoint head-pair independence of $\Pi_m$ for $m = 1..5$;
3. Closed-form stepper recurrence $f_r(t) = 3B + \lceil t / r \rceil$ and exact closure at round $B$ for $B \in \{1, 2, 4, 8, 16, 32, 64\}$;
4. Literal ground $8$-tuple evaluation of all $7$ rules of simultaneous $\Pi_1$ on $\mathcal{A}_7 = \{0, \dots, 7\}$ (witness `(0, 4, 0, 1, 0, 7, 0, 2)` first appears at round `6 = T_2`, closure at round `6`);
5. Full simultaneous multi-dimensional Pareto closure of $\Pi_1, \Pi_2, \Pi_3$ over $(\mathbb{Z}, <)$ (exact witness and closure at rounds `6`, `11`, `28`);
6. Exact $(B + 1)^2 - 1$ closure for the bonus resettable $2$-counter transition operator ($B = 1..5$).

## Scope and Non-Claims

- Status is `candidate` (`outcome: disproved`); [PROOF.md](PROOF.md) and [verify.py](verify.py) are **not externally peer-reviewed and not formalized in Lean 4**.
- Refutes the singly-exponential conjecture for general (unbounded-arity) pure Datalog over $\mathcal{LO}$ as formulated in Definition 7.1 and §2.1 of Grohe & Schwandtner (2009).
- Does **not** resolve **fixed-arity** Datalog (the family $\Pi_m$ uses maximal IDB arity $4m + 4$).
- Does **not** close the fine-grained gap between our Tower lower bound ($F_3$) and the Ackermannian Dickson–König upper bound ($F_\omega$) from Lemma 7.9.
- On dense linear orders without endpoints ($\mathcal{DLO}$), Theorem 7.11 of Grohe & Schwandtner (2009) continues to give the singly-exponential bound $\mathrm{ucl}(\Pi, \mathcal{DLO}) \le 3^{n^2}$.
- [verify.py](verify.py) verifies only finite instances ($m \le 5$ syntax, $B \le 64$ stepper, $\Pi_1$ ground on $\mathcal{A}_7$, $\Pi_1$–$\Pi_3$ Pareto closure, $B \le 5$ bonus counter); the general theorem for all $m \ge 1$ is proved in [PROOF.md](PROOF.md).
