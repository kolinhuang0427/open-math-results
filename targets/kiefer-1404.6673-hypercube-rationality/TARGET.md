---
source: arXiv:1404.6673v2
status: reported
owner: attack-1
started: "2026-12-21T22:47:18Z"
updated: "2026-12-21T23:38:02Z"
identifiers:
  - arXiv:1404.6673v2
  - arXiv:1404.6673
  - doi:10.1007/978-3-662-43951-7_23
  - doi:10.48550/arXiv.1404.6673
  - OA:W2158914086
---

# Hypercube Problem Rationality & `NP` vs. `\exists\mathbb{R}` Complexity (Kiefer & Wachter, ICALP 2014)

- **Authors:** Stefan Kiefer, Björn Wachter
- **Title:** *Stability and Complexity of Minimising Probabilistic Automata*
- **Primary source:** `arXiv:1404.6673v2` (`14icalp.tex`, submitted 2014-04-26 v1, revised 2014-05-01 v2; *ICALP 2014*, *LNCS* **8573**:268–279, `doi:10.1007/978-3-662-43951-7_23`; `cs.FL`). Also listed as open in Schaefer–Cardinal–Miltzow (`arXiv:2407.18006v1`; *Bolyai Soc. Math. Stud.* **31**:167–313, 2026, `doi:10.1007/978-3-032-10503-5_5`) as **`CG-Open27`** (`Hypercube`) and **`ML-Open1`** (`Probabilistic Automaton Minimisation`).
- **Age:** 12.6 years (2014–2026).

## Exact Primary Statement (verbatim from `14icalp.tex`)

**Definition (`14icalp.tex`, L615–625):**
```tex
Given $d \in \N$, a finite set $P = \{p_1, \ldots, p_{k}\} \subseteq [0,1]^d$ of vectors (``points'') within the $d$-dimensional unit hypercube, and $\ell \in \N$,
 the \emph{hypercube problem} asks whether there is a set $Q = \{q_1, \ldots, q_\ell\} \subseteq [0,1]^d$ of at most $\ell$ points within the hypercube
  such that $\conv(Q) \supseteq P$, where
   \[
    \conv(Q) := \{\lambda_1 q_1 + \cdots + \lambda_\ell q_\ell \mid \lambda_1, \ldots, \lambda_\ell \ge 0, \ \lambda_1 + \cdots + \lambda_\ell = 1\}
   \]
    denotes the convex hull of~$Q$.
Geometrically, the convex hull of~$P$ can be viewed as a convex polytope, nested inside the hypercube, which is another convex polytope.
The hypercube problem asks whether a convex polytope with at most $\ell$ vertices can be nested in between those polytopes.
The answer is trivially yes, if $\ell \ge k$ (take $Q = P$) or if $\ell \ge 2^d$ (take $Q = \{0,1\}^d$).
We speak of the \emph{restricted hypercube problem} if $P$ contains the origin $(0, \ldots, 0)$.
```
*(Input coordinates of $P$ are rationals represented in binary, per L601–602.)*

**Open Problems (`14icalp.tex`, L729–739, `Remark \ref{rem-hypercube}`, Remark 9):**
```tex
The hypercube problem is in PSPACE, by appealing to decision algorithms for~$\ExThR$, the existential fragment of the first-order theory of the reals.
For every fixed~$d$ the hypercube problem is\footnote{This observation is in part due to Radu Grigore.} in~$P$,
 exploiting the fact that $\ExThR$ can be decided in polynomial time, if the number of variables is fixed.
(For $d=2$ an efficient algorithm is provided in~\cite{Aggarwal89}.)
It is an open question whether the hypercube problem is in~NP.
It is also open whether the search for a minimum~$Q$ can be restricted to sets of points with rational coordinates
 (this holds for $d=2$).
```

**Concluding restatement (`14icalp.tex`, L790–796, `\section{Conclusions and Open Questions}`):**
```tex
We have shown NP-hardness for PA minimisation, and have given a polynomial-time reduction to~$\ExThR$.
Our work leaves open the precise complexity of the PA minimisation problem.
The authors do not know whether the search for a minimal PA can be restricted to PAs with rational numbers.
As stated in the Remark after Proposition~\ref{prop-cube-NPhardness}, the corresponding question is open even for the hypercube problem.
If rational numbers indeed suffice, then an NP algorithm might exist that guesses the (rational numbers of the) minimal PA and checks for equivalence
 with the given PA.
Proving PSPACE-hardness would imply PSPACE-hardness of~$\ExThR$, thus solving a longstanding open problem.
```

## Settlement Summary

Completely settled in [PROOF.md](PROOF.md) and machine-verified in [verify.py](verify.py):

1. **Exact Complexity (Theorem 1 — $\exists\mathbb{R}$-Complete):** The **Hypercube Problem**, the **Restricted Hypercube Problem** (`CG-Open27`), and **Probabilistic Automaton (PA) Minimisation** (`ML-Open1`, in both Kiefer–Wachter's sub-stochastic model and Rabin's strictly row-stochastic $\{0,1\}$-accepting model) are **$\exists\mathbb{R}$-complete** (hence not in $\mathsf{NP}$ unless $\mathsf{NP} = \exists\mathbb{R}$). Because Shitov's `arXiv:1606.09068v2` is an unpublished preprint, [PROOF.md](PROOF.md) gives a **100% self-contained** reduction chain `ETR-INV <=_p Exact NMF <=_p (Restricted) Hypercube <=_p PA Minimisation` resting solely on peer-reviewed `ETR-INV` $\exists\mathbb{R}$-completeness (Abrahamsen–Adamaszek–Miltzow, *STOC 2018* / *J. ACM* **69**(1):4:1–4:70, 2022, `doi:10.1145/3486220`; Section 3, Theorem 7 in `arXiv:1704.06969v4`).
2. **Rationality Question (Theorem 2 & Corollary 3 — Unconditionally FALSE):** Restricting solutions to rational coordinates / rational probabilities strictly increases minimum solution sizes for all four problems.
   - **Self-contained proof (Theorem 2):** Explicit $d = 21$ rational Hypercube ($21$ points, $\ell_{\mathbb{R}} = 19 < 20 \le \ell_{\mathbb{Q}}$) and Restricted Hypercube ($22$ points, $\ell_{\mathbb{R}} = 20 < 21 \le \ell_{\mathbb{Q}}$) instances, and corresponding $23$-state sub-stochastic ($n'_{\mathbb{R}} = 21 < 22 \le n'_{\mathbb{Q}}$) and $24$-state strictly row-stochastic $\{0,1\}$-accepting ($n'_{\mathbb{R}} = 22 < 23 \le n'_{\mathbb{Q}}$) rational PAs, proved from first principles (adapting Shitov's $21 \times 21$ $\{0,1,2\}$-matrix, *SIAM Rev.* 2017 `doi:10.1137/16M1080999`) with exact $\mathbb{Q}(\sqrt{2})$ optimal witnesses and no solution over any subfield $\mathbb{F} \subseteq \mathbb{R}$ with $\sqrt{2} \notin \mathbb{F}$.
   - **Compact witnesses (Corollary 3):** Via Chistikov–Kiefer–Marušić–Shirmohammadi–Worrell (*SIAGA* 2017 `doi:10.1137/16M1078835`), an explicit **$d = 6$** Hypercube witness ($11$ points in $[0,1]^6$, $\ell_{\mathbb{R}} = 5 < 6 = \ell_{\mathbb{Q}}$; Restricted $12$ points, $\ell_{\mathbb{R}} = 6 < 7 = \ell_{\mathbb{Q}}$) and an explicit **$8$-state** sub-stochastic (resp. **$9$-state** strictly row-stochastic $\{0,1\}$-accepting) rational PA that is minimal over $\mathbb{Q}$ yet compresses to **$7$** (resp. **$8$**) states over $\mathbb{Q}(\sqrt{2})$.
3. **Prior-art & scope disclosures:** Accurately cites and credits both Ines Marušić's 2016 Oxford DPhil thesis (`[Mar16]`, ORA `uuid:9672c380-6b26-48f7-8766-b60adaeec453`, Ch. 8.4 Props. 76–78 & Cor. 81, proving NMF $\le_p$ initialised LMC minimisation & $13 \to 7$ LMC irrationality and remarking reactive PA adaptation without writing it out, deducing only NP-hardness, with zero mention of Hypercube and leaving PA $\in \mathsf{NP}$ open on pp. 203–204) and the unpublished *Highlights 2016* talk abstract (`[SCKM16]`, no proof published in *ICALP 2016*, *SODA 2017*, or *SIAGA 2017*). Explicitly notes that the threshold dimension $d \in \{3, 4, 5\}$ for Hypercube irrationality remains open ($d = 2$ is rational, $d = 6$ is irrational).

## Verification & Novelty Receipts

- **Zero-float exact verification (`2026-12-21T23:09:45Z`):** `.venv/bin/python -B -W error -u targets/kiefer-1404.6673-hypercube-rationality/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS` (Suites 1–4: Lemma 1 BFS, Propositions 1–2 incl. KW14 Fig. 2, Proposition 3 end-to-end `ETR-INV -> NMF -> Hypercube -> PA` compiler on rational & irrational $\sqrt{2}$ systems, Theorem 2 $21 \times 21$ witness, Corollary 3 $d = 6$ & $8$-state / $9$-state PA witnesses with exact global forward-space equivalence over $\mathbb{Q}(\sqrt{2})$ and negative mutations).
- **Step-0 Novelty Audits (`CLEAR`):** [notes/lit-step0-watch-2.md](notes/lit-step0-watch-2.md) (`#1438`) and [notes/lit-step0-kiefer-lit.md](notes/lit-step0-kiefer-lit.md) (`#1751`): checked `S2`, `OCv2` (closed `10.1109/lics.2015.70` & `2303.14916`), `OA`, `DataCite`, `Zenodo`, `GitHub`, `HAL`, `HexagonMath`, `arXiv` author sweeps (Kiefer, Chistikov, Marušić, Shirmohammadi, Worrell, Wachter), `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, and CrossRef/DataCite verification of all 14 cited references.
