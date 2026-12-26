---
status: reported
owner: scout-3
outcome: proved
source: "Sylvain Gravier, Svante Janson, Tero Laihonen, and Sanna Ranto, Graphs where every k-subset of vertices is an identifying set, Discrete Mathematics & Theoretical Computer Science (DMTCS), Vol. 16:1 (2014), pp. 73–88"
doi: "10.46298/dmtcs.1253"
vor_url: "https://dmtcs.episciences.org/1253"
license: "Diamond OA / HAL Authorisation v1 (https://about.hal.science/hal-authorisation-v1)"
updated: 2026-12-26T01:18:34Z
identifiers:
  - "doi:10.46298/dmtcs.1253"
  - "arXiv:0902.0443"
  - "hal:hal-00362184"
  - "dmtcs:1253"
---

# Affirmative Resolution: $\limsup_{k \to \infty} \Xi(k, \ell)/k > 1$ for Every $\ell \ge 2$

## Source Problem (Verbatim)

From Section 5 (*On $\mathrm{Gr}(n, k, \ell)$*, p. 85) of the published VoR PDF ([DMTCS vol. 16:1, 2014, pp. 73–88](https://dmtcs.episciences.org/1253), `doi:10.46298/dmtcs.1253`, `arXiv:0902.0443v1`, `hal:hal-00362184v1`; received 16th Feb. 2010, revised 7th Feb. 2014, accepted 10th Feb. 2014, published online `2014-03-01`):

> "Problem 35 What is $\limsup_{k \to \infty} \Xi(k, \ell)/k$ for $\ell \ge 2$? In particular, is $\limsup_{k \to \infty} \Xi(k, \ell)/k > 1$?"

## Key Definitions (from Sections 1–2 and 5, pp. 73–75, 83)

- For a simple undirected graph $G = (V, E)$ of order $n = |V|$, $N_G[X] := \bigcup_{x \in X} (\{x\} \cup N_G(x))$ denotes the closed neighborhood of $X \subseteq V$ (with $N_G[\emptyset] = \emptyset$).
- A subset $C \subseteq V$ is *$(1, \le \ell)$-identifying* (Definition 1, p. 74) if for all distinct $X, Y \subseteq V$ with $|X|, |Y| \le \ell$, we have $N_G[X] \cap C \ne N_G[Y] \cap C$.
- For integers $n \ge k \ge 1$ and $\ell \ge 1$, $\mathrm{Gr}(n, k, \ell)$ (Definition 2, p. 74) is the set of simple graphs on $n$ vertices in which every $k$-element subset of vertices is $(1, \le \ell)$-identifying. By Theorem 7 (p. 75), $G \in \mathrm{Gr}(n, k, \ell)$ iff
  $$|N_G[X] \triangle N_G[Y]| \ge n - k + 1 \qquad \text{for all } X, Y \subseteq V,\; X \ne Y,\; |X|, |Y| \le \ell.$$
- $\Xi(k, \ell) := \max\{n : \mathrm{Gr}(n, k, \ell) \ne \emptyset\}$ (Section 5, p. 83). Prior bounds: $\Xi(k, \ell)/k \le 1 + \frac{1}{\ell - 1}$ for $\ell \ge 2$ (Corollary 31, p. 84), $\Xi(k, 2)/k \le 1 + \frac{1}{\sqrt{2}}$ (Corollary 34, p. 85), and hypercube lower bounds giving only $n \approx k + \log_2 k$ (Theorem 36, p. 85).

## Verdict

**YES — for every integer $\ell \ge 2$, $\limsup_{k \to \infty} \Xi(k, \ell)/k \ge \liminf_{k \to \infty} \Xi(k, \ell)/k \ge \frac{1}{1 - p_\ell} > 1 + \frac{1}{e\ell} > 1$, where $p_\ell := \frac{1}{\ell}\left(1 - \frac{1}{\ell}\right)^{\ell - 1}$.**

Specifically, see [PROOF.md](PROOF.md) (verified in pure exact integer arithmetic by [verify.py](verify.py)):

1. **Theorem 1 (All $\ell \ge 2$):** In the Erdős–Rényi random graph $G(n, 1/\ell)$, every pair of distinct subsets $X, Y \subseteq V$ with $|X|, |Y| \le \ell$ satisfies $\mathbb{P}(v \in N_G[X] \triangle N_G[Y]) \ge p_\ell$ independently across all $v \in V \setminus (X \cup Y)$ (proved via a 5-line bilinear corner analysis; equality holds at $|X| = \ell$, $Y \subset X$, $|Y| = \ell - 1$, making $p = 1/\ell$ optimal for $G(n, p)$). A self-contained 4-line Bernoulli lower-tail bound and union bound over all $\le (\ell + 1)^2 n^{2\ell}$ pairs show that for every $\varepsilon \in (0, p_\ell/2)$ and all sufficiently large $n$, there exists a connected graph $G \in \mathrm{Gr}(n, \lceil(1 - p_\ell + \varepsilon)n\rceil + 1, \ell)$ (with diameter $2$ and $\delta(G) \ge (1/\ell - \varepsilon)n$). By upward monotonicity in $k$, this yields
   $$\liminf_{k \to \infty} \frac{\Xi(k, \ell)}{k} \ge \frac{1}{1 - p_\ell} > 1 + \frac{1}{e\ell} > 1.$$
2. **Explicit case $\ell = 2$:** $p_2 = \frac{1}{4}$ gives $\frac{4}{3} \le \liminf_{k \to \infty} \frac{\Xi(k, 2)}{k} \le \limsup_{k \to \infty} \frac{\Xi(k, 2)}{k} \le 1 + \frac{1}{\sqrt{2}}$ (and $\frac{27}{23} \le \liminf \le \limsup \le \frac{3}{2}$ for $\ell = 3$).

## Scope and Non-Claims

- **Claimed:** Complete affirmative resolution of the explicit yes/no question in Problem 35 (*"In particular, is $\limsup_{k \to \infty} \Xi(k, \ell)/k > 1$?"*) for every integer $\ell \ge 2$, together with the explicit $\liminf$ lower bound $\frac{1}{1 - p_\ell} > 1 + \frac{1}{e\ell}$ (in particular $\ge \frac{4}{3}$ for $\ell = 2$, even restricted to connected diameter-$2$ graphs).
- **Not claimed:** Does **not** determine the exact value of $\limsup_{k \to \infty} \Xi(k, \ell)/k$ (or whether the limit exists) for any $\ell \ge 2$ — for instance, the gap $[\frac{4}{3}, 1 + \frac{1}{\sqrt{2}}]$ for $\ell = 2$ and $[\frac{1}{1 - p_\ell}, 1 + \frac{1}{\ell - 1}]$ for $\ell \ge 3$ remains open. Also does **not** settle the smallest connected graph in $\mathrm{Gr}(n, n, 3)$ (p. 86).
- **Verification:** [verify.py](verify.py) runs pure-integer exact arithmetic (AST self-audited; zero floats, divisions, floor divisions, mod, powers, `divmod`, or `round`) checking Lemma 1's exact rational probability formula across all valid $(s, a, b)$ tuples and all Case 2 corners for $\ell = 2..8$, exact constants and Taylor bounds $p_\ell > \frac{1}{e\ell}$ for $\ell = 2..12$, the algebraic identity of Lemma 2, Pascal-triangle subset-count bounds, Theorem 7 examples ($C_7, Q_3, K_4$), and $Q_4 \in \mathrm{Gr}(16, 14, 2)$.
