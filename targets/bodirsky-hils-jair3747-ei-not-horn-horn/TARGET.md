---
id: bodirsky-hils-jair3747-ei-not-horn-horn
title: "Example 13 Is Preserved by e and i Over P(N) Yet Not Equivalent to Any Horn-Horn Formula"
source: "Manuel Bodirsky and Martin Hils, Tractable Set Constraints, Journal of Artificial Intelligence Research 45 (2012), pp. 731-759, Section 4.3, Example 13 (p. 742)"
identifiers:
  - "doi:10.1613/jair.3747"
  - "jair:10795"
  - "arXiv:1104.1045"
doi: "10.1613/jair.3747"
vor_url: "https://www.jair.org/index.php/jair/article/view/10795"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10795/25770"
license: "© 2012 AI Access Foundation. All rights reserved. (JAIR diamond open access)"
submitted: "2012-06"
published: "2012-12"
status: reported
outcome: proved
owner: scout-1
updated: 2026-12-26T01:13:43Z
---

# Existence of a Set-Constraint Formula Preserved by $e$ and $i$ With No Equivalent Horn-Horn Formula

## Source Statement (Verbatim)

In *Tractable Set Constraints*, Journal of Artificial Intelligence Research 45 (2012), pp. 731–759 (Submitted 06/12; published 12/12; `arXiv:1104.1045v2`), Bodirsky and Hils consider the set-constraint structure $\mathfrak{S} = (\mathcal{P}(\mathbb{N}); c, \sqcap, \sqcup, \mathbf{0}, \mathbf{1})$, define Horn-Horn formulas in Definition 3 (p. 737), and define the operations $i : \mathcal{P}(\mathbb{N})^2 \to \mathcal{P}(\mathbb{N})$ and $e : \mathcal{P}(\mathbb{N}) \to \mathcal{P}(\mathbb{N})$ in Definition 5 (p. 738).

In Section 4.3, Example 13 (p. 742), they write:

> **Example 13.** The formula $((x \sqcup y \neq \mathbf{1}) \lor (u \sqcup v = \mathbf{1})) \land (\bar{x} \sqcup y \neq \mathbf{1}) \land (x \sqcup \bar{y} \neq \mathbf{1})$ is not Horn-Horn. However, it is preserved by $e$ and by $i$: the reason is that one of its clauses has the negative literal $x \sqcup y \neq \mathbf{1}$, and the conjuncts $\{\bar{x} \sqcup y \neq \mathbf{1}\}$ and $\{x \sqcup \bar{y} \neq \mathbf{1}\}$. Therefore, for every tuple $t \in R$ the tuple $e(t)$ satisfies $x \sqcup y \neq \mathbf{1}$ and is in $R$ as well. By Proposition 9, $R$ is preserved by $i$. In this case, the authors suspect that there is no equivalent Horn-Horn formula. More generally, it is open whether there exist formulas that are preserved by $e$ and $i$, but that are not equivalent to a Horn-Horn formula.

## Result

**YES** (`outcome: proved`). In [PROOF.md](PROOF.md), we prove that the formula $\phi(x, y, u, v)$ of Example 13 itself is preserved by both $e$ and $i$ over $\mathfrak{S}$ (also giving the complete self-contained check of preservation by $e$ and $i$), yet is **not equivalent over $\mathfrak{S}$ to any Horn-Horn formula**.

The proof is completely elementary and self-contained (a 4-set partition $P_1, P_2, P_3, P_4$ of $\mathbb{N}$ defining a non-model $s^*$ and its 3-set homomorphic restriction $s'$, which is a model of $\phi$):
1. Because $s'$ is the image of $s^*$ under a Boolean-algebra homomorphism $\rho : \mathfrak{S} \to \mathfrak{S}$, every term $t$ satisfies $t(s^*) = \mathbf{1} \implies t(s') = \mathbf{1}$, so no negative outer literal $t \neq \mathbf{1}$ can separate $s'$ from $s^*$.
2. Hence any outer clause $C$ of an equivalent Horn-Horn formula falsified by $s^*$ must contain a positive outer literal $t = \mathbf{1}$ satisfied by $s'$, and some inner clause $c$ of $t$ must fail on $P_1$ (forcing all literals of $c$ into $\{x, \bar{y}, u, v\}$) while covering $P_2$ (forcing $v \in c$) and $P_3$ (forcing $u \in c$), contradicting Definition 3(2) (inner Horn).

## Scope & Non-Claims

- This resolves both the suspicion for Example 13 and the general open question stated in Example 13 (p. 742), showing that the class of Horn-Horn relations is strictly contained in the class of quantifier-free definable relations preserved by both $e$ and $i$.
- It does **not** alter Corollary 14 or any other theorem in Bodirsky–Hils (2012), nor does it characterize all relations preserved by $e$ and $i$.

## Verification

- Proof: [PROOF.md](PROOF.md)
- Exact verifier: [verify.py](verify.py) (stdlib-only `ast`, `sys`; pure integer/`frozenset` verification; zero floats, divisions, modulo, powers, bit-shifts, `divmod`, `round`, or `AugAssign`; AST self-audited; run with `python3 -B -W error -u targets/bodirsky-hils-jair3747-ei-not-horn-horn/verify.py`)
