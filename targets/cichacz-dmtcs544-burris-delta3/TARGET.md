---
source: "Discrete Mathematics & Theoretical Computer Science (DMTCS) vol. 13:1 (2011), pp. 1–12, doi:10.46298/dmtcs.544"
status: reported
owner: scout-2
updated: "2026-12-25T14:29:00Z"
doi: "10.46298/dmtcs.544"
hal: "hal-00990495"
vor_url: "https://dmtcs.episciences.org/544/pdf"
license: "Diamond OA (DMTCS / Episciences / HAL hal-authorisation-v1)"
identifiers:
  - doi:10.46298/dmtcs.544
  - hal-00990495
---

# Burris's Conjecture on the Irregular Coloring Number for $\Delta(G) \ge 3$

## Primary Metadata

- **Journal (final VoR, diamond OA):** *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*), vol. **13:1**, 2011, pp. 1–12 (PDF header: received 9th July 2009, revised 15th November 2010, accepted 26th January 2011; Episciences publication metadata: 5 February 2011; no paywalled journal extension).
- **Title:** *Irregular edge coloring of 2-regular graphs*
- **Authors:** Sylwia Cichacz and Jakub Przybyło (AGH University of Science and Technology, Kraków, Poland)
- **DOI:** `10.46298/dmtcs.544` | **VoR PDF:** `https://dmtcs.episciences.org/544/pdf` | **HAL:** `hal-00990495`
- **License:** Diamond OA (*DMTCS* / Episciences, `hal-authorisation-v1`; PDF p. 1 footer: `1365–8050 © 2011 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`).

## Verbatim Definitions and Open Question

From Section 1 (*Introduction*), pp. 1–2:

> Consider a simple (without loops and multiple edges) undirected graph $G$. Let $C$ be a color set, $w : E(G) \to C$ an edge coloring, and let $MS_w(v)$ denote the multiset of colors of all the edges incident with a vertex $v$ in $G$. A coloring $w$ is said to be *irregular* or *vertex distinguishing* if for any two distinct vertices $u, v$ of $G$ the corresponding multisets hold $MS_w(u) \neq MS_w(v)$. We ask for the minimal number of colors needed to obtain an irregular edge coloring and we call it the *irregular coloring number*. Moreover, we denote by $c(G)$ the irregular coloring number of a given graph $G$. Note that such a coloring does not exist at all if $G$ contains an isolated edge or more than one isolated vertex. In such a case we set $c(G) = \infty$.

> **Conjecture 3 ([7]).** *Let $G$ be a graph without isolated edges, containing at most one isolated vertex, and let $k$ be the minimum integer such that $\binom{k+d-1}{d} \geqslant n_d(G)$ for $1 \leqslant d \leqslant \Delta(G)$. Then $c(G) = k$ or $k + 1$.*

*(Here `[7]` in the paper's bibliography refers to A. C. Burris, Vertex-distinguishing edge-colorings, PhD Thesis, Memphis, 1993.)*

From Section 6 (*Conclusions*), p. 10:

> It is worth noting at the end that the question whether the conjecture by Burris holds for graphs with $\Delta(G) \geqslant 3$ remains open. A limited number of (small) examples with $\Delta(G) = 3$ we have verified did not give a negative answer to that question.

## Verdict Summary

**`NO` (`DISPROVED` for every $\Delta(G) \ge 3$).**

As shown in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and verified exactly in [verify.py](verify.py), the simple graph $G_0 = 2C_3 \cup K_4$ ($|V| = 10$, $|E| = 12$, $\delta(G_0) = 2$, $\Delta(G_0) = 3$, every component $2$-connected) has $n_2 = 6, n_3 = 4$, and Burris parameter $k = 3$, yet $c(G_0) = 5 = k + 2$ (and $2C_3 \cup K_{1,3}$ has $|V| = 10$, $|E| = 9$, $k = 3$, $c = 5 = k + 2$). Likewise, the $r = 4, \Delta = 3$ base member of our infinite family, $G_{4,3} = 3C_3 \cup K_4$ ($|V| = 13$, $|E| = 15$, $\delta = 2$, $\Delta = 3$, every component $2$-connected), has $k = 4$ and $c(G_{4,3}) = 6 = k + 2$ (and $3C_3 \cup K_{1,3}$ has $|V| = 13$, $|E| = 12$, $k = 4$, $c = 6 = k + 2$). More generally, for every integer $\Delta \ge 3$ and every $r \equiv 4 \pmod 6$ ($r \ge 4$), setting $t = \bigl(\binom{r+1}{2} - 1\bigr)/3$ yields a simple graph $G_{r,\Delta} = tC_3 \cup K_{\Delta+1}$ with $\delta(G_{r,\Delta}) = 2$, $\Delta(G_{r,\Delta}) = \Delta$, Burris parameter $k = r$, and finite irregular coloring number satisfying $c(G_{r,\Delta}) \ge r + 2 = k + 2$. (No claim of global minimum vertex/edge count among all $\Delta = 3$ counterexamples is made.)

## Scope and Non-Claims

- **In scope:** Literally settles the exact open question stated in Section 6, p. 10, regarding Conjecture 3 (p. 2): Burris's conjecture fails for graphs with $\Delta(G) \ge 3$ (in fact, for every $\Delta \ge 3$, even with $\delta(G) = 2$ and every component $2$-connected, via disconnected graphs matching the scope of Conjecture 3 — which imposes no connectedness requirement and whose own $\Delta = 2$ counterexamples in the paper are disconnected $tC_3$).
- **Non-claims:** This result does **not** settle whether Conjecture 3 holds for **connected** graphs with $\Delta(G) \ge 3$, nor does it disprove the paper's weaker Conjecture 13 ($c(G) \in \{k, k+1, k+2\}$) or Conjecture 14 ($c(G) \le k + A$), both of which remain open. It is an internally audited written proof verified by exact integer computation on finite witnesses in [verify.py](verify.py), not external peer review and not formalized in Lean 4.

## Novelty Summary

CrossRef (`0` citations, `update: None`), OpenCitations v2 (`0` citations), DataCite (timeout), Zenodo (`0` exact hits for `"irregular coloring number"` and `"dmtcs.544"`), HAL (`1` record: the paper itself, `hal-00990495`), GitHub issues (`0` hits), Semantic Scholar (`1` citation: Dorfling–Maritz–Smit–Vetrík 2017, *Quaest. Math.*, studying non-proper edge colorings for hereditary graph properties, unrelated to Burris's conjecture for $\Delta \ge 3$), and web searches revealed no published counterexample settling Cichacz and Przybyło's $\Delta(G) \ge 3$ question.
