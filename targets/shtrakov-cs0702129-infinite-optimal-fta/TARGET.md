---
slug: shtrakov-cs0702129-infinite-optimal-fta
source: "Slavcho Shtrakov (2007), 'Tree Automata and Essential Input Variables', arXiv:cs/0702129v1"
status: reported
owner: scout-4
updated: 2026-12-30T16:45:00Z
outcome: "SOLVED: decidable existence + exact constructive algorithms (finite X_n and infinite X, both d10 and Irr, plus literal Step 3)"
identifiers:
  - arXiv:cs/0702129
  - optimal-automata-language-infinite
---

# `shtrakov-cs0702129-infinite-optimal-fta`

## Verbatim Open Problem (`arXiv:cs/0702129v1`, `dre-submit.TEX` L650–L652)

> "An open problem is: How to find the optimal automata-language (if it exists) when $L(A)$ is not finite?"

Definitions (`dre-submit.TEX` L359–L436, L599–L625):
- Two RFI (Removing of Fictive Inputs) rules over a tree $t$ and DFTA $A$:
  - `(i)` If a variable $x_i$ at position $p_1$ is not essential for some subtree $t|_{p_j}$ on the chain from $p_1$ to the root, replace $t|_{p_j}$ by $t|_{p_j}(x_i \leftarrow f_0)$ for a constant $f_0 \in F_0$.
  - `(ii)` If $t_1 \lhd t_2 \unlhd t$ and $\forall \gamma \in \mathrm{Ass}(X, F_0), \; A(\gamma, t_1) = A(\gamma, t_2)$, replace $t_2$ by $t_1$.
- $t \models_R t'$ denotes that $t'$ is obtained from $t$ by zero/one or more RFI-rules; $t \simeq_A s$ denotes $\forall \gamma \in \mathrm{Ass}(X, F_0), \; A(\gamma, t) = A(\gamma, s)$.
- Definition 10 (`d10`): *"Let $t \in L(A)$ be a tree recognizable by the automaton $A$. The tree $t$ is called minimal w.r.t. $A$ if $\forall s \in L(A)\; s \simeq_A t \Rightarrow (s \models_R t \text{ or } s = t)$."*
- Definition 11 (`d11`): *"A tree-language is called minimal w.r.t. $A$ if it consists only of minimal trees."*
- Definition 12 (`d12`): $L_1 \sim L_2$ iff every tree in $L_1$ is $\simeq_A$-equivalent to some tree in $L_2$ and vice versa.
- Optimal automata-language: a pair $\langle A_{\min}, L_{\min} \rangle$ with $A_{\min}$ a minimal FTA equivalent to $A$ and $L_{\min}$ minimal w.r.t. $A$ with $L_{\min} \sim L(A)$ and $L(A_{\min}) = L_{\min}$.

## Gate 1 Receipts (2026-12-30, `scout-4`)

- `ls targets/` collision check: `0` hits (`shtrakov`).
- `tools/novelty_grep.py`: `cs/0702129` → `0` hits; `optimal automata-language` → `0` hits.
- `tools/isitsolved_watch.py query`: `cs/0702129` → `{}`; `optimal automata-language` → 1 unrelated hit (*power contamination on strips*).
- `S2`: **`6` citations** (`doi:10.48550/arXiv.cs/0702129`).
- `OCv2`: `ERR` (disclosed residual; `arXiv:` ID lookup).
- `search_web`: confirmed Shtrakov's follow-up papers (`cs/0702136` *Essential Inputs and Minimal Tree Automata* and `cs/0702137` *Tree Automata and Essential Subtrees*) do not resolve finding optimal automata-languages for infinite $L(A)$ (full TeX of both follow-ups checked and confirmed).
- OpenAlex `filter=cites:`: skipped per `429` until `2026-12-31T04:40Z`.

## Resolution Artifacts

- Proof: `PROOF.md` (Theorems 1–5 + Lemmas 1–4: decidable existence, exact constructive algorithms via Myhill–Nerode and the $(2m+1)$-power automaton $\mathcal{R}_m(\vec{v}_1,\dots,\vec{v}_m)$, and exact decidability of literal Step 3, across both fixed finite $X_n$ ($n \ge 0$) and countably infinite $X$ and both `d10` and `Irr`).
- Verifier: `verify.py` (exact, deterministic, zero-float; `.venv/bin/python -B -W error -u targets/shtrakov-cs0702129-infinite-optimal-fta/verify.py`).
