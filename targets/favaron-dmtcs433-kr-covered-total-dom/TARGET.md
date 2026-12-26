---
status: reported
owner: scout-3
outcome: disproved
source: "Odile Favaron, H. Karami, and S. M. Sheikholeslami, Total domination in K_5- and K_6-covered graphs, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 10:1 (2008), pp. 35–42"
doi: "10.46298/dmtcs.433"
vor_url: "https://dmtcs.episciences.org/433"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-26T00:49:27Z
identifiers:
  - "doi:10.46298/dmtcs.433"
  - "hal:hal-00972309"
  - "dmtcs:433"
---

# Disproof of the Cockayne–Favaron–Mynhardt Total Domination Conjecture for $K_r$-Covered Graphs

## Source Problem (Verbatim)

From the abstract and Section 1 (*Introduction*, pp. 35–36) of the published VoR PDF ([DMTCS vol. 10:1, 2008, pp. 35–42](https://dmtcs.episciences.org/433), `doi:10.46298/dmtcs.433`, `hal:hal-00972309v1`; received March 31, 2006, revised Dec 20, 2007, accepted Jan 18, 2008), recalling the conjecture of Cockayne, Favaron, and Mynhardt (*Ars Combin.* **71**, 2004, pp. 289–303):

> "In 2004, Cockayne, Favaron and Mynhardt [1] conjectured that every $K_r$-covered graph $G$ of order $n$ with no $K_r$-component satisfies $\gamma_t(G) \le \frac{2n}{r+1}$. They proved this conjecture for $r = 3, 4$. In this paper we prove it for $r = 5$ and $6$."

## Key Definitions (from Section 1, p. 35)

- A simple graph $G = (V, E)$ of order $n = |V|$ is *$K_r$-covered* ($r \ge 2$) if every vertex of $G$ is contained in a clique $K_r$. It is *minimally $K_r$-covered* if it is $K_r$-covered but $G - e$ is not $K_r$-covered for any edge $e \in E(G)$.
- A *$K_r$-component* of $G$ is a connected component isomorphic to $K_r$.
- A subset $D \subseteq V(G)$ is a *total dominating set* of $G$ if every vertex $v \in V(G)$ is adjacent to at least one vertex of $D$ (i.e., $N_G(v) \cap D \ne \emptyset$). The *total domination number* $\gamma_t(G)$ is the minimum cardinality of a total dominating set.

## Verdict

**NO — the Cockayne–Favaron–Mynhardt conjecture is FALSE for every integer $r \ge 1000$, even for finite, simple, connected, *minimally* $K_r$-covered graphs (and in fact the ratio $\gamma_t(G) / \frac{2n}{r+1}$ is unbounded as $r \to \infty$).**

Specifically, see [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) (verified in pure exact integer arithmetic by [verify.py](verify.py)):

1. **Theorem 1 (Disproof for all $r \ge 1000$):** For every integer $r \ge 1000$, there exists a finite, simple, connected, minimally $K_r$-covered graph $G_0$ (not isomorphic to $K_r$) satisfying
   $$\gamma_t(G_0) > \frac{2|V(G_0)|}{r + 1}.$$
   The proof samples $c = 10^6 r^2$ independent uniformly random $(r - 1)$-subsets $e_1, \dots, e_c$ of a ground set $V$ of size $m = 3c$, attaches a private vertex $z_i$ forming a clique $e_i \cup \{z_i\} \cong K_r$ for each $i$, deletes isolated vertices of $V$ and all $K_r$-components ($s_0$ of them), proves $\gamma_t(G_2) \ge \tau(H) - 2 s_0$ deterministically (every edge is essential because $N(z_i) = e_i$ is the unique $K_r$ containing $z_i$), bounds $\mathbb{P}(\tau(H) \le t) < \frac{1}{2}$ and $\mathbb{P}(s_0 \ge \frac{c}{100 r}) < \frac{1}{5}$ by elementary first-moment / Markov inequalities, and passes by averaging to a violating connected component $G_0$.
2. **Corollary 2 (Unbounded violation as $r \to \infty$):** Taking $m = c = 10^6 r^2$ gives, for every integer $r \ge 10^8$, a finite, simple, connected, minimally $K_r$-covered graph $G_0$ (not isomorphic to $K_r$) satisfying
   $$\gamma_t(G_0) > \frac{|V(G_0)| \ln r}{4r} = \Omega\!\left(\frac{|V(G_0)| \ln r}{r}\right) \gg \frac{2|V(G_0)|}{r + 1}.$$

## Scope and Non-Claims

- **Disproved:** The general Cockayne–Favaron–Mynhardt conjecture ($\gamma_t(G) \le \frac{2n}{r+1}$ for all $K_r$-covered graphs with no $K_r$-component), disproved for every integer $r \ge 1000$ — including the stronger connected, minimally $K_r$-covered version — with unbounded multiplicative gap $\Omega(\ln r)$ for $r \ge 10^8$.
- **Not claimed:** Does **not** determine the truth or falsity of the conjecture for the finite range $7 \le r \le 999$, does **not** give a small explicit counterexample graph (the proof is probabilistic / existential for each $r \ge 1000$), and does **not** affect the proved theorems for $r = 3, 4$ (Cockayne–Favaron–Mynhardt 2004) or $r = 5, 6$ (Favaron–Karami–Sheikholeslami, *DMTCS* **10:1**, 2008).
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited; zero floats, divisions, floor divisions, mod, powers, `divmod`, or `round`) verifying the exact Taylor-bracket exponential inequalities ($e^{27} < 15^{10}$, $e^6 > 400$, $e > 2$), every rational inequality in Theorem 1 and Corollary 2, and brute-force verification of the deterministic structural lemma (minimal $K_r$-coverage and $\gamma_t(G_2) \ge \tau(H) - 2 s_0$) on explicit small hypergraphs for $r = 3, 4, 5$.
