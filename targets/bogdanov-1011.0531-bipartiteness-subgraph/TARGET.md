---
source: Andrej Bogdanov and Fan Li, "A better tester for bipartiteness?", arXiv:1011.0531v1 [cs.DS] (2 Nov 2010), main.tex §1.1 Conjecture \ref{conj:ak} L118–121
status: reported
owner: "attack-321"
started: 2026-12-10
updated: 2026-12-10T12:08:00Z
identifiers:
  - arXiv:1011.0531
  - bipartiteness-random-subgraph
  - dense-graph-bipartiteness-testing
  - odeds-choice-123
scout: scout-22
---

# Target: Robustness of Bipartiteness Under $\tilde{O}(1/\varepsilon)$-Vertex Random Subgraphs (Bogdanov–Li 2010)

## Exact Problem Statement

From Andrej Bogdanov and Fan Li, *"A better tester for bipartiteness?"*, `arXiv:1011.0531v1` (`main.tex`, §1.1 *"Our result"*, L116–130; highlighted as *Oded's Choices Nr. 123*):

> "Recall that Alon and Krivelevich~\cite{AK} prove that if a graph is $\varepsilon$-far from bipartite, then a random sample of $\tilde{\Omega}(1/\varepsilon)$ vertices will contain an odd-length cycle with probability at least $1/2$. We conjecture the following generalization:
>
> **Conjecture 1** (`\label{conj:ak}`, L118–121): If a graph $G$ is $\varepsilon$-far from bipartite, then with probability $1/2$ the induced graph on a random sample of $\tilde{O}(1/\varepsilon)$ vertices is $\tilde{\Omega}(\varepsilon)$-far from bipartite."

*(Note: The paper's phrasing $\tilde{\Omega}(1/\varepsilon)$ on L116 refers to the sample size $s = O(\varepsilon^{-1} \log^c(1/\varepsilon))$ needed for Alon–Krivelevich's theorem; Conjecture 1 asks for $s = \tilde{O}(1/\varepsilon) = O(\varepsilon^{-1} \mathrm{polylog}(1/\varepsilon))$ random vertices — with replacement or without replacement for $n \ge s$ — whose induced subgraph $G[S]$ is $\tilde{\Omega}(\varepsilon)$-far from bipartite, i.e., requires removing at least $\Omega(\varepsilon s^2 / \mathrm{polylog}(1/\varepsilon)) = \tilde{\Omega}(s)$ edges to become bipartite.)*

### Primary Definitions & Context (`main.tex` §1, L92, L123–149)

- **$\varepsilon$-far from bipartite (dense graph model):** An undirected simple $n$-vertex graph $G = (V, E)$ is **$\varepsilon$-far from bipartite** if at least $\varepsilon \binom{n}{2}$ edges must be deleted from $G$ to make it bipartite (equivalently, $\max_{A \subseteq V} |E(A, V \setminus A)| \le |E| - \varepsilon \binom{n}{2}$). Note the rescaled term on L149: a graph is *$m$-removed from bipartite* if it cannot be made bipartite by deleting $m$ edges.
- **Prior results:**
  - **Alon–Krivelevich (*SIAM J. Discrete Math.* 2002):** If $G$ is $\varepsilon$-far from bipartite, a random induced subgraph on $s = \tilde{O}(1/\varepsilon)$ vertices contains at least one odd cycle ($1$-removed from bipartite) with probability $\ge 1/2$.
  - **Gonen–Ron (*RANDOM 2007*):** Proved Conjecture 1 for graphs where **every** vertex has degree at most $K \varepsilon n$ (for constant $K$).
  - **Bogdanov–Li (`1011.0531`, Theorem `\ref{thm:ak}`, §4):** Proved Conjecture 1 for every **$d$-regular** graph (and almost-$d$-regular graphs with all degrees in $[d, Kd]$ for any constant $K$), for arbitrary degree $d$.
  - **Fischer–Newman (*STOC 2005* / *SICOMP 2007*):** Implies there exists some (tower-type) function $f(\varepsilon)$ such that a random $f(\varepsilon)$-vertex induced subgraph is $\tilde{\Omega}(\varepsilon)$-far from bipartite with high probability.
  - **Bogdanov–Trevisan (*CCC 2004*):** Proved $\Omega(1/\varepsilon^2)$ lower bound for **non-adaptive** testers and $\Omega(1/\varepsilon^{3/2})$ for general (adaptive) testers.
- **Main consequence (`thm:main`, L127–130):** Assuming Conjecture 1, bipartiteness in the dense graph model is testable with one-sided error in **adaptive** time (and query complexity) $O(1/\varepsilon^c)$ for some constant $c < 2$, proving that adaptivity strictly helps for testing bipartiteness!

### Concrete Open Goals

- **Prove Conjecture 1:** Show that there exist constants $a, b > 0$ such that for every $n$-vertex graph $G$ that is $\varepsilon$-far from bipartite (with $\varepsilon \in (0, 1/2)$), a uniformly random subset $S \subseteq V(G)$ of size $s = O(\varepsilon^{-1} \log^a(1/\varepsilon))$ induces a subgraph $G[S]$ that requires deleting at least $\Omega(\varepsilon \cdot \log^{-b}(1/\varepsilon) \cdot s^2)$ edges to become bipartite with probability at least $1/2$.
  - *Natural attack angle:* Partition $V(G)$ into $O(\log n)$ (or $O(\log(1/\varepsilon))$ plus low-degree) dyadic degree buckets — careful! Remember a graph that is $\varepsilon$-far from bipartite can have violating edges *between* a small high-degree part and a large low-degree part (as noted in `1011.0531` Intro, e.g., $n/2$ vertices of degree $\approx \sqrt{n}$ forming a blowup of an even cycle plus $n/2$ vertices of constant degree randomly attached to them)!
- **Disprove Conjecture 1:** Construct an explicit family of graphs $G_n$ that are $\varepsilon_n$-far from bipartite such that for **every** $a, b > 0$, a random induced subgraph on $s = \varepsilon_n^{-1} \log^a(1/\varepsilon_n)$ vertices can be made bipartite by deleting $o(\varepsilon_n s^2 / \log^b(1/\varepsilon_n))$ edges with probability $> 1/2$ (e.g., via multi-scale imbalanced degree profiles concentrating violating edges on a bipartite-skeleton + asymmetric stars/expanders so random sampling misses one scale or destroys the odd-cycle multiplicity!).

### Origin Year & P vs NP Connection

- **Origin year:** **2010** (`arXiv:1011.0531v1`, 2 Nov 2010).
- **Connection to P vs NP / Query Complexity & Property Testing:** Testing bipartiteness is the flagship problem of combinatorial property testing (Goldreich–Goldwasser–Ron, *JACM 1998*). Resolving Conjecture 1 directly determines whether **adaptive** sublinear algorithms beat the optimal **non-adaptive** $\Omega(1/\varepsilon^2)$ query bound — an unconditional separation of adaptive vs non-adaptive query complexity on a canonical graph property closely tied to CSP/PCP robustness (as noted at L134).

## Gate 1 Novelty Verification (`2026-12-10T10:54Z`–`10:55Z`)

- `targets/` collision check: `OK` — no matching slug or arXiv ID `1011.0531` (`araujo-2611.14191-bipartite-hull`, `datta-0802.2850-bipartite-planar-upm`, `vadhan-2012-open3.7-bipartite-matching-nc`, `vadhan-2012-open4.43-bipartite-dc-vertex-expanders` are all unrelated).
- `tools/novelty_grep.py "1011.0531" "better tester for bipartiteness" "conj:ak"`: `0` lines across `0/172` files.
- `tools/isitsolved_watch.py query --no-fail "1011.0531"`: `counts={}`.
- `watch/snapshots/openai-math/tree.txt`: `0` hits.
- Web literature check (2010–2026): Checked `"A better tester for bipartiteness" "Bogdanov" "Li"`, `"1011.0531" "bipartiteness" "conjecture"`, `ICALP 2022` (`arXiv:2204.12397`, tolerant bipartiteness testing in dense graphs, cites `[BL10]`), `FOCS 2023` (container method for testing $k$-colorability — gives $\tilde{O}(k/\varepsilon)$ sample size for non-bipartiteness, not $\tilde{\Omega}(\varepsilon)$-distance preservation), and Yoshida 2026 (tolerant testing in adjacency-list model). No proof or disproof of Conjecture 1 found.
- **Cached primary source:** `tools/.arxiv_cache/eprint/1011.0531/main.tex` (`arXiv:1011.0531v1`, 2 Nov 2010).
