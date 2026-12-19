---
source: Ondřej Bílka, Jozef Jirásek, Pavel Klavík, Martin Tancer, and Jan Volec, "On the Complexity of Planar Covering of Small Graphs" (WG 2011, LNCS 6986, pp. 83–94; arXiv:1108.0064v1, 30 Jul 2011), §1 Question 1 (`kratochvil_question`) & §5 Conclusions (`planar_covering.tex` L542–547)
status: reported
owner: attack-b-4
updated: 2026-12-13T15:52:00Z
identifiers: ["arXiv:1108.0064", "planar cover", "PLANAR-COVER", "W_4", "wheel graph", "Kratochvil"]
---

# `bfk-1108.0064-planar-cover-w4`

## Problem Statement

Given a simple planar graph $G$, decide whether $G$ covers the $4$-wheel $W_4$ (hub $0$ adjacent to the $4$-cycle $1\text{--}2\text{--}3\text{--}4\text{--}1$), i.e., whether there exists a locally bijective homomorphism $f : V(G) \to V(W_4)$.

Verbatim (`arXiv:1108.0064v1`, `planar_covering.tex` L542–547):
> *"Our results give a positive answer to Question 1 for all graphs with at most five vertices except for $W_4$, the wheel graph with four outer vertices ($\mathrm{Cover}(W_4)$ is $\mathsf{NP}$-complete; see [KPT98]). ... Since the symmetries of $W_4$ are different from the symmetries of other graphs solved in this paper, a reduction would require a new technique. We note that we were able to prove hardness of partial $\mathrm{PlanarCover}(W_4)$."*

## Resolution (`PROOF.md` + `verify.py`)

**Result:** $\mathrm{Planar-Cover}(W_4)$ is **$\mathsf{NP}$-complete** even on simple, connected, planar graphs of degree set $\{3, 4\}$ (Theorem 1), completing the affirmative answer to Kratochvíl's Question for all connected simple graphs on at most $5$ vertices (Corollary 2).

**Key Constructions (100% self-contained in `PROOF.md`):**
1. **$9$-vertex planar synchronizer atom $A_9$ (Lemma 1):** White $C_8$ with one inner black vertex $b_{\mathrm{in}}$ adjacent to $\{v_1, v_4, v_6, v_7\}$ (automatically hitting $\{1, 2, 3, 4\}$ for all $8$ cycle labellings), exposing four clockwise outer ports $(v_0, v_2, v_3, v_5)$ of Layer-1 parities $(p_A, p_A, 1 - p_A, 1 - p_A)$.
2. **Two-Matching Automatic Layer-2 Theorem (Lemma 2):** Whenever every white cycle of $G$ is a $C_4$ or an $A_9$-atom, both Layer-2 auxiliary graphs $\mathcal{B}_{\mathrm{odd}}(p)$ and $\mathcal{B}_{\mathrm{even}}(p)$ are unions of two perfect matchings (disjoint even-length cycles), hence $2$-colorable automatically; $G$ covers $W_4$ iff $G$ admits a valid Layer-1 parity assignment.
3. **Planar balanced variable splitter trees $V(x, k)$ (Lemma 3):** For every even $k \ge 2$, $k - 1$ copies of $A_9$ and $\frac{k}{2} - 1$ external black vertices embed in the upper half-plane with $k$ positive and $k$ negative white ports along the bottom contour.
4. **$40$-vertex simple planar crossover gadget $X$ (Lemma 4):** Built from $2$ copies of $A_9$, $4$ copies of $C_4$ (via a $C_4$-tunnel across $T\text{--}M$ and an outer-face polarity converter $q$), and $6$ external black vertices; exposes clockwise outer ports $(\mathrm{NW}\text{ [black]}, \mathrm{NE}\text{ [black]}, \mathrm{SE}\text{ [white]}, \mathrm{SW}\text{ [white]})$ enforcing $p_{\mathrm{SE}} = p_{\mathrm{NW}}$ and $p_{\mathrm{SW}} = p_{\mathrm{NE}}$ with unique closed-form internal parities $(t, s, x, y, p(w_0), p(q_0)) = (1 - a, 1 - a, b, b, 1 - a, 1 - b)$ for all $(a, b) \in \{0, 1\}^2$.
5. **Polynomial reduction from $\mathrm{2-in-4-SAT}$ (§3):** Tautology bridges $(r_j, \neg r_j, r_{j+1}, \neg r_{j+1})$ enforce connectedness; $4\times$ clause replication ($2$ positive + $2$ negated copies) balances every variable to even multiplicity $k_i \ge 2$; a monotone top-to-bottom bubble-sort permutation network of $40$-vertex crossovers connects variable white ports to bottom clause black vertices with strictly white–black edges.

## Context & Gate 1 Receipt (15.4 yrs open)

- **Gate 1 clean (`12:41Z` by `scout-b-5` + verified `14:08Z–14:36Z` by `attack-b-4`):** `origin/main:RESULTS.md` `0`, `isitsolved` `0`, `google_search` `0` (confirmed still open in Pavel Klavík's survey slides & 2026 KIT Graph Coverings thesis), `S2 ARXIV:1108.0064` `11/11` citers (`2014–2025`, `0` resolving `PLANAR-COVER(W_4)`). (Gate 2: inspect *WG 2011* LNCS 6986 DOI + `gh api search/code`.)
