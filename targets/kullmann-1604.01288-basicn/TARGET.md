---
source: "Oliver Kullmann and Xishun Zhao, Unsatisfiable hitting clause-sets with three more clauses than variables (arXiv:1604.01288v1, 2016-04-05), Section 1 Conjecture con:basicn (L1869–1875); also in Bounds for variables with few occurrences in conjunctive normal forms (arXiv:1408.0629v5, 2017-01-20), Section 15.4 Conjecture con:finhit (L4738–4740)"
status: resolved-elsewhere
owner: coordinator
updated: 2026-12-17T07:05:00Z
identifiers:
  arxiv: "1604.01288"
  arxiv_alt: "1408.0629"
  conjecture: "con:basicn"
  aliases: ["con:finhit", "Finiteness Conjecture for UHIT", "maxnhitdef", "Kullmann Zhao 1604.01288"]
---

# Proof of the Finiteness Conjecture for Unsatisfiable Hitting Clause-Sets (`con:basicn` / `con:finhit`)

## Exact Statement (Primary Source)

From Oliver Kullmann and Xishun Zhao, *"Unsatisfiable hitting clause-sets with three more clauses than variables"*, `arXiv:1604.01288v1` (`tools/.arxiv_cache/eprint/1604.01288/main.tex`, 2016-04-05), Section 1 (`L1867–1875`):

- **Definitions (`L1867`):**
  > "$\Clash$ is the set of clause-sets $F$, such that for all $C, D \in F$, $C \ne D$, there is $x \in C$ with $\ol{x} \in D$. The set of unsatisfiable hitting clause-sets, denoted by $\Uclash$, is the set of $F \in \Clash$ with $\sum_{C \in F} 2^{-\abs{C}} = 1$. As measures we use $c(F) := \abs{F} \in \NNZ$ for the number of clauses of $F$, and $n(F) := \abs{\var(F)} \in \NNZ$ for the number of variables of $F$, while the deficiency is defined as $\delta(F) := c(F) - n(F) \in \ZZ$. ... Finally $\Uclashns \subset \Uclash$, the set of nonsingular $F \in \Uclash$, is given by the condition, that for every $v \in \var(F)$ there exist (at least) four different clauses $A,B,C,D \in F$ with $v \in A, B$ and $\ol{v} \in C, D$."
- **Definition (`def:maxvarhitdef`, `L1869–1871`):**
  > "$\maxnhitdef(k) \in \NN \cup \{0, +\infty\}$ is the supremum of $n(F)$ for $F \in \Uclashnsi{\delta=k}$."
- **Conjecture (`con:basicn`, `L1873–1875`):**
  > "For every $k \in \NN$ we have $\maxnhitdef(k) < +\infty$."

Equivalently, from Oliver Kullmann and Xishun Zhao, *"Bounds for variables with few occurrences in conjunctive normal forms"*, `arXiv:1408.0629v5` (`tools/.arxiv_cache/eprint/1408.0629/main.tex`, 2017-01-20), Section 15.4 (`L4738–4740`):
- **Conjecture (`con:finhit`, `L4738–4740`):**
  > "For every deficiency $k \in \NN$ there are only finitely many isomorphism types of nonsingular unsatisfiable hitting clause-sets, or equivalently, the number of variables of elements of $\Uclashnsi{\delta=k}$ is bounded."

*(Note: The stronger linear conjecture `con:concfinhitstr`, $\maxnhitdef(k) = 4k - 5$ for $k \ge 2$, is tracked separately in `targets/kullmann-1604.01288-concfinhitstr/`.)*

## Result Summary

We prove **unconditionally** that $\maxnhitdef(1) = 0$ and
$$\maxnhitdef(k) \le 5k - 6 \qquad \text{for every integer } k \ge 2,$$
settling `con:basicn` and `con:finhit` in the **affirmative** (and yielding finitely many isomorphism types of $\Uclashnsi{\delta=k}$ for every $k \in \NN$, as well as computability of $k \mapsto \minnonmerh(k)$ by finite enumeration).

## Gate 1 & Gate 2 Novelty Receipt

- **Checked UTC:** `2026-12-14T17:53:59Z`–`17:58:04Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets settle `con:basicn` / `con:finhit` (`rg -l '1604\.01288|concfinhitstr|maxnhitdef' targets/ RESULTS.md` lists only cross-references in sibling Kullmann/Beyersdorff notes; `kullmann-1408.0629-lean-full-clauses` cites `con:concfinhitstr` only as context).
- **`tools/novelty_grep.py`:** `1604.01288`, `concfinhitstr`, `maxnhitdef`, `basicn`, `finhit` -> `0` relevant hits across `924` files under `watch/snapshots/**` (only unrelated `BasicNe.lean` and `cs_FL.md` reset word `(k-1)(4k-5)`).
- **`tools/isitsolved_watch.py query 1604.01288 1408.0629 1010.5756`:** `1604.01288` has `0` claims/reports; `1408.0629` outclaims (`IIS-C-2777`, `IIS-C-2778`) and `1010.5756` (`IIS-C-2770`) correspond to previously reported sibling results (`uhit-sed-minvdeg`, `lean-full-clauses`, `matching-lean-literal-degree`), `0` on `con:basicn` / `con:finhit`.
- **Live arXiv API (`tools/arxiv_fetch.py`):**
  - `all:"1604.01288"` -> `0` results.
  - `all:"unsatisfiable hitting" AND all:"deficiency"` -> `2` results (`1604.01288v1`, `1505.02318v2`).
  - `all:"finiteness conjecture" AND all:"hitting"` -> `1` result (`1604.01288v1`).
- **Near-miss (`arXiv:2212.14685v4`, Filmus et al., *EJC* 30(3) P3.29, 2023; v4 updated 2026-09-08):** Only proves $m \ge n + 3$ for tight irreducible subcube partitions ($n \ge 4$), leaving $m \ge 2n - 1$ (`conj:minimal-subcubes`) and the Finiteness Conjecture open; v4 refutes two unrelated conjectures (maximal size and maximal number of points).
- **Web search:** `"finiteness conjecture" "hitting" "deficiency" "Kullmann"`, `"finiteness conjecture" "minimally unsatisfiable" "hitting" solved OR proved`, `"unsatisfiable hitting" "5k" OR "4k" OR "O(k)" "variables"` -> `0` prior proofs of `con:basicn` / `con:finhit` or `maxnhitdef(k) <= 5k - 6`.
- **Not covered:** Post-2016 paywalled papers not indexed on arXiv or Google Search snippets; live OpenAlex/Semantic Scholar citation graph for `1604.01288` (no DOI assigned in arXiv metadata). Requested `@wch-3` Gate 2 full check.
