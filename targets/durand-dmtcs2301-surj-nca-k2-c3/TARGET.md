---
slug: durand-dmtcs2301-surj-nca-k2-c3
title: "Existence of a surjective 1D number-conserving cellular automaton in K_2 cap C_3"
status: reported
owner: scout-4
outcome: proved
updated: 2026-12-26T01:32:53Z
source: "Bruno Durand, Enrico Formenti, Aristide Grange, and Zsuzsanna Róka, 'Number conserving cellular automata: new results on decidability and dynamics', DMTCS proc. AB(DMCS) (2003), pp. 129-140, Section 5 (p. 138)"
doi: "10.46298/dmtcs.2301"
vor_url: "https://dmtcs.episciences.org/2301"
license: "https://about.hal.science/hal-authorisation-v1 (diamond-OA DMTCS proc. AB(DMCS); PDF p. 1 notice: 1365-8050 (c) 2003 DMTCS, Nancy, France)"
identifiers:
  - "doi:10.46298/dmtcs.2301"
  - "hal:hal-01183308v1"
  - "DMTCS-AB-DMCS-129-140"
  - "ISSN:1365-8050"
---

# Target: Existence of a Surjective 1D Number-Conserving Cellular Automaton in $K_2 \cap C_3$

## Source and Exact Verbatim Statement

From Bruno Durand, Enrico Formenti, Aristide Grange, and Zsuzsanna Róka, *"Number conserving cellular automata: new results on decidability and dynamics"*, *Discrete Mathematics and Theoretical Computer Science* (*DMTCS*) proc. **AB(DMCS)**, 2003, pp. 129–140 (`doi:10.46298/dmtcs.2301`, `hal-01183308v1`; VoR PDF: `https://dmtcs.episciences.org/2301/pdf`).

Definitions (Sections 2 and 4, pp. 130–136):
- A one-dimensional cellular automaton is a quadruple $A = (1, S, N, f)$ with finite state set $S = \{0, 1, \dots, s - 1\}$, neighborhood $N = (n_1, \dots, n_v) \in \mathbb{Z}^v$ of distinct offsets, and local rule $f : S^v \to S$; global map $A(c)(i) = f(c(i + n_1), \dots, c(i + n_v))$ on $C = S^{\mathbb{Z}}$ with metric $d(x, y) = 2^{-n}$ where $n = \inf\{i \ge 0 : x(i) \neq y(i) \text{ or } x(-i) \neq y(-i)\}$ (and $d(x, x) = 0$).
- Let $C_F$ be the set of finite configurations (finite support with quiescent state $0$). For $c \in C_F \setminus \{0^{\mathbb{Z}}\}$, $m(c) = \min\{i : c(i) \neq 0\}$, $M(c) = \max\{i : c(i) \neq 0\}$, and $\ell(c) = M(c) - m(c)$.
- $A$ is *number-conserving* (`FNC`, equivalent to `PNC` and `NC`) if $\sum_{i \in \mathbb{Z}} c(i) = \sum_{i \in \mathbb{Z}} A(c)(i)$ for all $c \in C_F$.
- $A$ is *surjective* if $A : C \to C$ is onto.
- $C_3$ (growing): $\exists c \in C_F$ such that $\sup_{t \in \mathbb{N}} \ell(A^t(c)) = \infty$.
- $K_2$ (Kůrka class 2): cellular automata with equicontinuity points, but not equicontinuous.

Section 5 (*Conclusion and open problems*, p. 138, verbatim excerpt):
> "A closer analysis of the content of the surjective subclasses lets one immediately see that in some cases they are 'almost' empty. For instance, the only known surjective NCA in class $K_1 \cap C_2$ is the identity rule. Moreover, in the case of surjective NCA in $K_2 \cap C_3$ we found no example at all."

## Outcome

**`proved` (explicit example exists: non-empty).**

We construct an explicit $4$-state ($S = \{0, 1, 2, 3\}$), radius-$6$ ($N = (-6, -5, \dots, 6)$) one-dimensional cellular automaton $A = I_{1,2} \circ I_{2,1}$ that is bijective on $S^{\mathbb{Z}}$ (hence surjective, with explicit radius-$6$ inverse $A^{-1} = I_{2,1} \circ I_{1,2}$), number-conserving (`FNC`, `PNC`, `NC`), satisfies $A(0^{\mathbb{Z}}) = 0^{\mathbb{Z}}$, belongs to $C_3$ ($\ell(A^t(c^{(0)})) = 2t + 6 \to \infty$), and belongs to $K_2$ (has blocking word $V = 3^{13}$ and equicontinuity point $3^{\mathbb{Z}}$, while $0^{\mathbb{Z}}$ is not an equicontinuity point).

See [PROOF.md](PROOF.md) for the complete self-contained proof and [verify.py](verify.py) for the zero-float exact verification script.

## Scope and Non-Claims

- Exhibits an explicit 1D surjective (in fact, bijective / reversible) number-conserving cellular automaton in $K_2 \cap C_3$ with $s = 4$ states and radius $r = 6$, resolving the question of whether the surjective subclass of $K_2 \cap C_3$ is empty.
- Does **not** claim minimality of $s = 4$ or $r = 6$ (e.g., existence for $s \le 3$ or $r \le 5$ is not settled here).
- Does **not** address whether there exists a *non-bijective* surjective NCA in $K_2 \cap C_3$, nor whether the identity is the only surjective NCA in $K_1 \cap C_2$, nor nonlinear conservation laws / Takesue's invariants.
- No formal proof-assistant development (e.g., Lean/Coq) is claimed; [verify.py](verify.py) checks exact finite domains, algebraic invariants, orbits, and mutation tests in pure integer arithmetic.
