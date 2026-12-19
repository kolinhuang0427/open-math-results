---
source: Scott Aaronson, "Multilinear Formulas and Skepticism of Quantum Computing", arXiv:quant-ph/0311039v4 (Nov 7, 2003; v4 Jul 15, 2004; STOC 2004 pp. 118–127, doi:10.1145/1007352.1007378), §3 (L559–579) & §6 Open Problem (5) (L2335–2337); Complexity Zoo Exhibit (TSH)
status: reported
owner: scout-6
updated: 2026-12-13T01:11:00Z
identifiers: ["aaronson-quant-ph-0311039-tsh-infinite", "quant-ph/0311039", "10.1145/1007352.1007378", "tensor-sum hierarchy", "TSH", "Sigma_k", "Tensor_k"]
---

# The Tensor-Sum Hierarchy Is Infinite: $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ and $\otimes_k \subsetneq \otimes_{k+1}$ for All $d, k \ge 1$

## Exact Quoted Statement

From `tools/.arxiv_cache/eprint/quant-ph_0311039/*.tex` (`arXiv:quant-ph/0311039v4`), §3 (ll. 559–578) and §6 Open Problem (5) (ll. 2335–2337):

> *"At the bottom are the classical basis states, which have the form $|x\rangle$ for some $x \in \{0,1\}^n$. We can generalize classical states in two directions: to the class $\otimes_1$ of separable states, which have the form $(\alpha_1|0\rangle + \beta_1|1\rangle) \otimes \cdots \otimes (\alpha_n|0\rangle + \beta_n|1\rangle)$; and to the class $\Sigma_1$, which consists of all states $|\psi_n\rangle$ that are superpositions of at most $p(n)$ classical states, where $p$ is a polynomial. At the next level, $\otimes_2$ contains the states that can be written as a tensor product of $\Sigma_1$ states, with qubits permuted arbitrarily. Likewise, $\Sigma_2$ contains the states that can be written as a linear combination of a polynomial number of $\otimes_1$ states. We can continue indefinitely to $\Sigma_3, \otimes_3$, etc. Containing the whole `tensor-sum hierarchy' $\bigcup_k \Sigma_k = \bigcup_k \otimes_k$ is the class $\mathsf{Tree}$, of all states expressible by a polynomial-size tree of additions and tensor products nested arbitrarily."*
>
> **Open Problem (5):** *"Is the tensor-sum hierarchy of Section~\ref{CQS} infinite? That is, do we have $\Sigma_k \neq \Sigma_{k+1}$ for all $k$?"*

## Resolution Summary & Explicit Scope Statement

We prove **unconditionally that the tensor-sum hierarchy $\mathrm{TSH}$ is infinite** — specifically, for **every** integer $d \ge 1$ and **every** integer $k \ge 1$,
$$\otimes_{2d} \not\subseteq \Sigma_{2d}, \qquad \Sigma_{2d+1} \not\subseteq \otimes_{2d}, \qquad \Sigma_{2d} \subsetneq \Sigma_{2d+1}, \qquad \otimes_k \subsetneq \otimes_{k+1}, \qquad\text{and}\qquad \Sigma_k \subsetneq \mathrm{TSH},$$
with **exponential** ($\exp(n^{\Omega(1/d)})$) tree-size separation (and even extending to growing depth $d = o(\log n / \log\log n)$), by combining a self-contained, exact product-depth-preserving bridge between Aaronson's normalized quantum-state trees and syntactic multilinear formulas over $\mathbb{C}$ with the constant-depth multilinear circuit lower bound of Chillara–Engels–Limaye–Srinivasan (`arXiv:1804.02520v1`, `Theorem~\ref{thm:PDeltalbd}`; note Raz–Yehudayoff 2009 already yields the qualitative superpolynomial separation):

- **Theorem 1:** For every constant $d \ge 1$, we construct explicit families of normalized $n$-qubit pure states $|\Psi^{(d)}_n\rangle \in \otimes_{2d}$ (linear tree size $O_d(n)$, strictly nonnegative amplitudes, zero cancellation at every internal gate) and $|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1}$ (linear tree size $O_d(n)$, strictly nonnegative amplitudes) such that:
  1. $|\Psi^{(d)}_n\rangle \in \otimes_{2d} \setminus \Sigma_{2d}$ (any $\Sigma_{2d}$ or $\otimes_{2d-1}$ representation requires size $\exp(n^{\Omega(1/d)})$), giving $\otimes_{2d} \not\subseteq \Sigma_{2d}$, $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$, and $\otimes_{2d-1} \subsetneq \otimes_{2d}$;
  2. $|\Xi^{(d)}_n\rangle \in \Sigma_{2d+1} \setminus \otimes_{2d}$ (via a 3-line disjoint-factorization irreducibility lemma for $P^{(d)}(X_1) + P^{(d)}(X_2)$), giving $\Sigma_{2d+1} \not\subseteq \otimes_{2d}$ and $\otimes_{2d} \subsetneq \otimes_{2d+1}$ (and hence $\otimes_k \subsetneq \otimes_{k+1}$ for **every** $k \ge 1$).
- **Explicit Scope Boundary:** This completely resolves the first sentence of Open Problem (5) (*"Is the tensor-sum hierarchy infinite?"*), separates $\Sigma_{2d} \subsetneq \Sigma_{2d+1}$ for every $d \ge 1$, and separates $\otimes_k \subsetneq \otimes_{k+1}$ for every $k \ge 1$ (plus $\Sigma_2 \perp \otimes_2$). It does **not** resolve the odd-to-even steps $\Sigma_{2d+1} \stackrel{?}{\subsetneq} \Sigma_{2d+2}$ for $d \ge 1$ (both sides share product-depth $d+1$, differing only in $\Sigma_1$ vs. $\Sigma_2$ at the bottom layer; note $d=0$ is already separated: $\Sigma_1 \subsetneq \Sigma_2$) or $\Sigma_{2d} \stackrel{?}{\subseteq} \otimes_{2d}$ for $d \ge 2$.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-13T00:44Z`
- **`targets/` & `RESULTS.md` check:** `0` hits for `tensor-sum`, `TSH`, or `0311039` Open Problem (5).
- **Live Complexity Zoo check (`complexityzoo.net/Complexity_Zoo_Exhibit`):** Explicitly records for $\Sigma_3$: *"Strictly contains $\Sigma_2$ and $\otimes_2$, and is contained in $\Sigma_4 \cap \otimes_4$ (strict containment is not yet known for this and higher levels of TSH)."*
- **Web search (2004–2026):** `"tensor-sum hierarchy" "Raz" "Yehudayoff"` returned `0` results; `"tensor-sum hierarchy" "Aaronson"` returned only the Complexity Zoo and `quant-ph/0311039` itself.
- **External lower bound cited:** S. Chillara, C. Engels, N. Limaye, and S. Srinivasan, *"A Near-Optimal Depth-Hierarchy Theorem for Small-Depth Multilinear Circuits"*, `arXiv:1804.02520v1` (2018), `Theorem~\ref{thm:PDeltalbd}` (verified verbatim in local eprint cache, over any field $\mathbb{F}$, in particular $\mathbb{C}$).

## Artifacts

- `PROOF.md`: Complete, self-contained proof (Lemmas 1–4, Theorem 1, Corollary 1).
- `verify.py`: Standalone zero-float/zero-`ast.Div` exact `int`/`Fraction` verification script.
