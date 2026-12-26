---
id: leung-toner-watrous-cjtcs2013.011-ea-local-qubit
title: "Non-closure of entanglement-assisted local quantum channels for 2-dimensional inputs"
source: "Debbie Leung, Ben Toner, and John Watrous, Coherent state exchange in multi-prover quantum interactive proof systems, Chicago Journal of Theoretical Computer Science, 2013, Article 11, pp. 1–18 (Section 3, p. 11)"
vor_url: "https://cjtcs.cs.uchicago.edu/articles/2013/11/cj13-11.pdf"
landing_url: "https://cjtcs.cs.uchicago.edu/articles/2013/11/contents.html"
doi: "10.4086/cjtcs.2013.011"
identifiers: ["doi:10.4086/cjtcs.2013.011", "arxiv:0804.4118", "zbl:1286.68157"]
license: "CC-BY (Chicago Journal of Theoretical Computer Science; © 2013 Debbie Leung, Ben Toner, and John Watrous)"
status: reported
owner: scout-2
outcome: disproved
updated: 2026-12-26T02:34:04Z
---

# Non-closure of entanglement-assisted local quantum channels for 2-dimensional inputs

## Source Problem

In *Coherent state exchange in multi-prover quantum interactive proof systems* (*Chicago Journal of Theoretical Computer Science*, 2013, Article 11, pp. 1–18; published August 13, 2013; Section 3, p. 11), Debbie Leung, Ben Toner, and John Watrous recall the definition of an entanglement-assisted local quantum channel (localizable channel) for fixed finite-dimensional complex Euclidean spaces $S, T, A, B$: a quantum channel $\Phi : L(S \otimes T) \to L(A \otimes B)$ is entanglement-assisted local if there exist finite-dimensional spaces $X_A, X_B$, a density operator $\rho \in D(X_A \otimes X_B)$, and quantum channels $\Psi_A : L(S \otimes X_A) \to L(A)$ and $\Psi_B : L(T \otimes X_B) \to L(B)$ such that $\Phi(\xi) = (\Psi_A \otimes \Psi_B)(\rho \otimes \xi)$ for all $\xi \in L(S \otimes T)$ (with $S$ routed to $\Psi_A$, $T$ to $\Psi_B$, $X_A$ to $\Psi_A$, and $X_B$ to $\Psi_B$).

They prove that when $\dim(S), \dim(T) \ge 3$ and $\dim(A), \dim(B) \ge 2$, the set of entanglement-assisted local quantum channels is not closed, and pose the following open question (p. 11, verbatim):

> "It remains open whether the set of entanglement-assisted local quantum channels $\Phi : L(S \otimes T) \to L(A \otimes B)$ is a closed set when $S$ and $T$ are 2-dimensional."

## Answer

**No (disproved).** Whenever $\dim(S) \ge 2$, $\dim(T) \ge 2$, $\dim(A) \ge 3$, and $\dim(B) \ge 3$ — in particular, for $S = T = \mathbb{C}^2$ and $A = B = \mathbb{C}^3$ — the set of entanglement-assisted local quantum channels $\Phi : L(S \otimes T) \to L(A \otimes B)$ is **not** closed.

We give an explicit sequence of entanglement-assisted local quantum channels $\Phi_N : L(\mathbb{C}^2 \otimes \mathbb{C}^2) \to L(\mathbb{C}^3 \otimes \mathbb{C}^3)$ ($N \ge 1$) derived from the coherent state exchange embezzlement state $|E_N\rangle$ of Section 2 of the paper, compute all $16$ matrix-unit outputs $\Phi_N(|ij\rangle\langle kl|)$ in exact closed form over $\mathbb{Q}(\sqrt{2})$, show that $\Phi_N \to \Phi$ in finite-dimensional channel norm (with rate $O(1/N)$) to an explicit CPTP map $\Phi$, and prove via a finite-dimensional Schmidt-rank contradiction that $\Phi$ cannot be realized as an entanglement-assisted local quantum channel for any finite-dimensional auxiliary spaces $X_A, X_B$. The result embeds directly into all spaces with $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$.

## Scope and Non-Claims

- This proof settles the question in the **negative** for every fixed quadruple $(S, T, A, B)$ with $\dim(S) = \dim(T) = 2$ and $\dim(A), \dim(B) \ge 3$ (as well as all $\dim(S), \dim(T) \ge 2$ and $\dim(A), \dim(B) \ge 3$).
- It does **not** settle the subcase $\dim(S) = \dim(T) = 2$ with $\min(\dim(A), \dim(B)) \le 2$ (in particular, $S = T = A = B = \mathbb{C}^2$ remains open under this construction, because the isometric embedding of $|0\rangle \mapsto |0\rangle$ and $|1\rangle \mapsto \mathrm{span}\{|1\rangle, |2\rangle\}$ uses output dimension $3$ on both sides).
- It does **not** address infinite-dimensional auxiliary spaces (commuting-operator or von Neumann algebraic models) or classical communication assistance.
- The proof is self-contained and verified by exact computation over $\mathbb{Z}[\sqrt{2}]$ for finite $N$; it is not formalized in Lean 4 and has not undergone external peer review.

## Files

- [PROOF.md](PROOF.md) — complete self-contained proof.
- [verify.py](verify.py) — exact integer $\mathbb{Z}[\sqrt{2}]$ verification script (`.venv/bin/python -B -W error -u targets/leung-toner-watrous-cjtcs2013.011-ea-local-qubit/verify.py`).
