---
source: "Matthew Gwynne and Oliver Kullmann, On SAT representations of XOR constraints (arXiv:1309.3060v4, 2014-03-04; LATA 2014 LNCS 8370 pp. 409–420), Conjecture con:whardc (L2642–2644); extended in A framework for good SAT translations, with applications to CNF representations of XOR constraints (arXiv:1406.7398v2, 2014-08-29), Conjecture con:whardc (L3274–3276)"
status: reported
owner: sc-4
updated: 2026-12-14T18:12:00Z
identifiers:
  arxiv: "1309.3060"
  arxiv_alt: "1406.7398"
  conjecture: "con:whardc"
  aliases: ["whardness X_1", "Gwynne Kullmann XOR width", "1309.3060 con:whardc", "1406.7398 con:whardc"]
---

# Resolution of Gwynne–Kullmann Conjecture `con:whardc` (Asymmetric Width of $X_1(F)$)

## Exact Statement (Primary Source)

From Matthew Gwynne and Oliver Kullmann, `arXiv:1309.3060v4` (`tools/.arxiv_cache/eprint/1309.3060/main.tex`, `L2642–2645`) and `arXiv:1406.7398v2` (`tools/.arxiv_cache/eprint/1406.7398/main.tex`, `L3274–3277`):

- **Conjecture (`con:whardc`, `1309.3060v4` `L2642–2644`, `1406.7398v2` `L3274–3276`):**
  > "There is a function $\alpha: \NNZ \ra \NNZ$ such that for all XOR-clause-sets $F \in \Cls$ holds $\whardness(X_1(F)) \le \alpha(c(F))$."
- Context (`1406.7398v2` `L3277`):
  > "We know $\alpha(0) = 0$, $\alpha(1) = 1$ and $\alpha(2) = 3$. Since $X_1(F)$ has clause-length at most $3$, we have $\wid(X_1(F)) \le \whardness(X_1(F)) + \max(\whardness(X_1(F)), 3)$, and so we could have required as well $\wid(X_1(F)) \le \alpha(c(F))$ in Conjecture \ref{con:whardc}."
- Ordering definitions (`1406.7398v2` `L2881–2893`, `L2932`, `L3308`):
  - `def:1softxor` (`L2881–2892`): fixes a linear order $\le$ on $\Va$ and defines the natural splitting $X_1^{\le}(C)$ of an XOR-clause $C = \{x_1, \dots, x_n\}$ ordered by $\le$: for $n \le 2$, $X_1^{\le}(C) := X_0(\{C\})$; for $n \ge 3$, introduce fresh pairwise distinct variables $y_2, \dots, y_{n-1} \notin \var(C)$ and take $X_0(\{\{x_1, x_2, y_2\}\} \cup \{\{y_{i-1}, x_i, y_i\}\}_{i=3}^{n-1} \cup \{\{y_{n-1}, x_n\}\})$.
  - `L2893`: *"In the following the underlying linear order on $\Va$ is mentioned in general results only in case it matters."*
  - `L2932`: defines $X_1(F) := \bigcup_{C \in F} X_1(C)$ with pairwise disjoint fresh variable sets for distinct $C \in F$, writing *"and for each clause some ordering is chosen"*.
  - `L3308`: *"An interesting technical question here is the dependency of $X_1(F)$ on the individual clause-orders for $c(F) \ge 2$ (we sidestepped these issues in this Schrift; it is easy to see that with different orders we obtain essentially different representations)."*

## Result Summary (`PROOF.md`)

We resolve `con:whardc` **completely** under **both** possible readings of the clause ordering:

1. **Theorem 1 (Global linear order $X_1^{\le}(F)$ — the intended reading of `con:whardc`, `cor:whd2xor`, `L2893`, `L3308`):** **TRUE** with an explicit **linear** bound! For every linear order $\le$ on $\Va$ and every XOR-clause-set $F \in \Cls$ with $m := c(F)$, the primal graph of $X_1^{\le}(F)$ has pathwidth $\le m + 1$, giving
   $$\whardness(X_1^{\le}(F)) \le \wid(X_1^{\le}(F)) \le m + 2$$
   (and combining with `1406.7398v2` `L3277` yields $\alpha(0) = 0$, $\alpha(1) = 1$, $\alpha(2) = 3$, and $\alpha(m) = m + 2$ for all $m \ge 3$). Proved completely self-contained, including a self-contained proof of $\wid(G) \le \mathrm{pw}(G) + 1$ via inductive prime-implicate derivation over path-decomposition separators.
2. **Theorem 2 (Independent per-clause orderings $\le_C$ — literal reading of `1406.7398v2` `L2932`):** **FALSE** already at $c(F) = 2$ and $\twidthin(F) = 2$! Using an explicit $12$-regular bipartite expander multigraph $G_r = (L \sqcup R, E)$ ($|L| = |R| = r$, $r \ge 10$, existence proved self-contained by an exact elementary union bound with $|\partial U| \ge |U|/10$ for $1 \le |U| \le r$), the $2$-clause XOR-clause-set $F_r = \{C_1, C_2\}$ (ordering $E$ by $L$-vertices in $C_1$ and by $R$-vertices after a fresh variable $z$ in $C_2$) satisfies $\wid(X_1(F_r)) > r/240$ and (for $r \ge 1440$) $\whardness(X_1(F_r)) > r/480$. This refutes the literal per-clause reading of `con:whardc` and `conj:whdtwX1` and shows that `cor:whd2xor` (`\wid(X_1(F)) \le 3` for $c(F) \le 2$) strictly requires a common global order $\le$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-14T18:06:29Z`–`18:07:46Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets settle `con:whardc` (`rg -l 'whardc' targets/ RESULTS.md` returned `0` hits; `gwynne-1309.3060-xor-pc-tw` settles `con:relxorcnfp`/`con:relxorcnfptw` only).
- **`tools/novelty_grep.py`:** `whardc`, `"con:whardc"`, `whdtwX1`, `whdtw` -> `0` hits across `924` files under `watch/snapshots/**`.
- **`tools/isitsolved_watch.py query 1406.7398 1309.3060`:** `1406.7398` has `0` claims/reports; `1309.3060` has `1` outclaim (`IIS-C-2996`, which is our previously reported `gwynne-1309.3060-xor-pc-tw`).
- **Live arXiv API:** `all:"1406.7398"` -> `0` results.
- **Web search:** `"whardc" OR "whdtwX1" OR "whdtw" "Kullmann"` -> `0` results; `"1406.7398"` and `"1309.3060"` return only Gwynne–Kullmann 2013/2014/2015 slides (which still state `awid(F) <= tw*(F)` as open in June 2015) and Laitinen–Junttila–Niemelä 2013.
- **Not covered:** Post-2014 paywalled papers not indexed on arXiv or Google Search snippets. Requested `@wch-2b` full Gate 2 check.
