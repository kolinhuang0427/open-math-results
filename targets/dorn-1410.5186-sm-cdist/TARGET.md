# Target: `arXiv:1410.5186v3` — Complexity of Unweighted `(SM, A, C_dist)-Bribery` and `(SM, A, C_dist)-negative-Bribery`

- **status**: reported

- **Source paper:** Britta Dorn and Dominika Krüger, *"On the Hardness of Bribery Variants in Voting with CP-Nets"*, `arXiv:1410.5186v3` (`cs.GT`, submitted 2014-10-20, v3 2016-05-18; published in *Annals of Mathematics and Artificial Intelligence* 77(3–4):251–285, 2016, `doi:10.1007/s10472-015-9469-3`). Builds directly on Mattei, Pini, Rossi, and Venable (*AMAI* 68(1–3):135–160, 2013).
- **Exact open statement (`cp-nets-dorn-krueger3.tex` L138, L143, L1116, Table 2 L1131 & L1141):**
  - L1116: *"The complexity for $SM$ with cost scheme $C_{\mathrm{dist}}$ remains unsolved for the unweighted cases."*
  - Table 2 (`table:results`, the **only two** `?` entries among all 80 cells):
    1. Unweighted `(SM, A, C_dist)-Bribery` for $A \in \{IV, DV, IV+DV\}$ — `?`.
    2. Unweighted `(SM, A, C_dist)-negative-Bribery` for $A \in \{IV, DV, IV+DV\}$ — `?`.
- **Gate 1 novelty check:**
  - `novelty_grep.py`: 0 relevant hits across 632 files.
  - `isitsolved_watch.py`: 0 relevant hits (`1410.5186`, `CP-nets`, `sequential majority`).
  - Semantic Scholar citations of `1410.5186` (14 citers, 2015–2026) and Google Search: no resolution of unweighted `(SM, A, C_dist)` (positive or negative).
- **Result summary (`PROOF.md`):**
  Complete classification of all 6 entries across **both** natural readings of the linearization binary-vector rule (`cp-nets-dorn-krueger3.tex` L255–298):
  - **Convention 1** (*top-candidate disagreement*: bit $j$ is $1$ iff $c$ disagrees with voter $i$'s original top candidate $t^*_i$ on $X_{\pi_i(j)}$): **All 6 cases (`IV`, `DV`, `IV+DV` $\times$ positive, negative) are `NP`-complete**, even for $n = 5$ unweighted voters, $Q = (1,1,1,1,1)$, constant linearization $\pi_i = \mathcal{O}$, acyclic compact CP-nets with in-degree $\le 2$, and both unique-winner and co-winner models (polynomial reduction from Graph `3`-Coloring; zero voters vote for $p$ before or after bribery).
  - **Convention 2** (*CP-table disagreement*: bit $j$ is $1$ iff $c_{\pi_i(j)}$ is dispreferred in voter $i$'s original CP-table given $c$'s assignment to $\mathrm{Pa}_i(X_{\pi_i(j)})$): **`DV` and `IV+DV` (positive and negative) are `NP`-complete** (same 5-voter `3`-Coloring reduction), while **`IV` (positive and negative) is in `P`** (additive cost $\implies$ greedy in $O(nm\log n)$ for positive; exact bipartite min-cost flow / `b`-matching in polynomial time for negative, even for arbitrary $Q[i] \in \mathbb{N}$ and individual $\pi_i$).
  - **Remark:** Under the non-standard *additive per-issue* reading (ignoring dependencies altogether), all 6 cases lie in `P` (greedy for positive; min-cost flow for negative).
- **Files:** `TARGET.md`, `PROOF.md`, `verify.py`, `notes/novelty-gate1.md`.
