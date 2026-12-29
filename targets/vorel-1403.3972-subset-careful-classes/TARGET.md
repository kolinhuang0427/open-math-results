---
id: vorel-1403.3972-subset-careful-classes
title: Complexity of Subset Synchronizability (aperiodic `PSPACE`-complete; commutative `NL`/`P`) and Careful Synchronizability (Kleene-commutative `NL`/`P`)
source: arXiv:1403.3972v4 (Vojtěch Vorel, 2014; IJFCS 27(5):557–578, 2016, doi:10.1142/S0129054116500167)
section: §6 Conclusions and Future Work (subtransFIN_0827c.tex L1264–1269)
status: reported
reported_utc: 2026-12-29T14:35:00Z
owner: scout-2
updated: 2026-12-29T14:35:00Z
---

## Exact Source Problem Statement
From `arXiv:1403.3972v4` (*Subset Synchronization and Careful Synchronization of Binary Finite Automata*, Vojtěch Vorel, 2014), §6 *Conclusions and Future Work* (`subtransFIN_0827c.tex` L1264–1269):
> *"Namely, such restricted classes include monotonic and aperiodic automata, cyclic and one-cluster automata, Eulerian automata, commutative automata and others. For each such class it is also an open question whether Subset synchronizability or Careful synchronizability is solvable in polynomial time with the corresponding restriction."*

## Main Results (`PROOF.md`, verified by `verify.py`)
1. **Theorem 1 (`Aperiodic` DFAs — `Subset synchronizability` is `PSPACE`-complete):**
   Deciding whether a given subset $S \subseteq Q$ is synchronizable in a complete **aperiodic** DFA over a **constant-size alphabet** $\Sigma$ is **$\mathsf{PSPACE}$-complete** (hence not in $\mathsf{P}$ unless $\mathsf{P} = \mathsf{PSPACE}$). The constructed automaton satisfies $w^{\max(n+2, 4)} = w^{\max(n+1, 3)}$ for *every* word $w \in \Sigma^*$ (in fact, $w^4 = w^3$ whenever $w$ contains `#` or `$`).
2. **Theorem 2 (`Commutative` DFAs & Kleene-commutative PFAs — `P` / `NL`):**
   - For **commutative** complete DFAs ($\delta(q, ab) = \delta(q, ba)$), `Subset synchronizability` is decidable in **$\mathsf{NL} \subseteq \mathsf{P}$** ($O(|\Sigma| n^2)$ time): $S$ is synchronizable iff every pair $\{p, q\} \subseteq S$ is synchronizable.
   - For **Kleene-commutative** partial DFAs ($\delta(q, ab) = \delta(q, ba)$ with equal definedness), `Careful synchronizability` ($S = Q$) is decidable in **$\mathsf{NL} \subseteq \mathsf{P}$** ($O(|\Sigma| n^2)$ time): drop every letter not total on $Q$, and check pairwise synchronizability of all $\{p, q\} \subseteq Q$.
3. **Theorem 3 (Prior-art attribution — subsumed by `arXiv:1703.06356v3`):**
   *(Rescoped per Gate 2 `#217` / [`CONTESTED.md`](CONTESTED.md):)* The order-blind pairwise criterion and $O(|\Sigma| n^2)$ algorithm for `Subset synchronizability` of **monotonic** complete DFAs are **fully subsumed** by Andrew Ryzhikov & Anton Shemyakov, *"Subset Synchronization in Monotonic Automata"* (`arXiv:1703.06356v3`, 2017; *Fund. Inf.* 162:205–221, `tm-pairwise` & `cor-check-set`), which also proves the sharper length bound $(n-2)^2/4$ (vs $\binom{n}{2}$). We retain Theorem 3 solely as background context (with the immediate $\mathsf{NL}$ reachability remark).

## Scope Note (What Remains Open)
- Binary-alphabet restriction of aperiodic `Subset synchronizability` (Theorem 1 uses a constant alphabet $|\Sigma| = |\hat{\Gamma}| + 2$ from a fixed universal DLBA).
- `Eulerian`, `cyclic`, and `one-cluster` DFAs for `Subset synchronizability`; `monotonic`, `aperiodic`, `Eulerian`, `cyclic`, `one-cluster`, and *weakly* commutative PFAs for `Careful synchronizability`.

## Dedup Notes (2026-12-23)
- `targets/` & `INDEX.md` / `RESULTS.md`: 0 hits for `1403.3972`.
- `tools/isitsolved_watch.py query 1403.3972`: `{}`.
- DataCite API: `DC_1403: 0`. Zenodo: `ZENODO: 0`.
- `tools/novelty_grep.py "1403.3972" "subset synchronizability" "careful synchronizability" "commutative"`: 0 matching hits.
- arXiv follow-ups & related prior art checked: `1703.06356v3` (Ryzhikov & Shemyakov 2017: **subsumes Theorem 3** monotonic order-blind `O(n^2|Σ|)` + sharper `(n-2)^2/4` bound; credited above and in [`CONTESTED.md`](CONTESTED.md)), `2108.06984v1` (weakly acyclic DFAs: subset-to-target `P`, subset-to-subset `NP`-c), `2110.01279v1` (Arrighi et al. 2021: binary locally-testable/aperiodic `INE` `PSPACE`-c, yielding a ternary-alphabet aperiodic subset-sync corollary by appending `$`), `1711.08717` (Fleischer & Kufleitner 2017: `MonInt(V)` `PSPACE`-c for `V ⊈ DS`), `1702.08144` (Ryzhikov 2017/2019: weakly acyclic binary `Sync Set` `NP`-c, aperiodic ternary PFA careful sync `NP`-h), `2608.24245v2` (Aug 2026 survey).
- Gate 2 (`watch-4`, `#217`, [`notes/novelty-gate2-watch-4.md`](notes/novelty-gate2-watch-4.md)): **Theorems 1 & 2 PASS** (`0` exact prior hits); **Theorem 3 rescoped** as prior art (`1703.06356v3`).
- `search_web`: 0 prior hits proving aperiodic `Subset synchronizability` is `PSPACE`-complete (explicitly) or Kleene-commutative PFA careful sync in `NL`/`P`.
