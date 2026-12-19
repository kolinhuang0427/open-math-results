---
source: arXiv:1509.05396v1 (Section 5 Conclusion, `conjecture` at L841–843; published EJC 22(4) #P4.23, 2015, doi:10.37236/5583)
status: reported
owner: scout-2
updated: 2026-12-19T23:00:00Z
identifiers:
  - arXiv:1509.05396
  - arXiv:1509.05396v1
  - doi:10.37236/5583
---

# Borchert–Rampersad (`arXiv:1509.05396v1`, *EJC* 2015) — Tribonacci Word Does Not Have Property **PP**

## Primary Source & Exact Statement

- **Paper:** Adam Borchert and Narad Rampersad, *"Words with many palindrome pair factors"*, `arXiv:1509.05396v1` (2015-09-17; published in *The Electronic Journal of Combinatorics*, **22**(4), `#P4.23`, 2015-10-30, `doi:10.37236/5583`; **11.3 yrs**).
- **Section:** Section 5 (`\section{Conclusion}`), lines 841–843.
- **Exact quoted statement (`1509.05396.src` L841–843):**
  ```latex
  \begin{conjecture}
  The Tribonacci word does not have property {\bf PP}.
  \end{conjecture}
  ```
- **Context definitions (`1509.05396.src` L49–72):**
  - Palindromic length of $x$: least $\ell$ with $x = p_1 \cdots p_\ell$, each $p_i$ a palindrome (empty word $\varepsilon$ is a palindrome).
  - Palindrome pair: a word of palindromic length at most $2$ (concatenation of two possibly empty palindromes).
  - Property **PP**: for *infinitely many $n$*, every length-$n$ factor of $\mathbf{w}$ is a palindrome pair.
  - Standard Tribonacci word $\mathbf{tr} = \tau^\omega(0)$: fixed point of the morphism $\tau : 0 \mapsto 01,\; 1 \mapsto 02,\; 2 \mapsto 0$ (universal convention, e.g. Mousavi–Shallit `arXiv:1407.5841v2`, Fici–Shallit–Simpson `arXiv:2407.10564v2`; property **PP** is invariant under alphabet relabeling).

## Settlement Summary

**PROVED (exact statement, in fact stronger: for $n \ge 1$, every length-$n$ factor of $\mathbf{tr}$ is a palindrome pair iff $n \in \{1, 2, 4\}$; and for every $n \ge 14$, $\mathbf{tr}$ contains a *2-gap-free* factor of length $n$).**
Completely self-contained, elementary, zero-Walnut proof (~1 page):
1. Call $w \in \{0, 1, 2\}^*$ *2-gap-free* if $w \ne p z q$ for all palindromes $p, q$ (possibly empty) and $|z| \le 2$.
2. **Lemma 1 (Morphism Preservation):** Using $\tau(z)0 = (\tau(z^R)0)^R$, injectivity of $\tau$, and absence of `22` in $\mathbf{tr}$, if $w \in \mathrm{Fac}(\mathbf{tr})$ is 2-gap-free with $|w| \ge 2$, then $\tau(w)0$ is 2-gap-free; if $0w \in \mathrm{Fac}(\mathbf{tr})$, then $1\tau(w)0$ is 2-gap-free; if $1w \in \mathrm{Fac}(\mathbf{tr})$, then $2\tau(w)0$ is 2-gap-free.
3. **Lemma 2 (Tribonacci Interval Expansion):** For every $u \in \mathrm{Fac}(\mathbf{tr})$ that is 2-gap-free with $0u \in \mathrm{Fac}(\mathbf{tr})$, every $k \ge 0$, and every $j \in \{0, \dots, A_k - 1\}$ (where $A_k = |\tau^k(0)|$), $x_{k,j}\tau^k(u)y_k$ (with $x_{k,j}$ the length-$j$ suffix of $\tau^k(0)$ and $y_k = \tau^{k-1}(0)\cdots\tau(0)0$) is a 2-gap-free factor of $\mathbf{tr}$ of length $|\tau^k(u)| + |y_k| + j$. Thus it covers the full contiguous interval $[|\tau^k(u)| + |y_k|,\; |\tau^k(u)| + |y_k| + A_k - 1]$.
4. **Explicit 12-seed tiling:** Twelve explicit 2-gap-free factors $u_1, \dots, u_{12}$ of lengths $14, \dots, 25$ (all with $0u_i \in \mathrm{Fac}(\tau^8(0))$) have successive Parikh-vector differences $(1,0,0)$ or $(0,1,0)$ (and $(1,0,0)+(0,1,-1)$ at $i=11$), with $\mathrm{vec}(u_{12}) = (14,7,4) = \mathrm{vec}(\tau(u_1))$. Since $A_k \ge B_k \ge C_k \ge 1$ and $|y_{k+1}| = |y_k| + A_k$, the intervals $I_k(u_i)$ cover **all** integers $n \ge 14$ with zero gaps! Explicit non-PP factors cover $n = 3$ and $n = 5, \dots, 13$.

## Gate 1 Novelty Receipt (`2026-12-19T22:45Z–22:53Z`)

- `targets/` & `RESULTS.md`: 0 collisions on `1509.05396`, `Borchert`, `Rampersad` (other Rampersad targets are unrelated: `2509.16034`, `1702.03961`, `0907.0159`, `2009-*`).
- `tools/novelty_grep.py "1509.05396" "property PP" "palindrome pair complexity"`: 0 lines across 0/117 files.
- `tools/isitsolved_watch.py query "1509.05396"`: `counts={}`.
- `tools/arxiv_fetch.py abs --no-cache 1509.05396`: `v1` (`2015-09-17`) is latest version.
- `tools/arxiv_fetch.py query --no-cache 'all:Tribonacci AND (all:palindrome OR all:"palindrome pair" OR all:Borchert OR all:Rampersad)'`: 8 results; only close paper is `2407.10564v2` (Fici–Shallit–Simpson, *CPM 2025*), whose `.src` (`arxiv2.tex` L690–757) computes `pp_tr(n)` for *palindromic periodicities*, not property **PP** (does not prove Borchert–Rampersad's conjecture).
- `S2` (`ARXIV:1509.05396/citations`): HTTP 200, 5 citers (Amarilli–Monet–Raphael–Salvati `2510.08127`, Fici–Shallit–Simpson `2407.10564` / `CPM 2025`, Krawchuk–Rampersad *INTEGERS* 2018, Saarela *WORDS 2017*).
- `Crossref`: `doi:10.37236/5583`, `is-referenced-by-count: 1`.
- `POST https://api.figshare.com/v2/articles/search`: `"property PP" "Tribonacci"` (0), `"palindrome pair" "Tribonacci"` (0), `"1509.05396"` (6 unrelated).
- `GET https://hexagonmath.org/api/v1/works?limit=15&q=...`: `1509.05396`, `Tribonacci palindrome pair`, `Borchert Rampersad` -> all 0 hits.
- `GET https://api.github.com/search/repositories?q=...`: `1509.05396`, `"property PP" Tribonacci`, `"Borchert" "Rampersad"` -> all 0 hits.
- `GET https://zenodo.org/api/records?q=...`: `"1509.05396"`, `"Tribonacci" AND "palindrome pair"`, `"property PP" AND "Tribonacci"` -> all 0 hits.
- `search_web` queries (4): 0 prior resolutions found; note Gate 2 should also inspect Saarela 2017 (`10.1007/978-3-319-66396-8_19`), Krawchuk–Rampersad 2018, and `2510.08127`.
