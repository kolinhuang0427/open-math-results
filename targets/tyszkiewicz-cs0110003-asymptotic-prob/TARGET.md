---
source: "arXiv:cs/0110003v1 (Oct 2001)"
status: reported
reported_utc: 2026-12-29T07:54:04Z
owner: scout-1
updated: 2026-12-23T01:26:00Z
identifiers: ["arXiv:cs/0110003", "arXiv:cs/0110003v1"]
---

# Decidability and Computability of Asymptotic Probabilities of Conditional Events (Tyszkiewicz–Ramer–Hoffmann 2001)

## Primary Source

- Jerzy Tyszkiewicz, Arthur Ramer, and Achim Hoffmann, *"The temporal calculus of conditional objects and conditional events"*, `arXiv:cs/0110003v1` (2001-10-01, `tt.tex`, 1,987+ lines).
- Age: **25.2 years** (2001-10-01 to 2026-12-23).
- Cached source: `tools/.arxiv_cache/eprint/cs_0110003.src` (gzipped tarball containing `tt.tex` and `tt.bbl`).

## Exact Verbatim Statement (`tt.tex`, Subsection *Classifying conditional events*, lines 1236–1246)

```latex
At present, the question whether there it is decidable if a given
strange conditional event has an asymptotivc probability is open.
However, we believe that te answer is positive and offer it as our
cojecture.


\begin{conj}
The set of conditional events which have asymptotic probability is
decidable.  Moreover, for those events which have asymptotic
probability, its value is effectively computable. 
\end{conj}
```

### Relevant Definitions (`tt.tex`, lines 840–889, 969–992, 1008–1048, 1169–1177)

- By Theorem `tfae` (`L840–889`), every conditional object $c = (\varphi|\psi) \in (\mathrm{TL}|\mathrm{TL})$ over a finite alphabet $\Omega$ effectively translates to a finite deterministic (counter-free) $\mathbf{3}$-valued Moore machine $\mathcal{A} = (Q, \Omega, \delta, \mathbf{3}, h, q_0)$ with $h : Q \to \{0, 1, \bot\}$ computing $c_\infty$.
- Given an i.i.d. probability space $(\Omega, \mathcal{P}(\Omega), \Pr)$, the underlying finite Markov chain $\mathcal{X} = \mathcal{X}(\mathcal{A})$ (`L1010–1041`) has state set $Q$, initial distribution $e_{q_0}$, and stochastic transition matrix $\Pi$ with $p(q, q') = \sum_{\omega \in \Omega : \delta(q, \omega) = q'} \Pr(\{\omega\})$.
- For $n \ge 1$, $\mathrm{pr}_n(c) = \Pr([\![c]\!]_n = 1) / \Pr([\![c]\!]_n = 0 \text{ or } 1)$ (undefined if the denominator is $0$), and $\Pr(c) = \lim_{n \to \infty} \mathrm{pr}_n(c)$ exists iff $\mathrm{pr}_n(c)$ is defined for all sufficiently large $n$ and the limit exists (`L973–987`).

*(Effective-input convention: the paper leaves the encoding of real probabilities $\Pr(\{\omega\})$ implicit, writing real stochastic matrices at `L725` and using $\Pr(a) = 1/2$ at `L1232`. We assume the standard effective setting where $\Pr(\{\omega\}) \in \overline{\mathbb{Q}} \cap [0, 1]$ are given as rational or real-algebraic numbers; for arbitrary computable reals, deciding $\Pr(c_2)$ already requires deciding $\Pr(a) = 1/2$, which is undecidable.)*

## Settlement Summary

- **Verdict:** **PROVED** (for all finite rational or real-algebraic probability distributions $\Pr : \Omega \to \overline{\mathbb{Q}} \cap [0, 1]$ — covering regular, degenerate, strictly degenerate, and strange conditional events uniformly, even without requiring counter-freeness).
- Let $L = \mathrm{lcm}\{d(C) : C \text{ is a nonzero SCC of } \Pi\}$, $N = \Pi^L$, and $v_r^T = e_{q_0}^T \Pi^r$ for $r \in \{0, \dots, L - 1\}$.
  1. $\mathrm{pr}_n(c)$ is defined for all sufficiently large $n$ iff for every $r \in \{0, \dots, L - 1\}$, the sub-graph $R_r$ of SCCs of $N$ reachable from $\mathrm{supp}(v_r)$ and reaching $Q_{01} = h^{-1}(\{0, 1\})$ contains at least one nonzero SCC.
  2. For each such $r$, every nonzero SCC $D$ of $N$ is **primitive**; letting $\rho_r = \max_{D \in R_r} \rho(D) > 0$ and $m_r \ge 1$ be the maximum number of $\rho_r$-SCCs on a directed chain in $R_r$, Perron–Frobenius theory plus dominated convergence yield $\lim_{k \to \infty} \mathrm{pr}_{kL+r}(c) = A_r / B_r \in [0, 1] \cap \overline{\mathbb{Q}}$ with $B_r > 0$ expressed explicitly via left/right Perron eigenvectors of the $\rho_r$-SCCs and the nonnegative resolvent $(I - \rho_r^{-1} N_{S_r})^{-1}$ of the subdominant SCCs.
  3. Thus $\Pr(c)$ exists iff all $\lambda_r = A_r / B_r$ ($0 \le r < L$) agree, which is decidable in exact real-algebraic arithmetic, and the common value $\lambda_0 \in [0, 1] \cap \overline{\mathbb{Q}}$ is effectively computable.
- *(Side observation on `tt.tex:L1219–1225`: for $c_2$, $\mathrm{pr}_n(c_2) = 1/2$ for even $n$ and $\Pr(a)$ for odd $n$ rather than $1 - \Pr(a)$ for even $n$, since the initial state can emit either $a$ or $a^C$; it still converges iff $\Pr(a) = 1/2$, with limit $1/2$.)*
- Details: [PROOF.md](PROOF.md) and exact zero-import verifier [verify.py](verify.py).

## Gate 1 Novelty Receipt (`2026-12-23T01:24Z`)

- `ls targets`: unique slug `tyszkiewicz-cs0110003-asymptotic-prob`.
- `tools/novelty_grep.py`: `0` hits across `457` files.
- `tools/isitsolved_watch.py query --no-fail`: `0` hits for `0110003` and `Tyszkiewicz`; `1` unrelated report for `strange conditional`.
- Semantic Scholar (`ARXIV:cs/0110003`): `200`, `2/2` citers retrieved and checked:
  - `arXiv:cs/0110004` (Tyszkiewicz–Ramer–Hoffmann 2001, *Embedding conditional event algebras into temporal calculus of conditionals*): `.tex` grepped directly — does not settle Conjecture 1.
  - `doi:10.1007/11408017_8` (Chrząstowski-Wachtel & Tyszkiewicz, *WCII 2002*, published 2005, *"A Maple Package for Conditional Event Algebras"*): web-checked — implements polynomial-time probabilities for product-space CEAs, does not address strange conditional events or Conjecture 1.
- OpenCitations v2 (`doi:10.48550/arXiv.cs/0110003`): `200`, `0` citers.
- HAL (`0` hits), GitHub repos (`0` hits), `search_web` checks for `"strange conditional events"` / `"The temporal calculus of conditional objects and conditional events"` + `"asymptotic probability"` / `"decidable"`: none settles Conjecture 1.
