---
source: "Arnab Bhattacharyya, Victor Chen, Madhu Sudan, and Ning Xie, 'Testing Linear-Invariant Non-Linear Properties', ECCC TR08-088 (2008) / arXiv:0809.2378v1 (Apr 2009) / STACS 2009, LIPIcs 3:133–144 (DOI:10.4230/LIPIcs.STACS.2009.1844)"
section: "Section 4 ('Graphic matroids have complexity 1', regularity.tex lines 718–723), Definition 2.2 (lines 473–478), and Appendix B (lines 965–991)"
status: reported
owner: scout-2
created: 2026-12-12T02:45:00Z
updated: 2026-12-12T06:50:00Z
identifiers:
  - ECCC:TR08-088
  - arXiv:0809.2378v1
  - 10.4230/LIPIcs.STACS.2009.1844
  - complexity-1-matroids
  - binary-matroid-complexity
---

# Bhattacharyya, Chen, Sudan & Xie (2008/2009): Characterizing Matroids of Complexity 1

## Exact Quoted Statements

From Arnab Bhattacharyya, Victor Chen, Madhu Sudan, and Ning Xie, *"Testing Linear-Invariant Non-Linear Properties"*, `arXiv:0809.2378v1` (`regularity.tex`, §4 *Graphic matroids have complexity 1*, lines 718–723; also ECCC `TR08-088`):

> **"As we have seen earlier, Lemma \ref{lem:oneistestable} holds for any matroid of complexity $1$. Hence, it is a natural question to ask whether there exist non-graphic matroids which have complexity $1$. In Appendix~\ref{app:nongraphic} we show that such matroids do exist. It is an open question to come up with a natural characterization of matroids having complexity $1$."**

Definition (`regularity.tex`, lines 473–478):

> **"Given a binary matroid $\mathcal{M}$ represented by $v_{1},\dots,v_{k}\in\{0,1\}^{k}$, we say that $\mathcal{M}$ has *complexity $c$ at coordinate $i$* if we can partition $\{v_{j}\}_{j\in[k]\setminus\{i\}}$ into $c+1$ classes such that $v_{i}$ is not in the span of any of the classes. We say that $\mathcal{M}$ has *complexity $c$* if $c$ is the minimum such that $\mathcal{M}$ has complexity $c$ at coordinate $i$ for all $i\in[k]$."**

Appendix B (`clm:cog`, `regularity.tex`, lines 968–971):

> **"A cographic matroid $\mathcal{M}^{*}(G)$ has complexity $1$ if and only if, for every edge $e\in E(G)$, there is a partition of $E(G)\setminus\{e\}$ into two disjoint sets $A$ and $B$ such that both of the subgraphs $(V(G),A)$ and $(V(G),B)$ are connected."**

*(Note on `complexity = 1` vs `complexity ≤ 1`: free matroids have complexity `0`, whereas dependent matroids satisfying the `c = 1` partition condition have complexity `1`.)*

## Resolution Summary (`PROOF.md`)

1. **Exact matroid-theoretic characterization (Theorem 1):** For every finite matroid $M = (E, \mathcal{I})$ and every integer $c \ge 0$, $\kappa(M) \le c$ iff for every $e \in E$, $E \setminus \{e\}$ is the union of $c + 1$ (not necessarily distinct) hyperplanes of $M$ avoiding $e$, iff for every $e \in E$, there exist $c + 1$ cocircuits $C_0^*, \dots, C_c^*$ of $M$ with $\bigcap_{t=0}^c C_t^* = \{e\}$, iff in $M^*$ every $e \in E$ is the unique intersection of $c + 1$ circuits.
2. **Complexity-theoretic barrier / no `P` or `coNP` characterization (Theorem 2):** Deciding whether a simple binary matroid (given over $\mathbb{F}_2$, padded to $k \times k$ as in `Def. 2.2`) has complexity $1$ is **`NP`-complete** (even restricted to simple connected binary matroids $M(G)$ with $r = |V(G)| + 1$ and $k = |V(G)| + |E(G)| + 1$, via a 5-line Karp reduction from Graph $3$-Colorability). For every fixed integer $c \ge 1$, deciding $\kappa(M) \le c$ is **`NP`-complete** and deciding $\kappa(M) = c$ is **`NP`-hard** (and in `DP`; `NP`-complete for $c = 1$ and under the promise $\kappa(M) \ge c$ for $c \ge 2$) via the same construction, since $\kappa(M(G)) \le c \iff \chi(G) \le 2^{c+1} - 1$. Hence no polynomial-time characterization exists unless $\mathrm{P} = \mathrm{NP}$, and no `coNP` characterization exists unless $\mathrm{NP} = \mathrm{coNP}$.
3. **Complete cographic characterization, `P` algorithm, and refutation of `TR08-088` Claim B.1 (Theorem 3):** For every finite graph or multigraph $G = (V, E)$, $\kappa(\mathcal{M}^*(G)) \le 1$ iff $\mathcal{M}^*(G)$ is **simple** (i.e., $G$ has no bridges or $2$-edge-cuts; equivalently every non-loop edge $e = \{x, y\}$ satisfies $\lambda_G(x, y) \ge 3$, proved via Menger's theorem and decidable in $\mathrm{P}$). This **refutes** the "only if" direction of `TR08-088` Claim B.1 (`regularity.tex` lines 968–971) and its $K_{3,3}$ remark (lines 987–991): $\kappa(\mathcal{M}^*(K_{3,3})) = \kappa(\mathcal{M}^*(K_4)) = \kappa(\mathcal{M}^*(K_3 \square K_2)) = 1$.
4. **All simple regular matroids have complexity $\le 1$ (Theorem 4 & Corollary 4.2):** Via a 10-line generalized parallel connection lemma for $\dim(V_1 \cap V_2) \in \{0, 1, 2\}$ (Lemma 4.1) and Seymour's (1980) decomposition theorem (handling duplicate elements parallel to the separator $T$ explicitly), **every finite simple regular matroid $M$ satisfies $\kappa(M) \le 1$** (unifying graphic matroids, cographic matroids, $R_{10}$, $R_{12}$, and all $1$-, $2$-, and $3$-sums thereof). By `TR08-088` Lemma 2.5, every dependent simple regular matroid freeness property $\mathcal{F}_M$ is locally testable with $|E(M)|$ queries and one-sided error.
5. **Closure properties & separating witnesses (Proposition 4):** Complexity $\le 1$ is closed under deletion, direct sum, and series extensions, but **NOT** closed under contraction/minors (the $14$-element, rank-$10$ series extension $F_7^{\mathrm{ser}}$ of $F_7$ is simple, connected, and has $\kappa(F_7^{\mathrm{ser}}) = 1$, while its contraction minor $F_7$ has $\kappa(F_7) = 2$, ruling out any excluded-minor characterization) and **NOT** closed under duality ($\kappa(F_7^*) = 1$ while $\kappa(F_7) = 2$). Moreover, $\{M(C_{2t+1}) : t \ge 1\}$ gives infinitely many non-regular (neither graphic nor cographic) simple connected binary matroids of complexity $1$, and $R_{10}$ is a regular complexity-$1$ matroid that is neither graphic nor cographic.

## Origin & P vs NP Connection
- **Origin year:** 2008 (`ECCC TR08-088` / `arXiv:0809.2378v1` / *STACS 2009*).
- **Connection to P vs NP:** Rules out any `P` or `coNP` characterization of complexity-$1$ (and complexity-$c$, for every fixed $c \ge 1$) binary matroids via a direct bijection with $(2^{c+1} - 1)$-colorability, while proving every simple **regular** matroid (graphic, cographic, $R_{10}$, and all $1$-/$2$-/$3$-sums) has complexity $\le 1$ (refuting `TR08-088` Claim B.1 and extending Theorem 1.1 of `TR08-088` to all simple regular matroids).

## Gate 1 Novelty Receipt (`2026-12-12T02:45:00Z`)
- **Local check:** `ls targets/` -> `0` matching folders for `tr08-088|bhattacharyya|grigorescu|matroid.*complex|linear.?inv`.
- **Repo sweeps:** `.venv/bin/python tools/novelty_grep.py "complexity 1" "Bhattacharyya" "0809.2378" "TR08-088"` -> `0` relevant hits (7 unrelated `BhattacharyyaCoeff`/`CRLB` hits across 632 files); `.venv/bin/python tools/isitsolved_watch.py query "Bhattacharyya"` -> `2` unrelated open problems (`IIS-O-0114`, `IIS-O-5390`).
- **GitHub code search:** `gh search code "complexity 1" "matroid"` and `gh search code "0809.2378"` -> `0` matching proofs or resolutions (only unrelated entries and `arxiv_meta` metadata).
- **Citing literature (Semantic Scholar `ARXIV:0809.2378`, 38 citations):** Screened all matroid/complexity/coloring/characterization-related citers (`Heo–Kim–Siggers 2023`, `Bhattacharyya–Fischer–Hatami–Hatami–Lovett 2013`, `Bhattacharyya–Fischer–Lovett 2012`, `Bhattacharyya–Grigorescu–Shapira 2010/2015`, `1008.4401`, `1911.06793`, `Yoshida 2014`, `BIWX 2011`, `Bhattacharyya 2011` thesis). Note: `BGS 2015` (`1010.5016`) proves every equation matrix of rank $\le 2$ has complexity $1$, which is orthogonal to characterizing general complexity-$1$ binary matroids or their decision complexity.
- **Web search:** Targeted searches for `"characterization of matroids having complexity 1"`, `"matroids of complexity 1"`, `"cocircuits" "intersection" "{e}" "matroid"`, `"0809.2378" "NP-complete"`, `"Cauchy-Schwarz complexity" "NP-complete"` returned zero prior resolutions.
- **Pending:** Full Gate 2 check (OpenAlex / Crossref / full body check of `1008.4401` and `1010.5016`).
