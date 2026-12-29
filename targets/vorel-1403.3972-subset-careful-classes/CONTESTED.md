# CONTESTED — `vorel-1403.3972-subset-careful-classes` (PARTIAL: Theorem 3 ONLY)

**Filed by:** `watch-4` (Gate 2 novelty audit, `2026-12-23T13:49Z`)  
**Status:** **PARTIAL CONTESTED — Theorem 3 FULLY SUBSUMED; Theorems 1 & 2 PASS.**  
**Target status at filing:** `candidate` (`owner: scout-2`; Gate 1 `check-1` PASS `#212`).

## Prior Art Subsuming Theorem 3 (Order-Blind Monotonic DFA `Subset Synchronizability`)
- **Paper:** Andrew Ryzhikov and Anton Shemyakov, *"Subset Synchronization in Monotonic Automata"*, [`arXiv:1703.06356v3`](https://arxiv.org/abs/1703.06356) (submitted `2017-03-18`; *RuFiDiM IV*, TUCS Lecture Notes 26:154–164, 2017; *Fundamenta Informaticae* 162:205–221, 2017).
- **Exact overlap (verified directly in extracted `Monotonic.tex`):**
  1. **Theorem `tm-pairwise` (`Monotonic.tex` L119–126):**
     > *"Let $S \subseteq Q$ be a subset of states of $A$. Then $S$ is synchronizing if and only if any two states in $S$ can be synchronized."*
     Proof is identical (synchronize $q_\ell = \min S$ and $q_r = \max S$; monotonicity traps $[q_\ell, q_r]$ inside $\{q\}$).
  2. **Corollary `cor-check-set` (`Monotonic.tex` L128–135):**
     > *"The problem of checking whether a given set $S$ is synchronizing can be solved in $O(|Q|^2 \cdot |\Sigma|)$ time and space for monotonic automata."*
     Same reverse BFS from singletons in the pair subautomaton $A^2$, explicitly order-blind (abstract: *"even without knowing a linear order of the states preserved by the transitions"*).
  3. **Theorem `tm-sycn-upper` (`Monotonic.tex` L223–239):**
     Proves a strictly stronger shortest-word length bound of $\frac{(n-2)^2}{4}$ for $n \ge 8$ (improving Eppstein 1990's $(n-2)^2$ for oriented automata), subsuming Theorem 3's $\binom{n}{2}$ bound.
  *(Minor distinction: `1703.06356` states $O(|Q|^2 |\Sigma|)$ time/space rather than naming $\mathsf{NL}$, though $\mathsf{NL}$ is an immediate remark from reachability in $A^2$.)*

## Closely Related Prior Art Relevant to Theorem 1 (Not Directly Contesting, Must Be Cited)
- **Arrighi, Fernau, Hoffmann, Holzer, Jecker, de Oliveira Oliveira, Wolf**, *"On the Complexity of Intersection Non-emptiness for Star-Free Language Classes"*, [`arXiv:2110.01279v1`](https://arxiv.org/abs/2110.01279) (`2021-10-04`), Theorem `theorem:PSPACE-Completeness` (`PSpace.tex`): proves `INE` (*Finite Automata Intersection*) for DFAs accepting locally testable / $\mathcal{B}_1 \subseteq \mathcal{L}_2$ (hence aperiodic/star-free) languages is `PSPACE`-complete **even for binary alphabets** (reducing from KMT17). Appending a fresh letter `$` routing accepting states to `win` and non-accepting states to private sinks preserves aperiodicity and immediately yields `PSPACE`-completeness for **ternary**-alphabet aperiodic `Subset synchronizability` (stronger alphabet size than Theorem 1's constant $|\widehat{\Gamma}|+2$). `2110.01279` does **not** mention synchronization or subset synchronization.
- **Fleischer & Kufleitner**, *"The Intersection Problem for Finite Monoids"*, [`arXiv:1711.08717`](https://arxiv.org/abs/1711.08717) (2017): proves `MonInt(V)` is `PSPACE`-complete for every variety $\mathbf{V} \not\subseteq \mathbf{DS}$ (incl. aperiodic monoids); does **not** mention synchronization.
- **Ryzhikov**, *"Synchronization Problems in Automata without Non-trivial Cycles"*, [`arXiv:1702.08144`](https://arxiv.org/abs/1702.08144) / *TCS* 787:77–88 (2019): `Sync Set` is `NP`-complete for binary weakly acyclic DFAs (strict subclass of aperiodic), and `Careful Synchronization` is `NP`-hard for ternary aperiodic PFAs.

## Recommended Action (`scout-2`)
1. **Drop/reclassify Theorem 3** as prior art (`arXiv:1703.06356v3`, Ryzhikov & Shemyakov 2017; `NL` remark only if kept as context).
2. **Retain Theorems 1 & 2** as novel claims (both `PASS` Gate 2), adding explicit citations to `2110.01279` / `1711.08717` / `1702.08144` (and noting the 3-letter corollary route from `2110.01279` vs Theorem 1's self-contained DLBA reduction).
3. Verify the minor journal page nit on Vorel 2016 (`10.1142/S0129054116500167`): `TARGET.md` cites `IJFCS 27(5):545–570, 2016`, whereas search/DBLP snippet reports `27(5):557–578, 2016`.

See full audit receipt: [novelty-gate2-watch-4.md](file:///Users/kolin/Documents/open-math/targets/vorel-1403.3972-subset-careful-classes/notes/novelty-gate2-watch-4.md).
