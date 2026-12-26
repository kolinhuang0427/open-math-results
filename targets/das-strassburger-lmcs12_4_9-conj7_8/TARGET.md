---
source: "Anupam Das and Lutz Straßburger, On linear rewriting systems for Boolean logic and some applications to proof theory, Logical Methods in Computer Science 12(4:9) (2016), pp. 1-27, Section 7, p. 19, Conjecture 7.8"
status: reported
outcome: proved
owner: audit-4
updated: "2026-12-26T05:37:00Z"
doi: "10.2168/LMCS-12(4:9)2016"
vor_url: "https://lmcs.episciences.org/2621"
vor_pdf_url: "https://lmcs.episciences.org/2621/pdf"
vor_pdf_sha256: "fb24617969eea0bebc0f1f04c04f0935ba222a8410e78afe83b1a036148b6762"
license: "CC BY-ND 2.0 (Creative Commons Attribution-NoDerivs License, http://creativecommons.org/licenses/by-nd/2.0/)"
identifiers: ["doi:10.2168/LMCS-12(4:9)2016", "lmcs:2621", "hal:hal-01422611"]
---

# Target: Conjecture 7.8 of Das & Straßburger (LMCS 2016)

## Exact Verbatim Statement

From Anupam Das and Lutz Straßburger, *On linear rewriting systems for Boolean logic and some applications to proof theory*, Logical Methods in Computer Science **12(4:9)** (2016), Section 7, p. 19:

> **Conjecture 7.8.** If $s \to t$ is sound, nontrivial, satisfies $(*)$ and $\#_\wedge(s) \le \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$.

## Ambient Setting and Definitions (Exact Source Conventions)

All definitions below follow Sections 2–7 of Das & Straßburger (2016):

- **Terms (Section 2, p. 4; Section 3, p. 6; Section 7, p. 17):** Section 7 restricts to **constant-free** linear terms over binary connectives $\wedge, \vee$. A term $u$ is *linear* if every variable occurring in $u$ occurs exactly once. Equivalence modulo associativity and commutativity of $\wedge$ and $\vee$ is denoted $=_{\mathrm{AC}}$ (Definition 2.3, p. 5). The relation web $W(u)$ (Definition 3.1, p. 6) is defined for constant-free, negation-free linear terms: its vertex set is $\mathrm{Var}(u)$, and each unordered pair $\{x, y\}$ is labelled by the least common connective ($\wedge$ or $\vee$) of $x$ and $y$ in $u$. Two constant-free, negation-free linear terms are AC-equivalent iff they have the same relation web (Proposition 3.5, p. 6).
- **Soundness (Definition 5.1, p. 10):** A linear rewrite rule $s \to t$ is *sound* (written $s \le t$) if for every truth assignment $\nu : X \to \{0, 1\}$, $s(\nu) \le t(\nu)$. Equivalently (Proposition 4.4), every minterm $S \in \mathrm{MIN}(s)$ contains a minterm $S' \in \mathrm{MIN}(t)$, or dually every maxterm $T \in \mathrm{MAX}(t)$ contains a maxterm $T' \in \mathrm{MAX}(s)$ (where a maxterm of $u$ is an inclusion-minimal subset $T \subseteq X$ such that assigning $0$ to $T$ and $1$ to $X \setminus T$ falsifies $u$, Definition 4.2, p. 7).
- **Nontriviality (Definition 5.4, p. 10; Proposition 5.7, p. 11):** On a variable set $X$, $s \to t$ is *trivial at $x \in X$* if for all $Y \subseteq X$, $s(Y \cup \{x\}) \le t(Y \setminus \{x\})$; equivalently (Proposition 5.7(3)), for every $T \in \mathrm{MAX}(t)$ there exists $T' \in \mathrm{MAX}(s)$ with $T' \subseteq T \setminus \{x\}$. It is *nontrivial* if it is not trivial at any $x \in X$. By Propositions 6.5–6.6 (p. 16), any constant-free nontrivial linear inference satisfies $\mathrm{Var}(s) = \mathrm{Var}(t)$, and if no variable appears with both polarities in the same term, every variable appears with the same polarity on both sides so renaming each negative variable $\bar{x} \mapsto x$ reduces immediately to the negation-free case.
- **Property $(*)$ (Section 7, p. 17):** Whenever $x \vee y$ in $W(s)$, we have $x \vee y$ in $W(t)$ (equivalently, every $\wedge$-edge of $W(t)$ is a $\wedge$-edge of $W(s)$).
- **Conjunction count $\#_\wedge(u)$ (Section 7, p. 19):** The number of binary $\wedge$ symbols occurring in the binary term $u$ (invariant under AC; for $n = |\mathrm{Var}(u)|$, $\#_\wedge(u) + \#_\vee(u) = n - 1$).
- **Switch rule $\mathsf{s}$ (Definition 6.2, p. 15; Section 7, p. 17):**
  $$\mathsf{s} : x \wedge (y \vee z) \to (x \wedge y) \vee z$$
  applied inside arbitrary positive contexts under substitution, modulo AC. The reflexive-transitive closure of $\to_\mathsf{s}$ modulo AC is denoted $\xrightarrow{*}_\mathsf{s}$ (Definition 2.3, p. 5).

## Result Proved

We prove a **strictly stronger** theorem in `PROOF.md`, resolving Conjecture 7.8 affirmatively and showing that hypothesis $(*)$ is redundant:

> **Main Theorem.** Let $s, t$ be constant-free, negation-free linear terms on a finite nonempty variable set $X$ such that $s \to t$ is sound and nontrivial. Then:
> 1. $\#_\wedge(s) \ge \#_\wedge(t)$;
> 2. If $\#_\wedge(s) = \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$ (modulo AC), and in particular $s \to t$ satisfies $(*)$.

Conjecture 7.8 follows immediately from (1) and (2).

## Verification

Exact-integer computational verification (exhaustive over all `MU(1)` CNFs for $m \le 3$, exhaustive over all constant-free negation-free linear terms for $n \le 5$, plus targeted non-switch, trivial, and deep $n \le 12$ tests) is implemented in [verify.py](verify.py).

## Scope and Non-Claims

- **Proved:** The Main Theorem (and hence Conjecture 7.8 of Das & Straßburger 2016) for all constant-free, negation-free linear terms $s, t$ on any finite nonempty variable set $X$ (and, via Propositions 6.5–6.6, for all constant-free linear terms in which no variable occurs with both polarities on the same side).
- **Not claimed:** Conjectures 7.9 and 7.10 of Das & Straßburger (2016) (characterization of medial and non-$(*)$/non-$(**)$ minimal rules) are **not** claimed or addressed here. Terms containing truth constants $\top, \bot$ or dual variable pairs $\{x, \bar{x}\}$ inside the same term are outside the constant-free negation-free setting of Section 7.
