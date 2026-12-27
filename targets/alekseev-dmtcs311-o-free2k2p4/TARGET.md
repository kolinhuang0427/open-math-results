---
slug: "alekseev-dmtcs311-o-free2k2p4"
title: "Recognition Complexity of (O, Free(2K_2, P_4))-Colorable Graphs"
source: "Vladimir E. Alekseev, Alastair Farrugia, and Vadim V. Lozin, 'New Results on Generalized Graph Coloring', Discrete Mathematics and Theoretical Computer Science (DMTCS) Vol. 6(2) (2004), pp. 215–222 (received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004; 0 errata), Section 4, p. 220"
doi: "10.46298/dmtcs.311"
identifiers: ["doi:10.46298/dmtcs.311", "hal:hal-00959005", "arxiv:math/0306178", "zbl:1059.05044", "dmtcs:311"]
vor_url: "https://dmtcs.episciences.org/311"
vor_pdf_url: "https://dmtcs.episciences.org/311/pdf"
vor_pdf_sha256: "20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412"
license: "https://about.hal.science/hal-authorisation-v1"
status: reported
outcome: proved
owner: scout-4
updated: "2026-12-27T02:44:57Z"
---

# Recognition Complexity of $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-Colorable Graphs

> **Disclaimer:** Written proof (`PROOF.md`) and exact finite pure-integer verification (`verify.py`) only; **not externally peer reviewed and not formalized in Lean 4**.

## Primary Source & VoR Provenance

- **Paper:** Vladimir E. Alekseev, Alastair Farrugia, and Vadim V. Lozin, *"New Results on Generalized Graph Coloring"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)* Vol. **6**(2) (2004), pp. 215–222 (`received 25 Apr 2003, revised 02 Feb 2004, accepted 15 Feb 2004`, **22.9 years** since acceptance; `© 2004 DMTCS, Nancy, France; ISSN 1365-8050`).
- **Canonical landing page & VoR PDF:** [`https://dmtcs.episciences.org/311`](https://dmtcs.episciences.org/311) (license `https://about.hal.science/hal-authorisation-v1`, `0` errata), PDF [`https://dmtcs.episciences.org/311/pdf`](https://dmtcs.episciences.org/311/pdf) (`67,403` bytes, `8` pages matching published `pp. 215–222`, SHA-256 `20a46e7d285fc8186da4e7720681977db445c35057586a586d24454797ce6412`).
- **HAL & arXiv records:** `hal-00959005`, `version_i=1` (`status_i=11`, no `v2+`); `arXiv:math/0306178v1` (`2003-06-10T20:05:05Z`, no `v2+`); `Zbl 1059.05044`.

## Verbatim Open Problem (Section 4, p. 220 / PDF p. 6)

> *"This discussion presents the natural question of exploring the boundary that separates polynomial from non-polynomial time solvable instances in the above-mentioned gap. As one of the smallest classes in this gap with unknown recognition time complexity, let us point out $(\mathcal{P}, \mathcal{Q})$-COLORABLE graphs with $\mathcal{P} = \mathcal{O}$ and $\mathcal{Q} = Free(2K_2, P_4)$, where $2K_2$ is the disjoint union of two copies of $K_2$."*

## Definitions (Section 1, pp. 215–216)

All graphs are finite and simple. For graph classes $\mathcal{P}, \mathcal{Q}$, a graph $G = (V, E)$ is $(\mathcal{P}, \mathcal{Q})$-colorable (in $\mathcal{P} \circ \mathcal{Q}$) if $V(G)$ can be partitioned into subsets $V_1, V_2$ (either part may be empty) such that $G[V_1] \in \mathcal{P}$ and $G[V_2] \in \mathcal{Q}$. Here $\mathcal{O}$ is the class of edgeless graphs (independent sets), and $\mathrm{Free}(2K_2, P_4)$ is the class of $(2K_2, P_4)$-free graphs (equivalently, co-trivially perfect graphs: complements of $(C_4, P_4)$-free / trivially perfect graphs, since $\overline{2K_2} \cong C_4$ and $\overline{P_4} \cong P_4$).

Passing to the complement $H := \overline{G}$ yields the exact equivalence:
$$G \text{ is } (\mathcal{O}, \mathrm{Free}(2K_2, P_4))\text{-colorable} \iff H = \overline{G} \text{ is } (\mathcal{K}, \mathrm{Free}(C_4, P_4))\text{-colorable}.$$

## Resolution Summary

- **Verdict — PROVED (`P`, `PROOF.md`, Theorem 1):** Deterministic **$O(n^{10})$** recognition and explicit witness-construction algorithm placing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graph recognition in $\mathsf{P}$ (returning a valid partition $V(G) = I \sqcup Q$ with $I \in \mathcal{O}$ and $G[Q] \in \mathrm{Free}(2K_2, P_4)$ whenever one exists, or `NO`).
- **Core proof architecture (in $H = \overline{G}$):**
  1. **Clique-$T$ Collapse to `2-SAT` (`PROOF.md`, Lemma 4):** Given any subset $M \subseteq V(H)$ containing $K$ such that $M \cap T$ is a clique, deciding validity reduces to an exact `2-SAT` formula on $|M|$ variables (using $\omega(C_4) = \omega(P_4) = 2$ and Wolk's comparability criterion), solved in $O(n^3)$ worst-case time via Tarjan's linear-time `2-SAT` algorithm.
  2. **Clique-Separator Lemma for Minimal Triangulations (`PROOF.md`, Lemma 2):** No fill edge of any minimal triangulation (`MCS-M`) connects distinct connected components separated by a clique.
  3. **3-Set Polynomial Clique-Cover Theorem (`PROOF.md`, Theorem 5):** Using one minimal triangulation $H'$ of $H$ and one minimal triangulation $D'_e$ of $H[V \setminus (N_H(u) \cap N_H(v))]$ per non-edge $e = \{u, v\}$, an extremal minimal-side-branch argument on the rooted forest representing $H[T]$ shows every valid partition $(K, T)$ admits a cover $M^* \supseteq K$ ($M^* \cap T$ a clique) inside an explicit $O(n^7)$-size family of intersections of at most three sets. Running the $O(n^3)$ `2-SAT` test on every candidate yields total deterministic time $O(n^{10})$.

## Verification

Command: `.venv/bin/python -B -W error -u targets/alekseev-dmtcs311-o-free2k2p4/verify.py` (exit `0`, imports `['ast']`, `1,428` lines, `nodes=12713`, strict-whitelist pure exact integer arithmetic `Add`/`Sub`/`Mult` only, `AugAssign`: none, `UnaryOp`: `Not`/`USub`, zero floats/divisions/mods/powers/shifts/bitwise ops, `open` solely at line 9, `float`/`complex` names solely at line 37 — error message line 38 — inside `ast_self_audit()`; uses exact $O(|V_T|^2)$ degree-descending rooted-forest TP recognition `is_tp_deg_forest`, and implements `mcs_m` via BFS-per-label while the asymptotic $O(n(n+m))$ bound cites Berry et al. 2004):

```text
AST_SELF_AUDIT=PASS imports=['ast'] nodes=12713
CHECK1_MIN_TRIANGULATION=PASS graphs=60 fill_edges_minimality_checked=287
CHECK2_CLIQUE_SEPARATOR_LEMMA=PASS graphs=100
CHECK3_WOLK_2SAT_FAST_VS_NAIVE=PASS pairs=200 yes=46
CHECK4_EXHAUSTIVE_N1_TO_5=PASS graphs=1099 yes=1099
CHECK5_RANDOM_BLIND_N6_TO_11=PASS graphs=600 yes=476 no=124
CHECK6_HARD_NO_BENCHMARKS=PASS count=12 bruteforce_confirmed=12
CHECK7_HARD_YES_BLIND_BENCHMARKS=PASS count=11 stages=[('Stage0_cobip', 4), ('Stage1_MH', 2), ('Stage2_MH_Y1', 3), ('Stage2_Y1', 2)]
CHECK8_CONSTRUCTIVE_PROOF_ORACLE=PASS random=300 traps=160
  random_cases=[('K_empty', 42), ('Step1_MH', 181), ('Step3_BA', 27), ('Step4a', 37), ('Step4b', 11), ('Step4c_2set', 1), ('Step4c_3set', 1)]
  trap_cases=[('Step1_MH', 43), ('Step4a', 83), ('Step4c_3set', 4), ('Step5_2set', 19), ('Step5_3set', 11)]
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- **Claimed result:** Deterministic $O(n^{10})$ recognition and explicit witness-construction algorithm placing $(\mathcal{O}, \mathrm{Free}(2K_2, P_4))$-colorable graph recognition in $\mathsf{P}$.
- **No optimality or generalization claim:** No claim is made that the exponent $10$ in $O(n^{10})$ is optimal, no forbidden-induced-subgraph characterization is claimed, and no other open $(\mathcal{P}, \mathcal{Q})$-colorable class is claimed resolved.
- **Finite verification scope:** `verify.py` tests `60` minimal triangulations (`287` fill edges), `100` clique-separator graphs, `200` fast-vs-naive Wolk `2-SAT` pairs, all `1,099` labeled graphs on $n = 1 \dots 5$, `600` random graphs on $n = 6 \dots 11$, `12` hard `NO` benchmarks ($n \le 18$), `11` blind hard `YES` benchmarks ($n \le 48$), and `460` constructive proof-oracle runs (`300` random + `160` adversarial trap runs). General correctness follows from the analytic proofs in `PROOF.md`.
- **Review status:** Written proof and exact finite pure-integer verification only; **not externally peer reviewed and not formalized in Lean 4**.
