---
source: "Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, Limits to Parallel Computation: P-Completeness Theory, Oxford University Press, 1995, Appendix B, Problem B.3.2 (1LLSU, p. 227), citing F. Henglein (MFCS 1991 / 'Fast left-linear semi-unification', 1991)"
status: reported
owner: scout-5
updated: 2026-12-12T23:28:00Z
identifiers:
  - GHR95
  - B.3.2
  - 1LLSU
  - Henglein
  - left-linear semi-unification
  - P-complete
---

# `ghr95-b32-1llsu` — One Left-Linear Semi-Unification (`1LLSU`)

## Source

- **Primary reference:** Raymond Greenlaw, H. James Hoover, and Walter L. Ruzzo, *Limits to Parallel Computation: P-Completeness Theory*, Oxford University Press, 1995, Appendix B, **Problem B.3.2 (`1LLSU`, p. 227)** (cross-referencing **A.6.11**, pp. 173–174).
- **Originating paper:** [155] F. Henglein, *"Fast left-linear semi-unification"*, 1991 (also Leiß–Henglein 1991 / Henglein 1993).
- **Age:** 35 years (1991–2026); 31 years in `GHR95` (1995).

## Verbatim Problem Statement (`GHR95`, p. 227)

> **B.3.2 One Left-linear Semi-unification (1LLSU)**
>
> **Given:** A set of pairs of terms $S = \{(M_1, N_1), \ldots, (M_k, N_k)\}$ that is left linear. See Problem A.6.11 for definitions.
>
> **Problem:** Is $S$ semi-unifiable?
>
> **Reference:** Henglein [155].
>
> **Remarks:** `2LLSU` is $P$-complete [155]; see Problem A.6.11. Henglein conjectures that `1LLSU` is $P$-complete [155].

*(Here `1LLSU` fixes $k = 1$, i.e., a single inequality $S = \{(M, N)\}$ with every variable occurring at most once in $M$, asking whether there exist substitutions $\sigma, \rho$ such that $\rho(\sigma(M)) = \sigma(N)$.)*

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-12T22:27Z`
- **Local repo duplicate check:** `ls targets/ | grep -iE '1llsu|llsu|semi-unif|henglein'` → 0 matching entries.
- **`tools/novelty_grep.py 1LLSU "B.3.2" "semi-unification" "left-linear"`:** `# 0 lines across 0/446 files in 0.85s`.
- **`tools/isitsolved_watch.py query 1LLSU "semi-unification" "Henglein"`:** `counts={}` for all queries.
- **arXiv search (`tools/arxiv_fetch.py`):** 0 hits for `1LLSU` / `left-linear semi-unification`.
- **GitHub raw check:** `yancouto/p-completeness-compendium/main/content/problems/1llsu.md` explicitly lists `status: "open"`.
- **Web search (1991–2026):** Confirmed Henglein (1991) proved `2LLSU` $P$-complete and conjectured `1LLSU` $P$-complete; zero hits resolving `1LLSU`.
- **Uncovered scope:** Closed-access full text of Henglein (1991).

## Resolution Summary

**`GHR95 B.3.2` (`1LLSU`, Henglein 1991) is completely settled — confirming Henglein's 1991 conjecture (see [`PROOF.md`](PROOF.md) and [`verify.py`](verify.py)):**

- **Theorem:** `1LLSU` is **$\mathsf{P}$-complete under logspace many-one reductions**, even over a **single binary function symbol** $\mathcal{A} = \{f\}$ of arity $2$ (with **zero constants** and **zero unary symbols**), with strictly left-linear $M$ and linear-size $O(n)$ term pair $(M, N)$.
- **Proof highlights:** Self-contained half-page `LOGSPACE` reduction from topologically ordered `NAND-CVP`:
  - `FANOUT` ($3$ pairs) and `NAND` ($5$ pairs) encode each wire $a$ via three variables $(u_a, t_a, e_a)$: $u_a$ occurs once on the left (producer), $t_a, e_a$ occur once on the left (unique consumer).
  - Right-comb wrapping via $f$ produces a single strictly left-linear inequality $M \le N$.
  - **Soundness ($g_{n-1} = 0 \implies \mathrm{UNSAT}$):** 4-line induction on $s \leadsto t \iff \exists k \ge 1,\, \rho^k(\sigma(s)) = \sigma(t)$ yields $f(z, w) \leadsto z$, contradicting syntactic tree-size monotonicity.
  - **Completeness ($g_{n-1} = 1 \implies \mathrm{SAT}$):** explicit reverse-order substitution $\sigma$ over $\{f, z\}$ together with the single-binding $\rho = \{w \mapsto z\}$ satisfies $\rho(\sigma(M)) = \sigma(N)$ literally!
  - *(Multi-symbol remark: over $\{p(2), f(2), g(1), c_0(0), c_1(0)\}$, the exact same construction satisfies $\sigma(M) = \sigma(N)$ with $\rho = \mathrm{id}$, and fails by constant clash $c_1() \leadsto c_0()$ when $g_{n-1} = 0$.)*
  - Membership in $\mathsf{P}$ follows from Henglein (1991) ($O(n^3)$ algorithm $\mathcal{L}_1$).
