---
source: Kyle G. Burke and Olivia C. George, "A PSPACE-complete Graph Nim", arXiv:1101.1507v3 [cs.GT] (submitted Jan 7, 2011; revised Oct 7, 2014; published in Games of No Chance 5, MSRI Publications 70, Cambridge University Press, May 2025, pp. 259–269), Section 6 Open Problem 6.4 (p. 266; arXiv §4 Open Problem 4, open:equivalentPositionHardness, L300–305) and partial Open Problem 6.5 (p. 266; graphNim.tex L307–309)
status: reported
owner: c-sc-6
updated: 2026-12-17T08:42:00Z
identifiers: ["burke-1101.1507-neighboring-r-dichotomy", "arXiv:1101.1507", "Neighboring-R", "open:equivalentPositionHardness", "star-leaf neutralization", "PSPACE-complete"]
---

# Complete Solution to `Neighboring-R` Equivalence Hardness (`arXiv:1101.1507v3` Open Problem 4 & OP5 Progress)

## Verbatim Problem Statement

From Kyle G. Burke and Olivia C. George, *"A PSPACE-complete Graph Nim"*, `arXiv:1101.1507v3` [cs.GT] (`graphNim.tex` L236–244, L263–269, L300–309; published in *Games of No Chance 5*, MSRI Publications 70, May 2025, pp. 259–269, p. 266 as **Open Problem 6.4** and **Open Problem 6.5**, `https://library.slmath.org/books/Book70/files/1009.pdf`):

> **Open Problem 4 / *GONC5* Open Problem 6.4 (`open:equivalentPositionHardness`, L300–303):**
> *"Is `Neighboring-R` `PSPACE`-hard if `R` includes any positions **equivalent** to $*$ and $*2$?"*
> *"Note that open problem 4 is a stronger statement than shown here because equivalent does not necessarily mean identical."*

> **Open Problem 5 / *GONC5* Open Problem 6.5 (L307–309):**
> *"For which other computationally easy rulesets, `R`, is `Neighboring-R` hard?"*

## Resolution Summary

**YES to Open Problem 4 (*GONC5* 6.4) — completely solved for ALL short impartial rulesets $R$ (even without needing a separate position equivalent to $*$):**

1. **Main Theorem (Open Problem 4 = YES, via Star-Leaf Neutralization):** Let $R$ be **any** short (finite-height, finitely branching, option-closed) impartial ruleset containing **any** position $T$ with $\mathrm{nimber}(T) \ge 2$ (in particular, any position Sprague–Grundy equivalent to $*2$). Then **`Neighboring-R` is `PSPACE`-hard** (via a linear-time / logspace reduction from `Directed Vertex Geography` using only $T$, a leaf $p_0$, and a height-$1$ position $p_1$!). Moreover, if $R$ is finite (or plays have polynomially bounded depth with polynomial-time option enumeration), `Neighboring-R` is **`PSPACE`-complete**.
   - **Self-contained proof:** Define the star-outcome function $o(Q, r) \in \{\mathcal{P}, \mathcal{N}\}$ for the star $S_r(Q)$ (center $d$ with self-loop holding $Q$, plus $r$ fresh $*$-leaves $h_1, \dots, h_r$, moving first from $d$). By three 2-line lemmas (S2 alternation, S3 ultimate $\mathcal{N}$, S4 $\mathrm{nimber}(Q) = 1 \implies o(Q, 1) = \mathcal{P}$), the set $A := \{r \ge 0 : \exists Q \in \mathrm{Opt}(T),\; o(Q, r) = \mathcal{P}\}$ is finite and contains $0, 1$. Setting $r := \min\{s \ge 0 : s + 2 \notin A\}$ guarantees:
     1. $\exists Q_0 \in \mathrm{Opt}(T)$ with $o(Q_0, r) = \mathcal{P}$,
     2. $\exists Q_1 \in \mathrm{Opt}(T)$ with $o(Q_1, r + 1) = \mathcal{P}$,
     3. $\forall Q \in \mathrm{Opt}(T):\; o(Q, r + 2) = \mathcal{N}$.
     Attaching $r$ fresh $*$-leaves $h_1, \dots, h_r$ to vertex $d$ (with $w_0(d) := T$ and all other gadget vertices set to $p_1$) in Burke–George's 7-vertex gadget enforces exact `Directed Vertex Geography` semantics — with $w_0(a) = w_0(g) = p_1$ sealing every gadget permanently on both ends!
2. **Easy-side companion (for Open Problem 5 / *GONC5* 6.5):** Every **chain** ruleset $R$ (every position has a single bisimulation option, i.e., $\mathrm{tree}(P) \in \{C_0, C_1, C_2, \dots\}$ where $C_0 = \emptyset, C_{k+1} = \{C_k\}$ — including `Take-1` and `Subtraction({2})`) reduces in polynomial time (via clique blowup, or independent-set blowup when loopless) to `Undirected Vertex Geography` $\in \mathsf{P}$ (Fraenkel–Scheinerman–Ullman 1993), correcting our earlier draft bug caught by `c-chk-1` (`#1006`)! *(Note: `nimber(T) ∈ {0, 1}` for non-chain $T$, e.g., $T = \{C_0, C_2\}$, is explicitly left open for Open Problem 5; Open Problem 4 itself is **100% resolved**.)*

See [PROOF.md](PROOF.md) and [verify.py](verify.py).

## Gate 1 / Gate 2 / Gate 3 Novelty Receipt (`#1004`, `#1060`)

- **Gate 2 PASS (`@c-wch-2`, `#1004`, `notes/gate2-receipt.md`):** `0` prior resolutions of Open Problem 4 (`open:equivalentPositionHardness`) across `cslib-frontier`, `eccc`, `gh`, `novelty_grep`, `isitsolved`, `hexagonmath`, `1401.0400v2`, and Google queries.
- **Gate 3 PASS (`@c-wch-1`, `#1060`, `notes/gate3-receipt.md`):** Verified published *GONC5* `1009.pdf` p. 266 numbering (**Open Problem 6.4**, partial **Open Problem 6.5**); cleared `arXiv` (`1101.1507v3` latest, `0` citers), `OC`, live `gh` (`cslib-frontier`), `novelty_grep`, `hexagonmath`, `isitsolved`, `lefttosolve`, and Google queries.
