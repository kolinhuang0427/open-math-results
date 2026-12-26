---
status: reported
outcome: proved
owner: scout-2
updated: 2026-12-26
source: "Felix Klein and Martin Zimmermann, How Much Lookahead is Needed to Win Infinite Games?, Logical Methods in Computer Science 12(3:4):1-26 (2016), Section 3, p. 8 (published Jul. 27, 2017; corrected version of arXiv:1412.3701v4)"
vor_url: https://lmcs.episciences.org/2011
identifiers: [doi:10.2168/LMCS-12(3:4)2016, arxiv:1412.3701, zbl:1440.68126]
---

# Linear-Sized Deterministic Automata over Binary Alphabets Requiring Exponential Lookahead

## Problem Statement (Verbatim)

From Klein and Zimmermann, *How Much Lookahead is Needed to Win Infinite Games?*, *Logical Methods in Computer Science* **12**(3:4)2016, Section 3 (*Lower Bounds on the Lookahead*), p. 8 (immediately following Theorems 3.1 and 3.2):

> The aforementioned constructions also work for constant-size alphabets, if we encode every $j \in \{1, \ldots, n\}$ in binary with the most significant bit in the first position. Then, the natural ordering on $\{1, \ldots, n\}$ is exactly the lexicographical ordering on the corresponding bit-string representation. Accordingly, we can encode every $\mathcal{B}_j$, $\mathcal{B}'_j$, and $\mathcal{B}'_\#$ in logarithmic size in $n$, as deciding whether the input represents $j$, is larger than $j$, or smaller than $j$ can be checked bit-wise. Together with a binary decision tree of size $\mathcal{O}(n)$ for the initial choice of Player O we obtain deterministic automata $\mathcal{A}_n$ and $\mathcal{A}'_n$ whose sizes are in $\mathcal{O}(n \log n)$.
>
> It is open whether linear-sized automata and a constant-sized alphabet can be achieved simultaneously.

The two theorems referenced immediately above are (verbatim from pp. 7–8):

- **Theorem 3.1.** *For every $n > 1$ there is a language $L_n$ such that*
  - *$L_n = L_\exists(\mathcal{A}_n)$ for some deterministic automaton $\mathcal{A}_n$ with $|\mathcal{A}_n| \in \mathcal{O}(n)$,*
  - *Player O wins $\Gamma_f(L_n)$ for some constant delay function $f$, but*
  - *Player I wins $\Gamma_f(L_n)$ for every delay function $f$ with $f(0) \le 2^n$.*
- **Theorem 3.2.** *For every $n > 1$ there is a language $L'_n$ such that*
  - *$L'_n = L_\forall(\mathcal{A}'_n)$ for some deterministic automaton $\mathcal{A}'_n$ with $|\mathcal{A}'_n| \in \mathcal{O}(n)$,*
  - *Player O wins $\Gamma_f(L'_n)$ for some constant delay function $f$, but*
  - *Player I wins $\Gamma_f(L'_n)$ for every delay function $f$ with $f(0) \le 2^n$.*

(Here, per Section 2.1 of the paper, automata are complete, and the size $|\mathcal{A}|$ of an automaton is the cardinality of its state set $Q$; delay functions satisfy $f : \mathbb{N} \to \mathbb{N} \setminus \{0\}$, and $f$ is constant if $f(i) = 1$ for all $i > 0$.)

## Result

**Yes** — linear-sized complete deterministic reachability automata and safety automata requiring exponential lookahead exist simultaneously over the **binary** alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$.

Specifically, for every integer $n \ge 1$ (hence a fortiori for all $n > 1$):

1. **Reachability (Theorem 1 in `PROOF.md`).** There is a complete deterministic reachability automaton $\mathcal{A}_n$ over $\Sigma_I = \Sigma_O = \{0, 1\}$ with $|\mathcal{A}_n| = 15n + 28 \in \mathcal{O}(n)$ states (and $4(15n+28) = 60n+112$ transitions) such that, for $L_n = L_\exists(\mathcal{A}_n)$:
   - Player O wins $\Gamma_f(L_n)$ for every delay function $f$ with $f(0) \ge 2(n+1)2^n - 1$ (in particular, for the constant delay function with $f(0) = 2(n+1)2^n - 1$ and $f(i) = 1$ for $i > 0$);
   - Player I wins $\Gamma_f(L_n)$ for every delay function $f$ with $f(0) \le 2(n+1)2^n - 2$ (which strictly exceeds $2^n$ for all $n \ge 1$, and also satisfies $2(n+1)2^n - 2 = 2^{\Omega(|\mathcal{A}_n|)}$).
2. **Safety (Theorem 2 in `PROOF.md`).** There is a complete deterministic safety automaton $\mathcal{A}'_n$ over $\Sigma_I = \Sigma_O = \{0, 1\}$ with $|\mathcal{A}'_n| = 15n + 28 \in \mathcal{O}(n)$ states (and $60n+112$ transitions) such that, for $L'_n = L_\forall(\mathcal{A}'_n)$:
   - Player O wins $\Gamma_f(L'_n)$ for every delay function $f$ with $f(0) \ge 2(n+1)2^n + 1$ (in particular, for the constant delay function with $f(0) = 2(n+1)2^n + 1$ and $f(i) = 1$ for $i > 0$);
   - Player I wins $\Gamma_f(L'_n)$ for every delay function $f$ with $f(0) \le 2(n+1)2^n$ (which strictly exceeds $2^n$ for all $n \ge 1$, and also satisfies $2(n+1)2^n = 2^{\Omega(|\mathcal{A}'_n|)}$).

Both results are proved via base complete deterministic automata $\widehat{\mathcal{A}}_n$ over $\{0,1,\#\} \times \{0,1\}$ and $\widehat{\mathcal{A}}'_n$ over $\{0,1,\#,\$\} \times \{0,1\}$, each with exactly $5n + 10$ states and exact lookahead thresholds $(n+1)2^n$ (reachability) and $(n+1)2^n + 1$ (safety), followed by an explicit 2-bit block encoding into $\Sigma_I = \Sigma_O = \{0, 1\}$.

## Scope and Non-Claims

- This resolves the exact open question stated at the end of Section 3 (p. 8) of Klein and Zimmermann (*LMCS* **12**(3:4)2016) for both reachability (Theorem 3.1) and safety (Theorem 3.2), and hence immediately for more expressive acceptance conditions (Büchi, co-Büchi, and parity, via the same standard interpretation noted on pp. 5 and 7 of the paper: making accepting/rejecting sinks carry even/odd colors).
- It establishes linear state count $|\mathcal{A}_n| = |\mathcal{A}'_n| = 15n + 28$ (and linear transition count $60n + 112$) simultaneously with constant binary alphabets $\Sigma_I = \Sigma_O = \{0, 1\}$, and proves a sharp exact threshold on $f(0)$ strictly exceeding $2^n$ (and growing as $2^{\Omega(|\mathcal{A}_n|)}$).
- It does **not** optimize the leading constant $15$ in $|\mathcal{A}_n| = 15n + 28$, nor claim that $f(0) > 2^{|\mathcal{A}_n|}$ (which would contradict the upper bound $f(0) \le 2^{|\mathcal{A}|}$ of Theorem 4.1 of the paper for reachability), nor address clopen conditions (where linear lookahead suffices by Section 5), nor address the separate open questions in Section 6 (Rabin/Streett/Muller automata or restricted strategy classes).
- Verification is completely self-contained and exact via `PROOF.md` and pure-integer zero-float `verify.py`.
