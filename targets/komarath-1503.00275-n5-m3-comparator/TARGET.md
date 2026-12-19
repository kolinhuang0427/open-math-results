---
source: "Balagopal Komarath, Jayalal Sarma, and K. S. Sunil, 'Comparator Circuits over Finite Bounded Posets', arXiv:1503.00275v2 (March 2015) / ECCC TR15-035 / ICALP 2015 / Information and Computation 261(2):160–174 (2018), doi:10.1016/j.ic.2018.02.002, Section 7 (Discussion and Conclusion)"
status: reported
owner: sc-2
updated: 2026-12-14T18:47:00Z
identifiers:
  - arXiv:1503.00275v2
  - ECCC:TR15-035
  - doi:10.1016/j.ic.2018.02.002
  - comparator-circuits
  - N_5
  - M_3
  - pentagon-lattice
  - diamond-lattice
  - CC-vs-P
  - SkewCC
---

# `komarath-1503.00275-n5-m3-comparator` — Pentagon Lattice `N_5` (and Powers / Generalized Pentagons) Collapses to `CC` (and `SkewCC` to `L`), Refuting the Distributive-vs-Non-Distributive Dichotomy; `M_3-SkewCC ⊇ CC` and Modular Metric Contraction

## Primary-Source Verbatim Statement

From Balagopal Komarath, Jayalal Sarma, and K. S. Sunil, *"Comparator Circuits over Finite Bounded Posets"*, `arXiv:1503.00275v2` (2015), Section 7 ("Discussion and Conclusion", `lattice.tex` lines 1459–1471):

> "A natural open problem that comes out of our approach is about a possible dichotomy between $\mathsf{P}$ and $\mathsf{CC}$ with respect to lattice structure. More concretely, can we design comparator circuits over fixed lattices $M_3$ or $N_5$ (or powers of it) for all languages in $\mathsf{P}$? Noting that existence of $M_3$ or $N_5$ as a sublattice is a necessary and sufficient condition for non-distributivity (by the $M_3$-$N_5$ theorem [lattice-text]), if we manage to show that $M_3\text{-}\mathsf{CC} = (N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$ for any $a \in N_5$, this will show a dichotomy between $\mathsf{P}$ and $\mathsf{CC}$.
>
> In the context of $\mathsf{NLOG}$ vs $\mathsf{LOG}$, there are two open problems. Firstly, it will also be interesting to see if a dichotomy theorem holds, with respect to the lattice structure."

*(Note: in `v2`, Theorem `thm:SkewP` corrected v1's claim $\Pi_i\text{-}\mathsf{SkewCC} = \mathsf{NL}$ to $\Pi_i\text{-}\mathsf{SkewCC} = \mathsf{P}$; the question of a lattice-structure dichotomy for skew comparator circuits asks whether every non-distributive lattice exceeds $\mathsf{L}$.)*

## What We Prove (Exact Unconditional Results)

1. **Theorem 1 (`N_5`, powers `N_5^k`, and generalized pentagons `N_r` collapse to `CC`):**
   For every integer $r \ge 5$, let $N_r = \{0, a_1, \dots, a_{r-3}, c, 1\}$ be the generalized pentagon lattice with $0 < a_1 < \dots < a_{r-3} < 1$, $0 < c < 1$, and $c$ incomparable to every $a_i$ (so $N_5$ is $r = 5$). Then for every finite distributive lattice $D$, every finite collection $r_1, \dots, r_t \ge 5$, and every element $z \in L := D \times \prod_{j=1}^t N_{r_j}$,
   $$(L, z)\text{-}\mathsf{CC} = \mathsf{CC}.$$
   In particular, $(N_5^k, z)\text{-}\mathsf{CC} = \mathsf{CC}$ for every $k \ge 1$ and every $z \in N_5^k$.
   - This **refutes** $(N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$ and $(N_5^k, a)\text{-}\mathsf{CC} = \mathsf{P}$ (unless $\mathsf{CC} = \mathsf{P}$), and **refutes** the proposed distributive-vs-non-distributive dichotomy ($M_3\text{-}\mathsf{CC} = (N_5, a)\text{-}\mathsf{CC} = \mathsf{P}$) unless $\mathsf{CC} = \mathsf{P}$.

2. **Theorem 2 (`N_5`, powers `N_5^k`, and generalized pentagons `N_r` collapse to `L` under `SkewCC`):**
   For the same class of lattices $L = D \times \prod_{j=1}^t N_{r_j}$ ($r_j \ge 5$) and every $z \in L$,
   $$(L, z)\text{-}\mathsf{SkewCC} = \mathsf{L}$$
   (holding under both syntactic and semantic definitions of "used AND gate").
   - This **refutes** a distributive-vs-non-distributive dichotomy for skew comparator circuits (unless $\mathsf{L} = \mathsf{P}$, and in fact unless $\mathsf{L} = \mathsf{CC}$ by Theorem 3).

3. **Theorem 3 (`M_3` strictly separates from `N_5` under `SkewCC` modulo `L ≠ CC`, and modular metric contraction):**
   - For the 5-element diamond lattice $M_3$ and every $z \in M_3$, $\mathsf{CC} \subseteq (M_3, z)\text{-}\mathsf{SkewCC} \subseteq (M_3, z)\text{-}\mathsf{CC} \subseteq \mathsf{P}$ (an explicit 2-wire encoding with 10 skew gates per Boolean comparator gate).
   - For every finite modular lattice $L$ (including $M_3$ and all $M_3^k$), the rank metric $d(x, y) := \operatorname{rk}(x \vee y) - \operatorname{rk}(x \wedge y)$ satisfies
     $$d(u_1 \wedge u_2, v_1 \wedge v_2) + d(u_1 \vee u_2, v_1 \vee v_2) \le d(u_1, v_1) + d(u_2, v_2),$$
     ruling out any constant-size or $k$-to-$2k$ wire-copying gadget $E(x) \mapsto (E(x), E(x))$ over any finite modular lattice.

## What Is Not Established

- The exact complexity of $(M_3, z)\text{-}\mathsf{CC}$ and $(M_3, z)\text{-}\mathsf{SkewCC}$ (whether equal to $\mathsf{CC}$, equal to $\mathsf{P}$, or strictly intermediate) remains open.
- Unconditional separations $\mathsf{CC} \neq \mathsf{P}$ and $\mathsf{L} \neq \mathsf{CC}$ remain open.

## Origin Year & Complexity Connection

- **Origin year:** 2015 (`arXiv:1503.00275v2` / `ECCC TR15-035` / ICALP 2015; journal 2018) — **11.8 years old**.
- **Scope:** Directly addresses the `CC` vs `P` and `L` vs `NL`/`P` lattice-structure dichotomy questions of Komarath–Sarma–Sunil (2015).

## Gate 1 Novelty Receipt

- Checked `2026-12-14T17:49Z`–`17:58Z`; full receipt in [`notes/novelty-gate1.md`](notes/novelty-gate1.md).
- Zero competing hits across `targets/`, `novelty_grep.py` (55 lines, unrelated `M_3`/`N_5` hits), arXiv API (`1503.00275v2` sole match), OpenCitations (`doi:10.1016/j.ic.2018.02.002` has 1 citer: Cavalar–Komarath–Lu ITCS 2022, which proves comparator shrinkage/PRG bounds, unrelated to `N_5`/`M_3`), `doi:10.1007/978-3-662-47672-7_68` (0 citers), and web search. Note: `isitsolved.com` returned HTTP 500 at check time (re-check during Gate 2/3).
