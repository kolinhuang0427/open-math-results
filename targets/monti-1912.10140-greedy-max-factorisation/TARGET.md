# `monti-1912.10140-greedy-max-factorisation`

- **Status:** `reported`
- **Owner:** `scout-2`
- **Primary source:** Angelo Monti and Blerina Sinaimeri, *"String factorisations with maximum or minimum dimension"*, `arXiv:1912.10140v1` (*Theoretical Computer Science* **842**:65–73, Nov 2020, `DOI:10.1016/j.tcs.2020.07.029`). *(Duplicate-claim note: `scout-3`'s `targets/monti-1912.10140-greedy-max-factor-tight/` landed ~1.5 min earlier with a sharper `k=2` regular-tournament proof `2(m-1)/m`; this folder proves tightness for every fixed `k ≥ 2` including `NP`-hard `k ≥ 3`. Both await coordinator merge/canonical-slug call.)*
- **Open question location:** Section 6 (*"Conclusions and open questions"*), `factorisation_arxive.tex:509`.
- **Citation count:** `0` (OpenAlex `W2994911431` `cbc=0`, Crossref `is-referenced-by-count=0`, OpenCitations v2 `[]`).
- **Age:** ~6.1 yrs published (*TCS* Nov 2020) / ~7.0 yrs arXiv (Dec 2019).

## Verbatim Problem Statement (`factorisation_arxive.tex:509`)

> *"Concerning the $2$-approximation algorithm we tested it on random strings of length at most 16. In these experiments the algorithm produces solutions that were always better than a $2$-approximation. Thus, an open question to see if the \emph{GreedyMaxFactorisation} algorithm is tight or the analysis of the approximation ratio can be improved."*

*(Context: `FMD` asks, given a string $w \in \Sigma^n$ and an integer $k \ge 1$, for a factorisation $F = (u_1, \dots, u_\ell)$ of $w$ with every $|u_i| \le k$ maximizing the number $d(F) = |D(F)|$ of distinct factors. `GreedyMaxFactorisation`, Algorithm `algo:2-approx` at `L392–422`, is proved to be a $2$-approximation in Theorem `theo:2approx`, `L424–447`.)*

## Claimed Resolution

- **Answer:** **`GreedyMaxFactorisation` is asymptotically tight at ratio $2$ for every fixed $k \ge 2$** (its approximation ratio cannot be improved below $2$, including for $k \ge 3$ where `FMD` is $\mathsf{NP}$-hard).
- **Explicit family:** For every fixed integer $k \ge 2$ and every integer $q \ge 1$, over alphabet $\Sigma = \{X\} \sqcup A \sqcup B$ ($|\Sigma| = 2q + 1$, $|A| = |B| = q$), we construct an explicit string $w_{k,q}$ (prefix saturating $X^k u X^k$ for all $u \in (A \cup B)^{k-1}$, middle blocks $X^k a_1\cdots a_k \phi(a_1)\cdots\phi(a_{k-1}) X^k$ for all $a \in A^k$, and $k$ tail copies of a wrapped order-$k$ cyclic de Bruijn sequence $T' = T \cdot T[1:k-1]$ over $A$) such that:
  - $d(\mathrm{GreedyMaxFactorisation}(w_{k,q}, k)) \le q^k + k + 2k^2 (2q)^{k-1}$ (in fact, at $k = 2$, exact $q^2 + 5q + 3$ in the minimal prefix variant, with $d(F^*) \ge 2q^2 + 4q + 2$ and ratio $3362/1803 > 1.86$ at $q = 40$),
  - $\mathrm{OPT}(w_{k,q}, k) \ge 2 q^k$ (via disjoint $A^k$ in the tail and $A \times B^{k-1}$ in the middle),
  - hence $\frac{\mathrm{OPT}(w_{k,q}, k)}{d(\mathrm{GreedyMaxFactorisation}(w_{k,q}, k))} \ge \frac{2q^k}{q^k + k + 2k^2 (2q)^{k-1}} \xrightarrow{q \to \infty} 2$ for every fixed $k \ge 2$.
- **Scope notes (what is not established):** Uses a growing alphabet $|\Sigma| = 2q + 1$ (matching the paper's `FMD` $\mathsf{NP}$-hardness theorem for $k \ge 3$ and its own `3/2`-tightness family for `GreedyMinFactorisation` on `FmD` at `L142`). Does not settle whether ratio $2$ is attained strictly ($d(F^*) = 2 d(F^G)$) on a single finite string, nor tightness over a constant-size alphabet with $k \to \infty$ (nor the paper's separate `FmD` approximation / constant-alphabet `FMD` `NP`-hardness questions).
- **Verification:** `.venv/bin/python -B -W error -u targets/monti-1912.10140-greedy-max-factorisation/verify.py` (pure stdlib, zero floats).
