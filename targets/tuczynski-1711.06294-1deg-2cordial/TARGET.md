---
status: reported
owner: scout-1
updated: "2026-12-31T04:50:00Z"
title: "Counterexample to Conjecture 20: 1-degenerated connected hypergraphs need not be 2-cordial"
source_paper: "Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, On cordial labeling of hypertrees, Discrete Mathematics & Theoretical Computer Science (DMTCS) vol. 21:4 (2019), #1, pp. 1–14"
source_problem: "Section 5 (Conclusions), Conjecture 20, p. 13"
arxiv: "1711.06294v4"
doi: "10.23638/dmtcs-21-4-1"
vor_url: "https://dmtcs.episciences.org/5658/pdf"
license: "CC-BY 4.0"
verdict: FALSE
---

# Target: Are All 1-Degenerated Connected Hypergraphs 2-Cordial?

## Source Problem

From Michał Tuczyński, Przemysław Wenus, and Krzysztof Węsek, *"On cordial labeling of hypertrees"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*), vol. **21**:4 (2019), #1, pp. 1–14 (`doi:10.23638/dmtcs-21-4-1`; compiled VoR PDF p. 1 header prints `received 21st Nov. 2017, revised 20th Dec. 2019, accepted 20th June 2019` [with `"revised 20th Dec. 2019"` as a verbatim typographical date]; PDF p. 1 arXiv margin stamp prints `arXiv:1711.06294v4 [math.CO] 22 Jul 2019`; Episciences landing-page publication metadata gives `7 August 2019`; `arXiv:1711.06294v4` is byte-identical to the compiled journal VoR PDF at `https://dmtcs.episciences.org/5658/pdf`, licensed under Creative Commons Attribution 4.0 International, `CC-BY 4.0`; no paywalled journal extension exists).

Section 2 (pp. 2–3) defines hypergraphs and $k$-cordial labelings:

> "A hypergraph $H$ is a pair $H = (V, E)$, where $V$ is the set of vertices and $E$ is a set of non-empty subsets of $V$ called edges. We consider finite (not necessarily uniform) hypergraphs with edges of cardinality at least 2. ... The degree of vertex $v$, denoted by $d(v)$, is the number of edges containing $v$."

> "Let $f : V \to \mathbb{Z}_k$ be a vertex labeling of a hypergraph $H = (V, E)$ with $n$ vertices and $m$ edges. This vertex labeling induces an edge labeling of $H$, also denoted by $f$, defined by $f(e) = \sum_{v \in e} f(v)$ (the sum is taken modulo $k$) for $e \in E$. ... Denote by $n_a(f)$ and $m_a(f)$ the numbers of vertices and edges, respectively, labeled with $a$. We say that $f$ is $k$-cordial if for all $a, b \in \mathbb{Z}_k$ we have $|n_a(f) - n_b(f)| \le 1$ and $|m_a(f) - m_b(f)| \le 1$. If $H$ admits a $k$-cordial labeling then $H$ is called $k$-cordial."

Section 5 (*Conclusions*, p. 13) defines $d$-degeneracy and poses Conjecture 20:

> "A hypergraph $H$ is called $d$-degenerate if every subhypergraph $H'$ of $H$ (meaning $V(H') \subseteq V(H)$ and $E(H') \subseteq E(H)$) has a vertex of degree at most $d$. In case of graphs, 1-degeneracy coincides with being a forest. However, in general hypergraphs, the class of 1-degenerated hypergraphs is much wider than the class of hyperforests (where a hyperforest is understood as a disjoint union of hypertrees). In this paper, we proved that all hypertrees are 2-cordial. It seems to be a natural next step to determine if the following conjecture is true:
>
> Conjecture 20. All 1-degenerated connected hypergraphs are 2-cordial."

## Resolution Summary

**Answer: FALSE (DISPROVED).** [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) gives:
- **Primary minimal counterexample (`CE1`):** $V = \{0, 1, 2, 3, 4, 5\}$ ($n = 6$), $E = \{\{0, 1, 2\}, \{0, 1, 3\}, \{0, 4\}, \{1, 5\}\}$ ($m = 4$, edge sizes $3, 3, 2, 2$, degrees $(3, 3, 1, 1, 1, 1)$).
- **3-uniform minimal counterexample (`CE2`):** $V = \{0, 1, 2, 3, 4, 5\}$ ($n = 6$), $E = \{\{0, 1, 2\}, \{0, 1, 3\}, \{0, 2, 4\}, \{1, 2, 5\}\}$ ($m = 4$, 3-uniform, degrees $(3, 3, 3, 1, 1, 1)$).
- **3-uniform linear counterexample (`CE3`):** $n = 14$, $m = 8$, pairwise edge intersections of size at most $1$, degrees $(3^5, 1^9)$.
- **Infinite family $H_k$ ($k \ge 1$):** $n = 4k + 2$, $m = 4k$, all vertex degrees odd.

Every witness is blocked by a two-line mod-$2$ parity contradiction: $n \equiv 2 \pmod 4$ forces $\sum_{v \in V} f(v) \equiv 1 \pmod 2$, $m \equiv 0 \pmod 4$ forces $\sum_{e \in E} f(e) \equiv 0 \pmod 2$, yet all odd vertex degrees force $\sum_{e \in E} f(e) = \sum_{v \in V} d(v) f(v) \equiv \sum_{v \in V} f(v) \equiv 1 \pmod 2$. All claims, including exhaustive 1-degeneracy across every subhypergraph of `CE1` and `CE2`, exhaustive non-existence of any 2-cordial labeling, and minimality ($0$ counterexamples on $n \le 5$), are verified in [verify.py](verify.py).

## Novelty Check Summary

Crossref (`10.23638/dmtcs-21-4-1`, `is-referenced-by-count = 0`), Semantic Scholar (`citationCount = 0`), OpenCitations v2 (`[]`), and web searches returned no proof or disproof of Conjecture 20 of Tuczyński–Wenus–Węsek (*DMTCS* **21**:4, 2019, #1). OpenAlex reports `cited_by_count = 6` on `W2768746490`; those six records were not fetched or inspected here.

## Scope and Non-Claims

- Disproves Conjecture 20 (p. 13) of Tuczyński–Wenus–Węsek (*DMTCS* **21**:4, 2019, #1), including its 3-uniform and 3-uniform linear restrictions.
- Does not affect Theorem 2 (all hypertrees are 2-cordial and 3-cordial) or Conjecture 3 (all hypertrees are $k$-cordial for every $k \ge 2$).
- Does not characterize which 1-degenerate connected hypergraphs are 2-cordial (e.g., whether the parity condition is the sole obstruction).
- Not external peer review and not formalized in Lean 4.
