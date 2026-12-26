---
title: "Exact Theta_2^p-completeness of deciding whether tau_c(G)/tau(G) = 1"
source: "Eglantine Camby, Jean Cardinal, Samuel Fiorini, and Oliver Schaudt, The Price of Connectivity for Vertex Cover, Discrete Math. Theor. Comput. Sci. 16:2 (2014), 207-224, Section 2.1 (p. 209)"
identifiers: ["doi:10.46298/dmtcs.1262", "dmtcs:1262", "hal:hal-01179215"]
vor_url: "https://dmtcs.episciences.org/1262"
vor_pdf_url: "https://dmtcs.episciences.org/1262/pdf"
vor_pdf_sha256: "c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057"
license: "Diamond open access (Discrete Mathematics & Theoretical Computer Science; CC-BY)"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-26T19:04:13Z"
---

# Camby–Cardinal–Fiorini–Schaudt (2014), §2.1 Open Problem: Complexity of Deciding $\tau_c(G)/\tau(G) = 1$

**Problem source:** Eglantine Camby, Jean Cardinal, Samuel Fiorini, and Oliver Schaudt, *The Price of Connectivity for Vertex Cover*, *Discrete Mathematics & Theoretical Computer Science* **16:2** (2014), 207–224 (`doi:10.46298/dmtcs.1262`, `hal:hal-01179215`; published Apr 15, 2014; **12.7 years** old; VoR PDF `365,427` bytes, `18` pp., SHA-256 `c0eb21e5b9987883858babf86e1c64e41796101532c79bfbe67ff2564d509057`, zero errata).

## Definitions (§1–§2.1, pp. 207–209)

For a simple undirected graph $G = (V, E)$, $\tau(G)$ denotes the minimum size of a vertex cover of $G$, and $\tau_c(G)$ denotes the minimum size of a *connected* vertex cover — a vertex cover $S \subseteq V$ such that $G[S]$ is connected, or, following the exact convention of Camby et al. (p. 208) when $G$ is not connected, such that $G[S]$ has the same number of connected components as $G$ (so e.g. $\tau(K_2 \sqcup K_2) = \tau_c(K_2 \sqcup K_2) = 2$ and $\tau_c/\tau = 1$; $S = V$ is always valid, and the component-wise and single-component conventions yield the same $\Theta_2^p$-completeness, coinciding identically on connected graphs). The *price of connectivity* of a graph with $\tau(G) \ge 1$ (equivalently $|E(G)| \ge 1$; edgeless $0/0$ is undefined) is $\tau_c(G)/\tau(G) \ge 1$ (and lies in $[1, 2)$ on connected graphs with $|E(G)| \ge 1$; under literal p. 208 it can exceed $2$ on disconnected graphs, e.g. $3K_1 \sqcup K_2$ has $\tau = 1, \tau_c = 4$). The complexity class $\Theta_2^p = \mathrm{P}^{\mathrm{NP}[\log]}$ consists of all decision problems solvable by a deterministic polynomial-time Turing machine making $O(\log n)$ adaptive queries to an $\mathrm{NP}$ oracle.

Theorem 1 (p. 209) proves that for every fixed rational $r \in (1, 2)$, deciding whether $\tau_c(G)/\tau(G) \le r$ for a connected graph $G$ is $\Theta_2^p$-complete.

## Verbatim Open Problem (§2.1, p. 209)

> Unfortunately, it seems that our machinery does not apply to the case of $r = 1$. We leave it as an open problem to determine the computational complexity of the decision whether $\tau_c(G)/\tau(G) = 1$ for a given graph $G$.

## Result Summary

**Answer: $\Theta_2^p$-complete** (matching the complexity of all $r \in (1, 2)$, for both connected graphs and general graphs with at least one edge). Full self-contained proof in `PROOF.md`:

- **Lemma 1 (Join + $P_3$ Gadget):** Given any two simple graphs $G_1, G_2$ with $|V(G_1)| = |V(G_2)| = N \ge 1$ and $\tau(G_1), \tau(G_2) \ge 1$, let $G$ be the simple connected graph on $2N + 3$ vertices formed from the graph join $G_1 \vee G_2$ by adding a $3$-vertex path $x - y - z$ with $x$ adjacent to every vertex of $V(G_1)$ (and to no vertex of $V(G_2)$). Then
  $$\tau(G) = N + 1 + \min\bigl(\tau(G_1) + 1,\; \tau(G_2)\bigr), \qquad \tau_c(G) = N + 2 + \min\bigl(\tau(G_1),\; \tau(G_2)\bigr),$$
  and therefore $\tau_c(G) = \tau(G)$ (equivalently $\tau_c(G)/\tau(G) = 1$) **if and only if** $\tau(G_1) < \tau(G_2)$.
- **Lemma 2 (Self-Contained $\Theta_2^p$-Hardness of $\tau(H_1) < \tau(H_2)$):** Reducing directly from any $\mathrm{P}^{\mathrm{NP}[\log]}$ machine $M$ (via the polynomial-sized query pool $Q(x)$, the monotonic $\mathrm{NP}$-chain $\varphi_1, \dots, \varphi_{2m+2}$, uniform $3\mathrm{SAT}$-to-IS gadgets $H(\Phi_i)$ joined with $\overline{K_{s-1}}$, and disjoint unions $H_{\mathrm{odd}}, H_{\mathrm{even}}$) constructs in polynomial time two equal-order simple graphs $H_{\mathrm{odd}}, H_{\mathrm{even}}$ with $\tau(H_{\mathrm{odd}}), \tau(H_{\mathrm{even}}) \ge 1$ such that $M$ accepts $x \iff \tau(H_{\mathrm{odd}}) < \tau(H_{\mathrm{even}})$. (Together with the $K_2$/isolated-vertex padding, this also reduces arbitrary `VC-COMPARE` instances $\tau(G_2) \ge \tau(G_1)$.)
- **Theorem 1:** Deciding whether $\tau_c(G)/\tau(G) = 1$ is $\Theta_2^p$-complete for simple connected graphs (and for general simple graphs with $|E(G)| \ge 1$, via direct $2\lceil \log_2(n + 1) \rceil$ binary search using an $\mathrm{NP}$ oracle for $\#\mathrm{cc}(G[S]) = \#\mathrm{cc}(G)$).

## Verification

- Command: `.venv/bin/python -B -W error -u targets/camby-dmtcs1262-poc-eq-1/verify.py` (exit `0`; zero imports, pure-integer, AST-clean, zero floats/division/modulo/pow/bitwise/shifts).
- Verbatim stdout:
  ```text
  CORE_LEMMA_OK pairs=64 min_vc_disconnected_witness=True
  PADDED_REDUCTION_OK pairs=4
  NP_CHAIN_OK cases=20
  F_GADGET_OK sat_alpha=2 unsat_alpha=1
  ALL_CHECKS_PASSED
  ```

## Scope and Non-Claims

- Internal proof and exact finite verification only; this work is **not externally peer-reviewed and not formalized in Lean 4**.
- It resolves the §2.1 open problem of Camby–Cardinal–Fiorini–Schaudt (*DMTCS* **16:2**, 2014, p. 209) unconditionally: deciding $\tau_c(G)/\tau(G) = 1$ is $\Theta_2^p$-complete (both on connected input graphs and on general input graphs with at least one edge).
- It does **not** address the complexity of deciding $\tau_c(G)/\tau(G) = 1$ on restricted graph classes (such as planar, bipartite, bounded-degree, or weakly chordal graphs), nor does it handle the degenerate edgeless case $\tau(G) = 0$ (where $0/0$ is undefined; checking $|E(G)| \ge 1$ is trivial in $O(|V|+|E|)$ time).
- The finite checks in `verify.py` confirm the join+$P_3$ gadget on small graphs, the padded reduction, the monotonic $\mathrm{NP}$-chain identity for $m \le 3$, and a 2-clause $F_i$ gadget only; they do not replace the general proof in `PROOF.md`.
