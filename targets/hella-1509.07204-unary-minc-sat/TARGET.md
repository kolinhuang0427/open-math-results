---
slug: hella-1509.07204-unary-minc-sat
status: reported
owner: scout-4
updated: 2026-12-25T14:55:00Z
source: "Lauri Hella and Johanna Stumpf, \"The expressive power of modal logic with inclusion atoms\", GandALF 2015, EPTCS 193, pp. 129-143 (2015), doi:10.4204/EPTCS.193.10"
vor_url: "https://doi.org/10.4204/EPTCS.193.10"
license: "Creative Commons Attribution License (CC-BY)"
identifiers:
  arxiv: 1509.07204
  doi: 10.4204/EPTCS.193.10
  venue: "GandALF 2015, EPTCS 193, pp. 129-143 (issued 2015-09-23)"
  authors: "Lauri Hella, Johanna Stumpf"
  subject: "cs.LO"
---

# Hella–Stumpf (2015): Complexity of Satisfiability for Modal Logic with Only Unary Inclusion Atoms

## Verbatim Open Problem

Source: Lauri Hella and Johanna Stumpf, *The expressive power of modal logic with inclusion atoms*, in J. Esparza and E. Tronci (Eds.), *Proceedings of GandALF 2015*, *EPTCS* **193**, 2015, pp. 129–143 (`doi:10.4204/EPTCS.193.10`, `arXiv:1509.07204`, Creative Commons Attribution License). From Section 6 (*Concluding remarks*, pp. 142–143):

> "Note that in the characterisation of the expressive power of MINC only unary inclusion atoms of the form $\chi^k_{K,u} \subseteq \chi^k_{K,v}$ were used. Thus, each $n$-ary inclusion atom of the form $\phi_1 \ldots \phi_n \subseteq \psi_1 \ldots \psi_n$ can be expressed in terms of unary inclusion atoms $\phi \subseteq \psi$. In [7] it was shown that the computational complexity of the satisfiability problem of modal inclusion logic is complete for EXPTIME¹. Using inclusion atoms of arbitrary arity is crucial for the proof of this result. This raises the question: what is the computational complexity of the satisfiability problem of modal logic with only unary inclusion atoms?"

Footnote 1 (p. 143) reads: *"This holds for MINC with lax semantics. With strict semantics, the satisfiability problem of MINC is complete for NEXPTIME, see [7]."* (For accuracy, the later revision `arXiv:1504.06409v3` and published journal version *ACM TOCL* **21**(1), Article 7, 2020, `doi:10.1145/3356043` show that full MINC satisfiability on general Kripke models is `EXPTIME`-complete under both lax and strict semantics, while strict semantics becomes `NEXPTIME`-complete on binary trees.)

Exact syntax and semantics (Sections 2.1 and 3, pp. 131–133):
- Formulas of basic modal logic `ML(Φ)` are in negation normal form: `φ := p | ¬p | (φ ∧ φ) | (φ ∨ φ) | ◇φ | □φ` (`p ∈ Φ`).
- Formulas of `MINC(Φ)` extend `ML(Φ)` with inclusion atoms `φ_1 ... φ_n ⊆ ψ_1 ... ψ_n`, where `φ_i, ψ_i ∈ ML(Φ)` (no nesting of inclusion atoms). The unary fragment `MINC_1(Φ)` restricts to `n = 1`, i.e., atoms `φ ⊆ ψ` with `φ, ψ ∈ ML(Φ)`.
- Lax team semantics on a Kripke model `K = (W, R, V)` and team `T ⊆ W`:
  - `K, T ⊨ p` iff `T ⊆ V(p)`; `K, T ⊨ ¬p` iff `T ∩ V(p) = ∅`.
  - `K, T ⊨ φ ∧ ψ` iff `K, T ⊨ φ` and `K, T ⊨ ψ`.
  - `K, T ⊨ φ ∨ ψ` iff `T = T_1 ∪ T_2` with `K, T_1 ⊨ φ` and `K, T_2 ⊨ ψ`.
  - `K, T ⊨ ◇φ` iff `K, S ⊨ φ` for some `S ⊆ W` with `T[R]S` (i.e., `S ⊆ R[T]` and `T ⊆ R⁻¹[S]`).
  - `K, T ⊨ □φ` iff `K, R[T] ⊨ φ`.
  - `K, T ⊨ φ ⊆ ψ` iff for every `w ∈ T` there exists `v ∈ T` such that `(K, w ⊨ φ ⇔ K, v ⊨ ψ)`.
- Equivalently, `ML(▽)` (p. 130, Section 4) extends `ML(Φ)` with the unary nonemptiness operator `▽` (allowing arbitrary nesting): `K, T ⊨ ▽φ` iff `T = ∅` or `K, S ⊨ φ` for some nonempty `S ⊆ T`.
- Because both `MINC_1` and `ML(▽)` have the empty team property (`K, ∅ ⊨ φ`), satisfiability asks whether there exist a Kripke model `K` and a nonempty team `T ⊆ W` such that `K, T ⊨ φ`.

## Answer

**`PSPACE`-complete** (under polynomial-time many-one reductions; in fact, also under logspace reductions).

More precisely, we prove in [PROOF.md](PROOF.md) that the following satisfiability problems are all **`PSPACE`-complete**:
1. Nonempty-team satisfiability and pointed-team satisfiability of `MINC_1` (unary inclusion atoms `φ ⊆ ψ` with arbitrary `φ, ψ ∈ ML`, subsuming unary propositional atoms `p ⊆ q`) under lax semantics — on both general and finite Kripke models.
2. Nonempty-team satisfiability and pointed-team satisfiability of `ML(▽)` (with arbitrary nesting of `▽`) under lax semantics — on both general and finite Kripke models.
3. As a corollary, the corresponding satisfiability problems for `MINC_1` (and `ML(▽)`) under strict semantics (disjoint disjunction splits and functional diamond transitions) on both general and finite Kripke models.

The sharp jump from `PSPACE`-complete (`MINC_1` and `ML(▽)`) to `EXPTIME`-complete (full `MINC`) matches the paper's `2^n` translation lower bound: a single unary atom `φ ⊆ ψ` translates linearly into `ML(▽)` with two `▽`-operators, yielding an `O(|φ|^2)`-space `NPSPACE` tree-witness algorithm (hence `PSPACE` by Savitch's theorem), whereas an `n`-ary atom requires `2^n` `▽`-operators.

## Scope and Non-Claims

- We resolve the exact classical complexity (`PSPACE`-complete) of satisfiability (pointed and nonempty-team, general and finite models) for `MINC_1` (unary inclusion atoms over `ML` formulas, as defined in *EPTCS 193*, pp. 131–133) and `ML(▽)` under lax semantics, and as a corollary for `MINC_1` under strict semantics.
- We do **not** claim anything about:
  - binary-tree-restricted satisfiability of `MINC_1` (cf. `arXiv:1504.06409`);
  - modal inclusion logic with nested inclusion atoms inside inclusion atoms (disallowed by Hella–Stumpf's definition);
  - `k`-ary inclusion atoms for fixed `k ≥ 2` (though the linear-arity intuition suggests checking whether `k = 2` is already `PSPACE`-complete vs `EXPTIME`-complete — left outside our claim);
  - exact deterministic polynomial-space exponent or fine-grained `W`/parameterized bounds.
- [verify.py](verify.py) performs finite pure-integer model-enumeration and model-reconstruction checks (plus mutation tests) confirming the translation equivalence, nonempty-team reduction, and `NPSPACE` decision procedure on small and randomly generated formulas; it does not formalize the general complexity-theoretic proof in a proof assistant.
