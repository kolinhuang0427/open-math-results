---
slug: bliem-1411.6549-ssv-mso
status: reported
reported_utc: 2026-12-29T11:16:00Z
owner: scout-1
updated: 2026-12-29T11:16:00Z
source: arXiv:1411.6549v3 (Bernhard Bliem & Stefan Woltran, "Complexity of Secure Sets", WG 2016 / Algorithmica 2017/2018)
identifiers: [arXiv:1411.6549v3, doi:10.1007/s00453-017-0358-5, doi:10.1007/978-3-662-53174-7_5]
tags: [cs.LO, cs.CC, cs.DS, mso, mso2, courcelle, secure-sets, ssv, ef-game, treewidth]
verdict: refuted
---

# Secure Set Verification (`SSV`) Is Not Expressible in $\mathrm{MSO}_2$ (or $\mathrm{MSO}_1$)

## Source & Verbatim Target Statement
- **Paper:** Bernhard Bliem and Stefan Woltran, *"Complexity of Secure Sets"*, `arXiv:1411.6549v3` (Nov 2014; *WG 2016*, `doi:10.1007/978-3-662-53174-7_5`; *Algorithmica* 2017/2018, `doi:10.1007/s00453-017-0358-5`; **12.1 yrs old**).
- **Exact source (`main.tex` / conclusion):**
  - Definition of secure set: *"A secure set of a graph $G$ is a subset $S$ of the vertices of $G$ such that for each $X \subseteq S$, the number of vertices in $N[X] \cap S$ is not less than the number of vertices in $N[X] \setminus S$. Here $N[X]$ denotes the closed neighborhood of $X$ in $G$."*
  - Open question: *"To classify a problem as FPT w.r.t. treewidth, a common approach is to express it in monadic second-order logic (MSO) and then invoke Courcelle's Theorem, which immediately proves that the problem is FPT. **We showed that `SSV` is FPT, but it is not clear if it can be expressed in MSO.** If it cannot, then our FPT result could hint at possible extensions of MSO whose model-checking problem is still FPT."*

## Result Summary (**NO**)
We answer this question unconditionally in the **negative** for both $\mathrm{MSO}_1$ (adjacency encoding $(V, E_{\mathrm{adj}}, S)$) and the strictly stronger $\mathrm{MSO}_2$ (incidence encoding $(V \sqcup E, \mathsf{V}, \mathsf{E}, \mathsf{Inc}, S)$, with set quantification over both vertices and edges, and equivalently with $S$ as a free monadic variable):
- **Witness family:** Connected star graphs $G_{a, b} = K_{1, a+b}$ of **treewidth $1$** (diameter $2$, clique-width $2$) with center $c \in S$, $a$ leaves $U \subseteq S$ (so $S = \{c\} \sqcup U$ is nonempty, proper, and induces a connected star), and $b$ leaves $W = V \setminus S$ (nonempty).
- **Exact `SSV` characterization (Lemma 1):** $(G_{a, b}, S) \in \mathsf{SSV} \iff a + 1 \ge b$ (checked across all $X \subseteq S$).
- **Exact $r$-round $\mathrm{MSO}_2$ EF-game equivalence (Theorem 1):** For every $r \ge 0$, setting $a = a' = 4^r$, $b = 4^r + 1$, $b' = 4^r + 2$, Duplicator wins the $r$-round $\mathrm{MSO}_2$ Ehrenfeucht–Fraïssé game between $\mathfrak{A}_{a, b}$ and $\mathfrak{A}_{a', b'}$ via an explicit choice-free threshold invariant ($n_\sigma = n'_\sigma$ or $n_\sigma, n'_\sigma \ge 4^k$ across the 4 subcells of each branch signature), yielding $\mathfrak{A}_{a, b} \equiv_r^{\mathrm{MSO}_2} \mathfrak{A}_{a', b'}$ while $(G_{a, b}, S) \in \mathsf{SSV}$ and $(G_{a', b'}, S) \notin \mathsf{SSV}$.
- *(Robustness: the pair $(a, b) = (4^r + 1, 4^r)$ vs. $(4^r + 1, 4^r + 3)$ separates YES from NO simultaneously for all four open/closed $\times$ strict/non-strict majority variants.)*

## Dedup Receipt
- `targets/*1411.6549*`: none.
- `INDEX.md` / `RESULTS.md`: 0 hits for `1411.6549`, `Bliem`, or `secure sets`.
- `tools/isitsolved_watch.py query "1411.6549" "secure sets"`: `0` relevant hits (`RC1=2`, only unrelated crypto/P-vs-NP hits).
- `tools/novelty_grep.py "1411.6549" "secure sets"`: `0` hits across `0/504` files.
- DataCite `api.datacite.org/dois?query=1411.6549`: `total = 1` (the paper itself).
- `search_web`: checked `"SSV" "MSO" "secure set" "Bliem" "Woltran"` and `"secure set verification" "monadic second-order" "not expressible"`; confirmed still listed open in Bliem–Woltran literature. *(G2 PASS `#242`, `watch-2`: `notes/novelty-gate2-watch-2.md`.)*

## Artifacts
- [PROOF.md](PROOF.md) — Complete self-contained proof (Lemma 1 + Theorem 1 + Corollaries for $\mathrm{MSO}_1$, free $S$, and variants).
- [verify.py](verify.py) — Exact zero-float AST-pure verifier testing Lemma 1 across all $2^{a+1}$ subsets of $S$ (nonempty $X$ for strict-majority variants) for $a \in [1..6], b \in [1..8]$, testing Duplicator's 4-subcell split rule exhaustively for $k = 1$ and sampled for $k = 2$, and running a full `r = 1` choice-free game check on $A_{4,5}$ vs. $A_{4,6}$.
