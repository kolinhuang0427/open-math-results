---
id: zanuttini-jair1170-affine-relevance-poly
title: "Polynomial-Time Relevance of Abducibles for Affine Propositional Abduction (Zanuttini 2003)"
source: "Bruno Zanuttini, New Polynomial Classes for Logic-Based Abduction, Journal of Artificial Intelligence Research 19 (2003), pp. 1-10, Proposition 2 (p. 6) and Section 7 (p. 8)"
identifiers: ["doi:10.1613/jair.1170", "jair:10334", "arxiv:1106.5263"]
doi: "10.1613/jair.1170"
vor_url: "https://www.jair.org/index.php/jair/article/view/10334"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10334/24699"
license: "© 2003 AI Access Foundation and Morgan Kaufmann Publishers. All rights reserved. (JAIR diamond open access)"
submitted: "2002-10"
published: "2003-07"
status: reported
outcome: proved
owner: scout-4
updated: 2026-12-26T01:43:15Z
---

# Polynomial-Time Relevance of Abducibles for Affine Propositional Abduction

## Source Statement (Verbatim)

In *New Polynomial Classes for Logic-Based Abduction*, *Journal of Artificial Intelligence Research* **19** (2003), pp. 1–10 (`Submitted 10/02; published 7/03`), Zanuttini defines propositional abduction problems and best explanations (Section 3, p. 3):

> **Definition 2 (abduction problem)** A triple $\Pi = (\Sigma, \alpha, A)$ is called an *abduction problem* if $\Sigma$ and $\alpha$ are satisfiable propositional formulas and $A$ is a set of variables with $\mathit{Var}(\alpha), A \subseteq \mathit{Var}(\Sigma)$; $\Sigma$ is called the *knowledge base* of $\Pi$, $\alpha$ its *query* and $A$ its *set of abducibles*.
>
> **Definition 3 (hypothesis, explanation)** Let $\Pi = (\Sigma, \alpha, A)$ be an abduction problem. An *hypothesis* for $\Pi$ is a set of literals formed upon $A$ (seen as their conjunction), and an hypothesis $E$ for $\Pi$ is an *explanation* for $\Pi$ if $\Sigma \land E$ is satisfiable and $\Sigma \land E \models \alpha$. If no proper subconjunction of $E$ is an explanation for $\Pi$, $E$ is called a *best explanation* for $\Pi$.

In Section 6.1 (*Affine Formulas*, pp. 5–6), Zanuttini defines an affine formula as a finite conjunction of linear equations over $\mathbb{F}_2$ and proves:

> **Proposition 2** If $\Sigma$ is represented by an affine formula containing $k$ equations and $\alpha$ by a disjunction of $k'$ linear equations, and $A$ is a subset of $\mathit{Var}(\Sigma)$, then searching for a best explanation for $\Pi = (\Sigma, \alpha, A)$ can be done in time $O((k + k')((k + 1)^2 + |A|(k + k'))n)$.

In Section 7 (*Discussion and Perspectives*, p. 8), Zanuttini poses the relevance problem:

> Finally, problems of great interest are those of deciding the relevance or the necessity of an abducible (Eiter & Gottlob, 1995). An abducible $x$ is said to be *relevant* to an abduction problem $\Pi$ if there is at least one best explanation for $\Pi$ containing $x$ or $\neg x$, and *necessary* to $\Pi$ if all the best explanations for $\Pi$ contain $x$ or $\neg x$. It is easily seen that $x$ is necessary for $\Pi = (\Sigma, \alpha, A)$ if and only if $\Pi' = (\Sigma, \alpha, A \setminus \{x\})$ has no explanation, hence showing that polynomial restrictions for the search for explanations are polynomial as well for deciding the necessity of an hypothesis as soon as they are stable under the substitution of $A \setminus \{x\}$ for $A$, which is the case for all restrictions considered in this note. Contrastingly, we do not know of any such relation for relevance, and the study of this problem would also be of great interest.

## Result Summary

For the entire affine class of Proposition 2 ($\Sigma$ an affine formula of $k$ linear equations over $\mathbb{F}_2$ on $n$ variables $V$, $\alpha = \bigvee_{t=1}^{k'} \ell_t$ a disjunction of $k'$ linear equations over $\mathbb{F}_2$ on $V$, and $A \subseteq V$ with variable/signed-literal hypotheses), we give an exact algebraic characterization and a deterministic polynomial-time algorithm deciding whether an abducible $x_0 \in A$ is relevant to $\Pi = (\Sigma, \alpha, A)$ in time $O((k + k') n \min(k + k', n) + n^3)$ bit operations.

See [`PROOF.md`](PROOF.md) for the complete self-contained proof and [`verify.py`](verify.py) for the exact integer verification script.

## Scope and Non-Claims

- Covers **decision of relevance** (whether there exists a subset-minimal explanation containing $x_0$ or $\neg x_0$) for **all** instances of Zanuttini (2003) Proposition 2: arbitrary satisfiable affine $\Sigma$, arbitrary satisfiable disjunction $\alpha$ of $k'$ linear equations over $\mathbb{F}_2$ (which subsumes single linear equations, literals, variables, and clauses, and also permits contradictory or tautological disjuncts as long as $\alpha$ is satisfiable), and arbitrary $A \subseteq V$ with **signed** literal hypotheses (both $x$ and $\neg x$ permitted).
- Does **not** address relevance for the DNF classes in Zanuttini (2003) Propositions 4 and 5, nor does it establish a generic black-box reduction from relevance to best-explanation search across arbitrary logical fragments.
- Does **not** address the **positive-literal / conjunctive-query** setting (`ABD(Γ)` / `IsFacet(Γ)` over Post's lattice in Creignou–Zanuttini 2006, Nordh–Zanuttini 2008, or Schmidt–Maizia–Lagerkvist–Fichte 2025), where hypotheses are restricted to positive literals and queries are conjunctions of literals (under which affine abduction is `NP`-complete rather than in `P`).
- Does **not** address polynomial-time *construction* of a witness best explanation containing $x_0$ or $\neg x_0$ (only its existence and exact polynomial-time decision), nor counting/enumeration of all best explanations, nor the signed-literal-restricted hypothesis model where only one polarity of $x_0$ is allowed in $A$.
