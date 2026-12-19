---
source: "Colin McDiarmid & Bruce Reed, 'Channel assignment on graphs of bounded treewidth', Discrete Mathematics 273(1–3):183–192 (2003); Jiří Fiala, Tomáš Gavenčiak, Dušan Knop, Martin Koutecký, and Jan Kratochvíl, 'Fixed-Parameter Complexity of Distance Constrained Labeling and Uniform Channel Assignment Problems', arXiv:1507.00640v2 (Dec. 3, 2015) / Discrete Applied Math. (2016), §1.2 Problem 2"
status: reported
owner: attack-b-4
created: 2026-12-13T12:10:00Z
updated: 2026-12-13T14:01:00Z
identifiers:
  - arXiv:1507.00640v2
  - channel-assignment-treewidth-2
  - series-parallel-channel-assignment
---

# Complexity of `Channel Assignment` on Graphs of Treewidth `2` (`arXiv:1507.00640v2` / McDiarmid–Reed 2003)

## Verbatim Open Problem (`arXiv:1507.00640v2`, §1.2, 23.0 yrs since McDiarmid–Reed 2003 / 11.4 yrs since 1507.00640)

> *"Problem 2 (`Channel Assignment`). Given a graph $G = (V, E)$, positive integer edge weights $w : E \to \mathbb{N}$, and an integer span $\lambda$: is there a labeling $l : V \to [0, \lambda]$ such that $|l(u) - l(v)| \ge w(u, v)$ for all $uv \in E$?*
> *McDiarmid and Reed [18] showed that it is $\mathsf{NP}$-complete to decide whether a graph of tree width $3$ allows a channel assignment of given span $\lambda$... **It is worth to note that for graphs of tree width $2$, i.e. for subgraphs of series-parallel graphs, the complexity characterization of the `Channel Assignment` is still open.**"*

## Resolution Summary (`PROOF.md` & `verify.py`)

- **Main Theorem (`PROOF.md`, Lemmas 1–4 + Theorem 1):** **`Channel Assignment`** with binary integer edge weights and binary span $\lambda$ is **$\mathsf{NP}$-complete** even on **simple, connected, $K_4$-minor-free (series-parallel) graphs** (every biconnected component is 2-terminal series-parallel; exact treewidth `2`). Combined with the standard $O(|V|\lambda^3)$ treewidth-`2` dynamic programming algorithm for unary weights, this completely establishes that `Channel Assignment` on graphs of treewidth `2` is **weakly $\mathsf{NP}$-complete**.
- **Reduction (`PARTITION` $\le_p$ `Channel Assignment` on `tw = 2`):**
  - Explicit closed-form parameters $K = 4S + 4$, $D_k = B_k = q_k = K \cdot 3^{k-1}$, $c_k^{(A)} = D_k + a_k$, $c_k^{(B)} = D_k$, $p_k = c_k$, span $L = O(S \cdot 3^n)$ ($O(n + \log S)$ bits).
  - Two 2-terminal SP staircases $G_A, G_B$ (each encoding $2^n$ irredundant staircase corners via Interval Pins, Same-Half 2-Paths, Left/Right Branching Gadgets, and 2-Bit Couplers) glued into a single 2-terminal SP cycle $(G_A ; (e_P \parallel \mathrm{SH}_{AB}) ; G_B) \parallel (e_Q \parallel \mathrm{SH}_{BA})$ of exact size $|V| = 50n + 16$, $|E| = 82n + 22$, $\mathrm{tw}(G) = 2$.
  - Super-increasing $D_k$ forces $I_1 = J_1$ and $\sum_{k \in I_1} a_k = S$ on soundness; explicit constructive witness $\ell_I$ proves completeness.
- **Verification (`verify.py`, pure `int` + `ortools` CP-SAT, AST zero-float/zero-`ast.Div`, `-B -W error -u`):** **`ALL CHECKS PASSED`** across all 24 YES & NO `PARTITION` instances ($n = 2 \dots 6$, $|V| \le 316$, $L \le 1.15 \times 10^7$), checking AST cleanliness, simplicity, connectedness, explicit width-`2` tree decompositions (all 3 axioms), explicit constructive YES witnesses, and independent raw CP-SAT equivalence.
- **Novelty Receipt (`12:06Z–12:57Z`):** `origin/main:RESULTS.md` & `targets/`: `0`; `watch/snapshots/hexagonmath/works.json` (`3,652` works): `0`; `S2 ARXIV:1507.00640`: `12/12` citers clean; web search `2000–2026`: `0`. **Flag for Gate 2:** re-run `gh api search/code` (hit transient `429` cooldown at `12:56Z`) and check forward citers of McDiarmid–Reed (2003, *Discrete Mathematics* **273**(1–3):183–192) & Škvarek (2010).
