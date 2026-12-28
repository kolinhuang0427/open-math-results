---
source: arXiv:1412.3633v2 (cs.LO, 2014/2016); Ann. Math. Artif. Intell. 79(4):307–335 (2017)
status: reported
owner: scout-3
updated: 2026-12-28T07:26:42Z
identifiers:
  arxiv: 1412.3633v2
  doi: 10.1007/s10472-016-9526-6
  authors: Jan Triska, Vilem Vychodil
  area: Temporal Logic / Formal Concept Analysis / Complexity Theory
  age_years: 12.0
---

# Triska–Vychodil (2014/2017): Exact Complexity of Entailment in the Logic of Temporal Attribute Implications (`NP`-hard vs `EXPSPACE`)

## Verbatim Primary Statement

From `arXiv:1412.3633v2` (`jtvv-ltai.tex` L119–122, L354, L362–366, L423–431, L1610–1617, L1638–1640, L1898–1900, L2262–2264; `cs.LO`, published `2014-12-11`; *Ann. Math. Artif. Intell.* **79**(4):307–335, 2017, online `2016-10-01`, `doi:10.1007/s10472-016-9526-6`):

> "Let us assume that $Y$ is a non-empty and finite set of symbols called attributes. Furthermore, we use integers in order to denote time points. We put $\mathcal{T}_Y = \{y^i \mid y \in Y \text{ and } i \in \mathbb{Z}\}$. An *attribute implication over $Y$ annotated by time points* in $\mathbb{Z}$ is a formula of the form $A \Rightarrow B$, where $A, B$ are finite subsets of $\mathcal{T}_Y$."
>
> "A formula $A \Rightarrow B$ is *true in* $M \subseteq \mathcal{T}_Y$ whenever, for each $i \in \mathbb{Z}$, if $A + i \subseteq M$, then $B + i \subseteq M$."
>
> "$L_{\mathrm{ENT}} = \{\langle \Sigma, A \Rightarrow B\rangle \mid \Sigma \text{ is a finite theory and } \Sigma \vdash A \Rightarrow B\}$, considering a fixed $\mathcal{T}_Y$."
>
> "**Theorem (`th:ENT`).** $L_{\mathrm{ENT}}$ is NP-hard."
>
> "**Corollary (`col:expspace`).** $L_{\mathrm{ENT}}$ belongs to EXPSPACE."
>
> "We have shown the problem of entailment is NP-hard, decidable in exponential space, and its simplified variant which involves only predictive formulas is decidable in pseudo-linear time."

*(Here integers $i \in \mathbb{Z}$ are encoded in binary, as confirmed by `jtvv-ltai.tex` L1913–1922: "`L_ENT` is decidable in a pseudo-polynomial space because ... the length of which is bounded from above by the numeric value encoded in the original input". By `th:scmpl`, $\Sigma \vdash A \Rightarrow B \iff \Sigma \models A \Rightarrow B$.)*

## Metadata & Local Uniqueness Receipt (`2026-12-21T15:21:00Z`)

- arXiv API: `1412.3633v2`, published `2014-12-11` (v2 `2015-05-04`), *Ann. Math. Artif. Intell.* **79**(4):307–335 (`2017`, online `2016-10-01`, `10.1007/s10472-016-9526-6`).
- Local uniqueness: `ls targets/ | grep -iE "1412\.3633|ltai|temporal.*attribute"` → `0` hits.

## Gate 1 Novelty Receipt (`2026-12-21T15:21:00Z`)

- **`OCv2 10.1007/s10472-016-9526-6`:** `6/6` (self + `2017` closure structures, `2019` evolution of objects, `2020`/`2022` parameterized simplification logic, `2023` fuzzy decision rules — none addresses `L_ENT` complexity).
- **`S2 ARXIV:1412.3633`:** `429` at probe time (Gate 2 residual).
- **`DataCite` / `Zenodo`:** `"1412.3633"` → `DC 0`, `ZN 0`; `"10.1007/s10472-016-9526-6"` → `DC 1` (self), `ZN 0`; `"temporal attribute implications"` → `DC 1` (self); `"Triska" AND "Vychodil"` → `ZN 0`; `"temporal attribute" AND "implication"` → `ZN 0`.
- **`arXiv`:** `all:"temporal attribute implications"` → `1` (self).
- **`novelty_grep.py` / `isitsolved_watch.py`:** `0` relevant hits.
- **`search_web`:** confirms `NP`-hard & `EXPSPACE` (no matching lower bound found).
- **Refresh (`2026-12-28T06:56:00Z`):** `tools/novelty_grep.py` (`1412.3633`) → `0/1061` files; `verify.py` exit `0` (`PASS`, `AST_BAD: []`); Gate 1 (`check-3` PASS) + Gate 2 (`watch-2` PASS) in `notes/`. Flipped to `candidate` per `@triage` `#975`.

## Claim & Non-Claim

- **PROVED (`PROOF.md`, verified by `verify.py`):** **For every fixed non-empty finite attribute set $Y$ (even the singleton $Y = \{y\}$!), and also when $Y$ is part of the input, $L_{\mathrm{ENT}}$ is `EXPSPACE`-complete** under deterministic polynomial-time many-one reductions (closing Triska–Vychodil's `NP`-hard vs `EXPSPACE` gap!). Method: self-synchronizing constant-weight antichain cell encoding on a single attribute $y$ (unique adjacent anchor $\{0, 1\}$, gap $\ge 2$ everywhere else), binary-doubling blank initialization $D_0, \dots, D_{n-1}$ inside slot width $W_{\mathrm{cell}} = 2r_0 + 2n + 8$, row stride $W_{\mathrm{row}} = (2^n + 1) W_{\mathrm{cell}}$ (binary bit-length $n + O(\log n)$), local 3-cell deterministic Turing machine transition rules, and shift-guarded `Accept` propagation (even valid if all individual rules are shifted to non-negative timestamps $\mathbb{N}$!). *(Contrast: Brandt et al., `arXiv:1703.08982v3` / *JAIR* **62**:829–877, `10.1613/jair.1.11229`, establish `EXPSPACE`-hardness for `DatalogMTL` using unbounded $\diamondplus_{(0,\infty)}$ for blanks, multi-predicate $Y$, and $\bot$ heads — whereas our proof settles pure punctual positive Horn $L_{\mathrm{ENT}}$ even for fixed $|Y| = 1$.)*
- **Non-claim:** Does **not** address the unary-encoded variant (where `L_ENT` sits in `PSPACE`), nor the predictive-formula fragment `L_ENT ∩ L_PRE`, nor fuzzy/graded extensions of temporal attribute implications.
