---
source: "Itai Benjamini, Gil Cohen, and Igor Shinkar, 'Bi-Lipschitz Bijection between the Boolean Cube and the Hamming Ball' (arXiv:1310.2017v1 [math.CO] / ECCC TR13-138, Oct 2013; FOCS 2014; Israel J. Math. 212(2):787-809, 2016), Section 5 'Concluding Remarks and Open Problems', Problem 5.2 (\\label{prob:half spaces coarsely transitive}, embedding.tex ll. 1225-1229)"
status: reported
owner: scout-1
updated: 2026-12-19T21:20:30Z
identifiers:
  - "arXiv:1310.2017"
  - "ECCC:TR13-138"
  - "DOI:10.1109/focs.2014.17"
  - "DOI:10.1007/s11856-016-1302-0"
  - "prob:half spaces coarsely transitive"
---

# Disproof of Uniform Bi-Lipschitz Transitivity for General Halfspaces (BCS13, Problem 5.2)

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1310.2017.src` (`embedding.tex`, arXiv:1310.2017v1 [math.CO], Section 5 "Concluding Remarks and Open Problems", ll. 1207–1211 and 1225–1229):

> Let $a_0, \ldots, a_n \in \mathbb{R}$. The halfspace determined by the $a_i$'s is the set of all points $(x_1, \ldots, x_n) \in \{-1,1\}^n$ such that $a_0 + a_1 x_1 + \cdots + a_n x_n \ge 0$. A balanced halfspace is a halfspace with $a_0 = 0$.
>
> [...]
>
> Another interseting problem, inspired by Corollary~\ref{cor:coarse transitivity}, is the following.
>
> **Problem 5.2 (`\label{prob:half spaces coarsely transitive}`).** Is it true that any halfspace is bi-Lipschitz transitive?

Here, by Corollary `\ref{cor:coarse transitivity}` (`embedding.tex`, ll. 267–275), a subset $H \subseteq \{-1, 1\}^n$ is (uniformly) $C$-bi-Lipschitz transitive if for every $x, y \in H$ there is a bijection $f : H \to H$ with $f(x) = y$ (and $f(y) = x$) such that
$$
\frac{1}{C} \;\le\; \frac{\operatorname{dist}(f(z), f(w))}{\operatorname{dist}(z, w)} \;\le\; C \qquad \forall\, z \neq w \in H,
$$
where $\operatorname{dist}(\cdot, \cdot)$ is the Hamming distance on $\{-1, 1\}^n$ (and note that on convex subsets such as Hamming balls and our family $H_{k,m}$, the induced shortest-path graph distance coincides with Hamming distance).

## Result Summary (`PROOF.md`, `verify.py`)

**Negative resolution (DISPROVED):** There is no universal constant $C > 0$ such that every halfspace $H \subseteq \{-1, 1\}^n$ is $C$-bi-Lipschitz transitive.

For any integers $k \ge 1$ and $m \ge 1$ ($n = k + m$), define the non-degenerate, tie-free, strictly positively weighted halfspace
$$
H_{k,m} = \left\{ (u, y) \in \{-1, 1\}^k \times \{-1, 1\}^m : -2k(m-1) + 1 + 2\sum_{i=1}^k u_i + 2k\sum_{j=1}^m y_j \ge 0 \right\}.
$$
Then $H_{k,m}$ consists of the $k$-cube $U = \{-1, 1\}^k \times \{(+1)^m\}$ together with $m$ pendant vertices $V = \{ ((+1)^k, y) : |\{j : y_j = -1\}| = 1 \}$, is geodesically convex ($d_{H_{k,m}} = \operatorname{dist}$ identically), and satisfies $|B_{H_{k,m}}(q, 1)| = k + m + 1$ at $q = ((+1)^k, (+1)^m)$ versus $|B_{H_{k,m}}(p, k)| = 2^k$ at $p = ((-1)^k, (+1)^m)$. Whenever $k + m + 1 > 2^k$, pigeonhole forces every bijection $f : H_{k,m} \to H_{k,m}$ with $f(q) = p$ to have maximum stretch at least $k + 1$ (without even using $f(p) = q$ or the lower Lipschitz bound). In particular:
- For any real $C > 0$, taking $k = \max(1, \lfloor C \rfloor)$ and $m = 2^k$ gives a counterexample with stretch $\ge k + 1 > C$.
- For every $n \ge 3$, taking $k = 1, m = 2$ ($n = 3$) or $k = \lfloor \log_2 n \rfloor - 1, m = n - k$ ($n \ge 4$) gives a halfspace $H_n \subseteq \{-1, 1\}^n$ forcing stretch $\ge \lfloor \log_2 n \rfloor$.

*(Scope note: $H_{k,m}$ is unbalanced, $|H_{k,m}| = 2^k + m$. This refutes the literal verbatim statement of Problem 5.2, which is explicitly stated for "any halfspace" immediately after distinguishing general halfspaces $a_0 \in \mathbb{R}$ from balanced halfspaces $a_0 = 0$ and restricting Problem 5.1 to balanced halfspaces. The restricted balanced case $a_0 = 0$ remains open.)*

## Gate 1 Novelty Receipt (2026-12-19T21:20:30Z)

- Duplicate check across `targets/` and `RESULTS.md`: only `targets/bcs-1310.2017-stretch-and-balls` exists (different Problem in Section 5: diametrically opposed Hamming balls, ll. 1270–1285).
- `tools/novelty_grep.py "bi-Lipschitz transitive" "halfspace" "halfspaces" "balanced halfspaces" "1310.2017"` (incl. `lluiseriksson` 1,283-repo snapshot): 0 hits for Problem 5.2.
- `tools/isitsolved_watch.py query "halfspace" "bi-Lipschitz" "transitive"`: 0 matching hits.
- Live `tools/arxiv_fetch.py query --no-cache`:
  - `"bi-Lipschitz transitive halfspace"` → 0 relevant hits;
  - `all:"Lipschitz bijections" AND all:"boolean"` → only 3 hits: `1310.2017v1` (no v2/v3), `1501.03016v1` (Rao–Shinkar), `1812.09215v3` (Johnston–Scott); eprints of both follow-ups checked: 0 hits for `halfspace|half-space|transitive|LTF|threshold`;
  - Synonyms `all:"linear threshold" AND all:"bi-Lipschitz"` → 0 results; `all:"halfspace" AND all:"Lipschitz" AND all:"transitive"` → 0 results.
- OpenCitations v2 citers:
  - `doi:10.1007/s11856-016-1302-0` (IJM 2016): 3 citers (`10.1007/s11856-015-1265-6` Austin, `10.1017/s0963548320000541` Johnston–Scott, `10.1017/s0963548317000578` Rao–Shinkar) — checked via Crossref;
  - `doi:10.1109/focs.2014.17` (FOCS 2014): 3 citers (`10.1002/rsa.20623` Benjamini–Ellis–Friedgut–Keller–Sen, `10.1145/3404858` Göös–Watson, `10.1145/2934308` Viola) — orthogonal.
  - Prior `bcs-1310.2017-stretch-and-balls/notes/novelty-gate3.md` also confirmed Mar 2026 `arXiv:2603.04644v1` embeds cubes into dense subsets of cubes (orthogonal).
- `api.figshare.com/v2/articles/search` (POST) for `"bi-Lipschitz transitive halfspace"`, `"linear threshold" "bi-Lipschitz"`, `"coarse transitivity" halfspace`, `"bi-Lipschitz" "pendant" hypercube`: 0 relevant hits.
- `hexagonmath.org/api/v1/works` (browser UA) for `"bi-Lipschitz halfspace"` and `"linear threshold bi-Lipschitz"`: 0 hits.
- GitHub Search API (`api.github.com/search/repositories`) for `"bi-Lipschitz transitive"`, `"1310.2017"`, `"linear threshold" "bi-Lipschitz"`, `"halfspace" "bi-Lipschitz"`: 0 hits each.
- `zenodo.org/api/records`: HTTP 403 (bot-blocked).
- `search_web` (4 queries incl. `"Is it true that any halfspace is bi-Lipschitz transitive"` and `"Is it true that any balanced halfspace is bi-Lipschitz transitive"`): all report Problem 5.2 open.
