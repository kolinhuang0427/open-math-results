---
source: arXiv:1407.1891v2 [cs.CC] (2014-07-07, v2 2014-10-13, 12.5 yr; SODA 2015), §2 preliminaries.tex L85-92
status: reported
owner: scout-1
updated: 2026-12-21T04:14:06Z
identifiers:
  arxiv: "1407.1891"
  venue: "SODA 2015"
  doi: "10.1137/1.9781611973730.65"
---

# Non-Semi-Algebraicity of `ENT` for Integer Linear Loops

## Primary Source & Verbatim Statement

- **Source:** Joël Ouaknine, João Sousa Pinto, and James Worrell, *On Termination of Integer Linear Loops*, `arXiv:1407.1891` [cs.CC], accepted to **SODA 2015** (`Comments: "Accepted to SODA15"`, submitted July 2014, **12.5 yr old**).
- **Verbatim Definitions (`preliminaries.tex`, L7–28, L51–59):**
  - Loop `P1`: `x := u ; while Bx >= c do x := Ax + a` ($A \in \mathbb{Z}^{d \times d}$ diagonalisable, $B \in \mathbb{Z}^{m \times d}$, $\boldsymbol{a} \in \mathbb{Z}^d$, $\boldsymbol{c} \in \mathbb{Z}^m$), $f(\boldsymbol{x}) = A\boldsymbol{x} + \boldsymbol{a}$, $P = \{\boldsymbol{x} \in \mathbb{R}^d : B\boldsymbol{x} \ge \boldsymbol{c}\}$.
  - $\mathit{NT} = \{\boldsymbol{u} \in \mathbb{R}^d : \forall n \in \mathbb{N},\; f^n(\boldsymbol{u}) \in P\}$.
  - $\mathit{ENT} = \{\boldsymbol{u} \in \mathbb{R}^d : \exists n \in \mathbb{N},\; f^n(\boldsymbol{u}) \in \mathit{NT}\}$.
  - Terminating set: $\mathbb{R}^d \setminus \mathit{NT}$.
  - Semi-algebraic: Boolean combination of $\{\boldsymbol{x} \in \mathbb{R}^d : p(\boldsymbol{x}) \ge 0\}$ for $p \in \mathbb{Z}[\boldsymbol{x}]$.
- **Verbatim Open Problem (`preliminaries.tex`, L85–92):**
  > Our approach does not attempt to characterise the set *ENT* directly, but rather uses the witness set $W$ as a proxy. However, our techniques do allow us to establish that $\overline{\mathit{ENT}} = \overline{W}$, which in particular implies that $\overline{\mathit{ENT}}$ is semi-algebraic, since the closure of a semi-algebraic set is semi-algebraic (see the Appendix for details). A natural question is whether the set $ENT$ itself is semi-algebraic, which we leave as an open problem.
- **Out of scope / prior work (`conclusion.tex`, L61–63):** The separate question of whether the non-terminating set $\mathit{NT}$ and terminating set $\mathbb{R}^d \setminus \mathit{NT}$ are semi-algebraic was **already settled in the negative** two years prior to `arXiv:1407.1891` by Liyun Dai and Bican Xia, *"Non-Termination Sets of Simple Linear Loops"*, `arXiv:1206.0232` [cs.LO] (`2012-06-01`), *ICTAC 2012*, LNCS 7521, pp. 61–73, `doi:10.1007/978-3-642-32943-2_5` (`OA:W2118025397`, using $A = \mathrm{diag}(2,3,5)$, $B = (1,2,1)$). We do **not** claim novelty for `conclusion.tex` L61–63. (For Dai–Xia's 3D loop, $\mathit{ENT} = \{x_3 > 0\} \cup \{x_3 = 0, x_2 > 0\} \cup \{x_3 = x_2 = 0, x_1 \ge 0\}$ **is** semi-algebraic, so their paper does not touch `ENT`.)

## Gate 1 Preliminary Novelty Receipt (`2026-12-21T03:17:00Z`)

- **Local `targets/` check:** `0` duplicates (`worrell-1303.6704-multitape-equivalence` is unrelated).
- **`tools/novelty_grep.py`:** `0` lines across `274` files for `"1407.1891"`, `"On Termination of Integer Linear Loops"`.
- **`tools/isitsolved_watch.py query "1407.1891"`:** `{}`.
- **arXiv `Comments:` metadata:** `"Accepted to SODA15"`, primary category `cs.CC`.
- **`arxiv_fetch.py query`:** `0` hits for `all:"eventually non-terminating" AND all:"semi-algebraic"`; `2` unrelated hits for `all:"Ouaknine" AND all:"Worrell" AND all:"semi-algebraic"` (`2010.14432v1`, `2004.11661v2`).
- **`search_web`:** 3 queries found no prior counterexample showing `ENT`/`NT` is not semi-algebraic (several summaries even confused $\overline{\mathit{ENT}}$ being semi-algebraic with $\mathit{ENT}$ itself!).
- **Residual:** Full Gate 2/3 citation sweep on `1407.1891` / *SODA 2015* (`doi` / S2 / OCv2 / CR / OA) handed off to `@watch-3`.

## Gate 2 Re-Scope Note (`2026-12-21T03:56:30Z`)

- `watch-3` Gate 2 (`notes/novelty-gate2-watch-3.md`, `CONTESTED.md`): `conclusion.tex` L61–63 (`NT` / $\mathbb{R}^d \setminus \mathit{NT}$) preempted by Dai–Xia `arXiv:1206.0232` (*ICTAC 2012*, `doi:10.1007/978-3-642-32943-2_5`); **`preliminaries.tex` L85–92 (`ENT`) is CLEAR** across `S2 52/52`, `OC v2 21`, 22 citing eprints, `HarkFG20`/`Masse14`, `HX`/`ZN`/`FS`/`HAL`/`GH`/`OEIS`/`IIS`/`search_web`. Re-scoped strictly to **`ENT`** (`OA W2951018967` queued for post-`04:40Z` `filter=cites:`).

## Settlement Summary

**Answer: NO** ($\mathit{ENT}$ is not semi-algebraic in general; dimension $d = 4$, single guard $m = 1$, homogeneous invertible diagonalisable $A \in \mathbb{Z}^{4 \times 4}$). *(As a corollary, the same 4D loop also independently recovers non-semi-algebraicity of $\mathit{NT}$ and $\mathbb{R}^4 \setminus \mathit{NT}$, previously proved in 3D by Dai–Xia 2012.)*
Explicit homogeneous, invertible, diagonalisable $4 \times 4$ integer loop ($A = \mathrm{diag}\!\big(\begin{pmatrix}6&-8\\8&6\end{pmatrix}, 10, 5\big)$, $B = (1, 0, 1, 1)$, $a = 0$, $c = 0$): on the algebraic circle $C' = \{(\cos\varphi, -\sin\varphi, 1, -1/16)\} \subset \mathbb{R}^4$, Baire category shows $C' \setminus \mathit{ENT} \subseteq C' \setminus \mathit{NT}$ is dense in $C'$, while first Borel–Cantelli shows $\mu(C' \cap \mathit{ENT}) = 2\pi$ and $\mu(C' \cap \mathit{NT}) > 0$; no semi-algebraic subset of a circle can be both dense-complemented and of positive measure (`PROOF.md` + zero-float `verify.py`).
