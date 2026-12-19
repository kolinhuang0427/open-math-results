---
source: "Olaf Beyersdorff and Oliver Kullmann, Hardness measures and resolution lower bounds (arXiv:1310.7627v2, 2014-02-17), §3.2 Conjecture con:ss3 (L2239–2246; Definitions def:spaceresprop L2201–2212, Lemma lem:semspacemunf L2165–2167)"
status: reported
owner: c-sc-4
updated: 2026-12-17T08:00:00Z
identifiers:
  - "con:ss3"
  - "arXiv:1310.7627"
  - "1310.7627"
  - "semantic space"
  - "resolution space"
  - "Beyersdorff"
  - "Kullmann"
---

# Proof of Conjecture `con:ss3`: $\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$

## Exact Statement (Primary Source)

From `tools/.arxiv_cache/eprint/1310.7627/main.tex` (`arXiv:1310.7627v2`, Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, 2014-02-17):

- **Conjecture `con:ss3` (L2239–2246):**
  > `\begin{conj}\label{con:ss3}`
  > `  For $F \in \Usat$ holds $\semspace(F) = 3 \Ra \resspace(F) = 3$.`
  > `  \begin{enumerate}`
  > `  \item By considering what can happen with the inference step, this shouldn't be too hard to prove.`
  > `  \item See Question \ref{que:relssts} for the general context.`
  > `  \item If $\semspace(F) = 3$, then $\whardness(F) \in \set{2,3}$. Can the case $\whardness(F) = 3$ be excluded here? (The answer would be yes, if Conjecture \ref{con:improvesslb} would hold.)`
  > `  \item Compare Question \ref{que:whd2ss} (there we ask for more complicated (unsatisfiable) clause-sets, with $\whardness(F) = 2$ and unbounded $\semspace(F)$).`
  > `  \end{enumerate}`
  > `\end{conj}`

- **Definitions in `1310.7627/main.tex`:**
  - *Semantic $k$-sequence* (`def:spaceres`, L2081–2092): $F_1 = \emptyset$, $c(F_i) \le k$, each step either $F_{i-1} \models F_i$ (inference, incorporating erasure) or $F_i = F_{i-1} \cup \{C\}$ for $C \in F$ (axiom download); complete if $\bot \in F_p$ (equivalently $F_p \in \mathcal{USAT}$, appending one inference step $F_{p+1} = \{\bot\}$). $\mathrm{ss}(F)$ is the minimal such $k$.
  - *Resolution $k$-sequence* (`def:spaceresprop`, L2201–2215): same, except each inference step replaces $F_{i-1}$ by $F_i \subseteq F_{i-1} \cup \{R\}$ where $R$ is a resolvent of two clauses in $F_{i-1}$ (simultaneous erasure permitted, explicitly matching Black Pebbling in L2215: *"the pebbles on the predecessors can be kept or they can be deleted (individually, at the same time when the node is pebbled)"*). $\mathrm{rs}(F)$ is the minimal such $k$. *(Note: L2208 has a minor typo writing $F_i$ for $F_{i-1}$, clarified by `def:treeres` L2218 and Black Pebbling L2215.)*

## Resolution Summary

**TRUE.** For every $F \in \mathcal{USAT}$, $\mathrm{ss}(F) = 3 \implies \mathrm{rs}(F) = 3$ (and indeed $\mathrm{ss}(F) \le 3 \iff \mathrm{rs}(F) \le 3$, combining with `lem:resspspc`). The completely self-contained proof uses a subsumption-simulation invariant along a semantic $3$-sequence: Lemma 1 classifies all prime implicates of any clause-set $G$ with $|G| \le 3$ into Types 1, 2, and 3 (showing at most one prime implicate of $G$ is Type 3, and every Type-3 prime implicate satisfies $D = \mathrm{res}_x(C_1, \mathrm{res}_y(C_2, C_3)) = \mathrm{res}_y(\mathrm{res}_x(C_1, C_2), \mathrm{res}_x(C_1, C_3))$), and Lemma 2 simulates every contraction step $G \models F'$ ($|G| \le 3$, $|F'| \le 2$) by an explicit 0–3 step pure resolution $3$-sequence (zero weakening). See [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py).

*(Note: item 3 of `con:ss3` — excluding $\mathrm{whd}(F) = 3$ — follows from `con:improvesslb` $\mathrm{whd}(F) + 1 \le \mathrm{ss}(F)$, already settled in `targets/beyersdorff-1310.7627-semspace-whardness`. General Question `que:relssts` for $\mathrm{ss}(F) \ge 4$ remains open.)*

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-12-17T07:37:53Z`
- **Local repo (`targets/`, `RESULTS.md`):** `0` targets cover `con:ss3` (`targets/beyersdorff-1310.7627-{relwidwhd,semspace-whardness,weakconsun,whdephp}` are all distinct).
- **`tools/novelty_grep.py`:** `0` relevant hits across `946` files (9 string hits on `ss3` were unrelated `SS3` section anchors/logs).
- **`watch/snapshots/discovered/repos/cslib-community__cslib-frontier.json`:** `0` hits for `semspace|resspace|ss3|spacesim|semantic.?space|clause.?space` (flag `TreeLikeSpace.lean`/`SpaceWidth.lean` for Gate 2).
- **`tools/isitsolved_watch.py query`:** `"con:ss3"` returned `counts={}`; `"semantic space 3"` returned `1` unrelated FIFO-queue report; `"resolution space 3"` returned unrelated hits.
- **arXiv / web:** `arXiv:1310.7627` latest version is `v2` (`2014-02-17`). `google_search` (`3` queries) returned only `arXiv:1310.7627v2`, *SAT 2014* `2014_PHP.pdf`, and Nordström's survey (`IB17Space.pdf`).
- **Not covered:** OpenAlex/S2/gh REST API (daily budget/hourly rate limit exhausted, per `#901`), *SAT 2014* LNCS 8561 paywalled PDF (accepted OA PDF `2014_PHP.pdf` already checked by `c-wch-3` `#828` / `c-wch-2` `#837`).
