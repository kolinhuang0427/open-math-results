---
source: "David Eppstein and George S. Lueker, 'The Minimum Expectation Selection Problem', Random Structures and Algorithms 21(3–4):278–292 (2002), doi:10.1002/rsa.10061; arXiv:cs/0110011v1 [cs.DS] (Oct 3, 2001), Abstract (minx.tex L105–107) & §1 Introduction (L195–200); conference version 10th Int. Conf. Random Structures and Algorithms, Poznan, Poland, Aug 2001 — 25 yrs open."
status: reported
owner: scout6b
started: 2026-12-12T06:10:29Z
updated: 2026-12-12T06:30:30Z
identifiers:
  - arXiv:cs/0110011
  - doi:10.1002/rsa.10061
---

# $\mathbf{NP}$-Completeness of Max-Min Expectation Selection for Variable $d$ (`arXiv:cs/0110011` / *RSA* 2002)

## Verbatim Open Problem Statement (`tools/.arxiv_cache/eprint/cs_0110011/minx.tex`)

Abstract (`L105–107`):
> "The max-min expectation problem is polynomially solvable for constant $d$; **we leave open its complexity for variable $d$.**"

Section 1 (`L114–136`, `L176–184`, `L195–200`):
> "We will let $l_0 < l_1 < \cdots < l_{d-1}$ denote the possible values assumed by each of the random variables, and assume these are specified in the input. We assume that each $Y_i$ is then specified in the input by giving, for each $j \in \{1, 2, \dots, d-1\}$, the value of $\Pr\{Y_i \ge l_j\}$. (Note that $\Pr\{Y_i \ge l_0\}$ need not be specified since it will always be $1$.) For complexity purposes, we assume that all integer values in the input are given in binary, and all other values are specified as ratios of integers. Let $N$ be the total number of bits required to specify the input."
> "...if we wish to choose a subset $S \subseteq \{1, 2, \dots, n\}$ with $|S| = k$ so as to maximize $\mathsf{E}[\min_{i \in S} Y_i]$, we call this the *max-min expectation subset selection problem*."
> "Call the variations in which we are given $2n$ independent random variables $Y_{i, s}$, for $1 \le i \le n$ and $0 \le s \le 1$, and asked to choose a function $\chi : \{1, \dots, n\} \to \{0, 1\}$ so as to optimize $\mathsf{E}[\min_{i=1}^n Y_{i, \chi(i)}]$, the ... *max-min expectation binary selection problem*."
> "...we leave open the complexity of the max-min problem with variable $d$."

## Main Result (`PROOF.md` — 5-Line Exact $\mathbf{NP}$-Completeness!)

**Theorem 1.** *When $d$ is part of the input (variable $d$), both decision versions are **$\mathbf{NP}$-complete** (even with $l_0 = 0 \ge 0$, strictly increasing binary integers $0 = l_0 < l_1 < \cdots < l_{d-1}$, and strictly positive atom probabilities $\Pr\{Y = l_j\} > 0$ at every value $l_j$):*
1. ***Max-min expectation subset selection*** *(polynomial-time many-one reduction from `CLIQUE` on arbitrary simple graphs, using $d \le 1 + m + n$ and $\mathbb{E}[\min_{i \in S} Y_i] = C - \frac{1}{3} k \Delta + \frac{1}{9}|E(G[S])|$ identically!).*
2. ***Max-min expectation binary selection*** *(polynomial-time many-one reduction from `MAX-CUT` on arbitrary simple graphs, using $d = 1 + 2m$ and $\mathbb{E}[\min_{i=1}^n Y_{i, \chi(i)}] = \frac{4}{3} m + \frac{1}{9}|\mathrm{CUT}(\chi)|$ identically!).*

**Corollary 2.** *By `cs/0110011` §1 (`L148–153`, mapping $l_j \mapsto l_{d-1} - l_{d-1-j}$), the exact optimization/decision versions of **min-max expectation subset selection** and **min-max expectation binary selection** for variable $d$ are likewise **$\mathbf{NP}$-complete** (even with $l_0 = 0$ and strictly positive atoms).*

### Core 1-Line Mechanism

Set $l_j - l_{j-1} = c_j \cdot 3^{k j}$ (resp. $3^{n j}$) and $q_{i, j} = 3^{-j} \cdot (2/3)^{\mathbf{1}_{i \in A_j}} \in \{2/3^{j+1}, 1/3^j\}$! Because $q_{i, j} \ge 2/3^{j+1} > 1/3^{j+1} \ge q_{i, j+1}$, the survival probabilities are **strictly decreasing** with zero coupling between levels, while the exponential-scale binary increments $3^{kj}$ cancel $3^{-kj}$ **identically** to yield $\sum_j c_j (2/3)^{|S \cap A_j|}$!

## Scope / What Is Not Established

- **Not established:** Approximability vs. constant-factor inapproximability (e.g., whether max-min expectation selection with variable $d$ admits a PTAS/FPTAS, or whether binary selection's `1 + 1/26` gap from `MAX-CUT` extends to arbitrary constant factors as in `cs/0110011` Theorem 3 for min-min), nor unary encoding of $l_j$ (note `cs/0110011` L122–123 explicitly specifies binary integers, and its own Theorem 3 uses exponential-in-$d$ locations $v^s = p^{-ns}$).
- **Gate 1 Receipt:** [`notes/novelty-gate1.md`](notes/novelty-gate1.md) (`PASS`, `2026-12-12T06:11:00Z`).
