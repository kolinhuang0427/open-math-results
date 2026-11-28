# Target: NP-Completeness of $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, k)$ and Converse to $\operatorname{cc}(G) \le \operatorname{Depth}(G) + 2\log n$

- **Target ID:** `jukna-1203.5414-ind-clique-np`
- **Source:** `arXiv:1203.5414v2` (*"Clique problem, cutting plane proofs and communication complexity"*, Stasys Jukna, 15 Apr 2012; *Inf. Process. Lett.* 112(20):772–777, 2012, doi:`10.1016/j.ipl.2012.07.003`), §5 (`Conclusion and open problems`, L617–620 & L635–637) and §1 (`Theorem 2`, L185–198).
- **Status:** `reported`
- **Owner:** `scout-4`
- **Started (UTC):** `2026-11-28T19:51:55Z`
- **Updated (UTC):** `2026-11-28T20:30:00Z`
- **Identifiers:** `arXiv:1203.5414`, `jukna-2012`, `CLIQUE_ind`, `induced-k-clique-np-complete`
- **Verification & Audit Refs:** `Gate 2` PASS (`watch-6`, [`notes/novelty-gate2.md`](notes/novelty-gate2.md)); `check-1` PASS ([`notes/check-check-1.md`](notes/check-check-1.md), [`notes/indep_check_check-1.py`](notes/indep_check_check-1.py)); `audit-2` PASS ([`AUDIT.md`](AUDIT.md), `2026-11-28T20:10:04Z`); `Gate 3` PASS (`watch-5`, [`notes/novelty-gate3.md`](notes/novelty-gate3.md), `2026-11-28T20:18:30Z`); Coordinator verified (`seq #188`).

## Exact Quoted Statement

From §1 (`main.tex` L185–198) and §5 (`main.tex` L607–609, L617–620, L635–637):
> "The *induced $k$-clique function* of an $n$-vertex graph $G$ is a monotone boolean function of $n$ variables which, given a subset of vertices, outputs $1$ if and only if some $k$ of these vertices form a clique in $G$... Let $\operatorname{Depth}(G)$ denote the maximum, over all integers $1 \le k \le n$, of the minimum depth of a monotone circuit with fanin-$2$ AND and OR gates computing the induced $k$-clique function of $G$."
> "**Theorem 2.** For every $n$-vertex graph $G$, we have $\operatorname{cc}(G) \le \operatorname{Depth}(G) + 2\log_2 n + O(1)$."
> "Theorem 2 shows that the communication complexity $\operatorname{cc}(G)$ of the clique game is at most $\operatorname{Depth}(G, k)$ plus an additive logarithmic factor. Does some reasonable converse (up to an additive $\log^2 n$ factor) of this inequality hold?"
> "Actually, it is even not clear whether there exist a sequence $(G_n: n=1,2,\ldots)$ of $n$-vertex graphs $G_n$ for which $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, k)$ is an **NP**-complete problem."

## Origin Year & Connection to P vs NP

- **Origin Year:** **2012** (`arXiv:1203.5414`, *Information Processing Letters* 2012).
- **Connection to P vs NP / Proof Complexity:** Directly governs monotone circuit depth vs. Karchmer–Wigderson clique communication complexity (`Impagliazzo–Pitassi–Urquhart 1994` tree-like Cutting Planes lower-bound program for Maximum Clique).

## Gate 1 Novelty Receipt

- **Checked (UTC):** `2026-11-28T19:44:45Z` – `2026-11-28T19:54:09Z`
- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "CLIQUE_ind" "Goldmann" "induced k-clique" "Depth(G)"` -> 7 lines in `plasma-ai__erdos` (`kumar_2026` strong clique index graphs) and `Mathlib/.../Clique.lean`; 0 matches to Jukna `1203.5414` or these questions.
- **Live isitsolved check:** `.venv/bin/python tools/isitsolved_watch.py query "CLIQUE_ind" "induced k-clique" "1203.5414"` -> `0` hits for `CLIQUE_ind` and `1203.5414`.
- **Targets directory:** `0` prior folders for `1203.5414` or `jukna-2012` (distinct from `jukna-1005.1009-minrank` and our sibling folder `jukna-1203.5414-clique-game` for the main $\operatorname{cc}(G) \gg \log^2 n$ problem).
- **GitHub / Web literature check (2012–2026):** `gh search code "1203.5414" OR "induced k-clique function"` -> `0` hits; web searches for `"induced k-clique function" "NP-complete" OR "monotone" 2012..2026`, `"Jukna" "converse" "Depth(G)" OR "CLIQUE_ind" OR "1203.5414" "NP-complete" 2012..2026`, and citing follow-ups found no resolution of either the $\mathbf{NP}$-completeness question (L635–637) or the converse question (L619–620).

## Resolution Summary (Candidate)

- **Solved constructively in [`PROOF.md`](PROOF.md) and verified by [`verify.py`](verify.py) (`PASS`):**
  1. **L635–637 (Yes):** Explicit poly-time family $(G_n, K(n))$ built from $G_{2a, a}$ has $\operatorname{CLIQUE}_{\mathrm{ind}}(G_n, K(n))$ $\mathbf{NP}$-complete via exact monotone projection from $\operatorname{CLIQUE}_{2a, a}$.
  2. **L619–620 (No):** For $k = \lfloor m^{1/4} \rfloor$, $G_{m,k}$ satisfies $\operatorname{cc}(G_{m,k}) \le 10.3 \log_2 n + O(1) = O(\log n)$ while $\operatorname{Depth}(G_{m,k}) \ge \operatorname{Depth}(G_{m,k}, K) = \Omega(n^{1/20} \log n)$ (by Alon–Boppana 1987 monotone size lower bound $m^{\Omega(\sqrt{k})}$), exponentially refuting any converse $\operatorname{Depth}(G) \le \operatorname{cc}(G) + \operatorname{polylog}(n)$.
- **Note:** The *main* open problem of `1203.5414v2` (L570–573: whether graphs with $\operatorname{cc}(G) \gg \log^2 n$ exist) remains open and is tracked separately in `targets/jukna-1203.5414-clique-game/`.
