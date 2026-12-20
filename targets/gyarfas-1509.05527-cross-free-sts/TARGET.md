---
source: "arXiv:1509.05527v1 (math.CO, 2015-09-18) / Journal of Combinatorial Designs 23(8):321-327 (2015; online 2014) (doi:10.1002/jcd.21395)"
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  arxiv: "1509.05527"
  doi: "10.1002/jcd.21395"
  journal: "Journal of Combinatorial Designs 23(8):321-327 (2015; online 2014)"
  openalex: "W2951666996"
  age_years: 12.1
---

# Target: Conjectures 2 & 5 — Cross-Free Sets and 3-Colored Monochromatic Components in Steiner Triple Systems

## Exact Primary Statement

Source: András Gyárfás, *"Large Cross-free sets in Steiner triple systems"*, *Journal of Combinatorial Designs* **23**(8):321–327 (2015; online 2014), `doi:10.1002/jcd.21395`; `arXiv:1509.05527v1` (2015-09-18, sole version), Section 1 (*Introduction*), `1509.05527.src` (`steinervegso.tex`, shared `[theorem]` counter).

Verbatim statements from `1509.05527.src`:

> **Conjecture 2** (`\label{conj1}`). For every positive integer $k$, $f(6k+1)=4k+2$, $f(6k+3)=4k+3$.

> **Conjecture 5** (`\label{conj2}`). $G(6k+3)=2k$, $G(6k+1)=2k-1$.

*(Note: Conjecture 5 ranges over all positive integers $k \ge 1$; note for $k = 0$, $n = 3$ has $G(3) = 0$ and $n = 1$ is degenerate. Our proof settles both conjectures for all integers $k \ge 1$.)*

### Definitions (from Section 1)

- A *Steiner triple system* $\mathrm{STS}(n) = (V, \mathcal{B})$ is a $3$-uniform hypergraph on $|V| = n$ vertices ($n \equiv 1, 3 \pmod 6$) in which every pair of distinct vertices lies in a unique block $B \in \mathcal{B}$ (so $|\mathcal{B}| = \frac{1}{3}\binom{n}{2} = \frac{n(n-1)}{6}$).
- Two vertices $v, w$ are connected in a subhypergraph $H$ if there is a hyperwalk $v = v_1, e_1, v_2, \ldots, e_{t-1}, v_t = w$ with $v_j, v_{j+1} \in e_j \in E(H)$. $f(n)$ is the largest $m$ such that in every $3$-coloring of the blocks of any $\mathrm{STS}(n)$ there is a monochromatic connected component on at least $m$ vertices.
- Three pairwise disjoint $m$-element sets $X_0, X_1, X_2 \subset V$ form a *cross-free set of size $m$* in $(V, \mathcal{B})$ if no block $B \in \mathcal{B}$ intersects each $X_i$ in exactly one point. $G(n)$ is the size of the largest cross-free set present in some $\mathrm{STS}(n)$.
- Prior results proved in `1509.05527`:
  - **Theorem 1** (`\label{main}`): $f(6k+3) \ge 4k+3$ and $f(6k+1) \ge 4k+2$ for all $k \ge 1$.
  - **Lemma 3** (`\label{gn}`): $f(n) \le n - G(n)$.
  - **Theorem 4** (`\label{const}`): $G(18t+3) = 6t$ for all $t \ge 1$.
  - Upper bounds: $G(6k+3) \le 2k$ and $G(6k+1) \le 2k-1$ (simple block count, restated self-containedly in `PROOF.md`).

## Verdict

**PROVED (`TRUE`) unconditionally for every positive integer $k \ge 1$** — settling both Conjecture 2 and Conjecture 5 completely (using Theorem 1 of `1509.05527` for the lower bounds on $f(n)$, and giving self-contained proofs of Lemma 3, the upper bounds on $G(n)$, and explicit constructions across all 6 residue classes of $n \pmod{18}$: `18t+3`, `18t+7`, `18t+9`, `18t+13`, `18t+15`, `18t+19`, including $G(18t+3)=6t$). Verified block-by-block with zero external dependencies by `verify.py`.

## Gate 1 Novelty Receipt (`2026-12-20`)

- **Repository dedup:** `ls targets/` (no match for `gyarfas`/`1509.05527`/`cross-free`/`sts`/`steiner`); `grep RESULTS.md` (`0` matches).
- **arXiv live:** `tools/arxiv_fetch.py abs 1509.05527 --no-cache` (`v1` sole, `doi:10.1002/jcd.21395`, *JCD* 2014). Live `query '"cross-free" AND "Steiner"' --no-cache` returned `4` results (only `1509.05527v1` relevant).
- **OpenAlex live:** `W2951666996` (`doi:10.1002/jcd.21395`, 2014) — `cited_by_count: 3`; `filter=cites:W2951666996` returned `3/3`:
  1. `10.37236/9914` (DeBiasio–Kamel–McCourt–Sheats 2021, *Generalizations and Strengthenings of Ryser's Conjecture*): background survey mention only (`search_web` checked).
  2. `10.1002/jcd.21707` (DeBiasio–Tait 2020, *Large monochromatic components in 3-edge-colored Steiner triple systems*): proves $(1-o(1))n$ for *almost all* STSs, does NOT construct sharp cross-free sets for all $n$ (`search_web` checked).
  3. `10.1017/s096354832400004x` (Bal–DeBiasio 2024, *Large monochromatic components in expansive hypergraphs*): general expansive hypergraphs / random STSs (`search_web` checked).
- **GitHub (`#1194` mandatory):**
  - `api.github.com/search/issues?q="1509.05527"`: `200`, `0`.
  - `api.github.com/search/issues?q="10.1002/jcd.21395"`: `200`, `0`.
  - `api.github.com/search/issues?q="cross-free"+"Steiner+triple"`: `200`, `6` (spot-checked top 3 unrelated; Gate 2 will inspect all 6).
  - `api.github.com/search/repositories?q="1509.05527"`: `200`, `0`; `q="cross-free"+"Steiner"`: `200`, `0`.
- **HexagonMath / Figshare / Zenodo:** HexagonMath `0`; Figshare `0`; Zenodo `52` hits for `"cross-free" "Steiner triple"` (disclosed for Gate 2 `AND` check).
- **Local watches:** `novelty_grep.py` (`4` lines across `2/164` files, only sail problem); `isitsolved_watch.py` (`6` hits, all unrelated to cross-free sets).
