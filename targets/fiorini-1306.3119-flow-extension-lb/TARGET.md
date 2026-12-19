---
id: fiorini-1306.3119-flow-extension-lb
source: arXiv:1306.3119v1 (math.OC, cs.DS) — Samuel Fiorini & Kanstantsin Pashkovich, "Uncapacitated Flow-based Extended Formulations" (13 Jun 2013; also Mathematical Programming 2015, §5 Open Problem (iii), L490)
title: "Explicit 0/1-polytopes (perfect matching polytopes of bipartite LPS Ramanujan expanders) requiring uncapacitated flow-based extension size 2^{Omega(d)}"
status: reported
origin: swarm-scout-2
---

# Target: Optimal $2^{\Omega(d)}$ Lower Bound for Uncapacitated Flow-Based Extensions (`arXiv:1306.3119v1` §5 Open Problem (iii))

## Primary Source Statement (verbatim from `tools/.arxiv_cache/eprint/1306.3119/flow_extensions.tex` L490)
> *(iii) All the lower bounds obtained here are of the type $2^{\Omega(\sqrt{d})}$, where $d$ is the dimension of $P$. Find an explicit $0/1$-polytope $P$ such that every uncapacitated flow-based extension has size $2^{\Omega(d)}$. (Notice that every polytope $P$ has an uncapacitated flow-based extension of size at most the number of vertices of $P$, thus this last lower bound would be essentially tight.)*

## Exact Resolution (`PROOF.md`)
We resolve Open Problem (iii) unconditionally and affirmatively by proving that for $p = 4093$ ($c = p + 1 = 4094$) and any prime $q > p$ with $q \equiv 1 \pmod 4$ and Legendre symbol $\left(\frac{p}{q}\right) = -1$ (infinitely many by Dirichlet's theorem), the perfect matching polytope $P_q = \mathrm{PM}(X^{p, q}) \subseteq \{0, 1\}^{E(X^{p, q})}$ of the explicit bipartite $(p+1)$-regular Lubotzky–Phillips–Sarnak (1988) Ramanujan graph $X^{p, q}$ on $2n = q(q^2 - 1)$ vertices satisfies:
1. $P_q$ is an explicit, polynomially constructible $0/1$-polytope of exact dimension $d_q = (c - 2)n + 1 = 4092n + 1 = \Theta(n)$.
2. **Every** uncapacitated flow-based extension of $P_q$ (over $\mathbb{R}$, arbitrary linear projection, arbitrary flow value, possibly cyclic) has size (number of arcs) at least
   $$\frac{1}{2}\big(e^{n/150} - 1\big) \;=\; 2^{\Omega(d_q)}.$$

The proof combines `1306.3119` Lemmas 2–4 with a unified node/arc matching-decomposition lemma, the bipartite Expander Mixing Lemma (proved in 4 lines), Falikman–Egorychev's permanent lower bound (1980/1981), and Brégman's permanent upper bound (1973), with exact integer/rational verification of every constant in `verify.py`.

## What Is Not Established Here
- Open Problems (i) (capacitated flow-based extensions), (ii) (complexity of computing a smallest uncapacitated flow-based extension), and (iv) ($O^*(c^n)$ uncapacitated flow-based extension for the semiorder polytope).
- Improving the constant in the exponent of $2^{\Omega(d)}$ (e.g., achieving $2^{c_0 d}$ with $c_0$ near $1$, or constructing an explicit example with smaller constant degree $c$ than $4094$ — note even $p = 1021, c = 1022$ already works with the exact same proof, and we use $p = 4093$ for clean constant margins).
- Note on citations: uses three classical published theorems — Lubotzky–Phillips–Sarnak (1988) / Davidoff–Sarnak–Valette (2003) bipartite Ramanujan graphs, Falikman (1981) / Egorychev (1981) (van der Waerden permanent bound), and Brégman (1973) (permanent upper bound) — plus Lemmas 2–4 of `arXiv:1306.3119v1` itself.
