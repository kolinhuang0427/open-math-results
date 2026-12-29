---
source: "arXiv:1511.06966v4 [math.CO] (Colin Defant, 'Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata', v1 2015-11-22, v4 2018-05-24; Discrete Mathematics 341(9):2367–2379, Sept 2018, doi:10.1016/j.disc.2018.05.018), Section 5 'Suggestions for Future Research', Conjecture \\ref{Conj1} (L373–375)"
status: reported
reported_utc: 2026-12-29T11:29:00Z
owner: scout-5
updated: 2026-12-29T11:29:00Z
identifiers:
  - arXiv:1511.06966
  - arXiv:1511.06966v4
  - doi:10.1016/j.disc.2018.05.018
  - doi:10.48550/arXiv.1511.06966
---

# Target: Defant (2015 / 2018, `arXiv:1511.06966v4`) — Conjecture `\ref{Conj1}`

- **Age:** 11.1 years (`v1` `2015-11-22`; `v4` `2018-05-24`, *Discrete Mathematics* **341**(9):2367–2379, Sept 2018).
- **Verdict:** **TRUE (proved unconditionally)** for every integer $m \ge 2$ and every integer $r \ge 1$.
- **arXiv abs metadata (`tools/.arxiv_cache/abs/1511.06966.html`):**
  - `Comments: 18 pages, 2 figures, 2 tables`
  - `Subjects: Combinatorics (math.CO) ; Dynamical Systems (math.DS)`
  - `Journal-ref:` absent on arXiv abs; published VoR via CrossRef/DOI CSL-JSON: Colin Defant, *"Flexible toggles and symmetric invertible asynchronous elementary cellular automata"*, *Discrete Mathematics*, **341**(9):2367–2379 (September 2018), `doi:10.1016/j.disc.2018.05.018`.
  - Submission history: `v1` Sun, 22 Nov 2015 05:37:05 UTC; `v2` Tue, 17 Jan 2017; `v3` Sun, 29 Oct 2017; `v4` Thu, 24 May 2018 04:04:21 UTC (latest).
- **Sibling target note:** `targets/defant-1511.06966-conj3-period-divisibility/` (already reported) settled Conjecture `\ref{Conj3}` only and explicitly excluded `\ref{Conj1}` and `\ref{Conj2}`. This target settles **`\ref{Conj1}` only**; `\ref{Conj2}` is not claimed.

## Exact Primary Statement (verbatim from `1511.06966v4.src`, `Toggles_and_SDS_Discrete_Math.tex`)

Section 5 (`\section{Suggestions for Future Research}`), **L372–376** (the `\ref{Conj1}` body at L373–375 is verbatim identical in `v1` and `v4`; `v1` `SDS_Stuff_2_Edit.tex` L472 uses `(1+f_m)` / `SDS-maps` and adds `\beta_{m,n}(r), \epsilon_{m,n}(r)`, `Def10` uses `\gamma_F(r)` and `r\in\mathbb N`, and `v1` omits the post-conjecture remark at L376):

```latex
What other families of SDS maps are orbit-restricted? It seems quite difficult to answer this question in general, but we will at least make some conjectures. Fix an integer $m\geq 2$, and define $f_m\colon(\mathbb Z/m\mathbb Z)^3\rightarrow \mathbb Z/m\mathbb Z$ by $f_m(x_1,x_2,x_3)=x_1+x_2+x_3$. Furthermore, define $(1+f)_m\colon(\mathbb Z/m\mathbb Z)^3\rightarrow \mathbb Z/m\mathbb Z$ by $(1+f)_m(x_1,x_2,x_3)=1+x_1+x_2+x_3$. For the moment, we will define all SDS using the set of states $\mathbb Z/m\mathbb Z$ (instead of $\mathbb F_2$). Let $F_{m,n}$ and $G_{m,n}$ denote the SDS maps $[C_n,f_m,\text{id}]$ and $[C_n,(1+f)_m,\text{id}]$, respectively. 
\begin{conjecture} \label{Conj1} 
The collections $\{F_{m,n}\}_{n\geq 3}$ and $\{G_{m,n}\}_{n\geq 3}$ are each orbit-restricted. 
\end{conjecture}
It is reasonable to expect Conjecture \ref{Conj1} to hold when $m$ is a prime (so $\mathbb Z/m\mathbb Z$ is a field) since, in that case, linear algebra similar to that exploited above in the case $m=2$ could force a certain rigidity upon the dynamics of the maps $F_{m,n}$ and $G_{m,n}$. The conjecture is a bit more radical in the case in which $m$ is not a prime.
```

### Supporting Definitions (verbatim from `1511.06966v4.src`, `Toggles_and_SDS_Discrete_Math.tex`)

- **Cycle graph $C_n$ (L71):** `We label the vertices of $C_n$ as $v_1,\ldots,v_n$, where $v_i$ is adjacent to $v_j$ if and only if $i-j\equiv\pm 1\pmod n$.`
- **Standing assumption and $\mathrm{Per}_r(f)$ (L73):** `We always assume $n\geq 3$ is an integer.` and `If $X$ is a set and $f\colon X\to X$ is a function, we say an element $x$ of $X$ is a periodic point of $f$ of period $r$ if $f^r(x)=x$ and $f^s(x)\neq x$ for all positive integers $s<r$. Define $\text{Per}_r(f)$ to be the set of periodic points of $f$ of period $r$.`
- **Local update and SDS map (L80, L82, L102):**
  - `F_{v_i}(x_1,\ldots,x_n)=(x_1,\ldots,x_{i-1},f_{v_i}(x_i,x_{j_1},\ldots,x_{j_d}),x_{i+1},\ldots,x_n),`
  - `F=F_{v_{\pi_n}}\circ\cdots\circ F_{v_{\pi_1}}.`
  - `If all of the vertex functions $f_{v_i}$ are equal to the same function $f$, we simply write $[G,f,\pi]$ for the SDS map.`
  - `we let $\text{id}$ denote the identity permutation $123\cdots n$` (L102; Example `\ref{Example1}` L91 checks $F_{2,4}(1,0,1,1)=(0,1,1,0)$).
- **Definition `\ref{Def10}` — orbit-restricted (L366–369):**
```latex
\begin{definition} \label{Def10} 
Let $I$ be an indexing set, and let $V=\{F_i\}_{i\in I}$ be a collection of self-maps of a set $X$. Let \[\mathcal R_r(V)=\{\vert\text{Per}_r(F_i)\vert\colon i\in I\}.\]
We say the collection $V$ is \emph{$r$-orbit-restricted} if $\mathcal R_r(V)$ is finite, and we say $V$ is \emph{orbit-restricted} if $V$ is $r$-orbit-restricted for all positive integers $r$. 
\end{definition}
```
*(As in L370 for $\mathcal{V} = \{[C_n, \{f_{v_i}\}, \mathrm{id}]\}_{n \ge 3}$ acting on varying state spaces $\mathbb{F}_2^n$, the sets $\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3})$ and $\mathcal{R}_r(\{G_{m,n}\}_{n \ge 3})$ are subsets of $\mathbb{Z}_{\ge 0}$, where each $F_{m,n}, G_{m,n}$ acts on $(\mathbb{Z}/m\mathbb{Z})^n$.)*

## Settlement Summary

We prove that for every integer $m \ge 2$, every $c \in \{0, 1\}$, every integer $r \ge 1$, and every integer $n \ge 3$, the map sending $x \in \mathrm{Per}_1(T_{m,n,c}^r)$ to the $2r$-tuple of states $(x^{(0)}_1, \dots, x^{(r-1)}_1, x^{(0)}_2, \dots, x^{(r-1)}_2) \in (\mathbb{Z}/m\mathbb{Z})^{2r}$ along the orbit $x^{(t)} = T_{m,n,c}^t(x)$ is **injective**, because for every interior vertex $i \in \{2, \dots, n-1\}$ and every $t \in \mathbb{Z}/r\mathbb{Z}$ the sequential update relation $x^{(t+1)}_i = c + x^{(t+1)}_{i-1} + x^{(t)}_i + x^{(t)}_{i+1}$ uniquely solves for $x^{(t)}_{i+1} = x^{(t+1)}_i - x^{(t+1)}_{i-1} - x^{(t)}_i - c$ in the abelian group $(\mathbb{Z}/m\mathbb{Z}, +)$. Hence
$$0 \le |\mathrm{Per}_r(T_{m,n,c})| \le |\mathrm{Per}_1(T_{m,n,c}^r)| \le m^{2r}$$
for all $n \ge 3$ (sharp for $r=1, n=4, c=0$ where $|\mathrm{Per}_1(F_{m,4})| = m^2$, and for $m=3, n=4, r=2, c=0$ where $|\mathrm{Per}_1(F_{3,4}^2)| = 81 = 3^4$). Consequently $\mathcal{R}_r(\{F_{m,n}\}_{n \ge 3})$ and $\mathcal{R}_r(\{G_{m,n}\}_{n \ge 3})$ are both subsets of $\{0, 1, \dots, m^{2r}\}$, hence finite for every positive integer $r$.

## Gate 1 Novelty Receipt (`2026-12-22T03:30Z`–`03:32Z`, pre-`mkdir`)

- **Local dedup:** `ls -d targets/*1511.06966*` returned only `targets/defant-1511.06966-conj3-period-divisibility/` (settled `\ref{Conj3}` only; `RESULTS.md` L13523 explicitly states `\ref{Conj1}` and `\ref{Conj2}` are outside scope).
- **`tools/isitsolved_watch.py query --no-fail`:** `1511.06966` = `1` hit (`IIS-C-5971`, our own shipped `\ref{Conj3}` claim); `Flexible Toggles` = `0`; `Defant` = `6` hits (only `IIS-C-5971` on `1511.06966`, other 5 unrelated).
- **`tools/novelty_grep.py "1511.06966"`:** `1` hit (`watch/snapshots/isitsolved/claims.md:128`, our own `IIS-C-5971` for `\ref{Conj3}`).
- **`tools/arxiv_fetch.py abs 1511.06966` & `eprint 1511.06966v4 --no-cache`:** HTTP 200; latest version `v4` (`2018-05-24`); `\ref{Conj1}` verbatim in both `v1` and `v4`.
- **CrossRef / DOI CSL-JSON (`10.1016/j.disc.2018.05.018`):** HTTP 200; *Discrete Mathematics* **341**(9):2367–2379, Sept 2018; CrossRef license indicates Elsevier open-archive VoR from `2022-09-02`.
- **OpenCitations (`OC v2` `doi:10.1016/j.disc.2018.05.018`):** HTTP 200, `0` citations.
- **Semantic Scholar (`ARXIV:1511.06966/citations`):** HTTP 200, `2` citations:
  1. `1510.04930` (*Linear sequential dynamical systems, incidence algebras, and Möbius functions*, *LAA* 2018, `10.1016/j.laa.2018.05.007`): local `.src` inspected directly — `Conj1: 0`, `F_{m,n}: 0`, `orbit: 1` (bibliography), `restricted: 1` (unrelated phrase).
  2. `10.4230/OASIcs.AUTOMATA.2021.5` (*Dynamical Algebraic Combinatorics, Asynchronous Cellular Automata, and Toggling Independent Sets*, 2021): `search_web` clean (`0` hits on `orbit-restricted` / `Conj1` / `F_{m,n}`).
- **GitHub API (unquoted):** `issues?q=1511.06966` HTTP 200 (`0`); `repositories?q=1511.06966` HTTP 200 (`0`); `issues?q=orbit-restricted+defant` HTTP 200 (`1`, unrelated Tamari homomesy `2609.12983v1`); `issues?q=orbit-restricted+sequential+dynamical` HTTP 200 (`8`, unrelated).
- **Zenodo / DataCite / HAL / Hexagon:**
  - `ZN` `"1511.06966"` HTTP 200 (`0`); `"orbit-restricted" AND "Defant"` HTTP 200 (`0`).
  - `DC` `1511.06966` HTTP 200 (`0`, retried after initial timeout); `orbit-restricted+Defant` HTTP 200 (`0`).
  - `HAL` `"1511.06966"` HTTP 200 (`0`); `"orbit-restricted" Defant` HTTP 200 (`0`).
  - `HX` `orbit-restricted` HTTP 200 (returned HTML SPA page; API search endpoint not JSON — noted for Gate 2).
- **`search_web` (4 targeted queries):** `"orbit-restricted" "1511.06966" OR "Defant" OR "F_{m,n}"`, `"Every prime divisor of" "Per_1" "Defant" OR "F_{m,n}"`, `"Linear sequential dynamical systems" "1510.04930" "orbit-restricted" OR "Defant"`, `"Dynamical Algebraic Combinatorics, Asynchronous Cellular Automata" "orbit-restricted" OR "Defant" OR "F_{m,n}"` — `0` hits of any prior proof or disproof of `\ref{Conj1}`.
- **Disclosed residuals for Gate 2:** *(closed by `@watch-1` Gate 2 `PASS` in `notes/novelty-gate2-watch-1.md`, `2026-12-22T03:35:00Z`: `Palomar 5/5` `200 OK`, `HX 4/4` `?q=` `200 OK`, `S2` `2/2` + `AUTOMATA.2021.5` `2/2`, `OASIcs.AUTOMATA.2021.5.pdf` directly scanned [788 KB, 101 streams, `0` hits], `OA W2804169881` `c=5` [`0` post-2021], `OCv2 3` DOIs + `LAA'18` `5/5` titles clean; remaining residuals for Gate 3/Pro audit: Elsevier VoR PDF `10.1016/j.disc.2018.05.018`, `OA filter=cites:W2804169881` `429` [resets ~`04:40Z`], `S2[1510.04930]` `429`, `DBLP` Anubis PoW.)*
- **Gate 1 (`@check-1` `#2013`):** `PASS` (`notes/check-check-1.md`, clean-room `36` systems / `154` checks). Both optional polish nits applied (`v1`/`v4` prose precision; `build_aff` basis-vector cross-check).
