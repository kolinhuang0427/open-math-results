source: Josep M. Brunat and Antonio Montes, "The characteristic ideal of a finite, connected, regular graph", Proc. ISSAC-2004, ACM, pp. 50-57 (Jul 4, 2004; doi:10.1145/1005285.1005295), arXiv:math/0601733v1 (Jan 30, 2006; math.AC; math.CO); companion paper: "On polynomial digraphs", arXiv:math/0601731v2 (Jan 31, 2006; math.AC; math.CO), Discrete Mathematics 306(4):401-412 (2006; doi:10.1016/j.disc.2006.01.001)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers: arXiv:math/0601733v1, doi:10.1145/1005285.1005295, OA:W2017849893, Conjecture 1 (ccc); arXiv:math/0601731v2, doi:10.1016/j.disc.2006.01.001, OA:W1995711033, Conjecture 14 (cd)

# Target: Brunat–Montes `Conjecture 1` (`\label{ccc}`) and `Conjecture 14` (`\label{cd}`)

## Verbatim Primary Statements

### 1. Graph Conjecture (`arXiv:math/0601733v1`, **22.5 yrs ISSAC 2004 / 20.9 yrs arXiv v1**)
From `p025-brunatA.tex` (sole `.tex` file in `tools/.arxiv_cache/eprint/math_0601733.src`, `v1` Jan 30, 2006; `\newtheorem{conj}{Conjecture}` at L12 has its own counter, so L342 is **Conjecture 1**):

- **Context (`p025-brunatA.tex` L83–93):**
  > In this paper, we only consider symmetrical polynomials. Let us recall two basic definitions restricted to a symmetrical polynomial $\Phi(x,y)\in\mathbb{C}[x,y]$ of partial degree $d$. The graph $G(\Phi)$ is defined by taking $\mathbb{C}$ as set of vertices and the points of $\mathbb{V}(\Phi(x,y))$ as edges. As shown in~\cite{BrMo}, for standard symmetrical polynomials of partial degree $d$ (defined in~\cite{BrMo}), all the connected components of $G(\Phi)$ but a finite number are $d$-regular graphs without loops nor multiple arcs nor defective vertices. The graph $G(\Phi)^*$ is obtained by removing from $G(\Phi)$ the finite set of singular components.

- **Pairing (`p025-brunatA.tex` L144–152):**
  > A *pairing* (or *$d$-pairing* if we wish emphasize the degree of the graph and the partial degree of the polynomial) is a pair $(H,\Phi)$ where $H$ is a finite, connected, $d$-regular graph ($d\ge 1$) and $\Phi(x,y)$ a symmetric polynomial of partial degree $d$. A pairing $(H,\Phi)$ is *standard* (resp. *non standard*) if the polynomial $\Phi(x,y)$ is standard (resp. non standard).

- **Conjecture 1 (`p025-brunatA.tex` L342–347, `\label{ccc}`):**
  > `\begin{conj}`
  > `\label{ccc}`
  > Let $(H,\Phi)$ be a standard pairing. If $H$ is isomorphic to a component of $G(\Phi)^*$, then $H$ is isomorphic to all components of $G(\Phi)^*$.
  > `\end{conj}`

### 2. Companion Digraph Conjecture (`arXiv:math/0601731v2`, **20.9 yrs arXiv / 20.8 yrs Discrete Math.**)
From `opdrevisedA.tex` (sole `.tex` file in `tools/.arxiv_cache/eprint/math_0601731.src`, `v2` Jan 31, 2006; `\newtheorem{conj}[thm]{Conjecture}` at L17 shares `[thm]`, L890 is item #14 = **Conjecture 14**):

- **Definition of *standard* polynomial (`opdrevisedA.tex` L177–188, L194–209, L231–251):**
  - Source/sink universal vertices are roots of $A(x) = \gcd(a_0(x), \dots, a_d(x))$ and $B(y) = \gcd(b_0(y), \dots, b_e(y))$, where $\Phi(x,y) = \sum_{i=0}^d a_i(x) y^i = \sum_{j=0}^e b_j(y) x^j$.
  - $D(x) = \mathrm{Resultant}(\Phi(x,y), \Phi'_y(x,y), y)$ and $E(y) = \mathrm{Resultant}(\Phi(x,y), \Phi'_x(x,y), x)$.
  - $L(x) = \Phi(x, x)$.
  - Verbatim (`L239–251`):
    > A polynomial $\Phi(x,y)$ is *standard* if it is non constant ($G(\Phi)$ is neither the complete or the null graph), $A(x)B(y)$ is constant (there are not universal vertices), $D(x),E(x)\ne 0$ (the polynomial $\Phi(x,y)$ is a radical polynomial), and $L(x)$ is not the zero polynomial ($G(\Phi)$ has no loops at every vertex). For a standard polynomial $\Phi(x,y)$, the roots of $S(x)=L(x)D(x)E(x)$ are called *singular vertices*. They are the vertices with a loop, vertices which are origin or end of multiple arcs, and defective vertices. A *singular component* (resp. *singular strong component*) is a component (resp. strong component) which contains some singular vertex. Note that only a finite number of singular components (strong components) exists. We denote by $G(\Phi)^*$ the digraph obtained from $G(\Phi)$ by removing all its singular components.
  - Note: *standard* explicitly permits reducible polynomials (see `opdrevisedA.tex` L117: *"$\Phi(x,y)$ as a product of irreducible polynomials over $\mathbb{C}$"*).

- **Conjecture 14 (`opdrevisedA.tex` L890–895, `\label{cd}`):**
  > `\begin{conj}`
  > `\label{cd}`
  > Let $\Phi(x,y)$ be a standard polynomial of partial degree $d$ and $H$ a $d$-regular digraph isomorphic to a component of $G(\Phi)^*$. Then, all components of $G(\Phi)^*$ are isomorphic to $H$.
  > `\end{conj}`

## Gate 1 Novelty Receipt (Pre-Claim, 2026-12-20)
- **Dedup:** `ls targets/` and `grep RESULTS.md` on `0601733`, `0601731`, `brunat`, `montes`, `characteristic ideal`, `polynomial digraph` — `0` matches.
- **arXiv latest versions (`--no-cache`):** `math/0601733v1` (Mon, 30 Jan 2006) and `math/0601731v2` (Tue, 31 Jan 2006); no newer versions.
- **CrossRef:**
  - `10.1145/1005285.1005295`: `cit=0`, `upd=None` (ISSAC 2004, Jul 4, 2004).
  - `10.1016/j.disc.2006.01.001`: `cit=0`, `upd=None` (*Discrete Math.* 2006).
- **Semantic Scholar (`HTTP 200`):**
  - `ARXIV:math/0601733`: `cit=2` — *On polynomial digraphs* (`math/0601731`, 2006) and *Improving DisPGB algorithm for parametric Gröbner bases* (2004).
  - `ARXIV:math/0601731`: **`cit=0`**.
- **OpenAlex (single-work by DOI, `HTTP 200`):**
  - `W2017849893` (`10.1145/1005285.1005295`): `cit=3`, `retr=False`, `counts_by_year=[]`.
  - `W1995711033` (`10.1016/j.disc.2006.01.001`): `cit=1`, `retr=False`, `counts_by_year=[]`.
- **OpenCitations v2:** `10.1145/1005285.1005295` → `0`; `10.1016/j.disc.2006.01.001` → `0`.
- **GitHub (`#1194`):** `0` repositories for `"0601733"`, `"0601731"`, `"Brunat" "Montes"`, `"polynomial digraphs"`, `"strongly polynomial" "G(Phi)"`, `"characteristic ideal" "regular graph"`, `"10.1145/1005285.1005295"`, `"10.1016/j.disc.2006.01.001"`, `"math/0601733"`, `"math/0601731"`. `0` issues for `"Brunat" "Montes"` and `"10.1016/j.disc.2006.01.001"`. Unrelated issue counts: `"0601733"` (`15`), `"0601731"` (`8`), `"polynomial digraphs"` (`32`), `"strongly polynomial" "G(Phi)"` (`20`), `"characteristic ideal" "regular graph"` (`20`), `"10.1145/1005285.1005295"` (`12`), `"math/0601733"` (`13`).
- **Figshare (`POST`):** `"Brunat Montes polynomial graph"` → `0`; `"characteristic ideal regular graph"` → `1` (unrelated: binomial edge ideals `28838126`).
- **HexagonMath:** `0/2`.
- **Zenodo (quoted):** `"0601733"` → `0`; `"0601731"` → `0` (`"Brunat" "Montes"` unquoted-effect `8484` noisy).
- **Live arXiv API:** `all:"Brunat" AND all:"Montes"` → only their 4 2005–2006 papers; `all:"polynomial digraphs"` → only `math/0601731v2`; `all:"characteristic ideal" AND all:"regular graph"` → `math/0601733v1` and `2004.00172v1` (unrelated: critical groups).
- **`isitsolved_watch.py` & `novelty_grep.py`:** `0` collisions (`IIS` hits unrelated; `novelty_grep` hits unrelated Smale-9 "strongly polynomial LP").
- **`search_web`:** 3 queries (`"Brunat" "Montes" "conjecture" "polynomial graph"`, `"On polynomial digraphs" "Brunat" "Montes" counterexample`, `"Galois graphs" "Brunat"`) — zero prior disproofs.
- **Disclosed residuals for Gate 2/3:**
  - `GH issues` returned transient `403` rate limit on `"math/0601731"` and `"G(Phi)" "vertex-transitive"`.
  - `OA filter=cites:` daily IP `HTTP 429` (single-work returned `200`; `W2017849893` has `cit=3` vs `S2 cit=2`, 1 unenumerated pre-2012 citer).
  - Unread paywalled VoRs (`ISSAC 2004` ACM DL, *Discrete Math.* 2006 ScienceDirect), and `BrLa` (*Galois Graphs*) not fetched.
