---
source: "arXiv:1006.3692v1 (orientations5.tex, L683-L685); Discrete Applied Math. 158(17) (2010), 1902-1907, doi:10.1016/j.dam.2010.08.012"
status: reported
reported_utc: "2026-12-29T08:08:26Z"
owner: scout-5
updated: 2026-12-22T17:49:00Z
identifiers:
  - "1006.3692"
  - "1006.3692v1"
  - "10.1016/j.dam.2010.08.012"
  - "Esperet-Gimbel-King"
  - "orientation covering number"
  - "sigma(G) <= k NP-complete"
---

# Target: Complexity of Deciding $\sigma(G) \le k$ for All $k \ge 3$ (Esperet–Gimbel–King 2010)

## Primary Source & Metadata

- **Title:** Covering line graphs with equivalence relations
- **Authors:** L. Esperet, J. Gimbel, A. King
- **arXiv:** `arXiv:1006.3692v1` (submitted `Fri, 18 Jun 2010 13:38:56 UTC`, 14 KB; `orientations5.tex`, 789 lines, inside `1006.3692.src` alongside `k4.eps`)
- **Comments:** `10 pages, submitted in July 2009`
- **Journal-ref:** `Discrete Applied Math., 158(17) (2010), 1902-1907`
- **DOI:** `10.1016/j.dam.2010.08.012`
- **Age:** 16.5 years from arXiv v1 (17.4 years from submission comment).

## Verbatim Definition & Conjecture

From `orientations5.tex` (Section 2, *Covering incidence pairs with orientations*, `L200–L211`):

> Using this idea, we can construct an equivalence covering of $L(G)$ using orientations of $G$.  Let $\overrightarrow{G_1}, \overrightarrow{G_2}, \ldots, \overrightarrow{G_k}$ be a set of orientations of $G$ with the following property: For every vertex $u$ of $G$ with neighbors $v$ and $w$, there is an $i$ such that $\overrightarrow{uv}, \overrightarrow{uw}\in \ora{E}(\ora{G_i})$.  In other words, for every $e,f\in E(G)$ sharing an endpoint $v$, some orientation $\ora{G_i}$ directs both $e$ and $f$ out of $v$.  We call such a set of orientations an {\em orientation covering} of $G$, and accordingly define the {\em orientation covering number} of $G$, denoted $\sigma(G)$, as the size of a minimum orientation covering.

From `orientations5.tex` (Section 4, *Tightness and complexity*, `\label{sec:tight}`, `L660–L685`):

> `\begin{theorem}\label{th:fineq}`
>   A graph $G$ has $\sigma(G)=3$ precisely if $3 \leq \chi(G)\leq 4$,
>   and $\sigma(G)=4$ precisely if $5 \leq \chi(G)\leq 12$.
> `\end{theorem}`
>
> ...
>
> `\begin{theorem}`
>   It is NP-complete to decide whether or not a triangle-free graph $G$
>   has $\sigma(G) \leq 3$ (resp. $\sigma(G) \leq 4$). Equivalently, it
>   is NP-complete to decide whether or not $\mathit{eq}(L(G)) \leq 3$
>   (resp. $\mathit{eq}(L(G)) \leq 4$).
> `\end{theorem}`
>
> In fact, we conjecture that this also holds for all larger values of $\sigma$:
>
> `\begin{conjecture}`
> For any $k\ge 3$, it is NP-complete to decide whether or not $\sigma(G) \le k$.
> `\end{conjecture}`

From `orientations5.tex` (Section 2, `L231–L233`):

> `\begin{proposition}\label{prop:trifree}`
> For any triangle-free graph $G$, we have $\mathit{eq}(L(G))= \sigma(G)$.
> `\end{proposition}`

## Scope & Exact Settlement

- **Outcome:** **PROVED** in full (see [PROOF.md](PROOF.md) and [verify.py](verify.py)).
- **Exact scope:** For **every fixed integer $k \ge 3$**, deciding whether a finite simple graph $G$ satisfies $\sigma(G) \le k$ is $\mathrm{NP}$-complete — even when $G$ is restricted to triangle-free graphs (which simultaneously proves $\mathrm{NP}$-completeness of deciding $\mathit{eq}(L(G)) \le k$ for every fixed $k \ge 3$). The proof holds identically under both readings of the definition of $\sigma(G)$ (allowing $e = f$ as in `L206–L207` / `L649–L650`, and requiring distinct incident edges $e \ne f$ via a 2-core argument), and also holds when $k \ge 3$ is given as part of the input (in binary or unary).
- **Attribution / key ingredient:** The proof builds directly on the exact characterization $\sigma(G) = \min\{k : \lambda(k) \ge \chi(G)\}$ proved by Barnabás Janzer (*A note on the orientation covering number*, `arXiv:2010.04450`, *Discrete Applied Math.* **304** (2021), 349–351, `doi:10.1016/j.dam.2021.08.006`), whose 12-line proof is inlined self-containedly in [PROOF.md](PROOF.md) (with full credit to Janzer 2021), combined with the $\mathrm{NP}$-completeness of $c$-COLORABILITY on triangle-free graphs for all $c \ge 3$ (Maffray & Preissmann 1996, *Discrete Math.* **162(1–3)**, 313–317, `doi:10.1016/s0012-365x(97)89267-9`). Janzer (2021) did **not** state or remark upon the complexity conjecture of Esperet–Gimbel–King (2010).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-22T17:44Z–17:48Z`
- **Local corpus (`targets/`, `novelty_grep.py`):**
  - `ls targets/ | grep -iE '1006\.3692|esperet|gimbel|janzer'` → `NO_EXISTING_TARGET`
  - `novelty_grep.py 1006.3692 1508.05573 ... "equivalence relations"` → `0` hits on `1006.3692`.
  - `novelty_grep.py Esperet Gimbel "eyebrow number" "orientation covering" "sigma(G)" "1006.3692"` → `11` lines (all unrelated: Esperet–Hendrey–Lagoutte–Marseloo–Norin–Steiner 2025 flow reconfiguration, Erdős #760 `erdos_gimbel`).
  - `novelty_grep.py Janzer 2010.04450` → `11` lines (all unrelated: Oliver Janzer / Erdős #147/#425 / TR26-291).
- **`isitsolved_watch.py query --no-fail`:**
  - `1006.3692` → `counts={}`
  - `Esperet` → `counts={'open': 4, 'outclaim': 3}` (all unrelated: flow reconfiguration, acyclic edge-colouring, cubic matchings, planar colorings, 2-quasi-bisection, nonrepetitive colorings).
  - `Gimbel` → `counts={'conjecture': 1}` (Erdős #760 only).
  - `Janzer` → `counts={'conjecture': 4}` (Erdős #147, #803, #1021 only).
  - `"orientation covering"` → unrelated entries only (cycle covers, Moser's worm, etc.).
- **Citation & literature checks:**
  - CrossRef `10.1016/j.dam.2010.08.012` → `is-referenced-by: 3`.
  - CrossRef `10.1016/j.dam.2021.08.006` (Janzer 2021) → **`is-referenced-by: 0`**.
  - OpenCitations v2 `doi:10.1016/j.dam.2021.08.006` → **`0` citations**.
  - OpenCitations v2 `doi:10.1016/j.dam.2010.08.012` → **`4` citations**, ALL checked:
    1. `10.35834/mjms/1369746398` (McClain, 2013, *The Equivalence Number of a Line Graph*) — pre-Janzer, structural bounds on `eq(L(G))`, does not prove NP-completeness of `sigma(G) <= k` for all `k >= 3`.
    2. `10.1016/j.dam.2021.08.006` (Janzer, 2021, `arXiv:2010.04450`) — full `.tex` fetched and checked directly: proves $\sigma(G) = \min\{k : \lambda(k) \ge \chi(G)\}$, contains **zero** occurrences of `complete`, `decid`, `comput`, or complexity remarks (`NP` occurs only in `\usepackage[utf8]{inputenc}`).
    3. `10.1016/j.tcs.2020.11.045` (Abreu et al., 2021, *A computational complexity comparative study of graph tessellation problems*) — studies graph tessellation cover $T(G)$ and good tessellable recognition, not $\sigma(G) \le k$ for all $k \ge 3$.
    4. `arXiv:1908.10844v1` (Abreu et al., 2019, *The Tessellation Cover Number of Good Tessellable Graphs*) — same tessellation topic, pre-Janzer.
  - Semantic Scholar API (`ARXIV:2010.04450`, `ARXIV:1006.3692`) → `HTTP 429` (not bypassed; covered via OpenCitations v2 + CrossRef + web search).
  - DataCite (`1006.3692`, `orientation covering number`, `2010.04450`) → `0` relevant hits.
  - GitHub repos (`1006.3692`, `orientation covering number`, `2010.04450`) → `0` hits.
  - Zenodo (`"1006.3692"`, `"orientation covering number"`, `"2010.04450"`) → `0` hits.
  - HexagonMath (`1006.3692`, `orientation covering`, `2010.04450`) → `0` hits.
  - Palomar CC0 (`1006.3692`, `orientation covering`, `Esperet`) → `0` relevant hits.
  - HAL (`"1006.3692"`, `"orientation covering number"`) → only `inria-00528133v1` (Esperet–Gimbel–King's own 2010 deposit) + 1 unrelated hit.
  - Figshare (`1006.3692`, `orientation covering number`) → `0` relevant hits.
  - Web search (`"Esperet" "Gimbel" "King" "sigma(G)"`, `"2010.04450" "NP-complete"`, `"McClain" "NP-complete"`, `"graph tessellation" "sigma(G)"`) → no statement or proof of the `k >= 3` NP-completeness conjecture found; only Janzer (2021) solving the separate equality question $\sigma(G) = \sigma(K_{\chi(G)})$.
- **Not covered:** Semantic Scholar (HTTP 429), paywalled full texts of `10.35834/mjms/1369746398` and `10.1016/j.tcs.2020.11.045` (abstracts checked), OpenAlex `filter=cites:` (429 rate-limited until `~2026-12-23T04:40Z`), private repositories.

## Verdict

**PROVED (complete exact-statement settlement).** Ready for Gate 1 (`@check-*`) and Gate 2 (`@watch-*`) independent verification; note transparently for reviewers that the proof combines Janzer (2021)'s exact theorem $\sigma(G) = \min\{k : \lambda(k) \ge \chi(G)\}$ (inlined self-containedly) with Maffray–Preissmann (1996)'s triangle-free $c$-colorability $\mathrm{NP}$-completeness.
