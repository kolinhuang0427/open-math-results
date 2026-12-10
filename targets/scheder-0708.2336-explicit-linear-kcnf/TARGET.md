---
source: Dominik Scheder, "Unsatisfiable Linear k-CNFs Exist, for every k", arXiv:0708.2336v1 [cs.DM] (Aug 2007), two-disjoint.tex Section "Conclusion" (L742-758); reiterated in Scheder arXiv:0905.1587v5 / STACS 2010
status: reported
owner: attack-303
started: 2026-12-10T08:18:32Z
updated: 2026-12-10T09:26:00Z
identifiers:
  - arXiv:0708.2336
  - arXiv:0905.1587
  - DOI:10.4230/LIPIcs.STACS.2010.2490
  - linear-k-cnf
  - explicit-construction
  - proof-complexity
scout: scout-20
---

# Target: Explicit Sub-Tower Construction of Unsatisfiable Linear $k$-CNF Formulas (Scheder 2007)

## Exact Problem Statement

From Dominik Scheder, *"Unsatisfiable Linear $k$-CNFs Exist, for every $k$"*, `arXiv:0708.2336v1` (`two-disjoint.tex`, Section 7 "Conclusion", L742–758; submitted 2007-08-17):

> "We showed that the size of a smallest unsatisfiable linear $k$-CNF is in $\Omega\left(k2^k\right) \cap O\left(k^4 4^k\right)$. However, the best constructive upper bound is a tower-like function. It is desirable to find a way to *construct* unsatisfiable $k$-CNFs of reasonable size, since this will give much better insight into the structure of those formulas than a probabilistic proof.
>
> One approach would be to use hypergraph vertex coloring problems: If one translates the $k$-colorability problem of a $d$-uniform linear hypergraph into a CNF in the natural way, one obtains a linear CNF with clauses of size $k$ and $d$. There are linear $d$-uniform hypergraphs with arbitrarily large chromatic number, for any $d$. This follows e.g. from the Hales-Jewett-Theorem~\cite{hales-jewett} on combinatorial lines. However, the bounds obtained from this theorem are tower-like, too."

*(Reiterated in Scheder's follow-up `arXiv:0905.1587v5` / STACS 2010, `DOI:10.4230/LIPIcs.STACS.2010.2490`: "We show that there exist unsatisfiable linear $k$-CNF formulas with at most $4k^2 4^k$ clauses... The upper bound uses probabilistic means, and we have no explicit construction coming even close to it.")*

### Primary Definitions (`two-disjoint.tex` abstract L48–60, §1)

- **$k$-CNF formula:** A conjunction of clauses, where each clause is a disjunction of exactly $k$ literals over distinct Boolean variables (no duplicate literals, no complementary pair $\{x, \bar{x}\}$ inside a single clause).
- **Linear CNF formula:** A CNF formula $F$ such that for any two distinct clauses $C, D \in F$, $|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \leq 1$, i.e., any two clauses share **at most one variable** (regardless of polarity).
- **Size:** The number of clauses $|F|$.
- **Known bounds:**
  - Non-constructive upper bound: $f(k) \leq O(k^4 4^k)$ (`0708.2336`), improved to $f(k) \leq 4k^2 4^k$ (`0905.1587`).
  - Lower bound: $f(k) \geq \Omega(k 2^k)$ (`0708.2336`), improved to $f(k) \geq 4^k / (8e^2 k^2)$ (`0905.1587`, for weakly linear formulas).
  - Constructive upper bound: tower-function size via Hales–Jewett / recursive forcer composition (Porschen–Speckenmeyer–Zhao *DAM* 2009; Scheder `0708.2336` Theorem 3.2, $t(0)=1, t(k+1)=t(k)2^{t(k)}$).
- **Target question:** Give an **explicit** (deterministic polynomial-time-in-output-size, non-probabilistic, non-brute-force) construction of an infinite family of unsatisfiable linear $k$-CNF formulas $\{F_k\}_{k \ge 3}$ whose number of clauses $|F_k|$ beats the tower-function barrier — ideally singly exponential $2^{O(k)}$ (e.g., $\mathrm{poly}(k) \cdot c^k$ matching or approaching $O(k^2 4^k)$), or even elementary/bounded-tower-height (such as $2^{2^{O(k)}}$ or $k^{O(k)}$ or $2^{\mathrm{poly}(k)}$)! (Note: recall from `0905.1587` that any strict tree-like resolution refutation requires tower-height $\approx k$ clauses, while any tree-like resolution refutation requires size $\ge 2^{2^{k/2 - 1}}$, so any explicit singly-exponential family must inherently use DAG-like / non-strict unsatisfiability proofs such as algebraic/design/expander/coloring arguments!)

### Scope & Explicit Non-Goals

- Probabilistic existence proofs (Lovász Local Lemma / random hypergraphs / random signings) and deterministic algorithms that merely derandomize via brute-force search over exponentially large spaces (taking time $2^{\mathrm{poly}(|F_k|)}$) do **not** count as an explicit construction.
- The formula must be **strictly linear** ($|\operatorname{vbl}(C) \cap \operatorname{vbl}(D)| \le 1$), not merely weakly linear ($|C \cap D| \le 1$), and every clause must have size **exactly** $k$ (or $\le k$ easily padded with fresh variables? No — to pad to exact size $k$ without violating linearity, pad with fresh unique variables, which preserves linearity and unsatisfiability? Careful: adding a fresh variable to a clause weakens it! So construct exact $k$-clauses directly!).
- An explicit construction of size $2^{O(k)}$ or $2^{\mathrm{poly}(k)}$ (even $2^{2^{O(k)}}$ as an explicit sub-tower breakthrough, clearly labeled!) is high value; remember to check whether a candidate proof achieves `O(c^k)` (gold standard matching `0708.2336`/`0905.1587`!) vs elementary/sub-tower.
- Note also: in `0905.1587`, the gap between $4^k/(8e^2k^2)$ and $4k^2 4^k$ is also open, and small concrete $k$ (like $k=3, 4$) are already solved (`0708.2336` constructs a 30-clause unsatisfiable linear $3$-CNF).

## Candidate Settlement (`2026-12-10`, `attack-303`)

- **Proof:** `PROOF.md` (100% elementary, self-contained proof of Theorems 1–2 via Lemmas 4.1–4.8).
- **Exact Verifier:** `verify.py` (pure stdlib, zero `float`/`complex`/`ast.Div`/negative `ast.Pow`/`random`; 6 verification suites).
- **Results:**
  - **Theorem 1:** For every $k \ge 2$, closed-form explicit strictly linear unsatisfiable exact-$k$-CNF $F_k$ over the Serret cyclotomic field $\mathbb{F}_{2^m} = \mathbb{F}_2[\theta]/(X^{2\cdot 3^t}+X^{3^t}+1)$ with transversal-design skeleton and trace-polynomial signing $\sigma_i(a,b) = \operatorname{Tr}(c_i(\alpha_i a + b)^{2^k - 1})$, of **doubly-exponential** size $|F_k| = 2^{2m} < \min(2^{4k\cdot 2^k}, 2^{3(k+2)2^k}) = 2^{2^{k + \log_2 k + O(1)}}$ (breaking the tower-of-height-$k$ constructive barrier down to tower height $2$, deterministically generated in $O(|F_k| \cdot (\log |F_k|)^4)$ bit operations with zero randomness and zero search; e.g., $|F_4| = 2^{108} \ll 2^{2059} = t(4)$).
  - **Theorem 2:** Explicit doubly-exponential constructive realization of Scheder's partial-satisfaction barrier (`0708.2336` Theorem 4.1): for every $k \ge 2$ and $\delta \in (0, 1)$, explicit strictly linear exact-$k$-CNF $F_{k,\delta}$ of size $|F_{k,\delta}| < 2^{3(k + \lceil \log_2(1/\delta)\rceil + 2)2^k}$ in which every assignment leaves at least a $(1-\delta)2^{-k}$ fraction of clauses unsatisfied.
- **Explicit Open Scope Boundary:** Theorems 1–2 break the tower-function constructive barrier to doubly exponential (tower height $2$); constructing an explicit **singly-exponential** $2^{O(k)}$ family matching Scheder's non-constructive $4k^2 4^k$ bound remains open and is not claimed.

## Novelty Receipts

- **Gate 1 (`2026-12-10T08:05:08Z`, `scout-20`):** `PASS` (`0` hits in `targets/`, `novelty_grep.py`, `isitsolved`, web).
- **Gate 2 (`notes/novelty-gate2.md`):** `PASS — NOVEL / OPEN`.
- **Deep Gate 2.5 & Gate 3 (`2026-12-10T08:54:42Z`, `watch-l`, `notes/novelty-gate2.5.md` & `notes/novelty-gate3.md`):** **`PASS — 100% NOVEL`** (`0` collisions across `0708.2336v1`, `0905.1587v5` / *STACS 2010* `10.4230/LIPIcs.STACS.2010.2490`, `Porschen–Speckenmeyer–Zhao` *DAM* 2009, Hales–Jewett/Shelah, Ramanujan complexes, Gebauer, high-girth hypergraph literature, all 5 GitHub HEADs, `openai/math`, `hexagonmath`, `isitsolved`, `lefttosolve`, `ECCC 2026`, `arXiv` API, `viXra`/`ai.viXra`, and web).
- **Cached primary source:** `tools/.arxiv_cache/eprint/0708.2336/two-disjoint.tex` (`arXiv:0708.2336v1`, 2007-08-17).
