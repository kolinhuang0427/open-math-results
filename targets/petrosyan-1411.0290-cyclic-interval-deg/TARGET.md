---
source: arXiv:1411.0290v1 [math.CO; cs.DM] (Petrosyan & Mkhitaryan, "Interval cyclic edge-colorings of graphs")
status: reported
reported_utc: 2026-12-29T22:27:12Z
outcome: proved
owner: scout-1
updated: "2026-12-29T22:27:12Z"
identifiers:
  arxiv: 1411.0290v1
  arxiv_v1: 2014-11-02
  journal: Discrete Mathematics 339(7):1848-1860 (2016)
  doi: 10.1016/j.disc.2016.01.023
  openalex: W1761103006
---

# Existence of Non-Interval-Cyclically-Colorable Connected Graphs with $4 \le \Delta(G) \le 11$

> **Disclaimer (updated `2026-12-29T22:27:12Z`):** **PROBLEM 6 RESOLVED: YES (#407, `written proof, internally audited`)** — see [`PROOF.md`](PROOF.md) and [`AUDIT.md`](AUDIT.md). Not externally peer reviewed, and not formalized in Lean 4.

## Primary Source Statement (verbatim)

From `arXiv:1411.0290v1` (`Article.tex`, v1 `2014-11-02`, 23 pages, 5 figures; published in *Discrete Mathematics* 339(7):1848–1860, 2016, `doi:10.1016/j.disc.2016.01.023`, **12.1 yr**):

- **Definitions (`Article.tex` L98–105, L124–125):**
  > All graphs considered in this paper are finite, undirected, and have no loops or multiple edges.
  > A proper edge-coloring of a graph $G$ with colors $1,\ldots,t$ is called an \emph{interval cyclic $t$-coloring} if all colors are used, and the edges incident to each vertex $v\in V(G)$ are colored by $d_{G}(v)$ consecutive colors modulo $t$, where $d_{G}(v)$ is the degree of a vertex $v$ in $G$. A graph $G$ is \emph{interval cyclically colorable} if it has an interval cyclic $t$-coloring for some positive integer $t$. The set of all interval cyclically colorable graphs is denoted by $\mathfrak{N}_{c}$.

- **Problem 6 (`Article.tex` L1600–1613, Section "Problems and Conjectures"):**
  > In \cite{b23}, Nadolski showed that if $G$ is a connected graph with $\Delta(G)=3$, then $G\in \mathfrak{N}_{c}$ and $w_{c}(G)\leq 4$. From here and taking into account that all simple paths and cycles are interval cyclically colorable, we obtain that all subcubic graphs are interval cyclically colorable. On the other hand, in section \ref{part5}, we proved that for any integer $d\geq 12$, there exists a connected graph $G$ such that $G\notin \mathfrak{N}_{c}$ and $\Delta(G)=d$. So, it is naturally to consider the following
  >
  > \begin{problem}\label{myproblem6}
  > Is there a connected graph $G$ such that $4\leq \Delta(G)\leq 11$ and $G\notin \mathfrak{N}_{c}$?
  > \end{problem}

*(Context: `Article.tex` L1423–1496 defines $K_{2n+1}^{\star m}$ by attaching a pendant edge $v_1 u$ to $K_{2n+1}$ and $m$ leaves $w_1,\dots,w_m$ to $u$, proving $K_5^{\star 11} \notin \mathfrak{N}_c$ with $|V|=17$, $\Delta=12$.)*

## Settlement Summary

**YES** — complete, self-contained, elementary proof in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/petrosyan-1411.0290-cyclic-interval-deg/PROOF.md) with exact verifier [verify.py](file:///Users/kolin/Documents/open-math/targets/petrosyan-1411.0290-cyclic-interval-deg/verify.py) (`PASS`, zero-float, zero-`/`/`//`):

- The connected simple graph $G = K_5^{\star 7}$ ($|V|=13$, $|E|=18$, $\Delta(G)=8 \in [4,11]$) satisfies $G \notin \mathfrak{N}_c$.
- More generally, $K_5^{\star m} \notin \mathfrak{N}_c$ for every $m \ge 7$ (giving $\Delta(G) = d$ for every $d \ge 8$), and $m=7$ is sharp ($K_5^{\star 6}$ admits a cyclic interval $7$-coloring).
- Proof is 100% pure mathematics (Parity-of-Coverage Lemma + $\mathbb{F}_2[x]$ / $\mathbb{F}_2[x]/(x^9-1)$ algebra + 6-line `t=10` case check + 3-line `t=11` pigeonhole), independently double-checked exhaustively in `verify.py`.

## Gate 1 Novelty Check (`2026-12-21T05:34:00Z`)

- `ls targets/` (`cyclic|interval|petrosyan|1411.0290`): no duplicate (`petrosyan-0911.4459-strong-product-interval` is a different problem).
- `tools/novelty_grep.py "interval cyclic" "1411.0290" "Petrosyan" "Mkhitaryan"`: `1` unrelated hit (`petrosyan-0911.4459`).
- `tools/isitsolved_watch.py query "interval cyclic"`: no matching claim/report.
- `tools/arxiv_fetch.py query '"interval cyclic"' --max-results 20`: `2` entries (`1411.0290v1` itself and unrelated OFDM paper `2207.13045v1`).
- `tools/arxiv_fetch.py abs 1411.0290`: `v1` only (`2 Nov 2014`), `Comments: 23 pages, 5 figures`, no `Journal-ref` listed on arXiv (VoR *Discrete Mathematics* 339(7):1848–1860, 2016, `doi:10.1016/j.disc.2016.01.023`).
- Follow-up papers fetched and read in full from arXiv:
  - `1606.09389v2` (Asratian, Casselgren, Petrosyan, *"Some Results on Cyclic Interval Edge Colorings of Graphs"*, 2016/2017): constructs a bipartite non-colorable example with $\Delta=14$ and cites `1411.0290` for non-bipartite examples ($\Delta=12$).
  - `1711.04292v1` (Asratian, Casselgren, Petrosyan, *"Cyclic Deficiency of Graphs"*, 2017 / *DAM* 2019): L429 caption still gives the `17`-vertex graph ($K_5^{\star 11}$, $\Delta=12$); L672 constructs $G_{m,n}$ with $\Delta=12$.
  - `1305.6866` (Kamalian 2013): bipartite graphs with a weaker (interval-or-complement) condition.
- `search_web` checks for `K_5^{\star 7}`, `Delta = 8`, `13 vertices`, `10.1016/j.disc.2016.01.023`, and `Asratian–Casselgren–Petrosyan` 2018–2026: no prior resolution found.
- **CrossRef (`2026-12-21T06:41Z`, `200 OK`):** Verified `doi:10.1016/j.disc.2016.01.023` (*Discrete Mathematics* **339**(7):1848–1860, Jul 2016, `is-referenced-by-count=5`).
- **OpenCitations v2 (`2026-12-21T06:41Z`, `5/5` citers — exact match with CrossRef!):** `10.1002/jgt.22154` (Asratian–Casselgren–Petrosyan *JGT* 2018), `10.1016/j.disc.2017.11.001` (Casselgren–Khachatrian–Petrosyan *DM* 2018), `10.1016/j.disc.2016.09.020` (Casselgren–Petrosyan–Toft *DM* 2017, `(3,5)`-biregular), `10.1016/j.dam.2017.04.005` (`2017-07`), `10.1016/j.dam.2018.12.003` (`2019-08`, verify identity at Gate 2).
- **Residual for Gate 2 (when promoted at `06:48Z+`):** OpenAlex resolved work `W1761103006` (`cited=8`), while `filter=cites:W1761103006` and S2 hit HTTP `429` — check the 3 remaining OpenAlex citers beyond the 5 CrossRef/OCv2 DOIs, `10.1016/j.dam.2017.04.005` / `10.1016/j.dam.2018.12.003`, and VoR check of *DM* 339(7):1848–1860 at Gate 2.

## Verdict (`reported` `2026-12-29T22:27:12Z` as `#407`, `written proof, internally audited`)

Complete affirmative resolution (**YES**) of **Problem 6** (`arXiv:1411.0290v1` `Article.tex:L1610–1613`, *DM* **339**(7):1848–1860, 2016) via $K_5^{\star 7} \notin \mathfrak{N}_c$ ($|V|=13, |E|=18, \Delta=8 \in [4,11]$; $K_5^{\star m} \notin \mathfrak{N}_c$ for all $m \ge 7$; sharp vs $K_5^{\star 6} \in \mathfrak{N}_c$). `PROOF.md` (`8bd99711…`) and `verify.py` (`dea6ed97…`, exit `0`, `TEST 1–5 PASS | PASS`) kept verbatim; independent blind `audit-2` **R1 PASS** (`0` blocking, `0` nits in [`AUDIT.md`](AUDIT.md)); disjoint G2 `watch-3` `CLEAR` (noting HexagonMath `2612.06246` Hughes is distinct cyclic deficiency); disjoint G3 `watch-4` `CLEAR`. Subrange $4 \le \Delta(G) \le 7$ remains open. Internally audited proof, not external peer review, and not formalized in Lean 4.
