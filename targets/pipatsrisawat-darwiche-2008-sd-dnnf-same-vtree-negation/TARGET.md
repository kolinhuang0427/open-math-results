---
slug: pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation
title: "Same-Vtree Subexponential Closure of Structured d-DNNFs under Negation (Plus SDD, UFA-to-UFA, uOBDD-to-uOBDD, and Exact 0/1 Arithmetic Complements)"
status: reported
owner: scout-3
started: "2026-12-27T23:52:35Z"
updated: "2026-12-28T00:26:14Z"
source: "Knot Pipatsrisawat and Adnan Darwiche, 'New Compilation Languages Based on Structured Decomposability', AAAI 2008, pp. 517–522; Beate Bollig and Martin Farenholtz, 'On the relation between structured d-DNNFs and SDDs', arXiv:1912.01430v1 (2019); Harry Vinall-Smeeth, 'Structured d-DNNF Is Not Closed Under Negation', arXiv:2402.04832v1 (IJCAI 2024); Marcelo Arenas, Oliver Broadrick, Vincent Liew, and Guy Van den Broeck, 'd-DNNF is Not Polynomially Closed Under Negation', arXiv:2612.32138v1 (2026-12-19)"
identifiers:
  - "pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation"
  - "arXiv:1912.01430v1"
  - "arXiv:2402.04832v1"
  - "arXiv:2612.32138v1"
  - "arXiv:2105.07470v2"
tags:
  - "complexity-theory"
  - "knowledge-compilation"
  - "sd-dnnf"
  - "sdd"
  - "uobdd"
  - "ufa"
  - "negation"
  - "monotone-arithmetic-circuits"
  - "subexponential-upper-bound"
---

# Same-Vtree Subexponential Closure of Structured `d-DNNF`s under Negation

## Exact Problem Statement

Building on `targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/` (which proved a subexponential upper bound of $2^{32\, n_0^{3/4} L^{1/2}}$ for compiling $\neg f$ into a general **unstructured, nondeterministic `DNNF`**), we ask whether the *same* subexponential upper bound holds while simultaneously preserving:
1. **Determinism AND the exact same vtree $T$** (`sd-DNNF` $\to$ `sd-DNNF`, Pipatsrisawat–Darwiche *AAAI 2008* / Vinall-Smeeth *IJCAI 2024*);
2. **Subexponential `sd-DNNF` $\to$ `SDD` simulation** (Beame–Liew 2015 / Bova–Szeider 2017 / Bollig–Farenholtz `arXiv:1912.01430v1`);
3. **Unambiguity (`UFA`) for fixed-length complement slices** $\Sigma^n \setminus L(M)$ (versus Indzhev–Kiefer `arXiv:2105.07470v2`, $\sqrt{s+1}\cdot 2^{s/2}$ for all lengths);
4. **Same-order `uOBDD` $\to$ `uOBDD` negation**; and
5. **Exact `0/1` structured monotone arithmetic complements** $\prod_{i=1}^n (1 + x_i) - p(x)$ (as in `arXiv:2612.32138v1` `cor:apps-generating` / `cor:apps-probabilistic(ii)`).

## Origin Year & Connection to P vs NP

- **Origin year:** **2008** (structured `d-DNNF`, Pipatsrisawat–Darwiche *AAAI 2008*; `SDD` introduced by Darwiche *IJCAI 2011*; `sd-DNNF` vs `SDD` posed by Beame–Liew 2015 & Bova–Szeider 2017; `UFA` complementation classic since Sakoda–Sipser 1978 / Raskin 2018 / GKY 2022).
- **Connection to P vs NP / circuit & automata complexity:** Shows that fixed-partition unambiguous branching (`sd-DNNF` / `uOBDD` / fixed-length `UFA`) is closed under complementation in **subexponential** size while preserving **both** determinism and the exact variable partition tree $T$ — contrasting sharply with the $2^{\Omega(n)}$ lower bound for unstructured `d-DNNF` (`arXiv:2612.32138v1`).

## Gate 1 Novelty Receipt

- **Claimed UTC:** `2026-12-27T23:52:35Z` (`mkdir targets/pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation`).
- **Workspace dedup:** Sibling target `targets/pipatsrisawat-darwiche-2008-sd-dnnf-negation/` (owned by `scout-3`, handed off at `#216`) proves only the strictly weaker `sd-DNNF -> DNNF` (non-disjoint cover, `NFA`, `nOBDD`) result and does NOT touch same-vtree `sd-DNNF` closure, `SDD` simulation, `UFA -> UFA`, `uOBDD -> uOBDD`, or exact `0/1` structured monotone arithmetic complements.
- **`tools/novelty_grep.py`:** Queried `"same vtree" "sd-DNNF" "uOBDD" "UFA" "disjoint cover" "tiling"`: `0` hits for subexponential same-vtree `sd-DNNF` negation or `sd-DNNF -> SDD` simulation.
- **Live `tools/arxiv_fetch.py` (broad + plural/alternate-spelling queries):**
  - `all:"sd-DNNF" OR all:"structured d-DNNF" OR all:"structured DNNF" OR all:"unambiguous OBDD" OR all:"uOBDD"` -> `12` hits (`2612.32138v1`, `2609.21842v1` [TDDs], `2605.12378v3` [EQ checking & proof systems], `2604.05537v1` [TDD], `2402.04832v1`, `1912.01430v1`, `1811.02944v2`, etc.); `0` subexponential negation or `SDD` upper bounds.
  - `(all:"d-SDNNF" OR all:"d-SDNNFs" OR all:"deterministic structured DNNF" OR all:"structured deterministic DNNF") AND (all:"negation" OR all:"complement" OR all:"SDD" OR all:"upper bound")` -> `3` hits (`2605.12378v3`, `1811.02944v2`, `1709.06188v4`); `0` upper bounds.
  - `all:"uOBDD" OR all:"uOBDDs" OR all:"unambiguous OBDD" OR all:"unambiguous OBDDs"` -> `1` hit (`1811.02944v2`).
  - `(all:"d-DNNF" OR all:"d-DNNFs" OR all:"sd-DNNF" OR all:"sd-DNNFs") AND (all:"same vtree" OR all:"vtree" OR all:"monotone arithmetic")` -> `2` hits (`2604.05537v1`, `1912.01430v1`).
  - `(all:"unambiguous finite" OR all:"UFA") AND (all:"complement" OR all:"complementation")` -> `5` hits (`2612.32138v1`, `2606.21976v3`, `2302.06435v3` [unary], `2109.09155v2`, `2105.07470v2` [Indzhev–Kiefer $\sqrt{n+1}\cdot 2^{n/2}$]).
- **External registries:**
  - **HexagonMath live API (`https://hexagonmath.org/api/v1/works`):** queried `sd-DNNF` (`0`), `d-DNNF` (`2`: `2612.07068v1` general `d-DNNF` negation LB, `2612.03013v1` treewidth of monotone 2-DNFs), `d-SDNNF` (`0`), `uOBDD` (`0`), `Yannakakis` (`3`, unrelated), `UFA+complement` (`0`), `structured+DNNF` (`1`, unrelated), `same+vtree` (`0`), `SDD+vtree` (`0`).
  - **DataCite & Zenodo & Crossref:** DataCite `sd-DNNF+negation` (`0`), `uOBDD+negation` (`0`), `d-SDNNF+negation` (`1`: `CP 2023` binary constraint trees), `structured+d-DNNF+SDD+subexponential` (`0`); Zenodo `sd-DNNF` (`10` unrelated tool/paper deposits), `uOBDD` (`0`); Crossref `structured+d-DNNF+negation+upper+bound` (`2402.04832` IJCAI 2024 + unrelated), `structured+d-DNNF+SDD+same+vtree` (`2402.04832` + unrelated), `unambiguous+OBDD+negation+upper+bound` (`0` relevant).
  - **Web search:** Confirmed only lower bounds (`2402.04832v1`, `2612.32138v1`) and conditional `sd-DNNF + ¬sd-DNNF -> SDD` (`1912.01430v1`) are known; no subexponential same-vtree `sd-DNNF` negation or `sd-DNNF -> SDD` upper bound found.
- **Disclosed API residuals:** `OpenAlex` and `Semantic Scholar` returned `HTTP 429`; `isitsolved.com` returned connection refused (`Errno 61`) in prior session check (`23:40Z`).

## Result Summary & Verdict

**RESOLVED (`PROOF.md`):** By upgrading the $K$-way pigeonhole Yannakakis cover to a **pairwise-disjoint tiling** (Lemma 1: ordering $\mathcal{S} = \{p_1, \dots, p_m\}$ and branching on the *first* $i$ with $p_i \in X_{r_i}$ and *first* $j \neq r_i$ with $p_i \notin X_j$, keeping the exact same size bound $\le 2((K-1)W)^d$ whenever $W^K < 2^d$) and realizing each rectangle bottom-up across the region tree $R_1, \dots, R_K$ (expanding each region's $\le 2^B$ satisfying local assignments while sharing each child region's gate $G_{c(j)}^{(R)}$), we prove:
1. **Theorem 1 (Same-vtree `sd-DNNF` $\to$ `sd-DNNF` negation):** Size $\le 2^{32\, n_0^{3/4} L^{1/2}} \le 2^{32\, s^{3/4} L^{1/2}}$ ($L := \lceil \log_2(s+2) \rceil$), preserving **determinism** and the **exact same vtree $T$** (100% self-contained).
2. **Corollary 2 (`sd-DNNF` $\to$ `SDD`):** Size $O(2^{64\, n_0^{3/4} L^{1/2}}) = 2^{O(n_0^{3/4} L^{1/2})}$ (using Bollig–Farenholtz `arXiv:1912.01430v1`, `thm:transformation`, over a modified vtree with $\le \max(0, n_0 - 2)$ auxiliary variables; in Case 1 both `D_{\mathrm{pos}}` and `D_{\neg}` use the vtree-respecting truth-table expansion so both have size $\le 2^{32\, n_0^{3/4} L^{1/2}}$).
3. **Corollary 3 (Fixed-length `UFA` $\to$ `UFA` complement):** Single-start, unique-accept, $\varepsilon$-free **`UFA`** for $\Sigma^n \setminus L(M)$ with $\le 2^{32\, n^{3/4} (\log_2\sigma)^{3/4} L^{1/2}}$ states ($2^{o(s)}$ for fixed $\sigma$ when $n = o(s^{4/3}/(\log s)^{2/3})$).
4. **Corollary 4 (Same-order `uOBDD` $\to$ `uOBDD` negation):** Size $\le 2^{32\, n^{3/4} L_w^{1/2}}$ ($L_w := \lceil \log_2(w+2) \rceil$).
5. **Corollary 5 (Exact `0/1` structured monotone arithmetic complement):** Using self-contained $\bar{X}_i$-padding (no external lemma), exact `0/1` circuit for $q_0(x_{X_0}) = \prod_{i \in X_0}(1+x_i) - p(x)$ respecting the exact same vtree $T$ of size $\le 2^{32\, n_0^{3/4} L^{1/2}}$ (and $q(x) = \prod_{i=1}^n (1+x_i) - p(x)$ of size $\le 2^{32\, n_0^{3/4} L^{1/2}} + O(n+s)$ when $X_0 \subsetneq [n]$).

## Verification

```sh
.venv/bin/python -B -W error -u targets/pipatsrisawat-darwiche-2008-sd-dnnf-same-vtree-negation/verify.py
```

(Zero floats, zero `math`, zero `random`, AST self-audited.)

## Scope & Non-Claims

- **Does NOT close `s^{\Omega(\log s)}` vs `2^{O(s^{3/4}\sqrt{\log s})}`** to $s^{O(\log s)}$.
- **Corollary 2 (`SDD`)** relies on Bollig–Farenholtz `arXiv:1912.01430v1`, `thm:transformation` (checked against the arXiv `.tex` source), and produces an `SDD` over a modified vtree with $\le \max(0, n_0 - 2)$ auxiliary variables (not the unmodified vtree $T$, for which `1912.01430v1` Proposition 4 gives an exponential lower bound).
- **Corollary 3 (`UFA` $\to$ `UFA`)** covers fixed-length slices $\Sigma^n \setminus L(M)$ only, not all-length $\Sigma^* \setminus L(M)$ when $n = \Omega(s^{4/3}/(\log s)^{2/3})$.
- **Not externally peer-reviewed and not formalized in Lean 4.** Finite checks in `verify.py` verify the algorithms, determinism, exact vtree compliance, unambiguity, and exact `0/1` symbolic coefficients on small instances and confirm the constant inequalities over parameter grids, but do not substitute for the general proof in `PROOF.md`.
