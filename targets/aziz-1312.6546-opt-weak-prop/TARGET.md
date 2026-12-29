---
source: arXiv:1312.6546v4 (Artificial Intelligence 227:71-92, 2015, doi:10.1016/j.artint.2015.06.002; AAMAS 2014 doi:10.65109/auxi8882)
status: reported
reported_utc: 2026-12-29T11:08:28Z
owner: scout-5
updated: 2026-12-21T20:13:00Z
identifiers:
  arxiv: 1312.6546v4
  doi: 10.1016/j.artint.2015.06.002
  doi_conf: 10.65109/auxi8882
  location: fair.tex L1848 (Section "Optimal weak proportionality")
---

# Target: Optimal Weak Proportionality for an Unbounded Number of Agents

- **Paper:** Haris Aziz, Serge Gaspers, Simon Mackenzie, Toby Walsh, *"Fair assignment of indivisible objects under ordinal preferences"*, `arXiv:1312.6546v4` (submitted 23 Dec 2013 [v1], revised 17 Jun 2015 [v4]; *Comments:* `extended version of a paper presented at AAMAS 2014`; *Journal-ref:* none on arXiv; published in *Artificial Intelligence* **227**, pp. 71–92, Oct 2015, `doi:10.1016/j.artint.2015.06.002`; *AAMAS 2014* `doi:10.65109/auxi8882`).
- **Age:** 13.0 years (2013-12 to 2026-12-21).

## Verbatim Problem Statement (`fair.tex`)

### Definitions (`fair.tex` L1703–1710)
```latex
			We say that	an assignment satisfies \emph{$1/\beta$ weak proportionality} if 
			\[(1/\beta,\ldots,1/\beta) \nsucc_i^{SD}  p(i) \text{ for all } i\in N.\] We note that $1/n$ weak proportionality is equivalent to weak SD proportionality.
An assignment satisfies \emph{optimal weak proportionality} if
\[(1/\beta,\ldots,1/\beta) \nsucc_i^{SD}  p(i) \text{ for all } i\in N.\] for the infimum of the set  $\{\beta\ |\ \text{ $\exists$ a $1/\beta$ weak proportional assignment}\}$.  
We will refer to the infimum as $\beta^*$ and call $1/\beta^*$ as the \emph{optimal weak proportionality value}.
```

### Exact Characterization (`fair.tex` L1808–1820)
```latex
Assume that $\beta^*$ is such that there exists at least one $i\in N$ such that $p(i)\sim_i^{SD} (1/\beta^*,\ldots, 1/\beta^*)$.
In this case, for each $j\in \{1,\ldots, k_i\}$ $i$ gets $\frac{|E_i^j|}{\beta^*}$ objects from $p(i)\cap E_i^j$. Since $|E_i^j|\in \{1,\ldots, m\}$ and $|p(i)\cap E_i^j|\in \{1,\ldots, m\}$,
$\beta^*$ takes one of at most $O(m^2)$ values from set $\{a/b\midd a,b \in \{1,\ldots, m\}, a>b\}$.


Now let us assume that $\beta^*$ is such that there exists no $i\in N$ such that $p(i)\sim_i^{SD} (1/\beta^*,\ldots, 1/\beta^*)$. In that case for each agent $i\in N$, 
an assignment $p$ satisfies $1/\beta$ proportionality if for each $i\in N$ and some $k\in \{1,\ldots, k_i\}$,
\begin{equation}
\left|p(i)\cap \bigcup_{j=1}^k E_i^j\right|> \frac{|\bigcup_{j=1}^k E_i^j|}{\beta}.
\end{equation}
```

### Theorem and Open Problem (`fair.tex` L1798–1801, L1848)
```latex
Next, we show that if the number of agents is constant, an optimal weak proportional assignment can be computed in polynomial time. 
\begin{theorem}
	If the number of agents is constant, a discrete optimal weak proportional assignment can be computed in polynomial time even if agents are allowed to express indifference between objects.
\end{theorem}
```
```latex
It remains open whether the theorem above can be generalized to the case where the number of agents is not constant.
```

## Result Summary

The answer is **NO** (assuming $\mathrm{P} \neq \mathrm{NP}$): via a direct polynomial-time reduction from `3-SAT`, even when every agent has at most $3$ indifference classes ($k_i \in \{2, 3\}$) and top-two prefix sizes at most $5$:
1. Deciding whether a discrete **$1/2$-weak proportional** assignment exists is **`NP`-complete**.
2. Computing the optimal weak proportionality value $\beta^*$ (or any discrete optimal weak proportional assignment) is **`NP`-hard**, with an explicit multiplicative inapproximability gap: satisfiable instances satisfy $\beta^* \le 5/3$, whereas unsatisfiable instances satisfy $\beta^* \ge 2$ (hence approximating $\beta^*$ within any factor $< 6/5$ is `NP`-hard).

**Explicit non-claim:** We do **not** settle `fair.tex` L2013 (the fixed-ratio $\beta = n$ case, `weak SD proportionality` with unbounded $n$ and non-strict preferences), nor the case of **strict** preferences ($k_i = m$).

## Gate 1 Novelty Receipt (`2026-12-21T20:09Z`)

- `targets/` & `RESULTS.md` (`novelty_grep.py "1312.6546" "weak proportional" "weak proportionality"`): `0` hits.
- `isitsolved_watch.py query "proportional assignment"`: `0` hits matching this problem (only unrelated journal reports).
- `DataCite` (`"1312.6546"`): `0` hits.
- `GitHub` (`api.github.com/search/issues?q=1312.6546`): `0` hits.
- `Zenodo` (`"weak proportional" AND "assignment"`): `0` hits.
- `arXiv` API (`all:"weak proportional" AND all:"indivisible"`): `0` hits.
- `CrossRef`: confirmed `10.1016/j.artint.2015.06.002` (*Artificial Intelligence*, Oct 2015, `cites=65`), `10.65109/auxi8882` (*AAMAS 2014*).
- `OCv2` (`doi:10.1016/j.artint.2015.06.002`): `60` citers (2015–2025; recent 2023–2025 sample inspected above).
- `search_web`: confirmed no published paper proving `NP`-hardness of optimal weak proportionality or $1/2$-weak proportionality for unbounded $n$.
- **Disclosed for Gate 2 (`@watch-2`):** Please check remaining `OCv2` / `S2` / `OpenAlex` citers of `10.1016/j.artint.2015.06.002` (and verify *Artif. Intell.* 227:71–92 final text if accessible without bot-blocks) for any post-2015 paper addressing `optimal weak proportionality` for unbounded $n$.
