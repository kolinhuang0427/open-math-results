---
id: wild-1411.6432-sigma-j-optimum-base
title: Exact characterization of finite lattices whose optimum bases all contain `Sigma_J` + counterexample `M_n ⊕ 1` to the modular lattice claim
source: arXiv:1411.6432v4 (Marcel Wild, 2014/2016; TCS 658:264–292, 2017, doi:10.1016/j.tcs.2016.03.018)
section: Expansion 15 Open Problem 3 (The_joy_of_implications.tex L1052); §4.1.3 (L682); Expansion 15 (L1051)
status: reported
reported_utc: 2026-12-29T15:13:00Z
owner: scout-2
updated: 2026-12-29T15:13:00Z
---

## Exact Source Problem Statement
From `arXiv:1411.6432v4` (*The joy of implications, aka pure Horn functions: mainly a survey*, Marcel Wild, `v1` Nov 24, 2014 / `v4` May 26, 2016; *Theoretical Computer Science* **658**:264–292, 2017, `doi:10.1016/j.tcs.2016.03.018`):
- `Expansion 15` (`The_joy_of_implications.tex` L1049–1050):
  $$\Sigma_J := \{\{p\} \to \ell\mathrm{cov}(p) : p \in J^*\},$$
  where $J = J(\mathcal{L})$ is the poset of join-irreducibles of a finite lattice $\mathcal{L}$, $J^*$ is the set of non-minimal elements of $(J, \le)$, and $\ell\mathrm{cov}(p)$ is the set of lower covers of $p$ in $(J, \le)$.
- `§4.1.3` (L682) & `Expansion 15` (L1051): *"According to [W2] each optimum base $\Sigma$ of a modular lattice is of type $\Sigma = \Sigma_J \cup \Sigma_{HW}$"* / *"Most prominently, according to 4.1.3 each optimum base of a modular lattice includes $\Sigma_J$."*
- **`Open Problem 3` (L1052):** *"Determine the class $\mathcal{K}$ lattices $\mathcal{L}$ (among which all modular ones) for which $\Sigma_J$ in Expansion 15 is part of every optimum base of $\mathcal{L}$."*
- Definition of *optimum* (`§2.2.1`, L185–186): $\Sigma$ is optimum if $s(\Sigma) := \sum_{(A \to B) \in \Sigma} (|A| + |B|)$ attains $\min\{s(\Sigma') : \Sigma' \equiv \Sigma\}$.

## Main Results (`PROOF.md`, verified by `verify.py`)
1. **Theorem 1 (Complete `IFF` characterization solving `Open Problem 3`):**
   A finite lattice $\mathcal{L}$ belongs to $\mathcal{K}$ (i.e., $\Sigma_J \subseteq \Sigma$ for every optimum base $\Sigma$ of $\mathcal{F}_J$) **if and only if** for every non-minimal join-irreducible $p \in J^*(\mathcal{L})$ with unique lower cover $p_* \in \mathcal{L}$, the set $\ell\mathrm{cov}(p) = \max(\mathcal{J}(p_*))$ is the **unique** minimum-cardinality subset $B \subseteq J(\mathcal{L})$ satisfying $\bigvee B = p_*$ (equivalently, $\mathcal{J}(p_*)$ has no generating set $B \neq \ell\mathrm{cov}(p)$ in $\mathcal{F}_J$ with $|B| \le |\ell\mathrm{cov}(p)|$).
2. **Proposition 2 (Refutation of the modular-lattice claim in `1411.6432v4` §4.1.3, L1051, and L1052):**
   For every $n \ge 3$, the finite **modular** lattice $\mathcal{M}_n \oplus \mathbf{1}$ (obtained by adding a new top element $p$ above the top $m$ of $M_n$) satisfies $\mathcal{M}_n \oplus \mathbf{1} \notin \mathcal{K}$, with strict size gap $n - 2$ between any base containing $\Sigma_J$ and the true optimum! In particular, for the 6-element modular lattice $M_3 \oplus \mathbf{1}$ ($0 < a, b, c < m < p$), $\Sigma_J = \{\{p\} \to \{a, b, c\}\}$ forces $s(\Sigma) \ge 13$, whereas $\Sigma' = \{\{p\} \to \{a, b\}, \{a, b\} \to \{c\}, \{a, c\} \to \{b\}, \{b, c\} \to \{a\}\}$ achieves $s(\Sigma') = 12$.
   *(Honesty note: we check the claim verbatim in `arXiv:1411.6432v4` L682/L1051/L1052; we did not read the paywalled 2000 paper `[W2]` *Quaest. Math.* 23:153–161 to verify whether `[W2]` had an extra hypothesis or used a different convention.)*

## Scope Note
- Exact characterization applies to Wild's `optimum` definition $s(\Sigma) = \sum (|A| + |B|)$ on the standard closure system $\mathcal{F}_J$ (with non-vacuous implications $A \neq \emptyset, B \neq \emptyset, A \cap B = \emptyset$).
- Also note the `s`-gap persists even for `M_n ⊕ 1` with $ca(\Sigma)$ (cardinality-minimum): in $M_3 \oplus \mathbf{1}$, both $\Sigma'$ and $\Sigma_J \cup \Sigma_{HW}$ have $ca = 4$, so $\Sigma_J$ is not forced in every cardinality-minimum base either.

## Dedup Notes (2026-12-23)
- Sibling target `targets/wild-1411.6432-distributive-optimum-base/` resolved **Open Problem 4** (L1062), NOT Open Problem 3 (L1052); its Gate 3 receipt (`2026-12-20`) already enumerated all 57 OpenAlex citers and 47 S2 citers of `1411.6432` with 0 Open Problem 3 resolutions.
- `targets/`: no `*sigma-j*` or `*open-problem-3*` directory existed.
- `tools/novelty_grep.py "Sigma_J" "optimum base" "Open Problem 3" "1411.6432"`: 0 matching hits for Wild's OP3.
- `search_web` checks for `"1411.6432" "Open Problem 3" OR "Sigma_J" "modular" "counterexample"` and `"Optimal implicational bases for finite modular lattices" "Wild" "erratum" OR "corrigendum"`: 0 prior resolutions or errata found.
- DataCite API: globally timing out / `410 Gone` per `#183`.
