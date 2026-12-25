---
id: pistore-vardi-jair1909-aeltl-2exptime
title: "2EXPTIME-Completeness of AE-LTL Planning for All Canonical Path Quantifiers Except E"
source: "Marco Pistore and Moshe Y. Vardi, 'The Planning Spectrum — One, Two, Three, Infinity', Journal of Artificial Intelligence Research 30 (2007) 101-132, Section 5.3 (p. 127)"
identifiers:
  - "doi:10.1613/jair.1909"
  - "jair:10512"
doi: "10.1613/jair.1909"
vor_url: "https://www.jair.org/index.php/jair/article/view/10512"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10512/25181"
license: "© 2007 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2005-10"
published: "2007-09"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-25T22:14:30Z
---

# 2EXPTIME-Completeness of AE-LTL Planning for All Canonical Path Quantifiers Except $E$

## Source Statement

In *The Planning Spectrum — One, Two, Three, Infinity*, Journal of Artificial Intelligence Research 30 (2007) 101–132 (Submitted 10/05; published 9/07), Section 5.3 (pp. 126–127), Pistore and Vardi prove:

- **Theorem 9 (p. 118):** Every finite or infinite path quantifier over $\{A, E\}$ is equivalent to one of the eight canonical path quantifiers
  $$A,\ E,\ AE,\ EA,\ AEA,\ EAE,\ (AE)^\omega,\ (EA)^\omega,$$
  ordered by implication as
  $$A \preceq AEA \preceq (AE)^\omega \preceq AE \preceq EAE \preceq E, \qquad A \preceq AEA \preceq EA \preceq (EA)^\omega \preceq EAE \preceq E.$$
- **Lemma 19 (p. 126):** For any fixed planning domain $D$, planning for an AE-LTL goal $g = \alpha.\phi$ can be decided in time $2^{2^{O(|\phi|)}}$.
- **Theorem 20 (pp. 126–127):** Planning for $A.\phi$ is `2EXPTIME`-complete (by reduction from LTL realizability, Pnueli & Rosner 1990), while planning for $E.\phi$ is `PSPACE`-complete (by reduction to LTL model checking, Sistla & Clarke 1985).

Immediately following this remark (p. 127), they state the conjecture:

> We conjecture that, for all the canonical path quantifiers $\alpha$ except $E$, the doubly exponential bound of Theorem 20 is tight.

## Outcome

**Yes (proved).** For every canonical path quantifier
$$\alpha \in \{A,\ AE,\ EA,\ AEA,\ EAE,\ (AE)^\omega,\ (EA)^\omega\},$$
the AE-LTL planning problem for goals of the form $\alpha.\phi$ is `2EXPTIME`-complete (matching the $2^{2^{O(|\phi|)}}$ upper bound of Lemma 19).

The proof has two self-contained parts:

1. **Safety Collapse + Reset Reduction (`Safety-LTL` realizability $\le_m^p$ $\alpha.\psi$ planning for all 7 $\alpha \ne E$ simultaneously).** For any safety formula $\phi$ ($\neg\phi$ in `coSafety-LTL` = $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ in NNF) over a turn-based domain $D$ (such as Theorem 20's domain $D = \{\mathrm{init}\} \cup (\Sigma \times \{p, e\})$, or the fixed 5-state binary domain $D_{\mathrm{bin}}$ with $\Sigma = \{0, 1\}$), let $D'$ add one state `reset` labeled by a fresh proposition $r$, accessible nondeterministically from every environment state $(\sigma, e)$ and deterministically transitioning to `init`. Define the linear-size `coSafety-LTL` formula $b_r(\theta)$ asserting that $\theta$ has a finite witness strictly before the next $r$, and set
   $$\psi := \neg b_r(\neg\phi) \land \mathbf{G}(r \to \mathbf{X}\neg b_r(\neg\phi)).$$
   Because $\psi$ defines a safety language, Theorem 9 collapses the seven non-$E$ quantifiers to just two equivalence classes on every tree:
   $$A.\psi \equiv AEA.\psi \equiv (AE)^\omega.\psi \equiv AE.\psi \implies EA.\psi \equiv (EA)^\omega.\psi \equiv EAE.\psi.$$
   We prove $(D, A.\phi)$ is solvable $\implies (D', A.\psi)$ is solvable (follow the plan on the suffix after the last `reset`), and $(D', EA.\psi)$ is solvable $\implies (D, A.\phi)$ is solvable (extend the winning prefix of $EA.\psi$ by at most $2$ steps to `reset`, then restrict to `reset`-free suffixes after `reset · init`). Hence all seven problems are equivalent on $(D', \alpha.\psi)$ and equivalent to $(D, A.\phi)$.
2. **Self-Contained `2EXPTIME`-Hardness on a Fixed 6-State Domain $D'_{\mathrm{bin}}$.** Inspired by the `2EXPTIME`-completeness of `Safety-LTL` realizability over infinite traces (Artale, Geatti, Gigante, Mazzullo & Montanari, AAAI 2023 / arXiv:2211.14913v2, Theorem 6) and Chandra–Kozen–Stockmeyer (1981), we give a completely self-contained polynomial-time reduction from an `AEXPSPACE` (= `2EXPTIME`) alternating Turing machine $M$ on input $x$ to a `Safety-LTL` goal $\phi_{M, x}$ on the fixed 5-state binary domain $D_{\mathrm{bin}}$ (yielding a fixed 6-state domain $D'_{\mathrm{bin}}$ over 3 atomic propositions $\{p_0, p_1, p_2\}$ and 3 actions $\{0, 1, e\}$), using Manchester-encoded frames with self-synchronizing delimiter `01110`, a binary row counter modulo $m = 2^k$, and a Saboteur-chosen `mark` bit enforcing horizontal adjacency without lookahead. In this encoding, the planner (Player $P$) plays Saboteur (emitting only framing, counter, a 1-bit universal choice $d_i$, and `mark`), while nondeterminism (Player $E$) plays Constructor (writing all tiles of the tableau), avoiding any illegal-move asymmetry for Saboteur.

## Files

- [PROOF.md](PROOF.md) — complete proof: Safety Collapse Lemma, $b_r$ reduction theorem (forward and backward), self-contained `AEXPSPACE` $\to$ `Safety-LTL` reduction on fixed 5-state $D_{\mathrm{bin}}$ (yielding fixed 6-state $D'_{\mathrm{bin}}$), polynomial size bound, and remark on the `E` drop to `PSPACE`.
- [verify.py](verify.py) — standalone pure-integer verifier (zero floats, AST self-audit) checking: (1) $b_r(\theta)$ semantics, witness-locality, linearity, and syntactic safety of $\psi$ over NNF $\mathrm{LTL}[\mathbf{X}, \mathbf{U}]$ formulas; (2) Safety Collapse equivalences and strict $A \prec EA \prec E$ separations across all 8 canonical quantifiers on finite-state trees; (3) exact winning-strategy equivalence $(D, A.\phi) \iff (D', \alpha.\psi)$ for all 7 $\alpha \ne E$ on turn-based game instances (plus $E$-separation); (4) exact framing non-overlap (`01110` + Manchester payloads), 6-state proposition encoding, binary increment/bound formulas, and concrete ATM-style tableau plays verifying `p_err`, `e_wins`, `θ`, and `b_r(θ)` with and without `reset`.
- [notes/novelty-scout-1.md](notes/novelty-scout-1.md) — novelty check notes.

## Scope and Non-Claims

- In the exact convention of Theorem 20 (pp. 126–127) and Lemma 19 (p. 126) of Pistore & Vardi (2007), the upper bound $2^{2^{O(|\phi|)}}$ holds for every fixed planning domain $D$, and the matching `2EXPTIME`-hardness lower bound means there exists a fixed planning domain $D'$ (in fact the 6-state domain $D'_{\mathrm{bin}}$ with 3 actions $\{0, 1, e\}$, and more generally Theorem 20's domain $D$ augmented with one `reset` state for any $|\Sigma| \ge 2$) on which planning for $\alpha.\phi$ is `2EXPTIME`-hard for every canonical $\alpha \ne E$. Obviously, degenerate domains (e.g., a 1-state deterministic self-loop) collapse to `PSPACE`-complete (or simpler) for all $\alpha$, just as in Theorem 20 itself.
- The hardness proof uses full LTL (in fact, `Safety-LTL` = $\mathrm{LTL}[\mathbf{X}, \mathbf{R}]$ in NNF) as the inner formula $\phi$; it does not claim `2EXPTIME`-hardness for restricted inner-formula classes such as reachability $\mathbf{F}\,q$ or maintainability $\mathbf{G}\,q$ (Section 6 of the paper).
- The open question mentioned in Section 5.3 (p. 127) on the complexity of *model checking* `(AE)^ω.ϕ` and `(EA)^ω.ϕ` is a separate problem and is **not** addressed here.
- Our `AEXPSPACE` $\to$ `Safety-LTL` construction is self-contained and does **not** rely on the proof details of Theorem 8 in the erratum of Artale et al. (arXiv:2211.14913v2), where Saboteur's illegal tile moves are not given an explicit winning disjunct; by letting Saboteur emit only an unconstrained choice bit $d_i \in \{0, 1\}$ per column while Constructor writes the tableau, every bit move of Saboteur is legal by construction.
