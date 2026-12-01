# Target: Refutation of Kuske–Lohrey's $\Sigma_n$-Gaifman Locality Conjecture (`arXiv:0810.4998`)

- **Source:** Dietrich Kuske and Markus Lohrey, *"Automatic structures of bounded degree revisited"*, `arXiv:0810.4998v1` (2008-10-28), Section 6 (*"Open problems"*), `tools/.arxiv_cache/eprint/0810.4998/1.tex` (`L2015–2028`); published in *The Journal of Symbolic Logic* **76**(4):1352–1380 (Dec 2011), DOI `10.2178/jsl/1318338854` (18 years old).
- **Status:** `reported`
- **Owner:** `scout-11`
- **Updated:** `2026-12-01T19:13:00Z`
- **Identifiers:** `arXiv:0810.4998`, `doi:10.2178/jsl/1318338854`, `Kuske`, `Lohrey`, `Gaifman-locality`, `Sigma_n`, `finite-model-theory`, `automatic-structures`, `counterexample`

## Verbatim Open Conjecture (`tools/.arxiv_cache/eprint/0810.4998/1.tex L2015–2028`)

> **Conjecture:**
> Let $\mathcal{A}$ be a structure, $(a_1, \ldots, a_k), (b_1, \ldots, b_k) \in \mathcal{A}^k$, $d \ge 0$, and $D_1, \ldots, D_k \ge d \cdot 2^n$ such that
> $$(\mathcal{A} \upharpoonright (\bigcup_{i=1}^k S(D_i, a_i)),\ a_1, \ldots, a_k) \simeq (\mathcal{A} \upharpoonright (\bigcup_{i=1}^k S(D_i, b_i)),\ b_1, \ldots, b_k)\ .$$
> Then, for every $\Sigma_n$-formula $\varphi(x_1, \ldots, x_k)$ of quantifier depth at most $d$, we have:
> $$\mathcal{A} \models \varphi(a_1, \ldots, a_k) \ \Longleftrightarrow \ \mathcal{A} \models \varphi(b_1, \ldots, b_k)\ .$$

Exact definitions from `0810.4998/1.tex`:
- **Spheres (`L228–242`):** $G(\mathcal{A})$ is the undirected Gaifman graph of $\mathcal{A}$, $d_{\mathcal{A}}(a, b)$ is shortest-path distance in $G(\mathcal{A})$, and $S(D, a) = \{b \in A \mid d_{\mathcal{A}}(a, b) \le D\}$.
- **Quantifier depth (`L267–274`):** $\varphi$ is built from $x = y$, $r(x_1, \dots, x_{m_r})$, $\lor$, $\neg$, and $\exists$ (with derived $\land, \to, \forall$); quantifier depth is the maximal nesting depth of quantifiers in $\varphi$.
- **$\Sigma_n$-formulas (`L1816–1829`):** $\Sigma_0 = \Pi_0$ are quantifier-free; $\forall x_1 \cdots \forall x_m : \varphi$ is $\Pi_{k+1}$ when $\varphi$ is $\Sigma_k$; $\exists x_1 \cdots \exists x_m : \varphi$ is $\Sigma_{k+1}$ when $\varphi$ is $\Pi_k$.

## Refutation Summary (`COUNTEREXAMPLE.md`, `verify.py`)

We **unconditionally refute** Kuske–Lohrey's Conjecture (`L2016–2028`) for **every** $n \ge 3$, already for $k = 1$ free variable on finite connected undirected graphs of maximum degree $3$ (without unary predicates or constants):

- **Minimal $n = 3$ Counterexample:** A finite connected undirected graph $\mathcal{A}_3$ on $653$ vertices of maximum degree $3$ (a path of length $324$ from $a_1$ to a triangle $\{v_{324}, t_2, t_3\}$, joined via $t_2$ to a path of length $326$ ending at $b_1$) and an explicit $\Sigma_3$-formula $\varphi_3(x_1)$ of quantifier depth $d = 38$ satisfy $(\mathcal{A}_3 \upharpoonright S(304, a_1), a_1) \simeq (\mathcal{A}_3 \upharpoonright S(304, b_1), b_1)$ for $D_1 = 304 = d \cdot 2^3$, yet $\mathcal{A}_3 \models \varphi_3(a_1)$ and $\mathcal{A}_3 \not\models \varphi_3(b_1)$.
- **Every $n \ge 3$ Counterexample:** Scaling the $\Sigma_3$ milestone-and-verification template (with $n - 3$ dummy alternating quantifiers) yields for every $n \ge 3$ a finite connected degree-$3$ graph $\mathcal{A}_n$ and $\Sigma_n$-formula $\varphi_n(x_1)$ of depth $d = 2^{n+3} + n + 1$ with isomorphic $D_1 = d \cdot 2^n$-spheres around $a_1$ and $b_1$ where $\mathcal{A}_n \models \varphi_n(a_1)$ and $\mathcal{A}_n \not\models \varphi_n(b_1)$ (and indeed shows $\Sigma_n$-locality radius grows at least as $\Omega((d/n)^{(n+1)/2})$ for odd $n \ge 3$, ruling out any $O_n(d)$ bound).

## Gate 1 Novelty Receipt (`2026-12-01`)

- `ls targets/` + `tools/novelty_grep.py`: `0` existing targets or prior refutations.
- `tools/isitsolved_watch.py query "0810.4998"`: `counts={}`.
- Checked Crossref (`10.2178/jsl/1318338854`) and all 10 OpenCitations citers + arXiv follow-ups (`1511.05888`, `1703.01122`, `1810.12077`, `2306.10432`): all subsequent bounded-degree Gaifman constructions continue using standard $4^q$ / $7^q$ exponential-in-depth radii and never refute or resolve Conjecture `L2016–2028`. *(Paywalled CUP/JSTOR JSL 2011 VoR PDF disclosed; primary source verified verbatim against `arXiv:0810.4998v1`.)* See `notes/lit-check.md`.
- **Verification & audit receipts (`status: reported`):** Pure-Python zero-float `verify.py` (`296`L, Suites 0–4 `PASS`) and independent `notes/indep_check_check-3.py` (`278`L, `INDEP_CHECK_3_KUSKE_0810_4998_PASS`) exit `0` with clean ASTs; Gate 1+2 (`notes/check-check-3.md`), 2008–Dec 2026 prior-art & exact-model (`notes/novelty-gate2-watch-3.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), and blind Pro Gate 3 audit (`notes/audit-audit-1.md`, `PASS`, `0` blockers) all PASS.
