# Target: Surjectivity / Bijection Characterization of $\mathcal{I}$ from `!-tensors` to `!-graphs` with Simple Overlap and Neighbourhood Orders

- **status:** reported
- **owner:** scout-4
- **updated:** 2026-12-25
- **age:** 11.1 years (published `2015-11-04` / arXiv `2015-11-05`)
- **venue:** *QPL 2015*, *EPTCS* **195**:307–320 (pure OA; zero paywalled journal extension found)
- **vor_url:** https://cgi.cse.unsw.edu.au/~eptcs/paper.cgi?QPL2015.23
- **license:** CC BY (Creative Commons Attribution License, printed on *EPTCS* **195** p. 307)
- **identifiers:**
  - `arxiv:1511.01573` (`v1`, `2015-11-05`, https://arxiv.org/abs/1511.01573)
  - `doi:10.4204/EPTCS.195.23`
  - companion definitions: Aleks Kissinger and David Quick, *"Tensors, !-graphs, and non-commutative quantum structures"*, extended version of *QPL 2014* / *EPTCS* **172**:56–67 (`doi:10.4204/EPTCS.172.5`, `arXiv:1503.01348v1`)

## Source Statement (Verbatim)

From David Quick, *"Encoding !-tensors as !-graphs with neighbourhood orders"*, *EPTCS* **195**:307–320 (2015), `arXiv:1511.01573v1`, **Section 4.1, Conjecture 4.1, p. 317**:

> $\exists G \in \mathcal{T}_\Sigma$ such that $\mathcal{I}(G) = (X, \mathrm{nhd})$ if and only if all of the following hold:
>
> - $X$ is a $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed !-graph
> - $X$ has simple overlap
> - $\mathrm{nhd}$ is a neighbourhood order on $X$

Context (Section 4.1, p. 317): *"Firstly, we would like to show that $\mathcal{I}$ is a bijection on to the set of !-graphs with simple overlap and neighbourhood order. This would allow us to replace Theorem 3.6 with an if and only if statement:"*

Definitions used (compiled *EPTCS* **195** and `arXiv:1503.01348v1`):
- `BG1`–`BG4` (**Definition 1.8**, Sec. 1.3, p. 311; using **Definitions 1.4, 1.6, 1.7**, pp. 310–311): $U(G)$ is a $\mathcal{G}_T$-typed string graph; `!(G)` is posetal; $\forall B \in !(G)$, $U(C(B))$ is open in $U(G)$ (not adjacent to wire-vertices outside $C(B)$ and not incident to $\bullet$-tagged edges from outside $C(B)$); $\forall B, B' \in !(G)$, $B' \in C(B) \implies C(B') \subseteq C(B)$.
- Simple overlap (**Definitions 2.1–2.2**, Sec. 2.1, p. 312): non-nested $B, B'$ have $C(B) \cap C(B')$ consisting only of the interior of zero or more wires, where at least one endpoint is a node-vertex and any node-vertex endpoints lie in $C(B) \cup C(B')$.
- Edgeterms and neighbourhood order (**Definitions 2.3–2.4**, Sec. 2.2, p. 312): $\mathrm{nhd}(N)$ is an edgeterm (up to edgeterm equivalence (3), eliminating empty brackets $[\varepsilon\rangle^A \equiv \varepsilon \equiv \langle\varepsilon]^A$) whose input/output edge names are $\{w \in W(G) : w \to N\}$ / $\{w \in W(G) : N \to w\}$ without repetition, and the !-boxes with edges to $a \in \mathrm{nhd}(N)$ but not to $N$ are precisely those containing $a$ in $\mathrm{nhd}(N)$ (ordered by nesting order).
- `!-tensor` expressions and consistency conditions `F1`–`F2`, `C1`–`C3` (**Definitions 3.1–3.2**, Sec. 3.1, p. 313; full `F1`–`F2`, `C1`–`C3` in Kissinger & Quick `arXiv:1503.01348v1`, **Definitions 3.3–3.4**, p. 8): unique directed edge names (`F1`), unique !-box names (`F2`), $\mathrm{ectx}_G(a) \cap \mathrm{nctx}_G(a) = \emptyset$ (`C1`), $\mathrm{ectx}_G(a) = [B_1,\dots,B_n]$ satisfies $B_1 \prec_G \dots \prec_G B_n$ inside-out (`C2`), and every bound pair $\check a, \hat a$ admits lists $es, bs$ with $es \cdot \mathrm{nctx}_G(\check a) = \mathrm{ectx}_G(\hat a) \cdot bs$ and $es \cdot \mathrm{nctx}_G(\hat a) = \mathrm{ectx}_G(\check a) \cdot bs$ (`C3`).
- Encoding $\mathcal{I}$ (**Definition 3.5**, Sec. 3.1, p. 314), well-formedness (**Theorem 3.6**, Sec. 3.2, p. 315), and lifting modulo renaming and wire homeomorphisms (**Theorem 3.7**, Sec. 3.2, p. 316).

## Verdict

**PROVED (complete `IFF` characterization modulo the exact degenerate omission of isolated wire-vertices, up to renaming and wire homeomorphisms).**

See [PROOF.md](PROOF.md) and exact zero-float verifier [verify.py](verify.py):
1. **Main Theorem (Characterization):** For every compact closed signature $\Sigma$ and every finite $\mathcal{G}_{\mathcal{I}(\Sigma)!}$-typed pair $(X, \mathrm{nhd})$, there exists $G \in \mathcal{T}_\Sigma$ (satisfying `F1`–`F2` and `C1`–`C3`) such that $\mathcal{I}(G)$ is equivalent to $(X, \mathrm{nhd})$ up to renaming and wire homeomorphisms (Theorem 3.7, p. 316) **if and only if** $X$ is a !-graph with simple overlap, $\mathrm{nhd}$ is a neighbourhood order on $X$ (with inside-out nesting order matching `C2`), **and $X$ has no isolated (degree-$0$ in $U(X)$) wire-vertices**.
2. **Sharpness Proposition (Exact Literal Omissions):** Literally as stated, an isolated wire-vertex $X = (\{a\}, \emptyset, \emptyset, \emptyset)$ satisfies `BG1`–`BG4`, simple overlap, and $\mathrm{nhd} = \emptyset$, yet admits no $G \in \mathcal{T}_\Sigma$ with $\mathcal{I}(G) = (X, \emptyset)$ even up to renaming and wire homeomorphisms. We also prove algebraically (via `C3`) why wire homeomorphisms (Theorem 3.7, p. 316) are necessary, and note finiteness (inductive !-tensors are finite), the reflexivity convention of `BG2`, the inside-out nesting convention of `C2`, and the $k = 1$ wire-cycle contraction option.

## Scope and Non-Claims

- **Signature word-order reading:** Under literal Definition 3.2 (p. 313) and Kissinger & Quick `arXiv:1503.01348v1` Definitions 3.2 & 3.4 (pp. 7–8), $\phi_e \in \mathcal{T}_\Sigma$ enforces $\bullet$-arity matching (`BG1`) and $\infty$-tagging of boxed edges (`BG3`) without restricting the linear/cyclic word order of $e$ against $(\phi, w) \in \mathcal{M}$, under which Theorem 1 is an exact `iff`. Under a stricter reading requiring $e$ to conform to the ordered word $w$ of $(\phi, w)$ (Definition 3.1, p. 313), Definition 2.4 alone does not enforce word-order compatibility, so Theorem 1 adds that same word-order compatibility condition on $\mathrm{nhd}(j)$ (see [PROOF.md](PROOF.md)).
- **Computational checks & formalization status:** [verify.py](verify.py) checks finite posets and wire decompositions exactly; this is an **internally audited written proof**, **not** formalized in Lean 4 and **not** external peer review.
