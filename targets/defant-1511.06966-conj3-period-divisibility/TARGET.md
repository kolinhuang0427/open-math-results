---
source: "arXiv:1511.06966v4 [math.CO] (Colin Defant, 'Flexible Toggles and Symmetric Invertible Asynchronous Elementary Cellular Automata', v1 2015-11-22, v4 2018-05-24; Discrete Mathematics 341(9):2367–2379, Sept 2018, doi:10.1016/j.disc.2018.05.018), Section 5 'Suggestions for Future Research', Conjecture \\ref{Conj3} (L382–384)"
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: "1511.06966v4"
  doi: "10.1016/j.disc.2018.05.018"
  age_years: "11.1 (arXiv v1 2015-11-22); 8.6 (v4 2018-05-24 / Discrete Math. Sept 2018)"
  verdict: "TRUE (proved unconditionally for all n >= 3 and all m = 2^k, k >= 0)"
---

# Target: Defant (2015 / 2018, arXiv:1511.06966v4) — Conjecture `\ref{Conj3}`

## Exact Primary Statement

Source: `tools/.arxiv_cache/eprint/1511.06966.src` (freshly fetched `v4`, 24 May 2018), Section 5 `\section{Suggestions for Future Research}` (L361–384), `\begin{conjecture} \label{Conj3}` (**L382–384**):

```latex
\begin{conjecture} \label{Conj3}
Suppose $m$ is a power of $2$. If $F_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$. If $G_{m,n}$ has a periodic orbit of period $r$, then $r\mid m(n-1)$.
\end{conjecture}
```

(Footnote at L381: *"When $m=2$, Conjecture \ref{Conj3} follows from what we have already proven. We have also checked that Conjecture \ref{Conj3} holds for $n\leq 9$ when $m=4$ and for $n\leq 6$ when $m=8$."*)

## Exact Supporting Definitions (verbatim from `1511.06966v4.src`)

- **Standing assumption & cycle graph $C_n$** (L71, L73):
  - `We label the vertices of $C_n$ as $v_1,\ldots,v_n$, where $v_i$ is adjacent to $v_j$ if and only if $i-j\equiv\pm 1\pmod n$.`
  - `We always assume $n\geq 3$ is an integer.`
  - `we say an element $x$ of $X$ is a periodic point of $f$ of period $r$ if $f^r(x)=x$ and $f^s(x)\neq x$ for all positive integers $s<r$.`
- **Sequential update map** (L80, L102):
  - `F_{v_i}(x_1,\ldots,x_n)=(x_1,\ldots,x_{i-1},f_{v_i}(x_i,x_{j_1},\ldots,x_{j_d}),x_{i+1},\ldots,x_n)`
  - `F=F_{v_{\pi_n}}\circ\cdots\circ F_{v_{\pi_1}}.`
  - `we let $\text{id}$ denote the identity permutation $123\cdots n$`
- **Definitions of $F_{m,n}$ and $G_{m,n}$** (L372):
  > Fix an integer $m\geq 2$, and define $f_m\colon(\mathbb Z/m\mathbb Z)^3\rightarrow \mathbb Z/m\mathbb Z$ by $f_m(x_1,x_2,x_3)=x_1+x_2+x_3$. Furthermore, define $(1+f)_m\colon(\mathbb Z/m\mathbb Z)^3\rightarrow \mathbb Z/m\mathbb Z$ by $(1+f)_m(x_1,x_2,x_3)=1+x_1+x_2+x_3$. For the moment, we will define all SDS using the set of states $\mathbb Z/m\mathbb Z$ (instead of $\mathbb F_2$). Let $F_{m,n}$ and $G_{m,n}$ denote the SDS maps $[C_n,f_m,\text{id}]$ and $[C_n,(1+f)_m,\text{id}]$, respectively.

(Example `\ref{Example1}`, L91: for $n=4, m=2$, $F_{2,4}(1,0,1,1)=(0,1,1,0)$.)

## Settlement Summary

**TRUE (proved unconditionally).** For every integer $n \ge 3$ and every power of two $m = 2^k$ ($k \ge 1$, and trivially $k = 0$), both $F_{m,n}^{m(n-1)} = \mathrm{id}$ and $G_{m,n}^{m(n-1)} = \mathrm{id}$ on $(\mathbb{Z}/m\mathbb{Z})^n$. Since $F_{m,n}$ and $G_{m,n}$ are bijections on a finite set, every periodic orbit period $r$ divides $m(n-1)$. The proof is completely self-contained: (1) an explicit closed-form calculation over $\mathbb{F}_2$ proves $T_\delta^{2(n-1)} = \mathrm{id}$ for both $\delta = 0$ ($F_{2,n}$) and $\delta = 1$ ($G_{2,n}$), so the lifted $(n+1)\times(n+1)$ integer matrix $\widetilde{M}$ satisfies $\widetilde{M}^{2(n-1)} \equiv I_{n+1} \pmod 2$; (2) repeated squaring via $(I_{n+1} + 2^k B)^2 \equiv I_{n+1} \pmod{2^{k+1}}$ ($k \ge 1$) lifts this directly to $\widetilde{M}^{2^k(n-1)} \equiv I_{n+1} \pmod{2^k}$ for all $k \ge 1$.

## Gate 1 Novelty Receipt (2026-12-20, pre-`mkdir`)

- **Dedup:** `ls targets/` and `grep RESULTS.md` — `0` matches for `defant` / `1511.06966` / `flexible toggle` / `m(n-1)` (unrelated neighbors: `macauley-0808.1238-lucas-toggle-group`, `tosic-tr05-051-sym-sds-deg3-fp`).
- **`tools/arxiv_fetch.py abs 1511.06966 --no-cache` & `eprint 1511.06966 --no-cache`:** HTTP 200; latest version `v4` (`24 May 2018`, `v1` `22 Nov 2015`), published in *Discrete Mathematics* **341**(9):2367–2379 (Sept 2018, `doi:10.1016/j.disc.2018.05.018`). Conjecture `\ref{Conj3}` remains verbatim at L382–384 of `v4`.
- **`tools/novelty_grep.py`:** `8` unrelated lines across `4/191` files (Defant–Liu billiard `2612.04477`, Defant–Engen–Miller Lassalle).
- **`tools/isitsolved_watch.py query`:** `Flexible Toggles` = `0`; `sequential dynamical` = `0`; `Defant` = `5` unrelated entries.
- **OpenAlex (`doi:10.1016/j.disc.2018.05.018`):** `W2804169881`, `cited_by_count = 5`, `is_retracted = False` (`OA filter=cites:` / search `429`).
- **Semantic Scholar (`ARXIV:1511.06966` and `DOI:10.1016/j.disc.2018.05.018`):** `citationCount = 2` (same 2 papers on both queries):
  1. `1510.04930` (*Linear sequential dynamical systems, incidence algebras, and Möbius functions*, *LAA* 2018, `10.1016/j.laa.2018.05.007`, `CR cites=6`): `.src` fetched and inspected directly (`0` mention of `Conj3`, `m(n-1)`, or `Per_1`).
  2. `10.4230/OASIcs.AUTOMATA.2021.5` (*Dynamical Algebraic Combinatorics, Asynchronous Cellular Automata, and Toggling Independent Sets*, 2021): `CR 404`, `search_web` clean (no mention of `Conj3` / `m(n-1)`).
- **CrossRef (`10.1016/j.disc.2018.05.018`):** `is-referenced-by-count = 0`, issued `[2018, 9]`. **OpenCitations (`OC v2`):** `0`.
- **GitHub / Figshare / Hexagon / Zenodo / live arXiv API:** `GH issues = 0`, `GH repos = 0`, `FS = 0`, `HX = 6742` (unfiltered substring), `ZN = 0`, live arXiv API (`2` entries, only `1511.06966v4` matches).
- **`search_web`:** `4` targeted queries — zero hit of any proof or disproof of `\ref{Conj3}`.
- **Disclosed limitations:** `OA W2804169881 cit=5` vs `S2=2` (`3`-cit gap, `OA filter=cites: 429` — flag `W2804169881` for `watch/quota.txt`), `OASIcs.AUTOMATA.2021.5` full PDF not fetched, paywalled *Discrete Math.* 2018 VoR (`10.1016/j.disc.2018.05.018`) and *LAA* 2018 VoR (`10.1016/j.laa.2018.05.007`).
