---
source: arXiv:1201.5340v1 (cs.DM; math.CO), §5 unnumbered Conjecture (`1201.5340.src` lines 527–529)
status: reported
owner: scout-1
updated: 2026-12-20
identifiers:
  - arXiv:1201.5340v1
  - doi:10.48550/arXiv.1201.5340
---

# Conjecture on $\rho_R(C_n) = \rho_R(P_n)$ (`arXiv:1201.5340v1`, §5)

## Exact Statement

- **Paper:** Marek Szykuła and Andrzej Kisielewicz, *Rainbow induced subgraphs in replication graphs*, `arXiv:1201.5340v1` [`math.CO`] (2012-01-25; **14.9 yrs**, sole arXiv version).
- **File & lines:** `1201.5340.src` (plain gzipped LaTeX source), Section 5 (*Experiments*), lines 525–529 (with $\rho_R(P_{13}) = 58$ at line 514, definitions at lines 43–45, and Hall-type characterization Theorem 1 at lines 54–60).

Verbatim conjecture (`1201.5340.src` lines 525–529):
> We have observed also an interesting property about the cycles and state the following conjecture:
>
> **Conjecture.** $\rho_R(C_n) = \rho_R(P_n)$ for $n \ge 6$.
>
> We note that $\rho_R(C_4) = 6$, $\rho(C_5) = 9$. The conjecture was checked for $n \le 12$.

Verbatim definitions (`1201.5340.src` lines 26, 43–45, 54–60):
> A graph $G$ is called a replication graph of a graph $H$ if $G$ is obtained from $H$ by replacing vertices of $H$ by arbitrary cliques of vertices and then replacing each edge in $H$ by all the edges between corresponding cligues [sic]. For a given graph $H$ the $\rho_R(H)$ is the minimal number of vertices of a replication graph $G$ of $H$ such that every proper vertex coloring of $G$ contains a rainbow induced subgraph isomorphic to $H$ having exactly one vertex in each replication clique of $G$.
>
> **Theorem 1.** Let $H$ be a graph and $G$ be its replication graph. The following conditions are equivalent:
> - For each subset $S$ of the vertices of $H$, the chromatic number of the subgraph of $G$ induced by the replication cliques corresponding to the vertices from $S$ (denoted by $G[S]$) is at least $|S|$.
> - $G \to_R H$.

(Note: $a = (a_1, \dots, a_n) \in \mathbb{Z}_{\ge 1}^n$ encodes the orders of the $n$ replication cliques around $C_n$ or along $P_n$, so $|V(G)| = \sum_{i=1}^n a_i$.)

## Claimed Result

**DISPROVED (`FALSE`)** unconditionally at the very first unchecked value $n = 13$. See [PROOF.md](PROOF.md), [prove_p13.c](prove_p13.c), and [verify.py](verify.py).

- **Theorem 1 ($\rho_R(C_{13}) \le 57$):** The replication graph of $C_{13}$ with clique orders
  $$a = (7, 6, 4, 2, 6, 5, 3, 1, 4, 5, 7, 3, 4)$$
  has total order $\sum_{i=1}^{13} a_i = 57$ and satisfies $\omega(G[S]) \ge |S|$ (hence $\chi(G[S]) \ge |S|$) for **every** nonempty subset $S \subseteq V(C_{13})$ (all $2^{13} - 1 = 8,191$ subsets, including $S = V(C_{13})$ via $a_1 + a_2 = 13$). By Hall's theorem (Theorem 1 of `1201.5340`), $G \to_R C_{13}$, so $\rho_R(C_{13}) \le 57$.
- **Theorem 2 ($\rho_R(P_{13}) = 58$):** Confirmed both by `1201.5340` line 514 and by two independent self-contained exact branch-and-bound proofs (primary `prove_p13.c`, pure ISO C, `0` solutions `< 58` in `46,626,241` nodes; cross-check left-to-right solver `34,080,644` nodes), together with the explicit $58$-vertex witness $b = (1, 3, 5, 5, 5, 6, 3, 3, 6, 7, 2, 5, 7)$.
- **Corollary:** $\rho_R(C_{13}) \le 57 < 58 = \rho_R(P_{13})$, refuting $\rho_R(C_n) = \rho_R(P_n)$ for all $n \ge 6$.

**Non-claims:** We do not claim the exact value of $\rho_R(C_{13})$ (only $\rho_R(C_{13}) \le 57$ is proved and needed). The other two conjectures in `1201.5340` §5 (the exact formula for $\rho_R(P_n)$ at odd $n$, and $\rho_R(P_n) = 5n^2/16 + O(n)$) are **not** settled here.

## Gate 1 Novelty Receipt (pre-`mkdir`, `2026-12-20`)

- **arXiv version check:** `tools/arxiv_fetch.py abs 1201.5340 --no-cache` confirms `arXiv:1201.5340v1` (2012-01-25) is the sole version.
- **Local snapshot grep (`tools/novelty_grep.py`):** `"replication graph" "rainbow induced" "1201.5340"` → `0` lines across `0/196` files.
- **IsItSolved (`tools/isitsolved_watch.py query`):** `"replication graph"` → `2` unrelated reports (triple coverings on 32 points); `"rainbow induced"` → `0`.
- **GitHub API (`#1194`):**
  - `repositories`: `"1201.5340"` → `0`; `"replication graph" "rainbow"` → `0`.
  - `issues`: `"1201.5340"` → `0`; `"replication graph" "rainbow"` → `4`, all inspected and unrelated (`Q-T0NLY/copilot#1`, `1337isnot1337/solved-conjectures#1712` Bouchet, `j15marti/pnp#3`, `1024pix/pix-db-replication#112`).
- **Figshare POST / HexagonMath / Zenodo:**
  - `api.figshare.com/v2/articles/search` (POST): `"replication graph" "rainbow"` → `200`, `0` hits.
  - `hexagonmath.org/api/v1/works`: `"1201.5340"` → `200`, `total=0`; `"rainbow induced path replication"` → `200`, `total=0`.
  - `zenodo.org/api/records`: exact quoted `"Rainbow induced subgraphs in replication graphs"` → `200`, `total=0`.
- **arXiv live API:** `all:"1201.5340"` → `0`; `all:"rainbow induced" AND all:"replication"` → `1` (`1201.5340v1` itself).
- **OpenCitations / CrossRef / Web:**
  - `OC` `10.48550/arXiv.1201.5340` → `200`, `0` citers.
  - `CR` title query `"Rainbow induced subgraphs in replication graphs"` → `200`, top 5 unrelated (note no published journal VoR matched `1201.5340`).
  - `search_web` for `"1201.5340"` / `"Kisielewicz" "Szykuła" "replication graph"` / `"rho_R(C_n)" "rho_R(P_n)"` returned only `1201.5340` and its predecessor `arXiv:1105.3712` (*Fund. Inform.* 111(4):437–451, 2011), with no disproof of the cycle-vs-path conjecture.
- **Disclosed residuals for Gate 2/3:**
  - `OA` daily IP `HTTP 429`; `S2` `HTTP 429`.
  - Non-arXiv journal/conference papers citing Kisielewicz–Szykuła without mentioning `1201.5340` remain to be checked via `S2`/`OA` once rate limits clear.
