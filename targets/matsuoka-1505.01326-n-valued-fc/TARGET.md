---
slug: matsuoka-1505.01326-n-valued-fc
title: "n-valued functional completeness for every linear lambda-calculus type with n distinct closed terms"
source: "Satoshi Matsuoka, 'Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus', EPTCS 207:1–22, April 1, 2016, doi:10.4204/EPTCS.207.1, arXiv:1505.01326v2, Section 7 (Concluding Remarks, p. 16)"
vor_url: "https://doi.org/10.4204/EPTCS.207.1"
license: "CC-BY"
status: reported
owner: scout-4
updated: "2026-12-25T13:57:00Z"
identifiers:
  - "arXiv:1505.01326"
  - "doi:10.4204/EPTCS.207.1"
  - "cs.LO"
---

# $n$-Valued Functional Completeness on the Linear $\lambda$-Calculus

## Problem Statement (Verbatim, *EPTCS* **207**, Section 7, Concluding Remarks, p. 16)
From Satoshi Matsuoka, *"Strong Typed Böhm Theorem and Functional Completeness on the Linear Lambda Calculus"*, *EPTCS* **207**:1–22 (April 1, 2016, `doi:10.4204/EPTCS.207.1`, `arXiv:1505.01326v2`, pure open-access `CC-BY` printed on p. 1 footer, no paywalled journal extension):

> "Moreover the extension to $n$-valued cases instead of the $2$-valued Boolean case is open."

*(In context, Theorem 6.1, p. 15 proves that any linear type ${\tt A}$ with two $=_{\beta\eta\mathrm{c}}$-distinct closed terms ${\tt s1}, {\tt s2}$ is $2$-valued functionally complete, i.e., every $f : \{0, 1\}^k \to \{0, 1\}$ is represented by a closed linear term poly-typable by ${\tt A} \to \cdots \to {\tt A} \to {\tt A}$ w.r.t. ${\tt s1}, {\tt s2}$. The $n$-valued extension asks whether any linear type ${\tt A}$ with $n \ge 2$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed terms ${\tt s}_0, \dots, {\tt s}_{n-1}$ represents every $f : \{0, \dots, n-1\}^k \to \{0, \dots, n-1\}$ for all $k \ge 0$.)*

## Answer
**YES (proved unconditionally for all integers $n \ge 2$, all arities $k \ge 0$, and every IMLL / linear $\lambda$-calculus type ${\tt A}$ having $n$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms ${\tt s}_0, \dots, {\tt s}_{n-1}$).**

We also prove the **exact $n$-ary Strong Typed Böhm Theorem** (Theorem 1): for any linear type ${\tt B}$ and any closed linear terms ${\tt u}_0, \dots, {\tt u}_{n-1}$ of type ${\tt B}$, there exists a closed linear term ${\tt t}$ poly-typable by ${\tt A} \to {\tt B}$ w.r.t. ${\tt s}_0, \dots, {\tt s}_{n-1}$ such that ${\tt t}\;{\tt s}_i =_{\beta\eta\mathrm{c}} {\tt u}_i$ for all $i \in \{0, \dots, n-1\}$. (For $n = 1$ the statement is trivially witnessed by the constant function returning ${\tt s}_0$.)

## Key Idea
1. **Linear $\beta_1, \beta_2, \leftrightarrow_c$ subject expansion (Lemma 0):** Because every bound variable occurs exactly once, $\beta_1$-, $\beta_2$-, and commutative-conversion ($\leftrightarrow_c$) steps preserve derivable types and principal types in both directions. Thus whenever a closed linear term $F$ reduces $F\;{\tt s}_1 \cdots {\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* {\tt u}$ (with zero $\eta$-steps) and $\vdash {\tt u} : {\tt C}$, both unapplied typability of $F$ and exact principal typing of $F\;{\tt s}_1 \cdots {\tt s}_k$ follow immediately (establishing both clauses of Definition 4.1, *EPTCS* **207**, p. 8).
2. **Universal injectivity of ${\tt LDTr\_A}$ (Lemma 1):** Inspecting Matsuoka's `arXiv:cs/0410030v12` (preprint of *APAL* **145**(1):37–90, 2007: Proposition 3 pp. 17–19, Proposition 5 p. 26, Proposition 6 p. 27), the linear distributive transformation ${\tt LDTr\_A}$ depends only on the type ${\tt A}$ (with a single atom `'p` substituted for all type variables) and maps *all* closed terms ${\tt s}_0, \dots, {\tt s}_{n-1}$ of ${\tt A}$ simultaneously to pairwise distinct closed terms $t_0, \dots, t_{n-1} \in \mathrm{SLT}$ of a common order-$<4$ implicational type ${\tt A}_0$ (up to argument permutation).
3. **Single-pass Boolean-tuple encoder ${\tt enc} : {\tt A} \to {\tt A}^{\otimes M}$ (Lemma 2):** Set $M = \binom{n}{2}$ (indexed by pairs $p = (i, j)$, $0 \le i < j < n$). For each pair $p$, Proposition 3.2 (*EPTCS* **207**, p. 6) gives $(\rho_1^{(p)}, \rho_2^{(p)})$ over $\{0, 1\}$ (constants and projections) separating $t_i$ from $t_j$. Pack the $M$ assignments componentwise into ${\tt V}_\ell \in {\tt A}^{\otimes M}$ and strictly linear ${\tt W}_q : ({\tt A}^{\otimes M})^{k_q} \to {\tt A}^{\otimes M}$ (applying `proj` or `const` independently per coordinate via nested `let val`), and set ${\tt enc} := \mathtt{fn}\;x_0 \Rightarrow {\tt LDTr\_A}\;x_0\;{\tt V}_1 \cdots {\tt V}_{n_0}\;{\tt W}_1 \cdots {\tt W}_{m_0}$ (arguments ordered to match ${\tt A}_0$). For every $k \in \{0, \dots, n-1\}$, pure $\beta_1\beta_2\mathrm{c}$-reduction yields ${\tt enc}\;{\tt s}_k \to_{\beta_1\beta_2\mathrm{c}}^* ({\tt s}_{b_{k,1}}, \dots, {\tt s}_{b_{k,M}})$ with pairwise distinct $\vec{b}_k \in \{0, 1\}^M$ and exact principal type $\bigotimes_{p=1}^M \mathrm{PT}({\tt s}_{b_{k,p}})$; Lemma 0 yields unapplied typability of ${\tt enc}$ directly (even when ${\tt LDTr\_A}$ has internal atomic pairings, as in `LDTr_Pair`, *EPTCS* **207** Appendix C, p. 22).
4. **Boolean-tuple decoder ${\tt dec} : {\tt A}^{\otimes M} \to {\tt B}$ (Lemma 3, Theorems 1–2):** Compute indicator bits $e_i(\vec{z}) = \bigwedge_{p=1}^M (z_p = b_{i,p}) \in \{{\tt s}_0, {\tt s}_1\}$ using 2-valued gates built directly from ${\tt LDTr\_A}$ and `${\tt bx}_{\mathrm{end}}$` (matching Theorem 6.1, p. 15). Construct `${\tt sel}_i$` **directly** via `${\tt LDTr\_A}$`, Proposition 3.2, and `${\tt bx}_{\mathrm{end}}(f) := {\tt bx}_{\tt B}(f\;{\tt u}_0)$` (bypassing Theorem 5.1 on ${\tt B} \to {\tt B}$, since `${\tt const}_{{\tt u}_i}^{(1)}$` is not typable at `BHM -> BHM`, *EPTCS* **207** Appendix B, p. 22), giving `${\tt sel}_i\;{\tt s}_0 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt I}$` and `${\tt sel}_i\;{\tt s}_1 \to_{\beta_1\beta_2\mathrm{c}}^* {\tt const}_{{\tt u}_i}^{(1)}$`, so `${\tt sel}_i$` is poly-typable by the **uncurried** type `${\tt A} \to {\tt B} \to {\tt B}$` w.r.t. $({\tt s}_b, {\tt v})$. Folding `${\tt sel}_0 e_0 (\cdots ({\tt sel}_{n-1} e_{n-1}\;{\tt u}_0)\cdots)$` gives `${\tt dec}$` poly-typable by `${\tt A}^{\otimes M} \to {\tt B}$`. Composing `${\tt dec} \circ {\tt enc}$` yields $n$-ary Strong Typed Böhm (Theorem 1), and `${\tt dec}_{\tt A} \circ \vec{\tt G} \circ {\tt enc}^{\otimes k}$` yields full $n$-valued functional completeness (Theorem 2).

## Scope and Non-Claims
- **Proved:** Poly-typable $n$-ary Strong Typed Böhm Theorem (Theorem 1, plus $n$-valued `Copy` Corollary 1) and poly-typable $n$-valued functional completeness (Theorem 2) for all $n \ge 2$, all arities $k \ge 0$, and every quantifier-free IMLL / linear $\lambda$-calculus type ${\tt A}$ possessing $n$ pairwise $=_{\beta\eta\mathrm{c}}$-distinct closed linear terms.
- **Not claimed:** Uniform (single-type) instantiation across all inputs, Girard–Reynolds polymorphic System F typing, or optimal encoding size / circuit efficiency.
- **Verification & formalization:** [verify.py](verify.py) checks finite concrete instances (including `A_3` for $n = 3, 4$ and tensor type `BHM * BHM` for $n = 4$); this is an **internally audited written proof**, **not** formalized in Lean 4 and **not** external peer review.

## Files
- [PROOF.md](PROOF.md) — complete self-contained proof (`Lemma 0`, `Lemma 1`, `Lemma 2`, `Lemma 3`, `Theorem 1`, `Corollary 1`, `Theorem 2`, and `## Scope and Non-Claims`).
- [verify.py](verify.py) — AST-clean zero-float exact verifier implementing a full linear $\lambda$-calculus engine (linearity checker, Robinson principal-type inference with `*` and `->`, capture-avoiding $\beta_1\beta_2\mathrm{c}$ normalizer with pair projections), verifying unapplied and applied typability of `enc`, `dec`, `case_3`, `dup_3`, `add_mod_3`, `enc4` (incl. `('const', 0/1)`), and non-identity `LDTr_Pair` on `BHM * BHM` (confirming `const_{True}^{(1)}` is untypable at `BHM -> BHM`).
