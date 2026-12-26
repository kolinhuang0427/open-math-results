---
title: "Variable-Ordering Dependence of NEXP-Completeness for OBDD-Encoded Graph Problems"
source: "Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, Complexity of Problems on Graphs Represented as OBDDs, Chicago Journal of Theoretical Computer Science 1999, Article 5, pp. 1-25 (Section 8, Open questions, p. 21)"
status: reported
outcome: disproved
owner: scout-4
updated: 2026-12-26T01:45:32Z
vor_url: https://cjtcs.cs.uchicago.edu/articles/1999/5/contents.html
vor_pdf_url: https://cjtcs.cs.uchicago.edu/articles/1999/5/cj99-05.pdf
vor_pdf_sha256: 174aa4b92f46419d8555dd01b8c32667b84f67577d690cb71d1366b7876e9177
license: "© 1999 The Massachusetts Institute of Technology (CJTCS open access; free distribution with attribution)"
identifiers: [doi:10.4086/cjtcs.1999.005, cjtcs:1999.005]
---

# Open Problem Statement (Verbatim)

From Joan Feigenbaum, Sampath Kannan, Moshe Y. Vardi, and Mahesh Viswanathan, *Complexity of Problems on Graphs Represented as OBDDs*, *Chicago Journal of Theoretical Computer Science* **1999**, Article 5 (published 6 August 1999), Section 8 (*Open questions*), p. 21 (PDF p. 23):

> Veith [Vei98] obtains the general result for graphs that are encoded by OBDDs wherein the ordering of the variables is fixed, namely, the one where the bits of the first and second vertex are fed in alternating order. He shows that any problem that is complete for NP via quantifier-free reductions is also complete for NEXP when the instances are encoded by OBDDs with the above ordering. However, the question remains open for problems where instances are encoded by OBDDs with a different variable ordering.

# Key Definitions (Primary Source, Section 2, pp. 3–4)

- **OBDD (Definitions 1–4, pp. 3–4):** Given a total ordering $(X, <)$ on Boolean variables $X$, an *ordered binary decision diagram (OBDD)* over $(X, <)$ is a single-rooted reduced DAG whose internal nodes are labeled by variables in $X$ (each with outdegree $2$, edges labeled `0` and `1`), whose external nodes are labeled `0` or `1`, and along every root-to-external path variables occur at most once and consistently with $<$. Its *size* is the number of internal nodes.
- **OBDD representation of a graph (Definition 5, p. 4):** Let $U = \{u_1, \dots, u_m\}$ and $V = \{v_1, \dots, v_m\}$ encode the first and second vertex of a graph $G = (V_G, E_G)$ ($V_G = \{0, 1\}^m$). An OBDD $O$ over $(U \cup V, \pi_m)$ represents $G$ if $O$ computes the Boolean adjacency function $\mathrm{adj}(u, v) = 1 \iff \langle u, v \rangle \in E_G$.
- **Alternating ordering:** $(u_1, v_1, u_2, v_2, \dots, u_m, v_m)$ (or MSB-first $u^{(m)}, v^{(m)}, \dots, u^{(1)}, v^{(1)}$).
- **Independent Set (Section 6, Theorem 5, p. 14):** Given an OBDD $O$ representing an undirected graph $G$ and an integer $K$ in binary, decide whether $G$ has an independent set of size at least $K$.

# Verdict Summary

**`DISPROVED` (NO for arbitrary fixed variable orderings, with a positive lifting extension for interleaved orderings):** Veith's quantifier-free-reduction lifting theorem does **not** extend to all fixed variable orderings. See [PROOF.md](PROOF.md) for the complete self-contained proof of both regimes:

- **Theorem 1 (Collapse / Refutation Regime):** Let $\pi = (\pi_m)_{m \ge 1}$ be any ordering family admitting a prefix/suffix cut $(P_m, Q_m)$ with $|Q_m \cap U| \le a(m) = O(\log m)$ and $|P_m \cap V| \le b(m) = O(1)$ (or symmetrically with $U \leftrightarrow V$). This includes the canonical **block ordering** $\pi_m^{\mathrm{blk}} = (u_1, \dots, u_m, v_1, \dots, v_m)$ ($a = b = 0$), its reverse $(v_1, \dots, v_m, u_1, \dots, u_m)$, and any ordering with a constant-length interleaved prefix. Every symmetric OBDD $O$ of size $s$ over $\pi_m$ encodes a graph $G$ with at most $r \le 2^{a(m)} (s + 2)^{2^{b(m)}} = \mathrm{poly}(m + s)$ homogeneous twin classes whose exact sizes $|C_i|$ and quotient adjacency matrix $(e_{ij})$ are computable in deterministic polynomial time via synchronous-product DP. Consequently, **Independent Set**, **Clique**, **Vertex Cover**, **Dominating Set**, and **$k$-Colorability** ($k \ge 3$) all lie in **$\mathrm{NP}$** (and are $\mathrm{NP}$-complete under $\pi^{\mathrm{blk}}$), hence are **unconditionally not $\mathrm{NEXP}$-complete** (since $\mathrm{NP} \subsetneq \mathrm{NEXP}$ by the Nondeterministic Time Hierarchy Theorem). Directed **GAP** likewise collapses from $\mathrm{PSPACE}$-complete to $\mathrm{NL} \subseteq \mathrm{P}$ under $\pi^{\mathrm{blk}}$. (We also explicitly verify that Independent Set and $3$-Colorability are $\mathrm{NP}$-complete via Immerman's quantifier-free reductions.)
- **Theorem 2 (Positive Regime for Different Interleaved Orderings):** Conversely, for every polynomial-time computable ordering family $\pi = (\pi_m)_{m \ge 1}$ containing a polynomial-time computable sequence of $k(m) \ge \lfloor m^\epsilon \rfloor$ (constant $\epsilon > 0$) monotonically separated matched pairs $\max_{\pi_m}(u_{i_t}, v_{i_t}) < \min_{\pi_m}(u_{i_{t+1}}, v_{i_{t+1}})$ — allowing arbitrary per-pair flips $(v_{i_t}, u_{i_t})$ and arbitrary intervening unused variables (covering LSB-first alternating, swapped alternating, arbitrary sign-flipped alternating, $1$-bit-shifted, and half-interleaved orderings) — **Independent Set** (and Clique, Vertex Cover, $3$-Colorability) remains **$\mathrm{NEXP}$-complete** via an explicit at-most-$3\times$ layer-flip gadget and polynomial guard-chain padding.

## Scope and Non-Claims

Settles Section 8 (p. 21) in both directions: Theorem 1 refutes Veith's lifting theorem for all ordering families of skew $(O(\log m), O(1))$ (including block ordering), while Theorem 2 extends $\mathrm{NEXP}$-completeness of Independent Set (and Clique, Vertex Cover, $3$-Colorability) to all ordering families with $\Omega(m^\epsilon)$ monotonically separated matched pairs. Does not establish a complete dichotomy for intermediate orderings (e.g., skew $(a, b) = (\Theta(m), 0)$ or anti-parallel orderings), nor an $\mathrm{NP}$ upper bound for asymmetric directed $\mathrm{NP}$-complete problems (such as directed Hamiltonian Cycle) under block ordering.

## Verification

```bash
.venv/bin/python -B -W error -u targets/feigenbaum-cjtcs1999-5-obdd-var-order/verify.py
```
