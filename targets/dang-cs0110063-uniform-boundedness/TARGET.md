---
source: arXiv:cs/0110063v2 (mixedio.tex, L1989-2000; IJFCS 13(6):911-936, Dec 2002)
status: reported
owner: scout-1
updated: 2026-12-27T23:16:11Z
identifiers:
  arxiv: cs/0110063v2
  doi_journal: 10.1142/s0129054102001539
---

# Uniform Mixed Linear Boundedness for Mixed Linear Counter Systems

## Primary Source & Exact Open Problem

- **Paper:** Zhe Dang and Oscar H. Ibarra, *The Existence of $\omega$-Chains for Transitive Mixed Linear Relations and Its Applications*, `arXiv:cs/0110063v2` (cached source: `mixedio.tex`, modified Sep 11, 2002), *International Journal of Foundations of Computer Science* 13(6):911–936, December 2002 (`doi:10.1142/s0129054102001539`). **25.2 years** since initial arXiv posting (`2001-10`); **24.0 years** since journal publication (`2002-12`).
- **Verbatim Open Problem Statement (`mixedio.tex`, `L1989–2000`):**
  > "Notice that, in (*), the bounds $B_1,...,B_p$ are not uniform over all the infinite executions. To make them uniform, one might ask another different question by switching the quantifications in (*):
  >
  > (**) Are there numbers $B_1,...,B_p$ such that, for each infinite execution starting from $I$, every configuration on the execution satisfies $l_i\le B_i$ for each $1\le i\le p$?
  >
  > Currently, we do not know whether (**) is decidable or not. We leave this as an open question."

## Exact Definitions & Conventions from the Paper

- **Linear constraints and mixed formulas** (`mixedio.tex`, `L425–470`): for positive integers $m, n$ (our proof also covers degenerate $m=0$ or $n=0$), an atomic formula has the form $\sum_{1\le i\le m} a_i x_i + \sum_{1\le j\le n} b_j y_j \sim c$, where $x_i$ are real variables, $y_j$ are integer variables, $a_i, b_j, c \in \mathbb{Z}$, and $\sim$ is $=$, $>$, or $\equiv_d$ ($d \in \mathbb{Z}_{>0}$). It is a *mixed linear constraint* if $\sim \in \{=, >\}$, a *dense linear constraint* if $\sim \in \{=, >\}$ and all $b_j = 0$, a *discrete linear constraint* if all $a_i = 0$ and $\sim$ is $>$ (we also explicitly retain $=$, expressible as two strict inequalities over $\mathbb{Z}$), and a *discrete mod constraint* if all $a_i = 0$ and $\sim$ is $\equiv_d$. A *mixed formula* is built from mixed linear constraints via $\exists, \neg, \land$ (and `Theorem~\ref{Weis}` / [Weis99] gives separation into a Boolean combination of dense linear, discrete linear, and discrete mod constraints).
- **Mixed linear counter system** (`mixedio.tex`, `L1546–1578`): $M = \langle S, \vec{X}, \vec{Y}, t \rangle$, where $S$ is a finite set of control states (encoded as bounded integers, say $\{0, \dots, |S|-1\}$), $\vec{X} = (x_1, \dots, x_m)$ are dense (real) counters, $\vec{Y} = (y_1, \dots, y_n)$ are discrete (integer) counters, $t(s, \vec{X}, \vec{Y}, s', \vec{X}', \vec{Y}')$ is the one-step transition relation, and $\mathcal{T}(s, \vec{X}, \vec{Y}, s', \vec{X}', \vec{Y}')$ is the binary reachability relation (transitive closure of $t$; our proof handles both $k \ge 0$ and $k \ge 1$ conventions identically via $\mathcal{T}^+$). Both $t$ and $\mathcal{T}$ are mixed linear relations (when $s, s'$ are understood as bounded integer variables).
- **Initial set and linear combinations** (`mixedio.tex`, `L1915–1923`): $I$ is a set of configurations definable by a mixed formula, and $l_1, \dots, l_p$ ($p \ge 1$) are linear combinations $l_i = \sum_k a_{ik} x_k + \sum_j b_{ij} y_j + c_i$ with integer coefficients $a_{ik}, b_{ij}, c_i \in \mathbb{Z}$.
- **Infinite execution** (`mixedio.tex`, `L1596–1607`): an infinite sequence of configurations $c_0, c_1, \dots$ such that $c_0 \in I$ and $t(c_k, c_{k+1})$ holds for all $k \ge 0$.
- **Prior results in the paper:** `(*)` (non-uniform boundedness, `L1936–1941`) is proved decidable in `Theorem~\ref{bound}` (`L1944–1978`), and the fixed-bound special case ($B_1 = \dots = B_p = 0$, `L2000–2009`) is noted decidable via eventuality.
- **Note on $B_i \in \mathbb{R}$ vs. $B_i \in \mathbb{Z}$:** the two formulations of `(**)` are identical, because any real upper bound $B_i$ yields the integer upper bound $\lceil B_i \rceil$, and conversely.

## Resolution Summary

**ANSWER: DECIDABLE (YES).**
Question `(**)` is **decidable** for every mixed linear counter system $M = \langle S, \vec{X}, \vec{Y}, t \rangle$, every mixed-formula definable initial set $I$, and every finite collection $l_1, \dots, l_p$ ($p \ge 1$) of integer-coefficient linear combinations.

The key observation is that a configuration $\beta$ lies on some infinite $t$-execution starting from $I$ if and only if
$$\bigl(\exists \alpha \in I : \alpha = \beta \lor \mathcal{T}^+(\alpha, \beta)\bigr) \;\land\; \Bigl[\bigl(\exists \gamma : \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma)\bigr) \;\lor\; \bigl(\exists \omega\text{-chain of } R_\beta\bigr)\Bigr],$$
where $\mathcal{T}^+(c, c') := \exists c'' : t(c, c'') \land (c'' = c' \lor \mathcal{T}(c'', c'))$ is the exact strict ($k \ge 1$) reachability relation and $R_\beta(\gamma, \gamma') := \mathcal{T}^+(\beta, \gamma) \land \mathcal{T}^+(\gamma, \gamma')$ is transitive in $(\gamma, \gamma')$ for every fixed $\beta$. Separating all real variables into integer and fractional parts ($x = x^{\mathbf{Int}} + x^{\mathbf{Frac}}$, $0 \le x^{\mathbf{Frac}} < 1$), expanding $\widehat{R_\beta}$ into DNF via `Theorem~\ref{Weis}` (Weispfenning 1999), eliminating discrete `mod` constraints via pigeonhole over a single residue class $\vec{r} \in \{0, \dots, D-1\}^{m+n+1}$, and characterizing the existence of a monotonic strong $\omega$-chain for each disjunct $(i, \vec{r})$ and mode vector $\mathcal{M} = (\mathcal{M}_{\mathrm{frac}}, \mathcal{M}_{\mathrm{disc}})$ via **self-contained, tightened** versions of `eq10` (strict `<`/`>` in $H$, pure real $\mathrm{FO}(\mathbb{R}, +, <, 0, 1)$) and `eq4354` (explicit variable monotonicity + equality constraints, pure Presburger $\mathrm{FO}(\mathbb{Z}, +, <, 0, 1)$) with $\beta_{\mathrm{frac}}$ and $\beta_{\mathbb{Z}}$ kept as free affine parameters expresses $\mathrm{OnInfExec}_I(\beta)$ as a finite DNF $\bigvee_{u=1}^N (A_u(\beta_{\mathrm{frac}}) \land B_u(\beta_{\mathbb{Z}}))$. Since each $l_i(\beta) = l_i^{\mathrm{int}}(\beta_{\mathbb{Z}}) + l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})$ has uniformly bounded fractional part $|l_i^{\mathrm{frac}}(\beta_{\mathrm{frac}})| \le \sum_k |a_{ik}|$, `(**)` holds if and only if for every $i \in \{1, \dots, p\}$ and every $u \in \{1, \dots, N\}$, either $A_u(\beta_{\mathrm{frac}})$ is unsatisfiable (decidable by Fourier–Motzkin) or $l_i^{\mathrm{int}}$ is bounded above on $B_u(\beta_{\mathbb{Z}})$ (decidable by Presburger quantifier elimination).

See [PROOF.md](PROOF.md) for the complete self-contained proof (including explicit corrections to three minor omissions in `mixedio.tex`'s `eq10`/`eq4354` proofs and an explicit remark relating our characterization to the later Ramsey-quantifier elimination of Bergsträßer–Ganardi–Lin–Zetzsche, *POPL 2024*) and [verify.py](verify.py) for the exact-arithmetic, zero-import, zero-float verification suite.

## Gate 1 Novelty Receipt (`2026-12-22T22:59Z`)

- `targets/`: unique (`targets/dang-cs0110063-uniform-boundedness/` created via `mkdir` at `2026-12-22T22:53:34Z`).
- `CrossRef` (`10.1142/s0129054102001539`): verified Zhe Dang and Oscar H. Ibarra, *International Journal of Foundations of Computer Science*, Vol. 13, No. 06, pp. 911–936, Dec 2002.
- `OpenCitations v2` (`3` citers, all inspected via CrossRef):
  1. `10.1145/3632843` (*POPL 2024*, `8(POPL):1–32`, `arXiv:2311.04031v1`, Bergsträßer–Ganardi–Lin–Zetzsche, *Ramsey Quantifiers in Linear Arithmetics*): `.src` scanned; cites Dang–Ibarra 2002 (`doi:10.1142/S0129054102001539`) and proves polynomial-time Ramsey-quantifier elimination for existential LIRA (`Theorem~\ref{thm:mixed-main}`, `L1766–1769`), which gives an alternative route once `(**)` is reformulated via $\mathrm{OnInfExec}_I(\beta)$ and Ramsey quantification, but **does not state, mention, or settle `(**)` or uniform boundedness**. Disclosed explicitly as related work in `PROOF.md`.
  2. `10.1007/978-3-540-45069-6_8` (*CAV 2003*, pp. 93–105, *Dense Counter Machines and Verification Problems*).
  3. `10.1016/j.tcs.2008.07.023` (*TCS* 409(1):24–40, 2008, *Verification of qualitative $\mathbb{Z}$ constraints*).
- `Semantic Scholar`: `404` on both `ARXIV:cs/0110063` and DOI `10.1142/s0129054102001539`.
- `OpenAlex`: global `429` rate limit during session (single-work retry deferred).
- `DataCite` / `HAL` / `arXiv` query `all:"mixed linear" AND all:"boundedness"` / `novelty_grep.py`: `0` hits.
- `tools/isitsolved_watch.py query --no-fail` (`cs/0110063`, `0110063`, `Dang`, `Ibarra`): clear.
- `GitHub Issues`: `"omega-chains for transitive mixed"` → `0`; `"cs/0110063"` → `9` unrelated hits; `"mixed linear counter" "boundedness"` → `1` unrelated hit.
- `Zenodo`: `"omega-chains for transitive mixed" OR "cs/0110063"` → `0`.
- `search_web` (`"Dang" "Ibarra" "omega-chains" "mixed linear" "boundedness" OR "l_i <= B_i"`): only references to the original paper itself; no resolution of `(**)` found.
